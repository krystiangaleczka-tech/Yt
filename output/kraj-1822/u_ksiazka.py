"""Miejsce „ksiazka”: wielka otwarta książka z rozkładankami (stawka). Lewa strona: październik i bank; prawa: wiosna, statek, rodzina we mgle."""
import math

import ruch as M
import rzeczy as RZ
from rysunki_kraj import hat, kawalek, klej, napis, nowy, pr_
from wspolne import (Image, ImageDraw, Kamera, Spr, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, wej, winieta, wklej, wyh, zrob)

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


@RY
def kadlub():
    """Burta statku bez masztów: zasłania nogi ludzi na pokładzie. Kotwica jak w RZ.statek."""
    q = RZ.statek()
    if q.im.size == (4, 4):
        return q
    im, y = q.im.copy(), int(q.ay - 646 * q.ppu + 512 * q.ppu)
    im.paste((0, 0, 0, 0), (0, 0, im.size[0], y))
    return Spr(im, q.ppu, q.ax, q.ay)


# ---------- stawka ----------
# słowa lektora: bank 0,7 · two hundred thousand 1,9–3,0 · debt 4,2 · spring 5,0 · families 5,7 · step off 6,5 · ship 7,7 · look for it 8,4–9,2
PAZ, BANK_, TAB, BON, STAT, WIO, DOB, TRAP_, ROD, SZUKA, MGLA = 0.06, 0.62, 3.20, 3.94, 5.02, 5.00, 6.16, 6.28, 6.42, 8.34, 8.95
S, ZIE = 0.44, 958
KUP = [("bankier0", 1.22), ("bankier2", 1.48), ("ojciec", 1.76), ("bankier1", 2.02), ("matka", 2.30), ("bankier2", 2.58)]  # klienci wbiegają, za każdego leci worek
KWOTY = ("£0", "£20,000", "£50,000", "£90,000", "£130,000", "£170,000", "£200,000")
LADUJE = [a + 0.62 for _, a in KUP]  # worek ląduje na stosie
HX = -196
RODZ = [("ojciec", 0.0, 0.36, 1318), ("matka", 0.24, 0.35, 1236), ("bankier1", 0.50, 0.36, 1160), ("dziecko", 0.80, 0.28, 1096)]
SX, SY = 850, 886  # statek przy brzegu, linia wody
UCIEKA = 6.92  # pokazał rodzinie drogę, a sam wybiega w lewo za kadr (reżyser 31.12.2026: „zrób, żeby uciekł”)


def kam_stawka(t):
    x, y, z = M.kam_tor(t, [(0, (150, 600, 1.02)), (0.34, (-60, 600, 1.10), wyh), (BANK_ + 0.3, (-60, 604, 1.12)), (1.5, (-70, 600, 1.16)), (TAB - 0.10, (-70, 588, 1.20)), (TAB + 0.10, (-90, 506, 1.46), wyh), (BON - 0.12, (-92, 502, 1.52)), (BON + 0.10, (-40, 590, 1.10)), (4.30, (60, 600, 1.08)),
                      (STAT + 0.06, (690, 600, 1.14)), (5.55, (760, 640, 1.20)), (5.72, (770, 690, 1.62), wyh), (DOB, (772, 690, 1.66)), (DOB + 0.30, (930, 620, 1.12), wyh), (7.7, (1080, 640, 1.24)), (SZUKA, (1130, 650, 1.30)), (SZUKA + 0.22, (1190, 700, 1.74), wyh), (9.5, (1184, 704, 1.80)), (9.86, (1096, 750, 2.10), wyh), (11.0, (1092, 752, 2.24))])
    w = sum(math.exp(-11 * (t - a)) * (t > a) for a in LADUJE) * 5 + 9 * math.exp(-9 * (t - BANK_ - 0.12)) * (t > BANK_ + 0.12) + 9 * math.exp(-9 * (t - DOB)) * (t > DOB) + 8 * math.exp(-9 * (t - TAB - 0.1)) * (t > TAB + 0.1)
    return Kamera(x, y, z, M.SPOKOJ * w * math.sin(t * 73), M.SPOKOJ * w * math.cos(t * 61))


