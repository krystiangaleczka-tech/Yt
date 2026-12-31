"""Dekoracje, rekwizyty i klienci Shortsa „Milioner 1945” — wszystko z papieru (faktura, darty brzeg, klej), tusz i kreskowanie."""
import hashlib
import math
import os
import pickle
import random
from functools import lru_cache, wraps
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

import lalka as L
from lalka import K, P, Z, kawalek, klej, kreski, krzywa, px, sh
from silnik import H, INK, OTWOR, Q, W, zrob
FONT = next(f for f in ("/System/Library/Fonts/Supplemental/Baskerville.ttc", "C:/Windows/Fonts/georgiab.ttf",
                        "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf") if os.path.exists(f))
font = lru_cache(None)(lambda r: ImageFont.truetype(FONT, int(r), index=1 if FONT.endswith("Baskerville.ttc") else 0))
HERE = Path(__file__).resolve().parent
_wersja = hashlib.md5(b"".join((HERE / f).read_bytes() for f in ("rysunki.py", "silnik.py", "lalka.py", "lalka_baza.py")) + str(Q).encode()).hexdigest()[:10]
SKLAD = HERE / "build" / _wersja


def arkusz(f):
    """Arkusz liczony raz: pamięć procesu, potem plik w build/ (klucz: treść kodu i rozdzielczość)."""
    @lru_cache(None)
    @wraps(f)
    def g(*a):
        p = SKLAD / (f.__name__ + "_" + hashlib.md5(repr(a).encode()).hexdigest()[:8] + ".pkl")
        if p.exists():
            return pickle.loads(p.read_bytes())
        w = f(*a)
        SKLAD.mkdir(parents=True, exist_ok=True)
        t = p.with_suffix(f".{os.getpid()}")
        t.write_bytes(pickle.dumps(w))
        os.replace(t, p)
        return w
    return g


KREM, ZLOTO, CZERW = (240, 226, 194), (214, 168, 76), (178, 40, 38)
nowy = lambda w, h: Image.new("RGBA", (px(w), px(h)), (0, 0, 0, 0))
pr_ = lambda x0, y0, x1, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def hat(im, x0, y0, n, dx, dy, lx, ly, kol=INK, a=0.35, gr=1.4):
    """Seria równoległych kresek piórka."""
    kreski(im, [((x0 + j * dx, y0 + j * dy), (x0 + j * dx + lx, y0 + j * dy + ly)) for j in range(n)], kol, a, gr)


def napis(im, txt, x, y, r, kol=(48, 28, 22), a=255):
    ImageDraw.Draw(im).text((px(x), px(y)), txt, font=font(px(r)), fill=kol + (a,), anchor="mm")


def elipsa(cx, cy, rx, ry, n=48):
    return [(cx + rx * math.cos(2 * math.pi * j / n), cy + ry * math.sin(2 * math.pi * j / n)) for j in range(n)]


# ---------- tło ----------
@arkusz
def tlo_papier(kol, seed, w=None, h=None, kontrast=0.5):
    w, h = w or int(W * Q * 1.25), h or int(H * Q * 1.25)
    return Z.paper(Image.new("L", (w, h), 255), kol, "gnieciony", seed, contrast=kontrast)


