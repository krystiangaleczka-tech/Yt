"""Wspólne narzędzia lalek filmu „Milioner 1945” (papier, klej, kreskowanie, kontur) i pierwsza wersja bohatera w swetrze w pasy."""
import math, os, random, sys
from functools import lru_cache
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "output/pierwszy-cesarz"))
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
_ex = Path.exists  # czcionki filmu o cesarzu nie są tu potrzebne: na czas importu udajemy, że są
Path.exists = lambda p, **k: True if "/usr/share/fonts/" in str(p) else _ex(p, **k)
import zestaw as Z
Path.exists = _ex

_tx = Z.texture


def _faktura(kind, w, h, seed=0):
    if kind != "gnieciony":
        return _tx(kind, w, h, seed)
    lum = Z._lum("gnieciony"); th, tw = lum.shape
    f = max(1.0, w / (tw - 24), h / (th - 24)); cw, ch = int(w / f), int(h / f)
    rr = random.Random(seed); ox, oy = rr.randrange(tw - cw + 1), rr.randrange(th - ch + 1)
    c = np.asarray(Image.fromarray(lum[oy:oy + ch, ox:ox + cw]).resize((w, h), Image.BICUBIC), np.float32)
    return np.clip(c * (1 + (_tx("gladki", w, h, seed + 9) - 1) * 1.1), 0.55, 1.4)


KRES = os.environ.get("KRESKOWKA") in ("1", "3")  # wariant kreskówkowy: papier zostaje, ale zagniecenia są o ponad połowę słabsze
Z.texture = (lambda *a, **k: 1 + (_faktura(*a, **k) - 1) * 0.42) if KRES else _faktura
K = 3.0  # wszystko w jednostkach lalki × K pikseli
W, H = 470, 850
INK = (26, 24, 38)
SKORA = (240, 206, 176); WLOSY = (54, 39, 35); GRANAT = (36, 38, 66); KREM = (244, 236, 212); BRAZ = (120, 100, 84)
BIEL = (246, 243, 234); SPODNIE = (58, 60, 72); BUTY = (92, 58, 42)
sh = lambda c, k: tuple(int(max(0, min(255, v * k))) for v in c)
px = lambda v: int(round(v * K))


def krzywa(pts, n=10):
    """Gładka zamknięta krzywa przez punkty (Catmull-Rom)."""
    out, m = [], len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3)
                             for a, b, c, d in zip(p0, p1, p2, p3)))
    return out


def P(pts):
    q = [(x * K, y * K) for x, y in pts]
    return lambda d, s: d.polygon([(x * s, y * s) for x, y in q], fill=255)


def kawalek(w, h, pts, kolor, seed, kind="gnieciony", edge=5, shade=0.0, contrast=0.8, klip=None, rough=3.0):
    m = Z.rough_mask(P(pts), px(w), px(h), rough, seed)
    if klip is not None:
        m = ImageChops.multiply(m, klip)
    return Z.paper(m, kolor, kind, seed, edge=edge, contrast=contrast, shade=shade)


def klej(im, top, c=0.45):
    return Z.glue(im, top, shadow=c, off=(4, 7), soft=6)


def kreski(im, linie, kolor, alfa, grub, klip=None):
    """Kreskowanie piórkiem na papierze (styl z filmu z linku, w małej dawce)."""
    w = Image.new("RGBA", im.size, kolor + (0,))
    d = ImageDraw.Draw(w)
    for (x0, y0), (x1, y1) in linie:
        d.line([(x0 * K, y0 * K), (x1 * K, y1 * K)], fill=kolor + (int(alfa * 255),), width=max(1, px(grub)))
    a = ImageChops.multiply(w.getchannel("A"), klip if klip is not None else im.getchannel("A"))
    w.putalpha(a)
    im.alpha_composite(w)


