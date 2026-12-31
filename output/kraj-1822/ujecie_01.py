"""Kraj 1822, ujęcie 1 (zap_idea, otwarcie filmu, 7,0 s, 1920 × 1080): stoisko COUNTRY FOR SALE i mapa z dziurą.

Kwestia (lektor nagrywany osobno, nie wypalony): „People check the small lies. The big ones, they pay for.”
Elementy: bohater szarpie sznurek, mapa Poyais rozwija się z wałka · na „small lies” klient w cylindrze sprawdza lupą cenę 1 ACRE 2s 3d ·
na „pay” wszyscy, ten z lupą też, podnoszą dziesięciofuntówki · pałac odkleja się i zawisa na jednym rogu: w mapie dziura, za nią dżungla, liście,
ślepia, dźwięk cykad · bohater patrzy na dziurę, potem w kamerę · łapie pałac i zatrzaskuje go krzywo z powrotem, cykady milkną ·
nikt nic nie zauważył, pieniądze dalej w górze, tylko komar uciekł i siada na cylindrze.
Zmyślone: stoisko, pokaz i gag. Prawdziwe: cena 2s 3d za akr, pałac i St Joseph z przewodnika.

python3 ujecie_01.py arkusz [czasy] | klatka 4.2 | klip     (Q=0.75 szkic, Q=1.5 pełny)
"""
import math
import random
import subprocess
import sys
from pathlib import Path

import rysunki_kraj as D
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
from rysunki_kraj import R
from silnik import BAZA, FPS, H, INK, Q, W, Kamera, back, cien, clamp, drga, ease, klad, lerp, lokiec, obrys, pr, szum, tor, wej, wyh
from wspolne import rampa, reka_ik

HERE = Path(__file__).resolve().parent
BUD = HERE / "build"
T = 7.0
OW, OH, SK = int(W * Q), int(H * Q), R.SK
SZARP, ROZW, LUPA, PLACI, ODKL, CHLAST, SIADA = (0.04, 0.36), 0.36, (0.82, 1.12), 2.95, 3.46, 5.06, 6.02
KWESTIE = [(0.20, 2.02, "People check the small lies."), (2.14, 4.05, "The big ones, they pay for.")]
# ---------- geometria (jednostki sceny) ----------
HX, HY, LADA_Y = 118, 448, 806
SPOCZYNEK_L = (HX - 134, 930)  # lewa dłoń za ladą, łokieć na zewnątrz
MX, MY = 688, 248  # środek wałka mapy
PX, PY = MX - 350 + D.PAL[0], MY - 50 + D.PAL[1]  # środek pałacu i dziury
ZX, ZY = PX + D.ZAWIAS[0], PY + D.ZAWIAS[1]
DL = 460  # ile mapy wychodzi z wałka
BARK_L, BARK_P = (150, 366), (290, 366)
LU, LF = R.L.LU * SK, R.L.LF * SK
KL = [("pan0", -300, 0.10, 1), ("dama0", -96, 0.00, 1), ("pan1", 326, 0.05, -1), ("dama1", 560, 0.16, 1), ("pan2", 796, 0.30, 1), ("pan3", 1142, 0.12, -1)]
KY = 1240
CENA = (962, 704)


def kamera(t):
    # kamera jak we wzorze reżysera (31.12.2026: „za zbyt stateczny”): stoi, potem szybko skacze do tego, o czym mówi kwestia
    from ruch import SPOKOJ, kam_tor
    x, y, z = kam_tor(t, [(0, (300, 520, 1.42)), (SZARP[1] - 0.06, (306, 540, 1.46)), (SZARP[1] + 0.16, (410, 556, 0.98), wyh), (0.84, (404, 556, 0.98)), (1.04, (908, 688, 2.10), wyh), (2.34, (916, 692, 2.22)), (2.54, (430, 552, 0.99), wyh), (PLACI, (430, 552, 0.99)),
                      (PLACI + 0.12, (430, 556, 1.07), wyh), (3.56, (430, 552, 1.04)), (3.78, (PX + 118, PY + 16, 2.05), wyh), (4.18, (PX + 112, PY + 18, 2.16)), (4.34, (176, 360, 1.96), wyh), (4.62, (176, 360, 2.02)), (4.80, (372, 466, 1.20), wyh), (CHLAST, (380, 480, 1.16), wej),
                      (5.50, (404, 548, 0.99)), (6.16, (404, 548, 0.99)), (6.40, (262, 500, 1.36), wyh), (T, (258, 500, 1.42))])
    ws = 4 * math.exp(-8 * (t - 0.40)) * (t > 0.40) + 9 * math.exp(-8 * (t - CHLAST)) * (t > CHLAST)
    return Kamera(x, y, z, SPOKOJ * ws * math.sin(t * 71), SPOKOJ * ws * math.cos(t * 57))


