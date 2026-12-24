"""Zestaw lalek i narzędzi papieru filmu o Brasie i przewodniku Michelin (teatr papierowy 2.5D, wszystko rysowane kodem).

Lalki: profil 3/4 z wyciętym nosem, oczy-kreski bez białek, gniecione tkaniny z poszarpanym brzegiem. Rig (tułów, głowa w wariantach
miny, ręka z łokciem, kapelusz osobno) jest wspólny z filmami pracowni; stroje, kapelusze i postacie są tego filmu.
Twarze są zmyślone: żadna lalka nie jest portretem (KARTA → granice filmu).
"""
import math
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import zestaw as Z0  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401
from zestaw import (FONT_PL, PL_IDX, S, ell, glue, glyphs, hang, over,  # noqa: E402,F401
                    paper as z0_paper, piece, poly, prop, rough_mask, stage_floor, tag)

P = Z0.P
Z0.tr = lambda txt: txt
FONT = str(HERE.parents[1] / "pilot/fonts/Montserrat.ttf")
assert Path(FONT).exists(), f"brak fontu {FONT}"

# barwy filmu: ochra i szałwia płaskowyżu, stal i miedź kuchni, kreda i butelkowa zieleń 1900 r., bordo sal
OCHRA = (224, 164, 88)
SZALWIA = (143, 160, 138)
BUTELKA = (44, 74, 60)
KREDA = (233, 226, 204)
MIEDZ = (176, 104, 56)
STAL = (112, 118, 126)
BORDO = (122, 38, 48)
KREM = (242, 234, 214)
BIEL = (244, 241, 232)
GRANAT = (44, 48, 62)  # ciemny tusz napisów
CZERWIEN = (178, 60, 44)
ZLOTO = (217, 164, 65)
SKORA = (238, 206, 172)
TUSZ = (40, 28, 24)

def _shade(c, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in c)


def rect(x, y, w, h):
    """Prostokąt (x, y, szerokość, wysokość) do wycinania części lalek, mebli i dekoracji."""
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])


def rbox(x0, y0, x1, y1):
    """Prostokąt (x0, y0, x1, y1) w układzie pudełkowym."""
    return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def _band(p0, p1, wd):
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L * wd / 2, (x1 - x0) / L * wd / 2
    return poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])


def _kolka(pts, r):
    return lambda d, s: [d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255) for x, y in pts]


@lru_cache(None)
def _font(sz, weight=800):
    f = ImageFont.truetype(FONT, int(sz))  # bez cichego zastępstwa: brak fontu = błąd, nie prostokąty (16.12.2026)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def _txt(im, x, y, txt, sz=24, fill=KREM, anchor="mm", stroke=0, sfill=(20, 22, 28), serif=False):
    d = ImageDraw.Draw(im)
    if serif:
        try:
            f = ImageFont.truetype(FONT_PL, int(sz), index=PL_IDX)
        except Exception:
            f = _font(sz)
    else:
        f = _font(sz)
    kw = dict(anchor=anchor, fill=fill)
    if stroke:
        kw.update(stroke_width=stroke, stroke_fill=sfill)
    d.text((x, y), txt, font=f, **kw)


def _tekst_p(txt, size, xy, kolor=TUSZ, anchor="mm"):
    """Napis z papieru w czcionce szeryfowej kanału (Baskerville) wycinany w stack()."""
    fn = glyphs(txt, size, FONT_PL, PL_IDX, xy, anchor)
    fn._nv_tekst = ("p", txt, size, xy, anchor, kolor)
    return (fn, kolor, dict(kind="gladki", rough=0.4))


def _tekst_m(txt, size, xy, kolor=TUSZ, anchor="mm"):
    """Techniczny napis z papieru (Montserrat Bold) wycinany w stack() dla chipów/sprzętu."""
    def fn(d, s):
        f = _font(size * s, weight=800)
        d.text((xy[0] * s, xy[1] * s), txt, font=f, fill=255, anchor=anchor)
    fn._nv_tekst = ("m", txt, size, xy, anchor, kolor)
    return (fn, kolor, dict(kind="gladki", rough=0.35))


def paper(w, h, color, seed=0, contrast=0.75, kind="gladki"):
    return z0_paper(Image.new("L", (int(w), int(h)), 255), color, kind=kind, seed=seed, contrast=contrast)


def glow(color=(255, 214, 150), r=256):
    return Z0.glow(r=int(r), color=tuple(color))


def stack(w, h, parts, seed=0):
    return Z0.stack(w, h, parts, seed=seed)


# ─── LALKI ───
FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)
OCZY = ((137, 124), (171, 122))

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(64, 48, 36), fryzura="krotkie", stroj="koszula", gora=(120, 118, 104), dol=(62, 60, 62),
            koszula=(238, 234, 222), krawat=None, fartuch=None, fartuch_pas=None, chusta=None, rekaw=None, mankiet=None, dlon=None, okulary=False,
            broda=False, wasy=False, bokobrody=False, buty=(46, 36, 30), kolnierzyk=(244, 240, 230), pas=None, lancuch=False, guziki=None,
            okulary_kolor=(36, 30, 28), kapelusz=None, kapelusz_kol=(60, 52, 48), wstazka=(40, 34, 32), bez_twarzy=False, szer=1.0, nogi=0,
            siwe=False, torba=False, ziarno="")

