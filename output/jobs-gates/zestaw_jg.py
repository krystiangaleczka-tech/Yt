"""Własny zestaw lalek i narzędzi papieru filmu „Why Steve Jobs and Bill Gates Couldn't Talk” (Wytyczne 1.33).

Rig lalki (tułów i głowa osobno, miny, mowa, ręce z łokciem) jak w poprzednich filmach pracowni; postacie, stroje,
fryzury i barwy są własne. Rekwizyty i meble rysują klocki w miejsca/*.py. Bez logo Apple, Microsoft i Windows.
"""
import hashlib
import inspect
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import zestaw as Z0  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401
from zestaw import (FONT_PL, PL_IDX, S, ell, flame, glue, glyphs, hang, over,  # noqa: E402,F401
                    paper as z0_paper, piece, poly, prop, rough_mask, stage_floor, tag)

P = Z0.P
Z0.tr = lambda txt: txt
if not Z0.ASSETS.exists():
    _alt_assets = Path("/Users/krystiangaleczka/Documents/YT/output/imperium-papierowe/assets")
    if _alt_assets.exists():
        Z0.ASSETS = _alt_assets

FONT = str(HERE.parents[1] / "pilot/fonts/Montserrat.ttf")
if not Path(FONT).exists():
    FONT = "/Users/krystiangaleczka/Documents/YT/pilot/fonts/Montserrat.ttf"
_WYCINKI = HERE / "build" / "wycinki"

# Paleta filmu: strona Jobsa (morela, krem, orzech), strona Gatesa (morska zieleń, mokry granit, świerk), wspólna czerwień nitki
MORELA = (226, 142, 92)
KREM = (244, 234, 212)
ORZECH = (112, 74, 48)
MORSKA = (70, 128, 122)
GRANIT = (74, 88, 98)
SWIERK = (44, 76, 68)
NITKA = (206, 44, 40)
SKORA = (238, 206, 172)
SKORA_SNIADA = (206, 160, 118)
SKORA_CIEMNA = (140, 98, 70)
CZERWIEN = (188, 56, 48)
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


def stack_d(w, h, parts, seed=0, detale=None):
    """Duży arkusz z cache na dysku (output/jobs-gates/build/wycinki/) — liczy się raz i natychmiast wczytuje."""
    fr = sys._getframe(1)
    co = fr.f_code
    src = inspect.getsource(co)
    args = [(k, fr.f_locals.get(k)) for k in co.co_varnames[:co.co_argcount]]
    stale = [(k, fr.f_globals.get(k)) for k in co.co_names
             if isinstance(fr.f_globals.get(k), (int, float, str, tuple, list, dict)) and k.isupper()]
    klucz = hashlib.sha1((src + repr(args) + repr(stale) + f"{w}x{h}-{seed}").encode()).hexdigest()[:20]
    path = _WYCINKI / f"{co.co_name}-{klucz}.png"
    if path.exists():
        try:
            return Image.open(path).convert("RGBA")
        except Exception:
            pass
    im = stack(w, h, parts, seed=seed)
    if detale is not None:
        detale(ImageDraw.Draw(im), im)
    _WYCINKI.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{random.randint(0, 10 ** 9)}.tmp.png")
    im.save(tmp)
    tmp.replace(path)
    return im


def _wytnij_okna(im, okna):
    """Wycina prostokątne otwory okien/drzwi w ścianie (alfa=0), aby prześwitywało tło na dalszym planie 2.5D."""
    a = np.asarray(im.getchannel("A")).copy()
    for x0, y0, x1, y1 in okna:
        a[int(y0):int(y1), int(x0):int(x1)] = 0
    im.putalpha(Image.fromarray(a))
    return im


# ─── LALKI W STYLU PAPER THEATRE (profil 3/4, papierowy nos, oczy-kreski, gniecione tkaniny) ───
FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)
OCZY = ((137, 124), (171, 122))

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(64, 48, 36), fryzura="krotkie",
            stroj="koszula", gora=(76, 92, 118), dol=(56, 62, 76), koszula=(238, 234, 222),
            krawat=None, kurtka=False, korona=False, sluchawki=False, fartuch=False,
            bandanka=False, rekaw=None, okulary=False, broda=False, wasy=False, buty=(42, 34, 30),
            kolnierzyk=(244, 240, 230), pas=None, okulary_kolor=(36, 30, 28), okulary_r=13, okulary_gr=3, usta="linia",
            oczy="otwarte", szer=1.0, nogi=0, siwe=False, zarost=0, muszka=None, maska=False, maska_czolo=False,
            czapka=None, identyfikator=None, toga=False, ziarno="")

# Jobs i Gates to dwie lalki, każda w wariantach wieku (ten sam rysunek twarzy: stałe ziarno). Różnią się sylwetką, włosami,
# okularami i strojem, więc widz rozpoznaje ich także bez podpisu.
_JOBS = dict(skora=(236, 200, 164), wlosy=(44, 34, 30), szer=0.95, ziarno="steve", buty=(150, 146, 140))
_GATES = dict(skora=(244, 212, 182), wlosy=(196, 152, 92), okulary=True, okulary_r=17, okulary_gr=4, okulary_kolor=(92, 64, 44),
              szer=0.99, ziarno="bill", buty=(96, 66, 46))
