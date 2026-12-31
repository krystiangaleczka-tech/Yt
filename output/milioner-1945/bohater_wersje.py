"""Trzy bardziej kreskówkowe wersje głównego bohatera do wyboru (reżyser 31.12.2026: „zrób tego głównego bohatera bardziej
kreskówkowego, zrób 3 różne wersje”). Papier i klej zostają, każdy wycinek ma własny kontur tuszem.

Stałe cechy postaci: owalne brązowe okulary, wąs i bródka, potargana grzywka, bluza z szerokim kapturem, limonkowa koszulka.
Oczy bez białek (Wytyczne 1.38): jasne są szkła okularów z papieru, a na nich leżą same źrenice.

python3 bohater_wersje.py → build/wersje/plansza.png i osobne wycinki wersja_1..3.png
"""
import math
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("KRESKOWKA", "1")  # spokojniejsza faktura papieru
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import lalka as L
import rysunki as R
from lalka import K, P, Z, krzywa, px, sh

HERE = Path(__file__).resolve().parent
TUSZ = (20, 17, 27)
SKORA, WL, BLUZA, LIM = (244, 206, 172), (56, 39, 35), (134, 114, 104), (188, 212, 40)
SZKLO, OPR, CZARNE, BUT, ZAR = (252, 246, 228), (74, 36, 26), (52, 52, 64), (222, 212, 192), (112, 74, 52)
MINY = ("neutral", "radosc", "zdziwienie")


def obrot(q, k, x=0, y=0, s=1.0):
    c, d = math.cos(math.radians(k)), math.sin(math.radians(k))
    return [(x + s * (a * c - b * d), y + s * (a * d + b * c)) for a, b in q]


def elipsa(x, y, rx, ry, n=40, k=0):
    return obrot([(rx * math.cos(2 * math.pi * j / n), ry * math.sin(2 * math.pi * j / n)) for j in range(n)], k, x, y)