# Sąsiadujące postacie różnią się co najmniej dwiema cechami sylwetki (Wytyczne 1.20: „identyczne klony”).
_BLUZA = dict(stroj="bluza", gora=BIEL, koszula=BIEL, rekaw=BIEL, guziki=(120, 92, 66), dol=(74, 74, 78))
LALKI = {
    # ── bohater i jego kuchnia ──
    "bras": dict(_BLUZA, wlosy=(58, 44, 36), broda=True, chusta=OCHRA, fartuch=(126, 148, 122), kapelusz="czapka", kapelusz_kol=BIEL, szer=1.0,
                 ziarno="bras"),
    "ojciec": dict(_BLUZA, wlosy=(206, 202, 194), okulary=True, siwe=True, chusta=(92, 122, 74), fartuch=(70, 78, 92), fartuch_pas=(226, 222, 208),
                   szer=1.06, ziarno="ojciec"),
    "kelner": dict(wlosy=(40, 34, 32), fryzura="zaczesane", stroj="kamizelka", gora=(46, 42, 46), koszula=(242, 240, 232), krawat="muszka",
                   fartuch=(240, 238, 230), dol=(44, 42, 46), rekaw=(242, 240, 232), szer=0.92, ziarno="kelner"),
    "kucharz_bistro": dict(_BLUZA, wlosy=(116, 70, 40), wasy=True, chusta=(158, 58, 52), fartuch=(236, 232, 220), kapelusz="czapka",
                           kapelusz_kol=(238, 234, 222), szer=1.16, ziarno="bistro"),
    # ── bracia i ich świat, 1900–1926 ──
    "andre": dict(wlosy=(66, 46, 34), wasy=True, stroj="tuzurek", gora=BUTELKA, dol=(66, 64, 60), krawat=(158, 62, 52), rekaw=BUTELKA,
                  kapelusz="melonik", kapelusz_kol=(48, 44, 42), szer=0.96, ziarno="andre"),
    "edouard": dict(wlosy=(150, 98, 54), bokobrody=True, stroj="kamizelka", gora=(196, 164, 112), koszula=(240, 236, 224), krawat=(74, 96, 84),
                    dol=(92, 78, 62), rekaw=(240, 236, 224), szer=1.08, ziarno="edouard"),
    "mechanik": dict(wlosy=(48, 40, 36), wasy=True, stroj="ogrodniczki", gora=(88, 106, 118), koszula=(206, 178, 138), dol=(88, 106, 118),
                     rekaw=(206, 178, 138), kapelusz="kaszkiet", kapelusz_kol=(98, 82, 62), szer=1.12, ziarno="mechanik"),
    "kierowca": dict(wlosy=(86, 60, 42), wasy=True, stroj="plaszcz", gora=(204, 176, 128), dol=(96, 84, 70), rekaw=(204, 176, 128),
                     dlon=(110, 68, 42), kapelusz="gogle", kapelusz_kol=(122, 86, 56), szer=1.04, ziarno="kierowca"),
    "pasazerka": dict(kobieta=True, wlosy=(142, 84, 48), fryzura="fala", stroj="sukienka", gora=(168, 88, 72), dol=(140, 70, 60), rekaw=(168, 88, 72),
                      kapelusz="slomkowy", kapelusz_kol=(230, 208, 150), wstazka=(74, 110, 104), szer=0.92, ziarno="pasazerka"),
    "sprzedawca1": dict(wlosy=(40, 32, 30), wasy=True, stroj="garnitur", gora=(168, 70, 52), dol=(120, 54, 44), krawat="muszka", rekaw=(168, 70, 52),
                        kapelusz="cylinder", kapelusz_kol=(52, 44, 44), szer=1.02, ziarno="spr1"),
    "sprzedawca2": dict(wlosy=(178, 120, 62), bokobrody=True, wasy=True, stroj="kamizelka", gora=(74, 112, 104), koszula=(238, 230, 208), krawat=(214, 160, 60),
                        rekaw=(238, 230, 208), kapelusz="slomkowy", kapelusz_kol=(232, 212, 156), wstazka=(158, 58, 50), szer=1.14, ziarno="spr2"),
    "sprzedawca3": dict(wlosy=(196, 190, 182), fryzura="lysy", broda=True, siwe=True, okulary=True, stroj="garnitur", gora=(92, 84, 116), dol=(74, 68, 92),
                        krawat=(224, 206, 150), rekaw=(92, 84, 116), szer=0.94, ziarno="spr3"),
    "karczmarz": dict(wlosy=(160, 132, 96), fryzura="lysy", bokobrody=True, stroj="koszula", gora=(150, 164, 176), koszula=(150, 164, 176),
                      rekaw=(150, 164, 176), fartuch=(234, 226, 206), szer=1.18, ziarno="karczmarz"),
    "szlafrok1": dict(_BLUZA, wlosy=(92, 62, 40), wasy=True, gora=(150, 74, 82), rekaw=(150, 74, 82), kapelusz="szlafmyca", kapelusz_kol=(236, 226, 200),
                      szer=1.1, ziarno="szl1"),
    "szlafrok2": dict(kobieta=True, wlosy=(174, 122, 70), fryzura="fala", stroj="sukienka", gora=(120, 146, 150), dol=(120, 146, 150), rekaw=(120, 146, 150),
                      szer=0.94, ziarno="szl2"),
    # ── gość bez twarzy ──
    "inspektor": dict(bez_twarzy=True, skora=(96, 82, 76), wlosy=(66, 58, 56), fryzura="krotkie", stroj="plaszcz", gora=(134, 130, 122), dol=(72, 70, 70),
                      rekaw=(134, 130, 122), dlon=(110, 72, 48), kapelusz="kapelusz", kapelusz_kol=(98, 90, 84), szer=1.0, ziarno="inspektor"),
    # ── sala ──
    "gosc_broda": dict(wlosy=(70, 50, 38), broda=True, stroj="garnitur", gora=(92, 106, 82), dol=(70, 78, 64), krawat=(212, 160, 70), rekaw=(92, 106, 82),
                       szer=1.16, ziarno="g1"),
    "gosc_ruda": dict(kobieta=True, wlosy=(168, 80, 46), fryzura="fala", stroj="sukienka", gora=(66, 104, 104), dol=(54, 88, 90), rekaw=(66, 104, 104),
                      szer=0.92, ziarno="g2"),
    "gosc_dama": dict(kobieta=True, wlosy=(212, 208, 200), fryzura="kok", siwe=True, okulary=True, stroj="sukienka", gora=(150, 122, 152), dol=(124, 100, 128),
                      rekaw=(150, 122, 152), szer=1.02, ziarno="g3"),
    "gosc_mlody": dict(skora=(168, 118, 82), wlosy=(34, 28, 28), fryzura="krecone", stroj="koszula", gora=(214, 164, 70), koszula=(214, 164, 70),
                       rekaw=(214, 164, 70), szer=0.94, ziarno="g4"),
    "gosc_chudy": dict(wlosy=(98, 84, 70), fryzura="zaczesane", wasy=True, stroj="garnitur", gora=(120, 116, 122), dol=(92, 90, 96), krawat=(158, 62, 60),
                       rekaw=(120, 116, 122), szer=0.86, ziarno="g5"),
    "gosc_pani": dict(kobieta=True, skora=(132, 88, 62), wlosy=(30, 26, 28), fryzura="kok", stroj="sukienka", gora=(196, 92, 66), dol=(168, 76, 56),
                      rekaw=(196, 92, 66), szer=0.96, ziarno="g6"),
    # ── biura przewodnika ──
    "gosc_melonik": dict(wlosy=(58, 46, 40), wasy=True, stroj="garnitur", gora=(74, 70, 84), dol=(62, 58, 70), krawat=(196, 150, 80), rekaw=(74, 70, 84), kapelusz="melonik", kapelusz_kol=(52, 46, 50),
                         szer=1.08, ziarno="gm1"),
    "gosc_kapelusz": dict(wlosy=(150, 142, 134), broda=True, siwe=True, okulary=True, stroj="garnitur", gora=(136, 112, 84), dol=(108, 90, 70), krawat=(92, 118, 104), rekaw=(136, 112, 84),
                          kapelusz="kapelusz", kapelusz_kol=(120, 92, 66), szer=1.0, ziarno="gk2"),
    "gosc_beret": dict(kobieta=True, wlosy=(44, 34, 32), fryzura="fala", stroj="sukienka", gora=(204, 168, 98), dol=(170, 138, 80), rekaw=(204, 168, 98), kapelusz="beret", kapelusz_kol=(150, 50, 56),
                       szer=0.94, ziarno="gb3"),
    "gosc_slomka": dict(skora=(150, 104, 72), wlosy=(30, 26, 26), stroj="koszula", gora=(222, 216, 200), koszula=(222, 216, 200), rekaw=(222, 216, 200), krawat=(84, 120, 146), kapelusz="slomkowy",
                        kapelusz_kol=(226, 196, 128), szer=1.03, ziarno="gs4"),
    "urzednik": dict(wlosy=(132, 104, 72), fryzura="lysy", okulary=True, stroj="kamizelka", gora=(79, 118, 128), koszula=(240, 238, 230), krawat=(200, 138, 58),
                     rekaw=(240, 238, 230), szer=0.98, ziarno="urzednik"),
    "listonosz": dict(wlosy=(150, 110, 66), wasy=True, stroj="kurtka", gora=(72, 88, 122), dol=(58, 66, 88), krawat=(226, 186, 84), rekaw=(72, 88, 122),
                      kapelusz="kepi", kapelusz_kol=(62, 76, 108), wstazka=(226, 186, 84), szer=1.02, ziarno="listonosz"),
    "majster": dict(wlosy=(66, 52, 44), broda=True, stroj="ogrodniczki", gora=(190, 130, 62), koszula=(228, 220, 200), dol=(190, 130, 62), rekaw=(228, 220, 200),
                    kapelusz="kaszkiet", kapelusz_kol=(118, 96, 72), szer=1.12, ziarno="majster"),
    "dyrektor": dict(wlosy=(52, 42, 38), fryzura="krotkie", stroj="garnitur", gora=(58, 92, 94), dol=(48, 74, 78), koszula=(240, 238, 230), krawat=None,
                     rekaw=(58, 92, 94), szer=1.0, ziarno="dyrektor"),
    "dyrektor_mlody": dict(wlosy=(52, 42, 38), fryzura="krotkie", stroj="koszula", gora=(226, 224, 214), koszula=(226, 224, 214), krawat=(178, 96, 60),
                           rekaw=(226, 224, 214), szer=0.94, ziarno="dyrektor"),
    "ksiegowy": dict(wlosy=(120, 112, 104), fryzura="lysy", okulary=True, wasy=True, stroj="kamizelka", gora=(108, 90, 66), koszula=(232, 228, 214),
                     krawat=(64, 98, 76), rekaw=(232, 228, 214), mankiet=(48, 46, 50), kapelusz="daszek", kapelusz_kol=(66, 128, 88), szer=0.96, ziarno="ksiegowy"),
    "konsultant1": dict(wlosy=(44, 36, 34), fryzura="zaczesane", stroj="garnitur", gora=(92, 96, 104), dol=(74, 78, 86), krawat=(150, 60, 56),
                        rekaw=(92, 96, 104), szer=0.9, ziarno="kon1"),
    "konsultant2": dict(kobieta=True, wlosy=(196, 156, 96), fryzura="kok", okulary=True, stroj="sukienka", gora=(112, 84, 104), dol=(84, 66, 84),
                        rekaw=(112, 84, 104), szer=0.98, ziarno="kon2"),
    "kierownik": dict(wlosy=(78, 62, 50), wasy=True, stroj="kurtka", gora=(108, 124, 122), dol=(78, 86, 90), koszula=(230, 226, 214), rekaw=(108, 124, 122),
                      kapelusz="kask", kapelusz_kol=(226, 185, 59), szer=1.1, ziarno="kierownik"),
    # ── Alzacja ──
    "alz_dziadek": dict(wlosy=(214, 210, 202), wasy=True, siwe=True, stroj="garnitur", gora=(94, 80, 72), dol=(74, 66, 62), krawat=(120, 124, 116),
                        rekaw=(94, 80, 72), kapelusz="kaszkiet", kapelusz_kol=(84, 76, 72), szer=1.04, ziarno="alz1"),
    "alz_matka": dict(kobieta=True, wlosy=(150, 134, 122), fryzura="kok", siwe=True, stroj="sukienka", gora=(112, 122, 124), dol=(96, 106, 110),
                      rekaw=(112, 122, 124), szer=1.02, ziarno="alz2"),
    "alz_syn": dict(_BLUZA, wlosy=(74, 60, 50), chusta=(120, 134, 130), fartuch=(94, 100, 102), szer=0.98, ziarno="alz3"),
    "alz_corka": dict(kobieta=True, wlosy=(122, 88, 60), fryzura="fala", stroj="sukienka", gora=(150, 116, 104), dol=(130, 100, 92), rekaw=(150, 116, 104),
                      szer=0.9, ziarno="alz4"),
    # ── przedmieście ──
    "sasiad1": dict(wlosy=(196, 160, 96), fryzura="krotkie", stroj="koszula", gora=(196, 104, 82), koszula=(196, 104, 82), rekaw=(196, 104, 82),
                    kapelusz="slomkowy", kapelusz_kol=(230, 210, 156), wstazka=(80, 110, 96), szer=1.12, ziarno="sas1"),
    "sasiad2": dict(wlosy=(188, 184, 178), fryzura="lysy", siwe=True, okulary=True, stroj="kamizelka", gora=(120, 142, 112), koszula=(236, 230, 214),
                    rekaw=(236, 230, 214), krawat="muszka", szer=0.92, ziarno="sas2"),
    "sasiadka": dict(kobieta=True, wlosy=(92, 58, 44), fryzura="kok", stroj="sukienka", gora=(224, 178, 92), dol=(200, 150, 74), rekaw=(224, 178, 92),
                     szer=1.02, ziarno="sas3"),
    # ── miasta ──
    "burmistrz": dict(wlosy=(200, 192, 182), wasy=True, siwe=True, stroj="tuzurek", gora=(182, 108, 74), dol=(116, 98, 86), koszula=(244, 240, 228),
                      krawat=(74, 116, 140), rekaw=(182, 108, 74), lancuch=True, kapelusz="cylinder", kapelusz_kol=(82, 66, 62), szer=1.18, ziarno="burmistrz"),
    "straznik": dict(wlosy=(60, 50, 44), wasy=True, stroj="kurtka", gora=(76, 104, 92), dol=(58, 78, 70), krawat=(220, 176, 80), rekaw=(76, 104, 92),
                     kapelusz="kepi", kapelusz_kol=(62, 88, 78), wstazka=(220, 176, 80), szer=1.08, ziarno="straznik"),
    "tx1": dict(wlosy=(70, 52, 40), wasy=True, stroj="garnitur", gora=(156, 96, 62), dol=(104, 74, 56), krawat=(60, 100, 98), rekaw=(156, 96, 62),
                kapelusz="stetson", kapelusz_kol=(232, 216, 178), szer=1.14, ziarno="tx1"),
    "tx2": dict(kobieta=True, skora=(196, 146, 108), wlosy=(46, 34, 32), fryzura="fala", stroj="sukienka", gora=(95, 150, 142), dol=(84, 104, 128),
                rekaw=(95, 150, 142), kapelusz="stetson", kapelusz_kol=(150, 104, 66), szer=0.94, ziarno="tx2"),
    "tx3": dict(skora=(130, 88, 62), wlosy=(38, 32, 32), broda=True, stroj="kamizelka", gora=(122, 62, 52), koszula=(236, 228, 206), rekaw=(236, 228, 206),
                kapelusz="stetson", kapelusz_kol=(86, 70, 62), szer=1.02, ziarno="tx3"),
    "tx4": dict(kobieta=True, wlosy=(212, 206, 196), fryzura="kok", siwe=True, okulary=True, stroj="sukienka", gora=(206, 152, 76), dol=(150, 92, 66),
                rekaw=(206, 152, 76), kapelusz="stetson", kapelusz_kol=(238, 232, 216), szer=1.06, ziarno="tx4"),
    "tx5": dict(wlosy=(172, 110, 56), fryzura="zaczesane", stroj="koszula", gora=(112, 128, 152), koszula=(112, 128, 152), krawat=(178, 72, 52),
                rekaw=(112, 128, 152), kapelusz="stetson", kapelusz_kol=(172, 134, 88), szer=0.9, ziarno="tx5"),
    "muzyk1": dict(wlosy=(80, 58, 44), wasy=True, stroj="kurtka", gora=(168, 64, 56), dol=(74, 74, 82), krawat=None, rekaw=(168, 64, 56), kapelusz="kepi",
                   kapelusz_kol=(150, 54, 48), wstazka=(230, 190, 90), szer=1.16, ziarno="muz1"),
    "muzyk2": dict(kobieta=True, skora=(150, 104, 74), wlosy=(36, 30, 30), fryzura="fala", stroj="koszula", gora=(168, 64, 56), koszula=(168, 64, 56),
                   dol=(74, 74, 82), rekaw=(168, 64, 56), kapelusz="kepi", kapelusz_kol=(150, 54, 48), wstazka=(230, 190, 90), szer=0.92, ziarno="muz2"),
    "turysta": dict(wlosy=(184, 132, 78), fryzura="krecone", okulary=True, stroj="koszula", gora=(236, 184, 104), koszula=(236, 184, 104), rekaw=(236, 184, 104),
                    dol=(150, 136, 108), torba=True, szer=1.08, ziarno="tur1"),
    "turystka": dict(kobieta=True, wlosy=(60, 44, 40), fryzura="kok", stroj="sukienka", gora=(108, 152, 160), dol=(226, 214, 186), rekaw=(108, 152, 160),
                     kapelusz="slomkowy", kapelusz_kol=(236, 220, 172), wstazka=(196, 96, 70), szer=0.92, ziarno="tur2"),
    "turysta2": dict(skora=(204, 156, 116), wlosy=(40, 34, 32), stroj="koszula", gora=(150, 168, 120), koszula=(150, 168, 120), rekaw=(150, 168, 120),
                     dol=(110, 104, 92), torba=True, kapelusz="kaszkiet", kapelusz_kol=(196, 176, 134), szer=0.98, ziarno="tur3"),
    "kartograf": dict(wlosy=(176, 168, 158), broda=True, siwe=True, okulary=True, stroj="koszula", gora=(116, 132, 128), koszula=(116, 132, 128),
                      rekaw=(116, 132, 128), fartuch=(150, 112, 76), kapelusz="beret", kapelusz_kol=(92, 74, 66), szer=1.02, ziarno="kartograf"),
}
LALKI["bras_zima"] = dict(LALKI["bras"], stroj="plaszcz", gora=(132, 100, 72), rekaw=(132, 100, 72), fartuch=None)