# ---------- mapa i pałac ----------
def rozwiniecie(t):
    """1 = mapa rozwinięta do końca."""
    return tor(t, [(SZARP[0], 0.10), (ROZW, 1.03, wej)]) if t < ROZW else 1 + 0.03 * math.exp(-6 * (t - ROZW)) * math.cos((t - ROZW) * 26)


def kat_palacu(t):
    """Obrót pałacu wokół prawego dolnego rogu: 0 na miejscu, −130 wisi do góry nogami."""
    if t < 3.86:
        return tor(t, [(ODKL - 0.30, 0), (ODKL - 0.12, -7), (ODKL, -10), (3.80, -152, wej)]) if t < 3.80 else -152
    if t < 4.84:
        return -130 - 22 * math.exp(-4.2 * (t - 3.86)) * math.cos((t - 3.86) * 13)
    return tor(t, [(4.84, kat_palacu(4.8399)), (CHLAST, 9, wej), (CHLAST + 0.10, 3), (CHLAST + 0.24, 6), (T, 6)])


# ---------- bohater ----------
def stan(t):
    dy = tor(t, [(0, -26), (SZARP[1], 22, wej), (0.62, 0, back), (3.60, 0), (3.70, -20, wyh), (3.96, 0), (4.56, 0), (4.80, 16), (CHLAST, -10, wej), (5.34, 0, back), (T, 0)])
    sq = tor(t, [(0, 0.05), (SZARP[1], -0.07, wej), (0.66, 0, back), (3.60, 0), (3.70, 0.06, wyh), (3.98, 0), (4.56, 0), (4.80, -0.05), (CHLAST, 0.05, wej), (5.34, 0, back), (T, 0)]) + 0.007 * math.sin(t * 1.9)
    lean = tor(t, [(0, -3), (SZARP[1], 5, wej), (0.7, 0), (3.60, 0), (3.72, -5, wyh), (4.10, -2), (4.56, -2), (4.80, 5), (CHLAST, 6), (5.4, 2), (T, 2)])
    grot = tor(t, [(0, -4), (0.4, 6), (0.8, -2), (2.0, 3), (2.9, -3), (3.60, 2), (3.70, 10, wyh), (4.12, 9), (4.26, -3), (4.60, -3), (4.84, 8), (CHLAST, -6, wej), (5.4, -3), (T, 2)]) + 1.1 * szum(t, 3, 1.3)
    mrug = any(a <= t < a + 0.125 for a in (0.98, 2.34, 4.40, 6.62))
    if t < 0.66:
        mina, wz = "radosc", (0, 0)
    elif t < 3.02:
        mina, wz = "neutral", ((5, 3) if t < 2.1 else (0, 4))
    elif t < 3.60:
        mina, wz = "radosc", (0, 0)
    elif t < 4.16:
        mina, wz = "zdziwienie", (6, 0)
    elif t < 4.62:
        mina, wz = "neutral", (0.01, 0)  # sucha pauza: patrzy w kamerę
    elif t < CHLAST:
        mina, wz = "neutral", (5, 4)
    elif t < 6.40:
        mina, wz = "radosc", (0, 0)
    else:
        mina, wz = "neutral", (0.01, 0)
    if mina == "radosc":
        mrug = False
    return dy, sq, lean, grot, mina, wz, mrug


