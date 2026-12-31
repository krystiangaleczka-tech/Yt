"""Kontrola gotowych klipów (Wytyczne 1.35): akcja od pierwszej klatki, ruch przez całe ujęcie, 0,7 s po ostatnim zdarzeniu, długość i dźwięk, pary cięć.

python3 kontrola_ruchu.py [ujęcia]  → tabela i build/ciecia.png (ostatnia i pierwsza klatka przy każdym cięciu)
"""
import subprocess
import sys

import numpy as np
from PIL import Image

import film

W, H, FPS = 160, 90, 24
kl = [u[2] for u in film.dane.ujecia() if (film.BUD / f"{u[2]}.mov").exists() and (len(sys.argv) < 2 or u[2] in sys.argv[1:])]
zle, brzegi = 0, []


def klatki(k, w, h):
    p = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(film.BUD / f"{k}.mov"), "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, h, w, 3)


for k in kl:
    a = klatki(k, W, H).astype(np.int16)
    n = round(film.dane.CZAS[k] * FPS)
    d = (np.abs(np.diff(a, axis=0)).max(axis=3) > 30).mean(axis=(1, 2))
    od0 = (np.abs(a - a[0]).max(axis=3) > 30).mean(axis=(1, 2))
    start = int(np.argmax(od0 > 0.02)) / FPS if (od0 > 0.02).any() else 99
    postoj = max((len(s) for s in "".join("." if x < 0.0008 else "#" for x in d).split("#")), default=0) / FPS
    ost = (int(np.max(np.nonzero(d > 0.02)[0])) + 1) / FPS if (d > 0.02).any() else 0
    cw = [float(q.mean()) * 100 for q in np.array_split(d, 4)]
    snd = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(film.BUD / f"{k}.mov"), "-f", "s16le", "-ac", "1", "-"], capture_output=True, check=True).stdout, "<i2") / 32768
    bl = [x for x, w in (("inna liczba klatek", len(a) != n), ("start później niż 0,5 s", start > 0.5), ("bezruch ponad 1 s", postoj > 1.0), ("czarna klatka", a.mean(axis=(1, 2, 3)).min() < 12), ("cisza zamiast dźwięku", np.abs(snd).max() < 0.05)) if w]
    zle += len(bl)
    print(f"{k:11s} {len(a) / FPS:5.2f} s  pierwsza zmiana {start:.2f}  najdłuższy bezruch {postoj:.2f}  duży ruch do {ost:.2f}  ćwiartki {' '.join(f'{x:.1f}' for x in cw)}  szczyt dźwięku {np.abs(snd).max():.2f}  {'BŁĄD: ' + ', '.join(bl) if bl else 'ok'}")
    b = klatki(k, 800, 450)
    brzegi.append((b[0], b[-1]))
if len(kl) > 1:
    A = Image.new("RGB", (1600, 456 * (len(kl) - 1)), (255, 255, 255))
    for i in range(len(kl) - 1):
        A.paste(Image.fromarray(brzegi[i][1]), (0, 456 * i))
        A.paste(Image.fromarray(brzegi[i + 1][0]), (800, 456 * i))
    A.save(film.HERE / "build/ciecia.png")
print("błędów", zle)
sys.exit(bool(zle))
