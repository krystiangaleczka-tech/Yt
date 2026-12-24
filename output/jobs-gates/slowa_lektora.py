r"""Chwile słów lektora z nagrań (faster-whisper small, znaczniki słów) + kontrola zgodności z rozpiską.

Rysunek (miejsca/wspolne.py), efekty i muzyka (lektor.sl) stawiają zdarzenia na słowach kwestii: bez nagrania z tempa
rozpiski, z nagraniem — z <klucz>.slowa.json, który pisze ten skrypt ({"text", "slowa": [{"w", "a", "b"}]}, sekundy
od początku pliku kwestii). Przy okazji porównuje to, co słychać, z tekstem (liczby pomijane, bo Whisper pisze je
cyframi albo słowami) i wypisuje kwestie poniżej PROG — takie nagrywa się ponownie innym ziarnem.

  HF_HUB_OFFLINE=1 .venv-align/bin/python -I output/jobs-gates/slowa_lektora.py [klucz …]   (WHISPER=<katalog modelu> — model z dysku)
"""
import difflib
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/jobs-gates/ujecia"))
from dane import LEKTOR, kwestia, slowa_kwestii, ujecia  # noqa: E402

PROG = 0.85


def _n(s):
    return re.sub(r"[^a-z']", "", s.lower())


def _slowa_bez_liczb(t):
    """Słowa bez liczb i kwot (Whisper pisze je cyframi albo słowami — tu się ich nie porównuje), małe litery."""
    return re.findall(r"[a-z']+", re.sub(r"\S*\d\S*", " ", t.lower().replace("-", " ")))


def zgodnosc(tekst, slyszane):
    return difflib.SequenceMatcher(a=_slowa_bez_liczb(tekst), b=_slowa_bez_liczb(slyszane), autojunk=False).ratio()


def main(only):
    import soundfile as sf
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    model = WhisperModel(os.environ.get("WHISPER", "small"), device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("WATKI", "4")))
    slabe, n = [], 0
    for u in ujecia():
        txt, klucz = kwestia(u[7]), u[2]
        wav = LEKTOR / f"{klucz}.wav"
        if (LEKTOR / f"{klucz}.czysty.wav").exists() and "cenzura" in json.loads((LEKTOR / f"{klucz}.json").read_text(encoding="utf-8")):
            wav = LEKTOR / f"{klucz}.czysty.wav"  # kwestia z piknięciem (cenzura.py): czasy słów z czystej kopii
        if not txt or (only and klucz not in only) or not wav.exists():
            continue
        x, sr = sf.read(str(wav), dtype="float32")  # czytane wprost: nowsze PyAV nie zna argumentu, którego używa faster-whisper
        x = resample_poly(x if x.ndim == 1 else x.mean(axis=1), 16000, sr).astype("float32")
        segs, _ = model.transcribe(x, language="en", word_timestamps=True, beam_size=5)  # bez podpowiedzi tekstu: kontrola ma słyszeć błędy
        slowa = [{"w": w.word.strip(), "a": round(w.start, 3), "b": round(w.end, 3)} for s in segs for w in s.words]
        slyszane = " ".join(w["w"] for w in slowa)
        z = zgodnosc(txt, slyszane)
        (LEKTOR / f"{klucz}.slowa.json").write_text(json.dumps(
            {"text": txt, "slowa": slowa, "whisper": slyszane, "zgodnosc": round(z, 3)}, ensure_ascii=False, indent=1) + "\n",
            encoding="utf-8")
        n += 1
        if z < PROG:
            slabe.append((z, klucz, txt, slyszane))
        print(f"{klucz:<22} {z:.2f}  {slyszane[:90]}", flush=True)
    print(f"\n{n} kwestii, chwile słów zapisane w {LEKTOR.name}/*.slowa.json")
    for z, k, t, s in sorted(slabe):
        print(f"SŁABA {z:.2f} {k}\n   tekst:   {t}\n   słychać: {s}")
    return 1 if slabe else 0


if __name__ == "__main__":
    sys.exit(main(set(sys.argv[1:])))