def na_kadr(u, v, st):
    dy, sq, lean = st[:3]
    x, y = (u - 220) * SK * (1 - 0.7 * sq), (v - 580) * SK * (1 + sq)
    r = math.radians(lean)
    return HX + x * math.cos(r) - y * math.sin(r), HY + (580 - 211) * SK + dy + x * math.sin(r) + y * math.cos(r)


def cel(t):
    """Prawa dłoń: sznurek → pokazuje mapę → cofa się na widok dziury → łapie wiszący pałac i zatrzaskuje."""
    pok = (352 + 5 * szum(t, 8, 1.1), 548 + 7 * math.sin(t * 4.6))
    zostaje = (462, 486)
    return tor(t, [(0, (352, 350)), (SZARP[1], (424, 736), wej), (0.50, (424, 736)), (0.86, pok, back), (3.58, pok), (3.72, (322, 560), wyh), (4.58, (322, 566)), (4.82, (548, 742)), (4.96, (420, 590), wej), (CHLAST, zostaje, wyh), (T, zostaje)])


def bohater(can, t, v, kam, st):
    dy, sq, lean, grot, mina, wz, mrug = st
    sx, sy = 1 - 0.7 * sq, 1 + sq
    w = Image.new("RGBA", can.size, (0, 0, 0, 0))
    pas, bl, bp = na_kadr(220, 580, st), na_kadr(*BARK_L, st), na_kadr(*BARK_P, st)
    klad(w, R.bohater("tulow"), *pas, kam, 1, lean, sx, sy)
    lok, dlon, kr, kp = reka_ik("bohater", bp, cel(t), LU, LF, 1)
    ll, _, klr, klp = reka_ik("bohater", bl, SPOCZYNEK_L, LU, LF, -1)
    klad(w, R.bohater("ramie"), *bl, kam, 1, klr, -1)
    klad(w, R.bohater("przed", "piesc"), *ll, kam, 1, klp, -1)
    klad(w, R.bohater("ramie"), *bp, kam, 1, kr)
    klad(w, R.bohater("kaptur"), *pas, kam, 1, lean, sx, sy)
    klad(w, R.bohater("glowa", mina, wz, mrug, False), *na_kadr(220, 283, st), kam, 1, lean + grot, 1 - 0.5 * sq, 1 + 0.9 * sq)
    can.alpha_composite(cien(obrys(w, 2.5 * Q, v), (9 * Q, 13 * Q), 9 * Q, 0.40))
    w = Image.new("RGBA", can.size, (0, 0, 0, 0))
    klad(w, R.bohater("przed", "piesc"), *lok, kam, 1, kp)
    m = Image.new("L", can.size, 255)
    X, Y = kam.pkt(*lok)
    r = 62 * Q * kam.zp(1)
    ImageDraw.Draw(m).ellipse([X - r, Y - r, X + r, Y + r], fill=0)
    can.alpha_composite(cien(obrys(w, 2.5 * Q, v, maska=m.filter(ImageFilter.GaussianBlur(9 * Q))), (6 * Q, 9 * Q), 6 * Q, 0.34))


# ---------- warstwy ----------
def sznur(can, kam, a, b, gr=3.4, kol=(228, 206, 160), par=1.0, ugiecie=0.0):
    p = [kam.pkt(lerp(a[0], b[0], j / 12) + ugiecie * math.sin(math.pi * j / 12), lerp(a[1], b[1], j / 12), par) for j in range(13)]
    d = ImageDraw.Draw(can)
    d.line(p, fill=INK + (255,), width=round((gr + 3.4) * Q * 0.8), joint="curve")
    d.line(p, fill=kol + (255,), width=max(1, round(gr * Q * 0.8)), joint="curve")


DOMY = [(1, -470, 0.74), (0, -262, 0.60), (3, -96, 1.0), (2, 116, 0.90), (1, 330, 0.94), (0, 540, 0.9), (3, 760, 0.86), (2, 1230, 0.94), (1, 1430, 1.0)]


