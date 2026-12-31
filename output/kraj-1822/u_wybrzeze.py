"""Miejsce „wybrzeze”: Wybrzeże Moskitów w dzień, zieleń i ochra (krol, dzungla)."""
import math

import ludzie as LD
import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
from PIL import Image, ImageDraw
from rysunki_kraj import ATRAMENT, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px, wytnij
from wspolne import Kamera, arkusz, back, bohater, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, wej, winieta, wklej, wyh, zrob

RY = arkusz()


@RY
def palma(v):
    """Palma. Kotwica: środek dołu pnia."""
    w, h, cx = 620, 900, 310
    im = nowy(w, h)
    q = [(cx - 20, 894), (cx - 6 + 30 * v, 560), (cx + 26 - 40 * v, 250), (cx + 48 - 40 * v, 250), (cx + 24 + 30 * v, 560), (cx + 24, 894)]
    im = klej(im, kawalek(w, h, krzywa(q, 7), (164, 118, 70), 11 + v, edge=4))
    for j in range(22):
        y = 280 + j * 27
        x = cx + 36 - 40 * v + (y - 250) / 640 * (-36 + 40 * v) + 14 * math.sin((y - 250) / 640 * 3.1) * (2 * v - 0.6)
        RZ.kr(im, [((x - 17, y + 6), (x + 16, y - 3))], (96, 62, 38), 0.7, 3)
    ox, oy = cx + 36 - 40 * v, 252
    for j, a in enumerate((-172, -8, -148, -32, 160, 20, -120, -62, -92)):
        r = math.radians(a)
        dl, op = 250, 90 + 30 * (abs(math.cos(r)))
        g, d = [], []
        for u in range(0, 9):
            k = u / 8
            x, y = ox + dl * k * math.cos(r), oy + dl * k * math.sin(r) * 0.72 + op * k * k
            sz = 34 * math.sin(math.pi * min(1, k * 0.86 + 0.12))
            g.append((x, y - sz * 0.6))
            d.append((x, y + sz))
        zab = []
        for u, (x, y) in enumerate(d[::-1]):
            zab += [(x, y), (x + 9 * math.copysign(1, math.cos(r)), y - 14)]
        im = klej(im, kawalek(w, h, g + zab, ((70, 142, 78), (92, 164, 84), (52, 118, 70))[j % 3], 13 + j, "gladki", edge=3), 0.35)
        RZ.kr(im, [((g[u][0], (g[u][1] + d[u][1]) / 2 - 6), (g[u + 1][0], (g[u + 1][1] + d[u + 1][1]) / 2 - 6)) for u in range(8)], (34, 82, 52), 0.7, 3)
    for z in (-14, 12, 0):
        im = klej(im, kawalek(w, h, RZ.elipsa_(ox + z, oy + 20 + abs(z) * 0.4, 15, 17), (126, 82, 48), 31 + z + 14, "gladki", edge=2))
    return zrob(im, (cx, 890), 1.0, kontur=2.6)[0]


@RY
def slonce():
    im = nowy(320, 320)
    q = []
    for j in range(32):
        r = 150 if j % 2 else 116
        q.append((160 + r * math.cos(j * math.pi / 16), 160 + r * math.sin(j * math.pi / 16)))
    im = klej(im, kawalek(320, 320, q, (240, 190, 88), 41, "gladki", edge=3))
    im = klej(im, kawalek(320, 320, RZ.elipsa_(160, 160, 94, 94), (252, 220, 130), 42, "gladki", edge=3))
    return zrob(im, (160, 160), 1.0, kontur=2.2)[0]


@RY
def stol():
    """Stół z desek na całą szerokość pierwszego planu. Kotwica: środek tylnej krawędzi blatu."""
    w, h = 1500, 260
    im = kawalek(w, h, pr_(6, 60, w - 6, h + 6), (128, 88, 54), 51, edge=4)
    hat(im, 20, 80, 98, 15, 0, 6, 26, (70, 44, 28), 0.45, 1.8)
    im = klej(im, kawalek(w, h, [(24, 6), (w - 24, 6), (w - 4, 66), (4, 66)], (186, 136, 82), 52, edge=4))
    RZ.kr(im, [((60 + j * 140, 26 + (j % 2) * 16), (170 + j * 140, 28 + (j % 2) * 16)) for j in range(10)], (112, 74, 44), 0.6, 2)
    return zrob(im, (w / 2, 10), 1.0, kontur=2.8)[0]


@RY
def dokument(dziura=0, gotowy=False):
    """Nadanie ziemi: 8,000,000 ACRES; dziura = ile dziur od komarów; gotowy = z podpisem i pieczęcią króla. Kotwica: środek."""
    w, h, cx = 420, 380, 210
    im = kawalek(w, h, krzywa([(10, 14), (210, 8), (410, 14), (404, 190), (410, 368), (210, 372), (10, 366), (16, 190)], 5), (250, 240, 210), 61, "gladki", edge=5)
    napis(im, "8,000,000", cx, 62, 70, ATRAMENT)
    napis(im, "ACRES", cx, 122, 50, ATRAMENT)
    RZ.kr(im, [((50, 162 + j * 20), (370 - 70 * (j == 4), 162 + j * 20)) for j in range(6)], ATRAMENT, 0.55, 3)
    RZ.kr(im, [((210, 316), (374, 316))], ATRAMENT, 0.8, 2.6)
    if gotowy:
        for sp, x0, y0, sk in ((podpis(), cx, 302, 0.90), (RZ.pieczec(120), cx - 46, 236, 1.12)):
            k_ = sk * px(1000) / 1000 / sp.ppu
            m_ = sp.im.convert("RGBA").resize((max(1, round(sp.im.size[0] * k_)), max(1, round(sp.im.size[1] * k_))), Image.LANCZOS)
            w_ = Image.new("RGBA", im.size, (0, 0, 0, 0))
            w_.paste(m_, (round(px(x0) - sp.ax * k_), round(px(y0) - sp.ay * k_)))
            im.alpha_composite(w_)
    for x0, y0, r0 in ((128, 226, 1.0), (300, 96, 0.8), (276, 262, 1.1), (92, 100, 0.8), (196, 176, 0.9), (348, 190, 0.8))[:int(dziura)]:
        wytnij(im, [(x0 + r0 * (34 if j % 2 else 21) * math.cos(j * 0.62), y0 + r0 * (34 if j % 2 else 21) * math.sin(j * 0.62)) for j in range(10)])
    return zrob(im, (cx, 190), 1.0, kontur=2.8)[0]