def biegnie(t):
    """(x, faza chodu) bohatera: wpada z lewej, hamuje przed bankiem, potem goni obligację aż do wody."""
    x = tor(t, [(0, -640), (0.56, HX + 20, lambda u: u), (0.72, HX), (BON + 0.34, HX), (BON + 0.46, HX + 20), (STAT + 0.02, 520, lambda u: u), (STAT + 0.16, 556), (UCIEKA, 556), (UCIEKA + 0.10, 540, wej), (UCIEKA + 1.10, 20, lambda u: u)])
    f = (t * 2.7 if t < 0.56 else (t - BON - 0.34) * 2.9 if BON + 0.36 < t < STAT + 0.02 else (t - UCIEKA) * 2.9 if t > UCIEKA + 0.02 else None)
    return x, f


def wieza(j, t):
    """Worek j (od dołu) na głowie bohatera: (x, y, obrót) względem czubka głowy; wieża chwieje się tym mocniej, im wyższa."""
    ile = sum(t > a for a in LADUJE)
    ch = (0.5 + 0.55 * ile) * math.sin(t * 5.2) + sum(drga(t, a, 2.4, 3, 4) for a in LADUJE)
    return ch * (0.6 + j) * 2.0, -j * 62 - 6, ch * (0.8 + 0.5 * j) + (-5, 4, 6, -4, 5, -3)[j]