_GARN = dict(stroj="garnitur", koszula=(240, 238, 230))

LALKI = {
    # Steve Jobs
    "jobs77": dict(_JOBS, fryzura="dlugie", wasy=True, stroj="koszula", gora=(158, 92, 66), dol=(72, 92, 126), rekaw=(158, 92, 66)),
    "jobs83": dict(_JOBS, fryzura="dlugie", stroj="koszula", gora=(246, 242, 232), dol=(70, 68, 72), rekaw=(246, 242, 232), muszka=(166, 44, 42)),
    "jobs90": dict(_JOBS, fryzura="przedzialek", stroj="koszula", gora=(74, 62, 70), dol=(54, 54, 60), rekaw=(74, 62, 70)),
    "jobs97": dict(_JOBS, wlosy=(74, 64, 60), fryzura="rzednieje", okulary=True, okulary_r=12, okulary_gr=2, zarost=120, stroj="golf",
                   gora=(38, 37, 42), dol=(82, 104, 142), rekaw=(38, 37, 42), buty=(200, 200, 204)),
    "jobs07": dict(_JOBS, wlosy=(150, 146, 144), fryzura="rzednieje", okulary=True, okulary_r=12, okulary_gr=2, zarost=130, siwe=True,
                   stroj="golf", gora=(38, 37, 42), dol=(82, 104, 142), rekaw=(38, 37, 42), buty=(200, 200, 204)),
    "jobs11": dict(_JOBS, skora=(232, 200, 172), wlosy=(176, 172, 170), fryzura="rzednieje", okulary=True, okulary_r=12, okulary_gr=2,
                   zarost=110, siwe=True, stroj="golf", gora=(140, 138, 140), dol=(92, 100, 118), rekaw=(140, 138, 140), szer=0.84),
    # Bill Gates
    "gates81": dict(_GATES, fryzura="grzywa", stroj="sweter", gora=(78, 138, 108), dol=(120, 100, 76), koszula=(240, 238, 226), rekaw=(78, 138, 108)),
    "gates95": dict(_GATES, wlosy=(174, 134, 84), fryzura="przedzialek", okulary_r=15, okulary_gr=3, stroj="sweter", gora=(52, 104, 112),
                    dol=(112, 98, 80), koszula=(240, 240, 234), krawat=(176, 60, 48), rekaw=(52, 104, 112)),
    "gates07": dict(_GATES, wlosy=(176, 160, 138), fryzura="przedzialek", okulary_r=13, okulary_gr=3, siwe=True, stroj="garnitur",
                    gora=(66, 96, 96), dol=(62, 74, 80), koszula=(214, 226, 230), rekaw=(66, 96, 96)),
    # Apple
    "sculley": dict(_GARN, wlosy=(160, 112, 66), fryzura="przedzialek", gora=(120, 122, 132), dol=(104, 106, 116), krawat=(136, 36, 52),
                    rekaw=(120, 122, 132), szer=0.98, ziarno="john"),
    "prezes": dict(_GARN, wlosy=(214, 210, 204), fryzura="lysy", siwe=True, wasy=True, gora=(66, 54, 58), dol=(58, 48, 52), krawat=(190, 150, 70),
                   rekaw=(66, 54, 58), szer=1.12, ziarno="zarz1"),
    "czlonek": dict(_GARN, skora=SKORA_SNIADA, wlosy=(60, 50, 46), fryzura="zaczesane", okulary=True, gora=(76, 84, 70), dol=(66, 72, 62),
                    krawat=(70, 96, 140), rekaw=(76, 84, 70), szer=1.02, ziarno="zarz2"),
    "czlonkini": dict(kobieta=True, wlosy=(150, 90, 56), fryzura="kok", stroj="sukienka", gora=(128, 52, 70), dol=(108, 44, 60),
                      rekaw=(128, 52, 70), szer=0.94, ziarno="zarz3"),
    "inzynier": dict(wlosy=(112, 70, 42), fryzura="krecone", okulary=True, broda=True, stroj="koszula", gora=(196, 120, 70), dol=(74, 86, 110),
                     rekaw=(196, 120, 70), szer=1.04, ziarno="andy"),
    "apple1": dict(kobieta=True, wlosy=(40, 30, 30), fryzura="fala", stroj="sukienka", gora=(214, 162, 82), dol=(188, 136, 66),
                   rekaw=(214, 162, 82), szer=0.92, ziarno="apl1"),
    "apple2": dict(skora=SKORA_CIEMNA, wlosy=(34, 28, 28), fryzura="krotkie", stroj="kamizelka", gora=(120, 66, 54), dol=(70, 70, 78),
                   koszula=(236, 230, 214), rekaw=(236, 230, 214), szer=1.0, ziarno="apl2"),
    "apple3": dict(wlosy=(208, 168, 104), fryzura="krotkie", wasy=True, stroj="koszula", gora=(146, 158, 120), dol=(84, 76, 70),
                   rekaw=(146, 158, 120), szer=1.1, ziarno="apl3"),
    "apple4": dict(skora=SKORA_SNIADA, wlosy=(30, 26, 28), fryzura="zaczesane", okulary=True, stroj="koszula", gora=(230, 222, 204),
                   dol=(90, 80, 74), krawat=(66, 84, 104), rekaw=(230, 222, 204), szer=0.93, ziarno="apl4"),
    "apple5": dict(wlosy=(92, 58, 38), fryzura="krecone", wasy=True, stroj="koszula", gora=(196, 74, 60), dol=(92, 100, 122),
                   rekaw=(196, 74, 60), szer=1.08, ziarno="apl5"),
    "apple6": dict(kobieta=True, wlosy=(196, 150, 90), fryzura="kok", okulary=True, stroj="sukienka", gora=(96, 118, 150), dol=(80, 100, 130),
                   rekaw=(96, 118, 150), szer=0.93, ziarno="apl6"),
    "apple7": dict(wlosy=(196, 192, 186), fryzura="lysy", siwe=True, okulary=True, stroj="kamizelka", gora=(92, 104, 74), dol=(82, 74, 66),
                   koszula=(222, 204, 176), rekaw=(222, 204, 176), szer=1.12, ziarno="apl7"),
    "apple8": dict(kobieta=True, skora=SKORA_CIEMNA, wlosy=(32, 26, 28), fryzura="fala", stroj="sukienka", gora=(178, 96, 120), dol=(156, 80, 104),
                   rekaw=(178, 96, 120), szer=0.92, ziarno="apl8"),
    "apple9": dict(wlosy=(150, 72, 40), fryzura="zaczesane", broda=True, stroj="koszula", gora=(238, 226, 200), dol=(62, 74, 98),
                   krawat=(150, 60, 48), rekaw=(238, 226, 200), szer=1.0, ziarno="apl9"),
    # Microsoft
    "ms1": dict(wlosy=(52, 40, 36), fryzura="krecone", okulary=True, stroj="koszula", gora=(108, 146, 156), dol=(84, 82, 88), krawat=(60, 70, 80),
                rekaw=(108, 146, 156), szer=0.96, ziarno="ms1"),
    "ms2": dict(kobieta=True, skora=SKORA_SNIADA, wlosy=(52, 34, 30), fryzura="fala", stroj="sukienka", gora=(74, 116, 98), dol=(60, 98, 82),
                rekaw=(74, 116, 98), szer=0.92, ziarno="ms2"),
    "ms3": dict(wlosy=(176, 84, 48), fryzura="krotkie", broda=True, stroj="kamizelka", gora=(88, 100, 118), dol=(72, 76, 86),
                koszula=(232, 232, 226), rekaw=(232, 232, 226), szer=1.08, ziarno="ms3"),
    "ms4": dict(skora=SKORA_CIEMNA, wlosy=(30, 26, 28), fryzura="krotkie", okulary=True, stroj="koszula", gora=(196, 190, 150), dol=(66, 70, 80),
                rekaw=(196, 190, 150), szer=0.98, ziarno="ms4"),
    # reszta świata
    "badacz": dict(skora=SKORA_SNIADA, wlosy=(46, 34, 30), fryzura="krecone", wasy=True, stroj="kurtka", kurtka=False, gora=(188, 112, 56),
                   dol=(104, 78, 58), koszula=(238, 226, 196), rekaw=(188, 112, 56), szer=1.02, ziarno="parc"),
    "sedzia": dict(wlosy=(222, 220, 214), fryzura="lysy", okulary=True, siwe=True, stroj="koszula", gora=(40, 36, 42), dol=(40, 36, 42),
                   toga=True, rekaw=(40, 36, 42), szer=1.14, ziarno="sedz"),
    "adwokat": dict(_GARN, wlosy=(74, 56, 44), fryzura="zaczesane", gora=(58, 62, 82), dol=(50, 54, 72), krawat=(178, 128, 54), rekaw=(58, 62, 82),
                    szer=0.96, ziarno="adw1"),
    "adwokatka": dict(kobieta=True, wlosy=(206, 176, 120), fryzura="kok", okulary=True, stroj="sukienka", gora=(72, 72, 84), dol=(62, 62, 74),
                      rekaw=(72, 72, 84), szer=0.94, ziarno="adw2"),
    "reporter": dict(wlosy=(130, 88, 54), fryzura="krotkie", stroj="kurtka", gora=(176, 152, 108), dol=(92, 84, 74), koszula=(228, 232, 236),
                     krawat=(70, 104, 92), rekaw=(176, 152, 108), czapka=(150, 124, 84), szer=1.0, ziarno="rep1"),
    "reporterka": dict(kobieta=True, wlosy=(44, 32, 32), fryzura="fala", stroj="sukienka", gora=(196, 86, 66), dol=(170, 72, 56),
                       rekaw=(196, 86, 66), czapka=(118, 50, 46), szer=0.92, ziarno="rep2"),
    "biograf": dict(wlosy=(200, 192, 180), fryzura="przedzialek", siwe=True, stroj="garnitur", gora=(118, 96, 74), dol=(92, 78, 64),
                    koszula=(226, 232, 236), krawat=(74, 92, 120), rekaw=(118, 96, 74), szer=1.02, ziarno="biog"),
    "inz_next": dict(skora=SKORA_SNIADA, wlosy=(38, 32, 32), fryzura="krotkie", stroj="koszula", gora=(208, 206, 200), dol=(60, 60, 66),
                     identyfikator=(60, 60, 64), rekaw=(208, 206, 200), szer=0.97, ziarno="nxt1"),
    "robotnik": dict(wlosy=(96, 70, 50), fryzura="krotkie", broda=True, stroj="kamizelka", gora=(196, 128, 52), dol=(66, 74, 90),
                     koszula=(126, 140, 150), rekaw=(126, 140, 150), czapka=(66, 74, 90), szer=1.12, ziarno="rob1"),
    "robotnik2": dict(skora=SKORA_CIEMNA, wlosy=(36, 30, 30), fryzura="krotkie", stroj="kamizelka", gora=(196, 128, 52), dol=(76, 70, 64),
                      koszula=(168, 160, 142), rekaw=(168, 160, 142), szer=1.0, ziarno="rob2"),
    "kawaler1": dict(wlosy=(70, 50, 40), fryzura="krecone", wasy=True, stroj="koszula", gora=(216, 96, 76), dol=(232, 224, 204), rekaw=(216, 96, 76),
                     szer=1.06, ziarno="kaw1"),
    "kawaler2": dict(_GARN, wlosy=(40, 34, 34), fryzura="zaczesane", gora=(236, 226, 200), dol=(224, 214, 190), koszula=(70, 104, 150),
                     rekaw=(236, 226, 200), szer=0.97, ziarno="kaw2"),
    "klient1": dict(wlosy=(150, 104, 62), fryzura="krotkie", stroj="kurtka", gora=(92, 112, 150), dol=(76, 78, 86), koszula=(228, 208, 170),
                    rekaw=(92, 112, 150), szer=1.0, ziarno="kl1"),
    "klient2": dict(kobieta=True, wlosy=(120, 60, 40), fryzura="fala", stroj="sukienka", gora=(168, 104, 140), dol=(146, 86, 120),
                    rekaw=(168, 104, 140), szer=0.93, ziarno="kl2"),
    "klient3": dict(skora=SKORA_CIEMNA, wlosy=(30, 26, 28), fryzura="krecone", okulary=True, stroj="koszula", gora=(222, 178, 74), dol=(64, 70, 92),
                    rekaw=(222, 178, 74), szer=0.98, ziarno="kl3"),
    "pan_pc": dict(_GARN, wlosy=(92, 70, 54), fryzura="przedzialek", okulary=True, okulary_r=14, gora=(168, 150, 118), dol=(150, 134, 106),
                   krawat=(122, 84, 60), rekaw=(168, 150, 118), szer=1.3, ziarno="panpc"),
    "mlody": dict(wlosy=(84, 58, 42), fryzura="krecone", stroj="kurtka", gora=(120, 128, 136), dol=(78, 98, 134), koszula=(226, 226, 222),
                  rekaw=(120, 128, 136), szer=0.92, ziarno="mlody"),
    "technik": dict(wlosy=(60, 48, 42), fryzura="krotkie", sluchawki=True, stroj="koszula", gora=(58, 60, 66), dol=(50, 52, 58),
                    identyfikator=(196, 60, 50), rekaw=(58, 60, 66), szer=1.05, ziarno="tech1"),
    "techniczka": dict(kobieta=True, skora=SKORA_SNIADA, wlosy=(48, 34, 32), fryzura="kok", sluchawki=True, stroj="koszula", gora=(70, 66, 78),
                       dol=(54, 54, 62), rekaw=(70, 66, 78), szer=0.93, ziarno="tech2"),
    "gospodarz": dict(wlosy=(196, 190, 182), fryzura="lysy", siwe=True, broda=True, okulary=True, stroj="garnitur", gora=(90, 80, 104), dol=(76, 68, 90),
                      koszula=(230, 230, 236), rekaw=(90, 80, 104), szer=1.08, ziarno="walt"),
    "zona": dict(kobieta=True, wlosy=(206, 172, 116), fryzura="fala", stroj="sukienka", gora=(150, 170, 176), dol=(132, 152, 160),
                 rekaw=(150, 170, 176), szer=0.9, ziarno="dom"),
}
LALKI["jobs83_maska"] = dict(LALKI["jobs83"], maska=True, muszka=None, gora=(58, 56, 64), rekaw=(58, 56, 64))
LALKI["gates81_maska"] = dict(LALKI["gates81"], maska=True, gora=(52, 74, 72), rekaw=(52, 74, 72))
LALKI["gates89_maska"] = dict(LALKI["gates81"], maska=True)
LALKI["jobs83_czolo"] = dict(LALKI["jobs83"], maska_czolo=True)
LALKI["gates81_czolo"] = dict(LALKI["gates81"], maska_czolo=True)
LALKI["jobs83_plaszcz"] = dict(LALKI["jobs83"], stroj="kurtka", gora=(96, 88, 84), rekaw=(96, 88, 84), koszula=(246, 242, 232))
LALKI["gates95_krzywy"] = dict(LALKI["gates95"], krawat=None)  # sma_powod: krawat osobną częścią, bo się przekrzywia
LALKI["pan_pc_bez"] = dict(LALKI["pan_pc"], okulary=False)


