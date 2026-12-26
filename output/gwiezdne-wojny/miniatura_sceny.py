"""Pięć miniatur filmu „Star Wars Was Never Planned” w stylu „karton w warstwach” (silnik miniatura_karton.py).

  python3 -I output/gwiezdne-wojny/miniatura_sceny.py [1|2|3|4|5|zestawienie]   → publikacja/miniatura_<n>_{1440p.jpg,720p.jpg,160.png}

1 — pojedynek cieni z pierwszej klatki filmu (reżyser 26.12.2026: „jedna Vader tnie ujęcie”, potem wskazał klatkę: „tę scenę masz wziąć”),
2 — walka na lawie („jedna walka na lawie”): młody Lucas z numerem 1 i stary z numerem 4, na ołówki,
3 — VADER / NOT THE FATHER?!: z teczki z 1978 r. wyskakuje duch z tabliczką FATHER (początek filmu, 0:09),
4 — STAR WARS / REJECTED!: Lucas płacze z pieczątką na czole (1:01),
5 — $4 BILLION / PLAN: TRASHED!: stary Lucas i trzy konspekty w koszu (7:23–7:54).
Okładka EPISODE ONE → FOUR odpadła (reżyser 26.12.2026).
Prawa (KARTA.md): miniatura 1 to kadr naszego teatru cieni z filmu; w pozostałych postacie, stroje i rekwizyty są własne. Bez kroju logo: nazwa filmu tylko zwykłym Impactem.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import miniatura_karton as M  # noqa: E402
from miniatura_karton import *  # noqa: E402,F401,F403
from miniatura_karton import _szum  # noqa: E402

OUT = Path(__file__).resolve().parent / "publikacja"
BIEL = (253, 250, 243)
BRAZ = ((58, 40, 32), (88, 62, 48), (40, 28, 24))
SIWE = ((178, 176, 176), (216, 214, 212), (146, 144, 146))
M.OSOBY.update({
    "mlody": dict(wlosy=BRAZ, fryz="loki", stroj="koszula", kolor=(222, 158, 40), krata=(140, 74, 26), okulary=(34, 30, 32), broda=True),
    "stary": dict(wlosy=SIWE, fryz="gladkie", stroj="koszula", kolor=(40, 92, 132), krata=(196, 220, 232), okulary=(48, 44, 48), broda=True, zmarszczki=True),
    "stary_bordo": dict(wlosy=SIWE, fryz="gladkie", stroj="koszula", kolor=(150, 38, 52), krata=(238, 196, 150), okulary=(48, 44, 48), broda=True, zmarszczki=True),
})
_wlosy_nintendo = M._wlosy
MINA = ["strach"]


def _plama(x, y, r_, los, n=9):
    f = [los.uniform(0.84, 1.14) for _ in range(n)]
    return [(x + r_ * f[i] * math.cos(math.tau * i / n), y + r_ * f[i] * math.sin(math.tau * i / n)) for i in range(n)]


def broda(k, o):
    """Pełna broda i wąsy z papieru; usta w wycięciu dopasowanym do miny."""
    a, b, c = o["wlosy"]
    los = random.Random(4)
    m = MINA[0]
    usta = elipsa(0, 144, 48, 60) if m == "szok" else [(-78, 184), (-68, 122), (-32, 96), (32, 96), (68, 122), (78, 184), (40, 184), (0, 180), (-40, 184)] if m != "zlosc" else [(-74, 110), (0, 98), (74, 110), (70, 172), (0, 182), (-70, 172)]
    if m == "radosc":
        usta = luk((-90, 96), (0, 120), (90, 96)) + luk((90, 96), (58, 194), (0, 196)) + luk((0, 196), (-58, 194), (-90, 96))[1:]
    zew = [(-154, -26), (-170, 50), (-164, 130), (-138, 196), (-92, 244), (-34, 268), (34, 268), (92, 244), (138, 196), (164, 130), (170, 50), (154, -26)]
    k.kawalek(zew + [(130, -10), (124, 58), (92, 92), (40, 84), (0, 88), (-40, 84), (-92, 92), (-124, 58), (-130, -10)], a, gniot_=0.07, faktura=0.10, cien=(4, 8, 7, 0.5), rwany=3, dziury=[usta])
    for _ in range(46):  # kosmyki brody
        t = los.uniform(0.04, 0.96) * math.pi
        q = los.uniform(0.86, 1.02)
        x, y = 150 * q * math.cos(t), 60 + 190 * q * math.sin(t)
        if y > 196 or abs(x) > 98:
            k.kreska(luk((x, y - 16), (x * 0.97 + los.uniform(-9, 9), y), (x * 0.9, y + 17)), 5.5, los.choice((b, c)), 0.8, 2)
    for z in (-1, 1):  # wąsy
        k.kawalek(gladka([(z * 2, 84), (z * 44, 80), (z * 92, 106), (z * 98, 124), (z * 60, 114), (z * 4, 110)], 5), b, cien=(2, 5, 4, 0.5), rant=2, gniot_=0.05, faktura=0.09)


def _wlosy(k, o, tyl=False):
    if o["fryz"] != "loki":
        _wlosy_nintendo(k, o, tyl)
    else:
        a, b, c = o["wlosy"]
        los = random.Random(11 + tyl)
        kw = dict(gladki=True, gniot_=0.05, faktura=0.09, cien=(4, 7, 6, 0.5), rant=2)
        if tyl:
            for t in range(-20, 201, 20):
                x, y = 172 * math.cos(math.radians(t)), -70 - 176 * math.sin(math.radians(t))
                k.kawalek(_plama(x, y, 66, los), c, **kw)
        else:
            for t in range(-24, 205, 19):  # wianek loków wokół czoła
                x, y = 164 * math.cos(math.radians(t)), -92 - 134 * math.sin(math.radians(t))
                k.kawalek(_plama(x, y, los.uniform(46, 56), los), los.choice((a, a, c)), **kw)
            for t in range(6, 176, 21):
                x, y = 120 * math.cos(math.radians(t)), -128 - 74 * math.sin(math.radians(t))
                k.kawalek(_plama(x, y, los.uniform(34, 44), los), los.choice((a, b)), **kw)
            for t in range(-14, 196, 12):  # skręty
                q = los.uniform(0.86, 1.18)
                x, y = 158 * q * math.cos(math.radians(t)), -98 - 120 * q * math.sin(math.radians(t))
                k.kreska(elipsa(x, y, 17, 14, 14, los.uniform(0, 3), los.uniform(4.4, 5.8)), 5, b, 0.75, 2)
    if not tyl and o.get("broda"):
        broda(k, o)


M._wlosy = _wlosy


def twarz(k, kto, x, y, s, rot, mina, patrzy=(0, 0)):
    MINA[0] = mina
    glowa(k, kto, x, y, s, rot, mina, patrzy)


def koszula(k, kto, x, y, s, rot=0.0):
    """Tułów w kraciastej koszuli; barki w (±178, 78) jak w silniku."""
    o = M.OSOBY[kto]
    kol, kr = o["kolor"], o["krata"]
    with k.wejdz(x, y, rot, s):
        k.kawalek([(-52, -70), (52, -70), (60, 40), (-60, 40)], M.SK_C, cien=None)
        k.kawalek([(-70, 14), (70, 14), (166, 40), (212, 86), (222, 240), (206, 720), (-206, 720), (-222, 240), (-212, 86), (-166, 40)], kol, gniot_=0.10, faktura=0.07, cien=(8, 12, 12, 0.5), rwany=3, rdzen=M.KRAFT, rdzen_szer=4.5)
        for xx in (-162, -108, -54, 54, 108, 162):
            k.kreska([(xx, 62 if abs(xx) > 120 else 40), (xx * 1.02, 700)], 15, kr, 0.55)
        for yy in range(116, 700, 62):
            k.kreska([(-206, yy), (206, yy)], 15, kr, 0.55)
        k.kawalek([(-56, 6), (56, 6), (30, 84), (0, 118), (-30, 84)], (246, 243, 234), cien=None)
        k.kawalek([(-17, 104), (17, 104), (17, 720), (-17, 720)], M.ton(kol, 1.12), cien=(2, 4, 4, 0.4))
        for yy in (150, 236, 322):
            k.nit(0, yy, 8)
        for z in (-1, 1):
            k.kawalek([(z * 8, 100), (z * 66, -12), (z * 114, 30), (z * 88, 122), (z * 34, 142)], M.ton(kol, 1.16), gniot_=0.06, cien=(5, 8, 7, 0.5), rwany=2.5, rdzen=KREM_R, rdzen_szer=3)


def bark(x, y, s, z, rot=0.0):
    a, b = z * 178 * s, 78 * s
    c, q = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return x + a * c - b * q, y + a * q + b * c


def lucas(k, kto, x, y, s, rot, mina, patrzy=(0, 0), g=(0, -250, 0)):
    """Tułów z głową; (x, y) — nasada szyi, g — przesunięcie i obrót głowy."""
    koszula(k, kto, x, y, s, rot)
    twarz(k, kto, x + g[0] * s, y + g[1] * s, s, rot + g[2], mina, patrzy)


# ───────────────────────── rekwizyty ─────────────────────────

def olowek(k, x, y, kat, dl, w, kolor, gumka=(232, 120, 130)):
    """Wielki ołówek: (x, y) — koniec z gumką, kat — kierunek grafitu."""
    with k.wejdz(x, y, kat):
        r_ = w / 2
        k.kawalek([(-w * 0.62, -r_ * 0.8), (-w * 0.5, -r_), (0, -r_), (0, r_), (-w * 0.5, r_), (-w * 0.62, r_ * 0.8)], gumka, cien=(8, 12, 10, 0.55), rant=3, gniot_=0.04)
        k.kawalek(prost(-4, -r_ * 1.06, w * 0.52, r_ * 1.06), (206, 190, 150), cien=(4, 7, 6, 0.5), rant=3)
        for i in (0.12, 0.3):
            k.kreska([(w * i, -r_), (w * i, r_)], 5, (120, 104, 74), 0.8)
        d0, d1 = w * 0.5, dl - w * 1.25
        k.kawalek(prost(d0, -r_, d1, r_), kolor, cien=(9, 14, 11, 0.55), rant=3.5, gniot_=0.05, grad=0.04)
        k.kawalek(prost(d0, -r_, d1, -r_ * 0.36), M.ton(kolor, 1.18), cien=None, rant=0, alfa=0.9)
        k.kawalek(prost(d0, r_ * 0.36, d1, r_), M.ton(kolor, 0.76), cien=None, rant=0, alfa=0.9)
        k.kawalek([(d1 - 4, -r_), (dl, -r_ * 0.07), (dl, r_ * 0.07), (d1 - 4, r_), (d1 - 16, r_ * 0.6), (d1 + 6, r_ * 0.3), (d1 - 14, 0), (d1 + 6, -r_ * 0.3), (d1 - 16, -r_ * 0.6)], (240, 206, 152), cien=(5, 9, 7, 0.45), rant=2.5)
        q = dl - w * 0.46
        k.kawalek([(q, -r_ * 0.40), (dl + 6, -3), (dl + 6, 3), (q, r_ * 0.40)], (40, 36, 40), cien=None, rant=2)


def iskra(k, x, y, r0, r1, n, kolor, rot=0.0, **kw):
    los = random.Random(n)
    k.kawalek([(x + (r1 * los.uniform(0.78, 1.15) if i % 2 == 0 else r0) * math.cos(math.radians(rot) + math.pi * i / n), y + (r1 * los.uniform(0.78, 1.15) if i % 2 == 0 else r0) * math.sin(math.radians(rot) + math.pi * i / n)) for i in range(2 * n)],
              kolor, **{**dict(cien=(8, 12, 12, 0.45), rant=3, gniot_=0.04), **kw})


def lawa(k, y, amp, kolor, seed, brzeg=(255, 206, 84)):
    los = random.Random(seed)
    f = [los.uniform(0, 6) for _ in range(3)]
    g = [(x, y - amp * (0.6 * math.sin(x / 118 + f[0]) + 0.4 * math.sin(x / 57 + f[1]) + 0.5 * math.sin(x / 300 + f[2]))) for x in range(-60, 2080, 20)]
    k.kawalek(g + [(2080, 1260), (-60, 1260)], kolor, gniot_=0.07, faktura=0.05, rwany=4, rdzen=brzeg, rdzen_szer=9, cien=(0, -10, 14, 0.4))


def plomien(k, x, y, w, h, seed, kolory=((226, 62, 22), (250, 142, 30), (255, 222, 96))):
    los = random.Random(seed)
    for q, kol in zip((1, 0.7, 0.4), kolory):
        a = los.uniform(-0.12, 0.12) * w
        k.kawalek([(x - w / 2 * q, y), (x - w * 0.42 * q, y - h * 0.34 * q), (x - w * 0.24 * q, y - h * 0.24 * q), (x + a, y - h * q), (x + w * 0.2 * q, y - h * 0.34 * q), (x + w * 0.36 * q, y - h * 0.52 * q), (x + w / 2 * q, y)],
                  kol, cien=(4, 6, 8, 0.35) if q == 1 else None, rant=2.5, gniot_=0.04)


# ───────────────────────── kadr filmu ─────────────────────────

def klatka_filmu(t, x0, y0, szer):
    """Kadr naszego filmu (ujęcie d_sekret, teatr cieni) w 4K, wycięty: x0, y0, szer w pikselach wzorca 960 × 540."""
    p = Path(__file__).resolve().parent / "build" / "miniatury_tla" / f"d_sekret_{t}.png"
    if not p.exists():
        import os
        import subprocess
        p.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([sys.executable, "-B", "-I", str(p.parents[2] / "render.py"), "klatka", str(t), str(p)], check=True, env={**os.environ, "ROZDZIELCZOSC": "2160"})
    a = np.asarray(Image.open(p).convert("RGB").crop(tuple(round(v * 4) for v in (x0, y0, x0 + szer, y0 + szer * 0.5625))).resize((M.SZER, M.WYS), Image.LANCZOS), np.float32) / 255
    sz = a.mean(-1, keepdims=True)
    a = np.clip(sz + (a - sz) * 1.22, 0, 1) ** 0.78                    # tło jaśniejsze i żywsze: czarne sylwetki mocniej się odcinają na telefonie
    return Karton(Image.fromarray((np.clip(a * 1.06 - 0.055, 0, 1) * 255).astype(np.uint8)))


# ───────────────────────── sceny ─────────────────────────

def wariant_1():
    """Pojedynek cieni z pierwszej klatki filmu (reżyser 26.12.2026: „tę scenę masz wziąć”). Układ napisów reżysera: STAR WARS u góry po lewej,
    nad głową złoczyńcy, niżej WAS, na dole NEVER PLANNED?"""
    k = klatka_filmu("0.08", 62, 0, 700)
    szyld(k, "NEVER PLANNED?", od_lewej("NEVER PLANNED?", 184, 26), 990, 184, -1.5, seed=5, wiszacy=False, margy=0.18, papier_=ZOLTY_P)
    szyld(k, "WAS", od_lewej("WAS", 184, 60), 764, 184, -1.5, papier_=ZOLTY_P, seed=3, wiszacy=False, margy=0.18)
    szyld(k, "STAR WARS", od_lewej("STAR WARS", 160, 28), 116, 160, -1.5, papier_=CZERWIEN, tusz=BIEL, seed=8, wiszacy=False, margy=0.15)
    return k


def wariant_2():
    """Pojedynek na lawie: młody Lucas (1) i stary Lucas (4) krzyżują wielkie ołówki."""
    k = tlo_papier((92, 26, 40), zagniecenia=0.2)
    k.swiatlo(1000, 700, 640, (255, 140, 50), 0.95)
    k.winieta(0.74, 1000, 700)
    for x, w, h, kol in ((210, 760, 430, (70, 34, 52)), (1800, 800, 460, (70, 34, 52)), (1000, 980, 520, (92, 42, 54))):
        k.kawalek([(x - w / 2, 1060), (x - w * 0.09, 1060 - h), (x + w * 0.09, 1060 - h), (x + w / 2, 1060)], kol, gniot_=0.14, rwany=5, rdzen=(170, 92, 84), rdzen_szer=6, cien=(8, 12, 14, 0.5))
    for x0, dx in ((960, -120), (1010, 30), (1046, 170)):
        k.kawalek(wstega(luk((x0, 545), (x0 + dx * 0.3, 760), (x0 + dx, 1060)), 34, 76), (255, 128, 30), cien=None, rant=2, gniot_=0.06, rwany=3, rdzen=(255, 214, 90), rdzen_szer=8)
    lawa(k, 930, 26, (206, 48, 20), 1)
    for i, (x, w, h) in enumerate(((690, 150, 190), (1330, 160, 200), (850, 110, 170), (1170, 116, 180))):
        plomien(k, x, 990, w, h, i)
    lawa(k, 1004, 24, (238, 92, 24), 2)
    cel = (1000, 706)
    iskra(k, *cel, 110, 330, 13, (255, 190, 50), 6)
    iskra(k, *cel, 80, 220, 12, (255, 244, 206), 14, cien=None)
    for kto, z, num, kol in (("stary", 1, "4", (64, 150, 214)), ("mlody", -1, "1", (250, 196, 44))):
        p = Karton()
        s = 0.97
        px, py = 1000 + z * 716, 868
        koszula(p, kto, px, py, s, z * 4)
        twarz(p, kto, px - z * 10, py - 250 * s, s, z * -5, "zlosc", (-z * 15, 6))
        H = (1000 + z * 372, 914)
        kat = math.degrees(math.atan2(cel[1] - H[1], cel[0] - H[0]))
        kon = (H[0] - 170 * math.cos(math.radians(kat)), H[1] - 170 * math.sin(math.radians(kat)))
        b = bark(px, py, s, -z, z * 4)
        reka(p, kto, b, H, s, zgiecie=z, L=(170, 210), bez_dloni=True)
        dlon(p, *H, kat + z * 74, s * 1.1, "chwyt", czesc="spod")
        olowek(p, *kon, kat, 800, 92, kol)
        dlon(p, *H, kat + z * 74, s * 1.1, "chwyt", czesc="palce")
        with p.wejdz(px + z * 40, py + 146, z * 6):
            p.kawalek(prost(-92, -98, 92, 98), KREM, gniot_=0.04, rwany=4, rdzen=KREM_R, rdzen_szer=5, cien=(8, 12, 10, 0.55))
            litery(p, num, 0, 2, 142, CZERWIEN)
        k.postaw(p)
    lawa(k, 1112, 9, (252, 142, 34), 5)
    szyld(k, "4 BEFORE 1?!", 1000, 372, 164, -1.6, seed=4, papier_=ZOLTY_P, wiszacy=False, margy=0.2)
    szyld(k, "STAR WARS", 1000, 134, 200, -1.6, papier_=CZERWIEN, tusz=BIEL, seed=7, margy=0.2)
    los = random.Random(8)
    for i in range(20):
        a, r_ = los.uniform(0, math.tau), los.uniform(190, 420)
        x, y = cel[0] + r_ * math.cos(a), cel[1] + r_ * 0.62 * math.sin(a)
        if y > 560:
            iskra(k, x, y, 4, los.uniform(12, 24), 4, los.choice(((255, 206, 70), (255, 150, 40), (255, 246, 210))), los.uniform(0, 90), cien=(2, 3, 3, 0.4), rant=0)
    return k


def duch(k, x, y, s, rot=0.0):
    """Papierowy duch z tabliczką FATHER; (x, y) — środek głowy."""
    B, C = (246, 248, 250), (206, 216, 232)
    with k.wejdz(x, y, rot, s):
        dol = [(230, 330), (188, 398), (140, 338), (84, 412), (28, 346), (-30, 416), (-86, 344), (-142, 406), (-190, 338), (-230, 388)]
        k.kawalek([(-214, 60), (-206, -90), (-140, -196), (0, -240), (140, -196), (206, -90), (214, 60)] + dol, B, kolor2=C, gniot_=0.07, faktura=0.05, rwany=4, rdzen=(255, 255, 255), rdzen_szer=5, cien=(10, 16, 16, 0.5))
        k.kawalek([(150, -170), (206, -90), (214, 60), (230, 330), (188, 390), (168, 240), (160, 20)], (170, 184, 212), alfa=0.4, cien=None, rant=0)
        for z in (-1, 1):
            k.kawalek(elipsa(z * 70, -52, 34, 48), (28, 28, 44), cien=None, rant=2)
            k.kawalek(elipsa(z * 70 - 12, -72, 11, 14), (255, 255, 255), cien=None, rant=0)
            k.kawalek(elipsa(z * 126, 22, 34, 20), (246, 150, 150), alfa=0.6, cien=None, rant=0)
            k.kreska(luk((z * 36, -132), (z * 74, -160), (z * 112, -128)), 12, (28, 28, 44))
        k.kawalek(luk((-70, 24), (0, 48), (70, 24)) + luk((70, 24), (46, 104), (0, 106)) + luk((0, 106), (-46, 104), (-70, 24))[1:], (72, 18, 22), cien=None, rant=1.5)
        k.kawalek(luk((-30, 98), (0, 66), (30, 98)) + [(0, 105)], (206, 92, 88), cien=None, rant=1)


def pieczatka(k, txt, x, y, cap, rot, kolor=(206, 22, 28), ramka=True):
    """Odcisk pieczątki: czerwony tusz z podwójną ramką."""
    w, h = szer_napisu(txt, cap) + cap * 0.62, cap * 1.62
    with k.wejdz(x, y, rot):
        if ramka:
            for q, g in ((1.0, cap * 0.085), (0.0, cap * 0.035)):
                a, b = w / 2 - (1 - q) * cap * 0.15, h / 2 - (1 - q) * cap * 0.15
                k.kawalek(prost(-a, -b, a, b), kolor, dziury=[prost(-a + g, -b + g, a - g, b - g)], cien=None, rant=0, grad=0, faktura=0.12)
        litery(k, txt, 0, 2, cap, kolor, pedzel=0.7)


def stempel(k, x, y, s, rot):
    """Wielki drewniany stempel; (x, y) — środek gumy."""
    DR = (184, 116, 58)
    with k.wejdz(x, y, rot, s):
        k.kawalek(prost(-196, -30, 196, 34), (196, 26, 32), cien=(12, 20, 16, 0.6), rant=3, gniot_=0.05)
        k.kawalek(prost(-216, -118, 216, -22), DR, cien=(8, 12, 10, 0.5), rant=4, gniot_=0.08, grad=0.2)
        k.kawalek(prost(-216, -118, 216, -92), M.ton(DR, 1.22), cien=None, rant=1)
        k.kawalek([(-96, -118), (-52, -190), (-42, -300), (42, -300), (52, -190), (96, -118)], M.ton(DR, 0.9), cien=(8, 12, 10, 0.5), rant=4, gniot_=0.06, grad=0.25)
        k.kawalek(elipsa(0, -370, 112, 96), M.ton(DR, 1.08), cien=(8, 14, 12, 0.5), rant=4, gniot_=0.06, grad=0.35)
        k.kawalek(elipsa(-34, -404, 34, 20), (244, 200, 146), alfa=0.6, cien=None, rant=0)


def kartka_nie(k, x, y, w, rot, seed):
    los = random.Random(seed)
    h = w * 1.18
    with k.wejdz(x, y, rot):
        k.kawalek(prost(-w / 2, -h / 2, w / 2, h / 2), KREM, gniot_=0.05, rwany=3, rdzen=KREM_R, rdzen_szer=3, cien=(9, 14, 12, 0.5))
        for i in range(6):
            k.kreska([(-w * 0.36, h * (-0.34 + 0.13 * i)), (w * los.uniform(0.1, 0.36), h * (-0.34 + 0.13 * i))], w * 0.026, (120, 110, 104), 0.6)
        pieczatka(k, "NO!", 0, 0, w * 0.32, -14)


def banknot(k, x, y, w, rot):
    h = w * 0.48
    with k.wejdz(x, y, rot):
        k.kawalek(prost(-w / 2, -h / 2, w / 2, h / 2), (150, 206, 138), gniot_=0.07, cien=(7, 11, 9, 0.5), rant=3)
        k.kawalek(prost(-w * 0.45, -h * 0.4, w * 0.45, h * 0.4), (66, 138, 78), dziury=[prost(-w * 0.42, -h * 0.34, w * 0.42, h * 0.34)], cien=None, rant=0)
        k.kawalek(elipsa(0, 0, h * 0.33, h * 0.33), (66, 138, 78), cien=None, rant=1)
        litery(k, "$", 0, 0, h * 0.44, (232, 246, 220), pedzel=0)


def tom(k, num, x, y, w, rot):
    """Czerwony konspekt z numerem."""
    h = w * 1.32
    with k.wejdz(x, y, rot):
        k.kawalek(prost(-w / 2 + 10, -h / 2 + 8, w / 2 + 12, h / 2 + 8), (238, 230, 208), cien=(8, 13, 11, 0.55), rant=2)
        k.kawalek(prost(-w / 2, -h / 2, w / 2, h / 2), (190, 28, 32), gniot_=0.12, cien=None, rant=3, rwany=2, rdzen=(232, 130, 112), rdzen_szer=3)
        litery(k, num, 0, -h * 0.08, w * 0.46, (252, 236, 196), pedzel=0.2)


def kosz(k, x, y, s, rot, tyl=True):
    """Blaszany kosz na śmieci: tyl — wnętrze z rantem, potem (tyl=False) przednia ścianka; (x, y) — środek rantu."""
    ST = (170, 180, 190)
    with k.wejdz(x, y, rot, s):
        if tyl:
            k.kawalek(elipsa(0, 0, 250, 62), M.ton(ST, 1.12), cien=(10, 16, 14, 0.5), rant=3)
            k.kawalek(elipsa(0, 4, 226, 48), (44, 46, 54), cien=None, rant=0)
            return
        przod = [(250 * math.cos(math.pi - math.pi * i / 24), 62 * math.sin(math.pi * i / 24)) for i in range(25)]
        k.kawalek(przod + [(206, 520), (-206, 520)], ST, kolor2=M.ton(ST, 0.72), gniot_=0.06, cien=(12, 18, 16, 0.6), rant=4, grad=0.24)
        for i in range(-3, 4):
            k.kreska([(i * 66, 96 - abs(i) * 9), (i * 56, 520)], 13, M.ton(ST, 0.66), 0.7)
        k.kawalek(przod + [(a, b + 26) for a, b in przod[::-1]], M.ton(ST, 1.2), cien=(3, 8, 6, 0.5), rant=3)


def za_glowe(p, kto, px, py, s, rot, dx=266, dy=336, lx=372, ly=70):
    """Obie dłonie przy skroniach, łokcie szeroko."""
    for z in (-1, 1):
        reka_punkty(p, kto, bark(px, py, s, z, rot), (px + z * lx * s, py - ly * s), (px + z * dx * s * 0.86, py - dy * s * 0.86), s, kat_dloni=-90 - z * 22, poza="wierzch", lustro=z < 0, skala_dloni=0.95)


def wariant_3():
    """Z teczki z 1978 r. wyskakuje duch z tabliczką FATHER; Lucas łapie się za głowę."""
    k = tlo_papier((92, 62, 176), zagniecenia=0.19)
    k.swiatlo(1500, 640, 620, (214, 200, 255), 0.75)
    k.winieta(0.66, 1100, 640)
    los = random.Random(5)
    for i in range(26):
        x, y = los.uniform(30, 1970), los.uniform(30, 1090)
        iskra(k, x, y, 4, los.uniform(10, 22), 4, (255, 240, 176), los.uniform(0, 90), cien=(2, 3, 3, 0.4), rant=0)
    q = Karton()
    with q.wejdz(1500, 1122, -3):
        q.kawalek(prost(-330, -92, 330, 120), (238, 230, 208), cien=(8, 12, 10, 0.5), rant=3)
        q.kawalek(prost(-350, -76, 350, 140), (186, 28, 32), gniot_=0.12, cien=None, rant=3, rwany=3, rdzen=(232, 130, 112), rdzen_szer=4)
        litery(q, "1978 SCRIPT", 0, -30, 64, (252, 236, 196), pedzel=0.2)
    duch(q, 1500, 716, 0.76, 5)
    with q.wejdz(1486, 876, -5):
        q.kawalek(prost(-262, -82, 262, 82), KREM, gniot_=0.04, rwany=4, rdzen=KREM_R, rdzen_szer=5, cien=(9, 14, 11, 0.55))
        litery(q, "FATHER", 0, 2, 116, CZERWIEN)
    k.postaw(q)
    szyld(k, "NOT THE FATHER?!", 1000, 392, 166, -1.8, seed=4, papier_=ZOLTY_P, wiszacy=False, margy=0.2)
    szyld(k, "VADER", 1000, 146, 220, -1.8, papier_=CZERWIEN, tusz=BIEL, seed=7, margy=0.2, margx=0.5)
    p = Karton()
    px, py, s = 440, 1086, 0.94
    lucas(p, "mlody", px, py, s, -3, "szok", (17, -2), (0, -244, 2))
    za_glowe(p, "mlody", px, py, s, -3)
    k.postaw(p)
    for x, y, h, r_ in ((800, 690, 66, 42), (838, 806, 50, 58)):
        kropla(k, x, y, h, r_)
    return k


def wariant_4():
    """REJECTED! na pół kadru; Lucas płacze z odciskiem na czole, obok wisi wielki stempel."""
    k = tlo_papier((38, 92, 190), zagniecenia=0.19)
    k.swiatlo(1540, 660, 640, (190, 226, 255), 0.6)
    k.winieta(0.66, 1200, 620)
    for i, (x, y, w, a) in enumerate(((120, 960, 230, -16), (1000, 1010, 230, 12), (690, 1060, 210, -8), (1930, 200, 190, 14), (1180, 740, 170, 22))):
        kartka_nie(k, x, y, w, a, i)
    with k.wejdz(636, 476, -4):
        k.kawalek(prost(-620, -196, 620, 196), KREM, gniot_=0.05, rwany=6, rdzen=KREM_R, rdzen_szer=8, cien=(14, 20, 17, 0.6))
        pieczatka(k, "REJECTED!", 0, 0, 214, 0)
    szyld(k, "STAR WARS", od_lewej("STAR WARS", 196, 60), 150, 196, -2.5, papier_=CZERWIEN, tusz=BIEL, seed=3, wiszacy=False, margy=0.2)
    q = Karton()
    stempel(q, 420, 1060, 0.92, -12)
    k.postaw(q)
    p = Karton()
    px, py, s = 1622, 1006, 1.14
    lucas(p, "mlody", px, py, s, 3, "placz", (-6, 7), (0, -246, -3))
    za_glowe(p, "mlody", px, py, s, 3)
    with p.wejdz(px + 8, py - 246 * s - 138 * s, -9):
        p.kawalek(prost(-158, -52, 158, 52), KREM, gniot_=0.04, rwany=3, rdzen=KREM_R, rdzen_szer=3, cien=(5, 8, 7, 0.5))
        pieczatka(p, "REJECTED", 0, 0, 52, 0)
    k.postaw(p)
    return k


def wariant_5():
    """Stary Lucas płacze wśród banknotów, a jego trzy konspekty lecą do kosza."""
    k = tlo_papier((30, 128, 84), zagniecenia=0.19)
    k.swiatlo(1500, 640, 640, (220, 255, 190), 0.6)
    k.winieta(0.66, 1150, 620)
    for x, y, w, a in ((90, 660, 250, 24), (1130, 660, 240, -18), (90, 1000, 270, -14), (980, 1060, 270, 16), (1880, 120, 250, 18), (1580, 90, 220, -14), (1240, 930, 220, 40), (1930, 420, 220, 62), (1130, 850, 180, -50)):
        banknot(k, x, y, w, a)
    kosz(k, 560, 868, 0.98, -3)
    tom(k, "VII", 408, 792, 186, -20)
    tom(k, "IX", 716, 780, 186, 18)
    tom(k, "VIII", 556, 758, 196, 3)
    kosz(k, 560, 868, 0.98, -3, tyl=False)
    szyld(k, "PLAN: TRASHED!", od_lewej("PLAN: TRASHED!", 160, 18), 436, 160, -2.5, seed=6, wiszacy=False, margy=0.2)
    szyld(k, "$4 BILLION", od_lewej("$4 BILLION", 236, 40), 176, 236, -2.5, seed=9, papier_=ZOLTY_P, wiszacy=False, margy=0.18)
    p = Karton()
    px, py, s = 1640, 1036, 1.12
    lucas(p, "stary_bordo", px, py, s, 3, "placz", (-10, 7), (0, -246, -3))
    za_glowe(p, "stary_bordo", px, py, s, 3)
    k.postaw(p)
    return k


WARIANTY = {str(i): globals()[f"wariant_{i}"] for i in range(1, 6)}


def zapisz(k, n):
    """Lekkie podbicie kontrastu i ziarno, 2560 × 1440 do 2 MB, 1280 × 720 i sprawdzian 160 px."""
    a = k.rgb.clip(0, 255) / 255
    a = a + 0.10 * (a * a * (3 - 2 * a) - a) * 4 * 0.5
    sz = a.mean(-1, keepdims=True)
    a = sz + (a - sz) * 1.08
    a = a + (0.010 * _szum(M.WYS, M.SZER, 1.3, 77))[..., None]
    im = Image.fromarray((a.clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=1.4, percent=40, threshold=2))
    OUT.mkdir(exist_ok=True)
    im.resize((1280, 720), Image.LANCZOS).save(OUT / f"miniatura_{n}_720p.jpg", quality=94, optimize=True, subsampling=0)
    im.resize((160, 90), Image.LANCZOS).save(OUT / f"miniatura_{n}_160.png")
    cel = OUT / f"miniatura_{n}_1440p.jpg"
    for q in (93, 90, 87, 84, 80):  # YouTube przyjmuje miniatury do 2 MB
        im.save(cel, quality=q, optimize=True, subsampling=0 if q >= 90 else 2)
        if cel.stat().st_size < 1_950_000:
            break
    print(cel.name, cel.stat().st_size)


def zestawienie():
    """Wszystkie miniatury na jednym arkuszu i ich widok w wielkości z listy propozycji w telefonie."""
    f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 26)
    im = Image.new("RGB", (1660, 1520), (236, 236, 236))
    d = ImageDraw.Draw(im)
    for i in range(5):
        x, y = 20 + 820 * (i % 2), 50 + 500 * (i // 2)
        im.paste(Image.open(OUT / f"miniatura_{i + 1}_1440p.jpg").resize((800, 450), Image.LANCZOS), (x, y))
        d.text((x, y - 36), str(i + 1), font=f, fill=(20, 20, 20))
        im.paste(Image.open(OUT / f"miniatura_{i + 1}_160.png"), (840 + 190 * (i % 4), 1130 + 130 * (i // 4)))
        d.text((840 + 190 * (i % 4), 1098 + 130 * (i // 4)), str(i + 1), font=f, fill=(20, 20, 20))
    d.text((840, 1044), "Tak widać je na telefonie, na liście propozycji:", font=f, fill=(20, 20, 20))
    im.save(OUT / "miniatury_zestawienie.png")


if __name__ == "__main__":
    if sys.argv[1:] == ["zestawienie"]:
        zestawienie()
    else:
        for n in sys.argv[1:] or list(WARIANTY):
            zapisz(WARIANTY[n](), n)