def tlo(can, t, kam):
    can.paste(R.tlo_papier((116, 92, 128), 11).crop((60, 60, 60 + OW, 60 + OH)), (0, 0))
    klad(can, D.katedra(), -236, 900, kam, 0.42, 0, 1.12, 1.12)
    for i, (v, x, s) in enumerate(DOMY):
        klad(can, D.dom(v), x, 900, kam, 0.58, 0, s, s)
    for i, (x, y, od) in enumerate(((-430, 440, 0.0), (62, 300, 0.45), (1240, 330, 0.7))):  # dym z kominów
        for j in range(3):
            u = (t * 0.22 + od + j / 3) % 1
            klad(can, D.dym((i + j) % 2), x + 60 * u + 8 * math.sin(t * 1.4 + j), y - 150 * u, kam, 0.58, 14 * u, 0.4 + 0.7 * u, 0.4 + 0.7 * u, 0.85 * math.sin(math.pi * u))
    klad(can, D.latarnia(), 1196, 900, kam, 0.8, 0, 1 + 0.004 * math.sin(t * 19), 1)


def mapa(can, t, v, kam):
    k = rozwiniecie(t)
    dol = -(1 - k) * DL
    if t > ODKL - 0.3:  # za dziurą: dżungla, ślepia
        klad(can, D.dzungla(), PX, PY, kam, 0.92, 1.2 * math.sin(t * 1.7), 0.74, 0.76)
        for x, y, s, a, b in ((-34, 52, 0.8, 3.94, 9), (62, 18, 0.55, 4.18, 9)):
            o = clamp((t - a) / 0.06) * (0.08 if 4.52 < t < 4.60 else 1)
            if o > 0:
                klad(can, D.oczy(), PX + x, PY + y, kam, 0.96, 0, s, s * o)
    w = Image.new("RGBA", can.size, (0, 0, 0, 0))
    kol = 0.7 * math.sin(t * 1.3) + drga(t, ROZW, 1.6, 2.2, 3) + drga(t, CHLAST, 2.2, 3.4, 4)
    klad(w, D.mapa(), MX, MY + dol, kam, 1, 0)
    if t > 3.72:  # liście wychylają się z dziury
        sc = 1 - 0.5 * pr(t, CHLAST - 0.04, 0.06)
        for i, (x, y, rot, s, od) in enumerate(((-66, 74, 172, 0.92, 0.0), (-30, -40, 226, 0.70, 0.07), (62, 66, 26, 0.60, 0.12), (20, 84, 96, 0.55, 0.16))):
            q = back(pr(t, 3.74 + od, 0.30), 2.6) * s * (sc if i else 1)
            klad(w, D.lisc(i % 3), PX + x, PY + y, kam, 1.02, rot + 5 * math.sin(t * 3.1 + i * 1.7) + drga(t, CHLAST, 16, 5, 4), q, q)
    klad(w, D.palac()[v], ZX, ZY + dol, kam, 1.01, kat_palacu(t))
    Y = int(kam.pkt(MX, MY)[1])
    w.paste((0, 0, 0, 0), (0, 0, OW, max(0, Y)))  # wszystko powyżej wałka jest jeszcze zwinięte
    can.alpha_composite(w)
    rog = (352, MY + dol + 452)
    if t < 0.50:
        sznur(can, kam, rog, lokiec(na_kadr(*BARK_P, stan(t)), cel(t), LU, LF, 1)[1])
    else:
        sznur(can, kam, rog, (rog[0] + drga(t, 0.5, 40, 1.6, 2) + 3 * math.sin(t * 2), rog[1] + 46))
    if k > 0.5:
        klad(can, D.cena(), CENA[0], CENA[1] + dol, kam, 1.02, kol * 4 + 5 * drga(t, 1.0, 1, 2, 2))
    klad(can, D.walek(), MX, MY, kam, 1.01)


def stoisko(can, t, v, kam):
    for x in (-46, 1092):
        klad(can, D.slup(), x, 130, kam, 1)
    fal = 1 + 0.02 * math.sin(t * 2.2)
    klad(can, D.markiza(), 523, 178, kam, 1.03, 0, 1, fal)
    r = 0.8 * math.sin(t * 1.6) + drga(t, 0.36, 3, 2.2, 2.4) + drga(t, CHLAST, 4, 2.6, 2.6)
    klad(can, D.szyld()[v], 560, 114, kam, 1.05, r)


