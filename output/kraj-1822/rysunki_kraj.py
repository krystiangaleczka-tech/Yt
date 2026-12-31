"""Dekoracje, rekwizyty i klienci filmu „Kraj 1822” (Poyais): Londyn o zmierzchu, stoisko, mapa z dziurą, dżungla. Silnik i lalka z milioner-1945."""
import hashlib
import math
import os
import random
import sys
from pathlib import Path

os.environ.setdefault("KRESKOWKA", "3")  # zatwierdzony bohater „ostra karykatura” (reżyser 31.12.2026)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "milioner-1945"))
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import rysunki as R
from lalka import P, Z, kawalek, klej, kreski, krzywa, px, sh
from rysunki import CZERW, KREM, arkusz, elipsa, font, hat, napis, nowy, pr_
from silnik import INK, zrob

R.SKLAD = HERE / "build" / hashlib.md5(R._wersja.encode() + Path(__file__).read_bytes()).hexdigest()[:10]
SKORA, ATRAMENT, ZLOTO = (236, 194, 160), (70, 44, 34), (224, 176, 74)


def wytnij(im, pts, seed=1):
    """Dziura w papierze: wycina wielokąt z arkusza."""
    m = Z.rough_mask(P(pts), im.size[0], im.size[1], 1.2, seed)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), ImageChops.invert(m)))
    return im


# ---------- Londyn ----------
@arkusz
def dom(v):
    """Ceglana kamienica z kominami. Kotwica: środek dołu."""
    w, h, pi = ((230, 520, 4), (190, 600, 5), (260, 460, 3), (210, 560, 4))[v]
    kol = ((112, 84, 104), (98, 76, 106), (122, 90, 100), (92, 72, 96))[v]
    im = nowy(w, h)
    for j, x in enumerate((30, w - 62)):
        im = klej(im, kawalek(w, h, pr_(x, 14 + 8 * j, x + 34, 110), sh(kol, 0.82), 20 + v * 5 + j, edge=3))
        for q in (4, 18):
            im = klej(im, kawalek(w, h, pr_(x + q, 2 + 8 * j, x + q + 11, 22 + 8 * j), (150, 92, 82), 30 + v * 5 + q, edge=1))
    im = klej(im, kawalek(w, h, [(8, 104), (26, 62), (w - 26, 62), (w - 8, 104)], sh(kol, 0.62), 40 + v, edge=3))
    im = klej(im, kawalek(w, h, pr_(10, 98, w - 10, h - 2), kol, 50 + v, edge=4, contrast=0.8))
    im = klej(im, kawalek(w, h, pr_(4, 96, w - 4, 110), sh(kol, 1.2), 60 + v, edge=3))
    d, r = ImageDraw.Draw(im), random.Random(v)
    n = 3 if w < 220 else 4
    for i in range(n):
        x = 10 + (w - 20) * (i + 0.5) / n
        for j in range(pi):
            y = 134 + j * (h - 150) / pi
            sw = (252, 208, 116) if r.random() < 0.38 else (52, 44, 70)
            d.rectangle([px(x - 13), px(y), px(x + 13), px(y + 44)], fill=sw + (255,), outline=sh(kol, 1.35) + (255,), width=px(2.6))
            d.line([(px(x), px(y)), (px(x), px(y + 44))], fill=sh(kol, 1.35) + (255,), width=px(1.8))
            d.line([(px(x - 13), px(y + 22)), (px(x + 13), px(y + 22))], fill=sh(kol, 1.35) + (255,), width=px(1.8))
    hat(im, w - 22, 116, int((h - 130) / 8), 0, 8, 12, -5, sh(kol, 0.4), 0.55, 1.6)
    return zrob(im, (w / 2, h - 2), 1.0, kontur=2.4)[0]