def spec(key):
    s = dict(BAZA)
    s.update(LALKI[key])
    return s


def _wlosy_tyl(s, parts):
    h, fr = s["wlosy"], s["fryzura"]
    if fr == "fala":
        parts.append((poly([(106, 110), (198, 108), (204, 174), (186, 198), (118, 198), (100, 170)]), h, dict(edge=2)))
    elif fr == "krecone":
        parts.append((_kolka([(104, 128), (106, 154), (196, 148), (194, 124)], 18), h, dict(edge=2)))
    elif fr == "kok":
        parts.append((ell(108, 96, 22, 22), h, dict(edge=2)))
        parts.append((poly([(108, 100), (140, 76), (150, 150), (112, 158)]), h, dict(edge=1)))


def _wlosy_przod(s, parts):
    h, fr = s["wlosy"], s["fryzura"]
    if fr == "zaczesane":
        parts.append((poly([(112, 122), (112, 90), (130, 70), (166, 62), (192, 74), (198, 98), (190, 106), (170, 90),
                            (146, 92), (124, 106)]), h, dict(kind="gladki", contrast=0.75, edge=2)))
    elif fr == "krecone":
        parts.append((_kolka([(114, 100), (126, 80), (146, 72), (168, 72), (186, 84), (194, 102), (112, 120)], 17), h, dict(edge=2)))
    elif fr == "lysy":  # łysina z wianuszkiem włosów nad uchem
        parts.append((poly([(110, 146), (108, 112), (118, 98), (130, 104), (126, 126), (122, 148)]), h, dict(edge=2)))
    elif fr == "kok":
        parts.append((poly([(110, 124), (112, 90), (132, 72), (162, 66), (188, 78), (196, 100), (176, 92), (150, 88), (126, 104)]), h, dict(edge=2)))
    elif fr == "fala":
        parts.append((poly([(110, 124), (112, 90), (134, 72), (162, 66), (188, 78), (198, 104), (192, 116), (176, 96),
                            (150, 92), (124, 106)]), h, dict(edge=2)))
    else:
        parts.append((poly([(112, 120), (114, 90), (132, 74), (160, 68), (184, 78), (194, 100), (192, 112), (178, 98),
                            (150, 92), (126, 104)]), h, dict(edge=2)))


