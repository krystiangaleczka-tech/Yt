"""Lalka teatru papierowego — wspólny rig szybkiej pracowni (Podręcznik 15; Wytyczne 1.28, 1.37, 1.38, 1.40).

Lalka to opis w słowniku LALKI filmu: skóra, włosy i fryzura, krój i barwy stroju, nakrycie głowy, dodatki. Z opisu
składa się arkusz z gniecionego kartonu (profil 3/4, papierowy nos, oczy-kreski, sześć min, mrugnięcia, mowa), ramię
z łokciem i warianty: siedząca, sam dół (nogi zwieszone), widok zza pleców (`tylem=True`). Układ i ruch: uklad.py, aktor.py.

Do „NVIDII” każdy film kopiował ten kod do własnego zestawu; od „Nintendo” (21.12.2026) film podaje tylko swoje opisy:
    import lalka; lalka.LALKI.update({"yokoi_kombinezon": dict(...)})
"""
import hashlib
import inspect
import math
import random
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import zestaw as Z0
from papier import Sprite, clamp
from zestaw import ell, poly

FONT = str(Path(__file__).resolve().parents[2] / "pilot/fonts/Montserrat.ttf")
SKORA = (238, 206, 172)
SKORA_AZJA = (236, 202, 166)
TUSZ = (40, 28, 24)
CZERWIEN = (188, 56, 48)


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


def stack(w, h, parts, seed=0):
    return Z0.stack(w, h, parts, seed=seed)


# ---------- arkusz lalki ----------
FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(64, 48, 36), fryzura="krotkie",
            stroj="koszula", gora=(76, 92, 118), dol=(56, 62, 76), koszula=(238, 234, 222),
            krawat=None, sluchawki=False, fartuch=False, rekaw=None, okulary=False, szkla=None, broda=False,
            wasy=False, buty=(42, 34, 30), kolnierzyk=(244, 240, 230), pas=None, okulary_kolor=(36, 30, 28),
            szer=1.0, nogi=0, siwe=False, ziarno="", kapelusz=None, tylem=False, paski=None, smar=False, szelki=None)

# opisy lalek filmu: klucz → zmiany względem BAZA (wypełnia zestaw filmu)
LALKI = {}
KAT = [None]  # katalog pamięci arkuszy na dysku (ustaw())
_KOD = []


def ustaw(katalog):
    """Katalog, w którym leżą gotowe arkusze lalek (build/lalki filmu): lalka liczy się raz, potem wczytuje się od razu."""
    KAT[0] = Path(katalog)


def pamietaj(fn):
    """Arkusz z dysku pod kluczem z opisu lalki i kodu rigu; bez ustaw() liczy się za każdym razem."""
    def wrap(s, *a, **kw):
        if KAT[0] is None:
            return fn(s, *a, **kw)
        if not _KOD:
            _KOD.append("".join(inspect.getsource(f) for f in (_wlosy_tyl, _wlosy_przod, _nakrycie, _stroj, _twarz)))
        opis = _KOD[0] + inspect.getsource(fn) + repr(sorted(s.items(), key=str)) + repr(a) + repr(sorted(kw.items(), key=str))
        plik = KAT[0] / f"{fn.__name__.strip('_')}-{hashlib.sha1(opis.encode()).hexdigest()[:18]}.png"
        if plik.exists():
            return Image.open(plik).convert("RGBA")
        im = fn(s, *a, **kw)
        KAT[0].mkdir(parents=True, exist_ok=True)
        tmp = plik.with_suffix(f".{random.randint(0, 10 ** 9)}.tmp.png")
        im.save(tmp)
        tmp.replace(plik)
        return im
    wrap.__name__, wrap.__wrapped__ = fn.__name__, fn
    return wrap


def spec(key):
    s = dict(BAZA)
    s.update(LALKI[key])
    return s


