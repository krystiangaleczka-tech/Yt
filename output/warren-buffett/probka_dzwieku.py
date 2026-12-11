"""Próbka dźwięku Buffetta do akceptacji reżysera: fragmenty filmu z obrazem i pełnym miksem (muzyka + efekty) oraz sam dźwięk.
Kopia output/bonnie-i-clyde/probka_dzwieku.py (gałąź bonnie-i-clyde) z fragmentami i brzmieniami Buffetta.

  python3 -I probka_dzwieku.py     → build/probka_dzwiek.mp4 (fragmenty z FRAGMENTY, 720p, 24 kl./s)
                                     build/probka_muzyka.wav (tematy po kolei), build/probka_efekty.wav (nowe efekty)
Najpierw efekty.py (dzwiek_en/muzyka.wav, efekty.wav). Klatki liczą się w kilku procesach (PROCESY, domyślnie 4); każdy pisze
swój kawałek mp4, potem ffmpeg skleja kawałki i podkłada dźwięk. Lektora nie ma (nagrywa go reżyser na PC) — muzyka
i efekty ściszają się tam, gdzie będzie mówił.
"""
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE / "build"
# (pierwsze ujęcie, ostatnie ujęcie) — przegląd brzmień: zapowiedź i giełda 2008, noc pod domem i śniadanie, dzieciństwo
# (podatki, flipper, Harvard), prezes Stanton i dłuto, ring z niedźwiedziem i koniec młyna, koniec filmu (śmierć, śnieżka, obrączki)
FRAGMENTY = [("zap_dom", "b_banki"), ("b_dom", "b_why"), ("podatki", "odrzucony"), ("stanton", "przejecie"), ("grizzly", "cola88"),
             ("smierc", "obraczki")]
MIKS = {"muzyka": 0.8, "efekty": 1.0}  # jak głośności ścieżek w Studio (studio_film.dzwiek)


def czytaj(path):
    with wave.open(str(path)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768, w.getframerate()


def zapisz(path, x, sr):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def _kawalek(arg):
    import render as R
    a, b, path = arg[:3]
    fps = R.FPS
    n = int(round((b - a) * fps))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}", "-r", str(fps),
                          "-i", "-", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(np.asarray(R.frame(a + f / fps).convert("RGB")).tobytes())
    p.stdin.close()
    p.wait()
    return path


KARTA = 1.2  # s: plansza przed każdym fragmentem próbki


def _karta(path, txt, fps):
    """Czarna plansza z opisem fragmentu (reżyser 19.11, „Bonnie and Clyde”: zlepek fragmentów bez plansz wyglądał jak jeden
    film, w którym „dwie historie nachodzą na siebie”)."""
    import render as R
    import zestaw_wb as Z
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (R.W, R.H), (12, 10, 10))
    d = ImageDraw.Draw(im)
    for i, (linia, rozm) in enumerate(txt):
        f = ImageFont.truetype(Z.FONT_PL, rozm, index=Z.PL_IDX)
        d.text((R.W / 2, R.H / 2 - 30 + 60 * i), linia, font=f, fill=(236, 220, 180), anchor="mm")
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{R.W}x{R.H}", "-r", str(fps),
                          "-i", "-", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    for _ in range(int(round(KARTA * fps))):
        p.stdin.write(np.asarray(im).tobytes())
    p.stdin.close()
    p.wait()


