"""Miejsce „ulica_banku” i „bank”: butelkowa zieleń i złoto (glupcy; później bank)."""
import math

import ludzie as LD
import ruch as M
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
# słowa lektora: fools 1,5 · Fools have no money 1,9–3,3 · careful people 4,6–5,3 · love paperwork 6,1–6,9
STOP, PUSTE, ROZG, DRZWI, WYSK, LUPY, UMOWA, LAPIA, LAWINA, OKO = 1.74, 1.96, 3.42, 4.10, 4.24, 4.62, 5.34, 5.72, 6.06, 7.36
BL = [("blazen0", -150, 0.0), ("blazen1", 60, 0.28), ("blazen2", 262, 0.56)]
S, ZIE, DX = 0.60, 962, 1180
KIER_X = [(0, -700), (STOP, 420, lambda u: u), (ROZG, 420), (DRZWI - 0.10, 840, lambda u: u), (DRZWI + 0.06, 826, wyh), (9, 826)]


def kam_glupcy(t):
    x, y, z = M.kam_tor(t, [(0, (-430, 606, 1.10)), (STOP, (230, 610, 1.16), lambda u: u), (PUSTE + 0.10, (90, 640, 1.42), wyh), (PUSTE + 0.86, (110, 640, 1.46)), (PUSTE + 1.0, (260, 620, 1.50), wyh), (ROZG - 0.1, (280, 616, 1.56)), (DRZWI, (980, 590, 1.0)), (WYSK + 0.5, (980, 590, 1.02)),
                      (LUPY + 0.05, (930, 610, 1.50), wyh), (UMOWA - 0.1, (930, 612, 1.56)), (UMOWA + 0.18, (990, 562, 1.0), wyh), (OKO, (992, 562, 1.02)), (OKO + 0.18, (850, 556, 1.86), wyh), (9, (850, 556, 1.98))])
    d = 9 * math.exp(-9 * (t - DRZWI - 0.1)) * (t > DRZWI + 0.1) + 5 * math.exp(-9 * (t - LAPIA)) * (t > LAPIA)
    return Kamera(x, y, z, *M.drgniecie(d, t))


def blazny(can, t, v, kam):
    """Pierwszy żongluje, drugi robi gwiazdy, trzeci skacze; na „no money” stają w rzędzie i po kolei wywracają kieszenie."""
    s = 0.56
    for i, (kto, x, od) in enumerate(BL):
        a = PUSTE + od
        mina = "radosc" if t < a else "smutek"
        if t < STOP - 0.02:
            if i == 1:  # gwiazda przez kadr
                q = t * 1.5
                spr = M.przechodzien(kto, int(t * 10) % M.N_FAZ, "radosc", "gora")
                r = math.radians(360 * (q % 1))
                h = 497 * s
                klad(can, spr, x + h * -math.sin(r), ZIE - 40 - h + h * math.cos(r), kam, 1, math.degrees(r), s, s)
                continue
            sk = abs(math.sin(t * 6.4 + i)) * (70 if i == 2 else 14)
            p = dict(s=s, skok=sk, mina=mina, wz=1 if t < 0.8 else 0, lean=5 * math.sin(t * 6.4 + i), grot=7 * math.sin(t * 6.4 + i + 1), dP="otwarta", dL="otwarta", mrug=False)
            if i == 2:
                p["stopy"] = ((-40 - sk * 0.7, sk * 0.5), (40 + sk * 0.7, sk * 0.5))
                p["wP"], p["wL"] = (196, -470 - 60 * math.sin(t * 13)), (-196, -470 + 60 * math.sin(t * 13))
            else:
                p["wP"], p["wL"] = (206, -262 - 40 * math.sin(t * 13)), (-206, -262 + 40 * math.sin(t * 13))
            M.cala(can, t, v, kam, kto, x, ZIE - 40, p)
            if i == 0:
                for j in range(4):
                    u = (t * 1.5 + j / 4) % 1
                    klad(can, M.pilka(((196, 58, 52), (238, 190, 70), (62, 120, 134), (110, 72, 138))[j]), x + lerp(-118, 118, u), ZIE - 40 - 620 * s - 330 * 4 * u * (1 - u) * 0.75 + 60, kam, 1.02, 500 * t, 0.8, 0.8)
            continue
        k = back(pr(t, a, 0.14), 2)
        g = pr(t, a, 0.14)
        p = dict(s=s, skok=60 * math.sin(math.pi * pr(t, STOP - 0.02, 0.20)), mina=mina, wz=0, sq=-0.06 * drga(t, a, 1, 4, 6), lean=0, grot=(9 if i % 2 else -9) * k, mrug=mrugniecie(t, a + 0.4, a + 1.0), dP="otwarta", dL="otwarta",
                 kuc=tor(t, [(STOP, 0), (STOP + 0.2, 26), (STOP + 0.32, 0, back), (a, 0), (a + 0.1, 30), (a + 0.3, 14)]))
        a_, b_ = tor(g, [(0, (196, -470)), (0.5, (268, -200)), (1, (170, -70))])
        p["wP"], p["wL"] = (a_, b_), (-a_, b_)

        def kiesz(c, info, x=x, s=s, a=a, p=p):
            if t > a:
                q = back(pr(t, a, 0.16), 2.6)
                pas = ZIE - 40 - (M.BIODRO - 4) * s + p["kuc"]
                for z in (-1, 1):
                    klad(c, RZ.kieszen(), x + z * 76 * s, pas - 34 * s, kam, 1, -z * 26 + drga(t, a + 0.08, 26, 3, 3), 0.95 * q, 0.95 * q)
        M.cala(can, t, v, kam, kto, x, ZIE - 40, p, kiesz)
        M.kurzy(can, t, STOP + 0.18, x, ZIE - 34, kam, 0.6, ton=(0.86, 1.0, 0.86))
        if i == 2 and t > a + 0.2:
            u = t - a - 0.2
            klad(can, RZ.cma(int(t * 14) % 2), x + 40 + 110 * u + 16 * math.sin(u * 9), ZIE - 250 - 210 * u + 14 * math.cos(u * 11), kam, 1.05, 12 * math.sin(u * 7), 0.76, 0.76)