def _wlosy_tyl(s, parts):
    """Włosy za głową (kładą się pod twarzą)."""
    h, fr = s["wlosy"], s["fryzura"]
    if fr == "fala":
        parts.append((poly([(106, 110), (198, 108), (204, 174), (186, 198), (118, 198), (100, 170)]), h, dict(edge=2)))
    elif fr == "krecone":
        parts.append((_kolka([(104, 128), (106, 154), (196, 148), (194, 124)], 18), h, dict(edge=2)))
    elif fr == "bob":
        parts.append((poly([(104, 104), (126, 74), (176, 70), (202, 98), (204, 168), (186, 176), (116, 178), (100, 168)]), h, dict(edge=2)))
    elif fr == "kok":
        parts += [(ell(122, 70, 21, 19), h, dict(edge=2)), (poly([(108, 100), (192, 96), (190, 132), (110, 150)]), h, dict(edge=1))]
    elif fr == "kucyki":
        parts += [(ell(101, 150, 13, 26), h, dict(edge=2)), (ell(203, 146, 12, 24), h, dict(edge=2)),
                  (poly([(106, 108), (198, 106), (196, 142), (108, 146)]), h)]
    elif fr == "grzywa":
        parts.append((poly([(102, 100), (130, 68), (178, 64), (205, 96), (200, 134), (110, 166), (100, 146)]), h, dict(edge=2)))


def _wlosy_przod(s, parts):
    h, fr = s["wlosy"], s["fryzura"]
    if fr == "krotkie":
        parts.append((poly([(112, 120), (114, 90), (132, 74), (160, 68), (184, 78), (194, 100), (192, 112), (178, 98),
                            (150, 92), (126, 104)]), h, dict(edge=2)))
    elif fr == "zaczesane":
        parts.append((poly([(112, 122), (112, 90), (130, 70), (166, 62), (192, 74), (198, 98), (190, 106), (170, 90),
                            (146, 92), (124, 106)]), h, dict(kind="gladki", contrast=0.75, edge=2)))
    elif fr == "przedzialek":  # gęste włosy z przedziałkiem z boku i kosmykiem, który nie leży (Yokoi)
        parts += [(poly([(110, 128), (108, 92), (124, 70), (146, 62), (150, 76), (136, 96), (124, 112), (120, 132)]), h, dict(edge=2)),
                  (poly([(138, 66), (166, 56), (194, 68), (204, 96), (198, 116), (186, 98), (164, 92), (140, 98)]), h, dict(edge=2)),
                  (poly([(146, 66), (152, 44), (160, 60), (170, 48), (170, 68)]), h, dict(edge=1))]
    elif fr == "grzywa":  # długa grzywa zachodząca na czoło i ucho (grafik)
        parts.append((poly([(103, 158), (100, 108), (114, 78), (138, 60), (170, 58), (198, 74), (206, 104), (202, 120),
                            (192, 108), (180, 116), (168, 106), (156, 115), (144, 107), (132, 122), (128, 150), (118, 168)]),
                      h, dict(edge=2)))
    elif fr == "krecone":
        parts.append((_kolka([(114, 100), (126, 80), (146, 72), (168, 72), (186, 84), (194, 102), (112, 120)], 17), h, dict(edge=2)))
    elif fr == "jezyk":  # włosy krótko przystrzyżone, sterczące
        parts.append((poly([(112, 116), (112, 88), (118, 76), (126, 80), (132, 66), (140, 74), (150, 60), (157, 72), (168, 60),
                            (173, 73), (184, 66), (187, 80), (196, 82), (194, 104), (176, 92), (146, 90), (124, 102)]), h, dict(edge=2)))
    elif fr == "lysina":  # łysina z wianuszkiem nad uchem
        parts.append((poly([(106, 112), (112, 98), (126, 104), (128, 124), (122, 146), (108, 142)]), h, dict(edge=2)))
    elif fr == "bob":
        parts.append((poly([(106, 140), (106, 96), (128, 70), (166, 62), (198, 82), (204, 124), (196, 128), (190, 104), (166, 106),
                            (140, 104), (124, 118), (120, 158), (108, 164)]), h, dict(edge=2)))
    elif fr in ("kok", "kucyki"):
        parts.append((poly([(110, 126), (112, 90), (134, 72), (166, 66), (192, 80), (198, 106), (188, 104), (168, 88), (140, 90),
                            (122, 106)]), h, dict(edge=2)))
    else:  # fala
        parts.append((poly([(110, 124), (112, 90), (134, 72), (162, 66), (188, 78), (198, 104), (192, 116), (176, 96),
                            (150, 92), (124, 106)]), h, dict(edge=2)))


