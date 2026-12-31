"""Miejsce „ksiazka”: wielka otwarta książka z rozkładankami (stawka). Lewa strona: październik i bank; prawa: wiosna, statek, rodzina we mgle."""
import math

import rzeczy as RZ
from rysunki_kraj import hat, kawalek, klej, napis, nowy, pr_
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, plotno, pr, sh, sznur, tor, wej, winieta, wklej, wyh, zrob

RY = arkusz()


@RY
def polka():
    """Regał z książkami w tle. Kotwica: środek dołu."""
    import random
    w, h, r = 2000, 760, random.Random(5)
    im = kawalek(w, h, pr_(-6, -6, w + 6, h + 6), (58, 84, 104), 11, edge=0)
    for rz in range(3):
        y1 = 236 + rz * 250
        x = -10
        while x < w:
            ww, hh = r.uniform(24, 52), r.uniform(140, 206)
            if r.random() < 0.07:
                x += 34
            kol = r.choice(((96, 136, 156), (74, 108, 132), (148, 176, 176), (112, 128, 150), (200, 188, 158), (86, 116, 122)))
            im = wklej(im, kawalek(ww + 4, hh + 4, pr_(2, 2, ww + 2, hh + 2), sh(kol, 0.8), int(x) + 50 + rz, "gladki", edge=2), x, y1 - hh)
            RZ.kr(im, [((x + 6, y1 - hh + q), (x + ww - 4, y1 - hh + q)) for q in (18, 26, hh - 26)], (226, 206, 150), 0.6, 2.4)
            x += ww
        im = klej(im, kawalek(w, h, pr_(-6, y1, w + 6, y1 + 26), (112, 86, 70), 13 + rz, edge=3))
    return zrob(im, (w / 2, h), 1.0, kontur=0)[0]


@RY
def ksiega():
    """Otwarta księga leżąca na stole (trapez dwóch stron). Kotwica: grzbiet u góry."""
    w, h, cx = 2160, 300, 1080
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, [(50, 20), (w - 50, 20), (w - 4, 286), (4, 286)], (128, 52, 48), 21, edge=4))
    for z in (-1, 1):
        for j in range(3):
            q = [(cx, 24 + j), (cx + z * 300, 6 + j * 2), (cx + z * 990 - z * j * 6, 14 + j * 2), (cx + z * 1050 - z * j * 6, 262 - j * 7), (cx + z * 320, 252 - j * 7), (cx, 276 - j * 7)]
            im = klej(im, kawalek(w, h, q, sh((244, 232, 200), 0.86 + 0.07 * j), 22 + j + z, "gladki", edge=3), 0.3)
        RZ.kr(im, [((cx + z * (60 + 40 * (j % 2)), 60 + j * 26), (cx + z * (940 + j * 9), 52 + j * 26)) for j in range(7)], (170, 150, 116), 0.35, 3)
    RZ.kr(im, [((cx, 26), (cx, 262))], (120, 96, 70), 0.9, 6)
    return zrob(im, (cx, 24), 1.0, kontur=3)[0]


@RY
def strona():
    """Przewracana kartka. Kotwica: grzbiet na dole."""
    w, h = 1000, 640
    im = kawalek(w, h, krzywa([(4, 30), (300, 6), (984, 20), (994, 610), (300, 622), (4, 634)], 4), (246, 236, 206), 31, "gladki", edge=5)
    RZ.kr(im, [((70, 80 + j * 40), (930 - 60 * (j % 3), 74 + j * 40)) for j in range(13)], (170, 150, 116), 0.45, 5)
    return zrob(im, (4, 634), 1.0, kontur=2.8)[0]


@RY
def obligacja():
    """Papier dłużny. Kotwica: środek."""
    im = kawalek(190, 124, pr_(6, 6, 184, 118), (250, 243, 222), 41, "gladki", edge=3)
    RZ.kr(im, [((18, 18), (172, 18)), ((172, 18), (172, 106)), ((172, 106), (18, 106)), ((18, 106), (18, 18))], (64, 118, 96), 0.9, 3)
    napis(im, "BOND", 95, 50, 40, (48, 62, 54))
    RZ.kr(im, [((40, 82), (150, 82)), ((40, 94), (118, 94))], (70, 60, 50), 0.6, 2.4)
    return zrob(im, (95, 62), 1.0, kontur=2.4)[0]


@RY
def trap():
    """Trap: deska ze szczeblami, 300 długości. Kotwica: górny koniec."""
    im = kawalek(330, 40, pr_(6, 8, 324, 32), (176, 122, 74), 51, edge=3)
    RZ.kr(im, [((26 + j * 26, 9), (26 + j * 26, 31)) for j in range(12)], (92, 58, 38), 0.9, 5)
    return zrob(im, (10, 20), 1.0, kontur=2.6)[0]


