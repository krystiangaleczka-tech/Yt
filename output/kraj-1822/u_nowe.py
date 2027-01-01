"""Krótkie ujęcia wstawione w długie kwestie (reżyser 1.01.2027: „dorysuj te 10 ujęć i skróć długie sceny”), część 1: plan, prasa, schody, stol, rekawiczka.
Każde ma inny rodzaj kadru niż sąsiedzi: widok z góry, wnętrze maszyny, schody, stół z góry, pod światło."""
import math
import random

import dzwieki as DZ
import numpy as np
import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
import u_bank as BA
import u_nabrzeze as NB
import u_pracownia as PR
import u_sala as SA
import u_stoisko as US
import wspolne as C
from PIL import Image, ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, warstwa, wej, winieta, wyh, zrob

RY = arkusz()
EK = Kamera(400, 592, 1.0)  # rzeczy przyklejone do kadru, a nie do świata


def kamera(f):
    """Ruch kamery bez nagłych skoków: smuga tylko tam, gdzie naprawdę jest przejazd."""
    def g(t, im):
        return M.smuga(im, f(t - 1 / 24), f(t)) if t > 0.05 else im
    return g


# ---------- plan: widok z góry na miasto z przewodnika ----------
MIASTO = (246, 236, 206)


@RY
def plan_str(z):
    """Jedna strona rozkładówki z planem miasta (z = −1 lewa, 1 prawa), 1000 × 1100. Kotwica: grzbiet u góry."""
    w, h = 1010, 1110
    im = kawalek(w, h, pr_(4, 4, w - 4, h - 4), MIASTO, 611 + z, "gladki", edge=4)
    gx = 4 if z > 0 else w - 4
    X = lambda u: gx + z * u  # u: od grzbietu na zewnątrz
    d, r = ImageDraw.Draw(im), random.Random(61 + z)
    pol = lambda q, kol, kon=(120, 92, 66), g=3: (d.polygon([(px(a), px(b)) for a, b in q], fill=kol + (255,)), d.line([(px(a), px(b)) for a, b in (*q, q[0])], fill=kon + (255,), width=px(g)))
    kol = ((226, 168, 118), (238, 196, 140), (206, 138, 104), (232, 210, 166))
    ul = 34  # szerokość ulicy
    for i, (a, b) in enumerate(((60, 250), (284, 470), (504, 700), (734, 940))):
        for j, (c, e) in enumerate(((70, 210), (244, 400), (434, 610), (690, 850), (884, 1040))):
            if (z, i, j) in ((1, 2, 1), (1, 3, 1), (1, 2, 2), (1, 3, 2)):  # plac z operą
                continue
            if (z, i, j) in ((-1, 0, 3), (-1, 1, 3)) or (z, i, j) == (1, 1, 0):  # park
                q = [(X(a), c), (X(b), c), (X(b), e), (X(a), e)]
                pol(q, (168, 196, 132))
                for _ in range(9):
                    x, y = X(r.uniform(a + 24, b - 24)), r.uniform(c + 22, e - 22)
                    d.ellipse([px(x - 15), px(y - 15), px(x + 15), px(y + 15)], fill=(96, 146, 92, 255), outline=(60, 92, 62, 255), width=px(2.4))
                continue
            n = 2 + (i + j) % 2
            for k in range(n):
                a1, b1 = lerp(a, b, k / n) + 4 * (k > 0), lerp(a, b, (k + 1) / n) - 4 * (k < n - 1)
                q = [(X(a1), c), (X(b1), c), (X(b1), e), (X(a1), e)]
                pol(q, r.choice(kol))
                m = [(X(lerp(a1, b1, u)), lerp(c, e, v_)) for u, v_ in ((0.24, 0.24), (0.76, 0.24), (0.76, 0.76), (0.24, 0.76))]  # dziedziniec
                pol(m, MIASTO, g=2.4)
                hat(im, (X(a1) + X(b1)) / 2, c + 12, 5, 0, 6, 10, -5, (120, 92, 66), 0.5, 1.6)
    if z < 0:  # rzeka
        q = krzywa([(0, 640), (260, 656), (560, 640), (1006, 652)], 8)
        d.line([(px(a), px(b)) for a, b in q], fill=(70, 128, 150, 255), width=px(46))
        d.line([(px(a), px(b)) for a, b in q], fill=(126, 188, 204, 255), width=px(38))
        for x in (232, 484, 726):
            pol([(x - 12, 618), (x + 12, 618), (x + 12, 684), (x - 12, 684)], (222, 200, 160))
        napis(im, "ST JOSEPH", 500, 40, 44, ATRAMENT)
    else:
        q = krzywa([(4, 652), (300, 648), (700, 640), (1006, 654)], 8)
        d.line([(px(a), px(b)) for a, b in q], fill=(70, 128, 150, 255), width=px(46))
        d.line([(px(a), px(b)) for a, b in q], fill=(126, 188, 204, 255), width=px(38))
        for x in (266, 486):
            pol([(x - 12, 618), (x + 12, 618), (x + 12, 684), (x - 12, 684)], (222, 200, 160))
        d.ellipse([px(524), px(250), px(924), px(600)], fill=(236, 220, 180, 255), outline=(120, 92, 66, 255), width=px(3))
        # róża wiatrów
    RZ.kr(im, [((X(18 + 9 * j), 8), (X(14 + 9 * j), h - 8)) for j in range(4)], (150, 120, 84), 0.4 , 4)
    return zrob(im, (gx, 4), 1.0, kontur=2.6)[0]