def _kapelusz(s, parts):
    """Nakrycie głowy: zawsze ostatnie kawałki arkusza (układ odejmuje je, kiedy kapelusz jest osobno: w dłoni, na wieszaku)."""
    k, c, w = s["kapelusz"], s["kapelusz_kol"], s["wstazka"]
    cd = _shade(c, 0.86)
    if k == "czapka":  # czapka kucharska: wysoka, z fałdami
        parts += [(_kolka([(124, 44), (144, 30), (168, 28), (190, 42), (150, 48), (174, 50)], 21), c, dict(edge=2)),
                  (poly([(118, 52), (196, 48), (192, 92), (120, 96)]), c, dict(edge=1, shade=0.12)),
                  (_band((138, 52), (139, 84), 2.5), cd), (_band((157, 50), (157, 82), 2.5), cd), (_band((176, 50), (175, 82), 2.5), cd),
                  (poly([(112, 84), (196, 78), (197, 98), (112, 106)]), _shade(c, 0.96), dict(edge=1))]
    elif k == "melonik":
        parts += [(poly([(116, 92), (118, 58), (134, 40), (158, 36), (180, 44), (192, 62), (194, 88)]), c, dict(edge=1)),
                  (poly([(115, 82), (195, 78), (195, 92), (115, 96)]), w), (poly([(96, 94), (110, 88), (198, 84), (214, 86), (208, 96), (108, 104)]), cd, dict(edge=1))]
    elif k == "kapelusz":
        parts += [(poly([(114, 92), (118, 54), (134, 38), (150, 46), (166, 36), (186, 48), (194, 88)]), c, dict(edge=1)),
                  (poly([(114, 78), (193, 74), (195, 90), (114, 95)]), w),
                  (poly([(86, 104), (108, 90), (198, 84), (226, 96), (214, 104), (150, 104), (104, 112)]), cd, dict(edge=1))]
    elif k == "cylinder":
        parts += [(poly([(120, 92), (112, 10), (200, 6), (190, 88)]), c, dict(edge=1, shade=0.16)), (poly([(119, 76), (191, 72), (190, 90), (120, 94)]), w),
                  (poly([(94, 96), (112, 88), (196, 84), (218, 88), (208, 98), (108, 105)]), cd, dict(edge=1))]
    elif k == "stetson":
        parts += [(poly([(112, 88), (112, 44), (128, 28), (152, 38), (178, 26), (194, 42), (196, 84)]), c, dict(edge=1)),
                  (poly([(112, 74), (196, 70), (196, 86), (112, 90)]), _shade(c, 0.55)),
                  (poly([(62, 78), (92, 94), (150, 92), (206, 86), (244, 66), (236, 92), (196, 106), (150, 108), (104, 110), (74, 100)]), cd, dict(edge=1))]
    elif k in ("kaszkiet", "gogle"):
        parts += [(poly([(108, 100), (110, 72), (132, 56), (168, 54), (194, 68), (200, 88), (168, 92)]), c, dict(edge=1)),
                  (poly([(166, 90), (200, 84), (218, 96), (212, 102), (172, 100)]), cd, dict(edge=1))]
        if k == "gogle":
            parts += [(poly([(110, 84), (196, 74), (197, 82), (111, 93)]), (70, 52, 42)), (ell(150, 80, 13, 11), (190, 160, 96), dict(edge=1)), (ell(178, 77, 13, 11), (190, 160, 96), dict(edge=1)),
                      (ell(150, 80, 8, 7), (120, 150, 150), dict(kind="gladki")), (ell(178, 77, 8, 7), (120, 150, 150), dict(kind="gladki"))]
    elif k == "slomkowy":
        parts += [(poly([(118, 92), (118, 56), (190, 50), (192, 88)]), c, dict(edge=1)), (poly([(118, 72), (192, 67), (192, 86), (118, 91)]), w),
                  (poly([(84, 98), (112, 88), (196, 82), (228, 86), (218, 97), (106, 106)]), cd, dict(edge=1))]
    elif k == "kepi":
        parts += [(poly([(114, 96), (112, 52), (188, 46), (194, 88)]), c, dict(edge=1)), (poly([(114, 78), (193, 73), (194, 84), (114, 89)]), w),
                  (poly([(150, 90), (196, 84), (220, 100), (204, 104), (160, 98)]), _shade(c, 0.5), dict(edge=1))]
    elif k == "beret":
        parts += [(poly([(92, 84), (104, 58), (140, 46), (184, 52), (200, 72), (196, 90), (150, 88), (112, 98)]), c, dict(edge=1)), (_band((146, 50), (150, 38), 4), cd)]
    elif k == "daszek":  # zielony daszek księgowego
        parts += [(poly([(110, 98), (194, 88), (195, 98), (110, 108)]), _shade(c, 0.6)), (poly([(150, 98), (196, 90), (224, 110), (206, 114), (160, 108)]), c, dict(kind="gladki", edge=1))]
    elif k == "kask":
        parts += [(poly([(110, 96), (112, 64), (132, 44), (160, 38), (186, 48), (198, 70), (200, 92)]), c, dict(edge=1)), (poly([(148, 42), (166, 38), (172, 90), (152, 92)]), _shade(c, 1.1)),
                  (poly([(104, 98), (200, 88), (222, 98), (206, 104), (108, 108)]), cd, dict(edge=1))]
    elif k == "szlafmyca":
        parts += [(poly([(112, 100), (112, 66), (140, 40), (120, 12), (86, 34), (96, 42), (118, 34), (170, 48), (196, 70), (196, 92)]), c, dict(edge=2)), (ell(88, 40, 12, 12), _shade(c, 0.8), dict(edge=2)),
                  (poly([(110, 92), (196, 82), (198, 98), (110, 108)]), cd, dict(edge=1))]