def kontur(im, gr=2.6):
    """Ciemny obrys całej lalki z alfy (bohater ma najmocniejszy obrys, PAPER_THEATRE_2_5D)."""
    a = im.getchannel("A").point(lambda v: 255 if v > 110 else 0)
    n = px(gr)
    a = a.filter(ImageFilter.GaussianBlur(n * 0.75)).point(lambda v: 255 if v > 26 else 0).filter(ImageFilter.GaussianBlur(1.4))
    out = Image.new("RGBA", im.size, INK + (0,))
    out.putalpha(a)
    out.alpha_composite(im)
    return out


# ---------- sweter w pasy ----------
PASY = [(0, 40, GRANAT), (40, 88, KREM), (88, 122, BRAZ), (122, 134, GRANAT), (134, 172, BRAZ), (172, 222, KREM), (222, 400, GRANAT)]


def pasiak(w, h, ksztalt, y0, seed, luk=0.0, skala=1.0):
    klip = Z.rough_mask(P(ksztalt), px(w), px(h), 3.0, seed)
    im = Z.paper(klip, GRANAT, "gnieciony", seed, edge=5, contrast=0.8, shade=0.10)
    for i, (a, b, kol) in enumerate(PASY[1:-1] ):
        a, b = y0 + a * skala, y0 + b * skala
        f = lambda x: luk * ((x / w - 0.5) * 2) ** 2 + 2.0 * math.sin(x / 31 + i)
        g = [(x, a + f(x)) for x in range(-10, w + 20, 10)] + [(x, b + f(x)) for x in range(w + 10, -20, -10)]
        t = kawalek(w, h, g, kol, seed + 11 * i + 3, edge=2, klip=klip, contrast=0.75, rough=2.0)
        im = klej(im, t, 0.30)
    return im, klip


@lru_cache(None)
def tulow():
    im = Image.new("RGBA", (px(W), px(H)), (0, 0, 0, 0))
    cx = 220
    for x0, x1, k in ((cx - 65, cx - 3, 1.0), (cx + 3, cx + 65, 0.9)):  # spodnie
        nog = [(x0, 560), (x1, 560), (x1 - 5, 800), (x0 + 7, 800)]
        im = klej(im, kawalek(W, H, nog, sh(SPODNIE, k), 31 + x0, shade=0.12))
    for x0, zn, k in ((cx - 34, -1, 1.0), (cx + 34, 1, 0.94)):  # buty od przodu, czubki lekko na zewnątrz
        but = krzywa([(x0 - zn * 29, 798), (x0, 792), (x0 + zn * 29, 798), (x0 + zn * 38, 816), (x0 + zn * 30, 831), (x0 - zn * 22, 831), (x0 - zn * 32, 816)], 6)
        im = klej(im, kawalek(W, H, but, sh(BUTY, k), 41 + x0, edge=3))
    im = klej(im, kawalek(W, H, [(cx - 27, 250), (cx + 27, 250), (cx + 32, 330), (cx - 32, 330)], sh(SKORA, 0.86), 51, "gladki", edge=0))
    ks = krzywa([(cx - 36, 306), (cx - 84, 322), (cx - 104, 356), (cx - 100, 470), (cx - 98, 586), (cx - 40, 594), (cx + 40, 594),
                 (cx + 98, 586), (cx + 100, 470), (cx + 104, 356), (cx + 84, 322), (cx + 36, 306)], 8)
    sw, klip = pasiak(W, H, ks, 312, 61, luk=-10, skala=1.12)
    # fałdy obszernego swetra
    r = random.Random(4)
    fal = []
    for bx, by, ile, dx in ((cx - 76, 400, 7, 9), (cx + 58, 392, 7, -8), (cx - 30, 548, 6, 5)):
        for j in range(ile):
            fal.append(((bx + j * 5, by + j * 7), (bx + j * 5 + dx + r.uniform(-2, 2), by + 34 + j * 6)))
    im = klej(im, sw)
    sci = kawalek(W, H, [(cx - 97, 571), (cx + 97, 571), (cx + 90, 595), (cx - 90, 595)], sh(GRANAT, 0.82), 71, edge=3)
    im = klej(im, sci)
    kol = kawalek(W, H, krzywa([(cx - 43, 299), (cx - 26, 321), (cx, 329), (cx + 26, 321), (cx + 43, 299), (cx + 34, 290), (cx + 20, 305),
                                (cx, 311), (cx - 20, 305), (cx - 34, 290)], 6), BIEL, 73, "gladki", edge=3)
    return klej(im, kol)


