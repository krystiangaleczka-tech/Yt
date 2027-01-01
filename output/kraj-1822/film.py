"""Składanie ujęć filmu „Kraj 1822”.

python3 film.py arkusz budzisz [czasy]   → build/arkusz_budzisz.png     (Q=0.5 szkic, Q=1.5 pełny)
python3 film.py klip budzisz stawka …    → build/ujecia/<ujęcie>.mp4 z efektami
python3 film.py dokoncz budzisz …        → to samo po przerwaniu: rysuje tylko brakujące kawałki
python3 film.py dzwiek stawka …          → sam dźwięk, obraz zostaje
python3 film.py zloz zap_idea budzisz …  → build/film_dotad.mp4 (kolejność z rozpiski, wyrównana głośność)
Ujęcia: moduły u_*.py ze słownikiem UJECIA = {klucz: (klatka(t), dzwiek(Slad))}; długości z docs/filmy/kraj-1822/ujecia/dane.py.
"""
import importlib
import math
import os
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/kraj-1822/ujecia"))
import dane  # noqa: E402
import wspolne as C  # noqa: E402

# długość, na którą rozpisano zdarzenia ujęcia; czas z rozpiski jest krótszy, więc całe ujęcie gra odrobinę szybciej
DL = dict(budzisz=8.7, stawka=11.0, pytanie=7.5, glupcy=8.3, krol=9.1, dzungla=4.3, przewodnik=9.7, szewc=10.6)
DL = {**dane.CZAS, **DL}  # ujęcia 10–28 rozpisane od razu na długość z rozpiski
TEMPO = lambda k: DL[k] / dane.CZAS[k]
UJ, BUD = {}, HERE / "build" / "ujecia"
EFEKTY = -3.57  # stałe wzmocnienie efektów (dB): zmiana efektów w jednym ujęciu nie rusza głośności pozostałych
for m in sorted(HERE.glob("u_*.py")):
    UJ.update(importlib.import_module(m.stem).UJECIA)

import dzwiek_01  # noqa: E402
import ujecie_01  # noqa: E402


UJ["zap_idea"] = (ujecie_01.klatka, dzwiek_01.dz_zap_idea)

# ujęcia, które są fragmentem dłuższej sceny (podział kwestii: dane.CZESCI): ujęcie: (scena, od, do) w czasie rozpisanym sceny
WYCINEK = dict(przewodnik=("przewodnik", 0, 2.31), opera=("przewodnik", 4.80, 9.70), szewc=("szewc", 0, 2.69), ambasada=("szewc", 4.20, 10.60), drozej=("drozej", 0, 2.58), zamiana=("zamiana", 0, 6.33), zloto=("zamiana", 7.98, 9.10),
               macgregor=("macgregor", 0, 1.95), kapelusz=("macgregor", 3.06, 9.70), czekaja=("czekaja", 0, 4.35), swiece=("czekaja", 5.70, 10.20), bronia=("bronia", 0, 2.40), portret=("bronia", 4.10, 9.10), paryz=("paryz", 1.62, 8.70),
               urzednik=("urzednik", 0, 1.70), pieczatka=("urzednik", 3.50, 8.70), odpowiedz=("odpowiedz", 0, 7.20), dziura=("odpowiedz", 9.60, 12.40), ofiary=("ofiary", 1.20, 8.80))


class SladOd:
    """Ścieżka sceny widziana od chwili `od`: dźwięki sprzed cięcia grają dalej od środka, a te po końcu wypadają."""

    def __init__(self, S, od):
        self.S, self.od, self.T = S, od, S.T + od

    def dodaj(self, s, t, g=1.0, x=400):
        u = max(0, t) - self.od
        (self.S.dodaj if u >= 0 else self.S.uciete)(s, u, g, x)


def _wytnij(scena, od):
    kl, dz = scena
    return lambda t: kl(t + od), lambda S: dz(SladOd(S, od))


_sceny = dict(UJ)
for k, (z_, od, do) in WYCINEK.items():
    UJ[k], DL[k] = _wytnij(_sceny[z_], od), do - od


def _licz(z):
    getattr(importlib.import_module(z[0]), z[1])(*z[2])


def _sucho(zad):
    C.SUCHO = []
    for k, t in zad:
        UJ[k][0](t * TEMPO(k))
    lista, C.SUCHO = list(dict.fromkeys(C.SUCHO)), None
    return lista


def rozgrzej(p, zad):
    """Próba na sucho: zbiera arkusze potrzebne w tych chwilach, potem rysuje je równolegle."""
    n = max(1, math.ceil(len(zad) / 24))
    lista = [a for q in p.map(_sucho, [zad[i:i + n] for i in range(0, len(zad), n)], 1) for a in q]
    p.map(_licz, list(dict.fromkeys(lista)), 1)


def _mala(a):
    return UJ[a[0]][0](a[1] * TEMPO(a[0])).resize((640, 360), C.Image.LANCZOS)


def _czesc(a):
    k, i, f0, f1 = a
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{C.OW}x{C.OH}", "-r", str(C.FPS), "-i", "-", "-threads", "1", "-c:v", "libx264", "-crf", "16",
                          "-preset", "fast", "-pix_fmt", "yuv420p", str(BUD / f"{k}_{i:02d}.mp4")], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(UJ[k][0](f / C.FPS * TEMPO(k)).tobytes())
    p.stdin.close()
    return p.wait()


