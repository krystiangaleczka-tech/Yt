"""Własny zestaw wycinków papierowych filmu o firmie NVIDIA (Wytyczne 1.33 — 0 arkuszy z innych filmów).

Paleta własna filmu (karta 1a): chłodny łupkowy granat (#121B2B), szmaragd krzemu (#46B964 / #76E040),
bursztynowy neon knajpy lat 90. (#D98A3C), mroźny błękit Toronto (#1F344D), czerwień pieczątek i krachu (#C93B32).
Wszystkie dekoracje mają rozmiar 1760 × 980 (zapas poza 1280 × 720, zero końca świata).
"""
import math
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import zestaw as Z0  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401
from zestaw import (FONT_PL, PL_IDX, S, ell, glue, glyphs, hang, over,  # noqa: E402,F401
                    piece, poly, prop, rough_mask, stack, tag)


def rect(x, y, w, h):
    """Prostokąt (x, y, szerokość, wysokość) zgodny z układem lalek i mebli NVIDII."""
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])

P = Z0.P
Z0.tr = lambda txt: txt
if not Z0.ASSETS.exists():
    _alt_assets = Path("/Users/krystiangaleczka/Documents/YT/output/imperium-papierowe/assets")
    if _alt_assets.exists():
        Z0.ASSETS = _alt_assets


def paper(w, h, color, seed=0, contrast=0.75, kind="gladki"):
    """Arkusz papieru w×h w kolorze color z prawdziwą fakturą z zestaw.py."""
    return Z0.paper(Image.new("L", (int(w), int(h)), 255), color, kind=kind, seed=seed, contrast=contrast)


def glow(color, r=256):
    """Miękka poświata świetlna z zestaw.py (kolejność: kolor, promień)."""
    return Z0.glow(r=int(r), color=tuple(color))

FONT = str(HERE.parents[1] / "pilot/fonts/Montserrat.ttf")
if not Path(FONT).exists():
    FONT = "/Users/krystiangaleczka/Documents/YT/pilot/fonts/Montserrat.ttf"

# Paleta NVIDII
GRANAT = (18, 27, 43)
GRAFIT = (30, 38, 52)
SZMARAGD = (70, 185, 100)
NEON_ZIEL = (118, 224, 64)
BURSZTYN = (217, 138, 60)
TORONTO = (31, 52, 77)
CZERWIEN = (201, 59, 50)
KREM = (242, 236, 222)
SKORA = (238, 206, 172)
SKORA_AZJA = (236, 202, 166)
ZLOTO = (224, 182, 78)
TUSZ = (28, 26, 32)


def _shade(c, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in c)


@lru_cache(None)
def _font(sz, weight=800):
    try:
        f = ImageFont.truetype(FONT, int(sz))
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
        return f
    except Exception:
        return ImageFont.load_default()


def _txt(im, x, y, txt, sz=24, fill=KREM, anchor="mm", stroke=0, sfill=(16, 18, 24)):
    d = ImageDraw.Draw(im)
    kw = dict(anchor=anchor, fill=fill)
    if stroke:
        kw.update(stroke_width=stroke, stroke_fill=sfill)
    d.text((x, y), txt, font=_font(sz), **kw)


def _papier_tlo(w, h, col, seed=11, grad=0.14):
    """Jednolita tekstura kartonu bez szpar, z lekkim gradientem góra→dół (bez nadpisywania alfy!)."""
    im = paper(w, h, col, seed=seed, contrast=0.75)
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for yy in range(0, h, 8):
        a = int(255 * grad * (yy / h))
        d.rectangle([0, yy, w, yy + 8], fill=(8, 12, 20, a))
    return Image.alpha_composite(im, ov)


# ─── LALKI (zgodne z uklad.py: korpus + dwie ręce z łokciem) ───
FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)

BAZA = dict(skora=SKORA, wlosy=(46, 38, 34), fryzura="krotkie", okulary=False, broda=False, wasy=False,
            stroj="koszula", gora=(72, 86, 110), dol=(48, 54, 68), koszula=(238, 240, 244), krawat=(70, 185, 100),
            kurtka=False, korona=False, sluchawki=False, fartuch=False, bandanka=False, rekaw=None,
            buty=(36, 32, 34), szer=1.0, nogi=0, oczy="otwarte", ziarno="")