def _nakrycie(s, parts):
    """Nakrycie głowy — zawsze na końcu listy kawałków (uklad.bez_kapelusza zdejmuje je bez zmiany reszty arkusza)."""
    if not s.get("kapelusz"):
        return
    rodzaj, kol = s["kapelusz"][:2]
    opaska = s["kapelusz"][2] if len(s["kapelusz"]) > 2 else _shade(kol, 0.6)
    if rodzaj == "fedora":
        parts += [(poly([(112, 92), (120, 46), (144, 40), (156, 48), (170, 38), (190, 48), (194, 92)]), kol, dict(edge=2, shade=0.15)),
                  (poly([(112, 92), (114, 78), (192, 78), (194, 92)]), opaska, dict(edge=1)),
                  (poly([(86, 92), (118, 86), (190, 86), (222, 94), (214, 104), (150, 100), (92, 104)]), _shade(kol, 0.92), dict(edge=2))]
    elif rodzaj == "melonik":
        parts += [(poly([(116, 94), (116, 66), (130, 48), (154, 42), (178, 48), (190, 66), (190, 94)]), kol, dict(edge=2, shade=0.15)),
                  (poly([(114, 94), (114, 84), (192, 84), (192, 94)]), opaska),
                  (poly([(96, 92), (212, 92), (206, 104), (100, 104)]), _shade(kol, 0.9), dict(edge=2))]
    elif rodzaj == "czapka":  # czapka szofera, kierowcy albo policjanta: denko, otok, daszek
        parts += [(poly([(104, 82), (100, 62), (124, 50), (176, 48), (204, 58), (202, 80)]), kol, dict(edge=2, shade=0.1)),
                  (poly([(110, 98), (108, 80), (198, 78), (196, 96)]), opaska, dict(edge=1)),
                  (poly([(150, 96), (198, 92), (220, 104), (206, 112), (160, 106)]), _shade(kol, 0.5), dict(edge=2))]
    elif rodzaj == "robocza":  # miękka czapka robotnika z krótkim daszkiem
        parts += [(poly([(106, 104), (108, 74), (128, 56), (162, 52), (190, 66), (196, 98)]), kol, dict(edge=2, shade=0.12)),
                  (poly([(108, 104), (108, 94), (196, 90), (196, 100)]), opaska),
                  (poly([(160, 100), (196, 94), (216, 102), (206, 110), (166, 108)]), _shade(kol, 0.8), dict(edge=2))]
    elif rodzaj == "welna":  # wełniana czapka z pomponem (zima)
        parts += [(ell(150, 44, 14, 13), opaska, dict(edge=1)),
                  (poly([(106, 98), (112, 66), (134, 50), (168, 48), (190, 64), (198, 96)]), kol, dict(edge=2, shade=0.12)),
                  (poly([(102, 106), (104, 90), (200, 86), (202, 102)]), opaska, dict(edge=2))]
    elif rodzaj == "slomkowy":
        parts += [(poly([(118, 88), (124, 58), (182, 56), (190, 86)]), kol, dict(edge=2)),
                  (poly([(118, 88), (120, 78), (188, 76), (190, 86)]), opaska),
                  (poly([(82, 88), (228, 84), (222, 98), (88, 102)]), _shade(kol, 0.95), dict(edge=2))]