@RY
def rycina_opery():
    """Opera narysowana w planie piórem, jeszcze płaska. Kotwica: środek dołu."""
    w, h = 320, 270
    im = nowy(w, h)
    d = ImageDraw.Draw(im)
    lin = lambda q, g=4: d.line([(px(a), px(b)) for a, b in q], fill=CZERW + (255,), width=px(g))
    lin([(20, 262), (20, 120), (300, 120), (300, 262), (20, 262)])
    lin([(60, 120), (60, 70), (260, 70), (260, 120)])
    lin([(76, 70), (160, 20), (244, 70)])
    for j in range(7):
        x = 44 + 39 * j
        lin([(x - 11, 262), (x - 11, 170), (x, 154), (x + 11, 170), (x + 11, 262)], 3)
    napis(im, "OPERA", 160, 97, 36, CZERW)
    return zrob(im, (w / 2, 262), 1.0, kontur=0, cien_=False)[0]


@RY
def kreska_tr():
    """Jedna kreska czerwonej trasy na planie. Kotwica: środek."""
    im = kawalek(40, 20, pr_(5, 5, 35, 15), CZERW, 641, "gladki", edge=2)
    return zrob(im, (20, 10), 1.0, kontur=0, cien_=False)[0]


TRASA = [(-560, 650 + 420), (-236, 640 + 420), (-236, 422 + 420), (277, 422 + 420), (277, 648 + 420), (487, 650 + 420), (487, 422 + 420), (724, 560 + 420)]  # ulicami, przez most, na plac (plan leży od y = 420 − 0)
PY0, PGX = 130, 120  # góra planu i grzbiet w świecie
_DL = [0.0]
TR = [(PGX + x * 1.0, PY0 + y - 420) for x, y in TRASA]
for _a, _b in zip(TR, TR[1:]):
    _DL.append(_DL[-1] + math.dist(_a, _b))


def na_trasie(u):
    """Punkt trasy w ułamku długości u."""
    s = clamp(u) * _DL[-1]
    for i in range(1, len(TR)):
        if s <= _DL[i] or i == len(TR) - 1:
            k = (s - _DL[i - 1]) / (_DL[i] - _DL[i - 1])
            return lerp(TR[i - 1][0], TR[i][0], k), lerp(TR[i - 1][1], TR[i][1], k), i
    return (*TR[-1], len(TR) - 1)


STAJE = 2.10
bieg_u = lambda t: 0.06 + 0.94 * tor(t, [(0, 0), (STAJE, 1, lambda u: u + 0.10 * math.sin(math.pi * u) * u)])
OPX, OPY = PGX + 724, PY0 + 548


def _droga_plan(t):
    x, y, _ = na_trasie(bieg_u(t))
    a = tor(t, [(0, 1.0), (0.95, 0.0, ease), (9, 0)])  # odjazd od bohatera
    b = ease(pr(t, 1.55, 0.95))  # dojazd do opery
    z = lerp(lerp(0.98, 1.5, a), 1.34, b)
    cx, cy = lerp(lerp(PGX + 0.30 * (x - PGX), x + 8, a), OPX - 40, b), lerp(lerp(PY0 + 420, y - 60, a), OPY - 70, b)
    return cx, cy, z


def kam_plan(t):
    return Kamera(*M.powoli(_droga_plan, t, 0.34))