@lru_cache(None)
def reka(seed=5):
    """Ręka: jeden odcinek, zawias w barku (60, 34) — rękaw w te same pasy, mankiet, dłoń z kciukiem."""
    w, h = 120, 320
    im = Image.new("RGBA", (px(w), px(h)), (0, 0, 0, 0))
    dl = krzywa([(44, 252), (76, 252), (80, 276), (72, 298), (54, 300), (42, 280)], 8)
    im = klej(im, kawalek(w, h, krzywa([(70, 256), (88, 268), (90, 284), (80, 286), (70, 274)], 6), sh(SKORA, 0.95), seed + 1, "gladki", edge=2))
    im = klej(im, kawalek(w, h, dl, SKORA, seed + 2, "gladki", edge=3, contrast=0.6))
    kreski(im, [((55, 282), (54, 297)), ((62, 283), (62, 298)), ((69, 281), (70, 295))], INK, 0.55, 1.1)
    ks = krzywa([(30, 24), (60, 8), (92, 24), (94, 130), (86, 246), (36, 246), (26, 130)], 8)
    rk, klip = pasiak(w, h, ks, 16, seed + 9, luk=4, skala=0.98)
    im = klej(im, rk)
    return klej(im, kawalek(w, h, [(35, 238), (87, 238), (84, 258), (38, 258)], sh(GRANAT, 0.82), seed + 4, edge=3))


# ---------- głowa na wprost ----------
GW, GH, GX, GY = 260, 300, 130, 160  # arkusz głowy i środek twarzy; proporcje zmierzone na zdjęciu
import os
WARIANTY = {"1": (0.95, 0.94, 2), "2": (0.915, 0.89, 4), "3": (0.88, 0.85, 6), "K": (1.0, 1.0, 0)}  # (szerokość głowy, szczęka, broda niżej o)
SZER, SZCZ, BR = WARIANTY[os.environ.get("BUZIA", "K")]
KRESKI = os.environ.get("BUZIA", "K") == "K"  # szczęka po czerwonych kreskach reżysera (31.12), zmierzonych na jego obrazku
SZCZEKA = [(62.5, -13), (60.8, -6), (58.9, 1), (56.5, 8), (54.2, 14.4), (51.2, 21), (48.6, 28), (45.2, 35), (42.4, 41.4), (39.8, 48),
           (36.8, 53), (33, 58), (27.2, 65), (22.4, 71.8), (14, 77)]
brzeg = lambda y: float(np.interp(y, [q[1] for q in SZCZEKA], [q[0] for q in SZCZEKA]))
RS = 26 * (0.35 + 0.65 * SZER); EX = 31 * SZER
OCZY = ((-EX, -14), (EX, -14))
SZKLA = ((-EX, -9), (EX, -9))


