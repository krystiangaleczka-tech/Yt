"""Szósta miniatura filmu „Star Wars Was Never Planned”: THIS IS / LUKE?! — jedna twarz z dwóch wersji scenariusza.

  python3 -I output/gwiezdne-wojny/miniatura_6.py   → publikacja/miniatura_6_{1440p.jpg,720p.jpg,160.png}

Spod oddartej maski generała (pierwszy szkic, w filmie 1:28: GENERAL, AGE 60 i siwa broda z ząbków) wychodzi młoda kobieta
(wiosna 1975, w filmie 1:48: HE poprawione na SHE). Fakt: FAKTY.md, wiersz „W pierwszym szkicu Luke był starym generałem…”.
Czym różni się od miniatur 1–5: bohaterem jest postać ze scenariusza, a nie Lucas z rękami w górze; twarz zajmuje cały kadr, a napis
bez obrazu nic nie znaczy. Prawa (KARTA.md): obie postacie są własne — bez blond chłopca w tunice, koków, mieczy i kroju logo.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import miniatura_sceny as S  # noqa: E402
from miniatura_karton import *  # noqa: E402,F401,F403
from miniatura_karton import _rozmyj, _szum  # noqa: E402

X, Y, SK = 1492, 606, 1.76  # środek twarzy i skala
SIWY = ((186, 188, 192), (220, 222, 224), (142, 146, 152))
ZLOTE = ((236, 176, 58), (252, 208, 98), (198, 132, 36))
OLIWKA, CZERW, ZLOTO = (84, 98, 58), (176, 34, 36), (226, 172, 62)
TURKUS = (28, 142, 150)


def _oko(k, z, rx, ry, patrzy, teczowka, ey=-16):
    ex = z * 64
    k.kawalek(elipsa(ex, ey, rx + 5, ry + 5), SK_C, cien=None, rant=1.5, alfa=0.8)
    k.kawalek(elipsa(ex, ey, rx, ry), (252, 250, 244), cien=(2, 4, 4, 0.5), rant=1.5, faktura=0.02, grad=0.12)
    px, py = ex + patrzy[0], ey + patrzy[1]
    k.kawalek(elipsa(px, py, 19, 20), teczowka, rant=1, cien=(1, 2, 2, 0.4), faktura=0.04)
    k.kawalek(elipsa(px, py, 10.5, 11), (14, 11, 12), rant=0, cien=None, faktura=0)
    k.kawalek(elipsa(px - 6, py - 7, 5.5, 5.5), (255, 255, 255), rant=0, cien=None, faktura=0)


def zabki(x0, x1, y_gora, y_dol, n, amp, seed):
    """Dolny brzeg brody z papieru ciętego w zęby (jak broda doklejana w filmie w 1:28), od prawej do lewej."""
    los = random.Random(seed)
    out = []
    for i in range(2 * n + 1):
        t = i / (2 * n)
        x = x1 + (x0 - x1) * t
        luk_ = math.sin(math.pi * t) ** 0.75
        y = y_gora + (y_dol - y_gora) * luk_ + (amp if i % 2 else -amp * 0.55) * los.uniform(0.7, 1.2) * (0.45 + 0.55 * luk_)
        out.append((x + los.uniform(-5, 5), y))
    return out


def general(k):
    """Stary generał: czapka z daszkiem, krzaczaste brwi, sumiaste wąsy i broda z trzech warstw."""
    a, b, c = SIWY
    dart = dict(gniot_=0.10, faktura=0.07, rwany=3, rdzen=KRAFT, rdzen_szer=5, cien=(8, 12, 12, 0.5))
    # mundur
    k.kawalek([(-70, 180), (70, 180), (190, 226), (300, 274), (330, 420), (-330, 420), (-300, 274), (-190, 226)], OLIWKA, **dart)
    for z in (-1, 1):
        with k.wejdz(z * 226, 262, z * 17):  # płaski naramiennik: złota lamówka, dwa paski i nit
            k.kawalek([(-92, -26), (74, -26), (92, 0), (74, 26), (-92, 26)], ZLOTO, gniot_=0.06, cien=(4, 8, 7, 0.55), rant=3)
            k.kawalek([(-82, -16), (68, -16), (80, 0), (68, 16), (-82, 16)], CZERW, gniot_=0.06, cien=None, rant=2)
            for x in (-8, 22):
                k.kreska([(z * x - 8, -15), (z * x + 4, 15)], 9, ZLOTO)
            k.nit(z * 54, 0, 9)
    # głowa
    for z in (-1, 1):
        k.kawalek([(z * 140, -120), (z * 186, -110), (z * 192, -20), (z * 176, 50), (z * 140, 40)], c, gniot_=0.05, faktura=0.09, cien=(4, 7, 6, 0.5), rwany=2)
        k.kawalek([(z * 146, -28), (z * 180, -46), (z * 202, -8), (z * 194, 52), (z * 166, 84), (z * 142, 66)], ton(SKORA, 0.92))
        k.kreska(luk((z * 162, -14), (z * 188, -8), (z * 176, 48)), 5, SK_CC, 0.7, 2)
    k.kawalek([(-150, -110), (-122, -186), (122, -186), (150, -110), (156, 50), (142, 118), (84, 196), (-84, 196), (-142, 118), (-156, 50)], (232, 182, 140), cien=(6, 10, 10, 0.5), gniot_=0.03, rant=2.5)
    for z in (-1, 1):
        for q, al in ((0, 0.85), (13, 0.6)):  # worki pod oczami i bruzdy
            k.kreska(luk((z * 28, 26 + q), (z * 66, 48 + q), (z * 112, 22 + q)), 5, SK_CC, al, 2)
        k.kreska(luk((z * 122, -36), (z * 140, -26), (z * 146, -8)), 4.5, SK_CC, 0.8, 2)
        k.kreska(luk((z * 122, -18), (z * 136, -4), (z * 138, 14)), 4.5, SK_CC, 0.7, 2)
        _oko(k, z, 39, 33, (17, 2), (92, 112, 96))
        k.kawalek(elipsa(z * 64, -22, 46, 38, a0=math.pi, a1=math.tau) + [(z * 64 + 46, -20), (z * 64 - 46, -20)], (224, 170, 128), cien=(1, 5, 4, 0.5), rant=1.5)
        los = random.Random(21)  # krzaczasta brew: ząbki u góry
        g = [(z * (14 + 116 * i / 12), -58 - 34 * (i / 12) - (20 if i % 2 else 0) * los.uniform(0.7, 1.3)) for i in range(13)]
        d_ = [(z * (128 - 114 * i / 10), -62 + 34 * (i / 10) + (13 if i % 2 else 0) * los.uniform(0.7, 1.3)) for i in range(11)]
        k.kawalek(g + d_, a, gniot_=0.04, faktura=0.06, cien=(3, 8, 6, 0.65), rant=3)
        for i in range(7):
            x = 24 + 15 * i
            k.kreska([(z * x, -44 - 4.4 * i), (z * (x + 12), -66 - 4.4 * i)], 5, (246, 246, 246) if i % 2 else c, 0.9, 1.5)
    # broda: trzy warstwy, od najciemniejszej
    kw = dict(gniot_=0.05, faktura=0.05, cien=(5, 12, 10, 0.6), rwany=1.5, rdzen=(248, 248, 246), rdzen_szer=4)
    for x_, yg, yd, n, amp, kol, sd in ((184, 104, 350, 5, 34, (118, 122, 132), 1), (170, 84, 276, 5, 32, (160, 164, 172), 2), (156, 64, 196, 5, 26, (206, 209, 214), 3)):
        k.kawalek([(-x_, -6), (-x_ * 0.80, 40), (-94, 84), (0, 92), (94, 84), (x_ * 0.80, 40), (x_, -6)] + zabki(-x_, x_, yg, yd, n, amp, sd), kol, **kw)
    los = random.Random(8)
    for i in range(15):  # nacięcia włosów, na każdej warstwie osobno
        x = -140 + 20 * i + los.uniform(-5, 5)
        for y, kol in ((150, (150, 154, 162)), (226, (112, 116, 126)), (296, (86, 90, 100))):
            yy = y - abs(x) * 0.34 + los.uniform(-8, 8)
            if abs(x) < 150 - (y - 150) * 0.3:
                k.kreska(luk((x, yy - 18), (x * 0.98 + los.uniform(-4, 4), yy), (x * 0.95, yy + 20)), 4.5, kol, 0.75, 1.2)
    k.kawalek([(-16, -40), (16, -40), (26, 4), (50, 48), (40, 80), (0, 92), (-40, 80), (-50, 48), (-26, 4)], (222, 140, 112), cien=(5, 9, 7, 0.5), rant=2.5, grad=0.2)
    for z in (-1, 1):  # wąsy podkręcone do góry
        k.kawalek(gladka([(z * 2, 78), (z * 34, 66), (z * 82, 82), (z * 124, 78), (z * 158, 44), (z * 160, 2), (z * 140, -14), (z * 186, -18), (z * 206, 30), (z * 186, 88), (z * 138, 128), (z * 74, 138), (z * 18, 122)], 7), (244, 245, 246), gniot_=0.05, faktura=0.05, cien=(5, 13, 11, 0.7), rant=3.5)
        for i in range(4):
            k.kreska(luk((z * (16 + 7 * i), 86 + 9 * i), (z * 104, 112 + 7 * i), (z * (182 - 9 * i), 34 + 20 * i)), 4.5, (170, 174, 182), 0.85, 1.2)
    # czapka
    k.kawalek([(-172, -170), (-242, -236), (-222, -282), (-104, -312), (0, -322), (104, -312), (222, -282), (242, -236), (172, -170)], OLIWKA, gniot_=0.13, **{**{q: v for q, v in dart.items() if q != "gniot_"}})
    k.kreska(luk((-230, -240), (0, -290), (230, -240)), 8, CZERW, 0.95)
    k.kawalek(luk((-180, -192), (0, -226), (180, -192)) + luk((178, -122), (0, -152), (-178, -122)), CZERW, gniot_=0.07, cien=(3, 6, 5, 0.5), rant=3)
    k.kawalek(luk((-182, -132), (0, -164), (182, -132)) + luk((160, -92), (0, -62), (-160, -92)), (38, 36, 42), gniot_=0.08, cien=(4, 14, 12, 0.65), rant=4, grad=0.3)
    k.kreska(luk((-176, -132), (0, -162), (176, -132)), 9, ZLOTO)
    S.iskra(k, 0, -222, 30, 62, 11, ZLOTO, 8, cien=(4, 7, 6, 0.6))  # własna odznaka: papierowe słońce z nitem
    k.nit(0, -222, 20)
    for z in (-1, 1):
        k.nit(z * 170, -134, 10)


def dziewczyna(k):
    """Młoda bohaterka: długie złote włosy z przedziałkiem, piegi, uniesiona brew i pewny siebie uśmiech."""
    a, b, c = ZLOTE
    kw = dict(gniot_=0.05, faktura=0.09, cien=(4, 8, 7, 0.5))
    k.kawalek([(-150, -200), (-60, -262), (60, -266), (150, -214), (196, -110), (214, 40), (236, 170), (232, 300), (244, 420), (-244, 420), (-232, 300), (-236, 170), (-214, 40), (-196, -110)], c, gladki=True, **kw)
    # szyja i koszula
    k.kawalek([(-54, 150), (54, 150), (64, 300), (-64, 300)], SK_C, cien=None)
    k.kawalek([(-62, 234), (62, 234), (180, 270), (290, 318), (320, 440), (-320, 440), (-290, 318), (-180, 270)], TURKUS, gniot_=0.10, faktura=0.07, cien=(8, 12, 12, 0.5), rwany=3, rdzen=(206, 232, 226), rdzen_szer=5)
    for z in (-1, 1):
        k.kawalek([(0, 326), (z * 58, 218), (z * 112, 250), (z * 92, 330), (z * 40, 356)], ton(TURKUS, 1.22), gniot_=0.06, cien=(5, 8, 7, 0.5), rwany=2.5, rdzen=(206, 232, 226), rdzen_szer=4)
    # twarz
    k.kawalek([(-150, -110), (-122, -186), (-40, -212), (40, -212), (122, -186), (150, -110), (152, 40), (132, 112), (72, 186), (30, 212), (-30, 212), (-72, 186), (-132, 112), (-152, 40)], (246, 206, 168), cien=(6, 10, 10, 0.5), gniot_=0.015, rant=2.5)
    k.kawalek([(150, -110), (152, 40), (132, 112), (72, 186), (30, 212), (96, 106), (120, 20), (118, -120)], SK_C, alfa=0.35, cien=None, rant=0, grad=0)
    los = random.Random(4)
    for z in (-1, 1):
        k.kawalek(elipsa(z * 100, 62, 34, 23), (242, 150, 126), alfa=0.5, cien=None, rant=0)
        for x, y in ((44, 46), (60, 60), (74, 44), (90, 62), (106, 46), (118, 66), (72, 74)):
            k.kawalek(elipsa(z * x + los.uniform(-4, 4), y + los.uniform(-3, 3), 4.4, 4), (196, 112, 72), alfa=0.85, cien=None, rant=0)
        _oko(k, z, 45, 45, (-9, 1), (38, 132, 120))
        # powieka i rzęsy
        L = luk((z * 16, -24), (z * 58, -82), (z * 114, -34))
        k.kawalek(L + luk((z * 114, -34), (z * 62, -66), (z * 16, -24))[1:], (44, 30, 30), cien=(1, 3, 3, 0.4), rant=0)
        for t, dl in ((9, 22), (11, 27), (13, 30)):
            x, y = L[t]
            k.kawalek(kosmyk((x, y), (x + z * dl * 0.7, y - dl * 0.3), (x + z * dl * 1.15, y - dl), 11), (44, 30, 30), cien=None, rant=0)
        k.kawalek(gladka([(z * 22, -98), (z * 62, -132), (z * 118, -112), (z * 124, -100), (z * 66, -112), (z * 24, -82)], 6), (168, 104, 34), faktura=0.09, cien=(2, 5, 4, 0.5))
    k.kawalek([(-9, -20), (9, -20), (13, 20), (25, 46), (18, 62), (0, 67), (-18, 62), (-25, 46), (-13, 20)], (238, 176, 142), cien=(4, 7, 6, 0.45), rant=2.5, grad=0.2)
    # uśmiech wyżej z prawej strony
    CIEM, ZAB = (92, 20, 30), (255, 252, 244)
    g, d = luk((-70, 108), (6, 126), (80, 90)), luk((80, 90), (62, 158), (4, 164)) + luk((4, 164), (-46, 156), (-70, 108))[1:]
    k.kawalek([(-80, 100)] + luk((-70, 99), (-26, 96), (0, 106)) + luk((0, 106), (30, 92), (84, 80)) + [(91, 86)] + luk((85, 98), (68, 172), (4, 178)) + luk((4, 178), (-56, 170), (-80, 106)), (206, 84, 84), cien=(2, 4, 4, 0.45), rant=2.5)
    k.kawalek(g + d, CIEM, cien=None, rant=0)
    k.kawalek(luk((-62, 113), (8, 129), (75, 96)) + luk((66, 122), (10, 148), (-52, 134)), ZAB, cien=(1, 3, 2, 0.4), rant=1.5, faktura=0.02)
    k.kreska(luk((92, 70), (106, 80), (102, 102)), 5.5, SK_CC, 0.9, 2)
    # włosy z przodu: faliste płaty wzdłuż policzka, ich początki chowa grzywka
    def fala(x0, x1, w):  # płat zwężony u góry, żeby nie robił kantu nad skronią
        os_ = [(z * (x0 + (x1 - x0) * i / 10 + 15 * math.sin(i * 1.05 + x0) - max(0, 2 - i) * 22), -150 + 60 * i, w / 2 * min(1, 0.3 + 0.24 * i)) for i in range(11)]
        return [(x - r_, y) for x, y, r_ in os_] + [(x + r_, y) for x, y, r_ in os_[::-1]]

    for z in (-1, 1):
        for x0, x1, w, kol in ((198, 222, 92, c), (176, 200, 74, a), (194, 230, 58, b), (164, 172, 40, b)):
            k.kawalek(fala(x0, x1, w), kol, gladki=True, **kw)
        for x0, x1 in ((184, 214), (206, 238), (170, 190)):
            k.kreska([(z * (x0 + (x1 - x0) * i / 10 + 15 * math.sin(i * 1.05 + x0)), -130 + 58 * i) for i in range(11)], 5, ton(c, 0.86), 0.7, 2)
    k.kawalek([(-30, -258), (-90, -250), (-164, -204), (-214, -110), (-218, 10), (-178, -10), (-150, -100), (-96, -156), (-44, -186)], a, **kw)
    k.kawalek([(-44, -254), (40, -280), (140, -244), (208, -156), (232, -40), (222, 66), (184, 10), (160, -84), (112, -140), (30, -166), (-46, -178)], a, **kw)
    for p0, p1, p2, w, kol in (((-36, -236), (120, -262), (206, 20), 60, b), ((-40, -206), (96, -206), (168, -56), 40, c), ((20, -262), (176, -262), (222, -20), 34, ton(b, 1.06)), ((-42, -192), (50, -186), (120, -124), 26, b)):
        k.kawalek(kosmyk(p0, p1, p2, w, 16), kol, **kw)


def rozdarcie(seed=5):
    """Odległość (jednostki płótna) każdego piksela od linii darcia: dodatnia po lewej, na masce generała."""
    los = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:WYS, 0:SZER].astype(np.float32)
    yy, xx = yy / U, xx / U
    py = np.array([-40, 90, 250, 400, 520, 640, 780, 900, 1020, 1170], np.float32)
    px = np.array([96, 40, 62, 6, 26, -16, 4, -58, -34, -96], np.float32) + X
    lin = np.interp(yy[:, 0], py, px)
    for krok, amp in ((46, 15), (17, 7), (6, 2.6)):
        w = np.arange(-20, 1200 + krok, krok)
        lin = lin + np.interp(yy[:, 0], w, los.uniform(-1, 1, len(w))) * amp
    return lin[:, None] - xx


def oddarta(k, d, szer=30, seed=2, odgiecie=1.0):
    """Zostawia z warstwy k część o d > 0; przy darciu widać włóknisty rdzeń papieru o zmiennej szerokości."""
    n = np.clip(0.75 * _szum(WYS, SZER, 58, seed) + 0.35 * _szum(WYS, SZER, 12, seed + 1) + 0.16 * _szum(WYS, SZER, 3, seed + 2), -1.6, 1.6)
    p = Karton()
    m = np.clip(d * U + 0.5, 0, 1)
    rdz = np.clip((szer * (1 + 0.5 * n) - d) * U / 2 + 0.5, 0, 1)[..., None]
    barwa = np.array((250, 246, 236), np.float32) * (1 + 0.05 * papier()[:WYS, :SZER] - 0.10 * np.clip(1 - d / 9, 0, 1) * odgiecie)[..., None]
    cien = 1 - 0.34 * np.exp(-np.maximum(d - szer * (1 + 0.5 * n), 0) / 13)[..., None]  # farba podwija się przy rdzeniu
    p.rgb = k.rgb * cien * (1 - rdz) + barwa * rdz
    p.a = k.a * m
    return p


def wariant_6(tlo=(206, 34, 112)):
    k = tlo_papier(tlo, zagniecenia=0.17)
    k.swiatlo(X + 60, 560, 720, (255, 206, 214), 0.55)
    k.winieta(0.62, X - 60, 600)
    d = rozdarcie()
    g, n = Karton(), Karton()
    with g.wejdz(X, Y, 3, SK):
        dziewczyna(g)
    with n.wejdz(X, Y, 3, SK):
        general(n)
    p = Karton()  # jedna głowa: dziewczyna pod spodem, na niej reszta maski
    g.a *= np.clip((26 - d) * U + 0.5, 0, 1)
    p._na(g.rgb, g.a, 0, 0)
    lewa = oddarta(n, d)
    sm = _rozmyj(lewa.a, 15 * U) * 0.62  # cień maski tylko na dziewczynie
    sm = np.roll(np.roll(sm, round(15 * U), 1), round(9 * U), 0)
    p.rgb *= (1 - sm)[..., None]
    p._na(lewa.rgb, lewa.a, 0, 0)
    k.postaw(p, obrys=12)
    szyld(k, "THIS IS", 486, 322, 228, -4, seed=4, papier_=ZOLTY_P, wiszacy=False, margy=0.2)
    szyld(k, "LUKE?!", 548, 680, 278, -4, papier_=CZERWIEN, tusz=S.BIEL, seed=7, wiszacy=False, margy=0.17, margx=0.2)
    return k


if __name__ == "__main__":
    S.zapisz(wariant_6(), 6)
