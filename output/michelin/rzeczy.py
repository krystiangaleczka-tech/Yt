"""Rekwizyty filmu o Brasie wspólne dla wielu miejsc: gwiazdy, opony, przewodnik, koperta, talerze, garnki, auta, krowa, drogowskazy.

Każdy klocek zwraca obraz (RGBA) z pamięci arkuszy; miejsca kładą go przez W.rzecz, W.na_meblu, W.w_dloni albo W.deko.
Bez znaków przewodnika: gwiazda jest zwykła, pięcioramienna, książka zielona, opona bez napisów (KARTA → granice filmu).
"""
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pracownia"))
import klocki as KL  # noqa: E402
from klocki import E, L, M, P, R, klocek, mix, sh, sklej, warstwa  # noqa: E402

KL.ustaw(HERE / "build" / "klocki", "mi")

ZLOTO, GUMA, ZIELEN, KREM = (226, 178, 82), (44, 42, 44), (52, 88, 70), (242, 232, 208)
MIEDZ, STAL, DREWNO = (184, 108, 58), (150, 156, 162), (128, 90, 58)
TUSZ = (52, 42, 36)
G = dict(kind="gladki")


def pts_gwiazdy(cx, cy, r, k=0.46, obrot=-90.0):
    return [(cx + (r if i % 2 == 0 else r * k) * math.cos(math.radians(obrot + 36 * i)),
             cy + (r if i % 2 == 0 else r * k) * math.sin(math.radians(obrot + 36 * i))) for i in range(10)]


@klocek
def gwiazda(d=200, kolor=ZLOTO, seed=11):
    """Gwiazda pięcioramienna składana z papieru: dziesięć ścianek na przemian jasnych i ciemnych (zagięcia origami)."""
    r = d / 2 - 4
    pts = pts_gwiazdy(d / 2, d / 2 + d * 0.03, r)
    parts = [(P(pts), kolor, dict(edge=3))]
    for i in range(10):
        parts.append((P([(d / 2, d / 2 + d * 0.03), pts[i], pts[(i + 1) % 10]]), sh(kolor, 1.1 if i % 2 else 0.86), dict(cien=0.0, rough=0.6, contrast=0.9)))
    parts.append((E(d / 2, d * 0.115, d * 0.022, d * 0.022), sh(kolor, 0.45), dict(cien=0.0)))
    return sklej(d, d, parts, seed)


@klocek
def opona(d=240, felga="szprychy", kolor=GUMA, zuzycie=0.0, piasta=(196, 160, 96), seed=21):
    """Opona z boku. felga: szprychy (drewniane, ok. 1900) | stal (dziś) | pusta (otwór: huśtawka, rama lustra) | pelna (stolik, podkładka).
    zuzycie 0..1 — bieżnik ścina się i guma chudnie."""
    c, r = d / 2, d / 2 - 3
    parts = []
    n = max(18, int(d / 9))
    for i in range(n):  # klocki bieżnika na obwodzie
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.62) / n
        rr = r - r * 0.05 * zuzycie
        parts.append((P([(c + rr * math.cos(a0), c + rr * math.sin(a0)), (c + rr * math.cos(a1), c + rr * math.sin(a1)),
                         (c + rr * 0.9 * math.cos(a1), c + rr * 0.9 * math.sin(a1)), (c + rr * 0.9 * math.cos(a0), c + rr * 0.9 * math.sin(a0))]), sh(kolor, 1.05), dict(cien=0.0, rough=0.7)))
    wewn = 0.62 + 0.26 * zuzycie
    parts += [(E(c, c, r * 0.95, r * 0.95), kolor, dict(edge=0, contrast=1.0)), (E(c, c, r * 0.86, r * 0.86), sh(kolor, 1.35), dict(cien=0.3)),
              (E(c, c, r * 0.8, r * 0.8), sh(kolor, 1.12), dict(cien=0.3)), (E(c, c, r * (wewn + 0.05), r * (wewn + 0.05)), sh(kolor, 1.5), dict(cien=0.3))]
    if felga == "szprychy":
        parts += [(E(c, c, r * wewn, r * wewn), piasta, dict(edge=1))]
    elif felga == "stal":
        parts += [(E(c, c, r * wewn, r * wewn), (176, 180, 184), dict(edge=1, **G)), (E(c, c, r * wewn * 0.84, r * wewn * 0.84), (132, 138, 144), dict(edge=1))]
        for i in range(5):
            a = 2 * math.pi * i / 5 - math.pi / 2
            parts.append((L([(c, c), (c + r * wewn * 0.8 * math.cos(a), c + r * wewn * 0.8 * math.sin(a))], r * 0.16), (190, 194, 198), dict(edge=1)))
        parts.append((E(c, c, r * 0.15, r * 0.15), (110, 116, 122), dict(edge=1)))
    elif felga == "pelna":
        parts += [(E(c, c, r * wewn, r * wewn), (150, 112, 74), dict(edge=1)), (E(c, c, r * wewn * 0.7, r * wewn * 0.7), (164, 124, 84), dict(edge=1, cien=0.25))]
    im = sklej(d, d, parts, seed)
    if felga in ("szprychy", "pusta"):  # otwór w środku
        a = np.asarray(im.getchannel("A")).copy()
        yy, xx = np.mgrid[0:d, 0:d]
        a[(xx - c) ** 2 + (yy - c) ** 2 < (r * wewn * (0.88 if felga == "szprychy" else 1.0)) ** 2] = 0
        im.putalpha(Image.fromarray(a))
    if felga == "szprychy":
        sz = [(L([(c + r * 0.1 * math.cos(2 * math.pi * i / 10), c + r * 0.1 * math.sin(2 * math.pi * i / 10)),
                  (c + r * wewn * 0.95 * math.cos(2 * math.pi * i / 10), c + r * wewn * 0.95 * math.sin(2 * math.pi * i / 10))], r * 0.075), piasta, dict(edge=1)) for i in range(10)]
        sz += [(E(c, c, r * 0.17, r * 0.17), sh(piasta, 0.8), dict(edge=1)), (E(c, c, r * 0.07, r * 0.07), sh(piasta, 0.5))]
        im.alpha_composite(sklej(d, d, sz, seed + 3))
    return im


@klocek
def opona_lezy(w=260, h=96, kolor=GUMA, otwor=True, siedzisko=None, seed=23):
    """Opona leżąca płasko, widziana z boku i trochę z góry: taboret, kwietnik, donica, stos."""
    e = h * 0.2
    parts = [(M(R(4, e, w - 4, h - e), E(w / 2, h - e, w / 2 - 4, e - 2)), kolor, dict(shade=0.2))]
    n = max(10, int(w / 16))
    for i in range(n):  # bieżnik: ukośne klocki na boku walca (gęściej przy krawędziach)
        u0, u1 = [w / 2 - (w / 2 - 6) * math.cos(math.pi * k / n) for k in (i + 0.12, i + 0.8)]
        y0, y1 = e * 1.35, h - e * 1.2
        ug = e * 0.9 * math.sin(math.pi * (i + 0.5) / n)
        parts += [(P([(u0, y0 + ug * 0.9), (u1, y0 + ug * 0.9), (u1 + 3, (y0 + y1) / 2 + ug - 3), (u0 + 3, (y0 + y1) / 2 + ug - 3)]), sh(kolor, 1.45), dict(cien=0.25, rough=0.7)),
                  (P([(u0 + 3, (y0 + y1) / 2 + ug + 3), (u1 + 3, (y0 + y1) / 2 + ug + 3), (u1, y1 + ug * 0.9), (u0, y1 + ug * 0.9)]), sh(kolor, 1.3), dict(cien=0.25, rough=0.7))]
    parts += [(E(w / 2, e, w / 2 - 4, e - 2), sh(kolor, 1.6), dict(cien=0.3)), (E(w / 2, e, w / 2 - 16, e * 0.78), sh(kolor, 1.25), dict(cien=0.2))]
    if siedzisko:
        parts.append((E(w / 2, e * 0.9, w * 0.36, e * 0.66), siedzisko, dict(edge=1)))
    elif otwor:
        parts.append((E(w / 2, e * 1.05, w * 0.27, e * 0.5), (20, 18, 20), dict(cien=0.0)))
    return sklej(w, h, parts, seed)


@klocek
def ksiazka(w=120, h=170, gr=18, kolor=ZIELEN, tytul="GUIDE", rok="", kartki=(238, 226, 196), seed=31):
    """Zamknięty przewodnik stojący przodem: okładka, grzbiet z lewej, kartki z prawej i u góry; tytuł na kremowej etykiecie."""
    parts = [(P([(gr, 6), (w - 2, 2), (w - 2, h - 8), (gr, h - 4)]), kartki, dict(edge=1)), (P([(2, 8), (gr + 4, 10), (gr + 4, h - 2), (2, h - 6)]), sh(kolor, 0.72), dict(edge=1)),
             (P([(gr, 10), (w - 10, 8), (w - 10, h - 2), (gr, h - 2)]), kolor, dict(edge=2, shade=0.12))]
    if tytul:
        parts.append((R(gr + (w - gr) * 0.1, h * 0.2, w - 10 - (w - gr) * 0.1, h * (0.56 if rok else 0.46)), KREM, dict(edge=1, cien=0.3, **G)))
    parts.append((R(gr + (w - gr) * 0.1, h * 0.8, w - 10 - (w - gr) * 0.1, h * 0.825), sh(kolor, 1.5), dict(cien=0.1)))
    im = sklej(w, h, parts, seed)

    def rys(d):
        cx = (gr + w - 10) / 2
        if tytul:
            KL.napis(d, (cx, h * (0.33 if not rok else 0.31)), tytul, (w - gr) * 0.72 / max(3.4, len(tytul) * 0.68), TUSZ, waga=900)
        if rok:
            KL.napis(d, (cx, h * 0.46), rok, (w - gr) * 0.2, (170, 70, 50), waga=900)
    return warstwa(im, rys)


@klocek
def ksiazka_grzbiet(w=34, h=170, kolor=ZIELEN, rok="1935", seed=33):
    """Rocznik na półce: sam grzbiet z rokiem na etykiecie (czytany z góry na dół)."""
    im = sklej(w, h, [(R(0, 0, w, h), kolor, dict(edge=1, shade=0.2)), (R(2, 14, w - 2, 20), sh(kolor, 1.6), dict(cien=0.1)), (R(2, h - 24, w - 2, h - 18), sh(kolor, 1.6), dict(cien=0.1)),
                      (R(4, h * 0.28, w - 4, h * 0.66), KREM, dict(cien=0.2, **G))], seed)
    if rok:
        t = Image.new("RGBA", (int(h * 0.38), w - 6), (0, 0, 0, 0))
        KL.napis(ImageDraw.Draw(t), (t.size[0] / 2, t.size[1] / 2), rok, min(w * 0.62, h * 0.13), TUSZ, waga=900)
        t = t.rotate(-90, expand=True)
        im.alpha_composite(t, (int((w - t.size[0]) / 2), int(h * 0.47 - t.size[1] / 2)))
    return im


