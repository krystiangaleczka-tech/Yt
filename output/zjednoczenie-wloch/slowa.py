"""Znaczniki słów nagrań lektora (Whisper small, word_timestamps): lektor_en/<klucz>.slowa.json = [[słowo, początek, koniec], …]
w sekundach od początku pliku. Z nich render i ujęcia biorą chwile wydarzeń (scena_bd.sl) i granice napisów.

  HF_HUB_OFFLINE=1 .venv-align/bin/python -I output/zjednoczenie-wloch/slowa.py [klucz …]   (z głównego katalogu repozytorium)
Plik powstaje od nowa, gdy nagranie jest nowsze od znaczników.
"""
import json
import sys
from pathlib import Path

LEKTOR = Path(__file__).resolve().parent / "lektor_en"


def main(only):
    from faster_whisper import WhisperModel
    model = None
    for wav in sorted(LEKTOR.glob("*.wav")):
        klucz = wav.stem
        out = LEKTOR / f"{klucz}.slowa.json"
        if only and klucz not in only:
            continue
        if out.exists() and out.stat().st_mtime >= wav.stat().st_mtime:
            continue
        model = model or WhisperModel("small", device="cpu", compute_type="int8")
        segs, _ = model.transcribe(str(wav), language="en", word_timestamps=True)
        words = [[w.word.strip(), round(w.start, 3), round(w.end, 3)] for s in segs for w in s.words]
        out.write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
        print(klucz, " ".join(w[0] for w in words))


if __name__ == "__main__":
    main(set(sys.argv[1:]))
