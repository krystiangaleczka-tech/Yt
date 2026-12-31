"""Miejsce „mapa_ameryki”: wielka ścienna mapa Ameryki (pytanie; później polowa i flota)."""
import math

import rysunki_kraj as D
import rzeczy as RZ
from rysunki_kraj import ATRAMENT, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import (OH, OW, Image, ImageDraw, Kamera, arkusz, back, bohater, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, Q, sh, szum, tor, wej, winieta, wyh, zrob)

RY = arkusz()
GEO = lambda lon, lat: (16 + (lon + 108) * 9.4, 22 + (58 - lat) * 9.4)
AM = [(-112, 62), (-95, 62), (-94, 58), (-88, 56), (-82, 55), (-80, 51), (-78, 55), (-78, 62), (-65, 60), (-60, 55), (-56, 52), (-60, 50), (-65, 49), (-60, 46), (-66, 44), (-70, 43), (-70, 41), (-74, 40), (-76, 36), (-81, 31), (-80, 26), (-81, 25), (-83, 29), (-89, 30),
      (-95, 29), (-97, 26), (-97, 21), (-94, 18), (-91, 19), (-87, 21), (-88, 16), (-84, 15.5), (-83, 11), (-80, 9), (-77, 8.5), (-75, 11), (-72, 12), (-68, 11), (-62, 10.5), (-57, 6), (-51, 4), (-50, 0), (-44, -2), (-38, -4), (-35, -7), (-38, -13), (-40, -25),
      (-70, -25), (-76, -14), (-81, -6), (-80, 0), (-78, 4), (-78, 8), (-82, 8), (-86, 11), (-92, 14.5), (-97, 16), (-105, 20), (-112, 28)]
WYSPY = [[(-5, 50), (1, 51), (1, 53), (-2, 55.5), (-3, 58.5), (-6, 58), (-5, 55), (-3, 54), (-5, 52)], [(-10, 52), (-6, 52), (-6, 55), (-8, 55), (-10, 54)], [(-9, 37), (-9, 43), (-2, 43.5), (-1, 46), (-5, 48.5), (2, 51), (14, 54), (14, 36), (0, 37), (-6, 36)],
         [(-17, 15), (-17, 21), (-10, 30), (-6, 35), (14, 37), (14, 5), (-8, 4), (-13, 8)], [(-85, 22), (-80, 23), (-75, 20), (-78, 20)], [(-74, 19), (-69, 19.5), (-69, 18), (-74, 18)], [(-52, 60), (-44, 60), (-40, 64), (-56, 64)]]
POY, LON = GEO(-84.5, 14.6), GEO(-1, 51)
MX, MY, MS = 130, 176, 0.90  # lewy górny róg mapy na ścianie i skala
na = lambda p: (MX + p[0] * MS, MY + p[1] * MS)
PX, PY = na(POY)
DZ = [(x * 1.5, y * 1.45) for x, y in ((-84, 6), (-58, -40), (-30, -34), (-6, -66), (18, -42), (58, -56), (72, -14), (94, 12), (66, 30), (74, 56), (28, 46), (2, 66), (-26, 44), (-60, 58), (-56, 26))]


