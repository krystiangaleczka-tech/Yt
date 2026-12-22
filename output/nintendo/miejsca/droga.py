"""Miejsce: pusta jesienna droga we mgle, październik 1997 (PLAN_MIEJSC: droga, plener, jedno ujęcie). SCENA POWAŻNA.

Bez ludzi, bez aut, bez śladu wypadku: mgła, asfalt, jeden rdzawy liść. Kamera stoi.
Ujęcie: yo_droga (PO).
"""
import math
import random

import numpy as np
from PIL import Image

from papier import Sprite

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "droga"
PLENER = True
MGLA = (206, 210, 212)
Y_H = 418  # horyzont
RDZA = (186, 84, 40)


@KL.klocek
def asfalt(seed=8201):
    """Droga w głąb (1500 × 330): asfalt zwęża się do punktu na horyzoncie, przerywana linia, blade pobocza, trawa."""
    trawa, as_ = (138, 134, 112), (104, 108, 114)
    parts = [(KL.R(0, 0, 1500, 330), trawa, dict(kind="gladki", cien=0, contrast=0.8)), (KL.P([(700, 0), (800, 0), (1330, 330), (170, 330)]), (176, 174, 166), dict(edge=1)), (KL.P([(708, 0), (792, 0), (1270, 330), (230, 330)]), as_, dict(edge=0, kind="gladki"))]
    for a, b in ((0.10, 0.17), (0.24, 0.35), (0.45, 0.60), (0.74, 0.95)):
        ya, yb = 330 * a, 330 * b
        parts.append((KL.P([(750 - 2 - 9 * a, ya), (750 + 2 + 9 * a, ya), (750 + 2 + 9 * b, yb), (750 - 2 - 9 * b, yb)]), (226, 224, 212), dict(cien=0, edge=0)))
    return KL.sklej(1500, 330, parts, seed)


@KL.klocek
def barierka(seed=8203):
    """Barierka przy drodze w perspektywie (620 × 210): maleje w głąb ku prawej."""
    k = (178, 182, 186)
    parts = [(KL.P([(0, 40), (612, 6), (612, 14), (0, 84)]), k, dict(edge=2, shade=0.2)), (KL.P([(0, 58), (612, 9), (612, 11), (0, 66)]), KL.sh(k, 0.75), dict(cien=0))]
    for i, u_ in enumerate((0.04, 0.30, 0.52, 0.70, 0.84, 0.94)):
        x, g = 612 * u_, 1 - 0.86 * u_
        parts.append((KL.R(x, 84 - 68 * u_, x + 16 * g, 84 - 68 * u_ + 118 * g), KL.sh(k, 0.7), dict(edge=1)))
    return KL.sklej(620, 210, parts, seed)


@KL.klocek
def galaz(seed=8205):
    """Prawie naga gałąź z lewego górnego rogu (560 × 260): ostatnie rdzawe liście; ten, który spadnie, rysuje się osobno."""
    k = (74, 60, 54)
    parts = [(KL.L([(0, 30), (170, 70), (330, 96), (470, 150), (548, 170)], 13), k, dict(edge=2)), (KL.L([(170, 70), (270, 30), (360, 26)], 8), k, dict(edge=1)), (KL.L([(330, 96), (390, 170), (440, 216)], 7), k, dict(edge=1)), (KL.L([(240, 84), (270, 150)], 5), k, dict(edge=1))]
    for x, y, r_, c in ((362, 34, 1, 0.95), (276, 158, 1, 0.85), (446, 224, 1, 1.05), (120, 74, 0, 0.8), (400, 122, 0, 1.0)):
        parts.append((KL.P([(x, y - 4), (x + 15, y + 8), (x + 11, y + 26), (x, y + 38), (x - 11, y + 26), (x - 15, y + 8)]), KL.sh(RDZA, c), dict(edge=1, kind="lisc")))
    return KL.sklej(560, 270, parts, seed)


@KL.klocek
def lisc(seed=8207):
    """Rdzawy liść klonu (90 × 96) z ogonkiem i żyłkami."""
    gw = []
    for i in range(14):
        a = math.pi * 2 * i / 14 - math.pi / 2
        r_ = (42, 25)[i % 2] * (1.0 if i not in (7,) else 0.6)
        gw.append((45 + r_ * math.cos(a), 44 + r_ * math.sin(a)))
    im = KL.sklej(90, 98, [(KL.L([(45, 46), (47, 95)], 4), KL.sh(RDZA, 0.6)), (KL.P(gw), RDZA, dict(edge=2, kind="lisc", shade=0.16))], seed)
    return KL.warstwa(im, lambda d: [d.line([(45, 60), (45 + 30 * math.cos(a), 44 + 30 * math.sin(a))], fill=KL.sh(RDZA, 0.62) + (220,), width=2) for a in (-math.pi / 2, -2.4, -0.75, -3.3, 0.16)])