def _korpus_img(s, seed_spec=None, twarz=True, skaluj=True):
    """Lalka papierowa: nogi, tułów z gniecionego kartonu, szyja, głowa 3/4 z nosem, kapelusz na końcu.
    twarz=False — sam arkusz bez oczu, brwi, okularów i ust (twarz rysuje _twarz() dla każdej miny)."""
    LN = s["nogi"]
    w, h = FIG_W, FIG_H + LN
    Y = lambda y: y + LN if y >= BIODRO else y
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])
    sk, g, d_, buty, st = s["skora"], s["gora"], s["dol"], s["buty"], s["stroj"]
    parts = []
    _wlosy_tyl(s, parts)
    parts.append((rbox(136, 158, 166, 216), _shade(sk, 0.92)))  # szyja

    if s["kobieta"] and st == "sukienka":
        parts += [
            (PL([(112, 540), (136, 540), (134, 654), (116, 654)]), _shade(sk, 0.94)),
            (PL([(164, 540), (188, 540), (186, 654), (168, 654)]), _shade(sk, 0.88)),
            (PL([(108, 648), (140, 648), (150, 668), (148, 676), (108, 676)]), buty),
            (PL([(162, 648), (194, 648), (204, 668), (202, 676), (162, 676)]), _shade(buty, 0.9)),
            (PL([(92, 330), (208, 330), (228, 566), (72, 566)]), d_, dict(edge=2, shade=0.16)),
            (poly([(98, 204), (202, 204), (208, 336), (92, 336)]), g, dict(edge=2, shade=0.12)),
            (poly([(118, 200), (152, 208), (150, 232), (122, 226)]), s["kolnierzyk"]),
            (poly([(152, 208), (186, 200), (182, 226), (154, 232)]), s["kolnierzyk"]),
            (poly([(92, 326), (208, 326), (210, 342), (90, 342)]), s["pas"] or _shade(d_, 0.8)),
        ]
    else:
        parts += [
            (PL([(90, 404), (152, 404), (148, 654), (100, 654)]), d_, dict(edge=2, shade=0.14)),
            (PL([(150, 404), (210, 404), (206, 654), (156, 654)]), _shade(d_, 0.9), dict(edge=2, shade=0.14)),
            (PL([(92, 648), (146, 648), (166, 664), (162, 676), (92, 676)]), buty),
            (PL([(154, 648), (208, 648), (228, 664), (224, 676), (154, 676)]), _shade(buty, 0.9)),
        ]
        dl = {"garnitur": 452, "kurtka": 440, "bluza": 446, "tuzurek": 556, "plaszcz": 590}.get(st, 420)
        rozk = 8 if st in ("tuzurek", "plaszcz") else 0
        spod = s["koszula"] if st in ("kamizelka", "ogrodniczki") else g
        parts.append((PL([(94, 204), (206, 204), (214, 300), (222 + rozk, dl), (78 - rozk, dl), (86, 300)]) if dl <= BIODRO + 60 else
                      poly([(94, 204), (206, 204), (214, 300), (222 + rozk, Y(dl)), (78 - rozk, Y(dl)), (86, 300)]), spod, dict(edge=2, shade=0.14)))
        if st == "kamizelka":
            parts.append((poly([(104, 214), (196, 214), (204, 420), (96, 420)]), g, dict(edge=2, shade=0.12)))
            parts.append((poly([(130, 206), (174, 206), (152, 268)]), s["koszula"]))
            if s["krawat"] and s["krawat"] != "muszka":
                parts.append((poly([(146, 212), (158, 212), (162, 262), (152, 274), (142, 262)]), s["krawat"], dict(edge=1)))
        elif st == "ogrodniczki":
            parts += [(poly([(104, 262), (198, 262), (206, 424), (94, 424)]), g, dict(edge=2, shade=0.12)), (_band((108, 206), (114, 270), 14), g), (_band((192, 206), (188, 270), 14), g),
                      (poly([(126, 292), (176, 292), (174, 336), (128, 336)]), _shade(g, 0.86), dict(edge=1)), (ell(116, 270, 5, 5), ZLOTO), (ell(187, 270, 5, 5), ZLOTO)]
        elif st in ("garnitur", "kurtka", "tuzurek"):
            parts.append((poly([(126, 204), (176, 204), (152, 268)]), s["koszula"]))
            if s["krawat"] and s["krawat"] != "muszka":
                parts.append((poly([(146, 212), (158, 212), (162, 290), (152, 304), (142, 290)]), s["krawat"], dict(edge=1)))
            kl = _shade(g, 0.84)
            parts += [(poly([(118, 204), (138, 204), (152, 274), (138, 306), (112, 254)]), kl, dict(edge=1)),
                      (poly([(164, 204), (186, 204), (190, 254), (164, 306), (152, 274)]), kl, dict(edge=1))]
        elif st == "plaszcz":  # prochowiec: postawiony kołnierz, dwa rzędy guzików, pasek
            kl = _shade(g, 0.86)
            parts += [(_band((152, 240), (152, dl - 14), 3), _shade(g, 0.7)), (poly([(86, 322), (214, 322), (216, 346), (84, 346)]), kl, dict(edge=1)), (rbox(142, 318, 164, 350), _shade(g, 0.62), dict(edge=1)),
                      (poly([(110, 196), (140, 176), (152, 236), (128, 262), (104, 232)]), kl, dict(edge=1)), (poly([(194, 196), (166, 176), (152, 236), (178, 262), (200, 232)]), kl, dict(edge=1))]
        elif st == "bluza":  # bluza kucharska: zakładka i dwa rzędy guzików
            parts += [(poly([(110, 214), (188, 204), (196, 432), (118, 436)]), _shade(g, 0.97), dict(edge=1, shade=0.06)),
                      (poly([(118, 196), (152, 206), (150, 226), (116, 216)]), g, dict(edge=1)), (poly([(152, 206), (186, 196), (188, 216), (154, 226)]), g, dict(edge=1))]
        elif st == "koszula" and s["krawat"] and s["krawat"] != "muszka":
            parts.append((poly([(146, 212), (158, 212), (162, 310), (152, 324), (142, 310)]), s["krawat"], dict(edge=1)))
        elif st == "koszula":
            parts += [(poly([(120, 200), (152, 208), (148, 230), (122, 222)]), _shade(g, 1.08)), (poly([(152, 208), (184, 200), (182, 222), (156, 230)]), _shade(g, 1.08))]
        if s["krawat"] == "muszka":
            parts.append((poly([(134, 212), (152, 220), (170, 212), (170, 234), (152, 226), (134, 234)]), (40, 36, 40), dict(edge=1)))
    if s["fartuch"]:
        f = s["fartuch"]
        parts.append((PL([(94, 352), (206, 352), (218, 588), (82, 588)]), f, dict(edge=2, shade=0.12)))
        if s["fartuch_pas"]:
            parts += [(PL([(x, 356), (x + 5, 356), (x + 5 + (x - 150) * 0.16, 584), (x + (x - 150) * 0.16, 584)]), s["fartuch_pas"]) for x in range(106, 200, 20)]
        parts += [(poly([(88, 344), (212, 344), (214, 362), (86, 362)]), _shade(f, 0.86), dict(edge=1)), (PL([(120, 420), (178, 420), (174, 476), (124, 476)]), _shade(f, 0.92), dict(edge=1))]
    if s["chusta"]:
        parts += [(poly([(124, 192), (178, 190), (182, 212), (120, 214)]), s["chusta"], dict(edge=1)), (poly([(146, 208), (162, 206), (172, 250), (154, 240), (140, 252)]), _shade(s["chusta"], 0.9), dict(edge=1))]
    if s["lancuch"]:
        parts += [(_band((112, 214), (150, 316), 9), ZLOTO, dict(edge=1)), (_band((190, 214), (154, 316), 9), ZLOTO, dict(edge=1)), (ell(152, 322, 17, 17), ZLOTO, dict(edge=2)), (ell(152, 322, 9, 9), _shade(ZLOTO, 0.7))]
    if s["torba"]:  # pasek torby na aparat na ukos
        parts += [(_band((112, 210), (198, 396), 9), (112, 78, 52), dict(edge=1)), (PL([(176, 384), (232, 380), (236, 436), (180, 440)]), (128, 90, 60), dict(edge=2))]

    # głowa 3/4: ucho, owal twarzy i wycięty papierowy nos
    parts += [(ell(118, 132, 9, 13), _shade(sk, 0.95)), (ell(152, 128, 38, 48), sk, dict(kind="gladki", contrast=0.6, edge=2)),
              (poly([(184, 112), (200, 138), (186, 146)]), sk, dict(kind="gladki", contrast=0.6))]
    _wlosy_przod(s, parts)
    if s["bokobrody"]:
        parts.append((poly([(114, 118), (128, 122), (132, 158), (146, 176), (138, 184), (118, 162)]), s["wlosy"], dict(edge=1)))
    if s["broda"]:
        parts.append((poly([(118, 146), (132, 158), (146, 156), (176, 150), (192, 150), (188, 170), (170, 182), (148, 180), (130, 172)]), s["wlosy"], dict(edge=1)))
    if s["wasy"] or s["broda"]:
        parts.append((poly([(158, 153), (178, 147), (194, 149), (190, 157), (166, 160)] if not s["wasy"] else [(150, 156), (166, 148), (180, 150), (198, 146), (194, 158), (178, 160), (160, 163)]),
                      _shade(s["wlosy"], 0.8)))
    if s["bez_twarzy"]:  # kołnierz zachodzi na policzek, twarz ginie w cieniu ronda
        parts.append((poly([(108, 206), (118, 158), (142, 176), (152, 214)]), _shade(g, 0.9), dict(edge=1)))
        parts.append((poly([(196, 206), (194, 164), (168, 178), (152, 214)]), _shade(g, 0.84), dict(edge=1)))
    if s["kapelusz"]:
        _kapelusz(s, parts)

    src = seed_spec or s
    zi = src.get("ziarno") or str(sorted(src.items(), key=str))
    im = stack(w, h, parts, seed=(sum(map(ord, zi)) * 13) % 997 + 17)
    d = ImageDraw.Draw(im)
    if not s["bez_twarzy"]:  # miękki rumieniec papierowy
        blush = Image.new("L", (w, h), 0)
        ImageDraw.Draw(blush).ellipse([160, 136, 184, 152], fill=72 if s["kobieta"] else 38)
        tint = Image.new("RGBA", (w, h), (220, 110, 100, 0))
        tint.putalpha(blush.filter(ImageFilter.GaussianBlur(4)))
        im.alpha_composite(tint)
    if st == "bluza" and not s["chusta"] is False:
        gz = s["guziki"] or _shade(g, 0.6)
        for yy in (250, 286, 322):
            for x0 in (128, 178):
                d.ellipse([x0, yy, x0 + 9, yy + 9], fill=gz + (235,))
    elif st in ("garnitur", "kurtka", "tuzurek", "kamizelka") and not s["kobieta"]:
        for yy in (316, 360, 404):
            d.ellipse([147, yy, 155, yy + 8], fill=_shade(g, 0.55) + (230,))
    elif st == "plaszcz":
        for yy in (276, 368, 430):
            for x0 in (124, 172):
                d.ellipse([x0, yy, x0 + 9, yy + 9], fill=_shade(g, 0.5) + (230,))
    if twarz:
        _twarz(im, s, "neutral")
    if skaluj and s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


