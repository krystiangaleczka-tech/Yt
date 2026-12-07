"""Zestaw Shortsa „Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts” (teatr papierowy w pionie 9:16, kanał „Paper
History”): rama teatru w pionie (lambrekin w zieleni Litwy), koszykarze (Litwini, Amerykanie, Chorwaci, Drużyna Zjednoczona)
w dresach i w koszulkach tie-dye z kościotrupem, medale na wstążkach, flagi na masztach, podium, hala Palau Sant Jordi
z trybunami i reflektorami, kościotrup wsadzający piłkę do kosza, ciemna scena z reflektorem (otwarcie B); znaki „à la
After Effects”: dymki mowy, „+1”, pierścień fali, licznik. Mapa: mapa_lt.py.

Wszystko wycinane kodem na nowo (Wytyczne 1.33: każdy film ma własne dekoracje i meble). Z poprzednich filmów bierze się
tylko silnik: papier.py w pionie (720 × 1280, „Grunwald”, „Biały Dom”, „Zjednoczenie Włoch”), prymitywy papieru
z output/pierwszy-cesarz/zestaw.py (faktura, darty brzeg, klejenie kawałków, nitki, wysuwanie) i układ arkusza lalki
(korpus 300 × 690, ręka na zawiasie w barku), żeby lalka składała się tymi samymi liczbami (scena_lt.lalka).
"""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # papier.py w pionie ma pierwszeństwo przed papier.py „Pierwszego cesarza”
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import papier  # noqa: E402
import zestaw as Z0  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401
from zestaw import (FONT_PL, PL_IDX, ell, glow, glue, glyphs, hang, over, paper, piece, poly, rise, rough_mask,  # noqa: E402,F401
                    stack, texture)

assert papier.W == 720, "zestaw_lt musi używać pionowego papier.py (output/litwa-1992)"


def tr(txt):
    """Napisy w kadrze są po angielsku (wersja EN, Wytyczne 1.13)."""
    return txt


Z0.tr = tr
P = Z0.P
P.mapa = 0.80
GOLD = (210, 168, 82)
BOLD_IDX = 1  # Baskerville Bold: napisy grube, czytelne na telefonie (reżyser 29.11, Grunwald)
INK = (40, 28, 24)
SKORA = (238, 206, 172)
BIEL = (240, 236, 224)
CZERN = (34, 30, 30)
CZERWIEN = (190, 40, 36)  # czerwona koszula Garibaldiego
GRANAT = (36, 44, 84)  # mundur francuski i piemoncki
BLEKIT = (78, 128, 196)  # błękit Sabaudii (Piemont, potem Królestwo Włoch)
ZIELEN_W, CZERWIEN_W = (40, 130, 70), (196, 44, 50)  # trójkolorowa flaga Włoch
LAMBREKIN = (10, 86, 58)  # zielony aksamit — zieleń flagi Litwy
LT_ZOLTY, LT_ZIELEN, LT_CZERWIEN = (253, 185, 19), (0, 106, 68), (193, 39, 45)  # flaga Litwy

# otwór sceny w kadrze 720 × 1280 (jak w „Grunwaldzie”, reżyser 28.11: scena długa w dół, napisy pod lampkami rampy)
# reżyser 1.12.2026 za Gemini („pilnuj bezpiecznego marginesu pod przyciskami Shorts”): otwór sceny kończy się wyżej
# (y 872 zamiast 1000), pasek napisów stoi tuż pod rampą i kończy się ok. y 1030 — nad dolnym pasem interfejsu Shorts
# (tytuł, kanał: ok. 20 % wysokości od dołu); szerokość napisu ≤ ok. 540 px — z dala od kolumny przycisków po prawej
# reżyser 1.12.2026: „Czemu Shorts nie jest na cały ekran” → „Tak” (scena do dołu ekranu, napisy na scenie): otwór sceny sięga
# prawie do dołu kadru (y 1214 z 1280), a napisy zostają tam, gdzie kazał Gemini („bezpieczny margines nad przyciskami Shorts”):
# kremowy pasek na scenie, dolny brzeg ok. y 965 (75 % kadru); pod nim dół sceny (podłoga, podstawa dekoracji) — tę część
# zakrywa interfejs YouTube, więc nie stoi tam nic ważnego, a ujęcia kadrują akcję nad paskiem napisów (do y ok. 835)
OTWOR = (22, 118, 698, 1214)  # reżyser 1.12, po próbie sceny do samej krawędzi: „Zostaw tak” — rampa ze światłami zostaje
LAMPKI_DOL = OTWOR[3] + 38
SZYLD, SZYLD_ROZMIAR, SZYLD_Y = "Paper History", 18, 1266  # szyld na dole (reżyser 29.11, Grunwald), pod rampą
NAPIS_SRODEK = 940  # reżyser 1.12: „napisy trochę niżej, bo są za blisko głównego contentu” (z 903 na 958); Gemini 1.12 (pełna
# wersja): dół za nisko nad przyciskami Shorts → 940 przy niższym pasku (render.CAP_SIZE): dół ok. y 996, górny brzeg ok. 884
AKCJA_DOL = 870  # dolna granica akcji na ekranie (nad paskiem napisów; reżyser 1.12: treść wyśrodkowana)
SRODEK = ((OTWOR[0] + OTWOR[2]) / 2, (OTWOR[1] + OTWOR[3]) / 2)
# reżyser 2.12: „why are olympians in tie-dye jest zły… ludzie nie wiedzą, co to tie-dye, może coś z tytułu filmu?” → wybór 1
ZACZEPKA = ("OLYMPIC BRONZE IN", "ROCK BAND SHIRTS?")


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


def _gwiazda(cx, cy, r, n=5, k=0.42, rot=-90):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + i * 180 / n)
        rr = r if i % 2 == 0 else r * k
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def gwiazdy(pts):
    """Kilka gwiazd pięcioramiennych jako jeden kształt (flaga USA, mapa)."""
    return lambda d, s: [d.polygon([(x * s, y * s) for x, y in _gwiazda(cx, cy, r)], fill=255) for cx, cy, r in pts]


def _rek(name, w, h, parts, seed=0):
    return Sprite(stack(w, h, parts, seed=seed or sum(map(ord, name))), f"rek-{name}", rim=2, clean=False)


# ---------- lalki z lat 1850–1870 i dzisiejsze (geometria arkusza jak w „Grunwaldzie”: korpus 300 × 690, ręka na zawiasie) ----------

FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(80, 56, 40), fryzura="krotkie", glowa=None, glowa_kolor=CZERN, pioro=None,
            stroj="mundur", gora=GRANAT, dol=BIEL, pasy=None, kolnierz=None, epolety=None, kamizelka=None, pas=None,
            nogi_kolor=None, buty=(36, 30, 30), wasy=False, broda=False, bokobrody=False, szer=1.0, nogi=0, rekaw=None,
            usta=None, guziki=GOLD, rekawiczki=False, siwe=False, okulary=False, wasy_wielkie=False, wasy_dlugie=False,
            brodka=False, broda_pod=False, poncho=None, chusta_szyja=None, fartuch=None, order=False, szarfa=None,
            mozzetta=None, napis=None, szachownica=False, wzor_seed=0)

# koszykarze: wysocy (dłuższe nogi), dres zapinany pod szyję albo koszulka tie-dye (Litwini po zerwaniu kurtek)
_DRES_LT = dict(stroj="dres", gora=(92, 116, 98), dol=(92, 116, 98), pasy=LT_ZOLTY, napis="LTU", buty=(236, 234, 228), nogi=70)
_TIE = dict(stroj="tiedye", gora=(246, 240, 228), dol=(92, 116, 98), pasy=LT_ZOLTY, buty=(236, 234, 228), nogi=70)
_USA = dict(stroj="dres", gora=(30, 40, 92), dol=(30, 40, 92), pasy=(240, 238, 232), napis="USA", buty=(236, 234, 228), nogi=74)
_CRO = dict(stroj="dres", gora=(196, 40, 44), dol=(196, 40, 44), pasy=(240, 238, 232), szachownica=True, buty=(236, 234, 228), nogi=70)
LALKI = {
    # trzej Litwini na podium: w dresie (przed zerwaniem kurtek) i w koszulce tie-dye (po)
    "lit1_dres": dict(_DRES_LT, wlosy=(120, 86, 56), szer=0.96),
    "lit2_dres": dict(_DRES_LT, wlosy=(60, 44, 34), wasy=True),
    "lit3_dres": dict(_DRES_LT, wlosy=(176, 140, 96), szer=0.94),
    "lit1": dict(_TIE, wlosy=(120, 86, 56), szer=0.96, wzor_seed=1),
    "lit2": dict(_TIE, wlosy=(60, 44, 34), wasy=True, wzor_seed=2),
    "lit3": dict(_TIE, wlosy=(176, 140, 96), szer=0.94, wzor_seed=3),
    # Amerykanie (Dream Team na podium, bez podobizn konkretnych graczy) i Chorwaci
    "usa1": dict(_USA, skora=(150, 102, 70), wlosy=(30, 24, 22), szer=1.02),
    "usa2": dict(_USA, skora=(110, 72, 50), wlosy=(26, 22, 20), wasy=True),
    "usa3": dict(_USA, wlosy=(150, 110, 70), szer=0.98),
    "cro1": dict(_CRO, wlosy=(60, 44, 34)),
    "cro2": dict(_CRO, wlosy=(110, 80, 52), szer=1.02),
    "cro3": dict(_CRO, wlosy=(40, 32, 28), wasy=True, szer=0.96),
    # Arvydas Sabonis (2,20 m): czerwony dres CCCP (Seul 1988) i koszulka tie-dye (Barcelona 1992)
    "sabonis_cccp": dict(stroj="dres", gora=(186, 30, 36), dol=(186, 30, 36), pasy=(240, 200, 80), napis="CCCP", buty=(236, 234, 228),
                         nogi=96, wlosy=(176, 134, 92), szer=1.04),
    "sabonis": dict(_TIE, nogi=96, wlosy=(176, 134, 92), szer=1.04, wzor_seed=4),
    # Šarūnas Marčiulionis w San Francisco: ciemne włosy, dres Litwy
    "marciulionis": dict(_DRES_LT, wlosy=(46, 34, 28), nogi=80, szer=1.0),
    # czterej muzycy w garażu (bez podobizn konkretnych osób): długie włosy, brody, kolorowe koszule
    "muzyk1": dict(stroj="koszula", gora=(120, 60, 130), dol=(60, 70, 110), wlosy=(200, 198, 196), fryzura="dlugie", broda=True,
                   okulary=True, szer=1.12),
    "muzyk2": dict(stroj="koszula", gora=(60, 130, 120), dol=(70, 60, 50), wlosy=(120, 80, 50), fryzura="dlugie"),
    "muzyk3": dict(stroj="koszula", gora=(214, 140, 60), dol=(60, 60, 80), wlosy=(60, 44, 34), fryzura="dlugie", broda=True),
    "muzyk4": dict(stroj="tiedye", gora=(246, 240, 228), dol=(60, 70, 110), wlosy=(150, 110, 70), fryzura="dlugie", wzor_seed=6),
    # kibice przy straganie (jeden w koszulce Dream Teamu — gag)
    "kibic1": dict(stroj="koszula", gora=(220, 200, 60), dol=(60, 80, 140), wlosy=(90, 60, 40)),
    "kibic2": dict(stroj="koszula", gora=(200, 60, 60), dol=(200, 190, 160), wlosy=(30, 24, 20), kobieta=True, fryzura="kok"),
    "kibic3": dict(stroj="kosz", gora=(244, 244, 248), dol=(244, 244, 248), pasy=(30, 40, 92), napis="USA", wlosy=(150, 100, 60)),
    "kibic3_tie": dict(stroj="tiedye", gora=(246, 240, 228), dol=(244, 244, 248), wlosy=(150, 100, 60), wzor_seed=8),
    # koszykarze w strojach meczowych (koszulka na ramiączkach, spodenki)
    "usa_g1": dict(stroj="kosz", gora=(244, 244, 248), dol=(244, 244, 248), pasy=(30, 40, 92), napis="USA", skora=(110, 72, 50),
                   wlosy=(26, 22, 20), nogi=96, szer=1.1),
    "usa_g2": dict(stroj="kosz", gora=(244, 244, 248), dol=(244, 244, 248), pasy=(30, 40, 92), napis="USA", skora=(150, 102, 70),
                   wlosy=(30, 24, 22), nogi=100, szer=1.08),
    "usa_g3": dict(stroj="kosz", gora=(244, 244, 248), dol=(244, 244, 248), pasy=(30, 40, 92), napis="USA", wlosy=(150, 110, 70),
                   nogi=96, szer=1.1),
    "lit_g1": dict(stroj="kosz", gora=(0, 106, 68), dol=(0, 106, 68), pasy=LT_ZOLTY, napis="LTU", wlosy=(120, 86, 56), nogi=70),
    "lit_g2": dict(stroj="kosz", gora=(0, 106, 68), dol=(0, 106, 68), pasy=LT_ZOLTY, napis="LTU", wlosy=(60, 44, 34), nogi=72),
    "lit_g3": dict(stroj="kosz", gora=(0, 106, 68), dol=(0, 106, 68), pasy=LT_ZOLTY, napis="LTU", wlosy=(46, 34, 28), nogi=80),
    "sabonis_g": dict(stroj="kosz", gora=(0, 106, 68), dol=(0, 106, 68), pasy=LT_ZOLTY, napis="LTU", wlosy=(176, 134, 92), nogi=96,
                      szer=1.04),
    "eun1": dict(stroj="kosz", gora=(196, 36, 40), dol=(196, 36, 40), pasy=(240, 200, 80), napis="EUN", wlosy=(90, 64, 44), nogi=80),
    "eun2": dict(stroj="kosz", gora=(196, 36, 40), dol=(196, 36, 40), pasy=(240, 200, 80), napis="EUN", wlosy=(40, 32, 28), nogi=84),
    "eun3": dict(stroj="kosz", gora=(196, 36, 40), dol=(196, 36, 40), pasy=(240, 200, 80), napis="EUN", wlosy=(150, 110, 70), nogi=80),
    "eun4": dict(stroj="kosz", gora=(196, 36, 40), dol=(196, 36, 40), pasy=(240, 200, 80), napis="EUN", wlosy=(70, 50, 36), nogi=82),
}


def spec(key):
    out = dict(BAZA)
    out.update(LALKI[key])
    return out


def _glowa(s, parts):
    """Nakrycie głowy (rysowane na korpusie, po włosach). Głowa: elipsa (152, 128) 38 × 48, czubek y 80."""
    k, c = s["glowa"], s["glowa_kolor"]
    if k == "czako":  # czarne czako: walec lekko szerszy u góry, daszek, mosiężna blacha, kokarda i pióro
        parts += [(poly([(114, 100), (110, 26), (196, 26), (192, 100)]), c, dict(kind="gladki", contrast=1.2, edge=2)),
                  (poly([(150, 96), (214, 104), (206, 112), (150, 104)]), _shade(c, 0.7)),
                  (rect(112, 92, 194, 100), (60, 52, 44)),
                  (poly([(140, 56), (166, 56), (170, 86), (153, 92), (136, 86)]), GOLD, dict(kind="gladki", contrast=1.2)),
                  (ell(168, 34, 8, 8), CZERWIEN if s.get("gora") == GRANAT else (40, 40, 44))]
        if s["pioro"]:
            parts.append((poly([(164, 34), (158, 6), (166, 0), (176, 8), (172, 34)]), s["pioro"], dict(kind="gladki", edge=1)))
    elif k in ("bikorn", "bikorn_zloty"):  # bikorn noszony w poprzek: półksiężyc z kokardą
        parts += [(poly([(78, 98), (92, 74), (120, 52), (152, 42), (184, 52), (212, 74), (226, 98), (196, 90), (152, 84),
                         (108, 90)]), CZERN, dict(kind="gladki", contrast=1.1, edge=2))]
        if k == "bikorn_zloty":
            parts += [(poly([(78, 98), (92, 74), (120, 52), (152, 42), (184, 52), (212, 74), (226, 98), (214, 96), (202, 78),
                             (180, 60), (152, 52), (124, 60), (102, 78), (90, 96)]), GOLD, dict(kind="gladki"))]
        parts += [(ell(176, 66, 9, 9), (40, 40, 44)), (ell(176, 66, 4, 4), GOLD)]
        if s["pioro"]:  # biały pióropusz na bikornie (król)
            parts += [(_kolka([(140, 44), (156, 34), (172, 30), (188, 36), (202, 48)], 14), s["pioro"], dict(kind="gladki", edge=2))]
    elif k == "kapelusz":  # okrągły kapelusz cywilny: rondo i główka z wstążką
        parts += [(ell(152, 94, 64, 11), c, dict(edge=2)), (poly([(118, 96), (120, 46), (152, 38), (184, 46), (186, 96)]), c, dict(edge=2)),
                  (rect(118, 80, 186, 90), _shade(c, 0.6))]
    elif k == "tuque":  # czerwona czapka z dzianiny: kopuła, opadający koniec z chwostem, biały otok
        parts += [(poly([(110, 102), (114, 70), (140, 52), (172, 54), (194, 78), (196, 102)]), c, dict(edge=2)),
                  (poly([(124, 62), (100, 74), (84, 104), (94, 108), (112, 84), (134, 72)]), c, dict(edge=2)),
                  (ell(88, 110, 10, 10), (240, 236, 224)),
                  (rect(108, 92, 198, 104), (240, 236, 224))]
    elif k == "turban":  # turban Dolley Madison: zwoje jasnej tkaniny i strusie pióro
        parts += [(ell(152, 82, 50, 30), c, dict(kind="gladki", edge=2, contrast=0.8)),
                  (poly([(104, 92), (120, 66), (178, 60), (200, 86), (176, 80), (124, 84)]), _shade(c, 0.9)),
                  (ell(178, 70, 9, 9), GOLD)]
        if s["pioro"]:
            parts.append((poly([(176, 66), (186, 34), (204, 8), (214, 12), (200, 40), (186, 70)]), s["pioro"], dict(kind="gladki", edge=1)))
    elif k == "kepi":  # francuskie kepi: skośny walec, ciemny otok, daszek
        parts += [(poly([(118, 102), (124, 52), (184, 40), (190, 102)]), c, dict(kind="gladki", contrast=1.1, edge=2)),
                  (rect(117, 86, 191, 102), (36, 40, 70)),
                  (poly([(150, 98), (214, 106), (206, 114), (150, 106)]), (30, 28, 30))]
    elif k == "bersalier":  # kapelusz bersaliera: szerokie rondo, niska główka, pióropusz kogucich piór opada w tył
        parts += [(ell(150, 92, 64, 10), c, dict(kind="gladki", edge=2)), (poly([(118, 94), (124, 62), (178, 58), (186, 94)]), c, dict(kind="gladki"))]
        for n in range(7):
            a = math.radians(-160 + n * 13)
            x0, y0 = 128, 70
            pts = [(x0, y0), (x0 + 90 * math.cos(a) - 6, y0 - 70 * math.sin(a) + 30), (x0 + 96 * math.cos(a) + 6, y0 - 70 * math.sin(a) + 40)]
            parts.append((poly([(x0 - 4, y0), (pts[1][0], pts[1][1]), (pts[2][0], pts[2][1]), (x0 + 6, y0 + 8)]), (34, 56, 40), dict(kind="gladki", edge=1)))
    elif k == "kapelusz_g":  # okrągły kapelusz Garibaldiego: niska główka, wąskie rondo
        parts += [(ell(152, 92, 54, 9), c, dict(edge=2)), (poly([(122, 94), (126, 60), (152, 54), (178, 60), (182, 94)]), c, dict(edge=2)),
                  (rect(122, 80, 182, 88), _shade(c, 0.55))]
    elif k == "kapelusz_r":  # filcowy kapelusz z szerokim rondem (chłop piemoncki)
        parts += [(ell(152, 94, 82, 13), c, dict(edge=2)), (poly([(116, 96), (120, 50), (152, 42), (184, 50), (188, 96)]), c, dict(edge=2)),
                  (rect(116, 82, 188, 92), _shade(c, 0.6))]
    elif k == "czapka":  # płaska chłopska czapka z daszkiem
        parts += [(poly([(110, 98), (114, 72), (148, 60), (186, 66), (214, 86), (200, 98)]), c, dict(edge=2)),
                  (poly([(170, 92), (222, 96), (214, 104), (170, 100)]), _shade(c, 0.7))]
    elif k == "piuska":  # papieska piuska: biała mała czapeczka na czubku głowy
        parts += [(ell(150, 84, 30, 13), c, dict(kind="gladki", edge=2))]
    elif k == "chusta":  # czarna chusta na włosach, zawiązana pod brodą
        parts += [(poly([(106, 150), (106, 100), (126, 74), (160, 68), (190, 82), (202, 112), (200, 150), (188, 156), (186, 110),
                         (156, 96), (124, 108), (118, 156)]), c, dict(edge=2)),
                  (poly([(150, 176), (164, 172), (170, 190), (156, 196)]), c)]
    elif k == "kapelusz_m":  # marynarski: niski, płaski, lakierowany, ze wstążką
        parts += [(ell(152, 90, 54, 9), c, dict(kind="gladki")), (poly([(122, 92), (124, 62), (180, 62), (182, 92)]), c, dict(kind="gladki")),
                  (rect(122, 80, 182, 88), (60, 70, 110)), (poly([(122, 84), (104, 108), (114, 110), (126, 90)]), (60, 70, 110))]


