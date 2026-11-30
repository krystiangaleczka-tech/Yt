"""Zestaw Shortsa „Italy Didn't Exist — How 7 States Became One” (teatr papierowy w pionie 9:16, kanał „Paper History”):
rama teatru w pionie (zielony lambrekin), lalki z lat 1850–1870 i dzisiejsze (Metternich, Cavour, Napoleon III, Garibaldi
i ochotnicy w czerwonych koszulach, król Wiktor Emanuel II, papież Pius IX, żołnierze austriaccy, francuscy, piemonccy
bersalierzy i burbońscy, chłopi z dwóch wiosek, nauczyciel, dzieci, babcia, wnuk), salon w Plombières, parowce na morzu,
droga pod Teano, dwie wioski za wzgórzem, klasa, telewizor z lat 50., kuchnia; znaki „à la After Effects”: dymki mowy,
wiadomości czatu, „+1”, pierścień fali, licznik. Mapa świata i państw z 1850 r.: mapa_it.py.

Wszystko wycinane kodem na nowo (Wytyczne 1.33: każdy film ma własne dekoracje i meble). Z poprzednich filmów bierze się
tylko silnik: papier.py w pionie (720 × 1280, „Grunwald”, „Biały Dom”), prymitywy papieru z output/pierwszy-cesarz/zestaw.py
(faktura, darty brzeg, klejenie kawałków, nitki, wysuwanie) i układ arkusza lalki (korpus 300 × 690, ręka na zawiasie
w barku), żeby lalka składała się tymi samymi liczbami (scena_it.lalka).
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

assert papier.W == 720, "zestaw_it musi używać pionowego papier.py (output/zjednoczenie-wloch)"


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
LAMBREKIN = (30, 84, 56)  # zielony aksamit (Włochy) zamiast granatu „Białego Domu”

# otwór sceny w kadrze 720 × 1280 (jak w „Grunwaldzie”, reżyser 28.11: scena długa w dół, napisy pod lampkami rampy)
OTWOR = (22, 118, 698, 1000)
LAMPKI_DOL = OTWOR[3] + 38
SZYLD, SZYLD_ROZMIAR, SZYLD_Y = "Paper History", 22, 1244  # szyld na dole (reżyser 29.11, Grunwald)
NAPIS_SRODEK = (LAMPKI_DOL + SZYLD_Y - SZYLD_ROZMIAR / 2) / 2
SRODEK = ((OTWOR[0] + OTWOR[2]) / 2, (OTWOR[1] + OTWOR[3]) / 2)
ZACZEPKA = ("HOW DID 7 STATES", "BECOME ITALY?")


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
            mozzetta=None)

LALKI = {
    # kanclerz Austrii Klemens von Metternich: ciemny frak, jasna kamizelka, siwe włosy, order i szarfa
    "metternich": dict(stroj="frak", gora=(38, 38, 50), dol=(44, 44, 54), kamizelka=(232, 226, 208), nogi_kolor=(236, 232, 222),
                       wlosy=(206, 202, 196), order=True, szarfa=(196, 50, 50), szer=0.98),
    # hrabia Camillo Cavour, premier Piemontu: okrągła twarz, okrągłe okulary, broda pod brodą, łysina, ciemny surdut
    "cavour": dict(stroj="frak", gora=(44, 42, 48), dol=(52, 50, 56), kamizelka=(70, 66, 72), nogi_kolor=(52, 50, 56),
                   wlosy=(130, 104, 80), fryzura="lysy", okulary=True, broda_pod=True, szer=1.12),
    # cesarz Francuzów Napoleon III: długie woskowane wąsy, bródka, granatowa kurtka, czerwone spodnie, kepi
    "napoleon3": dict(gora=GRANAT, dol=(176, 40, 44), kolnierz=(176, 40, 44), epolety=GOLD, glowa="kepi",
                      glowa_kolor=(176, 40, 44), wlosy=(70, 54, 40), wasy_dlugie=True, brodka=True),
    # Giuseppe Garibaldi: czerwona koszula, szare poncho, chusta pod szyją, okrągły kapelusz, długie włosy i broda
    "garibaldi": dict(stroj="koszula", gora=CZERWIEN, dol=(122, 122, 128), poncho=(150, 146, 138), chusta_szyja=(236, 226, 196),
                      glowa="kapelusz_g", glowa_kolor=(52, 48, 46), wlosy=(176, 124, 72), fryzura="dlugie", broda=True),
    # ochotnicy Tysiąca: czerwone koszule, różne spodnie i nakrycia
    "ochotnik1": dict(stroj="koszula", gora=CZERWIEN, dol=(100, 100, 110), glowa="kepi", glowa_kolor=(170, 36, 34), wlosy=(70, 50, 36)),
    "ochotnik2": dict(stroj="koszula", gora=(200, 46, 40), dol=(150, 130, 100), glowa="kapelusz_g", glowa_kolor=(60, 50, 40),
                      wasy=True, wlosy=(120, 80, 50), szer=1.06),
    "ochotnik3": dict(stroj="koszula", gora=(184, 38, 36), dol=(80, 80, 90), wlosy=(40, 32, 28), broda=True, szer=0.96),
    "ochotnik4": dict(stroj="koszula", gora=(196, 42, 38), dol=(120, 110, 96), glowa="kepi", glowa_kolor=(150, 34, 32),
                      wlosy=(150, 100, 60), wasy=True),
    # austriacka piechota 1859: białe kurtki, jasnoniebieskie spodnie, czarne czako
    "austriak1": dict(gora=(236, 234, 226), dol=(120, 150, 196), kolnierz=(190, 44, 44), glowa="czako", guziki=(200, 170, 90)),
    "austriak2": dict(gora=(236, 234, 226), dol=(120, 150, 196), kolnierz=(190, 44, 44), glowa="czako", guziki=(200, 170, 90),
                      wasy=True, wlosy=(140, 96, 56), szer=1.06),
    "austriak3": dict(gora=(236, 234, 226), dol=(120, 150, 196), kolnierz=(190, 44, 44), glowa="czako", guziki=(200, 170, 90),
                      bokobrody=True, szer=0.96),
    # francuska piechota liniowa: granatowa kurtka, czerwone spodnie i kepi
    "francuz1": dict(gora=GRANAT, dol=(176, 40, 44), kolnierz=(176, 40, 44), glowa="kepi", glowa_kolor=(176, 40, 44)),
    "francuz2": dict(gora=GRANAT, dol=(176, 40, 44), kolnierz=(176, 40, 44), glowa="kepi", glowa_kolor=(176, 40, 44), wasy=True,
                     wlosy=(60, 44, 34), szer=1.05),
    # piemonccy bersalierzy: granatowe mundury, okrągły kapelusz z pióropuszem z kogucich piór
    "bersalier1": dict(gora=(30, 40, 70), dol=(30, 40, 70), kolnierz=(176, 40, 44), glowa="bersalier", glowa_kolor=(30, 30, 34)),
    "bersalier2": dict(gora=(30, 40, 70), dol=(30, 40, 70), kolnierz=(176, 40, 44), glowa="bersalier", glowa_kolor=(30, 30, 34),
                       wasy=True, wlosy=(90, 60, 40), szer=1.05),
    # żołnierze Królestwa Obojga Sycylii: granatowe kurtki, białe spodnie, białe pasy, czako
    "burbon1": dict(gora=(40, 56, 110), dol=(236, 234, 226), pasy=(240, 238, 230), kolnierz=(190, 44, 44), glowa="czako"),
    "burbon2": dict(gora=(40, 56, 110), dol=(236, 234, 226), pasy=(240, 238, 230), kolnierz=(190, 44, 44), glowa="czako",
                    wasy=True, wlosy=(50, 38, 30), szer=1.06),
    # król Wiktor Emanuel II: ogromne podkręcone wąsy, bródka, mundur generała, błękitna szarfa, bikorn z białym pióropuszem
    "vittorio": dict(gora=GRANAT, dol=(52, 56, 80), kolnierz=(176, 40, 44), epolety=GOLD, szarfa=BLEKIT, glowa="bikorn",
                     pioro=(246, 244, 238), wlosy=(56, 42, 32), wasy_wielkie=True, brodka=True, szer=1.14),
    # papież Pius IX: biała sutanna, czerwona mozzetta, biała piuska, siwe włosy
    "papiez": dict(stroj="sutanna", gora=(246, 244, 238), dol=(246, 244, 238), mozzetta=(170, 30, 40), glowa="piuska",
                   glowa_kolor=(248, 246, 240), wlosy=(232, 230, 226), buty=(170, 30, 40), szer=1.08),
    # chłop z wioski piemonckiej: kapelusz z szerokim rondem, brązowa kurtka, czerwona chusta, wąsy
    "chlop_p": dict(stroj="cywil", gora=(124, 88, 58), kamizelka=(196, 176, 136), dol=(96, 84, 70), glowa="kapelusz_r",
                    glowa_kolor=(112, 92, 62), chusta_szyja=(196, 44, 40), wasy=True, wlosy=(80, 58, 40)),
    # chłop z wioski lombardzkiej: płaska czapka, niebieska koszula, fartuch, broda
    "chlop_l": dict(stroj="koszula", gora=(84, 110, 150), dol=(110, 98, 80), fartuch=(222, 212, 184), glowa="czapka",
                    glowa_kolor=(64, 58, 52), broda=True, wlosy=(110, 76, 46), szer=1.06),
    # nauczyciel: ciemny surdut, okulary, wąsy
    "nauczyciel": dict(stroj="frak", gora=(54, 52, 58), dol=(60, 58, 64), kamizelka=(206, 196, 170), nogi_kolor=(60, 58, 64),
                       wlosy=(96, 74, 52), okulary=True, wasy=True),
    # dzieci w klasie (ta sama lalka, mniejsza; różne koszule)
    "dziecko1": dict(stroj="koszula", gora=(214, 210, 196), dol=(60, 60, 80), wlosy=(70, 50, 36)),
    "dziecko2": dict(stroj="koszula", gora=(170, 196, 214), dol=(80, 70, 60), wlosy=(150, 100, 56), szer=0.96),
    "dziecko3": dict(kobieta=True, stroj="suknia", gora=(196, 120, 120), dol=(196, 120, 120), fryzura="kok", wlosy=(60, 42, 30)),
    # spikerka telewizji (1954): suknia, kok
    "spikerka": dict(kobieta=True, stroj="suknia", gora=(60, 60, 64), dol=(60, 60, 64), fryzura="kok", wlosy=(50, 40, 34)),
    # kuchnia 2015: babcia w czarnej chuście, wnuk w niebieskiej koszuli, spiker w garniturze
    "babcia": dict(kobieta=True, stroj="suknia", gora=(54, 48, 56), dol=(54, 48, 56), glowa="chusta", glowa_kolor=(36, 32, 36),
                   wlosy=(220, 218, 214), szer=1.06),
    "wnuk": dict(stroj="koszula", gora=(60, 120, 180), dol=(50, 60, 90), wlosy=(50, 38, 30)),
    "spiker": dict(stroj="frak", gora=(44, 46, 56), dol=(44, 46, 56), kamizelka=(236, 236, 240), nogi_kolor=(44, 46, 56),
                   wlosy=(60, 46, 36)),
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


def _korpus_img(s):
    L = s["nogi"]
    w, h = FIG_W, FIG_H + L
    Y = lambda y: y + L if y >= BIODRO else y
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])
    parts = []
    st, g, d_ = s["stroj"], s["gora"], s["dol"]
    _wlosy(s, parts, tyl=True)
    parts.append((rect(136, 158, 166, 216), _shade(s["skora"], 0.92)))  # szyja
    nk, buty = s["nogi_kolor"] or d_, s["buty"]
    if st in ("mundur", "frak", "cywil", "marynarz", "kapota", "koszula"):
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
    else:
        parts = [(ell(55, 26, 25, 23), rek), (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2))]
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