@arkusz
def katedra():
    """Kopuła św. Pawła. Kotwica: środek dołu."""
    w, h, cx, kol = 360, 640, 180, (128, 108, 138)
    im = nowy(w, h)
    for q, s, k in ((pr_(20, 420, w - 20, h - 2), 1, 0.94), (pr_(cx - 92, 300, cx + 92, 440), 2, 1.0), (pr_(cx - 78, 230, cx + 78, 316), 3, 1.06),
                    (krzywa([(cx - 84, 236), (cx - 74, 170), (cx - 40, 112), (cx, 92), (cx + 40, 112), (cx + 74, 170), (cx + 84, 236)], 8), 4, 0.8),
                    (pr_(cx - 16, 48, cx + 16, 104), 5, 1.1), ([(cx - 18, 52), (cx, 20), (cx + 18, 52)], 6, 0.8)):
        im = klej(im, kawalek(w, h, q, sh(kol, k), 70 + s, edge=3, contrast=0.7))
    d = ImageDraw.Draw(im)
    d.line([(px(cx), px(4)), (px(cx), px(24))], fill=ZLOTO + (255,), width=px(3))
    d.line([(px(cx - 6), px(10)), (px(cx + 6), px(10))], fill=ZLOTO + (255,), width=px(3))
    kreski(im, [((cx + z * a, 228), (cx + z * a * 0.35, 112)) for z in (-1, 1) for a in (18, 42, 64)], sh(kol, 0.45), 0.6, 2)
    for j in range(8):
        x = cx - 66 + j * 19
        d.line([(px(x), px(242)), (px(x), px(304))], fill=sh(kol, 0.5) + (255,), width=px(4))
    for j in range(9):
        x = 44 + j * 34
        d.rectangle([px(x - 6), px(470), px(x + 6), px(560)], fill=(64, 52, 84, 255))
    hat(im, w - 40, 436, 24, 0, 8, 14, -5, sh(kol, 0.4), 0.55, 1.6)
    return zrob(im, (cx, h - 2), 1.0, kontur=2.4)[0]


@arkusz
def latarnia():
    """Latarnia gazowa z poświatą. Kotwica: środek dołu."""
    w, h, cx, o = 420, 780, 210, 80  # o: zapas u góry na poświatę
    im = nowy(w, h)
    g = Image.new("L", im.size, 0)
    ImageDraw.Draw(g).ellipse([px(cx - 90), px(o + 14), px(cx + 90), px(o + 194)], fill=130)
    t = Image.new("RGBA", im.size, (255, 206, 110, 0))
    t.putalpha(g.filter(ImageFilter.GaussianBlur(px(26))))
    im.alpha_composite(t)
    im = klej(im, kawalek(w, h, pr_(cx - 6, o + 140, cx + 6, h - 4), (44, 38, 56), 81, edge=1))
    im = klej(im, kawalek(w, h, pr_(cx - 40, o + 172, cx + 40, o + 180), (44, 38, 56), 82, edge=1))
    im = klej(im, kawalek(w, h, [(cx - 20, o + 144), (cx - 32, o + 72), (cx + 32, o + 72), (cx + 20, o + 144)], (255, 222, 128), 83, "gladki", edge=2))
    im = klej(im, kawalek(w, h, [(cx - 38, o + 76), (cx, o + 40), (cx + 38, o + 76)], (44, 38, 56), 84, edge=2))
    kreski(im, [((cx, o + 72), (cx, o + 144)), ((cx - 31, o + 74), (cx - 20, o + 143)), ((cx + 31, o + 74), (cx + 20, o + 143))], (44, 38, 56), 1, 3.4)
    return zrob(im, (cx, h - 4), 1.0, kontur=0, cien_=False)[0]


@arkusz
def dym(v):
    im = kawalek(170, 90, krzywa([(12, 56), (30, 30), (62, 32), (84, 12), (116, 26), (146, 28), (160, 54), (130, 74), (84, 70), (40, 76)], 8), ((150, 134, 160), (134, 120, 150))[v], 90 + v, "gladki", edge=3)
    return zrob(im, (85, 45), 1.0, kontur=0)[0]