def _wlosy(s, parts, tyl):
    h, fr = s["wlosy"], s["fryzura"]
    if tyl:
        if fr == "dlugie":  # długie włosy do ramion (Garibaldi)
            parts.append((poly([(108, 108), (102, 196), (128, 206), (178, 202), (200, 176), (198, 110)]), h))
        if fr == "kok":
            parts.append((ell(118, 96, 24, 22), h))
        if fr == "loki":
            parts.append((_kolka([(112, 118), (106, 140), (196, 116), (200, 138)], 14), h))
        return
    if fr in ("krotkie", "dlugie", "kok"):
        parts.append((poly([(110, 124), (112, 90), (132, 74), (162, 68), (188, 78), (198, 104), (192, 114), (176, 98), (150, 92),
                            (124, 106)]), h))
    elif fr == "lysy":  # łysina: włosy tylko na skroniach i z tyłu
        parts.append((poly([(110, 136), (110, 104), (122, 94), (130, 100), (124, 140)]), h))
        parts.append((poly([(184, 102), (194, 104), (196, 122), (188, 118)]), h))
    elif fr == "loki":  # ciemne loki przy czole i skroniach (pod turbanem)
        parts.append((_kolka([(118, 104), (134, 96), (152, 94), (170, 96), (186, 102), (114, 124), (192, 120)], 10), h))
    if s["bokobrody"]:
        parts.append((poly([(116, 106), (128, 106), (132, 160), (120, 156)]), _shade(h, 0.95)))