def stawka(t):
    """Kartka się przewraca, bohater wbiega po stronach książki · przed nosem wyskakuje mu bank · klienci wbiegają do banku, za każdego wylatuje worek i ląduje bohaterowi na głowie, licznik nad bankiem rośnie do £200,000 ·
    na „debt” z drzwi wylatuje obligacja, wieża się sypie, bohater biegnie za papierem na drugą stronę książki · papier składa się w statek i chlapie na wodę, on hamuje przy brzegu · na burcie wyskakują głowy ·
    statek dobija, trap, rodzina zbiega z walizkami · ojciec rozkłada mapę z dziurą, rozglądają się · mgła zabiera ich po kolei, dziecko ostatnie patrzy na nas."""
    kam = kam_stawka(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((58, 84, 104), 22)
    klad(can, RZ.odcien(polka(), (0.62, 0.66, 0.72)), 460, 800, kam, 0.5, 0, 1.12)
    klad(can, RZ.odcien(RZ.bruk((132, 92, 70), 3), (0.55, 0.5, 0.5)), 400, 1130, kam, 0.9)
    klad(can, ksiega(), 400, 760, kam, 1)
    lewa(can, t, v, kam)
    prawa(can, t, v, kam)
    # kalendarz na sznurku
    for txt, z, x, t0 in (("OCTOBER", 0, -440, PAZ), ("SPRING", 1, 1010, WIO)):
        if t > t0:
            y = tor(t, [(t0, 0), (t0 + 0.20, 262, wej), (t0 + 0.42, 238, back), (6.9, 238), (7.3, -60, wej)]) + drga(t, t0 + 0.20, 12, 3, 5)
            sznur(can, kam, (x, 0), (x, y + 6))
            klad(can, RZ.kartka_kal(txt, z), x, y, kam, 1.02, 1.8 * math.sin(t * 1.8) + drga(t, t0 + 0.20, 10, 2, 2.6), 1.0, 1.0)
    if t < 0.42:  # kartka przewraca się na lewo
        q = math.cos(math.pi * ease(pr(t, -0.12, 0.54)))
        klad(can, strona(), 400, 780, kam, 1.03, 0, q, 1 + 0.12 * (1 - abs(q)))
    winieta(can, (12, 20, 32), 150)
    im = koniec(can, kam)
    return M.smuga(im, kam_stawka(t - 1 / 24), kam) if t > 0.05 else im


def lewa(can, t, v, kam):
    if t > 8.1:  # dopiero tu cała lewa strona jest już poza kadrem
        return
    if TAB < t < BON + 0.5:  # promienie za kwotą
        q = back(pr(t, TAB, 0.22), 1.6)
        klad(can, M.promienie(), 60, 262, kam, 1, t * 16, 0.8 * q, 0.8 * q, 0.8 * (1 - pr(t, BON + 0.1, 0.3)))
    wyrz = sum(drga(t, a + 0.24, 0.05, 5, 9) for _, a in KUP) + drga(t, BON, 0.12, 4, 5)
    if t > BANK_ - 0.04:
        klad(can, RZ.bank(), 60, 866, kam, 1, drga(t, BANK_ + 0.12, 4, 3, 5), 0.68 * (1 - wyrz), 0.68 * (0.02 + 0.98 * back(pr(t, BANK_ - 0.06, 0.24), 2.4)) * (1 + 1.4 * wyrz))
    M.kurzy(can, t, BANK_ + 0.06, 60, 880, kam, 1.4, 6)
    for i, (kto, a) in enumerate(KUP):  # klienci: biegną z prawej, wpadają w ciemne drzwi
        u = pr(t, a - 0.62, 0.84)
        if 0 < u < 1:
            x = lerp(760, 60, u)
            q = pr(u, 0.90, 0.10)
            M.idzie(can, t, kam, kto, x, lerp(930, 868, ease(u)), 0.34 * (1 - 0.12 * q), -1, 3.0, i * 0.3, 1, "radosc", "gora", stoi=False, ton=(1 - 0.7 * q,) * 3 if q else None)
    # licznik nad bankiem
    if t > BANK_ + 0.26:
        n = sum(t > a for a in LADUJE)
        a = max([BANK_ + 0.26] + [q for q in LADUJE if q < t])
        if t > TAB:
            a = TAB
        s = 0.72 * back(pr(t, BANK_ + 0.26, 0.24), 2) * (1 + 0.16 * math.exp(-9 * (t - a))) * tor(t, [(TAB - 0.02, 1), (TAB + 0.14, 1.34, wyh), (BON, 1.30), (BON + 0.2, 1.0)])
        if t > TAB - 0.02 or n < 6:
            klad(can, RZ.tabliczka(KWOTY[n], 78, (250, 243, 222), (62, 118, 84), (224, 176, 74)), 60, 262, kam, 1.02, drga(t, a, 5, 3, 4) + 0.8 * math.sin(t * 2), s, s)
        else:
            klad(can, RZ.tabliczka(KWOTY[5], 78, (250, 243, 222), (62, 118, 84), (224, 176, 74)), 60, 262, kam, 1.02, 0.8 * math.sin(t * 2), s, s)
    hero(can, t, v, kam)
    # worki w locie: z drzwi łukiem na głowę
    for j, a in enumerate(LADUJE):
        t0 = a - 0.46
        if t0 < t <= a:
            u = (t - t0) / 0.46
            xw, yw, rw = wieza(j, t)
            x1, y1 = HX + xw, czub(t)[1] + yw
            klad(can, RZ.worek(j % 2), lerp(80, x1, u), lerp(760, y1, u) - 330 * 4 * u * (1 - u) * (0.55 + 0.02 * j), kam, 1.03, 260 * (1 - u), 0.52, 0.52)
    # po „debt” wieża się sypie
    a = BON + 0.24
    if t > a:
        for j in range(6):
            u = t - a - 0.05 * (5 - j)
            z = (-1, 1, -1, -1, 1, -1)[j]
            x0, y0 = HX + 6, czub(min(t, BON + 0.24 + 0.05 * (5 - j)))[1] - 6 - j * 62
            vx = z * (150 + 46 * j)
            pod = 946 + 8 * (j % 3)
            if u < 0:
                x, y, r = x0, y0, 0
            else:
                t1 = (-180 + math.sqrt(180 ** 2 + 2 * 2600 * (pod - y0))) / 2600 if pod > y0 else 0
                x, r = x0 + vx * min(u, t1 + 0.4), z * 200 * min(u, t1 + 0.2)
                w = u - t1
                y = y0 + 180 * u + 1300 * u * u if w < 0 else pod - 50 * 4 * (w / 0.26) * (1 - w / 0.26) if w < 0.26 else pod
                if w > 0:
                    r = z * 200 * (t1 + min(w, 0.2)) - z * (200 * (t1 + 0.2)) * ease(pr(w, 0.1, 0.2))
            klad(can, RZ.worek(j % 2), x, y, kam, 1.03, r, 0.52, 0.52)
    # obligacja: z drzwi, pętla, w prawo za grzbiet, tam składa się w statek
    if BON - 0.04 < t < STAT + 0.16:
        for j in range(4):  # drobniejsze kartki lecą za nią i opadają
            u = pr(t, BON + 0.05 + 0.10 * j, 1.0)
            if 0 < u < 1:
                klad(can, obligacja(), 90 + (300 + 110 * j) * u, 760 - 420 * math.sin(math.pi * u * 0.8) + 230 * u * u, kam, 1.05, 60 * math.sin(u * 7 + j), 0.5 * abs(math.cos(u * 9 + j)) + 0.06, 0.5)
        u = pr(t, BON, STAT - BON)
        x, y = 60 + 780 * u ** 1.1, 760 - 330 * math.sin(math.pi * min(1, u * 1.15) * 0.62) + 60 * math.sin(u * 11)
        k = 1 - wej(pr(t, STAT, 0.14))
        klad(can, obligacja(), x, y, kam, 1.06, 24 * math.sin(u * 9) - 8, (1.15 + 0.2 * u) * max(0.04, k), 1.15 + 0.2 * u)


def czub(t):
    """Punkt nad głową bohatera, na którym stoi wieża worków."""
    ile = sum(t > a for a in LADUJE)
    return HX, ZIE - (M.BIODRO + 646) * S + kucnij(t)


def kucnij(t):
    """Pas schodzi w dół po każdym worku."""
    if t < LADUJE[0]:
        return 0
    if t > BON + 0.24:
        return tor(t, [(BON + 0.24, 62), (BON + 0.36, -6, wyh), (BON + 0.44, 0)])
    n = max(i for i, a in enumerate(LADUJE) if t >= a)
    return lerp(10 * n, 10 * (n + 1), back(pr(t, LADUJE[n], 0.14), 4))


def hero(can, t, v, kam):
    x, f = biegnie(t)
    p = dict(s=S, kuc=kucnij(t) + tor(t, [(UCIEKA - 0.20, 0), (UCIEKA - 0.06, 54, wyh), (UCIEKA + 0.10, 0)]), chod=f, kier=-1 if t > UCIEKA else 1, dlk=104, wys=70)
    ile = sum(t > a for a in LADUJE)
    p["sq"] = -0.05 * sum(math.exp(-9 * (t - a)) * (t > a) for a in LADUJE) + 0.008 * math.sin(t * 3)
    p["lean"] = tor(t, [(0, 8), (0.54, 10), (0.66, -16, wyh), (0.95, -8), (1.3, 0), (BON + 0.30, 0), (BON + 0.5, 14), (STAT, 14), (STAT + 0.12, -17, wyh), (STAT + 0.42, -4), (STAT + 0.8, 0), (UCIEKA - 0.20, 0), (UCIEKA - 0.06, 9, wyh), (UCIEKA + 0.10, -13, wyh), (11, -13)])
    if f is None and (0.56 <= t < 1.0 or STAT < t < STAT + 0.42):  # hamuje na piętach
        p["stopy"], p["bok"], p["but"] = ((10, 0), (100, 0)), True, -16 * (1 - pr(t, 0.9 if t < 2 else STAT + 0.3, 0.1))
    if f is not None or t < 1.5:
        p["mina"], p["wz"] = ("zdziwienie", (6, -3)) if t > 0.5 else ("neutral", (6, 0))
    elif ile and t < BON + 0.3:
        p["mina"], p["wz"] = ("zdziwienie", (5, -4)) if ile == 1 else ("neutral", (0.01, 0) if TAB + 0.2 < t < BON - 0.05 else (5, -5))
    elif t > STAT + 1.35:
        p["mina"], p["wz"] = ("radosc", (0, 0)) if t < UCIEKA - 0.24 else ("zdziwienie", (6, 0)) if t < UCIEKA else ("neutral", (-6, 0))
    else:
        p["mina"], p["wz"] = ("zdziwienie", (6, -4)) if t < STAT + 0.8 else ("neutral", (6, -2))
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 1.42, 2.7, 3.6, 6.0, 7.5)
    p["grot"] = 2 * szum(t, 7, 1.4) + (0 if not ile else 1.5 * math.sin(t * 5.2) * (t < BON))
    if f is None and 0.56 < t < 1.0 or STAT < t < STAT + 0.5:
        p["wP"], p["wL"], p["dP"], p["dL"] = (226 + 14 * math.sin(t * 40), -400), (-226 + 14 * math.sin(t * 40), -400), "otwarta", "otwarta"
    elif LADUJE[0] - 0.2 < t < BON + 0.26:  # podtrzymuje wieżę
        p["wP"], p["wL"], p["dP"], p["dL"] = (150, -610), (-150, -610), "otwarta", "otwarta"
    elif f is not None and BON < t < STAT + 0.1:  # goni z wyciągniętą ręką
        p["wP"], p["dP"] = (250, -440 + 20 * math.sin(t * 30)), "otwarta"
    elif STAT + 1.35 < t < UCIEKA - 0.06:  # pokazuje rodzinie drogę
        k = back(pr(t, STAT + 1.35, 0.18), 2)
        p["wP"], p["dP"] = (lerp(124, 268, k) + 10 * math.sin(t * 9), lerp(38, -330, k)), "otwarta"
    if t < UCIEKA + 1.1:
        M.cialo(can, t, v, kam, x, ZIE, p)
    M.kurzy(can, t, UCIEKA + 0.06, 580, ZIE + 6, kam, 0.8)
    if t < BON + 0.24:
        for j in range(ile):
            xw, yw, rw = wieza(j, t)
            klad(can, RZ.worek(j % 2), HX + xw, czub(t)[1] + yw, kam, 1.03, rw, 0.52, 0.52)
    M.kurzy(can, t, 0.56, HX + 30, ZIE + 6, kam, 0.7)
    M.kurzy(can, t, STAT + 0.02, 590, ZIE + 6, kam, 0.7)


