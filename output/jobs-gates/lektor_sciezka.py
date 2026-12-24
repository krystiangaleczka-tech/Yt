"""Jedna ścieżka lektora na cały film z nagrań lektor_en/*.wav → dzwiek_en/lektor_tymczasowy.m4a.

Nagrania kwestii zostają poza repo, a ta ścieżka pozwala posłuchać filmu w Studio, zanim autor nagra swój głos
(studio_film.py lektor bierze ją tylko wtedy, gdy nie ma plików wav). To głos TYMCZASOWY (Kokoro), nie lektor filmu.
"""
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "docs/filmy/jobs-gates/ujecia")]
from dane import HAK, LEKTOR, kwestia, okno_kwestii, ujecia  # noqa: E402
from muzyka import SR, WYNIK, zapisz  # noqa: E402


def main():
    U = ujecia()
    buf, t = np.zeros((round(sum(u[5] for u in U) * SR), 2), np.float32), 0.0
    for u in U:
        if kwestia(u[7]):
            with wave.open(str(LEKTOR / f"{u[2]}.wav")) as w:
                x, sr = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768, w.getframerate()
            x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
            i = max(0, round((t + okno_kwestii(u[7], u[2] in HAK)[0]) * SR))
            x = x[:len(buf) - i]
            buf[i:i + len(x)] += x[:, None]
        t += u[5]
    zapisz(buf, WYNIK / "lektor_tymczasowy.m4a", 96)
    print(f"lektor_tymczasowy.m4a: {len(buf) / SR:.2f} s")


if __name__ == "__main__":
    main()
