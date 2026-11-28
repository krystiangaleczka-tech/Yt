"""Zestaw Shortsa „Grunwald 1410” (teatr papierowy w pionie 9:16): rama teatru w pionie, papierowa mapa wybrzeża Bałtyku,
lalki średniowieczne (krzyżacy, rycerze polscy i litewscy, królowie, Jadwiga, książę Konrad, Prusowie, heroldowie,
sekretarz), zamek w Malborku, Gdańsk, kufer z zamkiem na sprężynie, chorągwie, pole bitwy, Rynek w Krakowie.

Wszystko wycinane kodem na nowo (Wytyczne 1.33: każdy film ma własne dekoracje). Z poprzednich filmów bierze się tylko
silnik: papier.py (tu w pionie 720 × 1280), prymitywy papieru z output/pierwszy-cesarz/zestaw.py (faktura, darty brzeg,
klejenie kawałków, nitki, wysuwanie) i układ arkusza lalki z „Bonnie and Clyde” / „Szamila” (korpus 300 × 690, ręka na
zawiasie w barku), żeby lalka składała się tymi samymi liczbami (scena_gr.lalka).
"""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # papier.py w pionie ma pierwszeństwo przed papier.py „Pierwszego cesarza”
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import papier  # noqa: E402
import zestaw as Z0  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401
from zestaw import (FONT_PL, PL_IDX, ell, glow, glue, glyphs, hang, over, paper, piece, poly, rise, rough_mask,  # noqa: E402,F401
                    stack, texture)

assert papier.W == 720, "zestaw_gr musi używać pionowego papier.py (output/grunwald)"


def tr(txt):
    """Napisy w kadrze są po angielsku (wersja EN, Wytyczne 1.13)."""
    return txt


Z0.tr = tr
P = Z0.P
P.mapa = 0.80
GOLD = (210, 168, 82)
BOLD_IDX = 1  # Baskerville Bold: napisy grube, czytelne na telefonie (reżyser 29.11: „muszą być grubsze napisy i większe”)
INK = (40, 28, 24)
SKORA = (238, 206, 172)
STAL = (172, 176, 184)
STAL_C = (120, 124, 134)
BIEL = (240, 236, 224)
CZERN = (34, 30, 30)
CZERWIEN = (182, 38, 40)
ZAKON = (236, 232, 220)  # biały płaszcz Zakonu

# otwór sceny w kadrze 720 × 1280 (reszta: lambrekin u góry, przód sceny i napisy na dole)
OTWOR = (22, 118, 698, 1000)  # reżyser 28.11: scena dłuższa w dół, napisy pod lampkami rampy
LAMPKI_DOL = OTWOR[3] + 38  # dolna krawędź lampek rampy
# szyld na dole (reżyser 29.11: „pomniejsz paper theatre… zmień ten napis na Paper History”)
SZYLD, SZYLD_ROZMIAR, SZYLD_Y = "Paper History", 22, 1244
# pasek napisów pośrodku między lampkami a szyldem (reżyser 29.11: „żeby ten prostokąt był po równo między tymi żółtymi
# kropkami a napisem”)
NAPIS_SRODEK = (LAMPKI_DOL + SZYLD_Y - SZYLD_ROZMIAR / 2) / 2
SRODEK = ((OTWOR[0] + OTWOR[2]) / 2, (OTWOR[1] + OTWOR[3]) / 2)


def rect(x0, y0, x1, y1):
    return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def _shade(c, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in c)


def _band(p0, p1, wd):
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L * wd / 2, (x1 - x0) / L * wd / 2
    return poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])


def _kolka(pts, r):
    return lambda d, s: [d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255) for x, y in pts]


def krzyz(cx, cy, r, wd):
    """Krzyż równoramienny (krzyż Zakonu) jako jeden kształt."""
    return lambda d, s: [d.rectangle([(cx - r) * s, (cy - wd / 2) * s, (cx + r) * s, (cy + wd / 2) * s], fill=255),
                         d.rectangle([(cx - wd / 2) * s, (cy - r) * s, (cx + wd / 2) * s, (cy + r) * s], fill=255)]


def orzel(cx, cy, r):
    """Biały orzeł w uproszczeniu wycinanki: tułów, skrzydła w górę, głowa w prawo, korona."""
    k = r / 50.0
    P_ = lambda pts: [(cx + x * k, cy + y * k) for x, y in pts]
    ciało = P_([(-10, -18), (10, -18), (14, 20), (6, 40), (-6, 40), (-14, 20)])
    lewe = P_([(-10, -14), (-48, -34), (-46, -8), (-38, 6), (-14, 10)])
    prawe = P_([(10, -14), (48, -34), (46, -8), (38, 6), (14, 10)])
    glowa = P_([(-4, -18), (4, -34), (16, -30), (12, -22), (6, -18)])
    ogon = P_([(-12, 34), (12, 34), (18, 52), (0, 44), (-18, 52)])
    return lambda d, s: [d.polygon([(x * s, y * s) for x, y in pts], fill=255) for pts in (ciało, lewe, prawe, glowa, ogon)]


def pogon(cx, cy, r):
    """Pogoń (biały jeździec z mieczem nad głową) w uproszczeniu wycinanki: koń w biegu w lewo i jeździec."""
    k = r / 50.0
    P_ = lambda pts: [(cx + x * k, cy + y * k) for x, y in pts]
    kon = P_([(-40, 0), (-30, -14), (-6, -12), (18, -12), (34, -26), (44, -22), (38, -8), (26, 2), (30, 26), (22, 26), (16, 6),
              (-14, 8), (-24, 26), (-32, 26), (-24, 4), (-44, 14)])
    jezdziec = P_([(0, -14), (10, -14), (12, -34), (6, -42), (-2, -34)])
    miecz = P_([(4, -40), (8, -42), (-22, -60), (-26, -58)])
    return lambda d, s: [d.polygon([(x * s, y * s) for x, y in pts], fill=255) for pts in (kon, jezdziec, miecz)]


# ---------- lalki średniowieczne (geometria arkusza jak w „Bonnie and Clyde” i „Szamilu”) ----------

FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(70, 50, 36), fryzura="krotkie", glowa=None, glowa_kolor=(60, 56, 54),
            stroj="szata", gora=(120, 40, 40), dol=(120, 40, 40), plaszcz=None, herb=None, herb_kolor=BIEL, nogi_kolor=STAL,
            buty=(60, 44, 34), wasy=False, broda=False, szer=1.0, nogi=0, oczy="otwarte", rekaw=None, pas=None, futro=None,
            usta=None, siwe=False)

