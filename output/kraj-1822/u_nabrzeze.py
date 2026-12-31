"""Miejsce „nabrzeze”: świt, stal i blady róż (zamiana, macgregor)."""
import math

import ludzie as LD
import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
from PIL import ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, sznur, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
S, ZIE = 0.60, 966
NIEBO, MORZE = (222, 188, 186), (122, 146, 164)
TON = (0.98, 0.94, 0.98)
SX0 = 1210  # lewy koniec burty
RELING, POKLAD = 640, 730


@RY
def pomost():
    """Nabrzeże z desek, front na palach. Kotwica: środek tylnej krawędzi."""
    w, h = 1700, 320
    im = nowy(w, h)
    for x in range(60, w, 210):
        im = klej(im, kawalek(w, h, pr_(x, 150, x + 44, h + 6), (92, 76, 78), 11 + x, edge=4))
    im = klej(im, kawalek(w, h, pr_(-6, 6, w + 6, 164), (166, 142, 134), 12, edge=4))
    RZ.kr(im, [((0, 40), (w, 40)), ((0, 84), (w, 84)), ((0, 132), (w, 132))] + [((70 + j * 190 + 90 * (i % 2), (8, 42, 86)[i]), (64 + j * 190 + 90 * (i % 2), (38, 82, 130)[i])) for i in range(3) for j in range(9)], (96, 74, 76), 0.85, 3.4)
    im = klej(im, kawalek(w, h, pr_(-6, 150, w + 6, 186), (138, 112, 108), 13, edge=4))
    return zrob(im, (w / 2, 8), 1.0, kontur=2.6)[0]


@RY
def burta():
    """Burta statku „Honduras Packet” z relingiem. Kotwica: lewy koniec, linia relingu."""
    w, h = 1500, 420
    k = (84, 58, 56)
    im = kawalek(w, h, krzywa([(20, 40), (300, 62), (760, 70), (1200, 54), (1486, 20), (1450, 190), (1400, 330), (1330, 414), (150, 414), (70, 330), (30, 190)], 6), k, 21, edge=6)
    im = klej(im, kawalek(w, h, krzywa([(30, 128), (300, 146), (760, 152), (1200, 140), (1468, 110), (1460, 176), (1200, 204), (760, 214), (300, 208), (36, 192)], 5), (232, 204, 146), 22, "gladki", edge=3))
    for j in range(8):
        x = 460 + j * 122
        im = klej(im, kawalek(w, h, pr_(x, 152, x + 56, 200), (48, 34, 38), 23 + j, "gladki", edge=2), 0.25)
    RZ.kr(im, [((60, 252 + j * 40), (1400 - j * 20, 262 + j * 40)) for j in range(4)], sh(k, 0.5), 0.7, 3)
    im = klej(im, kawalek(w, h, krzywa([(12, 26), (300, 48), (760, 56), (1200, 40), (1490, 6), (1492, 30), (1200, 64), (760, 80), (300, 72), (14, 52)], 5), (150, 104, 70), 40, edge=4))
    im = klej(im, kawalek(w, h, pr_(78, 146, 424, 200), KREM, 41, "gladki", edge=3))
    napis(im, "HONDURAS PACKET", 251, 174, 34, (60, 44, 48))
    return zrob(im, (0, 40), 1.0, kontur=3.0)[0]


@RY
def maszt(v=0):
    """Maszt z żaglami, dolna część ginie za burtą. Kotwica: środek dołu."""
    w, h, cx = 620, 1120, 310
    im = kawalek(w, h, pr_(cx - 11, 10, cx + 11, h - 4), (132, 90, 62), 51 + v, edge=2)
    for j, (y, sz, hh) in enumerate(((60, 150, 190), (290, 206, 240), (570, 250, 280))):
        im = klej(im, kawalek(w, h, pr_(cx - sz - 24, y - 10, cx + sz + 24, y + 6), (112, 76, 54), 52 + j, edge=2))
        im = klej(im, kawalek(w, h, krzywa([(cx - sz, y), (cx + sz, y), (cx + sz + 26, y + hh * 0.55), (cx + sz + 4, y + hh), (cx, y + hh - 26), (cx - sz + 4, y + hh), (cx - sz + 24, y + hh * 0.55)], 6), (246, 232, 214), 55 + j + 4 * v, "gladki", edge=6))
        hat(im, cx + sz - 22, y + 20, int(hh / 18), 1, 16, 20, -7, (170, 144, 128), 0.6, 2.4)
    return zrob(im, (cx, h - 4), 1.0, kontur=2.8)[0]


@RY
def trap():
    """Trap z listwami. Kotwica: dolny koniec."""
    im = kawalek(430, 60, pr_(6, 14, 424, 40), (170, 126, 88), 61, edge=3)
    for x in range(40, 420, 46):
        im = klej(im, kawalek(430, 60, pr_(x, 8, x + 12, 44), (120, 84, 60), 62 + x, edge=1), 0.3)
    return zrob(im, (14, 26), 1.0, kontur=2.6)[0]


@RY
def poler():
    """Żeliwny poler z liną. Kotwica: środek dołu."""
    w, h, cx = 200, 190, 100
    im = kawalek(w, h, [(66, 50), (134, 50), (142, 184), (58, 184)], (74, 80, 96), 71, edge=4)
    im = klej(im, kawalek(w, h, krzywa([(46, 40), (cx, 14), (154, 40), (150, 66), (cx, 74), (50, 66)], 6), (92, 98, 116), 72, edge=4))
    for y in (96, 114, 132):
        im = klej(im, kawalek(w, h, krzywa([(56, y), (cx, y + 10), (144, y), (146, y + 14), (cx, y + 26), (54, y + 14)], 5), (206, 176, 132), 73 + y, "gladki", edge=3), 0.35)
    return zrob(im, (cx, 184), 1.0, kontur=2.8)[0]


@RY
def mewa(v):
    """Mewa w locie. Kotwica: tułów."""
    im = nowy(170, 90)
    q = ([(85, 50), (56, 22), (10, 14), (44, 38), (72, 60)], [(85, 50), (56, 54), (12, 78), (44, 66), (72, 62)])[v]
    for z in (-1, 1):
        im = klej(im, kawalek(170, 90, krzywa([(85 + z * (85 - x), y) for x, y in q], 6), (250, 246, 240), 81 + z, "gladki", edge=2), 0.25)
    im = klej(im, kawalek(170, 90, RZ.elipsa_(85, 54, 11, 15), (238, 234, 230), 83, "gladki", edge=2), 0.25)
    im = klej(im, kawalek(170, 90, [(80, 66), (90, 66), (85, 78)], (232, 160, 72), 84, "gladki", edge=0), 0.0)
    return zrob(im, (85, 54), 1.0, kontur=2.2, cien_=False)[0]