@klocek
def ksiazka_otwarta(w=420, h=150, kolor=ZIELEN, linie=True, mapka=False, seed=35):
    """Otwarta książka leżąca na stole, widziana trochę z góry: dwie wybrzuszone strony i grzbiet w środku."""
    parts = [(P([(6, h * 0.3), (w / 2, h * 0.36), (w - 6, h * 0.3), (w - 2, h - 4), (w / 2, h - 2), (2, h - 4)]), kolor, dict(edge=1)),
             (P([(16, h * 0.18), (w * 0.3, h * 0.06), (w / 2, h * 0.2), (w / 2, h * 0.92), (w * 0.28, h * 0.8), (10, h * 0.88)]), KREM, dict(edge=1, shade=0.08)),
             (P([(w - 16, h * 0.18), (w * 0.7, h * 0.06), (w / 2, h * 0.2), (w / 2, h * 0.92), (w * 0.72, h * 0.8), (w - 10, h * 0.88)]), sh(KREM, 0.97), dict(edge=1, shade=0.08))]
    im = sklej(w, h, parts, seed)

    def rys(d):
        if linie:
            for s in (0, 1):
                for i in range(5):
                    y = h * (0.3 + 0.11 * i)
                    x0, x1 = (w * 0.08, w * 0.44) if s == 0 else (w * 0.56, w * 0.92)
                    if not (mapka and s == 1):
                        d.line([(x0, y), ((x0 + x1) / 2, y - h * 0.045), (x1, y + h * 0.03)], fill=(120, 108, 92, 190), width=3)
        if mapka:
            d.line([(w * 0.58, h * 0.75), (w * 0.66, h * 0.4), (w * 0.76, h * 0.6), (w * 0.88, h * 0.28)], fill=(178, 60, 44, 230), width=4)
    return warstwa(im, rys)


@klocek
def kartka(w=150, h=200, linie=(), kolor=(246, 240, 224), pasy=0, rozdarta=None, seed=37):
    """Kartka z napisami: linie — [(tekst, y w ułamku, wielkość px, barwa, waga)]; pasy — tyle szarych wierszy „druku”;
    rozdarta: "lewa" | "dol" — poszarpany brzeg po wyrwaniu."""
    r = random.Random(seed)
    if rozdarta == "lewa":
        pts = [(2 + r.uniform(0, 9), h * i / 14) for i in range(15)] + [(w - 2, h - 2), (w - 2, 2)]
    elif rozdarta == "dol":
        pts = [(2, 2), (w - 2, 2)] + [(w - (w - 4) * i / 14, h - 3 - r.uniform(0, 10)) for i in range(15)]
    else:
        pts = [(2, 2), (w - 2, 3), (w - 3, h - 2), (3, h - 3)]
    im = sklej(w, h, [(P(pts), kolor, dict(edge=1, contrast=0.5, **G))], seed)

    def rys(d):
        for i in range(pasy):
            y = h * (0.38 + 0.52 * i / max(1, pasy))
            d.rectangle([w * 0.14, y, w * (0.86 if i % 3 else 0.7), y + max(2, h * 0.018)], fill=(140, 130, 116, 170))
        for txt, fy, sz, kol, waga in linie:
            KL.napis(d, (w / 2, h * fy), txt, sz, kol, waga=waga)
    return warstwa(im, rys)


@klocek
def koperta(w=330, h=210, otwarta=False, adres=("TIRE COMPANY",), kolor=(236, 222, 190), seed=41):
    """Koperta z papieru pakowego z adresem (motyw przewodni). otwarta — klapka odchylona do góry."""
    gora = h * 0.42 if otwarta else 0
    H = int(h + gora)
    parts = []
    if otwarta:
        parts.append((P([(6, gora + 4), (w / 2, 4), (w - 6, gora + 4)]), sh(kolor, 0.84), dict(edge=2)))
    parts.append((R(2, gora, w - 2, H - 2), kolor, dict(edge=2, contrast=0.6, **G)))
    parts += [(L([(w * 0.8, gora + h * 0.1), (w * 0.95, gora + h * 0.1), (w * 0.95, gora + h * 0.36), (w * 0.8, gora + h * 0.36), (w * 0.8, gora + h * 0.1)], 3), (150, 80, 60), dict(cien=0.1)),
              (E(w * 0.875, gora + h * 0.23, h * 0.075, h * 0.075), (150, 80, 60), dict(cien=0.1))]
    im = sklej(w, H, parts, seed)

    def rys(d):
        KL.napis(d, (w * 0.12, gora + h * 0.36), "TO:", h * 0.11, (110, 92, 74), anchor="lm", waga=700)
        for i, t in enumerate(adres):
            KL.napis(d, (w * 0.5, gora + h * (0.62 + 0.2 * i)), t, min(h * 0.19, w * 1.42 / max(6, len(t) + 1)), TUSZ, waga=900)
    return warstwa(im, rys)


@klocek
def talerz(w=200, danie="ryba", kolor=(248, 246, 240), seed=51):
    """Talerz widziany trochę z góry: rant, zagłębienie i danie: pusty | ryba | mieso | zupa | deser | salatka."""
    h = int(w * 0.42)
    c, yc = w / 2, h * 0.62
    parts = [(E(c, yc + 3, w * 0.48, h * 0.33), sh(kolor, 0.8), dict(cien=0.3)), (E(c, yc, w * 0.49, h * 0.33), kolor, dict(edge=1, **G)), (E(c, yc + 1, w * 0.34, h * 0.21), sh(kolor, 0.93), dict(cien=0.2, **G))]
    if danie == "ryba":
        parts += [(E(c - 4, yc - 4, w * 0.2, h * 0.12), (206, 160, 118), dict(edge=1)), (P([(c + w * 0.15, yc - 5), (c + w * 0.27, yc - h * 0.17), (c + w * 0.26, yc + h * 0.08)]), (190, 142, 104), dict(edge=1)),
                  (E(c - w * 0.13, yc - h * 0.04, 3, 3), TUSZ), (E(c + 6, yc + h * 0.1, w * 0.07, h * 0.045), (110, 148, 80), dict(edge=1)), (E(c - w * 0.1, yc + h * 0.11, w * 0.06, h * 0.045), (214, 168, 62), dict(edge=1))]
    elif danie == "mieso":
        parts += [(E(c - w * 0.04, yc - h * 0.06, w * 0.17, h * 0.14), (140, 74, 52), dict(edge=1)), (E(c - w * 0.03, yc - h * 0.09, w * 0.1, h * 0.07), (170, 96, 70), dict(cien=0.2)),
                  (E(c + w * 0.2, yc, w * 0.07, h * 0.08), (96, 140, 76), dict(edge=1)), (E(c + w * 0.14, yc + h * 0.09, w * 0.06, h * 0.05), (220, 150, 60), dict(edge=1))]
    elif danie == "zupa":
        parts += [(E(c, yc, w * 0.32, h * 0.19), (206, 138, 66), dict(cien=0.2, **G)), (E(c - w * 0.08, yc - h * 0.03, w * 0.05, h * 0.03), (112, 150, 84), dict(cien=0.1))]
    elif danie == "deser":
        parts += [(P([(c - w * 0.13, yc), (c + w * 0.13, yc), (c + w * 0.1, yc - h * 0.36), (c - w * 0.1, yc - h * 0.36)]), (236, 200, 150), dict(edge=1)), (P([(c - w * 0.11, yc - h * 0.24), (c + w * 0.11, yc - h * 0.24), (c + w * 0.1, yc - h * 0.38), (c - w * 0.1, yc - h * 0.38)]), (120, 70, 48), dict(edge=1)),
                  (E(c, yc - h * 0.44, w * 0.04, h * 0.09), (184, 50, 48), dict(edge=1))]
    elif danie == "salatka":
        r = random.Random(seed)
        z = w / 200
        for i in range(34):
            a, q = r.uniform(0, 6.28), r.uniform(0, 1) ** 0.6
            x, y = c + math.cos(a) * w * 0.25 * q, yc - h * 0.05 + math.sin(a) * h * 0.14 * q - (1 - q) * h * 0.14
            parts.append((P([(x - 11 * z, y), (x, y - 9 * z), (x + 13 * z, y - z), (x + z, y + 7 * z)]), [(108, 154, 74), (146, 176, 88), (74, 118, 66), (196, 86, 96), (228, 182, 74), (170, 120, 168)][i % 6], dict(edge=1, cien=0.3)))
    return sklej(w, h, parts, seed)


@klocek
def garnek(w=170, h=110, kolor=MIEDZ, uszy=True, pokrywa=False, seed=61):
    ey = h * 0.14
    parts = []
    if uszy:
        parts += [(L([(6, h * 0.36), (2, h * 0.5), (12, h * 0.56)], 7), sh(kolor, 0.6)), (L([(w - 6, h * 0.36), (w - 2, h * 0.5), (w - 12, h * 0.56)], 7), sh(kolor, 0.6))]
    parts += [(M(R(12, ey, w - 12, h - ey * 0.7), E(w / 2, h - ey * 0.7, w / 2 - 12, ey * 0.6)), kolor, dict(edge=1, shade=0.2)), (R(16, h * 0.7, w - 16, h * 0.75), sh(kolor, 1.3), dict(cien=0.0)),
              (E(w / 2, ey, w / 2 - 10, ey * 0.86), sh(kolor, 1.25), dict(edge=1)), (E(w / 2, ey * 1.05, w / 2 - 18, ey * 0.62), (62, 40, 30), dict(cien=0.0))]
    if pokrywa:
        parts += [(E(w / 2, ey * 0.95, w / 2 - 8, ey * 0.85), sh(kolor, 1.1), dict(edge=1)), (E(w / 2, ey * 0.35, 9, 6), sh(kolor, 0.5), dict(edge=1))]
    return sklej(w, h, parts, seed)


@klocek
def rondel(w=230, h=80, kolor=MIEDZ, seed=63):
    """Rondel z długą rączką w prawo (chwyt w ułamku (0,9; 0,3))."""
    b = w * 0.56
    return sklej(w, h, [(P([(b - 6, h * 0.26), (w - 4, h * 0.2), (w - 4, h * 0.36), (b - 6, h * 0.42)]), (70, 58, 52), dict(edge=1)), (M(R(8, h * 0.18, b, h * 0.84), E(b / 2 + 4, h * 0.84, b / 2 - 4, h * 0.12)), kolor, dict(edge=1, shade=0.2)),
                        (E(b / 2 + 4, h * 0.18, b / 2 - 4, h * 0.14), sh(kolor, 1.25), dict(edge=1)), (E(b / 2 + 4, h * 0.19, b / 2 - 12, h * 0.09), (120, 64, 40), dict(cien=0.0))], seed)


