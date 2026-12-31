"""Mały silnik ujęcia filmu 1280 × 720 (16:9): kładzenie wycinków z kamerą i paralaksą, żywy kontur tuszem, krzywe ruchu.

Ruch „kreskówkowy” (zamach, przestrzał, spłaszczenie i rozciągnięcie, drgająca kreska) na papierowych wycinkach.
Scena ma własne jednostki: przy z = 1 kamera patrzy w BAZA i widzi ok. 1640 × 923 jednostki.
"""
import math
import os
import random
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS = 1280, 720, 24
Q = float(os.environ.get("Q", "1.5"))  # 1.5 = 1920 × 1080
PPU = 2.1  # pikseli wycinka na jednostkę kadru (zapas na najazd)
BAZA = (400.0, 592.0)  # punkt sceny w środku kadru
Z0 = 0.78  # pikseli kadru 1280 na jednostkę sceny przy z = 1
WARIANT = os.environ.get("KRESKOWKA", "")  # "" oryginał, "1" minimalnie bardziej kreskówkowy, "3" to samo z bohaterem „ostra karykatura” (reżyser 31.12.2026)
KRES, NOWY = WARIANT in ("1", "3"), WARIANT == "3"
INK = (18, 16, 26) if KRES else (26, 24, 38)

clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
lerp = lambda a, b, k: a + (b - a) * k
pr = lambda t, a, d: clamp((t - a) / d)


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def wej(x):
    """Rozbieg (przyspiesza do uderzenia)."""
    return clamp(x) ** 2.4


def wyh(x):
    return 1 - (1 - clamp(x)) ** 3


def back(x, s=1.9):
    x = clamp(x) - 1
    return 1 + x * x * ((s + 1) * x + s)


def drga(t, t0, amp, hz=4.5, gas=5.0):
    """Gasnące kołysanie od chwili t0."""
    u = t - t0
    return 0.0 if u <= 0 else amp * math.exp(-gas * u) * math.sin(2 * math.pi * hz * u)


def tor(t, klucze):
    """Wartość z kluczy (chwila, wartość[, krzywa dojścia]); wartość: liczba albo krotka."""
    if t <= klucze[0][0]:
        return klucze[0][1]
    for a, b in zip(klucze, klucze[1:]):
        if t < b[0]:
            k = (b[2] if len(b) > 2 else ease)((t - a[0]) / (b[0] - a[0]))
            return tuple(lerp(p, q, k) for p, q in zip(a[1], b[1])) if isinstance(a[1], tuple) else lerp(a[1], b[1], k)
    return klucze[-1][1]


def szum(t, seed, hz=1.0):
    x = t * hz
    i = math.floor(x)
    a, b = (random.Random(seed * 7919 + j).uniform(-1, 1) for j in (i, i + 1))
    return lerp(a, b, ease(x - i))


# ---------- wycinki ----------
class Spr:
    __slots__ = ("im", "ppu", "ax", "ay")

    def __init__(self, im, ppu, ax, ay):
        self.im, self.ppu, self.ax, self.ay = im, ppu, ax, ay


@lru_cache(None)
def _prog(v):
    """Mapa progu konturu: grubość kreski płynie jak przy pędzelku; trzy warianty = drgająca kreska."""
    r = np.random.default_rng(100 + v)
    m = Image.fromarray((r.random((130, 260)) * 255).astype(np.uint8)).resize((5200, 2600), Image.BICUBIC)
    return np.asarray(m, np.float32) / 255


def obrys(im, gr, v=0, kolor=INK, maska=None):
    """Kontur tuszem pod wycinkiem, nierównej grubości; gr w pikselach obrazu. Kreskówka: grubszy i gładszy."""
    gr, nier = (gr * 1.45, 0.09) if KRES else (gr, 0.20)
    bb = im.getbbox()
    if not bb:
        return im
    m = int(gr * 3) + 2
    bb = (max(0, bb[0] - m), max(0, bb[1] - m), min(im.size[0], bb[2] + m), min(im.size[1], bb[3] + m))
    a = im.getchannel("A").crop(bb).point(lambda x: 255 if x > 110 else 0).filter(ImageFilter.GaussianBlur(gr * 0.85))
    b = np.asarray(a, np.float32) / 255
    k = np.clip((b - (0.03 + nier * _prog(v)[:b.shape[0], :b.shape[1]])) / 0.10, 0, 1)
    if maska is not None:
        k = k * (np.asarray(maska.crop(bb), np.float32) / 255)
    o = Image.new("RGBA", im.size, kolor + (0,))
    al = Image.new("L", im.size, 0)
    al.paste(Image.fromarray((k * 255).astype(np.uint8)), bb[:2])
    o.putalpha(al)
    o.alpha_composite(im)
    return o