@lru_cache(None)
def glowa(mina="neutral"):
    g = lambda pts: [(GX + x, GY + y) for x, y in pts]
    lus = lambda pts: [(-x, y) for x, y in pts]
    im = Image.new("RGBA", (px(GW), px(GH)), (0, 0, 0, 0))
    r = random.Random(9)
    zwez = lambda pts: [(x * SZER, y) for x, y in pts]
    ucho = krzywa([(-56, -20), (-66, -22), (-73, -10), (-70, 8), (-62, 19), (-54, 14)], 8)
    ucho = [(x + 64 * (1 - SZER), y) for x, y in ucho]
    if KRESKI:  # ucho sięga pod węższą twarz
        ucho = krzywa([(-54, -20), (-66, -22), (-73, -10), (-70, 6), (-62, 16), (-48, 17), (-46, 0)], 8)
    for u, sd in ((ucho, 3), (lus(ucho), 4)):
        im = klej(im, kawalek(GW, GH, g(u), sh(SKORA, 0.93), sd, kind="gladki", edge=3))
    # owal: prosty bok, kanciasta żuchwa, szeroka broda
    pol = [(61 * SZER, -34), (61.5 * SZER, 0), (59 * (SZER + SZCZ) / 2, 25), (50 * SZCZ, 50 + BR * 0.6), (32 * SZCZ, 70 + BR), (12, 77 + BR)]
    if KRESKI:
        pol = [(61, -36)] + SZCZEKA
    tw = krzywa([(0, -96), (50 * SZER, -80)] + pol + lus(pol)[::-1] + [(-50 * SZER, -80)], 10)
    klip = Z.rough_mask(P(g(tw)), px(GW), px(GH), 3.0, 5)
    im = klej(im, Z.paper(klip, SKORA, "gladki", 5, edge=5, contrast=0.6))
    # światło z lewej: kreskowanie na prawym policzku i skroni
    kreski(im, [((GX + (brzeg(2 + j * 7) - 14 if KRESKI else 44 * SZER) + r.uniform(-3, 2), GY + 2 + j * 7), (GX + 62, GY - 5 + j * 7)) for j in range(8)], (150, 84, 60), 0.40, 1.3, klip)
    b = Image.new("L", im.size, 0); db = ImageDraw.Draw(b)
    for x in ((-33, 33) if KRESKI else (-36 * SZER, 36 * SZER)):
        db.ellipse([px(GX + x - 14), px(GY + 15), px(GX + x + 14), px(GY + 32)], fill=52)
    t = Image.new("RGBA", im.size, (222, 104, 92, 0)); t.putalpha(ImageChops.multiply(b.filter(ImageFilter.GaussianBlur(px(5))), klip)); im.alpha_composite(t)
    # krótki zarost: żuchwa, broda i wąs
    zar = Image.new("L", im.size, 0); d = ImageDraw.Draw(zar)
    pz = lambda pts: [(px(x), px(y)) for x, y in g(pts)]
    bp = [(64 * SZER, 10), (54 * SZCZ, 30), (39 * SZCZ, 47), (21, 56 + BR * 0.4)]
    if KRESKI:
        bp = [(brzeg(y) - o, y) for y, o in ((6, 1), (20, 5), (32, 8), (43, 10), (52, 14))]
    d.polygon(pz(krzywa([(0, 54)] + bp[::-1] + [(68, 46), (42, 92), (0, 96), (-42, 92), (-68, 46)] + lus(bp), 6)), fill=66)
    d.polygon(pz(krzywa([(-27, 39), (-14, 31), (0, 33), (14, 31), (27, 39), (23, 43), (0, 37), (-23, 43)], 6)), fill=84)
    zar = ImageChops.multiply(zar.filter(ImageFilter.GaussianBlur(px(3))), klip)
    t = Image.new("RGBA", im.size, sh(WLOSY, 1.3) + (0,)); t.putalpha(zar); im.alpha_composite(t)
    lin = []
    while len(lin) < 230:
        x, y = r.uniform(-64, 64), r.uniform(10, 78 + BR)
        if zar.getpixel((px(GX + x), px(GY + y))) > 36:
            lin.append(((GX + x, GY + y), (GX + x + x * 0.02 + r.uniform(-1, 1), GY + y + r.uniform(3, 4.8))))
    kreski(im, lin, sh(WLOSY, 1.05), 0.55, 0.95, klip)
    # nos: osobny papier, na środku, prosty grzbiet i szersze skrzydełka
    pn = [(6, -12), (7, 1), (9, 10), (14, 17), (12, 25), (5, 27)]
    nos = krzywa([(0, -15)] + pn + [(0, 28.5)] + lus(pn)[::-1], 7)
    im = klej(im, kawalek(GW, GH, g(nos), sh(SKORA, 1.02), 13, "gladki", edge=2, contrast=0.6), 0.6)
    kreski(im, [((GX - 9, GY + 23.5), (GX - 4, GY + 25)), ((GX + 4, GY + 25), (GX + 9, GY + 23.5))], INK, 0.75, 2.2)
    kreski(im, [((GX + 3 + j * 0.8, GY + 2 + j * 4.4), (GX + 8 + j * 1.3, GY - 1 + j * 4.4)) for j in range(5)], (150, 84, 60), 0.45, 1.1)
    # włosy: boki krótko przy głowie, góra z lekką objętością, prosta grzywka z nierównych kosmyków
    bok = [(-52, -78), (-38, -72), (-45, -52), (-50, -30), (-55, -14), (-61, -10), (-64, -30), (-65, -54)]
    bok = zwez(bok)
    for q, sd in ((bok, 17), (lus(bok), 18)):
        im = klej(im, kawalek(GW, GH, g(q), sh(WLOSY, 1.22), sd, "gladki", edge=0, contrast=1.3), 0.3)
    gora = [(-64, -52), (-68, -74), (-62, -96), (-46, -110), (-22, -119), (4, -121), (30, -117), (50, -107), (64, -90), (68, -70), (64, -50)]
    gora = krzywa([gora[0]] + gora + [gora[-1]], 6)[6:-12]
    zeby = [(64, -50), (57, -52), (50, -58), (44, -53), (36, -52), (30, -60), (22, -53), (11, -54), (5, -61), (-3, -54), (-13, -53), (-19, -61), (-27, -54), (-37, -53), (-43, -59), (-51, -52), (-58, -50)]
    gora, zeby = zwez(gora), zwez(zeby)
    m = P(g(gora + zeby))
    hk = Z.rough_mask(m, px(GW), px(GH), 2.0, 19)
    im = klej(im, Z.paper(hk, WLOSY, "gladki", 19, edge=0, contrast=1.6), 0.6)
    pas = []
    for gora_y, dol_y, ile in ((-122, -96, 44), (-108, -76, 52), (-90, -56, 60)):  # trzy piętra kosmyków, wachlarzem od czubka
        for j in range(ile):
            u = (j + r.uniform(0.1, 0.9)) / ile * 2 - 1
            y0, y1 = gora_y + r.uniform(-4, 10), dol_y + r.uniform(-9, 5)
            zw = lambda y: 32 + 34 * min(1.0, max(0.0, (y + 124) / 56)) ** 0.7
            pas.append(((GX + u * zw(y0) * 0.94 * SZER, GY + y0), (GX + u * zw(y1) * SZER, GY + y1)))
    kreski(im, pas[::3], (22, 14, 14), 0.75, 1.9, hk); kreski(im, pas[1::3], (136, 104, 84), 0.45, 1.2, hk); kreski(im, pas[2::3], (92, 66, 54), 0.8, 1.6, hk)

    d = ImageDraw.Draw(im)
    L = lambda pts, gr, kol=INK, a=245: d.line([(px(GX + x), px(GY + y)) for x, y in pts], fill=kol + (a,), width=px(gr), joint="curve")
    E = lambda cx, cy, rx, ry, **kw: d.ellipse([px(GX + cx - rx), px(GY + cy - ry), px(GX + cx + rx), px(GY + cy + ry)], **kw)
    F = lambda pts, kol: d.polygon([(px(GX + x), px(GY + y)) for x, y in pts], fill=kol)
    for zn, (ex, ey) in zip((-1, 1), OCZY):  # zn: strona twarzy
        # brwi grube, proste, zwężone na zewnątrz
        zew, wew, wys = {"neutral": (-26, -27, 1.5), "radosc": (-28, -31, 5), "zdziwienie": (-32, -35, 6), "panika": (-24, -37, 0)}[mina]
        xz, xw = ex + 18 * zn, ex - 13.5 * zn
        xs = (xz + xw) / 2; ys = ey + (zew + wew) / 2 - wys
        F([(xz, ey + zew - 1), (xs, ys - 3.6), (xw, ey + wew - 3), (xw, ey + wew + 3.4), (xs, ys + 3.2), (xz, ey + zew + 1.6)], sh(WLOSY, 0.95) + (250,))
        # oczy: ciemne, bez białek (Wytyczne 1.38), patrzą na widza
        luk = lambda dy, h: [(ex - 11, ey + dy), (ex - 6, ey + dy - h * 0.75), (ex, ey + dy - h), (ex + 6, ey + dy - h * 0.75), (ex + 11, ey + dy)]
        if mina == "radosc":
            L(luk(5, 9), 3.6)
        elif mina == "neutral":
            L(luk(-3, 3.4), 3.4); E(ex, ey + 1.5, 5.2, 6.4, fill=INK + (250,)); E(ex + 1.9, ey - 1, 1.5, 1.5, fill=(214, 226, 214, 235))
        else:
            q = 7.6 if mina == "panika" else 7.0
            L(luk(-9, 4.2), 2.8); E(ex, ey + 1.5, q, q + 1.2, fill=INK + (250,)); E(ex + 2.6, ey - 2, 2, 2, fill=(214, 226, 214, 235))
    # okulary: duże, okrągłe, cienkie, czarne
    szk = Image.new("RGBA", im.size, (226, 240, 246, 0)); ds = ImageDraw.Draw(szk)
    cien = Image.new("RGBA", im.size, (40, 20, 14, 0)); dc = ImageDraw.Draw(cien)
    for ex, ey in SZKLA:
        bx = lambda dx, dy: [px(GX + ex - RS + dx), px(GY + ey - RS + dy), px(GX + ex + RS + dx), px(GY + ey + RS + dy)]
        ds.ellipse(bx(0, 0), fill=(226, 240, 246, 30))
        ds.line([(px(GX + ex - RS * 0.66), px(GY + ey + 6)), (px(GX + ex - RS * 0.16), px(GY + ey - 18))], fill=(255, 255, 255, 64), width=px(4))
        dc.ellipse(bx(1, 3.4), outline=(40, 20, 14, 95), width=px(2.4))
    im.alpha_composite(szk)
    cien = cien.filter(ImageFilter.GaussianBlur(4)); cien.putalpha(ImageChops.multiply(cien.getchannel("A"), im.getchannel("A"))); im.alpha_composite(cien)
    d = ImageDraw.Draw(im)
    CZ = (18, 18, 24)
    for (ex, ey), zn in zip(SZKLA, (-1, 1)):
        E(ex, ey, RS, RS, outline=CZ + (255,), width=px(2.7))
        L([(ex + zn * (RS - 1), ey - 3), (zn * (64 * SZER + 1), -15)], 3.6, CZ, 255)
    mo = EX - RS + 1.2; L([(-mo, -11), (-mo * 0.58, -14), (0, -15), (mo * 0.58, -14), (mo, -11)], 3.0, CZ, 255)
    YU = -11.5 + BR * 0.4  # przesunięcie ust w górę przy krótszej twarzy
    L0, E0, F0, k0 = L, E, F, krzywa
    L = lambda pts, *a, **k: L0([(x, y + YU) for x, y in pts], *a, **k)
    E = lambda cx, cy, *a, **k: E0(cx, cy + YU, *a, **k)
    F = lambda pts, kol: F0([(x, y + YU) for x, y in pts], kol)
    # usta na środku
    gorna = [(-18, 57), (-9, 53.6), (-3.5, 52.2), (0, 53.4), (3.5, 52.2), (9, 53.6), (18, 57)]
    if mina == "neutral":
        F(gorna + [(9, 58), (0, 58.6), (-9, 58)], (204, 140, 122, 225))
        F(krzywa([(-14, 58), (0, 58.6), (14, 58), (8, 64.6), (0, 66), (-8, 64.6)], 6), (216, 150, 132, 225))
        L([(-18, 57), (-9, 57.8), (0, 58.6), (9, 57.8), (18, 57)], 2.6)
    elif mina == "radosc":
        pt = [(px(GX + x), px(GY + YU + y)) for x, y in krzywa([(-24, 51), (-12, 54.5), (0, 55.5), (12, 54.5), (24, 51), (16, 67), (0, 74), (-16, 67)], 8)]
        d.polygon(pt, fill=(94, 34, 34, 255))
        F([(-20, 54), (-10, 57), (0, 58), (10, 57), (20, 54), (15, 60.5), (0, 63), (-15, 60.5)], (246, 240, 224, 255))
        d.line(pt + pt[:2], fill=INK + (255,), width=px(2.6), joint="curve")
    elif mina == "zdziwienie":
        E(0, 63, 9, 12, fill=(94, 34, 34, 255), outline=INK + (255,), width=px(2.7))
    else:
        L([(-19, 61), (-12.5, 56), (-6, 61), (0, 56), (6, 61), (12.5, 56), (19, 61)], 3.0)
        L, E, F = L0, E0, F0
        x, y = 68 * SZER, -44
        F([(x, y - 15), (x - 8, y + 2), (x + 8, y + 2)], (140, 196, 232, 255)); E(x, y + 4, 8.2, 8.2, fill=(140, 196, 232, 255)); E(x - 3, y + 5, 1.8, 2.6, fill=(240, 250, 255, 220))
    return im