@arkusz
def wiezowiec(rodzaj, zloty):
    """Wieżowiec Nowego Jorku z 1945 r.; zloty=True — ten sam dom w słońcu. Kotwica: środek dołu."""
    w, h, st = {"empire": (190, 640, 0), "chrysler": (150, 590, 1), "blok": (170, 400, 2), "schodki": (190, 500, 3), "waski": (120, 450, 4)}[rodzaj]
    kol = (220, 154, 62) if zloty else (74, 106, 116)
    okno = (120, 62, 30) if zloty else (40, 62, 76)
    cx = w / 2
    im = nowy(w, h)
    if rodzaj == "empire":
        cz = [[(cx - 3, 6), (cx + 3, 6), (cx + 7, 90), (cx - 7, 90)], pr_(cx - 22, 84, cx + 22, 150), pr_(cx - 46, 140, cx + 46, 330), pr_(cx - 66, 300, cx + 66, 470), pr_(cx - 88, 450, cx + 88, h - 4)]
    elif rodzaj == "chrysler":
        cz = [[(cx - 2, 6), (cx + 2, 6), (cx + 10, 100), (cx - 10, 100)], krzywa([(cx, 74), (cx + 22, 120), (cx + 36, 190), (cx + 36, 230), (cx - 36, 230), (cx - 36, 190), (cx - 22, 120)], 8), pr_(cx - 44, 214, cx + 44, 420), pr_(cx - 66, 400, cx + 66, h - 4)]
    elif rodzaj == "schodki":
        cz = [pr_(cx - 30, 20, cx + 30, 110), pr_(cx - 54, 96, cx + 54, 240), pr_(cx - 86, 226, cx + 86, h - 4)]
    else:
        cz = [pr_(8, 34, w - 8, h - 4), pr_(cx - 30, 8, cx + 30, 40)]
    for i, q in enumerate(cz):
        im = klej(im, kawalek(w, h, q, sh(kol, 1.06 - 0.03 * i), 400 + st * 10 + i, edge=3, contrast=0.6), 0.4)
    r = random.Random(st)
    d = ImageDraw.Draw(im)
    for q in cz:
        xs, ys = [p[0] for p in q], [p[1] for p in q]
        if max(xs) - min(xs) < 50 or len(q) > 4:
            continue
        x0, x1, y0, y1 = min(xs) + 10, max(xs) - 10, min(ys) + 14, max(ys) - 8
        n = max(2, int((x1 - x0) / 17))
        for i in range(n):
            x = x0 + (i + 0.5) * (x1 - x0) / n
            for y in range(int(y0), int(y1) - 10, 22):
                sw = (255, 226, 130) if r.random() < (0.5 if zloty else 0.10) else okno
                d.rectangle([px(x - 3.6), px(y), px(x + 3.6), px(y + 11)], fill=sw + (235,))
        hat(im, x1 - 4, y0, int((y1 - y0) / 7), 0, 7, 12, -5, sh(kol, 0.4), 0.55, 1.5)  # cień kreskowany na prawej ścianie
    if rodzaj == "chrysler":
        for j in range(4):
            y = 120 + j * 26
            ImageDraw.Draw(im).arc([px(cx - 12 - j * 6), px(y), px(cx + 12 + j * 6), px(y + 40)], 200, 340, fill=okno + (255,), width=px(3))
    return zrob(im, (cx, h - 4), 1.0, kontur=2.4, warianty=1)


@arkusz
def lada():
    """Drewniana lada domu towarowego: blat (tylna krawędź y 0, przednia 46) i front z deskami. Kotwica (430, 0)."""
    w, h = 860, 440
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(-6, 40, w + 6, h + 6), (120, 76, 48), 501, edge=0, contrast=0.8, shade=0.1))
    d = ImageDraw.Draw(im)
    for x in range(30, w, 96):
        d.line([(px(x), px(46)), (px(x + 2), px(h))], fill=(58, 34, 24, 220), width=px(2.4))
    hat(im, 0, 66, 60, 15, 0, 7, 22, (52, 28, 20), 0.40, 1.5)
    im = klej(im, kawalek(w, h, pr_(-6, 2, w + 6, 48), (168, 112, 70), 502, edge=4, contrast=0.7))
    for j in range(5):
        kreski(im, [((40 + j * 170, 18 + (j % 2) * 10), (150 + j * 170, 20 + (j % 2) * 10))], (92, 54, 34), 0.5, 1.5)
    return zrob(im, (430, 0), 1.0, kontur=2.6)


@arkusz
def baner():
    """Papierowy baner przypięty do lady. Kotwica: lewa pinezka."""
    im = kawalek(576, 132, pr_(8, 8, 568, 124), KREM, 503, "gladki", edge=5, contrast=1.1)
    napis(im, "WRITES UNDER WATER!", 288, 68, 42, CZERW)
    d = ImageDraw.Draw(im)
    for x in (24, 552):
        d.ellipse([px(x - 6), px(18), px(x + 6), px(30)], fill=(206, 164, 84, 255), outline=INK + (255,), width=px(1.6))
    return zrob(im, (24, 24), 1.0, kontur=2.4)[0]


# ---------- kula z wodą: środek (0, 0) = środek szkła ----------
KR, RIM_Y, RIM_X, WODA_Y = 146, -98, 108, -56
WODA_X = math.sqrt(KR ** 2 - WODA_Y ** 2)
_kula = [(200 + KR * math.sin(a), 200 - KR * math.cos(a)) for a in [math.acos(-RIM_Y / KR) + (2 * math.pi - 2 * math.acos(-RIM_Y / KR)) * j / 70 for j in range(71)]]


