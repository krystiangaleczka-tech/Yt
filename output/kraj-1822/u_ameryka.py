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



# ---------- polowa ----------
# słowa lektora: Here's half the trick 0,0–1,0 · New countries 1,1–1,5 · all over 2,3–2,7 · South America 3,0–3,4 · Yours is one 3,8–5,0 · more flag 5,4–5,7
GP = lambda lon, lat: (40 + (lon + 118) * 8.6, 34 + (33 - lat) * 8.6)
PD = [(-117, 33), (-79, 33), (-81, 31), (-80, 27), (-81, 25), (-83, 29), (-89, 30), (-95, 29), (-97, 26), (-97, 21), (-94, 18), (-91, 19), (-87, 21), (-88, 16), (-84, 15.5), (-83, 11), (-80, 9), (-77, 8.5), (-75, 11), (-72, 12), (-68, 11), (-62, 10.5), (-57, 6), (-51, 4), (-50, 0),
      (-44, -2), (-38, -4), (-35, -7), (-38, -13), (-39, -18), (-42, -23), (-48, -26), (-49, -29), (-53, -33), (-57, -35), (-57, -38), (-62, -39), (-65, -43), (-66, -46), (-69, -50), (-68, -54), (-72, -53), (-75, -48), (-73, -42), (-73, -37), (-71, -30), (-70, -20), (-76, -14), (-81, -6),
      (-80, 0), (-78, 4), (-78, 7), (-80, 7.5), (-83, 8.5), (-86, 11), (-92, 14.5), (-97, 16), (-105, 20), (-109, 25), (-112, 30)]
PMX, PMY, PMS = 70, 196, 0.92
nap = lambda lon, lat: tuple(a + b * PMS for a, b in zip((PMX, PMY), GP(lon, lat)))
FL = nap(-84.5, 14.6)
OBLX, OBLY = nap(-40, 14)
ZERWIE, POP, DRAB, WBITA, TAS1, TAS2, OPADA, KONIEC_ = 0.52, (1.06, 1.48, 1.90, 2.26, 2.62), 3.62, 4.76, 5.10, 5.36, 5.74, 6.84
KRAJE = [("COLOMBIA", (-71, 3)), ("PERU", (-75, -9)), ("CHILE", (-71, -31)), ("LA PLATA", (-61, -33)), ("BRAZIL", (-49, -9))]
DRX = FL[0] - 168


@RY
def mapa_pd():
    """Ameryka Południowa i Środkowa na listwach. Kotwica: lewy górny róg."""
    w, h = 900, 830
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (246, 234, 204), 211, edge=5)
    im = klej(im, kawalek(w, h, pr_(22, 26, w - 22, h - 26), (150, 196, 208), 212, "gladki", edge=2))
    RZ.kr(im, [((x, 28), (x, h - 28)) for x in range(110, w, 150)] + [((24, y), (w - 24, y)) for y in range(120, h, 150)], (84, 142, 160), 0.5, 2)
    ram = lambda q: [(min(w - 23, max(23, x)), min(h - 27, max(27, y))) for x, y in (GP(*p) for p in q)]
    for i, q in enumerate([PD] + WYSPY[4:6]):
        im = klej(im, kawalek(w, h, ram(q), (236, 214, 160), 213 + i, edge=3))
    for a, b in ((-73, -18), (-70, -24), (-77, -4), (-76, 5), (-71, -42), (-103, 27), (-107, 30)):
        x, y = GP(a, b)
        im = klej(im, kawalek(w, h, [(x - 18, y + 15), (x, y - 15), (x + 18, y + 15)], (204, 170, 112), int(x) + 240, "gladki", edge=2), 0.2)
        hat(im, x + 2, y - 8, 4, 2, 6, 7, 7, (120, 84, 50), 0.6, 1.6)
    rz = [GP(*p) for p in ((-51, -1), (-56, -3), (-60, -3), (-65, -4), (-71, -4))]
    RZ.kr(im, list(zip(rz, rz[1:])), (110, 170, 190), 1, 7)
    for a, b in ((-100, 2), (-92, -14), (-104, -26), (-90, -40), (-38, 22), (-46, -44), (-36, -34)):
        x, y = GP(a, b)
        RZ.kr(im, [((x, y), (x + 9, y - 6)), ((x + 9, y - 6), (x + 18, y)), ((x + 18, y), (x + 27, y - 6))], (56, 112, 134), 0.8, 2.4)
    x, y = GP(-100, -16)
    napis(im, "PACIFIC", x, y, 36, (56, 104, 126))
    x, y = GP(-84.5, 14.6)  # łata na dziurze z ujęcia 4
    im = klej(im, kawalek(w, h, [(x - 46, y - 34), (x + 40, y - 40), (x + 48, y + 30), (x - 40, y + 38)], (250, 242, 218), 241, "gladki", edge=3))
    for a, b, r_ in ((-44, -34, 0), (42, 28, 1)):
        im = klej(im, kawalek(w, h, [(x + a - 26, y + b - 4), (x + a + 18, y + b - 20), (x + a + 26, y + b), (x + a - 18, y + b + 16)], (236, 224, 160), 242 + r_, "gladki", edge=2), 0.25)
    for y in (0, h - 26):
        im = klej(im, kawalek(w, h, pr_(0, y, w, y + 26), (150, 100, 62), 250 + y, edge=3))
    return zrob(im, (0, 0), 1.0, kontur=3.0)[0]