@klocek
def patelnia(w=120, h=190, kolor=(58, 58, 62), seed=65):
    """Patelnia wisząca na haku: rączka w górę, okrągłe dno."""
    return sklej(w, h, [(P([(w / 2 - 6, 4), (w / 2 + 6, 4), (w / 2 + 9, h * 0.42), (w / 2 - 9, h * 0.42)]), sh(kolor, 1.2), dict(edge=1)), (E(w / 2, h - w / 2 - 2, w / 2 - 4, w / 2 - 4), kolor, dict(edge=2)),
                        (E(w / 2, h - w / 2 - 2, w / 2 - 16, w / 2 - 16), sh(kolor, 1.35), dict(cien=0.3)), (E(w / 2, 14, 3, 3), (20, 18, 18), dict(cien=0.0))], seed)


@klocek
def chochla(h=200, kolor=STAL, seed=67):
    """Chochla: trzonek w górę, czerpak na dole (chwyt w ułamku (0,5; 0,12))."""
    w = int(h * 0.34)
    return sklej(w, h, [(R(w / 2 - 4, 6, w / 2 + 4, h * 0.8), kolor, dict(edge=1)), (L([(w / 2, 10), (w / 2 + 9, 5), (w / 2 + 13, 14)], 5), kolor), (P([(w * 0.08, h * 0.78), (w * 0.92, h * 0.78), (w * 0.78, h * 0.95), (w * 0.5, h - 2), (w * 0.22, h * 0.95)]), sh(kolor, 1.1), dict(edge=1, shade=0.2)),
                        (E(w / 2, h * 0.78, w * 0.42, h * 0.035), sh(kolor, 0.7), dict(cien=0.2))], seed)


@klocek
def sztuciec(typ="widelec", h=130, kolor=(186, 190, 194), seed=69):
    """widelec | noz | lyzka | peseta | noz_laguiole; ostrzem w górę, chwyt w ułamku (0,5; 0,85)."""
    w = int(h * 0.2)
    c = w / 2
    if typ == "widelec":
        parts = [(P([(c - 3, h * 0.36), (c + 3, h * 0.36), (c + 5, h - 3), (c - 5, h - 3)]), kolor, dict(edge=1)), (P([(c - w * 0.36, h * 0.2), (c + w * 0.36, h * 0.2), (c + 4, h * 0.4), (c - 4, h * 0.4)]), kolor, dict(edge=1))]
        parts += [(R(c + dx * w - 1.8, 2, c + dx * w + 1.8, h * 0.24), kolor, dict(cien=0.2)) for dx in (-0.33, -0.11, 0.11, 0.33)]
    elif typ in ("noz", "noz_laguiole"):
        r_ = (120, 78, 48) if typ == "noz_laguiole" else kolor
        parts = [(P([(c - 4, h * 0.5), (c - 4, h * 0.1), (c + 3, 3), (c + 5, h * 0.5)]), sh(kolor, 1.1), dict(edge=1)), (P([(c - 5, h * 0.48), (c + 5, h * 0.48), (c + 7, h * 0.8), (c + 3, h - 3), (c - 7, h - 5)]), r_, dict(edge=1)), (R(c - 6, h * 0.46, c + 6, h * 0.5), (200, 164, 84))]
    elif typ == "peseta":
        parts = [(P([(c - 1, h * 0.96), (c - 7, h * 0.4), (c - 2, 3), (c, h * 0.3), (c - 3, h * 0.44)]), kolor, dict(edge=1)), (P([(c + 1, h * 0.96), (c + 7, h * 0.4), (c + 2, 3), (c, h * 0.3), (c + 3, h * 0.44)]), sh(kolor, 0.85), dict(edge=1))]
    else:
        parts = [(P([(c - 3, h * 0.3), (c + 3, h * 0.3), (c + 5, h - 3), (c - 5, h - 3)]), kolor, dict(edge=1)), (E(c, h * 0.17, w * 0.42, h * 0.16), sh(kolor, 1.06), dict(edge=1)), (E(c, h * 0.17, w * 0.27, h * 0.11), sh(kolor, 0.8), dict(cien=0.1))]
    return sklej(w, h, parts, seed)


@klocek
def pokrywa(w=220, h=130, kolor=(206, 210, 212), odbicie=True, seed=71):
    """Srebrna pokrywa na danie (klosz); w odbiciu widać zarys opony."""
    parts = [(M(P([(8 + (w - 16) * i / 20, h - 14 - (h - 36) * math.sin(math.pi * i / 20) ** 0.62) for i in range(21)])), kolor, dict(edge=1, shade=0.2, **G)), (R(2, h - 16, w - 2, h - 6), sh(kolor, 0.85), dict(edge=1)), (E(w / 2, 13, 10, 9), sh(kolor, 0.9), dict(edge=1))]
    im = sklej(w, h, parts, seed)

    def rys(d):
        if odbicie:
            d.ellipse([w * 0.56, h * 0.38, w * 0.78, h * 0.78], outline=(60, 58, 62, 170), width=9)
            d.ellipse([w * 0.63, h * 0.5, w * 0.71, h * 0.66], outline=(120, 120, 124, 120), width=2)
        d.arc([w * 0.12, h * 0.2, w * 0.7, h * 1.3], 195, 250, fill=(255, 255, 255, 170), width=6)
    return warstwa(im, rys)


@klocek
def karta_dan(w=110, h=150, kolor=(116, 34, 44), napis="MENU", seed=73):
    im = sklej(w, h, [(R(2, 2, w - 2, h - 2), kolor, dict(edge=2, shade=0.1)), (L([(12, 12), (w - 12, 12), (w - 12, h - 12), (12, h - 12), (12, 12)], 2.5), (214, 172, 92), dict(cien=0.1))], seed)
    return warstwa(im, lambda d: KL.napis(d, (w / 2, h * 0.42), napis, w * 0.22, (240, 214, 150), waga=900))


@klocek
def rachunek(w=150, h=420, naglowek="BILL", suma="", seed=75):
    """Długi paragon: ząbkowany dół, wiersze pozycji."""
    r = random.Random(seed)
    n = int(w / 12)
    pts = [(2, 2), (w - 2, 2), (w - 2, h - 10)] + [(w - 2 - (w - 4) * (i + 0.5) / n, h - (2 if i % 2 == 0 else 12)) for i in range(n)] + [(2, h - 10)]
    im = sklej(w, h, [(P(pts), (248, 244, 232), dict(edge=1, contrast=0.4, **G))], seed)

    def rys(d):
        if naglowek:
            KL.napis(d, (w / 2, w * 0.2), naglowek, w * 0.2, TUSZ, waga=900)
        y = w * (0.42 if naglowek else 0.12)
        while y < h - 30 - (w * 0.3 if suma else 0):
            d.rectangle([w * 0.1, y, w * (0.1 + r.uniform(0.3, 0.5)), y + 4], fill=(120, 112, 102, 190))
            d.rectangle([w * 0.72, y, w * 0.9, y + 4], fill=(120, 112, 102, 190))
            y += 15
        if suma:
            KL.napis(d, (w / 2, h - w * 0.24), suma, w * 0.2, (178, 60, 44), waga=900)
    return warstwa(im, rys)


@klocek
def tabliczka(w=180, h=70, napis="CLOSED", tlo=(240, 232, 210), kolor=(150, 48, 40), ramka=None, dziurki=False, roz=None, seed=77):
    """Tabliczka z napisem (kremowy karton albo deska)."""
    parts = [(R(2, 2, w - 2, h - 2), ramka or tlo, dict(edge=2))]
    if ramka:
        parts.append((R(8, 8, w - 8, h - 8), tlo, dict(cien=0.3, **G)))
    if dziurki:
        parts += [(E(14, h / 2, 4, 4), TUSZ, dict(cien=0.0)), (E(w - 14, h / 2, 4, 4), TUSZ, dict(cien=0.0))]
    im = sklej(w, h, parts, seed)
    ln = napis.split("\n")
    sz = roz or min(h * 0.6 / len(ln), (w - 26) * 1.5 / max(3, max(len(x) for x in ln)))

    def rys(d):
        for i, t in enumerate(ln):
            KL.napis(d, (w / 2, h / 2 + (i - (len(ln) - 1) / 2) * sz * 1.12), t, sz, kolor, waga=900)
    return warstwa(im, rys)


@klocek
def drogowskaz(w=230, h=90, napis="", gwiazdki=0, kierunek=1, kolor=(238, 228, 200), slup=0, obrzeze=(52, 88, 70), strzalka=False, seed=81):
    """Drogowskaz: deska ze strzałkowym końcem (kierunek 1 w prawo, −1 w lewo, 0 prostokąt), z gwiazdkami, napisem albo narysowaną strzałką; slup — px słupa poniżej."""
    H = h + slup
    if kierunek:
        f = (lambda x: x) if kierunek > 0 else (lambda x: w - x)
        zew = [(f(2), 2), (f(w - h * 0.42), 2), (f(w - 2), h / 2), (f(w - h * 0.42), h - 2), (f(2), h - 2)]
        wew = [(f(9), 9), (f(w - h * 0.42 - 3), 9), (f(w - 11), h / 2), (f(w - h * 0.42 - 3), h - 9), (f(9), h - 9)]
    else:
        zew = [(2, 2), (w - 2, 2), (w - 2, h - 2), (2, h - 2)]
        wew = [(9, 9), (w - 9, 9), (w - 9, h - 9), (9, h - 9)]
    parts = []
    if slup:
        parts.append((R(w / 2 - 8, h * 0.4, w / 2 + 8, H), (122, 88, 58), dict(edge=1, shade=0.2)))
    parts += [(P(zew), obrzeze, dict(edge=2)), (P(wew), kolor, dict(cien=0.25, **G))]
    sr = w / 2 - (h * 0.14 * kierunek)
    if gwiazdki:
        r = min(h * 0.27, w * 0.12)
        for i in range(gwiazdki):
            cx = sr + (i - (gwiazdki - 1) / 2) * r * 2.25
            parts.append((P(pts_gwiazdy(cx, h / 2 + 2 - (h * 0.12 if napis else 0), r * (0.8 if napis else 1.0))), ZLOTO, dict(edge=1)))
    if strzalka:
        k = kierunek or 1
        parts.append((P([(w / 2 + k * x * w, h * y) for x, y in (((-0.34, 0.4), (0.06, 0.4), (0.06, 0.22), (0.34, 0.5), (0.06, 0.78), (0.06, 0.6), (-0.34, 0.6)) if not napis else ((-0.36, 0.7), (0.12, 0.7), (0.12, 0.6), (0.27, 0.745), (0.12, 0.89), (0.12, 0.79), (-0.36, 0.79)))]), (178, 60, 44), dict(edge=1)))
    im = sklej(w, H, parts, seed)
    if napis:
        KL.warstwa(im, lambda d: KL.napis(d, (sr, h * ((0.36 if strzalka else 0.5) if not gwiazdki else 0.78)), napis, min(h * (0.52 if not gwiazdki else 0.2), (w - h * 0.7) * 1.5 / max(4, len(napis))), TUSZ, waga=900))
    return im