LALKI = {
    "jensen_mlody": dict(skora=SKORA_AZJA, wlosy=(28, 28, 34), fryzura="krotkie", okulary=True,
                         stroj="koszula", gora=(234, 238, 242), dol=(50, 56, 68), koszula=(234, 238, 242),
                         krawat=(52, 152, 82), rekaw=(234, 238, 242), szer=0.98, ziarno="jensen1"),
    "jensen": dict(skora=SKORA_AZJA, wlosy=(188, 192, 198), fryzura="zaczes", okulary=True,
                   stroj="kurtka", gora=(32, 34, 40), dol=(36, 38, 46), koszula=(30, 32, 36),
                   krawat=None, kurtka=True, rekaw=(32, 34, 40), szer=1.02, ziarno="jensen2"),
    "malachowsky": dict(wlosy=(118, 86, 56), fryzura="krotkie", okulary=True,
                        stroj="koszula", gora=(182, 206, 226), dol=(64, 70, 82), koszula=(232, 238, 244),
                        krawat=(58, 84, 126), rekaw=(182, 206, 226), szer=1.0, ziarno="chris"),
    "priem": dict(wlosy=(78, 56, 42), fryzura="krecone", okulary=False,
                  stroj="kamizelka", gora=(92, 106, 84), dol=(62, 60, 58), koszula=(236, 232, 220),
                  krawat=None, rekaw=(236, 232, 220), szer=1.02, ziarno="curtis"),
    "valentine": dict(wlosy=(236, 234, 230), fryzura="zaczes", okulary=False,
                      stroj="garnitur", gora=(48, 52, 66), dol=(44, 48, 60), koszula=(242, 242, 244),
                      krawat=(164, 42, 42), rekaw=(48, 52, 66), szer=1.12, ziarno="don"),
    "irimajiri": dict(skora=SKORA_AZJA, wlosy=(132, 134, 142), fryzura="krotkie", okulary=True,
                      stroj="garnitur", gora=(38, 48, 72), dol=(34, 42, 64), koszula=(242, 244, 248),
                      krawat=(72, 92, 140), rekaw=(38, 48, 72), szer=0.98, ziarno="sega"),
    "dfx_krol": dict(wlosy=(84, 58, 38), fryzura="zaczes", korona=True,
                     stroj="garnitur", gora=(106, 52, 136), dol=(76, 38, 98), koszula=(244, 236, 214),
                     krawat=(224, 182, 78), rekaw=(106, 52, 136), szer=1.12, ziarno="dfx"),
    "buck": dict(wlosy=(94, 70, 48), fryzura="krecone", okulary=True,
                 stroj="sweter", gora=(112, 122, 136), dol=(60, 68, 86), koszula=(236, 238, 242),
                 krawat=None, rekaw=(112, 122, 136), szer=0.96, ziarno="buck"),
    "hinton": dict(wlosy=(218, 218, 222), fryzura="krecone", okulary=True,
                   stroj="garnitur", gora=(118, 98, 78), dol=(76, 68, 60), koszula=(234, 236, 242),
                   krawat=(96, 56, 52), rekaw=(118, 98, 78), szer=1.02, ziarno="hinton"),
    "alex": dict(wlosy=(58, 48, 42), fryzura="krotkie", okulary=False,
                 stroj="sweter", gora=(56, 78, 108), dol=(48, 54, 66), koszula=(220, 226, 234),
                 krawat=None, rekaw=(56, 78, 108), szer=0.94, ziarno="alex"),
    "ilya": dict(wlosy=(64, 54, 46), fryzura="krotkie", okulary=False,
                 stroj="koszula", gora=(66, 92, 132), dol=(46, 52, 66), koszula=(66, 92, 132),
                 krawat=None, rekaw=(66, 92, 132), szer=0.95, ziarno="ilya"),
    "dally": dict(wlosy=(206, 206, 212), fryzura="krotkie", okulary=True,
                  stroj="garnitur", gora=(62, 72, 88), dol=(50, 56, 70), koszula=(240, 242, 246),
                  krawat=(70, 152, 106), rekaw=(62, 72, 88), szer=1.02, ziarno="dally"),
    "analityk1": dict(wlosy=(54, 44, 38), fryzura="zaczes", stroj="garnitur", gora=(52, 56, 66),
                      dol=(46, 50, 58), koszula=(242, 244, 248), krawat=(196, 52, 46), rekaw=(52, 56, 66), szer=1.0, ziarno="an1"),
    "analityk2": dict(wlosy=(142, 118, 86), fryzura="krotkie", okulary=True, stroj="garnitur", gora=(68, 72, 82),
                      dol=(54, 58, 68), koszula=(236, 240, 246), krawat=(182, 48, 42), rekaw=(68, 72, 82), szer=1.04, ziarno="an2"),
    "analityk3": dict(wlosy=(44, 38, 36), fryzura="krotkie", stroj="garnitur", gora=(44, 52, 68),
                      dol=(40, 46, 60), koszula=(242, 242, 246), krawat=(214, 152, 48), rekaw=(44, 52, 68), szer=0.98, ziarno="an3"),
    "inzynier1": dict(wlosy=(78, 60, 44), fryzura="krotkie", okulary=True, stroj="koszula", gora=(168, 190, 178),
                      dol=(68, 72, 80), koszula=(168, 190, 178), krawat=None, rekaw=(168, 190, 178), szer=0.96, ziarno="inz1"),
    "inzynier2": dict(wlosy=(46, 40, 38), fryzura="krecone", stroj="sweter", gora=(88, 118, 134),
                      dol=(56, 60, 72), koszula=(234, 236, 240), krawat=None, rekaw=(88, 118, 134), szer=0.98, ziarno="inz2"),
    "gracz": dict(wlosy=(132, 92, 52), fryzura="krecone", sluchawki=True, stroj="sweter", gora=(188, 76, 58),
                  dol=(52, 62, 84), koszula=(236, 236, 238), krawat=None, rekaw=(188, 76, 58), szer=0.94, ziarno="gracz"),
    "kelnerka": dict(wlosy=(194, 146, 78), fryzura="krecone", fartuch=True, stroj="koszula", gora=(196, 86, 82),
                     dol=(174, 72, 70), koszula=(244, 240, 232), krawat=None, rekaw=(196, 86, 82), szer=0.92, ziarno="kel"),
    "tata": dict(wlosy=(158, 154, 148), fryzura="krotkie", wasy=True, okulary=True, stroj="sweter",
                 gora=(136, 108, 78), dol=(74, 70, 66), koszula=(236, 232, 222), krawat=None, rekaw=(136, 108, 78), szer=1.04, ziarno="tata"),
    "tatuazysta": dict(wlosy=(36, 34, 38), fryzura="krotkie", bandanka=True, broda=True, stroj="koszula",
                       gora=(42, 42, 48), dol=(48, 56, 72), koszula=(42, 42, 48), krawat=None, rekaw=SKORA, szer=1.06, ziarno="tat"),
    "dziecko1": dict(skora=SKORA_AZJA, wlosy=(32, 32, 38), fryzura="krotkie", stroj="sweter", gora=(78, 146, 186),
                     dol=(52, 62, 82), koszula=(236, 238, 242), krawat=None, rekaw=(78, 146, 186), szer=0.84, nogi=-120, ziarno="dz1"),
    "dziecko2": dict(skora=SKORA_AZJA, wlosy=(36, 32, 36), fryzura="krecone", stroj="sweter", gora=(192, 94, 118),
                     dol=(58, 60, 76), koszula=(236, 238, 242), krawat=None, rekaw=(192, 94, 118), szer=0.82, nogi=-130, ziarno="dz2"),
}


def spec(key):
    s = dict(BAZA)
    s.update(LALKI[key])
    return s


def _kolka(pts, r):
    return lambda d, s: [d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255) for x, y in pts]