def klatek(plik):
    """Liczba klatek w narysowanym kawałku; 0, gdy pliku nie ma albo jest urwany."""
    w = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(plik)], capture_output=True, text=True).stdout.strip(" ,\n")
    return int(w) if w.isdigit() else 0


def zmontuj(k):
    """Dźwięk ujęcia i sklejenie narysowanych kawałków; gdy kawałków już nie ma, podmienia sam dźwięk w gotowym klipie."""
    import dzwieki
    import nagrania
    import wzory
    nagrania.zaplanuj(UJ, {u[2]: round(dane.CZAS[u[2]] * C.FPS) / C.FPS for u in dane.ujecia()}, TEMPO)
    S = dzwieki.Slad(round(dane.CZAS[k] * C.FPS) / C.FPS, TEMPO(k), k)
    UJ[k][1](S)
    nagrania.dodatki(S, wzory.fale(3.0), wzory.stuk(170, 0.14))
    S.zapisz(BUD / f"{k}.wav")
    cz, wy = sorted(BUD.glob(f"{k}_[0-9][0-9].mp4")), BUD / f"{k}.mov"
    if cz:
        (BUD / f"{k}.txt").write_text("".join(f"file '{c.name}'\n" for c in cz))
        we = ["-f", "concat", "-safe", "0", "-i", str(BUD / f"{k}.txt")]
    else:
        stary = wy.rename(BUD / f"{k}_stary.mov")
        we = ["-i", str(stary)]
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *we, "-i", str(BUD / f"{k}.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", str(wy)], check=True)
    for c in cz or [stary]:
        c.unlink()


if __name__ == "__main__":
    co, arg = sys.argv[1], sys.argv[2:]
    BUD.mkdir(parents=True, exist_ok=True)
    if co == "arkusz":
        k, T = arg[0], dane.CZAS[arg[0]]
        ts = [float(x) for x in arg[1:]] or [0.02 + (T - 0.06) * i / 15 for i in range(16)]
        with Pool(4) as p:
            rozgrzej(p, [(k, t) for t in ts])
            ims = p.map(_mala, [(k, t) for t in ts], 1)
        a = C.Image.new("RGB", (2560, 360 * math.ceil(len(ts) / 4)))
        for i, (t, im) in enumerate(zip(ts, ims)):
            C.ImageDraw.Draw(im).text((6, 4), f"{t:.2f}", fill=(255, 255, 0))
            a.paste(im, (640 * (i % 4), 360 * (i // 4)))
        a.save(HERE / "build" / f"arkusz_{k}.png")
    elif co in ("klip", "dokoncz"):
        with Pool(4) as p:
            zad = []
            for k in arg:
                n = round(dane.CZAS[k] * C.FPS)
                kr = max(1, math.ceil(n / 12))
                zad += [(k, i, f, min(n, f + kr)) for i, f in enumerate(range(0, n, kr))]
            if co == "dokoncz":  # po przerwaniu: tylko kawałki, których nie ma albo mają za mało klatek
                zad = [z for z in zad if klatek(BUD / f"{z[0]}_{z[1]:02d}.mp4") != z[3] - z[2]]
                print("do narysowania:", " ".join(f"{z[0]}_{z[1]:02d}" for z in zad), flush=True)
            rozgrzej(p, [(k, f / C.FPS) for k, _, f0, f1 in zad for f in range(f0, f1)])
            assert not any(p.map(_czesc, zad, 1))
        for k in arg:
            zmontuj(k)
    elif co == "dzwiek":
        for k in arg:
            zmontuj(k)
    else:
        kl = [u[2] for u in dane.ujecia() if u[2] in arg or not arg and (BUD / f"{u[2]}.mov").exists()]
        (BUD / "film.txt").write_text("".join(f"file '{k}.mov'\n" for k in kl))
        wy = "film_dotad.mp4"
        caly, muz = len(kl) == len(dane.CZAS), HERE / "build/muzyka.wav"
        if caly and muz.exists():  # cały film: efekty z klipów + muzyka (muzyka.py), razem −16 LUFS
            import muzyka as M
            from orkiestra import wczytaj
            e = C.np.concatenate([wczytaj(BUD / f"{k}.wav")[0] for k in kl])
            m = wczytaj(muz)[0]
            n = min(len(e), len(m))
            e, m = e[:n], m[:n]
            e = M.ogranicz(e * 10 ** (EFEKTY / 20), 0.5)[0]  # najgłośniejsze stuki nie przykrywają muzyki
            import glos
            z_glosem = not glos.brakuje() and not os.environ.get("BEZ_GLOSU")
            if z_glosem:  # lektor nagrany: głos na osi, tło ciszej pod nim
                x, rap = glos.miks(e, m)
                print(rap)
            else:
                x = e + m
            x, _ = M.ogranicz(x * 10 ** ((-16 - M.lufs(M.waga_k(x))) / 20), 0.84)
            M.tabela(x, "muzyka z efektami")
            miks = HERE / "build" / ("miks_lektor.wav" if z_glosem else "miks.wav")
            M.zapisz(x, miks)
            wy = "film_z_lektorem.mp4" if z_glosem else wy
            dz = ["-i", str(miks), "-map", "0:v", "-map", "1:a"]
        else:
            dz = ["-af", "loudnorm=I=-18:TP=-1.5:LRA=11", "-ar", "48000"]
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(BUD / "film.txt"), *dz, "-c:v", "copy", "-c:a", "aac", "-b:a", "224k",
                        "-movflags", "+faststart", str(HERE / "build" / wy)], check=True)
        print(kl)