# ---------- auta ----------

@klocek
def auto1900(w=420, h=190, kolor=(150, 62, 46), seed=91):
    """Automobil z ok. 1900 r. bez kół i ludzi, przodem w prawo: maska skrzynkowa, ławki, latarnie, błotniki, kierownica. Koła: KOLA_1900."""
    c2 = sh(kolor, 0.72)
    parts = [(R(w * 0.06, h * 0.66, w * 0.94, h * 0.75), (70, 52, 42), dict(edge=1)), (P([(w * 0.62, h * 0.66), (w * 0.62, h * 0.34), (w * 0.92, h * 0.38), (w * 0.95, h * 0.66)]), kolor, dict(edge=2, shade=0.16)),
             (R(w * 0.92, h * 0.36, w * 0.955, h * 0.68), (200, 164, 84), dict(edge=1)), (P([(w * 0.3, h * 0.66), (w * 0.31, h * 0.44), (w * 0.56, h * 0.44), (w * 0.62, h * 0.66)]), kolor, dict(edge=2, shade=0.16)),
             (P([(w * 0.04, h * 0.66), (w * 0.05, h * 0.36), (w * 0.3, h * 0.36), (w * 0.31, h * 0.66)]), c2, dict(edge=2, shade=0.16)),
             (P([(w * 0.3, h * 0.46), (w * 0.27, h * 0.14), (w * 0.33, h * 0.14), (w * 0.37, h * 0.46)]), (96, 64, 46), dict(edge=1)), (R(w * 0.3, h * 0.4, w * 0.53, h * 0.48), (112, 76, 54), dict(edge=1)),
             (P([(w * 0.03, h * 0.4), (w * 0.01, h * 0.1), (w * 0.06, h * 0.1), (w * 0.09, h * 0.4)]), (96, 64, 46), dict(edge=1)), (R(w * 0.04, h * 0.32, w * 0.27, h * 0.4), (112, 76, 54), dict(edge=1)),
             (L([(w * 0.62, h * 0.52), (w * 0.56, h * 0.2)], 5), (60, 48, 42)), (L([(w * 0.525, h * 0.16), (w * 0.595, h * 0.24)], 6), (60, 48, 42), dict(edge=1)),
             (E(w * 0.885, h * 0.26, h * 0.075, h * 0.075), (210, 172, 90), dict(edge=1)), (E(w * 0.9, h * 0.26, h * 0.045, h * 0.05), (250, 236, 190), dict(cien=0.2)), (L([(w * 0.88, h * 0.33), (w * 0.88, h * 0.4)], 5), (180, 146, 76))]
    im = sklej(w, h, parts, seed)

    def rys(d):
        for i in range(5):  # żaluzje maski
            x = w * (0.68 + 0.04 * i)
            d.line([(x, h * 0.44), (x, h * 0.58)], fill=sh(kolor, 0.55) + (220,), width=4)
    return warstwa(im, rys)


KOLA_1900 = ((0.17, 0.76), (0.81, 0.76))  # środki kół (ułamki arkusza auta); średnica koła = 0,46 wysokości arkusza
KOLO_1900 = 0.46


@klocek
def auto_dzis(w=360, h=130, kolor=(90, 122, 128), typ="hatchback", seed=93):
    """Dzisiejsze auto z boku bez kół, przodem w prawo: hatchback | kombi | van | kabriolet. Koła: KOLA_DZIS."""
    szy = (188, 208, 212)
    if typ == "van":
        bryla = [(w * 0.03, h * 0.86), (w * 0.03, h * 0.1), (w * 0.72, h * 0.08), (w * 0.86, h * 0.44), (w * 0.97, h * 0.52), (w * 0.98, h * 0.86)]
        szyby = [[(w * 0.09, h * 0.18), (w * 0.34, h * 0.18), (w * 0.34, h * 0.44), (w * 0.09, h * 0.44)], [(w * 0.38, h * 0.18), (w * 0.56, h * 0.18), (w * 0.56, h * 0.44), (w * 0.38, h * 0.44)], [(w * 0.6, h * 0.18), (w * 0.7, h * 0.17), (w * 0.8, h * 0.44), (w * 0.6, h * 0.44)]]
    elif typ == "kombi":
        bryla = [(w * 0.02, h * 0.86), (w * 0.03, h * 0.46), (w * 0.09, h * 0.12), (w * 0.58, h * 0.1), (w * 0.72, h * 0.44), (w * 0.95, h * 0.52), (w * 0.98, h * 0.86)]
        szyby = [[(w * 0.09, h * 0.42), (w * 0.12, h * 0.19), (w * 0.31, h * 0.18), (w * 0.31, h * 0.42)], [(w * 0.35, h * 0.18), (w * 0.55, h * 0.18), (w * 0.66, h * 0.42), (w * 0.35, h * 0.42)]]
    else:
        bryla = [(w * 0.03, h * 0.86), (w * 0.03, h * 0.48), (w * 0.16, h * 0.4), (w * 0.27, h * 0.1), (w * 0.58, h * 0.1), (w * 0.73, h * 0.42), (w * 0.95, h * 0.5), (w * 0.98, h * 0.86)]
        szyby = [[(w * 0.22, h * 0.4), (w * 0.3, h * 0.19), (w * 0.42, h * 0.18), (w * 0.42, h * 0.4)], [(w * 0.46, h * 0.18), (w * 0.56, h * 0.18), (w * 0.67, h * 0.4), (w * 0.46, h * 0.4)]]
    parts = [(P(bryla), kolor, dict(edge=2, shade=0.2))] + [(P(s), szy, dict(edge=1, cien=0.25, **G)) for s in szyby]
    parts += [(R(w * 0.03, h * 0.62, w * 0.97, h * 0.655), sh(kolor, 0.75), dict(cien=0.1)), (E(w * 0.95, h * 0.6, w * 0.022, h * 0.06), (250, 236, 180), dict(edge=1)), (R(w * 0.022, h * 0.56, w * 0.05, h * 0.68), (190, 60, 50), dict(edge=1)),
              (E(w * 0.2, h * 0.87, h * 0.2, h * 0.2), (40, 36, 36), dict(cien=0.0)), (E(w * 0.79, h * 0.87, h * 0.2, h * 0.2), (40, 36, 36), dict(cien=0.0)), (R(w * 0.44, h * 0.52, w * 0.5, h * 0.55), sh(kolor, 0.5), dict(cien=0.1))]
    im = sklej(w, h, parts, seed)
    a = np.asarray(im.getchannel("A")).copy()  # szyby prześwitują: widać kierowcę
    for s in szyby:
        m = Image.new("L", im.size, 0)
        ImageDraw.Draw(m).polygon([(x, y) for x, y in s], fill=255)
        a[np.asarray(m) > 0] = 96
    im.putalpha(Image.fromarray(a))
    return im


KOLA_DZIS = ((0.2, 0.88), (0.79, 0.88))
KOLO_DZIS = 0.35


# ---------- płaskowyż ----------

@klocek
def krowa(w=330, h=230, kolor=(206, 160, 104), seed=101):
    """Krowa rasy Aubrac bez głowy (głowa osobno: kiwa): płowa, ciemniejsze nogi, przodem w prawo. Kark w ułamku KARK_KROWY."""
    ck = sh(kolor, 0.62)
    parts = [(L([(w * 0.07, h * 0.24), (w * 0.03, h * 0.46), (w * 0.05, h * 0.62)], 6), ck), (E(w * 0.05, h * 0.64, 8, 13), sh(ck, 0.7), dict(edge=1))]
    for x in (0.16, 0.27, 0.68, 0.79):
        parts.append((P([(w * x, h * 0.55), (w * (x + 0.075), h * 0.55), (w * (x + 0.06), h * 0.94), (w * (x + 0.012), h * 0.94)]), ck if x in (0.27, 0.68) else sh(kolor, 0.8), dict(edge=1)))
        parts.append((R(w * (x + 0.006), h * 0.93, w * (x + 0.066), h - 2), (52, 44, 42), dict(edge=1)))
    parts += [(P([(w * 0.06, h * 0.26), (w * 0.2, h * 0.14), (w * 0.62, h * 0.18), (w * 0.8, h * 0.08), (w * 0.9, h * 0.22), (w * 0.88, h * 0.56), (w * 0.72, h * 0.7), (w * 0.3, h * 0.72), (w * 0.1, h * 0.6)]), kolor, dict(edge=2, shade=0.18)),
              (P([(w * 0.3, h * 0.6), (w * 0.7, h * 0.58), (w * 0.62, h * 0.72), (w * 0.34, h * 0.73)]), sh(kolor, 1.18), dict(cien=0.1)), (E(w * 0.36, h * 0.74, w * 0.05, h * 0.05), (228, 184, 166), dict(edge=1))]
    return sklej(w, h, parts, seed)


KARK_KROWY = (0.84, 0.24)