def _maska(pts, w=400, h=400):
    m = Image.new("L", (px(w), px(h)), 0)
    ImageDraw.Draw(m).polygon([(px(x), px(y)) for x, y in pts], fill=255)
    return m


def _kolor(m, kol, a):
    t = Image.new("RGBA", m.size, kol + (0,))
    t.putalpha(m.point(lambda v: int(v * a)))
    return t


@arkusz
def kula_tyl():
    im = nowy(400, 400)
    im = klej(im, kawalek(400, 400, krzywa([(110, 326), (290, 326), (300, 342), (290, 350), (110, 350), (100, 342)], 6), (96, 148, 160), 511, edge=3))
    szk = _kula + elipsa(200, 200 + RIM_Y, RIM_X, 18)[24:]
    im = klej(im, kawalek(400, 400, szk, (176, 214, 212), 512, "gladki", edge=2, contrast=0.6), 0.5)
    m = _maska(_kula)
    wod = Image.new("L", m.size, 0)
    ImageDraw.Draw(wod).rectangle([0, px(200 + WODA_Y), px(400), px(400)], fill=255)
    wod = ImageChops.multiply(wod, m)
    im.alpha_composite(ImageChops.multiply(_kolor(wod, (255, 255, 255), 1.0), Z.paper(Image.new("L", m.size, 255), (74, 160, 176), "gladki", 513, contrast=0.8)))
    for j in range(7):  # kreskowany cień po prawej, jak piórkiem
        a = 0.55 + j * 0.16
        kreski(im, [((200 + (KR - 8) * math.cos(a), 200 + (KR - 8) * math.sin(a)), (200 + (KR - 34 + 6 * (j % 2)) * math.cos(a + 0.05), 200 + (KR - 34) * math.sin(a + 0.05)))], (20, 74, 92), 0.7, 2.2)
    d = ImageDraw.Draw(im)
    d.ellipse([px(200 - RIM_X), px(200 + RIM_Y - 18), px(200 + RIM_X), px(200 + RIM_Y + 18)], fill=(206, 232, 228, 255), outline=(236, 248, 244, 255), width=px(4))
    return zrob(im, (200, 200), 1.0, kontur=2.8, warianty=3)


@arkusz
def woda(czesc):
    """„tafla” — powierzchnia (za ręką), „przod” — woda i szkło przed ręką."""
    im = nowy(400, 400)
    d = ImageDraw.Draw(im)
    if czesc == "tafla":
        d.ellipse([px(200 - WODA_X + 3), px(200 + WODA_Y - 19), px(200 + WODA_X - 3), px(200 + WODA_Y + 19)], fill=(120, 198, 206, 255), outline=(226, 246, 244, 255), width=px(3))
        return zrob(im, (200, 200 + WODA_Y), 1.0, kontur=0, cien_=False)[0]
    pol = [p for p in _kula if p[1] > 200 + WODA_Y]
    pol += [(x, y) for x, y in elipsa(200, 200 + WODA_Y, WODA_X, 19)[:25]]
    m = _maska(krzywa([p for p in _kula if p[1] > 200 + WODA_Y], 1) + [(200 - WODA_X * math.cos(j / 24 * math.pi), 200 + WODA_Y + 19 * math.sin(j / 24 * math.pi)) for j in range(25)])
    im.alpha_composite(_kolor(m, (70, 176, 196), 0.20))
    d = ImageDraw.Draw(im)
    d.arc([px(200 - WODA_X + 3), px(200 + WODA_Y - 19), px(200 + WODA_X - 3), px(200 + WODA_Y + 19)], 0, 180, fill=(232, 250, 248, 235), width=px(3.4))
    d.arc([px(200 - KR + 16), px(200 - KR + 16), px(200 + KR - 16), px(200 + KR - 16)], 158, 206, fill=(255, 255, 255, 150), width=px(8))
    d.arc([px(200 - KR + 16), px(200 - KR + 16), px(200 + KR - 16), px(200 + KR - 16)], 142, 150, fill=(255, 255, 255, 130), width=px(8))
    d.arc([px(200 - RIM_X), px(200 + RIM_Y - 18), px(200 + RIM_X), px(200 + RIM_Y + 18)], 0, 180, fill=INK + (255,), width=px(8.5))
    d.arc([px(200 - RIM_X + 2), px(200 + RIM_Y - 16), px(200 + RIM_X - 2), px(200 + RIM_Y + 16)], 0, 180, fill=(224, 242, 238, 255), width=px(4.2))
    return zrob(im, (200, 200), 1.0, kontur=0, cien_=False)[0]