# ---------- stoisko ----------
@arkusz
def lada():
    """Lada stoiska: zielone deski, jasny blat. Kotwica (900, 0) = tylna krawędź blatu."""
    w, h = 1800, 420
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(-6, 38, w + 6, h + 6), (58, 92, 78), 101, edge=0, contrast=0.8))
    kreski(im, [((x, 46), (x + 2, h)) for x in range(30, w, 88)], (26, 46, 40), 0.9, 2.4)
    hat(im, 0, 60, 120, 15, 0, 6, 20, (22, 42, 36), 0.4, 1.5)
    im = klej(im, kawalek(w, h, pr_(-6, 2, w + 6, 46), (196, 142, 88), 102, edge=4, contrast=0.7))
    kreski(im, [((40 + j * 150, 16 + (j % 2) * 10), (140 + j * 150, 18 + (j % 2) * 10)) for j in range(12)], (112, 70, 42), 0.5, 1.5)
    return zrob(im, (900, 0), 1.0, kontur=2.6)[0]


@arkusz
def slup():
    im = kawalek(40, 760, pr_(6, 4, 34, 756), (150, 100, 62), 105, edge=3, contrast=0.8)
    hat(im, 24, 14, 70, 0, 10.5, 9, -4, (70, 40, 26), 0.55, 1.6)
    return zrob(im, (20, 4), 1.0, kontur=2.6)[0]


@arkusz
def markiza():
    """Pasiasta markiza z falbaną. Kotwica: środek dolnej krawędzi falbany."""
    n, s, h = 20, 62, 170
    w = n * s + 20
    im = nowy(w, h)
    for j in range(n):
        x = 10 + j * s
        kol = (182, 52, 46) if j % 2 else (244, 232, 204)
        im = klej(im, kawalek(w, h, [(x, -4), (x + s + 1, -4), (x + s + 1, 128)] + [(x + s / 2 + s / 2 * math.cos(a), 128 + 34 * math.sin(a)) for a in (0.3, 0.8, 1.2, 1.57, 1.94, 2.34, 2.84)] + [(x, 128)], kol, 110 + j, "gladki", edge=3), 0.35)
        hat(im, x + s - 18, 10, 11, 0, 10, 12, -4, sh(kol, 0.55), 0.4, 1.4)
    return zrob(im, (w / 2, 160), 1.0, kontur=2.6)[0]


@arkusz
def szyld():
    """COUNTRY FOR SALE. Kotwica: środek górnej krawędzi."""
    w, h = 470, 104
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (120, 74, 44), 131, edge=4, contrast=0.8)
    im = klej(im, kawalek(w, h, pr_(18, 18, w - 18, h - 18), KREM, 132, "gladki", edge=3, contrast=0.9))
    napis(im, "COUNTRY FOR SALE", w / 2, 53, 44, CZERW)
    return zrob(im, (w / 2, 8), 1.0, kontur=2.8, warianty=3)


# ---------- mapa: arkusz 700 × 520, kotwica (350, 50) = środek wałka; pałac i dziura w PAL ----------
MW, MH = 700, 520
PAL = (182, 262)  # środek pałacu na arkuszu mapy
PALAC = [(-122, 104), (-122, 0), (-58, 0), (-58, -22), (-40, -22), (-37, -62), (-18, -88), (0, -94), (18, -88), (37, -62), (40, -22), (58, -22), (58, 0), (122, 0), (122, 104)]
DZIURA = [(x * 0.93, 5 + (y - 5) * 0.93) for x, y in PALAC]
ZAWIAS = (DZIURA[-1][0], DZIURA[-1][1])  # prawy dolny róg: na nim pałac zostaje, kiedy się odklei