def _stroj(s, parts):
    """Nogi i tułów. Kroje: koszula · kamizelka · garnitur · dwurzedowy · kurtka · kombinezon · golf · sweter · sukienka."""
    L = s["nogi"]
    Y = lambda y: y + L if y >= BIODRO else y  # noqa: E731
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])  # noqa: E731
    sk, g, d_, buty, st = s["skora"], s["gora"], s["dol"], s["buty"], s["stroj"]
    tyl = s["tylem"]
    if s["kobieta"] and st == "sukienka":
        parts += [
            (PL([(112, 540), (136, 540), (134, 654), (116, 654)]), _shade(sk, 0.94)),
            (PL([(164, 540), (188, 540), (186, 654), (168, 654)]), _shade(sk, 0.88)),
            (PL([(108, 648), (140, 648), (150, 668), (148, 676), (108, 676)]), buty),
            (PL([(162, 648), (194, 648), (204, 668), (202, 676), (162, 676)]), _shade(buty, 0.9)),
            (PL([(92, 330), (208, 330), (228, 566), (72, 566)]), d_, dict(edge=2, shade=0.16)),
            (poly([(98, 204), (202, 204), (208, 336), (92, 336)]), g, dict(edge=2, shade=0.12)),
        ]
        if s.get("kolnierzyk"):
            parts += [(poly([(118, 200), (152, 208), (150, 232), (122, 226)]), s["kolnierzyk"]),
                      (poly([(152, 208), (186, 200), (182, 226), (154, 232)]), s["kolnierzyk"])]
        if s.get("fartuch"):
            parts.append((PL([(108, 330), (192, 330), (204, 540), (96, 540)]), (244, 240, 230), dict(kind="gladki", edge=2, contrast=0.6)))
        if s.get("pas"):
            parts.append((poly([(92, 326), (208, 326), (210, 342), (90, 342)]), s["pas"]))
        return
    parts += [
        (PL([(90, 404), (152, 404), (148, 654), (100, 654)]), d_, dict(edge=2, shade=0.14)),
        (PL([(150, 404), (210, 404), (206, 654), (156, 654)]), _shade(d_, 0.9), dict(edge=2, shade=0.14)),
        (PL([(92, 648), (146, 648), (166, 664), (162, 676), (92, 676)]), buty),
        (PL([(154, 648), (208, 648), (228, 664), (224, 676), (154, 676)]), _shade(buty, 0.9)),
    ]
    dl = 452 if st in ("garnitur", "kurtka", "dwurzedowy") else 420
    parts.append((poly([(94, 204), (206, 204), (214, 300), (222, dl), (78, dl), (86, 300)]),
                  s["koszula"] if st == "kamizelka" else g, dict(edge=2, shade=0.14)))
    if s.get("paski"):  # poprzeczne paski na koszuli albo swetrze
        for y in range(226, dl - 16, 30):
            z = 94 - (y - 204) * 0.07
            parts.append((poly([(z, y), (300 - z, y), (300 - z + 1, y + 12), (z - 1, y + 12)]), s["paski"], dict(cien=0.2)))
    if st == "kombinezon":
        parts += [(poly([(82, 384), (218, 384), (220, 402), (80, 402)]), _shade(g, 0.72), dict(edge=1)),
                  (PL([(104, 500), (142, 500), (140, 556), (106, 556)]), _shade(d_, 0.86), dict(edge=1)),
                  (PL([(162, 500), (200, 500), (198, 556), (164, 556)]), _shade(d_, 0.8), dict(edge=1))]
        if not tyl:
            parts += [(rbox(149, 214, 155, 384), (196, 190, 176), dict(kind="gladki")),
                      (poly([(116, 200), (152, 210), (146, 240), (118, 228)]), _shade(g, 1.16), dict(edge=1)),
                      (poly([(152, 210), (188, 200), (186, 228), (158, 240)]), _shade(g, 1.16), dict(edge=1)),
                      (rbox(166, 262, 198, 300), _shade(g, 0.86), dict(edge=1)), (rbox(166, 262, 198, 271), _shade(g, 0.74), dict(edge=1))]
    elif st == "kamizelka":
        parts.append((poly([(104, 214), (196, 214), (204, 420), (96, 420)]), g, dict(edge=2, shade=0.12)))
        if s.get("krawat") and not tyl:
            parts.append((poly([(144, 206), (160, 206), (158, 216), (146, 216)]), s["krawat"], dict(edge=1)))
    elif st in ("garnitur", "kurtka", "dwurzedowy") and not tyl:
        parts.append((poly([(126, 204), (176, 204), (152, 262)]), s["koszula"]))
        if s.get("krawat"):
            parts.append((poly([(146, 212), (158, 212), (162, 290), (152, 304), (142, 290)]), s["krawat"], dict(edge=1)))
        kl = _shade(g, 1.22 if st == "kurtka" else 0.84)
        if st == "dwurzedowy":  # szerokie klapy, dwa rzędy guzików, zakładka (prezes starszy)
            parts += [(poly([(152, 280), (196, 296), (204, 450), (152, 450)]), _shade(g, 0.94), dict(edge=1)),
                      (poly([(108, 204), (134, 204), (156, 280), (128, 322), (100, 262)]), kl, dict(edge=1)),
                      (poly([(168, 204), (196, 204), (202, 262), (178, 320), (156, 280)]), kl, dict(edge=1))]
        else:
            parts += [(poly([(118, 204), (138, 204), (152, 274), (138, 306), (112, 254)]), kl, dict(edge=1)),
                      (poly([(164, 204), (186, 204), (190, 254), (164, 306), (152, 274)]), kl, dict(edge=1))]
    elif st in ("garnitur", "kurtka", "dwurzedowy"):  # plecy marynarki: kołnierz, szew, rozcięcie
        parts += [(poly([(118, 198), (184, 198), (188, 216), (152, 222), (114, 216)]), _shade(g, 0.84), dict(edge=1)),
                  (rbox(149, 222, 152, 404), _shade(g, 0.8), dict(kind="gladki", rough=0.5)),
                  (poly([(150, 404), (156, dl - 2), (146, dl - 2)]), _shade(g, 0.5))]
    elif st == "golf":
        parts.append((poly([(126, 184), (178, 184), (184, 212), (120, 212)]), _shade(g, 0.92), dict(edge=2)))
    elif st == "koszula" and not tyl:
        parts += [(poly([(124, 200), (152, 212), (144, 236), (122, 222)]), _shade(g, 1.08), dict(edge=1)),
                  (poly([(152, 212), (180, 200), (182, 222), (160, 236)]), _shade(g, 1.08), dict(edge=1))]
        if s.get("krawat"):
            parts.append((poly([(146, 212), (158, 212), (162, 310), (152, 324), (142, 310)]), s["krawat"], dict(edge=1)))
    if s.get("szelki"):
        parts += [(_band((112, 204), (124, 420), 10), s["szelki"], dict(edge=1)), (_band((190, 204), (180, 420), 10), s["szelki"], dict(edge=1))]
    if s.get("fartuch"):
        parts.append((PL([(104, 270), (196, 270), (206, 520), (94, 520)]), s["fartuch"] if isinstance(s["fartuch"], tuple)
                      else (240, 234, 220), dict(kind="gladki", edge=2, contrast=0.6)))