@arkusz
def kartka():
    im = kawalek(220, 100, pr_(10, 10, 210, 90), (250, 246, 232), 521, "gladki", edge=4, contrast=0.9)
    return zrob(im, (110, 50), 1.0, kontur=2.0)[0]


@arkusz
def rybka(czesc):
    """Złota rybka patrząca w lewo; ogon osobno, na zawiasie. Kotwica: środek ciała / nasada ogona."""
    if czesc == "ogon":
        im = kawalek(80, 90, krzywa([(8, 45), (34, 18), (66, 8), (58, 34), (46, 45), (58, 56), (66, 82), (34, 72)], 7), (255, 126, 44), 531, edge=3)
        hat(im, 26, 26, 5, 0, 9, 26, 0, (120, 44, 16), 0.6, 1.8)
        return zrob(im, (10, 45), 0.62, kontur=3.2, warianty=3, cien_=False)
    im = nowy(150, 110)
    im = klej(im, kawalek(150, 110, krzywa([(62, 28), (84, 8), (108, 12), (110, 34)], 7), (255, 126, 44), 532, edge=3))
    im = klej(im, kawalek(150, 110, krzywa([(10, 56), (30, 30), (74, 20), (116, 34), (138, 54), (116, 76), (74, 90), (32, 82)], 8), (255, 172, 62), 533, edge=4))
    for i, x in enumerate((70, 84, 98, 112)):
        for y in (40, 54, 68):
            ImageDraw.Draw(im).arc([px(x - 9), px(y - 8), px(x + 5), px(y + 8)], 100, 260, fill=(150, 66, 20, 220), width=px(2))
    d = ImageDraw.Draw(im)
    d.ellipse([px(32), px(41), px(43), px(54)], fill=INK + (255,))
    d.ellipse([px(38), px(43), px(41), px(46)], fill=(230, 240, 230, 255))
    d.line([(px(12), px(60)), (px(20), px(63)), (px(26), px(60))], fill=INK + (255,), width=px(3), joint="curve")
    d.line([(px(28), px(32)), (px(44), px(28))], fill=(110, 44, 16, 255), width=px(4))
    return zrob(im, (74, 55), 0.62, kontur=3.2, warianty=3, cien_=False)


# ---------- długopis: chwyt (40, 60), końcówka w dół (40, 60 + PIORO) ----------
PIORO = 92


@arkusz
def dlugopis():
    im = nowy(80, 170)
    im = klej(im, kawalek(80, 170, [(30, 118), (50, 118), (43, 146), (37, 146)], (208, 168, 84), 541, "gladki", edge=2))
    im = klej(im, kawalek(80, 170, krzywa([(28, 24), (40, 8), (52, 24), (53, 80), (52, 122), (28, 122), (27, 80)], 6), (196, 204, 212), 542, "gladki", edge=3, contrast=1.0))
    im = klej(im, kawalek(80, 170, pr_(26, 66, 54, 76), (208, 168, 84), 543, "gladki", edge=2))
    im = klej(im, kawalek(80, 170, [(45, 18), (54, 20), (55, 62), (47, 62)], (224, 188, 104), 544, "gladki", edge=2))
    d = ImageDraw.Draw(im)
    d.line([(px(33), px(26)), (px(33), px(114))], fill=(255, 255, 255, 170), width=px(3))
    hat(im, 40, 84, 7, 0, 5, 10, -3, (60, 70, 84), 0.6, 1.4)
    d.ellipse([px(37), px(144), px(43), px(152)], fill=(28, 58, 150, 255))
    return zrob(im, (40, 60), 1.0, kontur=2.8, warianty=3)


# ---------- szyld z licznikiem (wisi na nitkach w ramie teatru) ----------
SZ_W, SZ_H = 240, 128


@arkusz
def szyld():
    w, h = SZ_W + 16, SZ_H + 16
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (146, 92, 48), 551, edge=4, contrast=0.8)
    hat(im, 14, 14, 33, 8, 0, 5, 10, (70, 38, 20), 0.5, 1.5)
    im = klej(im, kawalek(w, h, pr_(22, 20, w - 22, 54), CZERW, 552, "gladki", edge=3))
    im = klej(im, kawalek(w, h, pr_(22, 60, w - 22, h - 20), (250, 243, 222), 553, "gladki", edge=2, contrast=0.8))
    napis(im, "PROFIT", w / 2, 37, 27, (255, 246, 226))
    return zrob(im, (w / 2, 8), 1.0, kontur=2.8, warianty=3)