KARTKA = dict(bankier1=(("L", -1),), bankier2=(("P", 1),), bankier0=())  # kartki tylko w zewnętrznych rękach, żeby było widać wszystkie trzy twarze
PAN = [("bankier1", -128, 0.10, 0.55), ("bankier2", 138, 0.20, 0.55), ("bankier0", 14, 0.0, 0.52)]


def panowie(can, t, v, kam, konc):
    """Trzej ostrożni: wyskakują, lustrują przez lupy, potem rzucają się na umowę i skaczą z radości."""
    for kto, dx, od, s in PAN:
        u = back(pr(t, WYSK + od, 0.24), 2.2)
        if t < WYSK + od:
            continue
        x, zie = DX + dx + 60 * (1 - u), 950
        pas = zie - (M.BIODRO - 4) * s
        lu = back(pr(t, LUPY + od * 0.7, 0.16), 2) * (1 - pr(t, UMOWA + 0.12, 0.14))
        zl = pr(t, LAPIA - 0.06 + od * 0.5, 0.14)
        rad = t > LAPIA + od * 0.4
        sk = 34 * abs(math.sin((t - LAPIA) * 8.5 + od * 12)) if rad and t < OKO + 0.5 else 0
        p = dict(s=s, skok=sk, dy=70 * (1 - u), lean=-9 * lu - 5 * zl, grot=-7 * lu + 6 * math.sin(t * 9 + od * 20) * rad, mina="radosc" if rad else "zdziwienie" if UMOWA + 0.05 < t else "neutral", wz=-1, mrug=mrugniecie(t, 4.5 + od, 5.1 + od))
        lx, ly = x - 214 * s - 14 * math.sin(t * 5 + od * 9), pas - 440 * s + 12 * math.sin(t * 4 + od * 7)
        if lu > 0.05:
            p["L"] = ((lerp(x - 120 * s, lx + 8, lu), lerp(pas + 20, ly + 118, lu)),)
        if rad:  # każdy trzyma swoje kartki nad głową
            p["wL"], p["wP"] = (-196, -470 - 50 * math.sin(t * 17 + od * 20)), (196, -470 + 50 * math.sin(t * 17 + od * 20))
            if kto == "bankier0":  # środkowy macha jedną pięścią, drugą ma na biodrze: widać twarz sąsiada
                p["wP"] = (150, -40 + 12 * math.sin(t * 17))
        elif zl > 0:
            p["L"] = ((lerp(x - 120 * s, konc[0], zl), lerp(pas + 20, konc[1], zl)),)

        def kartki(c, info, od=od, s=s):
            if rad:
                for kl, z in KARTKA[kto]:
                    d = info["rece"][kl]["dlon"]
                    klad(c, zakladka(0), d[0] - 40 + z * 26, d[1] - 74, kam, 1.0, z * 14 + 8 * math.sin(t * 12 + od * 9), 0.8, 0.62)
        M.cala(can, t, v, kam, kto, x, zie, p, kartki)
        if lu > 0.05:
            M.lupa_(can, kam, lx, ly, 10, 0.70)


