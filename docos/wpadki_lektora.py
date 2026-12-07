"""Kontrola wpadek lektora (reżyser 3.12.2026, model 3 — Chatterbox Multilingual V2: „na 1:55 jest jakieś a, 2:20 znowu
jakieś a o … niekiedy jakieś dziwne przyspieszenia”).

Dla każdej kwestii (gotowy <lektor>/<klucz>.wav albo podejście) Whisper large-v3 z czasami słów i obwiednia głośności:
  ogon        — dźwięczny dźwięk po ostatnim słowie (doklejone „a”, „o”, westchnienie): ramki 20 ms głośniejsze niż
                -32 dB względem szczytu mowy, dłużej niż 60 ms, później niż 0,12 s po końcu ostatniego słowa;
  początek    — to samo przed pierwszym słowem;
  wtrącenie   — dźwięczny fragment w przerwie między słowami (≥ 0,35 s), do którego Whisper nie przypisał słowa,
                albo słowo, którego nie ma w tekście (zbędne „a”, „uh”, powtórzenie);
  pośpiech    — odcinek pięciu słów mówiony ponad 1,45 × szybciej niż mediana kwestii i szybciej niż 6,2 sylaby/s
                („dziwne przyspieszenia”).
Wynik: lista wpadek na plik; kod wyjścia 1, gdy są.

  python -I docos/wpadki_lektora.py <katalog lektora> [klucz …]          — gotowe kwestie
  python -I docos/wpadki_lektora.py --pliki <plik.wav> …                  — dowolne pliki (podejścia)
Moduł: ocen(sciezka, tekst) → lista opisów wpadek (pusta = czysto).
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

SAMOGL = "aeiouy"
_ASR = []


def sylaby(slowo):
    return max(1, len(re.findall(f"[{SAMOGL}]+", slowo.lower())))


def asr():
    if not _ASR:
        import torch
        from transformers import pipeline
        _ASR.append(pipeline("automatic-speech-recognition", model="openai/whisper-large-v3", device="cuda",
                             dtype=torch.float16))
    return _ASR[0]


def _wczytaj16(p):
    import torch
    import torchaudio
    y, sr = sf.read(str(p), dtype="float32")
    y = y.mean(1) if y.ndim > 1 else y
    return y, sr, torchaudio.functional.resample(torch.from_numpy(y), sr, 16000).numpy()


def _slowa_tekstu(tekst):
    t = re.sub(r"\[[^\]]*\]", "", tekst)
    return [re.sub(r"[^a-z0-9']", "", w.lower()) for w in t.split() if re.sub(r"[^a-z0-9']", "", w.lower())]


def ocen(sciezka, tekst):
    y, sr, x16 = _wczytaj16(sciezka)
    out = asr()({"raw": x16, "sampling_rate": 16000}, return_timestamps="word",
                generate_kwargs={"language": "english", "task": "transcribe"})
    slowa = [(c["text"].strip(), c["timestamp"][0], c["timestamp"][1]) for c in out.get("chunks", []) if c["text"].strip()]
    wpadki = []
    if not slowa:
        return ["Whisper nic nie usłyszał"]
    hop = int(sr * 0.02)
    db = np.array([10 * np.log10(np.mean(y[i:i + hop] ** 2) + 1e-12) for i in range(0, len(y) - hop + 1, hop)])
    szczyt = np.percentile(db, 95)
    glos = db > szczyt - 32

    def dzwieczne(a, b):
        """Najdłuższy ciąg głośnych ramek w [a, b) s → (długość s, początek s)."""
        i0, i1 = max(0, int(a / 0.02)), min(len(glos), int(b / 0.02))
        best, cur, start, bstart = 0, 0, 0, 0
        for i in range(i0, i1):
            if glos[i]:
                if cur == 0:
                    start = i
                cur += 1
                if cur > best:
                    best, bstart = cur, start
            else:
                cur = 0
        return best * 0.02, bstart * 0.02

    dl = len(y) / sr
    konc = slowa[-1][2] if slowa[-1][2] is not None else dl
    d, s = dzwieczne(konc + 0.12, dl)
    if d >= 0.06:
        wpadki.append(f"ogon: dźwięk {d:.2f} s w {s:.2f} s po ostatnim słowie „{slowa[-1][0]}” (koniec {konc:.2f} s)")
    d, s = dzwieczne(0, max(0.0, slowa[0][1] - 0.12))
    if d >= 0.06:
        wpadki.append(f"początek: dźwięk {d:.2f} s w {s:.2f} s przed pierwszym słowem")
    for (w1, _a1, b1), (w2, a2, _b2) in zip(slowa, slowa[1:]):
        if b1 is not None and a2 is not None and a2 - b1 >= 0.35:
            d, s = dzwieczne(b1 + 0.1, a2 - 0.1)
            if d >= 0.08:
                wpadki.append(f"wtrącenie: dźwięk {d:.2f} s w {s:.2f} s w przerwie między „{w1}” a „{w2}”")
    tekst_sl = _slowa_tekstu(tekst)
    import difflib
    sl = [re.sub(r"[^a-z0-9']", "", w.lower()) for w, *_ in slowa]
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, tekst_sl, sl).get_opcodes():
        if op == "insert" and all(len(w) <= 2 or w in ("uh", "um", "ah", "oh", "hm") for w in sl[j1:j2]):
            wpadki.append(f"wtrącenie: Whisper słyszy dodatkowe „{' '.join(sl[j1:j2])}” w {slowa[j1][1]:.2f} s")
    # pośpiech: sylaby na sekundę w oknach 5 słów (czas od początku 1. do końca 5. słowa)
    tempa = []
    for i in range(len(slowa) - 4):
        okno = slowa[i:i + 5]
        if okno[0][1] is None or okno[-1][2] is None:
            continue
        t = okno[-1][2] - okno[0][1]
        if t > 0.2:
            tempa.append((sum(sylaby(w) for w, *_ in okno) / t, okno[0][1], " ".join(w for w, *_ in okno)))
    if len(tempa) >= 2:
        med = float(np.median([r for r, *_ in tempa]))
        for r, t0, txt in tempa:
            if r > 1.45 * med and r > 6.2:
                wpadki.append(f"pośpiech: {r:.1f} syl./s (mediana {med:.1f}) w {t0:.2f} s: „{txt}”")
                break
    return wpadki


def main(argv):
    if argv and argv[0] == "--pliki":
        cele = [(Path(p), json.loads(Path(p).with_suffix(".json").read_text(encoding="utf-8")).get("spoken", "")
                 if Path(p).with_suffix(".json").exists() else "") for p in argv[1:]]
    else:
        kat = Path(argv[0])
        klucze = set(argv[1:])
        cele = []
        for js in sorted(kat.glob("*.json")):
            if klucze and js.stem not in klucze:
                continue
            m = json.loads(js.read_text(encoding="utf-8"))
            cele.append((kat / f"{js.stem}.wav", m.get("spoken") or m.get("text", "")))
    zle = 0
    for p, tekst in cele:
        w = ocen(p, tekst)
        zle += bool(w)
        print(f"{p.stem}: " + ("czysto" if not w else "; ".join(w)), flush=True)
    print(f"-- wpadki w {zle} z {len(cele)} kwestii")
    return 1 if zle else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