def plan(t):
    """Widok z góry: rozkładówka z planem miasta St Joseph, malutki bohater biegnie ulicami, za nim czerwona trasa · licznik stron pędzi do 355 · wbiega na plac i staje na rysunku opery."""
    kam = kam_plan(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((150, 106, 68), 61)
    for z in (-1, 1):
        klad(can, plan_str(z), PGX, PY0, kam)
    klad(can, rycina_opery(), OPX, OPY + 26, kam, 1, 0, 1.0, 1.0)
    u = bieg_u(t)
    for j in range(64):
        q = (j + 0.5) / 64
        if 0.05 < q < u - 0.012:
            x, y, i = na_trasie(q)
            a, b = TR[i - 1], TR[i]
            klad(can, kreska_tr(), x, y, kam, 1, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])), 0.72, 0.72)
    x, y, i = na_trasie(u)
    kier = 1 if TR[i][0] >= TR[i - 1][0] else -1
    s = 0.27
    if t < STAJE:
        p = dict(s=s, kier=kier, chod=t * 3.2, dlk=92, wys=64, mina="neutral", wz=(6 * kier, 2))
    else:
        k = pr(t, STAJE, 0.2)
        p = dict(s=s, mina="neutral", mrug=mrugniecie(t, STAJE + 0.34), wz=(4, 6) if t < STAJE + 0.3 else (0.01, 0), sq=0.05 * drga(t, STAJE, 1, 4, 6), skok=10 * math.sin(math.pi * k))
    M.cialo(can, t, v, kam, x, y + 6, p)
    # licznik stron na sznurkach, ten sam co w poprzednim ujęciu
    n = int(lerp(49, 355, pr(t, 0, STAJE - 0.1)))
    st = n >= 355
    for z in (-1, 1):
        sznur(can, EK, (770 + z * 120, 100), (770 + z * 120, 216), 4)
    d = 0.10 * drga(t, STAJE - 0.1, 1, 5, 6)
    klad(can, RZ.tabliczka(f"PAGE {n if st else n // 12 * 12 + 1}", 60, KREM, CZERW if st else ATRAMENT), 770, 205, EK, 1, 1.6 * math.sin(t * 38) * (not st) + drga(t, STAJE - 0.1, 4, 3, 4), 1 + d, 1 + d)
    winieta(can, (60, 36, 24), 130)
    return koniec(can, kam)  # bez smugi: plan ma być czytelny od pierwszej klatki


def dz_plan(S_):
    for j in range(int(STAJE * 6.4)):
        S_.dodaj(DZ.stuk(280 + 24 * (j % 3), 0.05), 0.05 + j / 6.4, 0.18, 400)
    for j in range(9):
        S_.dodaj(DZ.papier(0.10), 0.1 + 0.2 * j, 0.14, 700)
    S_.dodaj(DZ.stuk(180, 0.12), STAJE, 0.4, 500)
    S_.dodaj(DZ.dzwon(1318, 0.8, 6), STAJE - 0.08, 0.14, 700)


# ---------- prasa: wnętrze maszyny ----------
WX, WY, WR, WR2 = 400, 748, 176, 170  # oś górnego walca, promienie
TASMA = WY + WR + 2  # papier między walcami


@RY
def walec(r):
    """Walec prasy od czoła: stal, obręcz ze szprychami i zielone płyty drukujące na obwodzie. Kotwica: oś."""
    w = 2 * r + 40
    c = w / 2
    im = kawalek(w, w, RZ.elipsa_(c, c, r, r), (96, 108, 132), 651, edge=3)
    im = klej(im, kawalek(w, w, RZ.elipsa_(c, c, r * 0.80, r * 0.80), (72, 82, 106), 652, edge=3))
    for j in range(6):
        a = j * math.pi / 3
        q = [(c + r * 0.76 * math.cos(a) + 15 * k * math.sin(a), c + r * 0.76 * math.sin(a) - 15 * k * math.cos(a)) for k in (-1, 1)] + [(c + r * 0.1 * math.cos(a) + 18 * k * math.sin(a), c + r * 0.1 * math.sin(a) - 18 * k * math.cos(a)) for k in (1, -1)]
        im = klej(im, kawalek(w, w, q, (126, 138, 160), 653 + j, edge=2), 0.4)
    for j in range(8):
        a = j * math.pi / 4 + 0.2
        q = [(c + rr * math.cos(a + k), c + rr * math.sin(a + k)) for rr, k in ((r * 0.84, -0.22), (r * 0.97, -0.22), (r * 0.97, 0.22), (r * 0.84, 0.22))]
        im = klej(im, kawalek(w, w, q, (64, 118, 84), 661 + j, "gladki", edge=2), 0.3)
    im = klej(im, kawalek(w, w, RZ.elipsa_(c, c, r * 0.22, r * 0.22), ZLOTO, 671, edge=2))
    im = klej(im, kawalek(w, w, RZ.elipsa_(c, c, r * 0.08, r * 0.08), (120, 74, 44), 672, edge=1))
    return zrob(im, (c, c), 1.0, kontur=3)[0]