@RY
def flaga_k(kto):
    """Flaga nowego kraju na drzewcu. Kotwica: dół drzewca."""
    w, h = 230, 220
    b, cz, n, zi, zo = (250, 246, 232), (196, 52, 46), (62, 92, 160), (58, 140, 82), (240, 196, 76)
    im = kawalek(w, h, [(16, 6), (28, 6), (26, 196), (22, 216), (18, 196)], (150, 100, 62), 261, edge=2)
    fx = lambda x: 10 * math.sin((x - 26) / 188 * 5)

    def pas(x0, x1, u0, u1, k, z):
        g = [(x, 14 + 104 * u0 + fx(x)) for x in (x0 + (x1 - x0) * j / 8 for j in range(9))]
        d = [(x, 14 + 104 * u1 + fx(x)) for x in (x0 + (x1 - x0) * j / 8 for j in range(9))]
        return klej(im, kawalek(w, h, g + d[::-1], k, z, "gladki", edge=2), 0.15)
    if kto == "COLOMBIA":
        for j, (k, a, c) in enumerate(((zo, 0, 0.5), (n, 0.5, 0.75), (cz, 0.75, 1))):
            im = pas(26, 214, a, c, k, 262 + j)
    elif kto == "PERU":
        for j, k in enumerate((cz, b, cz)):
            im = pas(26 + 62.6 * j, 26 + 62.6 * (j + 1), 0, 1, k, 265 + j)
    elif kto == "CHILE":
        im = pas(26, 214, 0, 0.5, b, 268)
        im = pas(26, 214, 0.5, 1, cz, 269)
        im = pas(26, 92, 0, 0.5, n, 270)
        c = (59, 40 + fx(59))
        im = klej(im, kawalek(w, h, [(c[0] + (15 if j % 2 == 0 else 6) * math.sin(j * math.pi / 5), c[1] - (15 if j % 2 == 0 else 6) * math.cos(j * math.pi / 5)) for j in range(10)], b, 271, "gladki", edge=1), 0.1)
    elif kto == "LA PLATA":
        for j, k in enumerate(((142, 190, 226), b, (142, 190, 226))):
            im = pas(26, 214, j / 3, (j + 1) / 3, k, 272 + j)
        im = klej(im, kawalek(w, h, RZ.elipsa_(120, 66 + fx(120), 13, 13), zo, 275, "gladki", edge=1), 0.1)
    else:
        im = pas(26, 214, 0, 1, zi, 276)
        im = klej(im, kawalek(w, h, [(120, 22 + fx(120)), (200, 66 + fx(200)), (120, 110 + fx(120)), (40, 66 + fx(40))], zo, 277, "gladki", edge=2), 0.15)
        im = klej(im, kawalek(w, h, RZ.elipsa_(120, 66 + fx(120), 20, 24), n, 278, "gladki", edge=1), 0.1)
    return zrob(im, (22, 214), 1.0, kontur=2.6)[0]


