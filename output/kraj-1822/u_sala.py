"""Miejsce „sala_banku”: wnętrze banku, butelkowa zieleń i złoto (bank)."""
import math

import ludzie as LD
import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
import u_bank as BA
from PIL import ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
S, ZIE = 0.60, 962
BUT = (52, 92, 74)


@RY
def sciana_b():
    """Boazeria sali: zielone panele w złotych ramach, 1300 szerokości, do kładzenia obok siebie. Kotwica: lewy dolny róg."""
    w, h = 1300, 1100
    im = kawalek(w, h, pr_(-6, -6, w + 6, h + 6), BUT, 11, edge=0)
    for x in (30, 350, 670, 990):
        im = klej(im, kawalek(w, h, pr_(x, 90, x + 280, 760), sh(BUT, 1.18), 12 + x, edge=4), 0.35)
        z = [((x + 18, 108), (x + 262, 108)), ((x + 262, 108), (x + 262, 742)), ((x + 262, 742), (x + 18, 742)), ((x + 18, 742), (x + 18, 108))]
        RZ.kr(im, z, ZLOTO, 0.9, 4)
        im = klej(im, kawalek(w, h, pr_(x, 800, x + 280, 1040), sh(BUT, 0.86), 13 + x, edge=4), 0.35)
    im = klej(im, kawalek(w, h, pr_(-6, 766, w + 6, 794), ZLOTO, 14, edge=3))
    im = klej(im, kawalek(w, h, pr_(-6, 30, w + 6, 62), ZLOTO, 15, edge=3))
    return zrob(im, (0, h), 1.0, kontur=0)[0]


@RY
def posadzka():
    """Marmur w szachownicę. Kotwica: środek tylnej krawędzi."""
    w, h, cx = 2100, 300, 1050
    im = kawalek(w, h, pr_(-6, 4, w + 6, h + 6), (206, 200, 172), 21, edge=0)
    ys = [6, 46, 106, 190, 306]
    for j in range(4):
        a, b = 1 + 0.0032 * ys[j], 1 + 0.0032 * ys[j + 1]
        for i in range(-13, 13):
            if (i + j) % 2:
                q = [(cx + i * 120 * a, ys[j]), (cx + (i + 1) * 120 * a, ys[j]), (cx + (i + 1) * 120 * b, ys[j + 1]), (cx + i * 120 * b, ys[j + 1])]
                if q[2][0] > 0 and q[0][0] < w:
                    im = klej(im, kawalek(w, h, q, (84, 116, 98), 22 + i + 30 * j, edge=1), 0.1)
    return zrob(im, (cx, 6), 1.0, kontur=2.4)[0]


@RY
def zyrandol():
    """Żyrandol ze świecami. Kotwica: góra łańcucha."""
    w, h, cx = 520, 420, 260
    im = nowy(w, h)
    d = ImageDraw.Draw(im)
    for q in [(cx, 0, cx, 210)] + [a for x, y in ((60, 250), (160, 282), (cx, 294), (360, 282), (460, 250)) for a in ((cx, 200, (cx + x) / 2, 330), ((cx + x) / 2, 330, x, y + 30))]:
        d.line([px(v) for v in q], fill=ZLOTO + (255,), width=px(8))
    for x, y in ((60, 250), (160, 282), (cx, 294), (360, 282), (460, 250)):
        im = klej(im, kawalek(w, h, pr_(x - 10, y - 34, x + 10, y + 26), KREM, 31 + x, "gladki", edge=2))
        im = klej(im, kawalek(w, h, krzywa([(x, y - 74), (x + 11, y - 48), (x, y - 34), (x - 11, y - 48)], 6), (255, 214, 110), 32 + x, "gladki", edge=2))
        im = klej(im, kawalek(w, h, pr_(x - 20, y + 22, x + 20, y + 34), ZLOTO, 33 + x, "gladki", edge=2))
    im = klej(im, kawalek(w, h, RZ.elipsa_(cx, 210, 26, 26), ZLOTO, 35, "gladki", edge=3))
    return zrob(im, (cx, 0), 1.0, kontur=2.6)[0]