@RY
def mapa_am(dziura):
    """Mapa Atlantyku i Ameryk na listwach. Kotwica: lewy górny róg."""
    w, h = 1160, 830
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (246, 234, 204), 11, edge=5)
    im = klej(im, kawalek(w, h, pr_(22, 26, w - 22, h - 26), (150, 196, 208), 12, "gladki", edge=2))
    kr = [(GEO(a, 57.5), GEO(a, -25)) for a in range(-100, 13, 20)] + [(GEO(-107, b), GEO(12, b)) for b in range(-20, 58, 15)]
    RZ.kr(im, kr, (84, 142, 160), 0.5, 2)
    ram = lambda q: [(min(w - 23, max(23, x)), min(h - 27, max(27, y))) for x, y in (GEO(*p) for p in q)]
    for i, q in enumerate([AM] + WYSPY):
        im = klej(im, kawalek(w, h, ram(q), ((236, 214, 160), (222, 178, 122))[i in (1, 2)], 13 + i, edge=3))
    for a, b in ((-100, 45), (-90, 40), (-104, 40), (-62, -8), (-55, -14), (-68, -4), (-100, 52), (5, 22), (0, 14)):
        x, y = GEO(a, b)
        im = klej(im, kawalek(w, h, [(x - 20, y + 16), (x, y - 16), (x + 20, y + 16)], (204, 170, 112), int(x) + 40, "gladki", edge=2), 0.2)
        hat(im, x + 2, y - 8, 4, 2, 6, 7, 7, (120, 84, 50), 0.6, 1.6)
    for a, b in ((-40, 38), (-52, 27), (-25, 20), (-30, 48), (-14, 0), (-24, 6), (-58, 36)):
        x, y = GEO(a, b)
        RZ.kr(im, [((x, y), (x + 9, y - 6)), ((x + 9, y - 6), (x + 18, y)), ((x + 18, y), (x + 27, y - 6))], (56, 112, 134), 0.8, 2.4)
    x, y = GEO(-46, 48)
    napis(im, "ATLANTIC", x + 60, y + 120, 44, (56, 104, 126))
    x, y = LON
    ImageDraw.Draw(im).ellipse([px(x - 7), px(y - 7), px(x + 7), px(y + 7)], fill=(178, 44, 40, 255), outline=ATRAMENT + (255,), width=px(2))
    napis(im, "LONDON", x - 60, y + 54, 27, ATRAMENT)
    x, y = GEO(-22, -12)  # róża wiatrów
    for j in range(8):
        a, r_ = math.pi / 4 * j, 46 if j % 2 == 0 else 28
        im = klej(im, kawalek(w, h, [(x + r_ * math.cos(a), y + r_ * math.sin(a)), (x + 10 * math.cos(a + 0.5), y + 10 * math.sin(a + 0.5)), (x, y), (x + 10 * math.cos(a - 0.5), y + 10 * math.sin(a - 0.5))], ((178, 60, 50), (240, 226, 190))[j % 2], 60 + j, "gladki", edge=1), 0.2)
    for y in (0, h - 26):
        im = klej(im, kawalek(w, h, pr_(0, y, w, y + 26), (150, 100, 62), 70 + y, edge=3))
    if dziura:
        D.wytnij(im, [(POY[0] + a, POY[1] + b) for a, b in DZ])
    return zrob(im, (0, 0), 1.0, kontur=3.0)[0]


@RY
def strzep(v):
    """Odgięty strzęp papieru przy brzegu dziury. Kotwica: nasada."""
    im = kawalek(90, 70, ([(10, 66), (30, 34), (62, 6), (66, 40), (78, 66)], [(14, 66), (22, 30), (20, 4), (58, 38), (74, 66)])[v], (250, 242, 220), 81 + v, "gladki", edge=3)
    hat(im, 26, 44, 6, 8, 0, 4, 14, (150, 128, 92), 0.6, 1.6)
    return zrob(im, (44, 64), 1.0, kontur=2.2)[0]


@RY
def sciana():
    """Tapeta gabinetu w pasy i boazeria. Kotwica: środek dołu."""
    w, h = 2000, 1080
    im = kawalek(w, h, pr_(-6, -6, w + 6, h + 6), (92, 130, 150), 91, edge=0)
    d = ImageDraw.Draw(im)
    for x in range(20, w, 96):
        d.rectangle([px(x), 0, px(x + 42), px(h)], fill=(108, 148, 168, 170))
        for y in range(40, h, 110):
            d.ellipse([px(x + 64), px(y), px(x + 74), px(y + 14)], fill=(196, 214, 212, 200))
    return zrob(im, (w / 2, h), 1.0, kontur=0)[0]


@RY
def biurko():
    """Blat biurka z przodu kadru. Kotwica: środek tylnej krawędzi."""
    w, h = 1900, 240
    im = kawalek(w, h, pr_(-6, 4, w + 6, h + 6), (150, 100, 66), 95, edge=5)
    RZ.kr(im, [((60 + j * 170, 30 + (j * 23) % 50), (220 + j * 170, 34 + (j * 23) % 50)) for j in range(11)], (96, 60, 40), 0.6, 2.4)
    im = klej(im, kawalek(w, h, pr_(-6, 92, w + 6, 112), (176, 122, 80), 96, edge=2))
    return zrob(im, (w / 2, 4), 1.0, kontur=2.8)[0]


