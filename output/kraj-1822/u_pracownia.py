"""Miejsce „pracownia”: drukarnia w sepii i czerwieni (przewodnik, szewc)."""
import math

import ludzie as LD
import rzeczy as RZ
import u_ksiazka as KS
from PIL import ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import Kamera, arkusz, back, bohater, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, wej, winieta, wklej, wyh, zrob

RY = arkusz()
SEP = (188, 146, 104)


@RY
def sciana_p():
    """Ściana z desek, 1300 szerokości, do kładzenia obok siebie. Kotwica: lewy dolny róg."""
    w, h = 1300, 1000
    im = kawalek(w, h, pr_(-6, -6, w + 6, h + 6), SEP, 11, edge=0)
    RZ.kr(im, [((x, 0), (x, h)) for x in range(0, w, 130)], sh(SEP, 0.45), 0.8, 5)
    RZ.kr(im, [((x + 30 + (j * 41) % 70, 60 + j * 90), (x + 34 + (j * 41) % 70, 60 + j * 90 + 50 + (j * 23) % 60)) for x in range(0, w, 130) for j in range(10)], sh(SEP, 0.6), 0.6, 2.6)
    for x in range(14, w, 130):
        for y in (130, 700):
            im = wklej(im, kawalek(14, 14, RZ.elipsa_(7, 7, 4, 4), sh(SEP, 0.4), x, "gladki", edge=0), x, y)
    im = klej(im, kawalek(w, h, pr_(-6, 850, w + 6, 884), sh(SEP, 0.72), 12, edge=3))
    return zrob(im, (0, h), 1.0, kontur=0)[0]


@RY
def podloga():
    """Podłoga z desek. Kotwica: środek góry."""
    w, h = 1900, 300
    im = kawalek(w, h, pr_(-6, 4, w + 6, h + 6), (132, 90, 62), 13, edge=0)
    RZ.kr(im, [((0, 40 + j * 40 + j * j * 5), (w, 40 + j * 40 + j * j * 5)) for j in range(5)], (74, 46, 34), 0.8, 4)
    RZ.kr(im, [((60 + j * 210 + 70 * (i % 2), 40 + i * 40 + i * i * 5), (56 + j * 212 + 70 * (i % 2), 80 + i * 50 + i * i * 5)) for i in range(4) for j in range(9)], (74, 46, 34), 0.7, 3.4)
    return zrob(im, (w / 2, 4), 1.0, kontur=2.4)[0]


@RY
def arkusz_sus(v):
    """Zadrukowany arkusz suszący się na sznurze. Kotwica: góra środka."""
    im = kawalek(150, 200, krzywa([(10, 8), (75, 12), (140, 8), (144, 100), (138, 190), (75, 184), (12, 192), (6, 100)], 5), (250, 240, 212), 21 + v, "gladki", edge=4)
    if v:
        RZ.kr(im, [((26, 34 + j * 15), (124 - 26 * (j % 3 == 2), 34 + j * 15)) for j in range(10)], ATRAMENT, 0.6, 3)
    else:
        im = klej(im, kawalek(150, 200, [(40, 120), (40, 84), (75, 56), (110, 84), (110, 120)], (214, 150, 104), 24, "gladki", edge=2), 0.2)
        RZ.kr(im, [((28, 142 + j * 13), (122, 142 + j * 13)) for j in range(3)], ATRAMENT, 0.6, 3)
    for x in (34, 116):
        im = klej(im, kawalek(150, 200, pr_(x - 5, 2, x + 5, 26), (150, 100, 62), 26 + x, edge=1))
    return zrob(im, (75, 8), 1.0, kontur=2.4)[0]


@RY
def blat():
    """Stół warsztatu na dwóch kozłach. Kotwica: środek tylnej krawędzi blatu."""
    w, h = 1400, 220
    im = nowy(w, h)
    for x in (120, w - 180):
        im = klej(im, kawalek(w, h, [(x, 50), (x + 60, 50), (x + 86, 220), (x + 50, 220), (x + 30, 90), (x + 10, 220), (x - 26, 220)], (110, 70, 46), 31, edge=3))
    im = klej(im, kawalek(w, h, pr_(8, 40, w - 8, 76), (128, 84, 54), 32, edge=4))
    im = klej(im, kawalek(w, h, [(34, 6), (w - 34, 6), (w - 6, 48), (6, 48)], (178, 126, 80), 33, edge=4))
    return zrob(im, (w / 2, 10), 1.0, kontur=2.8)[0]


@RY
def okladka():
    """Zamknięty przewodnik, prawdziwy tytuł z 1822 r. Kotwica: środek dołu."""
    w, h, cx = 460, 560, 230
    im = kawalek(w, h, pr_(26, 16, w - 8, h - 6), (238, 226, 194), 41, "gladki", edge=3)
    im = klej(im, kawalek(w, h, pr_(8, 8, w - 26, h - 14), (158, 44, 40), 42, edge=6))
    im = klej(im, kawalek(w, h, pr_(8, 8, 50, h - 14), (122, 32, 32), 43, edge=3))
    x0, x1 = 66, w - 44
    RZ.kr(im, [((x0, 30), (x1, 30)), ((x1, 30), (x1, h - 38)), ((x1, h - 38), (x0, h - 38)), ((x0, h - 38), (x0, 30))], ZLOTO, 1, 5)
    c = (x0 + x1) / 2
    for i, (s, r) in enumerate((("SKETCH", 50), ("OF THE", 28), ("MOSQUITO", 50), ("SHORE", 50))):
        napis(im, s, c, 92 + i * 56, r, (244, 206, 112))
    napis(im, "including the", c, 330, 26, (244, 206, 112))
    napis(im, "TERRITORY OF", c, 366, 32, (244, 206, 112))
    napis(im, "POYAIS", c, 424, 66, (244, 206, 112))
    return zrob(im, (cx, h - 10), 1.0, kontur=3.0)[0]