@arkusz
def mapa():
    im = kawalek(MW, MH, pr_(10, 4, MW - 10, MH - 10), (240, 224, 182), 141, edge=5, contrast=1.0)
    morze = krzywa([(20, 14), (MW - 20, 14), (MW - 20, 190), (610, 176), (560, 206), (500, 150), (430, 158), (380, 124), (320, 140), (250, 108), (180, 120), (110, 104), (60, 128), (20, 112)], 6)
    im = klej(im, kawalek(MW, MH, morze, (126, 184, 184), 142, "gladki", edge=5, contrast=0.9), 0.3)
    for j in range(16):
        x, y = 50 + (j * 137) % 600, 66 + (j * 29) % 66
        kreski(im, [((x, y), (x + 8, y - 5)), ((x + 8, y - 5), (x + 16, y)), ((x + 16, y), (x + 24, y - 5))], (52, 104, 112), 0.6, 2)
    for x, y in ((372, 236), (410, 214), (452, 240), (560, 262), (606, 246)):  # góry
        im = klej(im, kawalek(MW, MH, [(x - 30, y + 26), (x, y - 26), (x + 30, y + 26)], (196, 160, 104), int(x), "gladki", edge=2), 0.25)
        hat(im, x + 4, y - 14, 6, 2, 6, 10, 10, (110, 74, 44), 0.6, 1.6)
    rz = [(500, 150), (486, 220), (520, 270), (470, 330), (500, 390), (452, 440), (460, 506)]
    kreski(im, list(zip(rz, rz[1:])), (110, 170, 178), 1, 11)
    d = ImageDraw.Draw(im)
    for x, y in ((492, 246), (494, 302), (486, 362), (474, 414), (456, 470)):
        d.ellipse([px(x - 7), px(y - 7), px(x + 7), px(y + 7)], fill=ZLOTO + (255,), outline=ATRAMENT + (255,), width=px(1.8))
    for x, y in ((348, 420), (386, 450), (330, 474), (60, 430), (104, 462), (560, 440), (606, 416), (650, 446)):  # palmy
        kreski(im, [((x, y + 24), (x + 4, y))], (120, 76, 44), 1, 4)
        kreski(im, [((x + 4, y), (x + 4 + 18 * math.cos(a), y - 8 + 12 * math.sin(a))) for a in (-2.9, -2.2, -1.2, -0.4, 0.3, 2.8)], (70, 122, 70), 1, 4)
    napis(im, "POYAIS", 584, 336, 54, ATRAMENT)
    kreski(im, [((500, 372), (668, 372)), ((518, 379), (650, 379))], ATRAMENT, 0.8, 2.2)
    napis(im, "ST JOSEPH", PAL[0], PAL[1] + 130, 27, ATRAMENT)
    im = klej(im, kawalek(MW, MH, [(566, 124), (640, 124), (626, 146), (582, 146)], (120, 74, 44), 151, edge=1), 0.3)  # okręcik
    im = klej(im, kawalek(MW, MH, [(604, 74), (604, 120), (572, 118)], (250, 244, 226), 152, "gladki", edge=1), 0.3)
    im = klej(im, kawalek(MW, MH, [(608, 80), (608, 120), (634, 118)], (250, 244, 226), 153, "gladki", edge=1), 0.3)
    im = klej(im, kawalek(MW, MH, pr_(0, MH - 26, MW, MH - 6), (150, 100, 62), 154, edge=2))
    wytnij(im, [(PAL[0] + x, PAL[1] + y) for x, y in DZIURA])
    return zrob(im, (350, 50), 1.0, kontur=2.6)[0]


@arkusz
def walek():
    im = kawalek(760, 50, pr_(8, 8, 752, 42), (150, 100, 62), 155, edge=3)
    for x in (4, 730):
        im = klej(im, kawalek(760, 50, pr_(x, 2, x + 26, 48), ZLOTO, 156 + x, "gladki", edge=2))
    hat(im, 40, 28, 60, 11, 0, 7, 9, (70, 40, 26), 0.6, 1.6)
    return zrob(im, (380, 25), 1.0, kontur=2.6)[0]