@RY
def krzeslo():
    """Krzesło z czerwonym obiciem, przodem. Kotwica: środek dołu."""
    w, h, cx = 220, 330, 110
    im = nowy(w, h)
    for x in (42, 178):
        im = klej(im, kawalek(w, h, pr_(x - 9, 20, x + 9, 326), (120, 74, 44), 41 + x, edge=2))
    im = klej(im, kawalek(w, h, krzywa([(36, 26), (cx, 6), (184, 26), (180, 156), (40, 156)], 5), ZLOTO, 42, edge=4))
    im = klej(im, kawalek(w, h, krzywa([(54, 40), (cx, 26), (166, 40), (164, 142), (56, 142)], 5), CZERW, 43, edge=3))
    im = klej(im, kawalek(w, h, [(34, 176), (186, 176), (204, 220), (16, 220)], CZERW, 44, edge=4))
    im = klej(im, kawalek(w, h, pr_(14, 216, 206, 238), ZLOTO, 45, edge=3))
    for x in (28, 192):
        im = klej(im, kawalek(w, h, pr_(x - 9, 234, x + 9, 326), (120, 74, 44), 46 + x, edge=2))
    return zrob(im, (cx, 326), 1.0, kontur=2.8)[0]


@RY
def mownica():
    """Pulpit licytatora z napisem POYAIS LOAN. Kotwica: środek dołu."""
    w, h, cx = 330, 330, 165
    im = kawalek(w, h, [(46, 40), (284, 40), (270, 326), (60, 326)], (122, 78, 48), 51, edge=5)
    im = klej(im, kawalek(w, h, [(78, 84), (252, 84), (242, 296), (88, 296)], (146, 96, 58), 52, edge=4))
    im = klej(im, kawalek(w, h, pr_(14, 14, w - 14, 52), (168, 114, 68), 53, edge=4))
    napis(im, "POYAIS", cx, 150, 44, KREM)
    napis(im, "LOAN", cx, 204, 48, ZLOTO)
    return zrob(im, (cx, 326), 1.0, kontur=2.8)[0]


@RY
def mlotek():
    """Młotek licytatora. Kotwica: koniec trzonka."""
    im = kawalek(190, 110, pr_(6, 48, 130, 62), (150, 100, 62), 61, edge=2)
    im = klej(im, kawalek(190, 110, pr_(110, 10, 166, 100), (120, 74, 44), 62, edge=4))
    for y in (22, 80):
        im = klej(im, kawalek(190, 110, pr_(106, y, 170, y + 10), ZLOTO, 63 + y, "gladki", edge=2))
    return zrob(im, (12, 55), 1.0, kontur=2.6)[0]


# ---------- bank ----------
# słowa lektora: respected 0,3 · London bank 0,7–1,1 · puts your country 1,5–2,7 · on the market 3,0–3,4 · Two hundred thousand 3,8–4,6 · pounds 5,0 · six percent 5,7–6,1
OTW, WPAD, KAPEL, MLOT, LICZ, STOP_, SZESC, OBL = 0.40, 0.98, 1.72, 3.20, 3.72, 4.98, 5.66, 6.50
BX, KRZ, MOW, HX = 260, 170, 900, 1050
LX, LY = 672, 206  # licznik
PAN = [("bankier0", -148, 0.0), ("bankier2", 0, 0.06), ("bankier1", 150, 0.12)]


def _start_ba():
    """Trzej panowie tam, gdzie stali na końcu ujęcia „drozej”."""
    import u_stoisko as ST
    return M.wprost(M.kadr_za(ST.kam_drozej(5.20), (ST.KOLX(0), ST.ZIE), (660, ZIE)), (BX + 60, 596, 1.0))