@RY
def opera(tyl):
    """Opera z rozkładanki; tyl: szara tektura od tyłu. Kotwica: środek dołu."""
    w, h, cx = 420, 400, 210
    obr = [(14, 392), (14, 190), (70, 190), (70, 130), (130, 130), (cx, 64), (290, 130), (350, 130), (350, 190), (406, 190), (406, 392)]
    if tyl:
        im = kawalek(w, h, obr, (186, 172, 148), 51, edge=5)
        napis(im, "BACK", cx - 40, 190, 50, (120, 104, 84))
        RZ.kr(im, [((40 + j * 26, 224), (30 + j * 26, 372)) for j in range(14)], (130, 116, 94), 0.4, 3)
        return zrob(im, (cx, 392), 1.0, kontur=2.8)[0]
    im = kawalek(w, h, obr, (248, 222, 178), 52, edge=5)
    im = klej(im, kawalek(w, h, [(118, 134), (cx, 72), (302, 134)], (206, 96, 70), 53, edge=3))
    im = klej(im, kawalek(w, h, pr_(8, 184, 412, 206), (236, 196, 140), 54, edge=3))
    for i, x in enumerate((48, 100, 152, cx, 268, 320, 372)):
        im = klej(im, kawalek(w, h, [(x - 17, 372), (x - 17, 262), (x - 12, 240), (x, 228), (x + 12, 240), (x + 17, 262), (x + 17, 372)], (112, 48, 52) if i != 3 else (70, 34, 44), 55 + i, "gladki", edge=2), 0.25)
        if 0 < i < 6:
            im = klej(im, kawalek(w, h, pr_(x + 19, 214, x + 31, 376), (255, 244, 220), 65 + i, "gladki", edge=2), 0.3)
    im = klej(im, kawalek(w, h, pr_(8, 372, 412, 396), (224, 186, 132), 75, edge=3))
    napis(im, "OPERA", cx, 162, 42, CZERW)
    im = klej(im, kawalek(w, h, krzywa([(cx - 20, 118), (cx - 8, 96), (cx, 112), (cx + 8, 96), (cx + 20, 118), (cx, 126)], 5), ZLOTO, 76, "gladki", edge=2), 0.2)
    return zrob(im, (cx, 392), 1.0, kontur=2.8)[0]


@RY
def katedra_p():
    """Biała katedra z dwiema wieżami z rozkładanki. Kotwica: środek dołu."""
    w, h, cx = 380, 500, 190
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, [(60, 492), (60, 250), (cx, 168), (320, 250), (320, 492)], (252, 244, 226), 81, edge=5))
    for z in (-1, 1):
        x = cx + z * 122
        im = klej(im, kawalek(w, h, pr_(x - 44, 150, x + 44, 492), (246, 234, 208), 82 + z, edge=5))
        im = klej(im, kawalek(w, h, krzywa([(x - 46, 154), (x - 34, 104), (x, 74), (x + 34, 104), (x + 46, 154)], 6), (206, 96, 70), 84 + z, edge=3))
        RZ.kr(im, [((x, 110), (x, 150))], ATRAMENT, 0.6, 2)
        im = klej(im, kawalek(w, h, pr_(x - 4, 34, x + 4, 82), ZLOTO, 86 + z, "gladki", edge=1))
        im = klej(im, kawalek(w, h, pr_(x - 15, 46, x + 15, 54), ZLOTO, 88 + z, "gladki", edge=1))
        for y in (190, 300):
            im = klej(im, kawalek(w, h, [(x - 18, y + 62), (x - 18, y + 18), (x, y), (x + 18, y + 18), (x + 18, y + 62)], (92, 70, 74), 90 + y + z, "gladki", edge=2), 0.2)
    im = klej(im, kawalek(w, h, RZ.elipsa_(cx, 268, 34, 34), (92, 140, 156), 95, "gladki", edge=3))
    RZ.kr(im, [((cx, 268), (cx + 33 * math.cos(a), 268 + 33 * math.sin(a))) for a in (j * math.pi / 4 for j in range(8))], (250, 240, 214), 1, 4)
    im = klej(im, kawalek(w, h, [(cx - 36, 492), (cx - 36, 392), (cx, 344), (cx + 36, 392), (cx + 36, 492)], (112, 66, 48), 96, edge=3))
    return zrob(im, (cx, 492), 1.0, kontur=2.8)[0]


@RY
def rzeka():
    """Wstążka rzeki ze złotem, leży na prawej stronie. Kotwica: góra środka."""
    w, h = 460, 210
    im = kawalek(w, h, krzywa([(196, 6), (258, 6), (300, 50), (250, 90), (330, 130), (452, 176), (440, 204), (60, 204), (30, 176), (150, 130), (180, 90), (160, 50)], 6), (92, 172, 190), 101, "gladki", edge=5)
    for j in range(5):
        RZ.kr(im, [((150 + 30 * j, 60 + 28 * j), (190 + 34 * j, 56 + 28 * j))], (214, 240, 240), 0.9, 4)
    return zrob(im, (227, 8), 1.0, kontur=2.6)[0]


@RY
def zloto(v):
    """Samorodek. Kotwica: środek."""
    im = kawalek(70, 60, ([(8, 36), (20, 12), (42, 8), (62, 26), (56, 48), (24, 54)], [(10, 28), (30, 8), (58, 16), (62, 40), (38, 54), (14, 46)])[v], (244, 196, 72), 111 + v, "gladki", edge=3)
    RZ.kr(im, [((22, 22), (36, 18)), ((40, 34), (52, 30))], (255, 244, 190), 1, 4)
    return zrob(im, (35, 32), 1.0, kontur=2.4)[0]


@RY
def patyk(dl):
    """Podpórka z listewki z krzyżakiem. Kotwica: góra."""
    im = nowy(90, dl + 20)
    im = klej(im, kawalek(90, dl + 20, pr_(38, 6, 52, dl + 14), (176, 122, 74), 121, edge=2))
    im = klej(im, kawalek(90, dl + 20, [(12, dl - 6), (20, dl - 16), (78, dl + 6), (72, dl + 16)], (150, 100, 62), 122, edge=2))
    return zrob(im, (45, 8), 1.0, kontur=2.4)[0]


def pracownia(can, t, kam):
    for j in (-1, 0, 1):
        klad(can, sciana_p(), -900 + 1298 * j + 1298, 890, kam, 0.8)
    klad(can, podloga(), 400, 846, kam, 0.9)
    klad(can, podloga(), 2290, 846, kam, 0.9)
    klad(can, podloga(), -1490, 846, kam, 0.9)


def pranie(can, t, kam, x0, x1, n, y=236):
    """Arkusze na sznurze."""
    sznur(can, kam, (x0, y), (x1, y + 10), 4, par=0.85)
    for j in range(n):
        x = lerp(x0 + 90, x1 - 90, j / (n - 1))
        klad(can, arkusz_sus(j % 2), x, y + 4, kam, 0.85, 2.2 * math.sin(t * 1.5 + j * 1.3), 0.9, 0.9)


# ---------- przewodnik ----------
LADUJE, OTWIERA, KART0, KART1, OPE, KAT, RZE, ODJ, CHWYT = 0.30, 1.55, 2.55, 4.45, 4.75, 5.85, 6.75, 8.00, 8.62
BX, BY = 400, 836
STRONY = (1, 48, 96, 144, 201, 260, 310, 355)