@arkusz
def kartonik(txt, r=34, kol=KREM, farba=(48, 28, 22), marg=16):
    """Tabliczka z napisem (HA!, ?!, DAY 1). Kotwica: środek."""
    w = font(300).getlength(txt) / 300 * r + 2 * marg + 8
    h = r + 26
    rr = random.Random(len(txt) + r)
    zab = [(4 + rr.uniform(-2, 3), 4 + rr.uniform(-2, 3)), (w - 4, 6 + rr.uniform(-3, 3)), (w - 5 + rr.uniform(-2, 2), h - 5), (6, h - 4 + rr.uniform(-3, 2))]
    im = kawalek(int(w) + 1, h, zab, kol, len(txt) * 7 + r, "gladki", edge=4, contrast=1.1)
    napis(im, txt, w / 2, h / 2, r, farba)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.4)[0]


@arkusz
def cena():
    """Zębata gwiazda z ceną z ogłoszenia Gimbels: $12.50."""
    pts = [(76 + (70 if j % 2 == 0 else 57) * math.cos(math.pi * j / 14), 76 + (70 if j % 2 == 0 else 57) * math.sin(math.pi * j / 14)) for j in range(28)]
    im = kawalek(152, 152, pts, (248, 206, 70), 561, "gladki", edge=3, contrast=0.9)
    napis(im, "$12.50", 76, 78, 34, CZERW)
    napis(im, "ONLY", 76, 48, 17)
    return zrob(im, (76, 76), 0.92, kontur=2.6)[0]


@arkusz
def banknot():
    im = kawalek(140, 74, pr_(6, 6, 134, 68), (146, 178, 120), 571, "gladki", edge=3, contrast=0.9)
    d = ImageDraw.Draw(im)
    d.rectangle([px(14), px(13), px(126), px(61)], outline=(58, 92, 56, 255), width=px(2.4))
    d.ellipse([px(50), px(16), px(90), px(58)], fill=(196, 214, 170, 255), outline=(58, 92, 56, 255), width=px(2.4))
    napis(im, "$", 70, 37, 34, (44, 80, 46))
    hat(im, 20, 20, 6, 0, 7, 24, 0, (58, 92, 56), 0.5, 1.3)
    hat(im, 96, 20, 6, 0, 7, 24, 0, (58, 92, 56), 0.5, 1.3)
    return zrob(im, (70, 37), 0.92, kontur=2.6)[0]


@arkusz
def cylinder():
    """Cylinder: kotwica w środku dolnej krawędzi (ronda)."""
    im = nowy(230, 170)
    im = klej(im, kawalek(230, 170, krzywa([(10, 138), (60, 126), (115, 122), (170, 126), (220, 138), (212, 152), (170, 158), (115, 160), (60, 158), (18, 152)], 6), (44, 42, 58), 581, edge=4))
    im = klej(im, kawalek(230, 170, [(56, 14), (174, 14), (166, 138), (64, 138)], (52, 50, 68), 582, edge=4))
    im = klej(im, kawalek(230, 170, [(61, 104), (169, 104), (167, 134), (63, 134)], CZERW, 583, "gladki", edge=2))
    hat(im, 146, 24, 11, 0, 7, 18, -6, (14, 12, 22), 0.7, 1.8)
    hat(im, 72, 26, 5, 0, 13, 10, 0, (140, 136, 170), 0.5, 2.2)
    return zrob(im, (115, 146), 0.98, kontur=2.8, warianty=3)


@arkusz
def kropla(v=0):
    im = kawalek(40, 56, krzywa([(20, 4), (30, 28), (34, 40), (20, 52), (6, 40), (10, 28)], 6), ((126, 204, 220), (92, 178, 200))[v], 591 + v, "gladki", edge=3)
    return zrob(im, (20, 32), 0.62, kontur=3.0, cien_=False)[0]


@arkusz
def babel():
    im = nowy(40, 40)
    d = ImageDraw.Draw(im)
    d.ellipse([px(5), px(5), px(35), px(35)], fill=(214, 242, 244, 120), outline=(240, 252, 250, 255), width=px(3.6))
    d.arc([px(10), px(10), px(30), px(30)], 190, 260, fill=(255, 255, 255, 255), width=px(3))
    return zrob(im, (20, 20), 1.0, kontur=0, cien_=False)[0]