LALKI = {
    # książę Konrad Mazowiecki (1226): czerwona szata z futrem, książęca czapka z gronostajem, broda
    "konrad": dict(stroj="szata", gora=(160, 40, 44), dol=(160, 40, 44), futro=(244, 240, 230), glowa="czapka_ksiazeca",
                   glowa_kolor=(170, 36, 40), broda=True, wlosy=(110, 74, 44), szer=1.04, pas=GOLD),
    # rycerze Zakonu: biały płaszcz z czarnym krzyżem na kolczudze i zbroi, hełm garnczkowy
    "krzyzak": dict(stroj="zbroja", gora=ZAKON, dol=ZAKON, plaszcz=ZAKON, herb="krzyz", herb_kolor=CZERN, glowa="helm",
                    glowa_kolor=STAL, rekaw=STAL, szer=1.04),
    "krzyzak_twarz": dict(stroj="zbroja", gora=ZAKON, dol=ZAKON, plaszcz=ZAKON, herb="krzyz", herb_kolor=CZERN, glowa="kaptur_kolczy",
                          glowa_kolor=STAL, rekaw=STAL, broda=True, wlosy=(150, 110, 70), szer=1.04),
    # Prusowie: futra, gołe łydki w owijaczach, długie włosy
    "prus": dict(stroj="futro", gora=(132, 100, 66), dol=(132, 100, 66), fryzura="dlugie", wlosy=(150, 112, 62), broda=True,
                 nogi_kolor=(204, 180, 140), buty=(110, 84, 56), rekaw=SKORA, szer=1.06),
    "prus2": dict(stroj="futro", gora=(110, 86, 60), dol=(110, 86, 60), fryzura="dlugie", wlosy=(90, 64, 40), wasy=True,
                  nogi_kolor=(204, 180, 140), buty=(110, 84, 56), rekaw=SKORA, szer=1.0),
    # królowa Jadwiga (1386, ok. 12 lat): złote włosy, korona, welon, niebieska suknia ze złotem
    "jadwiga": dict(kobieta=True, stroj="suknia", gora=(52, 84, 150), dol=(52, 84, 150), fryzura="dlugie_jasne",
                    wlosy=(222, 182, 96), glowa="korona", glowa_kolor=GOLD, pas=GOLD, szer=0.92),
    # Jagiełło jako wielki książę litewski (1386): czerwony płaszcz, kołpak z futrem, ciemne włosy, wąsik
    "jogaila": dict(stroj="szata", gora=(150, 34, 36), dol=(150, 34, 36), futro=(96, 70, 50), glowa="kolpak",
                    glowa_kolor=(150, 34, 36), wlosy=(52, 38, 30), wasy=True, pas=GOLD),
    # Jagiełło jako król Polski pod Grunwaldem: zbroja, czerwony wapenrok z białym orłem, korona
    "jagiello": dict(stroj="zbroja", gora=CZERWIEN, dol=CZERWIEN, herb="orzel", herb_kolor=BIEL, glowa="korona",
                     glowa_kolor=GOLD, wlosy=(52, 38, 30), wasy=True, rekaw=STAL, szer=1.02),
    # sekretarz Zbigniew Oleśnicki: czarna sutanna, biała komża przy szyi, piuska
    "olesnicki": dict(stroj="szata", gora=(38, 34, 40), dol=(38, 34, 40), glowa="piuska", glowa_kolor=(30, 28, 32),
                      wlosy=(90, 66, 44), szer=0.92, kolnierz=BIEL),
    # heroldowie krzyżaccy: tabardy z orłem cesarskim (czarny na złotym) i gryfem (czerwony na białym)
    "herold1": dict(stroj="tabard", gora=(222, 182, 70), dol=(70, 60, 56), herb="orzel", herb_kolor=CZERN, glowa="beret",
                    glowa_kolor=(40, 36, 36), wlosy=(120, 84, 50)),
    "herold2": dict(stroj="tabard", gora=(238, 232, 220), dol=(70, 60, 56), herb="gryf", herb_kolor=(190, 40, 40), glowa="beret",
                    glowa_kolor=(150, 30, 34), wlosy=(60, 44, 34), wasy=True),
    # rycerze polscy i litewscy
    "polak": dict(stroj="zbroja", gora=CZERWIEN, dol=CZERWIEN, herb="orzel", herb_kolor=BIEL, glowa="lebka", glowa_kolor=STAL,
                  rekaw=STAL, wasy=True, wlosy=(80, 56, 40)),
    "litwin": dict(stroj="zbroja", gora=(150, 34, 36), dol=(150, 34, 36), herb="pogon", herb_kolor=BIEL, glowa="kolpak_stal",
                   glowa_kolor=STAL, rekaw=(120, 92, 66), wasy=True, wlosy=(70, 50, 36), szer=0.98),
    # Wielki Mistrz Ulrich von Jungingen: zbroja, płaszcz Zakonu, złoty krzyż na czarnym (krzyż wielkiego mistrza)
    "mistrz": dict(stroj="zbroja", gora=ZAKON, dol=ZAKON, plaszcz=ZAKON, herb="krzyz_mistrza", herb_kolor=CZERN, glowa="helm_korona",
                   glowa_kolor=STAL, rekaw=STAL, szer=1.08),
    # 1525: Zygmunt Stary i Albrecht Hohenzollern
    "zygmunt": dict(stroj="szata", gora=(150, 30, 36), dol=(150, 30, 36), futro=(244, 240, 230), glowa="korona",
                    glowa_kolor=GOLD, wlosy=(200, 196, 190), broda=False, siwe=True, pas=GOLD, szer=1.06),
    "albrecht": dict(stroj="szata", gora=(36, 32, 36), dol=(36, 32, 36), plaszcz=(36, 32, 36), herb="krzyz", herb_kolor=ZAKON,
                     glowa=None, wlosy=(120, 80, 44), broda=True, szer=1.02),
}


def spec(key):
    out = dict(BAZA)
    out.update(LALKI[key])
    return out


def _glowa(s, parts):
    """Nakrycie głowy (rysowane na korpusie, po włosach)."""
    k, c = s["glowa"], s["glowa_kolor"]
    dark = _shade(c, 0.66)
    if k == "korona":
        parts += [(poly([(116, 96), (116, 62), (130, 80), (140, 54), (153, 78), (166, 54), (176, 80), (190, 62), (190, 96)]), c,
                   dict(kind="gladki", edge=2, contrast=1.2)),
                  (ell(140, 86, 5, 5), (190, 40, 50)), (ell(166, 86, 5, 5), (40, 90, 170))]
    elif k == "czapka_ksiazeca":
        parts += [(poly([(112, 98), (116, 58), (140, 40), (176, 42), (196, 62), (196, 98)]), c, dict(edge=2)),
                  (poly([(106, 84), (200, 84), (202, 104), (104, 104)]), (244, 240, 230), dict(kind="gladki", contrast=0.6))]
    elif k == "kolpak":
        parts += [(poly([(112, 92), (118, 44), (152, 30), (186, 44), (194, 92)]), c, dict(edge=2)),
                  (poly([(104, 80), (202, 80), (204, 106), (102, 106)]), (96, 70, 50), dict(contrast=1.2))]
    elif k == "kolpak_stal":  # szyszak / kołpak stalowy Litwinów
        parts += [(poly([(112, 98), (118, 58), (153, 28), (188, 58), (194, 98)]), c, dict(kind="gladki", contrast=1.2, edge=2)),
                  (rect(108, 90, 198, 104), STAL_C), (rect(150, 12, 156, 34), STAL_C)]
    elif k == "lebka":  # łebka z kolczym czepcem: twarz widać
        parts += [(poly([(108, 100), (112, 64), (153, 40), (194, 64), (198, 100)]), c, dict(kind="gladki", contrast=1.2, edge=2)),
                  (poly([(104, 120), (110, 96), (120, 96), (118, 176), (106, 186)]), STAL_C)]
    elif k == "kaptur_kolczy":  # kaptur kolczy: twarz w owalu
        parts += [(poly([(104, 186), (100, 110), (118, 70), (153, 58), (190, 70), (204, 110), (202, 186)]), c,
                   dict(kind="gladki", contrast=1.4))]
    elif k in ("helm", "helm_korona"):  # hełm garnczkowy: płaskie dno, szczelina na oczy, otwory oddechowe
        parts += [(poly([(108, 172), (106, 80), (114, 60), (192, 60), (200, 80), (198, 172)]), c, dict(kind="gladki", contrast=1.2, edge=2)),
                  (rect(116, 112, 200, 122), (24, 22, 26)), (rect(150, 60, 158, 172), STAL_C)]
        if k == "helm_korona":
            parts += [(poly([(112, 64), (112, 40), (126, 54), (140, 32), (153, 52), (166, 32), (180, 54), (194, 40), (194, 64)]), GOLD,
                       dict(kind="gladki", edge=2))]
    elif k == "piuska":
        parts += [(ell(150, 80, 40, 18), c)]
    elif k == "beret":
        parts += [(ell(146, 80, 54, 20), c, dict(edge=2)), (poly([(176, 72), (214, 56), (206, 76)]), (240, 236, 220))]


def _wlosy(s, parts, tyl):
    h, fr = s["wlosy"], s["fryzura"]
    if tyl:
        if fr in ("dlugie", "dlugie_jasne"):
            parts.append((poly([(104, 110), (198, 104), (210, 250 if fr == "dlugie_jasne" else 220), (180, 236),
                                (150, 180), (120, 236), (96, 250 if fr == "dlugie_jasne" else 220)]), h, dict(edge=2)))
        return
    if fr in ("krotkie", "dlugie", "dlugie_jasne"):
        parts.append((poly([(110, 124), (112, 90), (132, 74), (162, 68), (188, 78), (198, 104), (192, 114), (176, 98), (150, 92),
                            (124, 106)]), h))


def _herb(s, parts, cx, cy, r):
    hb, c = s["herb"], s["herb_kolor"]
    if hb == "krzyz":
        parts.append((krzyz(cx, cy, r, r * 0.42), c, dict(kind="gladki", rough=0.8)))
    elif hb == "krzyz_mistrza":
        parts += [(krzyz(cx, cy, r, r * 0.46), c, dict(kind="gladki", rough=0.8)),
                  (krzyz(cx, cy, r * 0.7, r * 0.16), GOLD, dict(kind="gladki", rough=0.6))]
    elif hb == "orzel":
        parts.append((orzel(cx, cy, r), c, dict(kind="gladki", rough=0.8)))
    elif hb == "pogon":
        parts.append((pogon(cx, cy + 6, r * 0.9), c, dict(kind="gladki", rough=0.8)))
    elif hb == "gryf":
        parts.append((poly([(cx - r * 0.5, cy + r), (cx - r * 0.6, cy - r * 0.2), (cx - r * 0.1, cy - r), (cx + r * 0.5, cy - r * 0.6),
                            (cx + r * 0.2, cy - r * 0.1), (cx + r * 0.6, cy + r * 0.3), (cx + r * 0.2, cy + r)]), c,
                      dict(kind="gladki", rough=0.8)))