@arkusz
def palac():
    """Pałac naklejany na mapę. Kotwica: prawy dolny róg dziury (zawias)."""
    w, h, cx, cy = 280, 230, 140, 112
    q = lambda p: [(cx + x, cy + y) for x, y in p]
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, q(PALAC), (246, 212, 168), 161, "gladki", edge=5, contrast=1.0))
    im = klej(im, kawalek(w, h, q(krzywa([(-38, -24), (-35, -62), (-17, -86), (0, -91), (17, -86), (35, -62), (38, -24)], 6)), ZLOTO, 162, "gladki", edge=2))
    kreski(im, [((cx + a, cy - 26), (cx + a * 0.4, cy - 84)) for a in (-24, -8, 8, 24)], (140, 92, 34), 0.8, 2)
    im = klej(im, kawalek(w, h, q([(-64, 0), (0, -30), (64, 0)]), (196, 84, 62), 163, "gladki", edge=2))
    im = klej(im, kawalek(w, h, q(pr_(-124, -4, 124, 10)), (250, 236, 206), 164, "gladki", edge=2))
    im = klej(im, kawalek(w, h, q(pr_(-124, 88, 124, 104)), (228, 192, 150), 165, "gladki", edge=2))
    for x in (-54, -32, 32, 54):
        im = klej(im, kawalek(w, h, q(pr_(x - 6, 10, x + 6, 90)), (255, 248, 230), 170 + x, "gladki", edge=1), 0.3)
    d = ImageDraw.Draw(im)
    for x in (-102, -78, 78, 102):
        for y in (24, 58):
            d.rectangle([px(cx + x - 7), px(cy + y), px(cx + x + 7), px(cy + y + 22)], fill=(74, 98, 130, 255), outline=ATRAMENT + (255,), width=px(1.6))
    im = klej(im, kawalek(w, h, q([(-16, 90), (-16, 44), (-9, 32), (9, 32), (16, 44), (16, 90)]), (96, 56, 40), 181, "gladki", edge=1))
    hat(im, cx + 106, cy + 16, 9, 0, 8, 12, -5, (150, 96, 60), 0.6, 1.6)
    return zrob(im, (cx + ZAWIAS[0], cy + ZAWIAS[1]), 1.0, kontur=2.8, warianty=3)


@arkusz
def cena():
    """Etykieta na sznurku: 1 ACRE, 2s 3d. Kotwica: dziurka u góry."""
    im = kawalek(124, 96, [(8, 30), (30, 8), (94, 8), (116, 30), (116, 90), (8, 90)], (250, 243, 222), 191, "gladki", edge=3)
    ImageDraw.Draw(im).ellipse([px(56), px(13), px(68), px(25)], fill=ATRAMENT + (255,))
    napis(im, "1 ACRE", 62, 42, 23)
    napis(im, "2s 3d", 62, 69, 31, CZERW)
    return zrob(im, (62, 18), 1.0, kontur=2.6)[0]


@arkusz
def lupa(pelna):
    """Lupa na ręce klienta. Kotwica: środek szkła. pelna: w szkle powiększona cena."""
    w, h, cx, cy = 180, 330, 90, 88
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, pr_(cx - 9, cy + 66, cx + 9, cy + 200), (92, 56, 40), 195, edge=2))
    d = ImageDraw.Draw(im)
    if pelna:
        d.ellipse([px(cx - 68), px(cy - 68), px(cx + 68), px(cy + 68)], fill=(252, 248, 232, 255))
        napis(im, "2s 3d", cx, cy + 4, 45, CZERW)
    else:
        d.ellipse([px(cx - 68), px(cy - 68), px(cx + 68), px(cy + 68)], fill=(214, 236, 240, 70))
    d.arc([px(cx - 56), px(cy - 56), px(cx + 56), px(cy + 56)], 195, 250, fill=(255, 255, 255, 220), width=px(5))
    d.ellipse([px(cx - 74), px(cy - 74), px(cx + 74), px(cy + 74)], outline=ZLOTO + (255,), width=px(12))
    d.ellipse([px(cx - 75), px(cy - 75), px(cx + 75), px(cy + 75)], outline=(110, 74, 30, 255), width=px(2.4))
    return zrob(im, (cx, cy), 1.0, kontur=2.4)[0]