@RY
def podpis():
    """Podpis króla atramentem (odsłaniany od lewej). Kotwica: lewy środek."""
    im = nowy(190, 70)
    q = [(8, 44), (24, 14), (34, 48), (44, 26), (58, 46), (70, 28), (82, 46), (98, 16), (104, 50), (122, 30), (134, 46), (150, 24), (176, 40)]
    ImageDraw.Draw(im).line([(px(x), px(y)) for x, y in krzywa(q, 6)[:-6]], fill=(40, 44, 96, 255), width=px(6), joint="curve")
    return zrob(im, (8, 40), 1.0, kontur=0, cien_=False)[0]


@RY
def pioro():
    """Gęsie pióro. Kotwica: stalówka na dole."""
    im = kawalek(110, 240, krzywa([(14, 232), (30, 170), (44, 90), (74, 20), (98, 8), (92, 60), (70, 130), (42, 180)], 6), (246, 242, 230), 71, "gladki", edge=3)
    RZ.kr(im, [((14, 232), (90, 20))] + [((34 + j * 6, 176 - j * 19), (52 + j * 6, 170 - j * 19)) for j in range(8)], (120, 104, 84), 0.8, 2.4)
    return zrob(im, (14, 232), 1.0, kontur=2.4)[0]


@RY
def beczka():
    """Beczka rumu. Kotwica: środek dołu."""
    w, h = 230, 270
    im = kawalek(w, h, krzywa([(40, 14), (190, 14), (218, 134), (190, 256), (40, 256), (12, 134)], 7), (160, 100, 56), 81, edge=5)
    RZ.kr(im, [((x, 18), (115 + (x - 115) * 1.26, 134)) for x in (70, 100, 130, 160)] + [((115 + (x - 115) * 1.26, 134), (x, 252)) for x in (70, 100, 130, 160)], (90, 54, 32), 0.7, 3)
    for y, d in ((40, 88), (200, 92)):
        im = klej(im, kawalek(w, h, krzywa([(115 - d, y), (115, y + 8), (115 + d, y), (115 + d + 4, y + 22), (115, y + 30), (115 - d - 4, y + 22)], 5), (92, 96, 104), 82 + y, "gladki", edge=3))
    im = klej(im, kawalek(w, h, pr_(50, 96, 180, 172), (244, 232, 200), 85, "gladki", edge=3))
    napis(im, "RUM", 115, 135, 62, (150, 44, 38))
    return zrob(im, (115, 254), 1.0, kontur=2.8)[0]


@RY
def naszyjnik():
    """Naszyjnik ze szkiełek. Kotwica: góra środka."""
    im = nowy(190, 190)
    for j in range(13):
        a = math.pi * (0.06 + 0.88 * j / 12)
        x, y = 95 - 76 * math.cos(a), 12 + 128 * math.sin(a)
        r = 9 + 5 * math.sin(math.pi * j / 12)
        im = klej(im, kawalek(190, 190, RZ.elipsa_(x, y, r, r), ((210, 60, 70), (70, 170, 190), (240, 196, 80))[j % 3], 91 + j, "gladki", edge=2), 0.3)
    im = klej(im, kawalek(190, 190, [(95, 130), (114, 150), (95, 182), (76, 150)], (92, 200, 140), 99, "gladki", edge=2))
    return zrob(im, (95, 10), 1.0, kontur=2.4)[0]


@RY
def kokos():
    im = kawalek(90, 90, RZ.elipsa_(45, 45, 32, 34), (126, 82, 48), 131, edge=4)
    for x, y in ((38, 34), (52, 33), (45, 46)):
        ImageDraw.Draw(im).ellipse([px(x - 4), px(y - 4), px(x + 4), px(y + 4)], fill=(60, 36, 24, 255))
    return zrob(im, (45, 45), 1.0, kontur=2.6)[0]


@RY
def dno():
    """Beczka toczona po ziemi, widziana od dna. Kotwica: środek."""
    c = 110
    im = kawalek(220, 220, RZ.elipsa_(c, c, 96, 96), (92, 96, 104), 141, "gladki", edge=4)
    im = klej(im, kawalek(220, 220, RZ.elipsa_(c, c, 82, 82), (172, 112, 64), 142, edge=3))
    RZ.kr(im, [((c + x, c - math.sqrt(max(0, 80 ** 2 - x * x))), (c + x, c + math.sqrt(max(0, 80 ** 2 - x * x)))) for x in (-52, -26, 0, 26, 52)], (90, 54, 32), 0.8, 3)
    im = klej(im, kawalek(220, 220, pr_(48, 80, 172, 142), (244, 232, 200), 143, "gladki", edge=3))
    napis(im, "RUM", c, c + 1, 54, (150, 44, 38))
    return zrob(im, (c, c), 1.0, kontur=2.8)[0]


def brzeg(can, t, kam, wsch=None):
    """Tło: niebo, słońce, morze, piasek, palmy; wsch = chwila, od której plan wyskakuje z piasku po kolei."""
    up = lambda od, d=0.30: 1.0 if wsch is None else back(pr(t, wsch + od, d), 2.2)
    klad(can, slonce(), 930, 300 + 330 * (1 - up(0.10)), kam, 0.25, t * 4)
    for z in (1, 0):
        klad(can, RZ.fala(z, (108, 176, 160)), 400 + 20 * math.sin(t * 1.1 + z * 2), 600 + 26 * (1 - z) + 3 * math.sin(t * 1.7 + z), kam, 0.45, 0, 1.2, 0.9)
    klad(can, RZ.bruk_piasek(), 400, 672, kam, 0.8, 0, 1.15)
    for i, (x, s, v) in enumerate(((-330, 0.92, 0), (330, 0.72, 1), (1150, 1.0, 1), (-640, 0.8, 1), (1420, 0.8, 0))):
        q = up((0.0, 0.16, 0.08, 0.0, 0.2)[i])
        if q > 0.02:
            klad(can, palma(v), x, 850, kam, 0.8, 1.4 * math.sin(t * 1.2 + i * 1.9) + (0 if wsch is None else drga(t, wsch + 0.3 + 0.05 * i, 5, 2.4, 3)), s, s * q)