def cien(im, off=(9, 13), bl=9, a=0.42):
    bb = im.getbbox()
    if not bb:
        return im
    m = int(bl * 3)
    bb = (max(0, bb[0] + int(off[0]) - m), max(0, bb[1] + int(off[1]) - m), min(im.size[0], bb[2] + int(off[0]) + m), min(im.size[1], bb[3] + int(off[1]) + m))
    z = im.getchannel("A").crop((bb[0] - int(off[0]), bb[1] - int(off[1]), bb[2] - int(off[0]), bb[3] - int(off[1])))
    al = Image.new("L", im.size, 0)
    al.paste(z.point(lambda v: int(v * a)).filter(ImageFilter.GaussianBlur(bl)), bb[:2])
    o = Image.new("RGBA", im.size, (14, 12, 20, 0))
    o.putalpha(al)
    o.alpha_composite(im)
    return o


def zrob(im, kotwica, skala=1.0, k=3.0, kontur=2.6, warianty=1, cien_=True, zapas=16):
    """Arkusz narysowany w `k` px na swoją jednostkę → lista wycinków (warianty kreski). skala: jednostek kadru na jednostkę arkusza."""
    ppu = k / skala
    if ppu > PPU * 1.05:
        f = PPU / ppu
        im = im.resize((max(1, round(im.size[0] * f)), max(1, round(im.size[1] * f))), Image.LANCZOS)
        ppu = PPU
    z = int(zapas * ppu)
    p = Image.new("RGBA", (im.size[0] + 2 * z, im.size[1] + 2 * z), (0, 0, 0, 0))
    p.paste(im, (z, z))
    ax, ay = kotwica[0] * skala * ppu + z, kotwica[1] * skala * ppu + z
    out = []
    for v in range(warianty):
        q = obrys(p, kontur * ppu, v) if kontur else p
        out.append(Spr(cien(q, (5 * ppu, 7 * ppu), 5 * ppu) if cien_ else q, ppu, ax, ay))
    return out


# ---------- kamera i kładzenie ----------
class Kamera:
    def __init__(self, x=BAZA[0], y=BAZA[1], z=1.0, dx=0.0, dy=0.0, rot=0.0):
        self.x, self.y, self.z, self.dx, self.dy = x, y, z, dx, dy

    def zp(self, par):
        return Z0 * (1 + (self.z - 1) * par)

    def pkt(self, x, y, par=1.0):
        k = self.zp(par)
        fx, fy = BAZA[0] + (self.x - BAZA[0]) * par, BAZA[1] + (self.y - BAZA[1]) * par
        return Q * (W / 2 + (x - fx) * k + self.dx * par), Q * (H / 2 + (y - fy) * k + self.dy * par)


def klad(can, s, x, y, kam, par=1.0, rot=0.0, sx=1.0, sy=1.0, alfa=1.0):
    """Wycinek położony kotwicą w punkcie kadru (x, y); rot w stopniach, dodatni zgodnie z zegarem."""
    X, Y = kam.pkt(x, y, par)
    k = kam.zp(par) * Q / s.ppu
    r = math.radians(rot)
    c, si = math.cos(r), math.sin(r)
    kx, ky = k * sx, k * sy
    if abs(kx) < 1e-3 or abs(ky) < 1e-3 or alfa <= 0:
        return
    a, b, d, e = c * kx, -si * ky, si * kx, c * ky
    w, h = s.im.size
    xs, ys = [], []
    for u, v in ((0, 0), (w, 0), (0, h), (w, h)):
        u, v = u - s.ax, v - s.ay
        xs.append(X + a * u + b * v)
        ys.append(Y + d * u + e * v)
    x0, y0 = max(0, int(min(xs))), max(0, int(min(ys)))
    x1, y1 = min(can.size[0], int(max(xs)) + 1), min(can.size[1], int(max(ys)) + 1)
    if x1 <= x0 or y1 <= y0:
        return
    det = a * e - b * d
    ia, ib, id_, ie = e / det, -b / det, -d / det, a / det
    ox, oy = x0 - X, y0 - Y
    t = s.im.transform((x1 - x0, y1 - y0), Image.AFFINE, (ia, ib, s.ax + ia * ox + ib * oy, id_, ie, s.ay + id_ * ox + ie * oy), Image.BICUBIC)
    if alfa < 1:
        t.putalpha(t.getchannel("A").point(lambda v: int(v * alfa)))
    can.alpha_composite(t, (x0, y0))


def lokiec(bark, dlon, lu, lf, strona):
    """Odwrotna kinematyka dwóch odcinków: (łokieć, dłoń, kąt ramienia, kąt przedramienia); dłoń dociągnięta do zasięgu."""
    dx, dy = dlon[0] - bark[0], dlon[1] - bark[1]
    d = max(1e-3, math.hypot(dx, dy))
    m = clamp(d, abs(lu - lf) + 2, lu + lf - 1.0)
    ux, uy = dx / d, dy / d
    dlon = (bark[0] + ux * m, bark[1] + uy * m)
    a = (m * m + lu * lu - lf * lf) / (2 * m)
    h = math.sqrt(max(0, lu * lu - a * a)) * strona
    lok = (bark[0] + ux * a - uy * h, bark[1] + uy * a + ux * h)
    kat = lambda p, q: math.degrees(math.atan2(-(q[0] - p[0]), q[1] - p[1]))
    return lok, dlon, kat(bark, lok), kat(lok, dlon)