def przewodnik(t):
    """Bohater z hukiem kładzie przewodnik (prawdziwy tytuł) i jest z niego dumny · książka się otwiera, kartki lecą, licznik stron dobija do 355 ·
    z książki wyskakują: opera, katedra, rzeka ze złotem · odjazd: opera obraca się tyłem i widać, że stoi na patyku, katedra się przewraca, bohater łapie ją w ostatniej chwili i patrzy na nas."""
    kam = Kamera(*tor(t, [(0, (400, 596, 1.10)), (1.4, (410, 606, 1.18)), (KART0, (400, 606, 1.10)), (OPE, (330, 600, 1.16)), (KAT, (390, 600, 1.18)), (RZE, (440, 620, 1.20)), (7.8, (440, 620, 1.22)), (ODJ + 0.5, (400, 580, 0.99), ease), (10.1, (404, 584, 1.03))]),
                 7 * math.exp(-9 * (t - LADUJE)) * (t > LADUJE) * math.sin(t * 72), 8 * math.exp(-9 * (t - LADUJE)) * (t > LADUJE) * math.cos(t * 59))
    v = int(t * 8 + 1e-6) % 3
    can = plotno(SEP, 51)
    pracownia(can, t, kam)
    pranie(can, t, kam, -380, 1190, 9)
    # bohater za stołem
    HX, HY = 400, 850
    otw = ease(pr(t, OTWIERA, 0.45))
    spd = wej(pr(t, 0, LADUJE))
    by = lerp(BY - 190, BY + 6, spd)
    up = tor(t, [(ODJ + 0.05, 0), (CHWYT, 1, wej)])  # katedra się przewraca
    katk = 58 * up if t < CHWYT else tor(t, [(CHWYT, 58), (CHWYT + 0.30, 13, back), (10.1, 13)]) + drga(t, CHWYT + 0.3, 3, 3, 3)
    KX_ = 640
    # punkt chwytu na katedrze
    r = math.radians(katk)
    ch = (KX_ + 126 * math.cos(r) + 176 * math.sin(r), BY + 24 + 126 * math.sin(r) - 176 * math.cos(r))  # zewnętrzny brzeg dalszej wieży: ręka prawie wyprostowana
    odl = tor(t, [(0, 0), (OTWIERA, 0), (OTWIERA + 0.4, 1), (OPE - 0.1, 1)])  # odsuwa się za książkę
    sx = HX + tor(t, [(0, -236), (OTWIERA - 0.1, -236), (OTWIERA + 0.55, 0), (KART1, 0), (OPE - 0.1, 10), (ODJ, 10), (CHWYT, 66), (10.1, 60)])
    KS_ = 600  # zamknięta książka stoi obok niego
    dP = tor(t, [(0, (KS_ - 176, by - 250)), (LADUJE, (KS_ - 176, BY - 244), wej), (0.8, (KS_ - 170, BY - 250)), (1.0, (KS_ - 120, BY - 446), back), (OTWIERA - 0.05, (KS_ - 120, BY - 446)), (OTWIERA + 0.45, (HX + 236, BY - 246)), (KART0, (HX + 236, BY - 238)), (KART1, (HX + 236, BY - 238)), (OPE + 0.1, (HX + 156, BY - 330), back), (KAT - 0.05, (HX + 156, BY - 300)), (KAT + 0.18, (HX + 262, BY - 170)),
                 (6.4, (HX + 106, BY - 34)), (ODJ, (HX + 106, BY - 34)), (ODJ + 0.28, (HX + 284, BY - 70)), (CHWYT - 0.12, (HX + 300, BY - 130)), (CHWYT, ch, wej)])
    if t >= CHWYT:
        dP = ch
    if KART0 < t < KART1:
        dP = (dP[0] - 26 * abs(math.sin(t * 7.5)), dP[1] - 70 * abs(math.sin(t * 7.5)))
    dL = tor(t, [(0, (sx - 116, BY - 34)), (OTWIERA, (sx - 116, BY - 34)), (KART0, (HX - 236, BY - 238)), (KART1, (HX - 236, BY - 238)), (OPE, (HX - 106, BY - 34))])
    if KART0 < t < KART1:
        dL = (dL[0] + 26 * abs(math.cos(t * 7.5)), dL[1] - 70 * abs(math.cos(t * 7.5)))
    rP = (dP, tor(t, [(0, 1), (OTWIERA, 1), (OTWIERA + 0.4, -1), (KART1, -1), (OPE, 1), (KAT, 1), (6.4, -1), (ODJ, -1), (CHWYT, 1)]))
    rL = (dL, 1)
    tyl = "" if t < OTWIERA + 0.3 else "LP" if t < OPE + 0.04 else "L" if t < KAT or t > ODJ + 0.3 else "LP"  # za rozkładankami rąk nie widać
    mina = "radosc" if LADUJE < t < 1.45 or OPE < t < ODJ - 0.1 else "zdziwienie" if ODJ + 0.1 < t < CHWYT + 0.45 else "neutral"
    wz = (0, 7) if t < KART1 + 0.2 else (6, 3) if t < CHWYT + 0.45 else (0.01, 0)
    uniesienie = -120 * (0.5 + 0.5 * odl)  # stoi za stołem

    def ksiazka(c, info):
        klad(can, blat(), 400, BY, kam, 1.0)
        if otw < 0.5:
            klad(can, okladka(), KS_ + 10 - 200 * otw, by + 22, kam, 1.02, drga(t, LADUJE, 2.4, 5, 6), 0.80 * (1 - 1.7 * otw), 0.80 * (1 - 0.05 * drga(t, LADUJE, 1, 5, 8)))
        else:
            klad(can, KS.ksiega(), BX, BY + 2, kam, 1.02, 0, 0.62 * (0.4 + 1.2 * (otw - 0.5)), 0.30)
        if t > OPE:  # patyk stoi za operą, widać go dopiero, gdy się odwróci
            o = back(pr(t, OPE, 0.34), 1.7)
            obr = math.cos(math.pi * ease(pr(t, ODJ, 0.5)))
            klad(can, opera(obr < 0), 196, BY + 20, kam, 1.02, 0.6 * math.sin(t * 1.3) + drga(t, OPE + 0.3, 3, 3, 4), 0.92 * (abs(obr) if abs(obr) > 0.04 else 0.04), 0.92 * o)
            if obr < 0:
                klad(can, patyk(250), 274, BY - 216, kam, 1.03, 9, abs(obr), 1.0)
        if t > RZE:
            q = back(pr(t, RZE, 0.4), 1.5)
            klad(can, rzeka(), 850, BY + 8, kam, 1.02, 0, 0.92 * q, 0.36 * q)
            for j in range(7):
                od = RZE + 0.25 + j * 0.13
                if t > od:
                    x, y = 850 + (-80, 60, -20, 130, -130, 30, 90)[j], BY + (30, 26, 48, 58, 64, 70, 40)[j]
                    u = pr(t, od, 0.26)
                    klad(can, zloto(j % 2), x + 5 * math.sin(t * 2 + j), y - 130 * 4 * u * (1 - u) * 0.6, kam, 1.03, 30 * j + 90 * (1 - u), 0.62 * back(u), 0.62 * back(u))
        if t > KAT:
            o = back(pr(t, KAT, 0.34), 1.7)
            if t > ODJ:
                klad(can, patyk(200), KX_ + 34, BY - 150, kam, 1.01, -14 - 50 * up, 0.9, 0.9)
            klad(can, katedra_p(), KX_, BY + 24, kam, 1.03, katk + 0.6 * math.sin(t * 1.5 + 1) + drga(t, KAT + 0.3, 3, 3, 4), 0.80, 0.80 * o)
        if KART0 - 0.1 < t < KART1 + 0.25:  # lecące kartki
            for j in range(4):
                u = (t * 3.1 + j / 4) % 1
                klad(can, KS.strona(), BX, BY + 22, kam, 1.03, 0, 0.60 * math.cos(math.pi * u) * pr(t, KART0 - 0.1, 0.2), 0.20 + 0.15 * math.sin(math.pi * u))

    bohater(can, t, v, kam, sx, HY, dict(s=0.84, dy=tor(t, [(0, -40), (LADUJE, 12, wej), (0.7, 0, back), (ODJ + 0.1, 0), (CHWYT, 10), (CHWYT + 0.4, 0)]), sq=0.007 * math.sin(t * 2),
                                         lean=tor(t, [(0, -2), (LADUJE, 3, wej), (0.8, 0), (ODJ + 0.1, 0), (CHWYT, 10, wej), (CHWYT + 0.4, 5), (10.1, 5)]), grot=tor(t, [(0, 0), (LADUJE, 6), (0.9, -5), (1.5, 4), (KART0, 6), (KART1, 5), (OPE + 0.2, -6), (KAT + 0.2, 6), (RZE + 0.2, 9), (ODJ, 2), (CHWYT, 9), (CHWYT + 0.5, -3), (10.1, 0)]) + szum(t, 12, 1.2),
                                         mina=mina, wz=wz, mrug=mina == "neutral" and mrugniecie(t, 1.75, 3.6, 9.35), P=rP, L=rL, tyl=tyl, cala="P" if t > ODJ + 0.3 else "", dP="otwarta" if t > OTWIERA else "piesc", dL="otwarta" if t > OTWIERA else "piesc"), ksiazka)
    if KART0 - 0.1 < t < OPE + 0.5:  # licznik stron
        i = min(len(STRONY) - 1, int(pr(t, KART0, KART1 - KART0 - 0.1) * len(STRONY)))
        k = back(pr(t, KART0 - 0.1, 0.25)) * (1 - pr(t, OPE + 0.2, 0.25))
        d = drga(t, KART1 - 0.1, 0.25, 4, 5)
        klad(can, RZ.tabliczka(f"PAGE {STRONY[i]}", 66, KREM, CZERW if i == 7 else ATRAMENT), 790, 330, kam, 1.03, 3 * math.sin(t * 2.1) + (2 * math.sin(t * 40) if i < 7 else 0), max(0.01, k * (1 + d)), max(0.01, k * (1 + d)))
    winieta(can, (40, 20, 10), 140)
    return koniec(can, kam)