def glupcy(t):
    """Bohater maszeruje, kamera z nim, mija trzech błaznów: jeden żongluje, drugi robi gwiazdy, trzeci skacze mu przed nosem · staje · na „no money” wywracają kieszenie jeden po drugim, z ostatniej wylatuje ćma, on patrzy na nas ·
    biegnie do banku, drzwi wylatują, wyskakują trzej panowie i lustrują go przez lupy · na „paperwork” strzela harmonijką umowy, łapią ją i skaczą, z nieba sypią się kartki · najazd: bohater patrzy na nas, za nim zabawa."""
    kam = kam_glupcy(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((150, 184, 158), 31)
    klad(can, RZ.odcien(D.katedra(), (0.86, 1.18, 0.92)), 120, 900, kam, 0.45, 0, 1.0, 1.0)
    for i, (n, x, s) in enumerate(((2, -940, 1.0), (3, -730, 0.95), (1, -520, 1.0), (0, -300, 0.92), (3, -90, 1.05), (2, 150, 1.06), (1, 370, 0.98), (0, 590, 0.9), (3, 1290, 1.0), (2, 1500, 1.0), (1, 1720, 1.0))):
        klad(can, RZ.odcien(D.dom(n), (0.92, 1.12, 0.92)), x, 900, kam, 0.72, 0, s, s)
    for x in (-500, 1500):
        klad(can, RZ.odcien(RZ.bruk(), (1.12, 1.22, 0.98)), x, 850, kam, 1, 0, 1.08, 1)
    for i, (kto, x0, z, od) in enumerate((("matka", 700, -1, 0.1), ("ojciec", -900, 1, 0.5), ("dziecko", 420, -1, 0.7))):  # przechodnie w głębi
        M.idzie(can, t, kam, kto, x0 + z * 190 * t, 868, 0.36 if kto != "dziecko" else 0.27, z, 1.7, od, 0.92, ton=(0.86, 0.98, 0.86))
    klad(can, portal(), DX, 950, kam, 1, 0, 0.98, 0.98)
    # harmonijka: od dłoni bohatera do panów
    x_b = tor(t, KIER_X)
    pas_b = ZIE + 16 - (M.BIODRO - 4) * S
    rz = back(pr(t, UMOWA, 0.26), 1.8)
    dlb = (x_b + 176 * S, pas_b - 220 * S)
    konc = (lerp(dlb[0] + 30, DX - 96, rz), lerp(dlb[1], 724, rz))
    otwor = [round(kam.pkt(DX + z * 222, 0)[0]) for z in (-1, 1)]
    boki = [(b, can.crop(b)) for b in ((0, 0, max(1, min(can.width, otwor[0])), can.height), (max(0, min(can.width - 1, otwor[1])), 0, can.width, can.height))]
    panowie(can, t, v, kam, konc)
    if t < LUPY - 0.1:
        for b, im in boki:  # dopóki stoją w drzwiach, nikt nie wystaje poza otwór (Wytyczne 1.1)
            can.paste(im, b[:2])
    for z in (-1, 1):
        o = 1 - 0.80 * back(pr(t, DRZWI + 0.02, 0.14), 2.2) + 0.03 * drga(t, DRZWI + 0.16, 3, 5, 5)
        klad(can, RZ.odcien(skrzydlo(), (lerp(0.7, 1, o),) * 3), DX + z * 228, 950, kam, 1.01, 0, -z * 0.97 * o, 0.98)
    M.kurzy(can, t, DRZWI + 0.08, DX, 956, kam, 1.4, 6, ton=(0.95, 1.0, 0.86))
    if t < DRZWI:
        blazny(can, t, v, kam)
    bohater_idzie(can, t, v, kam, x_b, konc)
    if t > LAWINA - 0.3:  # lawina kartek z góry, zostają na schodach
        for j, x0 in enumerate((610, 1520, 1680, 1600)):  # cztery kartki po bokach drzwi, z dala od twarzy (reżyser 1.01.2027: „deszcz latających dokumentów nadal lekko przeładowuje kadr”)
            u = t - LAWINA + 0.3 - 0.28 * j
            if u < 0:
                continue
            pod = 944 + (j * 29) % 44
            y = min(pod, 60 + 560 * u + 90 * u * u)
            lezy = y >= pod
            klad(can, zakladka((j * 3) % 2), x0 + (34 * math.sin(u * 5 + j)) * (not lezy) - 40, y, kam, 1.04 if j % 3 else 1.08, (24 * math.sin(u * 6 + j) if not lezy else (j * 31) % 60 - 30), 0.7, 0.66 if not lezy else 0.34)
    winieta(can, (12, 30, 22), 130)
    AM.zaslona(can, 1 - wyh(pr(t, -0.04, 0.30)))
    im = koniec(can, kam)
    return M.smuga(im, kam_glupcy(t - 1 / 24), kam) if t > 0.05 else im


def bohater_idzie(can, t, v, kam, x, konc):
    idzie, bieg = t < STOP, ROZG < t < DRZWI - 0.1
    p = dict(s=S, kier=1, chod=t * 1.75 if idzie else (t - ROZG) * 2.9 if bieg else None, sq=0.008 * math.sin(t * 3), dlk=92 if idzie else 108, wys=46 if idzie else 74)
    if bieg:
        p["lean"] = 9
    wz = [(0, (6, 0)), (0.72, (-6, -2)), (1.02, (6, 0)), (1.30, (6, -5)), (STOP, (-6, 2)), (PUSTE + 0.98, (0.01, 0)), (ROZG - 0.06, (6, 0)), (LUPY + 0.3, (0.01, 0)), (UMOWA - 0.12, (6, 0)), (OKO + 0.12, (0.01, 0))]
    p["wz"] = [w for a, w in wz if a <= t][-1]
    p["mina"] = "radosc" if UMOWA + 0.1 < t < OKO else "neutral"
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 0.68, 1.5, PUSTE + 0.94, 2.98, LUPY + 0.26, 7.9)
    p["grot"] = tor(t, [(0, 0), (STOP, -4), (PUSTE + 0.98, -4), (PUSTE + 1.06, 3, wyh), (PUSTE + 1.2, -4), (PUSTE + 1.32, 3), (PUSTE + 1.42, 0), (LUPY, 0), (LUPY + 0.2, -7), (UMOWA - 0.1, -5), (UMOWA, 5, wyh), (OKO, 3), (OKO + 0.1, 0)]) + szum(t, 5, 1.2)
    if DRZWI - 0.1 <= t < DRZWI + 0.4 or STOP <= t < STOP + 0.24:  # hamuje
        a = DRZWI - 0.1 if t > 3 else STOP
        k = 1 - pr(t, a + 0.16, 0.12)
        p["lean"], p["stopy"], p["bok"], p["but"] = -14 * k, ((-34 + 40 * k, 0), (34 + 60 * k, 0)), True, -14 * k
    if t < STOP and 1.24 < t:  # odsuwa skaczącego błazna wyciągniętą ręką
        p["wP"], p["dP"] = (250, -300), "otwarta"
    if UMOWA - 0.24 < t:
        k = pr(t, UMOWA - 0.24, 0.16)
        k2 = back(pr(t, UMOWA - 0.02, 0.12), 2)
        p["wP"] = (lerp(lerp(124, 150, k), 176, k2), lerp(lerp(30, -90, k), -220, k2))
        p["wL"] = (-124 - 110 * k2 * (t < OKO), lerp(30, -330, k2) if t < OKO else 26)
        if t > OKO:
            j = pr(t, OKO, 0.14)
            a, b = tor(j, [(0, (-234, -330)), (0.5, (-240, -120)), (1, (-128, 26))])
            p["wL"] = (a, b)
        p["dL"] = "otwarta" if t < OKO else "piesc"
        p["lean"] = tor(t, [(UMOWA - 0.24, 0), (UMOWA - 0.08, -9), (UMOWA + 0.04, 9, wyh), (UMOWA + 0.5, 3), (9, 2)])

    def umowa(c, info):
        if t > UMOWA - 0.06:
            a = info["rece"]["P"]["dlon"]
            harmonijka(c, kam, (a[0] + 2, a[1] - 14), konc, 5, t)
    M.cialo(can, t, v, kam, x, ZIE + 16, p, umowa)
    M.kurzy(can, t, STOP, 440, ZIE + 20, kam, 0.6, ton=(0.86, 1.0, 0.86))
    M.kurzy(can, t, DRZWI - 0.1, 850, ZIE + 20, kam, 0.7, ton=(0.86, 1.0, 0.86))