@pamietaj
def _korpus_img(s, seed_spec=None, twarz=True, skaluj=True):
    """Arkusz lalki: nogi, tułów z gniecionego kartonu, szyja, głowa 3/4 z nosem, fryzura, nakrycie głowy.
    twarz=False — bez oczu, brwi, okularów i ust (twarz rysuje _twarz() dla każdej miny). tylem=True w opisie — widok
    zza pleców: tył głowy z włosami, uszy po obu stronach, plecy stroju, bez twarzy."""
    w, h = FIG_W, FIG_H + s["nogi"]
    sk, g, st = s["skora"], s["gora"], s["stroj"]
    parts = []
    if not s["tylem"]:
        _wlosy_tyl(s, parts)
    parts.append((rbox(136, 158, 166, 216), _shade(sk, 0.92)))  # szyja
    _stroj(s, parts)
    if s["tylem"]:
        hw = s["wlosy"]
        parts += [(ell(115, 134, 8, 13), _shade(sk, 0.95)), (ell(189, 134, 8, 13), _shade(sk, 0.92)),
                  (ell(152, 130, 37, 47), sk, dict(kind="gladki", contrast=0.6, edge=2)),
                  (poly([(112, 142), (110, 98), (128, 72), (154, 64), (180, 72), (194, 98), (192, 142), (180, 160), (166, 154),
                         (152, 164), (138, 154), (124, 160)]), hw, dict(edge=2, shade=0.1))]
        if s["fryzura"] == "przedzialek":
            parts.append((poly([(160, 74), (172, 54), (173, 68), (192, 58), (182, 80)]), hw, dict(edge=1)))  # kosmyk odstaje w bok
    else:
        parts += [(ell(118, 132, 9, 13), _shade(sk, 0.95)),
                  (ell(152, 128, 38, 48), sk, dict(kind="gladki", contrast=0.6, edge=2)),
                  (poly([(184, 112), (200, 138), (186, 146)]), sk, dict(kind="gladki", contrast=0.6))]
        _wlosy_przod(s, parts)
        if s.get("sluchawki"):
            parts += [(ell(112, 130, 14, 22), (48, 52, 62), dict(edge=2)),
                      (poly([(110, 108), (118, 66), (154, 54), (186, 66), (194, 100), (184, 102), (176, 74), (154, 64), (126, 74),
                             (118, 110)]), (54, 58, 68), dict(edge=1))]
        if s.get("broda"):
            parts.append((poly([(140, 160), (176, 150), (194, 148), (190, 176), (172, 202), (150, 196), (136, 180)]), s["wlosy"], dict(edge=1)))
        if s.get("wasy") or s.get("broda"):
            parts.append((poly([(160, 154), (192, 148), (190, 157), (166, 160)]), _shade(s["wlosy"], 0.8)))
    _nakrycie(s, parts)

    src = seed_spec or s
    zi = src.get("ziarno") or str(sorted(src.items(), key=str))
    im = stack(w, h, [_bez_cienia(p) for p in parts], seed=(sum(map(ord, zi)) * 13) % 997 + 17)
    d = ImageDraw.Draw(im)
    if not s["tylem"]:
        # miękki rumieniec papierowy
        blush = Image.new("L", (w, h), 0)
        ImageDraw.Draw(blush).ellipse([160, 136, 184, 152], fill=72 if s["kobieta"] else 38)
        tint = Image.new("RGBA", (w, h), (220, 110, 100, 0))
        tint.putalpha(blush.filter(ImageFilter.GaussianBlur(4)))
        im.alpha_composite(tint)
        guzik = _shade(g, 0.55) + (230,)
        if st in ("garnitur", "kurtka"):
            for yy in (316, 360, 404):
                d.ellipse([146, yy, 154, yy + 8], fill=guzik)
        elif st == "dwurzedowy":
            for yy in (336, 376, 416):
                for xx in (134, 170):
                    d.ellipse([xx, yy, xx + 9, yy + 9], fill=ZLOTY_GUZIK if s.get("guziki") == "zlote" else guzik)
    if twarz:
        _twarz(im, s)
    if skaluj and s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