# ---------- dżungla za mapą: kotwica = środek dziury ----------
@arkusz
def dzungla():
    w, h = 420, 380
    im = kawalek(w, h, pr_(4, 4, w - 4, h - 4), (26, 84, 66), 201, edge=0, contrast=1.1)
    r = random.Random(4)
    for j, x in enumerate((70, 150, 236, 320, 372)):
        im = klej(im, kawalek(w, h, [(x - 11, 0), (x + 9, 0), (x + 15, h), (x - 17, h)], ((62, 74, 50), (44, 62, 48))[j % 2], 202 + j, edge=2), 0.5)
    for j in range(22):  # liście w głębi
        x, y, a, s = r.uniform(20, 400), r.uniform(20, 360), r.uniform(0, 6.28), r.uniform(28, 48)
        c, z = math.cos(a), math.sin(a)
        q = [(x + s * (u * c - v * z), y + s * (u * z + v * c)) for u, v in krzywa([(-1, 0), (-0.3, -0.34), (0.6, -0.2), (1, 0), (0.6, 0.2), (-0.3, 0.34)], 5)]
        im = klej(im, kawalek(w, h, q, r.choice(((44, 136, 80), (62, 156, 84), (32, 112, 80))), 210 + j, "gladki", edge=2), 0.5)
        kreski(im, [((x - s * c, y - s * z), (x + s * c, y + s * z))], (10, 40, 36), 0.7, 1.8)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=0, cien_=False)[0]


@arkusz
def lisc(v):
    """Duży liść na brzegu dziury. Kotwica: nasada (20, 60)."""
    w, h = 210, 120
    kol = ((66, 152, 78), (44, 128, 74), (92, 168, 74))[v]
    im = kawalek(w, h, krzywa([(16, 60), (50, 24), (110, 12), (168, 34), (204, 62), (160, 88), (104, 106), (48, 94)], 7), kol, 240 + v, edge=4)
    kreski(im, [((18, 60), (196, 62))] + [((40 + j * 26, 60), (62 + j * 25, 60 + z * (34 - abs(j - 2) * 6))) for j in range(6) for z in (-1, 1)], sh(kol, 0.5), 0.8, 2.4)
    return zrob(im, (20, 60), 1.0, kontur=2.4)[0]


@arkusz
def oczy():
    """Para ślepi w ciemności. Kotwica: środek."""
    im = nowy(80, 40)
    for x in (22, 58):
        im = klej(im, kawalek(80, 40, elipsa(x, 20, 12, 13), (250, 214, 74), 250 + x, "gladki", edge=0), 0.2)
        ImageDraw.Draw(im).ellipse([px(x - 3), px(11), px(x + 3), px(29)], fill=(14, 20, 24, 255))
    return zrob(im, (40, 20), 1.0, kontur=2.0, cien_=False)[0]


@arkusz
def komar(skrz):
    """Komar; skrz: skrzydła w górze albo w dole. Kotwica: tułów."""
    w, h = 130, 110
    im = nowy(w, h)
    for zn in (0, 1):
        im = klej(im, kawalek(w, h, krzywa(([(62, 50), (44 + 18 * zn, 8), (62 + 20 * zn, 2), (74 + 6 * zn, 24)], [(62, 52), (30 + 12 * zn, 40), (30 + 10 * zn, 26), (56 + 8 * zn, 34)])[skrz], 7), (222, 234, 238), 260 + zn, "gladki", edge=2), 0.2)
    im = klej(im, kawalek(w, h, krzywa([(56, 50), (84, 48), (96, 56), (84, 64), (56, 62), (26, 76), (14, 78), (28, 62)], 6), (66, 52, 62), 262, "gladki", edge=1))
    kreski(im, [((94, 58), (122, 72)), ((62, 62), (54, 88)), ((54, 88), (46, 96)), ((72, 63), (74, 90)), ((74, 90), (68, 100)), ((82, 62), (94, 86)), ((94, 86), (92, 98))], (40, 30, 40), 1, 2.8)
    ImageDraw.Draw(im).ellipse([px(87), px(50), px(95), px(58)], fill=(250, 214, 74, 255))
    return zrob(im, (66, 56), 0.72, kontur=2.6, cien_=False)[0]