@RY
def sloik():
    """Słoik pełen flag do rozdania. Kotwica: środek dołu."""
    w, h = 260, 330
    im = nowy(w, h)
    for j, (x, k, r) in enumerate(((90, (64, 148, 84), -16), (128, (178, 60, 50), 2), (164, (224, 176, 74), 15))):
        a = math.radians(r)
        c, z = math.cos(a), math.sin(a)
        o = lambda q: [(x + u * c - v_ * z, 250 + u * z + v_ * c) for u, v_ in q]
        im = klej(im, kawalek(w, h, o([(-3, 60), (3, 60), (3, -210), (-3, -210)]), (150, 100, 62), 101 + j, edge=1))
        im = klej(im, kawalek(w, h, o([(3, -206), (64, -190), (3, -146)]), k, 104 + j, "gladki", edge=2))
    im = klej(im, kawalek(w, h, krzywa([(66, 200), (194, 200), (206, 230), (200, 318), (60, 318), (54, 230)], 5), (176, 206, 206), 108, "gladki", edge=3))
    hat(im, 182, 230, 7, 0, 11, 10, -5, (90, 120, 126), 0.7, 2)
    return zrob(im, (130, 316), 1.0, kontur=2.6)[0]


@RY
def rewers():
    """Lewa strona mapy: papier z kratą zagięć i prześwitującą Ameryką, na cały kadr. Kotwica: środek górnej listwy."""
    w, h = 1960, 1180
    im = kawalek(w, h, pr_(4, 10, w - 4, h - 8), (232, 214, 176), 111, edge=5)
    q = [(w - 60 - (x * 1.62), 90 + y * 1.30) for x, y in (GEO(*p) for p in AM)]
    d = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(d).polygon([(px(x), px(y)) for x, y in q], fill=(176, 142, 96, 70))
    d.putalpha(Image.composite(d.getchannel("A"), Image.new("L", d.size, 0), im.getchannel("A")))
    im.alpha_composite(d)
    RZ.kr(im, [((w * j / 4, 20), (w * j / 4, h - 20)) for j in (1, 2, 3)] + [((10, h * j / 3), (w - 10, h * j / 3)) for j in (1, 2)], (150, 120, 82), 0.6, 3.4)
    for y in (0, h - 34):
        im = klej(im, kawalek(w, h, pr_(0, y, w, y + 34), (150, 100, 62), 112 + y, edge=3))
    return zrob(im, (w / 2, 0), 1.0, kontur=3.0)[0]


def zaslona(can, u, kam=None):
    """Mapa jako kurtyna: u = 0 nad kadrem, 1 zakrywa cały kadr."""
    if u > 0:
        klad(can, rewers(), 400, 60 - 1140 * (1 - u), Kamera(), 1.0, 0.6 * math.sin(u * 3))


# ---------- pytanie ----------
WBIJA, PEKA, WPADA, RUSZA, BRZEG, SPADA = 0.30, 2.55, 3.30, 0.9, 6.30, 7.40
HX, HY, S = 44, 930, 0.86
SZLAK = [LON, GEO(-14, 46), GEO(-34, 36), GEO(-52, 27), GEO(-63, 20), (POY[0] + 128, POY[1] - 10)]


def _szlak(u):
    n = len(SZLAK) - 1
    i = min(n - 1, int(u * n))
    a, b, c, d = (SZLAK[max(0, min(n, i + j))] for j in (-1, 0, 1, 2))
    q = u * n - i
    return tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * q + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * q * q + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * q ** 3) for k in (0, 1))