MINY = ("neutral", "radosc", "zdziwienie", "zlosc", "strach", "placz")  # strach, placz: ocena 16.12.2026 („oczy i brwi prawie nie grają”)
SZYJA_V = 200  # obrót głowy (skinienia) wokół szyi: punkt (151, SZYJA_V) arkusza korpusu


def _twarz(im, s, mina="neutral", oczy="otwarte", usta=None):
    """Oczy-kreski, brwi, okulary i usta na arkuszu korpusu (Wytyczne 1.37: cztery miny, mrugnięcie, mowa).
    mina: neutral · radosc (oczy-łuki, uśmiech) · zdziwienie (brwi w górę, „O”) · zlosc (brwi w dół, usta w podkówkę);
    oczy: otwarte | zamkniete (mrugnięcie); usta: None (z miny) | "mowi" (otwarte w mowie)."""
    if s.get("bez_twarzy"):
        return im
    d = ImageDraw.Draw(im)
    ink = TUSZ + (235,)
    sk = s["skora"]
    brew = _shade(s["wlosy"], 0.8) + (240,)
    dy_b = {"neutral": 0, "radosc": -3, "zdziwienie": -8, "zlosc": 2, "strach": -6, "placz": -2}[mina]
    for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
        lewe = x0 < 150
        if mina in ("strach", "placz"):  # brwi w „daszek”: wewnętrzne końce wysoko, zewnętrzne nisko (lęk, żal)
            a, b = ((x0 - 2, yy - 6 + dy_b), (x1 + 2, yy - 15 + dy_b)) if lewe else ((x0 - 2, yy - 15 + dy_b), (x1 + 2, yy - 6 + dy_b))
            d.line([a, b], fill=brew, width=5)
        elif mina == "zlosc":  # brwi ściągnięte ku nosowi (wewnętrzny koniec niżej)
            a, b = ((x0 - 2, yy - 13), (x1 + 2, yy - 6)) if lewe else ((x0 - 2, yy - 6), (x1 + 2, yy - 14))
            d.line([a, b], fill=brew, width=5)
        elif mina == "zdziwienie":  # brwi wysoko, w łuk
            d.line([(x0 - 2, yy - 9 + dy_b), ((x0 + x1) / 2, yy - 13 + dy_b), (x1 + 2, yy - 10 + dy_b)], fill=brew, width=4)
        else:
            d.line([(x0 - 2, yy - 9 + dy_b), (x1 + 2, yy - (11 if not lewe else 10) + dy_b)], fill=brew, width=4)
        sx = (x0 + x1) / 2 + 2
        if oczy == "zamkniete":  # powieka w dół: łuk bez źrenicy
            d.line([(x0, yy + 1), (sx, yy + 4), (x1, yy + 1)], fill=ink, width=3)
        elif mina == "strach":  # oczy szeroko bez białek (Wytyczne 1.38): duża ciemna kropka, powieka uniesiona wysoko
            d.arc([x0 - 1, yy - 6, x1 + 1, yy + 6], 200, 340, fill=ink, width=3)
            d.ellipse([sx - 5, yy - 1, sx + 5, yy + 10], fill=ink)
        elif mina == "placz":  # oczy zaciśnięte (łuki w dół) i łzy po policzkach
            d.line([(x0, yy + 3), (sx, yy - 1), (x1, yy + 3)], fill=ink, width=3)
            d.line([(x0 + 1, yy + 6), (x1 - 1, yy + 6)], fill=ink, width=2)
            lza = (110, 170, 230, 235)
            d.line([(sx, yy + 9), (sx - 1, yy + 26), (sx + 1, yy + 36)], fill=lza, width=4)
            d.ellipse([sx - 4, yy + 34, sx + 5, yy + 44], fill=lza)
        elif mina == "radosc":  # oczy-łuki w górę (uśmiech oczami)
            d.line([(x0, yy + 4), (sx, yy - 1), (x1, yy + 4)], fill=ink, width=3)
        elif mina == "zdziwienie":
            d.line([(x0, yy - 2), (x1, yy - 2)], fill=ink, width=3)
            d.ellipse([sx - 4.5, yy, sx + 4.5, yy + 9], fill=ink)
        elif mina == "zlosc":
            d.line([(x0, yy + 1), (x1, yy + 1)], fill=ink, width=3)
            d.ellipse([sx - 3.5, yy + 1, sx + 3.5, yy + 7], fill=ink)
        else:
            d.line([(x0, yy), (x1, yy)], fill=ink, width=3)
            d.ellipse([sx - 3.5, yy - 1, sx + 3.5, yy + 7], fill=ink)
    if s.get("okulary"):
        oc = s.get("okulary_kolor", (36, 30, 28)) + (240,)
        for cx in (137, 171):
            d.ellipse([cx - 13, 112, cx + 13, 136], outline=oc, width=3)
        d.line([(150, 122), (158, 122)], fill=oc, width=3)
    d.line([(184, 128), (190, 140)], fill=_shade(sk, 0.75) + (200,), width=2)
    zarost = s.get("broda") or s.get("wasy")
    if usta == "mowi":
        d.ellipse([164, 157 + 2 * bool(zarost), 177, 169 + 2 * bool(zarost)], fill=(74, 28, 28, 245), outline=ink, width=2)
    elif mina == "zdziwienie":
        d.ellipse([163, 158, 179, 178], fill=(74, 28, 28, 245), outline=ink, width=2)
    elif mina == "strach":  # usta ściśnięte w falkę, kropla potu na skroni
        d.line([(160, 166), (165, 162), (170, 166), (175, 162), (180, 166)], fill=ink, width=3)
        pot = (150, 200, 235, 235)
        d.polygon([(196, 104), (191, 118), (201, 118)], fill=pot)
        d.ellipse([190, 113, 202, 125], fill=pot)
    elif mina == "placz":  # usta otwarte w podkówkę (szloch)
        d.chord([158, 156, 182, 182], 180, 360, fill=(74, 28, 28, 245), outline=ink, width=2)
    elif zarost:
        if mina == "radosc":
            d.line([(158, 166), (168, 171), (180, 164)], fill=ink, width=3)
    elif mina == "radosc":
        d.line([(159, 158), (164, 165), (171, 167), (179, 159)], fill=(180, 44, 52, 240) if s["kobieta"] else ink, width=4)
    elif mina == "zlosc":
        d.line([(161, 166), (169, 162), (177, 166)], fill=ink, width=3)
    elif s["kobieta"]:
        d.line([(164, 162), (176, 161)], fill=(180, 44, 52, 240), width=5)
    else:
        d.line([(162, 162), (176, 160)], fill=ink, width=3)
    return im