def klienci(can, t, v, kam):
    for i, (kto, x, od, str_) in enumerate(KL):
        a = PLACI + od
        kup = pr(t, a, 0.16)
        y = KY - 22 * drga(t, a, 1, 2.4, 3.6) - 10 * kup + 5 * math.sin(t * 2.3 + i * 1.9)
        rot = 1.6 * szum(t, 20 + i, 0.9) + (2.4 * math.sin((t - a) * 7 + i) * math.exp(-0.9 * (t - a)) if t > a else 0)
        sq = 0.05 * drga(t, a, 1, 2.6, 4)
        if kto == "pan2":  # sprawdza cenę lupą, na „pay” ją chowa
            rot += tor(t, [(0.6, 0), (1.05, 5), (2.3, 5), (2.7, 0)])
        r = math.radians(rot)
        ox, oy = 88 * str_, -226
        bark = (x + ox * math.cos(r) - oy * math.sin(r), y + ox * math.sin(r) + oy * math.cos(r))
        if kup > 0:
            kr = lerp(70 * str_, (6 + 3 * (i % 2)) * str_, back(kup, 2.4)) + 5 * math.sin((t - a) * 8 + i * 2)
            klad(can, D.reka(kto, "banknot")[v], *bark, kam, 1.12, kr, 1.12, 1.12 * lerp(0.7, 1, kup))
        elif kto == "pan2" and t > 0.55:
            s = tor(t, [(0.55, (930, 960)), (LUPA[0], (946, 800)), (LUPA[1], (CENA[0], CENA[1] + 48), back), (2.30, (CENA[0] + 4, CENA[1] + 48)), (2.62, (936, 980), wej)])
            s = (s[0] + 5 * szum(t, 41, 2), s[1] + 4 * szum(t, 42, 2))
            f = (s[0] + 4, s[1] + 172)
            d = math.hypot(f[0] - bark[0], f[1] - bark[1])
            klad(can, D.reka(kto, "")[v], *bark, kam, 1.12, math.degrees(math.atan2(f[0] - bark[0], bark[1] - f[1])), 1.05, d / 274)
            klad(can, D.lupa(LUPA[1] - 0.10 < t < 2.36), *s, kam, 1.06, 3 * szum(t, 43, 1.5))
        klad(can, D.klient(kto)[v], x, y, kam, 1.12, rot, 1 - sq, 1 + sq)


KOMAR = [(3.98, PX + 10, PY + 10), (4.24, 640, 400), (4.52, 500, 350), (4.80, 650, 300), (5.10, 800, 420), (5.40, 640, 560), (5.72, 470, 640), (SIADA, 330, 742)]


def komar(t):
    if t < KOMAR[0][0]:
        return None
    if t >= SIADA:
        return 330, 742 + 5 * math.sin(t * 2.3 + 2 * 1.9), 1
    i = max(j for j, q in enumerate(KOMAR) if q[0] <= t)
    a, b, c, d = KOMAR[max(0, i - 1)], KOMAR[i], KOMAR[i + 1], KOMAR[min(len(KOMAR) - 1, i + 2)]
    u = (t - b[0]) / (c[0] - b[0])
    f = lambda j: 0.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3)
    return f(1) + 7 * math.sin(t * 31), f(2) + 6 * math.cos(t * 27), 1 if c[1] > b[1] else -1


_win = None


def winieta():
    global _win
    if _win is None:
        import numpy as np
        y, x = np.mgrid[0:OH, 0:OW]
        r = np.hypot((x / OW - 0.5) * 1.05, (y / OH - 0.5) * 0.95)
        _win = Image.new("RGBA", (OW, OH), (26, 14, 34, 0))
        _win.putalpha(Image.fromarray((np.clip((r - 0.34) / 0.42, 0, 1) ** 1.6 * 150).astype(np.uint8)))
    return _win


