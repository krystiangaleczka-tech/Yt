"""Głos zastępczy do podglądu (Kokoro-82M, Apache-2.0, liczone lokalnie): NIE jest to lektor filmu.

Próbki głosu autora nie ma w repo, więc właściwe nagrania robi się u autora. Tu powstają pliki, dzięki którym ujęcia, muzyka i efekty
mają prawdziwe chwile słów: lektor_en/<klucz>.wav (zostaje poza GitHubem) i <klucz>.json. Potem: slowa_lektora.py.
Nagrania autora nadpisują te same pliki, a ujęcia dopasowują się same.

  <venv>/bin/python -I output/jobs-gates/lektor_zastepczy.py <katalog modeli kokoro> [klucz …]
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/jobs-gates/ujecia"))
from dane import LEKTOR, POWAGA, SLOWNIE, kwestia, ujecia  # noqa: E402

GLOS, TEMPO, TEMPO_POWAGA = "am_michael", 1.08, 0.98


def do_czytania(t):
    t = t.replace("$150 million", "one hundred and fifty million dollars")
    for a, b in SLOWNIE.items():
        if a not in ("TV", "PC", "NeXT"):
            t = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", b, t)
    return t.replace("NeXT", "Next")


def przytnij(x, sr, prog=0.012):
    i = np.where(np.abs(x) > prog)[0]
    if not len(i):
        return x
    return x[max(0, i[0] - int(0.02 * sr)):min(len(x), i[-1] + int(0.12 * sr))]


def wyrownaj(p, sr=24000):
    """Głośność jak w nagraniach autora (docos/lektor_studio.py: −16 LUFS, szczyt −2 dBTP), żeby miks nie zmienił się po podmianie."""
    tmp = p.with_suffix(".tmp.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(p), "-af", "acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80:makeup=1.5,loudnorm=I=-16:TP=-2",
                    "-ar", str(sr), "-ac", "1", "-c:a", "pcm_s16le", str(tmp)], check=True)
    tmp.replace(p)


def main(modele, only):
    from kokoro_onnx import Kokoro
    k = Kokoro(str(Path(modele) / "kokoro-v1.0.onnx"), str(Path(modele) / "voices-v1.0.bin"))
    LEKTOR.mkdir(exist_ok=True)
    suma = 0.0
    for u in ujecia():
        txt, klucz = kwestia(u[7]), u[2]
        if not txt or (only and klucz not in only):
            continue
        meta = LEKTOR / f"{klucz}.json"
        if not only and meta.exists() and (LEKTOR / f"{klucz}.wav").exists() and json.loads(meta.read_text(encoding="utf-8")).get("text") == txt:
            continue
        x, sr = k.create(do_czytania(txt), voice=GLOS, speed=TEMPO_POWAGA if klucz in POWAGA else TEMPO, lang="en-us")
        x = przytnij(np.asarray(x, dtype=np.float32), sr)
        sf.write(LEKTOR / f"{klucz}.wav", x, sr)
        wyrownaj(LEKTOR / f"{klucz}.wav", sr)
        meta.write_text(json.dumps({"text": txt, "duration": round(len(x) / sr, 3), "glos": "zastepczy (Kokoro)"}, ensure_ascii=False) + "\n", encoding="utf-8")
        suma += len(x) / sr
        print(f"{klucz:<16} {len(x) / sr:5.2f} s", flush=True)
    print(f"razem {suma:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1], set(sys.argv[2:]))
