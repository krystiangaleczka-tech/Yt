"""Miejsce „wybrzeze”: Wybrzeże Moskitów w dzień, zieleń i ochra (krol, dzungla)."""
import math

import ludzie as LD
import rysunki_kraj as D
import rzeczy as RZ
from PIL import ImageDraw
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
def dokument(dziura=False):
    """Nadanie ziemi: 8,000,000 ACRES. Kotwica: środek."""
    w, h, cx = 420, 380, 210
    im = kawalek(w, h, krzywa([(10, 14), (210, 8), (410, 14), (404, 190), (410, 368), (210, 372), (10, 366), (16, 190)], 5), (250, 240, 210), 61, "gladki", edge=5)
    napis(im, "8,000,000", cx, 62, 70, ATRAMENT)
    napis(im, "ACRES", cx, 122, 50, ATRAMENT)
    RZ.kr(im, [((50, 162 + j * 20), (370 - 70 * (j == 4), 162 + j * 20)) for j in range(6)], ATRAMENT, 0.55, 3)
    RZ.kr(im, [((210, 316), (374, 316))], ATRAMENT, 0.8, 2.6)
    if dziura:
        wytnij(im, [(128 + (34 if j % 2 else 21) * math.cos(j * 0.62), 226 + (34 if j % 2 else 21) * math.sin(j * 0.62)) for j in range(10)])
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


def brzeg(can, t, kam):
    """Tło: niebo, słońce, morze, piasek, palmy."""
    klad(can, slonce(), 930, 300, kam, 0.25, t * 4)
    for z in (1, 0):
        klad(can, RZ.fala(z, (108, 176, 160)), 400 + 20 * math.sin(t * 1.1 + z * 2), 600 + 26 * (1 - z) + 3 * math.sin(t * 1.7 + z), kam, 0.45, 0, 1, 0.9)
    klad(can, RZ.bruk_piasek(), 400, 672, kam, 0.8)
    for i, (x, s, v) in enumerate(((-330, 0.92, 0), (330, 0.72, 1), (1150, 1.0, 1))):
        klad(can, palma(v), x, 850, kam, 0.8, 1.4 * math.sin(t * 1.2 + i * 1.9), s, s)


# ---------- krol ----------
POKAZ, KLAD_, MIEJ, PODP, PIEC, BECZ, NASZ, CHOWA = 0.0, 1.55, 2.20, 3.85, 5.30, 6.30, 7.00, 7.75
DOK = (400, 700)