def _bez_cienia(p):
    """Kawałki z opcją klocków `cien` (tylko sklej ją zna) dla silnikowego stack()."""
    if len(p) > 2 and "cien" in p[2]:
        return (p[0], p[1], {k: v for k, v in p[2].items() if k != "cien"})
    return p


MINY = ("neutral", "radosc", "zdziwienie", "zlosc", "strach", "placz")
SZYJA_V = 200  # obrót głowy (skinienia) wokół szyi: punkt (151, SZYJA_V) arkusza korpusu
ZLOTY_GUZIK = (206, 168, 84, 240)


def _twarz(im, s, mina="neutral", oczy="otwarte", usta=None):
    """Oczy-kreski, brwi, okulary i usta na arkuszu korpusu (Wytyczne 1.37: cztery miny, mrugnięcie, mowa).
    mina: neutral · radosc (oczy-łuki, uśmiech) · zdziwienie (brwi w górę, „O”) · zlosc (brwi w dół, usta w podkówkę);
    oczy: otwarte | zamkniete (mrugnięcie); usta: None (z miny) | "mowi" (otwarte w mowie)."""
    if s.get("tylem"):
        return im
    if s.get("szkla"):  # przyciemniane szkła pod oprawkami
        war = Image.new("RGBA", im.size, (0, 0, 0, 0))
        for cx in (137, 171):
            ImageDraw.Draw(war).ellipse([cx - 14, 111, cx + 14, 138], fill=tuple(s["szkla"]))
        im.alpha_composite(war)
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