# ---------- klienci od tyłu (1822): arkusz 300 × 700, kotwica (150, 560) ----------
PLASZCZE = {"pan0": (52, 62, 92), "pan1": (96, 62, 58), "pan2": (60, 86, 74), "pan3": (84, 74, 100), "dama0": (188, 96, 84), "dama1": (92, 118, 146)}


@arkusz
def klient(kto):
    w, h, cx, i = 300, 700, 150, int(kto[-1])
    pl = PLASZCZE[kto]
    im = nowy(w, h)
    wl = ((74, 48, 34), (176, 170, 164), (150, 92, 46), (44, 34, 32))[i]
    im = klej(im, kawalek(w, h, pr_(cx - 26, 220, cx + 26, 330), sh(SKORA, 0.9), 301, "gladki", edge=0))
    for z in (-1, 1):
        im = klej(im, kawalek(w, h, krzywa([(cx + z * 54, 176), (cx + z * 71, 172), (cx + z * 71, 200), (cx + z * 54, 206)], 6), SKORA, 302 + z, "gladki", edge=2))
    im = klej(im, kawalek(w, h, krzywa([(cx - 60, 160), (cx, 122), (cx + 60, 160), (cx + 58, 214), (cx + 32, 254), (cx - 32, 254), (cx - 58, 214)], 8), wl, 305, "gladki", edge=2, contrast=1.2))
    kreski(im, [((cx - 48 + j * 8, 160), (cx - 42 + j * 7, 244)) for j in range(13)], sh(wl, 0.5), 0.6, 1.9)
    im = klej(im, kawalek(w, h, krzywa([(cx - 38, 300), (cx + 38, 300), (cx + 96, 320), (cx + 124, 364), (cx + 130, 560), (cx + 132, 704), (cx - 132, 704), (cx - 130, 560), (cx - 124, 364), (cx - 96, 320)], 8), pl, 306, edge=5))
    hat(im, cx + 86, 366, 16, 1, 13, 28, -8, sh(pl, 0.4), 0.6, 2)
    if kto.startswith("pan"):  # wysoki kołnierz fraka i cylinder
        im = klej(im, kawalek(w, h, [(cx - 44, 252), (cx + 44, 252), (cx + 62, 322), (cx - 62, 322)], sh(pl, 1.22), 307, edge=3))
        kreski(im, [((cx, 322), (cx, 700))], sh(pl, 0.45), 0.9, 3)
        kap = ((48, 44, 60), (112, 88, 70), (40, 52, 50), (70, 56, 82))[i]
        t = (18, 0, 30, 10)[i]
        im = klej(im, kawalek(w, h, [(cx - 66, t), (cx + 66, t), (cx + 54, 148), (cx - 54, 148)], kap, 308, edge=4))
        im = klej(im, kawalek(w, h, krzywa([(cx - 54, 122), (cx, 128), (cx + 54, 122), (cx + 54, 148), (cx, 154), (cx - 54, 148)], 5), (CZERW, ZLOTO, (196, 190, 176), (150, 60, 80))[i], 309, "gladki", edge=2))
        im = klej(im, kawalek(w, h, krzywa([(cx - 100, 140), (cx - 50, 148), (cx, 152), (cx + 50, 148), (cx + 100, 140), (cx + 92, 162), (cx, 174), (cx - 92, 162)], 7), sh(kap, 1.15), 310, edge=4))
        hat(im, cx + 24, t + 12, 9, -0.8, 11, 24, -6, sh(kap, 0.4), 0.8, 2)
        hat(im, cx - 46, t + 16, 5, 1, 16, 12, 0, sh(kap, 1.9), 0.5, 2.4)
    else:  # czepek z rondem i szal
        kap = ((236, 214, 170), (206, 178, 204))[i]
        im = klej(im, kawalek(w, h, krzywa([(cx - 92, 190), (cx - 84, 104), (cx - 44, 58), (cx, 46), (cx + 44, 58), (cx + 84, 104), (cx + 92, 190), (cx + 60, 218), (cx, 226), (cx - 60, 218)], 8), kap, 311, edge=4))
        im = klej(im, kawalek(w, h, krzywa([(cx - 56, 178), (cx - 46, 116), (cx, 92), (cx + 46, 116), (cx + 56, 178), (cx, 206)], 8), sh(kap, 1.06), 312, edge=3))
        wst = (CZERW, (74, 88, 140))[i]
        kreski(im, [((cx - 88, 176), (cx - 40, 208)), ((cx - 40, 208), (cx + 40, 208)), ((cx + 40, 208), (cx + 88, 176))], wst, 1, 13)
        for z in (-1, 1):
            im = klej(im, kawalek(w, h, krzywa([(cx, 210), (cx + z * 34, 190), (cx + z * 42, 216), (cx + z * 30, 236)], 6), wst, 313 + z, "gladki", edge=2))
        hat(im, cx + 48, 80, 9, 3, 11, 16, -4, sh(kap, 0.5), 0.6, 1.8)
        im = klej(im, kawalek(w, h, [(cx - 112, 326), (cx + 112, 326), (cx + 122, 372), (cx, 520), (cx - 122, 372)], sh(pl, 1.3), 316, edge=5))
        kreski(im, [((cx - 100 + j * 20, 344), (cx - 70 + j * 14, 420)) for j in range(11)], sh(pl, 0.6), 0.6, 2.2)
    return zrob(im, (cx, 560), 0.90, kontur=2.8, warianty=3)