def kam_wejscie(t):
    p0 = _start_ba()
    x, y, z = M.kam_tor(t, [(0, p0), (OTW - 0.02, p0), (OTW + 0.14, (BX + 60, 596, 1.0), wyh), (WPAD - 0.24, (BX + 40, 600, 1.02)), (WPAD + 0.02, (BX, 640, 2.7), wej)])
    d = 7 * math.exp(-9 * (t - OTW - 0.1)) * (t > OTW + 0.1)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def kam_sala(t):
    x, y, z = M.kam_tor(t, [(WPAD, (560, 560, 1.7)), (WPAD + 0.24, (560, 560, 0.98), wyh), (KAPEL - 0.06, (560, 560, 0.98)), (KAPEL + 0.12, (980, 560, 1.44), wyh), (2.34, (980, 560, 1.48)), (2.52, (270, 600, 1.40), wyh), (MLOT - 0.26, (270, 600, 1.42)), (MLOT - 0.10, (930, 560, 1.36), wyh), (LICZ - 0.10, (930, 560, 1.36)),
                         (LICZ + 0.12, (LX, 330, 1.50), wyh), (STOP_ - 0.02, (LX, 326, 1.62)), (STOP_ + 0.16, (560, 540, 0.96), wyh), (SZESC, (560, 540, 0.96)), (SZESC + 0.14, (LX - 40, 370, 1.30), wyh), (OBL - 0.04, (LX - 40, 370, 1.32)), (OBL + 0.16, (960, 560, 1.50), wyh), (7.12, (950, 560, 1.52)), (7.8, (938, 640, 2.0), ease)])
    d = sum(a * math.exp(-9 * (t - t0)) * (t > t0) for t0, a in ((MLOT, 11), (STOP_, 8), (SZESC, 8), (WPAD + 0.1, 4)))
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


kam_bank = lambda t: kam_wejscie(t) if t < WPAD else kam_sala(t)


