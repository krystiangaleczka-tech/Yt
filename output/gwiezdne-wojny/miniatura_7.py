"""Siódma miniatura filmu „Star Wars Was Never Planned”: pudło STAR WARS / MASTER PLAN, z którego wylatuje tylko mól.

  python3 -I output/gwiezdne-wojny/miniatura_7.py   → publikacja/miniatura_7_{1440p.jpg,720p.jpg,160.png}

W filmie (5:19): Kurtz otwiera wielkie pudło po maszynopisie, a w środku jest jedna mała kartka i mól; „there wasn't enough material”
(FAKTY.md, wiersz o Kurtzu). Puste pudło jest żartem sceny, nie faktem: Lucas miał ok. 15 stron notatek (mówi to lektor w 5:30).
Czym różni się od reszty: nie ma człowieka, a napis jest etykietą rekwizytu, więc dowcip czyta się z przedmiotu.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import miniatura_sceny as S  # noqa: E402
from miniatura_karton import *  # noqa: E402,F401,F403

KART, KART_J, KART_C = (198, 146, 88), (224, 176, 116), (122, 80, 46)
KREMOWY, RUDY, BRUNAT = (246, 232, 198), (224, 116, 40), (92, 54, 40)


def _skrzydlo(pts, z, q=1.0, falbana=0.0, sr=None):
    """Kontur skrzydła (lustro z = ±1) zmniejszony q razy wokół środka, z falbanką na brzegu."""
    g = gladka(pts, 12)
    cx, cy = sr or (sum(p[0] for p in g) / len(g), sum(p[1] for p in g) / len(g))
    out = []
    for i, (x, y) in enumerate(g):
        f = q * (1 + falbana * abs(math.sin(i * 0.42)))
        out.append((z * (cx + (x - cx) * f), cy + (y - cy) * f))
    return out


def mol(k, x, y, s, rot=0.0):
    """Mól przyłapany w pudle: wzruszone skrzydła, wielkie oczy i zawstydzony uśmiech. (x, y) — środek tułowia."""
    GORNE = [(24, -56), (150, -200), (330, -296), (500, -318), (560, -262), (520, -130), (430, -20), (250, 34), (60, 26)]
    DOLNE = [(20, -10), (200, 8), (350, 30), (404, 110), (356, 208), (240, 246), (120, 196), (34, 96)]
    kw = dict(gniot_=0.07, faktura=0.07, rwany=3, rdzen=(255, 250, 236), rdzen_szer=5, cien=(8, 14, 13, 0.55))
    with k.wejdz(x, y, rot, s):
        for z in (-1, 1):
            k.kawalek(_skrzydlo(DOLNE, z, 1, 0.05), (214, 180, 128), **kw)
            k.kawalek(_skrzydlo(DOLNE, z, 0.76), RUDY, **{**kw, "cien": (3, 6, 5, 0.4)})
            k.kawalek(_skrzydlo(DOLNE, z, 0.52), KREMOWY, **{**kw, "cien": (3, 5, 4, 0.35)})
        for z in (-1, 1):
            k.kawalek(_skrzydlo(GORNE, z, 1, 0.05), KREMOWY, **kw)
            k.kawalek(_skrzydlo(GORNE, z, 0.84), (206, 162, 104), **{**kw, "cien": (3, 6, 5, 0.4)})
            k.kawalek(_skrzydlo(GORNE, z, 0.70), KREMOWY, **{**kw, "cien": (3, 5, 4, 0.35)})
            for a, b in (((60, -40), (470, -250)), ((60, -26), (480, -140)), ((60, -10), (390, -40))):
                k.kreska(luk((z * a[0], a[1]), (z * (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 26), (z * b[0], b[1])), 6, (190, 150, 98), 0.7, 2)
            for r_, kol in ((74, BRUNAT), (54, RUDY), (32, (255, 214, 84)), (17, BRUNAT)):  # pawie oko
                k.kawalek(elipsa(z * 344, -162, r_, r_ * 0.94), kol, gniot_=0.04, cien=(2, 5, 4, 0.4), rant=2)
        # tułów w prążki
        k.kawalek(gladka([(-52, -40), (0, -70), (52, -40), (62, 60), (40, 170), (0, 226), (-40, 170), (-62, 60)], 8), (150, 104, 70), gniot_=0.08, faktura=0.09, cien=(6, 12, 10, 0.55), rant=3)
        for yy, w in ((62, 60), (104, 54), (144, 44), (180, 30)):
            k.kawalek(luk((-w, yy), (0, yy + 26), (w, yy)) + luk((w - 3, yy + 17), (0, yy + 42), (-w + 3, yy + 17)), KREMOWY, cien=None, rant=1.5)
        # czułki jak grzebyki
        for z in (-1, 1):
            L = luk((z * 34, -196), (z * 60, -300), (z * 196, -316), 16)
            for i in range(3, 17):
                (x0, y0), t = L[i], i / 16
                for kat in (-62, 62):
                    a = math.atan2(L[i][1] - L[i - 1][1], L[i][0] - L[i - 1][0]) + math.radians(kat)
                    q = 34 * (1.15 - t)
                    k.kreska([(x0, y0), (x0 + q * math.cos(a), y0 + q * math.sin(a))], 7, BRUNAT, 1, 3)
            k.kawalek(wstega(L, 13, 6), BRUNAT, cien=(3, 6, 4, 0.5), rant=2)
        # futrzany kołnierz i głowa
        los = random.Random(6)
        futro = lambda rx, ry, y0, n, a: [((rx + (a if i % 2 else 0) * los.uniform(0.6, 1.3)) * math.cos(math.tau * i / n), y0 + (ry + (a if i % 2 else 0) * los.uniform(0.6, 1.3)) * math.sin(math.tau * i / n)) for i in range(n)]  # noqa: E731
        k.kawalek(futro(104, 58, -30, 44, 24), KREMOWY, gniot_=0.05, faktura=0.08, cien=(5, 10, 9, 0.55), rant=2.5)
        k.kawalek(futro(122, 100, -126, 52, 18), (176, 126, 86), gniot_=0.05, faktura=0.09, cien=(6, 12, 10, 0.55), rant=2.5)
        for z in (-1, 1):
            k.kawalek(elipsa(z * 54, -142, 55, 60), BRUNAT, cien=None, rant=1.5)
            k.kawalek(elipsa(z * 54, -142, 48, 53), (253, 251, 246), cien=(2, 4, 4, 0.5), rant=1.5, faktura=0.02, grad=0.12)
            k.kawalek(elipsa(z * 46, -138, 19, 21), (24, 18, 20), cien=None, rant=1, faktura=0.02)
            k.kawalek(elipsa(z * 46 - 7, -146, 6.5, 6.5), (255, 255, 255), cien=None, rant=0)
            k.kawalek(gladka([(z * 16, -216), (z * 54, -238), (z * 100, -214), (z * 98, -202), (z * 56, -220), (z * 20, -200)], 6), BRUNAT, cien=(2, 5, 4, 0.5))
            k.kawalek(elipsa(z * 92, -82, 21, 13), (240, 132, 104), alfa=0.7, cien=None, rant=0)
        g, d = luk((-46, -78), (0, -66), (46, -78)), luk((46, -78), (40, -42), (0, -40)) + luk((0, -40), (-40, -42), (-46, -78))[1:]
        k.kawalek(g + d, BRUNAT, cien=None, rant=1)
        k.kawalek([(-38, -72), (0, -63), (38, -72), (33, -52), (0, -48), (-33, -52)], (255, 252, 244), cien=None, rant=1, faktura=0.02)
        for xx in (-20, 0, 20):
            k.kreska([(xx, -67), (xx, -50)], 2.6, (170, 156, 140), 0.9)


def pajeczyna(k, x, y, r_, a0, a1, n=5):
    kat = [math.radians(a0 + (a1 - a0) * i / (n - 1)) for i in range(n)]
    for a in kat:
        k.kreska([(x, y), (x + r_ * math.cos(a), y + r_ * math.sin(a))], 4, (236, 232, 222), 0.75, 2)
    for q in (0.3, 0.52, 0.74, 0.94):
        for a, b in zip(kat, kat[1:]):
            m = (a + b) / 2
            k.kreska(luk((x + r_ * q * math.cos(a), y + r_ * q * math.sin(a)), (x + r_ * q * 0.8 * math.cos(m), y + r_ * q * 0.8 * math.sin(m)), (x + r_ * q * math.cos(b), y + r_ * q * math.sin(b))), 3.4, (236, 232, 222), 0.7)


def dziurka(k, x, y, r_, seed):
    """Dziura wygryziona w papierze: widać karton pudła i cień brzegu."""
    los = random.Random(seed)
    p = gladka([(x + r_ * los.uniform(0.78, 1.18) * math.cos(math.tau * i / 9), y + r_ * los.uniform(0.78, 1.18) * math.sin(math.tau * i / 9)) for i in range(9)], 5)
    k.kawalek([(x + (a - x) * 1.14, y + (b - y) * 1.14) for a, b in p], (255, 244, 206), cien=None, rant=0)
    k.kawalek(p, ton(KART, 0.62), cien=None, rant=0, faktura=0.08)
    k.kawalek([(a + r_ * 0.12, b + r_ * 0.16) for a, b in [(x + (a - x) * 0.84, y + (b - y) * 0.84) for a, b in p]], ton(KART, 0.92), cien=None, rant=0, faktura=0.08)


def wariant_7(tlo=(20, 146, 152)):
    k = tlo_papier(tlo, zagniecenia=0.18)
    k.swiatlo(1040, 420, 700, (206, 255, 236), 0.6)
    k.winieta(0.66, 1040, 520)
    dart = dict(gniot_=0.09, faktura=0.08, rwany=4, rdzen=(236, 206, 160), rdzen_szer=6, cien=(10, 16, 15, 0.55))
    q = Karton()
    with q.wejdz(1000, 640, -2.2):
        q.kawalek([(-700, -150), (640, -150), (846, 40), (-850, 40)], (58, 36, 26), cien=None, rant=0, gniot_=0.08)  # wnętrze
        q.kawalek([(-700, -150), (640, -150), (668, -92), (-730, -92)], (92, 60, 40), cien=None, rant=0, gniot_=0.08)
        pajeczyna(q, -712, -146, 250, 4, 62)
        q.kawalek([(-700, -146), (-852, 34), (-1080, -128), (-930, -330)], KART_J, **dart)  # boczne klapy odchylone na zewnątrz
        q.kawalek([(640, -146), (850, 34), (1080, -150), (884, -346)], ton(KART_J, 0.9), **dart)
    k.postaw(q, obrys=11)
    m = Karton()
    mol(m, 1010, 394, 0.95, 4)
    k.postaw(m, obrys=11)
    p = Karton()
    with p.wejdz(1000, 640, -2.2):
        p.kawalek([(-860, 18), (-420, 26), (60, 14), (520, 24), (856, 12), (838, 640), (-838, 640)], KART, **dart)
        p.kawalek([(-96, 18), (96, 18), (92, 640), (-92, 640)], (226, 196, 146), alfa=0.55, cien=None, rant=1, gniot_=0.04)  # taśma
    k.postaw(p, obrys=11)
    szyld(k, "MASTER PLAN", 946, 994, 184, -2.2, seed=4, papier_=ZOLTY_P, wiszacy=False, margy=0.17, margx=0.26)
    szyld(k, "STAR WARS", 1000, 764, 184, -2.2, papier_=CZERWIEN, tusz=S.BIEL, seed=7, wiszacy=False, margy=0.17, margx=0.26)
    for x, y, r_, sd in ((1583, 1030, 22, 1), (1580, 962, 12, 2), (1088, 1034, 16, 3)):
        dziurka(k, x, y, r_, sd)
    los = random.Random(3)
    for _ in range(26):  # kurz wzbity z pudła
        x, y, r_ = los.uniform(220, 1790), los.uniform(330, 640), los.uniform(4, 11)
        if abs(x - 1010) > 330 or y > 560:
            k.kawalek(elipsa(x, y, r_, r_ * 0.85, 9), (244, 230, 198), alfa=0.85, cien=(2, 3, 3, 0.35), rant=1)
    return k


if __name__ == "__main__":
    S.zapisz(wariant_7(), 7)