# ---------- krol ----------
# słowa lektora: paper 1,1 · Mosquito Coast 2,3 · king signed 3,4–3,8 · eight million acres 4,6–5,4 · rum 6,5 · jewellery 7,3
HAM, ROZW, PLAZA, MIEJ, KOK, WCHODZI, PODP, PIEC, TOCZY, STOPB, NASZ, IDZIE_, SAM = 0.50, 0.70, 1.44, 2.22, 2.66, 2.92, 3.76, 4.70, 5.60, 6.26, 6.92, 7.72, 8.10
S, ZIE, HX, KX = 0.64, 962, 330, 632
DS = 0.66  # skala dokumentu


def kam_krol(t):
    x, y, z = M.kam_tor(t, [(0, (120, 630, 1.26)), (HAM, (320, 630, 1.34)), (PLAZA, (330, 626, 1.42)), (PLAZA + 0.26, (400, 590, 0.98), wyh), (WCHODZI, (404, 590, 1.0)), (PODP - 0.06, (450, 604, 1.06)), (PODP + 0.12, (470, 642, 1.42), wyh), (PIEC - 0.10, (468, 642, 1.46)),
                      (PIEC + 0.04, (460, 634, 1.36), wyh), (PIEC + 0.6, (464, 630, 1.34)), (TOCZY - 0.05, (460, 626, 1.30)), (TOCZY + 0.18, (440, 590, 1.04), wyh), (NASZ - 0.05, (450, 590, 1.06)), (NASZ + 0.32, (510, 600, 1.28), wyh), (IDZIE_, (514, 602, 1.30)),
                      (IDZIE_ + 0.22, (520, 610, 1.10), wyh), (SAM + 0.10, (480, 610, 1.12)), (SAM + 0.30, (340, 634, 1.46), wyh), (9.2, (340, 634, 1.54))])
    d = 13 * math.exp(-8 * (t - PIEC)) * (t > PIEC) + 5 * math.exp(-10 * (t - KOK)) * (t > KOK) + 6 * math.exp(-9 * (t - PLAZA - 0.24)) * (t > PLAZA + 0.24)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 70), M.SPOKOJ * d * math.cos(t * 59))