def krol(t):
    """Bohater trzyma nadanie i kładzie je na stole · spada tabliczka MOSQUITO COAST · król w angielskim mundurze podpisuje piórem · spada pieczęć większa niż tekst ·
    bohater przysuwa beczkę rumu i podaje naszyjnik · król ogląda zapłatę, chowa naszyjnik i zadowolony patrzy na nas: to on zrobił lepszy interes."""
    kam = Kamera(*tor(t, [(0, (90, 610, 1.32)), (KLAD_, (150, 610, 1.24)), (MIEJ + 0.3, (420, 590, 1.0)), (PODP, (430, 604, 1.06)), (PODP + 0.6, (450, 622, 1.24)), (PIEC, (450, 624, 1.26)), (PIEC + 0.6, (430, 610, 1.12)), (BECZ + 0.4, (420, 600, 1.06)), (CHOWA, (460, 600, 1.14)), (9.4, (476, 604, 1.20))]),
                 9 * math.exp(-9 * (t - PIEC)) * (t > PIEC) * math.sin(t * 70), 9 * math.exp(-9 * (t - PIEC)) * (t > PIEC) * math.cos(t * 59))
    v = int(t * 8 + 1e-6) % 3
    can = plotno((226, 214, 160), 41)
    brzeg(can, t, kam)
    # król
    KX, KY = 836, 880
    kP = ((KX + 128, 924), -1)
    pis = pr(t, PODP + 0.25, 1.05)
    dl = tor(t, [(0, (KX - 128, 924)), (PODP - 0.35, (KX - 128, 924)), (PODP + 0.2, (DOK[0] + 46, DOK[1] + 60)), (PODP + 0.25, (DOK[0] + 46, DOK[1] + 60)), (PODP + 1.3, (DOK[0] + 168, DOK[1] + 58)), (PIEC - 0.05, (KX - 116, 782)), (BECZ + 0.5, (KX - 116, 782)), (BECZ + 0.7, (KX - 118, 794)), (NASZ + 0.1, (KX - 116, 794)), (NASZ + 0.45, (KX - 222, 556), back), (CHOWA, (KX - 210, 552)), (CHOWA + 0.18, (KX - 200, 770)), (CHOWA + 0.45, (KX - 24, 690)), (9.4, (KX - 24, 694))])
    if 0 < pis < 1:
        dl = (dl[0], dl[1] + 7 * math.sin(t * 34))
    stL = tor(t, [(0, 1), (PODP - 0.3, 1), (PODP, -1), (CHOWA, -1), (CHOWA + 0.3, 1)])
    mK = "neutral" if t < NASZ + 0.2 else "radosc" if t < 8.35 else "neutral"
    # bohater
    HX, HY = 10, 890
    wr = t < KLAD_
    tr = tor(t, [(0, (HX + 14, 742)), (0.5, (HX + 10, 728), back), (KLAD_ - 0.25, (HX + 10, 730)), (KLAD_ + 0.3, DOK, ease)])  # środek dokumentu
    dP = tor(t, [(0, (tr[0] + 142, tr[1] + 14)), (KLAD_ + 0.3, (DOK[0] - 100, DOK[1] + 24)), (KLAD_ + 0.7, (HX + 112, 932)), (BECZ - 0.2, (HX + 112, 932)), (BECZ + 0.06, (HX + 60, 790)), (BECZ + 0.34, (HX + 236, 790), wyh), (NASZ - 0.15, (HX + 150, 790)), (NASZ, (HX + 180, 660)), (NASZ + 0.4, (HX + 316, 590), back), (NASZ + 0.7, (HX + 316, 590)), (CHOWA, (HX + 112, 932)), (9.4, (HX + 112, 932))])
    if t < KLAD_ + 0.3:
        dP = (tr[0] + tor(t, [(KLAD_ - 0.3, 142), (KLAD_ + 0.12, -96)]), tr[1] + 14)
    dL = (tr[0] - 142, tr[1] + 14) if t < KLAD_ + 0.1 else tor(t, [(KLAD_ + 0.1, (HX - 10, 680)), (KLAD_ + 0.5, (HX - 112, 932)), (9.4, (HX - 112, 932))])
    mH, wH = ("neutral", (0.01, 0)) if t < 1.2 else ("neutral", (6, 3)) if t < PIEC else ("zdziwienie", (6, 4)) if t < PIEC + 0.75 else ("neutral", (6, 2)) if t < NASZ else ("radosc", (0, 0)) if t < 8.2 else ("neutral", (6, 0))
    st = tor(t, [(0, -1), (KLAD_, -1), (KLAD_ + 0.2, 1), (KLAD_ + 0.4, 1), (KLAD_ + 0.6, -1), (NASZ - 0.1, -1), (NASZ + 0.1, 1), (NASZ + 0.7, 1), (CHOWA, -1)])

    def przed(c, info):  # między tułowiami a dłońmi: papier w rękach, stół i wszystko, co na nim leży
        if t < KLAD_ + 0.05:
            klad(c, dokument(), *tr, kam, 1.0, -3 + 1.5 * math.sin(t * 2.2) + drga(t, 0.3, 4, 3, 4), 0.72, 0.72)
        klad(can, stol(), 420, 836, kam, 1.02)
        if t >= KLAD_ + 0.05:  # dokument oparty na stole
            klad(can, dokument(), *(tr if t < KLAD_ + 0.3 else DOK), kam, 1.03, drga(t, KLAD_ + 0.3, 3, 4, 6) + drga(t, PIEC, 5, 5, 6), 0.80, 0.80)
            if pis > 0:  # podpis rośnie razem z piórem
                s = podpis()
                from wspolne import Spr
                w = max(2, int(s.im.size[0] * clamp(0.08 + 0.92 * pis)))
                if s.im.size[0] > 8:
                    s = Spr(s.im.crop((0, 0, w, s.im.size[1])), s.ppu, s.ax, s.ay)
                X, Y = kam.pkt(DOK[0] + 4, DOK[1] + 88, 1.03)
                klad_bez_pamieci(can, s, DOK[0] + 4, DOK[1] + 88, kam, 1.03, 0.82)
        if t > PIEC - 0.22:  # pieczęć z góry
            q = wej(pr(t, PIEC - 0.22, 0.22))
            klad(can, RZ.pieczec(120), DOK[0] - 40, lerp(-160, DOK[1] + 46, q), kam, 1.04, -9 + drga(t, PIEC, 6, 5, 7), 1.0 * (1 + 0.14 * drga(t, PIEC, 1, 4, 8)), 0.94 * (1 - 0.14 * drga(t, PIEC, 1, 4, 8)))
        if t > BECZ:  # beczka wsunięta na stół
            bx = tor(t, [(BECZ, -520), (BECZ + 0.10, -60), (BECZ + 0.34, 330, lambda q: q), (BECZ + 0.72, 636, wyh)])
            klad(can, beczka(), bx, 878, kam, 1.05, drga(t, BECZ + 0.70, 9, 3, 4), 0.74, 0.74)

    def gra(c, info):
        bohater(can, t, v, kam, HX, HY, dict(s=0.86, dy=tor(t, [(0, 14), (0.4, 0, back), (PIEC, 0), (PIEC + 0.08, -16, wyh), (PIEC + 0.5, 0)]), sq=0.006 * math.sin(t * 1.9), lean=tor(t, [(0, 0), (KLAD_, 0), (KLAD_ + 0.3, 6), (KLAD_ + 0.8, 0), (NASZ - 0.1, 0), (NASZ + 0.4, 7), (CHOWA, 1)]),
                                             grot=tor(t, [(0, -3), (1.3, 3), (PODP, 5), (PIEC + 0.1, -5, wyh), (PIEC + 0.8, 4), (8.4, 0)]) + szum(t, 6, 1.1), mina=mH, wz=wH, mrug=mH == "neutral" and mrugniecie(t, 0.9, 2.6, 4.4, 6.7, 8.7),
                                             P=(dP, st), L=(dL, 1), tyl="P" * (dP[1] > 836) + "L" * (dL[1] > 836), dP="piesc" if t < KLAD_ + 0.3 or NASZ - 0.2 < t < NASZ + 0.55 else "otwarta"), przed)
    if t > MIEJ:
        y = tor(t, [(MIEJ, 60), (MIEJ + 0.24, 200, wej), (MIEJ + 0.5, 186, back), (PODP - 0.1, 186), (PODP + 0.3, -40, wej)]) + drga(t, MIEJ + 0.24, 10, 3, 5)
        if t < PODP + 0.3:
            for z in (-1, 1):
                sznur(can, kam, (400 + z * 170, -40), (400 + z * 170, y + 12))
            klad(can, RZ.tabliczka("MOSQUITO COAST", 52), 400, y, kam, 1.02, 1.2 * math.sin(t * 2) + drga(t, MIEJ + 0.24, 4, 2, 3))
    LD.osoba(can, v, kam, "krol", KX, KY, dict(s=0.90, dy=2 * math.sin(t * 2.1), sq=0.006 * math.sin(t * 2.1), lean=tor(t, [(0, 0), (PODP - 0.2, 0), (PODP + 0.2, -7), (PODP + 0.5, -4), (PODP + 1.0, 6), (PIEC - 0.1, 6), (PIEC + 0.1, 0, wyh), (NASZ, 0), (NASZ + 0.4, -4), (CHOWA + 0.4, 1)]), grot=tor(t, [(0, 0), (PODP, 0), (PODP + 0.3, -7), (PIEC - 0.1, -6), (PIEC + 0.15, 2), (NASZ + 0.4, -6), (CHOWA + 0.4, 5), (8.4, 2)]) + szum(t, 61, 1),
                                               mina=mK, wz=-1 if t < 8.35 else 0, mrug=mrugniecie(t, 1.2, 3.1, 5.7, 8.9), L=(dl, stL), P=kP, tyl="P" + "L" * (dl[1] > 836 or NASZ + 0.26 < t < CHOWA + 0.14)), gra)
    if PODP - 0.25 < t < PIEC - 0.1:
        klad(can, pioro(), dl[0] - 30, dl[1] + 24, kam, 1.03, 8 + 4 * math.sin(t * 34) * (0 < pis < 1), 0.72, 0.72)
    if t > NASZ:  # naszyjnik: z dłoni do dłoni
        if t < NASZ + 0.55:
            nx, ny = dP[0], dP[1] - 6
        else:
            nx, ny = dl[0] + 4, dl[1] - 4
        a = 1 - pr(t, CHOWA + 0.22, 0.12)
        if a > 0:
            klad(can, naszyjnik(), nx, ny, kam, 1.03, 6 * math.sin(t * 5), 0.62 * a, 0.62 * a)
    winieta(can, (40, 36, 10), 110)
    return koniec(can, kam)