def dz_przewodnik(S):
    from dzwieki import dzwon, moneta, papier, pop, skrzyp, stuk, swist
    S.dodaj(swist(0.28, 200, 1200), 0, 0.35)
    S.dodaj(stuk(72, 0.34), LADUJE, 0.85)
    S.dodaj(dzwon(1046, 0.8, 5), LADUJE + 0.2, 0.12)
    S.dodaj(papier(0.4), OTWIERA, 0.4)
    S.dodaj(stuk(130, 0.16), OTWIERA + 0.42, 0.35)
    for j in range(16):
        S.dodaj(papier(0.09), KART0 + j * 0.118, 0.28, 300 + 20 * j)
        S.dodaj(stuk(900, 0.02), KART0 + j * 0.118, 0.10, 860)
    S.dodaj(dzwon(1568, 0.8, 6), KART1 - 0.1, 0.18, 860)
    for x, t0, f in ((196, OPE, 300), (640, KAT, 360), (850, RZE, 420)):
        S.dodaj(pop(f, 0.14), t0, 0.4, x)
        S.dodaj(papier(0.16), t0 + 0.04, 0.35, x)
    for j in range(7):
        S.dodaj(moneta(2300 + 180 * j), RZE + 0.45 + j * 0.13, 0.13, 850)
    S.dodaj(swist(0.5, 300, 1500), ODJ, 0.3, 200)
    S.dodaj(skrzyp(210, 0.5), ODJ + 0.08, 0.2, 640)
    S.dodaj(stuk(160, 0.14), CHWYT, 0.5, 700)
    S.dodaj(stuk(480, 0.05), CHWYT + 0.12, 0.2, 720)


# ---------- szewc ----------
@RY
def prasa(co):
    """Prasa drukarska: "rama" (kotwica: środek dołu), "plyta" (kotwica: góra śruby), "dzwignia" (kotwica: oś)."""
    k = (120, 74, 48)
    if co == "rama":
        w, h, cx = 520, 760, 260
        im = nowy(w, h)
        for x in (54, 410):
            im = klej(im, kawalek(w, h, pr_(x, 60, x + 56, 752), k, 131 + x, edge=5))
            hat(im, x + 40, 90, 42, 0, 15, 12, -5, sh(k, 0.4), 0.5, 2.2)
        im = klej(im, kawalek(w, h, krzywa([(20, 40), (260, 10), (500, 40), (500, 104), (260, 120), (20, 104)], 5), sh(k, 1.15), 134, edge=5))
        im = klej(im, kawalek(w, h, pr_(20, 520, 500, 580), sh(k, 1.1), 135, edge=5))
        im = klej(im, kawalek(w, h, pr_(90, 494, 430, 524), (92, 96, 104), 136, edge=3))
        for x in (30, 400):
            im = klej(im, kawalek(w, h, pr_(x, 730, x + 90, 756), sh(k, 0.8), 137 + x, edge=3))
        im = klej(im, kawalek(w, h, RZ.elipsa_(cx, 62, 26, 26), ZLOTO, 139, "gladki", edge=3))
        return zrob(im, (cx, 754), 1.0, kontur=3.0)[0]
    if co == "plyta":
        im = nowy(360, 330)
        im = klej(im, kawalek(360, 330, pr_(156, 0, 204, 270), (150, 154, 160), 141, edge=3))
        RZ.kr(im, [((156, 14 + j * 20), (204, 4 + j * 20)) for j in range(13)], (70, 72, 82), 0.9, 4)
        im = klej(im, kawalek(360, 330, pr_(14, 258, 346, 318), (92, 96, 104), 142, edge=4))
        return zrob(im, (180, 4), 1.0, kontur=2.8)[0]
    im = kawalek(330, 70, krzywa([(12, 26), (150, 20), (300, 26), (318, 36), (300, 46), (150, 48), (12, 44)], 5), (168, 116, 72), 143, edge=4)
    im = klej(im, kawalek(330, 70, RZ.elipsa_(300, 35, 24, 24), CZERW, 144, "gladki", edge=4))
    return zrob(im, (18, 35), 1.0, kontur=2.6)[0]