def film(fragmenty=FRAGMENTY, nazwa="probka_dzwiek"):
    import multiprocessing as mp
    import render as R
    OUT.mkdir(exist_ok=True)
    idx = {k: i for i, k in enumerate(R.KOL)}
    zakresy = [(R.SCENES[idx[a]][0], R.SCENES[idx[b]][1]) for a, b in fragmenty]
    kaw = []
    for z, (a, b) in enumerate(zakresy):
        krok = (b - a) / max(1, round((b - a) / 6.0))
        t = a
        while t < b - 1e-6:
            kaw.append((t, min(b, t + krok), OUT / f"_kaw_{z:02d}_{len(kaw):03d}.mp4", z))
            t += krok
    procs = int(os.environ.get("PROCESY", "4"))
    ctx = mp.get_context("fork")
    with ctx.Pool(procs) as pool:
        for i, p in enumerate(pool.imap(_kawalek, kaw)):
            print(f"\r{i + 1}/{len(kaw)}", end="", flush=True)
    print()
    karty = []
    for z, (a, b) in enumerate(fragmenty):
        i = idx[a]
        t0 = R.SCENES[i][0]
        kp = OUT / f"_karta_{z:02d}.mp4"
        _karta(kp, [(f"Fragment {z + 1} / {len(fragmenty)}", 44),
                    (f"akt {R.GRANICE[i]['akt']} · ujęcie {i + 1} „{a}”" + (f" … „{b}”" if b != a else "") + f" · {int(t0 // 60)}:{t0 % 60:04.1f} w filmie", 30)],
               R.FPS)
        karty.append(kp)
    lista = OUT / "_lista.txt"
    lista.write_text("".join(f"file '{karty[z].name}'\n" + "".join(f"file '{k[2].name}'\n" for k in kaw if k[3] == z)
                             for z in range(len(zakresy))))
    obraz = OUT / "_obraz.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(obraz)], check=True)
    zrodlo = Path(os.environ.get("DZWIEK_Z", HERE / "dzwiek_en"))
    mus, sr = czytaj(zrodlo / "muzyka.wav")
    fx, _ = czytaj(zrodlo / "efekty.wav")
    m = mus * MIKS["muzyka"] + fx * MIKS["efekty"]
    fps = R.FPS
    czesci = []
    for z, (a, b) in enumerate(zakresy):
        nkl = sum(int(round((k[1] - k[0]) * fps)) for k in kaw if k[3] == z)
        x = m[int(a * sr):int(a * sr) + int(nkl / fps * sr)]
        r = int(0.15 * sr)
        x = x.copy()
        x[:r] *= np.linspace(0, 1, r)
        x[-r:] *= np.linspace(1, 0, r)
        czesci.append(np.zeros(int(round(KARTA * fps)) * sr // fps))  # cisza pod planszą
        czesci.append(x)
    dzw = OUT / "_dzwiek.wav"
    zapisz(dzw, np.concatenate(czesci) * 0.95, sr)
    wynik = OUT / f"{nazwa}.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(obraz), "-i", str(dzw), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", str(wynik)], check=True)
    for k in kaw:
        k[2].unlink()
    for k in karty:
        k.unlink()
    for p in (lista, obraz, dzw):
        p.unlink()
    print(wynik)


def sam_dzwiek():
    """Tematy po kolei (po 9 s, w kolejności z filmu) i nowe efekty Buffetta."""
    import efekty as E
    sr = E.SR
    cisza = np.zeros(int(0.7 * sr))
    tematy = [("napiecie", {"bpm": (100, 120)}), ("rag", {"bpm": 140, "key": 60}), ("blues", {"bpm": 62}), ("folk", {"bpm": 100}),
              ("jarmark", {}), ("walc", {"bpm": 120, "key": 62}), ("praca", {}), ("lowca", {}), ("mrok", {}), ("kolysanka", {})]
    czesci = []
    for c, (st, o) in enumerate(tematy):
        fn, g = E.STYLE[st]
        P = E.Pasmo(9.0)
        fn(P, 9.0, np.random.default_rng(200 + c), o)
        x = P.x[:int(9.0 * sr)].copy()
        srodek = x[int(0.5 * sr):-int(0.6 * sr)]
        x *= 10 ** ((E.MUZYKA_DB + g) / 20) / (np.sqrt(np.mean(srodek ** 2)) + 1e-9)  # jak w filmie: tematy równo głośne
        x[-int(0.8 * sr):] *= np.linspace(1, 0, int(0.8 * sr))
        czesci += [x, cisza]
    zapisz(OUT / "probka_muzyka.wav", np.tanh(np.concatenate(czesci) * 1.2) * 0.9, sr)
    efekty = ["telefon", "otwieranie", "brzdek", "butelki", "monety", "alarm", "kreda", "pies", "pies_m", "ryk", "iskra", "buch", "flipper",
              "klucze", "pyk", "snieg", "dzwonek_ring", "dzwonek2", "trzask", "gwozdz", "fajerwerk", "stempel", "tab", "podpis", "zawieszka"]
    czesci = []
    for k in efekty:
        czesci += [E.KROTKIE[k](), cisza]
    for k, d in (("ticker", 2.5), ("krosna", 3.0), ("tasma", 3.0), ("czajnik", 2.0), ("pociag", 2.5), ("bulgot", 1.5), ("wozek", 2.0),
                 ("wozek_el", 2.0), ("rower", 2.0), ("osa", 3.0), ("zegar_szybko", 1.5), ("toczenie", 2.5)):
        czesci += [E.DLUGIE[k](d), cisza]
    zapisz(OUT / "probka_efekty.wav", np.tanh(np.concatenate(czesci) * 1.2) * 0.9, sr)
    print(OUT / "probka_muzyka.wav", OUT / "probka_efekty.wav")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    if sys.argv[1:2] == ["dzwiek"]:
        sam_dzwiek()
    else:
        sam_dzwiek()
        film()