@arkusz
def blysk():
    im = kawalek(90, 90, [(45, 2), (52, 38), (88, 45), (52, 52), (45, 88), (38, 52), (2, 45), (38, 38)], (255, 244, 190), 601, "gladki", edge=0)
    return zrob(im, (45, 45), 0.8, kontur=2.6, cien_=False)[0]


# ---------- klienci od tyłu: arkusz 280 × 660, kotwica (140, 476); barki (±78, −222) ----------
@arkusz
def klient(kto):
    w, h, cx = 280, 660, 140  # płaszcz sięga niżej niż linia kotwicy (476), żeby pod postacią nie było dziury
    im = nowy(w, h)
    skora = (232, 190, 158)
    plaszcz = {"kapelusz": (96, 88, 62), "dama": (150, 52, 66), "marynarz": (40, 50, 88)}[kto]
    if kto == "dama":  # loki pod kapelusikiem
        im = klej(im, kawalek(w, h, krzywa([(cx - 62, 110), (cx, 70), (cx + 62, 110), (cx + 76, 170), (cx + 66, 226), (cx, 238), (cx - 66, 226), (cx - 76, 170)], 8), (126, 62, 34), 611, edge=2, contrast=1.1))
        for j in range(6):
            x = cx - 60 + j * 24
            ImageDraw.Draw(im).arc([px(x - 13), px(192), px(x + 13), px(230)], 20, 330, fill=(70, 30, 16, 230), width=px(3))
        kreski(im, [((cx - 50 + j * 11, 112), (cx - 58 + j * 12.6, 188)) for j in range(10)], (70, 30, 16), 0.6, 2)
    else:
        im = klej(im, kawalek(w, h, pr_(cx - 26, 170, cx + 26, 260), sh(skora, 0.92), 612, "gladki", edge=0))
        for zn in (-1, 1):
            im = klej(im, kawalek(w, h, krzywa([(cx + zn * 56, 124), (cx + zn * 72, 122), (cx + zn * 72, 148), (cx + zn * 56, 154)], 6), skora, 613 + zn, "gladki", edge=2))
        wl = (62, 44, 34) if kto == "kapelusz" else (196, 146, 76)
        im = klej(im, kawalek(w, h, krzywa([(cx - 60, 110), (cx, 70), (cx + 60, 110), (cx + 58, 164), (cx + 34, 200), (cx - 34, 200), (cx - 58, 164)], 8), skora, 615, "gladki", edge=3))
        im = klej(im, kawalek(w, h, krzywa([(cx - 61, 104), (cx, 66), (cx + 61, 104), (cx + 58, 150), (cx + 30, 176), (cx - 30, 176), (cx - 58, 150)], 8), wl, 616, "gladki", edge=2, contrast=1.3), 0.3)
        kreski(im, [((cx - 48 + j * 8, 108), (cx - 44 + j * 7.4, 168)) for j in range(13)], sh(wl, 0.55), 0.6, 1.8)
    im = klej(im, kawalek(w, h, krzywa([(cx - 34, 236), (cx + 34, 236), (cx + 92, 256), (cx + 122, 300), (cx + 128, 484), (cx + 128, 664), (cx - 128, 664), (cx - 128, 484), (cx - 122, 300), (cx - 92, 256)], 8), plaszcz, 621, edge=5))
    hat(im, cx + 84, 300, 14, 1, 12, 26, -8, sh(plaszcz, 0.4), 0.6, 1.9)
    if kto == "marynarz":  # kołnierz z trzema białymi lampasami
        im = klej(im, kawalek(w, h, [(cx - 66, 240), (cx + 66, 240), (cx + 70, 344), (cx - 70, 344)], sh(plaszcz, 1.15), 622, edge=3))
        d = ImageDraw.Draw(im)
        for j in range(3):
            o = 8 + j * 8
            d.line([(px(cx - 66 + o), px(244)), (px(cx - 70 + o), px(344 - o)), (px(cx + 70 - o), px(344 - o)), (px(cx + 66 - o), px(244))], fill=(240, 238, 228, 255), width=px(2.6))
        im = klej(im, kawalek(w, h, krzywa([(cx - 50, 66), (cx, 40), (cx + 50, 66), (cx + 52, 92), (cx - 52, 92)], 7), (240, 236, 224), 623, edge=3))
        im = klej(im, kawalek(w, h, krzywa([(cx - 68, 74), (cx, 66), (cx + 68, 74), (cx + 62, 108), (cx, 114), (cx - 62, 108)], 7), (248, 245, 236), 624, edge=4))
        hat(im, cx - 54, 78, 14, 8.4, 0, -3, 24, (130, 132, 140), 0.45, 1.6)
    elif kto == "kapelusz":
        im = klej(im, kawalek(w, h, [(cx - 44, 238), (cx + 44, 238), (cx + 34, 262), (cx - 34, 262)], sh(plaszcz, 0.8), 625, edge=3))
        im = klej(im, kawalek(w, h, krzywa([(cx - 58, 96), (cx - 50, 40), (cx - 18, 24), (cx, 32), (cx + 18, 24), (cx + 50, 40), (cx + 58, 96)], 8), (124, 92, 62), 626, edge=4))
        im = klej(im, kawalek(w, h, krzywa([(cx - 58, 74), (cx + 58, 74), (cx + 62, 98), (cx - 62, 98)], 6), (54, 40, 34), 627, "gladki", edge=2))
        im = klej(im, kawalek(w, h, krzywa([(cx - 104, 100), (cx, 86), (cx + 104, 100), (cx + 92, 118), (cx, 122), (cx - 92, 118)], 8), (132, 98, 66), 628, edge=4))
        hat(im, cx + 24, 44, 5, 5, 4, 14, 20, (60, 38, 24), 0.6, 1.8)
    else:
        im = klej(im, kawalek(w, h, krzywa([(cx + 28, 74), (cx + 66, 20), (cx + 84, 8), (cx + 82, 40), (cx + 44, 86)], 7), (222, 176, 84), 629, edge=3))
        im = klej(im, kawalek(w, h, krzywa([(cx - 62, 98), (cx - 44, 60), (cx, 48), (cx + 46, 60), (cx + 62, 98), (cx, 110)], 8), (94, 30, 48), 630, edge=4))
        hat(im, cx - 40, 68, 9, 9, 0, -4, 28, (44, 10, 22), 0.55, 1.8)
    return zrob(im, (cx, 476), 0.92, kontur=2.8, warianty=3)