@RY
def banknot():
    """Dolar Banku Poyais. Kotwica: środek."""
    w, h = 210, 120
    im = kawalek(w, h, pr_(6, 6, w - 6, h - 6), (244, 234, 206), 151, "gladki", edge=3)
    RZ.kr(im, [((16, 16), (w - 16, 16)), ((w - 16, 16), (w - 16, h - 16)), ((w - 16, h - 16), (16, h - 16)), ((16, h - 16), (16, 16))], (64, 118, 84), 1, 3.4)
    napis(im, "BANK OF POYAIS", w / 2, 33, 20, (48, 84, 62))
    napis(im, "ONE", 50, 68, 25, (48, 84, 62))
    napis(im, "DOLLAR", 136, 68, 25, (48, 84, 62))
    RZ.kr(im, [((40, 94), (170, 94))], (48, 84, 62), 0.7, 2.4)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.4)[0]


@RY
def godlo():
    """Godło Poyais: tarcza i dwa jednorożce. Kotwica: góra środka."""
    w, h, cx = 520, 330, 260
    im = nowy(w, h)
    for z in (-1, 1):
        o = lambda q: [(cx + z * x, y) for x, y in q]
        im = klej(im, kawalek(w, h, krzywa(o([(70, 292), (86, 210), (120, 150), (112, 118), (92, 122), (76, 112), (84, 92), (112, 76), (136, 58), (156, 62), (184, 96), (206, 160), (214, 240), (206, 296)]), 6), (250, 246, 236), 161 + z, "gladki", edge=5))
        im = klej(im, kawalek(w, h, krzywa(o([(150, 56), (176, 74), (206, 128), (226, 200), (232, 270), (206, 240), (190, 176), (166, 112)]), 6), (206, 150, 92), 163 + z, "gladki", edge=3))
        im = klej(im, kawalek(w, h, o([(128, 62), (142, 56), (100, 4)]), ZLOTO, 165 + z, "gladki", edge=2))
        im = klej(im, kawalek(w, h, o([(146, 60), (164, 62), (160, 36)]), (250, 246, 236), 167 + z, "gladki", edge=2))
        ImageDraw.Draw(im).ellipse([px(cx + z * 122 - 5), px(84), px(cx + z * 122 + 5), px(95)], fill=(40, 30, 34, 255))
    im = klej(im, kawalek(w, h, krzywa([(cx - 74, 96), (cx, 84), (cx + 74, 96), (cx + 72, 190), (cx + 44, 246), (cx, 276), (cx - 44, 246), (cx - 72, 190)], 5), (64, 148, 84), 171, edge=5))
    im = klej(im, kawalek(w, h, pr_(cx - 13, 92, cx + 13, 268), (250, 246, 232), 172, "gladki", edge=2))
    im = klej(im, kawalek(w, h, pr_(cx - 70, 150, cx + 70, 176), (250, 246, 232), 173, "gladki", edge=2))
    im = klej(im, kawalek(w, h, [(cx - 44, 84), (cx - 52, 40), (cx - 24, 60), (cx, 30), (cx + 24, 60), (cx + 52, 40), (cx + 44, 84)], ZLOTO, 174, "gladki", edge=3))
    im = klej(im, kawalek(w, h, krzywa([(40, 270), (cx, 288), (w - 40, 270), (w - 56, 296), (w - 40, 322), (cx, 326), (40, 322), (56, 296)], 4), CZERW, 175, edge=4))
    napis(im, "EMBASSY OF POYAIS", cx, 304, 32, KREM)
    return zrob(im, (cx, 30), 1.0, kontur=2.8)[0]


@RY
def drzwi_p(co):
    """Drzwi pracowni: "rama" z ciemnym wejściem (środek dołu) albo "skrzydlo" (dolny róg przy zawiasie)."""
    if co == "skrzydlo":
        im = kawalek(330, 640, pr_(6, 6, 324, 636), (146, 52, 46), 181, edge=5)
        for y in (40, 330):
            im = klej(im, kawalek(330, 640, pr_(48, y, 282, y + 250), (168, 66, 56), 182 + y, edge=4))
        im = klej(im, kawalek(330, 640, RZ.elipsa_(292, 340, 13, 13), ZLOTO, 185, "gladki", edge=2))
        return zrob(im, (6, 636), 1.0, kontur=2.8)[0]
    im = kawalek(420, 690, pr_(6, 6, 414, 690), (104, 66, 44), 186, edge=5)
    im = klej(im, kawalek(420, 690, pr_(44, 44, 376, 692), (236, 196, 132), 187, edge=0))
    RZ.kr(im, [((60, 90 + j * 60), (360, 84 + j * 60)) for j in range(10)], (196, 150, 92), 0.6, 5)
    return zrob(im, (210, 684), 1.0, kontur=2.8)[0]


