"""Miejsce „pracownia”: drukarnia w sepii i czerwieni (przewodnik, szewc)."""
import math

import ludzie as LD
import ruch as M
import rysunki_kraj as D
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
    for j in (-2, -1, 0, 1):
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
# słowa lektora: guidebook 1,1 · three hundred and fifty-five pages 1,9–4,2 · opera house 5,0 · cathedral 6,1 · gold in the rivers 6,9–8,4
WALI, PCHA, LEZY, BIEG0, BIEG1, OPE, DACH, SKOK, KAT, NURK, RZE, ODJ, OBROT, CHWYT = 0.46, 1.36, 1.72, 1.98, 4.22, 4.86, 5.28, 5.74, 6.02, 6.70, 7.10, 8.42, 8.54, 9.12
GR, SB, OPX, KAX, RZX = 946, 0.52, 236, 640, 1070
STRONY = (1, 24, 48, 72, 96, 120, 144, 172, 201, 230, 260, 285, 310, 332, 355)


def kam_przewodnik(t):
    x, y, z = M.kam_tor(t, [(0, (110, 640, 1.26)), (WALI, (290, 636, 1.30)), (PCHA, (330, 640, 1.42)), (PCHA + 0.24, (380, 610, 1.06), wyh), (BIEG0, (396, 620, 1.12)), (BIEG0 + 0.2, (420, 650, 1.52), wyh), (BIEG1, (420, 640, 1.62)), (BIEG1 + 0.2, (400, 610, 1.24), wyh), (OPE, (390, 610, 1.24)), (OPE + 0.28, (260, 436, 1.14), wyh),
                      (SKOK, (268, 474, 1.24)), (SKOK + 0.12, (420, 440, 1.08), wyh), (KAT + 0.18, (630, 456, 1.10), wyh), (NURK, (640, 456, 1.14)), (NURK + 0.22, (850, 470, 1.02), wyh), (RZE + 0.10, (1030, 690, 1.40), wyh), (ODJ - 0.04, (1050, 684, 1.50)), (ODJ + 0.18, (560, 590, 1.0), wyh), (CHWYT, (600, 592, 1.03)), (CHWYT + 0.20, (980, 650, 1.62), wyh), (9.8, (990, 650, 1.72))])
    d = 13 * math.exp(-8 * (t - WALI)) * (t > WALI) + 12 * math.exp(-8 * (t - LEZY)) * (t > LEZY) + 7 * math.exp(-9 * (t - OPE)) * (t > OPE) + 7 * math.exp(-9 * (t - KAT)) * (t > KAT) + 6 * math.exp(-9 * (t - CHWYT)) * (t > CHWYT)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 72), M.SPOKOJ * d * math.cos(t * 59))


OP_K = lambda t: 34 * wej(pr(t, 8.80, 0.20)) + drga(t, 9.0, 3, 4, 5)  # opera pada w prawo, na katedrę
KA_K = lambda t: tor(t, [(8.98, 0), (CHWYT, 31, wej), (CHWYT + 0.16, 22, back), (9.8, 22)]) + drga(t, CHWYT + 0.1, 2, 4, 3)


def stopy_prz(t):
    """Gdzie stoi bohater: x i wysokość stóp."""
    if t < BIEG0:
        return tor(t, [(0, -250), (WALI - 0.02, 250, lambda u: u), (WALI + 0.18, 178, wyh), (1.12, 178), (PCHA - 0.02, 168, wej), (PCHA + 0.2, 214), (LEZY + 0.02, 214), (BIEG0, 400)]), 962 - (962 - GR) * ease(pr(t, LEZY + 0.02, 0.2)) - 130 * math.sin(math.pi * pr(t, LEZY + 0.02, BIEG0 - LEZY - 0.02)) - 70 * math.sin(math.pi * pr(t, WALI, 0.2))
    dach_o, dach_k = GR - 0.86 * 326, GR - 0.92 * 322
    if t < SKOK:
        u = pr(t, OPE, DACH - OPE)
        return lerp(400, OPX, u), lerp(GR, dach_o, u) - 170 * math.sin(math.pi * u) * (t > OPE)
    if t < NURK:
        u = pr(t, SKOK, KAT + 0.16 - SKOK)
        return lerp(OPX, KAX, u), lerp(dach_o, dach_k, u) - 80 * math.sin(math.pi * u)
    u = pr(t, NURK, RZE - NURK)
    return lerp(KAX, RZX, u), lerp(dach_k, 968, u) - 150 * math.sin(math.pi * u)