def _korpus_img(s, lustro=False):
    """Arkusz korpusu lalki. lustro=True: napis na stroju (USA, LTU, EUN, CCCP) narysowany w odbiciu — dla lalki zwróconej
    w lewo (render odbija cały arkusz, więc napis czyta się wtedy normalnie; reżyser 1.12: „napisy na koszulkach USA są
    odbite lustrzanie”)."""
    L = s["nogi"]
    w, h = FIG_W, FIG_H + L
    Y = lambda y: y + L if y >= BIODRO else y
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])
    parts = []
    st, g, d_ = s["stroj"], s["gora"], s["dol"]
    _wlosy(s, parts, tyl=True)
    parts.append((rect(136, 158, 166, 216), _shade(s["skora"], 0.92)))  # szyja
    nk, buty = s["nogi_kolor"] or d_, s["buty"]
    if st == "kosz":  # strój meczowy: spodenki do kolan, gołe łydki, białe skarpety i buty
        parts += [(PL([(98, 400), (148, 400), (150, 540), (96, 540)]), d_, dict(kind="gladki", contrast=0.8, edge=1)),
                  (PL([(152, 400), (202, 400), (204, 540), (150, 540)]), _shade(d_, 0.92), dict(kind="gladki", contrast=0.8, edge=1)),
                  (PL([(104, 540), (144, 540), (142, 646), (106, 646)]), s["skora"], dict(kind="gladki", contrast=0.5)),
                  (PL([(156, 540), (196, 540), (194, 646), (158, 646)]), _shade(s["skora"], 0.95), dict(kind="gladki", contrast=0.5)),
                  (PL([(104, 610), (144, 610), (144, 648), (104, 648)]), (244, 244, 240)),
                  (PL([(156, 610), (196, 610), (196, 648), (156, 648)]), (236, 236, 232)),
                  (PL([(94, 646), (150, 646), (170, 664), (166, 676), (94, 676)]), buty),
                  (PL([(150, 646), (204, 646), (226, 664), (222, 676), (150, 676)]), _shade(buty, 0.9))]
        if s["pasy"]:
            parts += [(PL([(98, 500), (148, 500), (148, 510), (98, 510)]), s["pasy"]), (PL([(152, 500), (202, 500), (202, 510), (152, 510)]), s["pasy"])]
        parts += [(poly([(108, 204), (126, 204), (150, 236), (174, 204), (192, 204), (206, 300), (208, 420), (92, 420), (94, 300)]), g,
                   dict(edge=2, shade=0.1, kind="gladki", contrast=0.6)),
                  (poly([(128, 200), (172, 200), (150, 232)]), _shade(s["skora"], 0.92))]
        if s["napis"] and not lustro:
            parts.append(_napis_part(s))
    if st in ("mundur", "frak", "cywil", "marynarz", "kapota", "koszula", "dres", "tiedye"):
        if st in ("mundur", "frak"):  # poły fraka za nogami
            parts.append((PL([(100, 380), (146, 380), (138, 540), (104, 530)]), _shade(g, 0.85), dict(edge=1)))
            parts.append((PL([(154, 380), (200, 380), (198, 530), (162, 540)]), _shade(g, 0.8), dict(edge=1)))
        szer_n = 10 if st == "marynarz" else 0  # marynarskie spodnie rozszerzone ku dołowi
        parts += [(PL([(100, 404), (148, 404), (148 + szer_n * 0.3, 654), (102 - szer_n, 654)]), d_, dict(kind="gladki", contrast=1.0, edge=1)),
                  (PL([(152, 404), (200, 404), (200 + szer_n, 654), (154 - szer_n * 0.3, 654)]), _shade(d_, 0.92), dict(kind="gladki", contrast=1.0, edge=1))]
        if st == "frak":  # bryczesy do kolan, niżej pończochy
            parts += [(PL([(102, 540), (146, 540), (146, 654), (104, 654)]), nk, dict(kind="gladki", contrast=0.6)),
                      (PL([(154, 540), (198, 540), (196, 654), (156, 654)]), _shade(nk, 0.94), dict(kind="gladki", contrast=0.6))]
        if st == "kapota":  # nogawice
            parts += [(PL([(102, 560), (146, 560), (146, 654), (104, 654)]), nk), (PL([(154, 560), (198, 560), (196, 654), (156, 654)]), _shade(nk, 0.9))]
        if st in ("dres", "tiedye") and s["pasy"]:  # lampasy dresu wzdłuż nóg
            parts += [(PL([(100, 410), (108, 410), (108, 650), (102, 650)]), s["pasy"], dict(kind="gladki", contrast=0.5)),
                      (PL([(192, 410), (200, 410), (200, 650), (194, 650)]), s["pasy"], dict(kind="gladki", contrast=0.5))]
        parts += [(PL([(94, 646), (150, 646), (170, 664), (166, 676), (94, 676)]), buty),
                  (PL([(150, 646), (204, 646), (226, 664), (222, 676), (150, 676)]), _shade(buty, 0.9))]
    if st == "mundur":
        # krótka kurtka do pasa, wysoki kołnierz, pasy na krzyż (żołnierz) albo szarfa i guziki (oficer)
        parts.append((poly([(92, 204), (208, 204), (214, 300), (210, 418), (90, 418), (86, 300)]), g, dict(edge=2, shade=0.14)))
        if s["kamizelka"]:
            parts.append((poly([(132, 214), (168, 214), (170, 410), (130, 410)]), s["kamizelka"]))
        for yy in range(236, 400, 30):
            parts.append((ell(150, yy, 5, 5), s["guziki"]))
        if s["pasy"]:
            parts += [(_band((100, 214), (196, 404), 18), s["pasy"], dict(kind="gladki", contrast=0.5)),
                      (_band((200, 214), (104, 404), 18), s["pasy"], dict(kind="gladki", contrast=0.5)),
                      (ell(150, 306, 11, 9), GOLD, dict(kind="gladki"))]
        if s["pas"]:  # szarfa oficera
            parts.append((poly([(90, 384), (210, 384), (212, 408), (88, 408)]), s["pas"], dict(contrast=1.2)))
        if s["kolnierz"]:
            parts.append((poly([(120, 196), (184, 196), (182, 222), (122, 222)]), s["kolnierz"]))
    elif st == "frak":
        parts.append((poly([(96, 204), (204, 204), (208, 410), (92, 410)]), s["kamizelka"] or BIEL, dict(edge=1)))
        for yy in range(240, 400, 28):
            parts.append((ell(152, yy, 4, 4), GOLD))
        parts += [(poly([(88, 204), (132, 204), (140, 300), (126, 412), (86, 412)]), g, dict(edge=2, shade=0.12)),
                  (poly([(168, 204), (212, 204), (214, 412), (176, 412), (162, 300)]), _shade(g, 0.94), dict(edge=2, shade=0.12)),
                  (poly([(130, 200), (174, 200), (168, 236), (152, 246), (136, 236)]), BIEL, dict(kind="gladki", contrast=0.5))]
    elif st == "cywil":
        parts.append((poly([(96, 204), (204, 204), (208, 420), (92, 420)]), s["kamizelka"] or BIEL, dict(edge=1)))
        parts += [(PL([(86, 204), (134, 204), (140, 330), (130, 470), (80, 470)]), g, dict(edge=2, shade=0.12)),
                  (PL([(166, 204), (214, 204), (220, 470), (170, 470), (160, 330)]), _shade(g, 0.94), dict(edge=2, shade=0.12)),
                  (poly([(132, 200), (170, 200), (164, 226), (138, 226)]), BIEL, dict(kind="gladki", contrast=0.5))]
    elif st == "kapota":  # długa kapota z koca do kolan, niebieskie pasy u dołu, czerwona szarfa
        parts.append((PL([(86, 204), (214, 204), (230, 566), (70, 566)]), g, dict(edge=2, shade=0.12, contrast=1.2)))
        parts += [(PL([(72, 520), (228, 520), (229, 534), (71, 534)]), (40, 60, 130)), (PL([(74, 544), (226, 544), (227, 552), (73, 552)]),
                                                                                         (40, 60, 130))]
        parts += [(poly([(84, 340), (216, 340), (218, 366), (82, 366)]), s["pas"], dict(contrast=1.2)),
                  (poly([(190, 360), (204, 360), (212, 450), (198, 452)]), s["pas"])]
    elif st == "marynarz":
        parts.append((poly([(98, 206), (202, 206), (206, 404), (94, 404)]), BIEL, dict(kind="gladki")))
        for x in range(104, 200, 14):  # pasiasta koszula
            parts.append((rect(x, 210, x + 6, 400), (60, 74, 120)))
        parts += [(poly([(88, 204), (130, 204), (134, 300), (126, 400), (86, 400)]), g, dict(edge=2, shade=0.12)),
                  (poly([(170, 204), (212, 204), (214, 400), (176, 400), (166, 300)]), _shade(g, 0.94), dict(edge=2, shade=0.12)),
                  (poly([(128, 200), (176, 200), (152, 234)]), (40, 40, 44))]
    elif st == "koszula":  # luźna koszula do bioder (czerwone koszule, chłop, dzieci), pasek
        parts.append((poly([(90, 204), (210, 204), (218, 300), (216, 432), (84, 432), (82, 300)]), g, dict(edge=2, shade=0.12)))
        parts.append((rect(84, 400, 216, 418), (70, 50, 34)))
        for yy in range(232, 396, 30):
            parts.append((ell(150, yy, 4, 4), _shade(g, 0.6)))
        parts.append((poly([(128, 200), (174, 200), (160, 232), (142, 232)]), _shade(g, 0.8)))
    elif st == "dres":  # kurtka dresu zapięta pod szyję: stójka, zamek, ściągacz, lampasy (rysuje _kurtka_parts)
        parts += _kurtka_parts(s, bez_napisu=lustro)
    elif st == "tiedye":  # koszulka z krótkim rękawem (wzór tie-dye i kościotrup nakłada _tiedye po złożeniu arkusza)
        parts += [(poly(KOSZULKA), s["gora"], dict(edge=2, shade=0.1, kind="gladki", contrast=0.5)),
                  (poly([(130, 200), (172, 200), (160, 222), (142, 222)]), _shade(s["skora"], 0.92))]
    elif st == "sutanna":  # sutanna do ziemi, czerwona mozzetta na ramionach, złoty krzyż
        parts.append((PL([(96, 204), (204, 204), (224, 676), (76, 676)]), g, dict(edge=2, shade=0.1, kind="gladki", contrast=0.8)))
        for yy in range(240, 640, 34):
            parts.append((ell(150, yy, 4, 4), (200, 40, 50)))
        parts += [(PL([(96, 664), (146, 664), (146, 678), (92, 678)]), s["buty"]), (PL([(156, 664), (210, 664), (214, 678), (156, 678)]), s["buty"])]
    elif st == "suknia":  # suknia z wysokim stanem: krótki stanik, wstążka pod biustem, długa spódnica
        parts.append((PL([(100, 270), (200, 270), (236, 672), (64, 672)]), d_, dict(edge=2, shade=0.12)))
        parts.append((poly([(102, 204), (198, 204), (202, 276), (98, 276)]), g, dict(edge=2)))
        parts.append((poly([(118, 200), (186, 200), (176, 222), (128, 222)]), _shade(s["skora"], 0.98), dict(kind="gladki", contrast=0.5)))
        if s["pas"]:
            parts.append((poly([(98, 264), (202, 264), (203, 280), (97, 280)]), s["pas"]))
    if s["fartuch"]:
        parts.append((PL([(102, 398), (198, 398), (204, 612), (96, 612)]), s["fartuch"], dict(kind="gladki", edge=1)))
    if s["szarfa"]:  # szarfa na ukos przez pierś
        parts.append((_band((198, 212), (100, 404), 22), s["szarfa"], dict(kind="gladki", contrast=0.7)))
    if s["order"]:
        parts.append((poly(_gwiazda(126, 300, 20)), GOLD, dict(kind="gladki")))
    if s["mozzetta"]:
        parts.append((poly([(80, 198), (220, 198), (232, 300), (150, 316), (68, 300)]), s["mozzetta"], dict(edge=2)))
        parts += [(rect(146, 290, 154, 350), GOLD), (rect(134, 304, 166, 312), GOLD)]
    if s["poncho"]:  # szare poncho narzucone na ramiona
        parts.append((poly([(66, 202), (234, 202), (250, 330), (150, 364), (50, 330)]), s["poncho"], dict(edge=3, shade=0.1)))
        parts.append((poly([(124, 196), (180, 196), (170, 226), (134, 226)]), _shade(s["poncho"], 0.8)))
    if s["chusta_szyja"]:
        parts.append((poly([(124, 196), (182, 196), (162, 244), (144, 244)]), s["chusta_szyja"], dict(edge=1)))
    # głowa
    parts += [(ell(118, 132, 9, 13), _shade(s["skora"], 0.95)),
              (ell(152, 128, 38, 48), s["skora"], dict(kind="gladki", contrast=0.6)),
              (poly([(184, 112), (200, 138), (186, 146)]), s["skora"], dict(kind="gladki", contrast=0.6))]
    _wlosy(s, parts, tyl=False)
    if s["broda"]:
        parts.append((poly([(140, 160), (176, 150), (194, 148), (190, 176), (172, 204), (150, 198), (136, 180)]), s["wlosy"]))
    if s["broda_pod"]:  # broda wokół żuchwy bez wąsów (Cavour)
        parts.append((poly([(118, 138), (126, 172), (150, 196), (180, 190), (198, 164), (192, 158), (176, 178), (152, 182), (134, 166), (128, 138)]),
                       s["wlosy"]))
    if (s["wasy"] or s["broda"]) and not (s["wasy_wielkie"] or s["wasy_dlugie"]):
        parts.append((poly([(160, 154), (196, 148), (194, 158), (166, 160)]), _shade(s["wlosy"], 0.8)))
    if s["brodka"]:  # bródka pod dolną wargą (Napoleon III, Wiktor Emanuel II)
        parts.append((poly([(164, 166), (184, 164), (182, 200), (172, 212), (164, 194)]), _shade(s["wlosy"], 0.85)))
    if s["wasy_wielkie"]:  # ogromne, podkręcone do góry wąsy króla
        parts.append((poly([(146, 160), (170, 150), (196, 146), (216, 132), (228, 112), (234, 120), (226, 146), (198, 162), (168, 166)]),
                      _shade(s["wlosy"], 0.85), dict(edge=1)))
        parts.append((poly([(150, 160), (128, 152), (110, 134), (104, 142), (116, 162), (148, 168)]), _shade(s["wlosy"], 0.85), dict(edge=1)))
    if s["wasy_dlugie"]:  # długie, woskowane wąsy Napoleona III
        parts.append((poly([(150, 156), (196, 148), (240, 144), (244, 152), (198, 160), (156, 164)]), _shade(s["wlosy"], 0.85), dict(edge=1)))
        parts.append((poly([(152, 156), (112, 150), (92, 150), (104, 158), (152, 164)]), _shade(s["wlosy"], 0.85), dict(edge=1)))
    _glowa(s, parts)
    im = stack(w, h, parts, seed=sum(map(ord, str(sorted(s.items())))) % 997)
    if st == "tiedye":
        _tiedye(im, KOSZULKA, s["wzor_seed"])
        _kosciotrup_nadruk(im, 152, 300, 1.0)
    if lustro and s["napis"] and st in ("kosz", "dres"):  # napis w odbiciu (oś arkusza x = FIG_W / 2 = środek koszulki)
        warstwa = stack(w, h, [_napis_part(s, lustro=True)], seed=71)
        im.alpha_composite(warstwa.transpose(Image.FLIP_LEFT_RIGHT))
    d = ImageDraw.Draw(im)
    ink = INK + (235,)
    hair = s["wlosy"]
    for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
        d.line([(x0 - 2, yy - 9), (x1 + 2, yy - 11 if x0 > 150 else yy - 10)], fill=_shade(hair, 0.8) + (240,), width=4)
        d.line([(x0, yy), (x1, yy)], fill=ink, width=3)
        d.ellipse([(x0 + x1) / 2 - 3.5 + 2, yy - 1, (x0 + x1) / 2 + 3.5 + 2, yy + 7], fill=ink)
    d.line([(184, 128), (190, 140)], fill=_shade(s["skora"], 0.75) + (200,), width=2)
    if s["okulary"]:  # okrągłe okulary w drucianej oprawce
        for cx, cy in ((139, 125), (173, 123)):
            d.ellipse([cx - 12, cy - 11, cx + 12, cy + 11], outline=(60, 50, 40, 255), width=3)
        d.line([(151, 124), (161, 123)], fill=(60, 50, 40, 255), width=3)
        d.line([(127, 125), (114, 120)], fill=(60, 50, 40, 255), width=3)
    blush = Image.new("L", (w, h), 0)
    ImageDraw.Draw(blush).ellipse([160, 136, 184, 152], fill=80 if s["kobieta"] else 36)
    blush = blush.filter(ImageFilter.GaussianBlur(4))
    tint = Image.new("RGBA", (w, h), (220, 110, 100, 0))
    tint.putalpha(blush)
    im.alpha_composite(tint)
    if s["kobieta"]:
        d.line([(164, 162), (176, 161)], fill=(180, 40, 50, 240), width=5)
    elif not (s["broda"] or s["wasy"] or s["wasy_wielkie"] or s["wasy_dlugie"]):
        d.line([(162, 162), (176, 160)], fill=ink, width=3)
    if st in ("suknia", "sutanna"):
        for x in range(92, 228, 22):  # fałdy sukni
            d.line([(150 + (x - 150) * 0.5, Y(330)), (x, Y(660))], fill=_shade(s["dol"], 0.8) + (120,), width=2)
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    rek = s["rekaw"] or s["gora"]
    if s["stroj"] == "suknia" and s["glowa"] != "chusta" and s["fryzura"] != "kok":  # krótki bufiasty rękaw i gołe ramię
        parts = [(ell(55, 30, 30, 28), rek, dict(edge=2)), (poly([(38, 40), (72, 40), (70, 214), (40, 214)]), s["skora"], dict(kind="gladki", contrast=0.5))]
    elif s["stroj"] == "kosz":  # strój meczowy: gołe ramię
        parts = [(ell(55, 26, 22, 22), s["skora"], dict(kind="gladki", contrast=0.5)),
                 (poly([(36, 22), (76, 22), (74, 210), (38, 210)]), s["skora"], dict(kind="gladki", contrast=0.5, edge=1))]
    elif s["stroj"] == "tiedye":  # krótki rękaw (wzór tie-dye niżej), gołe ramię
        parts = [(poly([(32, 30), (78, 30), (74, 206), (38, 206)]), s["skora"], dict(kind="gladki", contrast=0.5)),
                 (ell(55, 26, 27, 24), s["gora"], dict(kind="gladki", contrast=0.5)),
                 (poly(RECAW_T), s["gora"], dict(edge=2, kind="gladki", contrast=0.5))]
    else:
        parts = [(ell(55, 26, 25, 23), rek), (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2))]
        if s["stroj"] == "dres" and s["pasy"]:  # lampas na rękawie i ściągacz przy dłoni
            parts += [(poly([(62, 24), (70, 24), (68, 196), (60, 196)]), s["pasy"], dict(kind="gladki", contrast=0.5)),
                      (poly([(36, 196), (74, 196), (74, 212), (36, 212)]), _shade(rek, 0.75))]
        mank = s["kolnierz"] if s["stroj"] == "mundur" and s["kolnierz"] else (BIEL if s["stroj"] in ("frak", "cywil") else None)
        if s["poncho"]:  # poncho na ramieniu
            parts.append((poly([(18, 10), (92, 10), (92, 96), (18, 110)]), s["poncho"], dict(edge=2)))
        if mank:
            parts.append((poly([(36, 186), (74, 186), (74, 212), (36, 212)]), mank))
        if s["epolety"]:
            parts.append((poly([(26, 14), (84, 14), (88, 40), (22, 40)]), s["epolety"], dict(kind="gladki", contrast=1.2)))
            for x in range(26, 88, 8):
                parts.append((rect(x, 38, x + 4, 56), s["epolety"]))
        if s["stroj"] == "kapota":
            parts.append((poly([(36, 176), (74, 176), (74, 190), (36, 190)]), (40, 60, 130)))
    parts.append((ell(56, 230, 15, 19), s["skora"], dict(kind="gladki", contrast=0.6)))
    im = stack(w, h, parts, seed=31 + len(str(rek)))
    if s["stroj"] == "tiedye":
        _tiedye(im, RECAW_T, s["wzor_seed"] + 10, extra=[(55, 26, 27, 24)])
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
    def body_lustro(self):
        """Korpus z napisem w odbiciu — dla lalki zwróconej w lewo (flip < 0), żeby napis na stroju się nie odwracał."""
        if getattr(self, "_bl", None) is None:
            self._bl = Sprite(_korpus_img(self.s, lustro=True), f"lalka-lustro-{self.key}", rim=2, clean=False, crop=False)
        return self._bl

    @property
    def siedzi(self):
        """Korpus siedzący za stołem: nogi od bioder schowane (stół zasłania resztę)."""
        if getattr(self, "_sie", None) is None:
            im = _korpus_img(self.s).copy()
            a = im.getchannel("A")
            a.paste(0, (0, BIODRO + 40, im.size[0], im.size[1]))
            im.putalpha(a)
            self._sie = Sprite(im, f"lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
        return self._sie

    @property
    def bez_glowy(self):
        """Korpus bez nakrycia głowy (kapelusz zdjęty albo zdmuchnięty — leci osobno)."""
        if getattr(self, "_bg", None) is None:
            s = dict(self.s)
            s["glowa"] = None
            self._bg = Sprite(_korpus_img(s), f"lalka-bg-{self.key}", rim=2, clean=False, crop=False)
        return self._bg


@lru_cache(None)
def figura(key):
    return Figura(key)


@lru_cache(None)
def nakrycie(key):
    """Samo nakrycie głowy lalki (arkusz lalki, tylko kawałki nakrycia) — do zdmuchnięcia albo zdjęcia ręką."""
    s = spec(key)
    parts = []
    _glowa(s, parts)
    im = stack(FIG_W, 200, parts, seed=5)
    if s["szer"] != 1.0:
        im = im.resize((round(FIG_W * s["szer"]), 200), Image.LANCZOS)
    return Sprite(im, f"nakrycie-{key}", rim=2, clean=False)


# ---------- rekwizyty ----------

@lru_cache(None)
def rek(key):
    if key == "muszkiet":  # muszkiet z bagnetem, pionowo: bagnet u góry, kolba na dole; chwyt (0.5, 0.62)
        return _rek(key, 44, 380, [(poly([(20, 0), (24, 0), (24, 70), (20, 70)]), (196, 200, 206)),
                                   (rect(17, 60, 27, 250), (110, 112, 118), dict(kind="gladki")),
                                   (poly([(14, 150), (30, 150), (34, 300), (40, 372), (8, 372), (12, 300)]), (126, 84, 50))])
    if key == "szabla":  # szabla oficerska, pionowo, rękojeść na dole; chwyt (0.5, 0.86)
        return _rek(key, 40, 260, [(poly([(18, 0), (24, 6), (26, 210), (16, 210)]), (200, 204, 210), dict(kind="gladki")),
                                   (rect(6, 208, 34, 216), GOLD), (rect(15, 214, 25, 256), (70, 50, 36))])
    if key == "worek":  # worek ziarna na plecy Garibaldiego (wraca na Caprerę)
        return _rek(key, 130, 150, [(poly([(30, 30), (100, 30), (124, 110), (110, 146), (20, 146), (6, 110)]), (196, 172, 120), dict(edge=2)),
                                    (poly([(44, 6), (86, 6), (96, 34), (34, 34)]), (176, 152, 104)), (rect(34, 30, 96, 38), (110, 80, 50))])
    if key == "wskaznik":  # wskaźnik nauczyciela; chwyt na dole
        return _rek(key, 20, 240, [(rect(7, 4, 13, 238), (150, 110, 70), dict(kind="gladki"))])
    if key == "talerz":  # talerz spaghetti z sosem
        return _rek(key, 160, 70, [(ell(80, 48, 76, 18), (244, 244, 240), dict(kind="gladki")),
                                   (_kolka([(60, 34), (80, 28), (100, 34), (80, 40)], 18), (236, 206, 120)),
                                   (ell(80, 30, 14, 8), (190, 46, 36))])
    if key == "kurz":
        return _rek(key, 200, 110, [(_kolka([(40, 80), (80, 62), (120, 70), (160, 80), (100, 40), (60, 46), (140, 46)], 30), (214, 196, 160),
                                     dict(edge=2))])
    if key == "kropla":
        return _rek(key, 40, 56, [(poly([(20, 2), (34, 30), (32, 44), (20, 54), (8, 44), (6, 30)]), (150, 200, 236), dict(kind="gladki", edge=1))])
    if key == "wybuch":  # gwiazda wybuchu (bitwa na mapie, wyłom w murze)
        return _rek(key, 200, 200, [(poly(_gwiazda(100, 100, 96, 11, 0.5)), (250, 196, 70), dict(kind="gladki", edge=3)),
                                    (poly(_gwiazda(100, 100, 56, 9, 0.5, -70)), (236, 80, 40), dict(kind="gladki"))])
    if key == "szable":  # skrzyżowane szable (ikona bitwy na mapie)
        parts = []
        for zn in (-1, 1):
            a = math.radians(45 * zn)
            c, s_ = math.cos(a), math.sin(a)
            pt = lambda u, v: (100 + c * u - s_ * v, 100 + s_ * u + c * v)
            parts += [(poly([pt(-5, -92), pt(5, -86), pt(5, 50), pt(-5, 50)]), (214, 218, 224), dict(kind="gladki", edge=1)),
                      (poly([pt(-22, 46), pt(22, 46), pt(22, 56), pt(-22, 56)]), GOLD), (poly([pt(-6, 56), pt(6, 56), pt(6, 92), pt(-6, 92)]), (70, 50, 36))]
        return _rek(key, 200, 200, parts)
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
    """Wstęga z napisem (meta wyścigu): pas z wcięciami na końcach."""
    f = ImageFont.truetype(FONT_PL, 2 * 34, index=BOLD_IDX)
    while f.getlength(txt) / 2 > w - 110:
        w += 20
    parts = [(poly([(4, 16), (40, 30), (40, 76), (4, 88), (22, 52)]), _shade(kolor, 0.85)),
             (poly([(w - 4, 16), (w - 40, 30), (w - 40, 76), (w - 4, 88), (w - 22, 52)]), _shade(kolor, 0.85)),
             (rect(30, 20, w - 30, 80), kolor, dict(kind="gladki", edge=3)),
             (glyphs(txt, 34, FONT_PL, BOLD_IDX, (w / 2, 52), "mm"), farba, dict(kind="gladki", rough=0.4))]
    return Sprite(stack(w, h, parts, seed=len(txt) + 3), f"wstega-{txt}", rim=2, clean=False)


# ---------- ogień, dym, niebo ----------

@lru_cache(None)
def plomien(v=0, w=120, h=200):
    """Płomień z trzech warstw papieru (czerwony, pomarańczowy, żółty); v — wariant kształtu (migotanie)."""
    r = random.Random(500 + v)

    def jezyk(cx, wd, hh, base):
        pts = [(cx - wd, base)]
        for k in range(1, 6):
            y = base - hh * k / 6
            pts.append((cx - wd * (1 - k / 6) + r.uniform(-6, 6), y))
        pts.append((cx + r.uniform(-10, 10), base - hh))
        for k in range(5, 0, -1):
            y = base - hh * k / 6
            pts.append((cx + wd * (1 - k / 6) + r.uniform(-6, 6), y))
        pts.append((cx + wd, base))
        return poly(pts)
    parts = [(jezyk(w / 2, w * 0.48, h * 0.96, h - 4), (206, 60, 34), dict(kind="gladki", edge=2)),
             (jezyk(w / 2 + r.uniform(-6, 6), w * 0.34, h * 0.72, h - 4), (244, 140, 40), dict(kind="gladki")),
             (jezyk(w / 2 + r.uniform(-4, 4), w * 0.2, h * 0.44, h - 4), (252, 222, 110), dict(kind="gladki"))]
    return _rek(f"plomien{v}{w}{h}", w, h, parts, seed=600 + v)


@lru_cache(None)
def dym(v=0, kolor=(150, 140, 130)):
    r = random.Random(80 + v)
    w, h = 420, 240
    pts = [(r.uniform(60, 360), r.uniform(80, 190)) for _ in range(9)]
    return _rek(f"dym{v}{kolor}", w, h, [(_kolka(pts, 62), kolor, dict(edge=3, contrast=0.6))])


@lru_cache(None)
def chmura(v=0, kolor=(246, 240, 226)):
    """Papierowa chmura z kółek z jasnym, dartym brzegiem."""
    r = random.Random(60 + v)
    w, h = 360, 170
    pts = [(60, 120), (300, 120)] + [(r.uniform(80, 280), r.uniform(60, 110)) for _ in range(6)]
    return _rek(f"chmura{v}{kolor}", w, h, [(_kolka(pts, 52), kolor, dict(kind="gladki", edge=5, contrast=0.8))])


NIEBA = {"dzien": ((140, 180, 210), (238, 228, 196)), "noc": ((16, 22, 52), (52, 50, 86)), "burza": ((70, 86, 80), (150, 160, 140)),
         "swit": ((60, 70, 120), (246, 176, 120)), "rano": ((150, 186, 214), (244, 226, 190)), "wnetrze": ((60, 60, 60), (90, 90, 90))}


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
def ksiezyc():
    """Sierp księżyca z papieru."""
    w = h = 200
    m = Image.new("L", (w * 2, h * 2), 0)
    d = ImageDraw.Draw(m)
    d.ellipse([20, 20, 380, 380], fill=255)
    d.ellipse([110, 0, 470, 330], fill=0)
    m = m.resize((w, h), Image.LANCZOS)
    im = paper(m, (240, 232, 196), "gladki", 9, edge=2)
    return Sprite(im, "ksiezyc", rim=2, clean=False)


@lru_cache(None)
def gwiazdka_nieba(kolor=(250, 236, 170)):
    return _rek(f"gwn{kolor}", 60, 60, [(gwiazdy([(30, 32, 28)]), kolor, dict(kind="gladki", edge=1))])


@lru_cache(None)
def wzgorze(seed, kolor, w=1500, h=420, base=120, amp=60):
    """Pasmo wzgórz z dartego papieru (arkusz z linią grzbietu u góry)."""
    return Sprite(Z0._sheet(w, h, seed, base, amp, kolor), f"wzgorze-{seed}-{kolor}", rim=2, clean=False, pad=0)


@lru_cache(None)
def pole(kolor=(150, 160, 84), w=1600, h=520):
    """Pole z trawą (płaski arkusz z linią trawy u góry)."""
    pts = [(x, 20 + 8 * math.sin(x / 50.0)) for x in range(0, w + 20, 20)] + [(w, h), (0, h)]
    im = piece(w, h, poly(pts), kolor, "gnieciony", edge=4, seed=91, rough=1.5, shade=-0.15)
    d = ImageDraw.Draw(im)
    r = random.Random(92)
    for _ in range(260):
        x, y = r.uniform(0, w), r.uniform(30, h)
        d.line([(x, y), (x + r.uniform(-4, 4), y - r.uniform(8, 18))], fill=_shade(kolor, 0.75) + (200,), width=2)
    return Sprite(im, f"pole{kolor}{w}{h}", rim=2, clean=False, pad=0)


@lru_cache(None)
def woda(kolor=(70, 110, 150), w=1700, h=300, fale=60, seed=3):
    """Pas wody z falkami (rzeka, port) — górna krawędź lekko falista."""
    pts = [(x, 10 + 5 * math.sin(x / 40.0 + seed)) for x in range(0, w + 20, 20)] + [(w, h), (0, h)]
    im = piece(w, h, poly(pts), kolor, "gnieciony", edge=3, seed=seed, rough=1.2, contrast=0.6)
    d = ImageDraw.Draw(im)
    r = random.Random(seed)
    jasna = tuple(min(255, int(v * 1.5)) for v in kolor)
    for _ in range(fale):
        x, y = r.uniform(0, w), r.uniform(20, h - 10)
        d.arc([x - 26, y - 7, x + 26, y + 7], 200, 340, fill=jasna + (190,), width=4)
    return Sprite(im, f"woda{kolor}{w}{h}{seed}", rim=1, clean=False, pad=0)


@lru_cache(None)
def las_kepka(v=0, kolor=(52, 96, 58)):
    """Kępa sosen (na mapie i w tle)."""
    r = random.Random(v)
    w, h = 170, 110
    parts = []
    for i in range(5):
        x = 18 + i * 32 + r.uniform(-6, 6)
        hh = r.uniform(70, 100)
        parts.append((poly([(x - 22, 106), (x, 106 - hh), (x + 22, 106)]), (kolor[0] + r.randint(-8, 8), kolor[1] + r.randint(-10, 10), kolor[2]),
                      dict(edge=1)))
    return _rek(f"las{v}{kolor}", w, h, parts)


@lru_cache(None)
def drzewo(v=0, kolor=(70, 110, 60)):
    """Liściaste drzewo: pień i korona z kółek."""
    r = random.Random(700 + v)
    w, h = 260, 340
    pts = [(r.uniform(60, 200), r.uniform(50, 190)) for _ in range(8)]
    return _rek(f"drzewo{v}{kolor}", w, h, [(rect(116, 170, 144, 338), (100, 72, 50)),
                                             (_kolka(pts, 64), kolor, dict(edge=3, contrast=1.1))])


# ---------- rama teatru w pionie (stała nakładka: lambrekin u góry, przód sceny na dole) ----------

@lru_cache(None)
def rama(Qs=1.0, zaczepka=ZACZEPKA):
    """Nakładka RGBA w rozmiarze klatki: ciemna rama z rzeźbionego drewna, granatowy lambrekin z frędzlą i zaczepką
    na tabliczce, przód sceny z rampą świateł i szyldem. Otwór: OTWOR."""
    s = Qs
    w, h = int(round(W * s)), int(round(H * s))
    x0, y0, x1, y1 = (int(round(v * s)) for v in OTWOR)
    drewno = (70, 42, 30)
    m = Image.new("L", (w, h), 255)
    ImageDraw.Draw(m).rectangle([x0, y0, x1, y1], fill=0)
    im = paper(m, drewno, "gnieciony", 5, contrast=0.9)
    d = ImageDraw.Draw(im)
    for k in range(3):
        d.rectangle([x0 - 4 * s - k, y0 - 4 * s - k, x1 + 4 * s + k, y1 + 4 * s + k], outline=GOLD + (255,), width=1)
    # lambrekin: aksamit w barwach obu stron — granat z czerwonymi fałdami, z frędzlą
    lam_h = int(150 * s)
    lam = Image.new("L", (w, lam_h), 0)
    dl = ImageDraw.Draw(lam)
    dl.rectangle([0, 0, w, int(118 * s)], fill=255)
    for i in range(8):
        cx = (i + 0.5) * w / 8
        dl.ellipse([cx - w / 16 - 2 * s, int(96 * s), cx + w / 16 + 2 * s, int(146 * s)], fill=255)
    lam_im = paper(lam, LAMBREKIN, "gnieciony", 9, contrast=0.8)
    a = np.asarray(lam_im, np.float32)
    xx = np.arange(w, dtype=np.float32)
    faldy = 0.78 + 0.22 * (0.5 + 0.5 * np.cos(xx / (w / 16) * math.pi))
    a[..., :3] *= faldy[None, :, None]
    lam_im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    im.alpha_composite(lam_im)
    d = ImageDraw.Draw(im)
    for i in range(8):
        cx = (i + 0.5) * w / 8
        d.arc([cx - w / 16, int(96 * s), cx + w / 16, int(146 * s)], 20, 160, fill=GOLD + (255,), width=max(2, int(4 * s)))
    f = ImageFont.truetype(FONT_PL, int(38 * s), index=PL_IDX)
    tw = max(f.getlength(z) for z in zaczepka)
    bw, bh = int(tw + 56 * s), int(98 * s)
    bx, by = (w - bw) // 2, int(12 * s)
    d.rounded_rectangle([bx + 4 * s, by + 5 * s, bx + bw + 4 * s, by + bh + 5 * s], int(8 * s), fill=(20, 10, 6, 140))
    d.rounded_rectangle([bx, by, bx + bw, by + bh], int(8 * s), fill=(240, 226, 194, 255), outline=GOLD + (255,), width=max(2, int(3 * s)))
    for n, z in enumerate(zaczepka):
        d.text((w / 2, by + bh * (0.3 + 0.42 * n)), z, font=f, fill=(48, 28, 22, 255) if n else LAMBREKIN + (255,), anchor="mm")
    ry = int(OTWOR[3] * s)
    d.rectangle([0, ry, w, ry + int(14 * s)], fill=GOLD + (255,))
    for i in range(9):
        cx = (i + 0.5) * w / 9
        d.ellipse([cx - 9 * s, ry + 20 * s, cx + 9 * s, ry + 38 * s], fill=(255, 226, 150, 255))
    g = Image.new("L", (w, h), 0)
    gd = ImageDraw.Draw(g)
    for i in range(9):
        cx = (i + 0.5) * w / 9
        gd.ellipse([cx - 40 * s, ry - 4 * s, cx + 40 * s, ry + 60 * s], fill=90)
    g = g.filter(ImageFilter.GaussianBlur(14 * s))
    g.paste(0, (0, 0, w, ry))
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




# ---------- znaki „à la After Effects”: usta, X, dymek, czat, +1, pierścień, grot ----------

@lru_cache(None)
def usta():
    """Otwarte usta lalki (owal) — skalowane w pionie z otwarciem."""
    return _rek("usta", 40, 40, [(ell(20, 20, 18, 18), (90, 30, 30), dict(kind="gladki", contrast=0.4)),
                                 (ell(20, 30, 11, 7), (200, 90, 90), dict(kind="gladki", contrast=0.3))])


@lru_cache(None)
def iks():
    return _rek("iks", 40, 40, [(_band((6, 6), (34, 34), 7), INK), (_band((34, 6), (6, 34), 7), INK)])


@lru_cache(None)
def iks_duzy():
    """Czerwony X przekreślający (wyskakuje z odbiciem)."""
    return _rek("iks_duzy", 200, 200, [(_band((24, 24), (176, 176), 30), (200, 34, 34), dict(kind="gladki", edge=3)),
                                       (_band((176, 24), (24, 176), 30), (200, 34, 34), dict(kind="gladki", edge=3))])


@lru_cache(None)
def grot(kolor=(196, 40, 36)):
    return _rek(f"grot{kolor}", 60, 60, [(poly([(2, 4), (58, 30), (2, 56), (16, 30)]), kolor, dict(kind="gladki", edge=1))])


def _font(size):
    return ImageFont.truetype(FONT_PL, size, index=BOLD_IDX)


def _zawin(txt, f, maks):
    out, cur = [], ""
    for w in txt.split():
        nxt = (cur + " " + w).strip()
        if f.getlength(nxt) <= maks or not cur:
            cur = nxt
        else:
            out.append(cur)
            cur = w
    return out + ([cur] if cur else [])


@lru_cache(maxsize=4000)
def dymek(txt, n, size=30, strona=1, kolor=(250, 246, 236), farba=(40, 30, 26), maks_w=300):
    """Dymek komiksowy z ogonkiem w stronę mówiącego; tekst — pierwsze n znaków (pisanie na oczach). Wielkość dymku liczy się
    z całego tekstu (nie skacze przy pisaniu). Zwraca (Sprite, (x, y) czubka ogonka w pikselach wycinka, (szer., wys.))."""
    ss = 2
    f = _font(size * ss)
    lines = _zawin(txt, _font(size), maks_w)
    lh = size * 1.18
    tw = max(_font(size).getlength(l) for l in lines)
    bw, bh = int(tw + size * 1.4), int(lh * len(lines) + size * 0.9)
    ogon = int(size * 1.3)
    w, h = bw + 12, bh + ogon + 12
    m = Image.new("L", (w * ss, h * ss), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([6 * ss, 6 * ss, (6 + bw) * ss, (6 + bh) * ss], int(size * 0.7 * ss), fill=255)
    if strona > 0:
        tx = 6 + bw * 0.22
        d.polygon([(tx * ss, (bh - 4) * ss), ((tx + size * 0.9) * ss, (bh - 4) * ss), ((tx - size * 0.5) * ss, (bh + ogon + 4) * ss)], fill=255)
        tip = (tx - size * 0.5, bh + ogon + 4)
    else:
        tx = 6 + bw * 0.78
        d.polygon([(tx * ss, (bh - 4) * ss), ((tx - size * 0.9) * ss, (bh - 4) * ss), ((tx + size * 0.5) * ss, (bh + ogon + 4) * ss)], fill=255)
        tip = (tx + size * 0.5, bh + ogon + 4)
    m = m.resize((w, h), Image.LANCZOS)
    im = paper(m, kolor, "gladki", len(txt), contrast=0.5)
    e = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(5)), m)
    rim = Image.new("RGBA", (w, h), INK + (0,))
    rim.putalpha(e)
    im.alpha_composite(rim)
    if n > 0:
        T = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
        dt = ImageDraw.Draw(T)
        zostalo = n
        for i, ln in enumerate(lines):
            part = ln[:max(0, zostalo)]
            zostalo -= len(ln) + 1
            if part:
                x0 = (6 + bw / 2 - _font(size).getlength(ln) / 2) * ss
                dt.text((x0, (6 + size * 0.45 + lh * i + lh / 2) * ss), part, font=f, fill=farba + (255,), anchor="lm")
        im.alpha_composite(T.resize((w, h), Image.LANCZOS))
    return Sprite(im, f"dymek-{txt}-{n}", rim=1, clean=False, crop=False), tip, (bw, bh)