@RY
def drabina():
    """Drabinka biblioteczna. Kotwica: środek dołu."""
    w, h, cx = 260, 250, 130
    im = nowy(w, h)
    for z in (-1, 1):
        im = klej(im, kawalek(w, h, [(cx + z * 46 - 10, 14), (cx + z * 46 + 10, 14), (cx + z * 104 + 10, 244), (cx + z * 104 - 10, 244)], (150, 100, 62), 281 + z, edge=3))
    for j, y in enumerate((14, 90, 168)):
        d = 52 + 58 * (y - 14) / 230
        im = klej(im, kawalek(w, h, pr_(cx - d - 12, y, cx + d + 12, y + 20), (176, 122, 76), 284 + j, edge=3))
    return zrob(im, (cx, 244), 1.0, kontur=2.8)[0]


def kam_polowa(t):
    import u_sala as SA
    P0, P1 = nap(-71, -6), nap(-66, -30)
    ps = M.wprost(M.kadr_za(SA.kam_sala(7.88), (SA.HX - 90 - 22, SA.ZIE - 6 - (M.BIODRO - 4) * SA.S - 150 * SA.S + 4), (OBLX, OBLY + 4)), (520, 590, 0.98))  # obligacja tam, gdzie trzymał ją bohater w banku
    x, y, z = M.kam_tor(t, [(0, ps), (ZERWIE - 0.16, ps), (ZERWIE + 0.02, (520, 590, 1.0), wyh), (POP[0] - 0.10, (520, 590, 1.0)), (POP[0] + 0.06, (P0[0], P0[1] - 60, 1.72), wyh), (POP[2] + 0.10, (P0[0], P0[1] - 60, 1.76)), (POP[3] - 0.02, (P1[0] + 60, 600, 1.36), wyh),
                         (POP[4] + 0.10, (P1[0] + 60, 600, 1.38)), (POP[4] + 0.34, (520, 590, 0.98), wyh), (DRAB, (520, 590, 1.0)), (DRAB + 0.22, (FL[0] - 20, 520, 1.30), wyh), (WBITA - 0.05, (FL[0] - 20, 440, 1.36)), (WBITA + 0.10, (FL[0] + 10, 376, 1.52), wyh), (OPADA + 0.36, (FL[0] + 10, 376, 1.54)),
                         (KONIEC_ - 0.24, (FL[0] + 10, 376, 1.56)), (KONIEC_, (FL[0] + 98, FL[1] - 118, 2.32), wyh), (8, (FL[0] + 98, FL[1] - 118, 2.38))])
    d = sum(a * math.exp(-9 * (t - t0)) * (t > t0) for t0, a in ((WBITA, 9), (TAS1, 4), (TAS2, 4), *((p, 4) for p in POP)))
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def polowa(t):
    """Obligacja z banku przypięta do mapy, bohater zrywa ją i odsłania Amerykę Południową · nowe flagi wyskakują jedna po drugiej, on odskakuje przed Brazylią ·
    przebiega na drabinkę, wbija flagę Poyais, drzewiec pęka, dwa kawałki taśmy · flaga i tak opada krzywo · zerka na nas · zbliżenie na krzywą flagę."""
    import tlum as T
    import u_stoisko as ST
    kam = kam_polowa(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((92, 130, 150), 23)
    klad(can, sciana(), 400, 1140, kam, 0.7)
    klad(can, podloga(), 440, 908, kam, 0.96)
    klad(can, mapa_pd(), PMX, PMY, kam, 1, sum(drga(t, p, 0.3, 5, 6) for p in POP) + drga(t, WBITA, 0.8, 5, 5), PMS, PMS)
    for i, ((kto, geo), a) in enumerate(zip(KRAJE, POP)):
        if t < a:
            continue
        x, y = nap(*geo)
        q = back(pr(t, a, 0.20), 2.6)
        for j in range(6):  # strzępy papieru przy przebiciu
            u = pr(t, a, 0.45)
            if u < 1:
                r_ = 0.5 + j * 1.05
                klad(can, strzep(j % 2), x + 130 * u * math.cos(r_), y - 40 * u + 90 * u * math.sin(r_) + 260 * u * u, kam, 1.04, 400 * u + 50 * j, 0.32, 0.32)
        klad(can, flaga_k(kto), x, y, kam, 1.0, drga(t, a, 20, 4, 4) + 3 * math.sin(t * 5 + i), 0.66 * q, 0.66 * q)
        k = back(pr(t, a + 0.08, 0.16), 2)
        if k > 0:
            klad(can, RZ.tabliczka(kto, 26), x + (-92, -62, -66, 84, 60)[i], y + (-34, -30, -34, -26, -4)[i], kam, 1.0, drga(t, a + 0.1, 8, 4, 4), k * 0.80, k * 0.80)
    # flaga Poyais w mapie: pęka, taśma, opada
    if t >= WBITA:
        kl = -24 * (1 - pr(t, WBITA + 0.12, 0.10)) + 46 * pr(t, WBITA + 0.12, 0.12) * (1 - back(pr(t, TAS1 - 0.06, 0.10), 1.6)) + 18 * back(pr(t, OPADA, 0.20), 2) + drga(t, OPADA + 0.2, 8, 3, 3)
        klad(can, D.lisc(1), FL[0] - 26, FL[1] + 16, kam, 1.0, 150 + 5 * math.sin(t * 3), 0.40 * back(pr(t, 6.2, 0.24), 2) or 0.001, 0.40)
        ST.krzywa_flaga(can, kam, FL[0], FL[1] + 10, -6 + drga(t, WBITA, 9, 5, 5) + 2 * math.sin(t * 2.6), 0.62, 1.0, kl, (t > TAS1) + (t > TAS2))
    klad(can, drabina(), DRX, 976, kam, 1.0, 1.2 * drga(t, DRAB + 0.62, 1, 5, 5), 1.0, 0.98)
    bohater_po(can, t, v, kam)
    # obligacja: przypięta, zerwana, leci
    if t < ZERWIE + 0.7:
        u = max(0, t - ZERWIE)
        klad(can, T.obligacja(), OBLX - 900 * u, OBLY + 4 - 520 * u + 2600 * u * u, kam, 1.02, 1.2 * math.sin(t * 3) + 340 * u, 0.56, 0.56)
        if t < ZERWIE:
            klad(can, pinezka(), OBLX, OBLY - 74, kam, 1.03, 0, 1, 1)
    klad(can, sloik(), 1130, 990, kam, 1.02, 0.6 * math.sin(t * 2), 0.8, 0.8)
    winieta(can, (10, 20, 34), 140)
    im = koniec(can, kam)
    return M.smuga(im, kam_polowa(t - 1 / 24), kam) if t > 0.05 else im


@RY
def pinezka():
    im = kawalek(46, 46, RZ.elipsa_(23, 23, 14, 14), (196, 52, 46), 291, "gladki", edge=3)
    RZ.kr(im, [((16, 18), (22, 14))], (255, 236, 220), 0.9, 4)
    return zrob(im, (23, 23), 1.0, kontur=2.4)[0]


def bohater_po(can, t, v, kam):
    import u_stoisko as ST
    s = 0.56
    hx0 = OBLX + 190
    x = tor(t, [(0, hx0), (POP[4] + 0.02, hx0), (POP[4] + 0.34, hx0 + 60, wyh), (3.30, hx0 + 60), (DRAB + 0.42, DRX + 130, lambda u: u), (DRAB + 0.70, DRX, lambda u: u), (9, DRX)])
    zie = 972 - tor(t, [(DRAB + 0.42, 0), (DRAB + 0.70, 222, lambda u: u), (9, 222)])
    p = dict(s=s, kap=True, sq=0.008 * math.sin(t * 3))
    wz, mina = (-6, 0), "neutral"
    if t < POP[0] - 0.1:  # zrywa obligację
        k = pr(t, ZERWIE - 0.06, 0.12)
        p["skok"] = 124 * math.sin(math.pi * pr(t, ZERWIE - 0.22, 0.42))
        p["kuc"] = 26 * math.sin(math.pi * pr(t, 0.12, 0.2))
        cel = (lerp(OBLX + 70, OBLX + 20, k), lerp(OBLY + 84, OBLY + 96, k)) if ZERWIE - 0.10 < t < ZERWIE + 0.06 else None
        if cel:
            p["L"] = (cel,)
        elif t < ZERWIE:
            b = pr(t, ZERWIE - 0.24, 0.14)
            p["wL"] = tor(b, [(0, (-128, 24)), (0.5, (-262, -190)), (1, (-206, -520))])
        else:
            b = pr(t, ZERWIE + 0.06, 0.2)
            p.update(wL=(-236, lerp(-420, -300, b)), dL="otwarta")
            mina = "radosc"
        p["lean"] = -8 * (1 - k) + 5 * k
    elif t < POP[4]:  # patrzy, jak wyskakują, wskazuje kolejne
        i = sum(t >= a for a in POP) - 1
        a = POP[max(0, i)]
        mina = "zdziwienie" if t < a + 0.2 and i >= 0 else "radosc"
        wz = (-6, 4)
        p.update(wL=(-250, -280 + 30 * i + 20 * drga(t, a, 1, 5, 5)), dL="otwarta", skok=24 * math.sin(math.pi * pr(t, a, 0.2)), lean=-4)
    elif t < 3.30:  # Brazylia wyskakuje mu pod łokciem
        u = pr(t, POP[4], 0.34)
        mina = "zdziwienie" if t < POP[4] + 0.4 else "radosc"
        m_ = math.sin(math.pi * u)
        p.update(skok=130 * m_, wP=(206, -430), wL=(-206, -430), dP="otwarta", dL="otwarta", stopy=((-40 - 60 * m_, 40 * m_), (40 + 60 * m_, 60 * m_)), lean=9 * m_)
        if u >= 1:
            p["skok"] = 22 * abs(math.sin(t * 9))
    elif t < DRAB + 0.70:  # biegnie na drabinkę z flagą
        p.update(kier=-1, chod=(t - 3.30) * 3.1, dlk=108, wys=78, lean=-9)
        p["wP"] = (188, -420)
    elif t < WBITA + 0.06:
        k = wej(pr(t, WBITA - 0.12, 0.12))
        a, b = tor(t, [(DRAB + 0.70, (196, -430)), (WBITA - 0.12, (190, -520)), (9, (190, -520))])
        cel = (x + a * s, zie - (M.BIODRO - 4) * s + b * s)
        p["P"] = ((lerp(cel[0], FL[0] - 6, k), lerp(cel[1], FL[1] - 30, k)),)
        p.update(lean=tor(t, [(DRAB + 0.7, -4), (WBITA - 0.12, -8), (WBITA, 13, wej), (9, 13)]), wz=(6, -3), skok=30 * math.sin(math.pi * pr(t, WBITA - 0.24, 0.26)))
        wz = (6, -2)
    else:  # taśma, taśma, krok w tył, spojrzenie
        kl = (pr(t, TAS1 - 0.10, 0.10) if t < TAS1 + 0.14 else pr(t, TAS2 - 0.10, 0.10)) * (1 - pr(t, TAS2 + 0.10, 0.16))
        baz = (x + 206 * s, zie - (M.BIODRO - 4) * s - 330 * s)
        kc = 1 if t < WBITA + 0.24 else kl
        if t < TAS2 + 0.28:
            p["P"] = ((lerp(baz[0], FL[0] - 8, kc), lerp(baz[1], FL[1] - 46, kc)),)
            p["dP"] = "otwarta" if t > WBITA + 0.24 else "piesc"
        p["lean"] = tor(t, [(WBITA, 13), (TAS2 + 0.1, 11), (TAS2 + 0.34, -4, wyh), (9, -2)])
        mina = "zdziwienie" if t < TAS1 - 0.1 else "radosc" if TAS2 + 0.14 < t < OPADA + 0.1 else "neutral"
        wz = (6, -2) if t < OPADA + 0.44 else (0.01, 0)
        if TAS2 + 0.28 <= t < OPADA + 0.06:
            p.update(wP=(236, -300), wL=(-236, -300), dP="otwarta", dL="otwarta")
        p["mrug"] = mina == "neutral" and mrugniecie(t, OPADA + 0.42, OPADA + 0.92)
        p["grot"] = tor(t, [(OPADA, 0), (OPADA + 0.1, 8, wyh), (OPADA + 0.42, 8), (OPADA + 0.52, -2, wyh), (9, -2)])
    p.update(wz=wz, mina=mina)
    p["grot"] = p.get("grot", 0) + szum(t, 3, 1.1)

    def rzeczy(c, info):
        import tlum as T
        T.na_glowie(c, kam, info, s, rot=p.get("lean", 0) + p["grot"], sk=0.92)
        if 3.30 < t < WBITA:
            d = info["rece"]["P"]["dlon"]
            klad(c, RZ.flaga(), d[0], d[1] + 40, kam, 1.0, -8 + 6 * math.sin(t * 12) if t < WBITA - 0.12 else -6, 0.62, 0.62)
        elif WBITA + 0.24 < t < TAS2:
            d = info["rece"]["P"]["dlon"]
            klad(c, ST.tasma(), d[0] + 12, d[1] - 6, kam, 1.0, 12, 0.6, 0.6)
    M.cialo(can, t, v, kam, x, zie, p, rzeczy)
    M.kurzy(can, t, POP[4] + 0.34, hx0 + 60, 978, kam, 0.7)


def dz_polowa(S_):
    from dzwieki import dzwon, papier, pop, skrzyp, stuk, swist, ton
    S_.dodaj(papier(0.3), ZERWIE - 0.02, 0.6, OBLX)
    S_.dodaj(swist(0.22), ZERWIE - 0.14, 0.34, 600)
    for i, a in enumerate(POP):
        S_.dodaj(papier(0.12), a, 0.4, 500)
        S_.dodaj(pop(330 + 60 * i), a, 0.5, 500)
        S_.dodaj(dzwon((659, 784, 880, 988, 1175)[i], 0.7, 6), a + 0.04, 0.13, 500)
    S_.dodaj(stuk(200, 0.12), POP[4] + 0.34, 0.35, 900)
    S_.dodaj(swist(0.26), POP[4] + 0.12, 0.3)
    for j in range(5):
        S_.dodaj(stuk(280 + 30 * (j % 2), 0.05), 3.36 + 0.13 * j, 0.24, 800 - 100 * j)
    for j in range(3):
        S_.dodaj(stuk(360 + 40 * j, 0.07), DRAB + 0.46 + 0.08 * j, 0.34, DRX)
    S_.dodaj(stuk(180, 0.18), WBITA, 0.8, FL[0])
    S_.dodaj(stuk(900, 0.05), WBITA + 0.12, 0.5, FL[0])
    S_.dodaj(skrzyp(420, 0.16), WBITA + 0.14, 0.2, FL[0])
    for a in (TAS1, TAS2):
        S_.dodaj(papier(0.16), a - 0.08, 0.4, FL[0])
        S_.dodaj(stuk(320, 0.06), a, 0.4, FL[0])
    S_.dodaj(skrzyp(330, 0.3), OPADA, 0.24, FL[0])
    S_.dodaj(ton(520, 300, 0.4, 4, 0.02), OPADA + 0.04, 0.08, FL[0])
    S_.dodaj(pop(260), 6.2, 0.16, FL[0])
    S_.dodaj(swist(0.22), KONIEC_ - 0.24, 0.24)


# ---------- flota ----------
# słowa lektora: But five more 0,0–0,4 · ships 0,7 · on their way 1,9–2,3 · The navy 2,9–3,4 · has to stop them 3,8–4,9
DOLYCH, OKRET, ZNAK, ZAWR = 0.10, 2.70, 4.30, 4.95
TRASA = [GEO(*p) for p in ((-9, 47.5), (-22, 42), (-38, 35), (-52, 28.5), (-64, 23.5), (-71, 20.6), (-76.5, 18.2), (-81, 16.4), (-84, 14.8))]


def szlak(u):
    """Punkt trasy Londyn → dziura, u 0–1."""
    q = [0.0]
    for a, b in zip(TRASA, TRASA[1:]):
        q.append(q[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    u = clamp(u) * q[-1]
    for i in range(len(q) - 1):
        if u <= q[i + 1]:
            k = (u - q[i]) / (q[i + 1] - q[i])
            return na((lerp(TRASA[i][0], TRASA[i + 1][0], k), lerp(TRASA[i][1], TRASA[i + 1][1], k)))
    return na(TRASA[-1])


KOL_ = [0.70, 0.575, 0.45, 0.325, 0.20]  # gdzie stanie który statek, pierwszy najbliżej dziury


def flota_u(i, t):
    """Gdzie na trasie jest statek i: płyną, zatrzymują się jeden za drugim, zawracają."""
    st = ZNAK + 0.06 + 0.14 * i
    if t < st:
        return KOL_[i] - 0.052 * (st - t) - 0.012 * (st - t) * (i == 0) * 0
    z = ZAWR + 0.10 * (4 - i)
    return KOL_[i] + 0.008 * (1 - math.exp(-3 * (t - st))) - (0.060 * (t - z) ** 1.5 if t > z else 0)


@RY
def szlak_s():
    """Kropkowana trasa na mapie. Kotwica jak mapy: lewy górny róg."""
    from wspolne import Spr
    im = Image.new("RGBA", (px(1160), px(830)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for j in range(46):
        x, y = szlak(j / 45)
        x, y = (x - MX) / MS, (y - MY) / MS
        d.ellipse([px(x - 3.4), px(y - 3.4), px(x + 3.4), px(y + 3.4)], fill=(150, 52, 44, 235))
    return Spr(im, px(1000) / 1000, 0, 0)


@RY
def proporzec(kol):
    """Trójkątna flaga sygnałowa na drzewcu. Kotwica: dół drzewca."""
    im = kawalek(120, 170, pr_(14, 6, 22, 164), (110, 76, 50), 301, "gladki", edge=1)
    im = klej(im, kawalek(120, 170, krzywa([(20, 14), (60, 26), (112, 44), (60, 62), (20, 78)], 3), kol, 302, edge=3))
    return zrob(im, (18, 164), 1.0, kontur=2.6)[0]


_kf = szlak(flota_u(4, 6.76))
KON_FL = (_kf[0] + 10, _kf[1] - 71, 2.62)


def kam_flota(t):
    p0 = M.wprost((na(GEO(-44, 33))[0], na(GEO(-34, 45))[1] + 88, 2.6), (560, 560, 1.12))  # grzbiet fali na tej samej wysokości kadru co na plaży
    dz = na(GEO(-73, 20))
    x, y, z = M.kam_tor(t, [(0, p0), (0.25, p0), (1.7, (560, 560, 1.12), ease), (OKRET, (490, 540, 1.30)), (OKRET + 1.3, (dz[0] + 60, dz[1] + 6, 2.05), ease), (ZAWR, (dz[0] + 84, dz[1] - 6, 2.34)), (6.8, KON_FL, ease)])  # za ostatnim statkiem do Londynu
    return Kamera(x, y, z)


def flota(t):
    """Fala z plaży jest już falą na mapie · odjazd: pięć papierowych statków płynie po kropkach z Londynu w stronę dziury · od dziury wypływa okręt, staje im w poprzek i podnosi czerwony proporzec · statki zatrzymują się jeden za drugim i zawracają."""
    kam = kam_flota(t)
    can = plotno((92, 130, 150), 23)
    klad(can, sciana(), 400, 1140, kam, 0.7)
    klad(can, podloga(), 240, 908, kam, 0.96)
    klad(can, D.dzungla(), PX, PY, kam, 0.95, 1.0 * math.sin(t * 1.3), 0.74, 0.70)
    klad(can, mapa_am(True), MX, MY, kam, 1, 0, MS, MS)
    klad(can, szlak_s(), MX, MY, kam, 1, 0, MS, MS)
    # morze z papieru na otwartym Atlantyku, statki między falami
    pasy = [(-34, 45, 0), (-37, 38.5, 1), (-41, 32, 0), (-45, 25.5, 1), (-49, 19, 0)]
    st = []
    for i in range(5):
        u = flota_u(i, t)
        x, y = szlak(u)
        z = ZAWR + 0.10 * (4 - i)
        o = math.cos(math.pi * ease(pr(t, z - 0.15, 0.45)))
        st.append((y, i, x, o if abs(o) > 0.06 else 0.06))
    rys = [(na(GEO(a, b))[1], "f", na(GEO(a, b))[0], v) for a, b, v in pasy] + [(y + 4, "s", x, (i, o)) for y, i, x, o in st]
    ok = ease(pr(t, OKRET, 1.35))
    a, b = na(GEO(-81.5, 15.6)), na(GEO(-74.6, 18.9))
    ox, oy = lerp(a[0], b[0], ok), lerp(a[1], b[1], ok)
    if t > OKRET:
        rys.append((oy + 4, "o", ox, None))
    for y, co, x, d in sorted(rys, key=lambda r: r[0]):
        if co == "f":
            q = ease(pr(t, DOLYCH, 0.9))
            klad(can, RZ.fala(d, (112, 172, 188), True), x + 15 * math.sin(t * 1.3 + y), y + 3 * math.sin(t * 1.9 + y), kam, 1.0, 0, 0.17 * lerp(4.4, 1, q), lerp(0.36, 0.15, q))
        elif co == "s":
            i, o = d
            wst = back(pr(t, 0.10 + 0.11 * i, 0.30), 1.8)  # wynurzają się zza fal na „five more ships”
            if wst <= 0:
                continue
            klad(can, RZ.statek(i % 2), x, y + 1.6 * math.sin(t * 2 + i), kam, 1.0, 1.6 * math.sin(t * 1.6 + 1.3 * i), -0.118 * o, 0.118 * wst)
        else:
            s = 0.150 * min(1, 0.3 + ok * 2)
            klad(can, RZ.odcien(RZ.statek(1), (0.86, 0.90, 1.0)), x, y + 1.4 * math.sin(t * 1.8), kam, 1.0, 1.2 * math.sin(t * 1.5), s, s)
            f = back(pr(t, ZNAK, 0.34), 1.6)
            if f > 0:
                klad(can, proporzec((206, 52, 46)), x + 4, y - 84, kam, 1.0, 3 * math.sin(t * 6), 0.42, 0.42 * f)
    winieta(can, (20, 34, 44), 140)
    im = koniec(can, kam)
    return M.smuga(im, kam_flota(t - 1 / 24), kam) if t > 0.05 else im


def dz_flota(S_):
    from dzwieki import dzwon, fale, papier
    S_.dodaj(fale(S_.T), 0, 0.24)
    for a in (OKRET + 0.9, ZNAK):
        S_.dodaj(dzwon(620, 1.1), a, 0.10, 300)
    for i in range(5):
        S_.dodaj(papier(0.14), ZAWR + 0.10 * i, 0.10, 300 + 90 * i)


UJECIA = {"flota": (flota, dz_flota), "pytanie": (pytanie, dz_pytanie), "polowa": (polowa, dz_polowa)}