@arkusz
def reka_klienta(kto):
    """Uniesiona ręka klienta: bark (55, 300), pięść (55, 46)."""
    kol = {"kapelusz": (96, 88, 62), "dama": (150, 52, 66), "marynarz": (40, 50, 88)}[kto]
    im = nowy(110, 330)
    im = klej(im, kawalek(110, 330, krzywa([(36, 34), (55, 24), (74, 34), (76, 62), (68, 84), (42, 84), (34, 62)], 7), (232, 190, 158), 641, "gladki", edge=3))
    kreski(im, [((44 + j * 8, 30), (44 + j * 8, 46)) for j in range(4)], INK, 0.6, 1.7)
    im = klej(im, kawalek(110, 330, krzywa([(38, 76), (72, 76), (84, 180), (90, 300), (55, 324), (20, 300), (26, 180)], 8), kol, 642, edge=4))
    hat(im, 66, 110, 11, 0.6, 15, 15, -6, sh(kol, 0.4), 0.6, 1.8)
    return zrob(im, (55, 300), 0.92, kontur=2.8, warianty=3)


# ---------- rama teatru (standard Shortsów „Litwa 1992”: lambrekin z zaczepką, rampa ze światłami) ----------
@arkusz
def rama(zaczepka=("DUMBEST WAY", "TO GET RICH IN 1945?")):
    s = Q
    w, h = int(round(W * s)), int(round(H * s))
    x0, y0, x1, y1 = (int(round(v * s)) for v in OTWOR)
    m = Image.new("L", (w, h), 255)
    ImageDraw.Draw(m).rectangle([x0, y0, x1, y1], fill=0)
    im = Z.paper(m, (70, 42, 30), "gnieciony", 5, contrast=0.9)
    d = ImageDraw.Draw(im)
    d.rectangle([x0 - 5 * s, y0 - 5 * s, x1 + 5 * s, y1 + 5 * s], outline=(210, 168, 82, 255), width=max(1, int(2.4 * s)))
    lam = Image.new("L", (w, int(150 * s)), 0)
    dl = ImageDraw.Draw(lam)
    dl.rectangle([0, 0, w, int(118 * s)], fill=255)
    for i in range(8):
        cx = (i + 0.5) * w / 8
        dl.ellipse([cx - w / 16 - 2 * s, int(96 * s), cx + w / 16 + 2 * s, int(146 * s)], fill=255)
    lam_im = Z.paper(lam, (128, 26, 38), "gnieciony", 9, contrast=0.8)
    fal = Image.new("L", (w, 1))
    fal.putdata([int(255 * (0.78 + 0.22 * (0.5 + 0.5 * math.cos(x / (w / 16) * math.pi)))) for x in range(w)])
    fal = fal.resize(lam_im.size)
    lam_im = Image.merge("RGBA", [ImageChops.multiply(c, fal) for c in lam_im.split()[:3]] + [lam_im.getchannel("A")])
    ci = Image.new("RGBA", (w, h), (10, 6, 10, 0))
    al = Image.new("L", (w, h), 0)
    al.paste(lam, (0, int(8 * s)))
    ci.putalpha(al.filter(ImageFilter.GaussianBlur(8 * s)).point(lambda v: int(v * 0.5)))
    im.alpha_composite(ci)
    im.alpha_composite(lam_im)
    d = ImageDraw.Draw(im)
    for i in range(8):
        cx = (i + 0.5) * w / 8
        d.arc([cx - w / 16, int(96 * s), cx + w / 16, int(146 * s)], 20, 160, fill=(210, 168, 82, 255), width=max(2, int(4 * s)))
    f = font(41 * s)
    bw, bh = int(max(f.getlength(z) for z in zaczepka) + 56 * s), int(98 * s)
    bx, by = (w - bw) // 2, int(12 * s)
    d.rounded_rectangle([bx + 4 * s, by + 5 * s, bx + bw + 4 * s, by + bh + 5 * s], int(8 * s), fill=(20, 10, 6, 140))
    d.rounded_rectangle([bx, by, bx + bw, by + bh], int(8 * s), fill=KREM + (255,), outline=(210, 168, 82, 255), width=max(2, int(3 * s)))
    for n, z in enumerate(zaczepka):
        d.text((w / 2, by + bh * (0.29 + 0.43 * n)), z, font=f, fill=((48, 28, 22), CZERW)[n] + (255,), anchor="mm")
    ry = y1
    d.rectangle([0, ry, w, ry + int(14 * s)], fill=(210, 168, 82, 255))
    g = Image.new("L", (w, h), 0)
    gd = ImageDraw.Draw(g)
    for i in range(9):
        cx = (i + 0.5) * w / 9
        d.ellipse([cx - 9 * s, ry + 20 * s, cx + 9 * s, ry + 38 * s], fill=(255, 226, 150, 255))
        gd.ellipse([cx - 40 * s, ry - 4 * s, cx + 40 * s, ry + 60 * s], fill=90)
    g = g.filter(ImageFilter.GaussianBlur(14 * s))
    g.paste(0, (0, 0, w, ry))
    gl = Image.new("RGBA", (w, h), (255, 210, 140, 0))
    gl.putalpha(g)
    im.alpha_composite(gl)
    ImageDraw.Draw(im).text((w / 2, int(1266 * s)), "Paper History", font=font(18 * s), fill=(210, 168, 82, 230), anchor="mm")
    return im