@lru_cache(None)
def okno_czatu(w, h):
    """Okno czatu z papieru (ciemne, ze złotą ramką i paskiem „SECRET CHAT”)."""
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([2, 2, w - 2, h - 2], 16, fill=255)
    im = paper(m, (44, 40, 46), "gladki", 5, contrast=0.6)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([2, 2, w - 2, h - 2], 16, outline=GOLD + (255,), width=3)
    d.rectangle([14, 10, w - 14, 40], fill=(70, 62, 66, 255))
    d.text((w / 2, 26), "SECRET CHAT · PLOMBIÈRES 1858", font=_font(20), fill=(230, 214, 170, 255), anchor="mm")
    return Sprite(im, f"czat{w}{h}", rim=2, clean=False, crop=False)


@lru_cache(maxsize=2000)
def wiadomosc(kto, txt, n, kolor, maks_w):
    """Jedna wiadomość czatu: imię nadawcy w jego barwie i tekst (pierwsze n znaków)."""
    f1, f2 = _font(18), _font(27)
    pelny = f"{kto}: {txt}"
    w = int(min(maks_w + 40, f1.getlength(kto + ": ") + f2.getlength(txt)) + 36)
    h = 60
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([2, 2, w - 2, h - 2], 14, fill=255)
    im = paper(m, (238, 230, 210), "gladki", len(pelny), contrast=0.5)
    d = ImageDraw.Draw(im)
    x = 16
    d.text((x, h / 2), kto + ":", font=f1, fill=tuple(kolor) + (255,), anchor="lm")
    x += f1.getlength(kto + ": ")
    d.text((x, h / 2 + 1), txt[:n], font=f2, fill=(40, 30, 26, 255), anchor="lm")
    return Sprite(im, f"wiad-{kto}-{txt}-{n}", rim=1, clean=False, crop=False)