def krol(t):
    """Bohater wbiega z rulonem, hamuje, rozwija nadanie · odjazd: z piasku wyskakują palmy i słońce, spada MOSQUITO COAST, kokos trafia go w głowę · wchodzi król z piórem i podpisuje papier trzymany przez bohatera ·
    spada pieczęć większa od tekstu i wgniata bohatera w piasek · toczy się beczka rumu, bohater przez nią skacze, król zatrzymuje ją dłonią · leci naszyjnik i ląduje królowi na szyi, promienie ·
    król odchodzi zadowolony, tocząc beczkę: to on zrobił lepszy interes · bohater zostaje z papierem, komar siada na pieczęci."""
    kam = kam_krol(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((226, 214, 160), 41)
    brzeg(can, t, kam, PLAZA)
    klad(can, RZ.bruk_piasek(), 400, 868, kam, 1.0, 0, 1.2, 0.9)
    if NASZ + 0.30 < t < IDZIE_ + 0.2:
        q = back(pr(t, NASZ + 0.30, 0.18), 1.6) * (1 - pr(t, IDZIE_, 0.2))
        klad(can, M.promienie((252, 236, 170)), KX, 640, kam, 1, t * 20, 0.8 * q, 0.8 * q)
    podp = PODP - 0.22 < t < PIEC + 0.02  # przy podpisie ręka króla jest przed papierem
    if t > WCHODZI and not podp:
        krol_gra(can, t, v, kam)
    if t > TOCZY:  # beczka: toczy się pod bohaterem, staje przy królu, odjeżdża z nim
        bx = tor(t, [(TOCZY, -480), (STOPB, KX - 118, lambda q: q), (STOPB + 0.12, KX - 108, wyh), (IDZIE_, KX - 108), (9.2, KX + 720, lambda q: q)])
        if t > IDZIE_:
            bx = king_x(t) + 96
        klad(can, dno(), bx, ZIE - 76 - 26 * abs(math.sin((t - TOCZY) * 7)) * (t < STOPB), kam, 1.03, (bx + 480) * 0.72, 0.84, 0.84)
        M.kurzy(can, t, STOPB, KX - 110, ZIE + 4, kam, 0.6)
    bohater_krol(can, t, v, kam)
    if podp:
        krol_gra(can, t, v, kam)
    if t > MIEJ and t < 4.0:
        y = tor(t, [(MIEJ, -60), (MIEJ + 0.20, 214, wej), (MIEJ + 0.44, 196, back), (3.5, 196), (3.8, -140, wej)]) + drga(t, MIEJ + 0.20, 12, 3, 5)
        for z in (-1, 1):
            sznur(can, kam, (640 + z * 170, -40), (640 + z * 170, y + 12))
        klad(can, RZ.tabliczka("MOSQUITO COAST", 54), 640, y, kam, 1.02, 1.2 * math.sin(t * 2) + drga(t, MIEJ + 0.20, 7, 2, 3))
    if KOK - 0.34 < t < KOK + 0.8:  # kokos: spada na głowę, odbija się
        u = t - KOK
        yg = ZIE - (M.BIODRO + 690) * S
        x, y = (HX + 6, yg - 1900 * u * u - 0) if u < 0 else (HX + 6 + 330 * u, yg - 420 * u + 1500 * u * u)
        klad(can, kokos(), x, y, kam, 1.03, 500 * u, 0.9, 0.9)
    if t > NASZ - 0.02 and t < NASZ + 0.30:  # naszyjnik w locie
        u = pr(t, NASZ, 0.30)
        klad(can, naszyjnik(), lerp(HX + 130, KX, u), lerp(ZIE - 610 * S, ZIE - 700 * S, u) - 170 * 4 * u * (1 - u), kam, 1.05, 360 * u, 0.8, 0.8)
    if t > SAM - 0.1:  # komar krąży i siada na pieczęci
        x, y = tor(t, [(SAM - 0.1, (HX + 330, 470)), (SAM + 0.25, (HX + 90, 640)), (SAM + 0.45, (HX - 90, 600)), (SAM + 0.68, (HX - 20, 744), wyh), (9.2, (HX - 20, 744))])
        lec = t < SAM + 0.68
        klad(can, D.komar(int(t * 24) % 2 if lec else 1), x + 5 * math.sin(t * 31) * lec, y + 5 * math.cos(t * 27) * lec, kam, 1.05, 0, 0.7, 0.7)
    winieta(can, (40, 36, 10), 110)
    im = koniec(can, kam)
    return M.smuga(im, kam_krol(t - 1 / 24), kam) if t > 0.05 else im


king_x = lambda t: tor(t, [(WCHODZI, 1330), (PODP - 0.12, 566, lambda u: u), (PIEC - 0.02, 566), (PIEC + 0.18, KX, wyh), (IDZIE_, KX), (IDZIE_ + 1.5, KX + 900, lambda u: u ** 1.15)])


def krol_gra(can, t, v, kam):
    x = king_x(t)
    idz = t < PODP - 0.12 or t > IDZIE_ + 0.04
    kier = 1 if t > IDZIE_ else -1
    s = 0.66
    kuc = tor(t, [(PODP - 0.12, 0), (PODP + 0.08, 74, wyh), (PIEC - 0.06, 70), (PIEC + 0.1, 0, back), (9, 0)])  # schyla się do podpisu
    pas = ZIE - 4 - (M.BIODRO - 4) * s + kuc
    pis = pr(t, PODP + 0.16, 0.62)
    p = dict(s=s, kuc=kuc, kier=kier, chod=t * 1.9 if idz else None, dlk=96, wys=50, sq=0.008 * math.sin(t * 2.4), dP="piesc", dL="piesc")
    p["wz"] = -1 if t < NASZ + 0.36 else 0 if t < IDZIE_ + 0.5 else 1
    p["mina"] = "radosc" if PIEC + 0.1 < t < PIEC + 0.7 or NASZ + 0.30 < t < IDZIE_ + 0.8 else "neutral"
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 3.3, 4.6, 6.0)
    p["grot"] = tor(t, [(WCHODZI, 0), (PODP, 7), (PIEC, 6), (PIEC + 0.1, -4, wyh), (STOPB, 6), (NASZ, -5), (NASZ + 0.3, 0), (9, 0)])
    p["lean"] = tor(t, [(PODP - 0.12, 0), (PODP + 0.06, -8, wyh), (PIEC - 0.1, -7), (PIEC + 0.08, 4, wyh), (STOPB - 0.06, 0), (STOPB + 0.06, -7, wyh), (NASZ, -3), (NASZ + 0.32, 4, wyh), (IDZIE_, 0)])
    if PODP - 0.2 < t < PIEC - 0.05:  # podpisuje
        cx, cy = HX + 172 * DS * 0.9, dok_y(t) + 118 * DS
        px_, py_ = lerp(cx - 96, cx + 26, pis) + 5 * math.sin(t * 40) * (0 < pis < 1), cy + 6 * math.sin(t * 34) * (0 < pis < 1)
        k = pr(t, PODP - 0.2, 0.2)
        p["L"] = ((lerp(x - 120 * s, px_ + 18, k), lerp(pas + 24, py_ - 20, k)),)
    elif STOPB - 0.08 < t < NASZ - 0.05:  # zatrzymuje beczkę dłonią
        p["wL"], p["dL"] = (-196, -40), "otwarta"
    elif NASZ + 0.12 < t < IDZIE_:  # łapie naszyjnik: ręce szeroko
        k = back(pr(t, NASZ + 0.12, 0.16), 2)
        p["wP"], p["wL"], p["dP"], p["dL"] = (lerp(140, 236, k), lerp(-100, -330, k)), (lerp(-140, -236, k), lerp(-100, -330, k)), "otwarta", "otwarta"
    elif t > IDZIE_:
        p["wP"], p["dP"] = (206, -120 + 12 * math.sin(t * 12)), "otwarta"

    def ozdoby(c, info):
        if t > NASZ + 0.30:
            klad(c, naszyjnik(), info["szyja"][0], info["szyja"][1] + 26, kam, 1.0, drga(t, NASZ + 0.30, 14, 3, 4) + 3 * math.sin(t * 8) * idz, 0.80, 0.80)
    info = M.cala(can, t, v, kam, "krol", x, ZIE - 4, p, ozdoby)
    if t < PIEC - 0.05:
        d = info["rece"]["L"]["dlon"]
        klad(can, pioro(), d[0] - 14, d[1] + 22, kam, 1.03, 8 + 5 * math.sin(t * 34) * (0 < pis < 1), 0.7, 0.7)


def dok_y(t):
    """Środek dokumentu trzymanego przed sobą; schodzi razem z wgniecionym bohaterem."""
    return ZIE - (M.BIODRO + 34) * S + kuc_k(t) * 0.72


def kuc_k(t):
    return tor(t, [(HAM, 0), (HAM + 0.1, 26), (HAM + 0.3, 0, back), (KOK, 0), (KOK + 0.06, 44, wyh), (KOK + 0.34, 0, back), (PIEC - 0.02, 0), (PIEC + 0.05, 118, wyh), (PIEC + 0.42, 112), (PIEC + 0.68, 0, back), (9, 0)])