@arkusz
def podpis(txt):
    """Pasek napisu lektora: standard Shortsów (krój 37, środek y 940)."""
    s = Q
    f = font(37 * s)
    bw, bh = int(f.getlength(txt) + 48 * s), int(68 * s)
    im = Image.new("RGBA", (bw + int(8 * s), bh + int(10 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([5 * s, 7 * s, bw + 5 * s, bh + 7 * s], int(8 * s), fill=(20, 12, 8, 120))
    d.rounded_rectangle([0, 0, bw, bh], int(8 * s), fill=(238, 224, 192, 248))
    d.text((bw / 2, bh / 2 - 2 * s), txt, font=f, fill=(44, 28, 22, 255), anchor="mm")
    return im


# ---------- bohater: arkusze lalki przygotowane do animacji (jednostki lalki × SK) ----------
SK = 1.40


@arkusz
def bohater(czesc, *a):
    if czesc == "glowa":
        return zrob(L.glowa(*a), (L.GX, L.GY + 72), SK, kontur=0, cien_=False)[0]
    if czesc == "tulow":
        return zrob(L.tulow().crop((0, 0, px(L.W), px(700))), (220, 580), SK, kontur=0, cien_=False)[0]
    if czesc == "kaptur":
        return zrob(L.kaptur().crop((0, 0, px(L.W), px(700))), (220, 580), SK, kontur=0, cien_=False)[0]
    if czesc == "ramie":
        return zrob(L.ramie(), (60, 40), SK, kontur=0, cien_=False)[0]
    return zrob(L.przedramie(*a), (60, 40), SK, kontur=0, cien_=False)[0]