def _z_rantem(img, rim=2):
    """Grubość papieru (jasna krawędź od światła, ciemna po przeciwnej) nałożona na cały arkusz PRZED pocięciem
    na głowę i tułów — cięcie przez szyję nie dostaje własnej krawędzi (szwu)."""
    a = np.asarray(img.convert("RGBA")).astype(np.float32) / 255.0
    al, rgb = a[..., 3], a[..., :3].copy()
    hi = np.clip(al - np.roll(al, (rim, rim), (0, 1)), 0, 1)[..., None]
    lo = np.clip(al - np.roll(al, (-rim, -rim), (0, 1)), 0, 1)[..., None]
    rgb = rgb + (np.array([1.0, 0.95, 0.84], np.float32) - rgb) * hi * 0.55
    rgb = rgb * (1 - 0.45 * lo)
    return Image.fromarray((np.dstack([np.clip(rgb, 0, 1), al]) * 255 + 0.5).astype(np.uint8), "RGBA")


def _wiersze(img, od, do):
    """Kopia arkusza z alfą tylko w wierszach [od, do)."""
    im = img.copy()
    a = np.asarray(im.getchannel("A")).copy()
    a[:max(0, od)] = 0
    a[do:] = 0
    im.putalpha(Image.fromarray(a))
    return im