# ---------- waga ----------
@RY
def waga(co):
    """Waga szalkowa: "slup" (kotwica: oś u góry), "belka" (kotwica: oś), "szala" (kotwica: ucho u góry)."""
    if co == "slup":
        w, h, cx = 260, 470, 130
        im = kawalek(w, h, [(cx - 13, 20), (cx + 13, 20), (cx + 18, 420), (cx - 18, 420)], ZLOTO, 91, edge=4)
        im = klej(im, kawalek(w, h, krzywa([(24, 462), (36, 424), (cx, 404), (224, 424), (236, 462)], 6), (150, 100, 62), 92, edge=5))
        im = klej(im, kawalek(w, h, RZ.elipsa_(cx, 26, 20, 20), ZLOTO, 93, "gladki", edge=3))
        return zrob(im, (cx, 26), 1.0, kontur=2.8)[0]
    if co == "belka":
        im = kawalek(460, 70, krzywa([(8, 34), (120, 22), (230, 10), (340, 22), (452, 34), (340, 42), (230, 46), (120, 42)], 6), ZLOTO, 94, edge=4)
        im = klej(im, kawalek(460, 70, RZ.elipsa_(230, 28, 15, 15), (178, 60, 50), 95, "gladki", edge=2))
        return zrob(im, (230, 28), 1.0, kontur=2.8)[0]
    w, h, cx = 270, 230, 135
    im = nowy(w, h)
    d = ImageDraw.Draw(im)
    for x in (20, cx, 250):
        d.line([(px(cx), px(8)), (px(x), px(184))], fill=(120, 84, 40, 255), width=px(4))
    im = klej(im, kawalek(w, h, krzywa([(10, 180), (260, 180), (236, 206), (190, 220), (80, 220), (34, 206)], 6), ZLOTO, 96, edge=5))
    return zrob(im, (cx, 8), 1.0, kontur=2.6)[0]


@RY
def skarpeta():
    """Skarpeta z oszczędnościami. Kotwica: góra (trzymana do góry nogami: wysypuje w dół)."""
    im = kawalek(100, 190, krzywa([(30, 8), (72, 8), (74, 104), (92, 142), (80, 172), (52, 166), (30, 124)], 6), (182, 92, 82), 101, edge=4)
    for y in (24, 60, 96):
        im = klej(im, kawalek(100, 190, pr_(30, y, 74, y + 14), KREM, 102 + y, "gladki", edge=1), 0.2)
    return zrob(im, (50, 12), 1.0, kontur=2.6)[0]


@RY
def swinka():
    """Skarbonka dziecka. Kotwica: środek."""
    im = nowy(150, 120)
    for x in (48, 94):
        im = klej(im, kawalek(150, 120, pr_(x, 84, x + 16, 110), (222, 130, 138), 111 + x, "gladki", edge=2))
    im = klej(im, kawalek(150, 120, RZ.elipsa_(74, 62, 50, 34), (238, 154, 160), 112, "gladki", edge=5))
    im = klej(im, kawalek(150, 120, RZ.elipsa_(122, 62, 14, 13), (222, 130, 138), 113, "gladki", edge=2))
    im = klej(im, kawalek(150, 120, [(86, 34), (98, 12), (110, 36)], (222, 130, 138), 114, "gladki", edge=2))
    d = ImageDraw.Draw(im)
    for x, y, r in ((104, 50, 4), (118, 60, 2.6), (127, 60, 2.6)):
        d.ellipse([px(x - r), px(y - r), px(x + r), px(y + r)], fill=(70, 40, 48, 255))
    d.line([(px(60), px(31)), (px(82), px(30))], fill=(70, 40, 48, 255), width=px(4))
    return zrob(im, (75, 62), 1.0, kontur=2.6)[0]


WX, WY, WR = 640, 470, 196  # oś wagi


def rysuj_wage(can, kam, t, kat, zloto, papier, ws=0.0):
    """kat > 0: lewa szala (złoto) w dół. zloto 0–1: wysokość kupki, papier: ile plików leży na prawej."""
    klad(can, waga("slup"), WX, WY, kam, 1, ws * 0.4, 1, 1.08)
    r = math.radians(-kat)
    konce = [(WX + z * WR * math.cos(r), WY + z * WR * math.sin(r)) for z in (-1, 1)]
    for z, (x, y) in zip((-1, 1), konce):
        kol = 2 * math.sin(t * 2.3 + z) + ws * 2 * z
        a = math.radians(kol)
        dno = (x - 184 * math.sin(a) * 0.92, y + 184 * math.cos(a) * 0.92)
        if z < 0 and zloto > 0:
            klad(can, T.kupka(0 if zloto > 0.4 else 1), dno[0], dno[1] + 14, kam, 1, kol, 0.92, 0.5 + 0.75 * zloto)
        if z > 0:
            for j in range(papier):
                klad(can, T.plik(5), dno[0] + (3, -5, 4, -2, 5, -4)[j % 6], dno[1] + 13 - 37 * j, kam, 1, kol + (1, -2, 2, -1)[j % 4], 0.72, 0.72)
        klad(can, waga("szala"), x, y, kam, 1.0, kol, 0.92, 0.92)
    klad(can, waga("belka"), WX, WY, kam, 1, -kat, 0.94, 1)
    return konce


# ---------- wspólne tło ----------
def nabrzeze(can, t, kam, odplyw=0.0, ludzie_=True, fala_=0.0):
    """Niebo, dalekie statki, morze, burta „Honduras Packet” z ludźmi na pokładzie. odplyw: o ile statek odpłynął w prawo."""
    klad(can, slonce_s(), 300, 742, kam, 0.15, 0, 1.5, 1.5)
    for i, (x, s) in enumerate(((-900, 0.40), (-420, 0.52), (60, 0.42), (1900, 0.5))):
        klad(can, RZ.odcien(RZ.statek(i % 2), (1.02, 0.92, 1.0)), x + 6 * math.sin(t * 0.7 + i), 800, kam, 0.5, 1.2 * math.sin(t * 0.9 + i), s if i % 2 else -s, s, 0.55)
    for j, (y, par, dx) in enumerate(((806, 0.62, 0), (842, 0.78, 160))):
        for x in (-1300, 500, 2300):
            klad(can, RZ.fala(j, MORZE), x + dx + 16 * math.sin(t * 1.1 + j), y + 5 * math.sin(t * 1.3 + j), kam, par, 0, 1, 1)
    kol = 5 * math.sin(t * 1.3)
    xs = SX0 + odplyw
    for i, x in enumerate((330, 760, 1180)):
        klad(can, maszt(i % 2), xs + x, RELING + 150 + kol, kam, 1.0, 0.5 * math.sin(t * 1.1), 0.98, 0.98)
    for a, b in (((330, -900), (30, 0)), ((330, -900), (760, -120)), ((760, -900), (1180, -120)), ((1180, -900), (1480, -20))):
        sznur(can, kam, (xs + a[0], RELING + a[1] + kol), (xs + b[0], RELING + b[1] + kol), 3, (120, 96, 88))
    return xs, kol