def spec(key):
    s = dict(BAZA)
    s.update(LALKI[key])
    return s


def _wlosy_tyl(s, parts):
    h, fr = s["wlosy"], s["fryzura"]
    if fr == "fala":
        parts.append((poly([(106, 110), (198, 108), (204, 174), (186, 198), (118, 198), (100, 170)]), h, dict(edge=2)))
    elif fr == "krecone":
        pts = [(104, 128), (106, 154), (196, 148), (194, 124)]
        parts.append((_kolka(pts, 18), h, dict(edge=2)))
    elif fr == "dlugie":  # Jobs 1977–85: włosy za ucho, na kark
        parts.append((poly([(108, 96), (150, 84), (150, 150), (140, 186), (112, 192), (102, 168), (102, 126)]), h, dict(edge=2)))
    elif fr == "kok":
        parts.append((ell(108, 92, 20, 20), h, dict(edge=2)))
    elif fr == "lysy":
        parts.append((poly([(106, 112), (122, 108), (126, 156), (110, 152)]), h, dict(edge=2)))


def _wlosy_przod(s, parts):
    h, fr = s["wlosy"], s["fryzura"]
    if fr in ("krotkie", "siwe"):
        parts.append((poly([(112, 120), (114, 90), (132, 74), (160, 68), (184, 78), (194, 100), (192, 112), (178, 98),
                            (150, 92), (126, 104)]), h, dict(edge=2)))
    elif fr == "zaczesane":
        parts.append((poly([(112, 122), (112, 90), (130, 70), (166, 62), (192, 74), (198, 98), (190, 106), (170, 90),
                            (146, 92), (124, 106)]), h, dict(kind="gladki", contrast=0.75, edge=2)))
    elif fr == "krecone":
        pts = [(114, 100), (126, 80), (146, 72), (168, 72), (186, 84), (194, 102), (112, 120)]
        parts.append((_kolka(pts, 17), h, dict(edge=2)))
    elif fr == "dlugie":  # przedziałek z boku, pasmo zaczesane za ucho, sięga linii szczęki
        parts.append((poly([(112, 168), (106, 140), (108, 100), (122, 78), (146, 66), (174, 68), (192, 82), (197, 106), (190, 110), (182, 96),
                            (160, 88), (142, 96), (130, 112), (128, 140), (124, 166)]), h, dict(edge=2)))
        parts.append((poly([(112, 118), (124, 96), (130, 98), (120, 124), (118, 160), (112, 158)]), _shade(h, 1.35), dict(edge=1)))
    elif fr == "grzywa":  # Gates 1981–86: czupryna spadająca na czoło nierówną grzywką
        parts.append((poly([(108, 128), (104, 100), (116, 74), (140, 60), (170, 60), (192, 74), (202, 98), (198, 114), (190, 102), (184, 113),
                            (174, 100), (164, 111), (152, 99), (142, 112), (132, 104), (126, 122), (118, 134)]), h, dict(edge=2)))
        parts.append((poly([(122, 86), (146, 70), (176, 74), (168, 80), (146, 80), (128, 94)]), _shade(h, 1.18), dict(edge=1)))
    elif fr == "przedzialek":  # Sculley, Gates po czterdziestce: gładko na bok, widoczny przedziałek
        parts.append((poly([(111, 124), (110, 92), (126, 72), (156, 64), (186, 72), (197, 92), (195, 108), (184, 92), (160, 86), (136, 90),
                            (128, 100), (124, 118)]), h, dict(kind="gladki", contrast=0.75, edge=2)))
        parts.append((_band((128, 92), (140, 70), 3), _shade(h, 0.6)))
    elif fr == "rzednieje":  # Jobs 1997–2011: cofnięta linia włosów, krótko
        parts.append((poly([(111, 126), (110, 100), (122, 80), (146, 72), (172, 74), (186, 84), (189, 94), (170, 84), (148, 84), (132, 92),
                            (126, 104), (122, 122)]), h, dict(kind="gladki", contrast=0.7, edge=1)))
    elif fr == "lysy":  # sędzia, przewodniczący: włosy tylko nad uchem
        parts.append((poly([(110, 126), (108, 106), (116, 98), (126, 104), (124, 122)]), h, dict(edge=2)))
    elif fr == "kok":
        parts.append((poly([(111, 122), (112, 92), (132, 74), (164, 68), (188, 80), (196, 102), (180, 92), (154, 88), (130, 98), (124, 114)]),
                      h, dict(edge=2)))
    else:
        parts.append((poly([(110, 124), (112, 90), (134, 72), (162, 66), (188, 78), (198, 104), (192, 116), (176, 96),
                            (150, 92), (124, 106)]), h, dict(edge=2)))