@klocek
def krowa_glowa(w=150, h=150, kolor=(206, 160, 104), oczy="otwarte", seed=103):
    """Głowa krowy z rogami jak lira, uszami i umalowanym okiem (rasa Aubrac), profil w prawo; kark w ułamku (0,18; 0,5)."""
    parts = [(L([(w * 0.4, h * 0.26), (w * 0.3, h * 0.12), (w * 0.36, 4)], 8), (232, 222, 200), dict(edge=1)), (L([(w * 0.52, h * 0.25), (w * 0.62, h * 0.12), (w * 0.56, 4)], 8), (232, 222, 200), dict(edge=1)), (L([(w * 0.36, 8), (w * 0.37, 2)], 6), (52, 44, 42)), (L([(w * 0.56, 8), (w * 0.555, 2)], 6), (52, 44, 42)),
             (P([(0, h * 0.42), (w * 0.34, h * 0.26), (w * 0.4, h * 0.7), (w * 0.06, h * 0.86)]), kolor, dict(edge=1, shade=0.1)), (P([(w * 0.34, h * 0.3), (w * 0.12, h * 0.22), (w * 0.1, h * 0.36), (w * 0.34, h * 0.42)]), sh(kolor, 0.7), dict(edge=1)),
             (P([(w * 0.32, h * 0.24), (w * 0.6, h * 0.24), (w * 0.9, h * 0.6), (w * 0.88, h * 0.78), (w * 0.66, h * 0.82), (w * 0.38, h * 0.62)]), kolor, dict(edge=2, shade=0.1)), (P([(w * 0.76, h * 0.52), (w * 0.94, h * 0.6), (w * 0.92, h * 0.8), (w * 0.7, h * 0.84), (w * 0.68, h * 0.66)]), (238, 224, 204), dict(edge=1)),
             (P([(w * 0.84, h * 0.58), (w * 0.95, h * 0.62), (w * 0.93, h * 0.72), (w * 0.83, h * 0.7)]), (58, 46, 46), dict(edge=1)), (E(w * 0.56, h * 0.43, w * 0.075, h * 0.06), (62, 44, 38), dict(cien=0.1))]
    im = sklej(w, h, parts, seed)

    def rys(d):
        if oczy == "otwarte":
            d.ellipse([w * 0.54, h * 0.405, w * 0.585, h * 0.445], fill=(250, 240, 220, 230))
        else:
            d.line([(w * 0.5, h * 0.43), (w * 0.62, h * 0.45)], fill=(236, 214, 180, 255), width=3)
        d.line([(w * 0.74, h * 0.77), (w * 0.88, h * 0.765)], fill=(90, 66, 58, 230), width=3)
    return warstwa(im, rys)


@klocek
def dom(w=560, h=190, kamien=(126, 116, 104), szklo=(246, 206, 126), dach=(92, 84, 80), swieci=True, jedno=None, snieg=False, seed=105):
    """Dom ze szkła i kamienia na wzgórzu (zmyślony, niski, długi): kamienny cokół i ściana, pas wielkich okien, płaski dach wysunięty nad zbocze.
    jedno — indeks jedynego świecącego okna (reszta ciemna)."""
    parts = [(P([(w * 0.03, h * 0.98), (w * 0.05, h * 0.62), (w * 0.95, h * 0.62), (w * 0.99, h * 0.98)]), kamien, dict(edge=2, shade=0.2)), (R(w * 0.05, h * 0.26, w * 0.24, h * 0.64), sh(kamien, 1.1), dict(edge=2)), (R(w * 0.24, h * 0.24, w * 0.95, h * 0.64), (52, 50, 54), dict(edge=1))]
    n = 7
    for i in range(n):
        x0, x1 = w * (0.25 + 0.7 * i / n) + 3, w * (0.25 + 0.7 * (i + 1) / n) - 3
        jasne = (swieci and jedno is None) or jedno == i
        parts.append((R(x0, h * 0.28, x1, h * 0.61), szklo if jasne else (84, 98, 106), dict(cien=0.2, **G)))
    parts += [(P([(0, h * 0.12), (w - 2, h * 0.06), (w - 2, h * 0.17), (0, h * 0.24)]), dach, dict(edge=2, shade=0.1)), (R(w * 0.1, h * 0.02, w * 0.145, h * 0.16), sh(kamien, 0.9), dict(edge=1)), (R(w * 0.12, h * 0.4, w * 0.18, h * 0.64), (84, 58, 42), dict(edge=1))]
    if snieg:
        parts += [(P([(0, h * 0.11), (w * 0.4, h * 0.04), (w - 2, h * 0.02), (w - 2, h * 0.09), (0, h * 0.16)]), (242, 246, 250), dict(edge=1, **G))]
    im = sklej(w, h, parts, seed)

    def rys(d):
        r = random.Random(seed)
        for _ in range(46):  # spoiny kamieni
            x, y = r.uniform(w * 0.05, w * 0.93), r.uniform(h * 0.66, h * 0.95)
            d.line([(x, y), (x + r.uniform(14, 34), y + r.uniform(-1, 1))], fill=sh(kamien, 0.7) + (170,), width=2)
    return warstwa(im, rys)


OKNA_DOMU = [((0.25 + 0.7 * i / 7), 0.28, (0.25 + 0.7 * (i + 1) / 7), 0.61) for i in range(7)]


@klocek
def zbocze(w=1900, h=320, kolor=(150, 142, 84), amp=40, faza=0.0, trawa=True, okresy=1.4, snieg=False, seed=107):
    """Pas łąki albo wzgórza: falista górna krawędź, kępy traw, dół arkusza pełny (schodzi pod rampę)."""
    r = random.Random(seed)
    gora = [(w * i / 40, amp * (1 - math.sin(okresy * 2 * math.pi * i / 40 + faza)) * 0.5 + 10 + r.uniform(-3, 3)) for i in range(41)]
    parts = [(P(gora + [(w, h), (0, h)]), kolor, dict(edge=3, shade=0.1))]
    if trawa:
        for _ in range(int(w / 34)):
            i = r.randrange(1, 39)
            x = w * i / 40 + r.uniform(-20, 20)
            y = gora[i][1] + r.uniform(6, h * 0.5)
            s = r.uniform(7, 15)
            parts.append((P([(x - s * 0.5, y), (x - s * 0.7, y - s), (x - s * 0.1, y - s * 0.3), (x + s * 0.1, y - s * 1.3), (x + s * 0.3, y - s * 0.3), (x + s * 0.8, y - s * 0.9), (x + s * 0.6, y)]), sh(kolor, r.choice((0.8, 0.88, 1.12, 1.2))), dict(cien=0.15, rough=0.7)))
    if snieg:
        parts += [(P([(x, y - 3) for x, y in gora] + [(x, y + 26 + 10 * math.sin(x * 0.03)) for x, y in reversed(gora)]), (244, 247, 250), dict(edge=1, **G))]
    return sklej(w, h, parts, seed)


@klocek
def murek(w=700, h=80, kolor=(138, 128, 114), snieg=False, seed=109):
    """Niski mur z polnych kamieni układanych na sucho."""
    r = random.Random(seed)
    parts, y = [], h
    while y > h * 0.22:
        hh = r.uniform(h * 0.22, h * 0.3)
        x = r.uniform(-30, 0)
        while x < w:
            ww = r.uniform(34, 78)
            parts.append((P([(x + 3, y - 1), (x + 1, y - hh * 0.6), (x + 8, y - hh), (x + ww - 9, y - hh - 1), (x + ww - 2, y - hh * 0.4), (x + ww - 4, y - 1)]), sh(kolor, r.uniform(0.82, 1.16)), dict(edge=1, cien=0.35)))
            x += ww
        y -= hh * 0.92
    if snieg:
        parts.append((P([(0, h * 0.2), (w * 0.3, h * 0.08), (w * 0.7, h * 0.12), (w, h * 0.06), (w, h * 0.26), (0, h * 0.32)]), (242, 246, 250), dict(edge=1, **G)))
    return sklej(w, h, parts, seed)


@klocek
def plot(w=700, h=90, kolor=(120, 92, 66), snieg=False, seed=111):
    """Płot pastwiska: słupki i dwie żerdzie."""
    parts = [(P([(0, h * 0.3), (w, h * 0.26), (w, h * 0.36), (0, h * 0.4)]), kolor, dict(edge=1)), (P([(0, h * 0.62), (w, h * 0.6), (w, h * 0.7), (0, h * 0.72)]), sh(kolor, 0.9), dict(edge=1))]
    for x in range(20, w, 130):
        parts.append((P([(x, h), (x + 2, 6), (x + 10, 2), (x + 17, 7), (x + 18, h)]), sh(kolor, 1.1), dict(edge=1, shade=0.2)))
        if snieg:
            parts.append((E(x + 9, 6, 13, 6), (242, 246, 250), dict(cien=0.1, **G)))
    return sklej(w, h, parts, seed)


@klocek
def droga(w=900, h=420, u0=0.5, sz0=0.02, u1=0.5, sz1=0.6, kolor=(238, 230, 206), wygiecie=0.0, koleiny=True, seed=113):
    """Droga biegnąca w głąb: trapez od dołu (środek u1, szerokość sz1) do horyzontu (u0, sz0), z wygięciem; koleiny."""
    n = 24
    lewa, prawa = [], []
    sr = []
    for i in range(n + 1):
        k = i / n  # 0 — horyzont, 1 — dół
        q = k ** 1.7
        c = (u0 + (u1 - u0) * q + wygiecie * math.sin(math.pi * k ** 1.2)) * w
        s = (sz0 + (sz1 - sz0) * q) * w / 2
        lewa.append((c - s, 2 + (h - 2) * k))
        prawa.append((c + s, 2 + (h - 2) * k))
        sr.append((c, s, 2 + (h - 2) * k))
    parts = [(P(lewa + prawa[::-1]), kolor, dict(edge=2, contrast=0.6))]
    im = sklej(w, h, parts, seed)

    def rys(d):
        if koleiny:
            for u in (-0.42, 0.42):
                for (c0, s0, y0), (c1, s1, y1) in zip(sr, sr[1:]):
                    d.line([(c0 + u * s0, y0), (c1 + u * s1, y1)], fill=sh(kolor, 0.82) + (150,), width=max(1, int(s1 * 0.12)))
    return warstwa(im, rys)


@klocek
def wulkany(w=2000, h=220, kolor=(120, 144, 140), seed=115):
    """Łańcuch wygasłych wulkanów Owernii: łagodne kopuły ze ściętymi szczytami."""
    parts = []
    for i, (cx, ww, hh) in enumerate(((0.08, 0.3, 0.46), (0.27, 0.34, 0.74), (0.45, 0.28, 0.5), (0.63, 0.38, 0.93), (0.82, 0.3, 0.58), (0.97, 0.28, 0.7))):
        x, s = cx * w, ww * w / 2
        pts = [(x - s + 2 * s * k / 30, h - h * hh * math.sin(math.pi * k / 30) ** 1.35 * (0.93 if 13 < k < 17 else 1.0)) for k in range(31)]
        parts.append((P(pts), sh(kolor, (0.94, 1.06, 0.9, 1.0, 1.08, 0.96)[i]), dict(edge=3, kind="gladki", shade=0.12)))
    return sklej(w, h, parts, seed)


# ---------- drobne ----------