@RY
def piasek():
    """Brzeg na prawej stronie książki. Kotwica: lewy górny róg."""
    w, h = 820, 180
    im = kawalek(w, h, krzywa([(4, 176), (30, 84), (110, 38), (260, 16), (480, 12), (816, 8), (816, 176)], 4), (226, 206, 164), 61, edge=4)
    hat(im, 120, 60, 36, 18, 0.5, 16, 8, (150, 122, 84), 0.5, 2)
    return zrob(im, (4, 12), 1.0, kontur=2.6)[0]


# ---------- stawka ----------
BANK_, PAZ, WOR, TAB, BON, PAN, WIO, STAT, TRAP_, ROD, MGLA = 0.20, 0.50, 1.55, 2.30, 3.60, 5.00, 5.42, 5.20, 6.45, 6.60, 8.55
WORKI = [(-250, 0), (-150, 0), (-50, 0), (-200, 92), (-100, 92), (-150, 184)]
RODZ = [("ojciec", 0.0, 0.46, 0), ("matka", 0.42, 0.42, 1), ("dziecko", 0.86, 0.32, 2)]


def stawka(t):
    """Kartka się przewraca, wstaje bank · na „October” spada kartka kalendarza · worki spadają na stos, nad bankiem rośnie £200,000 · na „debt” z drzwi lecą obligacje ·
    kamera jedzie w prawo · na „spring” druga kartka · statek dobija, spada trap, rodzina z walizkami schodzi i wchodzi we mgłę, dziecko się ogląda."""
    kam = Kamera(*tor(t, [(0, (150, 600, 1.02)), (0.9, (60, 596, 1.10)), (PAN - 0.2, (20, 600, 1.18)), (PAN + 1.0, (860, 600, 1.10)), (MGLA, (980, 606, 1.16)), (11.2, (1030, 606, 1.20))]),
                 5 * sum(drga(t, WOR + 0.3 + j * 0.30, 1, 9, 12) for j in range(6)), 0)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((58, 84, 104), 22)
    klad(can, RZ.odcien(polka(), (0.62, 0.66, 0.72)), 460, 800, kam, 0.5, 0, 1.12)
    klad(can, RZ.odcien(RZ.bruk((132, 92, 70), 3), (0.55, 0.5, 0.5)), 400, 1130, kam, 0.9)
    klad(can, ksiega(), 400, 760, kam, 1)
    # lewa strona: bank
    klad(can, RZ.bank(), 60, 860, kam, 1, 0.5 * math.sin(t * 1.1) + drga(t, BANK_ + 0.3, 3, 2, 4), 0.68, 0.68 * back(pr(t, BANK_, 0.45), 1.6))
    if t > TAB:
        klad(can, RZ.tabliczka("£200,000", 78, (250, 243, 222), (62, 118, 84), (224, 176, 74)), 96, 262, kam, 1.02, drga(t, TAB + 0.3, 4, 2.4, 3) + 0.8 * math.sin(t * 2), 0.80 * back(pr(t, TAB, 0.4), 1.8), 0.80 * back(pr(t, TAB, 0.4), 1.8))
    for j, (x, y) in enumerate(WORKI):
        t0 = WOR + j * 0.30
        if t > t0:
            yy = lerp(60, 930 - y * 0.84, wej(pr(t, t0, 0.30)))
            s = 0.92 * (1 + 0.16 * drga(t, t0 + 0.30, 1, 4, 8))
            klad(can, RZ.worek(j % 2), x - 60, yy, kam, 1.03, (-6, 4, 7, -5, 5, 3)[j], 0.92 * 2 - s, s)
    for j in range(5):  # obligacje wylatują z drzwi
        u = pr(t, BON + j * 0.17, 1.15)
        if 0 < u < 1:
            klad(can, obligacja(), 60 + (200 + 60 * j) * u + 18 * math.sin(u * 9 + j), 760 - 330 * math.sin(math.pi * u * 0.72) + 210 * u * u, kam, 1.05, 40 * math.sin(u * 6 + j), 0.62 * min(1, u * 6), 0.62)
    # prawa strona: morze, statek, brzeg
    m = back(pr(t, PAN - 0.35, 0.5), 1.4)
    if m > 0:
        xs = lerp(580, 706, ease(pr(t, STAT, 1.15))) + 4 * math.sin(t * 1.3)
        klad(can, RZ.fala(1, (96, 164, 178), True), 1240, 846 + 5 * math.sin(t * 1.9), kam, 1, 0, 0.42, 0.7 * m)
        klad(can, RZ.statek(), xs, 884 + 4 * math.sin(t * 1.7), kam, 1, 1.4 * math.sin(t * 1.4), 0.70 * m, 0.70 * m)
        klad(can, piasek(), 960, 856, kam, 1, 0, 0.62, m)
        for z, (x0, s0) in enumerate(((750, 0.36), (650, 0.38))):
            klad(can, RZ.fala(z, (96, 164, 178), True), x0 + 14 * math.sin(t * 1.6 + z * 2), 884 + 26 * z + 4 * math.sin(t * 2.1 + z), kam, 1.01, 0, s0, 0.55 * m)
    if t > TRAP_:
        klad(can, trap(), 866, 790, kam, 1.01, lerp(-70, 24, wej(pr(t, TRAP_, 0.22))) + drga(t, TRAP_ + 0.22, 5, 5, 8), 0.86, 0.86)
    mg = [(1560, 760, 1.2, 0), (1530, 790, 1.15, 1), (1350, 850, 1.1, 0), (1180, 925, 0.8, 1)]
    for i, (x, y, s, r) in enumerate(mg[:1]):
        klad(can, RZ.mgla(r), x + 18 * math.sin(t * 0.8), y, kam, 1, 0, s, 1.4 * s, clamp((t - PAN) / 0.8) * 0.95)
    for kto, od, s, w in RODZ:
        u = pr(t, ROD + od, (3.5, 3.1, 2.7)[w])
        if u <= 0:
            continue
        x = lerp(860, (1480, 1330, 1180)[w], u)
        zie = 800 + 118 * clamp((x - 866) / 250)
        krok = t * 9 + od * 3 if u < 1 else None
        p = dict(s=s, dy=-5 * abs(math.sin(t * 9 + od * 3)) * (u < 1), lean=3 * (u < 1), mina="radosc" if t < 8.2 + od * 0.4 else "zdziwienie", wz=1, mrug=False)
        dl = (x - 40 * s, zie - 268 * s)
        dp = (x + 120 * s, zie - 268 * s)
        p.update(L=((dl[0] - 80 * s, dl[1]), 1), P=(dp, -1))
        if kto == "dziecko" and t > 9.5:
            p.update(odb=True, wz=1)
        RZ.stoi(can, v, kam, kto, x, zie, p, krok, lambda c, i, w=w, s=s: klad(c, RZ.walizka(w), *i["rece"]["P"]["dlon"], kam, 1, 5 * math.sin(t * 9), 0.62 * s / 0.42, 0.62 * s / 0.42))
    for i, (x, y, s, r) in enumerate(mg[1:]):  # mgła przed rodziną
        a = pr(t, MGLA - 0.7 + 0.45 * i, 1.5)
        klad(can, RZ.mgla(r), x + 220 * (1 - ease(a)) + 16 * math.sin(t * 0.9 + i * 2), y + 60 * (1 - ease(a)), kam, 1.06, 0, s, s * 1.25, clamp(a * 1.6) * 0.90)
    # kalendarz na sznurku, wspólny ruch
    for txt, z, x, t0 in (("OCTOBER", 0, -250, PAZ), ("SPRING", 1, 1130, WIO)):
        if t > t0:
            y = tor(t, [(t0, 0), (t0 + 0.24, 252, wej), (t0 + 0.5, 238, back)]) + drga(t, t0 + 0.24, 10, 3, 5)
            sznur(can, kam, (x, 0), (x, y + 6))
            klad(can, RZ.kartka_kal(txt, z), x, y, kam, 1.02, 1.6 * math.sin(t * 1.8) + drga(t, t0 + 0.24, 7, 2, 2.6), 1.0, 1.0)
    if t < 0.42:  # kartka przewraca się na lewo
        q = math.cos(math.pi * ease(pr(t, -0.12, 0.54)))
        klad(can, strona(), 400, 780, kam, 1.03, 0, q, 1 + 0.12 * (1 - abs(q)))
    winieta(can, (12, 20, 32), 150)
    return koniec(can, kam)