@arkusz
def reka(kto, co):
    """Uniesiona ręka klienta: bark (75, 400), pięść (75, 96); co: "banknot" albo "" (sama pięść)."""
    kol, w, h = PLASZCZE[kto], 150, 430
    im = nowy(w, h)
    if co:
        im = klej(im, kawalek(w, h, [(8, 22), (140, 10), (144, 74), (12, 86)], (250, 246, 232), 321, "gladki", edge=3))
        d = ImageDraw.Draw(im)
        d.line([(px(18), px(31)), (px(132), px(20)), (px(135), px(66)), (px(21), px(77)), (px(18), px(31))], fill=(70, 66, 80, 255), width=px(2.2))
        napis(im, "£10", 78, 47, 36, (54, 50, 66))
    im = klej(im, kawalek(w, h, krzywa([(54, 80), (75, 70), (96, 80), (99, 112), (90, 134), (60, 134), (51, 112)], 7), SKORA, 322, "gladki", edge=3))
    kreski(im, [((62 + j * 9, 76), (62 + j * 9, 96)) for j in range(4)], INK, 0.65, 1.9)
    im = klej(im, kawalek(w, h, pr_(52, 124, 98, 146), (246, 240, 226), 323, "gladki", edge=2))
    im = klej(im, kawalek(w, h, krzywa([(50, 142), (100, 142), (112, 260), (118, 400), (75, 424), (32, 400), (38, 260)], 8), kol, 324, edge=4))
    hat(im, 88, 170, 15, 0.8, 15, 17, -6, sh(kol, 0.4), 0.6, 2)
    return zrob(im, (75, 400), 0.90, kontur=2.8, warianty=3)


@arkusz
def rampa():
    im = nowy(1700, 110)
    im = klej(im, kawalek(1700, 110, pr_(-6, 26, 1706, 116), (74, 44, 58), 401, edge=0, contrast=0.9))
    im = klej(im, kawalek(1700, 110, pr_(-6, 8, 1706, 32), (206, 158, 78), 402, edge=3, contrast=0.8))
    hat(im, 0, 42, 85, 20, 0, 9, 26, (36, 20, 32), 0.45, 1.6)
    return zrob(im, (850, 8), 1.0, kontur=2.2)[0]