def klatka(t):
    v = int(t * 8 + 1e-6) % 3
    kam = kamera(t)
    can = Image.new("RGBA", (OW, OH), (116, 92, 128, 255))
    tlo(can, t, kam)
    mapa(can, t, v, kam)
    stoisko(can, t, v, kam)
    can.alpha_composite(winieta())
    bohater(can, t, v, kam, stan(t))
    klad(can, D.lada(), 400, LADA_Y, kam, 1)
    klienci(can, t, v, kam)
    k = komar(t)
    if k:
        klad(can, D.komar(int(t * 24) % 2 if t < SIADA else 1), k[0], k[1], kam, 1.12, 0, k[2] * 1.25, 1.25)
    rampa(can, kam)
    im = ImageEnhance.Color(can.convert("RGB")).enhance(1.14)
    from ruch import smuga
    return smuga(im, kamera(t - 1 / FPS), kam) if t > 0.05 else im


# ---------- uruchamianie ----------
def _licz(z):
    if z[0] in ("bohater", "tlo_papier"):
        getattr(R, z[0])(*z[1])
    else:
        getattr(D, z[0])(*z[1])


def rozgrzej(p):
    zad = [("tlo_papier", ((116, 92, 128), 11)), ("bohater", ("tulow",)), ("bohater", ("kaptur",)), ("bohater", ("ramie",)), ("bohater", ("przed", "piesc"))]
    zad += [("bohater", g) for g in {("glowa",) + stan(i / FPS)[4:7] + (False,) for i in range(int(T * FPS))}]
    zad += [(f, ()) for f in ("katedra", "latarnia", "lada", "slup", "markiza", "szyld", "mapa", "walek", "palac", "cena", "dzungla", "oczy", "rampa")]
    zad += [(f, (j,)) for f, n in (("dom", 4), ("dym", 2), ("lisc", 3), ("komar", 2)) for j in range(n)] + [("lupa", (b,)) for b in (True, False)]
    zad += [("klient", (k,)) for k in D.PLASZCZE] + [("reka", (k, "banknot")) for k in D.PLASZCZE] + [("reka", ("pan2", ""))]
    p.map(_licz, zad, 1)


def _czesc(arg):
    i, n = arg
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-threads", "1", "-c:v", "libx264", "-crf", "16",
                          "-preset", "fast", "-pix_fmt", "yuv420p", str(BUD / f"cz{i}.mp4")], stdin=subprocess.PIPE)
    for f in range(i * n, min((i + 1) * n, int(T * FPS))):
        p.stdin.write(klatka(f / FPS).tobytes())
    p.stdin.close()
    return p.wait()


def _mala(t):
    return klatka(t).resize((640, 360), Image.LANCZOS)


if __name__ == "__main__":
    from multiprocessing import Pool
    co = sys.argv[1] if len(sys.argv) > 1 else "arkusz"
    BUD.mkdir(exist_ok=True)
    with Pool(4) as p:
        rozgrzej(p)
        if co == "klatka":
            for t, im in zip(sys.argv[2:], p.map(klatka, [float(x) for x in sys.argv[2:]], 1)):
                im.save(BUD / f"klatka_{t}.png")
        elif co == "arkusz":
            ts = [float(x) for x in sys.argv[2:]] or [0.02 + i * 0.35 for i in range(20)]
            a = Image.new("RGB", (640 * 4, 360 * math.ceil(len(ts) / 4)))
            for i, (t, im) in enumerate(zip(ts, p.map(_mala, ts, 1))):
                ImageDraw.Draw(im).text((6, 4), f"{t:.2f}", fill=(255, 255, 0))
                a.paste(im, (640 * (i % 4), 360 * (i // 4)))
            a.save(BUD / "arkusz.png")
        else:
            n = math.ceil(int(T * FPS) / 8)
            assert not any(p.map(_czesc, [(i, n) for i in range(8)], 1))
            (BUD / "lista.txt").write_text("".join(f"file 'cz{i}.mp4'\n" for i in range(8)))
            import dzwiek_01
            dzwiek_01.zapisz(BUD / "efekty.wav")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(BUD / "lista.txt"), "-i", str(BUD / "efekty.wav"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(BUD / "ujecie_01.mp4")], check=True)