def _korpus_img(s):
    L = s["nogi"]
    w, h = FIG_W, FIG_H + L
    Y = lambda y: y + L if y >= BIODRO else y
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])
    parts = []
    st, g, d_ = s["stroj"], s["gora"], s["dol"]
    if s["plaszcz"]:  # płaszcz za plecami, do kostek
        parts.append((PL([(96, 206), (204, 206), (236, 650), (64, 650)]), s["plaszcz"], dict(edge=2, shade=0.18)))
    if s["glowa"] == "korona" and s["kobieta"]:  # welon za głową
        parts.append((poly([(104, 96), (96, 300), (124, 270), (128, 140)]), (246, 244, 236), dict(kind="gladki", contrast=0.5)))
    _wlosy(s, parts, tyl=True)
    parts.append((rect(136, 158, 166, 216), _shade(s["skora"], 0.92)))  # szyja
    nk, buty = s["nogi_kolor"], s["buty"]
    if st in ("zbroja", "tabard", "futro"):
        parts += [(PL([(98, 404), (148, 404), (146, 654), (104, 654)]), nk, dict(kind="gladki", contrast=1.1, edge=1)),
                  (PL([(152, 404), (202, 404), (198, 654), (156, 654)]), _shade(nk, 0.9), dict(kind="gladki", contrast=1.1, edge=1)),
                  (PL([(94, 646), (150, 646), (170, 664), (166, 676), (94, 676)]), buty),
                  (PL([(150, 646), (204, 646), (226, 664), (222, 676), (150, 676)]), _shade(buty, 0.9))]
        if st == "zbroja":  # nakolanniki
            parts += [(ell(124, Y(520), 22, 18), STAL_C), (ell(178, Y(520), 22, 18), _shade(STAL_C, 0.92))]
        if st == "futro":  # owijacze
            for yy in (450, 500, 550, 600):
                parts += [(PL([(98, yy), (148, yy + 12), (148, yy + 20), (98, yy + 8)]), (120, 96, 66))]
    if st == "zbroja":
        # kolczuga pod spodem, wapenrok do kolan z herbem
        parts.append((poly([(92, 204), (208, 204), (214, 300), (212, 420), (88, 420), (86, 300)]), STAL, dict(kind="gladki", contrast=1.3)))
        parts.append((PL([(98, 216), (202, 216), (220, 540), (80, 540)]), g, dict(edge=2, shade=0.12)))
        _herb(s, parts, 150, 300, 48)
        parts.append((poly([(90, 394), (210, 394), (212, 410), (88, 410)]), (70, 50, 36)))
    elif st == "tabard":
        parts.append((PL([(94, 206), (206, 206), (214, 420), (86, 420)]), d_, dict(edge=2)))
        parts.append((PL([(100, 210), (200, 210), (204, 470), (96, 470)]), g, dict(edge=2)))
        _herb(s, parts, 150, 310, 50)
    elif st == "futro":
        parts.append((PL([(88, 204), (212, 204), (228, 470), (72, 470)]), g, dict(contrast=1.5, edge=3)))
        parts.append((poly([(84, 330), (216, 330), (218, 346), (82, 346)]), (80, 60, 40)))
    elif st == "szata":
        parts.append((PL([(90, 204), (210, 204), (234, 668), (66, 668)]), g, dict(edge=2, shade=0.16)))
        if s["futro"]:
            parts += [(poly([(96, 200), (204, 200), (206, 236), (152, 260), (94, 236)]), s["futro"], dict(contrast=0.7)),
                      (PL([(140, 236), (162, 236), (166, 668), (136, 668)]), s["futro"], dict(contrast=0.7))]
        if s["herb"]:
            _herb(s, parts, 150, 330, 46)
        if s.get("kolnierz"):
            parts.append((poly([(118, 200), (186, 200), (180, 226), (124, 226)]), s["kolnierz"], dict(kind="gladki", contrast=0.5)))
    elif st == "suknia":
        parts.append((PL([(96, 204), (204, 204), (240, 672), (60, 672)]), d_, dict(edge=2, shade=0.14)))
        parts.append((poly([(100, 204), (200, 204), (204, 330), (96, 330)]), g, dict(edge=2)))
        parts.append((poly([(118, 204), (184, 204), (176, 222), (126, 222)]), GOLD))
    if s["pas"] and st != "zbroja":
        parts.append((poly([(92, 330), (208, 330), (210, 344), (90, 344)]), s["pas"]))
    # głowa
    if s["glowa"] not in ("helm", "helm_korona"):
        parts += [(ell(118, 132, 9, 13), _shade(s["skora"], 0.95)),
                  (ell(152, 128, 38, 48), s["skora"], dict(kind="gladki", contrast=0.6)),
                  (poly([(184, 112), (200, 138), (186, 146)]), s["skora"], dict(kind="gladki", contrast=0.6))]
        _wlosy(s, parts, tyl=False)
        if s["broda"]:
            parts.append((poly([(140, 160), (176, 150), (194, 148), (190, 176), (172, 204), (150, 198), (136, 180)]), s["wlosy"]))
        if s["wasy"] or s["broda"]:
            parts.append((poly([(160, 154), (196, 148), (194, 158), (166, 160)]), _shade(s["wlosy"], 0.8)))
    _glowa(s, parts)
    im = stack(w, h, parts, seed=sum(map(ord, str(sorted(s.items())))) % 997)
    d = ImageDraw.Draw(im)
    if s["glowa"] not in ("helm", "helm_korona"):
        ink = INK + (235,)
        hair = s["wlosy"]
        if s["oczy"] == "otwarte":
            for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
                d.line([(x0 - 2, yy - 9), (x1 + 2, yy - 11 if x0 > 150 else yy - 10)], fill=_shade(hair, 0.8) + (240,), width=4)
                d.line([(x0, yy), (x1, yy)], fill=ink, width=3)
                d.ellipse([(x0 + x1) / 2 - 3.5 + 2, yy - 1, (x0 + x1) / 2 + 3.5 + 2, yy + 7], fill=ink)
        else:
            for x0, x1, yy in ((130, 144, 126), (164, 178, 124)):
                d.arc([x0, yy - 6, x1, yy + 6], 20, 160, fill=ink, width=3)
        d.line([(184, 128), (190, 140)], fill=_shade(s["skora"], 0.75) + (200,), width=2)
        blush = Image.new("L", (w, h), 0)
        ImageDraw.Draw(blush).ellipse([160, 136, 184, 152], fill=80 if s["kobieta"] else 36)
        blush = blush.filter(ImageFilter.GaussianBlur(4))
        tint = Image.new("RGBA", (w, h), (220, 110, 100, 0))
        tint.putalpha(blush)
        im.alpha_composite(tint)
        if s["kobieta"]:
            d.line([(164, 162), (176, 161)], fill=(180, 40, 50, 240), width=5)
        elif not (s["broda"] or s["wasy"]):
            d.line([(162, 162), (176, 160)], fill=ink, width=3)
        if s["usta"] == "o":
            d.ellipse([163, 160, 179, 180], fill=(70, 26, 26, 245), outline=INK + (235,), width=2)
    else:  # otwory oddechowe w hełmie
        for yy in range(132, 164, 9):
            for xx in (172, 182, 192):
                d.ellipse([xx - 2.5, yy - 2.5, xx + 2.5, yy + 2.5], fill=(28, 26, 30, 230))
    if st in ("szata", "suknia"):
        for x in range(92, 228, 22):  # fałdy szaty
            d.line([(150 + (x - 150) * 0.5, Y(360)), (x, Y(660))], fill=_shade(s["dol"], 0.7) + (130,), width=2)
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    rek = s["rekaw"] or s["gora"]
    parts = [(ell(55, 26, 25, 23), rek), (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2))]
    if s["stroj"] == "zbroja":
        parts += [(ell(55, 30, 28, 24), STAL_C, dict(kind="gladki", contrast=1.2)), (ell(55, 120, 20, 14), STAL_C)]
    if s["futro"] and s["stroj"] == "szata":
        parts.append((poly([(32, 190), (78, 190), (78, 214), (32, 214)]), s["futro"], dict(contrast=0.7)))
    dlon = STAL_C if s["stroj"] == "zbroja" else s["skora"]  # rękawica albo dłoń
    parts.append((ell(56, 230, 15, 19), dlon, dict(kind="gladki", contrast=0.6)))
    im = stack(w, h, parts, seed=31 + len(str(rek)))
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


class Figura:
    """Lalka: korpus i dwie ręce + liczby potrzebne do złożenia (bark, dłoń, stopa)."""

    def __init__(self, key):
        s = spec(key)
        self.key, self.s = key, s
        body = _korpus_img(s)
        arm = _ramie_img(s)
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

    @property
    def kleczy(self):
        """Korpus klęczący: nogi od kolan schowane, sylwetka niższa (hołd 1525)."""
        if getattr(self, "_kl", None) is None:
            im = _korpus_img(self.s).copy()
            a = im.getchannel("A")
            a.paste(0, (0, 560, im.size[0], im.size[1]))
            im.putalpha(a)
            self._kl = Sprite(im, f"lalka-kleczy-{self.key}", rim=2, clean=False, crop=False)
        return self._kl