@KL.klocek
def klab_mgly(seed=8209, w=600, h=240, k=(214, 218, 220)):
    """Kłąb mgły: miękka plama papierowej barwy, nieregularna, bez krawędzi (przykrywa, nie świeci)."""
    r = random.Random(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.zeros((h, w), np.float32)
    for _ in range(9):
        cx, cy, rx, ry = r.uniform(0.28, 0.72) * w, r.uniform(0.4, 0.6) * h, r.uniform(0.12, 0.24) * w, r.uniform(0.14, 0.24) * h
        a += r.uniform(0.35, 0.6) * np.exp(-((xx - cx) / rx) ** 2 - ((yy - cy) / ry) ** 2)
    brzeg = np.clip(np.minimum(xx, w - 1 - xx) / (0.18 * w), 0, 1) * np.clip(np.minimum(yy, h - 1 - yy) / (0.22 * h), 0, 1)
    a = (1 - np.exp(-1.6 * a)) * brzeg * brzeg * (3 - 2 * brzeg)
    im = np.zeros((h, w, 4), np.uint8)
    im[..., :3] = k
    im[..., 3] = (255 * a).astype(np.uint8)
    return Image.fromarray(im)


@KL.klocek
def zaslona_mgly(seed=8210, h=260, k=(196, 202, 207)):
    """Pas mgły nad ziemią na całą szerokość: gęsty w środku, zanika w górę i w dół."""
    y = np.linspace(-1, 1, h)[:, None]
    a = np.repeat(np.exp(-(y * 2.1) ** 2) * np.clip((1 - np.abs(y)) * 5, 0, 1), 600, axis=1)
    im = np.zeros((h, 600, 4), np.uint8)
    im[..., :3] = k
    im[..., 3] = (255 * a).astype(np.uint8)
    return Image.fromarray(im)


@KL.klocek
def drzewo_jesien(seed=8221, h=480):
    """Prawie nagie drzewo (360 × 480): gałęzie rozwidlają się po trzy razy; bez liści, szarobrązowe."""
    r, parts, k = random.Random(seed), [], (96, 90, 88)

    def rosnie(x, y, kat, dl, gr, n):
        x1, y1 = x + dl * math.sin(kat), y - dl * math.cos(kat)
        parts.append((KL.L([(x, y), ((x + x1) / 2 + r.uniform(-5, 5), (y + y1) / 2), (x1, y1)], max(2.0, gr)), KL.sh(k, r.uniform(0.9, 1.1)), dict(edge=1 if gr > 6 else 0, cien=0.2)))
        if n:
            for s_ in (-1, 1) if n < 4 else (-1, 0.1, 1):
                rosnie(x1, y1, kat + s_ * r.uniform(0.28, 0.58), dl * r.uniform(0.62, 0.78), gr * 0.62, n - 1)
    rosnie(180, h - 2, r.uniform(-0.05, 0.05), 150, 19, 5)
    return KL.sklej(360, h, parts, seed)


@KL.klocek
def wzgorza(seed=8212):
    """Dwa pasma niskich wzgórz (1500 × 200), blade, bez jasnego rantu: na szarym niebie rant był białym łukiem przez cały kadr."""
    im = KL.sklej(1500, 200, [(KL.M(KL.E(260, 190, 420, 130), KL.E(900, 200, 520, 160), KL.E(1400, 200, 300, 110)), (178, 184, 188), dict(edge=0, cien=0, kind="gladki")), (KL.M(KL.E(80, 210, 380, 100), KL.E(640, 214, 460, 96), KL.E(1230, 214, 420, 120)), (160, 164, 164), dict(edge=0, cien=0, kind="gladki"))], seed)
    return im


_MGLA = {}


def miekki(nazwa, im):
    """Sprite z miękką przezroczystością, bez papierowego rantu (mgła nie jest wycinanką)."""
    if nazwa not in _MGLA:
        s = Sprite(im, nazwa, rim=0, clean=False, crop=False, pad=0)
        # tryb „RGBa” (alfa już wymnożona): PIL nie mnoży jej drugi raz, więc na rzadkiej mgle nie wychodzą warstwice
        m = [Image.frombytes("RGBa", s.mips[0].size, s.mips[0].tobytes())]
        while min(m[-1].size) > 40:
            m.append(m[-1].reduce(2))
        s.mips = m
        _MGLA[nazwa] = s
    return _MGLA[nazwa]


def mgla(st, t, x, y, p, w, h, a, nr=0):
    """Kłąb mgły w (x, y): szerokość, wysokość, gęstość 0..1."""
    if a > 0.004:
        st.put(miekki(f"kłąb mgły {nr % 4}", klab_mgly(seed=8209 + nr % 4)), x, y, p, w=w, anchor=(0.5, 0.5), sy=h / (w * 0.4), alpha=min(1.0, a), shadow=None)


def scena(st, w, t):
    W.niebo(st, "szary", seed=8211, tint=(1.14, 1.12, 1.10), chmury=False)
    st.put(KL.spr("wzgórza we mgle", wzgorza(), rim=0, crop=False, pad=0), 640, Y_H + 24, 0.40, w=1900, anchor=(0.5, 1.0), shadow=None, alpha=0.5, blur=5)
    # drzewa rzedną w mgle: im dalej, tym bledsze i mniejsze
    for i, (x, h_, p, j) in enumerate(((578, 130, 0.46, 0.30), (712, 140, 0.46, 0.30), (486, 210, 0.50, 0.46), (812, 224, 0.50, 0.46), (346, 330, 0.56, 0.68), (962, 350, 0.56, 0.68), (110, 520, 0.63, 0.95), (1206, 540, 0.63, 0.95))):
        yb = Y_H + 20 + (p - 0.46) * 560
        st.put(KL.spr(f"drzewo {i % 4}", drzewo_jesien(seed=8221 + i % 4)), x, yb, p, h=h_, anchor=(0.5, 1.0), alpha=j, sx=-1 if i % 2 else 1, shadow=None)
    st.put(KL.spr("droga", asfalt(), rim=0, crop=False, pad=0), 640, Y_H, 0.645, w=1900, anchor=(0.5, 0.0), shadow=None)
    W.deko(st, "barierka", barierka(), 90, 540, h=176, p=0.70, anchor=(0.5, 0.5), napisy=False)
    st.put(miekki("pas mgły", zaslona_mgly()), 640, Y_H + 6, 0.65, w=2600, sy=0.24, anchor=(0.5, 0.5), shadow=None, alpha=0.92)


def s_yo_droga(st, w, t, T):
    """PO, kamera stoi, scena poważna: mgła sunie nad pustą drogą; na „October” jeden liść odrywa się od gałęzi; na „fifty-six” kładzie się na
    asfalcie; potem mgła powoli go zakrywa. Żadnych ludzi, żadnych aut."""
    t_o, t_p = sl("yo_droga", "October"), sl("yo_droga", "fifty")
    A.kadr(st, t, T, "PO", na=(640, 392), ruch_="stoi", seed=581)
    W.zbliz(st, 1.12)
    scena(st, w, t)
    # mgła: gęsta ława odsłania drogę w pierwszej sekundzie, potem pasma suną w prawo
    law = math.exp(-1.5 * t)
    for j in range(3):
        mgla(st, t, 300 + 420 * j + 1500 * (1 - law), 400 + 90 * (j % 2), 0.86, 1500, 760, 1.0 * law, j)
    for i in range(6):
        v = 34 + 13 * i
        x = (-500 + 430 * i + v * t * 1.6 + 140 * math.sin(i * 2.1)) % 2500 - 600
        mgla(st, t, x, 430 + 34 * i, 0.60 + 0.045 * i, 900 + 120 * i, 190 + 30 * i, 0.62 - 0.05 * i, i)
    # gałąź i liść
    kol = 1.2 * math.sin(t * 1.1) + 0.5 * math.sin(t * 2.7)
    st.put(KL.spr("gałąź", galaz()), -40, 60, 0.84, w=560, anchor=(0.0, 0.1), rot=kol, shadow=(3, 5, 8, 0.3))
    X0, Y0 = 494 + 4 * kol, 234 + 8 * kol
    XL, YL = 792, 616
    if t < t_o:
        W.rzecz(st, t, "liść", lisc(), X0, Y0, 46, 0.841, anchor=(0.5, 0.95), rot=180 + 9 * math.sin(t * 3.1) + 5 * math.sin(t * 7) * A.okno(t, t_o - 0.8, t_o))
    else:
        q = min(1.0, (t - t_o) / (t_p + 0.1 - t_o))
        x = X0 + (XL - X0) * q + 92 * math.sin(q * 9.0) * (1 - q)
        y = Y0 + 20 + (YL - Y0 - 20) * (q ** 1.12) - 20 * math.sin(q * 18.0) * (1 - q)
        rot = 180 + 70 * math.sin(q * 9.0 + 0.6) * (1 - q) + 128 * q
        pl = A.gladko(A.okno(q, 0.86, 1.0))
        W.rzecz(st, t, "liść", lisc(), x, y, 52, 0.842 if q < 1 else 0.72, anchor=(0.5, 0.5), rot=rot, sy=1 - 0.52 * pl)
        # na końcu mgła przychodzi nisko, od lewej, i kładzie się na liściu
        if q >= 1:
            z = A.gladko(A.okno(t, t_p + 0.45, T - 0.1))
            mgla(st, t, 180 + 590 * z, YL + 2, 0.846, 1100, 260, 0.95 * z, 1)
            mgla(st, t, 60 + 760 * z, YL - 24, 0.847, 1400, 330, 0.7 * z, 2)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.97, 1.0, 1.03))