def klad_bez_pamieci(can, s, x, y, kam, par, sk):
    """Dla wycinka tworzonego co klatkę: nie zapisuje go w pamięci."""
    import silnik
    import wspolne as C
    if C.SUCHO is None:
        silnik.klad(can, s, x, y, kam, par, 0, sk, sk)


def dz_krol(S):
    from dzwieki import dzwon, fale, moneta, papier, pisz, pop, stuk, swist
    S.dodaj(fale(S.T), 0, 0.07)
    S.dodaj(papier(0.25), 0.02, 0.35, 100)
    S.dodaj(papier(0.2), KLAD_ + 0.1, 0.3, 300)
    S.dodaj(stuk(210, 0.1), KLAD_ + 0.3, 0.3, 400)
    S.dodaj(swist(0.24), MIEJ, 0.26)
    S.dodaj(stuk(240, 0.12), MIEJ + 0.24, 0.35)
    S.dodaj(pisz(1.05), PODP + 0.25, 0.30, 480)
    S.dodaj(swist(0.22, 300, 1600), PIEC - 0.22, 0.4)
    S.dodaj(stuk(70, 0.34), PIEC, 0.9)
    S.dodaj(swist(0.7, 200, 900), BECZ, 0.35, 200)
    S.dodaj(stuk(100, 0.24), BECZ + 0.70, 0.5, 640)
    for j in range(5):
        S.dodaj(moneta(2700 + 260 * (j % 3)), NASZ + 0.1 + j * 0.13, 0.10, 500)
    S.dodaj(pop(420), CHOWA + 0.3, 0.2, 800)
    S.dodaj(dzwon(1318, 0.9, 5), 8.35, 0.10, 800)