def _siedzi(self):
    """Korpus jeźdźca: nogi od bioder schowane za koniem (siodło zasłania resztę)."""
    if getattr(self, "_sie", None) is None:
        im = _korpus_img(self.s).copy()
        a = im.getchannel("A")
        a.paste(0, (0, BIODRO + 40, im.size[0], im.size[1]))
        im.putalpha(a)
        self._sie = Sprite(im, f"lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
    return self._sie


Figura.siedzi = property(_siedzi)


@lru_cache(None)
def figura(key):
    return Figura(key)


# ---------- rekwizyty ----------

def _rek(name, w, h, parts, seed=0):
    return Sprite(stack(w, h, parts, seed=seed or sum(map(ord, name))), f"rek-{name}", rim=2, clean=False)


@lru_cache(None)
def rek(key):
    if key == "miecz":  # nagi miecz: ostrze w górę od rękojeści (uchwyt na dole arkusza)
        return _rek(key, 44, 300, [(poly([(16, 8), (22, 0), (28, 8), (28, 232), (16, 232)]), (214, 218, 222), dict(kind="gladki", contrast=0.6)),
                                   (rect(2, 230, 42, 242), GOLD), (rect(17, 242, 27, 286), (80, 54, 36)), (ell(22, 290, 8, 8), GOLD)])
    if key == "maczuga":
        return _rek(key, 60, 230, [(rect(24, 70, 36, 228), (120, 86, 54)), (ell(30, 50, 26, 46), (100, 72, 46), dict(contrast=1.4))])
    if key == "kopia":  # kopia rycerska, grot w prawo
        return _rek(key, 520, 40, [(poly([(10, 14), (470, 18), (470, 22), (10, 26)]), (150, 110, 70)),
                                   (poly([(462, 8), (516, 20), (462, 32)]), (190, 194, 200), dict(kind="gladki")),
                                   (poly([(60, 6), (100, 14), (100, 26), (60, 34)]), (60, 50, 50))])
    if key == "kopia_ulamana":  # ułamana kopia trzymana jak pałka: drzazgi u góry, uchwyt na dole arkusza
        return _rek(key, 40, 220, [(poly([(14, 216), (14, 30), (8, 12), (18, 22), (22, 2), (26, 20), (34, 8), (28, 32), (28, 216)]), (150, 110, 70)),
                                   (rect(12, 150, 30, 166), (90, 64, 42))])
    if key == "lina":  # zwój liny z pętlą
        return _rek(key, 160, 60, [(ell(36, 30, 30, 22), (186, 150, 96), dict(contrast=1.3)), (ell(36, 30, 14, 9), (120, 90, 60))])
    if key == "klepsydra":
        return _rek(key, 90, 140, [(rect(4, 4, 86, 16), (110, 76, 48)), (rect(4, 124, 86, 136), (110, 76, 48)),
                                   (poly([(14, 16), (76, 16), (48, 70), (76, 124), (14, 124), (42, 70)]), (226, 230, 232), dict(kind="gladki")),
                                   (poly([(22, 110), (68, 110), (74, 124), (16, 124)]), (214, 176, 100)),
                                   (poly([(34, 34), (56, 34), (46, 52)]), (214, 176, 100))])
    if key == "kropla":
        return _rek(key, 40, 56, [(poly([(20, 2), (34, 30), (32, 44), (20, 54), (8, 44), (6, 30)]), (150, 200, 236), dict(kind="gladki", edge=1))])
    if key == "para":  # kłąb pary z hełmu
        return _rek(key, 120, 90, [(_kolka([(30, 60), (56, 46), (84, 52), (70, 30), (44, 26)], 22), (244, 244, 244), dict(kind="gladki", edge=2))])
    if key == "kurz":
        return _rek(key, 200, 110, [(_kolka([(40, 80), (80, 62), (120, 70), (160, 80), (100, 40), (60, 46), (140, 46)], 30), (214, 196, 160),
                                     dict(edge=2))])
    if key == "ewangelia":
        return _rek(key, 90, 64, [(rect(4, 6, 86, 58), (120, 30, 30)), (rect(8, 10, 82, 54), (150, 40, 36)), (krzyz(45, 32, 14, 6), GOLD)])
    if key == "chusta":
        return _rek(key, 80, 60, [(poly([(4, 6), (76, 2), (70, 56), (10, 50)]), (240, 236, 226), dict(kind="gladki"))])
    raise KeyError(key)


@lru_cache(None)
def tag(txt, size=40, kolor=(240, 226, 194), farba=(48, 30, 24)):
    """Papierowa zawieszka z napisem (tabliczka ze słownika znaków, Wytyczne 1.20)."""
    f = ImageFont.truetype(FONT_PL, size * 2, index=BOLD_IDX)
    tw = int(f.getlength(txt) / 2)
    w, h = tw + int(size * 1.3), int(size * 1.7)
    parts = [(rect(4, 4, w - 4, h - 4), kolor, dict(kind="gladki", edge=4, contrast=1.3)),
             (glyphs(txt, size, FONT_PL, BOLD_IDX, (w / 2, h / 2 + 2), "mm"), farba, dict(kind="gladki", rough=0.4))]
    return Sprite(stack(w, h, parts, seed=len(txt)), f"zawieszka-{txt}-{size}", rim=2, clean=False)


@lru_cache(None)
def wstega(txt, w=420, h=96, kolor=(244, 240, 232), farba=(170, 40, 50)):
    """Wstęga z napisem (JUST MARRIED): pas z wcięciami na końcach."""
    f = ImageFont.truetype(FONT_PL, 2 * 34, index=BOLD_IDX)
    while f.getlength(txt) / 2 > w - 110:
        w += 20
    parts = [(poly([(4, 16), (40, 30), (40, 76), (4, 88), (22, 52)]), _shade(kolor, 0.85)),
             (poly([(w - 4, 16), (w - 40, 30), (w - 40, 76), (w - 4, 88), (w - 22, 52)]), _shade(kolor, 0.85)),
             (rect(30, 20, w - 30, 80), kolor, dict(kind="gladki", edge=3)),
             (glyphs(txt, 34, FONT_PL, BOLD_IDX, (w / 2, 52), "mm"), farba, dict(kind="gladki", rough=0.4))]
    return Sprite(stack(w, h, parts, seed=len(txt) + 3), f"wstega-{txt}", rim=2, clean=False)


@lru_cache(None)
def kufer(otwarty=False):
    """Kufer podróżny rycerzy (z wieczkiem, okucia); otwarty — wieczko odchylone do tyłu."""
    w, h = 220, 190
    parts = [(rect(14, 80, 206, 184), (120, 78, 46), dict(edge=2, contrast=1.2)), (rect(14, 80, 206, 94), (84, 54, 34)),
             (rect(40, 80, 52, 184), (70, 68, 72)), (rect(168, 80, 180, 184), (70, 68, 72)), (rect(96, 100, 124, 124), GOLD)]
    if otwarty:
        parts = [(poly([(14, 80), (206, 80), (196, 20), (24, 20)]), (100, 64, 38), dict(edge=2))] + parts
    else:
        parts += [(poly([(10, 82), (210, 82), (204, 50), (110, 36), (16, 50)]), (132, 86, 52), dict(edge=2)),
                  (rect(40, 42, 52, 84), (70, 68, 72)), (rect(168, 42, 180, 84), (70, 68, 72))]
    return _rek(f"kufer{int(otwarty)}", w, h, parts)


@lru_cache(None)
def sprezyna():
    w, h = 60, 160
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = [(30 + 22 * math.sin(i * 0.5), 156 - i * 2.6) for i in range(58)]
    d.line(pts, fill=(150, 152, 160, 255), width=5, joint="curve")
    return Sprite(im, "sprezyna", rim=1, clean=False)


@lru_cache(None)
def zameczek():
    """Mały zamek z kufra (gag „they never left”): wieża, mury z blankami, czarna flaga z białym krzyżem."""
    w, h = 200, 230
    cegla = (168, 70, 52)
    parts = [(rect(20, 120, 180, 226), cegla, dict(edge=2, contrast=1.3)),
             (poly([(20, 120)] + [(20 + 20 * i + (0 if i % 2 == 0 else 0), 104 if i % 2 == 0 else 120) for i in range(9)] + [(180, 120)]),
              cegla),
             (rect(76, 50, 124, 226), _shade(cegla, 1.08), dict(edge=2)),
             (poly([(70, 52), (100, 8), (130, 52)]), (90, 60, 50)),
             (poly([(84, 226), (84, 176), (100, 164), (116, 176), (116, 226)]), (50, 34, 28)),
             (rect(99, 0, 102, 30), (60, 50, 44)), (poly([(102, 2), (140, 8), (102, 22)]), BIEL),
             (krzyz(116, 12, 7, 3), CZERN)]
    return _rek("zameczek", w, h, parts)


@lru_cache(None)
def malbork(k_wiez=1.0):
    """Malbork z czerwonej cegły: mury, wieża główna (wysoka), szczyty schodkowe; arkusz 440 × 600, wieża sięga górnej
    krawędzi (gag: uderza w lambrekin ramy)."""
    w, h = 440, 600
    cegla, ciemna = (176, 72, 50), (140, 54, 40)
    parts = [(rect(10, 380, 430, 596), cegla, dict(edge=2, contrast=1.3)),
             (poly([(10, 382)] + [(10 + 30 * i, 360 if i % 2 else 382) for i in range(1, 14)] + [(430, 382)]), cegla),
             (rect(40, 300, 160, 596), _shade(cegla, 1.05), dict(edge=2)),
             (poly([(40, 302), (60, 270), (80, 302), (100, 270), (120, 302), (140, 270), (160, 302)]), ciemna),
             (rect(280, 260, 400, 596), _shade(cegla, 0.96), dict(edge=2)),
             (poly([(276, 262), (340, 190), (404, 262)]), (70, 60, 64)),
             (rect(180, 40, 260, 596), _shade(cegla, 1.1), dict(edge=2)),  # wieża główna
             (poly([(172, 44), (220, 0), (268, 44)]), (70, 60, 64)),
             (poly([(186, 596), (186, 520), (220, 496), (254, 520), (254, 596)]), (54, 36, 30))]
    for x, y in ((70, 340), (110, 340), (310, 320), (360, 320), (205, 100), (235, 100), (205, 180), (235, 180), (205, 260), (235, 260)):
        parts.append((poly([(x - 7, y + 18), (x - 7, y), (x, y - 8), (x + 7, y), (x + 7, y + 18)]), (44, 32, 30)))
    return _rek("malbork", w, h, parts)


@lru_cache(None)
def gdansk():
    """Miasteczko Gdańsk na mapie: kamieniczki ze szczytami i dźwig portowy, na kawałku ziemi."""
    w, h = 220, 150
    parts = [(poly([(6, 146), (10, 120), (214, 116), (216, 146)]), (196, 176, 130), dict(edge=2))]
    kol = [(196, 96, 70), (226, 196, 140), (170, 70, 56), (214, 150, 96), (190, 110, 80)]
    for i, x in enumerate(range(16, 180, 34)):
        top = 52 + (i % 2) * 14
        parts += [(rect(x, top + 18, x + 32, 124), kol[i % len(kol)], dict(edge=1)),
                  (poly([(x, top + 20), (x + 16, top), (x + 32, top + 20)]), _shade(kol[i % len(kol)], 0.75)),
                  (rect(x + 12, top + 40, x + 20, top + 54), (54, 40, 36))]
    parts += [(rect(186, 20, 210, 124), (100, 70, 46), dict(edge=1)), (poly([(180, 22), (198, 2), (216, 22)]), (70, 50, 36))]
    return _rek("gdansk", w, h, parts)


@lru_cache(None)
def las_kepka(v=0):
    """Kępa lasu na mapie (świerki): Prusowie wyskakują zza niej."""
    r = random.Random(v)
    w, h = 170, 110
    parts = []
    for i in range(5):
        x = 18 + i * 32 + r.uniform(-6, 6)
        hh = r.uniform(70, 100)
        parts.append((poly([(x - 22, 106), (x, 106 - hh), (x + 22, 106)]), (52 + r.randint(-8, 8), 96 + r.randint(-10, 10), 58), dict(edge=1)))
    return _rek(f"las{v}", w, h, parts)


@lru_cache(None)
def chmura(v=0):
    """Papierowa chmura z kółek z jasnym, dartym brzegiem."""
    r = random.Random(60 + v)
    w, h = 360, 170
    pts = [(60, 120), (300, 120)] + [(r.uniform(80, 280), r.uniform(60, 110)) for _ in range(6)]
    return _rek(f"chmura{v}", w, h, [(_kolka(pts, 52), (246, 240, 226), dict(kind="gladki", edge=5, contrast=0.8))])


@lru_cache(None)
def flaga_zakonu():
    w, h = 140, 200
    parts = [(rect(8, 4, 14, 198), (90, 70, 50)), (poly([(14, 8), (134, 14), (128, 60), (134, 104), (14, 98)]), BIEL, dict(kind="gladki", edge=2)),
             (krzyz(72, 56, 30, 12), CZERN)]
    return _rek("flaga_zakonu", w, h, parts)


# ---------- mapa wybrzeża Bałtyku (decyzja K4: przybliżona, czytelna, bez linii współczesnych) ----------
# Arkusz 2232 × 2352 px: długość 13,0–28,5° E (144 px na stopień), szerokość 57,8–48,0° N (240 px na stopień; do 48° N,
# odkąd otwór sceny sięga niżej — przy oddaleniu dół mapy nie może pokazać morza) —
# cos(53°) ≈ 0,6, więc proporcje kraju zostają.
MAPA_W, MAPA_H = 2232, 2352
LON0, LAT0, KX, KY = 13.0, 57.8, 144.0, 240.0
MAPA_S = 0.375  # px sceny na px arkusza
MAPA_XY = (-72.0, 94.0)  # położenie lewego górnego rogu arkusza w kadrze wzorcowym (środek: 21° E, 53,4° N w środku otworu)


def mx(lon, lat):
    """Punkt mapy (długość, szerokość) w px arkusza."""
    return ((lon - LON0) * KX, (LAT0 - lat) * KY)


def mp(lon, lat):
    """Punkt mapy w kadrze wzorcowym (na planie mapy)."""
    x, y = mx(lon, lat)
    return MAPA_XY[0] + x * MAPA_S, MAPA_XY[1] + y * MAPA_S


WYBRZEZE = [(13.0, 53.95), (14.2, 53.92), (14.6, 54.0), (15.6, 54.2), (16.4, 54.45), (16.9, 54.6), (17.6, 54.78), (18.35, 54.84),
            (18.55, 54.62), (18.65, 54.42), (19.0, 54.36), (19.6, 54.45), (19.9, 54.62), (20.0, 54.95), (20.5, 54.96), (21.1, 55.25),
            (21.15, 55.7), (21.05, 56.1), (21.0, 56.5), (21.3, 57.0), (21.6, 57.5), (21.8, 57.8)]
KRAINY = {
    "polska": [(15.8, 51.1), (16.2, 52.1), (16.0, 53.0), (17.0, 53.3), (18.3, 53.15), (18.4, 52.95), (19.4, 52.95), (19.6, 53.3),
               (21.0, 53.3), (22.6, 53.6), (23.0, 53.0), (23.6, 52.0), (24.1, 51.0), (24.0, 50.2), (22.6, 49.6), (20.5, 49.4),
               (18.8, 49.7), (18.0, 50.3), (17.0, 50.6), (16.4, 50.8)],
    "mazowsze": [(19.4, 52.95), (19.6, 53.3), (21.0, 53.3), (22.6, 53.6), (22.4, 52.6), (21.9, 51.9), (20.6, 51.7), (19.7, 52.0),
                 (19.3, 52.5)],
    "chelmno": [(18.4, 52.95), (19.4, 52.95), (19.6, 53.3), (19.3, 53.55), (18.75, 53.5), (18.3, 53.15)],
    "pomorze": [(16.3, 54.45), (16.9, 54.6), (17.6, 54.78), (18.35, 54.84), (18.55, 54.62), (18.65, 54.42), (19.0, 54.36), (18.9, 53.9),
                (18.75, 53.5), (18.3, 53.15), (17.0, 53.3), (16.3, 53.4), (16.0, 54.0)],
    "prusy": [(19.0, 54.36), (19.6, 54.45), (19.9, 54.62), (20.0, 54.95), (20.5, 54.96), (21.1, 55.25), (21.6, 55.15), (22.8, 55.0),
              (23.0, 54.3), (22.6, 53.6), (21.0, 53.3), (19.6, 53.3), (19.3, 53.55), (18.75, 53.5), (18.9, 53.9)],
    "litwa": [(21.15, 55.35), (21.05, 56.1), (22.5, 56.4), (24.5, 56.3), (26.5, 55.8), (28.5, 55.8), (28.5, 50.2), (24.3, 50.6),
              (23.6, 52.0), (23.0, 53.0), (22.6, 53.6), (23.0, 54.3), (22.8, 55.0), (21.6, 55.15)],
}
KOLOR_KRAIN = {"polska": (196, 58, 52), "mazowsze": (214, 84, 66), "chelmno": (204, 120, 90), "pomorze": (206, 132, 104),
               "prusy": (96, 128, 72), "litwa": (214, 170, 80), "zakon": (240, 236, 226)}


def _pts(lista):
    return [mx(lon, lat) for lon, lat in lista]


@lru_cache(None)
def morze():
    """Papier morza z falkami (cały arkusz mapy z zapasem)."""
    w, h = MAPA_W, MAPA_H
    m = Image.new("L", (w // 2, h // 2), 255)
    im = paper(m, (104, 146, 172), "gnieciony", 3, contrast=0.7).resize((w, h), Image.BILINEAR)
    d = ImageDraw.Draw(im)
    r = random.Random(4)
    for _ in range(70):
        x, y = r.uniform(0, w), r.uniform(0, h * 0.5)
        d.arc([x - 22, y - 8, x + 22, y + 8], 200, 340, fill=(214, 228, 236, 170), width=4)
    return Sprite(im, "morze", rim=0, clean=False, crop=False)


@lru_cache(None)
def lad_obraz():
    """Ląd (beż) po linii brzegu: wszystko na południe i wschód od wybrzeża."""
    pts = _pts(WYBRZEZE) + [mx(28.5, 57.8), mx(28.5, 48.0), mx(13.0, 48.0)]
    return piece(MAPA_W, MAPA_H, poly(pts), (226, 206, 160), "gnieciony", edge=5, seed=7, rough=2.0)


@lru_cache(None)
def lad():
    return Sprite(lad_obraz(), "lad", rim=3, clean=False, crop=False)


@lru_cache(None)
def kraina_obraz(name):
    return piece(MAPA_W, MAPA_H, poly(_pts(KRAINY[name])), KOLOR_KRAIN[name], "gnieciony", edge=5, seed=11 + len(name), rough=2.2,
                 contrast=0.9)


@lru_cache(None)
def kraina(name):
    """Kraina jako osobny arkusz w układzie mapy (crop=False: wszystkie kawałki mają ten sam układ współrzędnych)."""
    return Sprite(kraina_obraz(name), f"kraina-{name}", rim=3, clean=False, crop=False)


@lru_cache(None)
def napis_obraz(txt, size):
    """Nazwa krainy z papieru: grube kremowe litery (Baskerville Bold) na ciemnym obrysie — czytelne na każdym kolorze krainy
    i na telefonie (reżyser 29.11: „na mapie przez pierwsze 14 s mało widać”)."""
    f = ImageFont.truetype(FONT_PL, size, index=BOLD_IDX)
    sp = int(size * 0.06)
    w, h = int(f.getlength(txt) + sp * len(txt) + size * 0.7), int(size * 1.5)
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    x = size * 0.35
    for ch in txt:
        d.text((x, h / 2), ch, font=f, fill=255, anchor="lm")
        x += f.getlength(ch) + sp
    k = max(3, int(size * 0.15) | 1)
    obrys = paper(m.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(0.8)), (54, 34, 26), "gladki", 3, contrast=0.6)
    obrys.alpha_composite(paper(m, (250, 242, 222), "gladki", 4, contrast=0.5))
    return obrys


ZAKON_PASY = 4  # biały arkusz Zakonu kładzie się na krainę w tylu pasach od zachodu


@lru_cache(None)
def _zakon_maska(name, n):
    """Maska n-tego pasa arkusza Zakonu nad krainą (pasy od zachodu na wschód, ukośne, z dartym brzegiem)."""
    pts = _pts(KRAINY[name])
    xs = [p[0] for p in pts]
    x0, x1 = min(xs), max(xs)
    a, b = x0 + (x1 - x0) * n / ZAKON_PASY - (30 if n else 0), x0 + (x1 - x0) * (n + 1) / ZAKON_PASY + 30
    m = rough_mask(poly(pts), MAPA_W, MAPA_H, 2.2, 31)
    pas = Image.new("L", (MAPA_W, MAPA_H), 0)
    ImageDraw.Draw(pas).polygon([(a + 50, 0), (b + 50, 0), (b - 50, MAPA_H), (a - 50, MAPA_H)], fill=255)
    return Image.fromarray(np.minimum(np.asarray(m), np.asarray(pas.filter(ImageFilter.GaussianBlur(2)))))


@lru_cache(None)
def _zakon_papier(name):
    """Biały papier Zakonu nad całą krainą z krzyżami w równej siatce (jak wzór na płaszczu), bez maski."""
    im = paper(Image.new("L", (MAPA_W, MAPA_H), 255), KOLOR_KRAIN["zakon"], "gladki", 40, contrast=1.1)
    d = ImageDraw.Draw(im)
    for j, cy in enumerate(range(40, MAPA_H, 132)):
        for cx in range(40 + (66 if j % 2 else 0), MAPA_W, 132):
            d.rectangle([cx - 22, cy - 6, cx + 22, cy + 6], fill=(36, 32, 32, 235))
            d.rectangle([cx - 6, cy - 22, cx + 6, cy + 22], fill=(36, 32, 32, 235))
    return im


@lru_cache(None)
def zakon_pas_obraz(name, n):
    """n-ty pas arkusza Zakonu jako obraz RGBA z jasnym, dartym brzegiem."""
    m = _zakon_maska(name, n)
    im = _zakon_papier(name).copy()
    inner = np.asarray(m.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255.0
    a = np.asarray(m, np.float32) / 255.0
    arr = np.asarray(im, np.float32)
    band = np.clip(a - inner, 0, 1)[..., None]
    arr[..., :3] = arr[..., :3] + (np.array([250, 246, 236], np.float32) - arr[..., :3]) * band * 0.9
    arr[..., 3] = a * 255
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")


@lru_cache(None)
def zakon_kawalek(name, n):
    """Jeden pas arkusza Zakonu jako wycinek (kładzie się na mapę w chwili, gdy przychodzi jego kolej)."""
    return Sprite(zakon_pas_obraz(name, n), f"zakon-{name}-{n}", rim=3, clean=False, crop=False)


@lru_cache(maxsize=3)
def mapa_obraz(krainy, zakon, napisy):
    """Ląd, krainy, położone pasy Zakonu i nazwy krain sklejone w jeden arkusz mapy (cienki cień pod każdym kawałkiem —
    widać, że to osobny papier). Jeden wycinek zamiast kilkunastu: klatka rysuje się kilka razy szybciej.
    zakon = ((kraina, ile pasów leży), …); napisy = ((tekst, dł., szer., rozmiar), …)."""
    im = lad_obraz()
    for name in krainy:
        im = glue(im, kraina_obraz(name), shadow=0.4, off=(3, 4), soft=3)
    for name, n in zakon:
        for k in range(n):
            im = glue(im, zakon_pas_obraz(name, k), shadow=0.45, off=(3, 5), soft=3)
    for txt, lon, lat, size in napisy:
        nm = napis_obraz(txt, size)
        x, y = mx(lon, lat)
        im = glue(im, _na_arkuszu(nm, x, y), shadow=0.3, off=(2, 3), soft=2)
    return Sprite(im, f"mapa-{hash((krainy, zakon, napisy))}", rim=0, clean=False, crop=False)


def _na_arkuszu(img, x, y):
    out = Image.new("RGBA", (MAPA_W, MAPA_H), (0, 0, 0, 0))
    out.alpha_composite(img, (int(x - img.size[0] / 2), int(y - img.size[1] / 2)))
    return out


@lru_cache(None)
def napis_mapy(txt, size=64):
    """Nazwa krainy wycięta z papieru (osobny wycinek, gdy kraina się przesuwa)."""
    return Sprite(napis_obraz(txt, size), f"napis-{txt}-{size}", rim=1, clean=False)


# ---------- rama teatru w pionie (stała nakładka: lambrekin u góry, przód sceny na dole) ----------

@lru_cache(None)
def rama(Qs=1.0, zaczepka=("POLAND & LITHUANIA", "vs THE TEUTONIC KNIGHTS")):
    """Nakładka RGBA w rozmiarze klatki: ciemna rama z rzeźbionego drewna, czerwony lambrekin z frędzlą i zaczepką
    na tabliczce, boczne pilastry, przód sceny z rampą świateł i szyldem PAPER THEATRE. Otwór: OTWOR."""
    s = Qs
    w, h = int(round(W * s)), int(round(H * s))
    x0, y0, x1, y1 = (int(round(v * s)) for v in OTWOR)
    drewno = (70, 42, 30)
    m = Image.new("L", (w, h), 255)
    ImageDraw.Draw(m).rectangle([x0, y0, x1, y1], fill=0)
    im = paper(m, drewno, "gnieciony", 5, contrast=0.9)
    d = ImageDraw.Draw(im)
    # złota listwa wokół otworu
    for k in range(3):
        d.rectangle([x0 - 4 * s - k, y0 - 4 * s - k, x1 + 4 * s + k, y1 + 4 * s + k], outline=GOLD + (255,), width=1)
    # lambrekin: czerwony aksamit z fałdami i frędzlą, zachodzi na otwór
    lam_h = int(150 * s)
    lam = Image.new("L", (w, lam_h), 0)
    dl = ImageDraw.Draw(lam)
    dl.rectangle([0, 0, w, int(118 * s)], fill=255)
    for i in range(8):
        cx = (i + 0.5) * w / 8
        dl.ellipse([cx - w / 16 - 2 * s, int(96 * s), cx + w / 16 + 2 * s, int(146 * s)], fill=255)
    lam_im = paper(lam, (150, 26, 30), "gnieciony", 9, contrast=0.8)
    a = np.asarray(lam_im, np.float32)
    xx = np.arange(w, dtype=np.float32)
    faldy = 0.78 + 0.22 * (0.5 + 0.5 * np.cos(xx / (w / 16) * math.pi))
    a[..., :3] *= faldy[None, :, None]
    lam_im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    im.alpha_composite(lam_im)
    d = ImageDraw.Draw(im)
    for i in range(8):  # złota frędzla
        cx = (i + 0.5) * w / 8
        d.arc([cx - w / 16, int(96 * s), cx + w / 16, int(146 * s)], 20, 160, fill=GOLD + (255,), width=max(2, int(4 * s)))
    # tabliczka z zaczepką
    f = ImageFont.truetype(FONT_PL, int(38 * s), index=PL_IDX)
    tw = max(f.getlength(z) for z in zaczepka)
    bw, bh = int(tw + 56 * s), int(98 * s)
    bx, by = (w - bw) // 2, int(12 * s)
    d.rounded_rectangle([bx + 4 * s, by + 5 * s, bx + bw + 4 * s, by + bh + 5 * s], int(8 * s), fill=(20, 10, 6, 140))
    d.rounded_rectangle([bx, by, bx + bw, by + bh], int(8 * s), fill=(240, 226, 194, 255), outline=GOLD + (255,), width=max(2, int(3 * s)))
    for n, z in enumerate(zaczepka):
        d.text((w / 2, by + bh * (0.3 + 0.42 * n)), z, font=f, fill=(48, 28, 22, 255), anchor="mm")
    # przód sceny: deska rampy ze światłami i szyld kanału
    ry = int(OTWOR[3] * s)
    d.rectangle([0, ry, w, ry + int(14 * s)], fill=GOLD + (255,))
    for i in range(9):  # lampki rampy
        cx = (i + 0.5) * w / 9
        d.ellipse([cx - 9 * s, ry + 20 * s, cx + 9 * s, ry + 38 * s], fill=(255, 226, 150, 255))
    g = Image.new("L", (w, h), 0)
    gd = ImageDraw.Draw(g)
    for i in range(9):
        cx = (i + 0.5) * w / 9
        gd.ellipse([cx - 40 * s, ry - 4 * s, cx + 40 * s, ry + 60 * s], fill=90)
    g = g.filter(ImageFilter.GaussianBlur(14 * s))
    g.paste(0, (0, 0, w, ry))  # poświata tylko na przodzie sceny: otwór zostaje przezroczysty
    glow_im = Image.new("RGBA", (w, h), (255, 210, 140, 0))
    glow_im.putalpha(g)
    im.alpha_composite(glow_im)
    d = ImageDraw.Draw(im)
    f2 = ImageFont.truetype(FONT_PL, int(SZYLD_ROZMIAR * s), index=PL_IDX)
    d.text((w / 2, int(SZYLD_Y * s)), SZYLD, font=f2, fill=GOLD + (230,), anchor="mm")
    return im


@lru_cache(None)
def kurtyna(strona, Qs=1.0):
    """Połowa czerwonej kurtyny (w pikselach klatki) zakrywająca pół otworu z zapasem; strona -1 lewa, 1 prawa."""
    s = Qs
    x0, y0, x1, y1 = OTWOR
    w, h = int(((x1 - x0) / 2 + 40) * s), int((y1 - y0 + 10) * s)
    m = Image.new("L", (w, h), 255)
    im = paper(m, (150, 26, 30), "gnieciony", 81 + strona, contrast=0.8)
    a = np.asarray(im, np.float32)
    xx = np.arange(w, dtype=np.float32)
    faldy = 0.72 + 0.28 * (0.5 + 0.5 * np.cos(xx / (30.0 * s) * math.pi)) ** 0.8
    brzeg = np.clip((xx if strona < 0 else (w - 1 - xx)) / (40 * s), 0.55, 1.0)
    brzeg = brzeg[::-1] if strona < 0 else brzeg
    a[..., :3] *= (faldy * brzeg)[None, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    d.rectangle([0, h - int(18 * s), w, h - int(6 * s)], fill=GOLD + (255,))
    return im


# ---------- pole bitwy (Grunwald, 15 lipca 1410): niebo, słońce, wzgórza, las, pole, namiot, chorągwie, konie, rzędy wojska ----------

NIEBA = {"dzien": ((150, 186, 206), (236, 226, 190)), "upal": ((236, 196, 110), (250, 234, 176)),
         "wieczor": ((120, 60, 70), (236, 136, 80)), "krakow": ((158, 194, 214), (240, 232, 206))}


@lru_cache(None)
def niebo(pora="dzien"):
    """Papier nieba w pionie: ciemniejszy u góry, jasny przy horyzoncie."""
    w, h = 1200, 1500
    lum = texture("gladki", w, h, 13)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    top, dol = (np.array(c, np.float32) for c in NIEBA[pora])
    k = np.clip(yy / 0.62, 0, 1) ** 1.2
    rgb = (top + (dol - top) * k)[:, None, :].reshape(h, 1, 3) / 255.0 * lum[..., None]
    out = np.dstack([np.clip(rgb, 0, 1), np.ones((h, w), np.float32)])
    return Sprite(Image.fromarray((out * 255).astype(np.uint8), "RGBA"), f"niebo-{pora}", rim=0, clean=False, pad=0)


@lru_cache(None)
def slonce(kolor=(250, 206, 90)):
    w = h = 200
    pts = [(100 + (96 if k % 2 == 0 else 74) * math.cos(k * math.pi / 12), 100 + (96 if k % 2 == 0 else 74) * math.sin(k * math.pi / 12))
           for k in range(24)]
    return _rek(f"slonce{kolor}", w, h, [(poly(pts), _shade(kolor, 0.92), dict(kind="gladki", edge=3)),
                                          (ell(100, 100, 62, 62), kolor, dict(kind="gladki", edge=2))])


@lru_cache(None)
def wzgorze(seed, kolor, w=1500, h=420, base=120, amp=60):
    """Pasmo wzgórz z dartego papieru (arkusz z linią grzbietu u góry)."""
    return Sprite(Z0._sheet(w, h, seed, base, amp, kolor), f"wzgorze-{seed}-{kolor}", rim=2, clean=False, pad=0)


@lru_cache(None)
def las_rzad(seed, kolor=(48, 86, 60), w=1500, h=300, n=34):
    """Rząd świerków (las na skraju pola), wysokości losowe; dół arkusza to ziemia."""
    r = random.Random(seed)
    parts = [(rect(0, h - 40, w, h), _shade(kolor, 0.8))]
    for i in range(n):
        x = (i + 0.5) * w / n + r.uniform(-12, 12)
        hh = r.uniform(0.55, 1.0) * (h - 30)
        c = tuple(int(clamp(v + r.randint(-10, 10), 0, 255)) for v in kolor)
        parts.append((poly([(x - 30, h - 20), (x, h - 20 - hh), (x + 30, h - 20)]), c, dict(edge=1)))
    return _rek(f"lasrzad{seed}{kolor}", w, h, parts)


@lru_cache(None)
def pole(kolor=(176, 160, 92), w=1600, h=520):
    """Pole z trawą (płaski arkusz z linią zboża u góry)."""
    pts = [(x, 20 + 8 * math.sin(x / 50.0)) for x in range(0, w + 20, 20)] + [(w, h), (0, h)]
    im = piece(w, h, poly(pts), kolor, "gnieciony", edge=4, seed=91, rough=1.5, shade=-0.15)
    d = ImageDraw.Draw(im)
    r = random.Random(92)
    for _ in range(260):
        x, y = r.uniform(0, w), r.uniform(30, h)
        d.line([(x, y), (x + r.uniform(-4, 4), y - r.uniform(8, 18))], fill=_shade(kolor, 0.75) + (200,), width=2)
    return Sprite(im, f"pole{kolor}", rim=2, clean=False, pad=0)


@lru_cache(None)
def namiot():
    """Namiot króla: biało-czerwone pasy, proporczyk na szczycie."""
    w, h = 300, 300
    parts = [(poly([(20, 290), (150, 40), (280, 290)]), (240, 236, 226), dict(edge=2))]
    for k in range(3):
        a, b = 40 + k * 80, 80 + k * 80
        parts.append((poly([(150, 40), (20 + (a - 20) * 1.0, 290), (20 + (b - 20) * 1.0, 290)]), CZERWIEN))
    parts += [(poly([(124, 290), (150, 190), (176, 290)]), (60, 30, 30)), (rect(147, 4, 153, 44), (90, 70, 50)),
              (poly([(153, 6), (196, 14), (153, 24)]), CZERWIEN)]
    return _rek("namiot", w, h, parts)


@lru_cache(None)
def choragiew(herb, kolor, w=170, h=230, drzewce=420):
    """Chorągiew na drzewcu (uchwyt na dole drzewca, płat u góry). herb: krzyz, orzel, pogon, mistrz."""
    W_, H_ = w + 30, drzewce
    pole_ = [(20, 14), (w + 24, 18), (w + 14, h * 0.5), (w + 24, h), (20, h - 4)]
    parts = [(rect(12, 4, 20, H_), (96, 70, 46)), (poly(pole_), kolor, dict(kind="gladki", edge=2, shade=0.1))]
    cx, cy = 20 + w / 2, h / 2 + 6
    if herb == "krzyz":
        parts.append((krzyz(cx, cy, w * 0.32, w * 0.13), CZERN, dict(kind="gladki", rough=0.8)))
    elif herb == "mistrz":
        parts += [(krzyz(cx, cy, w * 0.34, w * 0.15), CZERN, dict(kind="gladki", rough=0.8)),
                  (krzyz(cx, cy, w * 0.22, w * 0.05), GOLD, dict(kind="gladki", rough=0.6)),
                  (orzel(cx, cy, w * 0.11), GOLD, dict(kind="gladki", rough=0.6))]
    elif herb == "orzel":
        parts.append((orzel(cx, cy, w * 0.34), BIEL, dict(kind="gladki", rough=0.8)))
    elif herb == "pogon":
        parts.append((pogon(cx, cy, w * 0.36), BIEL, dict(kind="gladki", rough=0.8)))
    return _rek(f"choragiew-{herb}-{kolor}-{w}", W_, H_, parts)


KON_KOLORY = {"siwy": (214, 210, 200), "gniady": (130, 86, 56), "kary": (52, 44, 42)}


@lru_cache(None)
def kon(faza=0, masc="gniady", czaprak=None):
    """Koń z boku (głowa w prawo), 4 fazy galopu (faza 0 — stoi), czaprak (barwa, herb) na grzbiecie. Arkusz 420 × 330,
    kopyta na dole; siodło w (190, 120)."""
    w, h = 420, 330
    c = KON_KOLORY[masc]
    dk = _shade(c, 0.8)
    nogi = {0: [(120, 0), (150, 0), (280, 0), (310, 0)], 1: [(100, -28), (150, 18), (290, -22), (330, 20)],
            2: [(126, 10), (140, -10), (300, 14), (300, -16)], 3: [(140, 22), (116, -24), (270, 18), (320, -26)]}[faza]
    parts = []
    for i, (x, dx) in enumerate(nogi):
        col = dk if i % 2 else c
        parts.append((_band((x, 200), (x + dx, 316), 22), col))
        parts.append((ell(x + dx, 318, 13, 8), (40, 32, 30)))
    parts += [(ell(210, 170, 130, 62), c, dict(edge=2)),  # tułów
              (_band((310, 150), (356, 70), 54), c),  # szyja
              (poly([(340, 50), (400, 76), (408, 100), (380, 108), (334, 92)]), c, dict(edge=2)),  # łeb
              (poly([(82, 140), (40, 190), (30, 250), (60, 210), (92, 168)]), dk),  # ogon
              (poly([(330, 52), (316, 34), (346, 46)]), c),  # ucho
              (_band((312, 120), (348, 56), 14), dk)]  # grzywa
    if czaprak:
        barwa, herb = czaprak
        parts.append((poly([(110, 120), (300, 120), (318, 250), (96, 250)]), barwa, dict(edge=2, shade=0.12)))
        if herb == "krzyz":
            parts.append((krzyz(206, 186, 34, 14), CZERN))
        elif herb == "orzel":
            parts.append((orzel(206, 186, 36), BIEL))
        elif herb == "pogon":
            parts.append((pogon(206, 190, 34), BIEL))
    im = stack(w, h, parts, seed=71 + faza)
    ImageDraw.Draw(im).ellipse([372, 70, 380, 78], fill=(30, 24, 22, 240))
    return Sprite(im, f"kon-{faza}-{masc}-{czaprak}", rim=2, clean=False)


@lru_cache(None)
def rzad_wojska(strona, n=9, w=900, h=300, seed=0, wlocznie=True):
    """Rząd wojska jako jeden wycinek: n hełmów i tarcz w barwach strony, nad nimi włócznie i proporce.
    strona: zakon (białe płaszcze, czarne krzyże), polska (czerwone, orzeł), litwa (czerwone, pogoń)."""
    r = random.Random(seed + len(strona))
    barwa = {"zakon": ZAKON, "polska": CZERWIEN, "litwa": (150, 34, 36)}[strona]
    herb = {"zakon": "krzyz", "polska": "orzel", "litwa": "pogon"}[strona]
    parts = []
    for i in range(n):
        x = (i + 0.5) * w / n + r.uniform(-10, 10)
        y0 = h - 10 - r.uniform(0, 14)
        if wlocznie:
            ln = r.uniform(170, 230)
            parts.append((_band((x + 18, y0 - 60), (x + 18 + r.uniform(-6, 6), y0 - 60 - ln), 5), (110, 84, 56)))
            parts.append((poly([(x + 13, y0 - 60 - ln), (x + 18, y0 - 82 - ln), (x + 23, y0 - 60 - ln)]), (190, 194, 200)))
        parts.append((poly([(x - 34, y0), (x - 30, y0 - 110), (x + 30, y0 - 110), (x + 34, y0)]), barwa, dict(edge=2)))  # tułów
        if strona == "zakon":
            parts.append((poly([(x - 26, y0 - 178), (x - 26, y0 - 118), (x + 26, y0 - 118), (x + 26, y0 - 178)]), STAL,
                          dict(kind="gladki", contrast=1.2)))  # hełm garnczkowy
            parts.append((rect(x - 22, y0 - 158, x + 26, y0 - 152), (30, 28, 30)))
        else:
            parts.append((ell(x, y0 - 140, 22, 26), SKORA))
            parts.append((poly([(x - 26, y0 - 140), (x, y0 - 186), (x + 26, y0 - 140)]), STAL, dict(kind="gladki", contrast=1.2)))
        parts.append((ell(x - 6, y0 - 56, 28, 34), barwa if strona != "zakon" else BIEL, dict(edge=2)))  # tarcza
        if herb == "krzyz":
            parts.append((krzyz(x - 6, y0 - 56, 18, 7), CZERN))
        elif herb == "orzel":
            parts.append((orzel(x - 6, y0 - 58, 18), BIEL))
        else:
            parts.append((pogon(x - 6, y0 - 56, 16), BIEL))
    return _rek(f"rzad-{strona}-{n}-{w}-{seed}-{wlocznie}", w, h, parts)


@lru_cache(None)
def dym(v=0, kolor=(150, 140, 130)):
    r = random.Random(80 + v)
    w, h = 420, 240
    pts = [(r.uniform(60, 360), r.uniform(80, 190)) for _ in range(9)]
    return _rek(f"dym{v}{kolor}", w, h, [(_kolka(pts, 62), kolor, dict(edge=3, contrast=0.6))])


# ---------- Kraków, Rynek 1525 ----------

@lru_cache(None)
def sukiennice():
    """Sukiennice: długa hala z attyką, arkady, szczyt z wieżyczką."""
    w, h = 900, 420
    mur = (214, 186, 140)
    parts = [(rect(20, 160, 880, 416), mur, dict(edge=2, contrast=1.2)),
             (poly([(20, 162), (880, 162), (860, 120), (40, 120)]), (150, 80, 60)),
             (poly([(380, 120), (450, 20), (520, 120)]), (150, 80, 60)), (rect(440, 0, 460, 40), (120, 100, 80))]
    for i, x in enumerate(range(40, 870, 70)):
        parts.append((poly([(x, 410), (x, 300), (x + 25, 270), (x + 50, 300), (x + 50, 410)]), (90, 62, 46)))
        parts.append((poly([(x + 5, 160), (x + 15, 138), (x + 25, 160)]), mur))
    return _rek("sukiennice", w, h, parts)


@lru_cache(None)
def kamienica(v=0):
    r = random.Random(100 + v)
    kol = [(214, 176, 120), (196, 120, 90), (224, 206, 160), (170, 110, 90), (206, 160, 110)][v % 5]
    w, h = 200, 420
    top = r.randint(40, 110)
    parts = [(rect(10, top + 60, 190, 416), kol, dict(edge=2, contrast=1.2)),
             (poly([(10, top + 62), (60, top + 30), (100, top), (140, top + 30), (190, top + 62)]), _shade(kol, 0.8))]
    for yy in range(top + 100, 400, 80):
        for xx in (40, 90, 140):
            parts.append((rect(xx, yy, xx + 24, yy + 40), (60, 48, 44)))
    return _rek(f"kamienica{v}", w, h, parts)


@lru_cache(None)
def tron():
    """Podwyższenie z tronem i baldachimem (czerwony aksamit, złoto)."""
    w, h = 420, 520
    parts = [(rect(10, 430, 410, 516), (120, 30, 34), dict(edge=2)), (rect(30, 410, 390, 436), (150, 40, 40)),
             (rect(60, 40, 76, 430), GOLD), (rect(344, 40, 360, 430), GOLD),
             (poly([(40, 20), (380, 20), (390, 90), (30, 90)]), (150, 30, 36), dict(edge=2)),
             (rect(40, 84, 380, 96), GOLD),
             (rect(150, 200, 270, 420), (110, 24, 30), dict(edge=2)), (rect(140, 190, 280, 214), GOLD)]
    return _rek("tron", w, h, parts)


@lru_cache(None)
def flaga_prus():
    """Chorągiew lenna pruskiego: biała z czarnym orłem (z literą S na piersi w uproszczeniu — tu sam orzeł)."""
    return choragiew("orzel_czarny", BIEL) if False else _rek("flaga_prus", 200, 420, [
        (rect(12, 4, 20, 420), (96, 70, 46)), (poly([(20, 14), (194, 18), (184, 120), (194, 226), (20, 222)]), BIEL, dict(kind="gladki", edge=2)),
        (orzel(106, 120, 60), CZERN, dict(kind="gladki", rough=0.8))])


@lru_cache(None)
def tabliczka_kij(txt, size=34, kolor=(240, 226, 194), farba=(48, 30, 24)):
    """Tabliczka na kiju (trzymana w dłoni; uchwyt na dole kija)."""
    f = ImageFont.truetype(FONT_PL, size * 2, index=BOLD_IDX)
    tw = int(f.getlength(txt) / 2)
    w, h = tw + 50, size + 36
    H_ = h + 120
    parts = [(rect(w / 2 - 4, h - 6, w / 2 + 4, H_ - 2), (110, 80, 52)), (rect(4, 4, w - 4, h - 4), kolor, dict(kind="gladki", edge=4, contrast=1.3)),
             (glyphs(txt, size, FONT_PL, BOLD_IDX, (w / 2, h / 2 + 2), "mm"), farba, dict(kind="gladki", rough=0.4))]
    return _rek(f"kij-{txt}", w, H_, parts)


# ---------- rekwizyty gagów (reżyser 29.11: „dodaj więcej gagów i dźwięków z efektów”) ----------

@lru_cache(None)
def serce(kolor=(206, 50, 66), w=120):
    h = int(w * 0.9)
    k = w / 120.0
    pts = [(60 * k, 104 * k), (8 * k, 50 * k), (14 * k, 18 * k), (40 * k, 8 * k), (60 * k, 26 * k), (80 * k, 8 * k), (106 * k, 18 * k),
           (112 * k, 50 * k)]
    parts = [(_kolka([(36 * k, 34 * k), (84 * k, 34 * k)], 28 * k), kolor, dict(edge=2)), (poly(pts), kolor, dict(edge=2))]
    return _rek(f"serce{kolor}{w}", w, h, parts)


@lru_cache(None)
def jajko(sadzone=False):
    """Jajko spada na hełm i smaży się w upale (gag „upał”)."""
    if not sadzone:
        return _rek("jajko", 60, 76, [(ell(30, 40, 24, 32), (246, 242, 230), dict(kind="gladki", edge=2))])
    return _rek("jajko_sadzone", 130, 70, [(_kolka([(30, 40), (60, 30), (92, 38), (70, 50), (44, 52)], 26), (250, 248, 240),
                                             dict(kind="gladki", edge=2)), (ell(62, 38, 17, 15), (246, 176, 40), dict(kind="gladki"))])


@lru_cache(None)
def konfetti(v=0):
    kol = [(206, 40, 44), (244, 240, 230), (226, 180, 70), (60, 110, 170), (90, 150, 80)][v % 5]
    return _rek(f"konfetti{v}", 30, 18, [(rect(2, 2, 28, 16), kol, dict(kind="gladki", rough=0.4))])