@RY
def czysty():
    """Jeszcze niezadrukowany papier. Kotwica: środek."""
    im = kawalek(210, 120, pr_(6, 6, 204, 114), (250, 244, 222), 681, "gladki", edge=3)
    return zrob(im, (105, 60), 1.0, kontur=2.4)[0]


@RY
def belka_p(w, h, n):
    """Drewniana belka ramy prasy. Kotwica: środek."""
    im = kawalek(w + 20, h + 20, pr_(10, 10, w + 10, h + 10), (122, 72, 44), 690 + n, edge=5)
    RZ.kr(im, [((20, 10 + h * k / 5), (w, 12 + h * k / 5)) for k in range(1, 5)] if w > h else [((10 + w * k / 4, 20), (12 + w * k / 4, h)) for k in range(1, 4)], (78, 44, 28), 0.6, 3)
    return zrob(im, (w / 2 + 10, h / 2 + 10), 1.0, kontur=3)[0]


def kam_prasa(t):
    u = pr(t, -0.2, 2.3)  # oddalenie od biegnącego Chrisa do całej drukarni
    u = u * u * (3 - 2 * u)
    return Kamera(lerp(400, 470, u), lerp(446, 560, u), math.exp(lerp(math.log(1.34), 0, u)))


VT = 560.0  # prędkość papieru