def obroc(im, zawias, kat, rozmiar, cel):
    """Arkusz obrócony wokół zawiasu i położony tak, by zawias trafił w `cel` na płótnie."""
    plot = Image.new("RGBA", rozmiar, (0, 0, 0, 0))
    r = max(im.size) * 2
    pom = Image.new("RGBA", (r, r), (0, 0, 0, 0)); pom.alpha_composite(im, (r // 2 - zawias[0], r // 2 - zawias[1]))
    pom = pom.rotate(kat, resample=Image.BICUBIC)
    x, y = cel[0] - r // 2, cel[1] - r // 2
    pom = pom.crop((max(0, -x), max(0, -y), r, r))
    plot.alpha_composite(pom.crop((0, 0, min(pom.size[0], rozmiar[0] - max(0, x)), min(pom.size[1], rozmiar[1] - max(0, y)))), (max(0, x), max(0, y)))
    return plot


def cala(mina="neutral", kat=10, kadr=None):
    mx, my = 90, 20
    roz = (px(W + 2 * mx), px(H + my + 10))
    im = Image.new("RGBA", roz, (0, 0, 0, 0))
    c = lambda x, y: (px(x + mx), px(y + my))
    im = _na(tulow(), roz, c(0, 0))
    lewa = reka(5); prawa = reka(25).transpose(Image.FLIP_LEFT_RIGHT)  # kciuki do środka
    im = klej(im, obroc(lewa, (px(60), px(34)), -kat, roz, c(140, 352)))
    im = klej(im, obroc(prawa, (px(60), px(34)), kat, roz, c(300, 352)))
    im = klej(im, _na(glowa(mina), roz, c(220 - GX, 211 - BR - GY)), 0.55)
    return kontur(im.crop(kadr) if kadr else im)


def popiersie(mina):
    return cala(mina, kadr=(px(90 + 220 - 135), px(60), px(90 + 220 + 135), px(60 + 330)))


def _na(im, roz, xy):
    p = Image.new("RGBA", roz, (0, 0, 0, 0)); p.alpha_composite(im, xy); return p


MINY = ("neutral", "radosc", "zdziwienie", "panika")


def _zadanie(m):
    return m, (cala() if m == "cala" else popiersie(m))


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    here = Path(__file__).parent
    with ProcessPoolExecutor(int(os.environ.get('ILE', 4))) as ex:
        for m, im in ex.map(_zadanie, sys.argv[1:] or ("cala",) + MINY):
            im.save(here / (os.environ.get("PRZED", "") + f"lalka_{m}.png"))