def dz_glupcy(S_):
    from dzwieki import dzwon, moneta, papier, pop, rzecz, skrzyp, stuk, swist
    import numpy as np
    S_.dodaj(swist(0.3, 200, 1600), 0, 0.4)
    for j in range(6):
        S_.dodaj(stuk(260 + 30 * (j % 2), 0.06), 0.12 + j * 0.285, 0.26, 200)
    for j in range(8):
        S_.dodaj(rzecz("dzwoneczki", dzwon(2400, 0.25, 14)), 0.1 + j * 0.21, 0.07, 60 * j)
        S_.dodaj(pop(500 + 60 * (j % 4)), 0.16 + 0.167 * j, 0.10, -100)
    S_.dodaj(skrzyp(420, 0.12), STOP, 0.14, 400)
    for i, (_, x, od) in enumerate(BL):
        S_.dodaj(stuk(230 + 30 * i, 0.1), STOP + 0.18, 0.22, x)
        S_.dodaj(pop(320 - 40 * i), PUSTE + od, 0.34, x)
        S_.dodaj(papier(0.1), PUSTE + od + 0.03, 0.24, x)
        S_.dodaj(dzwon(1900 - 300 * i, 0.4, 8), PUSTE + od + 0.10, 0.09, x)
    S_.dodaj(rzecz("swierszcz", swist(0.8), d=0.9), PUSTE + 0.56, 0.08, 300)  # cisza, aż słychać świerszcza
    for j in range(5):
        S_.dodaj(stuk(280 + 30 * (j % 2), 0.05), ROZG + 0.05 + 0.13 * j, 0.24, 450 + 90 * j)
    S_.dodaj(swist(0.5, 300, 2200), ROZG + 0.1, 0.34, 700)
    S_.dodaj(rzecz("drzwi_otw", stuk(90, 0.26)), DRZWI - 0.02, 0.8, DX)
    S_.dodaj(skrzyp(240, 0.2), DRZWI + 0.12, 0.16, DX)
    for od in (0, 0.1, 0.2):
        S_.dodaj(pop(380 + 700 * od), WYSK + od, 0.26, DX)
        S_.dodaj(dzwon(1700 + 900 * od, 0.4, 9), LUPY + od * 0.7, 0.10, DX)
    S_.dodaj(swist(0.12, 800, 4000), UMOWA - 0.08, 0.3, 900)
    for j in range(8):
        S_.dodaj(papier(0.07), UMOWA + j * 0.035, 0.36, 860 + 34 * j)
    S_.dodaj(papier(0.2), LAPIA, 0.45, DX)
    for j, f in enumerate((1046, 1318, 1568)):
        S_.dodaj(dzwon(f, 0.9, 5), LAPIA + 0.05 + 0.07 * j, 0.12)
    for j in range(16):
        S_.dodaj(papier(0.10), LAWINA + 0.11 * j, 0.06 if j % 4 else 0.15, 700 + (j * 137) % 700)
    for j in range(8):
        S_.dodaj(stuk(200 + 20 * (j % 3), 0.07), LAPIA + 0.3 + 0.185 * j, 0.16, DX)
    S_.dodaj(swist(0.2), OKO, 0.26, 850)


UJECIA = {"glupcy": (glupcy, dz_glupcy)}
