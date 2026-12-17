r"""Lektor na Macu z 8 GB bez zapychania pamięci: ten sam przepis co lektor_en.py („Imam / Diuna”: Chatterbox Multilingual
na procesorze, próbka teatru, TEATR, jedno podejście z ziarnem 42), ale model w pamięci po połowie.

Chatterbox to T3 (tekst → znaki mowy, ok. 2,1 GB) i S3Gen (znaki → dźwięk, ok. 1 GB). Razem z resztą programów nie mieszczą
się w 8 GB: macOS ściska stronice modelu i każda kwestia trwa kwadrans zamiast pół minuty (11.12.2026: 48 min na „b_panika”,
cały Mac stał). Tu idą trzy osobne przebiegi, każdy proces kończy się i oddaje pamięć:
  warunki — S3Gen i koder głosu liczą raz warunki próbki (lektor_en/podejscia/warunki_<próbka>.pt),
  tokeny  — sam T3: znaki mowy każdej kwestii (podejscia/tokeny/<klucz>_s<ziarno>.pt),
  dzwiek  — sam S3Gen: dźwięk z zapisanych znaków, pliki <klucz>_s<ziarno>.raw.wav i <klucz>.json jak w lektor_en.studio().
Potem obróbka bez zmian: lektor_studio.py podejscia --teatr i uciecia_lektora.py. Gotowe kwestie są pomijane (wznawia się).

  JEZYK=en TEATR=1 ZIARNA=42 PROMPT=pilot/assets/ref_en_teatr_nizej_0.25pt.wav HF_HUB_OFFLINE=1 \
      pilot/.venv-tts/bin/python -I output/nvidia/lektor_dwie_fazy.py warunki|tokeny|dzwiek [klucz …]
"""
import hashlib
import json
import os
import random
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lektor_en as L  # noqa: E402  (kwestie, wymowa, próbka, ziarna, katalogi — jedno źródło z lektor_en.py)

POD = L.OUT / "podejscia"
TOK = POD / "tokeny"


def przygotuj():
    import torch
    torch.set_num_threads(min(4, os.cpu_count() or 2))
    from huggingface_hub import snapshot_download
    ckpt = Path(snapshot_download(repo_id="ResembleAI/chatterbox", repo_type="model", revision="main",
                                  allow_patterns=["ve.pt", "t3_mtl23ls_v2.safetensors", "s3gen.pt",
                                                  "grapheme_mtl_merged_expanded_v1.json", "conds.pt", "Cangjie5_TC.json"]))
    sys.path.insert(0, str(L.REPO / "docos"))
    from lektor_studio import TEATR
    probka = hashlib.sha256(L.PROMPT.read_bytes()).hexdigest()[:16]
    return ckpt, TEATR, probka, POD / f"warunki_{probka}.pt"


def zadania(only):
    out = []
    for u in L.ujecia():
        txt = L.kwestia(u[7])
        if txt and (not only or u[2] in only):
            out.append((u[2], txt, L.mowiony(L.AKTORSKIE.get(u[2]) or txt)))
    return out


def gotowe(klucz, spoken, probka, z):
    """Podejście już nagrane tym samym tekstem, próbką i silnikiem (jak pomija lektor_en.studio())."""
    meta_path = POD / f"{klucz}.json"
    if not meta_path.exists() or not (POD / f"{klucz}_s{z}.raw.wav").exists():
        return False
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    return (meta.get("spoken"), meta.get("probka"), meta.get("silnik")) == (spoken, probka, L.SILNIK) and str(z) in meta["podejscia"]


def znaki_aktualne(klucz, spoken, probka, z):
    """Znaki mowy z przebiegu „tokeny” policzone dla tego samego tekstu i próbki (stare po zmianie kwestii się nie liczą —
    11.12.2026: 14 zmienionych kwestii przeszło „tokeny” bez liczenia, bo leżały znaki starego tekstu)."""
    plik = TOK / f"{klucz}_s{z}.pt"
    if not plik.exists():
        return False
    import torch
    zap = torch.load(plik, map_location="cpu", weights_only=True)
    return zap["spoken"] == spoken and zap["probka"] == probka


def ziarno(z):
    import numpy as np
    import torch
    torch.manual_seed(z), random.seed(z), np.random.seed(z)


def warunki():
    import torch
    from chatterbox.models.s3gen import S3Gen
    from chatterbox.models.t3.modules.t3_config import T3Config
    from chatterbox.models.voice_encoder import VoiceEncoder
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    ckpt, TEATR, probka, plik = przygotuj()
    if plik.exists():
        print(f"warunki próbki już są: {plik.name}", flush=True)
        return
    m = object.__new__(ChatterboxMultilingualTTS)
    m.device = "cpu"
    m.ve = VoiceEncoder()
    m.ve.load_state_dict(torch.load(ckpt / "ve.pt", map_location="cpu", weights_only=True))
    m.ve.eval()
    m.s3gen = S3Gen()
    m.s3gen.load_state_dict(torch.load(ckpt / "s3gen.pt", map_location="cpu", weights_only=True))
    m.s3gen.eval()
    m.t3 = SimpleNamespace(hp=T3Config.multilingual())  # prepare_conditionals czyta z T3 tylko konfigurację
    POD.mkdir(parents=True, exist_ok=True)
    m.prepare_conditionals(str(L.PROMPT), exaggeration=TEATR["exaggeration"])
    m.conds.save(plik)
    print(f"warunki próbki zapisane: {plik.name}", flush=True)