def burta_przod(can, t, kam, xs, kol):
    klad(can, burta(), xs, RELING + kol, kam, 1.0)
    for x in (900, 2700):
        klad(can, RZ.fala(0, sh(MORZE, 0.94)), x + 14 * math.sin(t * 1.2), 936 + 4 * math.sin(t * 1.4), kam, 1.0, 0, 1, 1)


@RY
def slonce_s():
    """Blade słońce o świcie. Kotwica: środek."""
    im = kawalek(260, 260, RZ.elipsa_(130, 130, 110, 110), (250, 226, 200), 121, "gladki", edge=3)
    return zrob(im, (130, 130), 1.0, kontur=0)[0]


def mewy(can, t, kam, n=3):
    for i in range(n):
        x = -500 + ((t * (150 + 30 * i) + i * 760) % 2700)
        klad(can, mewa(int(t * 5 + i) % 2), x, 220 + 70 * i + 24 * math.sin(t * 1.7 + i), kam, 0.8, 6 * math.sin(t * 1.7 + i), 0.7, 0.7)


# ---------- zamiana ----------
# słowa lektora: line up 0,4–0,7 · ship 1,5–1,9 · life savings 3,0–3,4 · swap 4,2–4,6 · real gold 5,0 · money 6,1–6,5 · you printed 6,9–7,3
MARSZ, STATEK_, WAGA_, OJ, MA, DZ, P1, P2, P3, P4, DMUCH, BIORA, OKO = 0.30, 1.42, 2.56, 3.04, 3.52, 3.90, 4.62, 5.02, 5.40, 5.72, 6.34, 6.90, 7.86
VK = 300  # prędkość kolejki
HX = 1034
RODZ = [("ojciec", 0, 0.62), ("matka", -150, 0.60), ("dziecko", -270, 0.46)]


def _start_za():
    """Trzy walizki tam, gdzie stały na ladzie na końcu ujęcia „mieszkac” (tylko tyle niżej, żeby było je widać w całości)."""
    import u_stoisko as ST
    x, y, z = M.kadr_za(ST.kam_mieszkac(6.38), (420, ST.KY + 40 - 74), (-464, 980))
    return M.wprost((x, y, z), (1420, 430, 0.86))


def kam_zamiana(t):
    p0 = _start_za()
    x, y, z = M.kam_tor(t, [(0, p0), (MARSZ, p0), (MARSZ + 0.20, (-420, 580, 1.0), wyh), (STATEK_ - 0.04, (-80, 580, 1.0), lambda u: u), (STATEK_ + 0.18, (1420, 430, 0.86), wyh), (WAGA_ - 0.20, (1430, 430, 0.88)), (WAGA_, (640, 590, 1.20), wyh), (P1 - 0.20, (640, 590, 1.22)),
                         (P1 - 0.02, (790, 556, 1.52), wyh), (DMUCH + 0.40, (790, 554, 1.58)), (BIORA - 0.02, (790, 554, 1.58)), (BIORA + 0.18, (780, 580, 1.05), wyh), (OKO - 0.06, (780, 580, 1.05)), (OKO + 0.12, (950, 556, 1.54), wyh), (9.4, (954, 552, 1.64))])
    d = sum(a * math.exp(-9 * (t - t0)) * (t > t0) for t0, a in ((OJ + 0.34, 7), (MA + 0.2, 4), (P1, 3), (P2, 3), (P3, 3), (P4, 3)))
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def zamiana(t):
    """Walizki rodziny stoją na pomoście, rodzina je podnosi i idzie w kolejce · wielki statek, na pokładzie machają · waga: ojciec wysypuje złoto ze skarpety, matka z fartucha, dziecko jedną monetę ze skarbonki ·
    bohater kładzie na drugiej szali plik za plikiem, waga ani drgnie · zdmuchuje wierzch, banknoty lecą jak pierze · rodzina bierze je i macha · bohater zostaje ze złotem i patrzy na nas."""
    kam = kam_zamiana(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno(NIEBO, 41)
    xs, kol = nabrzeze(can, t, kam)
    for i, (kto, x, s) in enumerate((("kupiec", 300, 0.5), ("dama", 480, 0.48), ("lekarz", 640, 0.5), ("oc_mlody", 860, 0.48), ("oc_wdowa", 1010, 0.47))):
        T.stoi(can, kam, kto, xs + x, POKLAD + kol + 70 - 14 * abs(math.sin(t * 5 + i)), s, -1, "radosc", "machac" if i % 2 else "gora", rot=3 * math.sin(t * 4 + i), wz=1)
    burta_przod(can, t, kam, xs, kol)
    klad(can, trap(), 1040, 944, kam, 1.0, -35, 1.0, 1)
    for x in (-1480, 210):
        klad(can, pomost(), x, 900, kam, 1.0)
    mewy(can, t, kam)
    klad(can, poler(), 1190, 968, kam, 1.0, 0, 0.62, 0.62)
    # kolejka za rodziną
    for i, (kto, s) in enumerate((("oc_stary", 0.6), ("oc_kowal", 0.62), ("bankier1", 0.6), ("dama", 0.58), ("oc_mlody", 0.58), ("kupiec", 0.6))):
        stop = 60 - 170 * i
        x = min(stop, -1130 - 170 * i + VK * max(0, t - 0.1))
        if x < stop:
            T.idzie(can, t, kam, kto, x, ZIE - 6, s, 1, 1.3, 0.17 * i, "neutral", "walizka", ton=TON)
        else:
            T.stoi(can, kam, kto, x, ZIE - 6 - 5 * abs(math.sin(t * 3 + i)), s, 1, "neutral", "walizka", ton=TON, wz=1)
    # waga
    pochyl = tor(t, [(OJ + 0.30, 0), (OJ + 0.46, 12, wyh), (MA + 0.16, 12), (MA + 0.3, 15, wyh), (9, 15)]) + drga(t, OJ + 0.46, 4, 3, 3)
    ile = sum(t >= a for a in (P1, P2, P3, P4))
    if t > BIORA + 0.2:
        ile = 0
    klad(can, skrzynia(), WX, 976, kam, 1.0, 0, 1, 0.9)
    konce = rysuj_wage(can, kam, t, pochyl, clamp((t - OJ - 0.1) / 0.8), ile)
    rodzina_za(can, t, v, kam, konce)
    bohater_za(can, t, v, kam, konce)
    if t > DMUCH:  # zdmuchnięte banknoty
        import u_pracownia as PR
        for j in range(12):
            u = t - DMUCH - 0.03 * (j % 4)
            if u > 0:
                r1, r2, r3 = (j * 0.618) % 1, (j * 0.37 + 0.2) % 1, (j * 0.83 + 0.5) % 1
                x = konce[1][0] - (160 + 620 * r1) * wyh(clamp(u / 1.3)) + 34 * math.sin(u * (4 + 2 * r2) + 6 * r3)
                y = konce[1][1] + 70 - 60 * r2 - (60 + 190 * r3) * math.sin(math.pi * clamp(u / 1.1)) + (180 + 160 * r2) * u * u
                pod = 950 + (j * 17) % 40
                klad(can, PR.banknot(), x, min(y, pod), kam, 1.04, (200 * u + 30 * j) if y < pod else (j * 37) % 40 - 20, 0.56, 0.56 * (0.35 + 0.65 * abs(math.cos(u * 6 + j)) if y < pod else 0.45))
    if t < MARSZ + 0.02:  # te same trzy walizki co na ladzie, w tym samym miejscu kadru
        for vv, dx, dy, s in ((0, 176, 0, 1.10), (1, 334, 0, 1.0), (2, 248, 118, 0.74)):
            klad(can, RZ.walizka(vv), -640 + dx, 980 - dy - 150 * s, kam, 1.02, 1.5 * math.sin(t * 20) * (t > 0.14), s, s)
    winieta(can, (52, 34, 52), 130)
    im = koniec(can, kam)
    return M.smuga(im, kam_zamiana(t - 1 / 24), kam) if t > 0.05 else im


@RY
def skrzynia():
    """Skrzynia pod wagą z napisem POYAIS. Kotwica: środek dołu."""
    w, h, cx = 360, 110, 180
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 4), (150, 112, 84), 131, edge=5)
    RZ.kr(im, [((12, 40), (w - 12, 40)), ((12, 74), (w - 12, 74))], (92, 64, 50), 0.8, 3)
    for x in (24, w - 44):
        im = klej(im, kawalek(w, h, pr_(x, 8, x + 20, h - 4), (124, 90, 68), 132 + x, edge=3))
    napis(im, "POYAIS", cx, 58, 44, (72, 48, 42))
    return zrob(im, (cx, h - 4), 1.0, kontur=2.8)[0]


