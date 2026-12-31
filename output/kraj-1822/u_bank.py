"""Miejsce „ulica_banku” i „bank”: butelkowa zieleń i złoto (glupcy; później bank)."""
import math

import ludzie as LD
import rysunki_kraj as D
import rzeczy as RZ
import u_ameryka as AM
from rysunki_kraj import ZLOTO, hat, kawalek, klej, napis, nowy, pr_
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
ZIEL = (0.62, 1.02, 0.80)
KAM = (214, 208, 176)


@RY
def portal():
    """Wejście do banku: kolumny, belka z napisem BANK, otwór 460 × 640 z ciepłym wnętrzem. Kotwica: środek progu."""
    w, h, cx, y = 1100, 1000, 550, 940
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(30, 90, w - 30, y), sh(KAM, 0.70), 11, edge=5))
    for j in range(9):
        RZ.kr(im, [((36, 150 + j * 92), (w - 36, 150 + j * 92))] + [((60 + 150 * i + 70 * (j % 2), 150 + j * 92), (60 + 150 * i + 70 * (j % 2), 242 + j * 92)) for i in range(8)], sh(KAM, 0.45), 0.6, 3)
    im = klej(im, kawalek(w, h, pr_(cx - 262, y - 672, cx + 262, y), (96, 66, 40), 12, edge=4))
    im = klej(im, kawalek(w, h, pr_(cx - 232, y - 642, cx + 232, y), (238, 186, 92), 13, edge=0))
    for j in range(6):  # tapeta i lampa w środku
        RZ.kr(im, [((cx - 200 + j * 80, y - 636), (cx - 200 + j * 80, y - 4))], (196, 140, 62), 0.5, 9)
    for z in (-1, 1):
        x = cx + z * 366
        im = klej(im, kawalek(w, h, [(x - 56, y - 700), (x + 56, y - 700), (x + 64, y - 30), (x - 64, y - 30)], KAM, 15 + z, edge=6))
        RZ.kr(im, [((x + a, y - 690), (x + a * 1.13, y - 40)) for a in (-36, -16, 4, 24, 42)], sh(KAM, 0.55), 0.7, 4)
        for yy in (y - 730, y - 40):
            im = klej(im, kawalek(w, h, pr_(x - 82, yy, x + 82, yy + 40), sh(KAM, 1.06), 17 + z, edge=4))
    im = klej(im, kawalek(w, h, pr_(10, y - 850, w - 10, y - 720), KAM, 21, edge=5))
    im = klej(im, kawalek(w, h, pr_(0, y - 876, w, y - 846), sh(KAM, 1.08), 22, edge=4))
    napis(im, "B A N K", cx, y - 784, 96, (38, 66, 52))
    im = klej(im, kawalek(w, h, pr_(0, y - 4, w, h - 4), sh(KAM, 0.9), 23, edge=4))
    return zrob(im, (cx, y), 1.0, kontur=3.0)[0]


@RY
def skrzydlo():
    """Skrzydło drzwi 232 × 642. Kotwica: dolny róg przy zawiasie (lewy)."""
    im = kawalek(240, 650, pr_(4, 4, 236, 646), (42, 84, 64), 31, edge=4)
    for y in (30, 240, 450):
        im = klej(im, kawalek(240, 650, pr_(34, y, 206, y + 172), (54, 104, 80), 32 + y, edge=4))
    im = klej(im, kawalek(240, 650, RZ.elipsa_(206, 344, 13, 13), ZLOTO, 35, "gladki", edge=3))
    hat(im, 214, 20, 40, 0, 15, 14, -6, (20, 44, 34), 0.5, 2)
    return zrob(im, (4, 646), 1.0, kontur=2.8)[0]


@RY
def zakladka(v):
    """Jedna strona harmonijki umowy. Kotwica: środek lewej krawędzi."""
    w, h = 110, 190
    im = kawalek(w, h, pr_(4, 6, w - 4, h - 6), ((250, 243, 222), (226, 214, 184), (250, 243, 222))[v], 41 + v, "gladki", edge=3)
    RZ.kr(im, [((16, 26 + j * 13), (94 - 22 * ((j * 3 + v) % 3 == 0), 26 + j * 13)) for j in range(9)], (84, 70, 58), 0.7, 2.6)
    if v == 2:
        im = klej(im, kawalek(w, h, RZ.elipsa_(66, 156, 17, 17), (186, 44, 40), 47, "gladki", edge=3))
    else:
        RZ.kr(im, [((18, 160), (60, 154)), ((60, 154), (88, 162))], (60, 60, 120), 0.8, 2.6)
    return zrob(im, (4, h / 2), 1.0, kontur=2.2)[0]