@klocek
def swieca(h=90, plomien=True, seed=121):
    w = int(h * 0.5)
    parts = [(R(w * 0.36, h * 0.34, w * 0.64, h * 0.84), (240, 230, 204), dict(edge=1, shade=0.1)), (E(w / 2, h * 0.88, w * 0.42, h * 0.07), (196, 156, 84), dict(edge=1)), (R(w * 0.47, h * 0.28, w * 0.53, h * 0.36), TUSZ, dict(cien=0.0))]
    if plomien:
        parts += [(P([(w * 0.5, h * 0.02), (w * 0.66, h * 0.2), (w * 0.5, h * 0.3), (w * 0.34, h * 0.2)]), (246, 176, 70), dict(cien=0.0)), (P([(w * 0.5, h * 0.11), (w * 0.58, h * 0.21), (w * 0.5, h * 0.27), (w * 0.42, h * 0.21)]), (254, 236, 170), dict(cien=0.0))]
    return sklej(w, h, parts, seed)


@klocek
def kieliszek(h=80, wino=(140, 40, 52), seed=123):
    w = int(h * 0.5)
    im = sklej(w, h, [(E(w / 2, h * 0.95, w * 0.34, h * 0.04), (214, 222, 224), dict(edge=1, **G)), (R(w * 0.46, h * 0.5, w * 0.54, h * 0.94), (214, 222, 224), dict(cien=0.1, **G)), (P([(w * 0.18, 4), (w * 0.82, 4), (w * 0.76, h * 0.38), (w * 0.5, h * 0.54), (w * 0.24, h * 0.38)]), (222, 230, 232), dict(edge=1, **G)),
                      (P([(w * 0.21, h * 0.2), (w * 0.79, h * 0.2), (w * 0.74, h * 0.38), (w * 0.5, h * 0.51), (w * 0.26, h * 0.38)]), wino, dict(cien=0.0))], seed)
    return im


@klocek
def ptak(w=90, faza=0, kolor=(74, 70, 72), seed=125):
    h = int(w * 0.7)
    sk = [(w * 0.28, h * 0.52), (w * 0.3, h * (0.02 if faza == 0 else 0.98)), (w * 0.52, h * (0.18 if faza == 0 else 0.84)), (w * 0.66, h * 0.5)]
    return sklej(w, h, [(P([(w * 0.02, h * 0.46), (w * 0.3, h * 0.42), (w * 0.72, h * 0.4), (w * 0.86, h * 0.48), (w * 0.98, h * 0.5), (w * 0.84, h * 0.58), (w * 0.4, h * 0.62), (w * 0.12, h * 0.6)]), kolor, dict(edge=1)), (P(sk), sh(kolor, 1.25), dict(edge=1))], seed)


@klocek
def slimak(w=90, seed=127):
    h = int(w * 0.62)
    im = sklej(w, h, [(P([(2, h * 0.92), (w * 0.2, h * 0.78), (w * 0.72, h * 0.76), (w * 0.8, h * 0.4), (w * 0.95, h * 0.36), (w * 0.97, h * 0.6), (w * 0.86, h * 0.95), (4, h * 0.98)]), (214, 186, 140), dict(edge=1)), (E(w * 0.42, h * 0.46, w * 0.25, h * 0.4), (168, 108, 66), dict(edge=2)), (E(w * 0.43, h * 0.48, w * 0.15, h * 0.25), (198, 140, 90), dict(edge=1)), (E(w * 0.43, h * 0.5, w * 0.07, h * 0.12), (140, 86, 54), dict(edge=1)),
                      (L([(w * 0.86, h * 0.4), (w * 0.84, h * 0.12)], 3), (190, 160, 116)), (L([(w * 0.92, h * 0.4), (w * 0.95, h * 0.12)], 3), (190, 160, 116)), (E(w * 0.84, h * 0.1, 3.5, 3.5), TUSZ), (E(w * 0.95, h * 0.1, 3.5, 3.5), TUSZ)], seed)
    return im


@klocek
def pinezka(h=70, kolor=(192, 57, 43), seed=129):
    """Pinezka z kulistą główką, ostrzem w dół (ostrze w ułamku (0,5; 1))."""
    w = int(h * 0.62)
    return sklej(w, h, [(P([(w * 0.46, h * 0.5), (w * 0.54, h * 0.5), (w * 0.5, h - 1)]), (170, 174, 178), dict(cien=0.2)), (E(w / 2, h * 0.52, w * 0.3, h * 0.09), sh(kolor, 0.7), dict(edge=1)), (P([(w * 0.36, h * 0.28), (w * 0.64, h * 0.28), (w * 0.72, h * 0.52), (w * 0.28, h * 0.52)]), sh(kolor, 0.85), dict(edge=1)), (E(w / 2, h * 0.19, w * 0.42, h * 0.18), kolor, dict(edge=1)), (E(w * 0.4, h * 0.13, w * 0.1, h * 0.05), sh(kolor, 1.6), dict(cien=0.0))], seed)


@klocek
def mgla(w=1400, h=220, kolor=(244, 246, 240), sila=0.8, seed=131):
    """Pas mgły: miękkie bibułowe kłęby (alfa z rozmycia), do płynięcia w poprzek łąki."""
    r = random.Random(seed)
    a = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(a)
    for _ in range(int(w / 46)):
        x, y, s = r.uniform(80, w - 80), r.uniform(h * 0.35, h * 0.72), r.uniform(0.5, 1.2)
        d.ellipse([x - 95 * s, y - 26 * s, x + 95 * s, y + 26 * s], fill=int(255 * sila * r.uniform(0.5, 1.0)))
    a = a.filter(ImageFilter.GaussianBlur(15))
    im = Image.new("RGBA", (w, h), tuple(kolor) + (0,))
    im.putalpha(a)
    return im


@klocek
def listek(d=34, rodzaj=0, seed=133):
    """Listek, płatek albo kwiatek sałatki (rodzaj 0–7; 7 — listek w kształcie gwiazdy)."""
    kol = [(108, 154, 74), (146, 180, 92), (74, 118, 66), (204, 92, 104), (232, 188, 80), (172, 122, 172), (232, 226, 206), (122, 166, 82)][rodzaj % 8]
    c = d / 2
    if rodzaj == 7:
        parts = [(P(pts_gwiazdy(c, c, c - 2, 0.5)), kol, dict(edge=1)), (L([(c, 4), (c, d - 6)], 2), sh(kol, 0.7), dict(cien=0.0))]
    elif rodzaj in (3, 5):  # kwiatek
        parts = [(E(c + math.cos(a) * d * 0.24, c + math.sin(a) * d * 0.24, d * 0.18, d * 0.18), kol, dict(cien=0.2)) for a in [6.283 * i / 5 for i in range(5)]] + [(E(c, c, d * 0.11, d * 0.11), (240, 200, 90))]
    else:
        parts = [(P([(2, d * 0.62), (d * 0.26, d * 0.24), (d * 0.62, d * 0.1), (d - 2, d * 0.3), (d * 0.76, d * 0.7), (d * 0.36, d * 0.86)]), kol, dict(edge=1)), (L([(4, d * 0.62), (d * 0.5, d * 0.46), (d - 6, d * 0.34)], 2), sh(kol, 0.72), dict(cien=0.0))]
    return sklej(d, d, parts, seed + rodzaj)


@klocek
def zoladek(h=90, seed=135):
    """Pusty żołądek na nitce (żart z kolejki głodnych): różowy woreczek z dziurką w środku i smutną miną z zagięcia papieru."""
    w = int(h * 0.9)
    im = sklej(w, h, [(P([(w * 0.34, 2), (w * 0.5, 2), (w * 0.5, h * 0.22), (w * 0.86, h * 0.34), (w * 0.94, h * 0.66), (w * 0.62, h * 0.92), (w * 0.24, h * 0.88), (w * 0.06, h * 0.98), (w * 0.02, h * 0.86), (w * 0.2, h * 0.74), (w * 0.26, h * 0.4)]), (224, 144, 132), dict(edge=2, shade=0.1)),
                      (P([(w * 0.42, h * 0.46), (w * 0.74, h * 0.46), (w * 0.78, h * 0.66), (w * 0.56, h * 0.78), (w * 0.38, h * 0.7)]), (120, 60, 62), dict(cien=0.0))], seed)
    return im


@klocek
def pies(w=170, h=150, lapy=False, kolor=(196, 158, 116), seed=137):
    """Pies gościa: siedzi; lapy=True — podnosi przednie łapy do góry (jak wszyscy winni)."""
    c2 = sh(kolor, 0.7)
    parts = [(L([(w * 0.16, h * 0.82), (w * 0.04, h * 0.66), (w * 0.08, h * 0.5)], 9), kolor), (P([(w * 0.18, h * 0.96), (w * 0.2, h * 0.62), (w * 0.36, h * 0.4), (w * 0.6, h * 0.42), (w * 0.64, h * 0.96)]), kolor, dict(edge=2, shade=0.14)), (E(w * 0.3, h * 0.86, w * 0.17, h * 0.12), c2, dict(edge=1))]
    if lapy:
        parts += [(L([(w * 0.44, h * 0.58), (w * 0.3, h * 0.36), (w * 0.24, h * 0.14)], 12), kolor, dict(edge=1)), (L([(w * 0.6, h * 0.58), (w * 0.84, h * 0.4), (w * 0.94, h * 0.16)], 12), kolor, dict(edge=1))]
    else:
        parts += [(R(w * 0.44, h * 0.6, w * 0.53, h * 0.97), sh(kolor, 0.9), dict(edge=1)), (R(w * 0.56, h * 0.6, w * 0.65, h * 0.97), kolor, dict(edge=1))]
    parts += [(E(w * 0.56, h * 0.27, w * 0.17, h * 0.17), kolor, dict(edge=2)), (P([(w * 0.62, h * 0.24), (w * 0.86, h * 0.28), (w * 0.86, h * 0.38), (w * 0.6, h * 0.42)]), sh(kolor, 1.12), dict(edge=1)), (E(w * 0.85, h * 0.29, w * 0.032, h * 0.03), TUSZ), (P([(w * 0.46, h * 0.14), (w * 0.36, h * 0.2), (w * 0.38, h * 0.42), (w * 0.5, h * 0.3)]), c2, dict(edge=1)), (E(w * 0.61, h * 0.235, 4, 4 if not lapy else 6), TUSZ, dict(cien=0.0))]
    return sklej(w, h, parts, seed)