@pamietaj
def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    rek = s["rekaw"] or (s["koszula"] if s["stroj"] == "kamizelka" else s["gora"])
    mankiet = s["koszula"] if s["stroj"] in ("garnitur", "dwurzedowy") else _shade(rek, 0.8)
    parts = [(ell(55, 26, 25, 23), rek), (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2))]
    if s.get("paski"):
        parts += [(poly([(34, y), (76, y), (75, y + 11), (35, y + 11)]), s["paski"]) for y in range(52, 190, 30)]
    if s["rekaw"] == s["skora"]:  # krótki rękaw: goła ręka wystaje z rękawka stroju
        parts.append((poly([(30, 18), (80, 18), (78, 92), (32, 92)]), s["gora"], dict(edge=2, shade=0.15)))
    else:
        parts.append((poly([(38, 196), (72, 196), (74, 212), (36, 212)]), mankiet))
    parts.append((ell(56, 230, 15, 19), s["skora"], dict(kind="gladki", contrast=0.6)))
    im = stack(w, h, parts, seed=41 + sum(rek))
    if s.get("smar"):  # smuga smaru na dłoni (konserwator)
        war = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(war)
        # jedna ukośna smuga przez dłoń, cieńsza ku końcowi, i plama na mankiecie (dwie kreski wyglądały jak oczy)
        d.polygon([(43, 234), (47, 226), (58, 222), (70, 216), (69, 221), (59, 230), (49, 238)], fill=(46, 40, 38, 225))
        d.polygon([(52, 243), (62, 236), (64, 238), (55, 246)], fill=(46, 40, 38, 120))
        d.polygon([(58, 203), (70, 199), (71, 206), (62, 209)], fill=(46, 40, 38, 170))
        im.alpha_composite(war.filter(ImageFilter.GaussianBlur(0.8)))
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
        self.body = Sprite(body, f"lalka-{key}", rim=2, clean=False, crop=False)
        self.arm = Sprite(arm, f"reka-{key}", rim=2, clean=False, crop=False)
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
            self._tulow[siedzi] = Sprite(im, f"tulow-{self.key}-{int(siedzi)}", rim=0, clean=False, crop=False)
        return self._tulow[siedzi]

    def glowa(self, mina="neutral", oczy="otwarte", usta=None):
        """Głowa z szyją (do SZYJA_V + 4) w wariancie miny; arkusz tej samej wielkości co korpus (crop=False)."""
        kl = (mina, oczy, usta)
        if kl not in self._glowy:
            im = _twarz(self._arkusz_bazy().copy(), self.s, mina, oczy, usta)
            im = _wiersze(_z_rantem(self._szer(im)), 0, SZYJA_V + 4)
            self._glowy[kl] = Sprite(im, f"glowa-{self.key}-{mina}-{oczy}-{usta}", rim=0, clean=False, crop=False)
        return self._glowy[kl]

    @property
    def siedzi(self):
        if self._siedzi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, BIODRO + 10, im.size[0], im.size[1]], fill=(0, 0, 0, 0))
            self._siedzi = Sprite(im, f"lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
        return self._siedzi

    @property
    def nogi(self):
        if self._nogi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, 0, im.size[0], BIODRO], fill=(0, 0, 0, 0))
            self._nogi = Sprite(im, f"lalka-nogi-{self.key}", rim=2, clean=False, crop=False)
        return self._nogi


@lru_cache(None)
def figura(key):
    return Figura(key)