def bohater_krol(can, t, v, kam):
    x = tor(t, [(0, -200), (HAM, HX - 14, lambda u: u), (HAM + 0.14, HX, wyh)])
    bieg = t < HAM
    p = dict(s=S, kier=1, chod=t * 2.9 if bieg else None, dlk=108, wys=74, kuc=kuc_k(t), sq=0.008 * math.sin(t * 3) - 0.10 * drga(t, KOK, 1, 4, 7) - 0.15 * math.exp(-5 * (t - PIEC)) * (t > PIEC))
    if HAM <= t < HAM + 0.26:
        k = 1 - pr(t, HAM + 0.14, 0.12)
        p["stopy"], p["bok"], p["but"], p["lean"] = ((-34 + 40 * k, 0), (34 + 60 * k, 0)), True, -14 * k, -13 * k
    if bieg:
        p["lean"] = 9
    if TOCZY + 0.1 < t < TOCZY + 0.52:  # przeskakuje beczkę
        u = pr(t, TOCZY + 0.1, 0.42)
        p["skok"] = 124 * math.sin(math.pi * u)
        p["stopy"] = ((-60 - 40 * math.sin(math.pi * u), 90 * math.sin(math.pi * u)), (60 + 40 * math.sin(math.pi * u), 90 * math.sin(math.pi * u)))
    wz = [(0, (6, 0)), (ROZW, (0, 7)), (1.14, (0.01, 0)), (PLAZA + 0.1, (-6, -4)), (MIEJ, (6, -6)), (KOK, (0, -7)), (WCHODZI + 0.1, (6, 0)), (PODP + 0.1, (5, 6)), (PIEC, (0, 0)), (TOCZY - 0.1, (-7, 2)), (STOPB, (6, 0)), (IDZIE_, (6, 0)), (SAM + 0.26, (0, 7)), (SAM + 0.62, (0.01, 0))]
    p["wz"] = [w for a, w in wz if a <= t][-1]
    p["mina"] = "zdziwienie" if KOK < t < KOK + 0.42 or PIEC < t < PIEC + 0.62 or TOCZY < t < TOCZY + 0.46 else "radosc" if NASZ - 0.1 < t < IDZIE_ - 0.1 else "neutral"
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 0.68, 1.2, 2.1, 3.4, 5.44, SAM + 0.24, 8.86)
    p["grot"] = tor(t, [(0, 0), (KOK, 0), (KOK + 0.05, 9, wyh), (KOK + 0.3, -4), (3.2, 0), (PIEC, 4), (PIEC + 0.06, -9, wyh), (PIEC + 0.6, 0), (SAM + 0.2, 0), (SAM + 0.32, 6), (SAM + 0.62, 0)]) + szum(t, 6, 1.2)
    y = dok_y(t) - p.get("skok", 0)
    roz = back(pr(t, ROZW, 0.20), 2.4)
    pas_ = ZIE - (M.BIODRO - 4) * S + p["kuc"]
    trz = 150 * DS * 1.30
    bok = t > TOCZY + 0.02 and t < SAM + 0.10  # papier w lewej ręce, prawa wolna
    dx, dy, dr = x, y, 1.4 * math.sin(t * 2.4) + drga(t, ROZW + 0.1, 5, 4, 4) + drga(t, PIEC, 9, 5, 5)
    k = ease(pr(t, TOCZY - 0.1, 0.16)) * (1 - ease(pr(t, SAM + 0.04, 0.16)))
    if k > 0:
        dx, dy, dr = lerp(x, x - 250 * S, k), lerp(y, y - 20, k), dr - 12 * k
    if bieg or t < ROZW:
        p["wP"], p["wL"] = (246, -400 + 16 * math.sin(t * 30)), None
        if not bieg:
            q = pr(t, HAM + 0.02, 0.16)
            p["P"], p["wP"] = ((lerp(x + 246 * S, x + trz, q), lerp(pas_ - 400 * S, y - 118 * DS, q)),), None
            p["L"] = ((lerp(x - 230 * S, x - trz, q), lerp(pas_ - 100 * S, y - 118 * DS, q)),)
    elif k < 1:
        p["P"], p["L"] = ((x + trz, dy - 118 * DS),), ((lerp(x - trz, dx - 40, k), lerp(y - 118 * DS, dy - 100 * DS, k)),)
        if k > 0:
            p["P"] = ((lerp(x + trz, x + 128 * S, k), lerp(y - 118 * DS, y + 160 * S, k)),)
    else:
        p["L"] = ((dx - 40, dy - 100 * DS),)
        if t > NASZ - 0.34:  # zamach i rzut naszyjnikiem
            a, b = tor(t, [(NASZ - 0.34, (128, 30)), (NASZ - 0.20, (262, -150)), (NASZ - 0.10, (170, -520), wyh), (NASZ + 0.02, (262, -380), wyh), (NASZ + 0.3, (256, -300)), (NASZ + 0.6, (128, 30)), (IDZIE_ + 0.05, (128, 30)), (IDZIE_ + 0.18, (250, -250)), (IDZIE_ + 0.26, (196, -520), wyh), (SAM, (196, -520))])
            p["wP"] = (a + (24 * math.sin(t * 16) if IDZIE_ + 0.2 < t < SAM else 0), b)
            p["dP"] = "otwarta" if t > NASZ else "piesc"

    def papier_(c, info):
        if t < ROZW - 0.02:  # rulon
            d = info["rece"]["P"]["dlon"]
            klad(c, dokument(), d[0] - 6, d[1] - 10, kam, 1.02, -70 + 120 * pr(t, HAM, 0.18), 0.09, 0.5)
            return
        klad(c, dokument(), dx, dy - 118 * DS + 118 * DS * roz, kam, 1.02, dr, DS, DS * max(0.05, roz))
        pis = pr(t, PODP + 0.16, 0.62)
        r = math.radians(dr)
        o = lambda a, b: (dx + (a * math.cos(r) - b * math.sin(r)) * DS, dy + (a * math.sin(r) + b * math.cos(r)) * DS)
        if pis > 0:
            sp = podpis()
            from wspolne import Spr
            if sp.im.size[0] > 8:
                sp = Spr(sp.im.crop((0, 0, max(2, int(sp.im.size[0] * clamp(0.08 + 0.92 * pis))), sp.im.size[1])), sp.ppu, sp.ax, sp.ay)
            klad_bez_pamieci(c, sp, *o(0, 112), kam, 1.03, 0.90 * DS)
        if t > PIEC - 0.18:  # pieczęć z nieba
            q = wej(pr(t, PIEC - 0.18, 0.18))
            X, Y = o(-46, 46)
            klad(c, RZ.pieczec(120), X, lerp(-260, Y, q), kam, 1.04, -9 + dr * q, 1.12 * DS * (1 + 0.2 * drga(t, PIEC, 1, 4, 7)), 1.06 * DS * (1 - 0.2 * drga(t, PIEC, 1, 4, 7)))
        if NASZ - 0.36 < t < NASZ + 0.01:
            d = info["rece"]["P"]["dlon"]
            klad(c, naszyjnik(), d[0], d[1] + 4, kam, 1.03, 30 * math.sin(t * 24), 0.7, 0.7)
    M.cialo(can, t, v, kam, x, ZIE, p, papier_)
    M.kurzy(can, t, HAM, x + 40, ZIE + 6, kam, 0.7)
    M.kurzy(can, t, PIEC + 0.02, HX, ZIE + 8, kam, 1.3, 6)
    M.kurzy(can, t, TOCZY + 0.5, HX, ZIE + 6, kam, 0.6)