def _korpus_img(s, seed_spec=None):
    L = s["nogi"]
    parts = [
        # buty i nogi
        (poly([(96, 405), (146, 405), (142, 650 + L), (104, 650 + L)]), s["dol"], dict(edge=2, shade=0.25)),
        (poly([(154, 405), (204, 405), (196, 650 + L), (158, 650 + L)]), _shade(s["dol"], 0.92), dict(edge=2, shade=0.25)),
        (ell(124, 662 + L, 30, 15), s["buty"], dict(edge=2)),
        (ell(178, 662 + L, 30, 15), s["buty"], dict(edge=2)),
        # tułów
        (poly([(92, 206), (208, 206), (214, 418), (86, 418)]), s["gora"], dict(edge=3, shade=0.22)),
    ]
    if s["stroj"] in ("garnitur", "kamizelka"):
        parts.append((poly([(130, 206), (170, 206), (158, 300), (142, 300)]), s["koszula"], dict(edge=1)))
        if s.get("krawat"):
            parts.append((poly([(145, 214), (155, 214), (160, 326), (150, 344), (140, 326)]), s["krawat"], dict(edge=1)))
        # klapy marynarki
        parts.append((poly([(112, 206), (138, 206), (144, 306), (108, 266)]), _shade(s["gora"], 1.12), dict(edge=1)))
        parts.append((poly([(162, 206), (188, 206), (192, 266), (156, 306)]), _shade(s["gora"], 1.08), dict(edge=1)))
    elif s["stroj"] == "koszula" and s.get("krawat"):
        parts.append((poly([(145, 212), (155, 212), (160, 338), (150, 356), (140, 338)]), s["krawat"], dict(edge=1)))
    elif s.get("kurtka"):
        # ikoniczna czarna skórzana kurtka Jensena: srebrny suwak, skośne klapy i lekki połysk skóry
        parts.append((poly([(110, 206), (146, 206), (138, 278), (96, 256)]), (52, 56, 66), dict(edge=2)))
        parts.append((poly([(154, 206), (190, 206), (204, 256), (162, 278)]), (52, 56, 66), dict(edge=2)))
        parts.append((rect(147, 212, 6, 200), (186, 196, 206), dict(edge=1)))
        parts.append((rect(104, 294, 28, 8), (148, 156, 166), dict(edge=1)))
        parts.append((rect(168, 294, 28, 8), (148, 156, 166), dict(edge=1)))
    if s.get("fartuch"):
        parts.append((poly([(100, 266), (200, 266), (208, 466), (92, 466)]), (246, 242, 234), dict(edge=2)))
    # szyja i głowa
    parts.extend([
        (rect(134, 174, 32, 42), _shade(s["skora"], 0.92), dict(edge=1)),
        (ell(150, 126, 56, 62), s["skora"], dict(kind="gladki", contrast=0.55, edge=3)),
        (ell(96, 130, 12, 16), _shade(s["skora"], 0.95), dict(edge=1)),
        (ell(204, 130, 12, 16), _shade(s["skora"], 0.95), dict(edge=1)),
    ])
    # włosy
    wcol = s["wlosy"]
    if s["fryzura"] == "krecone":
        pts = [(104, 96), (118, 76), (138, 66), (162, 66), (182, 76), (196, 96), (150, 74)]
        parts.append((_kolka(pts, 20), wcol, dict(edge=2)))
    elif s["fryzura"] == "zaczes":
        parts.append((poly([(94, 114), (98, 74), (136, 58), (182, 62), (206, 86), (204, 114), (176, 92), (124, 92)]), wcol, dict(edge=2)))
    else:
        parts.append((poly([(96, 116), (102, 72), (150, 58), (198, 72), (204, 116), (182, 92), (118, 92)]), wcol, dict(edge=2)))
    if s.get("bandanka"):
        parts.append((rect(96, 80, 108, 22), CZERWIEN, dict(edge=2)))
    if s.get("korona"):
        parts.append((poly([(104, 78), (110, 32), (132, 58), (150, 24), (168, 58), (190, 32), (196, 78)]), ZLOTO, dict(edge=2)))
    if s.get("sluchawki"):
        parts.append((ell(92, 128, 16, 26), (44, 48, 56), dict(edge=2)))
        parts.append((ell(208, 128, 16, 26), (44, 48, 56), dict(edge=2)))
        parts.append((poly([(94, 104), (108, 60), (150, 48), (192, 60), (206, 104), (194, 106), (182, 70), (150, 60), (118, 70), (106, 106)]), (52, 58, 68), dict(edge=1)))
    src = seed_spec or s
    zi = src.get("ziarno") or str(sorted(src.items()))
    im = stack(FIG_W, FIG_H + L, parts, seed=sum(map(ord, zi)) % 997 + 17)
    d = ImageDraw.Draw(im)
    # oczy, brwi, nos, usta
    d.ellipse([122, 114, 138, 132], fill=(248, 248, 250), outline=TUSZ, width=2)
    d.ellipse([162, 114, 178, 132], fill=(248, 248, 250), outline=TUSZ, width=2)
    d.ellipse([128, 119, 136, 128], fill=TUSZ)
    d.ellipse([168, 119, 176, 128], fill=TUSZ)
    d.line([(118, 106), (140, 104)], fill=wcol, width=5)
    d.line([(160, 104), (182, 106)], fill=wcol, width=5)
    d.line([(150, 124), (155, 144), (146, 146)], fill=_shade(s["skora"], 0.65), width=3)
    if s.get("wasy"):
        d.polygon([(130, 152), (170, 152), (176, 162), (124, 162)], fill=wcol)
    if s.get("broda"):
        d.chord([112, 144, 188, 192], 0, 180, fill=wcol)
    d.arc([136, 152, 166, 170], 10, 170, fill=TUSZ, width=3)
    if s.get("okulary"):
        d.rounded_rectangle([114, 110, 144, 136], radius=6, outline=(30, 32, 38), width=4)
        d.rounded_rectangle([156, 110, 186, 136], radius=6, outline=(30, 32, 38), width=4)
        d.line([(144, 122), (156, 122)], fill=(30, 32, 38), width=4)
    if s["szer"] != 1.0:
        im = im.resize((round(FIG_W * s["szer"]), FIG_H + L), Image.LANCZOS)
    return im


def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    rek = s["rekaw"] or s["gora"]
    parts = [
        (ell(55, 26, 25, 23), rek),
        (poly([(32, 22), (78, 22), (74, 206), (36, 206)]), rek, dict(edge=2, shade=0.22)),
        (poly([(38, 192), (72, 192), (74, 210), (36, 210)]), _shade(rek, 0.82) if s["stroj"] != "garnitur" else s["koszula"]),
        (ell(56, 230, 15, 19), s["skora"], dict(kind="gladki", contrast=0.55)),
    ]
    im = stack(w, h, parts, seed=41 + sum(rek))
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