def pytanie(t):
    """Bohater wbija flagę POYAIS w mapę i jest dumny · z Londynu rusza mały statek po kreskach · na „doesn't exist” papier pęka, flaga wpada w dziurę, widać dżunglę ·
    on zagląda, potem patrzy na nas · na „arrive” statek dojeżdża do brzegu dziury i kiwa się nad nią · mapa spada z listwy i zakrywa kadr."""
    kam = Kamera(*tor(t, [(0, (270, 590, 1.30)), (0.40, (276, 592, 1.28)), (1.6, (420, 584, 1.03)), (PEKA, (400, 584, 1.05)), (WPADA + 0.1, (260, 606, 1.42), wyh), (4.6, (264, 606, 1.45)), (5.5, (330, 590, 1.26)), (BRZEG, (330, 600, 1.40)), (8.1, (330, 602, 1.46))]),
                 6 * math.exp(-9 * (t - WBIJA)) * (t > WBIJA) * math.sin(t * 73), 6 * math.exp(-9 * (t - WPADA)) * (t > WPADA) * math.cos(t * 61))
    v = int(t * 8 + 1e-6) % 3
    can = plotno((92, 130, 150), 23)
    klad(can, sciana(), 400, 1140, kam, 0.7)
    dz = t > WPADA
    if dz:
        klad(can, D.dzungla(), PX, PY, kam, 0.95, 1.2 * math.sin(t * 1.7), 0.74, 0.70)
        o = clamp((t - 4.0) / 0.06) * (0.1 if 5.0 < t < 5.08 else 1)
        if o:
            klad(can, D.oczy(), PX - 34, PY + 14, kam, 0.97, 0, 0.62, 0.62 * o)
    klad(can, mapa_am(dz), MX, MY, kam, 1, drga(t, WBIJA, 0.5, 5, 6) + drga(t, WPADA, 0.5, 5, 6), MS, MS)
    d = ImageDraw.Draw(can)
    k = ease(pr(t, RUSZA, BRZEG - RUSZA)) if t < BRZEG else 1
    k = tor(t, [(RUSZA, 0), (4.0, 0.52), (BRZEG, 1)])
    for j in range(46):  # kreski szlaku
        if j / 46 < k:
            a, b = (kam.pkt(*na(_szlak(q))) for q in (j / 46, (j + 0.5) / 46))
            d.line([a, b], fill=(178, 44, 40, 255), width=round(4 * Q))
    if PEKA < t <= WPADA:  # pęknięcia przed dziurą
        q = pr(t, PEKA, WPADA - PEKA)
        for j in range(7):
            a = j * 0.9 + 0.3
            p = [(PX, PY)]
            for m in range(1, 5):
                r = 30 * m * MS
                if m <= q * 5:
                    p.append((PX + r * math.cos(a + 0.13 * (-1) ** m), PY + 0.8 * r * math.sin(a + 0.13 * (-1) ** m)))
            if len(p) > 1:
                d.line([kam.pkt(*c) for c in p], fill=(60, 40, 34, 255), width=round(3 * Q), joint="curve")
    if dz:
        for j, (x, y, rot, s) in enumerate(((-104, 30, -100, 0.7), (6, -78, -4, 0.8), (112, -6, 70, 0.7), (46, 76, 168, 0.75))):
            klad(can, strzep(j % 2), PX + x * MS, PY + y * MS, kam, 1.01, rot + drga(t, WPADA, 30, 4, 4) + 3 * math.sin(t * 3 + j), s, s * back(pr(t, WPADA, 0.2)))
        for i, (x, y, rot, s, od) in enumerate(((-60, 56, 158, 0.50, 0.1), (30, 60, 62, 0.44, 0.2), (-44, -40, 214, 0.42, 0.3))):
            q = back(pr(t, WPADA + od, 0.3), 2.6) * s
            klad(can, D.lisc(i % 3), PX + x, PY + y, kam, 1.02, rot + 6 * math.sin(t * 3.1 + i * 1.7), q, q)
    # flaga i tabliczka POYAIS
    if t < WPADA + 0.45:
        u = t - WPADA
        dy = tor(t, [(0, -110), (WBIJA, 0, wej)]) if u < 0 else 40 * u + 700 * u * u
        w = 1 if u < 0 else max(0.05, 1 - u * 2.1)
        if u < 0.40:
            rot = drga(t, WBIJA, 8, 5, 4) + 2 * math.sin(t * 2.4) + (4 * math.sin(t * 50) * pr(t, PEKA, 0.5) if u < 0 else 60 * u)
            klad(can, RZ.flaga(), PX, PY + 6 + (dy if u < 0 else dy * 0.35), kam, 1.02, rot, 0.86 * w, 0.86 * w)
    if 0.42 < t < WPADA + 0.45:  # podpis pod flagą, wpada razem z nią
        u = max(0, t - WPADA)
        w = back(pr(t, 0.42, 0.28), 2.2) * max(0.02, 1 - 2.2 * u)
        klad(can, RZ.tabliczka("POYAIS", 44, (250, 243, 222), (48, 28, 22), (64, 148, 84)), PX + 118 - 160 * u, PY + 14 + 60 * u, kam, 1.02, 2 * math.sin(t * 2.1) + 120 * u + 3 * math.sin(t * 47) * pr(t, PEKA, 0.5) * (u == 0), w, w)
    # statek
    if t > RUSZA - 0.3:
        x, y = na(_szlak(k))
        nad = clamp((t - BRZEG) / 0.3)
        rot = 3 * math.sin(t * 5) - 13 * nad + 9 * nad * math.sin((t - BRZEG) * 7)
        klad(can, RZ.statek(), x - 6 * nad, y + 16, kam, 1.03, rot, -0.23 * back(pr(t, RUSZA - 0.3, 0.3)), 0.23 * back(pr(t, RUSZA - 0.3, 0.3)))
    # bohater przed mapą, za biurkiem
    mina = "radosc" if WBIJA < t < PEKA - 0.1 else "zdziwienie" if WPADA < t < 4.05 or BRZEG - 0.1 < t < 7.1 else "neutral"
    wz = (6, -4) if t < WBIJA else (6, 3) if t < 4.05 else (0.01, 0) if t < 5.0 else (6, -4)
    dl = tor(t, [(0, (PX - 10, PY - 124)), (WBIJA, (PX - 2, PY - 44), wej), (0.8, (PX - 4, PY - 46)), (1.15, (PX - 40, PY + 20)), (PEKA, (PX - 40, PY + 20)), (WPADA, (PX - 60, PY - 60)), (WPADA + 0.2, (PX - 150, PY + 30), wyh), (4.2, (PX - 150, PY + 40)), (5.2, (PX - 144, PY + 44)), (BRZEG - 0.1, (PX - 144, PY + 44)), (BRZEG + 0.2, (PX - 100, PY - 14), back), (8.1, (PX - 100, PY - 10))])
    bohater(can, t, v, kam, HX, HY, dict(dy=tor(t, [(0, -18), (WBIJA, 14, wej), (0.7, 0, back), (WPADA, 0), (WPADA + 0.1, -18, wyh), (3.8, 0)]), sq=tor(t, [(0, 0.04), (WBIJA, -0.05, wej), (0.7, 0, back), (8.1, 0)]) + 0.007 * math.sin(t * 2),
                                         lean=tor(t, [(0, 4), (WBIJA, 9, wej), (1.2, 1), (PEKA, 2), (WPADA + 0.15, -5, wyh), (4.2, 0), (BRZEG, 2), (BRZEG + 0.2, 6)]),
                                         grot=tor(t, [(0, 3), (WBIJA, 8), (1.0, -5), (1.8, 4), (PEKA, 6), (WPADA + 0.1, -6, wyh), (4.1, -2), (5.2, 4), (8.1, 5)]) + szum(t, 4, 1.2), mina=mina, wz=wz, mrug=mina != "radosc" and mrugniecie(t, 4.45, 5.6), s=S,
                                         P=(dl, 1), L=((HX - 112, 940 + 3 * math.sin(t * 2)), 1), dP="piesc" if t < 0.86 else "otwarta"))
    klad(can, biurko(), 400, 936, kam, 1.03)
    klad(can, sloik(), -210, 1000, kam, 1.06, 0.6 * math.sin(t * 2) + drga(t, WBIJA, 3, 6, 6), 0.9, 0.9)
    winieta(can, (10, 20, 34), 140)
    im = can
    if t > SPADA:
        zaslona(im, wej(pr(t, SPADA, 0.30)) * 1.03 - 0.03 * pr(t, SPADA + 0.3, 0.12))
    return koniec(im, kam)