def klad_bez_pamieci(can, s, x, y, kam, par, sk):
    """Dla wycinka tworzonego co klatkę: nie zapisuje go w pamięci."""
    import silnik
    import wspolne as C
    if C.SUCHO is None:
        silnik.klad(can, s, x, y, kam, par, 0, sk, sk)


def dz_krol(S_):
    from dzwieki import dzwon, fale, komar, moneta, papier, pisz, pop, stuk, swist
    S_.dodaj(fale(S_.T), 0, 0.07)
    for j in range(5):
        S_.dodaj(stuk(210 + 20 * (j % 2), 0.06), 0.06 + 0.1 * j, 0.24, 60 * j)
    S_.dodaj(papier(0.2), HAM, 0.3, 300)
    S_.dodaj(papier(0.18), ROZW, 0.6, 300)
    S_.dodaj(swist(0.26), PLAZA, 0.3)
    for j, od in enumerate((0.0, 0.08, 0.16, 0.10)):
        S_.dodaj(pop(260 + 60 * j), PLAZA + 0.06 + od, 0.28, (-330, 1150, 330, 900)[j])
    S_.dodaj(swist(0.2), MIEJ, 0.24, 640)
    S_.dodaj(stuk(240, 0.12), MIEJ + 0.20, 0.35, 640)
    S_.dodaj(stuk(420, 0.12), KOK, 0.7, 330)
    S_.dodaj(pop(700), KOK + 0.02, 0.2, 330)
    for j in range(4):
        S_.dodaj(stuk(150, 0.1), WCHODZI + 0.06 + 0.2 * j, 0.26, 1200 - 150 * j)
    S_.dodaj(pisz(0.62), PODP + 0.16, 0.34, 480)
    S_.dodaj(swist(0.2, 300, 1800), PIEC - 0.19, 0.5)
    S_.dodaj(stuk(66, 0.36), PIEC, 1.0)
    S_.dodaj(swist(STOPB - TOCZY, 200, 900), TOCZY, 0.4, 200)
    for j in range(4):
        S_.dodaj(stuk(130, 0.08), TOCZY + 0.06 + 0.16 * j, 0.26, -300 + 260 * j)
    S_.dodaj(swist(0.2, 500, 2400), TOCZY + 0.1, 0.24, 330)
    S_.dodaj(stuk(100, 0.2), STOPB, 0.5, 560)
    S_.dodaj(swist(0.3, 700, 3000), NASZ, 0.3, 500)
    for j in range(5):
        S_.dodaj(moneta(2700 + 260 * (j % 3)), NASZ + 0.28 + j * 0.06, 0.12, KX)
    S_.dodaj(dzwon(1318, 0.9, 5), NASZ + 0.34, 0.14, KX)
    S_.dodaj(dzwon(1568, 0.9, 5), NASZ + 0.42, 0.14, KX)
    for j in range(5):
        S_.dodaj(stuk(150, 0.08), IDZIE_ + 0.1 + 0.2 * j, 0.22, 700 + 120 * j)
    S_.dodaj(komar(0.8), SAM - 0.1, 0.14, 360)
    S_.dodaj(pop(420), SAM + 0.70, 0.12, 330)


# ---------- dzungla ----------
# słowa lektora: jungle 0,35 · nobody 1,1 · mosquitoes 2,3–2,9
WBIJA2, TONIE, ROJ, KLUJE, NOS = 0.86, 1.10, 1.80, (2.14, 2.42, 2.60, 2.76, 2.90, 3.02), 3.44
HX2, S2, BAG = 380, 0.66, 950
PNIE = [(-900, 1.1), (-650, 0.9), (-420, 0.9), (-180, 1.2), (70, 0.8), (700, 1.0), (930, 1.3), (1200, 0.95)]


@RY
def pien(v):
    im = kawalek(170, 1100, krzywa([(46, 4), (122, 4), (128, 500), (150, 1060), (166, 1096), (6, 1096), (24, 1060), (40, 500)], 5), ((92, 84, 56), (74, 78, 54))[v], 111 + v, edge=5)
    hat(im, 112, 30, 58, 0.2, 18, 18, -8, (40, 44, 30), 0.6, 2.4)
    return zrob(im, (85, 1090), 1.0, kontur=2.8)[0]


@RY
def kepa(v):
    """Kępa liści. Kotwica: środek dołu."""
    im = nowy(420, 300)
    for j, a in enumerate((-160, -20, -138, -42, -112, -68, -90)):
        r = math.radians(a + 6 * v)
        c, z = math.cos(r), math.sin(r)
        o = lambda q: [(210 + u * c - w * z, 292 + u * z + w * c) for u, w in q]
        k = ((58, 134, 76), (82, 158, 82), (44, 112, 70))[(j + v) % 3]
        im = klej(im, kawalek(420, 300, krzywa(o([(0, -8), (70, -34), (160, -30), (244 - 16 * (j % 2), 0), (160, 28), (70, 30), (0, 8)]), 6), k, 121 + j, "gladki", edge=3), 0.4)
        RZ.kr(im, [(o([(6, 0)])[0], o([(226, 0)])[0])], sh(k, 0.5), 0.8, 3)
    return zrob(im, (210, 290), 1.0, kontur=2.4)[0]