def rodzina_za(can, t, v, kam, konce):
    """Rodzina: idzie, staje przy wadze, każde wysypuje, co ma, potem biorą banknoty i odchodzą na statek."""
    lx, ly = konce[0]
    for i, (kto, dx, s) in enumerate(RODZ):
        cel = 304 + dx * 0.96
        x = min(cel, -300 + dx + VK * 1.02 * max(0, t - MARSZ))
        if t < WAGA_ - 0.2 and x >= cel - 1:
            x = cel
        if t > OKO - 0.3 + 0.16 * i:  # odchodzą za wagą w stronę trapu
            u = t - (OKO - 0.3 + 0.16 * i)
            T.idzie(can, t, kam, kto, cel + 290 * u, ZIE - 10, s, 1, 1.35, 0.2 * i, "radosc", "walizka", ton=TON)
            continue
        if t < MARSZ - 0.04 + 0.03 * i:  # walizki jeszcze stoją na pomoście
            T.stoi(can, kam, kto, x, ZIE - 5 * abs(math.sin(t * 9 + i)), s, 1, "radosc", ton=TON, wz=1)
            continue
        if x < cel - 0.5:
            T.idzie(can, t, kam, kto, x, ZIE, s, 1, 1.35, 0.2 * i, "radosc", "walizka", ton=TON)
            continue
        a = (OJ, MA, DZ)[i]
        k = pr(t, a - 0.24, 0.2) * (1 - pr(t, a + 0.60, 0.2))
        b = pr(t, BIORA + 0.05 * i, 0.16)
        wys = lambda e: tor(e, [(0, (0, 30)), (0.5, (236, -170)), (1, (226, -400))])
        u_, w_ = wys(k)
        if i == 0:
            p = dict(wP=(u_ if k > 0 else 118, w_))
        else:
            p = dict(wP=(u_ * 0.94 if k > 0 else 104, w_))
        if b > 0:
            p = dict(wP=(196, lerp(20, -470, b)), wL=(-196, lerp(20, -470, b)), dP="piesc", dL="piesc")
        sk = 24 * abs(math.sin((t - BIORA) * 8 + i)) if b >= 1 else 0
        p.update(s=s, skok=sk, mina="radosc" if t < OJ or b > 0 or t > DZ + 0.4 and t < P1 else "neutral", wz=1, lean=5 * k, grot=4 * math.sin(t * 2 + i), mrug=mrugniecie(t, 4.9 + 0.3 * i, 6.1 + 0.2 * i), sq=0.008 * math.sin(t * 3 + i))

        def trzyma(c, info, i=i, s=s, k=k, b=b, a=a):
            d = info["rece"]["P"]["dlon"]
            if k > 0.3:
                if i == 0:
                    klad(c, skarpeta(), d[0] + 8, d[1] + 4, kam, 1.0, -20 + 6 * math.sin(t * 24), 0.92, 0.92)
                elif i == 1:
                    klad(c, RZ.worek(1), d[0] + 6, d[1] - 6, kam, 1.0, 150 + 6 * math.sin(t * 22), 0.5, 0.5)
                else:
                    klad(c, swinka(), d[0] + 18, d[1] - 22, kam, 1.0, 34 + 14 * math.sin(t * 26), 0.62, 0.62)
            if b > 0.5:
                import u_pracownia as PR
                for kl, z in (("P", 1), ("L", -1)):
                    e = info["rece"][kl]["dlon"]
                    klad(c, PR.banknot(), e[0], e[1] - 14, kam, 1.0, z * 12 + 7 * math.sin(t * 11), 0.56, 0.56)
        M.cala(can, t, v, kam, kto, x, ZIE, p, trzyma)
        if t < BIORA:  # walizki stoją obok
            klad(can, RZ.walizka(i), x - 66 * s / 0.6, ZIE + 14 - 150 * (0.62, 0.58, 0.44)[i], kam, 1.02, 0, (0.62, 0.58, 0.44)[i], (0.62, 0.58, 0.44)[i])
        # monety
        n = (13, 8, 1)[i]
        for j in range(n):
            u = (t - a - 0.045 * j) / 0.3
            if 0 < u < 1:
                x0, y0 = x + 236 * s, ZIE - (M.BIODRO + 330) * s
                klad(can, T.moneta(int(t * 16 + j) % 2), lerp(x0, lx + 14 * math.sin(j), u), lerp(y0, ly + 168, u * u), kam, 1.03, 300 * u, 0.8, 0.8)