@RY
def order_():
    """Order większy od szewca. Kotwica: góra wstęgi."""
    w, h, cx = 520, 760, 260
    im = nowy(w, h)
    for z in (-1, 1):
        im = klej(im, kawalek(w, h, [(cx + z * 10, 8), (cx + z * 92, 8), (cx + z * 60, 250), (cx - z * 30, 250)], (64, 148, 84) if z > 0 else (250, 246, 232), 191 + z, edge=4))
    q = [(cx + (250 if j % 2 == 0 else 176) * math.cos(j * math.pi / 12 - math.pi / 2), 476 + (250 if j % 2 == 0 else 176) * math.sin(j * math.pi / 12 - math.pi / 2)) for j in range(24)]
    im = klej(im, kawalek(w, h, q, ZLOTO, 193, edge=6))
    im = klej(im, kawalek(w, h, RZ.elipsa_(cx, 476, 160, 160), (250, 240, 212), 194, "gladki", edge=5))
    im = klej(im, kawalek(w, h, krzywa([(cx - 62, 402), (cx - 8, 400), (cx - 2, 438), (cx + 40, 452), (cx + 74, 468), (cx + 76, 486), (cx - 14, 488), (cx - 62, 486), (cx - 58, 440)], 5), CZERW, 195, "gladki", edge=4))
    im = klej(im, kawalek(w, h, pr_(cx - 62, 482, cx - 30, 502), (112, 66, 48), 196, "gladki", edge=2))
    im = klej(im, kawalek(w, h, pr_(cx - 30, 482, cx + 78, 492), (112, 66, 48), 197, "gladki", edge=2))
    RZ.kr(im, [((cx - 30, 414 + j * 11), (cx - 4 + j * 5, 410 + j * 11)) for j in range(4)], KREM, 1, 4)
    napis(im, "OFFICIAL", cx, 372, 38, ATRAMENT)
    napis(im, "SHOEMAKER", cx, 530, 42, ATRAMENT)
    napis(im, "to the Princess", cx, 566, 30, CZERW)
    return zrob(im, (cx, 10), 1.0, kontur=3.0)[0]


@RY
def pantofelek():
    """Niedokończony pantofelek: brakuje obcasa, zwisa nitka z igłą. Kotwica: środek."""
    w, h = 220, 150
    im = kawalek(w, h, krzywa([(22, 34), (54, 24), (78, 52), (130, 74), (188, 84), (206, 100), (194, 114), (110, 112), (60, 98), (30, 100)], 6), (206, 92, 110), 201, "gladki", edge=4)
    im = klej(im, kawalek(w, h, krzywa([(30, 98), (62, 98), (112, 112), (196, 112), (190, 122), (104, 124), (36, 108)], 5), (150, 100, 62), 202, "gladki", edge=2))
    im = klej(im, kawalek(w, h, krzywa([(120, 62), (136, 46), (148, 64), (166, 56), (160, 82), (132, 82)], 6), (250, 226, 170), 203, "gladki", edge=2))
    d = ImageDraw.Draw(im)
    d.line([(px(x), px(y)) for x, y in krzywa([(34, 44), (12, 60), (18, 92), (8, 124), (18, 124), (28, 92)], 6)[:19]], fill=(250, 246, 232, 255), width=px(3.4))
    d.line([(px(8), px(122)), (px(30), px(142))], fill=(120, 124, 134, 255), width=px(4))
    return zrob(im, (110, 80), 1.0, kontur=2.6)[0]


DRUK = [3.06, 3.44, 3.82, 4.20]  # uderzenia prasy
FLAG, PAN2, GOD, DRZ, WYSZ, ORD, PADA = 1.02, 2.65, 4.72, 5.75, 6.05, 7.95, 9.35
PX_, DX_ = 560, 1330
ZIEM = 950