def kam_dzungla(t):
    hx = marsz(t)
    x, y, z = M.kam_tor(t, [(0, (hx + 150, 620, 1.10)), (WBIJA2, (hx + 150, 616, 1.14)), (WBIJA2 + 0.12, (hx + 120, 640, 1.30), wyh), (TONIE + 0.3, (hx + 100, 660, 1.30)), (ROJ, (hx + 60, 660, 1.26)), (ROJ + 0.26, (hx + 40, 620, 1.04), wyh), (KLUJE[-1], (hx + 30, 620, 1.08)), (NOS - 0.26, (hx, 650, 1.10)),
                      (NOS - 0.04, (hx + 62, 640, 1.56), wyh), (4.4, (hx + 62, 646, 1.66))])
    d = 9 * math.exp(-9 * (t - WBIJA2)) * (t > WBIJA2) + 8 * math.exp(-9 * (t - TONIE)) * (t > TONIE)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 60))


marsz = lambda t: tor(t, [(0, -260), (WBIJA2 - 0.10, HX2, lambda u: u), (9, HX2)])
zapada = lambda t: tor(t, [(TONIE, 0), (TONIE + 0.12, 128, wyh), (TONIE + 0.24, 116), (4.4, 196, lambda u: u)])


def dzungla(t):
    """Bohater maszeruje przez liście, kamera z nim, liście śmigają przed obiektywem · wbija tabliczkę MY COUNTRY jak młotem · ziemia robi plusk i zapada się po pas, tabliczka się przekrzywia ·
    wylatuje komar, potem cały rój, dokument dostaje dziurę za dziurą · najazd: bohater po pachy w bagnie, komar siada mu na nosie, patrzy na nas."""
    kam = kam_dzungla(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((92, 132, 84), 43)
    for i, (x, s) in enumerate(PNIE):
        klad(can, RZ.odcien(pien(i % 2), (0.72, 0.86, 0.72)), x, 900, kam, 0.55, 0, s, 1)
    for i in range(12):
        klad(can, RZ.odcien(kepa(i % 2), (0.78, 0.86, 0.78)), -980 + 210 * i, 760 + 20 * (i % 2), kam, 0.7, 1.6 * math.sin(t * 1.4 + i) + drga(t, WBIJA2 + 0.02 * i, 4, 3, 4), 1.1, 1.3)
    for z, y in ((1, 806), (0, 850)):
        klad(can, RZ.fala(z, (150, 138, 78)), 260 + 14 * math.sin(t * 0.9 + z * 2), y + 3 * math.sin(t * 1.6 + z), kam, 0.95, 0, 1.5, 1.0)
    ton = zapada(t)
    tx = HX2 + 268
    ty = BAG - 20 + 0.55 * ton
    from rysunki_kraj import slup
    hx = marsz(t)
    pas = BAG - (M.BIODRO - 4) * S2 + ton
    if t < WBIJA2:  # tabliczka na ramieniu, potem zamach zza głowy
        u = pr(t, WBIJA2 - 0.26, 0.26)
        bx, by, br = tor(u, [(0, (hx + 150, pas - 60, 24)), (0.55, (hx + 100, pas - 190, -30), wyh), (1, (tx, ty, 4), wej)])
    else:
        bx, by, br = tx, ty, 4 + drga(t, WBIJA2, 9, 4, 4) + 13 * ease(pr(t, TONIE, 0.3))
    r = math.radians(br)
    o = lambda a, b: (bx + a * math.cos(r) - b * math.sin(r), by + a * math.sin(r) + b * math.cos(r))

    def tabl():
        klad(can, slup(), *o(0, -270), kam, 1, br, 0.7, 0.60)
        klad(can, RZ.tabliczka("MY COUNTRY", 54, (250, 240, 210)), *o(0, -292), kam, 1.01, br)
    if t < WBIJA2 - 0.06:
        tabl()
    ile = sum(t > a for a in KLUJE)
    if t < WBIJA2 - 0.1:
        p = dict(s=S2, chod=t * 2.3, dlk=100, wys=74, kier=1)
    else:
        p = dict(s=S2, kuc=0)
    p["lean"] = tor(t, [(0, 4), (WBIJA2 - 0.12, -9, wyh), (WBIJA2, 12, wej), (WBIJA2 + 0.2, 4), (TONIE, 0), (TONIE + 0.1, -6, wyh), (1.7, 0)])
    p["sq"] = 0.09 * math.exp(-7 * (t - TONIE)) * (t > TONIE) + 0.008 * math.sin(t * 3)
    wz = [(0, (6, 0)), (TONIE + 0.02, (0, 7)), (TONIE + 0.5, (0.01, 0)), (ROJ, (6, -4)), (KLUJE[0], (-6, -2)), (NOS - 0.1, (0, 5)), (NOS + 0.34, (0.01, 0))]
    p["wz"] = [w for a, w in wz if a <= t][-1]
    p["mina"] = "radosc" if t < TONIE else "zdziwienie" if t < TONIE + 0.44 or KLUJE[0] < t < NOS - 0.15 else "neutral"
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, TONIE + 0.48, NOS + 0.3, 4.1)
    p["grot"] = tor(t, [(0, 0), (TONIE, 5), (TONIE + 0.12, -7, wyh), (1.7, 0), (KLUJE[0], 0), (KLUJE[0] + 0.1, -6, wyh), (NOS, 0)]) + (5 * math.sin(t * 19) if KLUJE[0] < t < NOS - 0.2 else szum(t, 9, 1.2))
    # prawa ręka: najpierw tabliczka, potem opędza się od komarów; lewa: dokument wysoko
    if t < WBIJA2 + 0.12:
        p["P"] = (o(-14, -172),)
    else:
        k = pr(t, WBIJA2 + 0.12, 0.2)
        a, b = o(-14, -172)
        if t < KLUJE[0] + 0.1:
            p["P"] = ((lerp(a, hx + 196 * S2, k), lerp(b, pas - 400 * S2, k)),)
            p["dP"] = "otwarta"
        else:
            p["wP"], p["dP"] = (214 + 30 * math.sin(t * 21), -430 - 70 * math.sin(t * 21 + 1.2)) if t < NOS - 0.1 else (222, -400), "otwarta"
    ld = (hx - 262 * S2, pas - (430 + 10 * math.sin(t * 13)) * S2 + drga(t, KLUJE[max(0, ile - 1)], 12, 5, 6) * (ile > 0))
    p["L"] = (ld,)
    M.cialo(can, t, v, kam, hx, BAG + ton, p, lambda c, i: klad(c, dokument(ile, True), ld[0] - 62, ld[1] - 64, kam, 1.01, -8 + 3 * math.sin(t * 5) + drga(t, KLUJE[max(0, ile - 1)], 12, 4, 5) * (ile > 0), 0.60, 0.60))
    if t >= WBIJA2 - 0.06:
        tabl()
    # bagno przed nim
    if t > TONIE - 0.02:
        if True:
            klad(can, RZ.fala(1, (134, 120, 66)), 260 + 18 * math.sin(t * 1.1), 898 + 3 * math.sin(t * 1.9) + 60 * (1 - ease(pr(t, TONIE - 0.02, 0.10))), kam, 1.03, 0, 1.5, 1.0)
        for j in range(6):
            u = (t * 0.9 + j * 0.19) % 1
            klad(can, RZ.babel_blota(), HX2 - 150 + 62 * j, 916 - 12 * u, kam, 1.04, 0, 0.9 * math.sin(math.pi * u), 0.9 * math.sin(math.pi * u))
    if TONIE < t < TONIE + 0.46:
        u = (t - TONIE) / 0.46
        klad(can, RZ.odcien(RZ.chlap(int(u * 3) % 2), (0.84, 0.68, 0.38)), HX2, 944, kam, 1.03, 0, 1.0 + 0.7 * u, 1.5 * math.sin(math.pi * min(1, u * 0.9 + 0.12)), 1 - u ** 3)
    klad(can, RZ.fala(0, (120, 106, 58)), 260 - 16 * math.sin(t * 1.3), 958, kam, 1.06, 0, 1.5, 1.0)
    # rój: pierwszy komar prosto w dokument, reszta za nim, krążą dookoła
    dok = (ld[0] - 62, ld[1] - 64)
    for j in range(26):
        a = ROJ + (0 if j == 0 else 0.42 + 0.022 * j)
        if t < a:
            continue
        w = 2 * math.pi * (0.62 + 0.045 * (j % 7)) * (1 if j % 2 else -1)
        ce = (hx + 10 * math.sin(j), 610 + 0.6 * ton)
        rx, ry = 300 + 40 * (j % 6), 210 + 24 * ((j * 3) % 7)
        kx, ky = ce[0] + rx * math.cos(w * (t - a) + j * 1.9), ce[1] - 40 + ry * math.sin(w * (t - a) + j * 1.9) + 9 * math.sin(t * 27 + j)
        wl = ease(pr(t, a, 0.34))
        x, y = lerp(hx + 900, kx, wl), lerp(260 + 60 * (j % 5), ky, wl)
        if j < 6 and KLUJE[j] - 0.12 < t < KLUJE[j] + 0.16:  # ten właśnie przebija papier
            q = pr(t, KLUJE[j] - 0.12, 0.12) if t < KLUJE[j] else 1 - pr(t, KLUJE[j], 0.16)
            x, y = lerp(x, dok[0] + (-50, 54, 40, -70, -8, 80)[j], q), lerp(y, dok[1] + (22, -56, 44, -54, -8, 0)[j], q)
        if j == 25 or j == 0 and t > NOS - 0.3:  # siada na nosie
            if j == 0:
                q = ease(pr(t, NOS - 0.3, 0.3))
                gl_ = (hx + 2, pas - 474 * S2)
                x, y = lerp(x, gl_[0], q), lerp(y, gl_[1], q)
        lec = not (j == 0 and t > NOS)
        s = (0.62 + 0.1 * (j % 3)) if j else 0.8
        klad(can, D.komar((int(t * 24) + j) % 2 if lec else 1), x, y, kam, 1.03 if j % 3 else 1.10, 0, s * (-1 if (t * 7 + j) % 2 < 1 and lec else 1), s)
    for i in range(7):  # liście śmigają tuż przed kamerą
        klad(can, RZ.odcien(kepa(i % 2), (0.5, 0.62, 0.52)), -520 + 230 * i, 1120, kam, 1.5, 6 * math.sin(t * 6 + i) * (t < WBIJA2), 1.0, 1.1)
    winieta(can, (14, 26, 10), 150)
    im = koniec(can, kam)
    return M.smuga(im, kam_dzungla(t - 1 / 24), kam) if t > 0.05 else im