def bohater_za(can, t, v, kam, konce):
    """Bohater w kapeluszu z piórami przy prawej szali."""
    rx, ry = konce[1]
    pas = ZIE - (M.BIODRO - 4) * S
    p = dict(s=S, kap=True, sq=0.008 * math.sin(t * 3), wz=(-6, 0), mina="neutral")
    if t < OJ:
        k = math.sin(t * 9)
        p.update(mina="radosc", wL=(-236, -290 + 20 * k), dL="otwarta")
    elif t < P1 - 0.26:
        p.update(wz=(-6, 2), mina="radosc" if t > OJ + 0.3 else "neutral", grot=4)
    elif t < DMUCH - 0.12:  # plik za plikiem
        a = [q for q in (P1, P2, P3, P4) if t < q + 0.14] or [P4]
        a = a[0]
        k = pr(t, a - 0.12, 0.12) * (1 - pr(t, a + 0.06, 0.12))
        n = sum(t >= q for q in (P1, P2, P3, P4))
        cel = (rx + 58, ry + 150 - 37 * min(n + (t < a), 4))
        p["L"] = ((lerp(HX - 210 * S, cel[0], k), lerp(pas - 250 * S, cel[1], k)),)
        p.update(wz=(-6, 0), lean=-7 * k, grot=-3 * k)
        if t > P4 + 0.2:  # czeka, aż drgnie
            p.update(mina="zdziwienie", grot=8, lean=-9)
    elif t < BIORA:
        k = pr(t, DMUCH - 0.10, 0.10) * (1 - pr(t, DMUCH + 0.2, 0.16))
        p.update(mina="zdziwienie" if k > 0.1 else "neutral", lean=lerp(4, -13, k), grot=lerp(0, -8, k), wz=(-6, 2) if t < DMUCH + 0.42 else (0.01, 0), mrug=mrugniecie(t, DMUCH + 0.40))
    elif t < OKO - 0.1:
        p.update(mina="radosc", wL=(-216, -440 + 40 * math.sin(t * 15)), dL="otwarta")
    else:
        p.update(mina="neutral", wz=(6, 2) if t < OKO + 0.34 else (0.01, 0), mrug=mrugniecie(t, OKO + 0.32, OKO + 0.96), grot=tor(t, [(OKO, 6), (OKO + 0.32, 6), (OKO + 0.44, 0, wyh), (9, -3)]))
    p["grot"] = p.get("grot", 0) + szum(t, 3, 1.1)

    def rz(c, info):
        T.na_glowie(c, kam, info, S, rot=p.get("lean", 0) + p["grot"], sk=0.92)
        for a in (P1, P2, P3, P4):
            if a - 0.24 < t < a:
                d = info["rece"]["L"]["dlon"]
                klad(c, T.plik(5), d[0] - 34, d[1] + 12, kam, 1.0, 0, 0.72, 0.72)
    M.cialo(can, t, v, kam, HX, ZIE + 4, p, rz)


def dz_zamiana(S_):
    from dzwieki import dzwon, fale, moneta, papier, pop, skrzyp, stuk, swist, szum as sz
    S_.dodaj(fale(S_.T), 0, 0.10)
    for j in range(3):
        S_.dodaj(stuk(150 + 30 * j, 0.1), 0.10 + 0.07 * j, 0.4, 100 + 120 * j)
    S_.dodaj(swist(0.2), MARSZ, 0.3)
    for j in range(8):
        S_.dodaj(stuk(230 + 24 * (j % 3), 0.06), MARSZ + 0.2 + 0.14 * j, 0.2, 100 + 90 * j)
    S_.dodaj(swist(0.24, 200, 1800), STATEK_, 0.4, 900)
    for a in (STATEK_ + 0.16, STATEK_ + 0.52):
        S_.dodaj(dzwon(880, 1.0, 4), a, 0.28, 900)
    S_.dodaj(skrzyp(150, 0.6), STATEK_ + 0.3, 0.12, 900)
    S_.dodaj(swist(0.2), WAGA_ - 0.2, 0.28)
    for i, (a, n) in enumerate(((OJ, 13), (MA, 8), (DZ, 1))):
        for j in range(n):
            S_.dodaj(moneta(2100 + 170 * ((j * 3) % 7)), a + 0.28 + 0.045 * j, 0.20 if n > 1 else 0.34, 450)
    S_.dodaj(skrzyp(210, 0.3), OJ + 0.32, 0.24, 640)
    S_.dodaj(stuk(110, 0.2), OJ + 0.46, 0.5, 460)
    for j, a in enumerate((P1, P2, P3, P4)):
        S_.dodaj(papier(0.12), a, 0.4, 820)
        S_.dodaj(stuk(420, 0.05), a, 0.16, 820)
    S_.dodaj(sz(0.4, 400, 2400), DMUCH - 0.06, 0.35, 900)
    for j in range(7):
        S_.dodaj(papier(0.12), DMUCH + 0.1 + 0.09 * j, 0.16, 800 - 60 * j)
    for j, f in enumerate((784, 988, 1175)):
        S_.dodaj(dzwon(f, 0.7, 6), BIORA + 0.06 * j, 0.10, 400)
    S_.dodaj(swist(0.2), OKO - 0.08, 0.24, 900)
    for j in range(5):
        S_.dodaj(stuk(210 + 20 * (j % 2), 0.05), OKO + 0.1 + 0.19 * j, 0.14, 600 + 80 * j)


# ---------- macgregor ----------
# słowa lektora: where you'd stop 0,7–1,5 · The real man 1,9–2,3 · didn't 2,9 · His name 3,4–3,8 · Gregor MacGregor 4,6–5,2 · wished them 6,1–6,5 · good luck 7,0–7,6
ZDEJM, KLADZ, WCH, BIERZE, NASADZA, IMIE, RUSZYL, UKLON, ODBIJA, NAPOK = 0.80, 1.42, 1.84, 2.84, 3.12, 4.52, 5.16, 6.98, 7.60, 8.56
PX_, HM, GX0, GS = 640, 806, 516, 0.66  # poler, bohater, MacGregor
PH = 772  # wysokość kapelusza na polerze
PASAZ = [("ojciec", 1056, 0.62, 5.62), ("matka", 1190, 0.60, 6.02), ("dziecko", 1296, 0.46, 6.38)]
odplyw_m = lambda t: 250 + (0 if t < ODBIJA else 420 * ((t - ODBIJA) ** 1.6))