def dz_stawka(S):
    from dzwieki import dzwon, fale, moneta, papier, pop, skrzyp, stuk, swist
    S.dodaj(papier(0.42), 0, 0.5)
    S.dodaj(swist(0.35), 0.02, 0.3)
    S.dodaj(stuk(150, 0.18), BANK_ + 0.28, 0.4, 60)
    for x, t0 in ((-250, PAZ), (1130, WIO)):
        S.dodaj(swist(0.2), t0, 0.24, x)
        S.dodaj(stuk(260, 0.1), t0 + 0.24, 0.34, x)
    for j in range(6):
        S.dodaj(stuk(95 + 8 * j, 0.2), WOR + 0.30 + j * 0.3, 0.5, -200)
        S.dodaj(moneta(2300 + 130 * j), WOR + 0.31 + j * 0.3, 0.14, -200)
    S.dodaj(pop(360), TAB, 0.3, 60)
    S.dodaj(dzwon(1568, 0.9, 5), TAB + 0.2, 0.16, 60)
    for j in range(5):
        S.dodaj(papier(0.2), BON + j * 0.17, 0.24, 100 + 60 * j)
    S.dodaj(swist(0.9, 200, 1200), PAN - 0.1, 0.26)
    S.dodaj(fale(S.T - PAN), PAN, 0.10, 760)
    S.dodaj(skrzyp(190, 0.5), STAT + 0.4, 0.10, 700)
    S.dodaj(stuk(180, 0.2), TRAP_ + 0.22, 0.45, 980)
    for j in range(14):
        S.dodaj(stuk(300 + 40 * (j % 3), 0.05), ROD + 0.2 + j * 0.2, 0.12, 900 + 24 * j)
    S.dodaj(dzwon(330, 2.0, 2), MGLA + 0.6, 0.10, 1200)


UJECIA = {"stawka": (stawka, dz_stawka)}
