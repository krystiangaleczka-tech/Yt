"""Ósma miniatura filmu „Star Wars Was Never Planned”: STAR WARS / FROZEN! — Lucas zamarznięty w bryle lodu z szalikiem.

  python3 -I output/gwiezdne-wojny/miniatura_8.py   → publikacja/miniatura_8_{1440p.jpg,720p.jpg,160.png}

W filmie (2:23): „Fox got so nervous that it froze the entire project” — maszynopis stoi w bryle lodu, a sekretarka owija ją szalikiem.
Fakt: w październiku 1975 r. Fox wstrzymał projekt do grudniowego zebrania zarządu (FAKTY.md, `fox_stop`).
Tło: musztarda gabinetu Foxa (KARTA.md, palety), bo na niej lód odcina się najmocniej.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import miniatura_sceny as S  # noqa: E402
from miniatura_karton import *  # noqa: E402,F401,F403

LOD, LOD_J, LOD_C, SNIEG = (164, 224, 244), (230, 249, 255), (112, 194, 230), (252, 254, 255)


def sople(k, x0, x1, y, seed, dl=(40, 120), gestosc=46, y1=None):
    """Rząd sopli od x0 do x1 przy krawędzi (y → y1): każdy to osobny pasek kalki z jasnym rdzeniem."""
    los = random.Random(seed)
    x = x0 + los.uniform(0, 14)
    y1 = y if y1 is None else y1
    while x < x1 - 14:
        w, h = los.uniform(22, 40), los.uniform(*dl)
        yy = y + (y1 - y) * (x - x0) / (x1 - x0)
        k.kawalek([(x - w / 2, yy - 16), (x + w / 2, yy - 16), (x + w * 0.34, yy + h * 0.4), (x + w * 0.1, yy + h * 0.82), (x + los.uniform(-2, 2), yy + h), (x - w * 0.14, yy + h * 0.76), (x - w * 0.36, yy + h * 0.36)],
                  LOD, kolor2=LOD_J, cien=(4, 7, 5, 0.45), rant=3, gniot_=0.05, faktura=0.03)
        k.kreska([(x - w * 0.16, yy), (x - w * 0.08, yy + h * 0.62)], 5, (255, 255, 255), 0.8, 1.5)
        x += gestosc * los.uniform(0.65, 1.35)


def snieg(k, x0, x1, y, h, seed, y1=None):
    """Czapa śniegu na krawędzi: kłęby u góry, falisty dół."""
    los = random.Random(seed)
    y1 = y if y1 is None else y1
    n = max(4, round((x1 - x0) / 88))
    lin = lambda t: y + (y1 - y) * t  # noqa: E731
    g = [(x0 + (x1 - x0) * i / n, lin(i / n) - h * (los.uniform(0.7, 1.15) if 0 < i < n else 0.25)) for i in range(n + 1)]
    d = [(x1 - (x1 - x0) * i / (n + 2), lin(1 - i / (n + 2)) + h * los.uniform(0.1, 0.62)) for i in range(n + 3)]
    k.kawalek(gladka(g + d, 8), SNIEG, kolor2=(226, 241, 250), cien=(4, 9, 8, 0.45), rant=3, gniot_=0.03, faktura=0.025, grad=0.03)


def bryla(p, x, y, rot, lucas_):
    """Bryła lodu z kalki: tył, to, co w środku, przednia tafla, fazowane krawędzie, pęknięcia i odblaski."""
    ZEW = [(-420, -470), (-300, -520), (330, -506), (446, -420), (462, 300), (440, 640), (-430, 640), (-456, 120)]
    WEW = [(-346, -404), (-262, -438), (286, -424), (366, -362), (378, 300), (360, 640), (-352, 640), (-374, 110)]
    with p.wejdz(x, y, rot):
        p.kawalek(ZEW, (122, 202, 236), kolor2=(70, 156, 206), gniot_=0.14, faktura=0.04, cien=None, rant=3)
    w = Karton()
    lucas_(w)
    w.rgb = w.rgb * np.array([0.88, 0.95, 1.0], np.float32) + np.array([4, 16, 26], np.float32)  # chłodny odcień
    maska = Karton()
    with maska.wejdz(x, y, rot):
        maska.kawalek(ZEW, (255, 255, 255), cien=None, rant=0)
    w.a *= maska.a
    p._na(w.rgb, w.a, 0, 0)
    with p.wejdz(x, y, rot):
        p.kawalek(ZEW, LOD, alfa=0.13, gniot_=0.22, cien=None, rant=0)
        for i, (kol, al) in enumerate(((LOD_J, 0.90), (LOD_J, 0.84), (LOD, 0.86), (LOD, 0.80), (LOD, 0.80), (LOD_C, 0.6), (LOD_J, 0.72), (LOD_J, 0.84))):
            j = (i + 1) % 8
            if i != 5:
                p.kawalek([ZEW[i], ZEW[j], WEW[j], WEW[i]], kol, alfa=al, gniot_=0.14, faktura=0.03, cien=None, rant=3)
        for i in range(8):
            j = (i + 1) % 8
            if i != 5:
                p.kreska([WEW[i], WEW[j]], 5, (255, 255, 255), 0.8)
        for a, b in (((-330, -150), 74), ((-226, -60), 30)):  # ukośne odblaski
            p.kawalek([(a[0], a[1]), (a[0] + b * 0.4, a[1] - 4), (a[0] + 262 + b * 0.4, a[1] - 262), (a[0] + 262 - b, a[1] - 262)], (255, 255, 255), alfa=0.30, cien=None, rant=0)
        los = random.Random(5)
        for x0, y0, a, n in ((372, -300, 156, 7), (360, 160, 196, 5), (-366, 220, -24, 5)):  # pęknięcia z odnogami
            pt = [(x0, y0)]
            for i in range(n):
                a += los.uniform(-38, 38)
                q = los.uniform(24, 46)
                pt.append((pt[-1][0] + q * math.cos(math.radians(a)), pt[-1][1] + q * math.sin(math.radians(a))))
                if i % 2:
                    b = math.radians(a + los.choice((-60, 60)))
                    p.kreska([pt[-1], (pt[-1][0] + 34 * math.cos(b), pt[-1][1] + 34 * math.sin(b))], 4, (255, 255, 255), 0.85, 1.5)
            p.kreska(pt, 8, (255, 255, 255), 0.92, 2)
        for _ in range(24):  # pęcherzyki powietrza
            r_ = los.uniform(4, 10)
            a, b = los.uniform(-330, 340), los.uniform(-380, 330)
            if abs(a) > 215 or b < -330:
                p.kawalek(elipsa(a, b, r_, r_), (236, 250, 255), alfa=0.7, cien=None, rant=1.5)


def szalik(k, x, y, rot, dl, w):
    """Szalik w czerwono-białe pasy z filmu: jeden owijak wokół bryły i zwisający koniec z frędzlami."""
    C, B = (206, 30, 36), (250, 244, 232)
    kw = dict(gniot_=0.10, faktura=0.09, rant=3, rwany=2)

    def pas(L, w_, n):
        """Jeden pas papieru wzdłuż łamanej L, na nim naklejone czerwone pasy."""
        m = len(L) - 1
        k.kawalek(wstega(L, w_), B, cien=(6, 13, 11, 0.5), **kw)
        for i in range(0, n, 2):
            a, b = round(m * i / n), round(m * (i + 1) / n)
            k.kawalek(wstega(L[a:b + 1], w_ * 0.985), C, cien=None, gniot_=0.10, faktura=0.09, rant=2)
        for q in (-0.28, 0.02, 0.3):  # ścieg
            for i in range(1, m, 2):
                a, b = L[i], L[i + 1]
                d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
                nx, ny = -(b[1] - a[1]) / d * w_ * q, (b[0] - a[0]) / d * w_ * q
                k.kreska([(a[0] + nx, a[1] + ny), (a[0] + (b[0] - a[0]) * 0.6 + nx, a[1] + (b[1] - a[1]) * 0.6 + ny)], 3.5, (120, 60, 56), 0.35)
    with k.wejdz(x, y, rot):
        kon = luk((dl * 0.23, 0), (dl * 0.29, 120), (dl * 0.25, 262), 40)
        pas(kon, w * 0.86, 5)
        for i in range(7):
            xx = dl * 0.25 - w * 0.37 + i * w * 0.123
            k.kreska([(xx, 256), (xx - 4 + i, 300 + (i * 5) % 11)], 9, B if i % 2 else C, 1, 6)
        pas(luk((-dl / 2, -26), (0, 58), (dl / 2, -26), 66), w, 11)
        k.kawalek(gladka([(dl * 0.185, -w * 0.52), (dl * 0.29, -w * 0.55), (dl * 0.31, w * 0.54), (dl * 0.19, w * 0.6)], 8), C, cien=(6, 12, 10, 0.55), **kw)  # węzeł
        k.kreska(luk((dl * 0.225, -w * 0.34), (dl * 0.25, w * 0.1), (dl * 0.23, w * 0.4)), 6, (140, 14, 22), 0.8)


def wariant_8(tlo=(238, 122, 30)):
    k = tlo_papier(tlo, zagniecenia=0.17)
    k.swiatlo(700, 540, 860, (255, 226, 200), 0.45)
    k.winieta(0.5, 900, 560)
    los = random.Random(9)
    for _ in range(46):  # śnieg w powietrzu, za bryłą i napisami
        q = los.uniform(5, 15)
        k.kawalek(elipsa(los.uniform(20, 1980), los.uniform(20, 1100), q, q, 9), SNIEG, cien=(2, 4, 3, 0.35), rant=1)
    x, y, rot = 446, 578, -4

    def w_srodku(w):
        s = 1.36
        S.koszula(w, "mlody", x + 16, y + 402, s, rot + 1)
        S.MINA[0] = "zlosc"  # wycięcie brody pod zaciśnięte zęby, ale brwi i czoło wystraszone
        glowa(w, "mlody", x + 4, y + 46, s, rot + 4, "strach", (17, 1))
        with w.wejdz(x + 2, y + 44, rot + 4, 1.36):  # szron na brwiach, wąsach i oprawkach
            los = random.Random(2)
            w.kawalek([(-72, 110), (0, 100), (72, 110), (68, 172), (0, 181), (-68, 172)], (72, 18, 22), cien=None, rant=0)
            for y0, dy, h in ((112, 7, 27), (143, -6, 27)):  # szczękające zęby: rzędy przesunięte względem siebie
                for i in range(7):
                    a, u = -63 + 18 * i, dy if i % 2 else 0
                    w.kawalek([(a, y0 + u), (a + 17.4, y0 + u), (a + 16.6, y0 + h + u), (a + 0.8, y0 + h + u)], (255, 253, 246), cien=(1, 2, 2, 0.4), rant=1.5, faktura=0.02)
            for a, h in ((-5, 46), (9, 30)):  # sopel u nosa
                w.kawalek([(a - 10, 66), (a + 10, 66), (a + 2, 66 + h)], LOD_J, cien=(2, 3, 2, 0.5), rant=2)
            for z in (-1, 1):
                w.kawalek(gladka([(z * 24, -98), (z * 62, -112), (z * 108, -84), (z * 116, -70), (z * 64, -94), (z * 24, -84)], 6), SNIEG, cien=(1, 3, 2, 0.4), rant=1.5)  # szron na brwiach
                for i in range(5):  # i na końcach brody
                    a = z * (34 + 24 * i)
                    w.kawalek(elipsa(a + los.uniform(-5, 5), 250 - i * i * 4.6, los.uniform(9, 15), los.uniform(7, 11), 9), SNIEG, cien=(1, 3, 2, 0.4), rant=1.5)
            for i in range(17):  # śnieg we włosach
                q = math.radians(los.uniform(28, 152))
                w.kawalek(elipsa(178 * math.cos(q), -112 - 142 * math.sin(q), los.uniform(12, 25), los.uniform(9, 15), 10), SNIEG, cien=(2, 4, 3, 0.4), rant=2)
    p = Karton()
    bryla(p, x, y, rot, w_srodku)
    k.postaw(p, obrys=11)
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    szalik(k, x - 6 * c - 392 * s, y - 6 * s + 392 * c, rot, 934, 112)
    with k.wejdz(x, y, rot):
        sople(k, -420, 446, -470, 3, (50, 130), 74)
        snieg(k, -446, 476, -488, 62, 4)
    # napisy: śnieg na górnym brzegu, sople z dolnego
    for txt, sx, sy, cap, kw, sd in (("FROZEN!", 1476, 700, 228, dict(papier_=ZOLTY_P, seed=4, margx=0.2), 11), ("STAR WARS", 1468, 398, 156, dict(papier_=CZERWIEN, tusz=S.BIEL, seed=7, margx=0.24), 12)):
        r_ = 2.5
        w, h = szer_napisu(txt, cap) + 2 * kw["margx"] * cap, cap * 1.38
        if txt == "FROZEN!":
            with k.wejdz(sx, sy, r_):
                sople(k, -w / 2 + 20, w / 2 - 20, h / 2, sd, (50, 150), 62)
        szyld(k, txt, sx, sy, cap, r_, wiszacy=False, margy=0.19, **kw)
        if txt == "STAR WARS":
            with k.wejdz(sx, sy, r_):
                snieg(k, -w / 2 - 14, w / 2 + 12, -h / 2 - 12, 36, sd)
    return k


if __name__ == "__main__":
    S.zapisz(wariant_8(), 8)