def harmonijka(can, kam, a, b, n, t):
    """Umowa złożona w harmonijkę między dwiema dłońmi."""
    dx, dy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
    if abs(dx) < 1:
        return
    kat = math.degrees(math.atan2(dy, dx))
    for j in range(n):
        klad(can, zakladka(2 if j == n - 1 else j % 2), a[0] + dx * j, a[1] + dy * j + 34 * math.sin(math.pi * (j + 0.5) / n) + (7 if j % 2 else -7), kam, 1.03, kat + (3 if j % 2 else -3), math.hypot(dx, dy) / 100, 0.92)


# ---------- glupcy ----------
ODSL, PUSTE, DRZWI, WYSK, UMOWA, LAPIA = 0.0, 2.62, 4.35, 4.62, 5.55, 6.35
BL = [("blazen0", -300, 0.0), ("blazen1", -70, 0.22), ("blazen2", 156, 0.44)]
S, ZIE = 0.62, 960
DX = 980


def glupcy(t):
    """Mapa-kurtyna się podnosi · trzej błaźni podskakują w kolejce, bohater przechodzi przed nimi w prawo · na „no money” każdy wywraca puste kieszenie, z ostatniej wylatuje ćma ·
    on nawet się nie zatrzymuje, tylko patrzy na nas · na „careful people” otwierają się drzwi BANK i wyskakuje trzech panów · na „paperwork” rozwija harmonijkę umowy, łapią ją zachwyceni."""
    kam = Kamera(*tor(t, [(0, (-10, 606, 1.10)), (2.2, (40, 606, 1.12)), (PUSTE + 0.8, (110, 606, 1.16)), (3.7, (180, 606, 1.10)), (WYSK, (836, 580, 1.0)), (UMOWA, (836, 580, 1.02)), (UMOWA + 0.25, (836, 580, 1.02)), (LAPIA + 0.35, (786, 650, 1.36)), (8.7, (792, 648, 1.40))]),
                 5 * math.exp(-9 * (t - DRZWI - 0.2)) * (t > DRZWI + 0.2) * math.sin(t * 70), 0)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((150, 184, 158), 31)
    klad(can, RZ.odcien(D.katedra(), (0.86, 1.18, 0.92)), 120, 900, kam, 0.45, 0, 1.0, 1.0)
    for i, (n, x, s) in enumerate(((1, -520, 1.0), (0, -300, 0.92), (3, -90, 1.05), (2, 150, 1.06), (1, 370, 0.98), (0, 590, 0.9), (3, 1290, 1.0), (2, 1500, 1.0))):
        klad(can, RZ.odcien(D.dom(n), (0.92, 1.12, 0.92)), x, 900, kam, 0.72, 0, s, s)
    klad(can, RZ.odcien(RZ.bruk(), (1.12, 1.22, 0.98)), 400, 850, kam, 1, 0, 1.6, 1)
    # portal i drzwi
    klad(can, portal(), DX, 950, kam, 1, 0, 0.98, 0.98)
    # panowie w drzwiach
    pan = [("bankier1", -128, 0.10, 0.55), ("bankier2", 138, 0.20, 0.55), ("bankier0", 14, 0.0, 0.52)]
    x_b = tor(t, [(0, -420), (2.6, 316), (3.5, 330), (4.4, 420), (4.9, 492), (8.7, 492)])
    idzie = t < 4.9
    dlb = tor(t, [(UMOWA - 0.35, (x_b + 40, 700)), (UMOWA - 0.05, (x_b + 60, 690)), (UMOWA + 0.2, (x_b + 164, 596), back), (8.7, (x_b + 164, 600))])
    chw = (DX - 78, 726)  # koniec umowy
    kon = tor(t, [(UMOWA, (dlb[0] + 12, dlb[1])), (LAPIA - 0.35, (DX - 240, 690), back), (LAPIA, chw), (8.7, chw)])
    otwor = [round(kam.pkt(DX + z * 222, 0)[0]) for z in (-1, 1)]
    boki = [(b, can.crop(b)) for b in ((0, 0, max(1, min(can.width, otwor[0])), can.height), (max(0, min(can.width - 1, otwor[1])), 0, can.width, can.height))]
    for kto, dx, od, s in pan:
        u = back(pr(t, WYSK + od, 0.32), 1.8)
        if t < WYSK + od:
            continue
        zl = t > LAPIA - 0.12 + od
        x = DX + dx + 60 * (1 - u)
        y = 950
        pas = y - 313 * s
        p = dict(s=s, dy=60 * (1 - u) - 12 * abs(math.sin((t - LAPIA) * 8 + od * 9)) * zl * math.exp(-1.2 * max(0, t - LAPIA - 0.4)), lean=(-7 if zl else 0) + 2 * szum(t, 30 + int(dx), 1), grot=5 * szum(t, 40 + int(dx), 1.4),
                 mina="radosc" if zl and t < 7.9 else "zdziwienie" if UMOWA + 0.15 < t < LAPIA + od else "neutral", wz=-1, mrug=mrugniecie(t, 5.2 + od, 8.2 + od))
        k = ease(pr(t, LAPIA - 0.25 + od * 0.6, 0.22))
        spocz = (x - 118 * s, pas + 24)
        cel = (chw[0] + (10, -40, 98)[round(od * 10)], chw[1] + (26, 74, 0)[round(od * 10)])
        if k > 0:
            p["L"] = ((lerp(spocz[0], cel[0], k), lerp(spocz[1], cel[1], k)), lerp(1, -1, k))
        RZ.stoi(can, v, kam, kto, x, y, p)
    for b, im in boki:  # nikt nie wystaje poza otwór drzwi (Wytyczne 1.1)
        can.paste(im, b[:2])
    for z in (-1, 1):  # skrzydła drzwi
        o = 1 - 0.80 * back(pr(t, DRZWI, 0.24), 1.3) + 0.02 * drga(t, DRZWI + 0.24, 3, 4, 5)
        klad(can, RZ.odcien(skrzydlo(), (lerp(0.7, 1, o),) * 3), DX + z * 228, 950, kam, 1.01, 0, -z * 0.97 * o, 0.98)
    # błaźni w kolejce
    for i, (kto, x, od) in enumerate(BL):
        a = PUSTE + od
        k = pr(t, a, 0.18)
        sk = abs(math.sin(t * 5.2 + i * 1.1)) if t < a else 0
        s = 0.60
        zz = ZIE - 44
        pas = zz - 313 * s
        rest_p, rest_l = (x + 92 * s, pas - 10), (x - 92 * s, pas - 10)
        gora = lambda z: (x + z * (196 + 16 * math.sin(t * 9 + i)) * s, pas - (506 + 30 * math.sin(t * 9 + i)) * s)
        bok = lambda z: (x + z * 128 * s, pas + 26 * s)
        L_, P_ = ((tuple(lerp(g, b, k) for g, b in zip(gora(z), bok(z))), z * (1 - 2 * k)) for z in (-1, 1))
        p = dict(s=s, dy=-34 * sk, sq=0.03 * math.sin(t * 10.4 + i), lean=3 * math.sin(t * 5.2 + i) * (t < a), grot=6 * math.sin(t * 5.2 + i + 1) * (t < a) + (9 * k if i % 2 else -9 * k) * (t > a), mina="radosc" if t < a else "smutek", wz=0,
                 P=P_, L=L_, dP="otwarta", dL="otwarta", mrug=mrugniecie(t, a + 0.5))
        def kiesz(c, info, x=x, pas=pas, s=s, a=a, i=i):
            q = back(pr(t, a, 0.22), 2.4)
            if t > a:
                for z in (-1, 1):
                    klad(c, RZ.kieszen(), x + z * 74 * s, pas - 34 * s, kam, 1, -z * 24 + drga(t, a + 0.1, 20, 3, 4), 0.9 * q, 0.9 * q)
        RZ.stoi(can, v, kam, kto, x, zz, p, None, kiesz)
        if i == 2 and t > a + 0.25:
            u = t - a - 0.25
            klad(can, RZ.cma(int(t * 14) % 2), x + 50 + 90 * u + 16 * math.sin(u * 9), pas - 30 - 210 * u + 14 * math.cos(u * 11), kam, 1.05, 12 * math.sin(u * 7), 0.72, 0.72)
    # bohater idzie przed błaznami
    krok = t * 8.6 if idzie else None
    mina = "neutral"
    wz = (5, 0) if t < 0.9 else (-5, 3) if t < 3.1 else (0.01, 0) if t < 3.75 else (6, 0) if t < 7.0 else (0.01, 0)
    if LAPIA + 0.1 < t < 7.2:
        mina, wz = "radosc", (0, 0)
    ruch = 26 * math.sin(t * 8.6)

    def umowa(c, info):
        if UMOWA - 0.35 < t:
            a = info["rece"]["P"]["dlon"]
            n = 5
            if t < UMOWA:
                harmonijka(c, kam, (a[0] - 4, a[1] - 30), (a[0] + 40, a[1] - 30), 3, t)
            else:
                harmonijka(c, kam, (a[0] + 2, a[1] - 14), kon, n, t)

    p = dict(s=S, dy=-7 * abs(math.sin(t * 8.6)) * idzie, lean=tor(t, [(0, 4), (4.4, 4), (4.9, 0), (UMOWA + 0.2, 5), (8.7, 3)]), grot=2 * szum(t, 5, 1.2) + (-3 if 1.0 < t < 3.1 else 0), mina=mina, wz=wz, mrug=mina == "neutral" and mrugniecie(t, 0.7, 2.3, 5.0, 7.7),
             L=((x_b - 76 - ruch * idzie, 806 - 10 * abs(ruch) / 26 * idzie), 1))
    p["P"] = ((x_b + 76 + ruch * idzie, 806 - 10 * abs(ruch) / 26 * idzie), -1) if t < UMOWA - 0.35 else (dlb, tor(t, [(UMOWA - 0.35, -1), (UMOWA - 0.1, 1)]))
    RZ.stoi_b(can, t, v, kam, x_b, ZIE + 18, p, krok, umowa)
    winieta(can, (12, 30, 22), 130)
    AM.zaslona(can, 1 - wyh(pr(t, ODSL, 0.42)))
    return koniec(can, kam)