def kam_macgregor(t):
    if t > NAPOK - 0.02:  # jedzie razem ze statkiem, przy rodzinie na pokładzie
        xs = SX0 + odplyw_m(t)
        k = ease(pr(t, NAPOK - 0.02, 0.3))
        a = kam_macgregor(NAPOK - 0.03)
        return Kamera(lerp(a.x, xs + 700, k), lerp(a.y, 560, k), lerp(a.z, 1.72, k))
    x, y, z = M.kam_tor(t, [(0, (960, 560, 1.50)), (ZDEJM - 0.10, (960, 560, 1.50)), (ZDEJM + 0.10, (740, 560, 1.52), wyh), (WCH, (730, 566, 1.54)), (WCH + 0.24, (560, 560, 1.12), wyh), (BIERZE - 0.18, (560, 560, 1.14)), (BIERZE, (600, 600, 1.72), wyh), (NASADZA + 0.02, (590, 590, 1.74)),
                         (NASADZA + 0.18, (540, 500, 1.30), wyh), (IMIE - 0.10, (540, 500, 1.32)), (IMIE + 0.06, (560, 452, 1.10), wyh), (RUSZYL, (560, 452, 1.10)), (RUSZYL + 0.50, (1010, 580, 1.24)), (UKLON - 0.10, (1020, 580, 1.26)), (UKLON + 0.10, (960, 590, 1.62), wyh), (ODBIJA - 0.10, (960, 590, 1.64)),
                         (ODBIJA + 0.12, (1260, 520, 0.84), wyh), (NAPOK, (1300, 520, 0.84))])
    d = sum(a * math.exp(-9 * (t - t0)) * (t > t0) for t0, a in ((NASADZA, 8), (IMIE, 7)))
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def macgregor(t):
    """To samo nabrzeże: bohater patrzy na rodzinę, dziecko mu macha · zdejmuje kapelusz i kładzie na polerze · z lewej wchodzi MacGregor, dłoń w białej rękawiczce bierze kapelusz, wkłada go sobie ·
    spada tabliczka z nazwiskiem · podaje rękę każdemu, wchodzą po trapie · kłania się · statek odbija, bohater zostaje z gołą głową · kamera jedzie z rodziną na pokładzie."""
    kam = kam_macgregor(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno(NIEBO, 41)
    od = odplyw_m(t)
    xs, kol = nabrzeze(can, t, kam, od)
    for i, (kto, x, s) in enumerate((("kupiec", 260, 0.5), ("dama", 400, 0.48), ("lekarz", 1010, 0.5), ("oc_mlody", 1140, 0.48), ("oc_wdowa", 1270, 0.47))):
        mach = t > UKLON
        T.stoi(can, kam, kto, xs + x, POKLAD + kol + 70 - (14 * abs(math.sin(t * 5 + i)) if mach else 0), s, -1, "radosc", ("machac" if i % 2 else "gora") if mach else "", rot=3 * math.sin(t * 4 + i) * mach, wz=1)
    # rodzina na trapie i na pokładzie
    for i, (kto, x, s, a) in enumerate(PASAZ):
        wej_ = a + 0.30
        if t > wej_:
            u = pr(t, wej_, 1.0)
            x0, x1 = x, xs + 600 + 118 * i
            if u < 1 and t < ODBIJA:
                T.idzie(can, t, kam, kto, lerp(x0, SX0 + 250 + 600 + 118 * i, u), lerp(ZIE - 6, POKLAD + 70, clamp(u * 1.6)), lerp(s, s * 0.86, u), 1, 1.8, 0.2 * i, "radosc", "walizka", ton=TON)
            else:
                T.stoi(can, kam, kto, x1, POKLAD + kol + 66 - 9 * abs(math.sin(t * 5 + i)), s * 0.86, 1, "radosc", "machac" if t < NAPOK else "walizka", wz=1, ton=TON)
    burta_przod(can, t, kam, xs, kol)
    if t > ODBIJA - 0.1:  # walizki postawione na relingu
        for i, vv in enumerate((0.54, 0.50, 0.38)):
            klad(can, RZ.walizka(i), xs + 600 + 118 * i + 8, RELING + 22 + kol - 150 * vv, kam, 1.0, 0, vv, vv)
    if t < ODBIJA:
        klad(can, trap(), 1290, 944, kam, 1.0, -33, 1.0, 1)
    for x in (-1210, 480):
        klad(can, pomost(), x, 900, kam, 1.0)
    mewy(can, t, kam)
    klad(can, poler(), PX_, 968, kam, 1.0, 0, 1.04, 1.04)
    for i, (kto, x, s, a) in enumerate(PASAZ):  # czekają przy trapie
        if t <= a + 0.30:
            mina, re = "radosc", ""
            if kto == "dziecko" and 0.16 < t < 0.9:
                re = "machac"
            w = t > a - 0.10  # ściska dłoń MacGregora
            p = dict(s=s, mina=mina, wz=-1, grot=3 * math.sin(t * 2.2 + i), sq=0.008 * math.sin(t * 3 + i), skok=12 * abs(math.sin(t * 7)) if re else 0)
            if re:
                p.update(wL=(-206, -480 - 40 * math.sin(t * 18)), dL="otwarta")
            if w:
                p["L"] = (dlon_g(t, i),)
            M.cala(can, t, v, kam, kto, x, ZIE - 4, p)
            vv = (0.62, 0.58, 0.44)[i]
            klad(can, RZ.walizka(i), x + 74 * s / 0.6, ZIE + 14 - 150 * vv, kam, 1.02, 0, vv, vv)
    if ZDEJM + 0.62 <= t < BIERZE:
        klad(can, T.kapelusz(), PX_, PH + 6 * drga(t, KLADZ, 1, 5, 6), kam, 1.01, drga(t, KLADZ, 6, 4, 5), 0.92 * S, 0.92 * S)
    bohater_mg(can, t, v, kam)
    mcgregor_gra(can, t, v, kam)
    if t > IMIE - 0.16:  # nazwisko spada na linach
        y = tor(t, [(IMIE - 0.16, -140), (IMIE, 72, wej), (IMIE + 0.2, 58, back)]) - 700 * wej(pr(t, RUSZYL + 0.1, 0.34))
        if y > -200:
            for z in (-1, 1):
                sznur(can, kam, (540 + z * 190, -300), (540 + z * 190, y + 10), 4)
            klad(can, RZ.tabliczka("GREGOR MACGREGOR", 54, KREM, (150, 40, 38)), 540, y, kam, 1.02, drga(t, IMIE, 5, 3, 3), 1, 1)
    winieta(can, (52, 34, 52), 130)
    im = koniec(can, kam)
    return M.smuga(im, kam_macgregor(t - 1 / 24), kam) if 0.05 < t < NAPOK + 0.24 else im  # dalej kamera płynie ze statkiem: ostro


def bohater_mg(can, t, v, kam):
    """Zdejmuje kapelusz, kładzie go na polerze, cofa się, zostaje z gołą głową."""
    x = tor(t, [(0, HM), (WCH + 0.5, HM), (WCH + 0.86, HM + 66, wyh), (RUSZYL + 0.10, HM + 66), (RUSZYL + 0.44, HM - 60, wyh), (12, HM - 60)])
    kap = t < ZDEJM + 0.16
    p = dict(s=S, kap=kap, sq=0.008 * math.sin(t * 3), mina="neutral")
    wz = (6, 0) if t < ZDEJM + 0.2 else (-6, 5) if t < WCH + 0.3 else (-6, 0) if t < RUSZYL + 0.3 else (6, 0)
    if 0.40 < t < 0.76:  # odmachuje dziecku, coraz wolniej
        p.update(wP=(214, -400 + 26 * math.sin(t * 15)), dP="otwarta")
    if ZDEJM - 0.12 < t < ZDEJM + 0.34:  # obie dłonie do ronda i w dół
        k = pr(t, ZDEJM - 0.12, 0.14)
        u, w = tor(t, [(ZDEJM - 0.12, (150, -80)), (ZDEJM - 0.05, (224, -300)), (ZDEJM + 0.02, (176, -590)), (ZDEJM + 0.12, (190, -640)), (ZDEJM + 0.22, (270, -420)), (ZDEJM + 0.34, (178, -220))])
        p.update(wP=(u, w), wL=(-u, w))
    elif ZDEJM + 0.34 <= t < KLADZ:
        k = pr(t, ZDEJM + 0.38, KLADZ - ZDEJM - 0.38)
        pas = ZIE - (M.BIODRO - 4) * S
        p.update(L=((lerp(x - 168 * S, PX_ + 40, ease(k)), lerp(pas - 230 * S, PH - 30, ease(k))),), wP=(lerp(168, 128, k), lerp(-230, 20, k)), lean=-12 * ease(k), kuc=36 * ease(k), kier=-1)
    elif KLADZ <= t < KLADZ + 0.30:
        k = 1 - pr(t, KLADZ + 0.08, 0.22)
        pas = ZIE - (M.BIODRO - 4) * S
        p.update(L=((lerp(x - 130 * S, PX_ + 40, k), lerp(pas + 24, PH - 30, k)),), lean=-12 * k, kuc=36 * k)
    if WCH + 0.5 < t < WCH + 0.9:
        p.update(kier=-1, mina="zdziwienie", lean=6, grot=-6)
    elif WCH + 0.9 <= t < NASADZA + 0.5:
        p["mina"] = "zdziwienie"
    p["grot"] = p.get("grot", 0) + tor(t, [(0, 3), (ZDEJM, 0), (ZDEJM + 0.3, 7), (WCH, 6), (WCH + 0.3, -6, wyh), (IMIE, -6), (RUSZYL + 0.3, 4), (12, 4)]) + szum(t, 3, 1.0)
    p.update(wz=wz, mrug=p["mina"] == "neutral" and mrugniecie(t, 0.66, 1.3, 1.62, 4.1, 6.4, 8.1))

    def kp(c, info):
        if kap:
            T.na_glowie(c, kam, info, S, rot=p.get("lean", 0) + p["grot"], sk=0.92, dy=-34 * S * pr(t, ZDEJM + 0.02, 0.10))
        elif t < ZDEJM + 0.34:
            a, b = info["rece"]["L"]["dlon"], info["rece"]["P"]["dlon"]
            klad(c, T.kapelusz(), (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 10, kam, 1.0, 0, 0.92 * S, 0.92 * S)
        elif t < ZDEJM + 0.62:
            k = ease(pr(t, ZDEJM + 0.38, KLADZ - ZDEJM - 0.38))
            d = info["rece"]["L"]["dlon"]
            klad(c, T.kapelusz(), lerp(x, d[0] - 40, min(1, 0.4 + k)), d[1] + 32 * k + 10, kam, 1.0, -8 * math.sin(math.pi * k), 0.92 * S, 0.92 * S)
    M.cialo(can, t, v, kam, x, ZIE + 2, p, kp)


def gx(t):
    return tor(t, [(0, -420), (WCH, -300), (BIERZE - 0.18, GX0, lambda u: u), (NASADZA + 0.1, GX0), (NASADZA + 0.4, GX0 + 24), (RUSZYL, GX0 + 24), (RUSZYL + 0.44, 900, lambda u: u), (5.86, 900), (6.10, 1020), (6.24, 1020), (6.44, 1110), (6.62, 1110), (UKLON, 960), (14, 960)])


def dlon_g(t, i):
    """Uścisk dłoni z pasażerem i: punkt między nimi, potrząsa."""
    kto, x, s, a = PASAZ[i]
    return x - 118 * s / 0.6, ZIE - (300 if i < 2 else 236) + 16 * math.sin((t - a) * 26) * (t > a)


def mcgregor_gra(can, t, v, kam):
    """Prawdziwy MacGregor: wchodzi, bierze kapelusz, wkłada go, prezentuje się, ściska dłonie, kłania się."""
    if t < WCH - 0.1:
        return
    x = gx(t)
    zie = ZIE + 4
    pas = zie - (M.BIODRO - 4) * GS
    idz = WCH - 0.1 < t < BIERZE - 0.18 or RUSZYL < t < RUSZYL + 0.44 or 5.86 < t < 6.10 or 6.24 < t < 6.44 or 6.62 < t < UKLON
    kier = -1 if 6.62 < t < UKLON else 1
    p = dict(s=GS, kier=kier, chod=t * 1.9 if idz else None, dlk=96, wys=44, mina="neutral", wz=1, sq=0.008 * math.sin(t * 3))
    na_gl = NASADZA <= t < UKLON - 0.04 or t > UKLON + 0.52
    kapw = None
    if BIERZE - 0.18 <= t < NASADZA + 0.20:
        u, w = tor(t, [(BIERZE - 0.18, (150, -40)), (BIERZE, ((PX_ - 34 - x) / GS, (PH - 34 - pas) / GS)), (BIERZE + 0.12, (270, -300)), (NASADZA - 0.06, (206, -600)), (NASADZA, (182, -560), wej), (NASADZA + 0.20, (182, -540))])
        p.update(wP=(u, w), lean=tor(t, [(BIERZE - 0.18, 0), (BIERZE, 9), (BIERZE + 0.14, -4), (9, 0)]), kuc=tor(t, [(BIERZE - 0.18, 0), (BIERZE, 24), (BIERZE + 0.14, 0), (9, 0)]))
        kapw = t < NASADZA
    elif NASADZA < t < RUSZYL:  # prezentuje się i salutuje
        k = back(pr(t, NASADZA + 0.20, 0.2), 1.8) if t < NASADZA + 1 else 1
        sal = pr(t, IMIE - 0.04, 0.12)
        p.update(wP=(lerp(182, 214, k), lerp(-540, lerp(-20, -440, sal), k)) if sal else (lerp(182, 176, k), lerp(-540, -40, k)), wL=(-176, -40), dP="otwarta" if sal > 0.4 else "piesc", mina="radosc" if t > IMIE - 0.1 else "neutral", wz=0, grot=tor(t, [(NASADZA, 0), (NASADZA + 0.3, -7), (IMIE, -5), (9, 0)]), sq=0.02 + 0.01 * math.sin(t * 3))
        if NASADZA + 0.2 < t < IMIE - 0.1 and p["wP"][0] < 200:
            p["wP"] = tor(t, [(NASADZA + 0.20, (182, -540)), (NASADZA + 0.34, (262, -260)), (NASADZA + 0.50, (178, -40)), (9, (178, -40))])
    elif t < UKLON and not idz:
        i = 0 if t < 5.95 else 1 if t < 6.3 else 2
        p.update(P=(dlon_g(t, i),), mina="radosc")
    elif t >= UKLON:  # ukłon z kapeluszem w dłoni, potem macha
        k = ease(pr(t, UKLON, 0.16)) * (1 - ease(pr(t, UKLON + 0.34, 0.2)))
        u, w = tor(t, [(UKLON, (182, -540)), (UKLON + 0.18, (262, -190), wyh), (UKLON + 0.34, (262, -190)), (UKLON + 0.43, (290, -370)), (UKLON + 0.52, (196, -540)), (UKLON + 0.70, (214, -440)), (14, (214, -440))])
        p.update(wP=(u + (14 * math.sin(t * 12) if t > UKLON + 0.7 else 0), w), wL=(-150, -120 * k + 20), lean=20 * k, grot=8 * k, kuc=16 * k, mina="radosc", dP="piesc" if t < UKLON + 0.6 else "otwarta")
        kapw = UKLON - 0.04 <= t <= UKLON + 0.52
    rot = p.get("lean", 0) + p.get("grot", 0)
    if NASADZA < t < NASADZA + 1.0:
        q = back(pr(t, NASADZA, 0.18), 1.6) * (1 - pr(t, NASADZA + 0.7, 0.3))
        klad(can, M.promienie((250, 224, 196)), x, 470, kam, 1, t * 18, 0.6 * q, 0.6 * q)

    def kp(c, info):
        if na_gl:
            T.na_glowie(c, kam, info, GS, 206, 0.92, rot + (4 * p["kier"] if p["chod"] is not None else 0) + drga(t, NASADZA, 6, 4, 5), dy=6 * drga(t, NASADZA, 1, 5, 6))
        elif kapw:
            d = info["rece"]["P"]["dlon"]
            kat = tor(t, [(BIERZE, 0), (BIERZE + 0.12, 26), (NASADZA, 0)]) if t < NASADZA else tor(t, [(UKLON, 0), (UKLON + 0.18, 70, wyh), (UKLON + 0.34, 70), (UKLON + 0.52, 0)])
            klad(c, T.kapelusz(), d[0] + (34 if t < NASADZA else -60 * pr(t, UKLON + 0.34, 0.18)), d[1] + 34, kam, 1.0, kat, 0.92 * GS, 0.92 * GS)
    M.cala(can, t, v, kam, "macgregor", x, zie, p, kp)


def dz_macgregor(S_):
    from dzwieki import dzwon, fale, papier, pop, skrzyp, stuk, swist, ton
    S_.dodaj(fale(S_.T), 0, 0.12)
    S_.dodaj(swist(0.16), ZDEJM - 0.1, 0.2, HM)
    S_.dodaj(papier(0.12), ZDEJM + 0.04, 0.24, HM)
    S_.dodaj(stuk(170, 0.14), KLADZ, 0.4, PX_)
    for j in range(7):
        S_.dodaj(stuk(120 + 10 * (j % 2), 0.12), WCH + 0.02 + 0.14 * j, 0.26 + 0.04 * j, -300 + 120 * j)
    S_.dodaj(swist(0.2), BIERZE - 0.02, 0.3, PX_)
    S_.dodaj(pop(220), NASADZA, 0.45, GX0)
    for j, f in enumerate((392, 494, 587, 784)):
        S_.dodaj(dzwon(f, 1.2, 3.4), NASADZA + 0.05 + 0.09 * j, 0.13, GX0)
    S_.dodaj(swist(0.16), IMIE - 0.16, 0.26, 540)
    S_.dodaj(stuk(150, 0.2), IMIE, 0.7, 540)
    for j in range(3):
        S_.dodaj(stuk(130 + 10 * (j % 2), 0.1), RUSZYL + 0.06 + 0.13 * j, 0.3, 600 + 120 * j)
    for _, x, _, a in PASAZ:
        for j in range(2):
            S_.dodaj(stuk(260, 0.05), a + 0.04 + 0.12 * j, 0.22, x - 60)
        for j in range(5):
            S_.dodaj(stuk(210 + 30 * j, 0.05), a + 0.36 + 0.16 * j, 0.12, x + 60 * j)
    S_.dodaj(swist(0.2, 300, 1800), UKLON, 0.28, 960)
    S_.dodaj(dzwon(880, 1.4, 3), ODBIJA, 0.3, 1100)
    S_.dodaj(skrzyp(120, 0.8), ODBIJA + 0.1, 0.18, 1100)
    S_.dodaj(ton(196, 185, 1.4, 1.2, 0.2), NAPOK, 0.07)


UJECIA = {"zamiana": (zamiana, dz_zamiana), "macgregor": (macgregor, dz_macgregor)}