def dz_dzungla(S_):
    from dzwieki import cykady, komar, papier, plusk, pop, stuk, swist, ton
    S_.dodaj(cykady(S_.T), 0, 0.10)
    for j in range(6):
        S_.dodaj(papier(0.12), 0.02 + 0.13 * j, 0.24, -100 + 120 * j)
        S_.dodaj(stuk(160 + 20 * (j % 2), 0.07), 0.06 + 0.13 * j, 0.2, -100 + 90 * j)
    S_.dodaj(swist(0.2, 400, 2600), WBIJA2 - 0.2, 0.36, 500)
    S_.dodaj(stuk(120, 0.22), WBIJA2, 0.8, 640)
    S_.dodaj(plusk(0.8), TONIE, 0.7, 380)
    for j in range(8):
        S_.dodaj(pop(150 + 30 * (j % 3), 0.12), TONIE + 0.3 + j * 0.36, 0.2, 300 + 30 * j)
    S_.dodaj(komar(NOS - ROJ), ROJ, 0.15, 500)
    S_.dodaj(komar(NOS - ROJ - 0.4), ROJ + 0.4, 0.13, 100)
    S_.dodaj(komar(NOS - ROJ - 0.5), ROJ + 0.5, 0.11, 800)
    for a in KLUJE:
        S_.dodaj(papier(0.08), a, 0.5, 240)
        S_.dodaj(ton(700, 300, 0.12, 14), a, 0.16, 240)
    S_.dodaj(pop(560), NOS, 0.24, 380)
    S_.dodaj(komar(S_.T - NOS), NOS, 0.05, 700)


UJECIA = {"krol": (krol, dz_krol), "dzungla": (dzungla, dz_dzungla)}
