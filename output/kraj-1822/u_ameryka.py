"""Miejsce „mapa_ameryki”: wielka ścienna mapa Ameryki (pytanie; później polowa i flota)."""
import math

import ruch as M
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


@RY
def podloga():
    """Deski gabinetu. Kotwica: środek tylnej krawędzi."""
    w, h = 2000, 260
    im = kawalek(w, h, pr_(-6, 22, w + 6, h + 6), (150, 104, 74), 121, edge=0)
    for j, y in enumerate((62, 112, 176)):
        RZ.kr(im, [((0, y), (w, y))] + [((x + 100 * (j % 2), y), (x + 100 * (j % 2) - 10, y + (50, 64, 80)[j])) for x in range(40, w, 230)], (86, 54, 40), 0.8, 2.8)
    im = klej(im, kawalek(w, h, pr_(-6, 2, w + 6, 34), (222, 206, 178), 122, edge=3))
    return zrob(im, (w / 2, 4), 1.0, kontur=2.6)[0]


# ---------- pytanie ----------
# słowa lektora: how 0,0 · sell 1,1 · country 1,9 · doesn't exist 2,7–3,3 · what happens 3,8 · buyers 5,4 · arrive 5,7–6,1
WBIJA, SALE, PEKA, WPADA, ZAJRZ, RUSZA, BRZEG, LAPIE, SPADA = 0.34, 1.10, 2.56, 3.10, 3.36, 4.34, 5.66, 6.04, 7.14
S, ZIE = 0.52, 972
SZLAK = [LON, GEO(-14, 46), GEO(-34, 36), GEO(-52, 27), GEO(-63, 20), (POY[0] + 150, POY[1] - 6)]
KUPCY = [("pan0", -300, 0.0, 1), ("dama1", -90, 0.10, 1), ("pan3", 640, 0.05, 1), ("dama0", 850, 0.16, -1), ("pan1", 1020, 0.10, -1)]


def _szlak(u):
    n = len(SZLAK) - 1
    i = min(n - 1, int(u * n))
    a, b, c, d = (SZLAK[max(0, min(n, i + j))] for j in (-1, 0, 1, 2))
    q = u * n - i
    return tuple(0.5 * (2 * b[k] + (c[k] - a[k]) * q + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * q * q + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * q ** 3) for k in (0, 1))


faza_szlaku = lambda t: tor(t, [(RUSZA, 0), (BRZEG - 0.30, 0.90), (BRZEG, 1.0, wyh)])


def gdzie_statek(t):
    x, y = na(_szlak(faza_szlaku(t)))
    n = pr(t, BRZEG, 0.2)
    ciag = 0 if t < LAPIE else 1
    return x - 22 * n + 30 * ease(pr(t, LAPIE, 0.3)) + 9 * math.sin((t - LAPIE) * 13) * ciag, y + 12 * n - 6 * ease(pr(t, LAPIE, 0.3)), n


def kam_pytanie(t):
    if RUSZA + 0.06 < t < BRZEG + 0.10:  # jedzie razem ze statkiem
        x, y, _ = gdzie_statek(t)
        k = ease(pr(t, RUSZA + 0.06, 0.2))
        q = Kamera(*M.uspokoj((lerp(980, x - 30, k), lerp(300, y - 44, k), 2.0), (60, 600, 1.02)))
    else:
        x0, y0, _ = gdzie_statek(BRZEG + 0.10)
        q = Kamera(*M.kam_tor(t, [(0, (60, 600, 1.02)), (WBIJA, (180, 606, 1.10)), (WBIJA + 0.12, (300, 600, 1.34), wyh), (0.86, (300, 600, 1.36)), (1.06, (340, 598, 1.04), wyh), (PEKA, (340, 598, 1.06)), (PEKA + 0.16, (330, 590, 1.40), wyh), (WPADA, (336, 588, 1.46)), (ZAJRZ, (340, 590, 1.46)),
                            (ZAJRZ + 0.20, (PX + 4, PY + 2, 2.7), wyh), (RUSZA - 0.24, (PX + 8, PY + 2, 2.85)), (RUSZA + 0.06, (980, 300, 2.0)), (BRZEG + 0.10, (x0 - 30, y0 - 44, 2.0)), (LAPIE - 0.10, (x0 - 30, y0 - 40, 2.06)), (LAPIE + 0.10, (520, 640, 1.34), wyh), (SPADA, (524, 638, 1.44)), (8, (524, 638, 1.44))]))
    d = 11 * math.exp(-9 * (t - WBIJA)) * (t > WBIJA) + 10 * math.exp(-9 * (t - WPADA)) * (t > WPADA) + 5 * math.exp(-9 * (t - BRZEG)) * (t > BRZEG)
    q.dx, q.dy = M.SPOKOJ * d * math.sin(t * 73), M.SPOKOJ * d * math.cos(t * 61)
    return q