def szewc(t):
    """Na stole stoi samotna opera; bohater wbija w nią flagę POYAIS, bo opera potrzebuje kraju · prasa bije banknoty, lecą na wszystkie strony ·
    nad drzwi spada godło z jednorożcami EMBASSY OF POYAIS · drzwi się otwierają, wychodzi szewc z niedokończonym pantofelkiem · bohater wiesza mu order większy od niego ·
    szewc jest dumny i przewraca się pod ciężarem: zza orderu wystaje tylko głowa i podeszwy."""
    kam = Kamera(*tor(t, [(0, (130, 580, 1.08)), (1.0, (100, 590, 1.14)), (PAN2 - 0.4, (160, 586, 1.08)), (PAN2 + 0.4, (500, 586, 1.04)), (GOD - 0.4, (540, 586, 1.05)), (GOD + 0.35, (1210, 572, 0.99)), (ORD, (1210, 572, 1.0)), (PADA + 0.4, (1200, 580, 1.03)), (11.3, (1200, 584, 1.05))]),
                 5 * sum(math.exp(-11 * (t - a)) * (t > a) for a in DRUK) * math.sin(t * 72) * 0.7 + 6 * math.exp(-9 * (t - GOD - 0.26)) * (t > GOD + 0.26) * math.sin(t * 70), 8 * math.exp(-8 * (t - PADA - 0.42)) * (t > PADA + 0.42) * math.cos(t * 60))
    v = int(t * 8 + 1e-6) % 3
    can = plotno(SEP, 51)
    pracownia(can, t, kam)
    pranie(can, t, kam, -420, 820, 7)
    # drzwi, godło
    klad(can, drzwi_p("rama"), DX_, 900, kam, 1, 0, 0.86, 0.80)
    o = 1 - 0.86 * back(pr(t, DRZ, 0.3), 1.3)
    # stół z operą
    klad(can, blat(), -90, 836, kam, 1.0, 0, 0.56, 1)
    klad(can, opera(False), -110, 852, kam, 1.0, 0.7 * math.sin(t * 1.4) + drga(t, FLAG, 5, 4, 5), 0.86, 0.86)
    # prasa
    wcis = max((1 - abs((t - a) / 0.13 + 0.0) if abs(t - a) < 0.13 else 0) for a in DRUK) if t < 4.6 else 0
    klad(can, prasa("plyta"), PX_, 296 + 104 * ease(wcis) - 24, kam, 1, 0, 0.90, 0.90)
    klad(can, prasa("rama"), PX_, 952, kam, 1, drga(t, DRUK[0], 0.8, 6, 6), 0.92, 0.92)
    kd = 194 - 36 * ease(wcis)  # dźwignia: gałka w górze, przy uderzeniu w dole
    dz = (PX_ + 4 + 203 * math.cos(math.radians(kd)), 414 + 40 * ease(wcis) + 203 * math.sin(math.radians(kd)))
    for i, a in enumerate(DRUK):  # banknoty: po trzy na uderzenie, spadają i zostają na podłodze
        for j in range(4):
            u = t - a - 0.05 - 0.05 * j
            if u < 0:
                continue
            zz = 900 + 22 * ((i * 3 + j) % 4)
            kx = PX_ + (-300 + 145 * ((i * 5 + j * 2) % 6)) + 60 * j
            q = clamp(u / 1.05)
            x = lerp(PX_ + 60, kx, wyh(q))
            y = lerp(750, zz, q) - 330 * 4 * q * (1 - q) * (0.7 + 0.15 * j)
            klad(can, banknot(), x + 10 * math.sin(u * 9) * (1 - q), y, kam, 1.03, (260 * q + 40 * j) * (1 if j % 2 else -1) if q < 1 else (12 * ((i + j) % 5) - 24), 0.62, 0.62 * (1 if q < 1 else 0.62))
    klad(can, prasa("dzwignia"), PX_ + 4, 414 + 40 * ease(wcis), kam, 1.0, kd, 0.72, 0.9)
    # warsztat szewca na prawo od drzwi
    klad(can, blat(), 1800, 836, kam, 1.0, 0, 0.42, 1)
    klad(can, RZ.tabliczka("COBBLER", 46), 1790, 440, kam, 1.0, -2)
    for j, m in enumerate(((1, 1, 1), (0.5, 0.8, 1.3), (0.7, 1.4, 0.8))):
        klad(can, RZ.odcien(pantofelek(), m), 1640 + 150 * j, 812, kam, 1.0, 0, 0.84, 0.84)
    if t > GOD:
        y = tor(t, [(GOD, -240), (GOD + 0.26, 188, wej), (GOD + 0.5, 176, back)]) + drga(t, GOD + 0.26, 9, 3, 5)
        for z in (-1, 1):
            sznur(can, kam, (DX_ + z * 150, -60), (DX_ + z * 150, y + 70))
        klad(can, godlo(), DX_, y - 14, kam, 1.01, 1.0 * math.sin(t * 1.7) + drga(t, GOD + 0.26, 5, 2.2, 3), 0.72, 0.72)
    # szewc
    pada = pr(t, PADA, 0.42)
    kat = -84 * wej(pada) + drga(t, PADA + 0.42, -5, 4, 5)
    if t > DRZ + 0.1:
        SX = tor(t, [(WYSZ, DX_), (WYSZ + 0.9, DX_ - 30), (11.3, DX_ - 30)])
        s = tor(t, [(WYSZ, 0.55), (WYSZ + 0.9, 0.62)])
        zie = tor(t, [(WYSZ, 896), (WYSZ + 0.9, 950)])
        idz = WYSZ < t < WYSZ + 0.9
        ordr = t > ORD
        mina = "neutral" if t < 6.9 else "radosc" if ordr and t < PADA else "zdziwienie"
        if pada <= 0:
            pas = zie - 313 * s
            u, w = tor(t, [(WYSZ, (122, 30)), (WYSZ + 0.30, (286, -150)), (WYSZ + 0.62, (206, -404), back)])  # wychodzi i dumnie podnosi pantofelek
            ld = (SX + u * s, pas + w * s + 4 * math.sin(t * 2))
            if t > WYSZ + 0.08:  # wyszedł przed drzwi
                klad(can, drzwi_p("skrzydlo"), DX_ + 143, 897, kam, 1.01, 0, -0.84 * o, 0.79)
            RZ.stoi(can, v, kam, "szewc", SX, zie, dict(s=s, dy=-6 * abs(math.sin(t * 9)) * idz, mina=mina, wz=-1 if t < ORD else 0, mrug=mina == "neutral" and mrugniecie(t, 6.6), grot=tor(t, [(6, 0), (6.6, 5), (7.2, -4), (ORD, 2), (ORD + 0.4, -6), (PADA, -8)]), lean=tor(t, [(ORD, 0), (ORD + 0.12, 7, wyh), (ORD + 0.5, 0), (PADA - 0.35, 0), (PADA, 4)]),
                                                          L=((SX - 122 * s, pas + 34 * s), 1), P=(ld, 1), dP="piesc"), t * 9 if idz else None,
                    lambda c, i: klad(c, pantofelek(), ld[0] + 26, ld[1] - 34, kam, 1.02, -8 + 3 * math.sin(t * 2), 0.62, 0.62) if t < ORD + 0.2 else None)
        else:
            # leży na plecach pod orderem: zza orderu wystaje głowa, przed nim podeszwy (rysowane niżej)
            k = wej(pada)
            klad(can, LD.glowa("szewc", "zdziwienie" if t < 10.2 else "neutral", mrugniecie(t, 10.6)), SX, lerp(640, 728, k) + drga(t, PADA + 0.42, -12, 5, 7), kam, 1.02, 0, 0.62, 0.62)
    if t <= WYSZ + 0.08 or pada > 0:
        klad(can, drzwi_p("skrzydlo"), DX_ + 143, 897, kam, 1.01, 0, -0.84 * o, 0.79)
    # bohater
    hx = tor(t, [(0, 150), (PAN2 - 0.1, 156), (GOD - 0.4, 156), (GOD + 0.45, 1000), (11.3, 1000)])
    idb = GOD - 0.4 < t < GOD + 0.45
    S = 0.74
    pasb = 962 - 313 * S
    dp = tor(t, [(0, (hx + 94, 756)), (PAN2 + 0.1, (hx + 94, 756)), (DRUK[0] - 0.14, dz)])
    dl = tor(t, [(0, (hx - 206, 480)), (0.5, (hx - 204, 440)), (FLAG - 0.24, (-90, 424)), (FLAG, (-104, 566), wej), (FLAG + 0.25, (-100, 560)), (1.7, (hx - 94, 756)), (GOD, (hx - 94, 756)), (11.3, (hx - 94, 756))])
    stP, stL = tor(t, [(0, -1), (PAN2 + 0.1, -1), (DRUK[0] - 0.14, 1)]), tor(t, [(0, -1), (1.3, -1), (1.7, 1)])
    if DRUK[0] - 0.14 < t < GOD - 0.4:
        dp, stP = dz, 1
    elif t >= GOD - 0.4:
        oc = ord_xy(t)
        dp = tor(t, [(GOD - 0.4, dz), (GOD - 0.2, (hx + 94, 756)), (6.95, (hx + 94, 756)), (7.25, (hx + 226, 660)), (ORD - 0.35, (hx + 190, 508)), (ORD, (hx + 214, 510), wyh), (ORD + 0.6, (hx + 196, 512)), (ORD + 0.9, (hx + 94, 756)), (11.3, (hx + 94, 756))])
        stP = tor(t, [(GOD - 0.4, 1), (GOD - 0.2, -1), (6.9, -1), (7.2, 1), (ORD + 0.6, 1), (ORD + 0.8, -1)])
    mina = "radosc" if FLAG < t < 2.0 or GOD + 0.3 < t < 5.6 or ORD + 0.1 < t < PADA + 0.1 else "zdziwienie" if PADA + 0.3 < t < 10.1 else "neutral"
    wz = (-6, 3) if t < 2.2 else (6, 2) if t < 10.1 else (0.01, 0)
    if t < GOD + 6.6 + 1:
        RZ.stoi_b(can, t, v, kam, hx, 962, dict(s=S, dy=-8 * abs(math.sin(t * 9)) * idb - 14 * drga(t, FLAG, 1, 3, 5), sq=0.007 * math.sin(t * 2), lean=tor(t, [(0, -2), (FLAG - 0.24, 3), (FLAG, -7, wej), (1.6, 0), (PAN2 + 0.6, 0), (PAN2 + 0.9, 5), (GOD - 0.5, 5), (GOD, 3), (GOD + 0.4, 0), (ORD - 0.3, 0), (ORD, 6), (ORD + 0.8, 0)]) + 4 * ease(wcis),
                                                    grot=tor(t, [(0, -4), (FLAG, -7), (1.9, 3), (3.4, 4), (GOD + 0.3, -5), (6, 5), (ORD, 5), (PADA + 0.4, 9), (10.2, -2)]) + szum(t, 14, 1.2), mina=mina, wz=wz, mrug=mina == "neutral" and mrugniecie(t, 2.5, 6.3, 7.4, 10.5), P=(dp, stP), L=(dl, stL)), t * 9 if idb else None,
                    lambda c, i: klad(c, RZ.flaga(), *((dl[0] + 2, dl[1] + 46) if t < FLAG else (-108, 604)), kam, 1.01, drga(t, FLAG, 9, 4, 4) + 3 * math.sin(t * 2.6), 0.56, 0.56))
    if t > ORD - 0.4:  # order: niesiony, zawieszony, leży na szewcu
        x, y, kt, sk = ord_xy(t)
        klad(can, order_(), x, y, kam, 1.04, kt, 0.62, 0.62 * sk)
        if pada > 0:
            for z in (-1, 1):
                klad(can, podeszwa(), x + z * 52, 1000 + drga(t, PADA + 0.42, -20, 5, 6), kam, 1.05, z * 14, 0.72, 0.72 * max(0.05, wej(pada)))
    if t > PADA + 0.42:
        for j in range(5):
            u = clamp((t - PADA - 0.42) / 0.7)
            if u < 1:
                klad(can, RZ.mgla(j % 2), DX_ - 30 + (-220 + 110 * j) * (0.5 + 0.7 * u), 940 - 40 * u, kam, 1.05, 0, 0.16 + 0.16 * u, 0.2 + 0.2 * u, (1 - u) * 0.9)
    if t > ORD + 0.2:  # pantofelek upada obok
        u = t - ORD - 0.2
        klad(can, pantofelek(), DX_ + 90 + 70 * wyh(clamp(u / 0.4)), min(948, 590 + 1700 * u * u), kam, 1.05, -12 + 40 * min(u, 0.4), 0.62, 0.62)
    winieta(can, (40, 20, 10), 140)
    return koniec(can, kam)