@klocek
def gazeta(w=250, h=180, dziury=False, seed=139):
    """Rozłożona gazeta: nagłówek, kolumny, zagięcie w środku; dziury — dwa wycięte otwory na oczy."""
    im = sklej(w, h, [(P([(2, 8), (w / 2, 2), (w - 2, 8), (w - 4, h - 4), (w / 2, h - 10), (4, h - 4)]), (232, 226, 206), dict(edge=1, contrast=0.6))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h * 0.13), "LE JOURNAL", h * 0.11, TUSZ, waga=900)
        for k in range(4):
            x0 = w * (0.06 + 0.235 * k)
            for i in range(9):
                y = h * (0.28 + 0.068 * i)
                if not (dziury and 0.26 < y / h < 0.52 and k in (1, 2)):
                    d.rectangle([x0, y, x0 + w * 0.185, y + 3], fill=(130, 124, 112, 190))
        d.line([(w / 2, 4), (w / 2, h - 10)], fill=(170, 160, 140, 200), width=3)
    warstwa(im, rys)
    if dziury:
        a = np.asarray(im.getchannel("A")).copy()
        yy, xx = np.mgrid[0:h, 0:w]
        for cx in (0.415, 0.585):
            a[((xx - w * cx) / (w * 0.062)) ** 2 + ((yy - h * 0.39) / (h * 0.085)) ** 2 < 1] = 0
        im.putalpha(Image.fromarray(a))
    return im


@klocek
def czek(w=420, h=230, kwota="$270,000", dla="THE GUIDE", tytul="TOURISM BOARD", seed=141):
    """Czek wielki jak drzwi."""
    im = sklej(w, h, [(R(2, 2, w - 2, h - 2), (92, 143, 160), dict(edge=2)), (R(12, 12, w - 12, h - 12), (226, 236, 226), dict(cien=0.2, contrast=0.4, **G))], seed)

    def rys(d):
        KL.napis(d, (w * 0.06, h * 0.17), tytul, h * 0.085, (60, 96, 110), anchor="lm", waga=900)
        KL.napis(d, (w * 0.06, h * 0.4), "PAY TO:", h * 0.075, (110, 110, 104), anchor="lm", waga=700)
        KL.napis(d, (w * 0.3, h * 0.4), dla, h * 0.12, TUSZ, anchor="lm", waga=900)
        KL.napis(d, (w * 0.5, h * 0.66), kwota, h * 0.22, (178, 60, 44), waga=900)
        d.line([(w * 0.6, h * 0.88), (w * 0.94, h * 0.88)], fill=(90, 90, 86, 230), width=2)
        d.line([(w * 0.64, h * 0.86), (w * 0.7, h * 0.78), (w * 0.74, h * 0.88), (w * 0.8, h * 0.8), (w * 0.88, h * 0.86)], fill=(50, 60, 110, 230), width=3)
    return warstwa(im, rys)


@klocek
def nozyczki(h=170, rozwarcie=0.5, seed=143):
    """Nożyczki ostrzami w lewo; rozwarcie 0..1; chwyt (uszy) w ułamku (0,86; 0,5)."""
    w, H = h, int(h * 0.62)
    a = math.radians(4 + 17 * rozwarcie)
    cx, cy = w * 0.52, H / 2
    parts = []
    for s in (1, -1):
        dx, dy = -math.cos(a) * w * 0.5, s * math.sin(a) * w * 0.5
        ux, uy = math.cos(a) * w * 0.28, -s * math.sin(a) * w * 0.34 - s * 9
        parts += [(P([(cx, cy - 6), (cx + dx, cy + dy), (cx, cy + 7)]), (190, 194, 198), dict(edge=1)), (L([(cx, cy), (cx + ux, cy + uy)], 9), (176, 72, 52), dict(edge=1)), (E(cx + ux * 1.36, cy + uy * 1.2, w * 0.095, w * 0.075), (176, 72, 52), dict(edge=1)), (E(cx + ux * 1.36, cy + uy * 1.2, w * 0.052, w * 0.038), (240, 232, 214), dict(cien=0.0))]
    parts.append((E(cx, cy, 5, 5), (110, 112, 116)))
    return sklej(w, H, parts, seed)


@klocek
def zaspa(w=500, h=90, kolor=(240, 244, 249), zanik=False, seed=145):
    """Kopczyk śniegu; zanik — dół arkusza rozpływa się w śniegu pod spodem."""
    r = random.Random(seed)
    pts = [(w * i / 16, h * (1 - math.sin(math.pi * i / 16) ** 0.7 * r.uniform(0.82, 0.96)) + 2) for i in range(17)]
    im = sklej(w, h, [(P(pts + [(w, h), (0, h)]), kolor, dict(edge=2, contrast=0.6, **G))], seed)
    if zanik:
        k = np.clip((h - np.arange(h)) / (h * 0.45), 0, 1)[:, None]
        im.putalpha(Image.fromarray((np.asarray(im.getchannel("A")) * k).astype(np.uint8)))
    return im