def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    rek = s["rekaw"] or (s["koszula"] if s["stroj"] in ("koszula", "kamizelka") else s["gora"])
    if rek == s["skora"]:
        rek = s["gora"]
    parts = [
        (ell(55, 26, 25, 23), rek),
        (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2)),
        (poly([(38, 196), (72, 196), (74, 212), (36, 212)]), s["mankiet"] or (_shade(rek, 0.8) if s["stroj"] not in ("garnitur", "tuzurek") else s["koszula"])),
        (ell(56, 230, 15, 19), s["dlon"] or s["skora"], dict(kind="gladki", contrast=0.6)),
    ]
    im = stack(w, h, parts, seed=41 + sum(rek))
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


class Figura:
    def __init__(self, key):
        s = spec(key)
        self.key, self.s = key, s
        body = _korpus_img(s)
        arm = _ramie_img(s)
        self._body_img = body
        self.body = Sprite(body, f"mi-lalka-{key}", rim=2, clean=False, crop=False)
        self.arm = Sprite(arm, f"mi-reka-{key}", rim=2, clean=False, crop=False)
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
        self._baza = None
        self._tulow = {}
        self._glowy = {}

    # ---- rig 1.37: tułów i głowa osobno (skinienia), głowa w wariantach miny, mrugnięcia i mowy ----
    def _arkusz_bazy(self):
        if self._baza is None:
            self._baza = _korpus_img(self.s, twarz=False, skaluj=False)
        return self._baza

    def _szer(self, im):
        k = self.s["szer"]
        return im if k == 1.0 else im.resize((round(im.size[0] * k), im.size[1]), Image.LANCZOS)

    def tulow(self, siedzi=False):
        """Tułów z nogami bez głowy (od szyi w dół, z zakładką pod głową); siedzi — bez nóg."""
        if siedzi not in self._tulow:
            im = _z_rantem(self._szer(self._arkusz_bazy()))
            im = _wiersze(im, SZYJA_V - 4, BIODRO + 10 if siedzi else im.size[1])
            self._tulow[siedzi] = Sprite(im, f"mi-tulow-{self.key}-{int(siedzi)}", rim=0, clean=False, crop=False)
        return self._tulow[siedzi]

    def glowa(self, mina="neutral", oczy="otwarte", usta=None):
        """Głowa z szyją (do SZYJA_V + 4) w wariancie miny; arkusz tej samej wielkości co korpus (crop=False)."""
        kl = (mina, oczy, usta)
        if kl not in self._glowy:
            im = _twarz(self._arkusz_bazy().copy(), self.s, mina, oczy, usta)
            im = _wiersze(_z_rantem(self._szer(im)), 0, SZYJA_V + 4)
            self._glowy[kl] = Sprite(im, f"mi-glowa-{self.key}-{mina}-{oczy}-{usta}", rim=0, clean=False, crop=False)
        return self._glowy[kl]

    @property
    def siedzi(self):
        if self._siedzi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, BIODRO + 10, im.size[0], im.size[1]], fill=(0, 0, 0, 0))
            self._siedzi = Sprite(im, f"mi-lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
        return self._siedzi

    @property
    def nogi(self):
        if self._nogi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, 0, im.size[0], BIODRO], fill=(0, 0, 0, 0))
            self._nogi = Sprite(im, f"mi-lalka-nogi-{self.key}", rim=2, clean=False, crop=False)
        return self._nogi


@lru_cache(None)
def figura(key):
    return Figura(key)

# meble i rekwizyty filmu są klockami (output/pracownia/klocki.py i rzeczy.py); układ pyta tu tylko o stare klucze
MEBLE = {}


@lru_cache(None)
def mebel(key):
    raise KeyError(f"mebel „{key}” musi być klockiem (W.mebel)")


def rek_img(key, tekst="", lustro=False):
    raise KeyError(f"rekwizyt „{key}” musi być klockiem (W.rzecz)")


rek = rek_img