@lru_cache(None)
def napis_jasny(txt, size, kolor):
    """Gruby jasny napis z ciemnym obrysem (+1, liczby na mapie)."""
    f = _font(size * 2)
    w, h = int(f.getlength(txt) + size), int(size * 2.6)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((w / 2, h / 2), txt, font=f, fill=tuple(kolor) + (255,), anchor="mm", stroke_width=int(size * 0.18), stroke_fill=(30, 40, 30, 255))
    return Sprite(im.resize((w // 2, h // 2), Image.LANCZOS), f"jasny-{txt}", rim=0, clean=False)


@lru_cache(None)
def pierscien(grub=1.0):
    """Pierścień światła (fala): miękki obręcz, środek przezroczysty."""
    r = 256
    yy, xx = np.mgrid[0:2 * r, 0:2 * r].astype(np.float32)
    d = np.sqrt((xx - r) ** 2 + (yy - r) ** 2) / r
    a = np.exp(-((d - 0.86) / (0.06 * grub)) ** 2) + 0.25 * np.clip(1 - d, 0, 1) ** 3
    out = np.dstack([np.ones_like(a), np.ones_like(a), np.ones_like(a), np.clip(a, 0, 1)])
    return Sprite(Image.fromarray((out * 255).astype(np.uint8), "RGBA"), f"pierscien{grub}", rim=0, clean=False, pad=0)


@lru_cache(None)
def napis_mapy(txt, size=40, kolor=(60, 40, 30), obrys=(244, 236, 214)):
    """Nazwa na mapie: grube litery z jasnym obrysem (czytelne na telefonie — Wytyczne, „Skąd te zasady”, Grunwald 29.11)."""
    f = _font(size * 2)
    w, h = int(f.getlength(txt) + size * 1.2), int(size * 2.8)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=f, fill=kolor + (255,), anchor="mm", stroke_width=int(size * 0.22), stroke_fill=obrys + (255,))
    return Sprite(im.resize((w // 2, h // 2), Image.LANCZOS), f"mapa-{txt}", rim=0, clean=False)


@lru_cache(None)
def kropka_miasta(kolor=(40, 30, 26)):
    return _rek(f"kropka{kolor}", 40, 40, [(ell(20, 20, 14, 14), (244, 236, 214)), (ell(20, 20, 9, 9), kolor)])


@lru_cache(None)
def choragiewka(kraj, w=90, h=150):
    """Chorągiewka na szpilce: „piemont” (błękit z krzyżem Sabaudii), „wlochy” (trójkolorowa), „austria”, „francja”."""
    parts = [(rect(6, 4, 12, h - 2), (90, 66, 46))]
    if kraj == "wlochy":
        parts += [(rect(12, 6, 38, 66), ZIELEN_W), (rect(38, 6, 64, 66), BIEL), (rect(64, 6, 90, 66), CZERWIEN_W)]
    elif kraj == "piemont":
        parts += [(rect(12, 6, 90, 66), BLEKIT), (rect(44, 16, 58, 56), BIEL), (rect(28, 30, 74, 42), BIEL)]
    elif kraj == "austria":
        parts += [(rect(12, 6, 90, 36), (236, 196, 60)), (rect(12, 36, 90, 66), (30, 28, 30))]
    elif kraj == "francja":
        parts += [(rect(12, 6, 38, 66), (40, 60, 150)), (rect(38, 6, 64, 66), BIEL), (rect(64, 6, 90, 66), (196, 40, 46))]
    elif kraj == "garibaldi":
        parts += [(rect(12, 6, 90, 66), CZERWIEN)]
    return _rek(f"chor-{kraj}", w, h, parts)


@lru_cache(None)
def korona():
    pts = [(10, 110), (10, 40), (40, 76), (70, 20), (100, 70), (130, 20), (160, 76), (190, 40), (190, 110)]
    return _rek("korona", 200, 130, [(poly(pts), GOLD, dict(kind="gladki", edge=2, contrast=1.2)), (rect(10, 100, 190, 124), _shade(GOLD, 0.8)),
                                     (_kolka([(70, 20), (130, 20), (40, 76), (160, 76)], 9), (200, 40, 50)), (ell(100, 112, 10, 8), BLEKIT)])


@lru_cache(None)
def watykan():
    """Bazylika św. Piotra w miniaturze (kopuła, fasada, ciemne drzwi) — na mapie przy Rzymie."""
    parts = [(rect(20, 120, 220, 230), (232, 224, 200), dict(edge=2)), (ell(120, 100, 54, 56), (210, 204, 186), dict(edge=2)),
             (rect(108, 28, 132, 52), (210, 204, 186)), (poly(_gwiazda(120, 20, 10, 4, 0.3)), GOLD),
             (poly([(10, 124), (120, 80), (230, 124)]), (220, 212, 190), dict(edge=2))]
    for x in range(36, 210, 26):
        parts.append((rect(x, 130, x + 8, 226), (200, 192, 170)))
    parts.append((poly([(96, 230), (96, 170), (120, 156), (144, 170), (144, 230)]), (40, 30, 28)))
    return _rek("watykan", 240, 236, parts)


@lru_cache(None)
def drzwi_watykanu():
    return _rek("drzwi_w", 52, 80, [(poly([(2, 78), (2, 16), (26, 2), (50, 16), (50, 78)]), (110, 70, 40), dict(edge=1)),
                                    (rect(24, 14, 28, 76), (70, 44, 26)), (ell(40, 48, 3, 3), GOLD)])


@lru_cache(None)
def parowiec_ikona():
    """Mały parowiec na mapie (płynie w prawo): kadłub, koło łopatkowe, komin z dymem."""
    return _rek("parowiec_ikona", 160, 90, [(poly([(4, 52), (156, 52), (140, 80), (20, 80)]), (40, 36, 36), dict(edge=1)),
                                            (rect(20, 46, 140, 54), (196, 40, 36)), (ell(70, 52, 20, 20), (90, 70, 50)),
                                            (rect(90, 14, 104, 48), (40, 36, 36)), (rect(90, 14, 104, 20), (196, 40, 36))])


@lru_cache(None)
def glowka(jasna=False):
    """Główka do planszy „1 na 40” (koło twarzy i włosy); zapalona — ciepła i jasna, pozostałe szare."""
    sk = (255, 214, 120) if jasna else (176, 170, 160)
    return _rek(f"glowka{jasna}", 60, 70, [(ell(30, 40, 24, 28), sk, dict(kind="gladki")),
                                           (poly([(8, 34), (12, 18), (30, 10), (50, 18), (52, 34), (40, 26), (20, 26)]), (90, 66, 46)),
                                           (ell(22, 42, 3, 3), INK), (ell(38, 42, 3, 3), INK)])


@lru_cache(maxsize=200)
def wykres(proc, r=150):
    """Wykres-pierścień wypełniony do `proc` (0–100): błękit na jasnym papierze, w środku napis z procentem."""
    w = h = 2 * r + 20
    ss = 2
    m = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(m).ellipse([10 * ss, 10 * ss, (w - 10) * ss, (h - 10) * ss], fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    im = paper(m, (240, 232, 212), "gladki", 3, contrast=0.5)
    d = ImageDraw.Draw(im)
    d.pieslice([24, 24, w - 24, h - 24], -90, -90 + 360 * proc / 100, fill=BLEKIT + (255,))
    d.ellipse([r * 0.55 + 10, r * 0.55 + 10, w - 10 - r * 0.55, h - 10 - r * 0.55], fill=(240, 232, 212, 255))
    d.text((w / 2, h / 2), f"{proc:.1f}%", font=_font(int(r * 0.42)), fill=(40, 30, 26, 255), anchor="mm")
    d.ellipse([10, 10, w - 10, h - 10], outline=INK + (255,), width=3)
    return Sprite(im, f"wykres{proc}", rim=2, clean=False)


@lru_cache(maxsize=200)
def kreda(txt, n, size=64):
    """Napis kredą (pierwsze n znaków) na przezroczystym tle — kładziony na tablicę."""
    f = _font(size)
    w, h = int(f.getlength(txt) + 20), int(size * 1.5)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, h / 2), txt[:n], font=f, fill=(240, 240, 232, 235), anchor="lm")
    a = np.asarray(im, np.float32)
    rng = np.random.default_rng(4)
    a[..., 3] *= np.clip(0.65 + 0.35 * rng.random(a.shape[:2]), 0, 1)
    return Sprite(Image.fromarray(a.astype(np.uint8), "RGBA"), f"kreda-{txt}-{n}", rim=0, clean=False, crop=False)


# ---------- dekoracje: Plombières, morze, Teano, dwie wioski, klasa, kuchnia ----------

@lru_cache(None)
def tapeta(w=1500, h=1100, kolor=(226, 214, 180), pasy=(150, 166, 120)):
    """Ściana salonu w Plombières: tapeta w pasy, boazeria, gzyms."""
    parts = [(rect(0, 0, w, h), kolor, dict(kind="gladki", contrast=0.6))]
    for x in range(20, w, 70):
        parts.append((rect(x, 60, x + 22, h - 300), pasy, dict(kind="gladki", contrast=0.5)))
    parts += [(rect(0, 0, w, 60), _shade(kolor, 0.85)), (rect(0, h - 300, w, h), (130, 92, 60), dict(kind="gladki", contrast=0.9))]
    for x in range(40, w, 180):
        parts.append((rect(x, h - 270, x + 130, h - 40), (112, 78, 50)))
    return Sprite(stack(w, h, parts, seed=301), "tapeta_plombieres", rim=2, clean=False, pad=0)


@lru_cache(None)
def okno_sosny(w=300, h=520):
    """Wysokie okno z zasłonami; za szybą sosny Wogezów i niebo."""
    parts = [(rect(20, 20, w - 20, h - 20), (176, 206, 220), dict(kind="gladki")),
             (poly([(20, h - 20), (20, 300), (80, 200), (140, 300), (200, 180), (w - 20, 280), (w - 20, h - 20)]), (58, 96, 66))]
    for x in range(30, w - 30, 46):
        parts.append((poly([(x, h - 40), (x + 22, h - 200), (x + 44, h - 40)]), (40, 78, 50)))
    parts += [(rect(w / 2 - 5, 20, w / 2 + 5, h - 20), (240, 234, 220)), (rect(20, h / 2 - 5, w - 20, h / 2 + 5), (240, 234, 220)),
              (poly([(0, 0), (70, 0), (60, h), (0, h)]), (120, 40, 50), dict(edge=2)), (poly([(w - 70, 0), (w, 0), (w, h), (w - 60, h)]), (120, 40, 50), dict(edge=2))]
    return _rek("okno_sosny", w, h, parts)


@lru_cache(None)
def stolik():
    """Okrągły stolik z mapą Włoch (mała mapka-but na blacie, w proporcjach)."""
    return _rek("stolik", 300, 260, [(ell(150, 60, 140, 30), (120, 80, 50), dict(edge=2)), (rect(136, 70, 164, 230), (100, 66, 42)),
                                      (poly([(90, 250), (210, 250), (180, 230), (120, 230)]), (100, 66, 42)),
                                      (ell(150, 56, 96, 18), (236, 226, 196)),
                                      (poly([(140, 44), (160, 46), (172, 58), (166, 66), (158, 60), (150, 64), (146, 54)]), BLEKIT)])


@lru_cache(None)
def parkiet(kolor=(150, 100, 64), w=1600, h=420):
    parts = [(rect(0, 0, w, h), kolor, dict(kind="gladki", contrast=0.8))]
    for x in range(0, w, 60):
        parts.append((rect(x, 0, x + 3, h), _shade(kolor, 0.75)))
    return Sprite(stack(w, h, parts, seed=303), f"parkiet{kolor}", rim=2, clean=False, pad=0)


@lru_cache(None)
def parowiec(nazwa="PIEMONTE"):
    """Parowiec kołowy z 1860 r. (płynie w prawo): czarny kadłub z czerwonym pasem, koło łopatkowe w obudowie, dwa maszty,
    komin; nazwa na burcie. Koło osobno (kolo_lopatkowe), żeby się obracało."""
    w, h = 900, 420
    parts = [(poly([(20, 300), (880, 300), (840, 400), (80, 400)]), (34, 32, 34), dict(edge=2)),
             (rect(40, 300, 860, 318), (196, 40, 36)),
             (rect(120, 250, 760, 302), (120, 90, 64), dict(kind="gladki")),
             (rect(410, 60, 470, 260), (40, 36, 36)), (rect(410, 60, 470, 80), (196, 40, 36)),
             (rect(196, 20, 206, 260), (110, 80, 50)), (rect(676, 30, 686, 260), (110, 80, 50)),
             (ell(440, 330, 110, 70), (90, 70, 50), dict(edge=2))]
    im = stack(w, h, parts, seed=311)
    d = ImageDraw.Draw(im)
    d.text((660, 358), nazwa, font=_font(34), fill=(236, 226, 196, 255), anchor="mm")
    return Sprite(im, f"parowiec-{nazwa}", rim=2, clean=False)


@lru_cache(None)
def kolo_lopatkowe():
    parts = [(ell(100, 100, 96, 96), (80, 60, 44), dict(edge=2)), (ell(100, 100, 40, 40), (60, 44, 32))]
    for k in range(8):
        a = math.radians(k * 45)
        parts.append((_band((100 + 30 * math.cos(a), 100 + 30 * math.sin(a)), (100 + 92 * math.cos(a), 100 + 92 * math.sin(a)), 14), (120, 92, 64)))
    return _rek("kolo_lopatkowe", 200, 200, parts)


@lru_cache(None)
def dab(v=0):
    """Dąb pod Teano: szeroka korona z kółek, gruby krzywy pień."""
    r = random.Random(900 + v)
    w, h = 340, 380
    pts = [(r.uniform(50, 290), r.uniform(50, 200)) for _ in range(11)]
    return _rek(f"dab{v}", w, h, [(poly([(150, 378), (156, 220), (140, 180), (170, 190), (190, 160), (196, 220), (200, 378)]), (96, 70, 48)),
                                  (_kolka(pts, 68), (88, 118, 58), dict(edge=3, contrast=1.1)),
                                  (_kolka(pts[:5], 40), (110, 140, 70))])


@lru_cache(None)
def mur_kamienny(w=900, h=90):
    parts = [(rect(0, 10, w, h), (186, 172, 146), dict(edge=2))]
    r = random.Random(41)
    for y in (16, 48):
        x = r.uniform(-30, 0)
        while x < w:
            ww = r.uniform(50, 90)
            parts.append((ell(x + ww / 2, y + 16, ww / 2 - 3, 14), (170 + r.randint(-10, 10), 156 + r.randint(-10, 10), 130)))
            x += ww
    return Sprite(stack(w, h, parts, seed=42), "mur_kamienny", rim=2, clean=False)


@lru_cache(None)
def winnica(w=1400, h=300, kolor=(120, 150, 70)):
    """Zbocze z rzędami winorośli."""
    pts = [(0, 60), (w * 0.3, 20), (w * 0.6, 50), (w, 10), (w, h), (0, h)]
    parts = [(poly(pts), kolor, dict(edge=3))]
    for i in range(9):
        y = 70 + i * 26
        parts.append((rect(0, y, w, y + 7), _shade(kolor, 0.7)))
    return Sprite(stack(w, h, parts, seed=51), f"winnica{kolor}", rim=2, clean=False, pad=0)


@lru_cache(None)
def dom_wiejski(v=0, kolor=(214, 192, 150)):
    """Kamienny dom wiejski z czerwonym dachem z dachówek, okienka z okiennicami."""
    r = random.Random(60 + v)
    w, h = 200, 190
    wys = r.uniform(110, 140)
    parts = [(rect(20, h - wys, 180, h), kolor, dict(edge=2, contrast=1.1)),
             (poly([(6, h - wys + 6), (100, h - wys - 54), (194, h - wys + 6)]), (176, 76, 52), dict(edge=2))]
    for x in (48, 128):
        parts += [(rect(x, h - wys + 30, x + 26, h - wys + 64), (60, 48, 40)), (rect(x - 8, h - wys + 30, x, h - wys + 64), (90, 120, 80)),
                  (rect(x + 26, h - wys + 30, x + 34, h - wys + 64), (90, 120, 80))]
    parts.append((rect(86, h - 52, 114, h), (96, 64, 40)))
    return _rek(f"dom{v}{kolor}", w, h, parts)


@lru_cache(None)
def dzwonnica(v=0):
    """Wiejska dzwonnica (campanile) z dzwonem."""
    w, h = 120, 380
    parts = [(rect(20, 70, 100, 380), (210, 190, 150), dict(edge=2)), (poly([(12, 74), (60, 6), (108, 74)]), (176, 76, 52), dict(edge=2)),
             (rect(38, 96, 82, 150), (60, 48, 40)), (ell(60, 132, 14, 16), GOLD)]
    if v:
        parts[0] = (rect(20, 70, 100, 380), (196, 180, 150), dict(edge=2))
    return _rek(f"dzwonnica{v}", w, h, parts)


@lru_cache(None)
def osiol():
    """Osioł z boku (idzie w prawo): szary, długie uszy, chwost."""
    parts = [(ell(130, 120, 80, 44), (150, 140, 132), dict(edge=2)),
             (poly([(190, 100), (230, 50), (262, 60), (270, 84), (240, 96), (214, 130)]), (150, 140, 132), dict(edge=2)),
             (poly([(232, 52), (226, 6), (238, 8), (244, 50)]), (140, 130, 122)), (poly([(244, 54), (250, 10), (262, 14), (254, 58)]), (140, 130, 122)),
             (ell(262, 84, 12, 10), (110, 100, 96)), (ell(244, 66, 3, 3), INK)]
    for x in (80, 104, 160, 184):
        parts.append((rect(x - 7, 150, x + 7, 236), (130, 122, 116)))
    parts.append((poly([(52, 112), (30, 170), (40, 172), (60, 120)]), (120, 110, 104)))
    return _rek("osiol", 300, 240, parts)


@lru_cache(None)
def sciana_klasy(w=1500, h=1100, kolor=(206, 214, 186)):
    parts = [(rect(0, 0, w, h), kolor, dict(kind="gladki", contrast=0.6)), (rect(0, h - 320, w, h), (150, 120, 84), dict(kind="gladki", contrast=0.8))]
    return Sprite(stack(w, h, parts, seed=401), "sciana_klasy", rim=2, clean=False, pad=0)


@lru_cache(None)
def tablica_szkolna(w=480, h=300):
    return _rek("tablica", w, h, [(rect(0, 0, w, h), (120, 84, 52), dict(edge=2)), (rect(14, 14, w - 14, h - 14), (40, 70, 56), dict(kind="gladki", contrast=1.2)),
                                  (rect(30, h - 18, 120, h - 6), (236, 236, 228))])


@lru_cache(None)
def lawka():
    return _rek("lawka", 260, 130, [(rect(0, 10, 260, 40), (140, 100, 64), dict(edge=2)), (rect(10, 40, 30, 130), (110, 76, 48)),
                                    (rect(230, 40, 250, 130), (110, 76, 48)), (rect(0, 70, 260, 86), (120, 86, 54))])


@lru_cache(None)
def telewizor(rok=1954):
    """Telewizor: z lat 50. (drewniana skrzynka na nóżkach, wypukły ekran, gałki) albo z 2015 r. (płaski). Ekran ze spikerką
    rysuje scena (obraz lalki przycięty do ekranu)."""
    if rok < 2000:
        return _rek("tv1954", 300, 360, [(rect(10, 10, 290, 240), (120, 80, 48), dict(edge=2)), (rect(30, 30, 210, 210), (40, 44, 44)),
                                          (ell(250, 70, 16, 16), (60, 50, 40)), (ell(250, 120, 16, 16), (60, 50, 40)),
                                          (rect(40, 240, 56, 356), (90, 60, 36)), (rect(244, 240, 260, 356), (90, 60, 36))])
    return _rek("tv2015", 420, 300, [(rect(10, 10, 410, 250), (24, 24, 28), dict(edge=2)), (rect(24, 24, 396, 236), (40, 44, 50)),
                                      (rect(190, 250, 230, 280), (24, 24, 28)), (rect(140, 280, 280, 294), (24, 24, 28))])


@lru_cache(None)
def ekran(rok=1954, w=180, h=180):
    """Obraz na ekranie: spikerka (1954, czarno-biały) albo spiker (2015) — górna połowa lalki na tle studia."""
    key = "spikerka" if rok < 2000 else "spiker"
    f = figura(key)
    body = f.body.mips[0]
    crop = body.crop((0, 0, body.size[0], 420))
    tlo = Image.new("RGBA", (w, h), (120, 124, 130, 255) if rok < 2000 else (40, 80, 140, 255))
    k = h * 1.05 / crop.size[1]
    c2 = crop.resize((int(crop.size[0] * k), int(crop.size[1] * k)), Image.LANCZOS)
    tlo.alpha_composite(c2, ((w - c2.size[0]) // 2, h - c2.size[1] + 10))
    if rok < 2000:
        g = tlo.convert("L").convert("RGBA")
        tlo = Image.blend(g, Image.new("RGBA", (w, h), (200, 210, 220, 255)), 0.15)
    a = np.asarray(tlo, np.float32)
    a[::3, :, :3] *= 0.86  # linie obrazu kineskopu
    return Sprite(Image.fromarray(a.astype(np.uint8), "RGBA"), f"ekran{rok}", rim=0, clean=False, crop=False, pad=0)


@lru_cache(None)
def sciana_kuchni(w=1500, h=1100):
    """Kuchnia wieczorem: kafelki do połowy, ciepła ściana, okno z nocą."""
    parts = [(rect(0, 0, w, h), (236, 214, 170), dict(kind="gladki", contrast=0.6))]
    for y in range(h - 420, h, 46):
        for x in range(0, w, 46):
            parts.append((rect(x + 2, y + 2, x + 44, y + 44), (226, 232, 230) if (x // 46 + y // 46) % 2 else (200, 220, 216)))
    parts += [(rect(560, 160, 860, 460), (240, 230, 200)), (rect(574, 174, 846, 446), (30, 36, 70)), (rect(706, 174, 714, 446), (240, 230, 200)),
              (ell(800, 230, 22, 22), (240, 230, 190))]
    return Sprite(stack(w, h, parts, seed=501), "sciana_kuchni", rim=2, clean=False, pad=0)


@lru_cache(None)
def stol_kuchenny():
    """Stół z obrusem w kratę (przód stołu zasłania siedzących od pasa)."""
    parts = [(rect(0, 0, 640, 180), (236, 230, 220), dict(edge=2))]
    for x in range(0, 640, 40):
        parts.append((rect(x, 0, x + 20, 180), (196, 60, 56)))
    for y in range(0, 180, 40):
        parts.append((rect(0, y, 640, y + 20), (196, 60, 56)))
    parts += [(rect(30, 180, 54, 300), (110, 76, 48)), (rect(586, 180, 610, 300), (110, 76, 48))]
    return _rek("stol_kuchenny", 640, 300, parts)


@lru_cache(None)
def szafka():
    return _rek("szafka", 460, 220, [(rect(0, 0, 460, 220), (150, 106, 70), dict(edge=2)), (rect(20, 30, 220, 200), (130, 90, 60)),
                                     (rect(240, 30, 440, 200), (130, 90, 60)), (ell(200, 115, 6, 6), GOLD), (ell(260, 115, 6, 6), GOLD)])


@lru_cache(None)
def tablica_glowek(w=380, h=470):
    """Plansza infografiki „1 na 40”: jasny papier z ramką i podpisem „1861”."""
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle([4, 4, w - 4, h - 4], 18, fill=255)
    im = paper(m, (244, 238, 220), "gladki", 8, contrast=0.5)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 4, h - 4], 18, outline=GOLD + (255,), width=4)
    d.text((w / 2, h - 26), "ITALIAN SPEAKERS, 1861", font=_font(22), fill=(60, 40, 30, 255), anchor="mm")
    return Sprite(im, "tablica_glowek", rim=2, clean=False)


@lru_cache(None)
def ptaszek():
    """Zielony ptaszek (lista zadań: zrobione)."""
    return _rek("ptaszek", 200, 200, [(_band((26, 104), (78, 160), 32), (60, 160, 80), dict(kind="gladki", edge=3)),
                                      (_band((70, 160), (176, 36), 32), (60, 160, 80), dict(kind="gladki", edge=3))])


# ---------- Litwa 1992: dres, tie-dye, nadruk kościotrupa (używa ich _korpus_img i _ramie_img) ----------

KOSZULKA = [(90, 204), (210, 204), (216, 300), (214, 432), (86, 432), (84, 300)]  # koszulka na arkuszu korpusu
RECAW_T = [(24, 12), (86, 12), (82, 96), (30, 96)]  # krótki rękaw na arkuszu ręki (110 × 300, bark w (55, 26))


def _napis_part(s, lustro=False):
    """Napis na piersi stroju meczowego (kosz) albo kurtki dresu (dres) — jeden kawałek arkusza korpusu. Na kurtce napis
    jest mniejszy i przesunięty w stronę tylnej ręki: przednia ręka leży na piersi i zasłaniała pierwszą albo ostatnią literę
    („SA” zamiast „USA”, reżyser 1.12); w warstwie do odbicia (lustro) przesunięcie jest w drugą stronę."""
    if s["stroj"] == "kosz":
        return (glyphs(s["napis"], 32, FONT_PL, BOLD_IDX, (150, 290), "mm"), s["pasy"] or BIEL, dict(kind="gladki", rough=0.4))
    dx = 18 if lustro else -18
    return (glyphs(s["napis"], 27, FONT_PL, BOLD_IDX, (150 + dx, 262), "mm"), s["pasy"] or BIEL, dict(kind="gladki", rough=0.4))


def _kurtka_parts(s, bez_napisu=False):
    """Kurtka dresu zapięta pod szyję: korpus, stójka, zamek, ściągacz, napis albo szachownica na piersi."""
    g, pas = s["gora"], s["pasy"] or BIEL
    parts = [(poly([(88, 204), (212, 204), (218, 300), (214, 426), (86, 426), (82, 300)]), g, dict(edge=2, shade=0.12)),
             (poly([(122, 190), (182, 190), (186, 222), (118, 222)]), _shade(g, 0.82), dict(edge=1)),
             (rect(149, 208, 153, 404), (214, 214, 210), dict(kind="gladki", contrast=0.4)),
             (rect(86, 404, 214, 426), _shade(g, 0.72))]
    if s["napis"] == "LTU":  # trójkolorowy pas Litwy przez pierś
        for i, c in enumerate((LT_ZOLTY, LT_ZIELEN, LT_CZERWIEN)):
            parts.append((rect(90, 300 + 9 * i, 210, 309 + 9 * i), c, dict(kind="gladki", contrast=0.5)))
    if s["napis"] and not bez_napisu:
        parts.append(_napis_part(s))
    if s["szachownica"]:  # chorwacka szachownica na piersi
        for i in range(5):
            for j in range(5):
                parts.append((rect(118 + 13 * i, 238 + 13 * j, 131 + 13 * i, 251 + 13 * j),
                              (196, 40, 44) if (i + j) % 2 == 0 else (244, 240, 232), dict(kind="gladki", contrast=0.3)))
    return parts


def _wzor_tiedye(w, h, seed, cx, cy):
    """Barwiony w spiralę papier w barwach Litwy (żółty, zielony, czerwony) z jaśniejszymi zaciekami — RGB 0..1."""
    rng = np.random.default_rng(1992 + seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    n = rng.random((max(2, h // 24), max(2, w // 24))).astype(np.float32)
    n = np.asarray(Image.fromarray(n).resize((w, h), Image.BICUBIC), np.float32)
    a = np.arctan2(yy - cy, xx - cx) / (2 * math.pi)
    r = np.hypot(xx - cx, yy - cy)
    v = (a * 2 + r / 34.0 + 0.35 * n + seed * 0.17) % 1.0
    kol = np.array([LT_ZOLTY, LT_ZIELEN, LT_CZERWIEN], np.float32) / 255.0
    f = v * 3
    i0 = np.floor(f).astype(int) % 3
    u = f - np.floor(f)
    m = np.clip((u - 0.78) / 0.22, 0, 1)[..., None]  # miękkie przejście do następnej barwy
    rgb = kol[i0] * (1 - m) + kol[(i0 + 1) % 3] * m
    zaciek = np.exp(-((u - 0.5) / 0.06) ** 2)[..., None] * 0.28  # jaśniejszy zaciek w środku pasa
    return np.clip(rgb + zaciek, 0, 1)


def _tiedye(im, pts, seed, extra=()):
    """Nakłada wzór tie-dye na wielokąt (i elipsy `extra`) arkusza, zachowując fakturę papieru (jasność spodu)."""
    w, h = im.size
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.polygon(pts, fill=255)
    for cx, cy, rx, ry in extra:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    a = np.asarray(im, np.float32) / 255.0
    mask = (np.asarray(m, np.float32) / 255.0) * a[..., 3]
    xs = [x for x, _ in pts]
    ys = [y for _, y in pts]
    wz = _wzor_tiedye(w, h, seed, (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    lum = np.clip(a[..., :3].mean(-1, keepdims=True) / 0.93, 0.6, 1.08)
    a[..., :3] = a[..., :3] * (1 - mask[..., None]) + wz * lum * mask[..., None]
    im.paste(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "RGBA"))


def _kosciotrup_nadruk(im, cx, cy, k=1.0):
    """Mały nadruk na piersi: kościotrup z piłką uniesioną do kosza (biały z ciemnym obrysem)."""
    d = ImageDraw.Draw(im)
    ink, bone, ball = (34, 26, 22, 255), (246, 242, 230, 255), (226, 110, 40, 255)

    def L(pts, wd):
        d.line(pts, fill=ink, width=int(wd + 4))
        d.line(pts, fill=bone, width=int(wd))
    L([(cx, cy - 18), (cx, cy + 30)], 5)                          # kręgosłup
    for dy in (-10, 0, 10):                                       # żebra
        L([(cx - 14, cy + dy), (cx + 14, cy + dy)], 4)
    L([(cx - 12, cy - 14), (cx - 26, cy - 38), (cx - 22, cy - 60)], 4)   # ręka lewa w górę
    L([(cx + 12, cy - 14), (cx + 28, cy - 40), (cx + 30, cy - 64)], 4)   # ręka prawa w górę z piłką
    L([(cx, cy + 30), (cx - 14, cy + 58)], 4)
    L([(cx, cy + 30), (cx + 14, cy + 58)], 4)
    d.ellipse([cx - 15, cy - 50, cx + 15, cy - 20], fill=ink)
    d.ellipse([cx - 12, cy - 47, cx + 12, cy - 23], fill=bone)
    d.ellipse([cx - 8, cy - 40, cx - 2, cy - 33], fill=ink)
    d.ellipse([cx + 2, cy - 40, cx + 8, cy - 33], fill=ink)
    d.ellipse([cx + 22, cy - 82, cx + 42, cy - 62], fill=ink)
    d.ellipse([cx + 24, cy - 80, cx + 40, cy - 64], fill=ball)


# ---------- rekwizyty i dekoracje Litwy 1992 ----------

@lru_cache(None)
def kurtka(key):
    """Sama kurtka dresu lalki (korpus i krótkie kikuty rękawów) — zrywana i rzucana w górę na podium."""
    s = spec(key)
    g = s["gora"]
    parts = [(poly([(54, 210), (90, 204), (96, 320), (60, 330)]), _shade(g, 0.9), dict(edge=2)),
             (poly([(210, 204), (246, 210), (240, 330), (204, 320)]), _shade(g, 0.86), dict(edge=2))] + _kurtka_parts(s)
    im = stack(FIG_W, 440, parts, seed=17)
    im = im.crop((48, 184, 252, 432))
    if s["szer"] != 1.0:
        im = im.resize((round(im.size[0] * s["szer"]), im.size[1]), Image.LANCZOS)
    return Sprite(im, f"kurtka-{key}", rim=2, clean=False)


@lru_cache(None)
def medal(kolor="braz", wstazka="lt"):
    """Medal na wstążce w kształcie V; kotwica (0.5, 0.0) — środek wstążki przy szyi."""
    w, h = 150, 198
    tarcza = {"braz": (138, 74, 36), "zloto": (255, 220, 40)}[kolor]  # mocny kontrast złota i brązu (Gemini 1.12)
    wst = {"lt": (178, 40, 44), "czerwona": (190, 30, 36), "tiedye": (246, 240, 228)}[wstazka]
    # Gemini 2.12 (0:12–0:14): „złoto na jasnym tle można lekko podbić obrysem lub kontrastem” — złoto: szerszy, prawie
    # czarny obrys i cienki jasny pierścień na zewnątrz (odcina się i od ciemnej sceny, i od żółtej tabliczki)
    ob = 46 if kolor == "zloto" else 42
    dysk = ([(ell(75, 150, 48, 48), (250, 244, 220), dict(kind="gladki", contrast=0.3))] if kolor == "zloto" else []) + [
            (ell(75, 150, ob, ob), (16, 9, 3) if kolor == "zloto" else (28, 16, 6), dict(kind="gladki", contrast=0.4)),  # obrys
            (ell(75, 150, 34, 34), tarcza, dict(kind="gladki", edge=2, contrast=1.3)),
            (ell(75, 150, 24, 24), _shade(tarcza, 0.86), dict(kind="gladki", contrast=1.1)),
            (poly(_gwiazda(75, 150, 13)), _shade(tarcza, 1.18), dict(kind="gladki")),
            (ell(62, 136, 10, 6), _shade(tarcza, 1.6), dict(kind="gladki", contrast=0.3))]  # połysk: jasny odblask na krążku
    im = stack(w, h, [(_band((34, 2), (70, 128), 31), (28, 16, 6), dict(kind="gladki", contrast=0.4)),  # obrys wstążki
                      (_band((116, 2), (80, 128), 31), (28, 16, 6), dict(kind="gladki", contrast=0.4)),
                      (_band((34, 2), (70, 128), 22), wst, dict(kind="gladki", contrast=0.6)),
                      (_band((116, 2), (80, 128), 22), _shade(wst, 0.9), dict(kind="gladki", contrast=0.6))], seed=5)
    if wstazka == "tiedye":
        _tiedye(im, [(20, 0), (130, 0), (88, 132), (62, 132)], 7)
    im.alpha_composite(stack(w, h, dysk, seed=6))
    return Sprite(im, f"medal-{kolor}-{wstazka}", rim=2, clean=False)


@lru_cache(None)
def flaga(kraj):
    """Flaga na maszt (kotwica przy drzewcu: lewa krawędź). LTU, USA, CRO, URSS."""
    w, h = 180, 112
    if kraj == "LTU":
        parts = [(rect(0, 0, w, 38), LT_ZOLTY), (rect(0, 37, w, 75), LT_ZIELEN), (rect(0, 74, w, h), LT_CZERWIEN)]
    elif kraj == "USA":
        parts = [(rect(0, 0, w, h), (236, 232, 222))]
        parts += [(rect(0, int(i * h / 13), w, int((i + 1) * h / 13)), (186, 34, 44)) for i in range(0, 13, 2)]
        parts += [(rect(0, 0, 78, int(7 * h / 13)), (40, 50, 110)),
                  (gwiazdy([(10 + 14 * i, 9 + 13 * j, 4) for i in range(5) for j in range(4)]), (240, 236, 226))]
    elif kraj == "CRO":
        parts = [(rect(0, 0, w, 38), (196, 40, 44)), (rect(0, 37, w, 75), (244, 240, 232)), (rect(0, 74, w, h), (40, 60, 140))]
        parts += [(rect(72 + 9 * i, 26 + 9 * j, 81 + 9 * i, 35 + 9 * j), (196, 40, 44) if (i + j) % 2 == 0 else (244, 240, 232))
                  for i in range(4) for j in range(5)]
    elif kraj == "URSS":
        parts = [(rect(0, 0, w, h), (196, 30, 34)), (poly(_gwiazda(34, 18, 9)), (240, 200, 80)),
                 (_band((24, 46), (46, 30), 6), (240, 200, 80)), (_band((26, 30), (44, 48), 5), (240, 200, 80))]
    else:
        raise KeyError(kraj)
    im = stack(w, h, [(p_[0], p_[1], dict(kind="gladki", contrast=0.6)) for p_ in parts], seed=len(kraj))
    return Sprite(im, f"flaga-{kraj}", rim=2, clean=False)


@lru_cache(None)
def maszt():
    return _rek("maszt", 16, 520, [(rect(5, 10, 11, 520), (200, 204, 210), dict(kind="gladki", contrast=0.6)),
                                   (ell(8, 9, 8, 8), GOLD, dict(kind="gladki"))])


PODIUM_W, PODIUM_H, PODIUM_GORA = 720, 330, {2: 86, 1: 0, 3: 132}  # arkusz podium i góry stopni (px arkusza od góry)
PODIUM_X = {2: (14, 246), 1: (246, 474), 3: (474, 706)}


@lru_cache(None)
def podium():
    """Podium 2–1–3 z białego kartonu z granatowym obrzeżem i numerami; dół arkusza = podłoga."""
    w, h = PODIUM_W, PODIUM_H
    parts = []
    for n, (x0, x1) in PODIUM_X.items():
        y0 = PODIUM_GORA[n]
        parts += [(rect(x0, y0, x1, h), (236, 232, 222), dict(edge=2, shade=0.08)),
                  (rect(x0, y0, x1, y0 + 14), (40, 56, 120), dict(kind="gladki")),
                  # numer tuż pod obrzeżem (Gemini 1.12: napis zasłaniał „3” — numer cały nad napisem), bez dopisku „BARCELONA 1992”
                  (glyphs(str(n), 76, FONT_PL, BOLD_IDX, ((x0 + x1) / 2, y0 + 45), "mm"), (40, 56, 120), dict(kind="gladki", rough=0.4))]
    return Sprite(stack(w, h, parts, seed=92), "podium", rim=2, clean=False, crop=False)


@lru_cache(None)
def hala_tlo():
    """Palau Sant Jordi od środka: granatowa ściana, dach z kratownicą, trybuny z rzędami papierowych główek i flag."""
    w, h = 1500, 1500
    rng = random.Random(1992)
    lum = texture("gladki", w, h, 21)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    top, dol = np.array((14, 20, 44), np.float32), np.array((40, 46, 78), np.float32)
    rgb = (top + (dol - top) * yy) / 255.0 * np.ones((h, w, 1), np.float32) * lum[..., None]
    im = Image.fromarray((np.dstack([np.clip(rgb, 0, 1), np.ones((h, w), np.float32)]) * 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    for x in range(-200, w + 200, 120):  # kratownica dachu
        d.line([(x, 0), (x + 160, 300)], fill=(70, 80, 110, 255), width=4)
        d.line([(x + 160, 0), (x, 300)], fill=(70, 80, 110, 255), width=4)
    d.line([(0, 300), (w, 300)], fill=(90, 100, 130, 255), width=8)
    kolory = [(220, 60, 60), (240, 200, 80), (60, 130, 80), (230, 230, 220), (70, 110, 190), (210, 140, 60), (150, 80, 160)]
    for rz in range(14):  # rzędy trybun: główki i barierki
        y = 470 + rz * 62
        d.rectangle([0, y + 24, w, y + 34], fill=(30, 34, 58, 255))
        x = rng.uniform(-10, 10)
        while x < w:
            c = tuple(int(v * 0.42 + 14) for v in rng.choice(kolory))  # tłum w półmroku: nie konkuruje z lalkami na podium
            r = rng.uniform(9, 12)
            d.ellipse([x - r, y + 10 - r * 1.2, x + r, y + 10 + r * 0.8], fill=c + (255,))
            d.ellipse([x - r * 0.7, y - 6 - r, x + r * 0.7, y - 6 + r * 0.6], fill=(112, 96, 86, 255))
            x += rng.uniform(24, 34)
        for _ in range(3):  # flagi w tłumie
            fx = rng.uniform(40, w - 40)
            fl = rng.choice([(LT_ZOLTY, LT_ZIELEN, LT_CZERWIEN), ((186, 34, 44), (236, 232, 222), (40, 50, 110)),
                             ((196, 30, 36), (240, 200, 60), (196, 30, 36))])
            for i, c in enumerate(fl):
                d.rectangle([fx, y - 40 + i * 8, fx + 36, y - 32 + i * 8], fill=tuple(int(v * 0.6) for v in c) + (255,))
            d.line([(fx, y - 40), (fx, y + 6)], fill=(200, 200, 200, 255), width=2)
    return Sprite(im, "hala-tlo", rim=0, clean=False, pad=0)


@lru_cache(None)
def stozek(w=320, h=1000):
    """Stożek światła reflektora (dodawany): wąski u góry, szeroki i bledszy u dołu."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    k = yy / h
    szer = 0.08 + 0.42 * k
    d = np.abs(xx / w - 0.5) / szer
    a = np.clip(1 - d, 0, 1) ** 1.6 * (0.9 - 0.55 * k)
    im = np.dstack([np.ones((h, w, 3), np.float32), a])
    return Sprite(Image.fromarray((im * 255).astype(np.uint8), "RGBA"), f"stozek{w}{h}", rim=0, clean=False, pad=0)


KOSCIOTRUP_DLON = (196, 34)  # prawa dłoń kościotrupa na arkuszu 280 × 470


@lru_cache(None)
def kosciotrup():
    """Wielki papierowy kościotrup w spodenkach tie-dye, w wyskoku do kosza: prawa ręka w górze (piłka osobno — pilka())."""
    w, h = 280, 470
    B, C = (246, 242, 230), (40, 30, 26)

    def kosc(a, b, wd=20):
        return (_band(a, b, wd), B, dict(kind="gladki", edge=2, contrast=0.5))
    spodenki = [(100, 296), (180, 296), (196, 362), (150, 372), (140, 336), (130, 372), (84, 362)]
    parts = [kosc((140, 150), (140, 300), 18),
             kosc((100, 160), (180, 160), 14), kosc((104, 190), (176, 190), 14), kosc((108, 220), (172, 220), 14),
             kosc((108, 250), (172, 250), 12),
             kosc((112, 150), (84, 96)), kosc((84, 96), (70, 40)),
             kosc((168, 150), (190, 92)), kosc((190, 92), KOSCIOTRUP_DLON),
             (poly(spodenki), (246, 240, 228), dict(edge=2, kind="gladki", contrast=0.5)),
             kosc((116, 360), (90, 410)), kosc((90, 410), (110, 460)),
             kosc((166, 360), (196, 404)), kosc((196, 404), (184, 458)),
             (ell(140, 90, 44, 50), B, dict(kind="gladki", edge=2, contrast=0.5)),
             (ell(122, 86, 11, 13), C), (ell(158, 86, 11, 13), C), (poly([(134, 104), (146, 104), (140, 116)]), C),
             (rect(120, 124, 160, 130), C)]
    im = stack(w, h, parts, seed=13)
    _tiedye(im, spodenki, 5)
    return Sprite(im, "kosciotrup", rim=2, clean=False, crop=False)


KOSZ_OBRECZ = (100, 150)  # środek obręczy na arkuszu kosza 200 × 240


@lru_cache(None)
def kosz():
    """Kosz: tablica z czerwonym kwadratem, pomarańczowa obręcz i siatka."""
    w, h = 200, 240
    parts = [(rect(10, 10, 190, 140), (240, 238, 232), dict(edge=2)), (rect(70, 70, 130, 130), (196, 40, 44), dict(kind="gladki")),
             (rect(78, 78, 122, 122), (240, 238, 232), dict(kind="gladki"))]
    im = stack(w, h, parts, seed=3)
    d = ImageDraw.Draw(im)
    for i in range(7):  # siatka
        d.line([(64 + i * 12, 152), (78 + i * 7.5, 226)], fill=(244, 244, 240, 255), width=3)
    for yy in (172, 194, 214):
        d.line([(66 + (yy - 150) * 0.2, yy), (134 - (yy - 150) * 0.2, yy)], fill=(244, 244, 240, 255), width=2)
    d.ellipse([60, 140, 140, 160], outline=(226, 100, 30, 255), width=7)
    return Sprite(im, "kosz", rim=2, clean=False, crop=False)


@lru_cache(None)
def pilka():
    w = h = 80
    im = stack(w, h, [(ell(40, 40, 36, 36), (226, 110, 40), dict(kind="gladki", edge=2, contrast=0.8))], seed=4)
    d = ImageDraw.Draw(im)
    d.line([(4, 40), (76, 40)], fill=(40, 26, 20, 255), width=3)
    d.line([(40, 4), (40, 76)], fill=(40, 26, 20, 255), width=3)
    d.arc([12, 4, 68, 76], 300, 60, fill=(40, 26, 20, 255), width=3)
    d.arc([12, 4, 68, 76], 120, 240, fill=(40, 26, 20, 255), width=3)
    return Sprite(im, "pilka", rim=1, clean=False)


@lru_cache(None)
def scena_ciemna():
    """Ciemna scena otwarcia B: czarno-granatowa ściana z fałdami aksamitu."""
    w, h = 1500, 1500
    lum = texture("gnieciony", w, h, 31)
    xx = np.arange(w, dtype=np.float32)[None, :, None]
    faldy = 0.7 + 0.3 * (0.5 + 0.5 * np.cos(xx / 46.0 * math.pi))
    rgb = np.array((26, 24, 40), np.float32) / 255.0 * faldy * lum[..., None] * np.ones((h, 1, 1), np.float32)
    im = np.dstack([np.clip(rgb, 0, 1), np.ones((h, w), np.float32)])
    return Sprite(Image.fromarray((im * 255).astype(np.uint8), "RGBA"), "scena-ciemna", rim=0, clean=False, pad=0)


@lru_cache(None)
def podloga(kolor=(120, 84, 56), w=1700, h=420):
    """Parkiet hali (deski w głąb)."""
    im = piece(w, h, rect(0, 0, w, h), kolor, "gladki", edge=0, seed=8, contrast=0.6)
    d = ImageDraw.Draw(im)
    for x in range(-600, w + 600, 48):
        d.line([(w / 2 + (x - w / 2) * 0.35, 0), (x, h)], fill=_shade(kolor, 0.82) + (200,), width=2)
    return Sprite(im, f"podloga{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def parkiet_boiska(kolor=(196, 150, 96), linie=True, w=1800, h=420):
    """Arkusz parkietu (Sprite) — obraz z parkiet_obraz()."""
    return Sprite(parkiet_obraz(kolor, linie, w, h), f"parkiet{kolor}{linie}", rim=0, clean=False, pad=0)


@lru_cache(None)
def latka_parkietu(kolor, u0, v0, u1, v1):
    """Wycinek arkusza parkietu (piksele u0..u1, v0..v1): łatka, która zasłania postać wbitą w podłogę — położona na tym
    samym planie co parkiet, pokrywa się z nim co do piksela."""
    return Sprite(parkiet_obraz(kolor).crop((u0, v0, u1, v1)), f"latka{kolor}{u0}_{v0}", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def parkiet_obraz(kolor=(196, 150, 96), linie=True, w=1800, h=420):
    """Parkiet hali Palau Sant Jordi (własny arkusz Litwy, Wytyczne 1.33 — zamiast podłogi z zestawu „Bonnie and Clyde”):
    jasny klon w wąskich klepkach w poprzek kadru, gęstniejących w głąb, styki klepek na przemian; linie boiska — biała
    linia boczna, łuk rzutów za trzy i ciemniejsze pole pod koszem."""
    im = piece(w, h, rect(0, 0, w, h), kolor, "gladki", edge=0, seed=21, contrast=0.5)
    d = ImageDraw.Draw(im)
    y, krok, k = 0.0, 7.0, 0
    while y < h:
        d.line([(0, y), (w, y)], fill=_shade(kolor, 0.84) + (170,), width=1)
        r = random.Random(300 + k)
        x = r.uniform(0, 160)
        while x < w:
            d.line([(x, y), (x, y + krok)], fill=_shade(kolor, 0.78) + (150,), width=1)
            x += r.uniform(120, 200)
        y += krok
        krok *= 1.07
        k += 1
    if linie:
        biel = (246, 242, 232, 235)
        d.rectangle([w * 0.62, 0, w, h * 0.42], fill=_shade(kolor, 0.72) + (110,))
        d.line([(0, 34), (w, 34)], fill=biel, width=6)
        d.arc([w * 0.40, -h * 0.75, w * 1.30, h * 0.85], 95, 265, fill=biel, width=6)
        d.line([(w * 0.62, 0), (w * 0.62, h * 0.42)], fill=biel, width=5)
        d.line([(w * 0.62, h * 0.42), (w, h * 0.42)], fill=biel, width=5)
    return im


@lru_cache(None)
def posadzka_garazu(kolor=(104, 100, 96), w=1800, h=420):
    """Betonowa posadzka garażu w San Francisco: płyty z fugami w głąb, pęknięcie i plama oleju pod perkusją."""
    im = piece(w, h, rect(0, 0, w, h), kolor, "gladki", edge=0, seed=33, contrast=0.9)
    d = ImageDraw.Draw(im)
    for x in range(-900, w + 900, 300):  # fugi płyt w głąb
        d.line([(w / 2 + (x - w / 2) * 0.45, 0), (x, h)], fill=_shade(kolor, 0.7) + (200,), width=3)
    for y in (60, 170, 330):
        d.line([(0, y), (w, y)], fill=_shade(kolor, 0.72) + (190,), width=3)
    r = random.Random(7)
    pts = [(820, 90)]
    for _ in range(7):
        pts.append((pts[-1][0] + r.uniform(20, 60), pts[-1][1] + r.uniform(-14, 22)))
    d.line(pts, fill=_shade(kolor, 0.55) + (220,), width=2)
    d.ellipse([w * 0.40, h * 0.10, w * 0.47, h * 0.18], fill=(48, 44, 46, 70))  # mała plama oleju z tyłu, nie dziura na przodzie
    return Sprite(im, f"posadzka{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def deski_sceny(kolor=(52, 40, 36), w=1800, h=420):
    """Czarna scena Sabonisa: szerokie deski w poprzek, gwoździe i ślady taśmy (znaczniki aktorów) w barwach Litwy."""
    im = piece(w, h, rect(0, 0, w, h), kolor, "gladki", edge=0, seed=44, contrast=0.7)
    d = ImageDraw.Draw(im)
    y, krok, k = 0.0, 16.0, 0
    while y < h:
        d.line([(0, y), (w, y)], fill=_shade(kolor, 0.6) + (230,), width=2)
        r = random.Random(500 + k)
        for _ in range(6):
            x = r.uniform(0, w)
            d.ellipse([x - 2, y + krok / 2 - 2, x + 2, y + krok / 2 + 2], fill=_shade(kolor, 1.5) + (160,))
        y += krok
        krok *= 1.09
        k += 1
    for i, c in enumerate((LT_ZOLTY, LT_ZIELEN, LT_CZERWIEN)):  # znaczniki aktora z taśmy
        x0 = w * 0.42 + i * 22
        d.rectangle([x0, h * 0.18, x0 + 16, h * 0.18 + 6], fill=c + (200,))
    return Sprite(im, f"deski{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def strzep(v=0):
    """Podarty kawałek czerwonej flagi (spada pod nogi)."""
    r = random.Random(40 + v)
    pts = [(r.uniform(0, 30), r.uniform(0, 20)), (r.uniform(70, 110), r.uniform(0, 14)), (r.uniform(80, 120), r.uniform(50, 80)),
           (r.uniform(30, 60), r.uniform(60, 90)), (r.uniform(0, 20), r.uniform(40, 60))]
    parts = [(poly(pts), (196, 30, 34), dict(edge=2, kind="gladki"))]
    if v == 0:
        parts.append((poly(_gwiazda(50, 34, 12)), (240, 200, 80), dict(kind="gladki")))
    return _rek(f"strzep{v}", 120, 90, parts)


@lru_cache(None)
def konfetti(v=0):
    """Papierowe konfetti: mały prostokąt w złocie, czerwieni albo bieli (święto złotego medalu, Seul 1988)."""
    kolory = [(250, 210, 60), (200, 36, 40), (244, 240, 230), (236, 180, 40)]
    return _rek(f"konfetti{v}", 18, 11, [(rect(1, 1, 17, 10), kolory[v % 4], dict(kind="gladki", edge=1, contrast=0.4))])


# ---------- mapa 1990: blokada i pusta kasa ----------

@lru_cache(None)
def szlaban():
    """Szlaban graniczny: dwa słupki i belka w biało-czerwone pasy (blokada 1990)."""
    w, h = 200, 110
    parts = [(rect(10, 40, 24, 108), (90, 84, 80)), (rect(176, 40, 190, 108), (90, 84, 80)), (rect(8, 46, 192, 62), (240, 236, 228))]
    parts += [(rect(8 + 30 * i, 46, 23 + 30 * i, 62), (196, 36, 36)) for i in range(7)]
    return _rek("szlaban", w, h, parts)


@lru_cache(None)
def beczka():
    """Beczka ropy: ciemny walec z obręczami."""
    w, h = 60, 80
    return _rek("beczka", w, h, [(rect(6, 6, 54, 76), (40, 50, 70), dict(edge=2)), (ell(30, 8, 24, 5), (70, 80, 100)),
                                 (rect(4, 26, 56, 31), (150, 150, 160)), (rect(4, 52, 56, 57), (150, 150, 160))])


@lru_cache(None)
def skarbonka():
    """Różowa świnka-skarbonka ze szczeliną na monety."""
    w, h = 220, 170
    pink, ciemny = (236, 156, 170), (200, 110, 128)
    parts = [(ell(110, 92, 86, 62), pink, dict(edge=2, kind="gladki", contrast=0.6)),
             (poly([(60, 44), (76, 14), (92, 44)]), ciemny), (poly([(130, 40), (148, 12), (160, 42)]), ciemny),
             (ell(196, 96, 22, 18), ciemny, dict(kind="gladki")), (ell(190, 94, 4, 5), (90, 40, 50)), (ell(202, 94, 4, 5), (90, 40, 50)),
             (rect(52, 140, 72, 168), ciemny), (rect(140, 140, 160, 168), ciemny), (rect(96, 36, 132, 44), (90, 40, 50)),
             (ell(160, 74, 6, 7), (40, 28, 30))]
    return _rek("skarbonka", w, h, parts)


@lru_cache(None)
def cma(v=0):
    """Ćma z pustej kasy — dwa ujęcia skrzydeł (v 0: rozłożone, 1: złożone w górę)."""
    w, h = 90, 60
    kol = (168, 150, 120)
    if v == 0:
        parts = [(poly([(45, 30), (6, 8), (2, 34), (40, 40)]), kol), (poly([(45, 30), (84, 8), (88, 34), (50, 40)]), kol)]
    else:
        parts = [(poly([(45, 30), (24, 2), (14, 24), (40, 38)]), kol), (poly([(45, 30), (66, 2), (76, 24), (50, 38)]), kol)]
    parts.append((ell(45, 34, 6, 16), (90, 74, 60)))
    return _rek(f"cma{v}", w, h, parts)



# ---------- San Francisco: ulica, domy, Golden Gate, tramwaj ----------

@lru_cache(None)
def golden_gate():
    """Most Golden Gate we mgle: dwie wieże, pomost, liny nośne i wieszaki (czerwień „international orange”)."""
    w, h = 1000, 360
    kol = (196, 82, 50)
    parts = [(rect(0, 250, w, 268), _shade(kol, 0.9))]
    for x in (250, 750):
        parts += [(rect(x - 16, 20, x - 6, 330), kol), (rect(x + 6, 20, x + 16, 330), kol)]
        parts += [(rect(x - 16, y, x + 16, y + 8), kol) for y in (40, 110, 180, 240)]
    im = stack(w, h, parts, seed=12)
    d = ImageDraw.Draw(im)
    for a, b in ((-120, 250), (250, 750), (750, 1120)):
        pts = []
        for i in range(31):
            u = i / 30
            x = a + (b - a) * u
            y = (30 + 220 * (2 * u - 1) ** 2) if (a, b) == (250, 750) else (30 + 220 * (u if a > 0 else 1 - u) ** 1.6)
            pts.append((x, y))
        d.line(pts, fill=kol + (255,), width=5)
        for x, y in pts[::2]:
            d.line([(x, y), (x, 250)], fill=kol + (200,), width=2)
    return Sprite(im, "golden_gate", rim=2, clean=False)


@lru_cache(None)
def dom_wiktorianski(v=0):
    """Wiktoriański dom z San Francisco („Painted Lady”): elewacja w pastelu, wykusz z oknami, trójkątny szczyt z ozdobą,
    schody do drzwi (drzwi osobno — drzwi_domu()). Drzwi stoją w (70..120, 300..410) arkusza 240 × 440."""
    kolory = [((236, 178, 160), (120, 150, 180)), ((170, 200, 190), (190, 90, 90)), ((242, 220, 150), (90, 120, 160)),
              ((190, 170, 210), (230, 200, 120)), ((160, 196, 220), (200, 120, 80))]
    sc, tr = kolory[v % len(kolory)]
    w, h = 240, 440
    parts = [(rect(8, 110, 232, 440), sc, dict(edge=2, shade=0.08)),
             (poly([(0, 116), (120, 20), (240, 116)]), _shade(sc, 0.9), dict(edge=2)),
             (poly([(18, 112), (120, 36), (222, 112)]), tr, dict(kind="gladki")),
             (poly([(34, 108), (120, 48), (206, 108)]), _shade(sc, 0.95)),
             (ell(120, 86, 16, 16), BIEL),
             (rect(140, 150, 226, 280), _shade(sc, 0.92), dict(edge=2)),   # wykusz
             (rect(64, 290, 126, 420), (60, 44, 36)),                      # wnęka drzwi
             (rect(56, 284, 134, 294), tr), (rect(0, 420, 240, 440), (160, 150, 140))]
    for x, y in ((150, 170), (190, 170), (150, 222), (190, 222), (30, 160), (80, 160), (30, 220), (80, 220), (150, 320), (190, 320)):
        parts += [(rect(x - 4, y - 4, x + 30, y + 44), BIEL), (rect(x, y, x + 26, y + 40), (90, 120, 150))]
    for i in range(4):
        parts.append((rect(50 - i * 6, 420 - i * 0, 140 + i * 6, 428), (190, 180, 170)))
    return _rek(f"dom_wik{v}", w, h, parts, seed=200 + v)


@lru_cache(None)
def okno_ciemne():
    """Szyba okna na piętrze z ciemnym pokojem (reżyser 1.12: „w jednej z tych szyb u góry zrób na czarno, że ktoś jest
    w tym oknie i macha”) — arkusz 52 × 80 (szyba domu 26 × 40 w skali 2)."""
    return _rek("okno_ciemne", 52, 80, [(rect(0, 0, 52, 80), (22, 20, 28), dict(kind="gladki", contrast=0.3)),
                                         (rect(0, 0, 52, 6), (44, 40, 52), dict(kind="gladki"))])


@lru_cache(None)
def sasiad():
    """Sąsiadka w oknie (popiersie): siwy kok, okulary, różowy sweter — arkusz 52 × 60, ramiona na dole."""
    parts = [(poly([(4, 60), (9, 41), (43, 41), (48, 60)]), (214, 120, 150), dict(edge=2)),
             (rect(22, 34, 30, 43), SKORA),
             (ell(26, 26, 10, 12), SKORA, dict(edge=2)),
             (ell(26, 14, 12, 7), (196, 196, 204), dict(edge=2)),
             (ell(26, 6, 6, 5), (196, 196, 204), dict(edge=2)),
             (ell(22, 26, 3, 3), (40, 36, 44)), (ell(30, 26, 3, 3), (40, 36, 44)),
             (rect(18, 33, 34, 35), (150, 70, 80))]
    return _rek("sasiad", 52, 60, parts, seed=77)


@lru_cache(None)
def chlopak():
    """Chłopak w oknie żółtego domu (popiersie, zrzuca piłkę): niebieska czapka z daszkiem, zielona koszulka — 52 × 60."""
    parts = [(poly([(5, 60), (10, 42), (42, 42), (47, 60)]), (70, 150, 90), dict(edge=2)),
             (rect(22, 35, 30, 44), (226, 184, 150)),
             (ell(26, 27, 10, 11), (226, 184, 150), dict(edge=2)),
             (poly([(14, 22), (16, 12), (26, 8), (36, 12), (38, 22)]), (50, 80, 170), dict(edge=2)),
             (rect(32, 18, 46, 23), (50, 80, 170), dict(edge=1)),
             (ell(22, 28, 2.5, 2.5), (40, 36, 44)), (ell(30, 28, 2.5, 2.5), (40, 36, 44)),
             (poly([(20, 33), (32, 33), (26, 37)]), (150, 60, 60))]
    return _rek("chlopak", 52, 60, parts, seed=79)


@lru_cache(None)
def sasiad_reka():
    """Ręka sąsiadki do machania: rękaw swetra i dłoń na górze — obrót wokół dołu (barku)."""
    return _rek("sasiad_reka", 14, 34, [(rect(3, 12, 11, 34), (214, 120, 150), dict(edge=2)), (ell(7, 8, 6, 7), SKORA, dict(edge=2))], seed=78)


@lru_cache(None)
def drzwi_domu(kolor=(110, 60, 50)):
    """Drzwi wejściowe (otwierają się obrotem: skala w poziomie)."""
    w, h = 60, 130
    return _rek(f"drzwi{kolor}", w, h, [(rect(2, 2, 58, 128), kolor, dict(edge=2)), (rect(10, 12, 50, 56), _shade(kolor, 0.8)),
                                        (rect(10, 70, 50, 118), _shade(kolor, 0.8)), (ell(48, 66, 4, 4), GOLD)])


@lru_cache(None)
def stroma_ulica(w=1800, h=700):
    """Stroma ulica pod górę (w prawo): asfalt, chodnik, krawężnik."""
    def kraw(dy):
        return [(0, 260 + dy), (w, 20 + dy)]
    parts = [(poly([(0, 300), (w, 60), (w, h), (0, h)]), (96, 92, 90), dict(edge=0, kind="gnieciony", contrast=0.5)),
             (poly([(0, 260), (w, 20), (w, 60), (0, 300)]), (200, 194, 184), dict(kind="gladki"))]
    im = stack(w, h, parts, seed=41)
    d = ImageDraw.Draw(im)
    for x in range(0, w, 160):  # linie na asfalcie
        d.line([(x, 420 - x * 240 / w), (x + 70, 420 - (x + 70) * 240 / w)], fill=(230, 220, 140, 220), width=6)
    return Sprite(im, "stroma_ulica", rim=0, clean=False, pad=0)


@lru_cache(None)
def tramwaj():
    """Tramwaj linowy San Francisco: czerwono-kremowy wagonik z otwartymi bokami i dachem."""
    w, h = 300, 170
    parts = [(rect(10, 30, 290, 44), (110, 30, 30)), (rect(20, 44, 280, 120), (240, 226, 190), dict(edge=2)),
             (rect(20, 100, 280, 132), (176, 40, 40)), (rect(10, 132, 290, 142), (60, 50, 44)),
             (ell(70, 150, 16, 16), (40, 36, 34)), (ell(230, 150, 16, 16), (40, 36, 34))]
    parts += [(rect(36 + 48 * i, 54, 70 + 48 * i, 92), (150, 186, 206)) for i in range(5)]
    parts.append((glyphs("CABLE CAR", 16, FONT_PL, BOLD_IDX, (150, 116), "mm"), (240, 220, 150), dict(kind="gladki")))
    return _rek("tramwaj", w, h, parts)


@lru_cache(None)
def kot():
    """Czarny kot w locie (łapy rozłożone, ogon w górę)."""
    w, h = 120, 80
    parts = [(ell(60, 44, 34, 18), (30, 28, 30)), (ell(96, 34, 16, 14), (30, 28, 30)), (poly([(86, 24), (90, 8), (98, 22)]), (30, 28, 30)),
             (poly([(100, 22), (108, 8), (110, 24)]), (30, 28, 30)), (poly([(26, 40), (2, 8), (10, 6), (34, 36)]), (30, 28, 30)),
             (rect(36, 56, 44, 76), (30, 28, 30)), (rect(76, 56, 84, 76), (30, 28, 30)), (ell(100, 32, 3, 3), (230, 210, 60))]
    return _rek("kot", w, h, parts)


@lru_cache(None)
def teczka():
    return _rek("teczka", 90, 70, [(rect(4, 16, 86, 68), (110, 70, 40), dict(edge=2)), (rect(30, 4, 60, 18), (80, 50, 30)),
                                   (rect(40, 36, 50, 44), GOLD)])


# ---------- garaż, zespół, czek ----------

@lru_cache(None)
def garaz():
    """Garaż z cegły z dużym otworem bramy (otwór 120..600 × 120..560 arkusza 720 × 600) i lampą nad bramą."""
    w, h = 720, 600
    m = Image.new("L", (w, h), 255)
    ImageDraw.Draw(m).rectangle([120, 120, 600, 600], fill=0)
    im = paper(m, (150, 70, 52), "gnieciony", 17, contrast=0.8)
    d = ImageDraw.Draw(im)
    for y in range(0, h, 22):  # cegły
        off = 0 if (y // 22) % 2 else 22
        for x in range(-22 + off, w, 44):
            if not (120 <= x <= 600 and y >= 120):
                d.rectangle([x, y, x + 40, y + 18], outline=(110, 50, 40, 160), width=2)
    d.rectangle([110, 110, 610, 122], fill=(60, 56, 54, 255))
    return Sprite(im, "garaz", rim=2, clean=False, crop=False)


@lru_cache(None)
def brama_rolowana():
    """Brama rolowana z poziomych listew (jedzie w górę)."""
    w, h = 480, 440
    parts = [(rect(0, 0, w, h), (180, 184, 188), dict(kind="gladki", edge=1))]
    parts += [(rect(0, y, w, y + 6), (130, 134, 140)) for y in range(30, h, 40)]
    parts.append((rect(200, h - 30, 280, h - 18), (90, 90, 96)))
    return _rek("brama", w, h, parts)


@lru_cache(None)
def gitara(v=0):
    """Gitara elektryczna (pionowo, gryf u góry); chwyt za szyjkę gryfu."""
    kol = [(196, 60, 40), (40, 90, 160), (230, 200, 120), (60, 60, 64)][v % 4]
    w, h = 80, 230
    parts = [(rect(34, 0, 46, 130), (120, 80, 50)), (rect(30, 0, 50, 18), (60, 50, 44)),
             (poly([(40, 118), (72, 140), (76, 196), (52, 228), (24, 226), (6, 196), (10, 150)]), kol, dict(edge=2)),
             (rect(30, 170, 50, 176), (220, 220, 220)), (ell(40, 200, 6, 6), (30, 30, 30))]
    return _rek(f"gitara{v}", w, h, parts)


@lru_cache(None)
def perkusja():
    w, h = 300, 200
    parts = [(ell(150, 140, 60, 56), (220, 220, 230), dict(edge=2)), (ell(150, 140, 50, 46), (200, 60, 60)),
             (ell(70, 120, 40, 14), (200, 200, 210)), (rect(30, 120, 110, 160), (200, 60, 60)),
             (ell(240, 120, 36, 12), (200, 200, 210)), (rect(204, 120, 276, 150), (200, 60, 60)),
             (rect(48, 40, 52, 120), (160, 160, 160)), (ell(50, 40, 40, 6), (220, 190, 80)),
             (rect(258, 30, 262, 120), (160, 160, 160)), (ell(260, 30, 38, 6), (220, 190, 80))]
    return _rek("perkusja", w, h, parts)


@lru_cache(None)
def dziura_w_parkiecie():
    """Dziura w parkiecie po wbiciu w ziemię (widok z ukosa): czarny otwór z poszarpanym brzegiem klepek — 160 × 46."""
    r = random.Random(5)
    pts = [(80 + 76 * math.cos(a) * (1 + 0.12 * r.uniform(-1, 1)), 23 + 20 * math.sin(a) * (1 + 0.15 * r.uniform(-1, 1)))
           for a in [i * 2 * math.pi / 18 for i in range(18)]]
    return _rek("dziura_w_parkiecie", 160, 46, [(poly(pts), (24, 18, 16), dict(edge=2))], seed=83)


@lru_cache(None)
def drzazga(v=0):
    """Drzazga z parkietu (wylatuje przy wbiciu w ziemię)."""
    dl = [26, 34, 20, 30][v % 4]
    return _rek(f"drzazga{v}", dl, 8, [(poly([(0, 4), (dl * 0.2, 0), (dl, 3), (dl * 0.8, 8)]), (214, 172, 112), dict(edge=1))], seed=85 + v)


@lru_cache(None)
def talerz_crash():
    """Duży talerz crash perkusji (widok lekko z góry): złoty, z kopułą i rowkami — arkusz 200 × 40."""
    parts = [(ell(100, 20, 98, 17), (222, 186, 84), dict(edge=2)), (ell(100, 20, 70, 12), (236, 204, 110)),
             (ell(100, 20, 40, 7), (214, 176, 76)), (ell(100, 18, 14, 5), (190, 150, 60), dict(edge=1))]
    return _rek("talerz_crash", 200, 40, parts, seed=81)


@lru_cache(None)
def paleczka():
    """Pałeczka perkusyjna: jasne drewno, ciemniejsza główka na górze — arkusz 16 × 150."""
    return _rek("paleczka", 16, 150, [(rect(5, 12, 11, 150), (214, 180, 130), dict(edge=1)), (ell(8, 10, 6, 9), (190, 150, 100), dict(edge=1))],
                seed=82)


@lru_cache(None)
def wzmacniacz():
    return _rek("wzmacniacz", 160, 150, [(rect(4, 4, 156, 146), (40, 36, 34), dict(edge=2)), (rect(14, 36, 146, 136), (90, 80, 70)),
                                         (rect(14, 12, 146, 28), (200, 190, 160))])


@lru_cache(None)
def nuta(v=0):
    """Nuta z papieru (ósemka albo dwie połączone)."""
    kol = [(250, 220, 90), (240, 120, 160), (120, 220, 200)][v % 3]
    if v % 2 == 0:
        parts = [(ell(18, 52, 14, 10), kol), (rect(28, 6, 34, 52), kol), (poly([(30, 6), (52, 18), (52, 30), (34, 20)]), kol)]
    else:
        parts = [(ell(14, 54, 12, 9), kol), (ell(48, 48, 12, 9), kol), (rect(22, 10, 27, 54), kol), (rect(56, 4, 61, 48), kol),
                 (poly([(22, 10), (61, 4), (61, 14), (22, 20)]), kol)]
    return _rek(f"nuta{v}", 70, 70, [(p[0], p[1], dict(kind="gladki", edge=2)) for p in parts])


@lru_cache(None)
def czek(tiedye=False, lustro=False):
    """Czek na 5000 dolarów (pusty: kwotę pokazuje licznik); wersja tie-dye — gag; lustro — odbity, żeby lalka zwrócona
    w lewo (która odbija trzymany wycinek) pokazywała czytelny napis."""
    w, h = 360, 160
    parts = [(rect(4, 4, w - 4, h - 4), (236, 232, 206), dict(edge=2, kind="gladki"))]
    im = stack(w, h, parts, seed=5)
    if tiedye:
        _tiedye(im, [(4, 4), (w - 4, 4), (w - 4, h - 4), (4, h - 4)], 9)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_PL, 18, index=BOLD_IDX)
    d.text((20, 18), "PAY TO THE ORDER OF", font=f, fill=(60, 50, 40, 255))
    d.text((20, 46), "LITHUANIA", font=f, fill=(30, 40, 90, 255))
    d.line([(20, 120), (200, 120)], fill=(60, 50, 40, 255), width=2)
    d.line([(214, 128), (240, 104), (262, 130), (290, 100), (330, 124)], fill=(30, 40, 90, 255), width=3)
    d.rectangle([228, 54, 340, 92], outline=(60, 50, 40, 255), width=2)
    if lustro:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return Sprite(im, f"czek{tiedye}{lustro}", rim=2, clean=False)


@lru_cache(None)
def karton():
    return _rek("karton", 220, 160, [(rect(4, 30, 216, 156), (196, 160, 110), dict(edge=2)), (poly([(4, 30), (40, 4), (110, 30)]), (176, 140, 92)),
                                      (poly([(216, 30), (180, 4), (110, 30)]), (176, 140, 92)), (rect(4, 84, 216, 94), (160, 130, 90))])


@lru_cache(None)
def koszulka_tie(v=0):
    """Koszulka tie-dye w barwach Litwy z nadrukiem kościotrupa (na sznurek i do kartonu)."""
    w, h = 200, 210
    pts = [(40, 10), (78, 4), (100, 20), (122, 4), (160, 10), (198, 54), (166, 76), (160, 206), (40, 206), (34, 76), (2, 54)]
    im = stack(w, h, [(poly(pts), (246, 240, 228), dict(edge=2, kind="gladki", contrast=0.5))], seed=70 + v)
    _tiedye(im, pts, 20 + v)
    _kosciotrup_nadruk(im, 100, 128, 1.0)
    return Sprite(im, f"koszulka_tie{v}", rim=2, clean=False)


# ---------- Barcelona: stragan ----------

@lru_cache(None)
def sagrada():
    """Sylwetka Sagrada Família: cztery smukłe wieże z dziurkami i dźwigi."""
    w, h = 360, 420
    kol = (196, 178, 150)
    parts = []
    for i, (x, hh) in enumerate(((70, 300), (130, 360), (230, 360), (290, 300))):
        parts += [(poly([(x - 22, h), (x - 22, h - hh + 60), (x, h - hh), (x + 22, h - hh + 60), (x + 22, h)]), _shade(kol, 1 - 0.04 * i))]
    parts += [(rect(40, h - 140, 320, h), _shade(kol, 0.9)), (rect(176, 60, 180, h - 140), (220, 180, 60)),
              (rect(140, 60, 260, 66), (220, 180, 60))]
    im = stack(w, h, parts, seed=33)
    d = ImageDraw.Draw(im)
    for x, hh in ((70, 300), (130, 360), (230, 360), (290, 300)):
        for y in range(h - hh + 80, h - 150, 26):
            d.ellipse([x - 4, y, x + 4, y + 10], fill=(90, 80, 70, 255))
    return Sprite(im, "sagrada", rim=2, clean=False)


@lru_cache(None)
def palma(v=0):
    w, h = 260, 420
    r = random.Random(80 + v)
    parts = [(poly([(122, 420), (138, 420), (134 + r.uniform(-6, 6), 120), (126, 120)]), (140, 100, 60))]
    for i in range(7):
        a = math.radians(-170 + i * 27 + r.uniform(-5, 5))
        x1, y1 = 130 + 120 * math.cos(a), 120 + 60 * math.sin(a) + 40
        parts.append((_band((130, 118), (x1, y1), 26), (60 + 10 * i % 30, 130, 60), dict(edge=2)))
    return _rek(f"palma{v}", w, h, parts)


@lru_cache(None)
def stragan():
    """Stragan z markizą w pasy i ladą."""
    w, h = 520, 360
    parts = [(rect(20, 60, 500, 360), (180, 150, 110), dict(edge=2)), (rect(40, 220, 480, 340), (140, 100, 70))]
    parts += [(poly([(x, 0), (x + 52, 0), (x + 60, 70), (x - 8, 70)]), (200, 40, 50) if i % 2 == 0 else (244, 240, 230))
              for i, x in enumerate(range(10, 510, 52))]
    return _rek("stragan", w, h, parts)


# ---------- hala: kosz na stojaku, tablica wyników, zdjęcie z Seulu ----------

@lru_cache(None)
def kosz_stojak():
    """Kosz na stojaku (z boku boiska): podstawa, słup, ramię, tablica, obręcz; obręcz w (88, 214) arkusza 300 × 620."""
    w, h = 300, 620
    parts = [(rect(150, 140, 176, 600), (60, 64, 70)), (poly([(150, 160), (176, 160), (110, 210), (96, 196)]), (60, 64, 70)),
             (rect(100, 560, 290, 620), (40, 44, 50)), (rect(30, 90, 120, 220), (240, 238, 232), dict(edge=2)),
             (rect(56, 140, 100, 196), (196, 40, 44)), (rect(62, 146, 94, 190), (240, 238, 232))]
    im = stack(w, h, parts, seed=7)
    d = ImageDraw.Draw(im)
    d.ellipse([52, 206, 124, 222], outline=(226, 100, 30, 255), width=7)
    for i in range(6):
        d.line([(58 + i * 12, 216), (70 + i * 8, 280)], fill=(244, 244, 240, 255), width=3)
    return Sprite(im, "kosz_stojak", rim=2, clean=False, crop=False)


KOSZ_STOJAK_OBRECZ = (88, 214)


@lru_cache(None)
def tablica_wynikow(gora, dol, kolor_dol=(250, 200, 60)):
    """Tablica wyników: ciemna skrzynka, u góry napis (np. „SEMIFINAL”), na dole wynik świecącymi cyframi."""
    w, h = 420, 220
    im = stack(w, h, [(rect(4, 4, w - 4, h - 4), (30, 30, 36), dict(edge=3)), (rect(20, 20, w - 20, 70), (50, 50, 60))], seed=9)
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FONT_PL, 34, index=BOLD_IDX)
    f2 = ImageFont.truetype(FONT_PL, 76, index=BOLD_IDX)
    d.text((w / 2, 46), gora, font=f1, fill=(240, 236, 220, 255), anchor="mm")
    d.text((w / 2, 140), dol, font=f2, fill=kolor_dol + (255,), anchor="mm")
    return Sprite(im, f"tablica_{gora}_{dol}", rim=2, clean=False)


@lru_cache(None)
def zdjecie_1988():
    """Zdjęcie z Seulu 1988 w ramce: ośmiu koszykarzy w czerwonych dresach CCCP na podium, złote krążki medali."""
    w, h = 300, 220
    im = stack(w, h, [(rect(4, 4, w - 4, h - 4), (244, 240, 228), dict(edge=2)), (rect(18, 18, w - 18, h - 46), (60, 70, 90))], seed=19)
    d = ImageDraw.Draw(im)
    d.rectangle([40, 130, 260, 174], fill=(220, 220, 214, 255))
    for i in range(8):
        x = 52 + i * 26
        d.ellipse([x - 8, 70, x + 8, 88], fill=(238, 206, 172, 255))
        d.rectangle([x - 10, 88, x + 10, 132], fill=(190, 30, 36, 255))
        d.ellipse([x - 4, 100, x + 4, 108], fill=(250, 210, 60, 255))
    f = ImageFont.truetype(FONT_PL, 18, index=BOLD_IDX)
    d.text((w / 2, h - 24), "SEOUL 1988 · USSR GOLD", font=f, fill=(60, 40, 30, 255), anchor="mm")
    return Sprite(im, "zdjecie_1988", rim=2, clean=False)