@klocek
def slad_opony(w=60, h=600, kolor=(120, 104, 74), zwez=0.25, alfa=200, seed=147):
    """Ślad bieżnika biegnący w głąb (zwężony ku górze): jodełka z klocków."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y, i = h, 0
    while y > 4:
        k = zwez + (1 - zwez) * (y / h) ** 1.2
        s, st = w / 2 * k, 20 * k + 2
        for z in (-1, 1):
            d.polygon([(w / 2 + z * s * 0.1, y), (w / 2 + z * s * 0.95, y - st * 0.5), (w / 2 + z * s * 0.95, y - st * 0.95), (w / 2 + z * s * 0.1, y - st * 0.45)], fill=tuple(kolor) + (alfa,))
        y -= st
        i += 1
    return im


@klocek
def strumien_kartek(w=300, h=120, n=14, seed=149):
    r = random.Random(seed)
    parts = []
    for i in range(n):
        x, y, a = r.uniform(30, w - 30), h - 12 - (h - 40) * r.random() ** 1.5 * math.sin(math.pi * (0.1 + 0.8 * r.random())), r.uniform(-0.4, 0.4)
        ww, hh = r.uniform(26, 44), r.uniform(9, 16)
        parts.append((P([(x - ww, y + a * ww * 0.4), (x + ww, y - a * ww * 0.4), (x + ww * 0.9, y + hh - a * ww * 0.4), (x - ww * 0.9, y + hh + a * ww * 0.4)]), mix((250, 246, 234), (226, 216, 196), r.random()), dict(edge=1, cien=0.35)))
    return sklej(w, h, parts, seed)


@klocek
def pudlo(w=200, h=150, kolor=(184, 146, 100), napis="", wieko=False, wstazka=None, seed=151):
    parts = [(R(4, h * (0.18 if wieko else 0.04), w - 4, h - 2), kolor, dict(edge=2, shade=0.14))]
    if wieko:
        parts.append((R(0, 2, w, h * 0.22), sh(kolor, 1.1), dict(edge=2)))
    if wstazka:
        parts.append((R(w * 0.45, 2, w * 0.55, h - 2), wstazka, dict(edge=1)))
    im = sklej(w, h, parts, seed)
    return warstwa(im, lambda d: KL.napis(d, (w / 2, h * 0.6), napis, min(h * 0.26, w * 1.3 / max(4, len(napis))), TUSZ, waga=900)) if napis else im


@klocek
def talerz_stoi(d=120, kolor=(244, 240, 228), wzor=(92, 122, 150), seed=161):
    """Talerz stojący na półce, przodem do nas: rant z malowanym paskiem."""
    c = d / 2
    return sklej(d, d, [(E(c, c, c - 2, c - 2), kolor, dict(edge=1, **G)), (E(c, c, c * 0.84, c * 0.84), wzor, dict(cien=0.1, **G)), (E(c, c, c * 0.76, c * 0.76), kolor, dict(cien=0.1, **G)), (E(c, c, c * 0.58, c * 0.58), sh(kolor, 0.94), dict(cien=0.25, **G))], seed)


NIEBA_LAK = {"lato": ((150, 196, 214), (238, 240, 214), (150, 176, 96), (118, 150, 82)), "swit": ((196, 206, 206), (246, 230, 190), (170, 184, 150), (143, 160, 138)),
             "zachod": ((224, 150, 88), (248, 224, 166), (150, 110, 62), (122, 90, 52)), "zima": ((150, 166, 184), (216, 224, 232), (238, 242, 247), (222, 230, 238)),
             "noc": ((18, 24, 46), (60, 72, 104), (34, 44, 62), (24, 32, 46)), "szary": ((168, 176, 180), (212, 214, 208), (150, 156, 138), (126, 134, 116))}


@klocek
def widok_lak(w=440, h=340, pora="lato", seed=171):
    """Widok za oknem na płaskowyż: niebo z gradientem, dwa pasma łagodnych wzgórz, łąka."""
    g, d_, k1, k2 = NIEBA_LAK[pora]
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(g)[None, None, :] * (1 - t) + np.array(d_)[None, None, :] * t
    im = Image.fromarray(np.repeat(np.clip(a, 0, 255), w, axis=1).astype(np.uint8)).convert("RGBA")
    parts = []
    for j, (y0, amp, kol) in enumerate(((0.52, 0.1, mix(k1, d_, 0.45)), (0.64, 0.08, k1), (0.8, 0.05, k2))):
        parts.append((P([(w * i / 20, h * (y0 - amp * math.sin(i * 0.42 + j * 2.1 + seed))) for i in range(21)] + [(w, h), (0, h)]), kol, dict(edge=2, kind="lisc", contrast=0.6)))
    im.alpha_composite(sklej(w, h, parts, seed))
    return im


@klocek
def niebo2(w=2800, h=780, gora=(150, 196, 214), dol=(238, 240, 214), chmury=None, n=7, gwiazdy=0, ksiezyc=None, slonce=None, seed=181):
    """Niebo z dwóch barw (papierowy gradient) z chmurami wyciętymi z papieru; gwiazdy — ile drobnych punktów; ksiezyc/slonce — (u, v, promień, barwa)."""
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.repeat(np.array(gora)[None, None, :] * (1 - t) + np.array(dol)[None, None, :] * t, w, axis=1).astype(np.float32)
    lum = KL.Z0.texture("gladki", w, h, seed)[..., None]
    im = Image.fromarray(np.clip(a * (1 + (lum - 1) * 0.5), 0, 255).astype(np.uint8)).convert("RGBA")
    r = random.Random(seed)
    parts = []
    for c in (ksiezyc, slonce):
        if c:
            parts.append((E(c[0] * w, c[1] * h, c[2], c[2]), c[3], dict(edge=2, **G)))
    if chmury:
        for i in range(n):
            x, y, s = w * (i + r.uniform(0.2, 0.8)) / n, h * r.uniform(0.08, 0.4), r.uniform(0.7, 1.4)
            parts.append((M(*[E(x + dx * s, y - dy * s, rr * s, rr * s * 0.62) for dx, dy, rr in ((-90, 0, 52), (-36, 18, 66), (34, 22, 72), (92, 2, 54), (0, -4, 80))]), sh(chmury, r.uniform(0.95, 1.04)), dict(edge=2, cien=0.25, **G)))
    if parts:
        im.alpha_composite(sklej(w, h, parts, seed))
    if gwiazdy:
        d = ImageDraw.Draw(im)
        for _ in range(gwiazdy):
            x, y, s = r.uniform(0, w), r.uniform(0, h * 0.6), r.uniform(1.0, 2.6)
            d.ellipse([x - s, y - s, x + s, y + s], fill=(244, 238, 210, 220))
    return im


@klocek
def dom_z_bliska(w=900, h=300, kamien=(126, 116, 104), rama=(58, 54, 56), dach=(92, 84, 80), wyciete=(1, 3), swiatlo=(246, 206, 126), jasne=None, snieg=False, drzwi=True, seed=183):
    """Ten sam dom na wzgórzu, bliżej: kamień, siedem wielkich szyb, płaski dach. Szyby z `wyciete` są naprawdę wycięte (za nimi stoi wnętrze i postać);
    jasne — które z pozostałych świecą (None: wszystkie)."""
    r = random.Random(seed)
    parts = [(P([(w * 0.02, h - 2), (w * 0.03, h * 0.66), (w * 0.97, h * 0.66), (w * 0.99, h - 2)]), kamien, dict(edge=2, shade=0.2)), (R(w * 0.04, h * 0.2, w * 0.24, h * 0.7), sh(kamien, 1.08), dict(edge=2)), (R(w * 0.235, h * 0.2, w * 0.965, h * 0.68), rama, dict(edge=1))]
    y = h * 0.7
    while y < h - 8:  # kamienie cokołu
        x = w * 0.04 + r.uniform(-10, 10)
        while x < w * 0.95:
            ww = r.uniform(34, 70)
            parts.append((R(x, y, min(x + ww, w * 0.97), y + h * 0.085), sh(kamien, r.uniform(0.86, 1.16)), dict(edge=1, cien=0.25)))
            x += ww + 4
        y += h * 0.1
    for yy in (0.27, 0.36, 0.45, 0.54, 0.62):
        x = w * 0.05
        while x < w * 0.225:
            ww = r.uniform(26, 50)
            parts.append((R(x, h * yy, min(x + ww, w * 0.235), h * (yy + 0.075)), sh(kamien, r.uniform(0.92, 1.2)), dict(edge=1, cien=0.25)))
            x += ww + 4
    if drzwi:
        parts += [(R(w * 0.1, h * 0.3, w * 0.19, h * 0.7), (92, 62, 44), dict(edge=2)), (R(w * 0.112, h * 0.33, w * 0.178, h * 0.5), (240, 204, 130) if (jasne is None) else (74, 84, 92), dict(edge=1, **G)), (E(w * 0.178, h * 0.54, 4, 4), (212, 176, 96))]
    for i in range(7):
        x0, y0, x1, y1 = okno_domu(i, w, h)
        if i not in wyciete:
            j = jasne is None or i in jasne
            parts.append((R(x0, y0, x1, y1), swiatlo if j else (78, 92, 102), dict(cien=0.2, **G)))
            if j:
                parts.append((R(x0, y0 + (y1 - y0) * 0.72, x1, y1), sh(swiatlo, 0.72), dict(cien=0.1, **G)))
    parts += [(P([(0, h * 0.1), (w - 2, h * 0.04), (w - 2, h * 0.13), (0, h * 0.2)]), dach, dict(edge=2, shade=0.1)), (R(w * 0.13, 1, w * 0.18, h * 0.13), sh(kamien, 0.9), dict(edge=1))]
    if snieg:
        parts.append((P([(0, h * 0.09), (w * 0.4, h * 0.03), (w - 2, 0), (w - 2, h * 0.07), (w * 0.6, h * 0.09), (0, h * 0.14)]), (242, 246, 250), dict(edge=1, **G)))
        parts += [(P([(x - 5, h * 0.12), (x + 5, h * 0.12), (x, h * 0.12 + r.uniform(12, 30))]), (226, 238, 246), dict(cien=0.1, **G)) for x in [w * u for u in (0.3, 0.36, 0.47, 0.55, 0.66, 0.73, 0.88)]]
    im = sklej(w, h, parts, seed)
    a = np.asarray(im.getchannel("A")).copy()
    for i in wyciete:
        x0, y0, x1, y1 = (int(v) for v in okno_domu(i, w, h))
        a[y0:y1, x0:x1] = 0
    im.putalpha(Image.fromarray(a))
    return im


def okno_domu(i, w=900, h=300):
    """Prostokąt i-tej szyby (0–6) na arkuszu domu."""
    s = 0.72 * w / 7
    return w * 0.24 + s * i + 5, h * 0.235, w * 0.24 + s * (i + 1) - 5, h * 0.655


@klocek
def kapelusz(typ="melonik", w=110, kolor=(66, 58, 56), wstazka=(150, 60, 50), seed=185):
    """Sam kapelusz (bez głowy): melonik | kapelusz | cylinder | beret | slomkowy."""
    h = {"melonik": 0.56, "kapelusz": 0.56, "cylinder": 0.9, "beret": 0.42, "slomkowy": 0.44}[typ]
    h = int(w * h)
    if typ == "beret":
        parts = [(E(w / 2, h * 0.52, w * 0.46, h * 0.4), kolor, dict(edge=2)), (R(w * 0.48, 1, w * 0.53, h * 0.18), kolor), (R(w * 0.22, h * 0.76, w * 0.78, h * 0.94), sh(kolor, 0.7), dict(edge=1))]
    else:
        g = {"melonik": 0.3, "kapelusz": 0.27, "cylinder": 0.26, "slomkowy": 0.29}[typ]
        kor = M(R(w * (0.5 - g), h * 0.4, w * (0.5 + g), h * 0.88), E(w / 2, h * 0.42, w * g, h * 0.38)) if typ == "melonik" else (P([(w * (0.5 - g), h * 0.88), (w * (0.52 - g), h * 0.1), (w * 0.46, h * 0.18), (w * (0.48 + g), h * 0.06), (w * (0.5 + g), h * 0.88)]) if typ == "kapelusz" else R(w * (0.5 - g), 3, w * (0.5 + g), h * 0.88))
        parts = [(kor, kolor, dict(edge=2, shade=0.14)), (R(w * (0.5 - g), h * 0.68, w * (0.5 + g), h * 0.82), wstazka, dict(edge=1)), (E(w / 2, h * 0.89, w * 0.48, h * 0.1 if typ != "cylinder" else h * 0.07), sh(kolor, 0.9), dict(edge=2))]
    return sklej(w, h, parts, seed)


@klocek
def miotla(h=260, seed=187):
    w = int(h * 0.26)
    parts = [(R(w / 2 - 4, 2, w / 2 + 4, h * 0.72), (150, 108, 70), dict(edge=1)), (R(w * 0.26, h * 0.7, w * 0.74, h * 0.76), (150, 60, 50), dict(edge=1))]
    for i in range(9):
        parts.append((P([(w * (0.28 + 0.05 * i), h * 0.75), (w * (0.33 + 0.05 * i), h * 0.75), (w * (0.1 + 0.1 * i), h - 2), (w * (0.02 + 0.1 * i), h - 2)]), sh((214, 176, 100), 0.88 + 0.05 * (i % 4)), dict(edge=1, cien=0.25)))
    return sklej(w, h, parts, seed)


@klocek
def skrzynka(w=110, h=240, kolor=(92, 112, 132), otwarta=0.0, seed=189):
    """Skrzynka na listy na słupku: okrągły daszek, klapka z przodu (otwarta 0..1 — klapka uchylona)."""
    parts = [(R(w / 2 - 9, h * 0.36, w / 2 + 9, h), (120, 92, 66), dict(edge=1)), (M(R(6, h * 0.14, w - 6, h * 0.4), E(w / 2, h * 0.15, w / 2 - 6, h * 0.13)), kolor, dict(edge=2, shade=0.14)),
             (R(18, h * 0.19, w - 18, h * 0.24), (36, 40, 46), dict(cien=0.0)), (P([(16, h * 0.18 - 26 * otwarta), (w - 16, h * 0.18 - 26 * otwarta), (w - 18, h * 0.245 - 30 * otwarta), (18, h * 0.245 - 30 * otwarta)]), sh(kolor, 1.25), dict(edge=1))]
    im = sklej(w, h, parts, seed)
    return warstwa(im, lambda d: KL.napis(d, (w / 2, h * 0.32), "MAIL", w * 0.2, (240, 232, 208), waga=900))


@klocek
def koperta_tyl(w=330, h=210, kolor=(236, 222, 190), otwarta=True, seed=191):
    """Tył koperty: skosy klapek; otwarta — widać wnętrze i klapkę odchyloną do góry (jeden arkusz, przód osobno: przod_koperty)."""
    g = h * 0.4 if otwarta else 0
    H = int(h + g)
    parts = []
    if otwarta:
        parts.append((P([(6, g + 6), (w / 2, 4), (w - 6, g + 6)]), sh(kolor, 0.84), dict(edge=2)))
    parts.append((R(2, g, w - 2, H - 2), sh(kolor, 0.7), dict(edge=2, **G)))
    return sklej(w, H, parts, seed)


@klocek
def przod_koperty(w=330, h=210, kolor=(236, 222, 190), seed=193):
    """Kieszeń koperty od tyłu: dwa boczne skosy i dolny trójkąt; u góry wycięcie w V, za które wpada zawartość."""
    return sklej(w, h, [(P([(2, 4), (w * 0.52, h * 0.56), (2, h - 2)]), sh(kolor, 0.95), dict(edge=1)), (P([(w - 2, 4), (w * 0.48, h * 0.56), (w - 2, h - 2)]), sh(kolor, 0.95), dict(edge=1)), (P([(2, h - 2), (w / 2, h * 0.42), (w - 2, h - 2)]), kolor, dict(edge=2, cien=0.4))], seed)


@klocek
def kwiaty(w=180, h=90, kolory=((226, 176, 78), (204, 98, 96), (244, 240, 226)), lisc=(120, 146, 96), seed=195):
    """Kępa kwiatów polnych (kwietnik w oponie)."""
    r = random.Random(seed)
    parts = []
    for i in range(16):
        x = w * (0.1 + 0.8 * i / 15)
        t_ = r.uniform(0.0, 0.5) * h
        parts.append((P([(x - 4, h), (x + 4, h), (x + r.uniform(-16, 16), t_ + 8)]), sh(lisc, r.uniform(0.8, 1.2)), dict(edge=1, cien=0.2)))
        if i % 2 == 0:
            for k in range(5):
                parts.append((E(x + 7 * math.cos(k * 1.257), t_ + 12 + 7 * math.sin(k * 1.257), 6, 6), kolory[(i // 2) % len(kolory)], dict(cien=0.15)))
            parts.append((E(x, t_ + 12, 4, 4), (240, 210, 110)))
    return sklej(w, h, parts, seed)
