"""Zestaw Shortsa „USA vs Great Britain — When the White House Burned” (teatr papierowy w pionie 9:16): rama teatru
w pionie, papierowa mapa Wielkich Jezior i wybrzeża Atlantyku, lalki z 1812–1814 (żołnierze USA, milicja, redcoaci,
kanadyjski milicjant, Dolley Madison, odźwierny, admirał Cockburn, oficerowie, Francis Scott Key, marynarze), Biały Dom
(wnętrza i z zewnątrz), Kapitol z 1814 r., pole pod Bladensburgiem z mostem, port w Baltimore z Fort McHenry, okręty,
tornado, ogień, fajerwerki.

Wszystko wycinane kodem na nowo (Wytyczne 1.33: każdy film ma własne dekoracje i meble). Z poprzednich filmów bierze się
tylko silnik: papier.py w pionie (720 × 1280, „Grunwald”), prymitywy papieru z output/pierwszy-cesarz/zestaw.py (faktura,
darty brzeg, klejenie kawałków, nitki, wysuwanie) i układ arkusza lalki (korpus 300 × 690, ręka na zawiasie w barku), żeby
lalka składała się tymi samymi liczbami (scena_bd.lalka).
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

assert papier.W == 720, "zestaw_bd musi używać pionowego papier.py (output/bialy-dom)"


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
CZERWIEN = (184, 36, 42)  # brytyjski czerwony mundur
GRANAT = (40, 54, 100)  # mundur USA
NIEBIESKI_FLAGI = (44, 62, 120)
CZERWIEN_FLAGI = (182, 40, 48)
PIASKOWIEC = (226, 220, 204)  # Biały Dom: bielony piaskowiec

# otwór sceny w kadrze 720 × 1280 (jak w „Grunwaldzie”, reżyser 28.11: scena długa w dół, napisy pod lampkami rampy)
OTWOR = (22, 118, 698, 1000)
LAMPKI_DOL = OTWOR[3] + 38
SZYLD, SZYLD_ROZMIAR, SZYLD_Y = "Paper History", 22, 1244  # szyld na dole (reżyser 29.11, Grunwald)
NAPIS_SRODEK = (LAMPKI_DOL + SZYLD_Y - SZYLD_ROZMIAR / 2) / 2
SRODEK = ((OTWOR[0] + OTWOR[2]) / 2, (OTWOR[1] + OTWOR[3]) / 2)
ZACZEPKA = ("USA vs GREAT BRITAIN", "WHEN THE WHITE HOUSE BURNED")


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


# ---------- lalki z lat 1812–1814 (geometria arkusza jak w „Grunwaldzie”: korpus 300 × 690, ręka na zawiasie) ----------

FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(80, 56, 40), fryzura="krotkie", glowa=None, glowa_kolor=CZERN, pioro=None,
            stroj="mundur", gora=GRANAT, dol=BIEL, pasy=None, kolnierz=None, epolety=None, kamizelka=None, pas=None,
            nogi_kolor=None, buty=(36, 30, 30), wasy=False, broda=False, bokobrody=False, szer=1.0, nogi=0, rekaw=None,
            usta=None, guziki=GOLD, rekawiczki=False, siwe=False)

LALKI = {
    # żołnierze regularnej armii USA (1812): granatowa kurtka z czerwonym kołnierzem, białe spodnie, czarne czako z piórem
    "jankes": dict(gora=GRANAT, dol=(228, 224, 212), pasy=(236, 232, 222), kolnierz=(170, 40, 44), glowa="czako", pioro=BIEL),
    "jankes2": dict(gora=GRANAT, dol=(228, 224, 212), pasy=(236, 232, 222), kolnierz=(170, 40, 44), glowa="czako", pioro=BIEL,
                    wasy=True, wlosy=(120, 80, 50), szer=1.04),
    "jankes3": dict(gora=GRANAT, dol=(228, 224, 212), pasy=(236, 232, 222), kolnierz=(170, 40, 44), glowa="czako", pioro=BIEL,
                    wlosy=(60, 44, 34), szer=0.96),
    # milicja (Bladensburg): cywilne kurtki i kamizelki, okrągłe kapelusze
    "milicja1": dict(stroj="cywil", gora=(118, 86, 58), dol=(196, 176, 136), kamizelka=(150, 50, 44), glowa="kapelusz",
                     glowa_kolor=(70, 52, 38), wlosy=(110, 76, 46)),
    "milicja2": dict(stroj="cywil", gora=(70, 96, 70), dol=(170, 150, 116), kamizelka=(214, 200, 160), glowa="kapelusz",
                     glowa_kolor=(40, 36, 34), wasy=True, szer=1.06),
    "milicja3": dict(stroj="cywil", gora=(110, 110, 120), dol=(206, 190, 150), kamizelka=(90, 60, 44), glowa="kapelusz",
                     glowa_kolor=(96, 70, 46), broda=True, wlosy=(150, 100, 60), szer=0.96),
    # brytyjscy żołnierze liniowi: czerwona kurtka z białymi pasami na krzyż, szare spodnie, czako
    "redcoat": dict(gora=CZERWIEN, dol=(196, 196, 194), pasy=(238, 236, 228), kolnierz=(46, 60, 120), glowa="czako", pioro=BIEL),
    "redcoat2": dict(gora=CZERWIEN, dol=(196, 196, 194), pasy=(238, 236, 228), kolnierz=(46, 60, 120), glowa="czako", pioro=BIEL,
                     wasy=True, wlosy=(140, 90, 50), szer=1.06),
    "redcoat3": dict(gora=CZERWIEN, dol=(196, 196, 194), pasy=(238, 236, 228), kolnierz=(46, 60, 120), glowa="czako", pioro=BIEL,
                     bokobrody=True, wlosy=(70, 50, 36), szer=0.96),
    # oficerowie armii brytyjskiej: czerwony frak ze złotymi epoletami, szarfa, bikorn
    "oficer": dict(gora=CZERWIEN, dol=(236, 232, 220), kolnierz=(46, 60, 120), epolety=GOLD, pas=(150, 24, 40), glowa="bikorn",
                   buty=(30, 26, 26), bokobrody=True, wlosy=(120, 86, 56)),
    "oficer_gruby": dict(gora=CZERWIEN, dol=(236, 232, 220), kolnierz=(46, 60, 120), epolety=GOLD, pas=(150, 24, 40), glowa="bikorn",
                         buty=(30, 26, 26), wasy=True, wlosy=(90, 64, 44), szer=1.2),
    # kontradmirał George Cockburn: granatowy mundur marynarki, złote epolety, białe spodnie, bikorn ze złotym szamerunkiem
    "cockburn": dict(gora=(30, 36, 66), dol=(236, 232, 220), kolnierz=(30, 36, 66), epolety=GOLD, glowa="bikorn_zloty",
                     buty=(30, 26, 26), bokobrody=True, wlosy=(70, 50, 38), szer=1.04),
    # kanadyjski milicjant (Dolna Kanada): biała kapota z niebieskimi pasami, czerwona szarfa, czerwona czapka (tuque)
    "kanadyjczyk": dict(stroj="kapota", gora=(238, 234, 222), dol=(70, 80, 110), pas=(196, 44, 40), glowa="tuque",
                        glowa_kolor=(196, 40, 40), wlosy=(90, 60, 40), wasy=True, buty=(140, 100, 64)),
    # Dolley Madison: suknia z wysokim stanem, turban z piórem, ciemne loki
    "dolley": dict(kobieta=True, stroj="suknia", gora=(236, 214, 150), dol=(236, 214, 150), fryzura="loki", wlosy=(64, 42, 32),
                   glowa="turban", glowa_kolor=(246, 242, 230), pioro=(250, 246, 236), pas=(170, 60, 70), szer=0.94),
    # odźwierny Białego Domu („French John” Sioussat): ciemnozielona liberia, kamizelka, bryczesy, białe pończochy
    "odzwierny": dict(stroj="frak", gora=(46, 74, 58), dol=(222, 214, 196), kamizelka=(230, 200, 120), nogi_kolor=(244, 242, 236),
                      wlosy=(90, 64, 44), wasy=True, szer=1.04),
    # Francis Scott Key, adwokat: czarny frak, jasna kamizelka, biały halsztuk
    "key": dict(stroj="frak", gora=(34, 32, 38), dol=(58, 54, 56), kamizelka=(226, 218, 196), wlosy=(110, 74, 48), bokobrody=True,
                szer=0.98),
    # brytyjscy marynarze: krótka granatowa kurtka, białe spodnie, okrągły kapelusz marynarski
    "marynarz": dict(stroj="marynarz", gora=(40, 52, 92), dol=(236, 234, 226), glowa="kapelusz_m", glowa_kolor=(28, 28, 32),
                     wlosy=(150, 100, 60), bokobrody=True),
    "marynarz2": dict(stroj="marynarz", gora=(40, 52, 92), dol=(236, 234, 226), glowa="kapelusz_m", glowa_kolor=(28, 28, 32),
                      wlosy=(60, 42, 30), wasy=True, szer=1.08),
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
    elif k == "kapelusz_m":  # marynarski: niski, płaski, lakierowany, ze wstążką
        parts += [(ell(152, 90, 54, 9), c, dict(kind="gladki")), (poly([(122, 92), (124, 62), (180, 62), (182, 92)]), c, dict(kind="gladki")),
                  (rect(122, 80, 182, 88), (60, 70, 110)), (poly([(122, 84), (104, 108), (114, 110), (126, 90)]), (60, 70, 110))]


def _wlosy(s, parts, tyl):
    h, fr = s["wlosy"], s["fryzura"]
    if tyl:
        if fr == "loki":
            parts.append((_kolka([(112, 118), (106, 140), (196, 116), (200, 138)], 14), h))
        return
    if fr == "krotkie":
        parts.append((poly([(110, 124), (112, 90), (132, 74), (162, 68), (188, 78), (198, 104), (192, 114), (176, 98), (150, 92),
                            (124, 106)]), h))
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
    if st in ("mundur", "frak", "cywil", "marynarz", "kapota"):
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
    elif st == "suknia":  # suknia z wysokim stanem: krótki stanik, wstążka pod biustem, długa spódnica
        parts.append((PL([(100, 270), (200, 270), (236, 672), (64, 672)]), d_, dict(edge=2, shade=0.12)))
        parts.append((poly([(102, 204), (198, 204), (202, 276), (98, 276)]), g, dict(edge=2)))
        parts.append((poly([(118, 200), (186, 200), (176, 222), (128, 222)]), _shade(s["skora"], 0.98), dict(kind="gladki", contrast=0.5)))
        if s["pas"]:
            parts.append((poly([(98, 264), (202, 264), (203, 280), (97, 280)]), s["pas"]))
    # głowa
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
    ink = INK + (235,)
    hair = s["wlosy"]
    for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
        d.line([(x0 - 2, yy - 9), (x1 + 2, yy - 11 if x0 > 150 else yy - 10)], fill=_shade(hair, 0.8) + (240,), width=4)
        d.line([(x0, yy), (x1, yy)], fill=ink, width=3)
        d.ellipse([(x0 + x1) / 2 - 3.5 + 2, yy - 1, (x0 + x1) / 2 + 3.5 + 2, yy + 7], fill=ink)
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
    if st in ("suknia",):
        for x in range(92, 228, 22):  # fałdy sukni
            d.line([(150 + (x - 150) * 0.5, Y(330)), (x, Y(660))], fill=_shade(s["dol"], 0.8) + (120,), width=2)
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    rek = s["rekaw"] or s["gora"]
    if s["stroj"] == "suknia":  # krótki bufiasty rękaw i gołe ramię
        parts = [(ell(55, 30, 30, 28), rek, dict(edge=2)), (poly([(38, 40), (72, 40), (70, 214), (40, 214)]), s["skora"], dict(kind="gladki", contrast=0.5))]
    else:
        parts = [(ell(55, 26, 25, 23), rek), (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2))]
        mank = s["kolnierz"] if s["stroj"] == "mundur" and s["kolnierz"] else (BIEL if s["stroj"] in ("frak", "cywil") else None)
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
    if key == "pochodnia":  # kij z owiniętą głowicą (płomień osobno: plomien); chwyt (0.5, 0.7)
        return _rek(key, 40, 200, [(rect(15, 30, 25, 198), (110, 78, 48)), (poly([(8, 8), (32, 8), (28, 44), (12, 44)]), (70, 50, 36))])
    if key == "zapalka":  # ogromna zapałka: jasny patyk i czerwona główka; chwyt (0.5, 0.8)
        return _rek(key, 50, 300, [(rect(17, 36, 33, 298), (232, 204, 150)), (ell(25, 30, 18, 28), (196, 40, 36), dict(kind="gladki"))])
    if key == "notes":
        return _rek(key, 90, 70, [(rect(4, 4, 86, 66), (90, 50, 36)), (rect(10, 8, 80, 62), (244, 238, 220))]
                    + [(rect(16, y, 74, y + 3), (120, 110, 100)) for y in range(18, 58, 9)])
    if key == "pioro":  # gęsie pióro; chwyt na dole
        return _rek(key, 36, 120, [(poly([(16, 118), (20, 118), (24, 40), (34, 4), (26, 2), (12, 30), (10, 70)]), (246, 244, 236), dict(kind="gladki"))])
    if key == "kieliszek":  # kieliszek z czerwonym winem; chwyt (0.5, 0.75)
        return _rek(key, 46, 90, [(poly([(6, 4), (40, 4), (34, 40), (12, 40)]), (226, 236, 240), dict(kind="gladki", contrast=0.4)),
                                  (poly([(9, 16), (37, 16), (33, 38), (13, 38)]), (150, 20, 40)),
                                  (rect(21, 40, 25, 80), (226, 236, 240)), (ell(23, 84, 16, 5), (226, 236, 240))])
    if key == "mlotek":  # młotek: obuch u góry, trzonek; chwyt (0.5, 0.85)
        return _rek(key, 90, 160, [(rect(40, 30, 50, 158), (130, 92, 56)), (poly([(6, 8), (84, 8), (84, 34), (6, 34)]), (90, 92, 100), dict(kind="gladki"))])
    if key == "luneta":  # mosiężna luneta poziomo: okular z lewej
        return _rek(key, 190, 40, [(poly([(2, 14), (60, 12), (60, 28), (2, 26)]), (150, 110, 50)), (poly([(56, 10), (130, 8), (130, 32), (56, 30)]), (196, 156, 70)),
                                   (poly([(126, 6), (188, 4), (188, 36), (126, 34)]), (176, 136, 60), dict(kind="gladki"))])
    if key == "kartka":  # kartka z wierszem (linie pisma)
        return _rek(key, 80, 100, [(rect(4, 4, 76, 96), (246, 240, 222), dict(kind="gladki", edge=1))]
                    + [(rect(12, y, 12 + (56 if y < 80 else 30), y + 3), (70, 60, 56)) for y in range(16, 90, 10)])
    if key == "flaga_meta":  # flaga w szachownicę na kiju; chwyt na dole kija
        parts = [(rect(6, 4, 12, 190), (110, 80, 52)), (rect(12, 6, 112, 76), BIEL, dict(kind="gladki"))]
        for i in range(5):
            for j in range(3):
                if (i + j) % 2 == 0:
                    parts.append((rect(12 + i * 20, 6 + j * 23.3, 32 + i * 20, 29.3 + j * 23.3), CZERN))
        return _rek(key, 116, 192, parts)
    if key == "kapelusz_prezydenta":  # czarny kapelusz Madisona (trójgraniasty)
        return _rek(key, 160, 80, [(poly([(4, 70), (30, 26), (80, 10), (130, 26), (156, 70), (80, 56)]), (30, 28, 30), dict(kind="gladki", edge=2)),
                                   (ell(80, 30, 8, 8), (60, 60, 70))])
    if key == "kurz":
        return _rek(key, 200, 110, [(_kolka([(40, 80), (80, 62), (120, 70), (160, 80), (100, 40), (60, 46), (140, 46)], 30), (214, 196, 160),
                                     dict(edge=2))])
    if key == "para":
        return _rek(key, 120, 90, [(_kolka([(30, 60), (56, 46), (84, 52), (70, 30), (44, 26)], 22), (244, 244, 244), dict(kind="gladki", edge=2))])
    if key == "kropla":
        return _rek(key, 40, 56, [(poly([(20, 2), (34, 30), (32, 44), (20, 54), (8, 44), (6, 30)]), (150, 200, 236), dict(kind="gladki", edge=1))])
    if key == "nuta":
        return _rek(key, 60, 90, [(ell(20, 74, 16, 12), CZERN, dict(kind="gladki")), (rect(32, 10, 38, 74), CZERN), (poly([(34, 8), (58, 22), (56, 36), (38, 24)]), CZERN)])
    if key == "nuta2":
        return _rek(key, 90, 90, [(ell(18, 76, 14, 11), CZERN), (ell(68, 66, 14, 11), CZERN), (rect(28, 16, 34, 76), CZERN),
                                  (rect(78, 6, 84, 66), CZERN), (poly([(28, 12), (84, 2), (84, 16), (28, 26)]), CZERN)])
    if key == "kosci":  # kości indyka na półmisku
        return _rek(key, 200, 90, [(ell(100, 70, 96, 18), (236, 236, 232), dict(kind="gladki")),
                                   (_band((60, 56), (140, 40), 10), (238, 226, 200)), (_band((70, 40), (130, 62), 10), (238, 226, 200)),
                                   (_kolka([(58, 56), (142, 40), (68, 38), (132, 64)], 9), (238, 226, 200))])
    if key == "kula":  # kula armatnia / bomba z lontem
        return _rek(key, 60, 70, [(ell(30, 40, 26, 26), (40, 38, 40), dict(kind="gladki")), (rect(27, 4, 33, 18), (120, 90, 60))])
    if key == "rakieta":  # rakieta Congreve’a: żelazna tuba z grotem i długi drążek, poziomo (grot w prawo)
        return _rek(key, 320, 40, [(poly([(6, 18), (230, 18), (230, 22), (6, 22)]), (140, 100, 60)),
                                   (poly([(226, 8), (290, 8), (316, 20), (290, 32), (226, 32)]), (96, 96, 104), dict(kind="gladki"))])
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


# ---------- mapa: Wielkie Jeziora i wybrzeże Atlantyku (decyzja B4: przybliżona, czytelna, granica z 1812 r.) ----------
# Arkusz 2640 × 2268 px: długość 88–66° W (120 px na stopień), szerokość 49–35° N (162 px na stopień; cos 42° ≈ 0,74).
MAPA_W, MAPA_H = 2640, 2268
LON0, LAT0, KX, KY = -88.0, 49.0, 120.0, 162.0
MAPA_S = 0.44  # px sceny na px arkusza
MAPA_XY = (-141.6, 74.3)  # lewy górny róg arkusza w kadrze wzorcowym (78,5° W, 42,2° N w środku otworu)


def mx(lon, lat):
    """Punkt mapy (długość, szerokość) w px arkusza."""
    return ((lon - LON0) * KX, (LAT0 - lat) * KY)


def mp(lon, lat):
    """Punkt mapy w kadrze wzorcowym (na planie mapy)."""
    x, y = mx(lon, lat)
    return MAPA_XY[0] + x * MAPA_S, MAPA_XY[1] + y * MAPA_S


# wybrzeże od Nowego Brunszwiku na południe do Przylądka Hatteras (z zatokami Delaware i Chesapeake i ujściem Potomaku)
WYBRZEZE = [(-65.4, 45.0), (-66.0, 45.15), (-67.0, 44.85), (-67.4, 44.65), (-68.3, 44.3), (-69.1, 44.05), (-69.8, 43.8), (-70.2, 43.65),
            (-70.7, 43.1), (-70.6, 42.65), (-71.0, 42.35), (-70.65, 41.95), (-70.5, 41.75), (-70.0, 41.72), (-70.1, 42.05), (-69.95, 41.9),
            (-69.95, 41.6), (-70.5, 41.55), (-71.0, 41.5), (-71.3, 41.45), (-71.9, 41.32), (-72.9, 41.25), (-73.6, 41.0), (-73.95, 40.85),
            (-73.6, 40.92), (-72.6, 41.0), (-72.3, 41.15), (-71.85, 41.05), (-72.5, 40.85), (-73.3, 40.62), (-73.95, 40.57),
            (-74.0, 40.45), (-74.05, 40.0), (-74.4, 39.35), (-74.95, 38.93), (-75.15, 39.2), (-75.5, 39.55), (-75.4, 39.25),
            (-75.09, 38.8), (-75.08, 38.33), (-75.35, 37.9), (-75.7, 37.45), (-75.97, 37.12), (-76.0, 37.5), (-75.95, 37.95),
            (-76.05, 38.2), (-76.3, 38.5), (-76.35, 38.85), (-76.2, 39.1), (-76.05, 39.35), (-76.08, 39.55), (-76.3, 39.45),
            (-76.5, 39.22), (-76.6, 39.27), (-76.45, 39.12), (-76.48, 38.98), (-76.52, 38.7), (-76.42, 38.4), (-76.4, 38.3),
            (-76.32, 38.12),
            # Potomak: brzeg północny w górę rzeki do Waszyngtonu i południowy z powrotem (poszerzony, żeby go było widać)
            (-76.6, 38.2), (-76.9, 38.33), (-77.12, 38.45), (-77.2, 38.58), (-77.06, 38.75), (-77.02, 38.88), (-77.08, 38.86),
            (-77.14, 38.72), (-77.32, 38.52), (-77.16, 38.36), (-76.95, 38.22), (-76.62, 38.08), (-76.32, 37.93),
            (-76.3, 37.6), (-76.42, 37.2), (-76.3, 37.0), (-76.0, 36.93), (-75.9, 36.5), (-75.6, 36.0), (-75.5, 35.6), (-75.53, 35.25),
            (-75.7, 34.6)]
# granica Stanów i Kanady Brytyjskiej (1812): przez jeziora, rzeki Św. Wawrzyńca i 45° N, potem granica Maine
GRANICA = [(-88.6, 48.2), (-85.5, 47.3), (-84.5, 46.5), (-83.6, 46.0), (-82.4, 45.3), (-82.42, 43.0), (-82.55, 42.6), (-83.1, 42.05),
           (-82.0, 41.85), (-80.6, 42.1), (-79.05, 42.9), (-79.05, 43.3), (-77.5, 43.6), (-76.35, 44.1), (-75.7, 44.45),
           (-74.7, 45.0), (-71.5, 45.0), (-71.08, 45.3), (-70.8, 45.4), (-70.3, 45.9), (-70.0, 46.7), (-69.24, 47.45),
           (-68.3, 47.36), (-67.8, 47.07), (-67.79, 45.94), (-67.45, 45.6), (-67.2, 45.18), (-67.0, 44.85)]
JEZIORA = {
    "superior": [(-84.4, 46.5), (-84.9, 46.75), (-85.98, 46.67), (-87.4, 46.55), (-88.8, 47.0), (-88.8, 49.2), (-86.4, 48.75),
                 (-85.0, 47.95), (-84.75, 47.3), (-84.6, 46.9)],
    "michigan": [(-84.75, 45.78), (-85.0, 45.35), (-85.6, 44.95), (-86.05, 44.9), (-86.45, 43.95), (-86.3, 43.2), (-86.5, 42.1),
                 (-87.0, 41.65), (-87.55, 41.75), (-87.8, 42.5), (-87.9, 43.04), (-87.7, 43.7), (-87.4, 44.6), (-87.0, 45.3),
                 (-86.5, 45.9), (-85.5, 46.05)],
    "huron": [(-82.42, 43.0), (-81.72, 43.75), (-81.4, 44.5), (-81.66, 45.25), (-81.1, 44.85), (-80.9, 44.6), (-80.1, 44.5),
              (-79.9, 44.8), (-80.05, 45.4), (-80.6, 45.95), (-81.5, 45.97), (-83.0, 46.2), (-84.0, 46.15), (-84.7, 45.85),
              (-84.3, 45.4), (-83.4, 45.06), (-83.45, 44.3), (-83.9, 43.65), (-83.4, 43.95), (-82.65, 43.85)],
    "stclair": [(-82.9, 42.35), (-82.45, 42.33), (-82.4, 42.6), (-82.75, 42.65)],
    "erie": [(-83.45, 41.72), (-83.15, 42.04), (-82.5, 41.95), (-81.8, 42.28), (-81.0, 42.62), (-80.3, 42.58), (-79.6, 42.85),
             (-78.9, 42.88), (-79.3, 42.5), (-80.1, 42.15), (-81.0, 41.75), (-81.7, 41.5), (-82.7, 41.45)],
    "ontario": [(-79.85, 43.27), (-79.6, 43.42), (-79.38, 43.63), (-78.86, 43.87), (-78.17, 43.96), (-77.6, 44.0), (-77.1, 43.95),
                (-76.48, 44.23), (-76.2, 44.1), (-76.25, 43.8), (-76.5, 43.46), (-77.0, 43.28), (-77.6, 43.26), (-78.5, 43.37),
                (-79.06, 43.26), (-79.5, 43.2)],
    "champlain": [(-73.4, 43.6), (-73.3, 44.0), (-73.25, 44.5), (-73.32, 45.05), (-73.15, 45.02), (-73.12, 44.5), (-73.2, 44.0)],
}
# rzeki: (punkty, szerokość w px arkusza na początku, na końcu)
RZEKI = [([(-76.3, 44.12), (-75.7, 44.48), (-75.0, 44.95), (-74.0, 45.3), (-73.6, 45.5), (-72.6, 46.25), (-71.2, 46.82), (-70.5, 47.25),
           (-69.5, 47.9), (-68.6, 48.45), (-67.6, 49.2)], 14, 80),  # Św. Wawrzyniec
         ([(-82.42, 43.0), (-82.48, 42.75), (-82.45, 42.6)], 12, 12), ([(-82.9, 42.35), (-83.1, 42.1), (-83.15, 42.04)], 12, 12),
         ([(-78.9, 42.88), (-79.02, 43.08), (-79.06, 43.26)], 12, 12),  # Niagara
         ([(-74.0, 40.75), (-73.95, 41.3), (-73.9, 41.9), (-73.75, 42.65)], 10, 8),  # Hudson
         ([(-76.42, 38.32), (-76.6, 38.45), (-76.68, 38.55), (-76.72, 38.75)], 8, 5)]  # Patuxent
KOLOR = {"usa": (58, 80, 148), "kanada": (196, 62, 54), "woda": (176, 214, 226), "lad": (214, 196, 150)}


def _pts(lista):
    return [mx(lon, lat) for lon, lat in lista]


@lru_cache(None)
def morze():
    """Papier morza z falkami (cały arkusz mapy z zapasem)."""
    w, h = MAPA_W, MAPA_H
    m = Image.new("L", (w // 2, h // 2), 255)
    im = paper(m, KOLOR["woda"], "gnieciony", 3, contrast=0.7).resize((w, h), Image.BILINEAR)
    d = ImageDraw.Draw(im)
    r = random.Random(4)
    for _ in range(90):
        x, y = r.uniform(w * 0.55, w), r.uniform(h * 0.3, h)
        d.arc([x - 22, y - 8, x + 22, y + 8], 200, 340, fill=(240, 248, 250, 200), width=4)
    return Sprite(im, "morze", rim=0, clean=False, crop=False)


@lru_cache(None)
def _maska_ladu():
    pts = [mx(-88.8, 49.6), mx(-65.2, 49.6)] + _pts(WYBRZEZE) + [mx(-75.8, 34.4), mx(-88.8, 34.4)]
    return rough_mask(poly(pts), MAPA_W, MAPA_H, 2.0, 7)


@lru_cache(None)
def kraj_obraz(name):
    """USA albo Kanada Brytyjska: część lądu na południe albo na północ od granicy, z dartym brzegiem."""
    gr = _pts(GRANICA)
    if name == "kanada":
        pts = gr + [mx(-65.2, 44.6), mx(-65.2, 49.6), mx(-88.8, 49.6)]
    else:
        pts = gr + [mx(-65.2, 44.6), mx(-65.2, 34.4), mx(-88.8, 34.4)]
    m = rough_mask(poly(pts), MAPA_W, MAPA_H, 2.2, 11 + len(name))
    m = Image.fromarray(np.minimum(np.asarray(m), np.asarray(_maska_ladu())))
    return paper(m, KOLOR[name], "gnieciony", 11 + len(name), edge=5, contrast=0.9)


@lru_cache(None)
def wody_obraz():
    """Jeziora i rzeki (papier wody naklejony na ląd)."""
    m = Image.new("L", (MAPA_W, MAPA_H), 0)
    for name, pts in JEZIORA.items():
        mm = rough_mask(poly(_pts(pts)), MAPA_W, MAPA_H, 2.0, 40 + len(name))
        m = Image.fromarray(np.maximum(np.asarray(m), np.asarray(mm)))
    d = ImageDraw.Draw(m)
    for pts, w0, w1 in RZEKI:
        xy = _pts(pts)
        for i in range(len(xy) - 1):
            k = i / max(1, len(xy) - 2)
            d.line([xy[i], xy[i + 1]], fill=255, width=int(w0 + (w1 - w0) * k))
            d.ellipse([xy[i + 1][0] - (w0 + (w1 - w0) * k) / 2, xy[i + 1][1] - (w0 + (w1 - w0) * k) / 2,
                       xy[i + 1][0] + (w0 + (w1 - w0) * k) / 2, xy[i + 1][1] + (w0 + (w1 - w0) * k) / 2], fill=255)
    im = paper(m, KOLOR["woda"], "gnieciony", 41, edge=4, edge_color=(214, 230, 236), contrast=0.7)
    dd = ImageDraw.Draw(im)
    r = random.Random(8)
    for name in ("ontario", "erie", "huron", "michigan"):
        xs = [mx(*p) for p in JEZIORA[name]]
        cx, cy = sum(p[0] for p in xs) / len(xs), sum(p[1] for p in xs) / len(xs)
        for _ in range(5):
            x, y = cx + r.uniform(-60, 60), cy + r.uniform(-20, 20)
            dd.arc([x - 16, y - 6, x + 16, y + 6], 200, 340, fill=(214, 228, 236, 160), width=3)
    return im


@lru_cache(None)
def napis_obraz(txt, size):
    """Nazwa z papieru: grube kremowe litery (Baskerville Bold) na ciemnym obrysie — czytelne na telefonie (Grunwald 29.11)."""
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
    obrys = paper(m.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(0.8)), (40, 30, 26), "gladki", 3, contrast=0.6)
    obrys.alpha_composite(paper(m, (250, 242, 222), "gladki", 4, contrast=0.5))
    return obrys


def _na_arkuszu(img, x, y):
    out = Image.new("RGBA", (MAPA_W, MAPA_H), (0, 0, 0, 0))
    out.alpha_composite(img, (int(x - img.size[0] / 2), int(y - img.size[1] / 2)))
    return out


@lru_cache(maxsize=3)
def mapa_obraz(napisy):
    """Ląd USA i Kanady, jeziora i rzeki, nazwy — sklejone w jeden arkusz (cienki cień pod każdym kawałkiem). Jeden wycinek
    zamiast kilkunastu: klatka rysuje się kilka razy szybciej (Grunwald). napisy = ((tekst, dł., szer., rozmiar), …)."""
    im = Image.new("RGBA", (MAPA_W, MAPA_H), (0, 0, 0, 0))
    for name in ("usa", "kanada"):
        im = glue(im, kraj_obraz(name), shadow=0.4, off=(3, 4), soft=3) if im.getbbox() else kraj_obraz(name)
    im = glue(im, wody_obraz(), shadow=0.35, off=(-2, -3), soft=2)
    for txt, lon, lat, size in napisy:
        nm = napis_obraz(txt, size)
        x, y = mx(lon, lat)
        im = glue(im, _na_arkuszu(nm, x, y), shadow=0.3, off=(2, 3), soft=2)
    return Sprite(im, f"mapa-{hash(napisy)}", rim=0, clean=False, crop=False)


@lru_cache(None)
def napis_mapy(txt, size=64):
    return Sprite(napis_obraz(txt, size), f"napis-{txt}-{size}", rim=1, clean=False)


@lru_cache(None)
def flaga_usa(w=300, h=200, gwiazd=15, pasow=15):
    """Flaga USA z 1814 r.: 15 pasów i 15 gwiazd (flaga z Fort McHenry)."""
    parts = [(rect(2, 2, w - 2, h - 2), BIEL, dict(kind="gladki", edge=2))]
    ph = (h - 4) / pasow
    for i in range(0, pasow, 2):
        parts.append((rect(2, 2 + i * ph, w - 2, 2 + (i + 1) * ph), CZERWIEN_FLAGI, dict(kind="gladki")))
    cw, ch = w * 0.42, ph * 8
    parts.append((rect(2, 2, 2 + cw, 2 + ch), NIEBIESKI_FLAGI, dict(kind="gladki")))
    pts = []
    for j in range(5):
        for i in range(3):
            pts.append((2 + cw * (i + 0.5) / 3 + (cw / 6 if j % 2 else 0) * 0.5, 2 + ch * (j + 0.5) / 5, min(cw, ch) * 0.085))
    parts.append((gwiazdy(pts), BIEL, dict(kind="gladki", rough=0.4)))
    return _rek(f"flaga_usa{w}{h}", w, h, parts)


@lru_cache(None)
def flaga_uk(w=300, h=150):
    """Union Jack (od 1801 r.): niebieskie pole, białe i czerwone krzyże."""
    parts = [(rect(2, 2, w - 2, h - 2), (30, 46, 110), dict(kind="gladki", edge=2)),
             (_band((2, 2), (w - 2, h - 2), h * 0.2), BIEL), (_band((w - 2, 2), (2, h - 2), h * 0.2), BIEL),
             (_band((2, 2), (w - 2, h - 2), h * 0.07), CZERWIEN_FLAGI), (_band((w - 2, 2), (2, h - 2), h * 0.07), CZERWIEN_FLAGI),
             (rect(w / 2 - h * 0.17, 2, w / 2 + h * 0.17, h - 2), BIEL), (rect(2, h / 2 - h * 0.17, w - 2, h / 2 + h * 0.17), BIEL),
             (rect(w / 2 - h * 0.1, 2, w / 2 + h * 0.1, h - 2), CZERWIEN_FLAGI), (rect(2, h / 2 - h * 0.1, w - 2, h / 2 + h * 0.1), CZERWIEN_FLAGI)]
    return _rek(f"flaga_uk{w}{h}", w, h, parts)


@lru_cache(None)
def choragiewka(kraj, w=90, h=150):
    """Chorągiewka na szpilce (mapa): flaga na patyczku."""
    fl = flaga_usa(240, 160) if kraj == "usa" else flaga_uk(240, 120)
    im = Image.new("RGBA", (w + 8, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([2, 4, 7, h - 2], fill=(90, 70, 50, 255))
    fw = w
    fh = int(fw * fl.h / fl.w)
    im.alpha_composite(fl.mips[0].resize((fw, fh), Image.LANCZOS), (7, 6))
    return Sprite(im, f"choragiewka-{kraj}", rim=1, clean=False)


@lru_cache(None)
def gwiazda_stolicy():
    """Gwiazdka stolicy na mapie (złota, z ciemnym obrysem)."""
    return _rek("gwiazda_stolicy", 80, 80, [(gwiazdy([(40, 42, 38)]), (40, 30, 26)), (gwiazdy([(40, 42, 30)]), GOLD, dict(kind="gladki"))])


@lru_cache(None)
def kropka_miasta(kolor=(40, 30, 26)):
    return _rek(f"kropka{kolor}", 40, 40, [(ell(20, 20, 17, 17), (250, 242, 222)), (ell(20, 20, 11, 11), kolor)])


# ---------- York 1813, okręty, łodzie ----------

@lru_cache(None)
def parlament_york(v=0):
    """Ceglany budynek parlamentu Górnej Kanady (York 1813): parterowy, dach dwuspadowy, okna."""
    w, h = 260, 160
    cegla = (170, 84, 60) if v == 0 else (156, 76, 56)
    parts = [(rect(10, 60, 250, 156), cegla, dict(edge=2, contrast=1.2)), (poly([(4, 62), (130, 10), (256, 62)]), (90, 70, 64)),
             (poly([(112, 156), (112, 104), (148, 104), (148, 156)]), (70, 46, 36))]
    for x in (30, 70, 180, 220):
        parts.append((rect(x, 82, x + 22, 122), (240, 220, 150)))
    return _rek(f"parlament{v}", w, h, parts)


@lru_cache(None)
def domek(v=0):
    r = random.Random(900 + v)
    kol = [(214, 190, 150), (196, 130, 96), (226, 214, 180), (176, 100, 76)][v % 4]
    w, h = 140, 150
    top = r.randint(20, 40)
    parts = [(rect(10, top + 40, 130, 146), kol, dict(edge=2)), (poly([(4, top + 42), (70, top), (136, top + 42)]), _shade(kol, 0.7)),
             (rect(56, 104, 82, 146), (70, 50, 40)), (rect(22, top + 60, 42, top + 80), (60, 50, 50)), (rect(98, top + 60, 118, top + 80), (60, 50, 50))]
    return _rek(f"domek{v}", w, h, parts)


@lru_cache(None)
def okret(maly=False):
    """Brytyjski okręt wojenny z boku (dziób w prawo): czarny kadłub z żółtym pasem i furtami dział, trzy maszty
    z żaglami, bandera z flagą Wielkiej Brytanii na rufie. Arkusz 520 × 460, dno kadłuba na dole."""
    w, h = 520, 460
    parts = [(poly([(20, 360), (500, 352), (470, 440), (60, 446)]), (44, 36, 34), dict(edge=2)),
             (poly([(26, 372), (496, 366), (490, 384), (30, 390)]), (214, 176, 80)),
             (poly([(20, 360), (60, 330), (110, 352)]), (60, 46, 40))]
    for x in range(60, 470, 34):
        parts.append((rect(x, 374, x + 14, 384), (24, 20, 20)))
    for x, top in ((140, 60), (270, 40), (400, 90)):
        parts.append((rect(x - 4, top, x + 4, 360), (110, 82, 56)))
        for k, (y0, y1, ww) in enumerate(((top + 20, top + 110, 70), (top + 120, top + 220, 90), (top + 230, 340, 104))):
            if y1 <= 350:
                parts.append((poly([(x - ww, y0), (x + ww, y0), (x + ww + 8, y1), (x - ww - 8, y1)]), (242, 236, 220), dict(kind="gladki", edge=2)))
    parts.append((poly([(470, 360), (514, 300), (500, 360)]), (110, 82, 56)))  # bukszpryt
    return _rek("okret", w, h, parts)


@lru_cache(None)
def bandera_uk():
    return flaga_uk(150, 76)


@lru_cache(None)
def lodz():
    """Łódź wiosłowa (dziób w prawo)."""
    w, h = 300, 90
    parts = [(poly([(4, 30), (296, 26), (270, 86), (30, 86)]), (130, 92, 56), dict(edge=2)), (rect(10, 26, 290, 36), (100, 70, 44))]
    return _rek("lodz", w, h, parts)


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
    lam_im = paper(lam, (40, 50, 104), "gnieciony", 9, contrast=0.8)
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
        d.text((w / 2, by + bh * (0.3 + 0.42 * n)), z, font=f, fill=(48, 28, 22, 255) if n else (40, 50, 104, 255), anchor="mm")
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


# ---------- Bladensburg: rzeka, most, domy, meta wyścigu ----------

@lru_cache(None)
def most():
    """Kamienny most z trzema łukami nad rzeką (Eastern Branch pod Bladensburgiem)."""
    w, h = 700, 160
    kam = (168, 150, 120)
    parts = [(poly([(0, 40), (700, 40), (700, 160), (0, 160)]), kam, dict(edge=2, contrast=1.3))]
    for cx in (130, 350, 570):
        parts.append((poly([(cx - 80, 160), (cx - 78, 120), (cx - 50, 90), (cx, 80), (cx + 50, 90), (cx + 78, 120), (cx + 80, 160)]), (40, 50, 60)))
    parts += [(rect(0, 26, 700, 44), _shade(kam, 0.85))] + [(rect(x, 10, x + 14, 30), _shade(kam, 0.8)) for x in range(10, 700, 46)]
    im = stack(w, h, parts, seed=42)
    a = np.asarray(im).copy()
    a[118:, :, 3] = np.where(np.asarray(im)[118:, :, 0] < 70, 0, a[118:, :, 3])  # pod łukami widać wodę
    return Sprite(Image.fromarray(a, "RGBA"), "most", rim=2, clean=False)


@lru_cache(None)
def kosciol():
    """Biały kościółek z wieżą (Bladensburg)."""
    w, h = 220, 360
    parts = [(rect(20, 200, 200, 356), (236, 230, 216), dict(edge=2)), (poly([(10, 204), (110, 140), (210, 204)]), (110, 80, 66)),
             (rect(80, 60, 140, 210), (236, 230, 216), dict(edge=2)), (poly([(74, 64), (110, 0), (146, 64)]), (90, 70, 64)),
             (rect(96, 300, 124, 356), (90, 60, 44)), (ell(110, 110, 14, 18), (70, 60, 60))]
    return _rek("kosciol", w, h, parts)


@lru_cache(None)
def slupek():
    return _rek("slupek", 40, 400, [(rect(12, 10, 28, 398), (232, 228, 214)), (ell(20, 10, 14, 10), CZERWIEN)])


# ---------- Biały Dom: salon, jadalnia, z zewnątrz; Kapitol ----------

@lru_cache(None)
def salon_mur(kolor=(232, 220, 190), w=1500, h=1100, pilastry=True):
    """Ściana salonu Domu Prezydenta: kremowy tynk, gzyms pod sufitem, boazeria, pilastry (własny arkusz filmu)."""
    parts = [(rect(0, 0, w, h), kolor, dict(contrast=0.9)), (rect(0, 0, w, 70), _shade(kolor, 0.86)), (rect(0, 64, w, 84), GOLD, dict(kind="gladki")),
             (rect(0, h - 300, w, h), _shade(kolor, 0.9)), (rect(0, h - 306, w, h - 290), _shade(kolor, 0.7))]
    if pilastry:
        for x in range(80, w, 330):
            parts += [(rect(x, 84, x + 50, h - 306), _shade(kolor, 1.05), dict(edge=1)), (rect(x - 8, 84, x + 58, 110), _shade(kolor, 0.82)),
                      (rect(x - 8, h - 330, x + 58, h - 306), _shade(kolor, 0.82))]
    for x in range(40, w, 180):
        parts.append((rect(x, h - 270, x + 140, h - 40), _shade(kolor, 0.95), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=17 + sum(kolor)), f"salon{kolor}{pilastry}", rim=0, clean=False, pad=0)


@lru_cache(None)
def parkiet_bd(kolor=(150, 100, 64), w=1600, h=420):
    """Parkiet w jodełkę przed ścianą (własny arkusz filmu)."""
    im = piece(w, h, rect(0, 0, w, h), kolor, "gnieciony", seed=5, rough=0.5, contrast=0.8)
    d = ImageDraw.Draw(im)
    for y in range(0, h, 40):
        for x in range(-40 if (y // 40) % 2 else 0, w, 80):
            d.line([(x, y), (x + 40, y + 40)], fill=_shade(kolor, 0.7) + (200,), width=2)
            d.line([(x + 40, y + 40), (x + 80, y)], fill=_shade(kolor, 0.8) + (150,), width=2)
    return Sprite(im, f"parkiet{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def okno_bd(widok="dym", w=300, h=520):
    """Wysokie okno z szybkami i czerwonymi zasłonami; za szybą niebo z dymem (dzień) albo noc."""
    nieb = {"dym": (190, 170, 140), "noc": (30, 36, 70), "zachod": (220, 150, 100)}[widok]
    parts = [(rect(40, 30, w - 40, h - 30), nieb, dict(kind="gladki")),
             (rect(36, 26, w - 36, 36), (240, 236, 226)), (rect(36, h - 36, w - 36, h - 26), (240, 236, 226))]
    if widok == "dym":
        parts.append((_kolka([(110, 300), (170, 260), (220, 320), (140, 220)], 50), (120, 110, 100), dict(edge=2)))
    for x in range(40, w - 40, (w - 80) // 3):
        parts.append((rect(x - 3, 30, x + 3, h - 30), (240, 236, 226)))
    for y in range(30, h - 30, (h - 60) // 4):
        parts.append((rect(40, y - 3, w - 40, y + 3), (240, 236, 226)))
    parts += [(poly([(0, 0), (90, 0), (70, 200), (90, h), (0, h)]), (160, 30, 40), dict(edge=2, shade=0.15)),
              (poly([(w, 0), (w - 90, 0), (w - 70, 200), (w - 90, h), (w, h)]), (150, 28, 38), dict(edge=2, shade=0.15)),
              (rect(0, 0, w, 24), GOLD)]
    return _rek(f"okno_bd{widok}{w}{h}", w, h, parts)


@lru_cache(None)
def rama_obrazu(pusta=False, pekniecie=0):
    """Złota rama portretu (arkusz 360 × 520); pusta — bez płótna; pekniecie > 0 — rozbita z boku (rysa i odłamek)."""
    w, h = 360, 520
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.rectangle([0, 0, w, h], fill=255)
    d.rectangle([34, 34, w - 34, h - 34], fill=0)
    if pekniecie:
        d.polygon([(w - 40, 200), (w, 180), (w, 260), (w - 40, 250)], fill=0)
    im = paper(m, GOLD, "gnieciony", 3, edge=3, edge_color=(250, 226, 150), contrast=1.4)
    dd = ImageDraw.Draw(im)
    for k in range(3):
        dd.rectangle([12 + k * 7, 12 + k * 7, w - 12 - k * 7, h - 12 - k * 7], outline=(150, 110, 50, 200), width=2)
    if pusta:
        dd.rectangle([34, 34, w - 34, h - 34], fill=(0, 0, 0, 0))
        a = np.asarray(im).copy()
        a[36:h - 36, 36:w - 36, 3] = 0
        im = Image.fromarray(a, "RGBA")
    return Sprite(im, f"rama_obrazu{pusta}{pekniecie}", rim=2, clean=False, crop=False)


@lru_cache(None)
def plotno_washington(bez_oczu=True):
    """Płótno portretu George’a Washingtona (jak portret Lansdowne, w uproszczeniu wycinanki): stoi w czarnym stroju,
    siwe włosy, prawa ręka wyciągnięta, czerwona draperia i kolumna. Oczy osobno (źrenice ruszają się: oczy_washingtona).
    Arkusz 300 × 460."""
    w, h = 300, 460
    parts = [(rect(0, 0, w, h), (110, 70, 50), dict(contrast=0.7)), (poly([(0, 0), (140, 0), (90, 120), (0, 200)]), (150, 30, 30), dict(shade=0.2)),
             (rect(220, 40, 270, 460), (170, 150, 120)), (rect(210, 30, 280, 54), (150, 130, 100)), (rect(0, 400, w, h), (120, 90, 60)),
             (poly([(110, 150), (190, 150), (204, 300), (196, 420), (104, 420), (96, 300)]), (34, 30, 32), dict(kind="gladki")),
             (poly([(132, 150), (168, 150), (160, 190), (140, 190)]), (240, 236, 228)),
             (_band((186, 170), (250, 240), 26), (34, 30, 32)), (ell(252, 244, 10, 12), (236, 206, 176)),
             (ell(150, 110, 30, 38), (236, 206, 176), dict(kind="gladki", contrast=0.5)),
             (poly([(118, 104), (120, 76), (150, 66), (182, 76), (186, 104), (196, 120), (186, 126), (178, 92), (122, 92), (110, 124), (104, 116)]),
              (236, 234, 228)), (rect(110, 420, 140, 450), (34, 30, 32)), (rect(160, 420, 190, 450), (34, 30, 32))]
    im = stack(w, h, parts, seed=77)
    d = ImageDraw.Draw(im)
    d.line([(144, 132), (156, 132)], fill=(120, 80, 60, 220), width=2)
    d.line([(140, 140), (160, 139)], fill=(120, 60, 60, 220), width=3)
    for x in (138, 162):  # białka oczu (źrenice osobno)
        d.ellipse([x - 7, 104, x + 7, 114], fill=(250, 248, 240, 255))
    return Sprite(im, "plotno_washington", rim=2, clean=False, crop=False)


def zrenice(st, cx, cy, p, h, rot=0.0, look=(0.0, 0.0), z=0.01):
    """Źrenice Washingtona na płótnie (środek płótna cx, cy; wysokość h; obrót rot) — płótno ma same białka, źrenice idą za
    płótnem także wtedy, gdy ktoś je niesie (bez nich oczy były puste)."""
    s_ = h / 460
    c, s2 = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for ex in (138, 162):
        du, dv = (ex - 150 + 3.5 * look[0]) * s_, (109 - 230 + 1.5 * look[1]) * s_
        st.put(zrenica(), cx + c * du - s2 * dv, cy + s2 * du + c * dv, p, h=9 * s_, anchor=(0.5, 0.5), shadow=None, z=z)


@lru_cache(None)
def zrenica():
    return _rek("zrenica", 16, 16, [(ell(8, 8, 6, 6), (30, 24, 22), dict(kind="gladki", rough=0.2))])


@lru_cache(None)
def stol_obiadowy():
    """Długi stół z białym obrusem do ziemi, widziany od przodu (zasłania siedzących od pasa w dół). Arkusz 900 × 260,
    blat na y 20."""
    w, h = 900, 260
    parts = [(poly([(0, 20), (900, 20), (900, 250), (0, 250)]), (246, 244, 236), dict(kind="gladki", edge=2, shade=0.18)),
             (rect(0, 14, 900, 30), (232, 228, 216))]
    for x in range(30, 900, 60):
        parts.append((rect(x, 40, x + 3, 248), (220, 214, 200)))
    return _rek("stol_obiadowy", w, h, parts)


@lru_cache(None)
def krzeslo_bd():
    """Oparcie krzesła z mahoniu (widać nad stołem)."""
    return _rek("krzeslo_bd", 120, 260, [(poly([(10, 256), (14, 20), (60, 4), (106, 20), (110, 256)]), (110, 54, 34), dict(edge=2)),
                                         (poly([(30, 40), (90, 40), (86, 200), (34, 200)]), (190, 160, 110))])


@lru_cache(None)
def indyk():
    """Pieczony indyk na srebrnym półmisku."""
    return _rek("indyk", 200, 130, [(ell(100, 110, 96, 18), (214, 216, 220), dict(kind="gladki")),
                                    (ell(100, 76, 70, 44), (176, 100, 44), dict(contrast=1.2)), (ell(60, 70, 26, 18), (190, 116, 54)),
                                    (_band((150, 60), (184, 34), 18), (196, 124, 60)), (ell(186, 32, 10, 10), (246, 240, 230)),
                                    (_band((50, 60), (16, 34), 18), (196, 124, 60)), (ell(14, 32, 10, 10), (246, 240, 230))])


@lru_cache(None)
def chleb():
    return _rek("chleb", 120, 70, [(ell(60, 40, 54, 28), (200, 150, 80), dict(contrast=1.3)), (_band((30, 30), (50, 50), 4), (150, 100, 50)),
                                   (_band((60, 26), (80, 46), 4), (150, 100, 50))])


@lru_cache(None)
def butelka():
    return _rek("butelka", 40, 140, [(poly([(8, 138), (8, 60), (16, 40), (16, 4), (24, 4), (24, 40), (32, 60), (32, 138)]), (40, 70, 50), dict(kind="gladki")),
                                     (rect(10, 80, 30, 110), (236, 226, 190))])


@lru_cache(None)
def swiecznik():
    """Srebrny świecznik na trzy świece (płomienie osobno)."""
    parts = [(ell(60, 150, 30, 8), (200, 200, 206)), (rect(56, 60, 64, 150), (200, 200, 206)), (_band((20, 64), (100, 64), 8), (200, 200, 206))]
    for x in (20, 60, 100):
        parts.append((rect(x - 6, 20, x + 6, 64), (246, 242, 226)))
    return _rek("swiecznik", 120, 160, parts)


@lru_cache(None)
def zyrandol():
    parts = [(rect(118, 0, 122, 80), (180, 150, 80)), (ell(120, 110, 90, 24), GOLD, dict(kind="gladki")), (ell(120, 130, 40, 30), (230, 230, 236))]
    for x in (40, 80, 120, 160, 200):
        parts.append((rect(x - 4, 72, x + 4, 100), (246, 242, 226)))
    return _rek("zyrandol", 240, 170, parts)


@lru_cache(None)
def karteczka(txt="MR. PRESIDENT"):
    return tag(txt, 22, (250, 246, 236), (60, 40, 30))


@lru_cache(None)
def bialy_dom(stan="dzien"):
    """Dom Prezydenta z 1814 r. od frontu (bez portyków — dobudowano je w latach 1824–1830): bielony piaskowiec, dwa
    piętra okien z naczółkami, środkowy ryzalit z frontonem, balustrada na dachu. stan: dzien, noc (okna ciemne), ogien
    (okna płoną), spalony (osmalony, bez dachu, puste okna). Arkusz 900 × 440."""
    w, h = 900, 440
    mur = {"dzien": PIASKOWIEC, "noc": (150, 150, 168), "ogien": (196, 160, 140), "spalony": (120, 108, 100)}[stan]
    okno = {"dzien": (70, 80, 96), "noc": (30, 34, 52), "ogien": (250, 170, 60), "spalony": (24, 20, 20)}[stan]
    parts = []
    if stan != "spalony":
        parts.append((poly([(30, 96), (870, 96), (870, 120), (30, 120)]), _shade(mur, 0.86)))
        for x in range(40, 870, 24):  # balustrada
            parts.append((rect(x, 70, x + 10, 98), _shade(mur, 0.92)))
        parts.append((rect(30, 62, 870, 74), _shade(mur, 0.9)))
    parts += [(rect(30, 116, 870, 436), mur, dict(edge=2, contrast=1.1)),
              (poly([(340, 118), (450, 50), (560, 118)]), _shade(mur, 0.96) if stan != "spalony" else _shade(mur, 0.7), dict(edge=2)),
              (rect(340, 116, 560, 436), _shade(mur, 1.04), dict(edge=1)),
              (rect(30, 270, 870, 282), _shade(mur, 0.88))]
    for x in (360, 408, 492, 540):  # pilastry ryzalitu
        parts.append((rect(x - 6, 120, x + 6, 436), _shade(mur, 1.08)))
    for rzad, (y0, y1) in enumerate(((150, 240), (306, 400))):
        for x in list(range(60, 320, 64)) + list(range(590, 860, 64)) + [420, 470]:
            if 400 < x < 440 and rzad == 1:
                continue
            parts.append((rect(x, y0, x + 32, y1), okno))
            if stan != "spalony":
                parts.append((poly([(x - 6, y0 - 4), (x + 16, y0 - 20), (x + 38, y0 - 4)]) if (x // 64) % 2 == 0 else rect(x - 6, y0 - 12, x + 38, y0 - 4),
                              _shade(mur, 0.86)))
    parts += [(poly([(426, 436), (426, 356), (450, 336), (474, 356), (474, 436)]), (60, 46, 40) if stan != "ogien" else (250, 150, 50)),
              (rect(380, 428, 520, 440), _shade(mur, 0.8))]
    im = stack(w, h, parts, seed=303)
    if stan == "spalony":  # osmalenia: czarne języki sadzy nad każdym oknem (ogień wychodził oknami)
        sadza = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(sadza)
        r = random.Random(5)
        for y0 in (150, 306):
            for x in list(range(60, 320, 64)) + list(range(590, 860, 64)) + [420, 470]:
                hh = r.uniform(50, 90)
                d.polygon([(x - 4, y0 + 10), (x + 4, y0 - hh * 0.6), (x + 16 + r.uniform(-6, 6), y0 - hh), (x + 28, y0 - hh * 0.5),
                           (x + 36, y0 + 10)], fill=170)
        sadza = sadza.filter(ImageFilter.GaussianBlur(6))
        a_ = np.asarray(im).astype(np.float32)
        k = (np.asarray(sadza, np.float32) / 255.0)[..., None]
        a_[..., :3] = a_[..., :3] * (1 - 0.85 * k) + np.array([28, 22, 20], np.float32) * 0.85 * k
        im = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8), "RGBA")
    return Sprite(im, f"bialy_dom-{stan}", rim=2, clean=False)


@lru_cache(None)
def kapitol(stan="noc"):
    """Kapitol z 1814 r.: dwa skrzydła (Senat i Izba) z niskimi kopułami i drewniany łącznik pośrodku — wielkiej kopuły
    jeszcze nie było. Arkusz 900 × 380."""
    w, h = 900, 380
    mur = {"noc": (160, 160, 176), "ogien": (200, 160, 140), "dzien": (226, 222, 210)}[stan]
    okno = {"noc": (30, 34, 52), "ogien": (250, 170, 60), "dzien": (70, 80, 96)}[stan]
    parts = [(rect(380, 200, 520, 376), (120, 90, 64), dict(edge=1))]  # drewniany łącznik
    for x0 in (20, 520):
        parts += [(rect(x0, 150, x0 + 360, 376), mur, dict(edge=2, contrast=1.1)), (rect(x0 - 6, 140, x0 + 366, 156), _shade(mur, 0.86)),
                  (ell(x0 + 180, 150, 90, 50), _shade(mur, 0.94), dict(edge=2)), (rect(x0 + 90, 144, x0 + 270, 156), _shade(mur, 0.86))]
        for x in range(x0 + 30, x0 + 340, 50):
            parts += [(rect(x, 190, x + 24, 250), okno), (rect(x, 290, x + 24, 350), okno)]
    return _rek(f"kapitol{stan}", w, h, parts)


@lru_cache(None)
def armata():
    """Armata polowa na lawecie z kołem (porywa ją tornado)."""
    return _rek("armata", 240, 130, [(poly([(10, 50), (180, 36), (180, 64), (10, 70)]), (60, 58, 60), dict(kind="gladki")),
                                     (poly([(60, 60), (200, 70), (220, 120), (80, 110)]), (120, 84, 50)),
                                     (ell(110, 96, 32, 32), (100, 70, 44), dict(edge=2)), (ell(110, 96, 8, 8), (60, 44, 30))])


@lru_cache(None)
def tornado(faza=0):
    """Papierowa trąba powietrzna: lejek z kilku pasów szarego papieru, pasy przesunięte w fazie (wirowanie)."""
    w, h = 420, 820
    r = random.Random(40 + faza)
    parts = []
    n = 11
    for i in range(n):
        y0 = h * i / n
        y1 = h * (i + 1) / n + 6
        k0, k1 = 1 - i / n, 1 - (i + 1) / n
        wd0, wd1 = 30 + 180 * k0 ** 1.3, 30 + 180 * k1 ** 1.3
        sx = 30 * math.sin(i * 0.9 + faza * 2.1)
        sx1 = 30 * math.sin((i + 1) * 0.9 + faza * 2.1)
        c = 110 + 30 * ((i + faza) % 3)
        parts.append((poly([(w / 2 + sx - wd0, y0), (w / 2 + sx + wd0, y0), (w / 2 + sx1 + wd1, y1), (w / 2 + sx1 - wd1, y1)]),
                      (c, c + 6, c - 4), dict(edge=2, contrast=1.2)))
    return _rek(f"tornado{faza}", w, h, parts)


# ---------- Baltimore: Fort McHenry, port, pokład ----------

@lru_cache(None)
def fort_mchenry(stan="noc"):
    """Fort McHenry na cyplu: niski gwiaździsty fort z ceglanych wałów (bastiony w skrócie perspektywy), koszary
    w środku, maszt flagowy (flaga osobno). Arkusz 760 × 260, szczyt masztu w (380, 0)."""
    w, h = 760, 260
    cegla = {"noc": (150, 96, 86), "swit": (180, 108, 84), "dzien": (186, 110, 82)}[stan]
    trawa = {"noc": (70, 96, 78), "swit": (96, 120, 70), "dzien": (110, 140, 80)}[stan]
    parts = [(poly([(0, 260), (40, 200), (200, 180), (560, 180), (720, 200), (760, 260)]), trawa, dict(edge=2)),
             (poly([(90, 214), (150, 170), (250, 190), (380, 150), (510, 190), (610, 170), (670, 214), (540, 236), (380, 220), (220, 236)]),
              cegla, dict(edge=2, contrast=1.3)),
             (poly([(150, 172), (250, 188), (380, 150), (510, 188), (610, 172), (560, 160), (380, 130), (200, 160)]), _shade(cegla, 1.15)),
             (rect(300, 120, 460, 150), (196, 180, 150)), (poly([(296, 122), (380, 100), (464, 122)]), (100, 80, 70)),
             (rect(377, 0, 383, 140), (110, 82, 56))]
    return _rek(f"fort{stan}", w, h, parts)


@lru_cache(None)
def bomba_wybuch(v=0, kolor=(250, 214, 110)):
    """Pękająca bomba: gwiazda promieni (rozbłysk nad fortem)."""
    r = random.Random(30 + v)
    w = h = 220
    pts = []
    for k in range(28):
        a = k * math.pi / 14
        rr = (100 if k % 2 == 0 else 34) * r.uniform(0.75, 1.0)
        pts.append((110 + rr * math.cos(a), 110 + rr * math.sin(a)))
    return _rek(f"wybuch{v}{kolor}", w, h, [(poly(pts), kolor, dict(kind="gladki", edge=2)), (ell(110, 110, 30, 30), (255, 246, 210), dict(kind="gladki"))])


@lru_cache(None)
def fajerwerk(kolor=(230, 60, 60)):
    """Fajerwerk: koło promieni z kropkami na końcach."""
    w = h = 260
    parts = []
    for k in range(16):
        a = k * math.pi / 8
        parts.append((_band((130 + 30 * math.cos(a), 130 + 30 * math.sin(a)), (130 + 110 * math.cos(a), 130 + 110 * math.sin(a)), 7), kolor, dict(kind="gladki")))
        parts.append((ell(130 + 118 * math.cos(a), 130 + 118 * math.sin(a), 8, 8), _shade(kolor, 1.2), dict(kind="gladki")))
    return _rek(f"fajerwerk{kolor}", w, h, parts)


@lru_cache(None)
def poklad():
    """Pokład małego statku (przedplan): deski, reling z tralkami, lina. Arkusz 1600 × 380, reling u góry."""
    w, h = 1600, 380
    parts = [(rect(0, 150, w, h), (150, 110, 70), dict(contrast=1.2)), (rect(0, 120, w, 150), (110, 76, 48), dict(edge=2))]
    for x in range(0, w, 70):
        parts.append((rect(x, 40, x + 14, 124), (120, 84, 52)))
    parts.append((rect(0, 30, w, 48), (100, 70, 44), dict(edge=2)))
    im = stack(w, h, parts, seed=88)
    d = ImageDraw.Draw(im)
    for y in range(170, h, 34):
        d.line([(0, y), (w, y)], fill=(110, 76, 48, 200), width=2)
    return Sprite(im, "poklad", rim=2, clean=False, pad=0)


@lru_cache(None)
def maszt():
    return _rek("maszt", 260, 900, [(rect(120, 0, 140, 900), (110, 80, 52)), (poly([(30, 120), (230, 120), (240, 520), (20, 520)]), (240, 234, 216),
                                                                               dict(kind="gladki", edge=2)), (rect(20, 112, 240, 124), (110, 80, 52))])


@lru_cache(None)
def serce(kolor=(206, 50, 66), w=120):
    h = int(w * 0.9)
    k = w / 120.0
    pts = [(60 * k, 104 * k), (8 * k, 50 * k), (14 * k, 18 * k), (40 * k, 8 * k), (60 * k, 26 * k), (80 * k, 8 * k), (106 * k, 18 * k),
           (112 * k, 50 * k)]
    parts = [(_kolka([(36 * k, 34 * k), (84 * k, 34 * k)], 28 * k), kolor, dict(edge=2)), (poly(pts), kolor, dict(edge=2))]
    return _rek(f"serce{kolor}{w}", w, h, parts)