def rura(os_, w0, w1):
    """Wygięta rurka (ręka, noga): oś przez punkty, szerokość od w0 do w1."""
    p = [os_[0]] + list(os_) + [os_[-1]]
    s = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for j in range(10):
            t = j / 10
            s.append(tuple(0.5 * (2 * f + (g - e) * t + (2 * e - 5 * f + 4 * g - h) * t * t + (3 * f - e - 3 * g + h) * t ** 3) for e, f, g, h in zip(a, b, c, d)))
    s.append(os_[-1])
    l, r = [], []
    for j, (x, y) in enumerate(s):
        a, b = s[max(0, j - 1)], s[min(len(s) - 1, j + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        w = (w0 + (w1 - w0) * j / (len(s) - 1)) / 2
        l.append((x - dy / n * w, y + dx / n * w))
        r.append((x + dy / n * w, y - dx / n * w))
    return l + r[::-1]


class Arkusz:
    """Płótno w jednostkach lalki z początkiem w (ox, oy)."""

    def __init__(self, w, h, ox, oy):
        self.w, self.h, self.ox, self.oy, self.n = w, h, ox, oy, 0
        self.im = Image.new("RGBA", (px(w), px(h)), (0, 0, 0, 0))

    def o(self, q):
        return [(x + self.ox, y + self.oy) for x, y in q]

    def wyc(self, q, kol, tusz=2.0, edge=2, rodz="gladki", klip=None, cien=0.35, rough=1.2, contrast=0.8, bez=None):
        """Papierowy wycinek z konturem; zwraca maskę (do kreskowania i przycinania). bez=(x, y, r): przy zawiasie bez tuszu."""
        self.n += 1
        m = Z.rough_mask(P(self.o(q)), px(self.w), px(self.h), rough, 900 + self.n)
        if klip is not None:
            m = ImageChops.multiply(m, klip)
        t = Z.paper(m, kol, rodz, 900 + self.n, edge=edge, contrast=contrast)
        if tusz:
            a = m.filter(ImageFilter.GaussianBlur(px(tusz) * 0.8)).point(lambda v: min(255, max(0, (v - 14) * 9)))
            if bez:
                g = Image.new("L", a.size, 255)
                ImageDraw.Draw(g).polygon([(px(x), px(y)) for x, y in self.o(elipsa(bez[0], bez[1], bez[2], bez[2]))], fill=0)
                a = ImageChops.multiply(a, g.filter(ImageFilter.GaussianBlur(px(3))))
            k = Image.new("RGBA", t.size, TUSZ + (0,))
            k.putalpha(a)
            k.alpha_composite(t)
            t = k
        self.im = L.klej(self.im, t, cien)
        return m

    def linia(self, q, gr, kol=TUSZ, klip=None, a=255):
        w = Image.new("L", self.im.size, 0)
        d = ImageDraw.Draw(w)
        z = [(px(x), px(y)) for x, y in self.o(q)]
        d.line(z, fill=a, width=max(1, px(gr)), joint="curve")
        for x, y in (z[0], z[-1]):
            r = px(gr) / 2
            d.ellipse([x - r, y - r, x + r, y + r], fill=a)
        w = w.filter(ImageFilter.GaussianBlur(0.8))
        t = Image.new("RGBA", self.im.size, kol + (0,))
        t.putalpha(ImageChops.multiply(w, klip) if klip is not None else w)
        self.im.alpha_composite(t)

    def plama(self, q, kol=TUSZ, klip=None, a=255):
        w = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(w).polygon([(px(x), px(y)) for x, y in self.o(q)], fill=a)
        w = w.filter(ImageFilter.GaussianBlur(0.8))
        t = Image.new("RGBA", self.im.size, kol + (0,))
        t.putalpha(ImageChops.multiply(w, klip) if klip is not None else w)
        self.im.alpha_composite(t)

    def kreski(self, linie, gr, kol, klip, a=170):
        for q in linie:
            self.linia(q, gr, kol, klip, a)

    def rumieniec(self, x, y, r, klip):
        b = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(b).polygon([(px(u), px(v)) for u, v in self.o(elipsa(x, y, r, r * 0.62))], fill=120)
        t = Image.new("RGBA", self.im.size, (226, 96, 84, 0))
        t.putalpha(ImageChops.multiply(b.filter(ImageFilter.GaussianBlur(px(r * 0.22))), klip))
        self.im.alpha_composite(t)


luk = lambda x, y, rx, h, n=12: [(x - rx + 2 * rx * j / n, y - h * math.sin(math.pi * j / n)) for j in range(n + 1)]


def usta(A, mina, x, y, s, broda=None):
    """Uśmieszek, wielki śmiech z zębami albo „o”."""
    if mina == "neutral":
        A.linia([(x - 24 * s, y - 2 * s), (x - 10 * s, y + 4 * s), (x + 8 * s, y + 4 * s), (x + 24 * s, y - 5 * s), (x + 29 * s, y - 10 * s)], 3.6 * s ** 0.4)
    elif mina == "radosc":
        q = krzywa([(x - 36 * s, y - 10 * s), (x, y - 4 * s), (x + 36 * s, y - 10 * s), (x + 27 * s, y + 17 * s), (x, y + 32 * s), (x - 27 * s, y + 17 * s)], 8)
        m = A.wyc(q, (110, 34, 36), 2.2, 0, cien=0)
        A.plama([(x - 40 * s, y - 14 * s), (x + 40 * s, y - 14 * s), (x + 34 * s, y + 5 * s), (x, y + 10 * s), (x - 34 * s, y + 5 * s)], (252, 247, 232), m)
        A.plama(elipsa(x, y + 32 * s, 19 * s, 12 * s), (222, 96, 88), m)
    else:
        A.wyc(elipsa(x, y + 7 * s, 12 * s, 16 * s), (110, 34, 36), 2.4, 0, cien=0)


# ---------- 1: wielka głowa ----------
def glowa1(mina):
    A = Arkusz(300, 350, 150, 186)
    for z in (-1, 1):
        A.wyc(elipsa(z * 100, 16, 21, 27), sh(SKORA, 0.94))
        A.linia([(z * 100, 4), (z * 107, 14), (z * 101, 26)], 2.2, (150, 88, 62))
    f = A.wyc(krzywa([(0, -126), (66, -114), (102, -56), (103, 8), (85, 62), (48, 110), (0, 128), (-48, 110), (-85, 62), (-103, 8), (-102, -56), (-66, -114)], 8), SKORA)
    A.rumieniec(-68, 50, 25, f); A.rumieniec(68, 50, 25, f)
    # bródka i wąs jako dwa duże wycinki
    bro = A.wyc(krzywa([(-50, 62), (-40, 78), (-30, 98), (0, 101), (30, 98), (40, 78), (50, 62), (66, 78), (50, 112), (0, 134), (-50, 112), (-66, 78)], 7), ZAR, 0, 0, klip=f, cien=0.2)
    A.kreski([[(x, 80 + abs(x) * -0.1 + 16), (x * 0.94, 124 - abs(x) * 0.3)] for x in range(-54, 55, 9)], 2, sh(ZAR, 0.55), bro)
    usta(A, mina, 0, 81, 1.0)
    w = A.wyc(krzywa([(0, 57), (14, 51), (32, 56), (48, 70), (26, 69), (0, 66), (-26, 69), (-48, 70), (-32, 56), (-14, 51)], 7), sh(ZAR, 0.78), 1.6, 0)
    A.kreski([[(x, 54), (x * 1.12, 70)] for x in range(-36, 37, 9)], 1.7, sh(ZAR, 0.42), w)
    A.wyc(krzywa([(0, 26), (13, 32), (18, 45), (0, 53), (-18, 45), (-13, 32)], 8), sh(SKORA, 1.03), 1.8)
    # okulary: wielkie szkła są oczami
    ry = 41 if mina == "zdziwienie" else 36
    for z in (-1, 1):
        A.linia([(z * 82, -4), (z * 103, -8)], 6, OPR)
        s = A.wyc(elipsa(z * 44, 2, 42, ry), SZKLO, 0, 0, cien=0.4)
        if mina == "radosc":
            A.linia(luk(z * 44, 12, 22, 20), 6.5, TUSZ)
        else:
            r = 11 if mina == "zdziwienie" else 17
            x, y = z * 44 - z * 7, 2 if mina == "zdziwienie" else 5
            A.plama(elipsa(x, y, r, r * 1.25), TUSZ, s)
            A.plama(elipsa(x + r * 0.36, y - r * 0.5, r * 0.34, r * 0.34), (255, 252, 240), s)
        A.linia(elipsa(z * 44, 2, 42, ry) + elipsa(z * 44, 2, 42, ry)[:2], 6.4, OPR)
        A.linia([(z * 44 - 27, -6), (z * 44 - 16, -20)], 3.4, (255, 255, 255))
        d = {"neutral": 0, "radosc": -7, "zdziwienie": -17}[mina]
        A.wyc(obrot([(-28, -5), (24, -8), (29, 1), (-26, 7)], z * (7 if mina != "neutral" else (5 if z > 0 else -3)) , z * 46, -50 + d - (6 if z > 0 and mina == "neutral" else 0), 1) if z > 0 else
              obrot([(28, -5), (-24, -8), (-29, 1), (26, 7)], -7 if mina != "neutral" else -2, -46, -50 + d), WL, 1.2, 0, cien=0.2)
    A.linia(luk(0, -2, 6, 5), 6.4, OPR)
    h = A.wyc([(-104, 2), (-116, -52), (-112, -92), (-122, -112), (-94, -118), (-92, -146), (-66, -134), (-46, -168), (-24, -144), (2, -178), (20, -146), (50, -168), (62, -138), (92, -148), (94, -116), (120, -112), (111, -86), (116, -48), (104, 2),
                (96, -34), (88, -66), (76, -52), (64, -78), (46, -56), (32, -82), (14, -58), (-2, -84), (-20, -57), (-38, -82), (-54, -56), (-70, -78), (-82, -52), (-92, -64), (-97, -34)], WL, 2.2, 0, contrast=1.2)
    A.kreski([[(x * 0.62, -150 + abs(x) * 0.16), (x * 0.86, -112), (x, -74 + (x % 3) * 4)] for x in range(-100, 101, 13)], 2.4, (24, 15, 15), h, 210)
    A.kreski([[(x * 0.6, -138 + abs(x) * 0.18), (x * 0.82, -104)] for x in range(-92, 93, 26)], 2.6, (126, 92, 78), h, 170)
    return A


# ---------- 2: gumowy z kreskówek lat 40. ----------
def glowa2(mina):
    A = Arkusz(300, 350, 150, 186)
    for z in (-1, 1):
        A.wyc(elipsa(z * 92, 8, 21, 22), SKORA)
        A.linia(luk(z * 94, 14, 8, 12), 2.4, (150, 88, 62))
    f = A.wyc(krzywa([(0, -100), (52, -90), (83, -46), (84, 4), (86, 42), (58, 88), (0, 104), (-58, 88), (-86, 42), (-84, 4), (-83, -46), (-52, -90)], 9), SKORA, 2.4, 0)
    A.rumieniec(-64, 44, 19, f); A.rumieniec(64, 44, 19, f)
    # okulary okrągłe, oczy „z wyciętym kawałkiem tortu”
    for z in (-1, 1):
        s = A.wyc(elipsa(z * 35, -12, 33, 39), SZKLO, 0, 0, cien=0.3)
        if mina == "radosc":
            A.linia(luk(z * 34, 4, 17, 25), 7, TUSZ)
        else:
            r, h = (13, 27) if mina == "neutral" else (10, 17)
            x, y = z * 27, -8 if mina == "neutral" else -12
            A.plama(elipsa(x, y, r, h), TUSZ, s)
            A.plama([(x, y), (x + 30, y - 34), (x + 34, y - 8)], SZKLO, s)
        A.linia(elipsa(z * 35, -12, 33, 39) + elipsa(z * 35, -12, 33, 39)[:2], 4.6, OPR)
        A.linia([(z * 67, -20), (z * 87, -18)], 4.6, OPR)
        d = {"neutral": 0, "radosc": -6, "zdziwienie": -18}[mina]
        A.linia([(z * 16, -61 + d), (z * 26, -67 + d), (z * 40, -68 + d), (z * 54, -60 + d)], 7, WL)
    A.linia(luk(0, -14, 4, 4), 4.6, OPR)
    y = 62
    if mina == "neutral":  # szeroki uśmiech z dołeczkami
        A.linia([(-46, y - 8), (-28, y + 8), (0, y + 14), (28, y + 8), (46, y - 8)], 4.2)
        for z in (-1, 1):
            A.linia([(z * 41, y - 15), (z * 47, y - 8), (z * 54, y - 10)], 3.6)
    else:
        usta(A, mina, 0, y + 4 if mina == "radosc" else y + 6, 1.18)
    for z in (-1, 1):  # podkręcony wąsik
        A.wyc(krzywa([(z * 1, 42), (z * 16, 38), (z * 34, 46), (z * 50, 38), (z * 56, 28), (z * 58, 42), (z * 42, 56), (z * 18, 53), (z * 1, 50)], 7), sh(ZAR, 0.62), 1.2, 0, cien=0.2)
    A.wyc(krzywa([(0, 25), (17, 27), (21, 36), (0, 44), (-21, 36), (-17, 27)], 9), (236, 160, 130), 2.4, 0)
    A.plama(elipsa(-7, 31, 5, 3, k=-15), (255, 236, 216))
    A.wyc(krzywa([(-20, 90), (0, 95), (20, 90), (12, 110), (3, 126), (-9, 110)], 7), sh(ZAR, 0.62), 1.6, 0)
    h = A.wyc(krzywa([(-90, -8), (-100, -56), (-80, -104), (-34, -126), (-20, -158), (2, -128), (30, -160), (36, -126), (72, -138), (68, -108), (98, -64), (90, -8), (80, -40), (66, -72), (48, -62), (38, -84), (16, -70), (0, -90), (-20, -72), (-42, -86), (-56, -64), (-76, -56), (-82, -34)], 7), WL, 2.4, 0, contrast=1.0)
    A.linia([(-66, -92), (-44, -110), (-20, -116)], 5, (122, 88, 74), h, 220)
    A.linia([(-76, -76), (-72, -84)], 5, (122, 88, 74), h, 220)
    return A


# ---------- 3: ostra karykatura ----------
POWIEKA = 0.4  # dolna krawędź powieki nad środkiem oka; reżyser 31.12 dwa razy: „minimalnie bardziej przymknij”, „jeszcze minimalnie w dół” (było −5.5, potem −2.4)


def glowa3(mina, wzrok=(0, 0), mrug=False, kapelusz=False):
    """Wybrana postać. wzrok: przesunięcie źrenic; kapelusz: czupryna spłaszczona pod rondem cylindra."""
    A = Arkusz(300, 390, 150, 200)
    A.wyc(krzywa([(-60, -22), (-84, -30), (-94, -8), (-84, 22), (-58, 28)], 7), sh(SKORA, 0.92))
    A.linia([(-80, -14), (-72, -2), (-80, 10)], 2.6, (150, 88, 62))
    A.wyc(krzywa([(58, -20), (72, -26), (78, -6), (70, 18), (56, 24)], 7), sh(SKORA, 0.92))
    f = A.wyc([(-62, -96), (60, -100), (66, -20), (60, 44), (44, 100), (20, 132), (-12, 134), (-38, 102), (-58, 46), (-66, -20)], SKORA, 2.6, 2)
    A.kreski([[(60 - j * 0.6, 8 + j * 11), (36 - j * 1.2, 16 + j * 11)] for j in range(8)], 2.2, (176, 98, 70), f, 200)  # cień kreskowany
    A.kreski([[(-60 + j * 0.4, -84 + j * 9), (-46, -80 + j * 9)] for j in range(3)], 2.2, (176, 98, 70), f, 150)
    bro = A.wyc([(-60, 40), (-44, 62), (-32, 90), (-8, 98), (22, 96), (38, 72), (62, 38), (57, 80), (40, 112), (18, 140), (4, 150), (-10, 141), (-36, 112), (-55, 80)], ZAR, 2.4, 0, cien=0.25)
    A.kreski([[(x, 70 + 30 * (1 - abs(x) / 60)), (x * 0.66 + 2, 136 - abs(x) * 0.8)] for x in range(-54, 58, 8)], 2.3, sh(ZAR, 0.45), bro, 220)
    usta(A, mina, -2, 84 if mina != "zdziwienie" else 78, 0.92)
    w = A.wyc([(-2, 54), (18, 50), (42, 62), (54, 78), (28, 74), (0, 68), (-30, 74), (-56, 78), (-44, 62), (-20, 50)], sh(ZAR, 0.7), 2, 0, cien=0.25)
    A.kreski([[(x, 54), (x * 1.18, 76)] for x in range(-42, 43, 8)], 2, sh(ZAR, 0.32), w, 220)
    # różne szkła, ciężkie powieki, jedna brew wysoko
    for x, y, rx, ry, br, kb in ((-32, -18, 31, 25, -56, 9), (34, -20, 27, 23, -62, -15)):
        if mina == "zdziwienie":
            ry += 6
        s = A.wyc(elipsa(x, y, rx, ry), SZKLO, 0, 0, cien=0.35)
        if mina == "radosc":
            A.linia(luk(x, y + 8, 15, 15), 6, TUSZ)
        else:
            r = 8 if mina == "neutral" else 6
            A.plama(elipsa(x + (5 if wzrok == (0, 0) else 1.5 * wzrok[0]), y + (4 if mina == "neutral" else 0) + wzrok[1] * 0.8, r, r * 1.2), TUSZ, s)
            if mina == "neutral" or mrug:  # powieka: cwaniackie spojrzenie
                p = y + (11 if mrug else POWIEKA)
                A.plama([(x - 40, y - 40), (x + 40, y - 40), (x + 40, p - 1.5), (x - 40, p + 1.5)], sh(SKORA, 0.86), s)
                A.linia([(x - 40, p + 1.5), (x + 40, p - 1.5)], 3.4, TUSZ, s)
        A.linia(elipsa(x, y, rx, ry) + elipsa(x, y, rx, ry)[:2], 5.6, OPR)
        d = {"neutral": 0, "radosc": -4, "zdziwienie": -15}[mina]
        kb = kb if mina == "neutral" else (-10 if x < 0 else 10)
        A.wyc(obrot([(-28, -4), (-4, -11), (28, -5), (25, 5), (-2, 0), (-26, 7)], kb, x, br + d), WL, 1.4, 0, cien=0.2)
    A.linia([(-3, -19), (2, -23), (8, -21)], 5.6, OPR)
    A.linia([(-62, -22), (-74, -24)], 5.6, OPR); A.linia([(60, -24), (68, -25)], 5.6, OPR)
    n = A.wyc([(0, -14), (9, -10), (15, 14), (32, 36), (26, 50), (6, 52), (-14, 49), (-15, 40), (-4, 26)], sh(SKORA, 1.03), 2.4, 2, rough=1.0)
    A.kreski([[(10 + j * 3.4, 6 + j * 8), (2 + j * 3, 10 + j * 8)] for j in range(5)], 2, (176, 98, 70), n, 220)
    czub = lambda q: [(x, max(y, -118)) for x, y in q] if kapelusz else q
    h = A.wyc(czub([(-68, -36), (-80, -84), (-74, -120), (-96, -132), (-66, -146), (-74, -172), (-38, -160), (-22, -192), (0, -164), (30, -194), (40, -162), (76, -182), (74, -150), (106, -150), (86, -122), (104, -106), (78, -92), (70, -40),
                (58, -76), (46, -94), (32, -74), (20, -98), (2, -72), (-12, -96), (-28, -70), (-40, -94), (-52, -72)]), WL, 2.6, 0, contrast=1.2)
    r = random.Random(5)
    A.kreski([[(x * 0.7 + 4, -168 + abs(x) * 0.2), (x * 0.92 + r.uniform(-4, 4), -126), (x + 2, -92 + r.uniform(-8, 8))] for x in range(-72, 76, 9)], 2.6, (20, 13, 14), h, 230)
    A.kreski([[(x * 0.7, -160 + abs(x) * 0.2), (x * 0.86, -128)] for x in range(-60, 70, 20)], 2.8, (134, 98, 82), h, 200)
    return A


# ---------- dłonie i długopis ----------
def dlugopis(A, x, y, k, s=1.0):
    g = lambda q: obrot(q, k, x, y, s)
    A.wyc(g([(-6, -64), (6, -64), (1.5, -86), (-1.5, -86)]), (222, 178, 84), 1.6, 0)
    A.wyc(g([(-9, 48), (9, 48), (10, -62), (-10, -62)]), (202, 210, 220), 2, 2)
    A.wyc(g([(-10.5, -18), (10.5, -18), (10.5, -8), (-10.5, -8)]), (222, 178, 84), 1.2, 0, cien=0.1)
    A.plama(g(elipsa(0, -87, 3.4, 4.4)), (30, 62, 168))


def piesc(A, x, y, k, s, kol, zn=1, n=4):
    """Pięść trzymająca długopis: kłąb, palce jeden nad drugim, kciuk."""
    g = lambda q: obrot([(a * zn, b) for a, b in q], k, x, y, s)
    A.wyc(g(krzywa([(-20, -22), (6, -26), (18, -10), (18, 16), (2, 28), (-18, 24), (-24, 0)], 8)), kol, 2, 2)
    for j in range(n):
        A.wyc(g(elipsa(5, -20 + j * 40 / (n - 1), 15, 24 / n + 2.2, k=-6)), sh(kol, 1.02), 1.7, 0, cien=0.2)
    A.wyc(g(krzywa([(-20, 6), (-8, -10), (8, -14), (12, -6), (0, 2), (-10, 14)], 7)), sh(kol, 1.0), 1.7, 0, cien=0.25)


def otwarta(A, x, y, k, s, kol, zn=1, n=3):
    g = lambda q: obrot([(a * zn, b) for a, b in q], k, x, y, s)
    A.wyc(g(elipsa(20, 6, 8, 17, k=-38)), kol, 1.8, 0)
    for j in range(n):
        u = (j - (n - 1) / 2)
        A.wyc(g(elipsa(u * 30 / n, 28 - abs(u) * 4, 15 / n + 3.4, 18, k=-u * 9)), kol, 1.8, 0, cien=0.2)
    A.wyc(g(krzywa([(-18, -14), (0, -20), (18, -14), (20, 10), (0, 22), (-20, 10)], 8)), sh(kol, 1.02), 1.8, 2, cien=0.2)


# ---------- całe postacie: (arkusz, środek głowy) ----------
def doklej_glowe(A, G, x, y, k=0):
    g = G.im.rotate(-k, Image.BICUBIC, center=(px(G.ox), px(G.oy)))
    t = Image.new("RGBA", A.im.size, (0, 0, 0, 0))
    t.alpha_composite(g, (px(A.ox + x - G.ox), px(A.oy + y - G.oy)))
    A.im = L.klej(A.im, t, 0.55)


def bluza(A, q, seed_linie=()):
    return A.wyc(q, BLUZA, 2.4, 3, "gnieciony", contrast=0.9)


def postac1(mina="neutral"):
    A = Arkusz(520, 800, 250, 0)
    for z in (-1, 1):
        A.wyc(krzywa([(z * 6, 600), (z * 60, 600), (z * 56, 700), (z * 10, 700)], 3), CZARNE, 2.2, 2, "gnieciony")
        A.wyc(krzywa([(z * 4, 704), (z * 22, 684), (z * 52, 686), (z * 80, 708), (z * 76, 730), (z * 8, 730)], 7), BUT, 2.4, 3)
        A.linia([(z * 8, 722), (z * 77, 722)], 2.4, sh(BUT, 0.55))
    A.wyc(rura([(-72, 458), (-136, 494), (-140, 556), (-80, 572)], 44, 36), sh(BLUZA, 0.95), 2.4, 3, "gnieciony")
    m = bluza(A, krzywa([(0, 428), (62, 436), (86, 480), (92, 560), (88, 618), (0, 628), (-88, 618), (-92, 560), (-86, 480), (-62, 436)], 8))
    A.wyc([(-90, 602), (90, 602), (85, 628), (-85, 628)], sh(BLUZA, 0.8), 2, 2)
    A.kreski([[(x, 606), (x, 624)] for x in range(-80, 81, 10)], 1.8, sh(BLUZA, 0.45), m)
    A.wyc(krzywa([(-44, 548), (44, 548), (58, 596), (-58, 596)], 3), sh(BLUZA, 1.07), 1.8, 2)
    A.wyc([(-34, 424), (34, 424), (4, 512), (-6, 512)], LIM, 1.8, 2)
    A.wyc(krzywa([(-26, 404), (26, 404), (22, 440), (0, 450), (-22, 440)], 6), sh(SKORA, 0.86), 1.6, 0)
    for z in (-1, 1):
        A.wyc(krzywa([(z * 26, 414), (z * 66, 420), (z * 92, 452), (z * 80, 484), (z * 44, 500), (z * 4, 536), (z * -3, 520), (z * 20, 470)], 8), sh(BLUZA, 1.14), 2.2, 3, "gnieciony")
    otwarta(A, -74, 574, -70, 0.95, SKORA, -1)
    dlugopis(A, 158, 372, 8, 1.15)
    A.wyc(rura([(70, 468), (132, 494), (164, 440), (160, 404)], 50, 40), sh(BLUZA, 1.0), 2.4, 3, "gnieciony")
    A.wyc(rura([(163, 420), (160, 398)], 48, 48), sh(BLUZA, 0.8), 2, 2)
    piesc(A, 158, 372, 4, 1.05, SKORA)
    doklej_glowe(A, glowa1(mina), 0, 292, -3)
    return A


def postac2(mina="neutral"):
    A = Arkusz(520, 800, 250, 0)
    REK = (250, 244, 228)
    for q, sx in (([(-26, 560), (-34, 620), (-20, 660), (-40, 706)], -58), ([(26, 560), (44, 612), (26, 660), (50, 706)], 70)):
        A.wyc(rura(q, 27, 23), CZARNE, 2.4, 0)
        z = -1 if sx < 0 else 1
        A.wyc(krzywa([(sx - z * 32, 712), (sx - z * 26, 692), (sx + z * 4, 690), (sx + z * 26, 700), (sx + z * 48, 698), (sx + z * 58, 718), (sx + z * 46, 734), (sx - z * 30, 734)], 8), BUT, 2.6, 0)
        A.plama(elipsa(sx + z * 30, 708, 10, 4), (255, 252, 240))
    A.wyc(rura([(-54, 420), (-116, 440), (-132, 506), (-74, 532)], 30, 24), BLUZA, 2.4, 0)
    m = bluza(A, krzywa([(0, 380), (44, 388), (66, 430), (88, 500), (84, 562), (44, 584), (0, 588), (-44, 584), (-84, 562), (-88, 500), (-66, 430), (-44, 388)], 9))
    A.wyc(krzywa([(-84, 552), (-40, 572), (0, 576), (40, 572), (84, 552), (82, 574), (40, 594), (0, 598), (-40, 594), (-82, 574)], 7), sh(BLUZA, 0.78), 2.2, 0)
    A.wyc(krzywa([(-28, 378), (28, 378), (20, 424), (0, 462), (-20, 424)], 7), LIM, 2, 0)
    for z in (-1, 1):
        A.wyc(krzywa([(z * 18, 374), (z * 52, 380), (z * 74, 412), (z * 52, 440), (z * 26, 458), (z * 2, 486), (z * -3, 472), (z * 16, 420)], 8), sh(BLUZA, 1.16), 2.2, 0)
    A.wyc(elipsa(-80, 532, 17, 21, k=20), REK, 2.2, 0)
    otwarta(A, -66, 540, -60, 1.12, REK, -1)
    dlugopis(A, 176, 300, 14, 1.2)
    A.wyc(rura([(56, 420), (112, 470), (178, 446), (166, 384), (176, 336)], 30, 24), BLUZA, 2.4, 0)
    A.wyc(elipsa(176, 336, 24, 12, k=8), REK, 2.2, 0)
    piesc(A, 176, 302, 8, 1.2, REK, n=3)
    A.wyc(rura([(0, 392), (0, 360)], 40, 40), sh(SKORA, 0.86), 1.8, 0)
    doklej_glowe(A, glowa2(mina), 0, 268, 5)
    return A


def poly(A):
    """Szeroki kaptur rozłożony na ramionach."""
    for z in (-1, 1):
        k = A.wyc([(z * 22, 338), (z * 50, 340), (z * 88, 366), (z * 122, 398), (z * 84, 418), (z * 54, 436), (z * 8, 496), (z * -5, 480), (z * 20, 420)], sh(BLUZA, 1.15), 2.6, 3, "gnieciony")
        A.kreski([[(z * (40 + j * 9), 362 + j * 5), (z * (32 + j * 7), 418 - j * 1)] for j in range(5)], 2, sh(BLUZA, 0.45), k, 190)


def postac3(mina="neutral"):
    A = Arkusz(520, 800, 250, 0)
    for q, z, bx in (([(-34, 500), (-40, 600), (-46, 700)], -1, -50), ([(30, 500), (52, 596), (44, 700)], 1, 50)):
        m = A.wyc(rura(q, 46, 27), CZARNE, 2.6, 2, "gnieciony")
        A.kreski([[(q[1][0] + 4 * z, 540 + j * 15), (q[1][0] + 24 * z, 534 + j * 15)] for j in range(9)], 2.2, sh(CZARNE, 0.35), m, 230)
        b = A.wyc([(bx - z * 24, 704), (bx - z * 16, 686), (bx + z * 14, 686), (bx + z * 44, 708), (bx + z * 74, 718), (bx + z * 76, 732), (bx - z * 26, 732)], BUT, 2.6, 2)
        A.kreski([[(bx + z * (10 + j * 11), 712 + j * 2), (bx + z * (4 + j * 11), 728)] for j in range(5)], 2.2, sh(BUT, 0.5), b, 220)
    m = A.wyc(rura([(-84, 398), (-138, 456), (-150, 510), (-88, 520)], 46, 32), sh(BLUZA, 0.94), 2.6, 3, "gnieciony")
    A.kreski([[(-128 - j * 2, 440 + j * 12), (-110 - j * 3, 446 + j * 12)] for j in range(6)], 2.2, sh(BLUZA, 0.4), m, 210)
    m = bluza(A, [(-50, 356), (52, 354), (104, 384), (92, 460), (72, 520), (76, 562), (-70, 566), (-68, 520), (-94, 456), (-106, 388)])
    A.kreski([[(88 - j * 2.4, 410 + j * 13), (62 - j * 2, 420 + j * 13)] for j in range(10)], 2.4, sh(BLUZA, 0.4), m, 230)
    A.wyc([(-72, 542), (77, 538), (74, 568), (-68, 572)], sh(BLUZA, 0.78), 2.2, 2)
    A.kreski([[(x, 546), (x, 566)] for x in range(-62, 72, 9)], 2, sh(BLUZA, 0.4), m)
    A.wyc([(-34, 350), (34, 348), (6, 462), (-4, 464)], LIM, 2, 2)
    A.wyc([(-24, 318), (28, 316), (26, 362), (4, 384), (-22, 364)], sh(SKORA, 0.84), 2, 0)
    A.kreski([[(-20 + j * 5, 340 + j * 4), (24, 336 + j * 7)] for j in range(4)], 2, (176, 98, 70), None, 150)
    poly(A)
    otwarta(A, -78, 522, -80, 1.15, SKORA, -1, n=4)
    dlugopis(A, 172, 268, 10, 1.25)
    m = A.wyc(rura([(86, 404), (150, 434), (186, 380), (174, 312)], 48, 32), BLUZA, 2.6, 3, "gnieciony")
    A.kreski([[(182 - j * 6, 392 + j * 8), (164 - j * 7, 384 + j * 7)] for j in range(6)], 2.2, sh(BLUZA, 0.4), m, 230)
    A.wyc(rura([(177, 326), (173, 304)], 42, 42), sh(BLUZA, 0.78), 2.2, 2)
    piesc(A, 172, 272, 4, 1.2, SKORA)
    doklej_glowe(A, glowa3(mina), 2, 208, 3)
    return A


# ---------- wybrana postać (3) rozcięta do animacji ----------
SK3, HYD = 1.12, 8  # jednostek sceny na jednostkę rysunku; o ile niżej stoi niż stara lalka
LU3, LF3 = 165.2 / SK3, 196 / SK3  # ramię i przedramię tak długie jak w starej lalce
PAS3 = 208 + 516.6 / SK3  # zawias pasa (pod ladą)


def czesc3(co, *a):
    """(obraz, kotwica) części postaci: tulow, kaptur, ramie, przed, glowa."""
    if co == "glowa":
        A = glowa3(*a)
        return A.im, (A.ox, A.oy + 101 / SK3)
    if co in ("ramie", "przed"):
        A = Arkusz(140, 290, 70, 45)
        d, w0, w1 = (LU3, 50, 44) if co == "ramie" else (LF3 - 34, 45, 36)
        rek = krzywa([(-w0 / 2, 0), (-w0 * 0.36, -w0 * 0.4), (0, -w0 / 2), (w0 * 0.36, -w0 * 0.4), (w0 / 2, 0), ((w0 + w1) / 4, d / 2), (w1 / 2, d)]
                     + ([(w1 * 0.36, d + w1 * 0.36), (0, d + w1 / 2), (-w1 * 0.36, d + w1 * 0.36)] if co == "ramie" else []) + [(-w1 / 2, d), (-(w0 + w1) / 4, d / 2)], 8)
        if co == "przed":
            piesc(A, 0, LF3 + 2, 180, 1.3, SKORA)
        m = A.wyc(rek, sh(BLUZA, 0.97), 2.4, 3, "gnieciony", bez=(0, d + 4, 34) if co == "ramie" else (0, 0, 36))
        A.kreski([[(w0 * 0.42 - j * 0.4, 34 + j * 11), (w0 * 0.10 - j * 0.3, 41 + j * 11)] for j in range(7)], 2.2, sh(BLUZA, 0.4), m, 210)
        if co == "przed":
            A.wyc([(-22, d - 8), (22, d - 8), (21, d + 12), (-21, d + 12)], sh(BLUZA, 0.78), 2.2, 2)
        return A.im, (A.ox, A.oy)
    A = Arkusz(520, 760, 250, 0)
    if co == "tulow":
        m = bluza(A, [(-50, 356), (52, 354), (104, 384), (92, 460), (78, 540), (76, 690), (-74, 690), (-74, 540), (-94, 456), (-106, 388)])
        A.kreski([[(88 - j * 1.2, 410 + j * 13), (62 - j * 1.0, 420 + j * 13)] for j in range(15)], 2.4, sh(BLUZA, 0.4), m, 230)
        A.wyc([(-34, 350), (34, 348), (6, 462), (-4, 464)], LIM, 2, 2)
        A.wyc([(-24, 300), (28, 298), (26, 362), (4, 384), (-22, 364)], sh(SKORA, 0.84), 2, 0)
    else:
        poly(A)
    return A.im, (A.ox, PAS3)


GLOWY, POSTACIE, NAZWY = (glowa1, glowa2, glowa3), (postac1, postac2, postac3), ("WIELKA GŁOWA", "GUMOWY Z LAT 40.", "OSTRA KARYKATURA")


def _rob(z):
    i, m = z
    im = L.kontur((POSTACIE[i]() if m is None else GLOWY[i](m)).im, 3.2)
    return im


def cien(im, off, r, a=0.4):
    s = Image.new("RGBA", im.size, (40, 22, 12, 0))
    al = Image.new("L", im.size, 0)
    al.paste(im.getchannel("A").point(lambda v: int(v * a)), (off, int(off * 1.4)))
    s.putalpha(al.filter(ImageFilter.GaussianBlur(r)))
    s.alpha_composite(im)
    return s


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    kat = HERE / "build" / "wersje"
    kat.mkdir(parents=True, exist_ok=True)
    zad = [(i, m) for i in range(3) for m in (None,) + MINY]
    with ProcessPoolExecutor(4) as ex:
        wyn = dict(zip(zad, ex.map(_rob, zad)))
    KW, WYS, SKN = 960, 1960, 0.86
    pl = Image.new("RGB", (KW * 3, WYS))
    for i, kol in enumerate(((236, 196, 104), (120, 176, 178), (226, 140, 104))):
        t = Z.paper(Image.new("L", (KW, WYS), 255), kol, "gnieciony", 60 + i, contrast=0.8).convert("RGBA")
        f = wyn[i, None]
        f.crop(f.getbbox()).save(kat / f"wersja_{i + 1}.png")
        f = f.crop(f.getbbox())
        s = min(1240 / f.height, 860 / f.width)
        f = f.resize((round(f.width * s), round(f.height * s)), Image.LANCZOS)
        p = Image.new("RGBA", t.size, (0, 0, 0, 0))
        p.alpha_composite(f, ((KW - f.width) // 2, 1470 - f.height))
        for j, m in enumerate(MINY):
            g = wyn[i, m]
            g = g.crop(g.getbbox())
            s = min(330 / g.height, 285 / g.width)
            g = g.resize((round(g.width * s), round(g.height * s)), Image.LANCZOS)
            p.alpha_composite(g, (KW * (2 * j + 1) // 6 - g.width // 2, 1900 - g.height))
        t.alpha_composite(cien(p, 10, 10))
        n = R.kartonik(f"{i + 1}. {NAZWY[i]}", 34).im
        n = n.resize((round(n.width * SKN), round(n.height * SKN)), Image.LANCZOS)
        t.alpha_composite(n, ((KW - n.width) // 2, 14))
        pl.paste(t.convert("RGB"), (KW * i, 0))
    pl.save(kat / "plansza.png")