def przewodnik(t):
    """Bohater idzie z rękami w kieszeni kroku, przed nosem ląduje przewodnik większy od niego (prawdziwy tytuł) · pcha okładkę, książka pada i się otwiera · wbiega na kartki jak na bieżnię, licznik stron pędzi do 355 ·
    spod nóg wyskakuje opera i wystrzeliwuje go na dach, skacze na katedrę, z katedry salto do rzeki ze złotem · odjazd: opera obraca się tyłem, stoi na patyku, pada na katedrę, a on łapie ją jedną ręką i patrzy na nas."""
    kam = kam_przewodnik(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno(SEP, 51)
    pracownia(can, t, kam)
    w = 3.2 * math.exp(-3 * (t - WALI)) * (t > WALI) + 3 * math.exp(-3 * (t - LEZY)) * (t > LEZY)
    sznur(can, kam, (-420, 236), (1420, 246), 4, par=0.85)
    for j in range(13):
        klad(can, arkusz_sus(j % 2), -340 + 140 * j, 240, kam, 0.85, (2.2 + 4 * w) * math.sin(t * (1.5 + (6 if w > 0.1 else 0)) + j * 1.3) + (9 * math.sin(t * 9 + j) if BIEG0 < t < BIEG1 else 0), 0.9, 0.9)
    x, zie = stopy_prz(t)
    # książka
    if t < LEZY:
        y = tor(t, [(WALI - 0.22, -120), (WALI, GR + 10, wej), (9, GR + 10)])
        pad = wej(pr(t, PCHA, LEZY - PCHA))
        d = drga(t, WALI, 1, 5, 7)
        if t > WALI - 0.24:
            klad(can, okladka(), 520, y, kam, 1.0, drga(t, PCHA, 2, 5, 5), (1.04 + 0.5 * pad) * (1 + 0.07 * d), 1.04 * (1 - 0.86 * pad) * (1 - 0.10 * d))
    else:
        q = back(pr(t, LEZY, 0.2), 1.8)
        klad(can, KS.ksiega(), 400, GR - 26, kam, 1.0, 0, 0.72 * (0.45 + 0.55 * q), 0.40 * (1.5 - 0.5 * q))
    M.kurzy(can, t, WALI, 520, GR + 16, kam, 1.7, 6)
    M.kurzy(can, t, LEZY, 400, GR + 20, kam, 2.4, 8)
    if RZE + 0.26 < t < ODJ:  # blask złota
        q = back(pr(t, RZE + 0.26, 0.18), 1.6)
        klad(can, M.promienie((255, 228, 140)), RZX, 760, kam, 1, t * 22, 0.7 * q, 0.7 * q)
    if BIEG0 - 0.1 < t < BIEG1 + 0.1:  # kartki pod stopami jak bieżnia
        q = pr(t, BIEG0 - 0.1, 0.12) * (1 - pr(t, BIEG1, 0.1))
        for j in range(5):
            u = (t * (2.6 + 0.3 * (t - BIEG0)) + j / 5) % 1
            klad(can, KS.strona(), 400, GR - 2, kam, 1.0, 0, 0.72 * math.cos(math.pi * u) * q, 0.10 + 0.44 * math.sin(math.pi * u) * q)
        for j in range(9):  # wyrwane kartki lecą za nim
            u = (t * 1.7 + j / 9) % 1
            klad(can, arkusz_sus(1), 330 - 800 * u, GR - 40 - (120 + 60 * (j % 5)) * math.sin(math.pi * 0.62 * u) * 2.0, kam, (0.96, 1.04, 1.12)[j % 3], -420 * u + 50 * j, 0.55 * q, 0.55 * q)
    # opera
    if t > OPE:
        o = back(pr(t, OPE, 0.20), 2.4)
        obr = math.cos(math.pi * ease(pr(t, OBROT, 0.2)))
        a = OP_K(t)
        r = math.radians(a)
        ox, oy = OPX + 168 - 168 * math.cos(r), GR - 168 * math.sin(r)
        klad(can, opera(obr < 0), ox, oy, kam, 1.0, a + drga(t, OPE + 0.2, 3, 3, 4) + drga(t, DACH, 2, 4, 5), 0.86 * (abs(obr) if abs(obr) > 0.04 else 0.04), 0.86 * o * (1 - 0.05 * drga(t, DACH, 1, 4, 6)))
        if obr < 0:
            klad(can, patyk(230), ox + 66 * math.cos(r) + 200 * math.sin(r), oy + 66 * math.sin(r) - 200 * math.cos(r), kam, 1.01, a + 9, abs(obr), 0.94)
    if t > KAT:
        o = back(pr(t, KAT, 0.20), 2.4)
        a = KA_K(t)
        r = math.radians(a)
        kx, ky = KAX + 153 - 153 * math.cos(r), GR - 153 * math.sin(r)
        if t > ODJ:
            klad(can, patyk(230), kx - 90 * math.cos(r) + 190 * math.sin(r), ky - 90 * math.sin(r) - 190 * math.cos(r), kam, 0.99, a - 12, 0.9, 0.94)
        klad(can, katedra_p(), kx, ky, kam, 1.01, a + drga(t, KAT + 0.2, 3, 3, 4), 0.92, 0.92 * o)
    if t > RZE - 0.16:
        q = back(pr(t, RZE - 0.16, 0.2), 1.8)
        klad(can, rzeka(), RZX, GR - 34, kam, 1.0, 0, 1.14 * q, 0.62 * q)
    bohater_prz(can, t, v, kam, x, zie)
    if t < WALI:  # komar z poprzedniego ujęcia: siedzi na nosie, leci przodem i spada na niego przewodnik
        nx, ny = x + 2, zie - (M.BIODRO - 4 + 474) * SB
        a = WALI - 0.36
        q = ease(pr(t, a, 0.26))
        kx, ky = lerp(nx, 520, q), lerp(ny, 806, q) - 120 * math.sin(math.pi * q)
        klad(can, D.komar(int(t * 24) % 2 if t > a else 1), kx + 5 * math.sin(t * 31) * (t > a), ky + 5 * math.cos(t * 27) * (t > a), kam, 1.03, 0, 1.0, 1.0)
    if t > RZE:  # złota woda i samorodki
        u = (t - RZE) / 0.5
        klad(can, RZ.fala(1, (92, 172, 190)), RZX, 958 + 4 * math.sin(t * 3), kam, 1.03, 0, 0.27, 0.9)
        if u < 1:
            klad(can, RZ.odcien(RZ.chlap(int(u * 3) % 2), (1.16, 0.84, 0.36)), RZX, 975, kam, 1.03, 0, 1.0 + 0.8 * u, 1.7 * math.sin(math.pi * min(1, u * 0.9 + 0.12)), 1 - u ** 3)
        for j in range(24):  # fontanny: przy wpadnięciu i przy dwóch garściach
            a = RZE + 0.02 * (j % 8) + (0, 0.42, 0.84)[j // 8]
            u = t - a
            vx, vy = (-420 + 118 * (j % 8)) * (1 + 0.14 * (j // 8)), 920 + 90 * ((j * 5) % 4)
            if 0 < u:
                y0 = 880 if j < 8 else 720
                y = y0 - vy * u + 1150 * u * u
                pod = 962 + 9 * (j % 4)
                if y > pod:
                    if j % 8 in (0, 7):
                        continue
                    u = (vy + math.sqrt(vy * vy + 4600 * (pod - y0))) / 2300
                    y = pod
                klad(can, zloto(j % 2), RZX + (0 if j < 8 else 112 if vx > 0 else -112) + vx * u * 0.62, y, kam, 1.04, 300 * u + 50 * j, 0.62, 0.62)
    if BIEG0 - 0.1 < t < OPE + 0.3:  # licznik stron na sznurku
        i = min(len(STRONY) - 1, int(pr(t, BIEG0, BIEG1 - BIEG0 - 0.06) ** 0.9 * len(STRONY)))
        y = tor(t, [(BIEG0 - 0.1, 60), (BIEG0 + 0.12, 474, back), (OPE, 474), (OPE + 0.2, 60, wej)]) + drga(t, BIEG1 - 0.06, 14, 4, 5)
        d = drga(t, BIEG1 - 0.06, 0.25, 4, 5)
        for z in (-1, 1):
            sznur(can, kam, (716 + z * 90, -40), (716 + z * 90, y))
        klad(can, RZ.tabliczka(f"PAGE {STRONY[i]}", 60, KREM, CZERW if i == len(STRONY) - 1 else ATRAMENT), 716, y, kam, 1.03, 2.4 * math.sin(t * 38) * (i < len(STRONY) - 1) + drga(t, BIEG1, 5, 3, 4), 1 + d, 1 + d)
    winieta(can, (40, 20, 10), 140)
    im = koniec(can, kam)
    return M.smuga(im, kam_przewodnik(t - 1 / 24), kam) if t > 0.05 else im


def bohater_prz(can, t, v, kam, x, zie):
    if NURK + 0.06 < t < RZE - 0.02:  # salto
        u = pr(t, NURK + 0.06, RZE - NURK - 0.08)
        klad(can, M.poza_b("skok"), x, zie - (M.BIODRO + 146) * SB, kam, 1.02, 360 * u, SB, SB)
        return
    p = dict(s=SB, kier=1, sq=0.008 * math.sin(t * 3))
    pas = lambda: zie - (M.BIODRO - 4) * SB + p.get("kuc", 0)
    if t < WALI - 0.02:
        p.update(chod=t * 1.9, dlk=96, wys=48)
    elif t < WALI + 0.22:  # odskakuje
        p.update(stopy=((-20, 40), (90, 60)), wP=(214, -420), wL=(-214, -420), dP="otwarta", dL="otwarta", lean=-10, mina="zdziwienie", wz=(6, 0))
    elif t < PCHA + 0.24 and t > 1.12:  # pcha okładkę
        k = pr(t, 1.12, 0.16)
        u = pr(t, PCHA, 0.2)
        p.update(P=((lerp(x + 124 * SB, 298 + 50 * u, k), lerp(pas() + 20, pas() - 214 * SB, k)),), dP="otwarta", lean=lerp(0, 9, k) + 6 * u, stopy=((-70 * k, 0), (40, 0)), bok=True, wz=(6, -4))
    elif BIEG0 <= t < BIEG1:
        f = 2.4 * (t - BIEG0) + 0.22 * (t - BIEG0) ** 2
        p.update(chod=f, dlk=112, wys=86, lean=5 + 2 * (t - BIEG0), skok=16 * abs(math.sin(2 * math.pi * f)))
        p["mina"] = "zdziwienie" if t > 3.5 else "neutral"
        p["wz"] = (6, -4) if t < 2.7 else (0.01, 0) if t < 3.3 else (6, -5)
        p["mrug"] = t < 3.5 and mrugniecie(t, 2.66, 3.3)
    elif BIEG1 <= t < OPE:  # hamuje, sapie
        k = 1 - pr(t, BIEG1 + 0.14, 0.12)
        p.update(stopy=((-34 + 40 * k, 0), (34 + 60 * k, 0)), but=-14 * k, bok=k > 0, lean=-13 * k, sq=0.035 * math.sin(t * 19), kuc=16 * (1 - k), wz=(6, -5) if t < OPE - 0.28 else (0.01, 0), mrug=mrugniecie(t, OPE - 0.32), wP=(124, 20 if k > 0 else 6), wL=(-124, 6))
    elif OPE <= t < DACH or SKOK <= t < KAT + 0.16 or NURK <= t:  # lot
        a, b = (OPE, DACH) if t < DACH else (SKOK, KAT + 0.16) if t < KAT + 0.16 else (NURK, RZE)
        if t < RZE:
            m_ = math.sin(math.pi * pr(t, a, b - a))
            p.update(stopy=((-50 - 40 * m_, 100 * m_), (50 + 40 * m_, 70 * m_)), wP=(210, -470 + 40 * math.sin(t * 26)), wL=(-210, -470 - 40 * math.sin(t * 26)), dP="otwarta", dL="otwarta", mina="zdziwienie" if t < DACH else "radosc", wz=(0, -5), lean=8 * m_ * (-1 if t < DACH else 1))
        elif t < ODJ:  # rzuca złoto garściami
            u = ((t - RZE - 0.24) / 0.42) % 1 if RZE + 0.24 < t < RZE + 1.08 else 1
            k = pr(t, RZE + 0.02, 0.1)
            a, b = tor(u, [(0, (150, 24)), (0.35, (170, 10)), (0.6, (222, -440), wyh), (1, (214, -470))])
            p.update(kuc=tor(u, [(0, 40), (0.35, 52), (0.6, 0, back), (1, 0)]), wP=(a, b * k + 24 * (1 - k)), wL=(-a, b * k + 24 * (1 - k)), dP="otwarta", dL="otwarta", mina="radosc", grot=4 * math.sin(t * 14))
        else:  # łapie katedrę jedną ręką
            r = math.radians(KA_K(t))
            ch = (KAX + 153 + 300 * math.sin(r) - 0, GR - 300 * math.cos(r))
            k = pr(t, CHWYT - 0.14, 0.14)
            p.update(L=((lerp(x - 128 * SB, ch[0] + 4, k), lerp(pas() + 24, ch[1], k)),), dL="otwarta" if k > 0 else "piesc", lean=tor(t, [(CHWYT - 0.14, 0), (CHWYT, -7, wyh), (CHWYT + 0.2, -3)]), mina="zdziwienie" if 8.62 < t < CHWYT + 0.10 else "neutral", wz=(-6, 0) if t < CHWYT + 0.26 else (0.01, 0), mrug=mrugniecie(t, CHWYT + 0.24), grot=tor(t, [(CHWYT, -6), (CHWYT + 0.3, 0)]))
    else:  # stoi: ogląda okładkę, pozuje na dachu
        naz = DACH <= t < SKOK or KAT + 0.16 <= t < NURK
        a0 = DACH if t < SKOK else KAT + 0.16 if naz else WALI + 0.22
        p.update(wz=(0, 0) if naz else (6, -6) if t < 1.0 else (0.01, 0), mina="radosc" if naz else "neutral", sq=-0.10 * drga(t, a0, 1, 4, 6), kuc=tor(t, [(a0, 0), (a0 + 0.07, 34, wyh), (a0 + 0.24, 0, back), (9.8, 0)]))
        p["mrug"] = not naz and mrugniecie(t, 0.98)
        if naz:
            k = back(pr(t, a0 + 0.06, 0.14), 2)
            p.update(wP=(lerp(214, 226, k), lerp(-430, -430, k) - 20 * math.sin(t * 13)), dP="otwarta", wL=(-200, -40), dL="piesc")
    p.setdefault("wz", (6, 0))
    p["grot"] = p.get("grot", 0) + szum(t, 12, 1.2)
    M.cialo(can, t, v, kam, x, zie, p)
    M.kurzy(can, t, BIEG1 + 0.02, 460, GR + 6, kam, 0.6)


def dz_przewodnik(S):
    from dzwieki import dzwon, komar, moneta, papier, plusk, pop, skrzyp, stuk, swist
    for j in range(3):
        S.dodaj(stuk(230, 0.06), 0.1 + 0.13 * j, 0.2, -100 + 130 * j)
    S.dodaj(komar(WALI - 0.02), 0.0, 0.10, 300)
    S.dodaj(swist(0.22, 200, 1300), WALI - 0.22, 0.4, 520)
    S.dodaj(stuk(62, 0.4), WALI, 1.0, 520)
    S.dodaj(skrzyp(180, 0.3), PCHA - 0.1, 0.2, 400)
    S.dodaj(swist(0.3, 200, 900), PCHA + 0.06, 0.4, 480)
    S.dodaj(stuk(56, 0.44), LEZY, 1.0)
    S.dodaj(papier(0.3), LEZY + 0.02, 0.5)
    for j in range(24):
        a = BIEG0 + j * 0.094
        S.dodaj(papier(0.08), a, 0.26, 380)
        S.dodaj(stuk(240 + 40 * (j % 2), 0.05), a + 0.04, 0.24, 400)
        S.dodaj(stuk(900, 0.02), a, 0.09, 716)
    S.dodaj(dzwon(1568, 0.8, 6), BIEG1 - 0.06, 0.2, 716)
    S.dodaj(skrzyp(420, 0.14), BIEG1, 0.16, 460)
    for xx, t0, f in ((OPX, OPE, 260), (KAX, KAT, 320), (RZX, RZE - 0.16, 400)):
        S.dodaj(pop(f, 0.14), t0, 0.6, xx)
        S.dodaj(papier(0.16), t0 + 0.03, 0.4, xx)
    for a, b in ((OPE + 0.02, DACH), (SKOK, KAT + 0.16), (NURK, RZE)):
        S.dodaj(swist(b - a, 400, 2200), a, 0.3)
    S.dodaj(stuk(150, 0.12), DACH, 0.4, OPX)
    S.dodaj(stuk(150, 0.12), KAT + 0.16, 0.4, KAX)
    S.dodaj(plusk(0.7), RZE, 0.7, RZX)
    for j in range(18):
        S.dodaj(moneta(2300 + 170 * (j % 6)), RZE + 0.06 + 0.075 * j, 0.11, RZX - 200 + 60 * (j % 7))
    S.dodaj(swist(0.2), ODJ, 0.34, 500)
    S.dodaj(papier(0.16), OBROT, 0.4, OPX)
    S.dodaj(skrzyp(200, 0.3), 8.74, 0.24, OPX)
    S.dodaj(stuk(130, 0.18), 9.0, 0.6, 480)
    S.dodaj(stuk(170, 0.14), CHWYT, 0.6, 900)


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


# słowa lektora: country 1,9 · print the money 2,7–3,4 · embassy 4,6 · cobbler 6,1 · Edinburgh 6,9 · Official Shoemaker 7,3–8,0 · Princess 8,8
RZUT, STOI, FLAG, CHWYT_D = 0.66, 0.92, 1.86, 2.64
DRUK = [2.92, 3.20, 3.48, 3.76, 4.04]  # uderzenia prasy
GOD, HAMUJ, DRZ, WYSZ, EDYN, SIEGA, ORD, PADA = 4.28, 4.94, 5.52, 5.62, 6.84, 7.00, 7.60, 9.26
PX_, DX_, OX, SH = 560, 1330, -60, 0.62


def kam_szewc(t):
    x, y, z = M.kam_tor(t, [(0, (-330, 600, 1.06)), (STOI, (-190, 600, 1.12)), (1.44, (-170, 590, 1.12)), (FLAG - 0.2, (-150, 500, 1.08), wyh), (FLAG, (-110, 570, 1.28), wyh), (2.08, (-100, 590, 1.32)), (2.40, (400, 580, 1.08), wyh), (DRUK[0], (450, 580, 1.10)), (DRUK[-1], (480, 572, 1.20)), (4.12, (490, 572, 1.20)), (4.40, (1180, 566, 1.0), wyh), (DRZ, (1190, 576, 1.06)),
                      (DRZ + 0.24, (1240, 600, 1.34), wyh), (6.96, (1260, 600, 1.40)), (7.16, (1190, 566, 1.02), wyh), (ORD, (1190, 570, 1.03)), (7.98, (1240, 590, 1.24), wyh), (PADA - 0.3, (1236, 590, 1.28)), (PADA + 0.1, (1180, 590, 1.08), wyh), (9.98, (1160, 600, 1.12)), (10.16, (1172, 664, 1.28), wyh), (10.7, (1176, 668, 1.34))])
    d = 7 * math.exp(-9 * (t - STOI)) * (t > STOI) + 6 * math.exp(-9 * (t - FLAG)) * (t > FLAG) + 7 * sum(math.exp(-12 * (t - a)) * (t > a) for a in DRUK) + 11 * math.exp(-9 * (t - GOD - 0.24)) * (t > GOD + 0.24) + 7 * math.exp(-9 * (t - ORD)) * (t > ORD) + 14 * math.exp(-8 * (t - PADA - 0.36)) * (t > PADA + 0.36)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 72) * 0.7, M.SPOKOJ * d * math.cos(t * 60))


wcisk = lambda t: max((1 - abs(t - a) / 0.13 if abs(t - a) < 0.13 else 0) for a in DRUK)


def galka(t):
    """Czerwona gałka dźwigni: w górze, przy uderzeniu w dole."""
    w = ease(wcisk(t))
    kd = 200 - 46 * w
    return PX_ + 4 + 203 * math.cos(math.radians(kd)), 414 + 40 * w + 203 * math.sin(math.radians(kd)), kd


def szewc(t):
    """Bohater wnosi operę nad głową, ciska ją na podłogę, skacze i wbija w dach flagę POYAIS · biegnie, łapie dźwignię prasy i ujeżdża ją, banknoty tryskają fontanną ·
    kamera wyprzedza go do drzwi, spada godło EMBASSY OF POYAIS, on hamuje pod nim · drzwi się otwierają, wychodzi dumny szewc z niedokończonym pantofelkiem ·
    bohater schyla się i wyciąga spod rampy order większy od szewca, zawiesza mu go · szewc promienieje, chwieje się i siada pod ciężarem, dalej uśmiechnięty, macha nogami · bohater patrzy na nas.
    Bez liny i bez niczego przy szyi z góry: prawdziwy szewc odebrał sobie życie (księga świata, D4)."""
    kam = kam_szewc(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno(SEP, 51)
    pracownia(can, t, kam)
    pranie(can, t, kam, -900, 820, 12)
    klad(can, drzwi_p("rama"), DX_, 900, kam, 1, 0, 0.86, 0.80)
    o = 1 - 0.86 * back(pr(t, DRZ, 0.2), 1.6)
    # opera: niesiona, w locie, stoi z flagą
    hx, hs = szewc_hx(t)
    pasb = 962 - (M.BIODRO - 4) * SH
    if t < RZUT:
        ox, oy, ok = hx, pasb - 478 * SH + 5 * math.sin(t * 24), 3 * math.sin(t * 12)
    else:
        u = pr(t, RZUT, STOI - RZUT)
        ox, oy, ok = lerp(-330, OX, u), lerp(pasb - 478 * SH, 950, u) - 70 * math.sin(math.pi * u), 14 * math.sin(math.pi * u)
    d = drga(t, STOI, 1, 4, 6)
    klad(can, opera(False), ox, oy, kam, 1.0, ok + drga(t, FLAG, 5, 4, 5), 0.86 * (1 + 0.08 * d), 0.86 * (1 - 0.12 * d))
    M.kurzy(can, t, STOI, OX, 960, kam, 1.4, 6)
    # prasa z dźwignią
    w = ease(wcisk(t))
    klad(can, prasa("plyta"), PX_, 272 + 104 * w, kam, 1, 0, 0.90, 0.90)
    klad(can, prasa("rama"), PX_, 952, kam, 1, 1.1 * w * math.sin(t * 50), 0.92 * (1 + 0.02 * w), 0.92 * (1 - 0.02 * w))
    gx, gy, kd = galka(t)
    if t > ORD + 0.10 and t < PADA:
        q = back(pr(t, ORD + 0.10, 0.18), 1.6)
        klad(can, M.promienie((255, 232, 160)), DX_ - 30, 640, kam, 1, t * 20, 0.8 * q, 0.8 * q)

    def banknoty(par):  # fontanna: co uderzenie dziewięć, opadają i zostają na podłodze
        for i, a in enumerate(DRUK):
            for j in range(9):
                if (j % 3 == 0) != (par > 1.05):
                    continue
                u = t - a - 0.012 * j
                if u < 0:
                    continue
                vx, vy = -640 + 190 * ((j * 4 + i * 2) % 9), 1250 + 110 * ((j * 5 + i) % 5)
                pod = 906 + 17 * ((i * 3 + j) % 5)
                y = 742 - vy * u + 1050 * u * u
                kl = (vy + math.sqrt(vy * vy + 4200 * (pod - 742))) / 2100
                lezy = u >= kl
                u2 = min(u, kl)
                klad(can, banknot(), PX_ + 40 + vx * u2 + 20 * math.sin(u2 * 8 + j), pod if lezy else y, kam, par, 330 * u2 * (1 if j % 2 else -1) + 40 * j if not lezy else 14 * ((i + j) % 5) - 28, 0.62, 0.62 * (0.6 if lezy else 0.35 + 0.65 * abs(math.cos(u * 7 + j))))
    if t > DRUK[0]:
        banknoty(1.0)
    klad(can, prasa("dzwignia"), PX_ + 4, 414 + 40 * w, kam, 1.0, kd, 0.72, 0.9)
    # warsztat szewca na prawo od drzwi
    klad(can, blat(), 1800, 836, kam, 1.0, 0, 0.42, 1)
    klad(can, RZ.tabliczka("COBBLER", 46), 1652, 440, kam, 1.0, -2 + drga(t, GOD + 0.24, 4, 3, 3))
    if t > EDYN:
        klad(can, RZ.tabliczka("EDINBURGH", 34), 1652, tor(t, [(EDYN, 450), (EDYN + 0.14, 530, wej), (EDYN + 0.3, 522, back)]), kam, 0.999, drga(t, EDYN + 0.14, 7, 2.6, 3))
    for j, m in enumerate(((1, 1, 1), (0.5, 0.8, 1.3), (0.7, 1.4, 0.8))):
        klad(can, RZ.odcien(pantofelek(), m), 1640 + 150 * j, 812 - 26 * abs(drga(t, GOD + 0.24, 1, 3, 5)), kam, 1.0, 0, 0.84, 0.84)
    if t > GOD:
        y = tor(t, [(GOD, -240), (GOD + 0.24, 190, wej), (GOD + 0.46, 176, back)]) + drga(t, GOD + 0.24, 10, 3, 5)
        for z in (-1, 1):
            sznur(can, kam, (DX_ + z * 150, -60), (DX_ + z * 150, y + 70))
        klad(can, godlo(), DX_, y - 14, kam, 1.01, 1.0 * math.sin(t * 1.7) + drga(t, GOD + 0.24, 7, 2.2, 3), 0.72, 0.72)
    pada = pr(t, PADA, 0.36)
    if t > DRZ + 0.06:
        szewc_gra(can, t, v, kam, pada, o)
    if t <= WYSZ + 0.08 or pada > 0:
        klad(can, drzwi_p("skrzydlo"), DX_ + 143, 897, kam, 1.01, 0, -0.84 * o, 0.79)
    M.kurzy(can, t, GOD + 0.24, DX_, 380, kam, 1.2, 6)
    bohater_sz(can, t, v, kam, hx, hs, (gx, gy))
    if t > DRUK[0]:
        banknoty(1.10)
    if t > SIEGA + 0.12:  # order w dłoni bohatera, potem na szewcu
        x, y, kt, sk = ord_xy(t)
        klad(can, order_(), x, y, kam, 1.04, kt, 0.62, 0.62 * sk)
        if pada > 0:
            for z in (-1, 1):
                klad(can, podeszwa(), x + z * 52, 1000 + drga(t, PADA + 0.36, -20, 5, 6), kam, 1.05, z * 14 + 9 * math.sin(t * 13 + z), 0.72, 0.72 * max(0.05, wej(pada)))
    M.kurzy(can, t, PADA + 0.36, DX_ - 30, 984, kam, 2.3, 8)
    if t > ORD + 0.2:  # pantofelek upada obok
        u = t - ORD - 0.2
        klad(can, pantofelek(), DX_ + 90 + 100 * wyh(clamp(u / 0.4)), min(948, 590 + 1700 * u * u), kam, 1.05, -12 + 40 * min(u, 0.4), 0.62, 0.62)
    winieta(can, (40, 20, 10), 140)
    im = koniec(can, kam)
    return M.smuga(im, kam_szewc(t - 1 / 24), kam) if t > 0.05 else im


def szewc_hx(t):
    """x bohatera i wysokość stóp nad ziemią."""
    x = tor(t, [(0, -640), (RZUT - 0.04, -340, lambda u: u), (1.42, -340), (FLAG, -218, lambda u: u), (2.04, -196), (2.10, -196), (2.44, 150, lambda u: u), (CHWYT_D, galka(2.7)[0] - 196 * SH, lambda u: u), (DRUK[-1] + 0.1, galka(2.7)[0] - 196 * SH), (HAMUJ, 1000, lambda u: u), (HAMUJ + 0.12, 1012, wyh), (11, 1012)])
    s = 0
    if 1.42 < t < 2.04:
        s = 150 * math.sin(math.pi * pr(t, 1.42, 0.62))
    if 2.44 < t < CHWYT_D:
        s = lerp(0, 962 - (galka(2.7)[1] + 470 * SH + (M.BIODRO - 4) * SH), wyh(pr(t, 2.44, CHWYT_D - 2.44)))
    if CHWYT_D <= t < DRUK[-1] + 0.02:
        s = 962 - (galka(t)[1] + 470 * SH + (M.BIODRO - 4) * SH)
    if DRUK[-1] + 0.02 <= t < DRUK[-1] + 0.1:
        s = 0
    return x, s


def szewc_gra(can, t, v, kam, pada, o):
    SX = tor(t, [(WYSZ, DX_), (WYSZ + 0.5, DX_ - 30), (11.3, DX_ - 30)])
    s = tor(t, [(WYSZ, 0.55), (WYSZ + 0.5, 0.62)])
    zie = tor(t, [(WYSZ, 896), (WYSZ + 0.5, 950)])
    if pada > 0:  # leży na plecach pod orderem: zza orderu wystaje głowa, przed nim podeszwy
        klad(can, LD.glowa("szewc", "zdziwienie" if t < 9.86 else "radosc", False), SX, lerp(640, 728, wej(pada)) + drga(t, PADA + 0.36, -12, 5, 7), kam, 1.02, 0, 0.62, 0.62)
        return
    idz, ordr = WYSZ < t < WYSZ + 0.5, t > ORD
    chw = ordr * pr(t, 8.74, 0.3) * math.sin((t - 8.74) * 13) * 11  # chwieje się pod ciężarem
    pas = zie - (M.BIODRO - 4) * s
    u, w = tor(t, [(WYSZ, (128, 20)), (WYSZ + 0.24, (286, -150)), (WYSZ + 0.46, (206, -420), back), (9, (206, -420))])
    if 8.4 < t:
        u, w = 236, -330 + 90 * math.sin(t * 15)
    p = dict(s=s, chod=t * 2.0 if idz else None, dlk=60, wys=40, kier=-1, mina="neutral" if t < 6.5 else "zdziwienie" if t > 8.74 else "radosc", wz=-1 if t < 7.2 or t > 9.1 else 0, sq=-0.12 * drga(t, ORD, 1, 4, 6) + 0.01 * math.sin(t * 4), kuc=tor(t, [(ORD, 0), (ORD + 0.07, 60, wyh), (ORD + 0.3, 18, back), (11, 18)]),
             grot=tor(t, [(6, 0), (6.4, 5), (7.0, -4), (ORD, 2), (ORD + 0.2, -6), (PADA, -8)]) + 0.5 * chw, lean=drga(t, ORD, 9, 3, 4) + chw, wP=(u, w + 8 * math.sin(t * 9)), wL=(-128, 24) if t < 8.74 else (-236, -330 - 90 * math.sin(t * 15)), dP="piesc" if t < ORD + 0.2 else "otwarta", dL="piesc" if t < 8.74 else "otwarta")
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 6.2)
    if chw:
        p["stopy"] = ((-30 - 26 * (chw > 5), 40 * (chw > 5)), (30 + 26 * (chw < -5), 40 * (chw < -5)))
    if t > WYSZ + 0.08:
        klad(can, drzwi_p("skrzydlo"), DX_ + 143, 897, kam, 1.01, 0, -0.84 * o, 0.79)

    def but(c, info):
        if t < ORD + 0.2:
            d = info["rece"]["P"]["dlon"]
            klad(c, pantofelek(), d[0] + 24, d[1] - 36, kam, 1.02, -8 + 6 * math.sin(t * 9), 0.62, 0.62)
    M.cala(can, t, v, kam, "szewc", SX, zie, p, but)


def bohater_sz(can, t, v, kam, x, sk, g):
    p = dict(s=SH, kier=1, skok=sk, sq=0.008 * math.sin(t * 3))
    zie = 962
    pas = zie - (M.BIODRO - 4) * SH
    flaga_ = False
    if t < STOI + 0.1:  # niesie i ciska
        idz = t < RZUT - 0.04
        k = pr(t, RZUT - 0.04, 0.1)
        p.update(chod=t * 1.9 if idz else None, dlk=92, wys=48, wP=(lerp(196, 262, k), lerp(-468, -300, k)), wL=(lerp(-196, -262, k), lerp(-468, -300, k)), dP="otwarta", dL="otwarta", lean=-4 if idz else 10 * k, wz=(6, -3), mina="zdziwienie" if idz else "neutral")
    elif t < 2.06:  # skok z flagą
        k = pr(t, 1.10, 0.2)
        a, b = tor(t, [(1.0, (128, 24)), (1.10, (250, -100)), (1.30, (206, -440), wyh), (FLAG - 0.16, (196, -500)), (FLAG, (262, -210), wej), (2.06, (230, -200))])
        m_ = math.sin(math.pi * pr(t, 1.42, 0.62))
        p.update(wP=(a, b), wL=(-206, -300 - 130 * m_) if t > 1.42 else None, dL="otwarta" if m_ > 0 else "piesc", stopy=((-40 - 70 * m_, 70 * m_), (40 + 50 * m_, 50 * m_)), kuc=tor(t, [(1.24, 0), (1.40, 44), (1.46, 0), (2.02, 0), (2.06, 10)]), mina="radosc" if t > 1.42 else "neutral", wz=(6, 0) if t < 1.06 or t > 1.24 else (0.01, 0), mrug=mrugniecie(t, 1.04), lean=tor(t, [(1.42, 0), (FLAG - 0.16, -9), (FLAG, 13, wej), (2.06, 5)]))
        flaga_ = 1.12 < t < FLAG
    elif t < CHWYT_D:
        k = pr(t, 2.44, 0.16)
        p.update(chod=None if t > 2.44 else (t - 2.06) * 3.0, dlk=108, wys=76, lean=9 - 14 * k, mina="neutral", wz=(6, -3))
        if t > 2.44:
            p.update(P=((lerp(x + 124 * SH, g[0], k), lerp(pas - sk, g[1], k)),), stopy=((-80, 60), (90, 40)), wL=(-206, -440))
    elif t < DRUK[-1] + 0.04:  # ujeżdża dźwignię
        w = wcisk(t)
        p.update(P=(g,), dP="piesc", wL=(-206, -440 - 60 * math.sin(t * 22.4)), dL="otwarta", stopy=((-90 + 30 * w, 90 * (1 - w)), (70 + 10 * w, 50 * (1 - w))), lean=8 - 14 * w, mina="radosc", grot=-6 + 12 * w, wz=(6, -3))
        if sk < 0:
            p["kuc"], p["skok"] = -sk, 0
            p["stopy"] = ((-50, 0), (60, 0))
    elif t < HAMUJ + 0.24:
        ham = t > HAMUJ - 0.06
        k = 1 - pr(t, HAMUJ + 0.1, 0.12)
        p.update(chod=None if ham else t * 3.1, dlk=112, wys=78, lean=-14 * k if ham else 11, wz=(6, -5))
        if ham:
            p.update(stopy=((-34 + 40 * k, 0), (34 + 64 * k, 0)), but=-14 * k, bok=True)
    else:
        mina = "radosc" if ORD + 0.05 < t < PADA - 0.4 else "zdziwienie" if PADA - 0.3 < t < 9.98 else "neutral"
        wz = (6, -7) if t < 5.44 else (6, 0) if t < SIEGA else (4, 7) if t < 7.36 else (6, -3) if t < ORD else (6, 0) if t < 10.12 else (0.01, 0)
        p.update(mina=mina, wz=wz, mrug=mina == "neutral" and mrugniecie(t, 5.42, 6.96, 10.10), grot=tor(t, [(5.4, 0), (5.7, 5), (SIEGA, 5), (7.14, 9), (7.40, -7, wyh), (ORD, 6), (ORD + 0.2, 5), (PADA, 4), (PADA + 0.4, 10, wyh), (10.1, 0)]))
        # schyla się po order, zarzuca go szewcowi, potem kłania się i odskakuje przed upadkiem
        if SIEGA < t < 8.02:
            hp = tor(t, [(SIEGA, (x + 128 * SH, pas + 24)), (SIEGA + 0.14, ORD_T[0][1]), (ORD - 0.30, ORD_T[0][1]), (ORD - 0.14, ORD_T[2][1], wyh), (ORD, (1254, 520), wej), (7.76, (1250, 514)), (8.02, (x + 128 * SH, pas + 24))])
            p["P"], p["dP"] = (hp,), "piesc" if t < ORD else "otwarta"
        p["kuc"] = tor(t, [(SIEGA, 0), (SIEGA + 0.14, 96, wyh), (ORD - 0.30, 100), (ORD - 0.14, 0, back), (8.30, 0), (8.46, 26, wyh), (8.66, 26), (8.80, 0), (11, 0)])
        p["lean"] = tor(t, [(SIEGA, 0), (SIEGA + 0.14, 10, wyh), (ORD - 0.30, 12), (ORD - 0.14, -8, wyh), (ORD, 12, wej), (7.80, 6), (8.02, 0), (8.30, 0), (8.46, 15, wyh), (8.66, 15), (8.80, 0), (PADA + 0.3, 0), (PADA + 0.40, -11, wyh), (9.9, -2), (11, 0)])
        if 8.26 < t < 8.9:
            c, d = tor(t, [(8.26, (128, 24)), (8.46, (264, -190), wyh), (8.66, (264, -190)), (8.9, (128, 24))])
            p["wP"], p["dP"] = (c, d), "otwarta"
        p["skok"] = 46 * math.sin(math.pi * pr(t, PADA + 0.36, 0.2))
    p["grot"] = p.get("grot", 0) + szum(t, 14, 1.2)

    def fl(c, info):
        if flaga_:
            d = info["rece"]["P"]["dlon"]
            klad(c, RZ.flaga(), d[0] + 2, d[1] + 46, kam, 1.01, 8 * math.sin(t * 9), 0.56, 0.56)
    if t >= FLAG:
        klad(can, RZ.flaga(), OX - 4, 706, kam, 1.0, drga(t, FLAG, 12, 4, 4) + 3 * math.sin(t * 5), 0.56, 0.56)
    M.cialo(can, t, v, kam, x, zie, p, fl)
    M.kurzy(can, t, 2.03, -196, 966, kam, 0.7)
    M.kurzy(can, t, HAMUJ, 1040, 966, kam, 0.8)


ORD_T = [(7.14, (1112, 872)), (7.30, (1112, 872)), (7.46, (1166, 420), wyh), (7.60, (1300, 534), wej)]


def ord_xy(t):
    """Położenie orderu: (x, y góry wstęgi, obrót, spłaszczenie przy upadku). Najpierw w dłoni bohatera, spod rampy."""
    sx = DX_ - 30
    if t < ORD:
        return *tor(t, ORD_T), tor(t, [(7.30, 0), (7.46, 26, wyh), (ORD, -12, wej)]), 1
    if t < PADA:
        ch = pr(t, 8.74, 0.3) * math.sin((t - 8.74) * 13) * 11
        return sx + 1.6 * ch, 534 + drga(t, ORD, 26, 4, 5), drga(t, ORD, -9, 2.4, 3) + 1.2 * math.sin(t * 2) + ch, 1
    k = wej(pr(t, PADA, 0.36))
    return sx, lerp(534, 716, k) + drga(t, PADA + 0.36, -16, 5, 7), 0, lerp(1, 0.56, k)


@RY
def podeszwa():
    """Podeszwa buta szewca. Kotwica: środek dołu."""
    im = kawalek(110, 150, krzywa([(55, 8), (86, 22), (92, 60), (82, 100), (84, 128), (55, 142), (26, 128), (28, 100), (18, 60), (24, 22)], 6), (112, 74, 54), 211, "gladki", edge=5)
    im = klej(im, kawalek(110, 150, krzywa([(55, 98), (78, 104), (78, 128), (55, 136), (32, 128), (32, 104)], 5), (78, 50, 40), 212, "gladki", edge=2))
    return zrob(im, (55, 142), 1.0, kontur=2.6)[0]


def dz_szewc(S):
    from dzwieki import dzwon, papier, pop, skrzyp, stuk, swist
    for j in range(4):
        S.dodaj(stuk(200, 0.07), 0.08 + 0.15 * j, 0.26, -560 + 70 * j)
    S.dodaj(swist(0.24, 200, 1000), RZUT, 0.34, -200)
    S.dodaj(stuk(74, 0.34), STOI, 0.9, OX)
    S.dodaj(swist(0.4, 400, 2200), 1.42, 0.34, -200)
    S.dodaj(stuk(240, 0.14), FLAG, 0.7, OX)
    S.dodaj(dzwon(1318, 0.8, 5), FLAG + 0.06, 0.15, OX)
    for j in range(4):
        S.dodaj(stuk(230 + 30 * (j % 2), 0.05), 2.12 + 0.09 * j, 0.22, -100 + 90 * j)
    S.dodaj(swist(0.3, 300, 2000), 2.12, 0.3, 300)
    for i, a in enumerate(DRUK):
        S.dodaj(skrzyp(170 + 14 * i, 0.12), a - 0.14, 0.16, PX_)
        S.dodaj(stuk(80, 0.26), a, 0.75, PX_)
        S.dodaj(pop(300 + 50 * i), a + 0.02, 0.24, PX_)
        for j in range(4):
            S.dodaj(papier(0.1), a + 0.04 + 0.05 * j, 0.22, PX_ - 200 + 130 * j)
    S.dodaj(swist(0.3, 250, 2000), 4.12, 0.4, 900)
    for j in range(8):
        S.dodaj(stuk(240 + 30 * (j % 2), 0.05), 4.2 + 0.09 * j, 0.2, 400 + 80 * j)
    S.dodaj(stuk(86, 0.3), GOD + 0.24, 0.95, DX_)
    S.dodaj(dzwon(1046, 1.0, 4), GOD + 0.28, 0.14, DX_)
    S.dodaj(dzwon(1568, 1.0, 4), GOD + 0.38, 0.14, DX_)
    S.dodaj(skrzyp(420, 0.14), HAMUJ, 0.18, 1000)
    S.dodaj(skrzyp(260, 0.2), DRZ, 0.24, DX_)
    S.dodaj(stuk(190, 0.1), DRZ + 0.18, 0.3, DX_)
    for j in range(3):
        S.dodaj(stuk(280, 0.06), WYSZ + 0.1 + j * 0.16, 0.24, DX_)
    S.dodaj(pop(620), WYSZ + 0.46, 0.2, DX_)
    S.dodaj(stuk(340, 0.08), EDYN + 0.14, 0.3, 1652)
    S.dodaj(skrzyp(240, 0.14), SIEGA + 0.02, 0.2, 1080)
    S.dodaj(swist(0.3, 200, 1500), ORD - 0.30, 0.5, 1150)
    S.dodaj(stuk(84, 0.32), ORD, 0.8, DX_)
    for j, f in enumerate((1046, 1318, 1568, 2093)):
        S.dodaj(dzwon(f, 0.9, 4), ORD + 0.1 + j * 0.08, 0.14, DX_)
    S.dodaj(pop(300), ORD + 0.62, 0.16, DX_)
    for j in range(3):
        S.dodaj(skrzyp(190 + 20 * (j % 2), 0.16), 8.76 + 0.2 * j, 0.18, DX_)
    S.dodaj(swist(0.3, 200, 900), PADA, 0.3, DX_)
    S.dodaj(stuk(54, 0.46), PADA + 0.36, 1.0, DX_)
    for j in range(4):
        S.dodaj(dzwon(900 - 60 * j, 0.3, 12), PADA + 0.5 + j * 0.11, 0.13 - 0.02 * j, DX_)


UJECIA = {"przewodnik": (przewodnik, dz_przewodnik), "szewc": (szewc, dz_szewc)}