def _korpus_img(s, seed_spec=None, twarz=True, skaluj=True):
    """Lalka papierowa w stylu Paper Theatre: nogi, tułów z gniecionego kartonu, szyja, głowa 3/4 z nosem.
    twarz=False — sam arkusz bez oczu, brwi, okularów i ust (rig 1.37: twarz rysuje _twarz() dla każdej miny)."""
    L = s["nogi"]
    w, h = FIG_W, FIG_H + L
    Y = lambda y: y + L if y >= BIODRO else y
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])
    sk, g, d_, buty, st = s["skora"], s["gora"], s["dol"], s["buty"], s["stroj"]
    parts = []
    _wlosy_tyl(s, parts)
    parts.append((rbox(136, 158, 166, 216), _shade(sk, 0.92)))  # szyja

    if s["kobieta"]:
        parts += [
            (PL([(112, 540), (136, 540), (134, 654), (116, 654)]), _shade(sk, 0.94)),
            (PL([(164, 540), (188, 540), (186, 654), (168, 654)]), _shade(sk, 0.88)),
            (PL([(108, 648), (140, 648), (150, 668), (148, 676), (108, 676)]), buty),
            (PL([(162, 648), (194, 648), (204, 668), (202, 676), (162, 676)]), _shade(buty, 0.9)),
            (PL([(92, 330), (208, 330), (228, 566), (72, 566)]), d_, dict(edge=2, shade=0.16)),
            (poly([(98, 204), (202, 204), (208, 336), (92, 336)]), g, dict(edge=2, shade=0.12)),
        ]
        if s.get("kolnierzyk"):
            parts += [
                (poly([(118, 200), (152, 208), (150, 232), (122, 226)]), s["kolnierzyk"]),
                (poly([(152, 208), (186, 200), (182, 226), (154, 232)]), s["kolnierzyk"]),
            ]
        if s.get("fartuch"):
            parts.append((PL([(108, 330), (192, 330), (204, 540), (96, 540)]), (244, 240, 230), dict(kind="gladki", edge=2, contrast=0.6)))
        if s.get("pas"):
            parts.append((poly([(92, 326), (208, 326), (210, 342), (90, 342)]), s["pas"]))
    else:
        parts += [
            (PL([(90, 404), (152, 404), (148, 654), (100, 654)]), d_, dict(edge=2, shade=0.14)),
            (PL([(150, 404), (210, 404), (206, 654), (156, 654)]), _shade(d_, 0.9), dict(edge=2, shade=0.14)),
            (PL([(92, 648), (146, 648), (166, 664), (162, 676), (92, 676)]), buty),
            (PL([(154, 648), (208, 648), (228, 664), (224, 676), (154, 676)]), _shade(buty, 0.9)),
        ]
        dl = 452 if st in ("garnitur", "kurtka") else 420
        parts.append((poly([(94, 204), (206, 204), (214, 300), (222, dl), (78, dl), (86, 300)]),
                      s["koszula"] if st == "kamizelka" else g, dict(edge=2, shade=0.14)))
        if st == "kamizelka":
            parts.append((poly([(104, 214), (196, 214), (204, 420), (96, 420)]), g, dict(edge=2, shade=0.12)))
        elif st in ("garnitur", "kurtka"):
            parts.append((poly([(126, 204), (176, 204), (152, 262)]), s["koszula"]))
            if s.get("krawat"):
                parts.append((poly([(146, 212), (158, 212), (162, 290), (152, 304), (142, 290)]), s["krawat"], dict(edge=1)))
            kl = _shade(g, 1.22 if st == "kurtka" else 0.84)
            parts += [
                (poly([(118, 204), (138, 204), (152, 274), (138, 306), (112, 254)]), kl, dict(edge=1)),
                (poly([(164, 204), (186, 204), (190, 254), (164, 306), (152, 274)]), kl, dict(edge=1)),
            ]
            if s.get("kurtka"):
                # suwak i ukośne kieszenie
                parts.append((rbox(149, 256, 155, dl - 6), (192, 198, 206), dict(kind="gladki")))
                parts.append((_band((104, 326), (132, 336), 6), (170, 176, 186)))
                parts.append((_band((168, 336), (196, 326), 6), (170, 176, 186)))
        elif st == "golf":  # golf: wysoki kołnierz pod brodę i ściągacz
            parts += [(poly([(130, 178), (172, 178), (176, 214), (126, 214)]), _shade(g, 1.18), dict(edge=1)),
                      (rbox(84, 408, 216, 422), _shade(g, 1.2), dict(edge=1))]
        elif st == "sweter":  # sweter w serek, spod niego kołnierzyk koszuli (i krawat)
            parts += [(poly([(124, 202), (178, 202), (152, 258)]), s["koszula"]), (rbox(84, 404, 216, 422), _shade(g, 0.86), dict(edge=1))]
            if s.get("krawat"):
                parts.append((poly([(146, 210), (158, 210), (157, 252), (152, 258), (147, 252)]), s["krawat"], dict(edge=1)))
            parts += [(poly([(120, 200), (142, 202), (152, 222), (138, 232)]), s["koszula"], dict(edge=1)),
                      (poly([(184, 200), (162, 202), (152, 222), (166, 232)]), _shade(s["koszula"], 0.94), dict(edge=1))]
        elif st == "koszula" and s.get("krawat"):
            parts.append((poly([(146, 212), (158, 212), (162, 310), (152, 324), (142, 310)]), s["krawat"], dict(edge=1)))

    if s.get("muszka"):  # muszka Jobsa z 1983–85
        parts += [(poly([(150, 214), (124, 202), (124, 230)]), s["muszka"], dict(edge=1)), (poly([(154, 214), (180, 202), (180, 230)]), s["muszka"], dict(edge=1)),
                  (ell(152, 215, 7, 8), _shade(s["muszka"], 0.75))]
    if s.get("identyfikator"):
        parts += [(_band((128, 206), (150, 300), 3), s["identyfikator"]), (_band((176, 206), (154, 300), 3), s["identyfikator"]),
                  (rbox(136, 296, 170, 340), (244, 240, 230), dict(edge=1))]
    if s.get("toga"):
        parts += [(poly([(140, 204), (164, 204), (170, 262), (152, 272), (134, 262)]), (244, 242, 236), dict(edge=1))]

    # głowa 3/4: ucho, owal twarzy i wycięty papierowy nos (jak w Buffecie!)
    parts += [
        (ell(118, 132, 9, 13), _shade(sk, 0.95)),
        (ell(152, 128, 38, 48), sk, dict(kind="gladki", contrast=0.6, edge=2)),
        (poly([(184, 112), (200, 138), (186, 146)]), sk, dict(kind="gladki", contrast=0.6)),
    ]
    _wlosy_przod(s, parts)
    if s.get("maska"):  # maska włamywacza: czarna opaska z otworami na oczy, wiązana z tyłu
        parts += [(poly([(108, 112), (190, 106), (196, 120), (188, 138), (164, 138), (154, 128), (142, 138), (116, 136)]), (34, 32, 36), dict(edge=1)),
                  (poly([(112, 118), (90, 104), (94, 124), (84, 136), (112, 130)]), (34, 32, 36), dict(edge=1)),
                  (ell(139, 123, 11, 8), sk, dict(kind="gladki")), (ell(172, 121, 10, 8), sk, dict(kind="gladki"))]
    if s.get("maska_czolo"):  # maska zsunięta na czoło (sas_remis)
        parts += [(poly([(108, 90), (190, 78), (197, 92), (190, 106), (166, 106), (156, 97), (144, 108), (114, 112)]), (34, 32, 36), dict(edge=1)),
                  (ell(139, 98, 11, 7), (214, 190, 156)), (ell(174, 92, 10, 7), (214, 190, 156))]
    if s.get("czapka"):
        parts += [(poly([(108, 102), (112, 78), (136, 64), (170, 64), (192, 80), (194, 98)]), s["czapka"], dict(edge=2)),
                  (poly([(150, 92), (214, 90), (216, 100), (150, 104)]), _shade(s["czapka"], 0.75), dict(edge=1))]
    if s.get("bandanka"):
        parts.append((rbox(112, 86, 196, 106), CZERWIEN, dict(edge=1)))
    if s.get("korona"):
        parts.append((poly([(112, 84), (118, 42), (136, 66), (154, 32), (172, 66), (190, 42), (196, 84)]), ZLOTO, dict(edge=2)))
    if s.get("sluchawki"):
        parts.append((ell(112, 130, 14, 22), (48, 52, 62), dict(edge=2)))
        parts.append((poly([(110, 108), (118, 66), (154, 54), (186, 66), (194, 100), (184, 102), (176, 74), (154, 64), (126, 74), (118, 110)]), (54, 58, 68), dict(edge=1)))
    if s.get("broda"):
        parts.append((poly([(140, 160), (176, 150), (194, 148), (190, 176), (172, 202), (150, 196), (136, 180)]), s["wlosy"], dict(edge=1)))
    if s.get("wasy") or s.get("broda"):
        parts.append((poly([(160, 154), (192, 148), (190, 157), (166, 160)]), _shade(s["wlosy"], 0.8)))

    src = seed_spec or s
    zi = src.get("ziarno") or str(sorted(src.items()))
    im = stack(w, h, parts, seed=(sum(map(ord, zi)) * 13) % 997 + 17)
    d = ImageDraw.Draw(im)
    # miękki rumieniec papierowy
    blush = Image.new("L", (w, h), 0)
    ImageDraw.Draw(blush).ellipse([160, 136, 184, 152], fill=72 if s["kobieta"] else 38)
    blush = blush.filter(ImageFilter.GaussianBlur(4))
    tint = Image.new("RGBA", (w, h), (220, 110, 100, 0))
    tint.putalpha(blush)
    im.alpha_composite(tint)
    if s.get("zarost"):  # krótki siwy zarost Jobsa od 1997
        z_ = Image.new("L", (w, h), 0)
        ImageDraw.Draw(z_).polygon([(122, 146), (140, 156), (160, 152), (182, 150), (188, 146), (184, 166), (170, 178), (148, 178), (128, 166)], fill=s["zarost"])
        z_ = z_.filter(ImageFilter.GaussianBlur(3))
        t_ = Image.new("RGBA", (w, h), (92, 88, 88, 0))
        t_.putalpha(z_)
        im.alpha_composite(t_)
    if st in ("garnitur", "kurtka") and not s["kobieta"]:
        for yy in (316, 360, 404):
            d.ellipse([146, yy, 154, yy + 8], fill=_shade(g, 0.55) + (230,))
    if twarz:
        _twarz(im, s, "zdziwienie" if s.get("usta") == "o" else "neutral")
    if skaluj and s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