def wejscie(t):
    """Ulica przed bankiem: trzej panowie stoją tam, gdzie stali w kolejce; drzwi otwierają się same i wbiegają do środka."""
    kam = kam_wejscie(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((150, 184, 158), 31)
    klad(can, RZ.odcien(D.katedra(), (0.86, 1.18, 0.92)), -420, 900, kam, 0.45, 0, 1.0, 1.0)
    for i, (n, x, s) in enumerate(((2, -900, 1.0), (3, -690, 0.95), (1, -480, 1.0), (0, 960, 1.0), (3, 1170, 1.05), (2, 1390, 1.06), (1, 1600, 0.98))):
        klad(can, RZ.odcien(D.dom(n), (0.92, 1.12, 0.92)), x, 900, kam, 0.72, 0, s, s)
    for x in (-560, 1440):
        klad(can, RZ.odcien(RZ.bruk(), (1.12, 1.22, 0.98)), x, 850, kam, 1, 0, 1.08, 1)
    klad(can, BA.portal(), BX, 930, kam, 1, 0, 0.98, 0.98)
    for z in (-1, 1):  # nikt ich nie dotyka
        o = 1 - 0.84 * back(pr(t, OTW, 0.2), 1.8) + 0.03 * drga(t, OTW + 0.18, 3, 5, 5)
        klad(can, RZ.odcien(BA.skrzydlo(), (lerp(0.7, 1, o),) * 3), BX + z * 228, 930, kam, 1.0, 0, -z * 0.97 * o, 0.98)
    for i, (kto, dx, od) in enumerate(PAN):
        x0 = 660 + 150 * i
        bieg = OTW + 0.18 + 0.05 * i
        s = 0.60
        if t < bieg:
            zd = t > OTW
            T.stoi(can, kam, kto, x0, ZIE - 26 * abs(math.sin(t * 8.4 + i)) * (not zd), s, -1, "zdziwienie" if zd else "radosc", "" if zd else "kasa", rot=4 * zd, wz=1)
        else:
            u = pr(t, bieg, 0.34)
            T.idzie(can, t, kam, kto, lerp(x0, BX + dx * 0.4, u), lerp(ZIE, 936, u), lerp(s, 0.5, u), -1, 2.8, 0.2 * i, "radosc", "gora")
    winieta(can, (12, 30, 22), 130)
    im = koniec(can, kam)
    return M.smuga(im, kam_wejscie(t - 1 / 24), kam) if t > 0.05 else im


def kwota(t):
    if t < LICZ:
        return 0
    return int(200000 * tor(t, [(LICZ, 0), (STOP_, 1, lambda u: u ** 1.7)]))


def bank(t):
    """Drzwi banku otwierają się same, kamera wpada za panami do środka · bohater na podium wkłada kapelusz z piórami · trzej panowie biją się o ostatnie krzesło ·
    młotek na „market”, licznik £ pędzi do 200,000 i staje · spada „6%” · bohater podnosi obligację do kamery."""
    if t < WPAD:
        return wejscie(t)
    kam = kam_sala(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((52, 92, 74), 33)
    for x in (-1200, 100, 1400):
        klad(can, sciana_b(), x, 900, kam, 0.9)
    klad(can, posadzka(), 560, 846, kam, 1)
    for x in (-160, 1290):
        klad(can, zyrandol(), x, -60, kam, 0.96, 1.6 * math.sin(t * 1.9 + x) + drga(t, MLOT, 3, 3, 3), 0.9, 0.9)
    # licznik na łańcuchach
    ws = drga(t, MLOT, 1.6, 4, 4) + drga(t, STOP_, 3, 4, 4)
    if t > STOP_:
        q = back(pr(t, STOP_, 0.18), 1.6) * (1 - 0.5 * pr(t, SZESC + 0.4, 0.4))
        klad(can, M.promienie((236, 214, 130)), LX, LY, kam, 1, t * 16, 0.95 * q, 0.62 * q)
    from wspolne import sznur
    for z in (-1, 1):
        sznur(can, kam, (LX + z * 250, -260), (LX + z * 250, LY - 46), 5, ZLOTO)
    T.licznik(can, kam, LX, LY + drga(t, STOP_, 10, 4, 5), kwota(t), 0.98, t, LICZ < t < STOP_)
    if t > SZESC - 0.16:
        y = tor(t, [(SZESC - 0.16, -160), (SZESC, 368, wej), (SZESC + 0.2, 356, back)])
        for z in (-1, 1):
            sznur(can, kam, (LX + z * 70, LY + 74), (LX + z * 70, y - 50), 4)
        klad(can, T.karta("6 %", 104, KREM, CZERW, 300, 150), LX, y, kam, 1.01, drga(t, SZESC, 9, 3, 3), 1, 1)
    # podium i bohater
    bohater_ba(can, t, v, kam)
    panowie(can, t, v, kam)
    for j in range(16):  # obligacje fruwają po młotku
        u = t - MLOT - 0.05 * (j % 6) - 0.02 * j
        if u > 0:
            vx, vy = -760 + 74 * ((j * 7) % 16), 420 + 50 * (j % 5)
            pod = 940 + (j * 29) % 50
            x, y = MOW - 40 + vx * u, 640 - vy * u + 620 * u * u
            if y > pod and u > 0.6:
                kl = (vy + math.sqrt(vy * vy + 2480 * (pod - 640))) / 1240
                klad(can, T.obligacja(), MOW - 40 + vx * kl, pod, kam, 1.04, (j * 41) % 50 - 25, 0.34, 0.16)
            else:
                klad(can, T.obligacja(), x, y, kam, 1.04 if j % 3 else 1.1, 260 * u * (1 if j % 2 else -1), 0.34, 0.34 * (0.35 + 0.65 * abs(math.cos(u * 6 + j))))
    for j in range(18):  # monety na „pounds”
        u = t - STOP_ - 0.012 * j
        if 0 < u < 1.4:
            a = -2.9 + 0.155 * j
            klad(can, T.moneta(int(t * 14 + j) % 2), LX + 620 * u * math.cos(a), LY + 14 + 560 * u * math.sin(a) + 900 * u * u, kam, 1.08, 200 * u, 1.1, 1.1)
    winieta(can, (12, 30, 22), 140)
    im = koniec(can, kam)
    return M.smuga(im, kam_sala(t - 1 / 24), kam) if t > WPAD + 0.05 else im


def panowie(can, t, v, kam):
    """Jedno wolne krzesło i trzech chętnych: dobiegają, przeciągają je, lądują na nim wszyscy trzej jeden na drugim."""
    DOB, STOS_ = WPAD + 0.06, 4.36
    sz = math.sin(t * 13) if 1.7 < t < STOS_ - 0.2 else 0
    kx = KRZ + 34 * sz
    for x in (-230, -76):  # zajęte krzesła w rzędzie: siedzą tam worki i kapelusz
        klad(can, krzeslo(), x - 60, 950, kam, 1, 0, 0.72, 0.72)
        klad(can, RZ.worek(x % 2), x - 60, 950 - 134, kam, 1, 4 * math.sin(t * 9 + x) * (t > MLOT), 0.66, 0.66)
    klad(can, krzeslo(), kx, 952, kam, 1, 7 * sz, 0.86, 0.86)
    s = 0.56
    for i, (kto, z) in enumerate((("bankier0", -1), ("bankier1", 1), ("bankier2", 0))):
        cel = KRZ + (-206, 200, 0)[i]
        if t < DOB + 0.5:
            u = pr(t, DOB + 0.05 * i, 0.44)
            x = lerp(-560 - 130 * i, cel, u)
            if u < 1:
                T.idzie(can, t, kam, kto, x, 958, s, 1, 2.8, 0.2 * i, "radosc", "gora")
                continue
        if t > STOS_:  # stos na krześle
            u = back(pr(t, STOS_ + 0.10 * i, 0.24), 1.5)
            x0, y0 = cel, 958
            x1, y1 = KRZ + (-10, 16, 0)[i], 958 - (108, 196, 296)[i]
            x, y = lerp(x0, x1, u), lerp(y0, y1, u) - 130 * math.sin(math.pi * min(1, u))
            p = dict(s=s, mina="radosc" if t > STOP_ else "zdziwienie", kuc=70 * u, stopy=((-70, 0 + 20 * i), (70, 0 + 20 * i)), bok=False, grot=(-8, 9, 0)[i] + 3 * math.sin(t * 7 + i), wP=(196, -430 - 30 * math.sin(t * 13 + i)), wL=(-196, -430 + 30 * math.sin(t * 13 + i)), dP="otwarta", dL="otwarta", sq=-0.05 * drga(t, STOS_ + 0.1 * i + 0.24, 1, 4, 6), skok=16 * abs(math.sin((t - STOP_) * 9 + i)) * (t > STOP_))
            M.cala(can, t, v, kam, kto, x, y, p)
        elif i < 2:  # przeciąganie krzesła
            chw = (kx + z * 46, 952 - 226)
            x = cel + 22 * sz
            p = dict(s=s, lean=z * (9 + 4 * sz * z), kuc=26, stopy=((-60 + z * 20, 0), (60 + z * 20, 0)), mina="neutral", wz=-z, grot=-z * 4 + 3 * sz)
            p["P" if z < 0 else "L"] = (chw,)
            p["wL" if z < 0 else "wP"] = (z * 214, -30 + 20 * sz)
            if t < 1.7:
                p.pop("P" if z < 0 else "L")
            M.cala(can, t, v, kam, kto, x, 958, p)
        else:  # trzeci skacze za krzesłem
            pass
    if DOB + 0.5 < t <= STOS_:
        T.stoi(can, kam, "bankier2", KRZ + 330, 958 - 40 * abs(math.sin(t * 8)), s, -1, "zdziwienie", "machac", wz=1, rot=4 * math.sin(t * 8))


def bohater_ba(can, t, v, kam):
    """Na podium: wkłada kapelusz z piórami, bije młotkiem, na końcu pokazuje obligację."""
    zie = 940
    pas = zie - (M.BIODRO - 4) * S
    p = dict(s=S, kap=t > KAPEL + 0.02, sq=0.008 * math.sin(t * 3))
    mina = "neutral" if t < KAPEL + 0.2 or MLOT - 0.5 < t < MLOT or t > OBL + 0.24 else "radosc"
    wz = (-6, 0) if t < KAPEL else (0.01, 0) if t < 2.4 or t > OBL + 0.2 else (-6, 3) if t < LICZ else (-6, -6)
    # dłonie: kapelusz z góry na głowę, młotek, obligacja
    k_y = tor(t, [(WPAD, 0), (KAPEL - 0.18, 0), (KAPEL, 1, wej), (9, 1)])
    p.update(mina=mina, wz=wz, mrug=mina == "neutral" and mrugniecie(t, 1.3, KAPEL + 0.1, 2.9, OBL + 0.5), grot=tor(t, [(KAPEL, 0), (KAPEL + 0.07, 5, wyh), (KAPEL + 0.24, 0), (LICZ, 0), (LICZ + 0.16, -8), (STOP_, -8), (STOP_ + 0.16, 0), (9, 0)]) + szum(t, 3, 1.0),
             kuc=8 * drga(t, KAPEL, 1, 4, 6))
    if t < KAPEL + 0.16:
        u, w = tor(t, [(WPAD, (150, -250)), (1.30, (204, -540)), (KAPEL - 0.18, (204, -590)), (KAPEL, (196, -520), wej), (KAPEL + 0.16, (196, -510))])
        p.update(wP=(u, w), wL=(-u, w))
    elif t < 2.44:
        b = back(pr(t, KAPEL + 0.16, 0.18), 1.8)
        p.update(wP=(lerp(196, 236, b), lerp(-510, -290, b)), wL=(lerp(-196, -236, b), lerp(-510, -290, b)), dP="otwarta", dL="otwarta")
    elif t < LICZ:
        u, w = tor(t, [(2.44, (150, -40)), (MLOT - 0.34, (206, -420)), (MLOT - 0.12, (190, -560)), (MLOT, (70, -96), wej), (MLOT + 0.30, (70, -96)), (LICZ, (150, -200))])
        u2, w2 = tor(t, [(2.44, (-236, -290)), (2.70, (-128, 20)), (9, (-128, 20))])
        p.update(wP=(u, w), wL=(u2, w2), lean=tor(t, [(MLOT - 0.2, 0), (MLOT - 0.1, 6), (MLOT, -9, wej), (MLOT + 0.3, -3), (LICZ, 0)]))
    elif t < OBL - 0.12:
        k = pr(t, LICZ, 0.16)
        p.update(wL=(lerp(-128, -262, k), lerp(20, -330, k)), dL="otwarta", wP=(150 - 20 * k, -200 + 220 * k), skok=22 * abs(math.sin(t * 9)) * (t > STOP_))
        if t > STOP_:
            p.update(wP=(206, -440 - 30 * math.sin(t * 17)), dP="otwarta", wL=(-206, -440 + 30 * math.sin(t * 17)))
    else:
        k = back(pr(t, OBL - 0.12, 0.22), 1.6)
        p.update(wP=(lerp(150, 118, k), lerp(40, -150, k)), wL=(lerp(-150, -190, k), lerp(40, -150, k)))

    def rzeczy(c, info):
        if t > KAPEL - 0.02:
            T.na_glowie(c, kam, info, S, rot=p.get("lean", 0) + p["grot"], sk=0.92)
        elif t < KAPEL:
            a, b = info["rece"]["L"]["dlon"], info["rece"]["P"]["dlon"]
            klad(c, T.kapelusz(), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + lerp(12, -84 * S, pr(t, WPAD + 0.1, 0.25)), kam, 1, 2 * math.sin(t * 9), 0.92 * S, 0.92 * S)
        if 2.44 < t < LICZ:
            d = info["rece"]["P"]["dlon"]
            kat = tor(t, [(2.44, -60), (MLOT - 0.12, -110), (MLOT, 160, wej), (LICZ, 150)])
            klad(c, mlotek(), d[0], d[1], kam, 1.0, kat, 0.74, 0.74)
        if t > OBL - 0.12:
            a, b = info["rece"]["L"]["dlon"], info["rece"]["P"]["dlon"]
            klad(c, T.obligacja(), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 4, kam, 1.0, 1.5 * math.sin(t * 2.4), 0.56, 0.56)
    if t > KAPEL + 0.1 and t < 2.5:
        q = back(pr(t, KAPEL + 0.02, 0.18), 1.6)
        klad(can, M.promienie((236, 214, 130)), HX, 560, kam, 1, t * 20, 0.5 * q, 0.5 * q)
    x = tor(t, [(WPAD, HX), (OBL - 0.14, HX), (OBL + 0.12, HX - 90, wyh), (9, HX - 90)])
    if t < OBL - 0.14:
        M.cialo(can, t, v, kam, x, zie, p, rzeczy)
        klad(can, mownica(), MOW, 954 - 6 * abs(drga(t, MLOT, 1, 5, 6)), kam, 1.0, drga(t, MLOT, 1.4, 5, 6), 0.80, 0.72)
    else:
        klad(can, mownica(), MOW, 954, kam, 1.0, 0, 0.80, 0.72)
        M.cialo(can, t, v, kam, x, zie + 16, p, rzeczy)
    M.kurzy(can, t, MLOT, MOW, 728, kam, 0.6, ton=(0.86, 1.0, 0.86))


def dz_bank(S_):
    from dzwieki import dzwon, moneta, papier, pop, skrzyp, stuk, swist, szum as sz, ton
    S_.dodaj(sz(S_.T, 120, 800), 0, 0.03)
    S_.dodaj(skrzyp(200, 0.34), OTW - 0.04, 0.34, BX)
    S_.dodaj(stuk(100, 0.24), OTW + 0.2, 0.7, BX)
    for j, f in enumerate((523, 659, 784)):
        S_.dodaj(dzwon(f, 1.0, 4), OTW + 0.1 + 0.06 * j, 0.10, BX)
    for j in range(6):
        S_.dodaj(stuk(270 + 30 * (j % 2), 0.05), OTW + 0.24 + 0.07 * j, 0.2, 500 - 40 * j)
    S_.dodaj(swist(0.3, 200, 2000), WPAD - 0.2, 0.42)
    S_.dodaj(swist(0.16), KAPEL - 0.16, 0.22, HX)
    S_.dodaj(pop(240), KAPEL, 0.4, HX)
    for j, f in enumerate((784, 988, 1318)):
        S_.dodaj(dzwon(f, 0.8, 5), KAPEL + 0.06 + 0.05 * j, 0.11, HX)
    for j in range(8):
        S_.dodaj(skrzyp(250 + 30 * (j % 3), 0.16), 1.74 + 0.24 * j, 0.10, KRZ)
        S_.dodaj(stuk(200 + 20 * (j % 2), 0.07), 1.80 + 0.24 * j, 0.14, KRZ)
    S_.dodaj(stuk(140, 0.24), MLOT, 0.95, MOW)
    S_.dodaj(ton(90, 60, 0.4, 7), MLOT, 0.3, MOW)
    for j in range(8):
        S_.dodaj(papier(0.09), MLOT + 0.06 + 0.07 * j, 0.18, 900 - 70 * j)
    for j in range(26):
        u = (j / 26) ** 0.62
        S_.dodaj(stuk(700 + 16 * j, 0.03), LICZ + (STOP_ - LICZ) * u, 0.18, 560)
    for i in range(3):
        S_.dodaj(stuk(150 + 20 * i, 0.14), 4.36 + 0.10 * i + 0.24, 0.35, KRZ)
    S_.dodaj(dzwon(1046, 1.4, 3), STOP_, 0.3, 560)
    S_.dodaj(stuk(120, 0.2), STOP_, 0.5, 560)
    for j in range(12):
        S_.dodaj(moneta(2200 + 140 * (j % 6)), STOP_ + 0.08 + 0.06 * j, 0.10, 100 + 90 * j)
    S_.dodaj(swist(0.16), SZESC - 0.16, 0.24, 560)
    S_.dodaj(stuk(180, 0.16), SZESC, 0.6, 560)
    S_.dodaj(papier(0.2), OBL - 0.1, 0.4, HX)
    S_.dodaj(swist(0.5, 200, 1400), 7.3, 0.22)


UJECIA = {"bank": (bank, dz_bank)}