def pytanie(t):
    """Bohater wpada z rozbiegu i z wyskoku wbija flagę w ścienną mapę · odskakuje, prezentuje, spada FOR SALE, z dołu wyrastają ręce z pieniędzmi · na „doesn't exist” papier pęka, flaga z tabliczką wpadają w dziurę, ręce znikają ·
    kamera wchodzi do dziury: liście, trzy pary ślepi, on zagląda z boku · komar ucieka i prowadzi wzrok do Londynu · statek pełen ludzi płynie, kamera razem z nim · staje dziobem nad dziurą, ludzie milkną ·
    bohater łapie go za rufę i zapiera się piętami, patrzy na nas · mapa spada i zakrywa kadr."""
    kam = kam_pytanie(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((92, 130, 150), 23)
    klad(can, sciana(), 400, 1140, kam, 0.7)
    klad(can, podloga(), 240, 908, kam, 0.96)
    dz = t > WPADA
    if dz:
        klad(can, D.dzungla(), PX, PY, kam, 0.95, 1.2 * math.sin(t * 1.7), 0.74, 0.70)
        for x, y, s, a in ((-34, 14, 0.62, ZAJRZ + 0.16), (52, -10, 0.42, ZAJRZ + 0.32), (22, 44, 0.36, ZAJRZ + 0.44)):
            o = back(pr(t, a, 0.10), 3) * (0.1 if a + 0.28 < t < a + 0.34 else 1)
            if o > 0:
                klad(can, D.oczy(), PX + x + 5 * math.sin(t * 9) * (t > a + 0.34), PY + y, kam, 0.97, 0, s, s * o)
    klad(can, mapa_am(dz), MX, MY, kam, 1, drga(t, WBIJA, 0.9, 5, 5) + drga(t, WPADA, 0.8, 5, 6) + drga(t, BRZEG, 0.4, 5, 6), MS, MS)
    d = ImageDraw.Draw(can)
    k = faza_szlaku(t)
    for j in range(46):  # kreski szlaku
        if j / 46 < k:
            a, b = (kam.pkt(*na(_szlak(q))) for q in (j / 46, (j + 0.5) / 46))
            d.line([a, b], fill=(178, 44, 40, 255), width=round(3.4 * Q * kam.zp(1) / 0.78))
    if PEKA < t <= WPADA:  # pęknięcia rosną skokami
        q = pr(t, PEKA, WPADA - PEKA)
        for j in range(8):
            a = j * 0.79 + 0.3
            p = [(PX, PY)]
            for m in range(1, 6):
                r_ = 28 * m * MS
                if m <= q * 7 - (j % 3) * 0.8:
                    p.append((PX + r_ * math.cos(a + 0.16 * (-1) ** m), PY + 0.85 * r_ * math.sin(a + 0.16 * (-1) ** m)))
            if len(p) > 1:
                d.line([kam.pkt(*c) for c in p], fill=(60, 40, 34, 255), width=round(3 * Q * kam.zp(1) / 0.78), joint="curve")
    if dz:
        for j, (x, y, rot, s) in enumerate(((-104, 30, -100, 0.7), (6, -78, -4, 0.8), (112, -6, 70, 0.7), (46, 76, 168, 0.75))):
            klad(can, strzep(j % 2), PX + x * MS, PY + y * MS, kam, 1.01, rot + drga(t, WPADA, 34, 4, 4) + 3 * math.sin(t * 3 + j), s, s * back(pr(t, WPADA, 0.16)))
        for i, (x, y, rot, s, od) in enumerate(((-60, 56, 158, 0.50, 0.30), (30, 60, 62, 0.44, 0.38), (-44, -40, 214, 0.42, 0.46))):
            q = back(pr(t, WPADA + od, 0.18), 3) * s
            klad(can, D.lisc(i % 3), PX + x, PY + y, kam, 1.02, rot + 6 * math.sin(t * 3.1 + i * 1.7), q, q)
    for j in range(9):  # strzępy lecą po pęknięciu
        u = pr(t, WPADA, 0.7)
        if 0 < u < 1:
            a = j * 0.7
            klad(can, strzep(j % 2), PX + (90 + 260 * u) * math.cos(a), PY + (70 + 90 * u) * math.sin(a) + 520 * u * u, kam, 1.06, 500 * u + 40 * j, 0.42, 0.42)
    # flaga i tabliczki: stoją, drżą przy pękaniu, wpadają w dziurę
    drz = 4 * math.sin(t * 50) * pr(t, PEKA, 0.4) * (t < WPADA)
    u = max(0, t - WPADA)
    if WBIJA <= t < WPADA + 0.4:
        w = max(0.05, 1 - u * 2.4)
        klad(can, RZ.flaga(), PX, PY + 6 + 30 * u + 240 * u * u, kam, 1.02, drga(t, WBIJA, 16, 5, 4) + 2 * math.sin(t * 2.4) + drz + 110 * u, 0.92 * w, 0.92 * w)
        for txt, r_, kol, farba, rama, x, y, a in (("POYAIS", 44, (250, 243, 222), (48, 28, 22), (64, 148, 84), 128, 18, 0.44), ("FOR SALE", 46, (196, 58, 48), (252, 244, 222), (120, 36, 32), 190, 96, SALE)):
            if t > a:
                w2 = back(pr(t, a, 0.18), 2.6) * max(0.02, 1 - 2.4 * u)
                klad(can, RZ.tabliczka(txt, r_, kol, farba, rama), PX + x - 260 * u, PY + y + 40 * u, kam, 1.03, 2 * math.sin(t * 2.1 + x) + drga(t, a + 0.1, 9, 5, 5) - 160 * u + drz, w2, w2)
    statek_z_ludzmi(can, t, kam)
    hero(can, t, v, kam)
    klad(can, sloik(), -190, 990, kam, 1.02, 0.6 * math.sin(t * 2) + drga(t, WBIJA, 5, 6, 5), 0.8, 0.8)
    if RUSZA - 0.62 < t < RUSZA + 0.5:  # komar wylatuje z dziury w stronę Londynu
        x, y = tor(t, [(RUSZA - 0.62, (PX + 40, PY + 10)), (RUSZA - 0.34, (PX + 96, PY - 60)), (RUSZA - 0.14, (PX + 60, PY - 90)), (RUSZA + 0.24, (LON_[0] - 60, LON_[1] - 50), wyh), (RUSZA + 0.5, (LON_[0] + 420, LON_[1] - 260))])
        klad(can, D.komar(int(t * 24) % 2), x + 5 * math.sin(t * 31), y + 4 * math.cos(t * 27), kam, 1.03, 0, 0.44, 0.44)
    for i, (kto, x, od, str_) in enumerate(KUPCY):  # ręce z pieniędzmi z dołu
        a = SALE + 0.10 + od
        k = back(pr(t, a, 0.20), 2) * (1 - wej(pr(t, WPADA + od * 0.5, 0.16)))
        if k > 0:
            y = 1396 - 78 * k - 10 * abs(math.sin(t * 7 + i))
            rot = 3 * math.sin(t * 6 + i)
            r_ = math.radians(rot)
            bark = (x + 88 * str_ * math.cos(r_) + 226 * math.sin(r_), y + 88 * str_ * math.sin(r_) - 226 * math.cos(r_))
            klad(can, D.reka(kto, "banknot")[v], *bark, kam, 1.08, (8 + 3 * (i % 2)) * str_ + 8 * math.sin(t * 10 + i * 2), 1.0, 1.0 * k)
            klad(can, D.klient(kto)[v], x, y, kam, 1.08, rot, 1, 1)
    if t < 0.5:  # mgła z poprzedniego ujęcia rozsuwa się na boki i odsłania mapę
        u = wej(pr(t, 0.0, 0.46)) ** 0.7
        for i, (x, y, s, dx) in enumerate(((1180, 560, 2.0, 1500), (1130, 860, 1.9, 1700), (-60, 560, 2.0, -1500), (300, 880, 2.1, -1900))):
            klad(can, RZ.mgla(i % 2), x + dx * u, y, Kamera(), 1.0, 0, s, s * 1.35)
    winieta(can, (10, 20, 34), 140)
    im = koniec(can, kam)
    im = M.smuga(im, kam_pytanie(t - 1 / 24), kam) if t > 0.05 else im
    if t > SPADA:
        im = im.convert("RGBA")
        zaslona(im, wej(pr(t, SPADA, 0.24)) * 1.03 - 0.03 * pr(t, SPADA + 0.24, 0.10))
        from wspolne import rampa
        rampa(im, kam)
        im = im.convert("RGB")
    return im


LON_ = na(LON)


def statek_z_ludzmi(can, t, kam):
    import u_ksiazka as K
    if t < RUSZA:
        return
    o = back(pr(t, RUSZA, 0.2), 2.4)
    x, y, n = gdzie_statek(t)
    r = 6 * math.sin(t * 7) * (1 - n) - 17 * n + 5 * n * math.sin((t - BRZEG) * 8) + 9 * ease(pr(t, LAPIE, 0.3)) + drga(t, BRZEG, -10, 3, 4)
    s = 0.27 * o
    rr = math.radians(r)
    p = lambda a, b: (x + (a * math.cos(rr) - b * math.sin(rr)) * s, y + 18 + (a * math.sin(rr) + b * math.cos(rr)) * s)  # punkt statku (jednostki rysunku, dziób w lewo)
    klad(can, RZ.statek(), x, y + 18, kam, 1.0, r, -s, s)
    for i, (kto, a) in enumerate((("ojciec", -190), ("matka", -60), ("bankier1", 70), ("dziecko", 180))):
        cisza = t > BRZEG + 0.06 + 0.05 * i
        sk = 0 if cisza else 26 * abs(math.sin(t * 11 + i * 1.3))
        X, Y = p(a, 40 - sk)
        q = M.przechodzien(kto, 0 if cisza else int((t * 1.8 + i * 0.3) % 1 * M.N_FAZ), "zdziwienie" if cisza else "radosc", "" if cisza else "gora")
        klad(can, q, X, Y, kam, 1.0, r, -0.42 * s, 0.42 * s)
    klad(can, K.kadlub(), x, y + 18, kam, 1.0, r, -s, s)
    if t < BRZEG:  # fale z papieru przed dziobem
        for z in (0, 1):
            klad(can, RZ.chlap(int(t * 10 + z) % 2), x - 62 + 116 * z, y + 24, kam, 1.0, 0, 0.13, 0.12 + 0.05 * math.sin(t * 20 + z))


def hero(can, t, v, kam):
    p = dict(s=S, sq=0.008 * math.sin(t * 3))
    zie = ZIE
    if t < 1.5:  # rozbieg w powietrzu, wbicie, odskok
        u = pr(t, -0.06, WBIJA + 0.06)
        x = tor(t, [(0, -260), (WBIJA, 196, lambda q: q), (0.74, 196), (0.98, 74, wyh), (1.5, 74)])
        p["skok"] = (150 * math.sin(math.pi * (0.25 + 0.55 * u)) if t < WBIJA else tor(t, [(WBIJA, 88), (WBIJA + 0.10, 84), (WBIJA + 0.26, 0, wej), (0.74, 0), (0.86, 46, wyh), (0.98, 0, wej)]))
        p["stopy"] = tor(t, [(0, ((-104 + 0), 74)), (WBIJA, (-60, 40)), (WBIJA + 0.26, (-40, 0)), (0.74, (-34, 0)), (0.86, (-64, 30)), (0.98, (-34, 0))]), tor(t, [(0, (112, 70)), (WBIJA, (96, 60)), (WBIJA + 0.26, (52, 0)), (0.74, (34, 0)), (0.86, (54, 34)), (0.98, (34, 0))])
        p["lean"] = tor(t, [(0, -12), (WBIJA, 15, wej), (0.6, 4), (0.74, 0), (0.86, -7), (1.0, 0)])
        p["kuc"] = tor(t, [(WBIJA + 0.26, 26), (0.56, 0, back), (0.74, 20), (0.80, 0), (0.98, 24), (1.14, 0, back)]) if t > WBIJA + 0.26 else 0
        p["mina"], p["wz"] = ("radosc", (0, 0)) if t > 0.92 else ("neutral", (6, 2))
        pas = zie - p["skok"] - (M.BIODRO - 4) * S + p["kuc"]
        chw = (PX - 4, PY - 58)
        gora = (x + 168 * S, pas - 560 * S)
        if t < 0.76:
            k = pr(t, WBIJA - 0.12, 0.12)
            p["P"] = (tuple(lerp(a, b, wej(k)) for a, b in zip(gora, chw)),)
        else:
            k = back(pr(t, 0.96, 0.16), 2)
            p["wP"], p["dP"] = (lerp(150, 262, k), lerp(-420, -352, k)), "otwarta"
            p["wL"], p["dL"] = (lerp(-150, -238, k), lerp(-40, -300, k)), "otwarta"
        h = p["P"][0] if p.get("P") else None
        if t < WBIJA:
            kf = math.radians(lerp(-42, 0, wej(k)))
            klad(can, RZ.flaga(), h[0] - 72 * math.sin(kf), h[1] + 72 * math.cos(kf), kam, 1.02, math.degrees(kf), 0.92, 0.92)
    elif t < WPADA + 0.02:  # prezentuje, potem słyszy pękanie
        x = 74
        pek = t > PEKA + 0.05
        p["skok"] = 0 if pek else 16 * abs(math.sin((t - 1.5) * 9))
        p["mina"], p["wz"] = ("neutral", (6, 2)) if pek else ("radosc", (0, 0))
        p["grot"] = 9 if pek else 3 * math.sin(t * 9)
        p["lean"] = tor(t, [(PEKA, 0), (PEKA + 0.12, 5, wyh)])
        k = 1 - wyh(pr(t, PEKA, 0.14))
        p["wP"], p["dP"] = (lerp(128, 262, k), lerp(20, -352 + 24 * math.sin(t * 9), k)), "otwarta" if k > 0.5 else "piesc"
        p["wL"], p["dL"] = (lerp(-128, -238, k), lerp(20, -300 - 24 * math.sin(t * 9), k)), "otwarta" if k > 0.5 else "piesc"
        if pek:
            p["mrug"] = mrugniecie(t, PEKA + 0.3)
    elif t < RUSZA + 0.1:  # odskok, potem zagląda w dziurę z lewej
        x = tor(t, [(WPADA, 74), (WPADA + 0.14, 30, wyh), (ZAJRZ, 40), (ZAJRZ + 0.3, 128)])
        p["skok"] = 60 * math.sin(math.pi * pr(t, WPADA, 0.2))
        p["lean"] = tor(t, [(WPADA, 5), (WPADA + 0.1, -14, wyh), (ZAJRZ, -4), (ZAJRZ + 0.3, 14)])
        p["mina"], p["wz"] = ("zdziwienie", (6, 2)) if t < ZAJRZ + 0.62 else ("neutral", (0.01, 0))
        p["grot"] = tor(t, [(WPADA, 0), (ZAJRZ + 0.3, 8), (ZAJRZ + 0.62, 8), (ZAJRZ + 0.74, -3, wyh)])
        k = pr(t, WPADA, 0.1) * (1 - pr(t, ZAJRZ, 0.2))
        a, b = tor(k, [(0, (128, 20)), (0.5, (286, -190)), (1, (226, -420))])  # łukiem na zewnątrz, nie przez tułów
        p["wP"], p["wL"] = (a, b), (-a, b)
        p["dP"] = p["dL"] = "otwarta" if k > 0.3 else "piesc"
        p["mrug"] = mrugniecie(t, ZAJRZ + 0.66)
    elif t < LAPIE - 0.18:
        return
    else:  # łapie statek za rufę i zapiera się
        sx_, sy_, _ = gdzie_statek(t)
        rufa = (sx_ + 82, sy_ - 4)
        u = pr(t, LAPIE - 0.18, 0.18)
        szarp = math.sin((t - LAPIE) * 13) * (t > LAPIE)
        x = lerp(1000, rufa[0] + 56, wyh(u)) + 6 * szarp
        p["kuc"] = 46 + 8 * szarp if u >= 1 else 20
        p["lean"] = lerp(-10, 9, u) + 3 * szarp
        p["stopy"], p["but"], p["bok"] = ((-150 + 60 * (1 - u), 0), (-60 + 90 * (1 - u), 0)), 0, True
        p["kier"] = -1
        p["P"], p["L"] = ((rufa[0] + 30, rufa[1] - 2),), ((rufa[0] - 4, rufa[1] + 14),)
        p["mina"], p["wz"] = ("zdziwienie", (-6, 0)) if t < LAPIE + 0.42 else ("neutral", (0.01, 0))
        p["grot"] = -6 + 2 * szarp
        p["mrug"] = mrugniecie(t, LAPIE + 0.44, LAPIE + 0.84)
        M.kurzy(can, t, LAPIE, x - 40, ZIE + 6, kam, 0.8)
    M.cialo(can, t, v, kam, x, zie, p)
    M.kurzy(can, t, WBIJA + 0.24, 210, ZIE + 6, kam, 0.8)
    M.kurzy(can, t, 0.96, 74, ZIE + 6, kam, 0.6)


def dz_pytanie(S_):
    from dzwieki import cykady, dzwon, fale, komar, papier, pop, skrzyp, stuk, swist, ton
    S_.dodaj(swist(0.34, 500, 3000), 0.0, 0.42, 100)
    S_.dodaj(stuk(170, 0.2), WBIJA, 0.75, PX)
    S_.dodaj(skrzyp(240, 0.3), WBIJA + 0.02, 0.12, PX)
    S_.dodaj(stuk(200, 0.12), WBIJA + 0.26, 0.35, 200)
    S_.dodaj(pop(520), 0.46, 0.24, PX)
    S_.dodaj(swist(0.16), 0.78, 0.2, 130)
    S_.dodaj(stuk(210, 0.12), 0.97, 0.3, 74)
    S_.dodaj(stuk(300, 0.1), SALE + 0.06, 0.45, PX + 150)
    S_.dodaj(dzwon(1046, 0.8, 5), SALE + 0.10, 0.12)
    S_.dodaj(dzwon(1568, 0.9, 5), SALE + 0.20, 0.12)
    for i, (_, x, od, _) in enumerate(KUPCY):
        S_.dodaj(pop(340 + 50 * i), SALE + 0.12 + od, 0.18, x)
        S_.dodaj(papier(0.08), SALE + 0.2 + od, 0.2, x)
    for j in range(6):
        S_.dodaj(papier(0.08), PEKA + 0.09 * j, 0.2 + 0.05 * j, PX)
        S_.dodaj(stuk(700 - 60 * j, 0.04), PEKA + 0.09 * j, 0.2, PX)
    S_.dodaj(papier(0.35), WPADA, 0.6, PX)
    S_.dodaj(ton(800, 180, 0.5, 2, 0.02), WPADA + 0.04, 0.15, PX)
    S_.dodaj(swist(0.22), ZAJRZ, 0.3, PX)
    S_.dodaj(cykady(RUSZA + 0.1 - ZAJRZ), ZAJRZ + 0.02, 0.20, PX)
    for j, f in enumerate((300, 380, 440)):
        S_.dodaj(pop(f), ZAJRZ + (0.16, 0.32, 0.44)[j], 0.2, PX)
    S_.dodaj(komar(0.9), RUSZA - 0.6, 0.12, 600)
    S_.dodaj(swist(0.34, 300, 2600), RUSZA - 0.26, 0.42, 800)
    S_.dodaj(pop(500), RUSZA, 0.34, 1000)
    S_.dodaj(fale(BRZEG - RUSZA), RUSZA, 0.14, 760)
    for j in range(7):
        S_.dodaj(pop(520 + 60 * (j % 3)), RUSZA + 0.16 + 0.16 * j, 0.12, 980 - 70 * j)
    S_.dodaj(skrzyp(330, 0.24), BRZEG, 0.24, 460)
    S_.dodaj(stuk(130, 0.2), BRZEG, 0.5, 460)
    S_.dodaj(swist(0.18), LAPIE - 0.18, 0.26, 800)
    S_.dodaj(stuk(170, 0.14), LAPIE, 0.45, 560)
    for j in range(5):
        S_.dodaj(skrzyp(300 - 18 * (j % 2), 0.18), LAPIE + 0.05 + 0.22 * j, 0.13, 520)
    S_.dodaj(swist(0.28, 200, 1600), SPADA - 0.02, 0.45)
    S_.dodaj(papier(0.36), SPADA, 0.45)
    S_.dodaj(stuk(110, 0.18), SPADA + 0.24, 0.5)


UJECIA = {"pytanie": (pytanie, dz_pytanie)}