MINY = ("neutral", "radosc", "zdziwienie", "zlosc", "strach", "placz")  # strach, placz: ocena 16.12.2026 („oczy i brwi prawie nie grają”)
SZYJA_V = 200  # obrót głowy (skinienia) wokół szyi: punkt (151, SZYJA_V) arkusza korpusu


def _twarz(im, s, mina="neutral", oczy="otwarte", usta=None):
    """Oczy-kreski, brwi, okulary i usta na arkuszu korpusu (Wytyczne 1.37: cztery miny, mrugnięcie, mowa).
    mina: neutral · radosc (oczy-łuki, uśmiech) · zdziwienie (brwi w górę, „O”) · zlosc (brwi w dół, usta w podkówkę);
    oczy: otwarte | zamkniete (mrugnięcie); usta: None (z miny) | "mowi" (otwarte w mowie)."""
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
        ro, gr = s.get("okulary_r", 13), s.get("okulary_gr", 3)
        for cx in (137, 171):
            ry = ro * 0.92 if ro <= 14 else ro * 0.86
            if ro > 14:  # wielkie oprawki Gatesa z lat 80.: zaokrąglone prostokąty
                d.rounded_rectangle([cx - ro, 124 - ry, cx + ro, 124 + ry], radius=7, outline=oc, width=gr)
            else:
                d.ellipse([cx - ro, 124 - ry, cx + ro, 124 + ry], outline=oc, width=gr)
        d.line([(137 + ro, 121), (171 - ro, 121)], fill=oc, width=gr)
        d.line([(137 - ro, 121), (116, 124)], fill=oc, width=gr)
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
    parts = [
        (ell(55, 26, 25, 23), rek),
        (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2)),
        (poly([(38, 196), (72, 196), (74, 212), (36, 212)]), _shade(rek, 0.8) if s["stroj"] != "garnitur" else s["koszula"]),
        (ell(56, 230, 15, 19), s["skora"], dict(kind="gladki", contrast=0.6)),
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
        self.body = Sprite(body, f"jg-lalka-{key}", rim=2, clean=False, crop=False)
        self.arm = Sprite(arm, f"jg-reka-{key}", rim=2, clean=False, crop=False)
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
            self._tulow[siedzi] = Sprite(im, f"jg-tulow-{self.key}-{int(siedzi)}", rim=0, clean=False, crop=False)
        return self._tulow[siedzi]

    def glowa(self, mina="neutral", oczy="otwarte", usta=None):
        """Głowa z szyją (do SZYJA_V + 4) w wariancie miny; arkusz tej samej wielkości co korpus (crop=False)."""
        kl = (mina, oczy, usta)
        if kl not in self._glowy:
            im = _twarz(self._arkusz_bazy().copy(), self.s, mina, oczy, usta)
            im = _wiersze(_z_rantem(self._szer(im)), 0, SZYJA_V + 4)
            self._glowy[kl] = Sprite(im, f"jg-glowa-{self.key}-{mina}-{oczy}-{usta}", rim=0, clean=False, crop=False)
        return self._glowy[kl]

    @property
    def siedzi(self):
        if self._siedzi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, BIODRO + 10, im.size[0], im.size[1]], fill=(0, 0, 0, 0))
            self._siedzi = Sprite(im, f"jg-lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
        return self._siedzi

    @property
    def nogi(self):
        if self._nogi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, 0, im.size[0], BIODRO], fill=(0, 0, 0, 0))
            self._nogi = Sprite(im, f"jg-lalka-nogi-{self.key}", rim=2, clean=False, crop=False)
        return self._nogi


@lru_cache(None)
def figura(key):
    return Figura(key)

# ─── MEBLE I REKWIZYTY: rysują je klocki w miejsca/*.py i rejestrują przez wspolne.mebel ───
MEBLE = {}


@lru_cache(None)
def mebel(key):
    raise KeyError(f"mebel {key}: w tym filmie meble rejestruje wspolne.mebel (klocek z miejsca)")


def rek_img(key, tekst="", lustro=False):
    raise KeyError(f"rekwizyt {key}: w tym filmie rekwizyty rysują klocki (wspolne.rzecz, w_dloni, na_meblu)")


rek = rek_img


@lru_cache(None)
def plama_jg():
    im = stack_d(128, 72, [(rect(0, 0, 128, 72), (242, 238, 228), dict(edge=0, shade=0.14, kind="gnieciony"))],
                 seed=719)
    return Sprite(im, "jg-plama", rim=0, clean=False, pad=0)