def prawa(can, t, v, kam):
    m = back(pr(t, 4.55, 0.4), 1.4)
    if m <= 0:
        return
    klad(can, RZ.fala(1, (96, 164, 178), True), 1240, 846 + 5 * math.sin(t * 1.9), kam, 1, 0, 0.42, 0.7 * m)
    klad(can, RZ.fala(0, (84, 150, 168), True), 780, 850 + 4 * math.sin(t * 1.7), kam, 1, 0, 0.36, 0.62 * m)
    # statek: rozkłada się z papieru, spada na wodę, płynie do brzegu
    if t > STAT + 0.08:
        o = back(pr(t, STAT + 0.08, 0.26), 2.2)
        u = pr(t, STAT + 0.10, 0.34)
        x = tor(t, [(STAT, 830), (STAT + 0.5, 830), (DOB, SX + 14, lambda q: q * q), (DOB + 0.16, SX, wyh), (11, SX)])
        y = lerp(SY - 200, SY, wej(u)) + 9 * math.sin(t * 5) * (u >= 1) * (t < DOB) + drga(t, STAT + 0.44, 26, 2.4, 4)
        r = 7 * math.sin(t * 4.2) * (t < DOB) * (u >= 1) + drga(t, DOB, -9, 2.2, 3)
        klad(can, RZ.statek(), x, y, kam, 1, r, 0.62 * max(0.04, o), 0.62)
        for i, (kto, od, s, _) in enumerate(RODZ):  # głowy wyskakują nad burtę
            a = 5.62 + 0.13 * i
            if a < t < ROD + od:
                q = back(pr(t, a, 0.2), 2.4)
                hx = x + (118, 40, -36, 84)[i]
                rr = math.radians(r)
                M.idzie(can, t, kam, kto, hx - (y - 860) * math.sin(rr), y + 6 + 46 * (1 - q) + 9 * abs(math.sin(t * 9 + i * 1.3)) - 20 + (hx - x) * math.sin(rr), 0.24 if kto != "dziecko" else 0.23, 1, 1.6, i * 0.3, 1, "radosc", "gora")
        klad(can, kadlub(), x, y, kam, 1, r, 0.62 * max(0.04, o), 0.62)
        w = pr(t, STAT + 0.44, 0.44)
        if 0 < w < 1:
            klad(can, RZ.chlap(int(w * 3) % 2), x, SY + 14, kam, 1.02, 0, 1.15 + 0.4 * w, 1.25 * math.sin(math.pi * min(1, w * 0.9 + 0.12)), 1 - w ** 3)
    klad(can, piasek(), 1036, 866, kam, 1, 0, 0.62, m)
    for z, (x0, s0) in enumerate(((870, 0.34), (780, 0.38))):
        klad(can, RZ.fala(z, (96, 164, 178), True), x0 + 14 * math.sin(t * 1.6 + z * 2), 890 + 24 * z + 4 * math.sin(t * 2.1 + z), kam, 1.01, 0, s0, 0.5 * m)
    if t > TRAP_:
        klad(can, trap(), 948, 806, kam, 1.01, lerp(-80, 24, wej(pr(t, TRAP_, 0.16))) + drga(t, TRAP_ + 0.16, 8, 5, 8), 0.72, 0.72)
        M.kurzy(can, t, TRAP_ + 0.15, 1148, 912, kam, 0.6, ton=(1.05, 1.0, 0.86))
    for i, (x, y, s) in enumerate(((1560, 700, 1.3), (1620, 860, 1.2))):  # mgła czeka w głębi
        klad(can, RZ.mgla(i), x + 700 * (1 - ease(pr(t, 5.6, 1.2))) + 18 * math.sin(t * 0.8 + i), y, kam, 1, 0, s, 1.5 * s)
    for i, (kto, od, s, cel) in enumerate(RODZ):
        a = ROD + od
        if t < a:
            continue
        dr = (cel - 960) / 290 / (1.0 + 0.1 * i)
        u = pr(t, a, dr)
        x = lerp(960, cel, u)
        zie = tor(x, [(960, 806), (1100, 892), (1160, 914), (1400, 924)]) if x < 1400 else 924
        s = lerp(0.27, s, ease(pr(x, 960, 90)))
        obr = -1 if i == 0 and (SZUKA + 0.62 < t < SZUKA + 0.92) or i == 1 and (8.0 < t < 8.5 or 8.9 < t < 9.2) or i == 2 and 8.6 < t < 9.1 else 1
        if i == 0 and t > SZUKA - 0.06:
            ojciec(can, t, v, kam, x, zie, s, obr)
        elif i == 3 and t > 9.5:
            zdz = t > 9.9
            RZ.stoi(can, v, kam, kto, x, zie, dict(s=s, mina="zdziwienie" if zdz and t < 10.5 else "neutral", wz=1 if t < 9.86 else 0, mrug=mrugniecie(t, 9.84, 10.62), grot=tor(t, [(9.5, 0), (9.84, 0), (9.98, 6, wyh), (10.5, 6), (10.7, -4)]), sq=0.012 * math.sin(t * 3)), None,
                    lambda c, q, x=x, s=s: klad(c, RZ.walizka(2), *q["rece"]["P"]["dlon"], kam, 1, 3 * math.sin(t * 2), 1.2 * s, 1.2 * s))
        else:
            M.idzie(can, t, kam, kto, x, zie - (10 * abs(math.sin(t * 5 + i)) if u >= 1 and t < 8.0 else 0), s, obr, 2.3, od, 1, "radosc" if t < SZUKA + 0.5 else "zdziwienie", "walizka", stoi=u >= 1)
    for i, (x, y, s, a, dx) in enumerate(((1570, 690, 1.25, MGLA, 420), (1590, 890, 1.1, MGLA + 0.06, 460), (1490, 700, 1.2, MGLA + 0.34, 420), (1500, 890, 1.1, MGLA + 0.40, 460), (1420, 680, 1.25, MGLA + 0.68, 420), (1440, 890, 1.1, MGLA + 0.74, 460), (1270, 730, 1.35, 10.36, 620), (1200, 900, 1.3, 10.42, 660), (930, 760, 1.5, 10.44, -760))):  # mgła zabiera ich po kolei
        u = ease(pr(t, a, 0.62))
        if u > 0:
            klad(can, RZ.mgla(i % 2), x + dx * (1 - u) + 16 * math.sin(t * 0.9 + i * 2), y, kam, 1.06, 0, s, s * 1.35)