# ---------- dzungla ----------
WBIJA2, TONIE, KOM_IN, KLUJE = 0.26, 0.75, 1.75, 2.55
PNIE = [(-420, 0.9), (-180, 1.2), (70, 0.8), (700, 1.0), (930, 1.3), (1200, 0.95)]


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


def dzungla(t):
    """Bohater wbija w bagno tabliczkę MY COUNTRY i trzyma dokument · ziemia robi plusk i on powoli się zapada razem z tabliczką · komar pikuje i przebija dokument na wylot ·
    bohater patrzy na dziurę, potem na nas, i dalej tonie."""
    kam = Kamera(*tor(t, [(0, (400, 600, 1.06)), (1.6, (404, 604, 1.12)), (KLUJE, (452, 632, 1.24)), (4.7, (456, 646, 1.30))]), 6 * math.exp(-9 * (t - WBIJA2)) * (t > WBIJA2) * math.sin(t * 71), 5 * math.exp(-9 * (t - KLUJE)) * (t > KLUJE) * math.cos(t * 60))
    v = int(t * 8 + 1e-6) % 3
    can = plotno((92, 132, 84), 43)
    for i, (x, s) in enumerate(PNIE):
        klad(can, RZ.odcien(pien(i % 2), (0.72, 0.86, 0.72)), x, 900, kam, 0.55, 0, s, 1)
    for i, x in enumerate((-460, -200, 40, 300, 560, 800, 1040, 1280)):
        klad(can, RZ.odcien(kepa(i % 2), (0.78, 0.86, 0.78)), x, 760 + 20 * (i % 2), kam, 0.7, 1.6 * math.sin(t * 1.4 + i), 1.1, 1.3)
    for z, y in ((1, 800), (0, 846)):
        klad(can, RZ.fala(z, (150, 138, 78)), 400 + 14 * math.sin(t * 0.9 + z * 2), y + 3 * math.sin(t * 1.6 + z), kam, 0.95, 0, 1.0, 1.0)
    ton = tor(t, [(0, 0), (TONIE, 0), (1.1, 34, wyh), (4.7, 150, lambda q: q)])
    tx, ty = 806, 870 + 0.9 * ton
    dyT = -170 * (1 - wej(pr(t, 0, WBIJA2)))
    # tabliczka na paliku
    from rysunki_kraj import slup
    klad(can, slup(), tx, ty - 270 + dyT, kam, 1, 4 + drga(t, WBIJA2, 6, 4, 4), 0.7, 0.60)
    klad(can, RZ.tabliczka("MY COUNTRY", 54, (250, 240, 210)), tx - 4, ty - 292 + dyT, kam, 1.01, 4 + drga(t, WBIJA2, 6, 4, 4) + 5 * pr(t, 1, 3.7))
    HX, HY = 372, 890 + ton
    dP = tor(t, [(0, (tx - 84, ty - 210)), (WBIJA2, (tx - 88, ty - 60), wej), (0.7, (tx - 100, ty - 70)), (1.05, (HX + 114, HY + 34)), (4.7, (HX + 114, HY + 34))])
    dL = (HX - 200, 636 + 0.75 * ton + drga(t, KLUJE, 14, 4, 5))
    doc = (HX - 214, dL[1] - 46)
    mH, wH = ("radosc", (0, 0)) if t < TONIE + 0.1 else ("zdziwienie", (0, 7)) if t < 1.5 else ("neutral", (-6, -4)) if t < KLUJE else ("zdziwienie", (-6, 0)) if t < 3.2 else ("neutral", (0.01, 0))
    zd = t > KLUJE
    bohater(can, t, v, kam, HX, HY, dict(s=0.84, dy=tor(t, [(0, -14), (WBIJA2, 8, wej), (0.6, 0, back), (4.7, 0)]), sq=0.007 * math.sin(t * 2.2), lean=tor(t, [(0, 4), (WBIJA2, 9, wej), (0.9, 0), (4.7, -2)]), grot=tor(t, [(0, 4), (WBIJA2, 8), (0.9, 0), (1.2, 4), (KLUJE - 0.2, -5), (KLUJE + 0.1, -9), (3.3, 0), (4.7, 3)]) + szum(t, 9, 1.2),
                                         mina=mH, wz=wH, mrug=mH == "neutral" and mrugniecie(t, 3.66, 4.2), P=(dP, tor(t, [(0, 1), (0.8, 1), (1.0, -1)])), L=(dL, -1), dP="piesc"),
            lambda c, i: klad(c, dokument(zd), *doc, kam, 1.01, -6 + 2 * math.sin(t * 2) + drga(t, KLUJE, 10, 4, 4), 0.62, 0.62))
    # bagno przed nim: zakrywa pas i dół palika
    klad(can, RZ.fala(1, (134, 120, 66)), 400 + 18 * math.sin(t * 1.1), 884 + 3 * math.sin(t * 1.9), kam, 1.03, 0, 1.0, 1.0)
    for j in range(5):  # bąble
        u = (t * 0.7 + j * 0.23) % 1
        if t > TONIE:
            klad(can, RZ.babel_blota(), HX - 130 + 66 * j + 8 * math.sin(j), 912 - 10 * u, kam, 1.04, 0, 0.9 * math.sin(math.pi * u), 0.9 * math.sin(math.pi * u))
    if TONIE < t < TONIE + 0.42:
        u = (t - TONIE) / 0.42
        klad(can, RZ.odcien(RZ.chlap(int(u * 3) % 2), (0.84, 0.68, 0.38)), HX, 930, kam, 1.03, 0, 0.9 + 0.5 * u, 1.0 * math.sin(math.pi * min(1, u * 0.9 + 0.12)), 1 - u ** 3)
    klad(can, RZ.fala(0, (120, 106, 58)), 380 - 16 * math.sin(t * 1.3), 946, kam, 1.06, 0, 1.0, 1.0)
    # komar
    cel = (doc[0] - 50, doc[1] + 24)
    if KOM_IN < t:
        if t < KLUJE:
            u = pr(t, KOM_IN, KLUJE - KOM_IN)
            x, y = lerp(1000, cel[0] + 60, u), lerp(300, cel[1], ease(u)) + 46 * math.sin(u * 14) * (1 - u)
            kr = -1
        else:
            u = t - KLUJE
            x, y, kr = cel[0] - 60 - 330 * u - 20 * math.sin(u * 12), cel[1] - 60 * u + 30 * math.sin(u * 7), -1
        klad(can, D.komar(int(t * 24) % 2), x, y, kam, 1.06, 0, kr * 1.15, 1.15)
    winieta(can, (14, 26, 10), 150)
    return koniec(can, kam)


def dz_dzungla(S):
    from dzwieki import cykady, komar, papier, plusk, pop, stuk, ton
    S.dodaj(cykady(S.T), 0, 0.10)
    S.dodaj(stuk(170, 0.16), WBIJA2, 0.55, 700)
    S.dodaj(plusk(0.6), WBIJA2 + 0.02, 0.22, 700)
    S.dodaj(plusk(0.8), TONIE, 0.55, 370)
    for j in range(8):
        S.dodaj(pop(150 + 30 * (j % 3), 0.12), 1.2 + j * 0.42, 0.22, 300 + 30 * j)
    S.dodaj(komar(KLUJE - KOM_IN), KOM_IN, 0.16, 500)
    S.dodaj(papier(0.12), KLUJE, 0.6, 200)
    S.dodaj(ton(700, 300, 0.2, 10), KLUJE, 0.2, 200)
    S.dodaj(komar(S.T - KLUJE - 0.1), KLUJE + 0.1, 0.09, 60)


UJECIA = {"krol": (krol, dz_krol), "dzungla": (dzungla, dz_dzungla)}