def ord_xy(t):
    """Położenie orderu: (x, y góry wstęgi, obrót, spłaszczenie przy upadku)."""
    sx = DX_ - 30
    if t < ORD:
        u = ease(pr(t, ORD - 0.4, 0.4))
        return lerp(1130, sx, u), lerp(1060, 500, u), lerp(-30, 0, u), 1
    if t < PADA:
        return sx, 500 + drga(t, ORD, 16, 4, 6), drga(t, ORD, 7, 2.4, 3) + 1.2 * math.sin(t * 2), 1
    k = wej(pr(t, PADA, 0.42))
    return sx, lerp(500, 716, k) + drga(t, PADA + 0.42, -14, 5, 7), 0, lerp(1, 0.56, k)


@RY
def podeszwa():
    """Podeszwa buta szewca. Kotwica: środek dołu."""
    im = kawalek(110, 150, krzywa([(55, 8), (86, 22), (92, 60), (82, 100), (84, 128), (55, 142), (26, 128), (28, 100), (18, 60), (24, 22)], 6), (112, 74, 54), 211, "gladki", edge=5)
    im = klej(im, kawalek(110, 150, krzywa([(55, 98), (78, 104), (78, 128), (55, 136), (32, 128), (32, 104)], 5), (78, 50, 40), 212, "gladki", edge=2))
    return zrob(im, (55, 142), 1.0, kontur=2.6)[0]


def dz_szewc(S):
    from dzwieki import dzwon, papier, pisz, plusk, pop, skrzyp, stuk, swist
    for i, a in enumerate(DRUK):
        S.dodaj(skrzyp(150 + 8 * i, 0.12), a - 0.14, 0.12, PX_)
        S.dodaj(stuk(84, 0.24), a, 0.35 if a < PAN2 else 0.65, PX_)
        for j in range(3):
            S.dodaj(papier(0.1), a + 0.06 + 0.06 * j, 0.10 if a < PAN2 else 0.22, PX_ + 60 * j)
    S.dodaj(swist(0.24), FLAG - 0.24, 0.3, 0)
    S.dodaj(stuk(260, 0.12), FLAG, 0.5, 0)
    S.dodaj(dzwon(1318, 0.8, 5), FLAG + 0.1, 0.13, 0)
    S.dodaj(swist(0.7, 250, 1300), PAN2 - 0.1, 0.22)
    S.dodaj(swist(0.7, 250, 1300), GOD - 0.45, 0.25)
    S.dodaj(stuk(110, 0.24), GOD + 0.26, 0.7, 600)
    S.dodaj(dzwon(1046, 1.0, 4), GOD + 0.30, 0.13)
    S.dodaj(dzwon(1568, 1.0, 4), GOD + 0.42, 0.13)
    S.dodaj(skrzyp(260, 0.3), DRZ, 0.2, 700)
    for j in range(4):
        S.dodaj(stuk(280, 0.06), WYSZ + 0.1 + j * 0.24, 0.2, 640)
    S.dodaj(swist(0.4, 300, 1500), ORD - 0.4, 0.3)
    S.dodaj(stuk(90, 0.3), ORD, 0.6)
    for j, f in enumerate((1046, 1318, 1568, 2093)):
        S.dodaj(dzwon(f, 0.9, 4), ORD + 0.1 + j * 0.09, 0.13)
    S.dodaj(pop(300), ORD + 0.55, 0.16)
    S.dodaj(skrzyp(180, 0.35), PADA - 0.25, 0.2)
    S.dodaj(stuk(58, 0.42), PADA + 0.42, 0.95)
    for j in range(4):
        S.dodaj(dzwon(900 - 60 * j, 0.3, 12), PADA + 0.55 + j * 0.13, 0.12 - 0.02 * j)


UJECIA = {"przewodnik": (przewodnik, dz_przewodnik), "szewc": (szewc, dz_szewc)}