def ojciec(can, t, v, kam, x, zie, s, obr):
    """Rozkłada mapę Poyais, szuka na niej i dookoła; przez dziurę widać mgłę."""
    pas = zie - 280 * 1.12 * s
    k = back(pr(t, SZUKA, 0.20), 2)
    dx = lerp(30, 198, k) * s
    y = pas - 330 * s
    p = dict(s=s, mina="neutral" if t < SZUKA + 0.5 else "zdziwienie", wz=obr if t > SZUKA + 0.5 else 0, grot=tor(t, [(SZUKA, 8), (SZUKA + 0.5, 8), (SZUKA + 0.62, -5, wyh), (SZUKA + 0.9, -5), (SZUKA + 1.0, 5, wyh)]), P=((x + dx, y),), L=((x - dx, y),), mrug=mrugniecie(t, SZUKA + 0.58))
    RZ.stoi(can, v, kam, "ojciec", x, zie, p, None, lambda c, q: klad(c, RZ.mapa_reczna(), x, y + 74 * s, kam, 1, 1.4 * math.sin(t * 2.6) + drga(t, SZUKA + 0.12, 6, 4, 5), 0.68 * s * max(0.06, k), 0.68 * s))


def dz_stawka(S_):
    from dzwieki import dzwon, fale, moneta, papier, plusk, pop, skrzyp, stuk, swist
    S_.dodaj(papier(0.36), 0, 0.5)
    S_.dodaj(swist(0.3), 0.02, 0.3)
    for j in range(5):
        S_.dodaj(stuk(280 + 30 * (j % 2), 0.05), 0.08 + 0.105 * j, 0.24, -500 + 80 * j)
    for x, t0 in ((-440, PAZ), (1010, WIO)):
        S_.dodaj(swist(0.18), t0, 0.2, x)
        S_.dodaj(stuk(260, 0.1), t0 + 0.20, 0.32, x)
    S_.dodaj(skrzyp(420, 0.12), 0.56, 0.14, -180)
    S_.dodaj(stuk(130, 0.22), BANK_ + 0.10, 0.65, 60)
    S_.dodaj(papier(0.2), BANK_, 0.4, 60)
    for (_, a), b in zip(KUP, LADUJE):
        for q in range(4):
            S_.dodaj(stuk(330 + 30 * (q % 2), 0.04), a - 0.55 + 0.17 * q, 0.13, 640 - 150 * q)
        S_.dodaj(pop(420), a + 0.16, 0.2, 60)
        S_.dodaj(stuk(100, 0.18), b, 0.5, HX)
        S_.dodaj(moneta(2300 + 14 * a * 60), b + 0.01, 0.16, HX)
    S_.dodaj(stuk(150, 0.2), TAB, 0.5, 60)
    for j, f in enumerate((1046, 1318, 1568)):
        S_.dodaj(dzwon(f, 0.9, 5), TAB + 0.05 * j, 0.14, 60)
    S_.dodaj(swist(0.4, 400, 3000), BON - 0.04, 0.4, 100)
    S_.dodaj(papier(0.9), BON, 0.28, 300)
    for j in range(6):
        S_.dodaj(stuk(110 + 14 * j, 0.14), BON + 0.62 + 0.06 * j, 0.32, HX - 60 + 40 * j)
        S_.dodaj(moneta(2100 + 160 * j), BON + 0.64 + 0.06 * j, 0.10, HX)
    for j in range(5):
        S_.dodaj(stuk(280 + 30 * (j % 2), 0.05), BON + 0.42 + 0.14 * j, 0.22, -100 + 130 * j)
    S_.dodaj(swist(0.8, 300, 1600), BON + 0.3, 0.3)
    S_.dodaj(papier(0.16), STAT, 0.5, 740)
    S_.dodaj(plusk(0.6), STAT + 0.42, 0.6, 740)
    S_.dodaj(skrzyp(420, 0.14), STAT + 0.02, 0.12, 560)
    S_.dodaj(fale(S_.T - STAT), STAT, 0.10, 760)
    S_.dodaj(swist(0.2, 300, 1500), UCIEKA - 0.02, 0.24, 520)
    for j in range(5):
        S_.dodaj(stuk(290 + 30 * (j % 2), 0.05), UCIEKA + 0.10 + 0.14 * j, 0.2, 500 - 80 * j)
    for i in range(4):
        S_.dodaj(pop(420 + 70 * i), 5.62 + 0.13 * i, 0.22, 740)
    S_.dodaj(stuk(90, 0.26), DOB, 0.6, 800)
    S_.dodaj(skrzyp(190, 0.4), DOB, 0.14, 800)
    S_.dodaj(stuk(190, 0.16), TRAP_ + 0.16, 0.5, 980)
    for j in range(16):
        S_.dodaj(stuk(300 + 40 * (j % 3), 0.05), ROD + 0.08 + j * 0.105, 0.15, 900 + 24 * j)
    S_.dodaj(papier(0.18), SZUKA, 0.42, 1300)
    for a in (8.0, 8.5, 8.6, SZUKA + 0.62, 9.1, SZUKA + 0.92):
        S_.dodaj(papier(0.05), a, 0.14, 1200)
    S_.dodaj(swist(1.6, 120, 700), MGLA, 0.2, 1300)
    S_.dodaj(dzwon(330, 1.6, 2), 9.9, 0.12, 1050)
    S_.dodaj(swist(0.5, 120, 900), 10.42, 0.26)


UJECIA = {"stawka": (stawka, dz_stawka)}