def dz_glupcy(S_):
    from dzwieki import dzwon, papier, pop, skrzyp, stuk, swist, szum as sz
    S_.dodaj(swist(0.4, 200, 1600), 0, 0.4)
    S_.dodaj(sz(S_.T, 120, 900), 0, 0.03)
    for j in range(9):
        S_.dodaj(dzwon(2400 + 230 * (j % 3), 0.25, 14), 0.25 + j * 0.28, 0.07, -300 + 150 * (j % 3))
    for j in range(13):
        S_.dodaj(stuk(260 + 30 * (j % 2), 0.05), 0.2 + j * 0.365, 0.12, -300 + 70 * j)
    for i, (_, x, od) in enumerate(BL):
        S_.dodaj(pop(300 - 40 * i), PUSTE + od, 0.3, x)
        S_.dodaj(papier(0.1), PUSTE + od + 0.04, 0.2, x)
        S_.dodaj(dzwon(1900 - 260 * i, 0.4, 8), PUSTE + od + 0.12, 0.08, x)
    S_.dodaj(sz(0.9, 3000, 7000, lambda u: 0.5 + 0.5 * __import__("numpy").sin(u * 160)), PUSTE + 0.75, 0.05, 260)
    S_.dodaj(swist(0.6, 300, 1500), 3.75, 0.2, 700)
    S_.dodaj(skrzyp(240, 0.24), DRZWI, 0.18, DX)
    S_.dodaj(stuk(110, 0.22), DRZWI + 0.22, 0.6, DX)
    for od in (0, 0.1, 0.2):
        S_.dodaj(pop(380 + 700 * od), WYSK + od, 0.22, DX)
    for j in range(9):
        S_.dodaj(papier(0.07), UMOWA + j * 0.05, 0.3, 600 + 30 * j)
    S_.dodaj(papier(0.2), LAPIA, 0.4, DX)
    S_.dodaj(dzwon(1046, 0.9, 5), LAPIA + 0.05, 0.12)
    S_.dodaj(dzwon(1318, 0.9, 5), LAPIA + 0.15, 0.12)


UJECIA = {"glupcy": (glupcy, dz_glupcy)}