def prasa_w(t):
    """Wnętrze prasy: bohater biegnie po wielkim walcu, walec się kręci, z lewej wchodzi czysty papier, z prawej wylatują banknoty Poyais, coraz więcej, na koniec zasypują kadr."""
    kam = kam_prasa(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((120, 84, 58), 62)
    for x in (-900, 400, 1700):
        klad(can, RZ.odcien(PR.sciana_p(), (0.62, 0.60, 0.62)), x - 650, 1000, kam, 0.9)
    obr = math.degrees(VT * t / WR)
    for x in (WX - 330, WX + 330):
        klad(can, belka_p(70, 1100, 1), x, 590, kam, 0.97)
    klad(can, belka_p(820, 64, 2), WX, WY, kam, 0.98)
    klad(can, walec(WR2), WX, TASMA + WR2 + 2, kam, 1, obr * WR / WR2)
    # papier: przed walcem czysty, za walcem z drukiem
    for j in range(-8, 12):
        x = WX + 236 * j + (VT * t) % 236
        nr = j - int(VT * t / 236)
        if x > WX + 420:  # odrywa się i frunie
            continue
        klad(can, PR.banknot() if x > WX + 6 else czysty(), x, TASMA, kam, 1.0, 0, 1.08, 0.30 if abs(x - WX) < 120 else 0.42)
    klad(can, walec(WR), WX, WY, kam, 1, -obr)
    for j in range(-4, 10):  # równy strumień: banknot za banknotem odrywa się od taśmy i łukiem wylatuje w górę
        u = (t - 0.30 * j - 0.10) / 1.25
        if 0 < u < 1:
            x, y = WX + 420 + 560 * u, TASMA - 1150 * u * u - 60 * u
            klad(can, PR.banknot(), x, y, kam, 1.02, -74 * u, lerp(1.08, 1.5, u), lerp(0.42, 1.5, ease(u)))
    p = dict(s=0.42, kier=1, chod=t * 2.6, dlk=86, wys=60, mina="radosc" if t > 0.5 else "neutral", wz=(6, 2), lean=3)
    M.cialo(can, t, v, kam, WX - 6, WY - WR + 6, p)
    u = pr(t, 1.06, 0.66)
    if u > 0:  # jeden banknot leci prosto do nas
        k = ease(u)
        klad(can, PR.banknot(), lerp(WX + 400, 452, k), lerp(TASMA, 560, k) - 150 * math.sin(math.pi * k), kam, 1.0, lerp(14, -4, k), lerp(1.08, 5.0, k), lerp(0.42, 5.0, k))
    winieta(can, (40, 22, 18), 160)
    return kamera(kam_prasa)(t, koniec(can, kam))


def dz_prasa(S_):
    for j in range(8):
        S_.dodaj(DZ.rzecz("ciezkie", DZ.stuk(90, 0.16), nr=11 + j % 2), 0.04 + 0.24 * j, 0.5, 400)
        S_.dodaj(DZ.papier(0.14), 0.14 + 0.24 * j, 0.30, 800)
    S_.dodaj(DZ.skrzyp(170, 0.5), 0.1, 0.12, 300)


# ---------- schody: cena rośnie, a oni wchodzą ----------
ST0, STW, STH = 1130, 330, 150  # prawy koniec podestu, szerokość i wysokość stopnia
ZP = 962  # podest = ulica przed bankiem
CENY = ("4s", "2s 6d", "2s 3d")  # od góry


@RY
def stopien(txt):
    """Stopień schodów: kamień z wielką kartą ceny na froncie. Kotwica: lewy górny róg stopnia."""
    w, h = STW + 30, 620
    im = kawalek(w, h, pr_(8, 30, w - 8, h - 6), (128, 148, 132), 711 + len(txt), edge=5)
    RZ.kr(im, [((16, 30 + 118 * k), (w - 16, 30 + 118 * k)) for k in range(1, 5)] + [((70 + 130 * (i % 3) + 60 * (k % 2), 32 + 118 * k), (70 + 130 * (i % 3) + 60 * (k % 2), 30 + 118 * (k + 1))) for k in range(4) for i in range(3)], (82, 100, 90), 0.7, 3)
    im = klej(im, kawalek(w, h, pr_(2, 8, w - 2, 46), (172, 188, 168), 714, edge=4))
    im = klej(im, kawalek(w, h, pr_(w / 2 - 128, 66, w / 2 + 128, 184), (250, 243, 222), 716, "gladki", edge=5))
    napis(im, txt, w / 2, 127, 84, CZERW)
    return zrob(im, (15, 10), 1.0, kontur=3)[0]


@RY
def podest():
    """Mur podestu: kamienie i jasna krawędź, 900 × 640. Kotwica: prawy górny róg."""
    w, h = 912, 640
    im = kawalek(w, h, pr_(6, 30, w - 6, h - 6), (128, 148, 132), 721, edge=4)
    RZ.kr(im, [((10, 40 + 118 * k), (w - 10, 40 + 118 * k)) for k in range(1, 5)] + [((60 + 150 * i + 75 * (k % 2), 42 + 118 * k), (60 + 150 * i + 75 * (k % 2), 40 + 118 * (k + 1))) for k in range(5) for i in range(6)], (82, 100, 90), 0.7, 3)
    im = klej(im, kawalek(w, h, pr_(2, 6, w - 2, 46), (172, 188, 168), 722, edge=4))
    return zrob(im, (w - 6, 10), 1.0, kontur=3)[0]


def na_schodach(x):
    """Wysokość podłogi pod x: podest, a dalej każdy stopień niżej."""
    return ZP + STH * max(0, math.ceil((x - ST0) / STW)) if x > ST0 else ZP


def skos(x):
    """Gładkie wejście: to samo, ale z rampą na krawędzi (stopa nie przeskakuje)."""
    if x <= ST0 - 40:
        return ZP
    k = (x - (ST0 - 40)) / STW
    i, f = int(k), k % 1
    return ZP + STH * (i + ease(clamp(f / 0.30)))


SCHB = lambda t: tor(t, [(0, 1950), (2.05, -760, lambda u: u)])  # bohater: w górę i za lewy brzeg kadru
SCHP = lambda i, t: tor(t, [(0, 2260 + 180 * i), (2.14 + 0.05 * i, 660 + 150 * i, lambda u: u)])


def kam_schody(t):
    k = SA.kam_wejscie(0)
    p1 = (k.x, k.y, k.z)
    x = lerp(1950, p1[0], ease(pr(t, 0.0, 2.2)))
    return Kamera(x, lerp(1110, p1[1], ease(pr(t, 0.0, 1.25))), lerp(1.02, p1[2], ease(pr(t, 0.5, 1.7))))


def schody(t):
    """Cena jest schodami: 2s 3d, 2s 6d, 4s. Stopień z nową ceną wyrasta bohaterowi pod nogą, on biegnie w górę i wybiega za lewy brzeg kadru, a kolejka z pieniędzmi wspina się za nim pod same drzwi banku."""
    kam = kam_schody(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((150, 184, 158), 31)
    klad(can, RZ.odcien(D.katedra(), (0.86, 1.18, 0.92)), -420, 900, kam, 0.45, 0, 1.0, 1.0)
    for i, (n, x, s) in enumerate(((2, -900, 1.0), (3, -690, 0.95), (1, -480, 1.0), (0, 960, 1.0), (3, 1170, 1.05), (2, 1390, 1.06), (1, 1600, 0.98), (0, 1820, 1.0), (3, 2030, 1.1))):
        for dy in (0, 560):
            klad(can, RZ.odcien(D.dom(n), (0.92, 1.12, 0.92)), x, 900 + dy, kam, 0.72, 0, s, s * 1.12)
    klad(can, RZ.odcien(RZ.bruk(), (1.12, 1.22, 0.98)), -560, 850, kam, 1, 0, 1.08, 1)
    klad(can, RZ.odcien(RZ.bruk(), (1.12, 1.22, 0.98)), 160, 850, kam, 1, 0, 1.08 * 0.999, 1)
    klad(can, BA.portal(), SA.BX, 930, kam, 1, 0, 0.98, 0.98)
    for z in (-1, 1):
        klad(can, BA.skrzydlo(), SA.BX + z * 228, 930, kam, 1.0, 0, -z * 0.97, 0.98)
    xb = SCHB(t)
    for x in (ST0, ST0 - 896):
        klad(can, podest(), x, ZP - 4, kam, 1.0)
    for i in (2, 1, 0):
        x0 = ST0 + STW * i
        wyrasta = 1.0
        if i == 0:  # najwyższa cena wyrasta, kiedy bohater się zbliża
            wyrasta = back(pr(t, 0.08, 0.24), 1.3)
        klad(can, stopien(CENY[i]), x0, ZP + STH * (i + 1) + 420 * (1 - wyrasta), kam, 1.0)
    # drugi szereg chętnych, na samym dole
    for i, kto in enumerate(("kupiec", "dama", "lekarz", "kupiec")):
        x = SCHP(i, t) + 620
        T.idzie(can, t, kam, kto, x, skos(x) + 4, 0.59, -1, 2.3, 0.23 * i, "radosc", "kasa" if i % 2 == 0 else "gora", ton=(0.94, 1.04, 0.96))
    for i, (kto, _, _) in enumerate(SA.PAN):  # ta sama kolejność nakładania co w następnym ujęciu
        x = SCHP(i, t)
        if t < 2.14 + 0.05 * i:
            T.idzie(can, t, kam, kto, x, skos(x), 0.60, -1, 2.5, 0.2 * i, "radosc", "kasa")
        else:
            T.stoi(can, kam, kto, x, ZP - 26 * abs(math.sin((t - 2.58) * 8.4 + i)), 0.60, -1, "radosc", "kasa", wz=1)
    if xb > -700:
        p = dict(s=0.60, kier=-1, chod=t * 2.9, dlk=100, wys=72, mina="radosc" if t > 0.5 else "neutral", wz=(-6, 0), lean=-5)
        M.cialo(can, t, v, kam, xb, skos(xb) + 8, p)
    winieta(can, (12, 30, 22), 130)
    return kamera(kam_schody)(t, koniec(can, kam))


def dz_schody(S_):
    for j, t in enumerate((0.30,)):
        S_.dodaj(DZ.stuk(110 - 14 * j, 0.22), t - 0.04, 0.6, 300)
    for j in range(13):
        S_.dodaj(DZ.stuk(250 + 20 * (j % 3), 0.05), 0.06 + 0.17 * j, 0.18, 400)
    for j in range(6):
        S_.dodaj(DZ.moneta(2200 + 150 * (j % 4)), 0.5 + 0.3 * j, 0.08, 700)


# ---------- stol: złoto za papier, widok z góry ----------
@RY
def deski_g(n):
    """Blat z desek widziany z góry, 860 × 1000. Kotwica: lewy górny róg."""
    w, h = 872, 1012
    im = kawalek(w, h, pr_(-4, -4, w + 4, h + 4), (138, 92, 78), 731 + n, edge=0)
    RZ.kr(im, [((0, 168 * k), (w, 168 * k + 2)) for k in range(1, 6)], (78, 48, 46), 0.9, 7)
    RZ.kr(im, [((40 + 210 * (j % 4) + 30 * (j // 4), 40 + 168 * (j // 4) + 30 * (j % 3)), (150 + 210 * (j % 4) + 30 * (j // 4), 44 + 168 * (j // 4) + 30 * (j % 3))) for j in range(24)], (100, 62, 56), 0.5, 3)
    return zrob(im, (0, 0), 1.0, kontur=0, cien_=False)[0]


@RY
def suweren():
    """Wielki złoty suweren widziany z góry. Kotwica: środek."""
    w, c = 130, 65
    im = kawalek(w, w, RZ.elipsa_(c, c, 54, 54), ZLOTO, 741, edge=3)
    im = klej(im, kawalek(w, w, RZ.elipsa_(c, c, 42, 42), (246, 208, 104), 742, "gladki", edge=2), 0.3)
    napis(im, "£", c, c + 2, 62, (150, 98, 30))
    return zrob(im, (c, c), 1.0, kontur=2.8)[0]


RZAD = [(0.02, 232), (0.26, 446), (0.50, 660), (0.76, 874)]
BW, BH = 380, 196
DZIE = 720  # jedyna moneta ze skarbonki


def kam_stol(t):
    u = pr(t, -0.2, 2.1)  # oddalenie od kilku monet do całego stołu
    u = u * u * (3 - 2 * u)
    return Kamera(lerp(300, 400, u), lerp(470, 566, u), math.exp(lerp(math.log(1.66), 0, u)))


def stol_z(t):
    """Stół widziany z góry: rzędy złotych suwerenów. Rząd za rzędem wjeżdżają banknoty Poyais i wypychają złoto za kadr. W ostatnim rzędzie leży jedna mała moneta dziecka: chwila, i ona też znika."""
    kam = kam_stol(t)
    can = plotno((138, 92, 78), 63)
    for x, y in ((-470, 60), (400, 60)):
        klad(can, deski_g(x > 0), x, y, kam)
    for i, (t0, y) in enumerate(RZAD):
        ost = i == 3
        if ost:
            X = tor(t, [(t0 - 0.1, -470), (t0 + 0.30, DZIE - 64, wyh), (t0 + 0.50, DZIE - 64), (t0 + 0.74, 1330, wej)])
            mon = [(DZIE, 0.62)]
        else:
            X = tor(t, [(t0, -470), (t0 + 0.46, 1330, ease)])
            mon = [(-330 + 128 * j, 1.0) for j in range(13)]
        for j in range(6):  # banknoty jadą jeden za drugim
            x = X - BW / 2 - (BW + 12) * j
            if x > -700:
                klad(can, PR.banknot(), x, y + 5 * math.sin(3 * j + i), kam, 1, 1.5 * math.sin(5 * j + i), BW / 198, BH / 108 * 0.98)
        for j, (x, sk) in enumerate(mon):
            x2 = max(x, X + 62 * sk + 112 * j)
            klad(can, suweren(), x2, y + 4 * math.sin(j * 2.3 + i), kam, 1.01, 9 * j + 0.9 * (x2 - x), sk, sk)
    winieta(can, (52, 30, 34), 150)
    return kamera(kam_stol)(t, koniec(can, kam))


def dz_stol(S_):
    for i, (t0, _) in enumerate(RZAD):
        S_.dodaj(DZ.papier(0.36), t0, 0.45, 200)
        for j in range(1 if i == 3 else 4):
            S_.dodaj(DZ.moneta(2150 + 170 * ((i + 2 * j) % 5)), t0 + 0.16 + 0.07 * j + 0.4 * (i == 3), 0.16 if i < 3 else 0.26, 300 + 200 * j)


# ---------- rekawiczka: pod światło ----------
KX_, KY_ = 330, 800  # kapelusz na polerze
GX_, GZ_, GS_ = 896, 1380, 1.34  # MacGregor: środek, ziemia, skala
DOT, UNOSI = 0.78, 1.00  # dłoń na rondzie, podnosi


def dlon_r(t):
    """Dłoń MacGregora: z cienia nad kapelusz, na rondo, potem w górę razem z nim."""
    return tor(t, [(0, (640, 1040)), (0.16, (640, 1040)), (DOT, (KX_ + 92, KY_ - 34), ease), (UNOSI, (KX_ + 92, KY_ - 30)), (1.70, (KX_ + 104, KY_ - 176), ease), (9, (KX_ + 104, KY_ - 176))])


def kam_rekawiczka(t):
    return Kamera(lerp(430, 452, ease(pr(t, 0, 1.7))), lerp(600, 588, ease(pr(t, 0, 1.7))), lerp(1.0, 1.10, ease(pr(t, 0, 1.7))))


def rekawiczka(t):
    """Pod słońce: na pierwszym planie wielki kapelusz na polerze, za nim ciemna sylwetka mężczyzny. Biała rękawiczka wychodzi z cienia, kładzie się na rondzie i podnosi kapelusz."""
    kam = kam_rekawiczka(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((226, 176, 160), 64)
    klad(can, NB.slonce_s(), 640, 560, kam, 0.5, 0, 5.6, 5.6)
    for i, (x, s) in enumerate(((-160, 0.9), (1200, 1.0))):
        klad(can, RZ.odcien(RZ.statek(i), (0.62, 0.52, 0.64)), x + 6 * math.sin(t * 0.7 + i), 826, kam, 0.6, 1.2 * math.sin(t * 0.9 + i), s, s, 0.7)
    for j, (y, par) in enumerate(((820, 0.66), (880, 0.82))):
        for x in (-900, 900):
            klad(can, RZ.fala(j, (104, 110, 140)), x + 14 * math.sin(t * 1.1 + j), y + 4 * math.sin(t * 1.3 + j), kam, par, 0, 1.3, 1.3)
    d = dlon_r(t)
    p = dict(s=GS_, mina="neutral", wz=(-6, 4), sq=0.006 * math.sin(t * 3), grot=-3 - 2 * ease(pr(t, 0.3, 0.8)), lean=-2 - 3 * ease(pr(t, 0.3, 0.6)), P=((GX_ + 236, GZ_ - 390),), L=(d,), dL="piesc")
    w = warstwa(can)
    M.cala(w, t, v, kam, "macgregor", GX_, GZ_, p)
    r, g, b, a = w.split()
    can.alpha_composite(Image.merge("RGBA", (r.point(lambda q: 20 + int(q * 0.20)), g.point(lambda q: 14 + int(q * 0.16)), b.point(lambda q: 34 + int(q * 0.22)), a)))
    # kapelusz na polerze; dłoń przed rondem
    klad(can, RZ.odcien(NB.poler(), (0.72, 0.66, 0.78)), KX_, 1180, kam, 1.0, 0, 2.3, 2.05)
    dy = 0 if t < UNOSI else d[1] - (KY_ - 30)
    dx = 0 if t < UNOSI else d[0] - (KX_ + 92)
    klad(can, T.kapelusz(), KX_ + dx, KY_ + 46 + dy, kam, 1.0, 0.8 * drga(t, DOT, 1, 4, 5) + 7 * ease(pr(t, UNOSI, 0.5)), -1.42, 1.42)  # odbity, bo cała scena jest na końcu odbita
    if t > 0.16:
        q = dict(p)
        y = GZ_ - (M.BIODRO - 4) * GS_
        q["wL"] = ((d[0] - GX_) / GS_, (d[1] - y) / GS_)
        r_ = warstwa(can)
        M.reka_nad(r_, v, kam, "macgregor", GX_, GZ_, q, "L")
        # światło pada tylko na dłoń: im bliżej barku, tym głębiej w cieniu
        X, Y = kam.pkt(*d)
        sk = kam.zp(1) * C.Q
        yy, xx = np.mgrid[0:r_.size[1], 0:r_.size[0]]
        sw = np.clip(1.15 - np.hypot(xx - X, yy - Y) / sk / 210, 0, 1)[..., None]
        a_ = np.asarray(r_, np.float32).copy()
        a_[..., :3] = a_[..., :3] * sw + (a_[..., :3] * (0.20, 0.16, 0.22) + (20, 14, 34)) * (1 - sw)
        can.alpha_composite(Image.fromarray(a_.astype(np.uint8)))
    can = can.transpose(Image.FLIP_LEFT_RIGHT)  # MacGregor po lewej stronie kapelusza, tak jak w następnym ujęciu
    winieta(can, (40, 20, 44), 190)
    return kamera(kam_rekawiczka)(t, koniec(can, kam))


def dz_rekawiczka(S_):
    S_.dodaj(DZ.fale(S_.T), 0, 0.12, 400)
    S_.dodaj(DZ.papier(0.2), DOT - 0.05, 0.28, 330)
    S_.dodaj(DZ.swist(0.5, 200, 1200), UNOSI, 0.20, 400)


UJECIA = {"plan": (plan, dz_plan), "prasa": (prasa_w, dz_prasa), "schody": (schody, dz_schody), "stol": (stol_z, dz_stol), "rekawiczka": (rekawiczka, dz_rekawiczka)}