class Figura:
    """Lalka z korpusem i dwoma rękami — w 100 % zgodna z uklad.py (łokcie i kontrola układu)."""

    def __init__(self, key):
        s = spec(key)
        self.key, self.s = key, s
        body = _korpus_img(s)
        arm = _ramie_img(s)
        self._body_img = body
        self.body = Sprite(body, f"nv-lalka-{key}", rim=2, clean=False, crop=False)
        self.arm = Sprite(arm, f"nv-reka-{key}", rim=2, clean=False, crop=False)
        self.cw, self.ch = body.size
        self.stopa = STOPA + s["nogi"]
        self.wys = self.stopa - CZUBEK
        k = s["szer"]
        self.bark = {n: (FIG_W * k / 2 + (x - FIG_W / 2) * k, y) for n, (x, y) in BARK.items()}
        self.aw, self.ah = arm.size
        self.zawias = (RAMIE_ZAWIAS[0] * k + (self.aw - RAMIE_W * k) / 2, RAMIE_ZAWIAS[1])
        self.dlon = DLON[1] - RAMIE_ZAWIAS[1]
        self._siedzi = None
        self._nogi = None

    @property
    def siedzi(self):
        if self._siedzi is None:
            im = self._body_img.copy()
            d = ImageDraw.Draw(im)
            d.rectangle([0, BIODRO + 10, im.size[0], im.size[1]], fill=(0, 0, 0, 0))
            self._siedzi = Sprite(im, f"nv-lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
        return self._siedzi

    @property
    def nogi(self):
        if self._nogi is None:
            im = self._body_img.copy()
            d = ImageDraw.Draw(im)
            d.rectangle([0, 0, im.size[0], BIODRO], fill=(0, 0, 0, 0))
            self._nogi = Sprite(im, f"nv-lalka-nogi-{self.key}", rim=2, clean=False, crop=False)
        return self._nogi


@lru_cache(None)
def figura(key):
    return Figura(key)


# ─── WŁASNE MEBLE NVIDII (zero nazw z OBCE_MEBLE) ───
MEBLE = {
    "blat_diner": (420, 220, [
        (rect(0, 12, 420, 26), (236, 226, 206), dict(edge=2)),
        (rect(0, 38, 420, 10), (182, 188, 198), dict(edge=1)),
        (rect(185, 48, 50, 168), (110, 116, 126), dict(edge=2)),
        (rect(120, 202, 180, 18), (90, 96, 106), dict(edge=2)),
    ]),
    "biurko_mahon": (480, 230, [
        (rect(0, 10, 480, 28), (112, 58, 40), dict(edge=2)),
        (rect(18, 38, 444, 188), (88, 44, 30), dict(edge=3)),
        (rect(40, 62, 160, 128), (102, 52, 36), dict(edge=2)),
        (rect(280, 62, 160, 128), (102, 52, 36), dict(edge=2)),
    ]),
    "stol_shoji": (460, 150, [
        (rect(0, 10, 460, 24), (78, 52, 38), dict(edge=2)),
        (rect(24, 34, 412, 110), (56, 38, 28), dict(edge=2)),
    ]),
    "biurko_lab": (460, 215, [
        (rect(0, 10, 460, 22), (78, 92, 112), dict(edge=2)),
        (rect(14, 32, 432, 178), (42, 52, 68), dict(edge=2)),
        (rect(34, 54, 392, 18), (70, 185, 100), dict(edge=1)),
    ]),
    "podium_targi": (380, 240, [
        (rect(0, 10, 380, 24), (224, 182, 78), dict(edge=2)),
        (rect(20, 34, 340, 200), (76, 38, 104), dict(edge=3)),
        (rect(46, 78, 288, 86), (104, 54, 140), dict(edge=2)),
    ]),
    "stolik_sypialnia": (420, 215, [
        (rect(0, 10, 420, 22), (138, 108, 76), dict(edge=2)),
        (rect(20, 32, 380, 178), (94, 72, 52), dict(edge=2)),
    ]),
    "stol_openai": (520, 215, [
        (rect(0, 10, 520, 24), (226, 214, 192), dict(edge=2)),
        (rect(24, 34, 472, 176), (186, 176, 160), dict(edge=2)),
    ]),
}


@lru_cache(None)
def mebel(key):
    w, h, parts = MEBLE[key]
    im = stack(w, h, parts, seed=211 + len(key) * 13)
    if key == "podium_targi":
        _txt(im, w // 2, 122, "3dfx VOODOO", sz=30, fill=ZLOTO, stroke=3)
    return Sprite(im, f"nv-mebel-{key}", rim=2, clean=False, crop=False)


# ─── WŁASNE REKWIZYTY NVIDII ───
@lru_cache(None)
def rek_img(key, tekst="", lustro=False):
    if key == "koperta_gpu":
        im = paper(220, 140, (244, 240, 230), seed=301)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 215, 135], outline=TUSZ, width=4)
        d.line([(6, 6), (110, 76), (214, 6)], fill=(140, 136, 126), width=4)
        _txt(im, 110, 102, tekst or "FREE GPU?", sz=24, fill=GRANAT, stroke=1, sfill=KREM)
    elif key == "pieczatka":
        im = Image.new("RGBA", (240, 110), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([8, 12, 232, 98], radius=10, fill=(201, 59, 50, 235), outline=(250, 226, 220), width=6)
        _txt(im, 120, 56, tekst or "DENIED", sz=36, fill=(255, 246, 242), stroke=3)
    elif key == "zegar_30":
        im = Image.new("RGBA", (240, 130), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([6, 10, 234, 120], radius=14, fill=(28, 34, 46, 255), outline=(180, 188, 198), width=5)
        d.rounded_rectangle([18, 22, 222, 108], radius=8, fill=(16, 20, 28, 255), outline=CZERWIEN, width=3)
        _txt(im, 120, 65, tekst or "30 DAYS", sz=38, fill=(255, 92, 78), stroke=2)
    elif key == "karta_nv1":
        im = paper(340, 180, (36, 116, 62), seed=310)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 335, 175], outline=(18, 52, 30), width=4)
        for xx in range(28, 260, 24):
            d.line([(xx, 16), (xx, 164)], fill=(78, 174, 96), width=2)
        d.rectangle([90, 44, 190, 136], fill=(32, 34, 40), outline=ZLOTO, width=3)
        _txt(im, 140, 90, "NV1", sz=32, fill=KREM)
        # dwa gniazda padów Sega Saturn po prawej!
        for yy in (32, 104):
            d.rounded_rectangle([258, yy, 326, yy + 48], radius=6, fill=(24, 26, 32), outline=(186, 194, 204), width=3)
            for px in range(270, 318, 12):
                d.ellipse([px, yy + 18, px + 6, yy + 26], fill=ZLOTO)
        _txt(im, 292, 18, "SEGA PORTS", sz=13, fill=ZLOTO)
    elif key == "karta_zielona":
        im = paper(280, 135, (32, 42, 54), seed=312)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 275, 130], outline=NEON_ZIEL, width=4)
        d.ellipse([26, 24, 110, 108], fill=(22, 26, 32), outline=SZMARAGD, width=4)
        for ang in range(0, 360, 45):
            r = math.radians(ang)
            d.line([(68, 66), (68 + 34 * math.cos(r), 66 + 34 * math.sin(r))], fill=NEON_ZIEL, width=3)
        _txt(im, 192, 66, tekst or "GTX 580", sz=26, fill=NEON_ZIEL, stroke=2)
    elif key == "trojkat_dx":
        im = Image.new("RGBA", (320, 280), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        pts = [(160, 16), (304, 260), (16, 260)]
        d.polygon(pts, fill=(176, 188, 204, 255), outline=(44, 52, 64, 255))
        d.line(pts + [pts[0]], fill=(240, 246, 252, 255), width=6)
        _txt(im, 160, 186, tekst or "DIRECTX", sz=34, fill=(26, 32, 44), stroke=2, sfill=KREM)
    elif key == "kwadrat_qtm":
        im = paper(120, 120, SZMARAGD, seed=315)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 115, 115], outline=(230, 255, 224), width=5)
        _txt(im, 60, 60, "QUAD", sz=22, fill=GRANAT)
    elif key == "szafa_ikos":
        im = paper(260, 340, (32, 38, 48), seed=320)
        d = ImageDraw.Draw(im)
        d.rectangle([6, 6, 253, 333], outline=(164, 174, 188), width=5)
        for row in range(60, 250, 36):
            d.rectangle([22, row, 238, row + 24], fill=(20, 24, 32), outline=(86, 98, 114), width=2)
            for bx in range(36, 224, 24):
                d.ellipse([bx, row + 7, bx + 10, row + 17], fill=NEON_ZIEL if (bx + row) % 48 == 0 else BURSZTYN)
        _txt(im, 130, 34, "IKOS · $1M", sz=28, fill=NEON_ZIEL, stroke=2)
        _txt(im, 130, 296, "EMULATOR", sz=24, fill=KREM)
    elif key == "sejf_nv":
        im = paper(240, 240, (92, 102, 116), seed=322)
        d = ImageDraw.Draw(im)
        d.rectangle([6, 6, 233, 233], outline=(42, 48, 58), width=6)
        d.rectangle([24, 24, 215, 215], fill=(56, 64, 76), outline=(180, 188, 198), width=3)
        for yy in range(130, 200, 18):
            d.rectangle([44, yy, 196, yy + 14], fill=(102, 178, 112), outline=(44, 96, 52), width=2)
        _txt(im, 120, 74, tekst or "$3M", sz=42, fill=ZLOTO, stroke=3)
    elif key == "skrzynia_dgx":
        im = paper(320, 160, (24, 28, 34), seed=325)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([6, 6, 313, 153], radius=10, fill=(28, 32, 40), outline=ZLOTO, width=6)
        for xx in range(28, 292, 22):
            d.line([(xx, 24), (xx + 14, 136)], fill=(184, 148, 62), width=3)
        d.rounded_rectangle([70, 44, 250, 116], radius=6, fill=(18, 24, 30), outline=NEON_ZIEL, width=3)
        _txt(im, 160, 80, tekst or "DGX-1", sz=38, fill=NEON_ZIEL, stroke=2)
    elif key == "wafel_cuda":
        im = Image.new("RGBA", (320, 320), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse([10, 10, 310, 310], fill=(82, 108, 138, 255), outline=(210, 226, 244, 255), width=6)
        for gx in range(44, 260, 36):
            for gy in range(44, 260, 36):
                if (gx + 16 - 160) ** 2 + (gy + 16 - 160) ** 2 < 126 ** 2:
                    d.rectangle([gx, gy, gx + 28, gy + 28], fill=(42, 64, 88), outline=(146, 174, 206), width=2)
                    d.rectangle([gx + 4, gy + 4, gx + 14, gy + 14], fill=NEON_ZIEL)
        d.ellipse([128, 128, 192, 192], fill=(24, 52, 42), outline=NEON_ZIEL, width=4)
    elif key == "laptop_dym":
        im = Image.new("RGBA", (220, 150), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([24, 14, 196, 110], radius=6, fill=(192, 198, 208), outline=(64, 72, 86), width=4)
        d.rectangle([34, 24, 186, 100], fill=(42, 54, 76))
        d.line([(60, 38), (160, 88)], fill=CZERWIEN, width=5)
        d.line([(160, 38), (60, 88)], fill=CZERWIEN, width=5)
        d.polygon([(8, 112), (212, 112), (218, 138), (2, 138)], fill=(164, 172, 184), outline=(56, 62, 74))
    elif key == "monitor_crt":
        im = paper(220, 190, (212, 206, 192), seed=330)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([8, 8, 212, 156], radius=12, fill=(214, 208, 194), outline=(88, 84, 76), width=4)
        d.rounded_rectangle([24, 24, 196, 138], radius=6, fill=(20, 34, 44), outline=(54, 62, 70), width=3)
        _txt(im, 110, 80, tekst or "EMAIL", sz=24, fill=NEON_ZIEL)
        d.rectangle([68, 156, 152, 184], fill=(176, 170, 158), outline=(88, 84, 76), width=3)
    elif key == "dokument":
        im = paper(210, 260, KREM, seed=335)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 205, 255], outline=(84, 78, 68), width=4)
        for yy in range(74, 230, 26):
            d.line([(24, yy), (186, yy)], fill=(158, 152, 140), width=4)
        _txt(im, 105, 40, tekst or "SEC 10-Q", sz=24, fill=GRANAT)
    elif key == "czek":
        im = paper(260, 120, (226, 244, 224), seed=338)
        d = ImageDraw.Draw(im)
        d.rectangle([6, 6, 253, 113], outline=(48, 118, 64), width=5)
        _txt(im, 130, 60, tekst or "$2 MILLION", sz=30, fill=(26, 76, 42), stroke=1, sfill=KREM)
    elif key == "pudelko":
        col = (108, 52, 138) if "3dfx" in tekst or "VOODOO" in tekst else (46, 146, 74)
        im = paper(180, 220, col, seed=340 + len(tekst))
        d = ImageDraw.Draw(im)
        d.rectangle([6, 6, 173, 213], outline=KREM, width=4)
        _txt(im, 90, 110, tekst or "RIVA 128", sz=24, fill=KREM, stroke=3)
    elif key == "korona":
        im = Image.new("RGBA", (170, 120), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        pts = [(16, 104), (24, 26), (56, 68), (85, 16), (114, 68), (146, 26), (154, 104)]
        d.polygon(pts, fill=ZLOTO, outline=(112, 82, 24))
        d.line(pts + [pts[0]], fill=(112, 82, 24), width=4)
        _txt(im, 85, 84, "VOODOO", sz=18, fill=TUSZ)
    elif key == "karton":
        im = paper(150, 110, (176, 142, 104), seed=345)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 145, 105], outline=(96, 72, 48), width=4)
        d.line([(4, 34), (145, 34)], fill=(120, 92, 62), width=3)
    elif key == "serwetka":
        im = paper(260, 200, (250, 248, 242), seed=350)
        d = ImageDraw.Draw(im)
        d.rectangle([8, 8, 251, 191], outline=(204, 198, 186), width=3)
        _txt(im, 130, 100, tekst or "NVIDIA", sz=34, fill=SZMARAGD, stroke=2)
    elif key == "dzbanek":
        im = Image.new("RGBA", (120, 140), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse([18, 42, 98, 128], fill=(74, 48, 34), outline=(218, 224, 230), width=4)
        d.rectangle([38, 18, 78, 48], fill=(42, 46, 54), outline=(218, 224, 230), width=3)
        d.arc([78, 36, 114, 96], -80, 90, fill=(42, 46, 54), width=8)
    elif key == "sluchawka":
        im = Image.new("RGBA", (140, 70), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([10, 14, 130, 44], radius=14, fill=(32, 34, 40), outline=(120, 126, 136), width=3)
        d.ellipse([6, 26, 40, 62], fill=(32, 34, 40))
        d.ellipse([100, 26, 134, 62], fill=(32, 34, 40))
    elif key == "bilet_ipo":
        im = paper(220, 120, (238, 246, 232), seed=360)
        d = ImageDraw.Draw(im)
        d.rectangle([6, 6, 213, 113], outline=SZMARAGD, width=5)
        _txt(im, 110, 44, "NVDA IPO", sz=22, fill=GRANAT)
        _txt(im, 110, 82, tekst or "$12", sz=34, fill=(32, 132, 62), stroke=1, sfill=KREM)
    elif key == "rachunek":
        im = paper(150, 270, (248, 246, 240), seed=365)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 145, 265], outline=(112, 108, 102), width=3)
        _txt(im, 75, 36, "ELECTRIC", sz=22, fill=CZERWIEN)
        _txt(im, 75, 64, "BILL", sz=22, fill=CZERWIEN)
        for yy in range(92, 236, 22):
            d.line([(20, yy), (130, yy)], fill=(140, 136, 128), width=3)
        _txt(im, 75, 246, "$$$!", sz=26, fill=CZERWIEN)
    elif key == "plakietka":
        im = paper(340, 130, (194, 148, 66), seed=370)
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([8, 8, 331, 121], radius=10, outline=(104, 72, 24), width=6)
        _txt(im, 170, 46, "THE $1 TRILLION", sz=28, fill=(44, 30, 14))
        _txt(im, 170, 86, "DENNY'S BOOTH", sz=26, fill=(44, 30, 14))
    elif key == "puchar":
        im = Image.new("RGBA", (180, 210), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.polygon([(36, 24), (144, 24), (124, 124), (56, 124)], fill=NEON_ZIEL, outline=ZLOTO)
        d.rectangle([78, 124, 102, 168], fill=ZLOTO)
        d.rectangle([44, 168, 136, 198], fill=(44, 52, 64), outline=ZLOTO, width=3)
        _txt(im, 90, 70, "ALEXNET", sz=18, fill=GRANAT)
    elif key == "cpu_box":
        im = paper(140, 140, (148, 156, 168), seed=375)
        d = ImageDraw.Draw(im)
        d.rectangle([8, 8, 131, 131], outline=(58, 64, 74), width=5)
        _txt(im, 70, 70, tekst or "CPU", sz=32, fill=GRANAT)
    elif key == "igla":
        im = Image.new("RGBA", (160, 80), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([12, 20, 108, 58], radius=8, fill=(56, 62, 74), outline=(196, 204, 214), width=3)
        d.polygon([(108, 34), (154, 39), (108, 44)], fill=(230, 236, 242))
    elif key == "licznik_prad":
        im = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse([6, 6, 134, 134], fill=(238, 242, 246), outline=(54, 62, 74), width=6)
        _txt(im, 70, 104, "kWh", sz=18, fill=CZERWIEN)
    elif key == "karton_charity":
        im = paper(200, 140, (186, 152, 110), seed=380)
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 195, 135], outline=(92, 68, 44), width=4)
        _txt(im, 100, 74, "CHARITY", sz=28, fill=GRANAT)
    elif key == "autko_lab":
        im = Image.new("RGBA", (150, 84), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([14, 24, 136, 62], radius=10, fill=BURSZTYN, outline=KREM, width=3)
        d.polygon([(36, 24), (54, 6), (104, 6), (118, 24)], fill=(186, 224, 246), outline=KREM)
        d.ellipse([26, 52, 54, 80], fill=(30, 34, 40), outline=KREM, width=3)
        d.ellipse([96, 52, 124, 80], fill=(30, 34, 40), outline=KREM, width=3)
        _txt(im, 75, 42, "LAB", sz=18, fill=GRANAT)
    elif key == "flamaster":
        im = Image.new("RGBA", (140, 36), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([8, 6, 114, 30], radius=6, fill=(28, 32, 38), outline=NEON_ZIEL, width=2)
        d.polygon([(114, 10), (136, 18), (114, 26)], fill=NEON_ZIEL)
    else:
        im = paper(140, 90, SZMARAGD, seed=399)
        _txt(im, 70, 45, tekst or key.upper(), sz=20, fill=GRANAT)
    if lustro:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


@lru_cache(None)
def rek(key, tekst="", lustro=False):
    im = rek_img(key, tekst, lustro)
    safe = f"{key}-{abs(hash((tekst, lustro))) % 99999}"
    return Sprite(im, f"nv-rek-{safe}", rim=2, clean=False, crop=False)


# ─── WŁASNE TŁA I SCENOGRAFIE (1760 × 980 — zapas poza 1280 × 720, ZERO końca świata!) ───
BG_W, BG_H = 1760, 980


@lru_cache(None)
def dekoracja(nazwa):
    """Generuje pełną, bogatą dekorację 1760 × 980 dla każdej z 16 lokacji NVIDII."""
    im = _papier_tlo(BG_W, BG_H, GRANAT, seed=500 + len(nazwa) * 19)
    d = ImageDraw.Draw(im, "RGBA")

    if nazwa == "toronto09":
        im = _papier_tlo(BG_W, BG_H, (26, 40, 60), seed=501)
        d = ImageDraw.Draw(im, "RGBA")
        # podłoga z ciemnego drewna akademickiego
        d.rectangle([0, 740, BG_W, BG_H], fill=(48, 36, 30, 255))
        for xx in range(0, BG_W, 120):
            d.line([(xx, 740), (xx - 60, BG_H)], fill=(32, 24, 20, 200), width=3)
        # dwa wielkie regały z kolorowymi książkami
        for rx in (180, 1180):
            d.rectangle([rx, 150, rx + 360, 740], fill=(56, 42, 34, 255), outline=(26, 20, 18, 255), width=5)
            for sy in range(210, 700, 95):
                d.rectangle([rx + 12, sy, rx + 348, sy + 12], fill=(38, 28, 22, 255))
                bx = rx + 20
                for k in range(11):
                    bw = 22 + (k * 7) % 12
                    bh = 60 + (k * 13) % 24
                    bcol = [(134, 62, 54), (66, 98, 128), (156, 124, 68), (68, 112, 86)][(k + sy) % 4]
                    if bx + bw < rx + 340:
                        d.rectangle([bx, sy - bh, bx + bw, sy], fill=bcol + (255,), outline=(24, 20, 20, 255), width=2)
                    bx += bw + 4
        # nocne okno pośrodku
        d.rectangle([660, 170, 1080, 520], fill=(14, 24, 42, 255), outline=(88, 66, 48, 255), width=12)
        d.line([(870, 170), (870, 520)], fill=(88, 66, 48, 255), width=8)
        d.line([(660, 345), (1080, 345)], fill=(88, 66, 48, 255), width=8)
        for sx, sy in [(720, 220), (800, 260), (960, 210), (1020, 290), (740, 410), (990, 420)]:
            d.ellipse([sx, sy, sx + 5, sy + 5], fill=(230, 240, 255, 220))

    elif nazwa == "biuro08":
        im = _papier_tlo(BG_W, BG_H, (14, 22, 36), seed=502)
        d = ImageDraw.Draw(im, "RGBA")
        # chłodne panele serwerowe i ciemnogranatowe tło (jasny dym super widoczny!)
        for xx in range(80, BG_W, 220):
            d.rectangle([xx, 100, xx + 180, 740], fill=(20, 30, 48, 255), outline=(36, 52, 76, 255), width=3)
        # wielki ścienny ekran monitoringu / kursu
        d.rectangle([420, 150, 1340, 530], fill=(10, 16, 26, 255), outline=(66, 86, 114, 255), width=8)
        for gx in range(460, 1320, 80):
            d.line([(gx, 160), (gx, 520)], fill=(26, 42, 62, 160), width=2)
        for gy in range(200, 520, 65):
            d.line([(430, gy), (1330, gy)], fill=(26, 42, 62, 160), width=2)
        # ciemna gładka podłoga laboratoryjna
        d.rectangle([0, 740, BG_W, BG_H], fill=(22, 28, 40, 255))
        d.line([(0, 740), (BG_W, 740)], fill=(70, 185, 100, 140), width=4)

    elif nazwa == "sypialnia12":
        im = _papier_tlo(BG_W, BG_H, (24, 38, 58), seed=503)
        d = ImageDraw.Draw(im, "RGBA")
        d.rectangle([0, 740, BG_W, BG_H], fill=(58, 46, 38, 255))
        # okno z ciemną zimową nocą w Toronto i zaspą na parapecie
        d.rectangle([320, 170, 820, 510], fill=(12, 22, 40, 255), outline=(214, 222, 232, 255), width=12)
        d.line([(570, 170), (570, 510)], fill=(214, 222, 232, 255), width=8)
        d.line([(320, 340), (820, 340)], fill=(214, 222, 232, 255), width=8)
        # plakat i półka po prawej
        d.rectangle([940, 200, 1160, 440], fill=(38, 56, 82, 255), outline=SZMARAGD + (200,), width=4)
        _txt(im, 1050, 320, "TORONTO\n2012", sz=26, fill=KREM)
        # drzwi na korytarz po prawej (dla taty z rachunkiem!)
        d.rectangle([1260, 220, 1480, 740], fill=(74, 58, 46, 255), outline=(42, 32, 24, 255), width=8)

    elif nazwa == "detal_wykres":
        im = _papier_tlo(BG_W, BG_H, (12, 18, 30), seed=504)
        d = ImageDraw.Draw(im, "RGBA")
        for gx in range(160, BG_W - 120, 96):
            d.line([(gx, 120), (gx, 840)], fill=(32, 54, 78, 150), width=2)
        for gy in range(140, 860, 88):
            d.line([(160, gy), (BG_W - 120, gy)], fill=(32, 54, 78, 150), width=2)
        d.line([(240, 760), (1520, 760)], fill=(120, 180, 140, 220), width=5)
        d.line([(240, 160), (240, 760)], fill=(120, 180, 140, 220), width=5)

    elif nazwa == "hala12":
        im = _papier_tlo(BG_W, BG_H, (14, 30, 32), seed=505)
        d = ImageDraw.Draw(im, "RGBA")
        # nowoczesna ciemno-szmaragdowa hala inżynierska z kratownicami i białą tablicą
        for xx in range(140, BG_W, 280):
            d.line([(xx, 0), (xx, 740)], fill=(28, 62, 56, 220), width=14)
            d.line([(xx, 120), (xx + 280, 0)], fill=(28, 62, 56, 160), width=6)
        # wielka biała tablica Jensena pośrodku
        d.rounded_rectangle([460, 180, 1300, 560], radius=10, fill=(242, 246, 244, 255), outline=(70, 185, 100, 255), width=8)
        d.rectangle([0, 740, BG_W, BG_H], fill=(18, 28, 32, 255))
        d.line([(0, 740), (BG_W, 740)], fill=NEON_ZIEL + (180,), width=5)

    elif nazwa in ("dennys93", "dennys23"):
        dzien = nazwa == "dennys23"
        wall = (116, 56, 48) if dzien else (58, 26, 28)
        im = _papier_tlo(BG_W, BG_H, wall, seed=506 if not dzien else 516)
        d = ImageDraw.Draw(im, "RGBA")
        # okno przydrożnego baru (noc z neonem vs jasny dzień 2023)
        sky_c = (158, 202, 232, 255) if dzien else (14, 20, 38, 255)
        d.rectangle([260, 150, 1500, 490], fill=sky_c, outline=(218, 196, 160, 255), width=12)
        for mx in (660, 1100):
            d.line([(mx, 150), (mx, 490)], fill=(218, 196, 160, 255), width=10)
        if not dzien:
            d.rounded_rectangle([720, 210, 1040, 330], radius=16, fill=(44, 22, 16, 220), outline=BURSZTYN + (255,), width=6)
            _txt(im, 880, 270, "DINER · 24H", sz=36, fill=(255, 204, 112), stroke=2)
        else:
            d.ellipse([1260, 190, 1360, 290], fill=(255, 234, 150, 255))
        # czerwone winylowe kanapy po obu stronach loży
        d.rounded_rectangle([240, 500, 540, 745], radius=24, fill=(168, 42, 42, 255), outline=(104, 24, 24, 255), width=6)
        d.rounded_rectangle([1220, 500, 1520, 745], radius=24, fill=(168, 42, 42, 255), outline=(104, 24, 24, 255), width=6)
        # podłoga w czarno-kremową szachownicę dineru
        d.rectangle([0, 740, BG_W, BG_H], fill=(224, 218, 204, 255))
        for gx in range(0, BG_W, 90):
            for gy in range(740, BG_H, 60):
                if ((gx // 90) + (gy // 60)) % 2 == 0:
                    d.rectangle([gx, gy, gx + 90, gy + 60], fill=(38, 36, 40, 255))

    elif nazwa == "sequoia93":
        im = _papier_tlo(BG_W, BG_H, (68, 42, 32), seed=507)
        d = ImageDraw.Draw(im, "RGBA")
        # panele mahoniowe Sequoia Capital
        for xx in range(120, BG_W - 120, 260):
            d.rectangle([xx, 140, xx + 220, 720], fill=(82, 50, 36, 255), outline=(48, 28, 20, 255), width=5)
        # żaluzje okienne po lewej
        d.rectangle([260, 170, 620, 510], fill=(142, 168, 188, 255), outline=(48, 28, 20, 255), width=10)
        for yy in range(190, 500, 24):
            d.line([(270, yy), (610, yy)], fill=(96, 74, 58, 210), width=6)
        # złoty zegar na ścianie po prawej
        d.ellipse([1260, 200, 1380, 320], fill=KREM + (255,), outline=ZLOTO + (255,), width=8)
        d.line([(1320, 260), (1320, 224)], fill=TUSZ, width=5)
        d.line([(1320, 260), (1350, 260)], fill=TUSZ, width=4)
        d.rectangle([0, 740, BG_W, BG_H], fill=(44, 30, 24, 255))

    elif nazwa == "detal_nv1":
        im = _papier_tlo(BG_W, BG_H, (22, 32, 42), seed=508)
        d = ImageDraw.Draw(im, "RGBA")
        # zielonkawa mata antystatyczna inżynierska z podziałką
        d.rectangle([160, 120, BG_W - 160, BG_H - 100], fill=(24, 48, 44, 255), outline=(76, 148, 114, 255), width=5)
        for gx in range(220, BG_W - 180, 80):
            d.line([(gx, 130), (gx, BG_H - 110)], fill=(48, 94, 82, 140), width=2)
        for gy in range(180, BG_H - 120, 80):
            d.line([(170, gy), (BG_W - 170, gy)], fill=(48, 94, 82, 140), width=2)

    elif nazwa == "biuro96":
        im = _papier_tlo(BG_W, BG_H, (54, 62, 74), seed=509)
        d = ImageDraw.Draw(im, "RGBA")
        # ciasny start-up 1995-1997: szarostalowe ściany, tablica planów, otwierane drzwi bez szpar
        d.rectangle([380, 180, 960, 490], fill=(232, 236, 232, 255), outline=(92, 102, 114, 255), width=8)
        for kx in range(420, 920, 80):
            d.rectangle([kx, 220, kx + 54, 274], outline=SZMARAGD + (160,), width=3)
        # rama drzwi po prawej
        d.rectangle([1260, 230, 1480, 740], fill=(38, 44, 54, 255), outline=(146, 154, 166, 255), width=10)
        d.rectangle([0, 740, BG_W, BG_H], fill=(42, 48, 58, 255))

    elif nazwa in ("tokio96", "tokio96_swit"):
        swit = nazwa == "tokio96_swit"
        im = _papier_tlo(BG_W, BG_H, (66, 56, 48), seed=510)
        d = ImageDraw.Draw(im, "RGBA")
        # japońskie ekrany shoji po bokach
        for sx in (140, 1320):
            d.rectangle([sx, 140, sx + 300, 740], fill=(232, 224, 206, 255), outline=(58, 40, 28, 255), width=8)
            for gx in range(sx + 75, sx + 300, 75):
                d.line([(gx, 140), (gx, 740)], fill=(96, 72, 52, 255), width=4)
            for gy in range(220, 740, 85):
                d.line([(sx, gy), (sx + 300, gy)], fill=(96, 72, 52, 255), width=4)
        # wielkie okno na panoramę Tokio
        sky_c = (94, 128, 172, 255) if swit else (14, 20, 38, 255)
        d.rectangle([480, 150, 1280, 560], fill=sky_c, outline=(58, 40, 28, 255), width=12)
        # sylwetki wieżowców Tokio
        for wx, wh in [(520, 240), (620, 310), (740, 270), (860, 340), (990, 280), (1110, 320), (1200, 230)]:
            d.rectangle([wx, 560 - wh, wx + 84, 560], fill=(24, 30, 48, 255))
            for wy in range(560 - wh + 20, 540, 26):
                for ww in range(wx + 12, wx + 72, 20):
                    d.rectangle([ww, wy, ww + 10, wy + 12], fill=(246, 214, 124, 190 if not swit else 90))
        d.rectangle([0, 740, BG_W, BG_H], fill=(168, 154, 112, 255))  # tatami!
        for tx in range(0, BG_W, 240):
            d.line([(tx, 740), (tx, BG_H)], fill=(68, 60, 42, 255), width=6)

    elif nazwa == "nasdaq99":
        im = _papier_tlo(BG_W, BG_H, (28, 34, 64), seed=511)
        d = ImageDraw.Draw(im, "RGBA")
        # neonowa arena targów 3D / parkiet Nasdaq (widoczny baner poniżej górnego marginesu y=130)
        d.rectangle([280, 175, BG_W - 280, 275], fill=(12, 18, 30, 255), outline=NEON_ZIEL + (255,), width=6)
        _txt(im, BG_W // 2, 225, "NASDAQ · NVDA $12 · 3D ARENA · 1999", sz=36, fill=NEON_ZIEL)
        # dwie kolorowe strefy (zielona NVIDII po lewej, purpurowa 3dfx po prawej)
        ov = Image.new("RGBA", (BG_W, BG_H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.polygon([(360, 275), (540, 275), (740, 740), (160, 740)], fill=(70, 185, 100, 56))
        od.polygon([(1220, 275), (1400, 275), (1600, 740), (1020, 740)], fill=(156, 72, 196, 64))
        im = Image.alpha_composite(im, ov)
        d = ImageDraw.Draw(im, "RGBA")
        d.rectangle([0, 740, BG_W, BG_H], fill=(34, 38, 60, 255))

    elif nazwa == "stanford04":
        im = _papier_tlo(BG_W, BG_H, (86, 74, 62), seed=512)
        d = ImageDraw.Draw(im, "RGBA")
        # ciepła kalifornijska sala na Stanfordzie + wielka zielona tablica kredowa
        d.rectangle([380, 160, 1380, 570], fill=(32, 64, 52, 255), outline=(126, 86, 52, 255), width=14)
        _txt(im, 880, 235, "BROOK GPU · STANFORD 2004", sz=32, fill=(238, 244, 232))
        for eq_y, eq in [(310, "stream float4 A -> kernel(pixel)"), (370, "f(x, y) = GPU_parallel(matrix)"), (430, "128 cores >> 1 CPU")]:
            _txt(im, 880, eq_y, eq, sz=24, fill=(214, 232, 218))
        d.rectangle([0, 740, BG_W, BG_H], fill=(96, 72, 50, 255))

    elif nazwa == "detal_cuda":
        im = _papier_tlo(BG_W, BG_H, (12, 22, 34), seed=513)
        d = ImageDraw.Draw(im, "RGBA")
        # złote i szmaragdowe ścieżki obwodów drukowanych na ciemnym tle
        for yy in range(180, 820, 90):
            d.line([(100, yy), (520, yy), (600, yy + 40), (1160, yy + 40), (1240, yy), (1660, yy)],
                   fill=(42, 92, 72, 180), width=4)
            d.ellipse([514, yy - 6, 526, yy + 6], fill=ZLOTO + (220,))
            d.ellipse([1234, yy - 6, 1246, yy + 6], fill=ZLOTO + (220,))

    elif nazwa == "openai16":
        im = _papier_tlo(BG_W, BG_H, (218, 214, 206), seed=514)
        d = ImageDraw.Draw(im, "RGBA")
        # jasny loft w San Francisco: ceglane pilastry i wielkie okna dzienne
        for wx in (420, 960):
            d.rectangle([wx, 140, wx + 420, 540], fill=(176, 212, 236, 255), outline=(64, 68, 76, 255), width=10)
            d.line([(wx + 210, 140), (wx + 210, 540)], fill=(64, 68, 76, 255), width=6)
            d.line([(wx, 340), (wx + 420, 340)], fill=(64, 68, 76, 255), width=6)
        # drzwi wejściowe po lewej (z nich wchodzi Jensen z DGX-1!)
        d.rectangle([200, 230, 370, 740], fill=(96, 102, 112, 255), outline=(54, 58, 66, 255), width=8)
        d.rectangle([0, 740, BG_W, BG_H], fill=(166, 162, 156, 255))

    elif nazwa == "tatuaz17":
        im = _papier_tlo(BG_W, BG_H, (112, 58, 86), seed=515, grad=0.10)
        d = ImageDraw.Draw(im, "RGBA")
        # neonowy salon tatuażu 2017 — ciepła burgundowa ściana i oprawione wzory
        d.rounded_rectangle([520, 180, 1240, 295], radius=18, fill=(28, 16, 36, 245), outline=(244, 96, 166, 255), width=7)
        _txt(im, 880, 238, "TATTOO · NVDA $100", sz=38, fill=(255, 208, 232), stroke=2)
        for fx in (320, 470, 1260, 1410):
            d.rectangle([fx, 320, fx + 110, 470], fill=(242, 234, 216, 255), outline=(44, 28, 48, 255), width=5)
            d.ellipse([fx + 28, 360, fx + 82, 426], outline=SZMARAGD + (255,), width=6)
        d.rectangle([0, 740, BG_W, BG_H], fill=(74, 52, 66, 255))

    im.putalpha(255)
    return Sprite(im, f"nv-dek-{nazwa}", rim=0, clean=False, crop=False)