def dz_pytanie(S):
    from dzwieki import cykady, dzwon, fale, papier, pop, skrzyp, stuk, swist, ton
    S.dodaj(swist(0.26, 700, 3000), 0.02, 0.35, PX)
    S.dodaj(stuk(200, 0.18), WBIJA, 0.62, PX)
    S.dodaj(dzwon(1046, 0.8, 5), WBIJA + 0.12, 0.12)
    S.dodaj(dzwon(1568, 0.9, 5), WBIJA + 0.24, 0.12)
    S.dodaj(pop(500), RUSZA - 0.25, 0.2, 1000)
    for j in range(12):
        S.dodaj(fale(0.3), RUSZA + 0.2 + j * 0.44, 0.05, 1000 - 50 * j)
    for j in range(5):
        S.dodaj(papier(0.09), PEKA + 0.15 * j, 0.16 + 0.05 * j, PX)
    S.dodaj(papier(0.35), WPADA, 0.55, PX)
    S.dodaj(ton(800, 180, 0.5, 2, 0.02), WPADA + 0.02, 0.14, PX)
    S.dodaj(cykady(SPADA - WPADA), WPADA + 0.05, 0.14, PX)
    for j in range(4):
        S.dodaj(skrzyp(330 - 20 * j, 0.22), BRZEG + 0.05 + j * 0.27, 0.12, PX)
    S.dodaj(swist(0.32, 200, 1600), SPADA - 0.02, 0.45)
    S.dodaj(papier(0.4), SPADA, 0.45)
    S.dodaj(stuk(110, 0.2), SPADA + 0.3, 0.5)


UJECIA = {"pytanie": (pytanie, dz_pytanie)}