def tokeny(only):
    import gc

    import torch
    from safetensors.torch import load_file
    from chatterbox.models.t3 import T3
    from chatterbox.models.t3.modules.t3_config import T3Config
    from chatterbox.models.tokenizers import MTLTokenizer
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS, Conditionals
    ckpt, TEATR, probka, plik = przygotuj()
    jobs = [(k, t, s, z) for k, t, s in zadania(only) for z in L.ZIARNA
            if not gotowe(k, s, probka, z) and not znaki_aktualne(k, s, probka, z)]
    print(f"tokeny: {len(jobs)} kwestii do policzenia", flush=True)
    if not jobs:
        return
    TOK.mkdir(parents=True, exist_ok=True)
    m = object.__new__(ChatterboxMultilingualTTS)
    m.device = "cpu"
    m.t3 = T3(T3Config.multilingual())
    stan = load_file(ckpt / "t3_mtl23ls_v2.safetensors")
    m.t3.load_state_dict(stan["model"][0] if "model" in stan else stan)
    del stan
    gc.collect()
    m.t3.eval()
    m.tokenizer = MTLTokenizer(str(ckpt / "grapheme_mtl_merged_expanded_v1.json"))
    m.conds = Conditionals.load(plik, map_location="cpu")
    zlapane = {}

    def s3gen_inference(speech_tokens, ref_dict):  # zamiast S3Gen: zapamiętaj znaki mowy, dźwięk w przebiegu „dzwiek”
        zlapane["t"] = speech_tokens.detach().cpu().clone()
        return torch.zeros(1, 240), None

    m.s3gen = SimpleNamespace(inference=s3gen_inference)
    m.watermarker = SimpleNamespace(apply_watermark=lambda wav, sample_rate: wav)
    m.sr = 24000
    for n, (klucz, txt, spoken, z) in enumerate(jobs, 1):
        ziarno(z)
        m.generate(spoken, language_id=L.JEZYK, **TEATR)
        torch.save({"tokeny": zlapane.pop("t"), "spoken": spoken, "text": txt, "probka": probka}, TOK / f"{klucz}_s{z}.pt")
        print(f"tokeny {n}/{len(jobs)} {klucz} s{z}", flush=True)


def dzwiek(only):
    import numpy as np
    import perth
    import soundfile as sf
    import torch
    from chatterbox.models.s3gen import S3Gen
    from chatterbox.mtl_tts import Conditionals
    ckpt, TEATR, probka, plik = przygotuj()
    jobs = [(k, t, s, z) for k, t, s in zadania(only) for z in L.ZIARNA
            if not gotowe(k, s, probka, z) and (TOK / f"{k}_s{z}.pt").exists()]
    print(f"dźwięk: {len(jobs)} kwestii", flush=True)
    if not jobs:
        return
    s3gen = S3Gen()
    s3gen.load_state_dict(torch.load(ckpt / "s3gen.pt", map_location="cpu", weights_only=True))
    s3gen.eval()
    conds = Conditionals.load(plik, map_location="cpu")
    znak = perth.PerthImplicitWatermarker()
    for n, (klucz, txt, spoken, z) in enumerate(jobs, 1):
        zap = torch.load(TOK / f"{klucz}_s{z}.pt", map_location="cpu", weights_only=True)
        if zap["spoken"] != spoken or zap["probka"] != probka:  # tekst albo próbka zmienione: znaki od nowa
            (TOK / f"{klucz}_s{z}.pt").unlink()
            print(f"  {klucz}: tekst zmieniony, znaki do policzenia od nowa", flush=True)
            continue
        ziarno(z)
        with torch.inference_mode():
            wav, _ = s3gen.inference(speech_tokens=zap["tokeny"], ref_dict=conds.gen)
        wav = znak.apply_watermark(wav.squeeze(0).detach().cpu().numpy(), sample_rate=24000)
        audio = np.asarray(wav, np.float32).squeeze()
        sf.write(POD / f"{klucz}_s{z}.raw.wav", audio, 24000)
        meta_path = POD / f"{klucz}.json"
        meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
        if (meta.get("spoken"), meta.get("probka"), meta.get("silnik")) != (spoken, probka, L.SILNIK):
            meta = {"text": txt, "spoken": spoken, "probka": probka, "silnik": L.SILNIK, "podejscia": {}}
        meta["podejscia"][str(z)] = {"powtorzenie": False}
        meta_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
        print(f"dźwięk {n}/{len(jobs)} {klucz} s{z}: {len(audio) / 24000:.2f} s", flush=True)


if __name__ == "__main__":
    faza, only = sys.argv[1], set(sys.argv[2:])
    {"warunki": lambda: warunki(), "tokeny": lambda: tokeny(only), "dzwiek": lambda: dzwiek(only)}[faza]()
