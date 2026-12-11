"""Zestaw filmu „The Imam Who Fought Russia for 25 Years — and Ended Up in Dune”: lalki kaukaskie, rosyjskie i gruzińskie,
dekoracje Kaukazu, Petersburga i pustyni, karty z maszynopisem i rekwizyty.

Podstawa to kopia zestawu „Bonnie and Clyde” (output/bonnie-i-clyde/zestaw_bc.py, 27.11.2026): ten sam układ arkusza lalki
(korpus + dwie ręce na zawiasie w barku), więc scena.lalka składa ją tymi samymi liczbami. Na końcu pliku część kaukaska:
nakrycia głowy (papacha, turban Szamila, czepiec gruzińskich księżnych, furażka), gazyry i kindżał na czerkiesce, długie
suknie, epolety, nowa sceneria (Kaukaz, Gruzja, Petersburg, pustynia — księga świata: nic z poprzednich filmów) i rekwizyty.
Funkcje z „Bonnie and Clyde” (auta, gazety, preria) zostają w pliku, ale ten film ich nie używa.
"""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import zestaw as Z0  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401
from zestaw import (FONT_PL, PL_IDX, S, ell, flame, glow, glue, glyphs, hang, moon, over,  # noqa: E402,F401
                    paper, piece, poly, prop, rect, reeds, rise, rough_mask, sky, stack, stage_floor, tag, texture)

P = Z0.P
JEZYK = "en"


def tr(txt):
    """Napisy w kadrze są już po angielsku (księga świata D3, wytyczne 1.13)."""
    return txt


Z0.tr = tr
GOLD = (210, 168, 82)
INK = (40, 28, 24)
SKORA = (238, 206, 172)
GAZETA = (236, 228, 206)  # papier gazetowy
FARBA = (44, 38, 34)  # farba drukarska


def _shade(c, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in c)


def _band(p0, p1, wd):
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L * wd / 2, (x1 - x0) / L * wd / 2
    return poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])


def _kolka(pts, r):
    """Kształt z kółek (loki, korona drzewa, dym): union kół o promieniu r w punktach pts."""
    return lambda d, s: [d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255) for x, y in pts]


# ---------- lalki z lat 30. ----------

FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}  # zawias ręki na korpusie
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(70, 50, 36), fryzura="krotkie", kapelusz=None, kapelusz_kolor=(60, 56, 54),
            stroj="garnitur", gora=(78, 76, 82), dol=(70, 68, 74), koszula=(236, 232, 220), krawat=(130, 40, 36),
            wzor=None, wzor_kolor=None, kolnierzyk=None, fartuch=None, buty=(46, 34, 28), wasy=False, broda=False,
            okulary=False, odznaka=False, cygaro=False, szer=1.0, nogi=0, oczy="otwarte", rekaw=None, siwe=False,
            pas=None, kozaki=False, usta=None)

LALKI = {
    # Bonnie: drobna, jasne kręcone włosy, beret; sukienka do kolan (księga świata)
    "bonnie": dict(kobieta=True, wlosy=(214, 176, 104), fryzura="loki", kapelusz="beret", kapelusz_kolor=(150, 40, 46),
                   stroj="sukienka", gora=(84, 112, 150), dol=(84, 112, 150), wzor="kropki", wzor_kolor=(240, 232, 214),
                   kolnierzyk=(240, 234, 222), pas=(150, 40, 46), szer=0.94),
    "bonnie_cygaro": dict(kobieta=True, wlosy=(214, 176, 104), fryzura="loki", kapelusz="beret", kapelusz_kolor=(150, 40, 46),
                          stroj="sukienka", gora=(84, 112, 150), dol=(84, 112, 150), wzor="kropki", wzor_kolor=(240, 232, 214),
                          kolnierzyk=(240, 234, 222), pas=(150, 40, 46), szer=0.94, cygaro=True),
    # Waco 1930: płaszcz, pod który Bonnie chowa rewolwer (marker reżysera 21.11, ujęcie 27: „skryj go pod płaszcz”)
    "bonnie_plaszcz": dict(kobieta=True, wlosy=(214, 176, 104), fryzura="loki", kapelusz="beret", kapelusz_kolor=(150, 40, 46),
                           stroj="plaszcz", gora=(150, 112, 78), dol=(150, 112, 78), kolnierzyk=(236, 226, 206), szer=0.96),
    "bonnie_kelnerka": dict(kobieta=True, wlosy=(214, 176, 104), fryzura="loki", stroj="sukienka", gora=(196, 160, 150),
                            dol=(196, 160, 150), fartuch=(244, 240, 230), kolnierzyk=(244, 240, 230), szer=0.94),
    "bonnie_czerwona": dict(kobieta=True, wlosy=(214, 176, 104), fryzura="loki", kapelusz=None, stroj="sukienka",
                            gora=(170, 40, 40), dol=(170, 40, 40), kolnierzyk=(240, 230, 220), szer=0.94),
    "bonnie_mala": dict(kobieta=True, wlosy=(222, 186, 114), fryzura="loki", stroj="sukienka", gora=(236, 200, 120),
                        dol=(236, 200, 120), kolnierzyk=(250, 246, 236), pas=(200, 60, 60), szer=0.92),
    "bonnie_slub": dict(kobieta=True, wlosy=(214, 176, 104), fryzura="loki", kapelusz="welon", stroj="sukienka",
                        gora=(236, 226, 206), dol=(236, 226, 206), kolnierzyk=(250, 248, 240), pas=(200, 170, 120), szer=0.94),
    "clyde": dict(fryzura="zaczesane", wlosy=(46, 34, 28), kapelusz="fedora", kapelusz_kolor=(64, 58, 54), gora=(82, 78, 86),
                  dol=(78, 74, 82), krawat=(140, 44, 40), szer=0.96),
    "clyde_maly": dict(fryzura="krotkie", wlosy=(52, 38, 30), stroj="ogrodniczki", gora=(150, 120, 96), dol=(86, 104, 140),
                       koszula=(196, 170, 140), szer=0.9),
    "clyde_nastolatek": dict(fryzura="krotkie", wlosy=(52, 38, 30), kapelusz="kaszkiet", kapelusz_kolor=(110, 96, 80),
                             stroj="koszula", gora=(196, 182, 160), dol=(96, 86, 76), koszula=(196, 182, 160), szer=0.94),
    "clyde_wiezien": dict(fryzura="krotkie", wlosy=(46, 34, 28), stroj="pasiak", gora=(236, 232, 220), dol=(236, 232, 220), szer=0.96),
    "buck": dict(fryzura="krotkie", wlosy=(62, 46, 34), kapelusz="kaszkiet", kapelusz_kolor=(96, 84, 70), stroj="kamizelka",
                 gora=(110, 92, 70), dol=(84, 80, 76), koszula=(222, 214, 196), wasy=True, szer=1.06),
    "buck_wiezien": dict(fryzura="krotkie", wlosy=(62, 46, 34), stroj="pasiak", gora=(236, 232, 220), dol=(236, 232, 220),
                         wasy=True, szer=1.06),
    "blanche": dict(kobieta=True, wlosy=(60, 40, 30), fryzura="fala", kapelusz="kapelusik", kapelusz_kolor=(60, 90, 70),
                    stroj="plaszcz", gora=(96, 130, 108), dol=(96, 130, 108), kolnierzyk=(226, 220, 206)),
    "wd": dict(fryzura="krotkie", wlosy=(120, 86, 52), kapelusz="kaszkiet", kapelusz_kolor=(130, 116, 92), stroj="koszula",
               gora=(176, 196, 214), dol=(110, 98, 84), koszula=(176, 196, 214), szer=0.88),
    "roy": dict(fryzura="zaczesane", wlosy=(80, 60, 40), stroj="garnitur", gora=(120, 104, 84), dol=(110, 96, 80),
                krawat=(60, 70, 110), szer=0.96),
    "hamer": dict(fryzura="krotkie", wlosy=(80, 70, 60), kapelusz="stetson", kapelusz_kolor=(196, 176, 140), stroj="plaszcz",
                  gora=(120, 98, 72), dol=(110, 92, 70), koszula=(230, 222, 204), krawat=(60, 50, 40), odznaka=True, szer=1.14,
                  nogi=20),
    "gault": dict(fryzura="krotkie", wlosy=(120, 110, 100), kapelusz="stetson", kapelusz_kolor=(150, 130, 100), stroj="kamizelka",
                  gora=(96, 84, 70), dol=(90, 82, 74), odznaka=True, szer=1.04),
    "alcorn": dict(kapelusz="fedora", kapelusz_kolor=(90, 84, 70), gora=(110, 100, 86), dol=(100, 92, 80), odznaka=True),
    "hinton": dict(kapelusz="fedora", kapelusz_kolor=(70, 66, 60), gora=(90, 92, 100), dol=(84, 86, 94), okulary=True, odznaka=True),
    "jordan": dict(kapelusz="stetson", kapelusz_kolor=(120, 104, 80), stroj="kamizelka", gora=(70, 70, 76), dol=(80, 80, 86),
                   odznaka=True, wasy=True, szer=1.06),
    "oakley": dict(kapelusz="fedora", kapelusz_kolor=(110, 96, 76), stroj="koszula", gora=(200, 190, 170), dol=(96, 90, 80),
                   koszula=(200, 190, 170), odznaka=True),
    "simmons": dict(fryzura="lysy", wlosy=(150, 140, 130), gora=(60, 60, 70), dol=(56, 56, 64), okulary=True, krawat=(30, 30, 40),
                    szer=1.12),
    "darby": dict(fryzura="zaczesane", wlosy=(40, 32, 28), gora=(30, 30, 34), dol=(28, 28, 32), krawat=(20, 20, 22),
                  koszula=(244, 242, 236), szer=0.94),
    "darby_czapka": dict(fryzura="zaczesane", wlosy=(40, 32, 28), gora=(30, 30, 34), dol=(28, 28, 32), krawat=(20, 20, 22),
                         koszula=(244, 242, 236), szer=0.94, kapelusz="kaszkiet", kapelusz_kolor=(40, 40, 46)),  # ukłony: czapka z daszkiem (marker 23.11)
    "darby_fartuch": dict(fryzura="zaczesane", wlosy=(40, 32, 28), stroj="koszula", gora=(244, 242, 236), dol=(28, 28, 32),
                          fartuch=(230, 232, 228), koszula=(244, 242, 236), szer=0.94),
    "stone": dict(kobieta=True, wlosy=(110, 76, 50), fryzura="fala", kapelusz="kapelusik", kapelusz_kolor=(120, 70, 60),
                  stroj="plaszcz", gora=(150, 110, 90), dol=(150, 110, 90), kolnierzyk=(220, 210, 196)),
    "ivy": dict(fryzura="krotkie", wlosy=(130, 120, 110), kapelusz="slomkowy", kapelusz_kolor=(214, 188, 120), stroj="ogrodniczki",
                gora=(86, 104, 140), dol=(86, 104, 140), koszula=(200, 180, 150), broda=True, szer=1.04),
    "henry": dict(fryzura="krotkie", wlosy=(140, 100, 60), kapelusz="kaszkiet", kapelusz_kolor=(100, 90, 76), stroj="koszula",
                  gora=(214, 200, 176), dol=(90, 84, 76), koszula=(214, 200, 176), szer=0.92),
    "henry_wiezien": dict(fryzura="krotkie", wlosy=(140, 100, 60), stroj="pasiak", gora=(236, 232, 220), dol=(236, 232, 220),
                          szer=0.92),
    "boyd": dict(kapelusz="czapka", kapelusz_kolor=(40, 50, 76), stroj="mundur", gora=(46, 56, 84), dol=(46, 56, 84), odznaka=True,
                 pas=(70, 50, 36), szer=1.04),
    "campbell": dict(fryzura="siwe", wlosy=(200, 196, 190), kapelusz="stetson", kapelusz_kolor=(150, 140, 120), stroj="kamizelka",
                     gora=(90, 80, 70), dol=(90, 84, 78), odznaka=True, wasy=True, siwe=True),
    "murphy": dict(kapelusz="czapka", kapelusz_kolor=(150, 120, 80), stroj="mundur", gora=(170, 140, 96), dol=(170, 140, 96),
                   odznaka=True, pas=(90, 60, 36), kozaki=True, szer=0.96),
    "wheeler": dict(kapelusz="czapka", kapelusz_kolor=(150, 120, 80), stroj="mundur", gora=(162, 134, 92), dol=(162, 134, 92),
                    odznaka=True, pas=(90, 60, 36), kozaki=True, wasy=True),
    "tullis": dict(kobieta=True, wlosy=(80, 56, 38), fryzura="fala", kapelusz="welon", stroj="sukienka", gora=(246, 242, 232),
                   dol=(246, 242, 232), kolnierzyk=(250, 248, 240), szer=0.94),
    "policjant": dict(kapelusz="czapka", kapelusz_kolor=(36, 44, 66), stroj="mundur", gora=(40, 50, 76), dol=(40, 50, 76),
                      odznaka=True, pas=(70, 50, 36)),
    "policjant2": dict(kapelusz="czapka", kapelusz_kolor=(36, 44, 66), stroj="mundur", gora=(44, 54, 80), dol=(44, 54, 80),
                       odznaka=True, pas=(70, 50, 36), wasy=True, szer=1.08),
    "detektyw": dict(kapelusz="fedora", kapelusz_kolor=(90, 70, 54), stroj="plaszcz", gora=(120, 96, 70), dol=(90, 80, 70),
                     odznaka=True, wasy=True),
    # ta sama lalka z otwartymi ustami (marker reżysera 21.11, ujęcie 14: „otwiera buzię i tabliczkę ooo..”) — podmiana w jednej klatce
    "detektyw_o": dict(kapelusz="fedora", kapelusz_kolor=(90, 70, 54), stroj="plaszcz", gora=(120, 96, 70), dol=(90, 80, 70),
                       odznaka=True, wasy=True, usta="o"),
    "detektyw_oo": dict(kapelusz="fedora", kapelusz_kolor=(90, 70, 54), stroj="plaszcz", gora=(120, 96, 70), dol=(90, 80, 70),
                        odznaka=True, wasy=True, usta="o", oczy="mniejszosc"),
    "szeryf": dict(kapelusz="stetson", kapelusz_kolor=(160, 140, 110), stroj="kamizelka", gora=(110, 90, 64), dol=(96, 88, 80),
                   odznaka=True, wasy=True, szer=1.08),
    "straznik": dict(kapelusz="stetson", kapelusz_kolor=(140, 120, 90), stroj="koszula", gora=(170, 150, 112), dol=(110, 96, 80),
                     koszula=(170, 150, 112), odznaka=True, kozaki=True),
    "wiezien": dict(fryzura="krotkie", wlosy=(80, 60, 46), stroj="pasiak", gora=(236, 232, 220), dol=(236, 232, 220)),
    "wiezien2": dict(fryzura="krotkie", wlosy=(40, 30, 26), stroj="pasiak", gora=(236, 232, 220), dol=(236, 232, 220), szer=1.1),
    "olbrzym": dict(fryzura="lysy", wlosy=(60, 50, 40), stroj="pasiak", gora=(236, 232, 220), dol=(236, 232, 220), szer=1.24,
                    nogi=40, broda=True),
    "farmer": dict(fryzura="krotkie", wlosy=(110, 90, 70), kapelusz="slomkowy", kapelusz_kolor=(214, 188, 120), stroj="ogrodniczki",
                   gora=(86, 104, 140), dol=(86, 104, 140), koszula=(210, 120, 100), szer=1.04),
    "farmer2": dict(fryzura="krotkie", wlosy=(60, 50, 40), kapelusz="kaszkiet", kapelusz_kolor=(90, 80, 60), stroj="ogrodniczki",
                    gora=(120, 110, 90), dol=(120, 110, 90), koszula=(200, 200, 186), wasy=True),
    "farmerka": dict(kobieta=True, wlosy=(120, 90, 60), fryzura="kok", stroj="sukienka", gora=(180, 160, 120), dol=(180, 160, 120),
                     fartuch=(236, 230, 214), wzor="kwiatki", wzor_kolor=(200, 90, 80)),
    "matka_bonnie": dict(kobieta=True, wlosy=(170, 166, 160), fryzura="kok", stroj="sukienka", gora=(110, 90, 110),
                         dol=(110, 90, 110), fartuch=(232, 226, 210), siwe=True, okulary=True),
    "matka_clyde": dict(kobieta=True, wlosy=(150, 146, 140), fryzura="kok", stroj="sukienka", gora=(90, 96, 80), dol=(90, 96, 80),
                        fartuch=(224, 218, 200), siwe=True, szer=1.06),
    "przyjaciolka": dict(kobieta=True, wlosy=(60, 40, 30), fryzura="fala", stroj="sukienka", gora=(220, 170, 80), dol=(220, 170, 80),
                         wzor="kwiatki", wzor_kolor=(250, 236, 200)),
    "gazeciarz": dict(fryzura="krotkie", wlosy=(160, 110, 60), kapelusz="kaszkiet", kapelusz_kolor=(120, 96, 70), stroj="koszula",
                      gora=(220, 210, 190), dol=(110, 90, 70), koszula=(220, 210, 190), szer=0.86),
    "kasjer": dict(fryzura="lysy", wlosy=(100, 90, 80), stroj="koszula", gora=(230, 226, 214), dol=(80, 76, 72), koszula=(230, 226, 214),
                   okulary=True, krawat=(110, 40, 30)),
    "sprzedawca": dict(fryzura="krotkie", wlosy=(110, 100, 90), stroj="koszula", gora=(232, 228, 216), dol=(90, 86, 80),
                       fartuch=(236, 232, 220), wasy=True),
    "reporter": dict(kapelusz="fedora", kapelusz_kolor=(120, 100, 76), stroj="garnitur", gora=(150, 130, 100), dol=(120, 110, 96),
                     krawat=(150, 50, 40)),
    "fotograf": dict(kapelusz="kaszkiet", kapelusz_kolor=(80, 74, 66), stroj="kamizelka", gora=(96, 90, 80), dol=(80, 76, 72),
                     koszula=(236, 230, 214)),
    "drukarz": dict(fryzura="krotkie", wlosy=(80, 60, 40), kapelusz="papierowa", kapelusz_kolor=GAZETA, stroj="koszula",
                    gora=(220, 214, 200), dol=(90, 86, 80), fartuch=(160, 150, 130), koszula=(220, 214, 200)),
    "recepcjonista": dict(fryzura="zaczesane", wlosy=(50, 40, 34), stroj="kamizelka", gora=(110, 50, 44), dol=(70, 66, 64),
                          koszula=(236, 232, 220), krawat=(40, 40, 50)),
    "przechodzien": dict(kapelusz="fedora", kapelusz_kolor=(110, 100, 90), stroj="plaszcz", gora=(130, 116, 96), dol=(96, 90, 84)),
    "przechodzien2": dict(kapelusz="melonik", kapelusz_kolor=(40, 36, 34), stroj="garnitur", gora=(70, 70, 80), dol=(66, 66, 76),
                          wasy=True),
    "przechodzien3": dict(kapelusz="kaszkiet", kapelusz_kolor=(90, 80, 70), stroj="kamizelka", gora=(120, 100, 80), dol=(100, 90, 80),
                          koszula=(220, 214, 200)),
    "przechodnia": dict(kobieta=True, wlosy=(90, 60, 40), fryzura="fala", kapelusz="kapelusik", kapelusz_kolor=(150, 70, 70),
                        stroj="plaszcz", gora=(140, 120, 100), dol=(140, 120, 100), kolnierzyk=(220, 210, 196)),
    "przechodnia2": dict(kobieta=True, wlosy=(40, 30, 26), fryzura="fala", stroj="sukienka", gora=(90, 120, 110), dol=(90, 120, 110),
                         wzor="kropki", wzor_kolor=(240, 230, 210)),
    "bezrobotny": dict(kapelusz="fedora", kapelusz_kolor=(100, 92, 84), stroj="plaszcz", gora=(110, 104, 96), dol=(90, 86, 80),
                       wasy=True),
    "aktorka": dict(kobieta=True, wlosy=(232, 206, 150), fryzura="loki", kapelusz="beret", kapelusz_kolor=(60, 50, 70),
                    stroj="sukienka", gora=(220, 200, 150), dol=(220, 200, 150), kolnierzyk=(250, 246, 236), szer=0.94),
    "aktor": dict(fryzura="zaczesane", wlosy=(70, 50, 34), kapelusz="fedora", kapelusz_kolor=(200, 190, 170), gora=(206, 196, 176),
                  dol=(196, 186, 166), krawat=(200, 60, 50)),
    "aktor_hamer": dict(kapelusz="stetson", kapelusz_kolor=(196, 176, 140), stroj="plaszcz", gora=(120, 98, 72), dol=(110, 92, 70),
                        odznaka=True, szer=1.1),
    "blanche_stara": dict(kobieta=True, wlosy=(200, 196, 192), fryzura="kok", stroj="sukienka", gora=(120, 140, 170),
                          dol=(120, 140, 170), siwe=True, okulary=True),
    "crowson": dict(kapelusz="stetson", kapelusz_kolor=(150, 130, 100), stroj="koszula", gora=(176, 156, 120), dol=(110, 96, 80),
                    koszula=(176, 156, 120), odznaka=True),
    "bucher": dict(fryzura="siwe", wlosy=(190, 186, 180), stroj="koszula", gora=(230, 226, 214), dol=(90, 86, 80),
                   fartuch=(236, 232, 220), wasy=True, siwe=True),
    "dziecko1": dict(fryzura="krotkie", wlosy=(90, 60, 40), stroj="ogrodniczki", gora=(140, 90, 70), dol=(86, 104, 140),
                     koszula=(220, 200, 160), szer=0.9),
    "dziecko2": dict(kobieta=True, wlosy=(60, 40, 30), fryzura="fala", stroj="sukienka", gora=(150, 180, 120), dol=(150, 180, 120),
                     kolnierzyk=(250, 246, 236), szer=0.9),
    "dziecko3": dict(fryzura="krotkie", wlosy=(170, 120, 70), stroj="koszula", gora=(200, 210, 230), dol=(110, 96, 80),
                     koszula=(200, 210, 230), szer=0.9),
    "nauczycielka": dict(kobieta=True, wlosy=(110, 90, 70), fryzura="kok", stroj="sukienka", gora=(70, 80, 100), dol=(70, 80, 100),
                         kolnierzyk=(240, 236, 226), okulary=True),
    "moore": dict(kapelusz="stetson", kapelusz_kolor=(150, 130, 100), stroj="kamizelka", gora=(100, 86, 70), dol=(90, 84, 76),
                  odznaka=True),
}


LALKI["hamer_bez"] = dict(LALKI["hamer"], kapelusz=None)  # Hamer z kapeluszem w ręce (po zasadzce, ukłon)


def spec(key):
    out = dict(BAZA)
    out.update(LALKI[key])
    return out


def _wlosy_tyl(s, parts):
    """Włosy za głową (przed korpusem w kolejności arkusza): loki do ramion, fala, kok."""
    h = s["wlosy"]
    fr = s["fryzura"]
    if fr == "loki":
        pts = [(108, 150), (104, 176), (112, 200), (126, 210), (184, 206), (196, 190), (198, 166), (100, 128), (200, 136)]
        parts.append((_kolka(pts, 20), h, dict(edge=2)))
    elif fr == "fala":
        parts.append((poly([(106, 110), (198, 108), (204, 170), (186, 196), (118, 196), (100, 168)]), h))
    elif fr == "kok":
        parts.append((ell(110, 104, 18, 16), h, dict(edge=2)))


def _wlosy_przod(s, parts):
    h = s["wlosy"]
    fr = s["fryzura"]
    if fr in ("krotkie", "siwe"):
        parts.append((poly([(112, 120), (114, 92), (132, 76), (160, 70), (184, 78), (194, 100), (192, 112), (178, 100), (150, 94),
                            (126, 104)]), h))
    elif fr == "zaczesane":
        parts.append((poly([(112, 122), (112, 92), (130, 72), (166, 64), (192, 76), (198, 100), (190, 106), (170, 90), (146, 92),
                            (124, 106)]), h, dict(kind="gladki", contrast=0.7)))
    elif fr == "lysy":
        parts.append((poly([(112, 126), (114, 104), (124, 100), (124, 128)]), h))
    elif fr == "loki":
        pts = [(116, 102), (128, 84), (146, 76), (166, 76), (184, 86), (194, 104), (112, 124)]
        parts.append((_kolka(pts, 17), h, dict(edge=2)))
    elif fr in ("fala", "kok"):
        parts.append((poly([(110, 124), (112, 90), (134, 72), (162, 66), (188, 78), (198, 104), (192, 116), (176, 96), (150, 92),
                            (124, 106)]), h))


def _kapelusz(s, parts):
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    dark = _shade(c, 0.6)
    if k == "fedora":
        parts += [(poly([(116, 92), (190, 92), (184, 58), (166, 50), (152, 58), (138, 50), (120, 58)]), c, dict(edge=2)),
                  (rect(116, 80, 190, 92), dark),
                  (ell(153, 94, 70, 11), c, dict(edge=2))]
    elif k == "stetson":
        parts += [(poly([(110, 94), (196, 94), (190, 50), (170, 38), (153, 48), (136, 38), (116, 50)]), c, dict(edge=2)),
                  (rect(110, 80, 196, 94), dark),
                  (poly([(66, 92), (100, 98), (206, 98), (240, 92), (232, 104), (204, 108), (102, 108), (74, 104)]), c, dict(edge=2))]
    elif k == "beret":
        parts += [(ell(138, 82, 58, 22), c, dict(edge=2)), (ell(132, 64, 5, 7), dark)]
    elif k == "kaszkiet":
        parts += [(poly([(108, 100), (112, 76), (140, 64), (178, 66), (198, 82), (200, 98)]), c, dict(edge=2)),
                  (poly([(176, 92), (226, 100), (222, 108), (186, 106)]), dark)]
    elif k == "czapka":
        parts += [(poly([(110, 60), (198, 60), (192, 96), (116, 96)]), c, dict(edge=2)),
                  (rect(114, 86, 194, 98), _shade(c, 0.7)),
                  (poly([(160, 96), (220, 102), (214, 110), (170, 108)]), (24, 22, 22)),
                  (ell(154, 76, 8, 9), GOLD)]
    elif k == "slomkowy":
        parts += [(poly([(116, 94), (190, 94), (186, 62), (152, 54), (120, 62)]), c, dict(edge=2)),
                  (rect(116, 82, 190, 94), (150, 60, 50)),
                  (ell(153, 96, 80, 13), c, dict(edge=2))]
    elif k == "kapelusik":
        parts += [(poly([(104, 124), (106, 92), (126, 70), (156, 62), (186, 70), (202, 92), (204, 120), (190, 110), (120, 110)]), c,
                   dict(edge=2)),
                  (rect(106, 100, 202, 110), dark),
                  (ell(184, 92, 9, 7), (230, 210, 170))]
    elif k == "melonik":
        parts += [(ell(153, 76, 40, 30), c, dict(edge=2)), (ell(153, 96, 56, 9), c, dict(edge=2))]
    elif k == "welon":
        parts += [(ell(153, 84, 46, 14), (250, 250, 246)), (ell(118, 92, 12, 10), (240, 200, 210)), (ell(186, 90, 12, 10), (240, 200, 210))]
    elif k == "papierowa":
        parts += [(poly([(108, 98), (198, 98), (153, 52)]), c, dict(edge=2))]


def _ziarno_spec(s, seed_spec=None):
    """Ziarno faktury lalki. Spec z polem „ziarno” (rodzina kostiumu jednej postaci: chłopak w kożuchu → z maską → z rogami →
    kozioł z ogonem) ma tę samą fakturę i te same loki runa w każdym wariancie — przebranie dokłada rzecz, a nie zmienia
    całego ubrania (reżyser 3.12: „dziwna zamiana stroju z jednego na drugi”, „znowu zmieniłeś mu ubiór w trakcie ujęcia”)."""
    sp = seed_spec or s
    if sp.get("ziarno"):
        return sum(map(ord, sp["ziarno"])) * 13
    return sum(map(ord, str(sorted(sp.items()))))


def _korpus_img(s, seed_spec=None):
    """seed_spec — spec, z którego liczy się ziarno faktury (korpus bez kapelusza ma tę samą fakturę co z kapeluszem)."""
    L = s["nogi"]
    w, h = FIG_W, FIG_H + L
    Y = lambda y: y + L if y >= BIODRO else y
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])
    parts = []
    if s["kapelusz"] == "welon":  # welon za głową, do łopatek (nie zakrywa sukienki)
        parts.append((poly([(104, 96), (100, 260), (86, 330), (120, 300), (126, 140)]), (246, 246, 240), dict(kind="gladki", contrast=0.5)))
    _wlosy_tyl(s, parts)
    parts.append((rect(136, 158, 166, 216), _shade(s["skora"], 0.92)))  # szyja
    sk, g, d_, buty = s["skora"], s["gora"], s["dol"], s["buty"]
    st = s["stroj"]
    if s["kobieta"]:
        # nogi w pończochach pod spódnicą do kolan, buty na obcasie
        parts += [(PL([(112, 540), (136, 540), (134, 654), (116, 654)]), _shade(sk, 0.94)),
                  (PL([(164, 540), (188, 540), (186, 654), (168, 654)]), _shade(sk, 0.88)),
                  (PL([(108, 648), (140, 648), (150, 668), (148, 676), (108, 676)]), buty),
                  (PL([(162, 648), (194, 648), (204, 668), (202, 676), (162, 676)]), _shade(buty, 0.9))]
        if st == "plaszcz":
            parts.append((PL([(90, 300), (210, 300), (230, 576), (70, 576)]), g, dict(edge=2, shade=0.15)))
        else:
            parts.append((PL([(92, 330), (208, 330), (230, 566), (70, 566)]), d_, dict(edge=2, shade=0.15)))
        parts.append((poly([(98, 204), (202, 204), (208, 336), (92, 336)]), g, dict(edge=2)))
    else:
        if s["kozaki"]:
            parts += [(PL([(88, 404), (152, 404), (162, 470), (146, 540), (100, 540), (82, 470)]), d_, dict(edge=2)),
                      (PL([(148, 404), (212, 404), (218, 470), (200, 540), (154, 540), (140, 470)]), _shade(d_, 0.92), dict(edge=2)),
                      (PL([(100, 530), (146, 530), (144, 652), (102, 652)]), (60, 40, 30)),
                      (PL([(156, 530), (202, 530), (200, 652), (158, 652)]), (54, 36, 28))]
        else:
            parts += [(PL([(90, 404), (152, 404), (148, 654), (100, 654)]), d_, dict(edge=2)),
                      (PL([(150, 404), (210, 404), (206, 654), (156, 654)]), _shade(d_, 0.9), dict(edge=2))]
        parts += [(PL([(92, 648), (146, 648), (166, 664), (162, 676), (92, 676)]), buty),
                  (PL([(154, 648), (208, 648), (228, 664), (224, 676), (154, 676)]), _shade(buty, 0.9))]
        if st == "pasiak":
            pass  # paski dorysowane niżej, na całym ubraniu
        if st == "ogrodniczki":
            parts += [(poly([(96, 204), (204, 204), (210, 420), (90, 420)]), s["koszula"], dict(edge=2)),
                      (PL([(104, 300), (196, 300), (204, 420), (96, 420)]), g, dict(edge=2)),
                      (rect(116, 230, 184, 304), g), (_band((118, 230), (110, 204), 10), g), (_band((182, 230), (190, 204), 10), g)]
        elif st == "plaszcz":
            parts += [(PL([(86, 204), (214, 204), (226, 560), (74, 560)]), g, dict(edge=2, shade=0.12))]
        elif st in ("garnitur", "kamizelka", "mundur", "koszula", "pasiak"):
            dl = 452 if st in ("garnitur", "mundur") else 420
            parts.append((poly([(94, 204), (206, 204), (214, 300), (222, dl), (78, dl), (86, 300)]),
                          s["koszula"] if st in ("kamizelka", "koszula") else g, dict(edge=2)))
            if st == "kamizelka":
                parts.append((poly([(104, 214), (196, 214), (204, 420), (96, 420)]), g, dict(edge=2)))
    # pasiak: poziome czarne pasy na całym stroju więźnia
    if st == "pasiak":
        parts.append((poly([(94, 204), (206, 204), (214, 300), (218, 420), (82, 420), (86, 300)]), g, dict(edge=2)))
    # dekolt, koszula, krawat, klapy
    if not s["kobieta"] and st in ("garnitur", "plaszcz", "mundur"):
        parts += [(poly([(126, 204), (176, 204), (152, 262)]), s["koszula"])]
        if s["krawat"] and st != "mundur":
            parts.append((poly([(146, 212), (158, 212), (162, 284), (152, 296), (142, 284)]), s["krawat"]))
        kl = _shade(g, 0.82)
        parts += [(poly([(120, 204), (136, 204), (152, 270), (140, 300), (126, 250)]), kl),
                  (poly([(168, 204), (184, 204), (178, 250), (164, 300), (152, 270)]), kl)]
    if s["kobieta"] and s["kolnierzyk"]:
        parts += [(poly([(118, 200), (152, 208), (150, 232), (122, 226)]), s["kolnierzyk"]),
                  (poly([(152, 208), (186, 200), (182, 226), (154, 232)]), s["kolnierzyk"])]
    if s["fartuch"]:
        if s["kobieta"]:
            parts.append((PL([(108, 330), (192, 330), (204, 540), (96, 540)]), s["fartuch"], dict(kind="gladki", contrast=0.6)))
        else:
            parts.append((PL([(104, 250), (196, 250), (206, 560), (94, 560)]), s["fartuch"], dict(kind="gladki", contrast=0.6)))
    if s["pas"]:
        parts.append((poly([(92, 326), (208, 326), (210, 342), (90, 342)]), s["pas"]))
        parts.append((rect(146, 324, 160, 344), GOLD))
    if s["odznaka"]:
        gwiazda = [(176 + 13 * math.cos(math.radians(a)) * (1 if k % 2 == 0 else 0.45),
                    250 + 13 * math.sin(math.radians(a)) * (1 if k % 2 == 0 else 0.45)) for k, a in enumerate(range(-90, 270, 36))]
        parts.append((poly(gwiazda), GOLD, dict(kind="gladki", rough=0.5)))
    # głowa
    parts += [(ell(118, 132, 9, 13), _shade(sk, 0.95)),
              (ell(152, 128, 38, 48), sk, dict(kind="gladki", contrast=0.6)),
              (poly([(184, 112), (200, 138), (186, 146)]), sk, dict(kind="gladki", contrast=0.6))]
    _wlosy_przod(s, parts)
    if s["broda"]:
        parts.append((poly([(140, 160), (176, 150), (194, 148), (190, 176), (172, 202), (150, 196), (136, 180)]), s["wlosy"]))
    if s["wasy"] or s["broda"]:
        parts.append((poly([(160, 154), (192, 148), (190, 157), (166, 160)]), _shade(s["wlosy"], 0.8)))
    _kapelusz(s, parts)
    im = stack(w, h, parts, seed=_ziarno_spec(s, seed_spec) % 997)
    d = ImageDraw.Draw(im)
    ink = INK + (235,)
    hair = s["wlosy"]
    if s["oczy"] == "otwarte":
        for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
            d.line([(x0 - 2, yy - 9), (x1 + 2, yy - 11 if x0 > 150 else yy - 10)], fill=_shade(hair, 0.8) + (240,), width=4)
            d.line([(x0, yy), (x1, yy)], fill=ink, width=3)
            d.ellipse([(x0 + x1) / 2 - 3.5 + 2, yy - 1, (x0 + x1) / 2 + 3.5 + 2, yy + 7], fill=ink)
    elif s["oczy"] == "mniejszosc":
        # oczy jak dwa znaki „<” (markery reżysera 24.11, ujęcia 14 i 49: „zrób mu z kulek oczu na chwilę takie znaki
        # mniejszości, jakby patrzał na te zdjęcia, że woo < <”); na arkuszu „>”, bo policjant patrzy w lewo (lustro)
        for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
            d.line([(x0 - 1, yy - 8), (x1 + 1, yy), (x0 - 1, yy + 8)], fill=ink, width=4, joint="curve")
    else:
        for x0, x1, yy in ((130, 144, 126), (164, 178, 124)):
            d.arc([x0, yy - 6, x1, yy + 6], 20, 160, fill=ink, width=3)
    if s["okulary"]:
        for cx in (137, 171):
            d.ellipse([cx - 13, 112, cx + 13, 136], outline=(30, 26, 24, 240), width=3)
        d.line([(150, 122), (158, 122)], fill=(30, 26, 24, 240), width=3)
    d.line([(184, 128), (190, 140)], fill=_shade(sk, 0.75) + (200,), width=2)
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
    if s["usta"] == "o":  # okrągłe, otwarte usta pod wąsem („OOO…”)
        d.ellipse([163, 160, 179, 180], fill=(70, 26, 26, 245), outline=INK + (235,), width=2)
    if s["cygaro"]:
        d.line([(172, 162), (214, 152)], fill=(96, 62, 40, 255), width=8)
        d.line([(210, 153), (216, 151)], fill=(190, 186, 180, 255), width=8)
    if s["stroj"] == "pasiak" or (s["stroj"] == "pasiak"):
        for yy in range(222, 650, 26):
            x0 = 84 if yy < 420 else 92
            x1 = 216 if yy < 420 else 208
            d.line([(x0, Y(yy)), (x1, Y(yy))], fill=(36, 34, 34, 230), width=9)
    if s["wzor"] == "kropki":
        r = random.Random(9)
        top = 336 if s["kobieta"] else 230
        for k in range(26):
            yy = r.uniform(214, 556)
            half = 46 + (yy - 204) * 0.12
            xx = 150 + r.uniform(-half, half)
            d.ellipse([xx - 4, Y(yy) - 4, xx + 4, Y(yy) + 4], fill=tuple(s["wzor_kolor"]) + (220,))
    elif s["wzor"] == "kwiatki":
        r = random.Random(11)
        for k in range(18):
            yy = r.uniform(214, 556)
            half = 46 + (yy - 204) * 0.12
            xx = 150 + r.uniform(-half, half)
            for a in range(0, 360, 72):
                d.ellipse([xx + 5 * math.cos(math.radians(a)) - 3, Y(yy) + 5 * math.sin(math.radians(a)) - 3,
                           xx + 5 * math.cos(math.radians(a)) + 3, Y(yy) + 5 * math.sin(math.radians(a)) + 3],
                          fill=tuple(s["wzor_kolor"]) + (210,))
    if s["kobieta"] and s["stroj"] != "plaszcz":
        for x in range(92, 228, 24):  # fałdy spódnicy
            d.line([(150 + (x - 150) * 0.66, Y(346)), (x, Y(560))], fill=_shade(s["dol"], 0.74) + (150,), width=2)
    if s["stroj"] in ("garnitur", "plaszcz", "mundur") and not s["kobieta"]:
        for yy in (316, 360, 404):
            d.ellipse([146, yy, 154, yy + 8], fill=_shade(s["gora"], 0.55) + (230,))
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    st = s["stroj"]
    rek = s["rekaw"] or (s["koszula"] if st in ("koszula", "kamizelka", "ogrodniczki") else s["gora"])
    if s["kobieta"] and st == "sukienka":
        parts = [(ell(55, 26, 25, 23), rek), (poly([(32, 22), (78, 22), (80, 120), (30, 120)]), rek, dict(edge=2, shade=0.2)),
                 (poly([(36, 112), (74, 112), (68, 214), (42, 214)]), s["skora"], dict(kind="gladki", contrast=0.6))]
    else:
        parts = [(ell(55, 26, 25, 23), rek), (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2))]
        if st == "pasiak":
            pass
        parts.append((poly([(38, 196), (72, 196), (74, 212), (36, 212)]), _shade(rek, 0.8) if st != "garnitur" else s["koszula"]))
    parts.append((ell(56, 230, 15, 19), s["skora"], dict(kind="gladki", contrast=0.6)))
    im = stack(w, h, parts, seed=31 + len(str(rek)))
    if st == "pasiak":
        d = ImageDraw.Draw(im)
        for yy in range(40, 200, 26):
            d.line([(30, yy), (80, yy)], fill=(36, 34, 34, 220), width=9)
        im.putalpha(Image.fromarray(np.minimum(np.asarray(im.getchannel("A")),
                                               np.asarray(stack(w, h, parts[:2], seed=31).getchannel("A")) | 0).astype(np.uint8))
                    if False else im.getchannel("A"))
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
        self._siedzi = None

    @property
    def bez_kapelusza(self):
        """Korpus bez nakrycia głowy, z tą samą fakturą (kapelusz w dłoni — uwagi reżysera 23.11 w ujęciach 104 i 119)."""
        if getattr(self, "_bez", None) is None:
            self._bez = Sprite(_korpus_img(dict(self.s, kapelusz=None), seed_spec=self.s), f"lalka-bez-{self.key}", rim=2, clean=False,
                               crop=False)
        return self._bez

    @property
    def kapelusz(self):
        """Samo nakrycie głowy (te same części i ziarno co w korpusie): (wycinek, środek w pikselach arkusza) albo None
        (bez nakrycia albo welon, który się nie zdejmuje)."""
        if getattr(self, "_kap", None) is None:
            self._kap = False
            if self.s.get("kapelusz") and self.s["kapelusz"] != "welon":
                L = self.s["nogi"]
                parts = []
                _kapelusz(self.s, parts)
                im = stack(FIG_W, FIG_H + L, parts, seed=sum(map(ord, str(sorted(self.s.items())))) % 997)
                if self.s["szer"] != 1.0:
                    im = im.resize((round(FIG_W * self.s["szer"]), FIG_H + L), Image.LANCZOS)
                bb = im.getchannel("A").point(lambda v: 255 if v > 30 else 0).getbbox()
                if bb:
                    spr = Sprite(im.crop(bb), f"kapelusz-{self.key}", rim=2, clean=False, crop=False)
                    self._kap = (spr, ((bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2))
        return self._kap or None

    @property
    def siedzi(self):
        """Korpus bez nóg (ucięty tuż pod biodrami): pasażer w aucie, lalka za stołem — nogi nie wystają spod karoserii."""
        if self._siedzi is None:
            im = _korpus_img(self.s).copy()
            a = im.getchannel("A")
            a.paste(0, (0, BIODRO + 10, im.size[0], im.size[1]))
            im.putalpha(a)
            self._siedzi = Sprite(im, f"lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
        return self._siedzi

    @property
    def nogi(self):
        """Same nogi (od bioder w dół) na arkuszu korpusu: siedząca lalka zwiesza je z siedziska do podłogi (uklad.lalka,
        nogi=y podłogi). Bez nich korpus siedzący na łóżku, ławce albo kamieniu wyglądał jak ucięty (reżyser 28.11: „w 51
        oni nie mają nóg, tak ma być?”)."""
        if getattr(self, "_nogi", None) is None:
            im = _korpus_img(self.s).copy()
            a = im.getchannel("A")
            a.paste(0, (0, 0, im.size[0], BIODRO - 6))
            im.putalpha(a)
            self._nogi = Sprite(im, f"lalka-nogi-{self.key}", rim=2, clean=False, crop=False)
        return self._nogi


@lru_cache(None)
def figura(key):
    return Figura(key)


# ---------- rama teatru oklejona gazetami ----------

NAGLOWKI = ["BARROW GANG ESCAPES", "OUTLAW GIRL WITH CIGAR", "BANK ROBBED", "POLICE HUNT COUPLE", "EXTRA!", "REWARD $1000",
            "FIVE STATES SEARCH", "GUN MOLL", "BONNIE AND CLYDE SEEN", "FUGITIVES IN FORD", "WANTED", "DEPRESSION DEEPENS"]
TYTULY_GAZET = ["THE DALLAS DISPATCH", "JOPLIN GLOBE", "TEXAS HERALD", "DAILY STAR", "THE EVENING NEWS", "TULSA TRIBUNE"]


def _buzia_bonnie(d, cx, cy, r):
    """Duża śmiejąca się buzia Bonnie na stronie gazety (marker reżysera 23.11, ujęcie „gazety_zle”): blond loki, czerwony beret,
    oczy zmrużone ze śmiechu, szeroko otwarte usta."""
    d.ellipse([cx - r * 1.08, cy - r * 1.02, cx + r * 1.08, cy + r * 0.7], fill=(222, 186, 96, 255))  # włosy
    d.ellipse([cx - r * 0.82, cy - r * 0.8, cx + r * 0.82, cy + r * 0.86], fill=(238, 204, 176, 255))  # twarz
    d.ellipse([cx - r * 1.05, cy - r * 1.32, cx + r * 0.55, cy - r * 0.62], fill=(184, 40, 38, 255))  # beret
    for sx in (-1, 1):  # oczy zmrużone (łuki)
        d.arc([cx + sx * r * 0.42 - r * 0.2, cy - r * 0.28, cx + sx * r * 0.42 + r * 0.2, cy - r * 0.02], 200, 340, fill=(40, 30, 26, 255),
              width=max(2, int(r * 0.07)))
    d.chord([cx - r * 0.48, cy + r * 0.0, cx + r * 0.48, cy + r * 0.66], 0, 180, fill=(70, 20, 20, 255))  # usta
    d.chord([cx - r * 0.26, cy + r * 0.34, cx + r * 0.26, cy + r * 0.64], 180, 360, fill=(200, 70, 70, 255))  # język
    d.rectangle([cx - r * 0.36, cy + r * 0.02, cx + r * 0.36, cy + r * 0.1], fill=(250, 248, 240, 255))  # zęby


def _gazeta_img(w, h, naglowek, tytul, seed=0, zdjecie=True, kolor=GAZETA, buzia=False):
    """Strona gazety: papier gazetowy, winieta, nagłówek, zdjęcie (szara plama z sylwetkami), szpalty kresek."""
    r = random.Random(seed)
    parts = [(poly([(0, 0), (w, 0), (w, h), (0, h)]), kolor, dict(kind="gladki", edge=3, contrast=1.1, rough=1.0))]
    im = stack(w, h, parts, seed=seed)
    d = ImageDraw.Draw(im)
    from PIL import ImageFont
    f1 = ImageFont.truetype(FONT_PL, max(10, int(h * 0.06)), index=PL_IDX)
    f2 = ImageFont.truetype(FONT_PL, max(12, int(h * 0.10)), index=PL_IDX)
    d.text((w / 2, h * 0.07), tytul, font=f1, fill=FARBA + (240,), anchor="mm")
    d.line([(w * 0.05, h * 0.12), (w * 0.95, h * 0.12)], fill=FARBA + (220,), width=max(1, int(h * 0.006)))
    # nagłówek w jednym albo dwóch rzędach
    slowa, rzedy, rz = naglowek.split(), [], ""
    for s_ in slowa:
        if f2.getlength((rz + " " + s_).strip()) > w * 0.9 and rz:
            rzedy.append(rz)
            rz = s_
        else:
            rz = (rz + " " + s_).strip()
    rzedy.append(rz)
    y = h * 0.2
    for rz in rzedy[:2]:
        d.text((w / 2, y), rz, font=f2, fill=FARBA + (250,), anchor="mm")
        y += h * 0.11
    top = y - h * 0.02
    if buzia:
        r_ = min(w * 0.3, (h * 0.94 - top) * 0.42)
        _buzia_bonnie(d, w / 2, top + (h * 0.94 - top) * 0.52, r_)
        return im
    if zdjecie:
        x0, x1 = w * 0.08, w * 0.56
        y0, y1 = top, top + h * 0.36
        d.rectangle([x0, y0, x1, y1], fill=(120, 116, 110, 255))
        d.ellipse([x0 + (x1 - x0) * 0.32, y0 + (y1 - y0) * 0.16, x0 + (x1 - x0) * 0.46, y0 + (y1 - y0) * 0.4], fill=(70, 66, 62, 255))
        d.polygon([(x0 + (x1 - x0) * 0.26, y1), (x0 + (x1 - x0) * 0.3, y0 + (y1 - y0) * 0.42),
                   (x0 + (x1 - x0) * 0.48, y0 + (y1 - y0) * 0.42), (x0 + (x1 - x0) * 0.52, y1)], fill=(60, 56, 52, 255))
        d.rectangle([x0 + (x1 - x0) * 0.58, y0 + (y1 - y0) * 0.55, x0 + (x1 - x0) * 0.95, y1], fill=(84, 80, 76, 255))
        for k in range(int((y1 - top) / max(4, h * 0.03))):
            yy = top + k * h * 0.03 + 2
            d.line([(w * 0.6, yy), (w * (0.92 - 0.1 * r.random()), yy)], fill=(110, 104, 96, 200), width=max(1, int(h * 0.008)))
        top = y1 + h * 0.03
    while top < h * 0.94:
        for col in range(3):
            xa = w * (0.06 + col * 0.31)
            d.line([(xa, top), (xa + w * (0.26 - 0.06 * r.random()), top)], fill=(110, 104, 96, 200), width=max(1, int(h * 0.008)))
        top += h * 0.03
    return im


@lru_cache(None)
def gazeta(naglowek="EXTRA!", seed=0, w=360, h=480, zdjecie=True, tytul=None, buzia=False):
    tytul = tytul or TYTULY_GAZET[seed % len(TYTULY_GAZET)]
    return Sprite(_gazeta_img(w, h, naglowek, tytul, seed, zdjecie, buzia=buzia), f"gazeta-{naglowek}-{seed}{'-buzia' if buzia else ''}",
                  rim=2, clean=False)


@lru_cache(None)
def theatre():
    """Rama teatru (plan 1,0): ciemna widownia, rama oklejona pierwszymi stronami gazet z lat 30., u góry szyld art déco
    z tytułem. Otwór sceny to dokładnie kadr wzorcowy 0..1280 × 0..720; układ arkusza: początek w (-760, -470)."""
    ox, oy, w, h = 760, 470, 2800, 1700
    R = lambda x0, y0, x1, y1: poly([(x0 + ox, y0 + oy), (x1 + ox, y0 + oy), (x1 + ox, y1 + oy), (x0 + ox, y1 + oy)])
    dark, wood, bordo = (18, 14, 13), (60, 34, 26), (110, 30, 34)
    im = piece(w, h, poly([(0, 0), (w, 0), (w, h), (0, h)]), dark, "gladki", rough=0, contrast=0.8)
    im = glue(im, piece(w, h, R(-330, -330, 1610, 900), bordo, "gnieciony", seed=2, contrast=0.9), shadow=0.8, off=(10, 14), soft=14)
    # gazety naklejane na ramę: na słupach, na górnej belce i na podeście
    r = random.Random(7)
    miejsca = ([(x, y) for x in (-250, -110) for y in range(-240, 820, 170)] + [(x, y) for x in (1390, 1530) for y in range(-240, 820, 170)]
               + [(x, -250) for x in range(-40, 1330, 150)] + [(x, -120) for x in range(20, 1300, 210)])
    for n, (x, y) in enumerate(miejsca):
        gw, gh = 180, 240
        g = _gazeta_img(gw, gh, NAGLOWKI[n % len(NAGLOWKI)], TYTULY_GAZET[n % len(TYTULY_GAZET)], seed=n, zdjecie=n % 3 != 1)
        g = g.rotate(r.uniform(-7, 7), resample=Image.BICUBIC, expand=True)
        warstwa = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        warstwa.alpha_composite(g, (int(x + ox - g.width / 2), int(y + oy - g.height / 2)))
        im = glue(im, warstwa, shadow=0.5, off=(4, 6), soft=4)
    # złota listwa wokół otworu i stopnie art déco nad nim
    for shape in (R(-28, -28, 1308, -12), R(-28, 732, 1308, 748), R(-28, -28, -12, 748), R(1292, -28, 1308, 748)):
        im = glue(im, piece(w, h, shape, GOLD, "gnieciony", seed=40, contrast=0.9), shadow=0.5)
    # szyld z tytułem: czarna tablica ze złotymi stopniami i promieniami
    # tablica szersza od napisu (przegląd 19.11: „THE” i „PAPER” wystawały poza czarną tablicę)
    stopnie = [(170, -150, 1110, -40), (330, -190, 950, -150), (420, -224, 860, -190)]
    for i, (x0, y0, x1, y1) in enumerate(stopnie):
        im = glue(im, piece(w, h, R(x0, y0, x1, y1), (24, 22, 24), "gladki", seed=50 + i, contrast=1.3), shadow=0.8, off=(6, 8), soft=8)
        for shape in (R(x0, y0, x1, y0 + 6), R(x0, y1 - 6, x1, y1)):
            im = glue(im, piece(w, h, shape, GOLD, "gnieciony", seed=55 + i, contrast=0.9), shadow=0.3)
    for k in range(9):
        a = math.radians(200 + k * 17.5)
        cx, cy = 640 + ox, -205 + oy
        pts = [(cx + 30 * math.cos(a - 0.05), cy + 30 * math.sin(a - 0.05)), (cx + 95 * math.cos(a), cy + 95 * math.sin(a)),
               (cx + 30 * math.cos(a + 0.05), cy + 30 * math.sin(a + 0.05))]
        im = glue(im, piece(w, h, poly(pts), GOLD, "gnieciony", seed=60 + k), shadow=0.3)
    title = glyphs("THE OUTLAWS MADE OF PAPER", 52, FONT_PL, PL_IDX, (640 + ox, -100 + oy), "mm")
    im = glue(im, piece(w, h, title, (236, 198, 110), "gladki", rough=0.6, contrast=1.2), shadow=0.7, off=(2, 3), soft=1.5)
    # glyphs ze spacing stawia każdą literę od punktu startu, więc środek liczymy sami (wcześniej napis zaczynał się
    # na środku i wystawał za tablicę z prawej)
    from PIL import ImageFont
    f = ImageFont.truetype(FONT_PL, 24, index=PL_IDX)
    szer = sum(f.getlength(ch) for ch in "BONNIE AND CLYDE") + 6 * 15
    sub = glyphs("BONNIE AND CLYDE", 24, FONT_PL, PL_IDX, (640 - szer / 2 + ox, -170 + oy), "lm", spacing=6)
    im = glue(im, piece(w, h, sub, (214, 176, 100), "gladki", rough=0.5, contrast=1.2), shadow=0.6, off=(1, 2), soft=1)
    # rampa ze światłami u dołu
    im = glue(im, piece(w, h, R(-200, 760, 1480, 820), wood, "gnieciony", seed=70, contrast=0.9), shadow=0.6)
    for x in range(-120, 1420, 110):
        im = glue(im, piece(w, h, ell(x + ox, 770 + oy, 16, 9), (250, 226, 160), "gladki", seed=71), shadow=0.3)
    a = np.asarray(im.getchannel("A")).copy()
    a[oy:oy + H, ox:ox + W] = 0  # otwór sceny
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "teatr-gazety", rim=0, clean=False, pad=0)


def theatre_put(st, light=1.0):
    spr = theatre()
    st.put(spr, -760, -470, P.rama, w=2800, anchor=(0.0, 0.0), shadow=(0, 10, 18, 0.55), blur=0, tint=(light, light, light))


# ---------- preria i drogi (Teksas, Oklahoma, Kansas lat 30.) ----------

from zestaw import _sheet  # noqa: E402


@lru_cache(None)
def niebo_sp(noc=False):
    """Papier nieba prerii: wysoki, jasny przy horyzoncie (w nocy granatowy)."""
    w, h = 2080, 1280
    lum = texture("gladki", w, h, 13)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    if noc:
        top, mid = np.array([40, 46, 78], np.float32), np.array([86, 92, 120], np.float32)
    else:
        top, mid = np.array([150, 186, 210], np.float32), np.array([246, 232, 196], np.float32)
    k = np.clip(1 - np.abs(yy - 0.56) / 0.56, 0, 1) ** 1.3
    rgb = (top + (mid - top) * k)[:, None, :].reshape(h, 1, 3) / 255.0 * lum[..., None]
    out = np.dstack([np.clip(rgb, 0, 1), np.ones((h, w), np.float32)])
    return Sprite(Image.fromarray((out * 255).astype(np.uint8), "RGBA"), "niebo-prerii" + ("-noc" if noc else ""), rim=0, clean=False,
                  pad=0)


PRERIA = {  # pasmo: (wysokość arkusza, linia grzbietu, falowanie, barwa)
    "dal": (300, 70, 10, (190, 170, 120)), "mesa": (360, 120, 6, (176, 132, 104)), "trawa1": (320, 60, 14, (210, 178, 104)),
    "trawa2": (320, 52, 16, (196, 160, 86)), "trawa3": (340, 50, 18, (180, 146, 76)), "zielen": (320, 56, 16, (122, 140, 84)),
    "zielen2": (330, 50, 18, (98, 122, 70)), "bloto": (300, 40, 10, (120, 98, 76)), "pole": (300, 40, 8, (150, 126, 90)),
}


@lru_cache(None)
def pasmo(which, seed=0):
    h, base, amp, col = PRERIA[which]
    im = _sheet(2000, h, 600 + seed + len(which) * 7, base, amp, col, edge=4)
    if which.startswith("trawa") or which.startswith("zielen"):
        d = ImageDraw.Draw(im)
        r = random.Random(seed + 3)
        for _ in range(420):  # kępki trawy: krótkie pociągnięcia
            x = r.uniform(0, 2000)
            y = r.uniform(base + 10, h - 6)
            c = _shade(col, r.uniform(0.7, 1.15))
            d.line([(x, y), (x + r.uniform(-5, 5), y - r.uniform(8, 18))], fill=c + (170,), width=2)
    if which == "mesa":  # stoliwa: płaskie szczyty na horyzoncie
        im = _mesy(seed)
    return Sprite(im, f"pasmo-{which}-{seed}", rim=2, clean=False, pad=0)


def _mesy(seed):
    w, h = 2000, 360
    r = random.Random(seed + 41)
    pts, x = [(0, 300)], 0
    while x < w:
        dl = r.uniform(120, 300)
        top = r.uniform(120, 220)
        pts += [(x + 20, 300), (x + 50, top), (x + dl - 50, top + r.uniform(-6, 6)), (x + dl - 20, 300)]
        x += dl + r.uniform(40, 160)
    pts += [(w, 300), (w, h), (0, h)]
    m = rough_mask(lambda d, s: d.polygon([(a * s, b * s) for a, b in pts], fill=255), w, h, rough=2.2, seed=seed)
    return paper(m, (186, 140, 112), "gnieciony", seed, edge=4, shade=0.2)


@lru_cache(None)
def droga(v=0, kolor=(186, 158, 116)):
    """Polna droga biegnąca w poprzek sceny: pas ziemi z koleinami (auta jadą lewo–prawo)."""
    w, h = 2200, 120
    parts = [(poly([(0, 10), (w, 4), (w, h - 4), (0, h)]), kolor, dict(edge=3, shade=0.2))]
    im = stack(w, h, parts, seed=80 + v)
    d = ImageDraw.Draw(im)
    for yy, c in ((40, 0.78), (82, 0.74)):
        pts = [(x, yy + 3 * math.sin(x / 90.0 + v)) for x in range(0, w + 20, 20)]
        d.line(pts, fill=_shade(kolor, c) + (200,), width=6)
    r = random.Random(v)
    for _ in range(140):
        x, y = r.uniform(0, w), r.uniform(14, h - 10)
        d.ellipse([x - 2, y - 1.5, x + 2, y + 1.5], fill=_shade(kolor, 0.7) + (160,))
    return Sprite(im, f"droga-{v}", rim=2, clean=False, pad=0)


@lru_cache(None)
def slup():
    """Słup telegraficzny z poprzeczką i izolatorami."""
    w, h = 120, 600
    parts = [(rect(52, 20, 68, 600), (92, 68, 50)), (rect(10, 40, 110, 54), (92, 68, 50)), (rect(22, 84, 98, 96), (92, 68, 50))]
    for x in (18, 46, 74, 102):
        parts.append((ell(x, 36, 5, 7), (120, 150, 140)))
    return Sprite(stack(w, h, parts, seed=91), "slup", rim=2, clean=False)


@lru_cache(None)
def wiatrak(czesc="wieza"):
    """Wiatrak z prerii: kratownica (wieza) i koło z łopatkami (kolo, obraca się)."""
    if czesc == "wieza":
        w, h = 260, 620
        parts = [(_band((70, 600), (118, 40), 10), (110, 104, 100)), (_band((190, 600), (142, 40), 10), (110, 104, 100))]
        for k in range(1, 7):
            y = 600 - k * 88
            parts.append((_band((70 + 48 * k / 7, y), (190 - 48 * k / 7, y - 60), 6), (120, 114, 110)))
            parts.append((_band((190 - 48 * k / 7, y), (70 + 48 * k / 7, y - 60), 6), (120, 114, 110)))
        parts += [(rect(110, 20, 150, 50), (90, 84, 80)), (poly([(150, 26), (240, 18), (240, 46), (150, 40)]), (150, 50, 44))]
        return Sprite(stack(w, h, parts, seed=92), "wiatrak-wieza", rim=2, clean=False)
    w = h = 300
    parts = [(ell(150, 150, 20, 20), (90, 84, 80))]
    for k in range(16):
        a = math.radians(k * 22.5)
        parts.append((poly([(150 + 26 * math.cos(a - 0.06), 150 + 26 * math.sin(a - 0.06)),
                            (150 + 146 * math.cos(a - 0.1), 150 + 146 * math.sin(a - 0.1)),
                            (150 + 146 * math.cos(a + 0.1), 150 + 146 * math.sin(a + 0.1)),
                            (150 + 26 * math.cos(a + 0.06), 150 + 26 * math.sin(a + 0.06))]), (196, 192, 184)))
    return Sprite(stack(w, h, parts, seed=93), "wiatrak-kolo", rim=2, clean=False)


@lru_cache(None)
def plot(v=0, drut=True):
    """Płot z drewnianych słupków i drutu kolczastego."""
    w, h = 1400, 160
    parts = []
    for x in range(20, w, 140):
        parts.append((poly([(x - 7, 150), (x + 7, 150), (x + 6, 20), (x - 6, 26)]), (110, 86, 62)))
    im = stack(w, h, parts, seed=94 + v)
    if drut:
        d = ImageDraw.Draw(im)
        for yy in (44, 82, 120):
            d.line([(0, yy), (w, yy + 4)], fill=(70, 66, 62, 230), width=2)
            for x in range(10, w, 36):
                d.line([(x - 4, yy - 4), (x + 4, yy + 6)], fill=(70, 66, 62, 230), width=2)
    return Sprite(im, f"plot-{v}", rim=2, clean=False)


@lru_cache(None)
def tablica(txt, kolor=(236, 226, 196), farba=(40, 34, 30), w=None, h=110, slupek=True):
    """Tablica przy drodze na słupku (DETOUR, STATE LINE, WELLINGTON 2 MI)."""
    from PIL import ImageFont
    f = ImageFont.truetype(FONT_PL, 64, index=PL_IDX)
    tw = int(f.getlength(txt) / 2) + 50
    w = w or tw
    H_ = h + (260 if slupek else 0)
    parts = []
    if slupek:
        parts.append((rect(w / 2 - 10, h - 10, w / 2 + 10, H_), (100, 78, 56)))
    parts += [(rect(4, 4, w - 4, h - 4), kolor, dict(kind="gladki", edge=3, contrast=1.2)),
              (glyphs(txt, 32, FONT_PL, PL_IDX, (w / 2, h / 2 + 2), "mm"), farba, dict(kind="gladki", rough=0.5))]
    return Sprite(stack(int(w), int(H_), parts, seed=len(txt)), f"tablica-{txt}", rim=2, clean=False)


# ---------- miasteczko: fasady z szyldami ----------

FASADY = {  # rodzaj: (szerokość, wysokość, ściana, szyld, napis, markiza)
    "stacja": (520, 380, (226, 220, 200), (180, 40, 36), "GAS · OIL", None),
    "sklep": (460, 420, (176, 92, 70), (40, 50, 70), "HARDWARE", (90, 120, 80)),
    "kawiarnia": (440, 400, (220, 196, 150), (120, 40, 34), "CAFE", (180, 60, 50)),
    "bank": (480, 460, (196, 186, 170), (40, 40, 44), "BANK", None),
    "kiosk": (300, 330, (110, 80, 56), (200, 170, 90), "NEWS", (40, 80, 60)),
    "garaz": (560, 520, (190, 120, 90), (60, 50, 44), "GARAGE", None),
    "drukarnia": (520, 480, (150, 90, 70), (30, 30, 34), "JOPLIN GLOBE", None),
    "motel": (420, 320, (236, 226, 204), (40, 90, 120), "MOTEL", None),
    "areszt": (480, 440, (170, 160, 150), (50, 50, 54), "COUNTY JAIL", None),
    "zaklad": (460, 420, (220, 214, 200), (30, 30, 32), "FUNERAL HOME", None),
    "meble": (460, 420, (180, 150, 110), (80, 50, 34), "FURNITURE", (130, 60, 50)),
    "apteka": (420, 420, (200, 210, 196), (40, 70, 60), "DRUGS · SODA", (60, 100, 90)),
    "dom": (420, 380, (210, 200, 180), None, "", None),
    "dworzec": (620, 440, (176, 150, 120), (40, 60, 50), "MIDDLETOWN · OHIO", (110, 70, 50)),
    "szkola": (560, 440, (190, 110, 90), (60, 60, 60), "CEMENT CITY SCHOOL", None),
    "wiezienie": (900, 480, (186, 170, 150), (50, 50, 54), "STATE PENITENTIARY · HUNTSVILLE", None),
}


def _okno_parts(x0, y0, x1, y1, rama=(236, 232, 220), szyba=(110, 140, 156), szczeble=True):
    parts = [(rect(x0, y0, x1, y1), rama), (rect(x0 + 8, y0 + 8, x1 - 8, y1 - 8), szyba, dict(kind="gladki", contrast=0.5))]
    if szczeble:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        parts += [(rect(mx - 3, y0 + 8, mx + 3, y1 - 8), rama), (rect(x0 + 8, my - 3, x1 - 8, my + 3), rama)]
    return parts


@lru_cache(None)
def fasada(rodzaj, v=0, swiatlo=False):
    """Fasada budynku z miasteczka z lat 30.: ściana, gzyms, okna, drzwi, szyld z napisem, markiza w pasy."""
    w, h, sc, szyld, napis, mark = FASADY[rodzaj]
    r = random.Random(v * 7 + len(rodzaj))
    szyba = (250, 220, 150) if swiatlo else (110, 140, 156)
    parts = [(rect(6, 60, w - 6, h), sc, dict(edge=3, shade=0.15)),
             (rect(0, 40, w, 74), _shade(sc, 0.75)),  # gzyms
             (rect(20, 20, w - 20, 46), _shade(sc, 0.85))]
    if rodzaj == "dom":
        parts = [(rect(20, 150, w - 20, h), sc, dict(edge=3, shade=0.15)),
                 (poly([(0, 160), (w / 2, 30), (w, 160)]), (110, 70, 56), dict(edge=2)),
                 (rect(w / 2 - 40, 250, w / 2 + 40, h), (120, 84, 60))]
        parts += _okno_parts(50, 210, 140, 300, szyba=szyba) + _okno_parts(w - 140, 210, w - 50, 300, szyba=szyba)
        parts.append((rect(0, h - 16, w, h), (110, 92, 70)))
    elif rodzaj == "stacja":
        parts += [(rect(40, 150, 300, h), (240, 236, 222), dict(edge=2)), (rect(300, 190, w - 20, h), (210, 204, 186))]
        parts += _okno_parts(70, 190, 190, 290, szyba=szyba)
        parts += [(rect(210, 220, 280, h), (130, 90, 60))]
        for x in (360, 440):  # dystrybutory
            parts += [(rect(x - 22, 250, x + 22, h - 10), (200, 40, 36)), (ell(x, 240, 20, 20), (250, 240, 220))]
    else:
        parts += _okno_parts(40, 170, w / 2 - 50, 320, szyba=szyba) + _okno_parts(w / 2 + 50, 170, w - 40, 320, szyba=szyba)
        parts += [(rect(w / 2 - 36, 200, w / 2 + 36, h), (110, 76, 52)), (rect(w / 2 - 28, 214, w / 2 + 28, 290), szyba)]
        if rodzaj == "garaz":
            parts += [(rect(40, 340, w - 40, h), (120, 100, 80)), (rect(50, 350, w - 50, h), (96, 80, 66))]
            for x in range(70, w - 50, 60):
                parts.append((rect(x, 350, x + 4, h), (80, 66, 54)))
            parts += [(rect(w - 70, 120, w - 50, h), (90, 70, 56))]  # schody na piętro
        if rodzaj == "bank":
            for x in (30, w - 60):
                parts.append((rect(x, 80, x + 30, h), (220, 214, 204)))
        if rodzaj == "areszt":
            for x in range(60, w - 40, 26):
                parts.append((rect(x, 170, x + 5, 320), (50, 50, 54)))
    if mark:
        for k in range(0, w - 40, 40):
            parts.append((poly([(20 + k, 150), (60 + k, 150), (64 + k, 196), (24 + k, 196)]), mark if (k // 40) % 2 == 0 else (240, 232, 214)))
    im = stack(w, h, parts, seed=100 + v + len(rodzaj))
    if szyld and napis:
        from PIL import ImageFont
        f = ImageFont.truetype(FONT_PL, 40, index=PL_IDX)
        tw = min(w - 40, int(f.getlength(napis)) + 40)
        sz = stack(tw, 64, [(rect(2, 2, tw - 2, 62), szyld, dict(edge=2)),
                            (glyphs(napis, 34, FONT_PL, PL_IDX, (tw / 2, 33), "mm"), (240, 226, 190), dict(kind="gladki", rough=0.5))],
                   seed=110 + v)
        im = glue(im, Image.new("RGBA", im.size, (0, 0, 0, 0)).__class__.paste(im, im, (0, 0)) if False else im, shadow=0)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        lay.alpha_composite(sz, (int(w / 2 - tw / 2), 82 if rodzaj != "stacja" else 90))
        im = glue(im, lay, shadow=0.5)
    return Sprite(im, f"fasada-{rodzaj}-{v}-{swiatlo}", rim=2, clean=False)


@lru_cache(None)
def chodnik():
    w, h = 2200, 90
    parts = [(rect(0, 0, w, 24), (170, 164, 152)), (rect(0, 24, w, h), (140, 128, 112))]
    im = stack(w, h, parts, seed=121)
    d = ImageDraw.Draw(im)
    for x in range(0, w, 110):
        d.line([(x, 0), (x, 24)], fill=(120, 114, 104, 200), width=2)
    return Sprite(im, "chodnik", rim=1, clean=False, pad=0)


@lru_cache(None)
def latarnia():
    w, h = 120, 560
    parts = [(rect(54, 60, 66, 560), (40, 40, 44)), (rect(40, 540, 80, 560), (40, 40, 44)), (poly([(30, 70), (90, 70), (76, 20), (44, 20)]), (40, 40, 44)),
             (rect(44, 30, 76, 66), (250, 230, 170))]
    return Sprite(stack(w, h, parts, seed=122), "latarnia", rim=2, clean=False)


# ---------- wnętrza ----------

TAPETY = {"kwiaty": ((206, 186, 150), (170, 110, 90)), "paski": ((196, 200, 170), (160, 170, 136)), "deski": ((150, 116, 82), (124, 94, 66)),
          "cegla": ((150, 86, 64), (120, 66, 50)), "tynk": ((200, 196, 184), (180, 176, 164)), "czerwien": ((90, 30, 30), (60, 20, 20)),
          "zielen": ((120, 140, 110), (96, 116, 90))}


@lru_cache(None)
def sciana(wzor="kwiaty", v=0):
    """Ściana wnętrza (2200 × 820) z tapetą albo deskami, listwą u dołu."""
    w, h = 2200, 820
    base, akc = TAPETY[wzor]
    im = stack(w, h, [(rect(0, 0, w, h), base, dict(edge=0, shade=0.12, contrast=0.8))], seed=130 + v)
    d = ImageDraw.Draw(im)
    r = random.Random(v)
    if wzor in ("paski",):
        for x in range(0, w, 60):
            d.rectangle([x, 0, x + 18, h], fill=akc + (120,))
    elif wzor == "kwiaty":
        for y in range(30, h, 90):
            for x in range((y // 90) % 2 * 45, w, 90):
                for a in range(0, 360, 72):
                    cx, cy = x + 8 * math.cos(math.radians(a)), y + 8 * math.sin(math.radians(a))
                    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=akc + (130,))
    elif wzor in ("deski",):
        for x in range(0, w, 70):
            d.line([(x, 0), (x, h)], fill=akc + (200,), width=4)
    elif wzor == "cegla":
        for y in range(0, h, 40):
            for x in range((y // 40) % 2 * 45, w, 90):
                d.rectangle([x, y, x + 84, y + 34], outline=akc + (200,), width=3)
    d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.6) + (255,))
    return Sprite(im, f"sciana-{wzor}-{v}", rim=0, clean=False, pad=0)


@lru_cache(None)
def podloga(kolor=(130, 96, 66)):
    w, h = 2200, 200
    im = stack(w, h, [(rect(0, 0, w, h), kolor, dict(shade=0.25))], seed=140)
    d = ImageDraw.Draw(im)
    for y in range(0, h, 26):
        d.line([(0, y), (w, y)], fill=_shade(kolor, 0.75) + (200,), width=2)
    return Sprite(im, f"podloga-{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def okno(noc=False, kolor_ramy=(236, 230, 214)):
    w, h = 260, 320
    szyba = (40, 50, 80) if noc else (170, 200, 214)
    parts = _okno_parts(0, 0, w, h, rama=kolor_ramy, szyba=szyba)
    parts.append((rect(-10, h - 10, w + 10, h + 4), _shade(kolor_ramy, 0.8)))
    return Sprite(stack(w, h + 6, parts, seed=150 + noc), f"okno-{noc}", rim=2, clean=False)


@lru_cache(None)
def drzwi(kolor=(110, 76, 52), szyba=True):
    w, h = 200, 420
    parts = [(rect(0, 0, w, h), _shade(kolor, 0.8)), (rect(12, 12, w - 12, h), kolor, dict(edge=2))]
    if szyba:
        parts.append((rect(40, 40, w - 40, 170), (170, 196, 206), dict(kind="gladki", contrast=0.5)))
    parts.append((ell(w - 34, 230, 9, 9), GOLD))
    return Sprite(stack(w, h, parts, seed=151), f"drzwi-{kolor}-{szyba}", rim=2, clean=False)


MEBLE = {
    "stol": (360, 200, [(rect(0, 0, 360, 22), (140, 100, 70)), (rect(20, 22, 40, 200), (120, 86, 60)), (rect(320, 22, 340, 200), (120, 86, 60))]),
    "stol_obrus": (360, 200, [(poly([(0, 0), (360, 0), (370, 90), (-10, 90)]), (236, 226, 206)), (rect(20, 22, 40, 200), (120, 86, 60)),
                              (rect(320, 22, 340, 200), (120, 86, 60))]),
    "krzeslo": (120, 260, [(rect(10, 0, 26, 260), (120, 86, 60)), (rect(10, 130, 110, 148), (130, 94, 66)), (rect(96, 140, 110, 260), (120, 86, 60)),
                           (rect(10, 20, 26, 140), (120, 86, 60))]),
    "kuchenka": (260, 300, [(rect(0, 60, 260, 300), (60, 58, 60)), (rect(0, 40, 260, 70), (80, 78, 80)), (rect(180, 0, 210, 50), (60, 58, 60)),
                            (ell(70, 54, 30, 8), (40, 38, 40)), (ell(150, 54, 30, 8), (40, 38, 40))]),
    "biurko": (460, 230, [(rect(0, 0, 460, 30), (110, 76, 52)), (rect(10, 30, 150, 230), (96, 66, 46)), (rect(310, 30, 450, 230), (96, 66, 46)),
                          (rect(30, 60, 130, 90), (120, 84, 58)), (rect(330, 60, 430, 90), (120, 84, 58))]),
    "lada": (700, 220, [(rect(0, 0, 700, 30), (150, 110, 80)), (rect(10, 30, 690, 220), (120, 84, 58))]),
    "lozko": (520, 200, [(rect(0, 60, 520, 160), (236, 230, 214)), (rect(0, 0, 30, 200), (110, 76, 52)), (rect(490, 40, 520, 200), (110, 76, 52))]),
    "szafka": (220, 300, [(rect(0, 0, 220, 300), (130, 94, 66)), (rect(10, 20, 210, 140), (150, 110, 80)), (rect(10, 160, 210, 290), (150, 110, 80))]),
    "kanapa": (520, 220, [(rect(0, 60, 520, 200), (140, 60, 54)), (rect(0, 0, 520, 80), (120, 50, 46)), (rect(0, 40, 50, 210), (120, 50, 46)),
                          (rect(470, 40, 520, 210), (120, 50, 46))]),
    "fotel_bujany": (220, 300, [(rect(20, 0, 40, 220), (110, 76, 52)), (rect(20, 150, 200, 170), (120, 84, 58)), (rect(180, 120, 196, 220), (110, 76, 52)),
                                (lambda d, s: d.arc([-40 * s, 180 * s, 260 * s, 320 * s], 20, 160, fill=255, width=int(12 * s)), (100, 70, 48))]),
}


@lru_cache(None)
def mebel(key):
    w, h, parts = MEBLE[key]
    return Sprite(stack(w + 20, h + 20, [(lambda d, s, f=p[0]: f(d, s), p[1]) + ((p[2],) if len(p) > 2 else ()) for p in parts], seed=160 + len(key)),
                  f"mebel-{key}", rim=2, clean=False)


@lru_cache(None)
def listwa(w=50, h=800, kolor=(96, 70, 48)):
    """Pionowa listwa / słupek ściany działowej."""
    return Sprite(stack(w, h, [(rect(0, 0, w, h), kolor)], seed=777), f"listwa-{w}-{h}", rim=2, clean=False)


@lru_cache(None)
def kraty(w=520, h=640, krok=52):
    parts = [(rect(0, 0, w, 24), (60, 60, 64)), (rect(0, h - 24, w, h), (60, 60, 64))]
    for x in range(10, w, krok):
        parts.append((rect(x, 0, x + 14, h), (70, 70, 74), dict(kind="gladki", contrast=0.7)))
    parts.append((rect(0, h / 2 - 10, w, h / 2 + 10), (60, 60, 64)))
    return Sprite(stack(w, h, parts, seed=170), f"kraty-{w}-{h}-{krok}", rim=2, clean=False)


@lru_cache(None)
def zarowka(kolor=(255, 236, 170)):
    w, h = 80, 300
    parts = [(rect(38, 0, 42, 220), (40, 36, 34)), (rect(30, 210, 50, 236), (80, 76, 70)), (ell(40, 256, 22, 28), kolor, dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=171), f"zarowka-{kolor}", rim=2, clean=False)


# ---------- pojazdy: Ford V8 z 1934 roku, radiowóz, motocykl, ciężarówka, wóz konny ----------

FORDY = {"szary": (120, 126, 132), "czarny": (40, 40, 44), "piaskowy": (184, 166, 128), "granat": (52, 64, 96), "bordo": (110, 40, 44),
         "zielony": (70, 96, 80)}
KOLO_FORDA = [(232, 292), (692, 292)]  # środki kół na arkuszu Forda (900 × 360)
KOLO_R = 64


@lru_cache(None)
def ford(kolor="szary", napis=None, dziury=0, kurz=False, lustro=False):
    """Ford V8 z 1934 roku z boku (przodem w prawo): błotniki, maska z atrapą, kabina z oknami, stopień; koła osobno (kolo)."""
    c = FORDY.get(kolor, kolor) if isinstance(kolor, str) else kolor
    w, h = 900, 360
    dark, light = _shade(c, 0.72), _shade(c, 1.15)
    parts = [
        (poly([(70, 250), (120, 160), (250, 92), (300, 70), (560, 70), (600, 150), (800, 168), (850, 200), (858, 270), (70, 276)]), c,
         dict(edge=2, shade=0.18)),
        (poly([(60, 286), (100, 210), (232, 196), (330, 228), (330, 276)]), dark, dict(edge=2)),  # tylny błotnik
        (poly([(560, 276), (600, 214), (692, 196), (800, 214), (870, 270), (870, 290), (560, 290)]), dark, dict(edge=2)),  # przedni
        (rect(300, 272, 600, 288), (40, 38, 38)),  # stopień
        (poly([(310, 88), (420, 88), (420, 160), (300, 160)]), (150, 180, 196), dict(kind="gladki", contrast=0.5)),
        (poly([(434, 88), (548, 88), (582, 160), (434, 160)]), (150, 180, 196), dict(kind="gladki", contrast=0.5)),
        (poly([(140, 160), (250, 102), (296, 92), (292, 160)]), (150, 180, 196), dict(kind="gladki", contrast=0.5)),
        (poly([(820, 176), (856, 190), (862, 262), (826, 266)]), (196, 196, 190)),  # atrapa
        (ell(796, 180, 22, 20), (236, 232, 200)), (ell(796, 180, 14, 12), (250, 246, 220)),  # reflektor
        (rect(588, 168, 816, 176), light),  # listwa maski
        (poly([(830, 276), (890, 276), (890, 292), (830, 292)]), (196, 196, 190)),  # zderzak
        (poly([(30, 270), (90, 270), (90, 286), (30, 286)]), (196, 196, 190)),
    ]
    im = stack(w, h, parts, seed=200 + len(str(c)))
    # szyby są otworami: pasażerowie stoją za autem i widać ich przez okna; szkło kładzie się na wierzch (ford_szyby)
    dziury_okien = Image.new("L", (w, h), 0)
    dd = ImageDraw.Draw(dziury_okien)
    for pts in FORD_OKNA:
        dd.polygon(pts, fill=255)
    a_ = np.asarray(im.getchannel("A")).copy()
    a_[np.asarray(dziury_okien) > 0] = 0
    im.putalpha(Image.fromarray(a_))
    d = ImageDraw.Draw(im)
    for x in (300, 426, 590):
        d.line([(x, 80), (x, 268)], fill=_shade(c, 0.6) + (200,), width=3)  # drzwi
    d.ellipse([400, 190, 412, 198], fill=(200, 196, 180, 255))
    if napis:
        from PIL import ImageFont
        f = ImageFont.truetype(FONT_PL, 34, index=PL_IDX)
        if lustro:  # auto jedzie w lewo (sx=-1): napis rysujemy odbity, żeby po odbiciu auta czytał się normalnie
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((362, 220), napis, font=f, fill=(240, 236, 226, 255), anchor="mm")
            lay = lay.transpose(Image.FLIP_LEFT_RIGHT)
            im.alpha_composite(lay, (2 * 362 - im.size[0], 0)) if 2 * 362 - im.size[0] >= 0 else im.alpha_composite(
                lay.crop((im.size[0] - 2 * 362, 0, im.size[0], im.size[1])), (0, 0))
        else:
            d.text((362, 220), napis, font=f, fill=(240, 236, 226, 255), anchor="mm")
    if dziury:
        r = random.Random(dziury)
        a = np.asarray(im.getchannel("A"))
        n = 0
        while n < dziury:
            x, y = r.uniform(80, 840), r.uniform(80, 270)
            if a[int(y), int(x)] > 200:
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(26, 22, 20, 255))
                d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=(220, 214, 200, 160), width=1)
                n += 1
    if kurz:
        # kurz na dole karoserii kładzie się NA wierzch (alpha_composite) i tylko tam, gdzie jest blacha. ImageDraw.rectangle
        # z półprzezroczystym kolorem podmieniał piksele razem z kanałem alfa: dół auta robił się przezroczysty i spod
        # karoserii wystawały nogi pasażerów (reżyser 24.11: „napraw spód auta bo zniknął”, „w kilku nadal nie ma spodów aut”).
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).rectangle([60, 240, 870, 290], fill=(190, 170, 130, 70))
        lay.putalpha(Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(im.getchannel("A")))))
        im.alpha_composite(lay)
    return Sprite(im, f"ford-{c}-{napis}-{dziury}-{kurz}-{lustro}", rim=2, clean=False, crop=False)


FORD_OKNA = [[(310, 88), (420, 88), (420, 160), (300, 160)], [(434, 88), (548, 88), (582, 160), (434, 160)],
             [(140, 160), (250, 102), (296, 92), (292, 160)]]
FORD_GLOWY = [(372, 128), (500, 126)]  # gdzie na arkuszu Forda są głowy pasażerów: tylne siedzenie, kierowca


@lru_cache(None)
def ford_szyby():
    w, h = 900, 360
    parts = [(poly(pts), (190, 214, 226), dict(kind="gladki", contrast=0.4, rough=0.4)) for pts in FORD_OKNA]
    return Sprite(stack(w, h, parts, seed=205), "ford-szyby", rim=0, clean=False, crop=False)


@lru_cache(None)
def kolo(r=KOLO_R, kolpak=(200, 196, 190)):
    w = h = 2 * r + 8
    c = w / 2
    parts = [(ell(c, c, r, r), (30, 28, 28), dict(kind="gladki", contrast=0.6)), (ell(c, c, r * 0.62, r * 0.62), (70, 68, 68)),
             (ell(c, c, r * 0.32, r * 0.32), kolpak)]
    im = stack(int(w), int(h), parts, seed=210)
    d = ImageDraw.Draw(im)
    for k in range(8):
        a = math.radians(k * 45)
        d.line([(c + r * 0.34 * math.cos(a), c + r * 0.34 * math.sin(a)), (c + r * 0.6 * math.cos(a), c + r * 0.6 * math.sin(a))],
               fill=(150, 146, 140, 230), width=3)
    return Sprite(im, f"kolo-{r}-{kolpak}", rim=1, clean=False)


@lru_cache(None)
def motocykl():
    """Motocykl policji drogowej z lat 30. z boku (przodem w prawo); koła osobno: kolo(46)."""
    w, h = 520, 300
    parts = [(_band((120, 230), (250, 150), 16), (40, 40, 44)), (_band((250, 150), (400, 230), 14), (40, 40, 44)),
             (poly([(200, 110), (330, 110), (340, 150), (190, 150)]), (60, 70, 96), dict(edge=2)),  # bak
             (poly([(120, 120), (200, 116), (196, 140), (116, 140)]), (50, 40, 34)),  # siodełko
             (_band((380, 90), (410, 236), 10), (150, 146, 140)), (rect(368, 80, 430, 92), (40, 40, 44)),
             (ell(420, 112, 16, 14), (236, 232, 200)), (poly([(220, 170), (330, 170), (320, 220), (230, 220)]), (90, 90, 96)),
             (poly([(60, 196), (180, 196), (170, 214), (70, 214)]), (60, 70, 96))]
    return Sprite(stack(w, h, parts, seed=220), "motocykl", rim=2, clean=False, crop=False)


MOTO_KOLA = [(120, 236), (404, 236)]


@lru_cache(None)
def ciezarowka():
    """Ford A pickup Ivy'ego Methvina z boku (przodem w prawo); koła osobno (kolo(52))."""
    w, h = 820, 360
    c = (90, 96, 80)
    parts = [(poly([(40, 170), (420, 170), (420, 276), (40, 276)]), (120, 100, 76), dict(edge=2)),  # skrzynia
             (poly([(420, 90), (560, 90), (590, 170), (780, 186), (800, 276), (420, 276)]), c, dict(edge=2, shade=0.18)),
             (poly([(440, 104), (548, 104), (566, 162), (440, 162)]), (150, 180, 196), dict(kind="gladki", contrast=0.5)),
             (poly([(140, 280), (200, 220), (280, 220), (330, 280)]), _shade(c, 0.7)), (poly([(580, 280), (630, 220), (710, 220), (770, 280)]), _shade(c, 0.7)),
             (ell(770, 196, 18, 16), (236, 232, 200)), (rect(780, 190, 806, 270), (180, 176, 170))]
    im = stack(w, h, parts, seed=230)
    d = ImageDraw.Draw(im)
    for x in range(60, 420, 50):
        d.line([(x, 176), (x, 270)], fill=(90, 74, 56, 200), width=3)
    return Sprite(im, "ciezarowka", rim=2, clean=False, crop=False)


CIEZ_KOLA = [(236, 286), (676, 286)]


@lru_cache(None)
def lewarek():
    w, h = 90, 140
    parts = [(rect(10, 120, 80, 140), (60, 58, 56)), (rect(38, 20, 52, 124), (80, 78, 76)), (rect(20, 10, 70, 24), (60, 58, 56)),
             (_band((52, 70), (88, 40), 6), (90, 88, 86))]
    return Sprite(stack(w, h, parts, seed=231), "lewarek", rim=2, clean=False)


@lru_cache(None)
def woz():
    """Wóz konny Barrowów w West Dallas (bez konia — stoi; śpi się pod nim)."""
    w, h = 760, 380
    parts = [(poly([(40, 120), (720, 120), (700, 230), (60, 230)]), (130, 96, 66), dict(edge=2)),
             (poly([(70, 60), (690, 60), (720, 120), (40, 120)]), (220, 206, 176), dict(edge=2, shade=0.2)),  # plandeka
             (_band((720, 200), (760, 260), 10), (110, 80, 56))]
    for cx in (170, 600):
        parts += [(ell(cx, 290, 80, 80), (100, 74, 52)), (ell(cx, 290, 60, 60), (0, 0, 0))]
    im = stack(w, h, parts, seed=240)
    a = np.asarray(im).copy()
    for cx in (170, 600):  # szprychy: dziura w kole i szprychy na wierzchu
        yy, xx = np.ogrid[:h, :w]
        m = (xx - cx) ** 2 + (yy - 290) ** 2 < 58 ** 2
        a[m] = 0
    im = Image.fromarray(a, "RGBA")
    d = ImageDraw.Draw(im)
    for cx in (170, 600):
        for k in range(10):
            ang = math.radians(k * 36)
            d.line([(cx, 290), (cx + 60 * math.cos(ang), 290 + 60 * math.sin(ang))], fill=(100, 74, 52, 255), width=7)
        d.ellipse([cx - 12, 278, cx + 12, 302], fill=(80, 60, 44, 255))
    return Sprite(im, "woz", rim=2, clean=False)


# ---------- rekwizyty ----------

def _tekst(txt, size, xy, kolor=FARBA, anchor="mm"):
    return (glyphs(txt, size, FONT_PL, PL_IDX, xy, anchor), kolor, dict(kind="gladki", rough=0.4))


REKWIZYTY = {
    "aparat": (170, 130, lambda: [(rect(10, 20, 160, 124), (50, 46, 44)), (rect(30, 4, 90, 24), (60, 56, 52)),
                                  (ell(110, 72, 34, 34), (90, 88, 90)), (ell(110, 72, 20, 20), (30, 34, 44)), (rect(20, 30, 50, 46), (150, 146, 140))]),
    "cygaro": (120, 26, lambda: [(rect(4, 6, 104, 20), (110, 70, 44)), (rect(100, 6, 116, 20), (196, 190, 184)), (rect(30, 6, 44, 20), (190, 40, 40))]),
    "rewolwer": (180, 110, lambda: [(rect(70, 20, 176, 40), (60, 60, 64)), (ell(80, 46, 26, 22), (70, 70, 74)),
                                    (poly([(40, 40), (90, 40), (70, 108), (30, 104)]), (110, 76, 52)), (rect(84, 50, 100, 72), (60, 60, 64))]),
    "karabin": (520, 90, lambda: [(rect(160, 30, 516, 46), (60, 60, 64)), (poly([(10, 40), (180, 30), (200, 60), (40, 80)]), (110, 76, 52)),
                                  (rect(230, 44, 300, 70), (60, 60, 64))]),
    "siekiera": (300, 120, lambda: [(rect(10, 52, 260, 68), (150, 110, 70)), (poly([(240, 10), (296, 30), (296, 90), (240, 110), (250, 60)]),
                                                                              (150, 156, 160), dict(kind="gladki"))]),
    "rura": (300, 40, lambda: [(rect(4, 10, 296, 30), (110, 110, 116), dict(kind="gladki"))]),
    "kula": (90, 560, lambda: [(rect(40, 60, 52, 556), (150, 110, 70)), (rect(10, 40, 80, 60), (150, 110, 70)), (rect(30, 300, 62, 314), (150, 110, 70))]),
    "saksofon": (160, 360, lambda: [(_band((60, 20), (70, 260), 26), GOLD), (ell(100, 300, 50, 46), GOLD), (ell(104, 296, 30, 28), (150, 110, 40)),
                                    (rect(54, 0, 66, 30), (40, 40, 40))]),
    "karty": (180, 120, lambda: [(poly([(80, 110), (20 + 40 * k, 10), (50 + 40 * k, 14)]), (244, 240, 230)) for k in range(4)]),
    "butelka": (60, 200, lambda: [(poly([(10, 70), (50, 70), (52, 196), (8, 196)]), (90, 120, 70)), (rect(22, 10, 38, 74), (90, 120, 70)),
                                  (rect(12, 110, 48, 150), (230, 220, 190))]),
    "puszka": (90, 110, lambda: [(rect(6, 10, 84, 106), (180, 60, 50)), (rect(6, 40, 84, 80), (236, 226, 196)), (ell(45, 10, 39, 8), (180, 180, 184))]),
    "kanapka": (140, 70, lambda: [(poly([(4, 40), (136, 30), (130, 50), (8, 60)]), (220, 190, 130)), (poly([(8, 30), (132, 22), (136, 32), (6, 42)]),
                                                                                                     (120, 160, 80)),
                                  (poly([(6, 18), (130, 10), (134, 24), (4, 34)]), (226, 196, 136)), (rect(30, 30, 110, 66), (244, 240, 230))]),
    "list": (200, 260, lambda: [(rect(4, 4, 196, 256), (244, 238, 222), dict(kind="gladki", edge=2))] +
             [(rect(24, 40 + k * 22, 170 - (k % 3) * 20, 46 + k * 22), (90, 80, 90)) for k in range(8)] + [_tekst("Dear Mr. Ford", 16, (100, 22))]),
    "teczka": (360, 260, lambda: [(rect(10, 30, 350, 256), (196, 160, 100), dict(edge=2)), (rect(10, 14, 140, 40), (196, 160, 100)),
                                  (rect(30, 20, 330, 60), (236, 228, 206)), (rect(40, 6, 320, 40), (226, 218, 196)),
                                  _tekst("BARROW · PARKER", 24, (180, 150))]),
    "teczka_otwarta": (620, 300, lambda: [(rect(4, 20, 310, 296), (196, 160, 100), dict(edge=2)), (rect(310, 20, 616, 296), (186, 150, 92), dict(edge=2)),
                                          (rect(30, 40, 290, 280), GAZETA), (rect(330, 40, 590, 280), GAZETA),
                                          _tekst("BARROW", 30, (160, 70)), _tekst("PARKER", 30, (460, 70))]),
    "zabawka": (220, 110, lambda: [(poly([(10, 70), (40, 30), (150, 26), (190, 50), (210, 74), (10, 80)]), (40, 40, 44)),
                                   (ell(50, 86, 20, 20), (20, 20, 20)), (ell(170, 86, 20, 20), (20, 20, 20)), _tekst("POLICE", 18, (100, 60), (240, 236, 220))]),
    "pardon": (280, 360, lambda: [(rect(4, 4, 276, 356), (244, 236, 214), dict(kind="gladki", edge=3)), _tekst("PARDON", 40, (140, 60)),
                                  (ell(200, 290, 44, 44), (170, 40, 36))] + [(rect(30, 110 + k * 26, 250, 116 + k * 26), (90, 80, 80)) for k in range(5)]),
    "plakat": (420, 560, lambda: [(rect(4, 4, 416, 556), (240, 228, 196), dict(kind="gladki", edge=3)), _tekst("WANTED", 64, (210, 66)),
                                  (rect(36, 120, 196, 320), (130, 126, 120)), (rect(224, 120, 384, 320), (130, 126, 120)),
                                  (ell(116, 190, 40, 50), (90, 86, 82)), (ell(304, 190, 40, 50), (90, 86, 82)),
                                  _tekst("BONNIE PARKER", 22, (116, 344)), _tekst("CLYDE BARROW", 22, (304, 344)), _tekst("REWARD", 46, (210, 420)),
                                  _tekst("$ 1000", 52, (210, 490), (150, 40, 36))]),
    "kuweta": (360, 90, lambda: [(poly([(0, 10), (360, 10), (340, 86), (20, 86)]), (230, 226, 216)), (rect(20, 14, 340, 40), (170, 60, 50))]),
    "klisza": (360, 90, lambda: [(rect(0, 10, 360, 80), (40, 34, 30))] + [(rect(20 + k * 84, 22, 84 + k * 84, 68), (120, 96, 70)) for k in range(4)]),
    "banknot": (160, 72, lambda: [(rect(4, 4, 156, 68), (170, 196, 150), dict(kind="gladki", edge=2)), (ell(80, 36, 18, 22), (120, 150, 110)),
                                  _tekst("5", 24, (24, 24), (60, 90, 60))]),
    "dyplom": (220, 160, lambda: [(rect(4, 4, 216, 156), (250, 244, 226), dict(kind="gladki", edge=2)), _tekst("1st PRIZE", 26, (110, 50)),
                                  (ell(110, 110, 26, 26), (196, 60, 60))]),
    "walizka": (240, 180, lambda: [(rect(10, 40, 230, 176), (120, 80, 50), dict(edge=2)), (rect(90, 10, 150, 44), (80, 56, 36)),
                                   (rect(10, 100, 230, 110), (90, 60, 40))]),
    # dzbanek z uchem po lewej (chwyt: ucho, ok. (0.08, 0.45)), dzióbek po prawej u góry (ok. (0.97, 0.38))
    "dzbanek": (150, 150, lambda: [(_kolka([(16, 66), (14, 84), (18, 100)], 12), (190, 190, 196)), (ell(18, 84, 9, 16), (90, 110, 90)),
                                   (poly([(50, 40), (120, 40), (130, 146), (44, 146)]), (210, 210, 214)), (ell(85, 40, 36, 10), (180, 180, 186)),
                                   (poly([(122, 70), (148, 52), (144, 64), (126, 84)]), (210, 210, 214))]),
    "kubek": (80, 80, lambda: [(rect(10, 10, 60, 76), (244, 240, 230)), (ell(64, 40, 12, 16), (244, 240, 230))]),
    "kajdanki": (160, 80, lambda: [(ell(40, 40, 30, 30), (150, 150, 156)), (ell(120, 40, 30, 30), (150, 150, 156)), (rect(64, 34, 96, 46), (150, 150, 156))]),
    "olowek": (220, 26, lambda: [(rect(4, 6, 190, 20), (190, 40, 36)), (poly([(190, 6), (216, 13), (190, 20)]), (230, 200, 160))]),
    # pióro gołębia do pisania (marker reżysera 23.11, ujęcie „poezja”): szare piórko z ciemną końcówką, stosina i stalówka
    "pioro": (260, 70, lambda: [(poly([(40, 38), (92, 16), (170, 8), (236, 14), (256, 30), (238, 46), (164, 60), (92, 56)]), (182, 184, 194)),
                                (poly([(176, 8), (236, 14), (256, 30), (238, 46), (196, 56), (206, 30)]), (104, 106, 122)),
                                (poly([(60, 34), (120, 16), (126, 22), (70, 40)]), (226, 228, 236)),
                                (_band((10, 40), (250, 30), 3), (240, 236, 224)), (poly([(0, 42), (16, 35), (20, 44)]), (40, 36, 34))]),
    # obłok bójki jak w kreskówce (marker reżysera 23.11, ujęcie „drzewo”): papierowy kłąb z kilku kul
    "oblok": (240, 170, lambda: [(ell(120, 92, 112, 72), (214, 208, 198), dict(edge=2)), (ell(70, 70, 60, 54), (236, 232, 224), dict(edge=2)),
                                 (ell(160, 58, 66, 52), (240, 236, 228), dict(edge=2)), (ell(116, 112, 70, 50), (228, 224, 214)),
                                 (ell(190, 110, 46, 40), (232, 228, 220)), (ell(52, 118, 44, 38), (226, 222, 212))]),
    # odznaka strażnika Teksasu na piersi Hamera (marker reżysera 23.11): gwiazda w kole
    "odznaka": (60, 60, lambda: [(ell(30, 30, 28, 28), (206, 172, 82), dict(edge=2)), (ell(30, 30, 21, 21), (176, 142, 60)),
                                 (poly([(30 + 19 * math.cos(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.42),
                                         30 + 19 * math.sin(-math.pi / 2 + k * math.pi / 5) * (1 if k % 2 == 0 else 0.42)) for k in range(10)]),
                                  (232, 204, 120))]),
    # złamany ołówek (marker reżysera 23.11, ujęcie „podkreslenie”: „trzask i niech ten grafit gdzieś poleci, kredka się łamie”)
    "olowek_zlamany": (190, 26, lambda: [(rect(4, 6, 176, 20), (190, 40, 36)), (poly([(176, 6), (186, 9), (180, 12), (188, 16), (176, 20)]),
                                                                                (230, 200, 160))]),
    "olowek_czubek": (46, 26, lambda: [(poly([(2, 6), (8, 9), (3, 12), (9, 16), (2, 20), (30, 13)]), (230, 200, 160)),
                                       (poly([(24, 10), (44, 13), (24, 16)]), (50, 48, 52))]),
    # suknia ślubna rozciągnięta w dzwon (marker reżysera 23.11, ujęcie „tullis”: „tak jej rozciągnij tę suknię”)
    "suknia_slub": (220, 140, lambda: [(poly([(84, 0), (136, 0), (214, 134), (6, 134)]), (246, 244, 238), dict(edge=2)),
                                       (poly([(40, 96), (180, 96), (196, 110), (24, 110)]), (232, 228, 220)),
                                       (poly([(60, 60), (160, 60), (170, 68), (50, 68)]), (236, 232, 226))]),
    # suknia ślubna Maree w jednym kawałku: stanik od linii ramion, wcięcie w talii i dzwon do ziemi (marker reżysera 24.11,
    # ujęcie 90: „napraw suknię, ona ma być w jednej całości, a nie w dwóch częściach”); arkusz w skali lalki (614 px wzrostu)
    "suknia_cala": (260, 470, lambda: [(poly([(104, 0), (156, 0), (172, 40), (166, 190), (256, 466), (4, 466), (94, 190), (88, 40)]),
                                        (246, 244, 238), dict(edge=2)),
                                       (poly([(96, 182), (164, 182), (168, 196), (92, 196)]), (232, 228, 220)),
                                       (poly([(30, 420), (230, 420), (240, 440), (20, 440)]), (234, 230, 222)),
                                       (poly([(60, 330), (200, 330), (208, 342), (52, 342)]), (238, 234, 228))]),
    "kwiatek": (40, 120, lambda: [(rect(18, 40, 22, 118), (80, 120, 60)), (ell(20, 22, 16, 16), (250, 250, 244)), (ell(20, 22, 6, 6), (230, 190, 70))]),
    # źdźbło słomy w ustach Gaulta (marker reżysera 23.11, ujęcie „noc”: „ma słomę w ustach i na następnych ujęciach też”)
    "slomka": (70, 10, lambda: [(rect(2, 3, 68, 7), (226, 200, 110)), (rect(50, 2, 68, 8), (206, 176, 90))]),
    "pinezka": (40, 40, lambda: [(ell(20, 20, 16, 16), (190, 40, 36))]),
    "kwiaty": (200, 260, lambda: [(rect(90, 120, 110, 256), (80, 120, 60))] + [(ell(100 + 50 * math.cos(a), 90 + 40 * math.sin(a), 30, 30), c)
                                                                               for a, c in zip((0, 1.3, 2.6, 3.9, 5.2), ((236, 236, 230), (240, 200, 210),
                                                                                                                     (236, 236, 230), (250, 220, 120), (240, 200, 210)))]),
    "trumna": (560, 160, lambda: [(poly([(0, 40), (120, 10), (560, 30), (560, 150), (120, 156), (0, 120)]), (90, 60, 44), dict(edge=2)),
                                  (rect(140, 70, 500, 84), GOLD)]),
    "ksiazka": (240, 320, lambda: [(rect(4, 4, 236, 316), (150, 40, 36), dict(edge=2)), _tekst("FUGITIVES", 30, (120, 80), (240, 220, 170)),
                                   _tekst("1934", 24, (120, 260), (240, 220, 170))]),
    "zeszyt": (220, 280, lambda: [(rect(4, 4, 216, 276), (60, 80, 110), dict(edge=2)), (rect(16, 30, 204, 90), (236, 228, 206))]),
    "pad": (160, 90, lambda: [(poly([(10, 40), (40, 10), (120, 10), (150, 40), (140, 86), (110, 70), (50, 70), (20, 86)]), (60, 60, 66))]),
    "kapelusz_fedora": (200, 90, lambda: [(poly([(40, 60), (160, 60), (150, 10), (50, 10)]), (64, 58, 54)), (ell(100, 64, 96, 14), (64, 58, 54))]),
    "parole": (280, 360, lambda: [(rect(4, 4, 276, 356), (244, 236, 214), dict(kind="gladki", edge=3)), _tekst("PAROLE", 40, (140, 60)),
                                  (ell(200, 290, 44, 44), (40, 80, 150))] + [(rect(30, 110 + k * 26, 250, 116 + k * 26), (90, 80, 80)) for k in range(5)]),
    "garnek": (160, 110, lambda: [(rect(20, 20, 140, 106), (150, 150, 156), dict(kind="gladki")), (rect(0, 30, 24, 40), (60, 60, 64)),
                                  (ell(80, 22, 62, 10), (90, 60, 40))]),
    "lyzka": (40, 160, lambda: [(rect(16, 40, 24, 156), (190, 190, 196)), (ell(20, 24, 14, 22), (190, 190, 196))]),
    # dziura po kuli w karoserii (ujęcie 13, marker reżysera 21.11: „tu się wbija kula”)
    "dziura": (40, 40, lambda: [(ell(20, 20, 17, 17), (150, 150, 156)), (ell(20, 20, 11, 11), (22, 20, 20))]),
    # patelnia z kuchni (marker reżysera 21.11, ujęcia 26–27: „daj jej patelnię!”): chwyt za koniec rączki (0.93, 0.5)
    "patelnia": (300, 90, lambda: [(poly([(4, 30), (150, 30), (140, 70), (14, 70)]), (54, 52, 56), dict(edge=2)),
                                   (ell(77, 32, 73, 9), (84, 82, 86)), (rect(146, 38, 290, 54), (54, 52, 56), dict(edge=2)),
                                   (ell(284, 46, 9, 9), (40, 38, 40))]),
    # stary aparat prasowy z wielką czaszą lampy błyskowej z boku (marker reżysera 21.11, ujęcie 15); chwyt: spód korpusu (0.6, 0.95),
    # środek czaszy (0.2, 0.22) — stamtąd błyska flesz
    "aparat_lampa": (220, 200, lambda: [(rect(78, 92, 196, 188), (46, 42, 40), dict(edge=2)), (rect(178, 104, 214, 176), (70, 64, 58)),
                                        (ell(206, 140, 16, 20), (30, 34, 44)), (rect(100, 76, 150, 94), (60, 56, 52)),
                                        (rect(36, 70, 52, 148), (150, 146, 140)), (rect(36, 132, 84, 148), (150, 146, 140)),
                                        (ell(44, 44, 40, 40), (214, 214, 218), dict(kind="gladki", edge=2)),
                                        (ell(44, 44, 26, 26), (186, 186, 192), dict(kind="gladki")), (ell(44, 44, 11, 11), (250, 248, 236))]),
    "gwizdek": (80, 50, lambda: [(ell(36, 26, 22, 18), (200, 196, 180)), (rect(50, 18, 78, 30), (200, 196, 180))]),
    "papieros": (60, 14, lambda: [(rect(2, 3, 50, 11), (244, 240, 230)), (rect(48, 3, 58, 11), (230, 120, 60))]),
    "wiadro": (110, 120, lambda: [(poly([(6, 20), (104, 20), (94, 116), (16, 116)]), (150, 150, 156)), (lambda d, s: d.arc([10 * s, -20 * s, 100 * s, 50 * s], 180, 360, fill=255, width=int(5 * s)), (90, 90, 96))]),
    "tablica_szkolna": (700, 400, lambda: [(rect(0, 0, 700, 400), (110, 80, 56)), (rect(20, 20, 680, 380), (50, 70, 60)),
                                           _tekst("SPELLING BEE  1922", 40, (350, 120), (236, 236, 226)), _tekst("C-A-T", 36, (350, 240), (236, 236, 226))]),
    "podium": (300, 200, lambda: [(rect(0, 40, 300, 200), (140, 100, 70), dict(edge=2)), (rect(0, 20, 300, 50), (160, 120, 84))]),
    "czapka_policyjna": (160, 80, lambda: [(poly([(20, 10), (140, 10), (130, 56), (30, 56)]), (36, 44, 66)), (poly([(60, 52), (156, 60), (150, 74), (70, 70)]), (24, 22, 22)),
                                           (ell(80, 30, 9, 10), GOLD)]),
    "koszyk": (160, 120, lambda: [(poly([(10, 40), (150, 40), (136, 116), (24, 116)]), (180, 140, 90)), (lambda d, s: d.arc([30 * s, 0, 130 * s, 80 * s], 180, 360, fill=255, width=int(8 * s)), (150, 110, 70)),
                                  (ell(60, 40, 22, 12), (236, 226, 200)), (ell(100, 38, 20, 12), (200, 150, 90))]),
    "pranie": (180, 140, lambda: [(poly([(10, 4), (170, 4), (160, 136), (20, 136)]), (236, 226, 206), dict(kind="gladki", edge=2))]),
    "mapa_zwoj": (300, 200, lambda: [(rect(4, 4, 296, 196), (230, 216, 180), dict(edge=2))]),
    # gagi (reżyser 19.11.2026: „gagi robimy wszystkie”, docs/filmy/bonnie-i-clyde/GAGI.md)
    "cma": (130, 90, lambda: [(ell(38, 44, 34, 26), (156, 146, 126), dict(edge=2)), (ell(92, 44, 34, 26), (156, 146, 126), dict(edge=2)),
                              (ell(65, 46, 9, 24), (92, 82, 70)), (_band((60, 22), (50, 6), 3), (92, 82, 70)), (_band((70, 22), (80, 6), 3), (92, 82, 70))]),
    "zielsko": (170, 170, lambda: [(ell(85, 85, 80, 76), (176, 146, 96), dict(edge=2)), (ell(85, 85, 58, 54), (146, 116, 72)),
                                   (ell(85, 85, 36, 34), (176, 146, 96)), (_band((20, 70), (150, 100), 5), (120, 92, 58)),
                                   (_band((40, 140), (130, 30), 5), (120, 92, 58)), (_band((85, 10), (85, 160), 4), (120, 92, 58))]),
    "miarka": (320, 50, lambda: [(rect(40, 16, 316, 34), (232, 202, 72), dict(edge=1))] + [(rect(x, 16, x + 2, 24), (60, 50, 30)) for x in range(52, 312, 16)]
                                + [(ell(26, 25, 24, 22), (196, 60, 52), dict(edge=2)), (ell(26, 25, 8, 8), (120, 40, 36))]),
    "salata": (100, 70, lambda: [(ell(50, 35, 46, 28), (130, 190, 86), dict(edge=2)), (_band((10, 36), (92, 32), 3), (96, 150, 62)),
                                 (_band((40, 34), (30, 14), 2), (96, 150, 62)), (_band((60, 34), (72, 56), 2), (96, 150, 62))]),
    "plama": (70, 60, lambda: [(ell(35, 26, 24, 18), (246, 246, 240)), (ell(16, 38, 9, 8), (246, 246, 240)), (ell(54, 40, 8, 7), (246, 246, 240)),
                               (ell(36, 50, 6, 8), (246, 246, 240))]),
    "kasetka": (190, 120, lambda: [(rect(8, 36, 182, 116), (112, 72, 50), dict(edge=2)), (rect(8, 18, 182, 40), (134, 88, 62), dict(edge=2)),
                                   (rect(78, 56, 112, 72), (222, 200, 120))]),
    "woz_siano": (440, 280, lambda: [(ell(220, 92, 200, 86), (222, 192, 102), dict(edge=2)), (rect(30, 140, 410, 190), (132, 92, 60), dict(edge=2)),
                                     (_band((410, 170), (480, 150), 10), (110, 76, 50)), (ell(104, 214, 52, 52), (92, 66, 46), dict(edge=2)),
                                     (ell(330, 214, 52, 52), (92, 66, 46), dict(edge=2)), (ell(104, 214, 14, 14), (162, 132, 92)),
                                     (ell(330, 214, 14, 14), (162, 132, 92))]),
    "kulka": (90, 80, lambda: [(poly([(10, 40), (22, 14), (46, 6), (70, 12), (84, 34), (80, 60), (60, 76), (30, 74), (12, 60)]), (226, 220, 206),
                                dict(kind="gnieciony", edge=2, contrast=1.6)),
                               (poly([(30, 30), (52, 22), (62, 40), (40, 52)]), (196, 190, 176), dict(kind="gnieciony", contrast=1.6))]),
    "motyka": (60, 260, lambda: [(_band((40, 6), (40, 220), 8), (130, 96, 62)), (poly([(10, 214), (58, 218), (56, 252), (8, 246)]), (120, 120, 126),
                                 dict(edge=2))]),
    "laska": (40, 220, lambda: [(_band((20, 214), (20, 30), 8), (96, 64, 42)), (_band((20, 30), (34, 10), 8), (96, 64, 42))]),
}


def sylwetka(key, rece=(0.0, 0.0), lean=0.0, rzecz=None, kolor=False):
    """Czarna sylwetka lalki w pozie (obraz PIL, wysokość arkusza korpusu): ręce pod kątami jak w scena.lalka (flip=1),
    rzecz = (nazwa rekwizytu, wysokość w px arkusza, kotwica chwytu) w przedniej dłoni. Do mikro-klatek na kliszy."""
    s = spec(key)
    body, arm = _korpus_img(s), _ramie_img(s)
    cw, ch = body.size
    k = s["szer"]
    can = Image.new("RGBA", (cw + 600, ch + 600), (0, 0, 0, 0))
    ox, oy = 300, 300
    zaw = (RAMIE_ZAWIAS[0] * k + (arm.size[0] - RAMIE_W * k) / 2, RAMIE_ZAWIAS[1])
    dl = DLON[1] - RAMIE_ZAWIAS[1]
    for nazwa, ang in (("tyl", rece[1]), ("przod", rece[0])):
        bx, by = BARK[nazwa]
        bx = cw / 2 + (bx - FIG_W / 2) * k
        R = max(arm.size) * 2
        tmp = Image.new("RGBA", (R, R), (0, 0, 0, 0))
        tmp.paste(arm, (int(R / 2 - zaw[0]), int(R / 2 - zaw[1])), arm)
        tmp = tmp.rotate(ang, resample=Image.BICUBIC)
        can.alpha_composite(tmp, (int(ox + bx - R / 2), int(oy + by - R / 2)))
        if nazwa == "przod" and rzecz:
            a = math.radians(ang)
            hx, hy = ox + bx + math.sin(a) * dl, oy + by + math.cos(a) * dl
            nm, rh, anc = rzecz
            rw, rh_, fn = REKWIZYTY[nm]
            im = stack(rw, rh_, fn(), seed=300 + len(nm))
            im = im.resize((max(1, int(im.size[0] * rh / im.size[1])), int(rh)))
            can.alpha_composite(im, (int(hx - anc[0] * im.size[0]), int(hy - anc[1] * im.size[1])))
        if nazwa == "tyl":
            can.alpha_composite(body, (ox, oy))
    if lean:
        can = can.rotate(-lean, resample=Image.BICUBIC, center=(ox + cw / 2, oy + STOPA))
    if kolor:  # lalka w pozie w kolorach (zdjęcie „pajacyk”), nie czarna sylwetka
        return can.crop(can.getbbox())
    a = can.getchannel("A")
    out = Image.new("RGBA", can.size, (14, 12, 12, 0))
    out.putalpha(a)
    return out.crop(out.getbbox())


@lru_cache(None)
def ciecz(kolor=(196, 148, 60)):
    """Tafla cieczy (paliwo zalewające scenę, ujęcie 13): pas z falistym brzegiem i jaśniejszą linią powierzchni; kotwica u góry."""
    w, h = 1300, 160
    a = np.zeros((h, w), np.uint8)
    yy, xx = np.mgrid[:h, :w]
    fala = 14 + 5 * np.sin(xx / 47.0) + 3 * np.sin(xx / 13.0 + 1.3)
    a[yy >= fala] = 255
    rgb = np.zeros((h, w, 3), np.uint8)
    rgb[:] = kolor
    jasna = (yy >= fala) & (yy < fala + 5)
    rgb[jasna] = tuple(min(255, int(c * 1.35)) for c in kolor)
    im = Image.fromarray(np.dstack([rgb, a]), "RGBA")
    return Sprite(im, f"ciecz-{kolor}", rim=0, clean=False)


@lru_cache(None)
def klisza_pozy():
    """Klisza z aparatu z Joplin: w każdej klatce czarna, mikro sylwetka Bonnie w innej pozie (marker reżysera 21.11, ujęcie 14:
    „na tych klatkach z filmu są pozy czarne Bonnie, różne mikro”). Arkusz jak „klisza” (360 × 90, cztery klatki)."""
    w, h = 360, 90
    base = stack(w, h, [(rect(0, 10, 360, 80), (40, 34, 30))] + [(rect(20 + k * 84, 22, 84 + k * 84, 68), (196, 174, 132)) for k in range(4)]
                 + [(rect(8 + k * 22, 13, 16 + k * 22, 19), (210, 200, 180)) for k in range(16)]
                 + [(rect(8 + k * 22, 71, 16 + k * 22, 77), (210, 200, 180)) for k in range(16)], seed=1931)
    pozy = [dict(rece=(90, 10), rzecz=("rewolwer", 70, (0.3, 0.75))),   # z rewolwerem
            dict(rece=(150, 30), lean=-6),                               # macha
            dict(rece=(35, 35)),                                         # ręce na biodrach
            dict(rece=(120, 160), lean=6)]                               # obie ręce w górze
    for kk, pz in enumerate(pozy):
        # klisza wisi pionowo (obrót 90° w kadrze), więc sylwetka leży na arkuszu głową w lewo — w kadrze stoi prosto
        sil = sylwetka("bonnie", **pz).rotate(90, expand=True)
        sc = min(56 / sil.size[0], 42 / sil.size[1])
        sil = sil.resize((max(1, int(sil.size[0] * sc)), max(1, int(sil.size[1] * sc))), Image.LANCZOS)
        base.alpha_composite(sil, (20 + kk * 84 + (64 - sil.size[0]) // 2, 22 + (46 - sil.size[1]) // 2))
    return Sprite(base, "rek-klisza-pozy", rim=2, clean=False)


@lru_cache(None)
def odbitka_bonnie(v=0):
    """Odbitka z ciemni (marker reżysera 24.11, ujęcie 50: „u góry różne odbitki Bonnie, czarne”): papier fotograficzny
    z białym marginesem, na nim czarna sylwetka Bonnie — każda odbitka w innej pozie (jak mikro-pozy na kliszy z Joplin)."""
    w, h = 150, 190
    base = stack(w, h, [(rect(2, 2, w - 2, h - 2), (238, 232, 218), dict(kind="gladki", edge=2)),
                        (rect(14, 14, w - 14, h - 30), (214, 204, 184), dict(kind="gladki"))], seed=1940 + v)
    pozy = [dict(rece=(90, 10), rzecz=("rewolwer", 70, (0.3, 0.75))), dict(rece=(150, 30), lean=-6), dict(rece=(35, 35)),
            dict(rece=(120, 160), lean=6), dict(rece=(70, 20), rzecz=("cygaro", 30, (0.1, 0.5))), dict(rece=(160, 160)),
            dict(rece=(100, 60), rzecz=("karabin", 40, (0.3, 0.55)), lean=-4)]
    sil = sylwetka("bonnie", **pozy[v % len(pozy)])
    sc = min((w - 40) / sil.size[0], (h - 58) / sil.size[1])
    sil = sil.resize((max(1, int(sil.size[0] * sc)), max(1, int(sil.size[1] * sc))), Image.LANCZOS)
    base.alpha_composite(sil, ((w - sil.size[0]) // 2, 16 + (h - 46 - sil.size[1]) // 2))
    return Sprite(base, f"odbitka-bonnie-{v}", rim=2, clean=False)


@lru_cache(None)
def rek(key):
    w, h, fn = REKWIZYTY[key]
    return Sprite(stack(w, h, fn(), seed=300 + len(key)), f"rek-{key}", rim=2, clean=False)


# ---------- zwierzęta ----------

@lru_cache(None)
def zwierze(key, faza=0):
    if key == "indyk":
        w, h = 200, 200
        ogon = [(70 + 60 * math.cos(math.radians(a)), 90 + 60 * math.sin(math.radians(a))) for a in range(150, 300, 20)]
        parts = [(_kolka(ogon, 22), (110, 70, 44)), (ell(110, 120, 50, 40), (90, 60, 40)), (_band((140, 100), (160, 50), 16), (110, 80, 60)),
                 (ell(164, 44, 14, 14), (150, 110, 90)), (poly([(174, 40), (194, 46), (174, 50)]), (220, 180, 80)), (ell(168, 60, 6, 12), (200, 40, 40)),
                 (_band((100, 156), (96, 196), 5), (200, 160, 80)), (_band((124, 156), (128, 196), 5), (200, 160, 80))]
    elif key == "mul":
        w, h = 520, 420
        parts = [(ell(250, 200, 160, 80), (120, 100, 84), dict(edge=2)), (_band((380, 170), (460, 90), 60), (120, 100, 84)),
                 (ell(470, 80, 40, 28), (120, 100, 84)), (poly([(456, 40), (470, 0), (480, 44)]), (110, 90, 76)), (poly([(440, 46), (446, 4), (460, 50)]), (110, 90, 76)),
                 (ell(480, 70, 4, 4), (20, 20, 20))]
        for x in (150, 200, 320, 370):
            parts.append((_band((x, 250), (x + (8 if faza else 0), 410), 22), (110, 90, 76)))
        parts.append((_band((92, 190), (60, 300), 12), (90, 74, 62)))
    elif key == "piesek":
        w, h = 160, 120
        parts = [(ell(70, 70, 50, 28), (246, 244, 238)), (ell(124, 46, 24, 22), (246, 244, 238)), (ell(130, 30, 8, 12), (230, 226, 220)),
                 (ell(134, 44, 3, 3), (20, 20, 20))] + [(rect(x, 86, x + 10, 116), (240, 236, 228)) for x in (36, 56, 90, 104)]
    elif key == "ryba":
        w, h = 120, 60
        parts = [(ell(54, 30, 44, 18), (150, 160, 170)), (poly([(96, 30), (118, 10), (118, 50)]), (130, 140, 150))]
    elif key == "kon":
        w, h = 560, 440
        parts = [(ell(260, 200, 170, 80), (130, 90, 60), dict(edge=2)), (_band((390, 170), (470, 80), 56), (130, 90, 60)),
                 (ell(486, 76, 46, 28), (130, 90, 60)), (poly([(470, 40), (482, 10), (494, 44)]), (110, 76, 52))]
        for x in (150, 200, 330, 380):
            parts.append((_band((x, 250), (x, 430), 22), (120, 84, 56)))
        parts.append((_band((92, 180), (60, 310), 16), (70, 50, 36)))
    return Sprite(stack(w, h, parts, seed=400 + len(key) + faza), f"zwierze-{key}-{faza}", rim=2, clean=False)


# ---------- więzienie, wąwóz, las, rzeka ----------

@lru_cache(None)
def bawelna(v=0):
    """Rząd krzaków bawełny z białymi kłębkami."""
    w, h = 2200, 180
    r = random.Random(v + 7)
    pts = [(x, 90 + r.uniform(-18, 18)) for x in range(0, w + 40, 46)]
    parts = [(_kolka(pts, 46), (96, 110, 70), dict(edge=2)), (rect(0, 90, w, h), (110, 96, 70))]
    im = stack(w, h, parts, seed=500 + v)
    d = ImageDraw.Draw(im)
    for _ in range(260):
        x, y = r.uniform(0, w), r.uniform(46, 120)
        d.ellipse([x - 7, y - 6, x + 7, y + 6], fill=(246, 244, 238, 240))
    return Sprite(im, f"bawelna-{v}", rim=2, clean=False, pad=0)


@lru_cache(None)
def wieza():
    w, h = 300, 640
    parts = [(_band((70, 640), (110, 200), 12), (110, 90, 70)), (_band((230, 640), (190, 200), 12), (110, 90, 70)),
             (_band((80, 560), (220, 360), 8), (110, 90, 70)), (_band((220, 560), (80, 360), 8), (110, 90, 70)),
             (rect(60, 120, 240, 210), (130, 104, 80), dict(edge=2)), (poly([(40, 124), (150, 50), (260, 124)]), (90, 70, 56)),
             (rect(90, 140, 210, 180), (40, 36, 34))]
    return Sprite(stack(w, h, parts, seed=510), "wieza", rim=2, clean=False)


@lru_cache(None)
def brama_eastham():
    w, h = 900, 520
    parts = [(rect(40, 60, 90, 520), (110, 90, 70)), (rect(810, 60, 860, 520), (110, 90, 70)), (rect(20, 40, 880, 120), (90, 74, 58), dict(edge=2)),
             _tekst("EASTHAM PRISON FARM", 40, (450, 82), (236, 226, 200))]
    return Sprite(stack(w, h, parts, seed=511), "brama-eastham", rim=2, clean=False)


@lru_cache(None)
def skrzydlo_bramy():
    w, h = 400, 420
    parts = [(rect(0, 0, 400, 20), (100, 84, 64)), (rect(0, 400, 400, 420), (100, 84, 64)), (rect(0, 0, 20, 420), (100, 84, 64)),
             (rect(380, 0, 400, 420), (100, 84, 64)), (_band((10, 10), (390, 410), 14), (100, 84, 64))]
    im = stack(w, h, parts, seed=512)
    d = ImageDraw.Draw(im)
    for y in range(40, 400, 40):
        d.line([(20, y), (380, y)], fill=(80, 76, 72, 220), width=2)
    return Sprite(im, "skrzydlo-bramy", rim=2, clean=False)


@lru_cache(None)
def urwisko(strona=1):
    """Brzeg wąwozu pod Wellington: stroma czerwona ziemia (strona 1 — prawy brzeg, -1 lewy)."""
    w, h = 900, 520
    pts = [(0, 40), (420, 30), (520, 140), (600, 300), (700, 520), (0, 520)]
    if strona < 0:
        pts = [(w - x, y) for x, y in pts]
    parts = [(poly(pts), (170, 96, 66), dict(edge=3, shade=0.3))]
    return Sprite(stack(w, h, parts, seed=520 + strona), f"urwisko-{strona}", rim=2, clean=False)


@lru_cache(None)
def przeslo():
    w, h = 760, 160
    parts = [(rect(0, 20, 760, 46), (130, 104, 80))] + [(rect(x, 40, x + 16, 160), (110, 86, 64)) for x in range(20, 760, 120)]
    parts += [(_band((x, 46), (x + 120, 150), 8), (110, 86, 64)) for x in range(20, 640, 120)]
    return Sprite(stack(w, h, parts, seed=521), "przeslo", rim=2, clean=False)


@lru_cache(None)
def rzeka_pas(noc=False):
    w, h = 2200, 160
    c = (60, 80, 100) if noc else (110, 150, 166)
    im = stack(w, h, [(poly([(0, 20), (w, 10), (w, h), (0, h)]), c, dict(edge=3, shade=0.25))], seed=530)
    d = ImageDraw.Draw(im)
    r = random.Random(3)
    for _ in range(90):
        x, y = r.uniform(0, w), r.uniform(30, h - 10)
        d.line([(x, y), (x + r.uniform(20, 60), y)], fill=(220, 234, 236, 150), width=2)
    return Sprite(im, f"rzeka-{noc}", rim=2, clean=False, pad=0)


@lru_cache(None)
def sosna(v=0):
    """Sosna z Luizjany: wysoki prosty pień, korona wysoko."""
    r = random.Random(v + 11)
    w, h = 360, 980
    pts = [(180 + r.uniform(-120, 120), r.uniform(40, 360)) for _ in range(22)]
    parts = [(_band((180, 980), (176, 120), 34), (96, 70, 52)), (_kolka(pts, 54), (54, 84, 56), dict(edge=2)),
             (_kolka([(x + 10, y + 16) for x, y in pts[::2]], 40), (70, 104, 66))]
    return Sprite(stack(w, h, parts, seed=540 + v), f"sosna-{v}", rim=2, clean=False)


@lru_cache(None)
def drzewo(v=0, kolor=(90, 120, 70)):
    r = random.Random(v + 21)
    w, h = 520, 640
    pts = [(260 + r.uniform(-170, 170), 200 + r.uniform(-140, 120)) for _ in range(26)]
    parts = [(_band((260, 640), (256, 260), 40), (96, 70, 52)), (_band((256, 330), (170, 200), 14), (96, 70, 52)),
             (_kolka(pts, 70), kolor, dict(edge=2)), (_kolka([(x + 12, y + 20) for x, y in pts[::2]], 50), _shade(kolor, 1.15))]
    return Sprite(stack(w, h, parts, seed=550 + v), f"drzewo-{v}-{kolor}", rim=2, clean=False)


@lru_cache(None)
def krzak(v=0, kolor=(70, 100, 60)):
    r = random.Random(v + 31)
    w, h = 460, 220
    pts = [(r.uniform(50, 410), r.uniform(80, 170)) for _ in range(16)]
    parts = [(_kolka(pts, 54), kolor, dict(edge=2)), (rect(30, 170, 430, 220), _shade(kolor, 0.7))]
    return Sprite(stack(w, h, parts, seed=560 + v), f"krzak-{v}-{kolor}", rim=2, clean=False)


@lru_cache(None)
def wiadukt():
    w, h = 2200, 420
    parts = [(rect(0, 60, w, 96), (112, 104, 96), dict(edge=2))]
    for x in range(80, w, 300):
        parts.append((poly([(x, 92), (x + 40, 92), (x + 46, h), (x - 6, h)]), (104, 96, 88)))
        parts.append((lambda d, s, x=x: d.arc([(x + 40) * s, 70 * s, (x + 300) * s, 330 * s], 180, 360, fill=255, width=int(14 * s)), (104, 96, 88)))
    im = stack(w, h, parts, seed=570)
    return Sprite(im, "wiadukt", rim=2, clean=False)


@lru_cache(None)
def komin():
    w, h = 140, 620
    parts = [(poly([(30, 620), (110, 620), (96, 40), (44, 40)]), (150, 130, 110), dict(edge=2)), (rect(38, 30, 102, 52), (110, 96, 84))]
    return Sprite(stack(w, h, parts, seed=571), "komin", rim=2, clean=False)


@lru_cache(None)
def szalas(v=0):
    """Szałas z desek i blachy w West Dallas."""
    w, h = 420, 300
    c = [(120, 100, 80), (100, 90, 76), (140, 110, 84)][v % 3]
    parts = [(rect(20, 100, 400, 300), c, dict(edge=2, shade=0.2)), (poly([(0, 110), (210, 40), (420, 110)]), (130, 126, 120), dict(edge=2)),
             (rect(170, 180, 250, 300), (60, 46, 36)), (rect(290, 150, 360, 210), (180, 170, 140))]
    im = stack(w, h, parts, seed=580 + v)
    d = ImageDraw.Draw(im)
    for x in range(40, 400, 34):
        d.line([(x, 104), (x, 300)], fill=_shade(c, 0.7) + (200,), width=3)
    return Sprite(im, f"szalas-{v}", rim=2, clean=False)


@lru_cache(None)
def namiot(v=0):
    w, h = 420, 300
    parts = [(poly([(10, 300), (210, 30), (410, 300)]), (220, 210, 186), dict(edge=2, shade=0.2)), (poly([(170, 300), (210, 140), (250, 300)]), (60, 50, 44))]
    return Sprite(stack(w, h, parts, seed=590 + v), f"namiot-{v}", rim=2, clean=False)


# ---------- teatr cieni, drukarnia, mapa, epilog ----------

@lru_cache(None)
def parawan(w=1500, h=640):
    """Parawan teatru cieni: drewniana rama i podświetlony od tyłu papier."""
    parts = [(rect(0, 0, w, h), (94, 66, 44)), (rect(30, 30, w - 30, h - 30), (250, 226, 170), dict(kind="gladki", contrast=0.4))]
    im = stack(w, h, parts, seed=600)
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    k = 1 - 0.35 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    inside = (xx > 30) & (xx < w - 30) & (yy > 30) & (yy < h - 30)
    a[..., :3][inside] *= np.clip(k[inside], 0.5, 1)[:, None]
    return Sprite(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA"), f"parawan-{w}-{h}", rim=2, clean=False)


WALEK = 70


@lru_cache(None)
def maszyna():
    """Maszyna drukarska: żeliwny korpus, koło zamachowe, stół z papierem (wałki osobno: walek())."""
    w, h = 900, 620
    c = (60, 62, 66)
    parts = [(rect(80, 200, 820, 560), c, dict(edge=2, shade=0.2)), (rect(40, 540, 860, 620), _shade(c, 0.8)),
             (ell(140, 260, 110, 110), _shade(c, 0.9)), (ell(140, 260, 30, 30), (150, 146, 140)), (rect(500, 120, 860, 200), (236, 228, 206)),
             (rect(260, 300, 760, 330), (40, 40, 44)), (rect(260, 420, 760, 450), (40, 40, 44))]
    return Sprite(stack(w, h, parts, seed=610), "maszyna", rim=2, clean=False)


@lru_cache(None)
def walek():
    w = h = 2 * WALEK + 8
    c = w / 2
    parts = [(ell(c, c, WALEK, WALEK), (50, 50, 54)), (ell(c, c, WALEK * 0.4, WALEK * 0.4), (150, 146, 140))]
    im = stack(int(w), int(h), parts, seed=611)
    d = ImageDraw.Draw(im)
    d.line([(c - WALEK * 0.9, c), (c + WALEK * 0.9, c)], fill=(110, 106, 100, 220), width=6)
    return Sprite(im, "walek", rim=1, clean=False)


STANY = {  # uproszczone zarysy stanów na planszy 1000 × 700 (Teksas na dole, Iowa u góry)
    "TEXAS": [(120, 360), (420, 360), (430, 420), (560, 450), (600, 560), (520, 660), (420, 690), (340, 600), (240, 560), (180, 480), (120, 470)],
    "OKLAHOMA": [(150, 290), (560, 290), (580, 440), (430, 420), (420, 340), (150, 340)],
    "KANSAS": [(200, 170), (560, 170), (560, 290), (200, 290)],
    "MISSOURI": [(560, 160), (760, 150), (800, 330), (760, 420), (580, 420), (560, 290)],
    "ARKANSAS": [(580, 420), (760, 420), (750, 540), (600, 560)],
    "LOUISIANA": [(600, 560), (750, 540), (760, 600), (840, 640), (760, 690), (620, 680)],
    "IOWA": [(560, 40), (780, 40), (800, 150), (560, 160)],
}
STANY_KOLOR = {"TEXAS": (214, 190, 140), "OKLAHOMA": (200, 170, 120), "KANSAS": (220, 204, 150), "MISSOURI": (190, 196, 150),
               "ARKANSAS": (180, 190, 140), "LOUISIANA": (170, 186, 150), "IOWA": (200, 206, 160)}
MIASTA = {"Dallas": (420, 480), "Joplin": (590, 300), "Wellington": (270, 380), "Platte City": (610, 190), "Dexfield": (640, 100),
          "Grapevine": (400, 470), "Commerce": (560, 310), "Ruston": (650, 590), "Gibsland": (640, 580), "Shreveport": (620, 575),
          "Eastham": (500, 590), "Atoka": (480, 400), "Kaufman": (450, 495)}


@lru_cache(None)
def mapa_plansza():
    w, h = 1000, 700
    parts = [(rect(0, 0, w, h), (232, 222, 196), dict(kind="gladki", edge=4, contrast=1.1))]
    for n, (k, pts) in enumerate(STANY.items()):
        parts.append((poly(pts), STANY_KOLOR[k], dict(edge=2)))
    im = stack(w, h, parts, seed=620)
    d = ImageDraw.Draw(im)
    from PIL import ImageFont
    f = ImageFont.truetype(FONT_PL, 26, index=PL_IDX)
    for k, pts in STANY.items():
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        d.text((cx, cy), k, font=f, fill=(90, 70, 50, 200), anchor="mm")
    return Sprite(im, "mapa-stanow", rim=2, clean=False)


@lru_cache(None)
def nagrobek(v=0):
    w, h = 220, 300
    c = [(170, 168, 164), (150, 148, 146), (186, 182, 176)][v % 3]
    parts = [(poly([(20, 300), (20, 80), (110, 10), (200, 80), (200, 300)]), c, dict(edge=2, shade=0.2))]
    if v % 2:
        parts = [(poly([(30, 300), (30, 60), (110, 20), (190, 60), (190, 300)]), c, dict(edge=2, shade=0.2))]
    return Sprite(stack(w, h, parts, seed=630 + v), f"nagrobek-{v}", rim=2, clean=False)


@lru_cache(None)
def namiot_jarmark():
    w, h = 900, 560
    parts = []
    for k in range(9):
        x0 = 40 + k * 91
        parts.append((poly([(x0, 200), (x0 + 91, 200), (x0 + 91, 560), (x0, 560)]), (200, 50, 46) if k % 2 == 0 else (240, 232, 214), dict(edge=1)))
    parts += [(poly([(20, 210), (450, 20), (880, 210)]), (200, 50, 46), dict(edge=2)), (rect(330, 300, 570, 560), (40, 30, 26)),
              # szyld pod napisem: biały napis ginął na białych pasach namiotu (przegląd 19.11)
              (rect(250, 226, 650, 276), (40, 30, 26), dict(edge=2)),
              _tekst("SEE THE DEATH CAR", 32, (450, 252), (250, 230, 170))]
    return Sprite(stack(w, h, parts, seed=640), "namiot-jarmark", rim=2, clean=False)


@lru_cache(None)
def kolo_mlynskie():
    w = h = 700
    c = 350
    parts = [(lambda d, s: d.ellipse([20 * s, 20 * s, 680 * s, 680 * s], outline=255, width=int(14 * s)), (200, 60, 60))]
    for k in range(12):
        a = math.radians(k * 30)
        parts.append((_band((c, c), (c + 330 * math.cos(a), c + 330 * math.sin(a)), 8), (220, 210, 190)))
    parts.append((ell(c, c, 30, 30), (200, 60, 60)))
    return Sprite(stack(w, h, parts, seed=641), "kolo-mlynskie", rim=2, clean=False)


@lru_cache(None)
def ekran_kina():
    w, h = 1300, 720
    parts = [(rect(0, 0, w, h), (110, 30, 34), dict(edge=2)), (rect(120, 60, w - 120, h - 140), (40, 38, 40)),
             (rect(130, 70, w - 130, h - 150), GAZETA, dict(kind="gladki", contrast=0.6))]
    for k in range(10):
        parts.append((rect(k * 12, 0, k * 12 + 8, h), (140, 40, 44)))
        parts.append((rect(w - k * 12 - 8, 0, w - k * 12, h), (140, 40, 44)))
    return Sprite(stack(w, h, parts, seed=650), "ekran-kina", rim=2, clean=False)


@lru_cache(None)
def widownia(v=0):
    """Rząd głów widzów od tyłu (sylwetki) — plan najbliżej kamery w kinie."""
    w, h = 2200, 200
    r = random.Random(v)
    pts = [(x + r.uniform(-10, 10), 70 + r.uniform(-8, 8)) for x in range(30, w, 76)]
    parts = [(_kolka(pts, 34), (40, 34, 34)), (rect(0, 90, w, h), (50, 40, 40))]
    kapelusze = [(x, y - 30) for x, y in pts[::3]]
    parts.append((_kolka(kapelusze, 22), (30, 26, 26)))
    return Sprite(stack(w, h, parts, seed=660 + v), f"widownia-{v}", rim=2, clean=False)


@lru_cache(None)
def ganek():
    """Ganek domu Hamera w Austin: weranda z dachem i balustradą."""
    w, h = 1300, 620
    parts = [(rect(0, 120, w, 620), (214, 204, 182), dict(edge=2)), (poly([(-20, 140), (w / 2, 20), (w + 20, 140)]), (110, 76, 60), dict(edge=2)),
             (rect(0, 470, w, 500), (150, 120, 90))]
    parts += [(rect(x, 140, x + 24, 500), (236, 230, 214)) for x in (40, 420, 860, 1240)]
    parts += _okno_parts(560, 240, 760, 420)
    im = stack(w, h, parts, seed=670)
    d = ImageDraw.Draw(im)
    for x in range(60, w - 40, 30):
        d.line([(x, 420), (x, 470)], fill=(236, 230, 214, 255), width=6)
    d.line([(40, 420), (w - 40, 420)], fill=(236, 230, 214, 255), width=10)
    return Sprite(im, "ganek", rim=2, clean=False)


@lru_cache(None)
def slonce_bc():
    """Złote słońce prerii z papieru (czerwony krążek „Pierwszego cesarza” wyglądał jak flaga Japonii)."""
    w = h = 220
    parts = [(ell(110, 110, 104, 104), (236, 176, 70), dict(edge=4)), (ell(110, 110, 78, 78), (246, 204, 104), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=700), "slonce-bc", rim=2, clean=False)


@lru_cache(None)
def nuta(v=0):
    """Nuta z czarnego papieru (gra saksofonu, marker reżysera 24.11): v=0 — ósemka z chorągiewką, v=1 — dwie ósemki z belką."""
    w, h = (90, 130) if v == 0 else (150, 130)
    ink = (34, 28, 26)
    if v == 0:
        parts = [(ell(30, 106, 22, 16), ink, dict(kind="gladki", edge=1)), (rect(46, 10, 56, 106), ink),
                 (poly([(56, 10), (84, 44), (78, 60), (56, 36)]), ink)]
    else:
        parts = [(ell(30, 106, 22, 16), ink, dict(kind="gladki", edge=1)), (ell(110, 96, 22, 16), ink, dict(kind="gladki", edge=1)),
                 (rect(46, 14, 56, 106), ink), (rect(126, 4, 136, 96), ink), (poly([(46, 14), (136, 4), (136, 22), (46, 32)]), ink)]
    return Sprite(stack(w, h, parts, seed=720 + v), f"nuta-{v}", rim=2, clean=False)


@lru_cache(None)
def serce(kolor=(200, 50, 60), w=120):
    h = int(w * 0.9)
    k = w / 120.0
    pts = [(60 * k, 104 * k), (8 * k, 50 * k), (14 * k, 18 * k), (40 * k, 8 * k), (60 * k, 26 * k), (80 * k, 8 * k), (106 * k, 18 * k),
           (112 * k, 50 * k)]
    parts = [(_kolka([(36 * k, 34 * k), (84 * k, 34 * k)], 28 * k), kolor, dict(edge=2)), (poly(pts), kolor, dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=710), f"serce-{kolor}-{w}", rim=2, clean=False)


@lru_cache(None)
def tatuaz():
    """Tabliczka-tatuaż Bonnie: dwa serca z imionami „BONNIE” i „ROY” (księga świata: tatuaż na udzie — pokazany jako znak)."""
    w, h = 420, 200
    parts = [(rect(4, 4, w - 4, h - 4), (240, 226, 194), dict(kind="gladki", edge=4, contrast=1.3))]
    im = stack(w, h, parts, seed=711)
    for n, (x, txt) in enumerate(((110, "BONNIE"), (310, "ROY"))):
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sz = stack(160, 144, [(_kolka([(48, 46), (112, 46)], 38), (196, 50, 60), dict(edge=2)),
                              (poly([(80, 138), (12, 70), (20, 22), (80, 40), (140, 22), (148, 70)]), (196, 50, 60), dict(edge=2)),
                              (glyphs(txt, 24, FONT_PL, PL_IDX, (80, 66), "mm"), (250, 240, 220), dict(kind="gladki", rough=0.4))], seed=712 + n)
        lay.alpha_composite(sz, (int(x - 80), 28))
        im = glue(im, lay, shadow=0.4)
    return Sprite(im, "tatuaz", rim=2, clean=False)


@lru_cache(None)
def ramka(w=620, h=280, b=22):
    """Złota rama zdjęcia rodzinnego z pustym środkiem (gag „normal family” w Joplin)."""
    zl = (206, 168, 84)
    parts = [(rect(0, 0, w, b), zl, dict(edge=2)), (rect(0, h - b, w, h), zl, dict(edge=2)), (rect(0, 0, b, h), zl, dict(edge=2)),
             (rect(w - b, 0, w, h), zl, dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=905), "ramka-zdjecia", rim=2, clean=False, crop=False)


@lru_cache(None)
def wstega_luk(txt="HAPPY EVER AFTER", w=520, h=160, cx=260, cy=232, rx=205, ry=205, a0=0.21, a1=0.79, size=29):
    """Wstęga po łuku z napisem (ślub Bonnie i Roya: „HAPPY EVER AFTER” pod łukiem z kwiatów; marker reżysera 19.11).
    Łuk to elipsa o środku (cx, cy); a0..a1 — część półokręgu (w ułamkach π) od lewej do prawej. Litery stoją wzdłuż łuku."""
    from PIL import ImageChops, ImageFont
    ss = 2
    pt = lambda a, r=0.0: (cx - (rx + r) * math.cos(math.pi * a), cy - (ry + r) * math.sin(math.pi * a))

    def band(d, s_):
        n = 80
        aa = [a0 - 0.03 + (a1 - a0 + 0.06) * i / n for i in range(n + 1)]
        d.polygon([(x * s_, y * s_) for x, y in [pt(a, 22) for a in aa] + [pt(a, -22) for a in aa[::-1]]], fill=255)
    im = stack(w, h, [(band, (240, 228, 204), dict(kind="gladki", edge=3, contrast=1.2))], seed=901)
    # litery: równo po długości łuku, wyśrodkowane
    f = ImageFont.truetype(FONT_PL, size * ss, index=PL_IDX)
    szer = [f.getlength(ch) / ss + 3 for ch in txt]
    aa = np.linspace(a0, a1, 2000)
    pts = np.array([pt(a) for a in aa])
    dl = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts, axis=0).T))])
    start = (dl[-1] - sum(szer)) / 2
    mask = Image.new("L", (w * ss, h * ss), 0)
    pos = start
    for ch, sw in zip(txt, szer):
        c = pos + sw / 2
        pos += sw
        if ch == " ":
            continue
        a = float(np.interp(c, dl, aa))
        x, y = pt(a)
        dx, dy = rx * math.sin(math.pi * a), -ry * math.cos(math.pi * a)
        kat = -math.degrees(math.atan2(dy, dx))
        L = Image.new("L", (size * ss * 2, size * ss * 2), 0)
        ImageDraw.Draw(L).text((size * ss, size * ss), ch, font=f, fill=255, anchor="mm")
        L = L.rotate(kat, resample=Image.BICUBIC)
        ox, oy = int(x * ss - size * ss), int(y * ss - size * ss)
        tlo = Image.new("L", mask.size, 0)
        tlo.paste(L, (ox, oy))
        mask = ImageChops.lighter(mask, tlo)
    litery = paper(mask.resize((w, h), Image.LANCZOS), (168, 40, 48), "gladki", seed=902, contrast=1.1)
    im = glue(im, litery, shadow=0.25, off=(1, 1), soft=1)
    return Sprite(im, f"wstega-{txt}", rim=2, clean=False, crop=False)  # bez przycięcia: w=520 to cały arkusz łuku


@lru_cache(None)
def sylwetka_w_oknie(key, reka, rzecz=None, ar=0.9):
    """Czarna sylwetka postaci za szybą (głowa, ramiona i ręka z rzeczą), przycięta do prostokąta o proporcjach okna ar
    (szerokość / wysokość) — rysuje się w obrębie otworu (1.1). Marker reżysera 23.11, ujęcie „shreveport”."""
    im = sylwetka(key, rece=(reka, 15), rzecz=rzecz)
    ref = sylwetka(key, rece=(30, 15), rzecz=rzecz)  # ta sama ramka dla każdej pozy ręki: postać nie zmienia wielkości
    rw, rh = ref.size
    cw = int(rh * 0.62 * ar)
    ch = int(cw / ar)
    w_, h_ = im.size
    x0 = int(rw / 2 - cw / 2)  # od lewej krawędzi (plecy) — ręka wyciągnięta w prawo nie przesuwa postaci
    y0 = h_ - rh  # wyrównanie do stóp: ręka w górze nie przesuwa głowy
    can = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    can.alpha_composite(im.crop((max(0, x0), max(0, y0), min(w_, x0 + cw), min(h_, y0 + ch))), (max(0, -x0), max(0, -y0)))
    return Sprite(can, f"sylw-okno-{key}-{reka}-{rzecz}", rim=1, clean=False)


@lru_cache(None)
def zdjecie_pajacyk(faza, w=420, h=320):
    """Zdjęcie Bonnie, która na nim robi pajacyka (uwaga reżysera 23.11, ujęcie 84): faza 0 — ręce w dół, 1 — ręce w górę
    i podskok. Ta sama odbitka co zdjecie_bonnie (biała ramka, sepia)."""
    im = Image.new("RGBA", (w, h), (244, 240, 230, 255))
    foto = Image.new("RGBA", (w - 40, h - 40), (150, 146, 138, 255))
    body = sylwetka("bonnie", rece=(170, 170) if faza else (28, 28), kolor=True)
    bh = int((h - 50) * (0.86 if faza else 0.8))
    body = body.resize((int(body.width * bh / body.height), bh), Image.LANCZOS)
    foto.alpha_composite(body, (int((w - 40) / 2 - body.width / 2), (h - 40) - bh + 10 - (22 if faza else 0)))
    g = np.asarray(foto.convert("L"), np.float32)
    sep = np.dstack([g * 1.05, g * 0.95, g * 0.8, np.full_like(g, 255)]).clip(0, 255).astype(np.uint8)
    im.alpha_composite(Image.fromarray(sep, "RGBA"), (20, 20))
    return Sprite(im, f"zdjecie-pajacyk-{faza}", rim=2, clean=False)


@lru_cache(None)
def zdjecie_bonnie(w=420, h=320):
    """Odbitka zdjęcia z Joplin: biała ramka, szare tło, Bonnie z cygarem (z arkusza lalki) przy błotniku Forda — w sepii."""
    im = Image.new("RGBA", (w, h), (244, 240, 230, 255))
    foto = Image.new("RGBA", (w - 40, h - 40), (150, 146, 138, 255))
    auto_ = ford("szary").img if hasattr(ford("szary"), "img") else None
    body = _korpus_img(spec("bonnie_cygaro"))
    bh = int((h - 50) * 1.0)
    body = body.resize((int(body.width * bh / body.height), bh), Image.LANCZOS)
    foto.alpha_composite(body, (int((w - 40) * 0.25), (h - 40) - bh + 10))
    g = np.asarray(foto.convert("L"), np.float32)
    sep = np.dstack([g * 1.05, g * 0.95, g * 0.8, np.full_like(g, 255)]).clip(0, 255).astype(np.uint8)
    im.alpha_composite(Image.fromarray(sep, "RGBA"), (20, 20))
    return Sprite(im, "zdjecie-bonnie", rim=2, clean=False)


@lru_cache(None)
def platek(kolor=(244, 200, 210)):
    """Płatek kwiatu (spadające płatki na cmentarzu w Alto, kwitnące drzewa w Grapevine)."""
    return Sprite(stack(40, 24, [(ell(20, 12, 18, 9), kolor)], seed=780), f"platek-{kolor}", rim=1, clean=False)


@lru_cache(None)
def teczka_akt(txt="BONNIE & CLYDE"):
    """Duża teczka akt Hamera z dużym napisem (markery reżysera 23.11, ujęcie „koniec”: „wjeżdża ta duża teczka z dużym napisem
    Bonnie & Clyde”, „większa teczka”)."""
    w, h = 420, 210
    parts = [(rect(8, 26, 412, 206), (196, 160, 100), dict(edge=2)), (rect(8, 10, 150, 36), (196, 160, 100)),
             (rect(40, 78, 380, 158), (240, 232, 214), dict(edge=2)),
             (glyphs(tr(txt), 40, FONT_PL, PL_IDX, (210, 120), "mm"), (120, 30, 26), dict(kind="gladki", rough=0.5))]
    return Sprite(stack(w, h, parts, seed=71), f"teczka-akt-{txt}", rim=2, clean=False)


@lru_cache(None)
def karta_akt(txt="BARROW · PARKER"):
    """Karta z aktami (marker reżysera 23.11: „powoli zjeżdża karta z ich aktami”): biała karta, nagłówek, wiersze pisma."""
    w, h = 300, 200
    parts = [(rect(4, 4, 296, 196), (244, 240, 228), dict(edge=2)), (rect(4, 4, 296, 44), (210, 70, 60)),
             (glyphs(tr(txt), 24, FONT_PL, PL_IDX, (150, 24), "mm"), (250, 246, 236), dict(kind="gladki", rough=0.4))]
    parts += [(rect(24, 62 + 22 * k, 276 - 40 * (k % 3), 66 + 22 * k), (90, 84, 78)) for k in range(6)]
    return Sprite(stack(w, h, parts, seed=73), f"karta-akt-{txt}", rim=2, clean=False)


@lru_cache(None)
def gra_postac(kto):
    """Pikselowa postać z gry (marker reżysera 23.11, ujęcie „gra”: „pikselowa Bonnie / Clyde wyskakuje z auta”)."""
    px = {"bonnie": ["..RRR.", ".RRRR.", ".YYYY.", ".YSSY.", ".YSSY.", "..BB..", ".BBBB.", "BBBBBB", ".BBBB.", ".S..S."],
          "clyde": ["..DD..", ".DDDD.", "DDDDDD", ".SSSS.", ".SSSS.", "..NN..", ".NNNN.", "NNNNNN", ".NNNN.", ".N..N."]}[kto]
    kol = {"R": (230, 60, 70), "Y": (250, 220, 80), "B": (80, 160, 240), "S": (250, 200, 160), "D": (50, 50, 60), "N": (60, 90, 200)}
    c = 24
    im = Image.new("RGBA", (len(px[0]) * c, len(px) * c), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y, row in enumerate(px):
        for x, ch in enumerate(row):
            if ch in kol:
                d.rectangle([x * c, y * c, x * c + c - 2, y * c + c - 2], fill=kol[ch] + (255,))
    return Sprite(im, f"gra-postac-{kto}", rim=0, clean=False)


@lru_cache(None)
def gra_piksele(pusty=False):
    """Gra wideo 2026 na ekranie kina: pikselowe auto i para uciekinierów w jaskrawych kolorach (pusty — auto bez nich)."""
    px = [
        "..........RRRRRR..........",
        ".........R.YY.BB.R........" if not pusty else ".........R.......R........",
        "........R..YY.BB..R......." if not pusty else "........R.........R.......",
        "..KKKKKKKKKKKKKKKKKKKKK...",
        ".KKKKKKKKKKKKKKKKKKKKKKKW.",
        ".KKKKKKKKKKKKKKKKKKKKKKKK.",
        "...GG............GG.......",
        "..GGGG..........GGGG......",
        "...GG............GG.......",
    ]
    kol = {"R": (230, 60, 70), "Y": (250, 220, 80), "B": (80, 160, 240), "K": (40, 200, 230), "W": (255, 250, 200), "G": (60, 60, 70)}
    c = 24
    im = Image.new("RGBA", (len(px[0]) * c, len(px) * c), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y, row in enumerate(px):
        for x, ch in enumerate(row):
            if ch in kol:
                d.rectangle([x * c, y * c, x * c + c - 2, y * c + c - 2], fill=kol[ch] + (255,))
    return Sprite(im, f"gra-piksele{'-pusty' if pusty else ''}", rim=0, clean=False)


# =====================================================================================================================
# ---------- część kaukaska (film „The Imam Who Fought Russia for 25 Years — and Ended Up in Dune”, 28.11.2026) ----------
# =====================================================================================================================

JEZYK = "en"
CZERN = (34, 32, 34)  # czarna czerkieska muridów
SREBRO = (206, 206, 198)
KOSC = (232, 222, 196)  # gazyry: kościane główki ładunków

BAZA.update(gazyry=False, kindzal=False, dluga=False, epolety=None, wiek=None)

_kapelusz_bc = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — nakrycia głowy tego filmu, reszta jak w „Bonnie and Clyde”
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    futro = dict(kind="gnieciony", contrast=1.5, edge=2)
    if k == "papacha":  # wysoka futrzana czapa górali
        parts += [(poly([(110, 102), (196, 102), (200, 56), (188, 40), (152, 34), (118, 40), (106, 56)]), c, futro),
                  (poly([(118, 44), (188, 44), (184, 54), (122, 54)]), _shade(c, 0.75))]
    elif k == "turban":  # papacha owinięta białym turbanem — znak imama (portrety Szamila z 1859)
        parts += [(poly([(116, 92), (190, 92), (192, 40), (180, 26), (152, 22), (126, 26), (114, 40)]), c, futro),
                  (poly([(104, 104), (202, 104), (206, 84), (198, 62), (152, 56), (108, 62), (100, 84)]), (244, 240, 228),
                   dict(kind="gladki", contrast=0.7, edge=2)),
                  (poly([(108, 80), (200, 70), (202, 78), (110, 90)]), (222, 216, 200)),
                  (poly([(102, 96), (204, 86), (204, 94), (104, 104)]), (222, 216, 200))]
    elif k == "furazka":  # biała letnia czapka piechoty rosyjskiej z daszkiem
        parts += [(poly([(108, 70), (200, 64), (196, 96), (114, 98)]), c, dict(edge=2)),
                  (rect(112, 86, 196, 98), (170, 40, 36)),
                  (poly([(162, 96), (222, 102), (216, 110), (170, 108)]), (24, 22, 22))]
    elif k == "czepiec":  # gruzińska lechaki: biały welon na głowie, spływa za plecy, aksamitna opaska z perłami na czole
        parts += [(poly([(108, 98), (112, 70), (138, 56), (176, 58), (196, 76), (198, 94), (176, 86), (124, 94), (118, 150),
                         (114, 240), (96, 272), (88, 210), (96, 140)]), (248, 246, 240), dict(kind="gladki", contrast=0.5, edge=2)),
                  (poly([(110, 96), (200, 88), (200, 100), (112, 108)]), c)]
    elif k == "kapelusz_damski":  # kapelusz z szerokim rondem (pisarka, 1960)
        parts += [(poly([(118, 92), (190, 92), (182, 62), (152, 54), (124, 62)]), c, dict(edge=2)),
                  (ell(153, 94, 66, 10), c, dict(edge=2)), (rect(118, 82, 190, 92), _shade(c, 0.7))]
    else:
        _kapelusz_bc(s, parts)


_korpus_img_bc = _korpus_img


def _korpus_img(s, seed_spec=None):  # noqa: F811 — dokłada długą suknię, gazyry, kindżał i epolety
    im = _korpus_img_bc(s, seed_spec)
    if not (s["dluga"] or s["gazyry"] or s["kindzal"] or s["epolety"]):
        return im
    k = s["szer"]
    w, h = im.size
    L = s["nogi"]
    X = lambda x: w / 2 + (x - 150) * k
    Y = lambda y: y + L if y >= BIODRO else y
    parts = []
    if s["dluga"]:  # suknia do ziemi (XIX w.): zakrywa nogi, spod spodu tylko czubki butów
        parts += [(poly([(X(98), Y(336)), (X(202), Y(336)), (X(236), Y(670)), (X(64), Y(670))]), s["dol"], dict(edge=2, shade=0.18)),
                  (poly([(X(96), Y(664)), (X(132), Y(664)), (X(132), Y(676)), (X(92), Y(676))]), s["buty"])]
    if s["gazyry"]:  # ładownice z kościanymi główkami na piersi czerkieski, po obu stronach
        for x0 in (100, 172):
            parts.append((poly([(X(x0), 226), (X(x0 + 30), 226), (X(x0 + 30), 292), (X(x0), 292)]), _shade(s["gora"], 0.8)))
            for n in range(5):
                parts.append((rect(X(x0 + 3 + n * 5.4), 214, X(x0 + 7.4 + n * 5.4), 234), KOSC, dict(kind="gladki", rough=0.4)))
    if s["kindzal"]:  # kindżał przy pasie, na środku przodu: rękojeść z głowicą, pochwa ze srebrnym okuciem
        parts += [(poly([(X(150), 330), (X(162), 330), (X(162), 352), (X(150), 352)]), (60, 46, 38)),
                  (ell(X(156), 326, 9, 7), SREBRO),
                  (poly([(X(147), 352), (X(165), 352), (X(162), 452), (X(156), 466), (X(150), 452)]), (40, 34, 30), dict(edge=1)),
                  (poly([(X(149), 438), (X(163), 438), (X(156), 466)]), SREBRO)]
    if s["epolety"]:
        for x0 in (90, 176):
            parts += [(poly([(X(x0), 204), (X(x0 + 36), 204), (X(x0 + 40), 220), (X(x0 - 4), 220)]), s["epolety"]),
                      (rect(X(x0 - 2), 218, X(x0 + 38), 226), _shade(s["epolety"], 0.8))]
    over_ = stack(w, h, parts, seed=37 + len(parts))
    im = im.copy()
    im.alpha_composite(over_)
    return im


LALKI.update({
    # Szamil: orli profil, czarna broda (siwa od kapitulacji), papacha z białym turbanem, czarna czerkieska z gazyrami, kindżał
    "szamil": dict(fryzura="krotkie", wlosy=(40, 32, 28), broda=True, wasy=True, kapelusz="turban", kapelusz_kolor=(46, 40, 36),
                   stroj="plaszcz", gora=CZERN, dol=(46, 42, 40), koszula=(110, 84, 60), krawat=None, buty=(28, 24, 22),
                   gazyry=True, kindzal=True, pas=(70, 64, 56)),
    "szamil_stary": dict(fryzura="krotkie", wlosy=(214, 210, 204), broda=True, wasy=True, kapelusz="turban",
                         kapelusz_kolor=(46, 40, 36), stroj="plaszcz", gora=CZERN, dol=(46, 42, 40), koszula=(110, 84, 60),
                         krawat=None, buty=(28, 24, 22), gazyry=True, pas=(70, 64, 56)),
    "murid": dict(wlosy=(44, 34, 30), broda=True, wasy=True, kapelusz="papacha", kapelusz_kolor=(36, 32, 30), stroj="plaszcz",
                  gora=CZERN, dol=(40, 38, 36), koszula=(96, 74, 56), krawat=None, buty=(28, 24, 22), gazyry=True, kindzal=True,
                  pas=(70, 64, 56)),
    "murid2": dict(wlosy=(70, 50, 36), wasy=True, kapelusz="papacha", kapelusz_kolor=(60, 52, 46), stroj="plaszcz",
                   gora=(58, 54, 56), dol=(40, 38, 36), koszula=(120, 92, 64), krawat=None, buty=(28, 24, 22), gazyry=True,
                   kindzal=True, pas=(70, 64, 56)),
    "murid3": dict(wlosy=(30, 26, 24), broda=True, wasy=True, kapelusz="papacha", kapelusz_kolor=(196, 190, 180), stroj="plaszcz",
                   gora=(44, 42, 46), dol=(40, 38, 36), koszula=(96, 74, 56), krawat=None, buty=(28, 24, 22), gazyry=True,
                   kindzal=True, pas=(70, 64, 56)),
    "ghazi": dict(wlosy=(40, 32, 28), wasy=True, kapelusz="papacha", kapelusz_kolor=(36, 32, 30), stroj="plaszcz",
                  gora=(84, 80, 86), dol=(40, 38, 36), koszula=(120, 92, 64), krawat=None, buty=(28, 24, 22), gazyry=True,
                  kindzal=True, pas=(70, 64, 56)),
    "mysliwy": dict(wlosy=(80, 60, 44), broda=True, kapelusz="papacha", kapelusz_kolor=(150, 140, 126), stroj="plaszcz",
                    gora=(120, 92, 62), dol=(90, 72, 54), koszula=(170, 150, 120), krawat=None, buty=(50, 38, 30), pas=(70, 60, 50)),
    # Dżamaluddin: chłopiec w papasze (1839), kadet, oficer z wąsikiem (ta sama twarz), po wymianie czarna czerkieska
    "dzamal_maly": dict(wlosy=(40, 32, 28), kapelusz="papacha", kapelusz_kolor=(60, 50, 44), stroj="plaszcz", gora=(126, 92, 60),
                        dol=(80, 64, 50), koszula=(200, 180, 150), krawat=None, buty=(40, 32, 26), szer=0.92),
    "dzamal_kadet": dict(wlosy=(40, 32, 28), fryzura="zaczesane", kapelusz="czapka", kapelusz_kolor=(40, 46, 70), stroj="mundur",
                         gora=(40, 46, 70), dol=(40, 46, 70), koszula=(200, 40, 40), krawat=None, buty=(24, 22, 22), pas=(236, 232, 220),
                         szer=0.94),
    "dzamal_oficer": dict(wlosy=(40, 32, 28), fryzura="zaczesane", wasy=True, kapelusz="czapka", kapelusz_kolor=(40, 58, 48),
                          stroj="mundur", gora=(40, 58, 48), dol=(40, 46, 52), koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22),
                          epolety=GOLD, pas=(236, 232, 220)),
    "dzamal_gorski": dict(wlosy=(40, 32, 28), fryzura="zaczesane", wasy=True, kapelusz="papacha", kapelusz_kolor=(36, 32, 30),
                          stroj="plaszcz", gora=CZERN, dol=(40, 38, 36), koszula=(96, 74, 56), krawat=None, buty=(28, 24, 22),
                          gazyry=True, pas=(70, 64, 56)),
    # strona rosyjska
    "zolnierz": dict(wlosy=(110, 84, 56), wasy=True, kapelusz="furazka", kapelusz_kolor=(236, 234, 226), stroj="mundur",
                     gora=(232, 228, 216), dol=(60, 70, 64), koszula=(200, 50, 44), krawat=None, buty=(28, 24, 22), pas=(40, 34, 30)),
    "zolnierz2": dict(wlosy=(150, 110, 70), kapelusz="furazka", kapelusz_kolor=(236, 234, 226), stroj="mundur", gora=(70, 88, 70),
                      dol=(60, 70, 64), koszula=(200, 50, 44), krawat=None, buty=(28, 24, 22), pas=(40, 34, 30)),
    "oficer_ros": dict(wlosy=(90, 70, 50), wasy=True, kapelusz="czapka", kapelusz_kolor=(40, 58, 48), stroj="mundur",
                       gora=(40, 58, 48), dol=(40, 46, 52), koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD),
    "bariatinski": dict(wlosy=(120, 96, 70), wasy=True, kapelusz="czapka", kapelusz_kolor=(236, 234, 226), stroj="mundur",
                        gora=(36, 52, 44), dol=(170, 40, 40), koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD,
                        pas=GOLD, szer=1.06),
    "car": dict(fryzura="lysy", wlosy=(140, 110, 80), wasy=True, stroj="mundur", gora=(36, 46, 76), dol=(236, 232, 220),
                koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD, pas=GOLD, odznaka=True, szer=1.04),
    # warianty do grup — w jednym kadrze żadne dwie postacie nie są tą samą wycinanką (Wytyczne 1.6)
    "murid4": dict(wlosy=(90, 64, 44), broda=True, kapelusz="papacha", kapelusz_kolor=(110, 96, 84), stroj="plaszcz", gora=(70, 60, 54),
                   dol=(40, 38, 36), koszula=(140, 110, 70), krawat=None, buty=(28, 24, 22), gazyry=True, kindzal=True, pas=(70, 64, 56),
                   szer=1.06),
    "murid5": dict(wlosy=(24, 22, 22), wasy=True, kapelusz="papacha", kapelusz_kolor=(24, 22, 22), stroj="plaszcz", gora=(96, 90, 80),
                   dol=(40, 38, 36), koszula=(80, 70, 60), krawat=None, buty=(28, 24, 22), gazyry=True, kindzal=True, pas=(70, 64, 56),
                   szer=0.94),
    "zolnierz3": dict(wlosy=(60, 46, 36), broda=True, wasy=True, kapelusz="furazka", kapelusz_kolor=(236, 234, 226), stroj="mundur",
                      gora=(232, 228, 216), dol=(60, 70, 64), koszula=(200, 50, 44), krawat=None, buty=(28, 24, 22), pas=(40, 34, 30),
                      szer=1.05),
    "zolnierz4": dict(wlosy=(190, 150, 100), kapelusz="furazka", kapelusz_kolor=(236, 234, 226), stroj="mundur", gora=(70, 88, 70),
                      dol=(60, 70, 64), koszula=(200, 50, 44), krawat=None, buty=(28, 24, 22), pas=(40, 34, 30), szer=0.95),
    "zolnierz5": dict(wlosy=(40, 32, 28), wasy=True, kapelusz="furazka", kapelusz_kolor=(236, 234, 226), stroj="mundur", gora=(226, 224, 214),
                      dol=(60, 70, 64), koszula=(200, 50, 44), krawat=None, buty=(28, 24, 22), pas=(40, 34, 30), szer=0.98),
    "zolnierz6": dict(wlosy=(120, 90, 60), broda=True, kapelusz="furazka", kapelusz_kolor=(236, 234, 226), stroj="mundur", gora=(64, 80, 66),
                      dol=(60, 70, 64), koszula=(200, 50, 44), krawat=None, buty=(28, 24, 22), pas=(40, 34, 30), szer=1.03),
    "oficer_ros2": dict(wlosy=(60, 46, 36), wasy=True, broda=True, kapelusz="czapka", kapelusz_kolor=(236, 234, 226), stroj="mundur",
                        gora=(232, 228, 216), dol=(40, 46, 52), koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD),
    "oficer_ros3": dict(wlosy=(170, 130, 90), kapelusz="czapka", kapelusz_kolor=(40, 46, 70), stroj="mundur", gora=(40, 46, 70),
                        dol=(40, 46, 52), koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=SREBRO, szer=1.05),
    "oficer_ros4": dict(wlosy=(200, 196, 190), wasy=True, fryzura="lysy", stroj="mundur", gora=(40, 58, 48), dol=(170, 40, 40),
                        koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD, szer=1.08),
    "dama2": dict(kobieta=True, wlosy=(60, 44, 32), fryzura="kok", stroj="sukienka", gora=(150, 170, 200), dol=(150, 170, 200),
                  kolnierzyk=(250, 244, 232), dluga=True, buty=(60, 40, 30)),
    "dama3": dict(kobieta=True, wlosy=(210, 170, 110), fryzura="fala", stroj="sukienka", gora=(196, 120, 130), dol=(196, 120, 130),
                  kolnierzyk=(250, 244, 232), dluga=True, buty=(60, 40, 30)),
    "woznica": dict(wlosy=(110, 84, 56), broda=True, kapelusz="kaszkiet", kapelusz_kolor=(80, 64, 50), stroj="plaszcz",
                    gora=(110, 86, 60), dol=(70, 60, 50), koszula=(200, 180, 150), krawat=None, buty=(40, 32, 26)),
    # Cinandali: księżne w czepcach (lechaki) i długich sukniach, dzieci, guwernantka
    "anna": dict(kobieta=True, wlosy=(40, 30, 26), fryzura="fala", kapelusz="czepiec", kapelusz_kolor=(40, 30, 40), stroj="sukienka",
                 gora=(112, 36, 44), dol=(112, 36, 44), kolnierzyk=(240, 232, 214), dluga=True, buty=(40, 30, 26)),
    "warwara": dict(kobieta=True, wlosy=(50, 38, 30), fryzura="fala", kapelusz="czepiec", kapelusz_kolor=(40, 30, 40), stroj="sukienka",
                    gora=(78, 76, 92), dol=(78, 76, 92), kolnierzyk=(240, 232, 214), dluga=True, buty=(40, 30, 26)),
    "guwernantka": dict(kobieta=True, wlosy=(120, 90, 60), fryzura="kok", stroj="sukienka", gora=(60, 60, 64), dol=(60, 60, 64),
                        kolnierzyk=(244, 240, 230), dluga=True, buty=(40, 30, 26)),
    "dziecko_g": dict(kobieta=True, wlosy=(60, 44, 32), fryzura="loki", stroj="sukienka", gora=(236, 226, 206), dol=(236, 226, 206),
                      kolnierzyk=(250, 246, 236), pas=(112, 36, 44), szer=0.92),
    "dziecko_g2": dict(wlosy=(60, 44, 32), stroj="koszula", koszula=(200, 214, 226), gora=(200, 214, 226), dol=(60, 66, 80),
                       krawat=None, buty=(40, 30, 26), szer=0.92),
    "dama": dict(kobieta=True, wlosy=(150, 110, 70), fryzura="kok", stroj="sukienka", gora=(222, 196, 168), dol=(222, 196, 168),
                 kolnierzyk=(250, 244, 232), dluga=True, buty=(60, 40, 30)),
    # 1960–1965: pisarka i autor Diuny
    "blanch": dict(kobieta=True, wlosy=(110, 76, 50), fryzura="fala", kapelusz="kapelusz_damski", kapelusz_kolor=(60, 84, 110),
                   stroj="sukienka", gora=(92, 116, 140), dol=(92, 116, 140), kolnierzyk=(240, 236, 226)),
    "herbert": dict(wlosy=(110, 84, 64), fryzura="krotkie", broda=True, wasy=True, okulary=True, stroj="koszula",
                    koszula=(150, 120, 90), gora=(150, 120, 90), dol=(70, 66, 62), krawat=None, buty=(40, 32, 26)),
})


# ---------- teksty na kartach (maszynopis) ----------

FONT_MASZ = next((p for p in ("/System/Library/Fonts/Supplemental/Courier New Bold.ttf", "C:/Windows/Fonts/courbd.ttf",
                              "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf") if Path(p).exists()), FONT_PL)


def _maszynopis(lines, size, w, h, kolor=INK, y0=None):
    """Kształt tekstu z maszyny do pisania (wiersze wyśrodkowane)."""
    f = ImageFont.truetype(FONT_MASZ, int(size * 2))
    lh = size * 1.35
    y0 = h / 2 - lh * (len(lines) - 1) / 2 if y0 is None else y0

    def draw(d, sc):
        for n, ln in enumerate(lines):
            d.text((w / 2 * sc, (y0 + n * lh) * sc), ln, font=ImageFont.truetype(FONT_MASZ, int(size * sc)), fill=255, anchor="mm")
    return draw


from PIL import ImageFont  # noqa: E402


@lru_cache(None)
def karta(tekst, podpis="", stara=False, w=960, h=300):
    """Karta z maszynopisem: biała (Diuna, 1965) albo pożółkła z plamami (książka z 1960). tekst — wiersze rozdzielone „|”."""
    tlo = (226, 204, 150) if stara else (246, 242, 232)
    lines = tekst.split("|")
    parts = [(poly([(6, 8), (w - 8, 4), (w - 4, h - 8), (4, h - 4)]), tlo, dict(kind="gladki", edge=4, contrast=1.4 if stara else 0.8)),
             (_maszynopis(lines, 42, w, h - 50), (36, 30, 28), dict(kind="gladki", rough=0.4))]
    if podpis:
        parts.append((_maszynopis([podpis], 30, w, h, y0=h - 46), (110, 60, 40), dict(kind="gladki", rough=0.4)))
    if stara:
        parts += [(ell(w * 0.82, h * 0.22, 40, 26), _shade(tlo, 0.88), dict(kind="gnieciony")),
                  (ell(w * 0.12, h * 0.78, 30, 20), _shade(tlo, 0.9), dict(kind="gnieciony"))]
    return Sprite(stack(w, h, parts, seed=len(tekst) + (7 if stara else 3)), f"karta-{tekst[:20]}-{stara}", rim=2, clean=False)


@lru_cache(None)
def slowo(txt, size=64, kolor=(244, 232, 200), farba=(46, 30, 24)):
    """Duża karta ze słowem z Diuny (KANLY, KINDJAL…) — zjeżdża na nitce jak zawieszka."""
    f = ImageFont.truetype(FONT_PL, size, index=PL_IDX)
    tw = int(f.getlength(txt) + 4 * len(txt))
    w, h = tw + 110, size + 70
    parts = [(poly([(6, 6), (w - 6, 4), (w - 4, h - 6), (4, h - 4)]), kolor, dict(kind="gladki", edge=4, contrast=1.2)),
             (poly([(16, 16), (w - 16, 14), (w - 14, h - 16), (14, h - 14)]), _shade(kolor, 0.9)),
             (glyphs(txt, size, FONT_PL, PL_IDX, (w / 2, h / 2 + 2), "mm"), farba, dict(kind="gladki", rough=0.5))]
    return Sprite(stack(w, h, parts, seed=len(txt) * 13), f"slowo-{txt}", rim=2, clean=False)


@lru_cache(None)
def okladka():
    """Okładka „The Sabres of Paradise · 1960”: płótno w kolorze wina, góry i dwie skrzyżowane szable (rysunek własny)."""
    w, h = 620, 860
    parts = [(rect(8, 8, w - 8, h - 8), (120, 40, 44), dict(kind="gladki", edge=5, contrast=1.1)),
             (rect(40, 40, w - 40, h - 40), (136, 50, 52)),
             (poly([(60, 640), (170, 470), (240, 540), (330, 400), (420, 520), (480, 450), (560, 640)]), (224, 204, 160)),
             (poly([(300, 420), (330, 400), (360, 425), (345, 440), (315, 438)]), (250, 246, 236)),
             (_band((150, 600), (470, 300), 12), SREBRO), (_band((470, 600), (150, 300), 12), SREBRO),
             (rect(132, 590, 176, 616), GOLD), (rect(444, 590, 488, 616), GOLD),
             (glyphs("THE SABRES", 58, FONT_PL, PL_IDX, (w / 2, 130), "mm"), (240, 222, 170)),
             (glyphs("OF PARADISE", 58, FONT_PL, PL_IDX, (w / 2, 200), "mm"), (240, 222, 170)),
             (glyphs("1960", 50, FONT_PL, PL_IDX, (w / 2, 740), "mm"), (240, 222, 170))]
    return Sprite(stack(w, h, parts, seed=71), "okladka", rim=2, clean=False)


# ---------- krajobraz: Kaukaz, pustynia ----------

GORY = {  # (wysokość arkusza, wierzchołki x co 100 px jako wysokość, barwa skały, śnieg)
    "dal": (520, [120, 300, 180, 420, 260, 480, 300, 360, 200, 440, 280, 380, 160, 330, 220, 400, 260, 300, 180, 340, 200], (152, 162, 180), 0.32),
    "srodek": (460, [90, 220, 140, 330, 200, 280, 380, 240, 160, 300, 210, 360, 190, 250, 320, 180, 260, 140, 230, 170, 110],
               (122, 112, 104), 0.25),
    "blisko": (360, [60, 140, 90, 200, 150, 120, 210, 170, 110, 190, 130, 220, 160, 120, 180, 100, 150, 90, 170, 120, 80], (98, 88, 78), 0.0),
}


@lru_cache(None)
def gory(which, seed=0):
    """Pasmo gór Kaukazu: postrzępione szczyty, na wyższych śnieg (biała bibuła); szerokość 2000."""
    h, szczyty, kolor, snieg = GORY[which]
    r = random.Random(seed + len(which))
    w = 2000
    pts = [(0, h)]
    for n, v in enumerate(szczyty):
        x = n * w / (len(szczyty) - 1)
        y = h - v * (h / 500) - r.uniform(-12, 12)
        pts.append((x, y))
        if n < len(szczyty) - 1:
            pts.append((x + 50, y + r.uniform(30, 90)))
    pts.append((w, h))
    parts = [(poly(pts), kolor, dict(edge=3, shade=0.18, contrast=1.1))]
    for n in range(1, len(pts) - 2, 2):
        x, y = pts[n]
        if snieg and (h - y) > h * (0.55 if which == "dal" else 0.62):
            parts.append((poly([(x - 46, y + 56), (x, y), (x + 46, y + 56), (x + 18, y + 44), (x - 4, y + 64), (x - 22, y + 48)]),
                          (246, 246, 244), dict(kind="gladki", contrast=0.6)))
        parts.append((poly([(x, y), (x + 14, y + 4), (pts[n + 1][0] - 10, pts[n + 1][1]), (pts[n + 1][0], pts[n + 1][1] + 160)]),
                      _shade(kolor, 0.86)))
    return Sprite(stack(w, h, parts, seed=seed + 300), f"gory-{which}-{seed}", rim=3, clean=False)


@lru_cache(None)
def wydma(v=0):
    """Wydma z piasku (Arrakis po lewej stronie sceny): miękki grzbiet, jasna grań, cień po zawietrznej."""
    w, h = 1300, 420
    r = random.Random(v)
    top = [(x, 230 - 150 * math.exp(-((x - 520 - 60 * v) / 300) ** 2) + 18 * math.sin(x / 140 + v) + r.uniform(-3, 3)) for x in range(0, w + 20, 20)]
    parts = [(poly(top + [(w, h), (0, h)]), (214, 172, 104), dict(kind="gladki", edge=3, contrast=0.9, shade=0.12))]
    grz = [p for p in top if p[0] >= 520 + 60 * v]
    parts.append((poly(grz + [(w, h), (520 + 60 * v, h)]), (186, 140, 80), dict(kind="gladki", contrast=0.7)))
    for n in range(5):
        y0 = 260 + n * 30
        parts.append((poly([(80 + n * 90, y0), (420 + n * 120, y0 - 14), (430 + n * 120, y0 - 8), (90 + n * 90, y0 + 6)]), (232, 196, 132)))
    return Sprite(stack(w, h, parts, seed=50 + v), f"wydma-{v}", rim=3, clean=False)


@lru_cache(None)
def skala():
    """Skała Achulgo: stromy blok nad zakolem rzeki, płaski szczyt pod twierdzę."""
    w, h = 760, 620
    parts = [(poly([(40, h), (90, 300), (150, 160), (220, 110), (560, 100), (630, 160), (680, 330), (720, h)]), (150, 128, 100),
              dict(edge=3, shade=0.2, contrast=1.2)),
             (poly([(150, 160), (220, 110), (300, 200), (260, 420), (180, h)]), (128, 108, 86)),
             (poly([(560, 100), (630, 160), (680, 330), (600, 300), (520, 160)]), (170, 148, 118))]
    for n in range(7):
        parts.append((_band((160 + n * 70, 260 + (n % 3) * 70), (200 + n * 70, 420 + (n % 2) * 80), 6), (118, 98, 78)))
    return Sprite(stack(w, h, parts, seed=61), "skala", rim=3, clean=False)


@lru_cache(None)
def twierdza():
    """Kamienna twierdza na skale: mury z blankami, dwie baszty, wąskie strzelnice."""
    w, h = 540, 260
    kam = (184, 166, 134)
    parts = [(poly([(20, h), (20, 120), (520, 120), (520, h)]), kam, dict(edge=2, shade=0.15))]
    for x in range(20, 520, 40):
        parts.append((rect(x, 100, x + 24, 124), kam))
    for x0 in (40, 400):
        parts += [(rect(x0, 30, x0 + 100, h), _shade(kam, 0.94), dict(edge=2)), (poly([(x0 - 8, 36), (x0 + 108, 36), (x0 + 50, 0)]), (140, 110, 84))]
        for yy in (80, 150):
            parts.append((rect(x0 + 44, yy, x0 + 56, yy + 30), (50, 40, 34)))
    for x in range(170, 380, 60):
        parts.append((rect(x, 160, x + 10, 190), (50, 40, 34)))
    return Sprite(stack(w, h, parts, seed=63), "twierdza", rim=2, clean=False)


@lru_cache(None)
def aul(v=0):
    """Auł: kamienne domy z płaskimi dachami stopniami na zboczu, ciemne okienka, mały minaret."""
    r = random.Random(v)
    w, h = 900, 420
    parts = [(poly([(0, h), (0, 300), (300, 220), (600, 140), (900, 120), (900, h)]), (140, 122, 98), dict(edge=3, shade=0.15))]
    domy = []
    for n in range(9):
        x = 40 + n * 96 + r.uniform(-10, 10)
        y = 330 - n * 22 + r.uniform(-14, 14)
        dw, dh = r.uniform(80, 110), r.uniform(60, 90)
        domy.append((x, y, dw, dh))
    for x, y, dw, dh in domy:
        kol = _shade((196, 178, 148), r.uniform(0.86, 1.05))
        parts += [(rect(x, y - dh, x + dw, y), kol, dict(edge=2)), (rect(x - 4, y - dh - 8, x + dw + 4, y - dh + 2), _shade(kol, 0.75)),
                  (rect(x + dw * 0.3, y - dh * 0.6, x + dw * 0.3 + 12, y - dh * 0.6 + 16), (60, 46, 38))]
    mx = domy[5][0] + 40
    parts += [(rect(mx, 60, mx + 22, domy[5][1] - domy[5][3]), (214, 200, 170), dict(edge=2)), (poly([(mx - 6, 64), (mx + 28, 64), (mx + 11, 30)]), (120, 140, 110))]
    return Sprite(stack(w, h, parts, seed=80 + v), f"aul-{v}", rim=2, clean=False)


@lru_cache(None)
def rzeka(noc=False):
    """Rzeka górska: pas wody z jaśniejszymi falami (Achulgo nocą, Miczik w marcu)."""
    w, h = 2000, 170
    woda = (54, 74, 104) if noc else (98, 138, 156)
    parts = [(poly([(0, 30), (w, 10), (w, h), (0, h)]), woda, dict(kind="gladki", edge=2, contrast=0.8))]
    r = random.Random(3)
    for n in range(26):
        x, y = r.uniform(0, w), r.uniform(40, 150)
        parts.append((poly([(x, y), (x + 70, y - 6), (x + 140, y), (x + 70, y + 4)]), _shade(woda, 1.35)))
    return Sprite(stack(w, h, parts, seed=90 + noc), f"rzeka-{noc}", rim=2, clean=False)


@lru_cache(None)
def brzeg(strona=1):
    """Kamienisty brzeg z trawą (wymiana na rzece)."""
    w, h = 900, 200
    parts = [(poly([(0, 60), (900, 30), (900, h), (0, h)]), (128, 120, 92), dict(edge=2, shade=0.15))]
    r = random.Random(strona)
    for n in range(18):
        x, y = r.uniform(20, 880), r.uniform(70, 180)
        parts.append((ell(x, y, r.uniform(12, 30), r.uniform(8, 16)), (166, 158, 144)))
    im = stack(w, h, parts, seed=95 + strona)
    if strona < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return Sprite(im, f"brzeg-{strona}", rim=2, clean=False)


# ---------- Gruzja (Cinandali), Petersburg ----------

@lru_cache(None)
def dwor():
    """Dwór w Cinandali: dwupiętrowy, jasne mury, drewniany balkon z łukami, czerwony dach."""
    w, h = 820, 520
    sciana, drewno = (232, 220, 196), (130, 84, 54)
    parts = [(rect(40, 150, 780, h), sciana, dict(edge=2, shade=0.1)), (poly([(10, 160), (410, 40), (810, 160)]), (166, 70, 52), dict(edge=2)),
             (rect(40, 300, 780, 320), drewno), (rect(40, 300, 780, 312), _shade(drewno, 1.2))]
    for n in range(7):
        x = 80 + n * 100
        parts += [(poly([(x, 300), (x, 200), (x + 40, 178), (x + 80, 200), (x + 80, 300)]), (90, 120, 140)),
                  (rect(x - 8, 180, x + 2, 300), drewno), (rect(x + 82, 180, x + 92, 300), drewno)]
        parts.append((rect(x + 10, 360, x + 60, 460), (90, 120, 140)))
    for x in range(40, 780, 18):
        parts.append((rect(x, 270, x + 6, 300), drewno))
    return Sprite(stack(w, h, parts, seed=101), "dwor", rim=2, clean=False)


@lru_cache(None)
def winnica(v=0):
    """Rząd winorośli na palikach (zielone kiście, fioletowe grona)."""
    w, h = 1000, 220
    r = random.Random(v)
    parts = []
    for n in range(12):
        x = 30 + n * 82
        parts.append((rect(x - 3, 60, x + 3, h), (110, 80, 54)))
        for k in range(4):
            parts.append((ell(x + r.uniform(-30, 30), 70 + r.uniform(-30, 40), r.uniform(26, 40), r.uniform(20, 30)), _shade((88, 126, 64), r.uniform(0.85, 1.1))))
        parts.append((ell(x + 12, 112, 9, 14), (96, 50, 96)))
    parts.append((rect(0, 96, w, 100), (110, 80, 54)))
    return Sprite(stack(w, h, parts, seed=110 + v), f"winnica-{v}", rim=2, clean=False)


@lru_cache(None)
def mur(w=1400, h=120):
    """Kamienny mur (winnica w Cinandali)."""
    r = random.Random(7)
    parts = [(rect(0, 10, w, h), (170, 154, 126), dict(edge=2, shade=0.15))]
    for n in range(int(w / 60)):
        for row in range(2):
            x = n * 60 + (30 if row else 0) + r.uniform(-6, 6)
            parts.append((ell(x, 40 + row * 44, 26, 16), _shade((170, 154, 126), r.uniform(0.85, 1.1))))
    return Sprite(stack(w, h, parts, seed=120), "mur", rim=2, clean=False)


@lru_cache(None)
def iglice():
    """Panorama Petersburga: złote iglice (Admiralicja, Twierdza Pietropawłowska), kopuła, niskie fasady w śniegu."""
    w, h = 1600, 520
    fas = (214, 196, 164)
    parts = [(rect(0, 360, w, h), fas, dict(edge=2, shade=0.1))]
    for n in range(14):
        x = n * 115
        parts.append((rect(x + 10, 330 + (n % 3) * 10, x + 105, 360), _shade(fas, 0.9 + 0.05 * (n % 2))))
        for k in range(3):
            parts.append((rect(x + 20 + k * 28, 380, x + 34 + k * 28, 410), (90, 100, 120)))
    for cx, top in ((380, 20), (1180, 60)):
        parts += [(rect(cx - 50, 250, cx + 50, 362), (232, 214, 170), dict(edge=2)), (rect(cx - 22, 180, cx + 22, 252), GOLD),
                  (poly([(cx - 14, 182), (cx + 14, 182), (cx, top)]), GOLD)]
    parts += [(ell(800, 260, 90, 80), (196, 170, 100)), (rect(720, 260, 880, 362), (226, 210, 176), dict(edge=2)),
              (poly([(796, 184), (804, 184), (800, 130)]), GOLD)]
    parts.append((rect(0, 470, w, h), (244, 244, 240), dict(kind="gladki", contrast=0.5)))
    return Sprite(stack(w, h, parts, seed=130), "iglice", rim=2, clean=False)


@lru_cache(None)
def sala():
    """Sala balowa: jasna ściana, wysokie okna z zasłonami, kolumny, posadzka (tło na planie miasta)."""
    w, h = 2000, 900
    parts = [(rect(0, 0, w, h), (232, 214, 180), dict(kind="gladki", contrast=0.7))]
    for n in range(6):
        x = 120 + n * 330
        parts += [(rect(x, 140, x + 150, 620), (176, 196, 210)), (rect(x - 30, 120, x + 10, 640), (160, 40, 44)),
                  (rect(x + 140, 120, x + 180, 640), (160, 40, 44)), (rect(x + 230, 60, x + 290, 760), (244, 236, 220), dict(edge=2)),
                  (rect(x + 220, 60, x + 300, 90), GOLD), (rect(x + 220, 730, x + 300, 760), GOLD)]
    parts.append((rect(0, 760, w, h), (150, 110, 74)))
    for n in range(40):
        parts.append((poly([(n * 50, 760), (n * 50 + 25, 760), (n * 50 - 40, h), (n * 50 - 65, h)]), (130, 92, 62)))
    return Sprite(stack(w, h, parts, seed=140), "sala", rim=2, clean=False)


@lru_cache(None)
def zyrandol():
    w, h = 420, 320
    parts = [(rect(204, 0, 216, 90), GOLD), (ell(210, 170, 170, 40), GOLD, dict(edge=2)), (ell(210, 200, 120, 30), _shade(GOLD, 0.85))]
    for n in range(9):
        x = 50 + n * 40
        parts += [(rect(x - 4, 110, x + 4, 150), (250, 246, 236)), (ell(x, 104, 6, 10), (255, 210, 120))]
    for n in range(7):
        parts.append((ell(80 + n * 43, 240 + (n % 2) * 20, 6, 14), (220, 236, 246)))
    return Sprite(stack(w, h, parts, seed=141), "zyrandol", rim=2, clean=False)


# ---------- rekwizyty ----------

_REK_IMG = {}  # arkusze rekwizytów (PIL) — uklad.Ark liczy z nich punkty chwytu i dno (Wytyczne 1.28, 1.32)


def _rek(name, w, h, parts, seed=0, dziura=None, owal=None):
    """Rekwizyt sklejony z kawałków; dziura — prostokąt (x0, y0, x1, y1) wycięty w arkuszu (okno, przez które widać to,
    co za rzeczą — Wytyczne 1.1); owal — to samo, ale owalny otwór (dziupla)."""
    img = stack(w, h, parts, seed=seed or len(name) * 7)
    if dziura or owal:
        a = img.getchannel("A")
        if dziura:
            a.paste(0, tuple(int(v) for v in dziura))
        if owal:
            ImageDraw.Draw(a).ellipse(tuple(int(v) for v in owal), fill=0)
        img.putalpha(a)
    _REK_IMG[name] = img
    return Sprite(img, f"kz-{name}", rim=2, clean=False)


def rek_kz_img(key):
    rek_kz(key)
    return _REK_IMG[key]


@lru_cache(None)
def rek_kz(key):
    """Rekwizyty tego filmu (arkusze w pikselach; kotwice podane przy użyciu w ujęciach)."""
    if key == "kindzal":  # pionowo, ostrzem w dół: głowica (0.5, 0.04)
        return _rek(key, 80, 420, [(ell(40, 16, 18, 14), SREBRO), (rect(30, 24, 50, 120), (70, 52, 40)), (rect(10, 116, 70, 132), SREBRO),
                                   (poly([(24, 132), (56, 132), (52, 360), (40, 414), (28, 360)]), (214, 218, 222), dict(kind="gladki")),
                                   (_band((40, 140), (40, 380), 3), (170, 176, 184))])
    if key == "karabin":  # karabin skałkowy z bagnetem, poziomo lufą w prawo; chwyt (0.3, 0.55) jak w poprzednich filmach
        return _rek(key, 520, 90, [(poly([(10, 44), (150, 36), (170, 60), (20, 70)]), (110, 76, 48), dict(edge=2)),
                                   (rect(150, 38, 420, 50), (58, 56, 58), dict(kind="gladki")), (rect(200, 50, 240, 58), (150, 120, 70)),
                                   (poly([(420, 42), (512, 40), (420, 48)]), (210, 214, 218), dict(kind="gladki"))])
    if key == "szabla":
        return _rek(key, 520, 90, [(rect(10, 34, 110, 54), (70, 52, 40)), (rect(100, 24, 116, 64), SREBRO),
                                   (poly([(116, 36), (360, 30), (480, 50), (510, 76), (470, 60), (360, 46), (116, 52)]), (214, 218, 222), dict(kind="gladki"))])
    if key == "choragiew":  # czarna chorągiew na drzewcu: drzewce (0.06, 1.0)
        return _rek(key, 360, 520, [(rect(14, 0, 26, 520), (110, 80, 54)), (ell(20, 8, 12, 12), SREBRO),
                                    (poly([(26, 24), (340, 40), (300, 120), (346, 200), (26, 190)]), (28, 26, 28), dict(edge=2, shade=0.2)),
                                    (ell(170, 110, 30, 30), (70, 120, 80))])
    if key == "flaga_biala":
        return _rek(key, 300, 420, [(rect(10, 0, 22, 420), (110, 80, 54)),
                                    (poly([(22, 18), (280, 30), (250, 90), (290, 150), (22, 140)]), (248, 246, 238), dict(kind="gladki", edge=2))])
    if key == "armata":
        return _rek(key, 420, 220, [(poly([(60, 90), (380, 40), (396, 76), (70, 130)]), (56, 56, 60), dict(kind="gladki", edge=2)),
                                    (ell(130, 160, 56, 56), (110, 80, 54)), (ell(130, 160, 18, 18), (70, 52, 40)),
                                    (poly([(40, 120), (260, 110), (250, 140), (30, 150)]), (120, 86, 56))])
    if key == "drabina":
        p = [(_band((20, 0), (40, 600), 12), (130, 96, 60)), (_band((120, 0), (140, 600), 12), (130, 96, 60))]
        p += [(_band((24 + k * 2, 30 + k * 60), (126 + k * 2, 30 + k * 60), 8), (150, 112, 72)) for k in range(10)]
        return _rek(key, 160, 600, p)
    if key == "tratwa":
        p = [(rect(0, 120, 520, 160), (150, 116, 72), dict(edge=2))] + [(rect(n * 52, 116, n * 52 + 6, 164), (120, 90, 56)) for n in range(10)]
        for x in (90, 250, 410):  # słomiane kukły w papachach
            p += [(poly([(x - 34, 122), (x + 34, 122), (x + 24, 40), (x - 24, 40)]), (210, 182, 110), dict(kind="gnieciony")),
                  (ell(x, 26, 22, 24), (220, 194, 120), dict(kind="gnieciony")), (rect(x - 24, -4, x + 24, 14), (40, 36, 34))]
        return _rek(key, 520, 170, [(f, c, *o) for f, c, *o in p])
    if key == "kibitka":
        return _rek(key, 620, 360, [(poly([(60, 230), (90, 70), (520, 70), (560, 230)]), (70, 60, 56), dict(edge=2, shade=0.2)),
                                    (rect(260, 110, 360, 180), (210, 200, 170)), (rect(40, 226, 580, 250), (100, 74, 50)),
                                    (ell(140, 290, 60, 60), (90, 66, 44)), (ell(480, 290, 60, 60), (90, 66, 44)),
                                    (ell(140, 290, 16, 16), (60, 44, 30)), (ell(480, 290, 16, 16), (60, 44, 30))])
    if key == "kibitka_okno":  # kibitka z otworem okna: twarz pasażera widać przez otwór (pasażer stoi za wozem)
        rama = (120, 100, 80)
        return _rek(key, 620, 360, [(poly([(60, 230), (90, 70), (520, 70), (560, 230)]), (70, 60, 56), dict(edge=2, shade=0.2)),
                                    (rect(250, 100, 370, 190), rama), (rect(40, 226, 580, 250), (100, 74, 50)),
                                    (ell(140, 290, 60, 60), (90, 66, 44)), (ell(480, 290, 60, 60), (90, 66, 44)),
                                    (ell(140, 290, 16, 16), (60, 44, 30)), (ell(480, 290, 16, 16), (60, 44, 30))],
                    dziura=(262, 112, 358, 178))
    if key == "woz":  # otwarty wóz z niską burtą: siedzący pasażerowie stoją za burtą, burta zasłania ich od pasa
        return _rek(key, 620, 300, [(rect(30, 120, 590, 200), (120, 86, 56), dict(edge=2, shade=0.2)),
                                    (rect(30, 112, 590, 124), (150, 110, 72)),
                                    (ell(140, 236, 60, 60), (90, 66, 44)), (ell(480, 236, 60, 60), (90, 66, 44)),
                                    (ell(140, 236, 16, 16), (60, 44, 30)), (ell(480, 236, 16, 16), (60, 44, 30))])
    if key == "ksiazka_ros":  # oprawiona w skórę książka (syn czyta po rosyjsku) — bez napisów; chwyt (24, 160)
        return _rek(key, 220, 300, [(rect(4, 4, 216, 296), (110, 64, 40), dict(edge=2, shade=0.15)), (rect(20, 20, 200, 280), (124, 74, 46)),
                                    (rect(20, 20, 200, 30), GOLD), (rect(20, 270, 200, 280), GOLD)])
    if key == "pioro":  # gęsie pióro: stalówka (0, 42), chwyt (170, 30)
        return _rek(key, 260, 70, [(poly([(40, 38), (92, 16), (170, 8), (236, 14), (256, 30), (238, 46), (164, 60), (92, 56)]), (236, 232, 222)),
                                   (_band((10, 40), (250, 30), 3), (200, 190, 170)), (poly([(0, 42), (16, 35), (20, 44)]), (40, 36, 34))])
    if key == "czerkieska":  # złożona czarna czerkieska z gazyrami (podawana z rąk do rąk); chwyt (20, 60)
        return _rek(key, 180, 120, [(poly([(10, 30), (170, 20), (176, 100), (14, 110)]), CZERN, dict(edge=2, shade=0.2))] +
                    [(rect(40 + n * 12, 28, 48 + n * 12, 50), KOSC, dict(kind="gladki")) for n in range(5)])
    if key == "sciana_okno":  # kamienna ściana domu w Wedeno z wyciętym oknem (otwór 300..520 × 150..330)
        r = random.Random(7)
        p = [(rect(0, 0, 900, 560), (170, 154, 126), dict(edge=2, shade=0.15))]
        for n in range(15):
            for row in range(9):
                x = n * 62 + (31 if row % 2 else 0) + r.uniform(-6, 6)
                p.append((ell(x, 30 + row * 62, 28, 18), _shade((170, 154, 126), r.uniform(0.85, 1.1))))
        p += [(rect(286, 136, 534, 150), (120, 86, 56)), (rect(286, 330, 534, 346), (120, 86, 56)),
              (rect(286, 136, 300, 346), (120, 86, 56)), (rect(520, 136, 534, 346), (120, 86, 56))]
        return _rek(key, 900, 560, p, dziura=(300, 150, 520, 330))
    if key == "namiot":
        return _rek(key, 300, 220, [(poly([(10, 220), (150, 10), (290, 220)]), (236, 232, 216), dict(kind="gladki", edge=2, shade=0.15)),
                                    (poly([(130, 220), (150, 120), (170, 220)]), (90, 80, 70))])
    if key == "brzoza":
        p = [(poly([(130, 600), (140, 160), (160, 160), (172, 600)]), (238, 236, 226), dict(kind="gladki"))]
        p += [(rect(138 + k % 2 * 10, 200 + k * 46, 152 + k % 2 * 10, 208 + k * 46), (40, 36, 34)) for k in range(8)]
        p += [(ell(150 + dx, 120 + dy, 80, 60), (110, 150, 80)) for dx, dy in ((-60, 30), (50, 20), (0, -20), (-20, 60), (70, 70))]
        return _rek(key, 320, 600, p)
    if key == "wielblad":
        return _rek(key, 440, 380, [(ell(220, 170, 130, 70), (196, 160, 110), dict(edge=2)), (ell(190, 110, 50, 40), (196, 160, 110)),
                                    (ell(260, 110, 46, 36), (196, 160, 110)), (_band((330, 160), (390, 70), 34), (196, 160, 110)),
                                    (ell(400, 64, 30, 18), (196, 160, 110))] +
                    [(_band((x, 220), (x, 372), 16), (180, 146, 100)) for x in (130, 170, 280, 320)])
    if key == "worek":
        return _rek(key, 160, 180, [(poly([(30, 60), (130, 60), (150, 170), (10, 170)]), (184, 168, 140), dict(edge=2)),
                                    (rect(60, 40, 100, 64), (150, 130, 100)), (glyphs("₽", 40, FONT_PL, PL_IDX, (80, 120), "mm"), (90, 70, 50))])
    if key == "perly":
        return _rek(key, 260, 120, [(ell(20 + n * 22, 20 + 70 * math.sin(n / 10 * math.pi), 10, 10), (246, 242, 232), dict(kind="gladki"))
                                    for n in range(11)])
    if key == "perla":
        return _rek(key, 24, 24, [(ell(12, 12, 10, 10), (246, 242, 232), dict(kind="gladki"))])
    if key == "swieca":  # knot na górze: (0.5, 0.0)
        return _rek(key, 90, 240, [(rect(30, 20, 60, 200), (244, 236, 214), dict(kind="gladki")), (rect(10, 196, 80, 220), (150, 120, 70)),
                                   (rect(43, 0, 47, 22), (40, 34, 30))])
    if key == "maszyna":
        return _rek(key, 420, 240, [(poly([(30, 230), (60, 110), (360, 110), (390, 230)]), (50, 50, 54), dict(kind="gladki", edge=2)),
                                    (rect(70, 70, 350, 112), (40, 40, 44)), (rect(90, 10, 330, 80), (246, 242, 232))] +
                    [(ell(90 + k * 26, 170 + (k % 2) * 24, 10, 10), (220, 214, 200)) for k in range(10)])
    if key == "stol_niski":
        return _rek(key, 360, 120, [(rect(10, 20, 350, 44), (120, 84, 54), dict(edge=2)), (rect(30, 44, 50, 120), (100, 70, 46)),
                                    (rect(310, 44, 330, 120), (100, 70, 46))])
    if key == "kartka_list":
        return _rek(key, 220, 160, [(rect(6, 6, 214, 154), (240, 230, 206), dict(kind="gladki", edge=2))])
    if key == "kamien_kreski":  # kamień z wyrytymi kreskami (lata)
        return _rek(key, 260, 200, [(poly([(10, 200), (30, 40), (130, 10), (230, 50), (250, 200)]), (150, 140, 124), dict(edge=2, shade=0.2))])
    if key == "ksiazki":
        p = []
        for n in range(6):
            p.append((rect(20 + n * 6, 200 - n * 32, 300 - n * 10, 230 - n * 32), [(120, 40, 44), (60, 84, 110), (200, 170, 110), (80, 110, 70)][n % 4], dict(edge=2)))
        return _rek(key, 320, 240, p)
    if key == "mapa_pustyni":
        return _rek(key, 420, 300, [(rect(10, 10, 410, 290), (226, 200, 150), dict(kind="gladki", edge=3)),
                                    (poly([(60, 220), (150, 120), (260, 160), (360, 80)]), (180, 130, 80)), (ell(250, 200, 40, 20), (200, 160, 100))])
    if key == "lupa":
        return _rek(key, 300, 300, [(ell(120, 120, 110, 110), (110, 80, 54), dict(edge=2)), (ell(120, 120, 94, 94), (230, 240, 246)),
                                    (_band((200, 200), (290, 290), 26), (110, 80, 54))])
    if key == "kalendarz":
        return _rek(key, 240, 300, [(rect(10, 10, 230, 290), (240, 236, 226), dict(kind="gladki", edge=2)), (rect(10, 10, 230, 60), (170, 40, 40))])
    if key == "rama_obrazu":
        return _rek(key, 900, 620, [(rect(0, 0, 900, 620), GOLD, dict(edge=3)), (rect(40, 40, 860, 580), (210, 190, 150))])
    raise KeyError(key)


@lru_cache(None)
def kalendarz_rok(rok):
    w, h = 240, 300
    parts = [(rect(10, 10, 230, 290), (240, 236, 226), dict(kind="gladki", edge=2)), (rect(10, 10, 230, 60), (170, 40, 40)),
             (glyphs(str(rok), 76, FONT_PL, PL_IDX, (w / 2, 180), "mm"), INK)]
    return Sprite(stack(w, h, parts, seed=rok), f"kalendarz-{rok}", rim=2, clean=False)


@lru_cache(None)
def obraz(nazwa):
    """Obraz w złotej ramie jako wycinek (zastępuje prawdziwe pliki z Commons do czasu ich pobrania — ujęcia Ken Burns).
    „horschelt”: kapitulacja pod brzozami, „portret”: Szamil w turbanie."""
    w, h = 900, 620
    parts = [(rect(0, 0, w, h), GOLD, dict(edge=3)), (rect(40, 40, w - 40, h - 40), (174, 168, 140))]
    if nazwa == "horschelt":
        parts += [(poly([(40, 420), (300, 300), (520, 360), (860, 280), (860, 580), (40, 580)]), (120, 120, 90)),
                  (poly([(40, 300), (200, 160), (360, 240), (520, 120), (700, 220), (860, 140), (860, 300), (40, 380)]), (150, 160, 170))]
        for x in (200, 620, 700):
            parts += [(rect(x, 200, x + 14, 470), (236, 232, 220)), (ell(x + 7, 190, 60, 50), (96, 130, 80))]
        parts += [(ell(640, 450, 30, 60), (40, 58, 48)), (ell(640, 380, 16, 18), (236, 206, 172)),
                  (ell(420, 440, 28, 70), CZERN), (ell(420, 360, 18, 20), (236, 206, 172)), (ell(420, 338, 22, 12), (244, 240, 228))]
        for x in range(80, 360, 40):
            parts.append((ell(x, 470, 12, 40), (60, 70, 60)))
    else:
        parts += [(ell(450, 330, 220, 260), (110, 96, 80)), (ell(450, 270, 90, 110), (226, 196, 160)),
                  (ell(450, 170, 110, 50), (244, 240, 228)), (poly([(380, 320), (520, 320), (500, 440), (450, 470), (400, 440)]), (60, 50, 44)),
                  (poly([(330, 420), (570, 420), (620, 580), (280, 580)]), CZERN)]
    return Sprite(stack(w, h, parts, seed=150 + len(nazwa)), f"obraz-{nazwa}", rim=3, clean=False)


@lru_cache(None)
def kurtyna_kz(strona):
    """Kurtyna z ciemnego bordowego aksamitu (ta sama budowa co w poprzednich filmach)."""
    return Z0.Z0.kurtyna(strona) if hasattr(Z0, "Z0") else Z0.kurtyna(strona)


# =====================================================================================================================
# ---------- szkic E (przebudowa 28.11.2026): nowe lalki i wycinki ----------
# Reżyser 28.11: „przebuduj to… przecież to ma być zajebiste”. Gimry 1832, gabinet w Petersburgu z mapą i pieczątką,
# bukowy las Czeczenii, Dargo, Tołstoj, Kaługa, robak z Diuny i fremeni (własne wycinanki, nic z filmów — księga D5).
# =====================================================================================================================

_kapelusz_d = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — kaptur fremena i dwurożny kapelusz z pióropuszem (Woroncow)
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    if k == "kaptur":  # kaptur płaszcza pustyni: obejmuje głowę, spływa na ramiona; twarz odsłonięta
        parts += [(poly([(100, 120), (104, 70), (126, 46), (152, 40), (180, 46), (202, 70), (206, 120), (212, 200), (186, 214),
                         (190, 120), (186, 84), (152, 70), (120, 84), (116, 120), (120, 214), (94, 200)]), c,
                   dict(kind="gnieciony", contrast=1.1, edge=2)),
                  (poly([(124, 150), (188, 146), (186, 176), (126, 178)]), _shade(c, 0.6))]  # zasłona na usta, pod oczami
    elif k == "dwurozny":  # czarny dwurożny kapelusz z ogromnym białym pióropuszem (gag z żyrandolem)
        parts += [(poly([(84, 96), (222, 96), (196, 70), (152, 58), (110, 70)]), c, dict(edge=2)),
                  (ell(152, 80, 10, 10), GOLD)]  # pióropusz osobno: rek_kz("pioropusz") w ujęciu, nad czubkiem głowy
    elif k == "kepi":  # czapka kadeta / ochotnika (Tołstoj, młody Dżamaluddin)
        parts += [(poly([(112, 92), (196, 92), (192, 62), (116, 62)]), c, dict(edge=2)),
                  (rect(112, 84, 196, 92), (190, 40, 40)), (poly([(160, 92), (214, 98), (206, 104), (166, 100)]), (24, 22, 22))]
    else:
        _kapelusz_d(s, parts)


PIASEK = (196, 170, 120)
LALKI.update({
    # fremeni — własne wycinanki: piaskowe płaszcze z kapturem, ciemna zasłona na usta (bez twarzy aktorów, D5)
    "fremen": dict(wlosy=(60, 44, 32), kapelusz="kaptur", kapelusz_kolor=(150, 124, 86), stroj="plaszcz", gora=(170, 140, 98),
                   dol=(120, 98, 70), koszula=(90, 74, 56), krawat=None, buty=(80, 64, 48), pas=(70, 56, 40), dluga=True),
    "fremen2": dict(wlosy=(40, 30, 24), kapelusz="kaptur", kapelusz_kolor=(120, 104, 80), stroj="plaszcz", gora=(144, 122, 90),
                    dol=(110, 90, 64), koszula=(90, 74, 56), krawat=None, buty=(80, 64, 48), pas=(70, 56, 40), dluga=True, szer=1.05),
    # car Mikołaj I (biały mundur, wąsy) — inny niż Aleksander II („car”)
    "nikolaj": dict(wlosy=(150, 120, 86), fryzura="zaczesane", wasy=True, stroj="mundur", gora=(236, 232, 220), dol=(40, 46, 70),
                    koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD, pas=GOLD, odznaka=True, szer=1.06),
    "general": dict(wlosy=(220, 216, 210), wasy=True, broda=True, kapelusz="czapka", kapelusz_kolor=(40, 58, 48), stroj="mundur",
                    gora=(40, 58, 48), dol=(170, 40, 40), koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD, szer=1.08),
    # urzędnik z pieczątką (gag powracający): czarny frak, okulary; w 1859 siwy
    "urzednik": dict(wlosy=(60, 46, 36), fryzura="zaczesane", okulary=True, stroj="garnitur", gora=(34, 34, 40), dol=(34, 34, 40),
                     koszula=(240, 236, 226), krawat=(30, 30, 34)),
    "urzednik_stary": dict(wlosy=(214, 210, 204), fryzura="zaczesane", okulary=True, wasy=True, stroj="garnitur", gora=(34, 34, 40),
                           dol=(34, 34, 40), koszula=(240, 236, 226), krawat=(30, 30, 34)),
    "vorontsov": dict(wlosy=(200, 190, 176), wasy=True, kapelusz="dwurozny", kapelusz_kolor=(30, 28, 30), stroj="mundur",
                      gora=(36, 52, 44), dol=(236, 232, 220), koszula=(190, 40, 40), krawat=None, buty=(24, 22, 22), epolety=GOLD,
                      pas=GOLD, szer=1.02),
    "tolstoj": dict(wlosy=(80, 60, 44), wasy=True, kapelusz="kepi", kapelusz_kolor=(70, 76, 70), stroj="mundur", gora=(96, 100, 92),
                    dol=(60, 64, 60), koszula=(200, 40, 40), krawat=None, buty=(28, 24, 22), pas=(40, 34, 30)),
    "sado": dict(wlosy=(30, 26, 24), wasy=True, kapelusz="papacha", kapelusz_kolor=(150, 130, 110), stroj="plaszcz", gora=(110, 90, 70),
                 dol=(60, 52, 44), koszula=(200, 180, 150), krawat=None, buty=(28, 24, 22), gazyry=True, pas=(70, 64, 56), szer=0.96),
    "dzamal_sredni": dict(wlosy=(40, 32, 28), fryzura="zaczesane", kapelusz="kepi", kapelusz_kolor=(40, 46, 70), stroj="mundur",
                          gora=(40, 46, 70), dol=(40, 46, 70), koszula=(200, 40, 40), krawat=None, buty=(24, 22, 22), pas=(236, 232, 220),
                          szer=0.97),
    "gap1": dict(kobieta=True, wlosy=(120, 80, 50), fryzura="kok", kapelusz="kapelusik", kapelusz_kolor=(120, 60, 90), stroj="sukienka",
                 gora=(170, 120, 150), dol=(170, 120, 150), kolnierzyk=(250, 244, 232), dluga=True),
    "gap2": dict(wlosy=(150, 110, 70), wasy=True, kapelusz="melonik", kapelusz_kolor=(40, 36, 34), stroj="garnitur", gora=(90, 80, 70),
                 dol=(70, 64, 60), koszula=(236, 232, 220), krawat=(110, 40, 40)),
    "gap3": dict(wlosy=(200, 160, 100), fryzura="loki", stroj="koszula", koszula=(220, 200, 170), gora=(220, 200, 170),
                 dol=(80, 70, 60), krawat=None, szer=0.9),
})


@lru_cache(None)
def raport(stempel=None, stary=False, w=620, h=420):
    """Raport z gór na biurku urzędnika: linie maszynopisu, podpis; stempel — czerwony napis pieczątki ukośnie."""
    papier = (232, 220, 190) if stary else (244, 236, 214)
    parts = [(rect(6, 6, w - 6, h - 6), papier, dict(kind="gladki", edge=3)),
             (glyphs("REPORT FROM THE CAUCASUS", 30, FONT_MASZ, 0, (w / 2, 46), "mm"), INK)]
    r = random.Random(w + h)
    for n in range(7):
        parts.append((rect(50, 92 + n * 34, 50 + r.uniform(380, 520), 100 + n * 34), _shade(INK, 1.8)))
    if stempel:
        f = ImageFont.truetype(FONT_PL, 64, index=PL_IDX)
        tw = f.getlength(stempel)
        sc = min(1.0, (w - 90) / max(tw, 1))
        parts += [(poly([(w / 2 - tw * sc / 2 - 24, 190), (w / 2 + tw * sc / 2 + 24, 170), (w / 2 + tw * sc / 2 + 30, 270),
                         (w / 2 - tw * sc / 2 - 18, 290)]), (196, 40, 40), dict(kind="gladki", edge=0, contrast=0.6)),
                  (poly([(w / 2 - tw * sc / 2 - 14, 200), (w / 2 + tw * sc / 2 + 14, 182), (w / 2 + tw * sc / 2 + 20, 260),
                         (w / 2 - tw * sc / 2 - 8, 278)]), papier),
                  (glyphs(stempel, int(64 * sc), FONT_PL, PL_IDX, (w / 2, 230), "mm"), (196, 40, 40), dict(kind="gladki", rough=0.8))]
    return Sprite(stack(w, h, parts, seed=17 + len(stempel or "")), f"raport-{stempel}", rim=2, clean=False)


@lru_cache(None)
def mapa_kaukazu(w=1000, h=560):
    """Papierowa mapa Kaukazu na stole: morza, grzbiety gór, rzeki, napis CAUCASUS, strzałka do DARGO (osobno)."""
    parts = [(rect(6, 6, w - 6, h - 6), (230, 212, 168), dict(kind="gladki", edge=4)),
             (poly([(6, 6), (150, 6), (110, 250), (150, 554), (6, 554)]), (150, 176, 190)),
             (poly([(w - 6, 6), (w - 130, 6), (w - 90, 300), (w - 140, 554), (w - 6, 554)]), (150, 176, 190))]
    for n in range(9):
        x = 230 + n * 66
        y = 300 - 60 * math.sin(n / 8 * math.pi)
        parts.append((poly([(x - 46, y + 40), (x, y - 40), (x + 46, y + 40)]), (150, 120, 90)))
        parts.append((poly([(x - 14, y - 16), (x, y - 40), (x + 14, y - 16)]), (246, 244, 238)))
    parts += [(_band((300, 380), (500, 520), 5), (110, 150, 180)), (_band((620, 360), (560, 540), 5), (110, 150, 180)),
              (glyphs("CAUCASUS", 50, FONT_PL, PL_IDX, (w / 2, 120), "mm"), INK)]
    return Sprite(stack(w, h, parts, seed=303), "mapa-kaukazu", rim=2, clean=False)


@lru_cache(None)
def rek_e(key):
    """Wycinki szkicu E (arkusze w pikselach; kotwice podane przy użyciu w ujęciach)."""
    if key == "robak":  # robak z Diuny: łuk z pierścieni, okrągła paszcza z zębami u góry; dół (0.5, 1.0)
        p = []
        for n in range(9):
            y = 900 - n * 92
            x = 180 + 40 * math.sin(n / 3.0)
            r = 118 - n * 3
            p.append((ell(x, y, r, 60), _shade((176, 140, 100), 0.86 + 0.06 * (n % 2)), dict(edge=2, kind="gnieciony")))
            p.append((ell(x, y - 30, r - 10, 18), _shade((150, 116, 80), 0.9)))
        p += [(ell(196, 110, 120, 100), (150, 112, 78), dict(edge=3)), (ell(196, 110, 92, 74), (60, 30, 26)),
              (ell(196, 110, 56, 42), (24, 12, 12))]
        for a in range(0, 360, 30):  # zęby w paszczy
            cx, cy = 196 + 80 * math.cos(math.radians(a)), 110 + 62 * math.sin(math.radians(a))
            ix, iy = 196 + 58 * math.cos(math.radians(a + 8)), 110 + 44 * math.sin(math.radians(a + 8))
            p.append((poly([(cx, cy), (ix, iy), (196 + 76 * math.cos(math.radians(a + 16)), 110 + 60 * math.sin(math.radians(a + 16)))]),
                      (240, 232, 206)))
        return _rek(key, 380, 960, p)
    if key == "koza":  # koza z bródką i rogami, zwrócona w prawo; stopy (0.5, 1.0)
        return _rek(key, 300, 240, [(ell(130, 120, 96, 52), (232, 228, 218), dict(edge=2)), (_band((200, 100), (236, 50), 34), (232, 228, 218)),
                                    (ell(248, 46, 34, 24), (232, 228, 218)), (poly([(236, 24), (220, -4), (232, 2), (246, 26)]), (120, 104, 84)),
                                    (poly([(268, 58), (262, 92), (254, 60)]), (160, 150, 136)), (ell(256, 38, 4, 4), (20, 20, 20)),
                                    (poly([(224, 30), (206, 20), (222, 42)]), (210, 200, 186))] +
                    [(_band((x, 160), (x, 236), 14), (210, 204, 192)) for x in (70, 100, 160, 190)] +
                    [(poly([(36, 104), (14, 84), (30, 116)]), (210, 204, 192))])
    if key == "koza_meh":  # ta sama koza z otwartym pyskiem
        im = rek_e("koza")
        return _rek(key, 300, 240, [(ell(130, 120, 96, 52), (232, 228, 218), dict(edge=2)), (_band((200, 100), (236, 50), 34), (232, 228, 218)),
                                    (ell(248, 46, 34, 24), (232, 228, 218)), (poly([(236, 24), (220, -4), (232, 2), (246, 26)]), (120, 104, 84)),
                                    (poly([(268, 58), (262, 92), (254, 60)]), (160, 150, 136)), (ell(256, 38, 4, 4), (20, 20, 20)),
                                    (poly([(262, 50), (290, 44), (290, 62), (264, 60)]), (90, 40, 40)),
                                    (poly([(224, 30), (206, 20), (222, 42)]), (210, 200, 186))] +
                    [(_band((x, 160), (x, 236), 14), (210, 204, 192)) for x in (70, 100, 160, 190)] +
                    [(poly([(36, 104), (14, 84), (30, 116)]), (210, 204, 192))]) if im else None
    if key == "kot":
        return _rek(key, 200, 150, [(ell(90, 96, 70, 36), (60, 56, 56), dict(edge=2)), (ell(160, 70, 30, 28), (60, 56, 56)),
                                    (poly([(140, 50), (146, 22), (158, 46)]), (60, 56, 56)), (poly([(166, 46), (180, 20), (184, 50)]), (60, 56, 56)),
                                    (ell(170, 66, 4, 4), (230, 210, 80)), (_band((24, 90), (4, 30), 10), (60, 56, 56))] +
                    [(_band((x, 120), (x, 148), 10), (60, 56, 56)) for x in (50, 70, 110, 130)])
    if key == "pieczatka":  # drewniana rączka, metalowa podstawa; dół (0.5, 1.0)
        return _rek(key, 160, 220, [(ell(80, 34, 40, 30), (120, 80, 50), dict(edge=2)), (rect(66, 50, 94, 150), (130, 90, 56)),
                                    (rect(20, 150, 140, 184), (70, 70, 76), dict(kind="gladki")), (rect(16, 184, 144, 214), (170, 40, 40))])
    if key == "gora_mapy":  # papierowa góra wstająca z mapy (zawias u dołu)
        return _rek(key, 260, 220, [(poly([(10, 214), (130, 10), (250, 214)]), (150, 120, 90), dict(edge=2, shade=0.2)),
                                    (poly([(96, 70), (130, 10), (164, 70), (146, 62), (130, 78), (114, 62)]), (246, 244, 238))])
    if key == "sztaluga":  # stołowa sztaluga pod mapę: dwie nogi w A i półka; dół (0.5, 1.0), wierzch półki 64/260 nad dołem
        drewno = (122, 86, 54)
        return _rek(key, 360, 260, [(_band((40, 256), (176, 8), 12), drewno), (_band((320, 256), (184, 8), 12), drewno),
                                    (_band((180, 6), (180, 200), 8), _shade(drewno, 0.85)),
                                    (rect(14, 196, 346, 212), _shade(drewno, 1.1), dict(edge=2))])
    if key == "zolnierzyk":  # cynowy żołnierzyk na podstawce
        return _rek(key, 40, 100, [(rect(6, 88, 34, 100), (120, 120, 126)), (rect(12, 40, 28, 90), (236, 232, 220)),
                                   (ell(20, 30, 9, 9), (230, 200, 170)), (rect(11, 14, 29, 24), (236, 234, 226)), (rect(30, 4, 33, 70), (90, 90, 96))])
    if key == "wieza":  # kamienna wieża w Gimry: okno u góry (otwór), drzwi na podwyższonym progu u dołu
        r = random.Random(11)
        p = [(poly([(30, 900), (50, 60), (250, 60), (270, 900)]), (168, 152, 126), dict(edge=3, shade=0.18))]
        for row in range(20):
            for n in range(5):
                p.append((ell(60 + n * 46 + (23 if row % 2 else 0) + r.uniform(-4, 4), 90 + row * 42, 20, 13),
                          _shade((168, 152, 126), r.uniform(0.84, 1.08))))
        p += [(poly([(40, 60), (150, 0), (260, 60)]), (120, 96, 70), dict(edge=2)), (rect(100, 140, 200, 250), (40, 30, 26)),
              (rect(96, 640, 204, 820), (60, 44, 34)), (rect(80, 820, 220, 860), (140, 126, 104))]
        return _rek(key, 300, 900, p, dziura=(108, 148, 192, 244))
    if key == "szalas":  # szałas pasterza z kamienia i gałęzi, ciemne wejście
        return _rek(key, 460, 320, [(poly([(20, 316), (40, 120), (230, 20), (420, 120), (440, 316)]), (130, 110, 84), dict(edge=2, shade=0.2)),
                                    (poly([(10, 140), (230, 6), (450, 140), (420, 150), (230, 40), (40, 150)]), (90, 70, 46)),
                                    (poly([(170, 316), (180, 190), (230, 160), (280, 190), (290, 316)]), (30, 24, 20))])
    if key == "meczet_cien":  # sylwetka meczetu z kopułą i minaretem (teatr cieni)
        return _rek(key, 800, 480, [(rect(120, 220, 680, 480), (20, 16, 14)), (ell(400, 220, 170, 150), (20, 16, 14)),
                                    (rect(392, 40, 408, 80), (20, 16, 14)), (rect(700, 60, 740, 480), (20, 16, 14)),
                                    (poly([(690, 70), (720, 0), (750, 70)]), (20, 16, 14))])
    if key == "buk":  # buk: gładki szary pień, okrągła korona
        p = [(poly([(150, 700), (160, 260), (196, 260), (210, 700)]), (150, 150, 146), dict(edge=2, kind="gladki"))]
        p += [(ell(178 + dx, 180 + dy, 110, 90), _shade((96, 128, 70), 0.9 + 0.05 * (i % 3)), dict(edge=2))
              for i, (dx, dy) in enumerate(((-90, 40), (80, 30), (0, -40), (-40, 90), (60, 100), (0, 40)))]
        return _rek(key, 360, 700, p)
    if key == "buk_dziupla":  # buk jak „buk” z dziuplą na wysokości głowy: owalny otwór (widać, co za pniem), warga kory wokół
        p = [(poly([(150, 700), (160, 260), (196, 260), (210, 700)]), (150, 150, 146), dict(edge=2, kind="gladki")),
             (ell(179, 554, 20, 25), (104, 98, 88), dict(edge=2))]
        p += [(ell(178 + dx, 180 + dy, 110, 90), _shade((96, 128, 70), 0.9 + 0.05 * (i % 3)), dict(edge=2))
              for i, (dx, dy) in enumerate(((-90, 40), (80, 30), (0, -40), (-40, 90), (60, 100), (0, 40)))]
        return _rek(key, 360, 700, p, seed=29, owal=(166, 536, 192, 572))
    if key == "dziupla_wnetrze":  # ciemne wnętrze dziupli (za otworem pnia); środek (0.5, 0.5)
        return _rek(key, 60, 76, [(ell(30, 38, 28, 36), (34, 28, 24), dict(kind="gladki"))])
    if key == "lufa":  # wylot lufy z bagnetem wysuwany z dziupli; tył lufy (0.0, 0.5), w prawo
        return _rek(key, 120, 24, [(rect(0, 8, 92, 16), (58, 56, 58), dict(kind="gladki")), (rect(78, 6, 86, 18), (150, 120, 70)),
                                   (poly([(86, 10), (120, 12), (86, 15)]), (214, 218, 222), dict(kind="gladki"))])
    if key == "pien_lezacy":  # ścięty buk w poprzek drogi
        return _rek(key, 700, 140, [(poly([(10, 70), (640, 50), (690, 80), (650, 110), (20, 120)]), (150, 150, 146), dict(edge=2)),
                                    (ell(40, 95, 30, 26), (200, 180, 140))] +
                    [(ell(500 + dx, 50 + dy, 70, 50), (96, 128, 70)) for dx, dy in ((0, 0), (90, 20), (40, -20))])
    if key == "worek_suchary":
        return _rek(key, 170, 190, [(poly([(30, 60), (140, 60), (160, 184), (10, 184)]), (196, 176, 136), dict(edge=2)),
                                    (rect(62, 40, 108, 66), (160, 138, 100)),
                                    (glyphs("SUKHARI", 26, FONT_MASZ, 0, (85, 130), "mm"), (90, 60, 40))])
    if key == "suchar":
        return _rek(key, 70, 50, [(poly([(6, 10), (64, 4), (66, 44), (4, 46)]), (214, 176, 110), dict(edge=2)),
                                  (ell(24, 22, 3, 3), (170, 130, 80)), (ell(44, 30, 3, 3), (170, 130, 80))])
    if key == "zeszyt":  # zeszyt otwarty; chwyt (14, 60)
        return _rek(key, 160, 110, [(rect(4, 6, 156, 104), (90, 70, 56), dict(edge=2)), (rect(10, 10, 78, 100), (244, 238, 222)),
                                    (rect(82, 10, 150, 100), (244, 238, 222))] +
                    [(rect(16, 24 + n * 12, 70, 27 + n * 12), (120, 110, 100)) for n in range(6)])
    if key == "kartka":
        return _rek(key, 90, 110, [(poly([(4, 6), (86, 2), (88, 104), (2, 108)]), (244, 238, 222), dict(kind="gladki", edge=2))] +
                    [(rect(12, 18 + n * 14, 74, 21 + n * 14), (120, 110, 100)) for n in range(6)])
    if key == "dom_kaluga":  # parterowy dom z kolumienkami i mezaninem (Kaługa)
        p = [(rect(40, 150, 760, 440), (226, 206, 160), dict(edge=3, shade=0.12)), (poly([(20, 160), (400, 40), (780, 160)]), (110, 120, 110), dict(edge=2)),
             (poly([(300, 150), (400, 90), (500, 150)]), (236, 220, 180), dict(edge=2))]
        p += [(rect(x, 170, x + 22, 440), (246, 240, 226)) for x in (300, 350, 430, 480)]
        p += [(rect(x, 230, x + 70, 330), (110, 140, 160)) for x in (80, 180, 580, 680)]
        p += [(rect(370, 300, 430, 440), (110, 76, 52)), (rect(260, 430, 540, 450), (200, 190, 170))]
        return _rek(key, 800, 450, p)
    if key == "plot":  # drewniany płot z desek (zza niego wychylają się gapie)
        p = [(rect(0, 60, 1400, 80), (150, 112, 72)), (rect(0, 120, 1400, 140), (150, 112, 72))]
        p += [(poly([(x, 160), (x, 20), (x + 20, 4), (x + 40, 20), (x + 40, 160)]), _shade((176, 136, 90), 0.9 + 0.08 * ((x // 48) % 3)),
               dict(edge=2)) for x in range(4, 1396, 48)]
        return _rek(key, 1400, 160, p)
    if key == "laska_hak":  # ręka maszynisty zza kulis: rękaw, dłoń, długa laska z hakiem; poziomo, rękaw z lewej
        return _rek(key, 900, 120, [(poly([(0, 30), (170, 40), (176, 90), (0, 100)]), (50, 48, 52), dict(edge=2)),
                                    (ell(196, 64, 30, 26), (226, 196, 164)), (_band((200, 64), (820, 60), 10), (130, 96, 60)),
                                    (_band((820, 60), (870, 70), 10), (130, 96, 60)), (_band((870, 70), (880, 104), 10), (130, 96, 60)),
                                    (_band((880, 104), (850, 110), 10), (130, 96, 60))])
    if key == "rekawica":  # dłoń w rękawicy z herbem (strona Diuny w akcie VI); chwyt (120, 60)
        return _rek(key, 200, 130, [(poly([(0, 30), (90, 30), (96, 100), (0, 100)]), (40, 40, 60), dict(edge=2)),
                                    (ell(130, 64, 44, 40), (90, 70, 50), dict(edge=2)), (ell(50, 64, 20, 20), GOLD)])
    if key == "kamien_kartka":
        return _rek(key, 90, 80, [(ell(40, 46, 34, 28), (130, 124, 116), dict(edge=2)), (rect(40, 6, 90, 50), (244, 238, 222))])
    if key == "szlaban":  # szlaban w biało-czarne pasy i budka wartownika
        p = [(rect(10, 60, 110, 300), (236, 232, 220), dict(edge=2)), (poly([(0, 60), (60, 10), (120, 60)]), (40, 36, 34))]
        p += [(rect(10, 80 + n * 44, 110, 102 + n * 44), (30, 28, 28)) for n in range(5)]
        p += [(rect(110, 170, 380, 186), (236, 232, 220))] + [(rect(130 + n * 50, 170, 152 + n * 50, 186), (30, 28, 28)) for n in range(5)]
        return _rek(key, 380, 300, p)
    if key == "list_szamila":  # list z pieczęcią i arabskim pismem (kreski)
        p = [(rect(6, 6, 314, 214), (240, 226, 196), dict(kind="gladki", edge=2))]
        r = random.Random(5)
        p += [(rect(r.uniform(30, 60), 30 + n * 26, r.uniform(240, 290), 34 + n * 26), (60, 50, 70)) for n in range(6)]
        p += [(ell(270, 190, 18, 18), (170, 40, 40))]
        return _rek(key, 320, 220, p)
    if key == "jaskinia":  # ciemny łuk wejścia do jaskini w skale (sietch); dół (0.5, 1.0)
        return _rek(key, 220, 180, [(poly([(10, 180), (14, 110), (40, 50), (110, 14), (180, 50), (206, 110), (210, 180)]), (40, 26, 20),
                                     dict(edge=2)), (poly([(40, 180), (44, 120), (70, 74), (110, 50), (150, 74), (176, 120), (180, 180)]), (18, 12, 10))])
    if key == "pioropusz":  # ogromny biały pióropusz Woroncowa; dół (0.5, 1.0) wpięty w kapelusz
        return _rek(key, 160, 420, [(poly([(70, 420), (40, 300), (30, 180), (60, 70), (110, 0), (120, 90), (130, 200), (110, 320),
                                          (96, 420)]), (250, 248, 240), dict(kind="gnieciony", contrast=0.8, edge=2)),
                                    (poly([(80, 400), (70, 260), (84, 120), (100, 40)]), (226, 222, 214))])
    raise KeyError(key)


_rek_kz_d = rek_kz


def rek_kz(key):  # noqa: F811 — najpierw wycinki szkicu E, potem dawne
    try:
        return rek_e(key)
    except KeyError:
        return _rek_kz_d(key)


@lru_cache(None)
def cyfra(txt, size=110, kolor=(40, 28, 24)):
    """Pojedyncze cyfry i znaki liczby na liście Szamila (gag: zera odpadają); bez tła."""
    f = ImageFont.truetype(FONT_PL, size, index=PL_IDX)
    w = int(f.getlength(txt)) + 16
    h = size + 30
    return Sprite(stack(w, h, [(glyphs(txt, size, FONT_PL, PL_IDX, (w / 2, h / 2), "mm"), kolor, dict(kind="gladki", rough=0.6))],
                        seed=len(txt) + size), f"cyfra-{txt}-{size}", rim=1, clean=False)


# =====================================================================================================================
# ---------- duże arkusze z wieloma kawałkami: liczone raz i trzymane na dysku ----------
_WYCINKI = Path(__file__).resolve().parent / "build" / "wycinki"


def stack_d(w, h, parts, seed=0, detale=None):
    """stack z pamięcią na dysku (build/wycinki): duży arkusz (np. 2200 × 900) z dziesiątkami kawałków liczył się do 2 min
    (regały), a podgląd na żywo i każdy proces renderu liczyłby go od nowa. Klucz: kod funkcji, która woła, jej argumenty
    i wymiary — zmiana rysunku daje nowy klucz. detale(draw, im) — drobiazgi (książki, kamienie, klepki) rysowane wprost na
    arkuszu, bez osobnego kawałka papieru na każdy."""
    import hashlib
    import inspect
    fr = sys._getframe(1)
    co = fr.f_code
    src = inspect.getsource(co)
    args = [(k, fr.f_locals.get(k)) for k in co.co_varnames[:co.co_argcount]]
    stale = [(k, fr.f_globals.get(k)) for k in co.co_names
             if isinstance(fr.f_globals.get(k), (int, float, str, tuple, list, dict)) and k.isupper()]  # SKALA_JASKINIE, PORY…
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


# ---------- dekoracje 2 (reżyser 28.11 po 2 minutach szkicu E): „od 40 s cały czas te góry… co najmniej 4 scenografie
# na 2 minuty”, „wziąłeś biuro z Bonnie i Clyde… ma być zupełnie inne”. Nowe niebo pór dnia, ściany wąwozu, niskie
# wzgórza, dziedziniec meczetu, gabinet w Pałacu Zimowym, szańce baterii, brama twierdzy, skała z jaskiniami — bez
# arkuszy „Bonnie and Clyde” (tapeta, okno, deski, meble) i bez ciągłych pasm gór w tle.
# =====================================================================================================================

PORY = {"zmierzch": ((64, 56, 104), (244, 152, 92)), "swit": ((118, 148, 198), (248, 200, 172)), "noc": ((16, 20, 46), (58, 64, 102)),
        "lato": ((150, 190, 214), (252, 242, 212)), "zima": ((150, 160, 178), (228, 230, 234)), "dym": ((120, 100, 96), (232, 176, 120)),
        "palac": ((200, 212, 226), (240, 236, 226))}


@lru_cache(None)
def niebo_pora(pora):
    """Niebo pory dnia (2080 × 1280): u góry ciemniej, przy horyzoncie (ok. 70 % wysokości) najjaśniej."""
    w, h = 2080, 1280
    lum = texture("gladki", w, h, 17)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    top, dol = (np.array(c, np.float32) for c in PORY[pora])
    k = np.clip(yy / 0.7, 0, 1) ** 1.4
    rgb = (top + (dol - top) * k)[:, None, :].reshape(h, 1, 3) / 255.0 * lum[..., None]
    out = np.dstack([np.clip(rgb, 0, 1), np.ones((h, w), np.float32)])
    return Sprite(Image.fromarray((out * 255).astype(np.uint8), "RGBA"), f"niebo-{pora}", rim=0, clean=False, pad=0)


@lru_cache(None)
def wzgorza(v=0, kolor=(110, 118, 86)):
    """Niskie, zaokrąglone wzgórza (przedgórze, równina; 2000 × 320) — miękka linia zamiast postrzępionych szczytów."""
    w, h = 2000, 320
    r = random.Random(v)
    f = [r.uniform(0, 6.28) for _ in range(3)]
    top = [(x, 150 - 60 * math.sin(x / 330 + f[0]) - 30 * math.sin(x / 140 + f[1]) - 12 * math.sin(x / 60 + f[2])) for x in range(0, w + 20, 20)]
    parts = [(poly(top + [(w, h), (0, h)]), kolor, dict(kind="gladki", edge=3, shade=0.14, contrast=0.9))]
    for n in range(7):
        x0 = r.uniform(0, w - 300)
        parts.append((poly([(x0, 210 + r.uniform(-30, 30)), (x0 + 260, 196 + r.uniform(-30, 30)), (x0 + 270, 214), (x0 + 10, 226)]),
                      _shade(kolor, 1.12)))
    return Sprite(stack_d(w, h, parts, seed=170 + v), f"wzgorza-{v}-{kolor}", rim=3, clean=False)


@lru_cache(None)
def klif(v=0, kolor=(132, 116, 96)):
    """Pionowa ściana skalna (640 × 1100): wewnętrzny brzeg po lewej stronie arkusza, półki i pęknięcia; v nieparzyste — lustro
    (brzeg po prawej). Wąwóz w Gimry, przełęcz, ostaniec z kreskami."""
    w, h = 640, 1100
    r = random.Random(40 + v)
    kraw, y, x = [], 0.0, 240.0
    while y < h:
        kraw.append((x, y))
        y += r.uniform(70, 130)
        x = clamp(x + r.uniform(-70, 60), 60, 360)
    kraw.append((x, h))
    parts = [(poly(kraw + [(w, h), (w, 0)]), kolor, dict(edge=3, shade=0.24, contrast=1.25))]
    for n in range(len(kraw) - 1):  # półki: jasny pas pod załamaniem brzegu
        (x0, y0), (x1, y1) = kraw[n], kraw[n + 1]
        parts.append((poly([(x0, y0), (x0 + 160, y0 + 30), (x0 + 150, y0 + 44), (x0 - 4, y0 + 18)]), _shade(kolor, 1.18)))
        parts.append((_band((x0 + 60, y0 + 40), (x1 + 120, y1 - 10), 7), _shade(kolor, 0.7)))
    for n in range(10):  # pęknięcia
        x0, y0 = r.uniform(300, 600), r.uniform(40, 1040)
        parts.append((_band((x0, y0), (x0 + r.uniform(-40, 40), y0 + r.uniform(80, 180)), 5), _shade(kolor, 0.66)))
    im = stack_d(w, h, parts, seed=180 + v)
    if v % 2:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return Sprite(im, f"klif-{v}-{kolor}", rim=3, clean=False)


@lru_cache(None)
def bruk(kolor=(150, 138, 118)):
    """Kamienna posadzka dziedzińca (2200 × 200): nieregularne płyty."""
    w, h = 2200, 200
    r = random.Random(5)
    parts = [(rect(0, 0, w, h), _shade(kolor, 0.8), dict(shade=0.2))]
    for row in range(5):
        x = -r.uniform(0, 60)
        while x < w:
            dw = r.uniform(70, 130)
            parts.append((rect(x + 3, row * 40 + 3, x + dw - 3, row * 40 + 37), _shade(kolor, r.uniform(0.9, 1.1))))
            x += dw
    return Sprite(stack_d(w, h, parts, seed=190), f"bruk-{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def arkady():
    """Dziedziniec meczetu w aule (1700 × 760): kamienna ściana z arkadą ostrych łuków, drewniana galeria nad nią, płaski
    dach, z prawej smukły minaret z balkonikiem."""
    w, h = 1700, 760
    kam, drewno = (198, 180, 150), (128, 88, 56)
    parts = [(rect(0, 250, w, h), kam, dict(edge=3, shade=0.14)), (rect(0, 230, w, 256), _shade(kam, 0.8))]
    for n in range(6):  # arkada
        x0 = 70 + n * 230
        parts += [(poly([(x0, h), (x0, 480), (x0 + 30, 420), (x0 + 75, 392), (x0 + 120, 420), (x0 + 150, 480), (x0 + 150, h)]), (64, 50, 40)),
                  (poly([(x0 - 10, 480), (x0 + 30, 410), (x0 + 75, 380), (x0 + 120, 410), (x0 + 160, 480), (x0 + 150, 482), (x0 + 120, 422),
                         (x0 + 75, 394), (x0 + 30, 422), (x0, 482)]), _shade(kam, 1.15))]
    parts += [(rect(0, 150, 1380, 236), drewno, dict(edge=2)), (rect(0, 140, 1390, 156), _shade(drewno, 0.8))]  # galeria
    for x in range(10, 1380, 26):
        parts.append((rect(x, 176, x + 8, 232), _shade(drewno, 1.25)))
    for n in range(5):  # drzwi na galerię
        x0 = 120 + n * 260
        parts.append((rect(x0, 40, x0 + 90, 150), (84, 60, 40)))
    parts.append((rect(0, 20, 1380, 44), _shade(kam, 0.75)))  # płaski dach
    mx = 1520  # minaret
    parts += [(rect(mx - 34, 0, mx + 34, h), _shade(kam, 1.05), dict(edge=2, shade=0.18)),
              (rect(mx - 56, 120, mx + 56, 140), drewno), (rect(mx - 50, 96, mx + 50, 122), (84, 60, 40))]
    for yy in (240, 400, 560):
        parts.append((rect(mx - 8, yy, mx + 8, yy + 40), (60, 46, 38)))
    return Sprite(stack_d(w, h, parts, seed=200), "arkady", rim=2, clean=False)


@lru_cache(None)
def minaret_szczyt():
    """Szczyt minaretu nad dachem (stożek z półksiężycem byłby symbolem — tylko kamienny stożek, Wytyczne 1.6)."""
    return Sprite(stack_d(140, 160, [(poly([(10, 160), (70, 0), (130, 160)]), (150, 120, 90), dict(edge=2))], seed=201), "minaret-szczyt", rim=2,
                  clean=False)


# ---------- Pałac Zimowy (gabinet cara i urzędu) ----------

@lru_cache(None)
def sciana_palac():
    """Ściana gabinetu w Pałacu Zimowym (2200 × 900): szaroniebieski tynk, białe płyciny, złocone pilastry z kapitelami,
    fryz pod sufitem, ciemnoczerwony cokół ze złotą listwą."""
    w, h = 2200, 900
    base = (184, 198, 210)
    parts = [(rect(0, 0, w, h), base, dict(kind="gladki", edge=0, shade=0.1, contrast=0.7))]
    for n in range(8):
        x = 40 + n * 275
        parts += [(rect(x + 34, 150, x + 236, 600), (230, 232, 228), dict(edge=2)), (rect(x + 48, 164, x + 222, 586), base)]
    for n in range(9):
        x = 32 + n * 275
        parts += [(rect(x - 18, 90, x + 18, 760), (236, 226, 200), dict(edge=2)), (rect(x - 26, 70, x + 26, 100), GOLD),
                  (rect(x - 26, 740, x + 26, 772), GOLD), (rect(x - 5, 110, x + 5, 736), _shade(GOLD, 0.92))]
    parts += [(rect(0, 0, w, 64), (236, 226, 200)), (rect(0, 54, w, 68), GOLD), (rect(0, 764, w, h), (112, 48, 42), dict(edge=2)),
              (rect(0, 760, w, 774), GOLD)]
    for x in range(0, w, 44):  # meander fryzu
        parts.append((rect(x + 8, 14, x + 30, 22), _shade(GOLD, 0.9)))
    return Sprite(stack_d(w, h, parts, seed=210), "sciana-palac", rim=0, clean=False, pad=0)


@lru_cache(None)
def okno_palac(noc=False):
    """Wysokie okno zakończone łukiem (440 × 720) z karmazynowymi zasłonami i złotymi chwostami; za szybą Newa, drugi brzeg
    i złota iglica twierdzy (Pietropawłowskiej)."""
    w, h = 440, 720
    niebo = (40, 46, 82) if noc else (196, 210, 226)
    woda = (30, 40, 70) if noc else (120, 140, 160)
    parts = [(poly([(70, h - 40), (70, 200), (110, 110), (220, 60), (330, 110), (370, 200), (370, h - 40)]), (236, 230, 214), dict(edge=2)),
             (poly([(90, h - 60), (90, 210), (124, 130), (220, 86), (316, 130), (350, 210), (350, h - 60)]), niebo, dict(kind="gladki")),
             (rect(90, 470, 350, h - 60), woda, dict(kind="gladki")), (rect(90, 430, 350, 474), (150, 140, 120)),
             (rect(200, 300, 232, 436), (214, 196, 160)), (rect(208, 210, 224, 302), GOLD), (poly([(210, 212), (222, 212), (216, 130)]), GOLD)]
    parts += [(rect(214, 86, 226, h - 60), (236, 230, 214)), (rect(90, 330, 350, 342), (236, 230, 214))]  # szprosy
    for x0, x1, kier in ((0, 120, 1), (320, 440, -1)):  # zasłony
        parts += [(poly([(x0, 20), (x1, 20), (x1 - 30 * kier if kier > 0 else x0 + 30, h), (x0 if kier > 0 else x1, h)]), (150, 30, 42),
                   dict(edge=2, shade=0.25)),
                  (ell((x0 + x1) / 2, 420, 26, 40), GOLD)]
    parts += [(rect(-10, 0, w + 10, 36), GOLD), (rect(40, h - 44, w - 40, h - 24), (236, 226, 200))]
    return Sprite(stack_d(w, h, parts, seed=211 + noc), f"okno-palac-{noc}", rim=2, clean=False)


@lru_cache(None)
def orzel():
    """Złoty dwugłowy orzeł w owalnym kartuszu (herb imperium; 320 × 320)."""
    w = h = 320
    g = GOLD
    parts = [(ell(160, 160, 150, 150), (120, 30, 36), dict(edge=2)), (ell(160, 160, 134, 134), (150, 40, 44)),
             (poly([(160, 110), (40, 70), (60, 140), (30, 170), (90, 190), (120, 230), (160, 250), (200, 230), (230, 190), (290, 170),
                    (260, 140), (280, 70)]), g, dict(edge=2)),
             (ell(120, 96, 20, 18), g), (ell(200, 96, 20, 18), g), (poly([(100, 94), (84, 100), (100, 104)]), g), (poly([(220, 94), (236, 100), (220, 104)]), g),
             (poly([(136, 60), (160, 30), (184, 60)]), g), (rect(150, 230, 170, 290), g), (poly([(140, 290), (160, 270), (180, 290)]), g)]
    return Sprite(stack_d(w, h, parts, seed=212), "orzel", rim=2, clean=False)


@lru_cache(None)
def portret():
    """Portret w złotej ramie (260 × 340): ciemne tło, popiersie w zielonym mundurze z epoletami, twarz bez rysów (nie konkretna
    osoba)."""
    w, h = 260, 340
    parts = [(rect(0, 0, w, h), GOLD, dict(edge=2)), (rect(18, 18, w - 18, h - 18), (52, 44, 40)),
             (poly([(50, h - 18), (70, 230), (130, 206), (190, 230), (210, h - 18)]), (40, 70, 54)), (rect(60, 222, 92, 236), GOLD),
             (rect(168, 222, 200, 236), GOLD), (ell(130, 170, 36, 44), (210, 184, 160)), (ell(130, 132, 38, 20), (120, 100, 80))]
    return Sprite(stack_d(w, h, parts, seed=213), "portret", rim=2, clean=False)


@lru_cache(None)
def parkiet():
    """Parkiet w jodełkę (2200 × 220); klepki rysowane wprost na arkuszu."""
    w, h = 2200, 220
    kol = (150, 104, 66)

    def detale(d, im):
        for row in range(6):
            for n in range(56):
                x, y = n * 40, row * 40
                if (n + row) % 2:
                    d.polygon([(x, y), (x + 36, y + 18), (x + 36, y + 36), (x, y + 18)], fill=_shade(kol, 1.05) + (255,),
                              outline=_shade(kol, 0.7) + (255,))
                else:
                    d.polygon([(x, y + 18), (x + 36, y), (x + 36, y + 18), (x, y + 36)], fill=_shade(kol, 0.92) + (255,),
                              outline=_shade(kol, 0.7) + (255,))
    return Sprite(stack_d(w, h, [(rect(0, 0, w, h), _shade(kol, 0.8))], seed=214, detale=detale), "parkiet", rim=0, clean=False, pad=0)


MEBLE["biurko_palac"] = (460, 230, [(rect(0, 0, 460, 30), (44, 112, 86)), (rect(0, 26, 460, 34), GOLD), (rect(10, 34, 150, 230), (74, 38, 30)),
                                    (rect(310, 34, 450, 230), (74, 38, 30)), (rect(30, 70, 130, 100), (96, 52, 40)), (rect(330, 70, 430, 100), (96, 52, 40)),
                                    (ell(80, 85, 6, 6), GOLD), (ell(380, 85, 6, 6), GOLD)])
MEBLE["stol_palac"] = (360, 200, [(rect(0, 0, 360, 24), (50, 96, 62)), (rect(0, 20, 360, 30), GOLD), (rect(20, 30, 40, 200), (74, 38, 30)),
                                  (rect(320, 30, 340, 200), (74, 38, 30)), (ell(30, 196, 14, 6), GOLD), (ell(330, 196, 14, 6), GOLD)])


# ---------- oblężenie Achulgo ----------

@lru_cache(None)
def szance():
    """Szańce baterii (1800 × 230): nasyp z ziemi, na nim rząd koszy faszynowych (pionowa wiklina) z ziemią na górze."""
    w, h = 1800, 230
    ziemia, wik = (120, 96, 66), (150, 118, 70)
    parts = [(poly([(0, h), (0, 150), (200, 120), (1600, 120), (1800, 150), (1800, h)]), ziemia, dict(edge=3, shade=0.2))]
    for n in range(24):
        x0 = 30 + n * 74
        parts += [(rect(x0, 40, x0 + 64, 132), wik, dict(edge=2)), (ell(x0 + 32, 42, 32, 10), _shade(ziemia, 0.9))]
        for k in range(5):
            parts.append((rect(x0 + 6 + k * 12, 50, x0 + 9 + k * 12, 128), _shade(wik, 0.72)))
    return Sprite(stack_d(w, h, parts, seed=220), "szance", rim=2, clean=False)


@lru_cache(None)
def brama_twierdzy():
    """Mur twierdzy z bramą (1500 × 560): kamienie, blanki, strzelnice, łukowa brama z drewnianymi wrotami (zamknięta)."""
    w, h = 1500, 560
    kam = (176, 158, 128)
    parts = [(rect(0, 80, w, h), kam, dict(edge=3, shade=0.16))]
    parts += [(rect(x + 6, 40, x + 46, 84), kam) for x in range(0, w, 70)]
    parts += [(poly([(600, h), (600, 300), (650, 230), (750, 200), (850, 230), (900, 300), (900, h)]), (90, 70, 52)),
              (poly([(620, h), (620, 310), (660, 250), (750, 222), (840, 250), (880, 310), (880, h)]), (120, 82, 52), dict(edge=2))]

    def detale(d, im):
        r = random.Random(9)
        for row in range(10):
            for n in range(22):
                cx, cy = n * 70 + (35 if row % 2 else 0) + r.uniform(-5, 5), 110 + row * 46
                if 590 < cx < 910 and cy > 190:
                    continue
                c = _shade(kam, r.uniform(0.86, 1.08))
                d.ellipse([cx - 30, cy - 18, cx + 30, cy + 18], fill=c + (255,), outline=_shade(kam, 0.7) + (255,))
        for x in (200, 420, 1080, 1300):
            d.rectangle([x, 180, x + 14, 240], fill=(50, 40, 34, 255))
        d.rectangle([746, 230, 754, h], fill=(80, 56, 38, 255))
        for yy in (330, 420, 500):
            d.rectangle([620, yy, 880, yy + 10], fill=(80, 56, 38, 255))
    return Sprite(stack_d(w, h, parts, seed=221, detale=detale), "brama-twierdzy", rim=2, clean=False)


SKALA_JASKINIE = ((380, 390), (760, 430), (1140, 380))  # środki wejść do jaskiń na arkuszu skala_sciana (1700 × 760)


@lru_cache(None)
def skala_sciana():
    """Skała Achulgo z bliska (1700 × 760): ściana z półkami, trzy ciemne wejścia do jaskiń (SKALA_JASKINIE), u góry płaska
    krawędź pod mur twierdzy."""
    w, h = 1700, 760
    kol = (146, 124, 98)
    r = random.Random(13)
    parts = [(poly([(0, h), (0, 120), (300, 90), (900, 70), (1500, 96), (1700, 130), (1700, h)]), kol, dict(edge=3, shade=0.22, contrast=1.2))]
    for n in range(12):
        x0, y0 = r.uniform(0, w - 200), r.uniform(150, 700)
        parts.append((_band((x0, y0), (x0 + r.uniform(120, 260), y0 + r.uniform(-20, 20)), 8), _shade(kol, 1.18)))
        parts.append((_band((x0 + 20, y0 + 12), (x0 + r.uniform(100, 220), y0 + 16), 5), _shade(kol, 0.7)))
    for cx, cy in SKALA_JASKINIE:
        parts += [(poly([(cx - 70, cy + 80), (cx - 64, cy - 10), (cx - 30, cy - 60), (cx + 30, cy - 62), (cx + 66, cy - 8), (cx + 72, cy + 80)]),
                   (34, 26, 22)), (rect(cx - 90, cy + 76, cx + 92, cy + 92), _shade(kol, 1.2))]
    return Sprite(stack_d(w, h, parts, seed=222), "skala-sciana", rim=3, clean=False)


@lru_cache(None)
def grunt(kolor=(128, 112, 90)):
    """Ubita ziemia sceny (2200 × 200): nierówny wierzch, rozrzucone kamyki i kępki — bez siatki płyt (bruk wyglądał jak murek)."""
    w, h = 2200, 200
    r = random.Random(21)
    top = [(x, 14 + 8 * math.sin(x / 90) + r.uniform(-3, 3)) for x in range(0, w + 20, 20)]
    parts = [(poly(top + [(w, h), (0, h)]), kolor, dict(edge=2, shade=0.22, contrast=0.9))]
    for _ in range(70):
        x, y = r.uniform(0, w), r.uniform(30, 190)
        parts.append((ell(x, y, r.uniform(5, 14), r.uniform(3, 8)), _shade(kolor, r.uniform(0.75, 1.25))))
    return Sprite(stack_d(w, h, parts, seed=230), f"grunt-{kolor}", rim=0, clean=False, pad=0)


# ---------- dekoracje 2, akty III–VI ----------

@lru_cache(None)
def sala_tyflis():
    """Sala pałacu namiestnika w Tyflisie (2100 × 900): ochrowa ściana, trzy okna z ostrym łukiem i drewnianą kratką,
    wielki dywan na ścianie, belkowany strop — inna niż sala balowa w Petersburgu."""
    w, h = 2100, 900
    sc, drewno = (214, 172, 112), (112, 72, 44)
    parts = [(rect(0, 0, w, h), sc, dict(kind="gladki", shade=0.12, contrast=0.8))]
    for n in range(9):
        parts.append((rect(n * 240, 0, n * 240 + 40, 70), drewno))
    parts.append((rect(0, 60, w, 84), _shade(drewno, 0.85)))
    for x0 in (220, 1630):
        parts += [(poly([(x0, 640), (x0, 300), (x0 + 50, 220), (x0 + 125, 180), (x0 + 200, 220), (x0 + 250, 300), (x0 + 250, 640)]), (150, 186, 200)),
                  (poly([(x0 - 14, 300), (x0 + 50, 206), (x0 + 125, 166), (x0 + 200, 206), (x0 + 264, 300), (x0 + 250, 304), (x0 + 196, 222),
                         (x0 + 125, 186), (x0 + 54, 222), (x0, 304)]), drewno)]
        for k in range(1, 6):
            parts.append((rect(x0 + k * 42 - 3, 230, x0 + k * 42 + 3, 640), drewno))
        for k in range(1, 8):
            parts.append((rect(x0, 300 + k * 44 - 3, x0 + 250, 300 + k * 44 + 3), drewno))
    parts += [(rect(780, 160, 1320, 640), (150, 44, 40), dict(edge=2)), (rect(810, 190, 1290, 610), (170, 64, 50))]  # dywan
    for k in range(5):
        cx = 900 + k * 75
        parts.append((poly([(cx, 300), (cx + 30, 400), (cx, 500), (cx - 30, 400)]), (40, 54, 100) if k % 2 else (220, 180, 90)))
    for x in range(810, 1290, 24):
        parts += [(rect(x, 640, x + 6, 668), (220, 196, 150)), (rect(x, 162, x + 6, 190), (220, 196, 150))]
    parts.append((rect(0, 760, w, h), (96, 64, 44)))
    return Sprite(stack_d(w, h, parts, seed=240), "sala-tyflis", rim=2, clean=False)


@lru_cache(None)
def sala_tronowa():
    """Sala tronowa (2100 × 900): czerwone obicia ścian ze złotymi ramami, pośrodku tron pod baldachimem z dwugłowym orłem,
    czerwony chodnik — inna niż sala balowa kadetów."""
    w, h = 2100, 900
    czer = (150, 36, 40)
    parts = [(rect(0, 0, w, h), (226, 214, 190), dict(kind="gladki", contrast=0.7))]
    for n in range(7):
        x = 40 + n * 300
        parts += [(rect(x, 120, x + 240, 700), GOLD, dict(edge=2)), (rect(x + 14, 134, x + 226, 686), czer)]
    parts += [(poly([(800, 80), (1300, 80), (1340, 160), (760, 160)]), czer, dict(edge=2)), (rect(760, 150, 1340, 170), GOLD),
              (poly([(800, 160), (830, 640), (780, 640)]), _shade(czer, 0.8)), (poly([(1300, 160), (1320, 640), (1270, 640)]), _shade(czer, 0.8))]
    parts += [(rect(960, 380, 1140, 700), GOLD, dict(edge=2)), (rect(980, 300, 1120, 400), GOLD), (rect(990, 410, 1110, 640), czer),
              (ell(1050, 300, 70, 40), GOLD)]  # tron
    parts += [(rect(0, 700, w, h), (176, 150, 120)), (poly([(900, 700), (1200, 700), (1500, h), (600, h)]), czer)]
    return Sprite(stack_d(w, h, parts, seed=241), "sala-tronowa", rim=2, clean=False)


IZBY = {0: ((214, 200, 176), "dywan"), 1: ((226, 222, 210), "polka"), 2: ((150, 132, 112), "skrzynia")}


@lru_cache(None)
def izba_sciana(v=0):
    """Ściana izby w aule (2100 × 860), trzy różne pokoje jednego domu: 0 — izba Szamila (bielony kamień, nisza, dywan na
    ścianie), 1 — pokój syna (biała ściana, półka z rosyjskimi książkami), 2 — sypialnia nocą (ciemny kamień, rzeźbiona
    skrzynia przy ścianie)."""
    w, h = 2100, 860
    sc, akc = IZBY[v]
    r = random.Random(60 + v)
    parts = [(rect(0, 0, w, h), sc, dict(shade=0.18, contrast=1.0))]
    for _ in range(40):
        x, y = r.uniform(0, w), r.uniform(0, h - 120)
        parts.append((ell(x, y, r.uniform(30, 60), r.uniform(18, 30)), _shade(sc, r.uniform(0.92, 1.04))))
    parts += [(rect(0, 0, w, 50), (90, 62, 42)), (rect(0, h - 110, w, h), _shade(sc, 0.7))]
    if akc == "dywan":
        parts += [(rect(300, 160, 760, 620), (130, 40, 36), dict(edge=2)), (rect(326, 186, 734, 594), (166, 70, 48))]
        for k in range(4):
            cy = 240 + k * 100
            parts.append((poly([(530, cy - 40), (600, cy), (530, cy + 40), (460, cy)]), (220, 180, 90) if k % 2 else (40, 60, 100)))
        parts += [(poly([(1300, 560), (1300, 300), (1350, 240), (1400, 300), (1400, 560)]), _shade(sc, 0.6)),
                  (rect(1300, 420, 1400, 432), (120, 84, 54))]
    elif akc == "polka":
        parts += [(rect(260, 240, 760, 260), (120, 84, 54)), (rect(260, 420, 760, 440), (120, 84, 54))]
        for k in range(14):
            x = 270 + k * 34
            parts.append((rect(x, 160 + (k % 3) * 8, x + 28, 240), [(150, 40, 40), (40, 70, 110), (60, 100, 70), (170, 140, 80)][k % 4]))
            parts.append((rect(x, 340 + (k % 2) * 10, x + 28, 420), [(60, 100, 70), (150, 40, 40), (170, 140, 80), (40, 70, 110)][k % 4]))
    else:
        parts += [(rect(1240, 520, 1640, 750), (100, 64, 40), dict(edge=2)), (rect(1240, 500, 1640, 530), (80, 50, 30))]
        for k in range(5):
            parts.append((ell(1300 + k * 80, 640, 26, 40), (130, 90, 58)))
    return Sprite(stack_d(w, h, parts, seed=242 + v), f"izba-{v}", rim=0, clean=False, pad=0)


@lru_cache(None)
def okienko(noc=False):
    """Małe okienko izby w aule (220 × 260): gruba drewniana rama, okiennice, za szybą góry albo noc."""
    w, h = 220, 260
    szyba = (40, 48, 80) if noc else (176, 200, 214)
    parts = [(rect(30, 30, 190, 230), (110, 74, 46), dict(edge=2)), (rect(46, 46, 174, 214), szyba, dict(kind="gladki")),
             (rect(106, 46, 114, 214), (110, 74, 46)), (rect(46, 126, 174, 134), (110, 74, 46)),
             (rect(0, 20, 34, 240), (130, 90, 58), dict(edge=2)), (rect(186, 20, 220, 240), (130, 90, 58), dict(edge=2))]
    if not noc:
        parts.append((poly([(46, 214), (46, 150), (90, 110), (130, 150), (174, 120), (174, 214)]), (220, 226, 236)))
    return Sprite(stack_d(w, h, parts, seed=245 + noc), f"okienko-{noc}", rim=2, clean=False)


@lru_cache(None)
def dywan(v=0):
    """Dywan na podłodze izby (1500 × 130), wzór w romby."""
    w, h = 1500, 130
    baza = ((140, 44, 40), (60, 70, 110), (120, 70, 40))[v % 3]
    parts = [(rect(0, 0, w, h), baza, dict(edge=2)), (rect(14, 12, w - 14, h - 12), _shade(baza, 1.15))]
    for k in range(18):
        cx = 50 + k * 80
        parts.append((poly([(cx, 30), (cx + 30, 65), (cx, 100), (cx - 30, 65)]), (220, 180, 90) if k % 2 else _shade(baza, 0.7)))
    return Sprite(stack_d(w, h, parts, seed=248 + v), f"dywan-{v}", rim=1, clean=False)


@lru_cache(None)
def straznica():
    """Kozacka strażnica nad Terekiem (300 × 620): drewniana budka na wysokich słupach, drabina, daszek."""
    d = (120, 88, 58)
    parts = [(rect(40, 220, 60, 620), d), (rect(240, 220, 260, 620), d), (_band((50, 620), (250, 300), 14), d), (_band((250, 620), (50, 300), 14), d),
             (rect(20, 120, 280, 230), (150, 112, 74), dict(edge=2)), (poly([(0, 130), (150, 30), (300, 130)]), (100, 76, 50), dict(edge=2)),
             (rect(120, 150, 180, 200), (50, 40, 32)), (rect(70, 380, 76, 620), d), (rect(110, 380, 116, 620), d)]
    for y in range(400, 620, 36):
        parts.append((rect(70, y, 116, y + 6), d))
    return Sprite(stack_d(300, 620, parts, seed=250), "straznica", rim=2, clean=False)


@lru_cache(None)
def cerkiew():
    """Cerkiew w oddali (Kaługa, 420 × 380): biała bryła, zielone dachy, złote cebulaste kopuły z krzyżami — tło miasta."""
    bial, ziel = (236, 232, 222), (90, 130, 96)
    parts = [(rect(80, 200, 340, 380), bial, dict(edge=2)), (rect(150, 120, 270, 210), bial), (ell(210, 110, 50, 44), GOLD),
             (poly([(170, 100), (210, 30), (250, 100)]), GOLD), (rect(206, 0, 214, 34), GOLD), (rect(196, 10, 224, 16), GOLD)]
    for cx in (110, 310):
        parts += [(rect(cx - 26, 170, cx + 26, 230), bial), (ell(cx, 162, 26, 24), ziel), (poly([(cx - 18, 156), (cx, 118), (cx + 18, 156)]), ziel)]
    for x in (120, 180, 240, 300):
        parts.append((rect(x, 260, x + 20, 320), (90, 100, 120)))
    return Sprite(stack_d(420, 380, parts, seed=251), "cerkiew", rim=2, clean=False)


@lru_cache(None)
def regaly(v=0):
    """Ściana regałów z książkami (2100 × 860): biblioteka i pracownie pisarzy; v — układ i barwa drewna. Grzbiety książek
    rysowane wprost na arkuszu (setki kawałków papieru liczyły się 2 minuty)."""
    w, h = 2100, 860
    drewno = ((96, 62, 40), (150, 110, 70))[v % 2]
    parts = [(rect(0, 0, w, h), _shade(drewno, 0.7), dict(shade=0.15))]
    parts += [(rect(0, 30 + row * 130 + 110, w, 30 + row * 130 + 126), drewno) for row in range(6)]
    parts += [(rect(x, 0, x + 20, h), drewno) for x in range(0, w, 350)]

    def detale(d, im):
        r = random.Random(70 + v)
        kolory = [(150, 40, 40), (40, 70, 110), (60, 100, 70), (170, 140, 80), (90, 60, 50), (200, 190, 160)]
        for row in range(6):
            y0 = 30 + row * 130
            x = 24.0
            while x < w - 30:
                bw, bh = r.uniform(18, 34), r.uniform(70, 106)
                if int(x) % 350 > 330:
                    x += 24
                    continue
                c = _shade(r.choice(kolory), r.uniform(0.8, 1.05))
                d.rectangle([x, y0 + 110 - bh, x + bw - 3, y0 + 110], fill=c + (255,), outline=_shade(c, 0.7) + (255,))
                d.line([(x + 3, y0 + 118 - bh), (x + bw - 6, y0 + 118 - bh)], fill=(220, 200, 140, 200), width=2)
                x += bw
    return Sprite(stack_d(w, h, parts, seed=252 + v, detale=detale), f"regaly-{v}", rim=0, clean=False, pad=0)


@lru_cache(None)
def namiot_wnetrze():
    """Wnętrze namiotu polowego (2100 × 860): płótno ze szwami, dwa maszty, odchylona poła z widokiem na las."""
    w, h = 2100, 860
    pl = (214, 200, 164)
    parts = [(rect(0, 0, w, h), pl, dict(kind="gnieciony", shade=0.15, contrast=0.9))]
    for x in range(0, w, 170):
        parts.append((rect(x, 0, x + 6, h), _shade(pl, 0.82)))
    parts += [(rect(560, 0, 590, h), (110, 80, 52)), (rect(1510, 0, 1540, h), (110, 80, 52)),
              (poly([(1700, h), (1760, 360), (1860, 300), (1960, 360), (2020, h)]), (70, 96, 64)),
              (poly([(1680, h), (1760, 340), (1800, 330), (1740, h)]), _shade(pl, 0.9)), (rect(0, h - 90, w, h), (120, 100, 74))]
    return Sprite(stack_d(w, h, parts, seed=253), "namiot-wnetrze", rim=0, clean=False, pad=0)


@lru_cache(None)
def okno_londyn():
    """Okno gilotynowe pracowni w Londynie (300 × 420): białe szprosy, za szybą szare niebo i dachy z kominami."""
    w, h = 300, 420
    parts = [(rect(0, 0, w, h), (236, 232, 222), dict(edge=2)), (rect(20, 20, w - 20, h - 20), (176, 186, 196), dict(kind="gladki")),
             (poly([(20, 300), (80, 260), (120, 280), (160, 240), (220, 270), (280, 250), (280, h - 20), (20, h - 20)]), (120, 110, 104))]
    for x in (100, 200):
        parts.append((rect(x - 4, 20, x + 4, h - 20), (236, 232, 222)))
    parts += [(rect(20, 206, w - 20, 216), (236, 232, 222)), (rect(130, 210, 146, 250), (110, 80, 70))]
    return Sprite(stack_d(w, h + 10, parts, seed=254), "okno-londyn", rim=2, clean=False)


@lru_cache(None)
def panele_sosna():
    """Ściana pracowni Herberta (2100 × 860): pionowe deski sęczastej sosny, okno z żaluzjami, korkowa tablica z kartkami."""
    w, h = 2100, 860
    sos = (196, 150, 96)
    parts = [(rect(0, 0, w, h), sos, dict(shade=0.12)), (rect(1500, 120, 1900, 520), (236, 232, 222), dict(edge=2)),
             (rect(300, 160, 760, 460), (176, 134, 90), dict(edge=2))]

    def detale(d, im):
        r = random.Random(77)
        for x in range(0, w, 90):
            if 1496 < x < 1904 and False:
                continue
            d.line([(x, 0), (x, h)], fill=_shade(sos, 0.7) + (255,), width=4)
            for _ in range(2):
                cx, cy = x + r.uniform(20, 70), r.uniform(40, 800)
                d.ellipse([cx - 7, cy - 10, cx + 7, cy + 10], fill=_shade(sos, 0.6) + (255,))
        d.rectangle([1500, 120, 1900, 520], fill=(236, 232, 222, 255))
        for y in range(136, 506, 22):
            d.rectangle([1516, y, 1884, y + 14], fill=(220, 214, 200, 255), outline=(190, 184, 170, 255))
        d.rectangle([300, 160, 760, 460], fill=(176, 134, 90, 255))
        for k in range(6):
            x0, y0 = 330 + (k % 3) * 140, 190 + (k // 3) * 130
            d.rectangle([x0, y0, x0 + 100, y0 + 100], fill=(240, 236, 222, 255), outline=(200, 190, 170, 255))
            d.ellipse([x0 + 44, y0 + 4, x0 + 56, y0 + 16], fill=(170, 40, 40, 255))
    return Sprite(stack_d(w, h, parts, seed=255, detale=detale), "panele-sosna", rim=0, clean=False, pad=0)


MEBLE["stol_polowy"] = (360, 200, [(rect(0, 0, 360, 18), (170, 140, 100)), (_band((40, 18), (320, 200), 14), (120, 90, 60)),
                                   (_band((320, 18), (40, 200), 14), (120, 90, 60))])
MEBLE["biurko_pisarza"] = (460, 230, [(rect(0, 0, 460, 26), (176, 130, 84)), (rect(10, 26, 170, 230), (150, 108, 68)), (rect(400, 26, 440, 230), (150, 108, 68)),
                                      (rect(30, 60, 150, 110), (176, 130, 84)), (rect(30, 130, 150, 180), (176, 130, 84))])
MEBLE["lozko_kz"] = (520, 200, [(rect(0, 70, 520, 170), (140, 50, 44), dict(edge=2)), (rect(0, 60, 520, 84), (220, 180, 90)), (rect(0, 20, 24, 200), (96, 64, 40)),
                                (rect(496, 50, 520, 200), (96, 64, 40)), (ell(80, 64, 60, 26), (230, 224, 206))])
# kołdra na łóżko (ujęcie „smierc”, reżyser 28.11: „w 51 oni nie mają nóg”): chory leży pod nią, widać go od pasa w górę
MEBLE["koldra_kz"] = (460, 140, [(rect(0, 22, 460, 140), (176, 128, 74), dict(edge=2)), (ell(270, 26, 170, 18), (176, 128, 74)),
                                 (rect(0, 100, 460, 105), (150, 104, 58)), (ell(22, 70, 22, 56), (232, 226, 208), dict(edge=2))])
MEBLE["skrzynka"] = (220, 160, [(rect(0, 0, 220, 20), (110, 70, 42)), (rect(6, 20, 214, 160), (96, 60, 36), dict(edge=2)),
                                (ell(60, 90, 26, 40), (130, 88, 56)), (ell(160, 90, 26, 40), (130, 88, 56)), (rect(100, 70, 120, 110), GOLD)])


@lru_cache(None)
def szczyt():
    """Jeden wielki szczyt Kaukazu (1100 × 640): dwa wierzchołki jak Elbrus, szeroka czapa śniegu, żleby."""
    w, h = 1100, 640
    kolor = (136, 140, 156)
    parts = [(poly([(0, h), (300, 220), (420, 90), (520, 140), (640, 60), (800, 230), (1100, h)]), kolor, dict(edge=3, shade=0.2, contrast=1.1)),
             (poly([(330, 200), (420, 90), (520, 140), (640, 60), (760, 200), (690, 190), (640, 230), (560, 180), (500, 230), (440, 170),
                    (380, 230)]), (246, 246, 244), dict(kind="gladki", contrast=0.6))]
    for x0 in (360, 470, 600, 700):
        parts.append((_band((x0, 240), (x0 - 40 + (x0 % 3) * 30, 520), 10), _shade(kolor, 0.8)))
    return Sprite(stack_d(w, h, parts, seed=260), "szczyt", rim=3, clean=False)


# =====================================================================================================================
# ---------- część fińska (film o Joulupukki „Before Santa, a Goat Knocked on Your Door”, 2.12.2026) ----------
# Kozły nuuttipukki (kożuch na lewą stronę, maska z kory brzozowej, rogi, witka z sauny jako ogon — Wikipedia: Saint Knut's
# Day, Public Domain Review), dzisiejsza fińska rodzina, gospodarze z XIX w. Dekoracje rysowane dla tego filmu (Wytyczne 1.33):
# nic z „Bonnie and Clyde” ani z Kaukazu.
# =====================================================================================================================

RUNO = (226, 214, 190)  # runo kożucha na lewą stronę
KORA = (236, 230, 214)  # kora brzozy
KORA_C = (58, 50, 44)  # przetchlinki kory
ROG = (150, 120, 84)
BAZA.update(maska=None, kozuch=None, ogon=False, sweter=None)


def _luk(x0, y0, dl, k0, skret, gr0, gr1, n=12):
    """Pas wygięty łukiem (róg): od (x0, y0) w kierunku k0 (stopnie, 0 — w prawo, -90 — w górę), skręca o `skret` stopni,
    grubość od gr0 do gr1."""
    pts_l, pts_r = [], []
    x, y = x0, y0
    for i in range(n + 1):
        u = i / n
        a = math.radians(k0 + skret * u)
        g = (gr0 + (gr1 - gr0) * u) / 2
        nx, ny = -math.sin(a), math.cos(a)
        pts_l.append((x + nx * g, y + ny * g))
        pts_r.append((x - nx * g, y - ny * g))
        x, y = x + math.cos(a) * dl / n, y + math.sin(a) * dl / n
    return poly(pts_l + pts_r[::-1])


_kapelusz_kz2 = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — kaptur z rogami kozła, chusta, czapki zimowe; reszta jak w poprzednich filmach
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    runo = dict(kind="gnieciony", contrast=1.6, edge=2)
    if k in ("rogi", "rogi_tyl", "rogi_dlugie"):
        kapt = s.get("kozuch") or RUNO
        parts.append((poly([(104, 120), (110, 72), (134, 54), (170, 54), (194, 72), (200, 112), (190, 100), (116, 104)]), kapt, runo))
        dl, gr = (150, 34) if k == "rogi_dlugie" else (118, 30)
        if k == "rogi_tyl":  # gag: najmniejszy założył rogi tyłem (zakręcone do przodu)
            parts += [(_luk(170, 66, dl, -100, 120, gr, 4), c, dict(edge=2)), (_luk(140, 64, dl * 0.9, -95, 115, gr, 4), _shade(c, 0.85), dict(edge=2))]
        else:  # rogi kozła: w górę i łukiem do tyłu
            parts += [(_luk(140, 64, dl, -80, -120, gr, 4), _shade(c, 0.85), dict(edge=2)), (_luk(170, 66, dl, -82, -115, gr, 4), c, dict(edge=2))]
        for n in range(5):  # pierścienie na rogach
            parts.append((rect(166 - n * 6, 52 - n * 15, 182 - n * 6, 56 - n * 15), _shade(c, 0.68)))
    elif k == "chusta":  # chusta zawiązana pod brodą (gospodyni XIX w.)
        parts += [(poly([(106, 120), (110, 72), (138, 52), (172, 54), (196, 74), (200, 120), (190, 176), (178, 186), (166, 170),
                         (192, 120), (184, 86), (152, 76), (122, 88), (116, 130), (124, 176), (116, 190), (104, 160)]), c, dict(edge=2)),
                  (ell(150, 190, 12, 9), _shade(c, 0.8))]
    elif k == "czapka_mik":  # czerwona czapka Mikołaja z białym otokiem i pomponem
        parts += [(poly([(108, 96), (198, 92), (190, 60), (160, 40), (120, 44), (86, 70), (70, 104), (84, 106), (100, 84)]), c, dict(edge=2)),
                  (rect(104, 86, 202, 104), (248, 246, 240), dict(kind="gnieciony", contrast=1.2)), (ell(74, 106, 13, 13), (248, 246, 240))]
    elif k == "czapka_welna":  # wełniana czapka z pomponem (dzisiejsze dzieci na dworze)
        parts += [(poly([(110, 98), (196, 96), (194, 66), (172, 48), (134, 48), (112, 66)]), c, dict(edge=2)),
                  (rect(108, 88, 198, 102), _shade(c, 0.8)), (ell(154, 42, 14, 12), (246, 244, 236))]
    else:
        _kapelusz_kz2(s, parts)


_korpus_img_kz2 = _korpus_img


def _korpus_img(s, seed_spec=None):  # noqa: F811 — kożuch na lewą stronę, maska z kory, witka-ogon, wzór swetra
    im = _korpus_img_kz2(s, seed_spec)
    if not (s["maska"] or s["kozuch"] or s["ogon"] or s["sweter"]):
        return im
    k = s["szer"]
    w, h = im.size
    L = s["nogi"]
    X = lambda x: w / 2 + (x - 150) * k
    Y = lambda y: y + L if y >= BIODRO else y
    r = random.Random(_ziarno_spec(s, seed_spec))
    rodzina = bool((seed_spec or s).get("ziarno"))
    parts, ogon = [], []
    if s["ogon"]:  # witka z sauny (vihta) przy plecach: brzozowe gałązki z liśćmi
        for n in range(6):
            ogon.append((_band((X(88), Y(380)), (X(30 - n * 6), Y(450 + n * 9)), 5), (96, 74, 52)))
        ogon.append((_kolka([(X(22 - n * 5), Y(450 + n * 10)) for n in range(6)] + [(X(40), Y(430)), (X(14), Y(480))], 16),
                     (112, 124, 64), dict(edge=2)))
        ogon.append((rect(X(82), Y(374), X(96), Y(392)), (150, 40, 36)))  # czerwona wstążka wiązania
    if not rodzina:  # dawna kolejność (inne lalki bez zmian); w rodzinie kostiumu ogon na końcu — reszta kawałków ma swoje ziarna
        parts, ogon = ogon, []
    if s["kozuch"]:
        c = s["kozuch"]
        parts.append((poly([(X(86), 206), (X(214), 206), (X(232), Y(556)), (X(68), Y(556))]), c,
                      dict(kind="gnieciony", contrast=1.7, edge=2, shade=0.16)))
        brzeg = [(X(70 + n * 13), Y(556) + (n % 2) * 4) for n in range(13)] + [(X(214 + (n % 2) * 4), 220 + n * 26) for n in range(13)]
        parts.append((_kolka(brzeg, 11), _shade(c, 1.05), dict(kind="gnieciony", contrast=1.5)))
        loki = [(X(r.uniform(92, 208)), r.uniform(220, 540) + (L if r.random() > 0.5 else 0)) for _ in range(40)]
        parts.append((_kolka(loki, 6), _shade(c, 0.9)))
        parts.append((_band((X(84), 336), (X(216), 330), 12), (120, 96, 60)))  # pas ze sznura
    if s["sweter"]:  # sweter w norweski wzór: pas na piersi z zygzakiem i kropkami
        c = s["sweter"]
        parts.append((rect(X(92), 236, X(208), 268), (246, 242, 232)))
        zz = [(X(92 + n * 9), 262 if n % 2 else 242) for n in range(14)]
        parts.append((lambda d, sc, zz=zz: d.line([(x * sc, y * sc) for x, y in zz], fill=255, width=int(5 * sc)), c))
        parts.append((_kolka([(X(100 + n * 18), 288) for n in range(7)], 3.5), (246, 242, 232)))
    if s["maska"] == "kora":  # maska z kory brzozowej na twarzy: owal, otwory na oczy, rozcięcie ust, przetchlinki
        parts.append((poly([(X(112), 96), (X(198), 94), (X(206), 132), (X(194), 178), (X(152), 192), (X(116), 178), (X(106), 134)]), KORA,
                      dict(kind="gladki", contrast=0.9, edge=2)))
        for n in range(7):
            x0, y0 = X(r.uniform(116, 186)), r.uniform(100, 180)
            parts.append((rect(x0, y0, x0 + r.uniform(8, 20), y0 + 3), KORA_C))
        parts += [(ell(X(137), 126, 9, 7), (24, 20, 18)), (ell(X(173), 124, 9, 7), (24, 20, 18)),
                  (poly([(X(150), 166), (X(186), 162), (X(184), 168), (X(152), 171)]), (30, 24, 20))]
    elif s["maska"] == "kora2":  # druga maska: prostokątna z brodą z łyka
        parts.append((poly([(X(110), 92), (X(200), 92), (X(202), 176), (X(110), 176)]), _shade(KORA, 0.96), dict(kind="gladki", edge=2)))
        for n in range(8):
            parts.append((_band((X(116 + n * 11), 176), (X(112 + n * 11), 214 + (n % 3) * 8), 6), (176, 150, 110)))
        parts += [(rect(X(126), 118, X(146), 130), (24, 20, 18)), (rect(X(164), 116, X(184), 128), (24, 20, 18)),
                  (rect(X(150), 156, X(182), 162), (30, 24, 20))]
        for n in range(6):
            x0, y0 = X(r.uniform(114, 190)), r.uniform(96, 170)
            parts.append((rect(x0, y0, x0 + r.uniform(10, 22), y0 + 3), KORA_C))
    elif s["maska"] == "opuszczona":  # maska zsunięta na szyję (gag z sąsiadem): twarz widać
        parts.append((poly([(X(116), 176), (X(196), 172), (X(200), 212), (X(152), 226), (X(112), 210)]), KORA, dict(kind="gladki", edge=2)))
        for n in range(4):
            parts.append((rect(X(124 + n * 16), 186 + (n % 2) * 14, X(136 + n * 16), 189 + (n % 2) * 14), KORA_C))
    parts += ogon
    over_ = stack(w, h, parts, seed=61 if rodzina else 61 + len(parts))
    im = im.copy()
    im.alpha_composite(over_)
    return im


_KOZIOL = dict(fryzura="krotkie", wlosy=(214, 180, 120), stroj="plaszcz", gora=RUNO, dol=(84, 70, 58), koszula=(226, 216, 196),
               krawat=None, buty=(70, 56, 44), kapelusz="rogi", kapelusz_kolor=ROG, maska="kora", kozuch=RUNO, ogon=True)
LALKI.update({
    # kozły nuuttipukki: trzy różne sylwetki, runa i maski (Wytyczne 1.6)
    "koziol": dict(_KOZIOL, ziarno="koziol"),
    "koziol2": dict(_KOZIOL, kozuch=(176, 150, 120), gora=(176, 150, 120), kapelusz="rogi_dlugie", kapelusz_kolor=(120, 96, 70),
                    maska="kora2", szer=1.08, nogi=16, ogon=False),
    "koziol3": dict(_KOZIOL, kozuch=(238, 232, 220), gora=(238, 232, 220), kapelusz="rogi_tyl", szer=0.9, dol=(70, 60, 54)),
    "koziol_odkryty": dict(_KOZIOL, maska="opuszczona", wasy=True, ziarno="koziol"),  # MATTI?! — ta sama lalka z maską na szyi (podmiana w klatce)
    # reżyser 3.12 (marker maska 0,87 s): łapie maskę i wyrzuca ją za siebie — ta sama lalka bez maski (ziarno rodziny „koziol”)
    "koziol_bez": dict(_KOZIOL, maska="brak", wasy=True, ziarno="koziol"),
    # przed przebraniem: młodzi mężczyźni w lnianych koszulach
    "chlopak": dict(fryzura="krotkie", wlosy=(214, 180, 120), stroj="kamizelka", gora=(110, 86, 60), dol=(84, 70, 58),
                    koszula=(226, 216, 196), krawat=None, buty=(70, 56, 44)),
    "chlopak_kozuch": dict(fryzura="krotkie", wlosy=(214, 180, 120), stroj="plaszcz", gora=RUNO, dol=(84, 70, 58), krawat=None,
                           buty=(70, 56, 44), kozuch=RUNO, ziarno="koziol"),
    "chlopak_maska": dict(fryzura="krotkie", wlosy=(214, 180, 120), stroj="plaszcz", gora=RUNO, dol=(84, 70, 58), krawat=None,
                          buty=(70, 56, 44), kozuch=RUNO, maska="kora", ziarno="koziol"),
    "chlopak_rogi": dict(_KOZIOL, ogon=False, ziarno="koziol"),
    "chlopak2": dict(fryzura="krotkie", wlosy=(120, 84, 52), stroj="koszula", gora=(196, 180, 150), dol=(70, 60, 54),
                     koszula=(196, 180, 150), krawat=None, buty=(60, 48, 38), szer=1.08, nogi=16),
    "chlopak3": dict(fryzura="krotkie", wlosy=(236, 214, 160), stroj="kamizelka", gora=(70, 84, 100), dol=(70, 60, 54),
                     koszula=(232, 224, 206), krawat=None, buty=(60, 48, 38), szer=0.9),
    # gospodarze XIX w.
    "gospodarz": dict(fryzura="krotkie", wlosy=(196, 176, 140), broda=True, wasy=True, stroj="kamizelka", gora=(92, 70, 50),
                      dol=(78, 66, 54), koszula=(228, 218, 198), krawat=None, buty=(64, 50, 40), szer=1.06),
    "gospodyni": dict(kobieta=True, wlosy=(170, 140, 100), fryzura="kok", kapelusz="chusta", kapelusz_kolor=(170, 50, 46),
                      stroj="sukienka", gora=(70, 80, 100), dol=(70, 80, 100), fartuch=(232, 224, 206), dluga=True, buty=(60, 46, 36)),
    # dzisiejsza fińska rodzina (Wigilia)
    "dziewczynka": dict(kobieta=True, wlosy=(232, 206, 150), fryzura="fala", stroj="sukienka", gora=(186, 50, 52), dol=(60, 70, 96),
                        sweter=(186, 50, 52), kolnierzyk=None, szer=0.9, buty=(40, 40, 46)),
    "chlopiec": dict(fryzura="krotkie", wlosy=(214, 186, 130), stroj="koszula", gora=(52, 84, 130), dol=(60, 60, 70), koszula=(52, 84, 130),
                     krawat=None, sweter=(52, 84, 130), szer=0.9, buty=(40, 40, 46)),
    "mama": dict(kobieta=True, wlosy=(150, 100, 60), fryzura="kok", stroj="sukienka", gora=(70, 110, 90), dol=(70, 110, 90),
                 sweter=(70, 110, 90), buty=(40, 34, 30)),
    "tata": dict(fryzura="krotkie", wlosy=(110, 80, 56), broda=True, wasy=True, stroj="koszula", gora=(90, 96, 110), dol=(60, 60, 70),
                 koszula=(90, 96, 110), krawat=None, sweter=(90, 96, 110), szer=1.08, buty=(40, 34, 30)),
    "joulupukki": dict(fryzura="siwe", wlosy=(244, 242, 236), siwe=True, broda=True, wasy=True, kapelusz="czapka_mik",
                       kapelusz_kolor=(180, 36, 40), stroj="plaszcz", gora=(180, 36, 40), dol=(180, 36, 40), koszula=(244, 240, 232),
                       krawat=None, pas=(40, 34, 30), buty=(36, 30, 28), szer=1.14),
    "joulupukki_rogi": dict(fryzura="siwe", wlosy=(244, 242, 236), siwe=True, broda=True, wasy=True, kapelusz="rogi",
                            kapelusz_kolor=ROG, kozuch=None, stroj="plaszcz", gora=(180, 36, 40), dol=(180, 36, 40),
                            koszula=(244, 240, 232), krawat=None, pas=(40, 34, 30), buty=(36, 30, 28), szer=1.14),
})


# ---------- wycinki zimy fińskiej ----------

@lru_cache(None)
def niebo_zima(pora="noc"):
    """Niebo zimowe 1760 × 900: noc (granat z fioletem), zmierzch (różowo-pomarańczowy przy horyzoncie), dzień (blady błękit)."""
    w, h = 1760, 900
    gora, dol = {"noc": ((18, 24, 54), (52, 60, 98)), "zmierzch": ((70, 70, 120), (236, 156, 120)), "dzien": ((150, 180, 214), (226, 232, 236)),
                 "sine": ((30, 44, 80), (90, 110, 150))}[pora]
    a = np.linspace(0, 1, h)[:, None, None]
    im = (np.array(gora)[None, None] * (1 - a) + np.array(dol)[None, None] * a).repeat(w, 1).astype(np.uint8)
    img = Image.fromarray(im, "RGB").convert("RGBA")
    return Sprite(img, f"niebo-zima-{pora}", rim=0, clean=False, pad=0)


@lru_cache(None)
def swierk(v=0, snieg=True):
    """Świerk z czapami śniegu (piętra gałęzi)."""
    r = random.Random(v + 300)
    w, h = 300, 620
    ciemny = (34, 62, 52) if v % 2 == 0 else (40, 70, 56)
    parts = [(rect(140, 540, 160, 620), (76, 56, 42))]
    for n in range(7):
        y = 60 + n * 74
        sz = 40 + n * 18
        parts.append((poly([(150, y - 70), (150 + sz, y + 26), (150 - sz, y + 26)]), _shade(ciemny, 1 + 0.03 * (n % 2)), dict(edge=2)))
        if snieg:
            parts.append((poly([(150 - sz * 0.8, y + 18), (150 - sz * 0.3, y + 6), (150 + sz * 0.2 + r.uniform(-6, 6), y + 14),
                                (150 + sz * 0.8, y + 20), (150 + sz * 0.6, y + 28), (150 - sz * 0.6, y + 28)]), (244, 246, 250)))
    return Sprite(stack(w, h, parts, seed=310 + v), f"swierk-{v}-{snieg}", rim=2, clean=False)


@lru_cache(None)
def brzoza(v=0):
    """Brzoza zimą: biały pień z czarnymi kreskami, gołe gałązki."""
    r = random.Random(v + 320)
    w, h = 320, 640
    parts = [(_band((160, 640), (166, 40), 26), (236, 234, 226))]
    for n in range(9):
        y = r.uniform(80, 600)
        parts.append((rect(150, y, 150 + r.uniform(10, 22), y + 4), (40, 36, 34)))
    for n in range(7):
        y = 60 + n * 60
        s_ = 1 if n % 2 else -1
        parts.append((_band((163, y), (163 + s_ * r.uniform(60, 120), y - r.uniform(30, 70)), 5), (90, 76, 66)))
    return Sprite(stack(w, h, parts, seed=330 + v), f"brzoza-{v}", rim=2, clean=False)


@lru_cache(None)
def zaspa(v=0, w=2200, h=200, kolor=(240, 244, 250)):
    """Pas zasp: miękkie garby śniegu z niebieskim cieniem u dołu."""
    r = random.Random(v + 340)
    pts = [(x, 60 + r.uniform(-30, 30)) for x in range(0, w + 100, 110)]
    parts = [(_kolka(pts, 70), kolor, dict(kind="gladki", contrast=0.6, edge=2)), (rect(0, 60, w, h), kolor, dict(kind="gladki", contrast=0.6)),
             (rect(0, h - 40, w, h), _shade(kolor, 0.86))]
    return Sprite(stack(w, h, parts, seed=350 + v), f"zaspa-{v}-{w}-{kolor}", rim=2, clean=False)


@lru_cache(None)
def dom_wsi(v=0):
    """Niski dom z bali w wiosce XIX w.: szare bale, dach pod śniegiem, małe okienko, czasem dym z komina."""
    w, h = 520, 340
    bale = [(122, 104, 88), (110, 96, 84), (132, 112, 92)][v % 3]
    parts = [(rect(30, 130, 490, 340), bale, dict(edge=2, shade=0.18))]
    for y in range(140, 340, 26):
        parts.append((rect(30, y, 490, y + 4), _shade(bale, 0.72)))
    parts += [(poly([(0, 140), (260, 40), (520, 140)]), (96, 84, 76), dict(edge=2)),
              (poly([(-10, 146), (40, 116), (260, 26), (480, 116), (530, 146), (480, 140), (260, 56), (40, 140)]), (244, 246, 250)),
              (rect(330, 190, 400, 250), (236, 196, 110) if v % 2 == 0 else (60, 60, 70)), (rect(360, 190, 366, 250), (80, 64, 50)),
              (rect(120, 210, 190, 340), (78, 60, 46))]
    if v % 3 != 1:
        parts.append((rect(380, 30, 412, 100), (110, 96, 88)))
    return Sprite(stack(w, h, parts, seed=360 + v), f"dom-wsi-{v}", rim=2, clean=False)


@lru_cache(None)
def plot_zerdzie(w=1400, h=150):
    """Fiński płot z ukośnych żerdzi (riukuaita)."""
    parts = []
    for x in range(0, w, 70):
        parts.append((_band((x, h), (x + 10, 10), 10), (120, 100, 80)))
        parts.append((_band((x - 30, h - 10), (x + 70, 30), 9), (134, 112, 88)))
    return Sprite(stack(w, h, parts, seed=370), f"plot-zerdzie-{w}", rim=2, clean=False)


@lru_cache(None)
def chata(v=0):
    """Chata z bali nocą (z zewnątrz): ciemne bale, drzwi z deskami i hakiem na latarnię, okienko z ciepłym światłem.
    Dach bez śniegu — czapę śniegu rysuje osobno `czapa_sniegu` (gag: zsuwa się na kozły)."""
    w, h = 900, 560
    bale = (96, 74, 58)
    parts = [(rect(40, 170, 860, 560), bale, dict(edge=2, shade=0.2))]
    for y in range(180, 560, 30):
        parts.append((rect(40, y, 860, y + 5), _shade(bale, 0.7)))
    for x in (40, 860):  # zamki bali na rogach
        for y in range(180, 560, 30):
            parts.append((ell(x, y + 14, 16, 12), _shade(bale, 1.1)))
    parts += [(poly([(0, 186), (450, 30), (900, 186)]), (70, 58, 50), dict(edge=2)),
              (rect(560, 270, 690, 380), (246, 200, 110)), (rect(620, 270, 628, 380), (70, 54, 42)), (rect(560, 322, 690, 328), (70, 54, 42)),
              (rect(300, 300, 450, 560), (70, 52, 40), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=380 + v), f"chata-{v}", rim=2, clean=False)


CHATA_DRZWI = (375, 300, 450, 560)  # środek x, góra, szerokość, dół drzwi na arkuszu chaty (900 × 560)


@lru_cache(None)
def czapa_sniegu(w=940, h=120):
    parts = [(poly([(0, 110), (470, 0), (940, 110), (900, 120), (470, 30), (40, 120)]), (244, 246, 250), dict(kind="gladki", edge=2)),
             (_kolka([(x, 112) for x in range(40, 920, 60)], 14), (244, 246, 250))]
    return Sprite(stack(w, h, parts, seed=390), "czapa-sniegu", rim=2, clean=False)


@lru_cache(None)
def drzwi_deski(otwarte=False):
    """Skrzydło drzwi chaty z desek (150 × 260) z żelazną klamką."""
    w, h = 150, 260
    parts = [(rect(0, 0, w, h), (92, 70, 54), dict(edge=2))]
    for x in range(0, w, 30):
        parts.append((rect(x, 0, x + 3, h), (64, 48, 38)))
    parts += [(rect(0, 40, w, 52), (70, 52, 40)), (rect(0, 200, w, 212), (70, 52, 40)), (ell(124, 140, 7, 7), (40, 36, 34))]
    return Sprite(stack(w, h, parts, seed=391), "drzwi-deski", rim=2, clean=False)


@lru_cache(None)
def latarnia_wis():
    """Latarnia ze świecą (żelazo i szkiełka)."""
    w, h = 80, 130
    parts = [(rect(36, 0, 44, 20), (40, 36, 34)), (poly([(14, 34), (66, 34), (60, 112), (20, 112)]), (40, 36, 34), dict(edge=2)),
             (poly([(22, 42), (58, 42), (54, 104), (26, 104)]), (250, 214, 130)), (poly([(8, 34), (40, 14), (72, 34)]), (40, 36, 34))]
    return Sprite(stack(w, h, parts, seed=392), "latarnia-wis", rim=2, clean=False)


@lru_cache(None)
def sciana_bale(v=0):
    """Ściana izby z bali (2200 × 820), od środka: bale, szpary z mchem, półka na misy."""
    w, h = 2200, 820
    base = [(138, 106, 78), (124, 98, 74)][v % 2]
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.12, contrast=0.8))]
    def det(d, im):
        for y in range(0, h, 64):
            d.rectangle([0, y, w, y + 6], fill=_shade(base, 0.68) + (255,))
            d.rectangle([0, y + 6, w, y + 9], fill=(110, 120, 70, 200))
        d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.6) + (255,))
    return Sprite(stack_d(w, h, parts, seed=400 + v, detale=det), f"sciana-bale-{v}", rim=0, clean=False, pad=0)


@lru_cache(None)
def stol_dlugi():
    """Długi stół z desek w izbie (1100 × 300): blat, nogi na krzyż."""
    w, h = 1100, 300
    parts = [(rect(0, 20, w, 62), (142, 108, 76), dict(edge=2)), (rect(0, 58, w, 70), (110, 84, 60)),
             (_band((120, 66), (60, 300), 22), (118, 90, 64)), (_band((120, 66), (180, 300), 22), (118, 90, 64)),
             (_band((980, 66), (920, 300), 22), (118, 90, 64)), (_band((980, 66), (1040, 300), 22), (118, 90, 64))]
    return Sprite(stack(w, h, parts, seed=410), "stol-dlugi", rim=2, clean=False)


STOL_BLAT = 20  # górna krawędź blatu na arkuszu stołu (rzeczy stoją dnem na tej wysokości)


@lru_cache(None)
def resztki():
    """Resztki uczty na blat (1000 × 120): kość szynki, dwie zapiekanki w glinianych formach, talerz ze śledziem, chleb."""
    w, h = 1000, 120
    parts = [(ell(120, 96, 90, 22), (226, 220, 206)), (poly([(70, 92), (170, 70), (190, 86), (90, 104)]), (196, 120, 110)),
             (_band((150, 78), (210, 60), 10), (240, 232, 214)),
             (rect(290, 70, 450, 116), (170, 96, 60), dict(edge=2)), (rect(300, 76, 440, 92), (230, 140, 60)),
             (rect(500, 74, 640, 116), (150, 86, 56), dict(edge=2)), (rect(510, 80, 630, 94), (196, 160, 92)),
             (ell(760, 104, 80, 16), (222, 222, 226)), (poly([(710, 100), (800, 92), (816, 100), (720, 108)]), (170, 180, 190)),
             (ell(910, 92, 60, 26), (150, 104, 62), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=411), "resztki", rim=2, clean=False)


@lru_cache(None)
def beczka():
    w, h = 240, 300
    parts = [(poly([(30, 10), (210, 10), (236, 150), (210, 290), (30, 290), (4, 150)]), (98, 60, 38), dict(edge=2, shade=0.2))]
    for x in (60, 100, 140, 180):  # klepki
        parts.append((_band((x, 14), (x + (x - 120) * 0.12, 286), 3), (150, 104, 66)))
    for y in (40, 150, 260):
        parts.append((rect(10, y - 8, 230, y + 8), (60, 56, 54)))
    parts.append((rect(110, 200, 150, 226), (90, 70, 50)))  # czop
    return Sprite(stack(w, h, parts, seed=412), "beczka", rim=2, clean=False)


@lru_cache(None)
def dzban():
    w, h = 120, 160
    parts = [(poly([(30, 20), (90, 20), (100, 60), (108, 150), (12, 150), (20, 60)]), (176, 120, 84), dict(edge=2)),
             (_band((100, 50), (118, 100), 10), (176, 120, 84)), (rect(24, 14, 96, 26), (150, 100, 70))]
    return Sprite(stack(w, h, parts, seed=413), "dzban", rim=2, clean=False)


@lru_cache(None)
def swieca():
    w, h = 40, 120
    parts = [(rect(12, 40, 28, 120), (240, 232, 210)), (flame(14, 34), (250, 200, 90)) if False else (ell(20, 26, 7, 14), (250, 200, 90))]
    return Sprite(stack(w, h, parts, seed=414), "swieca", rim=2, clean=False)


@lru_cache(None)
def lawa():
    w, h = 900, 120
    parts = [(rect(0, 10, w, 40), (130, 98, 70), dict(edge=2)), (rect(60, 40, 90, 120), (110, 84, 60)), (rect(810, 40, 840, 120), (110, 84, 60))]
    return Sprite(stack(w, h, parts, seed=415), "lawa", rim=2, clean=False)


@lru_cache(None)
def sciana_obory():
    w, h = 2200, 820
    parts = [(rect(0, 0, w, h), (110, 84, 62), dict(edge=0, shade=0.14, contrast=0.9))]
    def det(d, im):
        for x in range(0, w, 90):
            d.rectangle([x, 0, x + 5, h], fill=(78, 60, 46, 255))
        d.rectangle([0, 200, w, 216], fill=(86, 66, 50, 255))
    return Sprite(stack_d(w, h, parts, seed=420, detale=det), "sciana-obory", rim=0, clean=False, pad=0)


@lru_cache(None)
def siano(v=0):
    r = random.Random(v + 430)
    w, h = 600, 260
    pts = [(r.uniform(60, 540), r.uniform(80, 200)) for _ in range(20)]
    parts = [(_kolka(pts, 60), (214, 186, 110), dict(kind="gnieciony", contrast=1.4, edge=2)), (rect(20, 180, 580, 260), (200, 172, 100))]
    return Sprite(stack(w, h, parts, seed=431 + v), f"siano-{v}", rim=2, clean=False)


@lru_cache(None)
def stos_drew():
    """Stos polan (500 × 260) — czoła polan jako jasne krążki."""
    w, h = 500, 260
    parts = [(rect(10, 40, 490, 260), (110, 84, 60), dict(edge=2))]
    for y in range(60, 250, 38):
        for x in range(30 + (y // 38) % 2 * 18, 480, 38):
            parts.append((ell(x, y, 17, 16), (196, 160, 116)))
    parts.append((poly([(0, 46), (250, 0), (500, 46)]), (244, 246, 250)))
    return Sprite(stack(w, h, parts, seed=440), "stos-drew", rim=2, clean=False)


@lru_cache(None)
def polano():
    return Sprite(stack(90, 40, [(rect(0, 4, 90, 36), (126, 94, 64), dict(edge=2)), (ell(84, 20, 8, 15), (196, 160, 116))], seed=441),
                  "polano", rim=2, clean=False)


@lru_cache(None)
def sanie():
    """Sanie z płozami (520 × 220)."""
    w, h = 520, 220
    parts = [(rect(60, 60, 440, 150), (140, 60, 46), dict(edge=2)), (rect(70, 70, 430, 90), (176, 84, 60)),
             (_band((20, 190), (500, 190), 10), (60, 56, 54)), (_band((500, 190), (512, 140), 10), (60, 56, 54)),
             (rect(120, 150, 134, 190), (60, 56, 54)), (rect(380, 150, 394, 190), (60, 56, 54))]
    return Sprite(stack(w, h, parts, seed=442), "sanie", rim=2, clean=False)


@lru_cache(None)
def lod(w=2200, h=260):
    """Tafla zamarzniętego jeziora: błękitny lód z rysami i śniegiem przy brzegu."""
    r = random.Random(450)
    parts = [(rect(0, 0, w, h), (150, 176, 200), dict(kind="gladki", contrast=0.7))]
    for _ in range(14):
        x, y = r.uniform(0, w), r.uniform(20, h)
        parts.append((_band((x, y), (x + r.uniform(80, 200), y + r.uniform(-20, 20)), 3), (210, 226, 236)))
    parts.append((rect(0, 0, w, 20), (232, 238, 246)))
    return Sprite(stack(w, h, parts, seed=451), "lod", rim=0, clean=False, pad=0)


@lru_cache(None)
def brzeg_swierki(w=2400, h=260):
    """Ciemna linia lasu świerkowego na drugim brzegu jeziora."""
    r = random.Random(452)
    parts = [(rect(0, 200, w, h), (20, 34, 34))]
    for x in range(0, w, 40):
        hh = r.uniform(90, 200)
        parts.append((poly([(x - 34, 220), (x, 220 - hh), (x + 34, 220)]), (22, 38, 38)))
    return Sprite(stack(w, h, parts, seed=453), "brzeg-swierki", rim=2, clean=False)


@lru_cache(None)
def zorza(v=0, kolor=(110, 230, 170)):
    """Wstęga zorzy z bibuły (1600 × 360): falujący pas, przezroczysty u góry."""
    r = random.Random(460 + v)
    w, h = 1600, 360
    fala = [(x, 180 + 70 * math.sin(x / 260 + v) + r.uniform(-10, 10)) for x in range(0, w + 80, 80)]
    pts = [(x, y - 120) for x, y in fala] + [(x, y + 40) for x, y in fala[::-1]]
    im = stack(w, h, [(poly(pts), kolor, dict(kind="gladki", contrast=0.5))], seed=461 + v)
    a = np.asarray(im).astype(np.float32)
    grad = np.linspace(0.25, 1.0, h)[:, None]
    a[..., 3] *= grad
    return Sprite(Image.fromarray(a.astype(np.uint8), "RGBA"), f"zorza-{v}-{kolor}", rim=0, clean=False)


@lru_cache(None)
def mitra_sylwetka():
    """Mitra biskupia wschodząca nad horyzontem zamiast księżyca: biała z drugą warstwą złotych lamówek, złoty pas
    pośrodku z czerwonym krzyżem i dwie czerwone wstęgi (infuły) pod spodem — reżyser 3.12: „zrób mitrę bardziej wyraźną”."""
    w, h = 220, 300
    zloto, biel, czerw = (222, 176, 60), (252, 248, 236), (178, 40, 38)
    parts = [(poly([(40, 248), (14, 268), (24, 300), (60, 300), (66, 248)]), czerw, dict(edge=2)),  # infuły
             (poly([(154, 248), (160, 300), (196, 300), (206, 268), (180, 248)]), czerw, dict(edge=2)),
             (poly([(24, 252), (24, 108), (110, 0), (196, 108), (196, 252)]), zloto, dict(edge=3)),  # złota lamówka
             (poly([(36, 240), (36, 114), (110, 18), (184, 114), (184, 240)]), biel, dict(kind="gladki", edge=1)),
             (rect(98, 24, 122, 252), zloto), (rect(24, 206, 196, 228), zloto),
             (rect(104, 70, 116, 150), czerw), (rect(84, 96, 136, 108), czerw)]  # krzyż
    return Sprite(stack(w, h, parts, seed=470), "mitra-sylwetka-2", rim=2, clean=False)


@lru_cache(None)
def smuga_zorzy():
    """Pionowa smuga światła zorzy (60 × 400): miękka w poziomie, gaśnie ku górze i ku dołowi — rysowana addytywnie,
    przesuwa się po wstęgach, żeby zorza się mieniła (reżyser 3.12, marker koniec1: „te zorze niech się mienią”)."""
    w, h = 60, 400
    xs = np.linspace(-1, 1, w)[None, :]
    ys = np.linspace(0, 1, h)[:, None]
    a = np.exp(-(xs ** 2) / 0.18) * np.clip(np.sin(np.pi * ys) ** 1.5, 0, 1) * (0.55 + 0.45 * ys)
    im = np.zeros((h, w, 4), np.uint8)
    im[..., :3] = 255
    im[..., 3] = (a * 255).astype(np.uint8)
    return Sprite(Image.fromarray(im, "RGBA"), "smuga-zorzy", rim=0, clean=False)


# ---------- dzisiejszy dom ----------

@lru_cache(None)
def sciana_pokoju():
    """Ściana dzisiejszego pokoju (2200 × 820): jasne pionowe panele, biała listwa, obrazek z łosiem."""
    w, h = 2200, 820
    base = (196, 206, 210)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.1, contrast=0.6))]
    def det(d, im):
        for x in range(0, w, 110):
            d.rectangle([x, 0, x + 3, h - 60], fill=_shade(base, 0.86) + (255,))
        d.rectangle([0, h - 64, w, h], fill=(244, 242, 236, 255))
    return Sprite(stack_d(w, h, parts, seed=480, detale=det), "sciana-pokoju", rim=0, clean=False, pad=0)


@lru_cache(None)
def podloga_jasna():
    w, h = 2200, 200
    kolor = (206, 180, 140)
    im = stack(w, h, [(rect(0, 0, w, h), kolor, dict(shade=0.2))], seed=481)
    d = ImageDraw.Draw(im)
    for y in range(0, h, 30):
        d.line([(0, y), (w, y)], fill=_shade(kolor, 0.82) + (200,), width=2)
    return Sprite(im, "podloga-jasna", rim=0, clean=False, pad=0)


@lru_cache(None)
def dywan_paski(w=900, h=90):
    """Dywanik ze szmat w paski (räsymatto)."""
    kol = [(190, 60, 60), (240, 236, 226), (60, 90, 130), (240, 236, 226), (200, 160, 70)]
    parts = [(rect(0, 0, w, h), (240, 236, 226))]
    for n, x in enumerate(range(0, w, 60)):
        parts.append((rect(x, 0, x + 30, h), kol[n % len(kol)], dict(kind="gnieciony", contrast=1.2)))
    return Sprite(stack(w, h, parts, seed=482), f"dywan-paski-{w}", rim=2, clean=False)


@lru_cache(None)
def okno_wigilia(noc=True):
    """Okno dzisiejszego domu w Wigilię: biała rama, noc i śnieg za szybą, świecznik-łuk z siedmioma światełkami."""
    w, h = 300, 360
    szyba = (34, 44, 82) if noc else (170, 200, 220)
    parts = [(rect(0, 0, w, h), (246, 244, 238), dict(edge=2)), (rect(20, 20, w - 20, h - 40), szyba, dict(kind="gladki", contrast=0.5)),
             (rect(146, 20, 154, h - 40), (246, 244, 238)), (rect(20, 150, w - 20, 158), (246, 244, 238)),
             (rect(-10, h - 40, w + 10, h - 20), (236, 232, 222))]
    for n in range(14):
        parts.append((ell(30 + (n * 53) % 240, 30 + (n * 37) % 260, 3, 3), (240, 244, 250)))
    luk = [(60 + n * 30, h - 46 - 40 * math.sin(math.pi * n / 6)) for n in range(7)]
    parts.append((poly([(52, h - 40), (248, h - 40), (248, h - 50), (52, h - 50)]), (240, 236, 226)))
    for x, y in luk:
        parts += [(rect(x - 3, y, x + 3, h - 48), (240, 236, 226)), (ell(x, y - 6, 5, 8), (255, 220, 120))]
    return Sprite(stack(w, h, parts, seed=483 + noc), f"okno-wigilia-{noc}", rim=2, clean=False)


@lru_cache(None)
def piec_kaflowy():
    """Biały piec kaflowy w rogu pokoju (fiński kakluuni) z mosiężnymi drzwiczkami i rurą komina."""
    w, h = 300, 640
    parts = [(rect(20, 60, 280, 640), (236, 232, 222), dict(edge=2, shade=0.14)), (rect(10, 40, 290, 70), (226, 220, 206)),
             (rect(110, 0, 190, 44), (200, 194, 182))]
    for y in range(80, 640, 56):
        for x in (20, 150):
            parts.append((rect(x + 4, y, x + 126, y + 3), (206, 200, 188)))
    parts += [(rect(100, 420, 200, 520), (184, 150, 80), dict(edge=2)), (rect(112, 432, 188, 508), (60, 46, 38))]
    return Sprite(stack(w, h, parts, seed=484), "piec-kaflowy", rim=2, clean=False)


PIEC_PALENISKO = (150, 470)  # środek drzwiczek paleniska na arkuszu pieca (300 × 640)


@lru_cache(None)
def choinka():
    """Choinka: świerk z białymi lampkami, słomianymi gwiazdkami i gwiazdą na czubku."""
    r = random.Random(490)
    w, h = 360, 640
    parts = [(rect(166, 560, 194, 640), (90, 66, 46)), (rect(130, 600, 230, 640), (170, 50, 46))]
    for n in range(6):
        y = 80 + n * 82
        sz = 50 + n * 22
        parts.append((poly([(180, y - 70), (180 + sz, y + 40), (180 - sz, y + 40)]), (40, 84, 60), dict(edge=2)))
    for _ in range(26):
        y = r.uniform(60, 540)
        dx = (y - 40) * 0.3
        parts.append((ell(180 + r.uniform(-dx, dx), y, 5, 5), (255, 236, 160)))
    for _ in range(8):
        y = r.uniform(100, 520)
        dx = (y - 40) * 0.28
        x0 = 180 + r.uniform(-dx, dx)
        parts.append((poly([(x0, y - 12), (x0 + 4, y - 3), (x0 + 12, y), (x0 + 4, y + 3), (x0, y + 12), (x0 - 4, y + 3), (x0 - 12, y), (x0 - 4, y - 3)]),
                      (222, 190, 110)))
    parts.append((poly([(180, 0), (190, 22), (214, 24), (196, 38), (202, 62), (180, 48), (158, 62), (164, 38), (146, 24), (170, 22)]), (236, 196, 90)))
    return Sprite(stack(w, h, parts, seed=491), "choinka", rim=2, clean=False)


@lru_cache(None)
def stol_dzis():
    """Stół z białym obrusem (700 × 300)."""
    w, h = 700, 300
    parts = [(poly([(0, 30), (700, 30), (690, 150), (10, 150)]), (246, 244, 238), dict(edge=2, kind="gladki")),
             (rect(40, 150, 64, 300), (150, 110, 74)), (rect(636, 150, 660, 300), (150, 110, 74)),
             (rect(0, 120, 700, 128), (190, 60, 60))]
    return Sprite(stack(w, h, parts, seed=492), "stol-dzis", rim=2, clean=False)


STOL_DZIS_BLAT = 30


@lru_cache(None)
def garnek():
    """Garnek grzanego wina (glögi) z pokrywką odsuniętą na bok."""
    w, h = 220, 170
    parts = [(poly([(20, 40), (200, 40), (190, 160), (30, 160)]), (180, 50, 46), dict(edge=2)), (rect(14, 34, 206, 48), (150, 40, 38)),
             (ell(110, 44, 92, 8), (110, 30, 40)), (rect(0, 60, 22, 74), (60, 56, 54)), (rect(198, 60, 220, 74), (60, 56, 54))]
    return Sprite(stack(w, h, parts, seed=493), "garnek", rim=2, clean=False)


@lru_cache(None)
def kubek(kolor=(236, 232, 222)):
    w, h = 80, 90
    parts = [(rect(6, 10, 60, 90), kolor, dict(edge=2)), (_band((60, 30), (76, 60), 9), kolor), (rect(6, 10, 60, 18), (120, 40, 50))]
    return Sprite(stack(w, h, parts, seed=494), f"kubek-{kolor}", rim=2, clean=False)


@lru_cache(None)
def chochla():
    w, h = 60, 260
    parts = [(_band((30, 0), (30, 210), 8), (196, 196, 200)), (ell(30, 226, 26, 22), (196, 196, 200), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=495), "chochla", rim=2, clean=False)


@lru_cache(None)
def miotla():
    """Miotła z witek na kiju (rekwizyt taty i gospodarza)."""
    w, h = 90, 520
    parts = [(_band((45, 0), (45, 380), 10), (150, 112, 70)), (poly([(20, 370), (70, 370), (90, 520), (0, 520)]), (196, 168, 100), dict(kind="gnieciony"))]
    return Sprite(stack(w, h, parts, seed=496), "miotla", rim=2, clean=False)


@lru_cache(None)
def recznik():
    w, h = 70, 200
    parts = [(rect(0, 0, 70, 200), (240, 236, 226), dict(kind="gnieciony")), (rect(0, 170, 70, 186), (190, 60, 60))]
    return Sprite(stack(w, h, parts, seed=497), "recznik", rim=2, clean=False)


@lru_cache(None)
def wieszak():
    """Wieszak na ścianie przy drzwiach (deska z kołkami)."""
    w, h = 260, 60
    parts = [(rect(0, 10, 260, 40), (150, 112, 74), dict(edge=2))]
    for x in (40, 110, 180, 230):
        parts.append((rect(x, 30, x + 10, 60), (110, 84, 60)))
    return Sprite(stack(w, h, parts, seed=498), "wieszak", rim=2, clean=False)


@lru_cache(None)
def drzwi_wejsciowe():
    """Drzwi wejściowe dzisiejszego domu: drewno, okienko, wieniec ze świerku z czerwoną kokardą (200 × 430)."""
    w, h = 200, 430
    parts = [(rect(0, 0, w, h), (120, 84, 56), dict(edge=2)), (rect(30, 30, 170, 190), (96, 66, 44)), (rect(30, 230, 170, 400), (96, 66, 44)),
             (rect(70, 50, 130, 120), (60, 70, 110)), (ell(170, 240, 8, 8), (200, 170, 90)),
             (_kolka([(100 + 40 * math.cos(a / 8 * math.tau), 160 + 40 * math.sin(a / 8 * math.tau)) for a in range(8)], 16), (40, 84, 60)),
             (poly([(90, 196), (110, 196), (120, 214), (80, 214)]), (190, 40, 40))]
    return Sprite(stack(w, h, parts, seed=499), "drzwi-wejsciowe", rim=2, clean=False)


@lru_cache(None)
def framuga():
    """Biała framuga wokół drzwi wejściowych (240 × 450: skrzydło 200 × 430 w środku, listwy po 20 px): przykrywa krawędź
    otworu, więc między drzwiami a ścianą nie ma szpary, kiedy skrzydło drży albo się otwiera (reżyser 3.12)."""
    w, h = 240, 450
    c = (238, 234, 224)
    parts = [(rect(0, 0, 24, h), c, dict(edge=2)), (rect(216, 0, 240, h), c, dict(edge=2)), (rect(0, 0, 240, 24), c, dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=503), "framuga", rim=2, clean=False)


@lru_cache(None)
def otwor_drzwi(zima=True):
    """Otwór drzwi widziany od środka, gdy skrzydło się otwiera: sina noc XIX w. z zamiecią (200 × 430 — dokładnie tyle co
    skrzydło drzwi; reżyser 3.12: „są szpary wokół drzwi, ma ich nie być”)."""
    w, h = 200, 430
    parts = [(rect(0, 0, w, h), (36, 50, 86)), (rect(0, 300, w, h), (200, 214, 230))]
    for n in range(18):
        parts.append((ell((n * 47) % w, (n * 71) % 300, 3, 3), (236, 240, 248)))
    parts.append((poly([(20, 300), (60, 240), (100, 300)]), (24, 34, 40)))  # dach domu w oddali
    return Sprite(stack(w, h, parts, seed=500), f"otwor-drzwi-{zima}", rim=0, clean=False)


@lru_cache(None)
def dom_czerwony():
    """Dzisiejszy fiński dom z zewnątrz (1100 × 640): czerwone deski, białe obramienia, dach pod śniegiem, okna ze świecznikami."""
    w, h = 1100, 640
    red = (156, 50, 42)
    parts = [(rect(60, 220, 1040, 640), red, dict(edge=2, shade=0.16))]
    for x in range(70, 1040, 22):
        parts.append((rect(x, 220, x + 3, 640), _shade(red, 0.78)))
    parts += [(poly([(20, 236), (550, 40), (1080, 236)]), (70, 62, 60), dict(edge=2)),
              (poly([(0, 244), (550, 30), (1100, 244), (1060, 250), (550, 64), (40, 250)]), (244, 246, 250)),
              (rect(470, 380, 590, 640), (110, 78, 52), dict(edge=2)), (rect(460, 370, 600, 384), (246, 244, 238))]
    for x in (180, 760):
        parts += [(rect(x, 300, x + 170, 470), (246, 244, 238)), (rect(x + 14, 314, x + 156, 456), (250, 214, 130)),
                  (rect(x + 83, 314, x + 87, 456), (246, 244, 238))]
        for n in range(5):
            parts.append((ell(x + 30 + n * 28, 440 - 18 * math.sin(math.pi * n / 4), 4, 6), (255, 250, 220)))
    return Sprite(stack(w, h, parts, seed=501), "dom-czerwony", rim=2, clean=False)


DOM_DRZWI = (530, 380, 120, 640)  # środek x, góra, szerokość, dół drzwi na arkuszu domu (1100 × 640)


@lru_cache(None)
def rama_foto(w=420, h=320):
    """Pusta rama fotografii na nitkach (zjeżdża, zanim błyśnie magnezja)."""
    parts = [(rect(0, 0, w, h), (96, 70, 48), dict(edge=2)), (rect(22, 22, w - 22, h - 22), (226, 214, 186), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=502), f"rama-foto-{w}", rim=2, clean=False)


@lru_cache(None)
def foto_zastepcze(w=1280, h=720):
    """Karta zastępcza za prawdziwe zdjęcie nuuttipukki z 1928 (Public Domain Review): sepia, napis, że zdjęcie czeka na
    zgodę reżysera na pobranie — nie udaje zdjęcia."""
    parts = [(rect(0, 0, w, h), (196, 176, 140), dict(kind="gladki", contrast=0.6)), (rect(40, 40, w - 40, h - 40), (170, 150, 116)),
             (glyphs("PHOTO · NUUTTIPUKKI · 1928", 56, FONT_PL, PL_IDX, (w / 2, h / 2 - 30), "mm"), (70, 54, 40), dict(kind="gladki")),
             (glyphs("placeholder — real photo after approval", 30, FONT_PL, PL_IDX, (w / 2, h / 2 + 40), "mm"), (90, 72, 54),
              dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=503), "foto-zastepcze", rim=0, clean=False, pad=0)


@lru_cache(None)
def galaz_swierku():
    """Przedplan: gałąź świerku z czapą śniegu zwisająca z góry kadru (nieostra) — zamiast gałęzi „Pierwszego cesarza”."""
    w, h = 520, 260
    parts = [(_band((0, 40), (500, 120), 12), (70, 54, 40))]
    for n in range(12):
        x = 30 + n * 40
        y = 40 + n * 7
        parts.append((poly([(x, y), (x + 30, y + 70), (x - 30, y + 70)]), (34, 66, 54)))
        parts.append((poly([(x - 20, y + 30), (x + 22, y + 24), (x + 26, y + 36), (x - 22, y + 40)]), (244, 246, 250)))
    return Sprite(stack(w, h, parts, seed=504), "galaz-swierku", rim=2, clean=False)


@lru_cache(None)
def kurtyna_jp(strona):
    return Z0.kurtyna(strona)


LALKI["koziol3_ok"] = dict(LALKI["koziol3"], kapelusz="rogi")  # gag: poprawił rogi


@lru_cache(None)
def maska_kora():
    """Sama maska z kory (spada na twarz przy przebieraniu)."""
    w, h = 120, 130
    parts = [(poly([(10, 10), (100, 6), (112, 50), (100, 104), (56, 122), (16, 104), (4, 52)]), KORA, dict(kind="gladki", edge=2)),
             (ell(36, 42, 10, 8), (24, 20, 18)), (ell(74, 40, 10, 8), (24, 20, 18)), (poly([(48, 86), (88, 82), (86, 90), (50, 93)]), (30, 24, 20))]
    for n in range(6):
        parts.append((rect(20 + n * 14, 20 + (n % 3) * 30, 34 + n * 14, 23 + (n % 3) * 30), KORA_C))
    return Sprite(stack(w, h, parts, seed=505), "maska-kora", rim=2, clean=False)


@lru_cache(None)
def witka():
    """Witka z sauny (vihta) — leci i przypina się jako ogon."""
    w, h = 140, 200
    parts = [(_band((70, 0), (70 + (n - 2) * 10, 120), 5), (96, 74, 52)) for n in range(5)]
    parts += [(_kolka([(70 + (n - 3) * 14, 130 + (n % 2) * 26) for n in range(7)] + [(70, 180)], 18), (112, 124, 64), dict(edge=2)),
              (rect(58, 14, 82, 30), (150, 40, 36))]
    return Sprite(stack(w, h, parts, seed=506), "witka", rim=2, clean=False)


@lru_cache(None)
def talerz_osci():
    w, h = 160, 50
    parts = [(ell(80, 30, 76, 18), (230, 228, 222), dict(edge=2)), (_band((40, 26), (120, 26), 4), (240, 236, 226))]
    for n in range(6):
        parts.append((_band((52 + n * 12, 20), (56 + n * 12, 34), 3), (240, 236, 226)))
    parts.append((poly([(116, 18), (138, 26), (116, 34)]), (240, 236, 226)))
    return Sprite(stack(w, h, parts, seed=507), "talerz-osci", rim=2, clean=False)


@lru_cache(None)
def kij():
    return Sprite(stack(40, 420, [(_band((20, 0), (20, 420), 14), (110, 84, 60), dict(edge=2)), (ell(20, 8, 12, 10), (96, 72, 52))], seed=508),
                  "kij", rim=2, clean=False)


@lru_cache(None)
def sadza():
    return Sprite(stack(40, 40, [(ell(20, 20, 16, 16), (40, 36, 36), dict(kind="gnieciony"))], seed=509), "sadza", rim=1, clean=False)


# =====================================================================================================================
# ---------- warianty wycinków (reżyser 3.12.2026: „zrób dużo tych assetów, żeby się nie tak nie powtarzały”) ----------
# Każdy rodzaj wycinka ma wiele wariantów: kozły (runo, maska, rogi, dodatki), drzewa, domy, chaty, zabudowania, rzeczy.
# Public Domain Review: maski z kory brzozowej albo ze skóry, okrycia ze skór, kożuchów albo słomy, czasem drewniany miecz.
# =====================================================================================================================

BAZA.update(dzwonek=False, szarfa=None, slomiany=False)
_kapelusz_jp1 = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — więcej rodzajów rogów
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    if k in ("rogi_baran", "rogi_proste", "rogi_patyki"):
        kapt = s.get("kozuch") or RUNO
        parts.append((poly([(104, 120), (110, 72), (134, 54), (170, 54), (194, 72), (200, 112), (190, 100), (116, 104)]), kapt,
                      dict(kind="gnieciony", contrast=1.6, edge=2)))
        if k == "rogi_baran":  # rogi barana zawinięte w ślimak po bokach głowy
            parts += [(_luk(126, 72, 210, -120, -330, 34, 9, n=28), c, dict(edge=2)),
                      (_luk(178, 72, 210, -60, 330, 34, 9, n=28), _shade(c, 0.85), dict(edge=2))]
            for n in range(6):  # prążki na zwoju
                parts.append((rect(104 - n * 2, 58 + n * 9, 116 - n * 2, 61 + n * 9), _shade(c, 0.7)))
        elif k == "rogi_proste":  # krótkie proste rogi w górę
            parts += [(_luk(136, 64, 70, -100, -10, 22, 6), c, dict(edge=2)), (_luk(168, 64, 70, -80, 10, 22, 6), _shade(c, 0.85), dict(edge=2))]
        else:  # „rogi” z gałęzi przywiązane sznurkiem — domowej roboty
            for x0, a, s_ in ((136, -110, 1), (168, -70, -1)):
                parts.append((_luk(x0, 64, 100, a, 20 * s_, 9, 6), (96, 72, 52), dict(edge=2)))
                parts.append((_luk(x0 - 14 * s_, 26, 40, a - 40 * s_, 0, 6, 4), (96, 72, 52)))
            parts.append((rect(128, 66, 178, 72), (200, 180, 140)))
    else:
        _kapelusz_jp1(s, parts)


_korpus_img_jp1 = _korpus_img


def _korpus_img(s, seed_spec=None):  # noqa: F811 — maski ze skóry i ze słomy, słomiane okrycie, dzwonek, szarfa
    nowe = s["maska"] in ("skora", "slomiana", "kora3") or s["dzwonek"] or s["szarfa"] or s["slomiany"]
    im = _korpus_img_jp1(dict(s, maska=None if s["maska"] in ("skora", "slomiana", "kora3") else s["maska"]), seed_spec)
    if not nowe:
        return im
    k = s["szer"]
    w, h = im.size
    L = s["nogi"]
    X = lambda x: w / 2 + (x - 150) * k
    Y = lambda y: y + L if y >= BIODRO else y
    r = random.Random(_ziarno_spec(s, seed_spec) + 7)
    parts = []
    if s["slomiany"]:  # okrycie ze słomy: pęki źdźbeł od ramion w dół
        c = (214, 182, 104)
        parts.append((poly([(X(84), 204), (X(216), 204), (X(238), Y(570)), (X(62), Y(570))]), c, dict(kind="gnieciony", contrast=1.8, edge=2)))
        for n in range(26):
            x0 = X(r.uniform(70, 230))
            y0 = r.uniform(220, 540) + (L if r.random() > 0.5 else 0)
            parts.append((_band((x0, y0), (x0 + r.uniform(-6, 6), y0 + r.uniform(30, 60)), 3), _shade(c, r.uniform(0.75, 1.1))))
        parts.append((_band((X(82), 330), (X(218), 330), 10), (150, 60, 46)))
    if s["szarfa"]:  # szarfa przez pierś
        parts.append((_band((X(96), 214), (X(206), 360), 18), s["szarfa"]))
    if s["dzwonek"]:  # krowi dzwonek na rzemieniu
        parts += [(_band((X(124), 196), (X(176), 196), 6), (90, 66, 46)), (poly([(X(140), 200), (X(160), 200), (X(166), 236), (X(134), 236)]), (176, 140, 60), dict(edge=2)),
                  (ell(X(150), 240, 5, 5), (60, 50, 40))]
    m = s["maska"]
    if m == "skora":  # maska ze skóry: ciemna, zszywana, z otworami obszytymi
        parts.append((poly([(X(110), 94), (X(200), 94), (X(204), 140), (X(186), 184), (X(150), 196), (X(116), 184), (X(104), 140)]), (96, 70, 50),
                      dict(kind="gnieciony", contrast=1.2, edge=2)))
        for n in range(9):
            parts.append((rect(X(150) - 1, 100 + n * 10, X(150) + 1, 105 + n * 10), (200, 180, 140)))
        parts += [(ell(X(136), 128, 11, 9), (230, 220, 200)), (ell(X(136), 128, 7, 6), (20, 16, 14)),
                  (ell(X(170), 126, 11, 9), (230, 220, 200)), (ell(X(170), 126, 7, 6), (20, 16, 14)),
                  (poly([(X(140), 166), (X(178), 164), (X(176), 172), (X(142), 174)]), (30, 22, 18))]
    elif m == "slomiana":  # maska plecionka ze słomy
        parts.append((ell(X(154), 140, 50, 52), (220, 190, 110), dict(kind="gnieciony", contrast=1.6, edge=2)))
        for n in range(8):
            parts.append((_band((X(108), 104 + n * 10), (X(200), 104 + n * 10), 2.5), (176, 140, 70)))
        parts += [(rect(X(126), 120, X(146), 132), (24, 20, 18)), (rect(X(162), 118, X(182), 130), (24, 20, 18)),
                  (_band((X(140), 168), (X(176), 166), 5), (24, 20, 18))]
    elif m == "kora3":  # kora z namalowanym czerwonym uśmiechem i rumieńcami
        parts.append((poly([(X(112), 96), (X(198), 94), (X(206), 132), (X(194), 178), (X(152), 192), (X(116), 178), (X(106), 134)]), _shade(KORA, 0.97),
                      dict(kind="gladki", contrast=0.9, edge=2)))
        for n in range(6):
            x0, y0 = X(r.uniform(116, 186)), r.uniform(100, 180)
            parts.append((rect(x0, y0, x0 + r.uniform(8, 18), y0 + 3), KORA_C))
        parts += [(ell(X(136), 124, 8, 8), (24, 20, 18)), (ell(X(172), 122, 8, 8), (24, 20, 18)),
                  (ell(X(124), 150, 10, 7), (210, 90, 80)), (ell(X(186), 148, 10, 7), (210, 90, 80)),
                  (lambda d, sc_: d.arc([X(134) * sc_, 146 * sc_, X(178) * sc_, 178 * sc_], 20, 160, fill=255, width=int(5 * sc_)), (170, 40, 40))]
    over_ = stack(w, h, parts, seed=71 + len(parts))
    im = im.copy()
    im.alpha_composite(over_)
    return im


LALKI.update({
    # trupa kozłów: każdy inny (runo, maska, rogi, dodatki — Wytyczne 1.6)
    "koziol4": dict(_KOZIOL, kozuch=(70, 62, 58), gora=(70, 62, 58), maska="skora", kapelusz="rogi_baran", kapelusz_kolor=(190, 170, 130),
                    dzwonek=True, szer=1.12, nogi=10, ogon=False),
    "koziol5": dict(_KOZIOL, kozuch=None, slomiany=True, gora=(214, 182, 104), maska="slomiana", kapelusz="rogi_patyki", szer=0.98),
    "koziol6": dict(_KOZIOL, kozuch=(150, 146, 140), gora=(150, 146, 140), maska="kora3", kapelusz="rogi_proste", szarfa=(170, 40, 40),
                    szer=1.0, nogi=20),
    "koziol7": dict(_KOZIOL, kozuch=(198, 168, 128), gora=(198, 168, 128), maska="kora2", kapelusz="rogi_baran", kapelusz_kolor=(110, 90, 70),
                    dzwonek=True, szer=1.18, ogon=False),
    "koziol8": dict(_KOZIOL, kozuch=(240, 238, 232), gora=(240, 238, 232), maska="skora", kapelusz="rogi_dlugie", szarfa=(40, 70, 130),
                    szer=0.92, nogi=-10),
    # dzieci-kozły (dziś, 13 stycznia): papierowe rogi, kożuszki
    "dziecko_koziol": dict(_KOZIOL, kozuch=(236, 230, 216), gora=(236, 230, 216), maska=None, kapelusz="rogi_proste", ogon=False, szer=0.86,
                           wlosy=(220, 190, 130)),
    "dziecko_koziol2": dict(_KOZIOL, kozuch=(120, 90, 70), gora=(120, 90, 70), maska="kora3", kapelusz="rogi", szer=0.84, ogon=False),
    # wieś XIX w.: więcej różnych ludzi
    "chlopak4": dict(fryzura="krotkie", wlosy=(90, 64, 44), stroj="koszula", gora=(170, 60, 50), dol=(70, 60, 54), koszula=(170, 60, 50),
                     krawat=None, buty=(60, 48, 38), szer=1.0, wasy=True),
    "chlopak5": dict(fryzura="krotkie", wlosy=(240, 220, 170), stroj="kamizelka", gora=(40, 60, 50), dol=(84, 70, 58), koszula=(236, 228, 210),
                     krawat=None, buty=(60, 48, 38), szer=0.95, nogi=14),
    "gospodarz2": dict(fryzura="lysy", wlosy=(200, 190, 170), broda=True, wasy=True, stroj="plaszcz", gora=(80, 70, 90), dol=(78, 66, 54),
                       koszula=(228, 218, 198), krawat=None, buty=(64, 50, 40), szer=1.12),
    "gospodyni2": dict(kobieta=True, wlosy=(120, 90, 60), fryzura="kok", kapelusz="chusta", kapelusz_kolor=(60, 90, 140), stroj="sukienka",
                       gora=(120, 60, 50), dol=(120, 60, 50), fartuch=(240, 236, 220), dluga=True, buty=(60, 46, 36)),
    "ludoznawca": dict(fryzura="zaczesane", wlosy=(60, 50, 40), wasy=True, okulary=True, kapelusz="melonik", kapelusz_kolor=(40, 36, 34),
                       stroj="plaszcz", gora=(60, 56, 52), dol=(60, 56, 52), koszula=(236, 232, 220), krawat=(30, 30, 40), buty=(30, 28, 26)),
})


@lru_cache(None)
def swierk(v=0, snieg=True):  # noqa: F811 — świerki w wielu kształtach: smukłe, szerokie, krzywe, młode, z dużą i małą czapą
    r = random.Random(v * 13 + 300)
    pieter = 5 + v % 5
    szer = 0.75 + 0.12 * (v % 4)
    w, h = 340, 640
    ciemny = [(34, 62, 52), (40, 70, 56), (30, 54, 50), (46, 74, 58), (36, 60, 46)][v % 5]
    pochyl = (v % 3 - 1) * 10
    parts = [(rect(160, 560, 180, 640), (76, 56, 42))]
    for n in range(pieter):
        y = 50 + n * (520 / pieter)
        sz = (34 + n * (150 / pieter)) * szer
        xc = 170 + pochyl * (1 - n / pieter)
        parts.append((poly([(xc, y - 60), (xc + sz + r.uniform(-6, 8), y + 30), (xc - sz + r.uniform(-8, 6), y + 30)]),
                      _shade(ciemny, 1 + 0.04 * (n % 2)), dict(edge=2)))
        if snieg and (v % 4 != 3 or n % 2 == 0):
            gr = r.uniform(5, 12)
            parts.append((poly([(xc - sz * 0.8, y + 22), (xc - sz * 0.3, y + 20 - gr), (xc + sz * 0.2, y + 22 - gr), (xc + sz * 0.8, y + 24),
                                (xc + sz * 0.6, y + 30), (xc - sz * 0.6, y + 30)]), (244, 246, 250)))
    return Sprite(stack(w, h, parts, seed=310 + v), f"swierk2-{v}-{snieg}", rim=2, clean=False)


@lru_cache(None)
def brzoza(v=0):  # noqa: F811 — brzozy: proste, rozdwojone, krzywe
    r = random.Random(v * 7 + 320)
    w, h = 340, 640
    parts = []
    pnie = [(170, 640, 176 + (v % 3 - 1) * 30, 40)] + ([(166, 420, 120 + 20 * (v % 2), 120)] if v % 3 == 1 else [])
    for x0, y0, x1, y1 in pnie:
        parts.append((_band((x0, y0), (x1, y1), 24 if y0 == 640 else 16), (236, 234, 226)))
        for n in range(8):
            u = r.random()
            x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            parts.append((rect(x - 10, y, x + r.uniform(0, 12), y + 4), (40, 36, 34)))
    for n in range(6 + v % 4):
        y = 50 + n * 64
        s_ = 1 if n % 2 else -1
        parts.append((_band((170 + (v % 3 - 1) * 30 * (1 - y / 640), y), (170 + s_ * r.uniform(60, 130), y - r.uniform(30, 80)), 4),
                      (90, 76, 66)))
    return Sprite(stack(w, h, parts, seed=330 + v), f"brzoza2-{v}", rim=2, clean=False)


@lru_cache(None)
def sosna_zima(v=0):
    """Sosna: wysoki rudawy pień, korona wysoko, płaty śniegu."""
    r = random.Random(v + 340)
    w, h = 360, 760
    pts = [(180 + r.uniform(-120, 120), r.uniform(40, 260)) for _ in range(16)]
    parts = [(_band((180, 760), (176 + (v % 3 - 1) * 20, 120), 26), (150, 96, 64)),
             (_kolka(pts, 46), (44, 70, 56), dict(edge=2)), (_kolka([(x + 6, y - 20) for x, y in pts[::3]], 26), (244, 246, 250))]
    return Sprite(stack(w, h, parts, seed=341 + v), f"sosna-zima-{v}", rim=2, clean=False)


DACHY = [(96, 84, 76), (80, 62, 50), (110, 100, 96), (70, 56, 50), (120, 70, 50), (60, 60, 64), (100, 80, 60), (86, 74, 70)]
BALE = [(122, 104, 88), (110, 96, 84), (132, 112, 92), (104, 84, 66), (140, 118, 90), (96, 84, 76), (150, 128, 100), (118, 92, 72)]


@lru_cache(None)
def dom_wsi(v=0):  # noqa: F811 — osiem różnych domów: szerokość, dach, okna, okiennice, drzwi, komin, ganek
    r = random.Random(v * 31 + 360)
    w, h = 560, 360
    sz = 0.75 + 0.06 * (v % 5)
    x0, x1 = 280 - 250 * sz, 280 + 250 * sz
    bale, dach = BALE[v % 8], DACHY[(v * 3) % 8]
    parts = [(rect(x0, 150, x1, 360), bale, dict(edge=2, shade=0.18))]
    for y in range(160, 360, 24 + v % 3 * 3):
        parts.append((rect(x0, y, x1, y + 4), _shade(bale, 0.72)))
    stromy = 90 + 30 * (v % 3)
    parts += [(poly([(x0 - 20, 160), (280, 160 - stromy), (x1 + 20, 160)]), dach, dict(edge=2)),
              (poly([(x0 - 30, 166), (x0 + 10, 140), (280, 160 - stromy - 12), (x1 - 10, 140), (x1 + 30, 166), (x1 - 10, 160), (280, 172 - stromy),
                     (x0 + 10, 160)]), (244, 246, 250))]
    okna = 1 + v % 3
    for n in range(okna):
        ox = x0 + (n + 1) * (x1 - x0) / (okna + 1) + (40 if n == okna - 1 and v % 2 else 0)
        swiatlo_ = r.random() > 0.35
        parts += [(rect(ox - 30, 200, ox + 30, 256), (236, 196, 110) if swiatlo_ else (50, 54, 66)), (rect(ox - 2, 200, ox + 2, 256), (80, 64, 50))]
        if v % 4 == 1:  # okiennice
            parts += [(rect(ox - 46, 196, ox - 32, 260), (170, 60, 46)), (rect(ox + 32, 196, ox + 46, 260), (170, 60, 46))]
    dx = x0 + 40 + (v * 47) % int(max(60, x1 - x0 - 140))
    parts.append((rect(dx, 230, dx + 60, 360), _shade(bale, 0.55)))
    if v % 3 != 1:
        cx = 280 + (v % 2 * 2 - 1) * 90 * sz
        parts += [(rect(cx - 16, 160 - stromy * 0.6 - 50, cx + 16, 160 - stromy * 0.6 + 10), (110, 96, 88)),
                  (rect(cx - 20, 160 - stromy * 0.6 - 56, cx + 20, 160 - stromy * 0.6 - 46), (244, 246, 250))]
    if v % 4 == 2:  # ganek
        parts += [(rect(dx - 20, 220, dx + 80, 230), (90, 70, 54)), (rect(dx - 16, 230, dx - 10, 360), (90, 70, 54)),
                  (rect(dx + 70, 230, dx + 76, 360), (90, 70, 54))]
    return Sprite(stack(w, h, parts, seed=360 + v), f"dom-wsi2-{v}", rim=2, clean=False)


@lru_cache(None)
def aitta(v=0):
    """Spichlerz na palach (aitta) z drzwiami na pięterku i schodkami."""
    w, h = 420, 460
    bale = BALE[(v + 2) % 8]
    parts = [(rect(60, 380, 90, 460), (90, 70, 54)), (rect(330, 380, 360, 460), (90, 70, 54)),
             (ell(75, 380, 26, 10), (110, 96, 88)), (ell(345, 380, 26, 10), (110, 96, 88)),
             (rect(40, 170, 380, 384), bale, dict(edge=2, shade=0.2))]
    for y in range(180, 384, 26):
        parts.append((rect(40, y, 380, y + 4), _shade(bale, 0.7)))
    parts += [(poly([(10, 180), (210, 50), (410, 180)]), DACHY[(v + 4) % 8], dict(edge=2)),
              (poly([(0, 186), (210, 40), (420, 186), (400, 190), (210, 64), (20, 190)]), (244, 246, 250)),
              (rect(170, 240, 250, 380), _shade(bale, 0.55)), (rect(200, 296, 214, 310), (60, 56, 54))]
    for n in range(4):
        parts.append((rect(150 - n * 22, 384 + n * 18, 270 + n * 0, 392 + n * 18), (110, 86, 64)))
    return Sprite(stack(w, h, parts, seed=520 + v), f"aitta-{v}", rim=2, clean=False)


@lru_cache(None)
def sauna(v=0):
    """Mała sauna z bali nad jeziorem, z dymem z komina."""
    w, h = 380, 360
    bale = BALE[(v + 5) % 8]
    parts = [(rect(30, 150, 350, 360), bale, dict(edge=2, shade=0.2))]
    for y in range(160, 360, 22):
        parts.append((rect(30, y, 350, y + 4), _shade(bale, 0.7)))
    parts += [(poly([(10, 160), (190, 70), (370, 160)]), DACHY[(v + 1) % 8], dict(edge=2)),
              (poly([(0, 166), (190, 60), (380, 166), (360, 170), (190, 84), (20, 170)]), (244, 246, 250)),
              (rect(240, 40, 270, 120), (110, 96, 88)), (rect(80, 220, 140, 360), _shade(bale, 0.55)), (rect(220, 210, 270, 240), (236, 196, 110))]
    for n in range(4):
        parts.append((ell(255 + n * 12, 30 - n * 26, 14 + n * 4, 12 + n * 3), (200, 200, 206)))
    return Sprite(stack(w, h, parts, seed=530 + v), f"sauna-{v}", rim=2, clean=False)


@lru_cache(None)
def zuraw_studni():
    """Studnia z żurawiem: cembrowina z bali, wysoki słup i długa żerdź z wiadrem."""
    w, h = 520, 520
    parts = [(rect(60, 400, 200, 520), (110, 90, 70), dict(edge=2)), (rect(56, 394, 204, 408), (244, 246, 250)),
             (_band((300, 520), (300, 160), 18), (96, 74, 56)), (_band((40, 300), (500, 110), 10), (110, 86, 64)),
             (_band((80, 286), (90, 400), 3), (60, 56, 54)), (rect(74, 380, 106, 410), (110, 90, 70)), (rect(480, 100, 510, 140), (90, 80, 70))]
    return Sprite(stack(w, h, parts, seed=540), "zuraw-studni", rim=2, clean=False)


@lru_cache(None)
def stodola(v=0):
    """Stodoła z wielkimi wrotami (ściana na podwórzu)."""
    w, h = 900, 520
    bale = BALE[(v + 3) % 8]
    parts = [(rect(20, 160, 880, 520), bale, dict(edge=2, shade=0.18))]
    for x in range(30, 880, 60):
        parts.append((rect(x, 160, x + 4, 520), _shade(bale, 0.7)))
    parts += [(poly([(0, 170), (450, 20), (900, 170)]), DACHY[(v + 6) % 8], dict(edge=2)),
              (poly([(-10, 176), (450, 10), (910, 176), (880, 180), (450, 36), (20, 180)]), (244, 246, 250)),
              (rect(330, 280, 450, 520), _shade(bale, 0.6)), (rect(452, 280, 572, 520), _shade(bale, 0.62)),
              (_band((330, 280), (450, 520), 8), _shade(bale, 0.45)), (_band((452, 520), (572, 280), 8), _shade(bale, 0.45))]
    return Sprite(stack(w, h, parts, seed=550 + v), f"stodola-{v}", rim=2, clean=False)


@lru_cache(None)
def chata(v=0):  # noqa: F811 — trzy różne chaty (każde pukanie to inny dom: „from house to house”)
    w, h = 900, 560
    bale = [(96, 74, 58), (118, 112, 104), (128, 92, 62)][v % 3]
    dach = [(70, 58, 50), (60, 60, 66), (110, 64, 46)][v % 3]
    parts = [(rect(40, 170, 860, 560), bale, dict(edge=2, shade=0.2))]
    for y in range(180, 560, 30 - 4 * (v % 2)):
        parts.append((rect(40, y, 860, y + 5), _shade(bale, 0.7)))
    for x in (40, 860):
        for y in range(180, 560, 30):
            parts.append((ell(x, y + 14, 16, 12), _shade(bale, 1.1)))
    parts.append((poly([(0, 186), (450, 30 + 30 * (v % 2)), (900, 186)]), dach, dict(edge=2)))
    okna = [(560, 270, 690, 380)] + ([(120, 280, 230, 370)] if v >= 1 else [])
    for x0, y0, x1, y1 in okna:
        parts += [(rect(x0, y0, x1, y1), (246, 200, 110)), (rect((x0 + x1) / 2 - 4, y0, (x0 + x1) / 2 + 4, y1), (70, 54, 42)),
                  (rect(x0, (y0 + y1) / 2 - 3, x1, (y0 + y1) / 2 + 3), (70, 54, 42))]
        if v == 2:  # rzeźbione obramienia
            parts.append((poly([(x0 - 14, y0 - 4), ((x0 + x1) / 2, y0 - 34), (x1 + 14, y0 - 4)]), (230, 220, 200)))
    parts.append((rect(300, 300, 450, 560), (70, 52, 40), dict(edge=2)))
    if v == 1:  # ganek z daszkiem
        parts += [(poly([(270, 300), (480, 300), (460, 260), (290, 260)]), dach), (rect(276, 300, 284, 560), (90, 70, 54)),
                  (rect(466, 300, 474, 560), (90, 70, 54))]
    return Sprite(stack(w, h, parts, seed=380 + v), f"chata2-{v}", rim=2, clean=False)


@lru_cache(None)
def balwan(marchew=True):
    """Bałwan; marchew=False — bez nosa (reżyser 3.12, marker „puk” 5,97 s: „niech mu odpadnie marchewka z nosa”: marchewka
    spada osobnym wycinkiem J.marchewka())."""
    w, h = 220, 320
    parts = [(ell(110, 250, 90, 70), (244, 246, 250), dict(edge=2)), (ell(110, 150, 64, 52), (244, 246, 250), dict(edge=2)),
             (ell(110, 70, 46, 42), (244, 246, 250), dict(edge=2))]
    if marchew:
        parts.append((poly([(110, 70), (160, 78), (110, 84)]), (230, 120, 40)))
    parts += [(ell(96, 60, 5, 5), (30, 26, 24)), (ell(124, 60, 5, 5), (30, 26, 24)), (rect(70, 100, 150, 114), (170, 40, 40)),
              (_band((60, 150), (0, 110), 6), (96, 72, 52)), (_band((160, 150), (220, 120), 6), (96, 72, 52))]
    return Sprite(stack(w, h, parts, seed=560), "balwan" if marchew else "balwan-bez-nosa", rim=2, clean=False)


@lru_cache(None)
def marchewka():
    """Marchewka — nos bałwana (54 × 18), osobno, kiedy odpada; podstawa po lewej, czubek po prawej."""
    return Sprite(stack(54, 18, [(poly([(2, 2), (52, 9), (2, 16)]), (230, 120, 40), dict(edge=1))], seed=561), "marchewka", rim=2, clean=False)


@lru_cache(None)
def dom_dzis(v=0):
    """Dzisiejsze domy sąsiadów (tło ulicy): żółty, biały, niebieski, zielony; okna ze światłem."""
    w, h = 700, 460
    kol = [(214, 176, 80), (232, 228, 214), (90, 120, 150), (110, 140, 110)][v % 4]
    parts = [(rect(40, 160, 660, 460), kol, dict(edge=2, shade=0.16))]
    for x in range(46, 660, 20):
        parts.append((rect(x, 160, x + 3, 460), _shade(kol, 0.82)))
    parts += [(poly([(10, 170), (350, 30 + 20 * (v % 2)), (690, 170)]), (70, 66, 64), dict(edge=2)),
              (poly([(0, 176), (350, 20 + 20 * (v % 2)), (700, 176), (670, 182), (350, 46), (30, 182)]), (244, 246, 250))]
    for x in (120, 470) if v % 2 == 0 else (120, 300, 480):
        parts += [(rect(x, 220, x + 110, 330), (246, 244, 238)), (rect(x + 10, 230, x + 100, 320), (250, 214, 130))]
    return Sprite(stack(w, h, parts, seed=570 + v), f"dom-dzis-{v}", rim=2, clean=False)


@lru_cache(None)
def skrzynka():
    w, h = 90, 260
    parts = [(rect(40, 80, 50, 260), (90, 80, 70)), (rect(6, 20, 84, 90), (40, 80, 140), dict(edge=2)), (rect(2, 14, 88, 24), (244, 246, 250))]
    return Sprite(stack(w, h, parts, seed=575), "skrzynka", rim=2, clean=False)


@lru_cache(None)
def regal_ksiazki():
    """Regał z książkami i doniczką (dzisiejszy pokój) — własny mebel tego filmu."""
    r = random.Random(580)
    w, h = 260, 520
    parts = [(rect(0, 0, w, h), (236, 232, 222), dict(edge=2))]
    for y in (100, 220, 340, 460):
        parts.append((rect(8, y, w - 8, y + 10), (210, 204, 190)))
        x = 14
        while x < w - 30:
            bw = r.uniform(12, 24)
            bh = r.uniform(60, 92)
            parts.append((rect(x, y - bh, x + bw, y), [(170, 50, 46), (50, 84, 130), (60, 110, 80), (220, 180, 80), (90, 70, 60)][int(r.random() * 5)]))
            x += bw + 2
    parts += [(rect(100, 0, 160, -40 + 40), (150, 90, 60))]
    return Sprite(stack(w, h, parts, seed=581), "regal-ksiazki", rim=2, clean=False)


@lru_cache(None)
def lampa_stojaca():
    w, h = 160, 560
    parts = [(rect(76, 120, 84, 540), (60, 56, 54)), (ell(80, 545, 50, 12), (60, 56, 54)), (poly([(20, 130), (140, 130), (110, 40), (50, 40)]), (240, 226, 196), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=582), "lampa-stojaca", rim=2, clean=False)


@lru_cache(None)
def kot(faza=0):
    """Kot (rudy) — siedzi, albo w skoku (faza 1)."""
    w, h = 200, 160
    c = (210, 130, 60)
    if faza == 0:
        parts = [(ell(100, 110, 50, 44), c, dict(edge=2)), (ell(100, 56, 32, 28), c, dict(edge=2)), (poly([(76, 40), (82, 14), (94, 34)]), c),
                 (poly([(106, 34), (118, 14), (124, 40)]), c), (_band((146, 130), (190, 80), 10), c), (ell(90, 52, 4, 5), (30, 26, 24)), (ell(112, 52, 4, 5), (30, 26, 24))]
    else:
        parts = [(ell(100, 80, 70, 28), c, dict(edge=2)), (ell(170, 66, 26, 24), c, dict(edge=2)), (poly([(160, 48), (166, 24), (176, 46)]), c),
                 (_band((32, 80), (0, 40), 10), c), (_band((60, 96), (30, 140), 8), c), (_band((140, 96), (170, 140), 8), c)]
    return Sprite(stack(w, h, parts, seed=583 + faza), f"kot-{faza}", rim=2, clean=False)


@lru_cache(None)
def garnek(etykieta=True):  # noqa: F811 — garnek glögi z papierową etykietą „ALCOHOL-FREE” (reżyser 3.12: „bezalkoholowe, bo prowadzi sanie”)
    w, h = 240, 190
    parts = [(poly([(30, 50), (210, 50), (200, 170), (40, 170)]), (180, 50, 46), dict(edge=2)), (rect(24, 44, 216, 58), (150, 40, 38)),
             (ell(120, 54, 92, 8), (110, 30, 40)), (rect(6, 70, 32, 84), (60, 56, 54)), (rect(208, 70, 234, 84), (60, 56, 54))]
    if etykieta:  # reżyser 3.12 (marker b_wigilia): „napis jest nieczytelny ALCOHOL FREE i w każdym następnym ujęciu” —
        # etykieta na cały front garnka, litery ok. 4× większe (na ekranie ok. 18 px), czarne na białym papierze
        # Gemini 3.12 („ALCOHOL FREE malutkie i nieczytelne”): litery pogrubione (ziarno papieru zjadało cienkie kreski), czerwona
        # kreska między słowami, garnek na stole większy (scena.stol_pokoju)
        parts += [(rect(40, 62, 200, 166), (250, 248, 240), dict(kind="gladki", edge=2)), (rect(44, 114, 196, 118), (170, 24, 24))]
        for dx, dy in ((-1, 0), (0, 0), (1, 0), (0, 1)):
            parts.append((glyphs("ALCOHOL", 28, FONT_PL, PL_IDX, (120 + dx, 90 + dy), "mm"), (20, 16, 14), dict(kind="gladki")))
        for dx, dy in ((-1, 0), (0, 0), (1, 0)):
            parts.append((glyphs("FREE", 44, FONT_PL, PL_IDX, (120 + dx, 142 + dy), "mm"), (170, 24, 24), dict(kind="gladki")))
    return Sprite(stack(w, h, parts, seed=493), f"garnek2-{etykieta}", rim=2, clean=False)


@lru_cache(None)
def dzban(v=0):  # noqa: F811 — dzbany w kilku kolorach i kształtach
    w, h = 120, 160
    c = [(176, 120, 84), (150, 100, 70), (200, 170, 130), (120, 90, 70), (170, 80, 60)][v % 5]
    szyja = 26 + 6 * (v % 3)
    parts = [(poly([(60 - szyja, 20), (60 + szyja, 20), (100, 60), (108, 150), (12, 150), (20, 60)]), c, dict(edge=2)),
             (_band((100, 50), (118, 100), 10), c), (rect(60 - szyja - 6, 14, 60 + szyja + 6, 26), _shade(c, 0.85))]
    if v % 2:
        parts.append((rect(20, 90, 104, 100), (236, 226, 200)))
    return Sprite(stack(w, h, parts, seed=413 + v), f"dzban-{v}", rim=2, clean=False)


@lru_cache(None)
def latarnia_wis(v=0):  # noqa: F811 — latarnie w trzech kształtach
    w, h = 80, 130
    kol = [(40, 36, 34), (70, 56, 40), (50, 60, 64)][v % 3]
    gora = [[(8, 34), (40, 14), (72, 34)], [(14, 34), (40, 4), (66, 34)], [(4, 34), (76, 34), (60, 22), (20, 22)]][v % 3]
    parts = [(rect(36, 0, 44, 20), kol), (poly([(14, 34), (66, 34), (60, 112), (20, 112)]), kol, dict(edge=2)),
             (poly([(22, 42), (58, 42), (54, 104), (26, 104)]), (250, 214, 130)), (poly(gora), kol)]
    return Sprite(stack(w, h, parts, seed=392 + v), f"latarnia-wis-{v}", rim=2, clean=False)


@lru_cache(None)
def aparat_statyw():
    """Aparat fotograficzny z mieszkiem na drewnianym statywie (1928) i lampa błyskowa z magnezją."""
    w, h = 260, 520
    parts = [(_band((130, 200), (40, 520), 10), (130, 96, 64)), (_band((130, 200), (220, 520), 10), (130, 96, 64)),
             (_band((130, 200), (130, 520), 10), (120, 88, 60)), (rect(70, 110, 190, 200), (40, 36, 34), dict(edge=2)),
             (poly([(190, 120), (240, 135), (240, 175), (190, 190)]), (60, 50, 44)), (ell(244, 155, 12, 22), (120, 140, 150)),
             (_band((80, 110), (60, 40), 4), (60, 56, 54)), (rect(30, 24, 90, 44), (200, 200, 196))]
    return Sprite(stack(w, h, parts, seed=590), "aparat-statyw", rim=2, clean=False)


# ---------- ocena Gemini 3.12 (próbka aktu I): więcej drobiazgów i papierowa „fotografia” zamiast planszy zastępczej ----------

@lru_cache(None)
def pies(faza=0):
    """Wiejski pies (burek): stoi i szczeka (0) albo biegnie (1)."""
    w, h = 260, 180
    c = (120, 88, 60)
    if faza == 0:
        parts = [(ell(120, 100, 70, 34), c, dict(edge=2)), (ell(200, 66, 34, 28), c, dict(edge=2)), (poly([(196, 40), (212, 18), (220, 46)]), _shade(c, 0.8)),
                 (rect(70, 120, 84, 176), c), (rect(150, 120, 164, 176), c), (_band((52, 90), (14, 50), 9), c), (ell(222, 74, 12, 8), (40, 30, 26)),
                 (ell(204, 58, 4, 4), (20, 16, 14))]
    else:
        parts = [(ell(120, 90, 80, 28), c, dict(edge=2)), (ell(210, 70, 32, 26), c, dict(edge=2)), (poly([(204, 46), (226, 30), (226, 54)]), _shade(c, 0.8)),
                 (_band((60, 100), (20, 160), 10), c), (_band((90, 104), (120, 170), 10), c), (_band((160, 100), (200, 160), 10), c),
                 (_band((180, 100), (150, 170), 10), c), (_band((40, 80), (0, 60), 9), c)]
    return Sprite(stack(w, h, parts, seed=600 + faza), f"pies-{faza}", rim=2, clean=False)


@lru_cache(None)
def kosc_szynki():
    w, h = 160, 70
    parts = [(ell(60, 36, 54, 30), (196, 120, 110), dict(edge=2)), (_band((100, 34), (150, 30), 12), (240, 232, 214)), (ell(150, 30, 10, 12), (240, 232, 214))]
    return Sprite(stack(w, h, parts, seed=610), "kosc-szynki", rim=2, clean=False)


@lru_cache(None)
def lyzka_drewniana():
    w, h = 50, 220
    parts = [(_band((25, 60), (25, 220), 9), (176, 132, 84)), (ell(25, 34, 22, 32), (176, 132, 84), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=611), "lyzka-drewniana", rim=2, clean=False)


@lru_cache(None)
def foto_sepia(w=1280, h=720):
    """Papierowa „fotografia” w sepii (karton z białym marginesem, ziarno, ciemne rogi, podpis atramentem „Tammela, 1928”) —
    tło dla trzech pozujących kozłów w chwili błysku. To inscenizacja teatru, nie zdjęcie archiwalne (KARTA, sekcja 2)."""
    parts = [(rect(0, 0, w, h), (236, 228, 210), dict(kind="gladki", contrast=0.5)),
             (rect(60, 50, w - 60, h - 110), (150, 120, 84), dict(kind="gnieciony", contrast=1.4)),
             (rect(60, h - 260, w - 60, h - 110), (170, 140, 100), dict(kind="gnieciony", contrast=1.2)),
             (glyphs("Tammela, 1928", 46, FONT_PL, PL_IDX, (w / 2, h - 58), "mm"), (70, 50, 40), dict(kind="gladki", rough=0.6))]
    im = stack(w, h, parts, seed=612)
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    win = 1 - 0.45 * np.clip(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2 - 0.35, 0, 1)
    ramka = (xx > 60) & (xx < w - 60) & (yy > 50) & (yy < h - 110)
    a[..., :3] = np.where(ramka[..., None], a[..., :3] * win[..., None], a[..., :3])
    return Sprite(Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA"), "foto-sepia", rim=0, clean=False, pad=0)


# =====================================================================================================================
# ---------- akt II: Myra, IV w. (biskup Mikołaj, trzy córki, sobór, marynarze z Bari) — własne wycinki ----------
# =====================================================================================================================

_kapelusz_jp2 = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — mitra, czapka frygijska marynarza, kaptur mnicha, chusta córek
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    if k == "mitra":  # wysoka mitra ze złotymi pasami
        parts += [(poly([(112, 98), (194, 98), (194, 46), (153, -8), (112, 46)]), c, dict(kind="gladki", edge=2)),
                  (rect(148, -4, 158, 98), GOLD), (rect(112, 84, 194, 96), GOLD), (poly([(153, -8), (150, 20), (156, 20)]), _shade(c, 0.8))]
    elif k == "frygijska":  # czerwona czapka marynarza przewieszona do przodu
        parts += [(poly([(108, 100), (198, 96), (194, 60), (176, 40), (150, 36), (124, 46), (110, 70)]), c, dict(edge=2)),
                  (poly([(176, 40), (210, 54), (214, 78), (196, 70)]), _shade(c, 0.85), dict(edge=2))]
    elif k == "kaptur":  # kaptur habitu mnicha
        parts += [(poly([(100, 140), (104, 76), (126, 52), (176, 50), (200, 74), (206, 140), (194, 150), (192, 92), (114, 94), (112, 150)]), c,
                   dict(edge=2, kind="gnieciony"))]
    elif k == "welon_myra":  # chusta córki (lekka, w kolorze)
        parts += [(poly([(104, 112), (110, 70), (138, 52), (174, 54), (198, 76), (202, 118), (204, 210), (188, 200), (190, 100), (116, 102), (112, 212), (98, 220)]),
                   c, dict(kind="gladki", edge=2))]
    else:
        _kapelusz_jp2(s, parts)


_BISKUP = dict(fryzura="siwe", wlosy=(236, 232, 224), siwe=True, broda=True, wasy=True, kapelusz="mitra", kapelusz_kolor=(244, 238, 222),
               stroj="plaszcz", gora=(170, 40, 40), dol=(236, 228, 210), koszula=(236, 228, 210), krawat=None, buty=(110, 70, 40),
               szarfa=(244, 238, 222), dluga=True)
LALKI.update({
    "mikolaj_biskup": dict(_BISKUP),
    "biskup2": dict(_BISKUP, gora=(60, 90, 140), kapelusz_kolor=(236, 214, 150), fryzura="lysy", wlosy=(120, 100, 80), siwe=False, szer=1.08),
    "biskup3": dict(_BISKUP, gora=(80, 120, 80), kapelusz_kolor=(244, 238, 222), wlosy=(60, 50, 40), siwe=False, szer=0.94, nogi=14),
    "biskup4": dict(_BISKUP, gora=(140, 100, 60), kapelusz_kolor=(220, 200, 160), szer=1.14, wasy=False),
    "heretyk": dict(fryzura="krotkie", wlosy=(40, 34, 30), broda=True, wasy=True, stroj="plaszcz", gora=(46, 42, 46), dol=(46, 42, 46),
                    koszula=(90, 84, 80), krawat=None, buty=(60, 46, 36), dluga=True, szer=0.98),
    "ojciec_myra": dict(fryzura="krotkie", wlosy=(60, 46, 36), broda=True, stroj="plaszcz", gora=(150, 126, 96), dol=(130, 110, 84),
                        koszula=(200, 184, 150), krawat=None, buty=(110, 80, 56), dluga=True, szer=1.02),
    "corka1": dict(kobieta=True, wlosy=(50, 36, 28), fryzura="fala", kapelusz="welon_myra", kapelusz_kolor=(120, 160, 190), stroj="sukienka",
                   gora=(220, 200, 160), dol=(220, 200, 160), dluga=True, buty=(110, 80, 56), szer=0.92),
    "corka2": dict(kobieta=True, wlosy=(80, 50, 34), fryzura="kok", kapelusz="welon_myra", kapelusz_kolor=(200, 120, 90), stroj="sukienka",
                   gora=(190, 170, 130), dol=(190, 170, 130), dluga=True, buty=(110, 80, 56), szer=0.9, nogi=-20),
    "corka3": dict(kobieta=True, wlosy=(40, 30, 26), fryzura="fala", kapelusz="welon_myra", kapelusz_kolor=(150, 180, 110), stroj="sukienka",
                   gora=(230, 214, 180), dol=(230, 214, 180), dluga=True, buty=(110, 80, 56), szer=0.86, nogi=-40),
    "marynarz1": dict(fryzura="krotkie", wlosy=(60, 46, 36), broda=True, kapelusz="frygijska", kapelusz_kolor=(176, 50, 40), stroj="koszula",
                      gora=(226, 214, 190), dol=(80, 90, 120), koszula=(226, 214, 190), krawat=None, buty=(90, 66, 46), szarfa=(60, 90, 140)),
    "marynarz2": dict(fryzura="krotkie", wlosy=(30, 26, 24), wasy=True, kapelusz="frygijska", kapelusz_kolor=(60, 90, 140), stroj="kamizelka",
                      gora=(120, 80, 50), dol=(70, 70, 80), koszula=(230, 220, 200), krawat=None, buty=(90, 66, 46), szer=1.1),
    "marynarz3": dict(fryzura="krotkie", wlosy=(140, 100, 60), kapelusz="frygijska", kapelusz_kolor=(200, 170, 80), stroj="koszula",
                      gora=(176, 150, 110), dol=(90, 80, 70), koszula=(176, 150, 110), krawat=None, buty=(90, 66, 46), szer=0.92, nogi=12),
    "mnich": dict(fryzura="lysy", wlosy=(120, 100, 80), kapelusz="kaptur", kapelusz_kolor=(100, 76, 54), stroj="plaszcz", gora=(100, 76, 54),
                  dol=(100, 76, 54), krawat=None, buty=(90, 66, 46), dluga=True, pas=(200, 180, 140), szer=1.08),
    "mikolaj_usa1823": dict(fryzura="siwe", wlosy=(236, 232, 224), siwe=True, broda=True, wasy=True, kapelusz="czapka_welna",
                            kapelusz_kolor=(120, 86, 56), stroj="plaszcz", gora=(120, 86, 56), dol=(120, 86, 56), kozuch=(120, 86, 56),
                            krawat=None, buty=(50, 40, 34), szer=1.18, nogi=-30),
})


@lru_cache(None)
def pastoral():
    w, h = 80, 600
    parts = [(_band((40, 600), (40, 90), 10), (200, 170, 90)), (_luk(40, 92, 120, -90, -200, 12, 8), (220, 190, 100), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=620), "pastoral", rim=2, clean=False)


@lru_cache(None)
def sakiewka(v=0):
    w, h = 90, 100
    c = [(150, 100, 60), (120, 70, 50), (170, 130, 70)][v % 3]
    parts = [(ell(45, 64, 38, 34), c, dict(edge=2)), (poly([(30, 30), (60, 30), (66, 14), (24, 14)]), _shade(c, 0.9)), (rect(26, 28, 64, 34), GOLD)]
    return Sprite(stack(w, h, parts, seed=621 + v), f"sakiewka-{v}", rim=2, clean=False)


@lru_cache(None)
def mewa(faza=0):
    w, h = 160, 90
    if faza == 0:
        parts = [(ell(80, 54, 34, 18), (244, 244, 240), dict(edge=2)), (ell(116, 44, 14, 12), (244, 244, 240)), (poly([(126, 44), (146, 48), (126, 50)]), (230, 170, 40)),
                 (poly([(56, 50), (10, 30), (60, 60)]), (190, 196, 200)), (rect(74, 70, 78, 88), (230, 170, 40))]
    else:
        parts = [(ell(80, 54, 30, 14), (244, 244, 240), dict(edge=2)), (poly([(60, 50), (20, 6), (90, 46)]), (200, 204, 208)), (poly([(96, 50), (150, 10), (110, 56)]), (200, 204, 208)),
                 (ell(112, 48, 12, 10), (244, 244, 240))]
    return Sprite(stack(w, h, parts, seed=623 + faza), f"mewa-{faza}", rim=2, clean=False)


@lru_cache(None)
def cma(faza=0):
    """Mól (ćma) z sakiewki: trójkątne skrzydła z plamkami, puszyste czułki, tułów w paski; faza 0 — skrzydła rozłożone,
    faza 1 — złożone w górę (trzepot). Reżyser 3.12 (ojciec): „zaznacz te mole, żeby było widać, że to mole”."""
    w, h = 120, 90
    skr, skr2, plam, cial = (204, 186, 146), (176, 158, 120), (96, 78, 58), (88, 70, 52)
    if faza == 0:
        parts = [(ell(42, 62, 17, 13), skr2, dict(edge=2)), (ell(78, 62, 17, 13), skr2, dict(edge=2)),
                 (poly([(56, 36), (6, 18), (14, 58), (56, 56)]), skr, dict(edge=2)),
                 (poly([(64, 36), (114, 18), (106, 58), (64, 56)]), skr, dict(edge=2)),
                 (ell(26, 34, 6, 5), plam), (ell(38, 46, 4, 4), plam), (ell(94, 34, 6, 5), plam), (ell(82, 46, 4, 4), plam)]
    else:
        parts = [(poly([(56, 40), (26, 0), (16, 26), (56, 54)]), skr, dict(edge=2)),
                 (poly([(64, 40), (94, 0), (104, 26), (64, 54)]), skr, dict(edge=2)),
                 (ell(30, 16, 4, 4), plam), (ell(90, 16, 4, 4), plam)]
    parts += [(ell(60, 52, 8, 22), cial, dict(edge=2)), (rect(53, 50, 67, 53), (140, 120, 92)), (rect(54, 60, 66, 63), (140, 120, 92)),
              (ell(60, 30, 7, 6), cial),
              (_band((57, 26), (40, 4), 2), cial), (_band((63, 26), (80, 4), 2), cial)]
    for k in range(4):  # puszyste czułki
        parts += [(_band((54 - 4 * k, 20 - 5 * k), (48 - 4 * k, 18 - 5 * k), 1.5), cial),
                  (_band((66 + 4 * k, 20 - 5 * k), (72 + 4 * k, 18 - 5 * k), 1.5), cial)]
    return Sprite(stack(w, h, parts, seed=625), f"cma-{faza}", rim=1, clean=False)


@lru_cache(None)
def ponczocha(pelna=False):
    w, h = 90, 170
    c = (200, 60, 50)
    parts = [(poly([(20, 0), (60, 0), (60, 110), (86, 130), (84, 160), (40, 160), (20, 130)]), c, dict(edge=2)), (rect(14, 0, 66, 24), (240, 236, 226))]
    if pelna:
        parts.append((ell(44, 120, 30, 34), _shade(c, 1.08)))
    return Sprite(stack(w, h, parts, seed=626 + pelna), f"ponczocha-{pelna}", rim=2, clean=False)


@lru_cache(None)
def pranie():
    """Sznur z praniem między domami (1200 × 160)."""
    r = random.Random(627)
    w, h = 1200, 160
    parts = [(lambda d, s: d.line([(0, 20 * s), (600 * s, 50 * s), (1200 * s, 20 * s)], fill=255, width=int(3 * s)), (90, 80, 70))]
    for n in range(7):
        x = 120 + n * 150
        y = 20 + 30 * math.sin(math.pi * x / 1200)
        c = [(220, 200, 150), (150, 180, 200), (200, 120, 100), (240, 236, 226)][n % 4]
        parts.append((poly([(x, y), (x + 70, y + 2), (x + 66 + r.uniform(-6, 6), y + 90 + r.uniform(0, 30)), (x + 6, y + 80)]), c, dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=628), "pranie", rim=2, clean=False)


@lru_cache(None)
def niebo_myra(pora="poludnie"):
    w, h = 1760, 900
    gora, dol = {"poludnie": ((96, 160, 210), (230, 220, 190)), "noc": ((14, 20, 48), (40, 46, 84))}[pora]
    a = np.linspace(0, 1, h)[:, None, None]
    im = (np.array(gora)[None, None] * (1 - a) + np.array(dol)[None, None] * a).repeat(w, 1).astype(np.uint8)
    return Sprite(Image.fromarray(im, "RGB").convert("RGBA"), f"niebo-myra-{pora}", rim=0, clean=False, pad=0)


@lru_cache(None)
def morze(noc=False, w=2400, h=220):
    r = random.Random(630 + noc)
    base = (40, 70, 110) if noc else (60, 130, 170)
    parts = [(rect(0, 0, w, h), base, dict(kind="gladki", contrast=0.6))]
    for _ in range(26):
        x, y = r.uniform(0, w), r.uniform(20, h)
        parts.append((_band((x, y), (x + r.uniform(40, 110), y), 3), (200, 220, 230) if not noc else (110, 130, 170)))
    return Sprite(stack(w, h, parts, seed=631 + noc), f"morze-{noc}", rim=0, clean=False, pad=0)


@lru_cache(None)
def dom_myra(v=0, noc=False):
    """Białe kamienne domy Miry z płaskimi dachami, łukami i okiennicami (8 wariantów)."""
    r = random.Random(v * 17 + 640)
    w, h = 420, 420
    sz = 0.7 + 0.08 * (v % 4)
    wys = 200 + 40 * (v % 3)
    x0, x1 = 210 - 200 * sz, 210 + 200 * sz
    c = [(240, 232, 214), (232, 220, 196), (236, 226, 206), (226, 214, 190)][v % 4]
    if noc:
        c = _shade(c, 0.55)
    parts = [(rect(x0, h - wys, x1, h), c, dict(edge=2, shade=0.18)), (rect(x0 - 8, h - wys - 12, x1 + 8, h - wys + 4), _shade(c, 0.85))]
    for n in range(1 + v % 3):
        ox = x0 + (n + 1) * (x1 - x0) / (2 + v % 3)
        lit = noc and r.random() > 0.4
        parts += [(rect(ox - 18, h - wys + 40, ox + 18, h - wys + 90), (246, 200, 110) if lit else (60, 70, 90)),
                  (rect(ox - 30, h - wys + 36, ox - 18, h - wys + 94), (60, 110, 150)), (rect(ox + 18, h - wys + 36, ox + 30, h - wys + 94), (60, 110, 150))]
    if v % 2 == 0:
        parts.append((lambda d, s, x0=x0: d.pieslice([(x0 + 30) * s, (h - 120) * s, (x0 + 110) * s, (h + 20) * s], 180, 360, fill=255), _shade(c, 0.5)))
    if v % 3 == 1:  # dach z dachówką
        parts.append((poly([(x0 - 20, h - wys), (210, h - wys - 60), (x1 + 20, h - wys)]), (190, 100, 60), dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=641 + v + 10 * noc), f"dom-myra-{v}-{noc}", rim=2, clean=False)


@lru_cache(None)
def oliwka(v=0):
    r = random.Random(650 + v)
    w, h = 360, 420
    pts = [(180 + r.uniform(-130, 130), r.uniform(60, 220)) for _ in range(18)]
    parts = [(_band((180, 420), (170 + (v % 3 - 1) * 30, 180), 22), (110, 90, 70)), (_kolka(pts, 46), (120, 140, 90), dict(edge=2)),
             (_kolka([(x + 8, y - 6) for x, y in pts[::3]], 26), (150, 166, 110))]
    return Sprite(stack(w, h, parts, seed=651 + v), f"oliwka-{v}", rim=2, clean=False)


@lru_cache(None)
def lodz(zagiel=True, v=0):
    w, h = 420, 360
    c = [(150, 96, 60), (120, 80, 56), (170, 120, 70)][v % 3]
    parts = [(poly([(0, 260), (420, 260), (370, 330), (50, 330)]), c, dict(edge=2)), (rect(0, 250, 420, 266), _shade(c, 0.8))]
    if zagiel:
        parts += [(rect(204, 30, 214, 262), (90, 70, 54)), (poly([(214, 40), (390, 220), (214, 230)]), (236, 226, 200), dict(kind="gnieciony", edge=2))]
    return Sprite(stack(w, h, parts, seed=660 + v + zagiel), f"lodz-{zagiel}-{v}", rim=2, clean=False)


@lru_cache(None)
def statek(zagiel=(236, 226, 200)):
    """Statek z dwoma żaglami i burtą na tabliczkę (podróż biskupa do Ameryki); zagiel — kolor żagli (czerwone: „new coat”)."""
    w, h = 700, 520
    parts = [(poly([(0, 380), (700, 380), (620, 500), (80, 500)]), (110, 76, 50), dict(edge=2)), (rect(0, 366, 700, 384), (80, 56, 40)),
             (rect(250, 40, 262, 380), (90, 70, 54)), (rect(470, 80, 480, 380), (90, 70, 54)),
             (poly([(262, 50), (420, 320), (262, 340)]), zagiel, dict(kind="gnieciony", edge=2)),
             (poly([(480, 90), (620, 320), (480, 340)]), zagiel, dict(kind="gnieciony", edge=2))]
    return Sprite(stack(w, h, parts, seed=670), "statek" + ("" if zagiel == (236, 226, 200) else f"-{zagiel[0]}"), rim=2, clean=False)


@lru_cache(None)
def sciana_myra(noc=False):
    """Ściana izby w Mirze: ochra, wnęka, gliniane naczynia na półce (2200 × 820)."""
    w, h = 2200, 820
    base = (200, 164, 110) if not noc else (120, 96, 70)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.12, contrast=0.9))]
    def det(d, im):
        d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.6) + (255,))
        d.rectangle([300, 220, 1900, 232], fill=_shade(base, 0.7) + (255,))
    return Sprite(stack_d(w, h, parts, seed=680 + noc, detale=det), f"sciana-myra-{noc}", rim=0, clean=False, pad=0)


@lru_cache(None)
def palenisko():
    w, h = 520, 420
    parts = [(rect(20, 120, 500, 420), (160, 130, 100), dict(edge=2)), (lambda d, s: d.pieslice([120 * s, 200 * s, 400 * s, 480 * s], 180, 360, fill=255), (40, 26, 20)),
             (rect(0, 100, 520, 130), (140, 110, 84)), (ell(260, 390, 80, 30), (230, 130, 50)), (ell(260, 372, 50, 30), (250, 200, 90))]
    return Sprite(stack(w, h, parts, seed=681), "palenisko", rim=2, clean=False)


@lru_cache(None)
def kolumna(v=0):
    w, h = 160, 760
    c = [(226, 216, 196), (214, 204, 186)][v % 2]
    parts = [(rect(40, 60, 120, 720), c, dict(edge=2, shade=0.2)), (rect(20, 30, 140, 70), _shade(c, 0.9)), (rect(20, 710, 140, 760), _shade(c, 0.9))]
    for x in range(52, 120, 16):
        parts.append((rect(x, 70, x + 3, 710), _shade(c, 0.85)))
    return Sprite(stack(w, h, parts, seed=690 + v), f"kolumna-{v}", rim=2, clean=False)


@lru_cache(None)
def lawa_kamienna():
    w, h = 1100, 140
    parts = [(rect(0, 20, w, 70), (190, 176, 150), dict(edge=2)), (rect(40, 70, 120, 140), (170, 156, 130)), (rect(980, 70, 1060, 140), (170, 156, 130))]
    return Sprite(stack(w, h, parts, seed=692), "lawa-kamienna", rim=2, clean=False)


@lru_cache(None)
def zwoj():
    w, h = 120, 60
    parts = [(rect(10, 14, 110, 46), (236, 222, 186), dict(kind="gladki")), (ell(10, 30, 10, 18), (210, 190, 150)), (ell(110, 30, 10, 18), (210, 190, 150))]
    return Sprite(stack(w, h, parts, seed=693), "zwoj", rim=2, clean=False)


@lru_cache(None)
def sarkofag(wieko=True):
    w, h = 600, 260
    parts = [(rect(20, 80, 580, 260), (200, 190, 170), dict(edge=2, shade=0.2))]
    for x in range(60, 560, 100):
        parts.append((rect(x, 110, x + 60, 230), (186, 176, 156)))
    if wieko:
        parts.append((poly([(0, 84), (600, 84), (560, 40), (40, 40)]), (214, 204, 184), dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=694 + wieko), f"sarkofag-{wieko}", rim=2, clean=False)


@lru_cache(None)
def wieko():
    return Sprite(stack(600, 60, [(poly([(0, 50), (600, 50), (560, 6), (40, 6)]), (214, 204, 184), dict(edge=2))], seed=696), "wieko", rim=2, clean=False)


@lru_cache(None)
def relikwiarz():
    w, h = 200, 150
    parts = [(rect(10, 40, 190, 150), (200, 160, 70), dict(edge=2)), (poly([(0, 44), (100, 0), (200, 44)]), (220, 180, 80), dict(edge=2)), (rect(80, 70, 120, 110), (150, 40, 40))]
    return Sprite(stack(w, h, parts, seed=697), "relikwiarz", rim=2, clean=False)


@lru_cache(None)
def sandal():
    return Sprite(stack(90, 40, [(ell(45, 24, 42, 14), (150, 110, 70), dict(edge=2)), (rect(30, 6, 36, 24), (110, 80, 50)), (rect(56, 6, 62, 24), (110, 80, 50))], seed=698),
                  "sandal", rim=2, clean=False)


@lru_cache(None)
def sciana_kosciola(noc=True):
    w, h = 2200, 820
    base = (150, 136, 120) if noc else (214, 200, 180)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.14, contrast=0.8))]
    def det(d, im):
        for x in range(0, w, 140):
            d.rectangle([x, 0, x + 4, h - 60], fill=_shade(base, 0.85) + (255,))
        d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.6) + (255,))
        d.pieslice([900, 120, 1300, 520], 180, 360, fill=(30, 40, 70, 255))
        d.rectangle([900, 320, 1300, h - 60], fill=(30, 40, 70, 255))
    return Sprite(stack_d(w, h, parts, seed=699 + noc, detale=det), f"sciana-kosciola-{noc}", rim=0, clean=False, pad=0)


KOSCIOL_LUK = (1100, 320, 400)  # środek x, góra, szerokość łuku z widokiem na port na arkuszu ściany kościoła (2200 × 820)


@lru_cache(None)
def kurtyna_srodek():
    """Pas kurtyny dzielący scenę na pół (scena przedzielona, akt II)."""
    w, h = 120, 900
    parts = [(rect(0, 0, w, h), (140, 30, 40), dict(kind="gnieciony", contrast=1.3))]
    for x in range(10, w, 26):
        parts.append((rect(x, 0, x + 6, h), (110, 24, 32)))
    return Sprite(stack(w, h, parts, seed=700), "kurtyna-srodek", rim=2, clean=False)


def _dziura(im, box, owal=False):
    """Otwór w wycinku (okno, łuk): alfa 0 w prostokącie albo elipsie box (x0, y0, x1, y1) w pikselach arkusza."""
    a = np.asarray(im).copy()
    x0, y0, x1, y1 = [int(v) for v in box]
    if owal:
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        m = ((xx - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2 + ((yy - (y0 + y1) / 2) / ((y1 - y0) / 2)) ** 2 <= 1
        a[m, 3] = 0
    else:
        a[y0:y1, x0:x1, 3] = 0
    return Image.fromarray(a, "RGBA")


DOM_OJCA_OKNO = (250, 150, 410, 290)  # otwór okna na arkuszu domu ojca (660 × 620)


@lru_cache(None)
def dom_ojca_przod(noc=True):
    """Front domu ubogiego ojca w Mirze z OTWOREM okna (córki widać tylko w otworze, Wytyczne 1.1) i drzwiami."""
    w, h = 660, 620
    c = _shade((232, 220, 196), 0.6 if noc else 1.0)
    x0, y0, x1, y1 = DOM_OJCA_OKNO
    parts = [(rect(30, 60, 630, 620), c, dict(edge=2, shade=0.18)), (rect(18, 46, 642, 70), _shade(c, 0.85)),
             (rect(x0 - 30, y0 - 6, x0 - 8, y1 + 6), (50, 90, 130)), (rect(x1 + 8, y0 - 6, x1 + 30, y1 + 6), (50, 90, 130)),
             (rect(x0 - 10, y1, x1 + 10, y1 + 16), _shade(c, 0.8)), (rect(80, 360, 190, 620), (90, 66, 46), dict(edge=2))]
    im = stack(w, h, parts, seed=710 + noc)
    return Sprite(_dziura(im, DOM_OJCA_OKNO), f"dom-ojca-przod-{noc}", rim=2, clean=False, crop=False)


@lru_cache(None)
def dom_ojca_tyl():
    """Wnętrze za oknem (ciepłe, ciemne) — za lalkami córek."""
    w, h = 660, 620
    x0, y0, x1, y1 = DOM_OJCA_OKNO
    parts = [(rect(x0 - 12, y0 - 12, x1 + 12, y1 + 12), (70, 50, 36)), (ell((x0 + x1) / 2, y1, 70, 40), (140, 90, 50))]
    return Sprite(stack(w, h, parts, seed=712), "dom-ojca-tyl", rim=0, clean=False, crop=False)


@lru_cache(None)
def sciana_kosciola_luk(noc=True):
    """Ściana kościoła w Mirze z OTWOREM łuku (przez łuk widać port i łódź za ścianą)."""
    w, h = 2200, 820
    base = (150, 136, 120) if noc else (214, 200, 180)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.14, contrast=0.8))]
    im = stack(w, h, parts, seed=720 + noc)
    d = ImageDraw.Draw(im)
    for x in range(0, w, 140):
        d.rectangle([x, 0, x + 4, h - 60], fill=_shade(base, 0.85) + (255,))
    d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.6) + (255,))
    im = _dziura(im, (900, 120, 1300, 520), owal=True)
    im = _dziura(im, (900, 320, 1300, h - 60))
    return Sprite(im, f"sciana-kosciola-luk-{noc}", rim=0, clean=False, pad=0, crop=False)


# =====================================================================================================================
# ---------- akt III: Ameryka XIX w., Finlandia 1900–1927, Laponia — własne wycinki ----------
# =====================================================================================================================

_kapelusz_jp3 = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — kepi żołnierza Unii, futrzana czapa, kaszkiet drukarza, czapka z daszkiem
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    if k == "kepi":
        parts += [(poly([(112, 98), (194, 94), (188, 58), (120, 62)]), c, dict(edge=2)), (poly([(160, 94), (214, 100), (206, 108), (164, 104)]), (30, 28, 30)),
                  (rect(140, 70, 150, 80), GOLD)]
    elif k == "futrzana":
        parts += [(ell(152, 78, 52, 36), c, dict(kind="gnieciony", contrast=1.7, edge=2)), (rect(102, 86, 202, 104), _shade(c, 0.85), dict(kind="gnieciony"))]
    else:
        _kapelusz_jp3(s, parts)


_UNIA = dict(fryzura="krotkie", wlosy=(90, 64, 44), stroj="mundur", gora=(40, 56, 100), dol=(110, 130, 160), koszula=(40, 56, 100), krawat=None,
             buty=(30, 26, 24), kapelusz="kepi", kapelusz_kolor=(40, 56, 100), pas=(40, 34, 30))
LALKI.update({
    "mikolaj_nast_tan": dict(fryzura="siwe", wlosy=(236, 232, 224), siwe=True, broda=True, wasy=True, kapelusz="futrzana", kapelusz_kolor=(150, 110, 70),
                             stroj="plaszcz", gora=(160, 120, 80), dol=(160, 120, 80), krawat=None, buty=(40, 32, 26), pas=(60, 46, 36), szer=1.12, nogi=-20),
    "mikolaj_nast_red": dict(fryzura="siwe", wlosy=(236, 232, 224), siwe=True, broda=True, wasy=True, kapelusz="czapka_mik", kapelusz_kolor=(180, 36, 40),
                             stroj="plaszcz", gora=(180, 36, 40), dol=(180, 36, 40), koszula=(244, 240, 232), krawat=None, buty=(30, 26, 24), pas=(30, 26, 24),
                             szer=1.32, nogi=-20),
    "nast": dict(fryzura="zaczesane", wlosy=(60, 44, 32), wasy=True, broda=True, stroj="kamizelka", gora=(90, 70, 60), dol=(70, 66, 64), koszula=(236, 232, 220),
                 krawat=(30, 30, 40), buty=(30, 28, 26)),
    "drukarz_xix": dict(fryzura="krotkie", wlosy=(140, 100, 60), wasy=True, kapelusz="kaszkiet", kapelusz_kolor=(80, 70, 60), stroj="koszula",
                        gora=(220, 214, 200), dol=(70, 66, 64), fartuch=(160, 150, 130), koszula=(220, 214, 200), krawat=None, szer=1.08),
    "zolnierz_unii": dict(_UNIA),
    "zolnierz_unii2": dict(_UNIA, wlosy=(170, 120, 70), wasy=True, szer=1.08),
    "zolnierz_unii3": dict(_UNIA, wlosy=(40, 30, 26), broda=True, szer=0.94, nogi=14),
    "zolnierz_unii4": dict(_UNIA, wlosy=(110, 84, 56), kapelusz_kolor=(60, 70, 110), szer=1.0, nogi=-10),
    "gospodyni1900": dict(kobieta=True, wlosy=(120, 90, 60), fryzura="kok", stroj="sukienka", gora=(70, 100, 80), dol=(70, 100, 80), fartuch=(236, 228, 210),
                          dluga=True, buty=(50, 40, 34), szer=1.04),
    "mikolaj_kozuch": dict(fryzura="siwe", wlosy=(220, 216, 208), siwe=True, broda=True, wasy=True, kapelusz="futrzana", kapelusz_kolor=(90, 70, 54),
                           stroj="plaszcz", gora=(110, 86, 62), dol=(110, 86, 62), kozuch=(110, 86, 62), krawat=None, buty=(50, 40, 34), szer=1.2),
    "nauczycielka1920": dict(kobieta=True, wlosy=(90, 64, 44), fryzura="kok", stroj="sukienka", gora=(60, 60, 90), dol=(60, 60, 90), kolnierzyk=(244, 240, 230),
                             dluga=True, okulary=True, buty=(40, 34, 30)),
    "dziecko1920a": dict(kobieta=True, wlosy=(230, 200, 140), fryzura="fala", stroj="sukienka", gora=(200, 80, 70), dol=(200, 80, 70), fartuch=(244, 240, 230),
                         szer=0.86, buty=(40, 34, 30)),
    "dziecko1920b": dict(fryzura="krotkie", wlosy=(180, 140, 90), stroj="koszula", gora=(60, 80, 130), dol=(70, 66, 64), koszula=(60, 80, 130), krawat=None,
                         kolnierzyk=(244, 240, 230), szer=0.86, buty=(40, 34, 30)),
    "dziecko1920c": dict(kobieta=True, wlosy=(110, 80, 50), fryzura="kok", stroj="sukienka", gora=(80, 120, 90), dol=(80, 120, 90), szer=0.8, buty=(40, 34, 30),
                         nogi=-40),
    "dziecko1920d": dict(fryzura="krotkie", wlosy=(220, 190, 130), stroj="kamizelka", gora=(120, 90, 60), dol=(70, 66, 64), koszula=(236, 232, 220),
                         krawat=None, szer=0.84, buty=(40, 34, 30), nogi=-20),
    "markus": dict(fryzura="zaczesane", wlosy=(70, 54, 40), okulary=True, stroj="garnitur", gora=(70, 70, 80), dol=(66, 66, 76), koszula=(244, 240, 232),
                   krawat=(150, 40, 40), buty=(30, 28, 26)),
    "chlopiec1927": dict(fryzura="krotkie", wlosy=(230, 200, 140), stroj="kamizelka", gora=(110, 80, 60), dol=(70, 66, 64), koszula=(236, 232, 220),
                         krawat=None, szer=0.86, buty=(40, 34, 30)),
})


@lru_cache(None)
def renifer(v=0, faza=0):
    """Renifer (8 wariantów rogów i maści) — stoi albo w skoku."""
    r = random.Random(800 + v)
    w, h = 320, 300
    c = [(140, 100, 66), (120, 86, 56), (160, 120, 80), (110, 80, 60)][v % 4]
    nogi = [(110, 300), (150, 300), (220, 300), (250, 300)] if faza == 0 else [(70, 280), (120, 300), (240, 250), (300, 230)]
    parts = [(ell(170, 190, 90, 46), c, dict(edge=2))]
    for x, y in nogi:
        parts.append((_band((x + (40 if faza else 0), 210), (x, y), 12), _shade(c, 0.85)))
    parts += [(_band((240, 170), (270, 110), 30), c), (ell(285, 100, 32, 24), c, dict(edge=2)), (ell(312, 104, 8, 7), (60, 30, 30) if v % 4 else (220, 40, 40)),
              (ell(278, 92, 4, 4), (20, 16, 14)), (ell(170, 214, 60, 16), (236, 226, 206))]
    for s_ in (-1, 1):
        dl = 70 + 14 * (v % 3)
        parts.append((_luk(276 + 8 * s_, 80, dl, -100 + 25 * s_, -30 * s_, 7, 4), (200, 170, 120)))
        for j in range(2 + v % 2):
            parts.append((_luk(276 + 8 * s_ + 4 * j * s_, 60 - 14 * j, 26, -150 + 60 * (s_ > 0), 0, 4, 3), (200, 170, 120)))
    return Sprite(stack(w, h, parts, seed=801 + v + 10 * faza), f"renifer-{v}-{faza}", rim=2, clean=False)


@lru_cache(None)
def sanie_mikolaja():
    w, h = 520, 300
    parts = [(poly([(40, 120), (440, 120), (480, 60), (500, 70), (470, 210), (60, 210)]), (170, 40, 40), dict(edge=2)),
             (_luk(60, 210, 180, 180, -90, 10, 8), GOLD), (_band((20, 270), (500, 270), 10), GOLD), (_band((500, 270), (515, 230), 8), GOLD),
             (rect(120, 210, 132, 270), GOLD), (rect(380, 210, 392, 270), GOLD), (rect(80, 100, 300, 130), (90, 60, 40))]
    return Sprite(stack(w, h, parts, seed=810), "sanie-mikolaja", rim=2, clean=False)


@lru_cache(None)
def kamienica_ny(v=0):
    """Ceglana kamienica Nowego Jorku XIX w. z kominami (6 wariantów)."""
    r = random.Random(820 + v)
    w, h = 460, 560
    c = [(150, 80, 64), (130, 70, 60), (160, 100, 80), (120, 84, 74), (140, 90, 70), (110, 70, 62)][v % 6]
    wys = 380 + 50 * (v % 3)
    parts = [(rect(20, h - wys, 440, h), c, dict(edge=2, shade=0.18)), (rect(10, h - wys - 14, 450, h - wys + 6), _shade(c, 0.7))]
    for row in range(3 + v % 2):
        for col in range(3):
            lit = r.random() > 0.5
            x = 60 + col * 130
            y = h - wys + 50 + row * 90
            parts.append((rect(x, y, x + 60, y + 60), (240, 200, 120) if lit else (40, 44, 60)))
    for n in range(1 + v % 3):
        cx = 80 + n * 140 + 20 * (v % 2)
        parts += [(rect(cx, h - wys - 70, cx + 44, h - wys), _shade(c, 0.85)), (rect(cx - 6, h - wys - 80, cx + 50, h - wys - 66), _shade(c, 0.7))]
    if v % 3 == 2:  # wieża ciśnień na dachu
        parts += [(rect(300, h - wys - 150, 400, h - wys - 60), (120, 96, 70), dict(edge=2)), (poly([(296, h - wys - 150), (350, h - wys - 190), (404, h - wys - 150)]), (90, 80, 70)),
                  (rect(310, h - wys - 60, 318, h - wys), (60, 56, 54)), (rect(382, h - wys - 60, 390, h - wys), (60, 56, 54))]
    return Sprite(stack(w, h, parts, seed=821 + v), f"kamienica-ny-{v}", rim=2, clean=False)


@lru_cache(None)
def komin_dach(szer=100):
    """Komin na dachu; szer — szerokość trzonu (reżyser 3.12, „ameryka”: Mikołaj wskakuje głową w komin, więc trzon szeroki
    jak jego tułów — 160 przy h=190 daje 117 px, tułów Mikołaja ma ~105 px)."""
    w, h = szer + 40, 260
    parts = [(rect(20, 40, 20 + szer, 260), (150, 80, 64), dict(edge=2)), (rect(10, 24, 30 + szer, 44), (120, 64, 54))]
    for y in range(60, 260, 30):
        parts.append((rect(20, y, 20 + szer, y + 3), (110, 60, 50)))
    return Sprite(stack(w, h, parts, seed=830), f"komin-dach-{szer}", rim=2, clean=False)


@lru_cache(None)
def namiot_unii(v=0):
    w, h = 400, 300
    c = [(226, 220, 200), (214, 206, 186), (232, 226, 210)][v % 3]
    parts = [(poly([(10, 300), (200, 40), (390, 300)]), c, dict(edge=2, shade=0.2)), (poly([(170, 300), (200, 150), (230, 300)]), (70, 60, 50)),
             (rect(196, 20, 204, 60), (110, 86, 60)), (poly([(204, 22), (250, 32), (204, 42)]), (180, 40, 40) if v == 0 else (40, 60, 120))]
    return Sprite(stack(w, h, parts, seed=840 + v), f"namiot-unii-{v}", rim=2, clean=False)


@lru_cache(None)
def ognisko():
    w, h = 200, 180
    parts = [(_band((30, 170), (170, 150), 14), (110, 80, 56)), (_band((40, 150), (170, 172), 14), (96, 70, 50)), (ell(100, 130, 50, 40), (240, 150, 60)),
             (ell(100, 110, 30, 34), (250, 210, 100))]
    return Sprite(stack(w, h, parts, seed=845), "ognisko", rim=2, clean=False)


@lru_cache(None)
def skarpeta(v=0):
    c = [(180, 40, 40), (60, 90, 140), (90, 120, 80)][v % 3]
    return Sprite(stack(70, 110, [(poly([(10, 0), (40, 0), (40, 70), (66, 86), (60, 106), (20, 106), (10, 80)]), c, dict(edge=2)), (rect(6, 0, 44, 16), (240, 236, 226))],
                        seed=846 + v), f"skarpeta-{v}", rim=2, clean=False)


@lru_cache(None)
def deska_kreslarska():
    w, h = 260, 360
    parts = [(_band((60, 360), (120, 120), 10), (110, 86, 60)), (_band((200, 360), (140, 120), 10), (110, 86, 60)),
             (poly([(20, 40), (240, 20), (250, 200), (30, 220)]), (236, 230, 214), dict(edge=2)), (rect(20, 210, 250, 220), (140, 110, 80))]
    return Sprite(stack(w, h, parts, seed=847), "deska-kreslarska", rim=2, clean=False)


@lru_cache(None)
def prasa_drukarska():
    w, h = 520, 520
    parts = [(rect(60, 300, 460, 360), (60, 56, 60), dict(edge=2)), (rect(80, 360, 120, 520), (50, 46, 50)), (rect(400, 360, 440, 520), (50, 46, 50)),
             (rect(200, 40, 320, 300), (70, 66, 70), dict(edge=2)), (ell(260, 120, 80, 80), (80, 76, 80), dict(edge=2)), (_band((260, 120), (420, 40), 14), (90, 86, 90)),
             (ell(420, 40, 18, 18), (160, 130, 90)), (rect(120, 280, 400, 300), (236, 228, 206))]
    return Sprite(stack(w, h, parts, seed=848), "prasa-drukarska", rim=2, clean=False)


@lru_cache(None)
def plyta_prasy():
    return Sprite(stack(300, 60, [(rect(0, 0, 300, 60), (90, 86, 90), dict(edge=2))], seed=849), "plyta-prasy", rim=2, clean=False)


@lru_cache(None)
def guzik():
    return Sprite(stack(30, 30, [(ell(15, 15, 13, 13), (30, 26, 24)), (ell(11, 12, 3, 3), (200, 190, 170)), (ell(19, 18, 3, 3), (200, 190, 170))], seed=850),
                  "guzik", rim=1, clean=False)


@lru_cache(None)
def sciana_drukarni():
    w, h = 2200, 820
    base = (150, 130, 106)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.12))]
    def det(d, im):
        for y in range(40, 300, 26):
            for x in range(200, 2000, 260):
                d.rectangle([x, y, x + 120, y + 18], fill=(236, 228, 206, 255))
        d.rectangle([0, 320, w, 330], fill=(90, 70, 54, 255))
        d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.6) + (255,))
    return Sprite(stack_d(w, h, parts, seed=851, detale=det), "sciana-drukarni", rim=0, clean=False, pad=0)


@lru_cache(None)
def sciana_1900():
    """Izba fińska ok. 1900: malowane na zielono deski, ryijy (dywan na ścianie), lampa naftowa."""
    w, h = 2200, 820
    base = (150, 170, 150)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.1))]
    def det(d, im):
        for x in range(0, w, 90):
            d.rectangle([x, 0, x + 3, h - 60], fill=_shade(base, 0.85) + (255,))
        d.rectangle([1300, 160, 1700, 420], fill=(170, 60, 50, 255))
        for n in range(6):
            d.rectangle([1320, 180 + n * 40, 1680, 196 + n * 40], fill=(230, 180, 80, 255) if n % 2 else (60, 90, 120, 255))
        d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.6) + (255,))
    return Sprite(stack_d(w, h, parts, seed=852, detale=det), "sciana-1900", rim=0, clean=False, pad=0)


@lru_cache(None)
def choinka_swiece():
    """Pierwsza choinka ok. 1900: świerk z prawdziwymi świeczkami, jabłkami i papierowymi flagami."""
    r = random.Random(853)
    w, h = 340, 600
    parts = [(rect(160, 540, 180, 600), (90, 66, 46))]
    for n in range(6):
        y = 70 + n * 80
        sz = 40 + n * 22
        parts.append((poly([(170, y - 64), (170 + sz, y + 34), (170 - sz, y + 34)]), (36, 76, 56), dict(edge=2)))
    for _ in range(14):
        y = r.uniform(70, 520)
        dx = (y - 40) * 0.28
        x = 170 + r.uniform(-dx, dx)
        parts += [(rect(x - 3, y - 18, x + 3, y), (244, 240, 220)), (ell(x, y - 24, 4, 7), (255, 214, 110))]
    for _ in range(8):
        y = r.uniform(100, 520)
        dx = (y - 40) * 0.25
        parts.append((ell(170 + r.uniform(-dx, dx), y, 9, 9), (200, 50, 40)))
    return Sprite(stack(w, h, parts, seed=854), "choinka-swiece", rim=2, clean=False)


@lru_cache(None)
def worek(pelny=True):
    w, h = 180, 220
    c = (150, 120, 80)
    parts = [(ell(90, 140, 80, 76) if pelny else ell(90, 170, 60, 44), c, dict(kind="gnieciony", edge=2)), (rect(70, 40, 110, 80), c), (rect(64, 60, 116, 70), (120, 60, 40))]
    return Sprite(stack(w, h, parts, seed=855 + pelny), f"worek-{pelny}", rim=2, clean=False)


@lru_cache(None)
def paczka(v=0):
    c = [(200, 60, 50), (60, 100, 150), (220, 180, 80), (80, 140, 90)][v % 4]
    w, h = 90, 80
    parts = [(rect(4, 14, 86, 80), c, dict(edge=2)), (rect(40, 14, 50, 80), (244, 236, 210)), (rect(4, 40, 86, 50), (244, 236, 210)),
             (ell(36, 10, 12, 8), (244, 236, 210)), (ell(56, 10, 12, 8), (244, 236, 210))]
    return Sprite(stack(w, h, parts, seed=856 + v), f"paczka-{v}", rim=2, clean=False)


@lru_cache(None)
def paczka_kozuch():
    """Paczka owinięta w stary kożuch (gag)."""
    w, h = 110, 90
    parts = [(rect(4, 10, 106, 90), RUNO, dict(kind="gnieciony", contrast=1.6, edge=2)), (_kolka([(x, 12) for x in range(8, 106, 14)], 8), RUNO),
             (rect(48, 10, 60, 90), (150, 40, 36))]
    return Sprite(stack(w, h, parts, seed=857), "paczka-kozuch", rim=2, clean=False)


@lru_cache(None)
def sciana_szkoly():
    w, h = 2200, 820
    base = (200, 180, 140)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.1))]
    def det(d, im):
        d.rectangle([0, 420, w, 430], fill=(140, 110, 80, 255))
        for x in range(0, w, 60):
            d.rectangle([x, 430, x + 3, h - 60], fill=(150, 120, 86, 255))
        d.rectangle([800, 120, 1400, 380], fill=(40, 60, 50, 255))
        d.rectangle([790, 110, 1410, 122], fill=(120, 90, 60, 255))
        d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.55) + (255,))
    return Sprite(stack_d(w, h, parts, seed=858, detale=det), "sciana-szkoly", rim=0, clean=False, pad=0)


@lru_cache(None)
def lawka_szkolna():
    w, h = 600, 160
    parts = [(rect(0, 30, 600, 60), (150, 110, 70), dict(edge=2)), (rect(40, 60, 70, 160), (120, 90, 60)), (rect(530, 60, 560, 160), (120, 90, 60))]
    return Sprite(stack(w, h, parts, seed=859), "lawka-szkolna", rim=2, clean=False)


@lru_cache(None)
def drzwi_sali():
    w, h = 220, 460
    parts = [(rect(0, 0, w, h), (130, 96, 64), dict(edge=2)), (rect(24, 24, 196, 210), (110, 80, 54)), (rect(24, 240, 196, 440), (110, 80, 54)),
             (ell(196, 250, 8, 8), (200, 170, 90))]
    return Sprite(stack(w, h, parts, seed=860), "drzwi-sali", rim=2, clean=False)


@lru_cache(None)
def sciana_radia():
    w, h = 2200, 820
    base = (150, 120, 100)
    parts = [(rect(0, 0, w, h), base, dict(edge=0, shade=0.1))]
    def det(d, im):
        for y in range(40, h - 100, 100):
            for x in range(40, 1100, 100):
                d.rectangle([x, y, x + 80, y + 80], fill=(120, 96, 80, 255))
        d.rectangle([1100, 0, 1120, h], fill=(80, 60, 50, 255))
        d.rectangle([1120, 0, w, h], fill=(190, 170, 140, 255))
        d.rectangle([0, h - 60, w, h], fill=_shade(base, 0.55) + (255,))
    return Sprite(stack_d(w, h, parts, seed=861, detale=det), "sciana-radia", rim=0, clean=False, pad=0)


@lru_cache(None)
def mikrofon():
    w, h = 160, 520
    parts = [(rect(76, 140, 84, 500), (60, 56, 54)), (ell(80, 505, 50, 12), (60, 56, 54)), (rect(30, 20, 130, 140), (60, 56, 54), dict(edge=2)),
             (rect(44, 34, 116, 126), (180, 170, 150)), (ell(80, 80, 28, 34), (90, 86, 84))]
    return Sprite(stack(w, h, parts, seed=862), "mikrofon", rim=2, clean=False)


@lru_cache(None)
def lampka_on_air(swieci=False):
    w, h = 220, 90
    parts = [(rect(0, 0, 220, 90), (40, 36, 34), dict(edge=2)), (rect(10, 10, 210, 80), (230, 60, 50) if swieci else (90, 50, 46)),
             (glyphs("ON AIR", 40, FONT_PL, PL_IDX, (110, 46), "mm"), (255, 240, 220) if swieci else (150, 120, 110), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=863 + swieci), f"on-air-{swieci}", rim=2, clean=False)


@lru_cache(None)
def radio_szafka():
    w, h = 220, 260
    parts = [(rect(10, 20, 210, 260), (120, 80, 50), dict(edge=2)), (lambda d, s: d.pieslice([30 * s, 30 * s, 190 * s, 190 * s], 180, 360, fill=255), (140, 100, 64)),
             (rect(40, 110, 180, 180), (200, 180, 140)), (ell(70, 215, 14, 14), (60, 50, 40)), (ell(150, 215, 14, 14), (60, 50, 40))]
    return Sprite(stack(w, h, parts, seed=864), "radio-szafka", rim=2, clean=False)


@lru_cache(None)
def krzeslo_drewniane():
    w, h = 160, 280
    parts = [(rect(20, 140, 140, 160), (130, 96, 64), dict(edge=2)), (rect(24, 0, 40, 280), (120, 88, 60)), (rect(120, 160, 136, 280), (120, 88, 60)),
             (rect(24, 160, 40, 280), (120, 88, 60)), (rect(24, 20, 40, 140), (120, 88, 60)), (rect(24, 30, 136, 50), (130, 96, 64))]
    return Sprite(stack(w, h, parts, seed=865), "krzeslo-drewniane", rim=2, clean=False)


@lru_cache(None)
def fala_radiowa():
    w, h = 300, 80
    pts = [(x, 40 + 26 * math.sin(x / 300 * 4 * math.pi)) for x in range(0, 301, 10)]
    return Sprite(stack(w, h, [(lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=255, width=int(8 * s)), (250, 220, 120))], seed=866),
                  "fala-radiowa", rim=1, clean=False)


@lru_cache(None)
def fjeld(v=0, w=2200, h=420, kolor=(232, 236, 244)):
    """Łagodne, zaokrąglone fjeldy Laponii pod śniegiem (warianty linii grzbietu)."""
    r = random.Random(870 + v)
    pts = [(0, h)] + [(x, 160 + 90 * math.sin(x / (420 + 60 * v) + v) + r.uniform(-14, 14)) for x in range(0, w + 1, 40)] + [(w, h)]
    parts = [(poly(pts), kolor, dict(kind="gladki", contrast=0.6, edge=2))]
    for _ in range(30):  # karłowate brzozy i kamienie
        x = r.uniform(0, w)
        parts.append((rect(x, h - r.uniform(40, 160), x + 4, h - r.uniform(0, 30)), (120, 110, 100)))
    return Sprite(stack(w, h, parts, seed=871 + v), f"fjeld-{v}-{kolor}", rim=2, clean=False)


@lru_cache(None)
def ucho_fjeld(k=1.0):
    """Korvatunturi — fjeld w kształcie ucha (Ear Fell): łuk muszli z płatkiem; k — ile kształtu „ucha” (0 zwykły grzbiet)."""
    w, h = 900, 520
    pts = [(0, 520), (120, 360)]
    for i in range(25):
        a = math.pi * (1.05 - 1.1 * i / 24)
        pts.append((450 + 300 * math.cos(a) * (0.9 + 0.1 * k), 300 - 230 * k * math.sin(a) - 40))
    pts += [(780, 360), (900, 520)]
    parts = [(poly(pts), (226, 232, 242), dict(kind="gladki", contrast=0.6, edge=2))]
    if k > 0.5:
        parts += [(_luk(380, 300, 260, -100, 200, 26, 16, n=20), (196, 206, 222)), (ell(560, 380, 60, 50), (210, 218, 232))]
    return Sprite(stack(w, h, parts, seed=880), f"ucho-fjeld-{k}", rim=2, clean=False)


@lru_cache(None)
@lru_cache(None)
def cien_kozla(czesc=None):
    """Cień na śniegu z rogami (sylwetka kozła), półprzezroczysty. czesc="cialo" — sam cień bez rogów, "rogi" — same rogi
    (ten sam arkusz 470 × 210, więc rogi wyrastają z głowy cienia: koniec aktu III, Gemini 3.12)."""
    # 3.12: większa głowa i dwa wyraźne, zakręcone rogi — w kadrze 640 × 360 cień ma się czytać jako kozioł, nie plama
    w, h = 470, 210
    c = (30, 40, 60)
    cialo = [(ell(190, 170, 175, 30), c), (ell(360, 158, 46, 26), c), (ell(415, 146, 34, 28), c)]
    rogi = [(_luk(400, 124, 110, -105, -95, 24, 6), c), (_luk(428, 124, 110, -80, -95, 24, 6), c)]
    parts = cialo if czesc == "cialo" else rogi if czesc == "rogi" else cialo + rogi
    return Sprite(stack(w, h, parts, seed=885), f"cien-kozla-{czesc}", rim=0, clean=False)


LALKI.update({
    "mikolaj_nast_tan2": dict(LALKI["mikolaj_nast_tan"], szer=1.34),  # Mikołaj Nasta rośnie (nadyma się)
    "mikolaj_nast_red2": dict(LALKI["mikolaj_nast_red"], szer=1.34),  # akt III po Gemini 3.12: Mikołaj w czerwieni nadyma się u Nasta
    "dziecko1900a": dict(kobieta=True, wlosy=(236, 214, 160), fryzura="kok", kapelusz="chusta", kapelusz_kolor=(200, 160, 60), stroj="sukienka",
                         gora=(140, 60, 50), dol=(140, 60, 50), fartuch=(236, 228, 210), dluga=True, szer=0.82, buty=(50, 40, 34)),
    "dziecko1900b": dict(fryzura="krotkie", wlosy=(220, 190, 130), stroj="kamizelka", gora=(70, 60, 50), dol=(90, 80, 70), koszula=(230, 220, 200),
                         krawat=None, szer=0.82, buty=(50, 40, 34)),
})


@lru_cache(None)
def ucho_fjeld(k=1.0):  # noqa: F811 — czytelne ucho (przegląd aktu III: zlewało się z niebem)
    """Korvatunturi — fjeld w kształcie ucha: zarys małżowiny (obręcz, wnętrze, płatek), skalne pasy; k 0..1 — ile ucha."""
    w, h = 760, 560
    sn, cien, skala = (214, 222, 236), (150, 164, 192), (110, 116, 134)
    zwykly = [(0, 560), (140, 300), (330, 230), (520, 260), (700, 380), (760, 560)]
    ucho = [(0, 560), (120, 380), (150, 250), (230, 120), (360, 60), (500, 90), (600, 190), (620, 300), (570, 400), (500, 470), (470, 560)]
    pts = [(a[0] * (1 - k) + b[0] * k, a[1] * (1 - k) + b[1] * k) for a, b in zip(zwykly + [zwykly[-1]] * (len(ucho) - len(zwykly)), ucho)]
    parts = [(poly(pts + [(760, 560)]), sn, dict(kind="gladki", contrast=0.6, edge=3))]
    if k > 0.3:
        a = clamp((k - 0.3) / 0.7)
        parts += [(poly([(250, 200), (380, 130), (500, 170), (540, 280), (480, 380), (380, 420), (300, 350)]), _shade(cien, 1 + 0.3 * (1 - a)), dict(kind="gladki")),
                  (_luk(270, 330, 260, -70, 150, 34 * a + 4, 18 * a + 4, n=20), sn, dict(edge=2)),
                  (ell(440, 470, 60 * a + 10, 50 * a + 10), _shade(sn, 0.94), dict(edge=2))]
    for n in range(7):
        parts.append((_band((60 + n * 90, 560), (90 + n * 90, 470 - 20 * (n % 3)), 8), skala))
    return Sprite(stack(w, h, parts, seed=881), f"ucho-fjeld2-{k}", rim=2, clean=False)


@lru_cache(None)
def ucho_fjeld(k=1.0):  # noqa: F811 — małżowina z profilu: obręcz, wnętrze, przeciwobręcz, płatek, kanał (czytelna z daleka)
    w, h = 800, 600
    sn, cien, skala, ciemny = (216, 224, 238), (160, 172, 198), (110, 116, 134), (96, 104, 130)
    parts = []
    if k < 0.5:  # zwykły grzbiet, zanim zbocze złoży się w ucho
        parts.append((poly([(0, 600), (150, 330), (360, 250), (560, 280), (760, 420), (800, 600)]), sn, dict(kind="gladki", contrast=0.6, edge=3)))
    else:
        a = clamp((k - 0.5) / 0.5)
        parts += [(_kolka([(420 + 250 * math.cos(u_) , 300 + 230 * math.sin(u_)) for u_ in [i / 40 * math.tau for i in range(40)]], 30), sn, dict(kind="gladki", edge=3)),
                  (ell(420, 300, 250, 230), sn, dict(kind="gladki")), (ell(500, 500, 95, 80), sn, dict(kind="gladki", edge=3)),
                  (poly([(140, 600), (230, 420), (620, 420), (720, 600)]), sn, dict(kind="gladki", edge=2)),
                  (ell(400, 330, 160 * a, 140 * a), cien, dict(kind="gladki")),
                  (_luk(560, 140, 300, 170, 120, 26 * a + 2, 14 * a + 2, n=24), _shade(sn, 1.02), dict(edge=2)),
                  (_luk(470, 230, 200, 160, 110, 20 * a + 2, 10 * a + 2, n=20), sn, dict(edge=2)),
                  (ell(330, 370, 34 * a + 1, 30 * a + 1), ciemny)]
    for n in range(8):
        parts.append((_band((120 + n * 80, 600), (150 + n * 80, 520 - 20 * (n % 3)), 8), skala))
    return Sprite(stack(w, h, parts, seed=882), f"ucho-fjeld3-{k}", rim=2, clean=False)


def _pas_luku(cx, cy, r1, r2, a0, a1, n=40):
    """Pas łuku (pierścień) między promieniami r1 > r2, kąty a0..a1 w stopniach (0 — w prawo, 90 — w dół)."""
    zew = [(cx + r1 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r1 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    wew = [(cx + r2 * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r2 * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    return poly(zew + wew[::-1])


@lru_cache(None)
def ucho_fjeld(k=1.0):  # noqa: F811 — małżowina: obręcz w kształcie C, przeciwobręcz, wnętrze, kanał, skrawek, płatek
    w, h = 800, 640
    sn, cien, skala, ciemny = (216, 224, 238), (150, 162, 192), (110, 116, 134), (80, 88, 116)
    if k < 0.5:
        parts = [(poly([(0, 640), (150, 360), (360, 270), (560, 300), (760, 440), (800, 640)]), sn, dict(kind="gladki", contrast=0.6, edge=3))]
    else:
        a = clamp((k - 0.5) / 0.5)
        parts = [(ell(420, 300, 250, 240), sn, dict(kind="gladki", edge=3)), (ell(470, 520, 100, 80), sn, dict(kind="gladki", edge=3)),
                 (poly([(160, 640), (230, 430), (610, 430), (700, 640)]), sn, dict(kind="gladki", edge=2)),
                 (ell(395, 350, 130 * a + 20, 115 * a + 20), cien, dict(kind="gladki")),
                 (_pas_luku(420, 300, 250, 200, 165, 400), _shade(sn, 1.04), dict(kind="gladki", edge=2)),
                 (_pas_luku(420, 300, 250, 236, 165, 400), skala),
                 (_pas_luku(430, 330, 150, 118, 205, 345), _shade(sn, 1.02), dict(kind="gladki", edge=2)),
                 (ell(318, 372, 34, 30), ciemny), (ell(282, 352, 24, 34), sn, dict(edge=2))]
    for n in range(8):
        parts.append((_band((140 + n * 80, 640), (170 + n * 80, 560 - 20 * (n % 3)), 8), skala))
    return Sprite(stack(w, h, parts, seed=883), f"ucho-fjeld4-{k}", rim=2, clean=False)


# =====================================================================================================================
# ---------- akt IV: koło podbiegunowe 1950, wioska Mikołaja, dzisiejsza Finlandia, Gävle — własne wycinki ----------
# =====================================================================================================================

_kapelusz_jp4 = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — czapka elfa, kask strażaka, kapelusz z lat 50.
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    if k == "elf":
        parts += [(poly([(110, 98), (198, 96), (186, 60), (150, 20), (90, -10), (120, 50)]), c, dict(edge=2)), (rect(106, 88, 202, 102), (240, 236, 226)),
                  (ell(90, -10, 12, 12), (240, 236, 226))]
    elif k == "kask":
        parts += [(poly([(104, 104), (204, 100), (198, 64), (176, 46), (130, 46), (110, 64)]), c, dict(edge=2, kind="gladki")),
                  (poly([(98, 104), (214, 100), (220, 110), (92, 112)]), _shade(c, 0.8)), (rect(144, 54, 162, 86), (230, 200, 80))]
    elif k == "kapelusz50":
        parts += [(poly([(118, 92), (190, 92), (184, 64), (152, 56), (124, 64)]), c, dict(edge=2)), (ell(153, 94, 62, 9), c, dict(edge=2)),
                  (rect(118, 82, 190, 92), (200, 60, 60))]
    else:
        _kapelusz_jp4(s, parts)


LALKI.update({
    "eleanor": dict(kobieta=True, wlosy=(170, 160, 150), fryzura="fala", kapelusz="kapelusz50", kapelusz_kolor=(60, 70, 90), stroj="plaszcz",
                    gora=(150, 150, 160), dol=(150, 150, 160), kolnierzyk=(244, 240, 230), buty=(40, 34, 30), szer=1.04, nogi=14),
    "ciesla1": dict(fryzura="krotkie", wlosy=(200, 170, 120), kapelusz="kaszkiet", kapelusz_kolor=(90, 80, 60), stroj="ogrodniczki", gora=(70, 90, 120),
                    dol=(70, 90, 120), koszula=(200, 120, 90), krawat=None, buty=(60, 48, 38)),
    "ciesla2": dict(fryzura="krotkie", wlosy=(90, 64, 44), broda=True, stroj="koszula", gora=(170, 60, 50), dol=(80, 70, 60), koszula=(170, 60, 50),
                    krawat=None, buty=(60, 48, 38), szer=1.12),
    "ciesla3": dict(fryzura="krotkie", wlosy=(236, 214, 160), stroj="kamizelka", gora=(110, 100, 80), dol=(70, 66, 64), koszula=(230, 220, 200),
                    krawat=None, buty=(60, 48, 38), szer=0.94, nogi=16),
    "elf": dict(fryzura="krotkie", wlosy=(200, 140, 80), kapelusz="elf", kapelusz_kolor=(60, 130, 80), stroj="koszula", gora=(60, 130, 80),
                dol=(180, 40, 40), koszula=(60, 130, 80), krawat=None, buty=(40, 30, 26), szer=0.86, nogi=-60),
    "sasiadka": dict(kobieta=True, wlosy=(150, 110, 70), fryzura="kok", stroj="sukienka", gora=(120, 90, 140), dol=(80, 70, 90), sweter=(120, 90, 140),
                     buty=(40, 34, 30), szer=1.0),
    "dziecko_koziol3": dict(LALKI["dziecko_koziol"], kozuch=(180, 150, 110), gora=(180, 150, 110), kapelusz="rogi_patyki", szer=0.8, nogi=-30),
    "strazak": dict(fryzura="krotkie", wlosy=(90, 64, 44), wasy=True, kapelusz="kask", kapelusz_kolor=(180, 40, 40), stroj="plaszcz", gora=(40, 40, 46),
                    dol=(40, 40, 46), krawat=None, buty=(20, 18, 18), szarfa=(230, 200, 80), szer=1.08),
})


@lru_cache(None)
def auto50():
    w, h = 700, 300
    c = (36, 38, 44)
    parts = [(poly([(20, 200), (60, 140), (200, 120), (260, 60), (470, 60), (540, 120), (670, 140), (690, 200), (680, 250), (30, 250)]), c, dict(edge=2)),
             (poly([(276, 72), (360, 72), (360, 120), (230, 120)]), (150, 180, 200)), (poly([(372, 72), (460, 72), (520, 120), (372, 120)]), (150, 180, 200)),
             (ell(160, 250, 46, 46), (20, 20, 22)), (ell(540, 250, 46, 46), (20, 20, 22)), (ell(160, 250, 20, 20), (180, 180, 180)),
             (ell(540, 250, 20, 20), (180, 180, 180)), (rect(660, 170, 690, 190), (240, 230, 160))]
    return Sprite(stack(w, h, parts, seed=900), "auto50", rim=2, clean=False)


@lru_cache(None)
def slupek_kola():
    w, h = 300, 300
    parts = [(rect(140, 90, 160, 300), (110, 86, 60)), (rect(0, 20, 300, 100), (236, 230, 214), dict(edge=2)),
             (glyphs("ARCTIC CIRCLE", 30, FONT_PL, PL_IDX, (150, 60), "mm"), (40, 60, 110), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=901), "slupek-kola", rim=2, clean=False)


@lru_cache(None)
def kalendarz_dzien(n):
    w, h = 140, 160
    parts = [(rect(0, 0, 140, 160), (244, 240, 230), dict(edge=2)), (rect(0, 0, 140, 40), (190, 50, 46)),
             (glyphs("JUNE", 22, FONT_PL, PL_IDX, (70, 20), "mm"), (250, 246, 240), dict(kind="gladki")),
             (glyphs(str(n), 64, FONT_PL, PL_IDX, (70, 100), "mm"), (40, 30, 26), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=902 + n), f"kalendarz-{n}", rim=2, clean=False)


@lru_cache(None)
def mlotek():
    return Sprite(stack(60, 150, [(rect(24, 30, 36, 150), (140, 100, 64)), (rect(4, 10, 56, 40), (90, 90, 96), dict(edge=2))], seed=903), "mlotek", rim=2, clean=False)


@lru_cache(None)
def laka_lato(w=2200, h=240):
    r = random.Random(904)
    parts = [(rect(0, 30, w, h), (110, 150, 80), dict(kind="gnieciony", contrast=1.2))]
    for _ in range(60):
        x = r.uniform(0, w)
        parts.append((ell(x, r.uniform(40, h), 6, 6), [(240, 230, 120), (240, 240, 240), (200, 120, 200)][int(r.random() * 3)]))
    return Sprite(stack(w, h, parts, seed=905), "laka-lato", rim=0, clean=False, pad=0)


@lru_cache(None)
def niebo_lato():
    w, h = 1760, 900
    a = np.linspace(0, 1, h)[:, None, None]
    im = (np.array((110, 170, 220))[None, None] * (1 - a) + np.array((230, 236, 240))[None, None] * a).repeat(w, 1).astype(np.uint8)
    return Sprite(Image.fromarray(im, "RGB").convert("RGBA"), "niebo-lato", rim=0, clean=False, pad=0)


@lru_cache(None)
def lampki(w=600, h=80, v=0):
    """Sznur kolorowych lampek (wioska Mikołaja)."""
    parts = [(lambda d, s: d.line([(0, 10 * s), (w / 2 * s, 50 * s), (w * s, 10 * s)], fill=255, width=int(3 * s)), (40, 40, 40))]
    for n in range(12):
        x = (n + 0.5) * w / 12
        y = 10 + 40 * math.sin(math.pi * x / w) + 10
        parts.append((ell(x, y, 8, 11), [(250, 220, 120), (250, 100, 90), (120, 200, 250), (140, 230, 140)][(n + v) % 4]))
    return Sprite(stack(w, h, parts, seed=906 + v), f"lampki-{w}-{v}", rim=1, clean=False)


@lru_cache(None)
def szyld(txt, kolor=(170, 40, 40)):
    f = 34
    w = int(len(txt) * f * 0.7) + 60
    parts = [(rect(0, 0, w, 70), kolor, dict(edge=2)), (glyphs(txt, f, FONT_PL, PL_IDX, (w / 2, 36), "mm"), (250, 246, 236), dict(kind="gladki"))]
    return Sprite(stack(w, 70, parts, seed=907 + len(txt)), f"szyld-{txt}", rim=2, clean=False)


@lru_cache(None)
def worek_listow(v=0):
    w, h = 200, 220
    c = [(200, 190, 160), (180, 170, 140), (210, 200, 170)][v % 3]
    parts = [(ell(100, 140, 86, 76), c, dict(kind="gnieciony", edge=2)), (rect(80, 40, 120, 80), c)]
    for n in range(4):
        parts.append((rect(50 + n * 26, 20 + 10 * (n % 2), 80 + n * 26, 46 + 10 * (n % 2)), (244, 240, 230)))
    return Sprite(stack(w, h, parts, seed=908 + v), f"worek-listow-{v}", rim=2, clean=False)


@lru_cache(None)
def koperta(v=0):
    c = [(244, 240, 230), (230, 220, 250), (250, 230, 220)][v % 3]
    return Sprite(stack(80, 56, [(rect(0, 0, 80, 56), c, dict(edge=2)), (poly([(0, 0), (40, 30), (80, 0)]), _shade(c, 0.9)), (rect(60, 6, 74, 20), (190, 50, 46))], seed=910 + v),
                  f"koperta-{v}", rim=1, clean=False)


@lru_cache(None)
def cukierek(v=0):
    c = [(220, 60, 60), (60, 160, 90), (240, 200, 60)][v % 3]
    return Sprite(stack(70, 40, [(ell(35, 20, 18, 14), c, dict(edge=2)), (poly([(18, 20), (2, 6), (2, 34)]), c), (poly([(52, 20), (68, 6), (68, 34)]), c)], seed=912 + v),
                  f"cukierek-{v}", rim=1, clean=False)


@lru_cache(None)
def koziol_slomiany():
    """Olbrzymi kozioł ze słomy z czerwonymi wstążkami (Gävle)."""
    w, h = 900, 900
    c = (214, 180, 100)
    parts = [(poly([(150, 420), (650, 420), (700, 560), (100, 560)]), c, dict(kind="gnieciony", contrast=1.8, edge=3))]
    for x in (170, 300, 520, 640):
        parts.append((rect(x, 540, x + 60, 900), c, dict(kind="gnieciony", contrast=1.8, edge=2)))
    parts += [(_band((640, 440), (760, 240), 110), c), (ell(780, 200, 90, 70), c, dict(kind="gnieciony", edge=3)),
              (_luk(760, 140, 220, -110, -140, 40, 10), c, dict(edge=2)), (_luk(800, 140, 220, -90, -130, 40, 10), _shade(c, 0.9), dict(edge=2)),
              (_band((150, 440), (60, 360), 30), c)]
    for y in (460, 520):
        parts.append((rect(120, y, 690, y + 16), (190, 40, 40)))
    for x in (200, 330, 550, 670):
        parts.append((rect(x - 2, 600, x + 64, 616), (190, 40, 40)))
    parts.append((_band((700, 330), (740, 250), 20), (190, 40, 40)))
    return Sprite(stack(w, h, parts, seed=915), "koziol-slomiany", rim=2, clean=False)


@lru_cache(None)
def stalowy_szkielet():
    w, h = 900, 900
    parts = []
    for a, b in (((150, 420), (650, 420)), ((150, 560), (650, 560)), ((200, 560), (200, 900)), ((330, 560), (330, 900)), ((550, 560), (550, 900)),
                 ((670, 560), (670, 900)), ((640, 440), (760, 240)), ((150, 420), (150, 560)), ((650, 420), (650, 560))):
        parts.append((_band(a, b, 10), (60, 60, 64)))
    return Sprite(stack(w, h, parts, seed=916), "stalowy-szkielet", rim=1, clean=False)


@lru_cache(None)
def kamienica_szw(v=0):
    """Kamienice placu w Gävle (fasady w pastelach)."""
    w, h = 420, 520
    c = [(220, 190, 140), (200, 140, 110), (180, 190, 170), (230, 210, 170)][v % 4]
    parts = [(rect(20, 100, 400, 520), c, dict(edge=2, shade=0.16)), (poly([(10, 110), (210, 20 + 30 * (v % 2)), (410, 110)]), (110, 70, 60), dict(edge=2))]
    for row in range(3):
        for col in range(3):
            parts.append((rect(60 + col * 120, 160 + row * 110, 110 + col * 120, 230 + row * 110), (240, 210, 140) if (row + col + v) % 2 else (60, 70, 90)))
    return Sprite(stack(w, h, parts, seed=917 + v), f"kamienica-szw-{v}", rim=2, clean=False)


@lru_cache(None)
def wiaderko():
    return Sprite(stack(80, 90, [(poly([(6, 20), (74, 20), (64, 90), (16, 90)]), (180, 40, 40), dict(edge=2)), (lambda d, s: d.arc([6 * s, 0, 74 * s, 40 * s], 180, 360, fill=255, width=int(4 * s)), (60, 56, 54))],
                        seed=918), "wiaderko", rim=1, clean=False)


@lru_cache(None)
def laska():
    return Sprite(stack(40, 520, [(_band((20, 520), (20, 40), 10), (110, 80, 54)), (_luk(20, 42, 50, -90, -150, 10, 8), (110, 80, 54))], seed=919), "laska", rim=2, clean=False)


@lru_cache(None)
def kubek_glogi():
    """Kubek glögi z etykietą ALCOHOL-FREE (gag w puencie: „he's driving the sleigh”). Reżyser 3.12 (marker „nazwa” 6,17 s:
    „popraw napisy na etykiecie”): kubek szerszy, etykieta na cały brzuch kubka, litery dwa razy większe — czytelne w 720p."""
    w, h = 170, 170
    parts = [(rect(8, 16, 136, 170), (180, 50, 46), dict(edge=2)), (_band((136, 56), (160, 116), 14), (180, 50, 46)),
             (ell(72, 20, 64, 8), (110, 30, 40)),
             (rect(12, 40, 132, 162), (250, 248, 240), dict(edge=2)),
             (rect(12, 98, 132, 101), (170, 24, 24))]
    for dx, dy in ((-1, 0), (0, 0), (1, 0), (0, 1)):  # pogrubione litery: ziarno papieru nie zjada cienkich kresek
        parts.append((glyphs("ALCOHOL", 21, FONT_PL, PL_IDX, (72 + dx, 74 + dy), "mm"), (20, 16, 14), dict(kind="gladki")))
    for dx, dy in ((-1, 0), (0, 0), (1, 0)):
        parts.append((glyphs("FREE", 38, FONT_PL, PL_IDX, (72 + dx, 128 + dy), "mm"), (170, 24, 24), dict(kind="gladki")))
    return Sprite(stack(w, h, parts, seed=920), "kubek-glogi2", rim=2, clean=False)


# Gemini 3.12: gag nuutti_dzis bez tabliczki — po łyku dziecięcych glögi papierowe rogi zwijają się w ślimaki
LALKI["dziecko_koziol3_baran"] = dict(LALKI["dziecko_koziol3"], kapelusz="rogi_baran")


@lru_cache(None)
def kupa_sniegu(w=600, h=230, kolor=(240, 244, 250)):
    """Kupa śniegu zsunięta z dachu na kozły: garby z zaokrąglonymi bokami, jeden obrys (nie prostokątny pas ani kule;
    przegląd ujęcia „drzwi” 3.12)."""
    r = random.Random(357)
    garby = [(x, h * 0.44 + r.uniform(-16, 16)) for x in range(80, w - 70, 64)]
    parts = [(ell(w / 2, h, w / 2 - 6, h * 0.74), kolor, dict(kind="gladki", contrast=0.6, edge=2)),
             (_kolka(garby, 54), kolor, dict(kind="gladki", contrast=0.6, edge=2)),
             (ell(w / 2, h + 4, w / 2 - 26, h * 0.6), kolor, dict(kind="gladki", contrast=0.6)),
             (ell(w / 2, h - 6, w / 2 - 40, 24), _shade(kolor, 0.86))]
    return Sprite(stack(w, h, parts, seed=358), f"kupa-sniegu-{w}-{h}", rim=2, clean=False)


@lru_cache(None)
def wnetrze_drzwi(w=150, h=260):
    """Otwór drzwi chaty od zewnątrz, kiedy skrzydło jest otwarte do końca: ciepła sień w świetle ognia (belka, ława)
    — reżyser 3.12: „otwórz drzwi do końca”; ciemny prostokąt wyglądał jak zamknięte drzwi."""
    parts = [(rect(0, 0, w, h), (120, 70, 38))]
    for n in range(8):  # światło z izby jaśniejsze w głębi
        parts.append((rect(10 + 6 * n, 14 + 10 * n, w - 10 - 6 * n, h - 40 - 4 * n), _shade((236, 172, 92), 0.72 + 0.04 * n)))
    parts += [(rect(0, h - 44, w, h), (92, 58, 36)), (rect(0, 46, w, 58), (82, 54, 34)),  # podłoga sieni i belka
              (rect(18, h - 92, 96, h - 78), (70, 44, 28)), (rect(24, h - 78, 32, h - 44), (70, 44, 28)),
              (rect(82, h - 78, 90, h - 44), (70, 44, 28))]  # ława
    return Sprite(stack(w, h, parts, seed=359), f"wnetrze-drzwi-{w}-{h}", rim=0, clean=False)


@lru_cache(None)
def maska_kory():
    """Maska z kory brzozowej zdjęta z twarzy kozła (ten sam kształt co maska="kora" na lalce; 110 × 110, środek twarzy
    w (50, 50)) — reżyser 3.12: „złapał się za maskę i po chwili wyrzucił ją za siebie w lewo”."""
    r = random.Random(4417)
    parts = [(poly([(12, 6), (98, 4), (106, 42), (94, 88), (52, 102), (16, 88), (6, 44)]), KORA, dict(kind="gladki", contrast=0.9, edge=2))]
    for n in range(7):
        x0, y0 = r.uniform(16, 86), r.uniform(10, 90)
        parts.append((rect(x0, y0, x0 + r.uniform(8, 20), y0 + 3), KORA_C))
    parts += [(ell(37, 36, 9, 7), (24, 20, 18)), (ell(73, 34, 9, 7), (24, 20, 18)),
              (poly([(50, 76), (86, 72), (84, 78), (52, 81)]), (30, 24, 20))]
    return Sprite(stack(110, 110, parts, seed=4418), "maska-kory", rim=2, clean=False)


@lru_cache(None)
def biel():
    """Biała płaszczyzna na cały kadr (flesz magnezji; reżyser 3.12, foto: „mega flesz na ekranie”)."""
    return Sprite(Image.new("RGBA", (64, 36), (255, 255, 252, 255)), "biel", rim=0, clean=False)


@lru_cache(None)
def skarpeta_dzwonek(v=0):
    """Skarpeta z dzwoneczkiem na czubku (reżyser 3.12, „oboz”: „wyeksponuj te skarpetki, niech nimi machają i dzwięczą”)."""
    c = [(180, 40, 40), (60, 90, 140), (90, 120, 80)][v % 3]
    parts = [(poly([(10, 0), (40, 0), (40, 70), (66, 86), (60, 106), (20, 106), (10, 80)]), c, dict(edge=2)), (rect(6, 0, 44, 16), (240, 236, 226)),
             (ell(66, 108, 11, 11), GOLD, dict(edge=2)), (rect(58, 110, 74, 113), (120, 90, 30)), (ell(66, 117, 3, 3), (90, 66, 24))]
    return Sprite(stack(84, 124, parts, seed=860 + v), f"skarpeta-dzwonek-{v}", rim=2, clean=False)


@lru_cache(None)
def ucho_fjeld(k=1.0):  # noqa: F811 — Gemini 3.12: „wielkie oko/okrąg” — teraz ucho z profilu: wyższe niż szersze, obręcz w C
    """Korvatunturi: przed złożeniem (k < 0,5) zwykły fjeld; potem małżowina z profilu nad szerokim podnóżem — wyższa niż
    szersza, jasna obręcz w kształcie C otwarta ku twarzy (w lewo) z cieniem rowka pod nią, przeciwobręcz, nerkowata muszla
    z cieniem, kanał za skrawkiem, wcięcie i płatek."""
    w, h = 800, 760
    sn, cien, ciemny, obr = (216, 224, 238), (146, 158, 190), (84, 92, 120), (236, 240, 248)
    if k < 0.5:
        parts = [(poly([(0, 760), (150, 480), (360, 390), (560, 420), (760, 560), (800, 760)]), sn, dict(kind="gladki", contrast=0.6, edge=3))]
        for n in range(8):
            parts.append((_band((140 + n * 80, 760), (170 + n * 80, 680 - 20 * (n % 3)), 8), (110, 116, 134)))
        return Sprite(stack(w, h, parts, seed=884), f"ucho-fjeld6-{k}", rim=2, clean=False)
    a = clamp((k - 0.5) / 0.5)
    C = (470, 300)

    def wgl(pts, d):  # przesunięcie łamanej o d ku środkowi ucha
        out = []
        for x, y in pts:
            dx, dy = C[0] - x, C[1] - y
            n = math.hypot(dx, dy) or 1.0
            out.append((x + d * dx / n, y + d * dy / n))
        return out
    zarys = [(320, 170), (350, 96), (420, 40), (510, 20), (600, 40), (670, 100), (706, 190), (708, 290), (680, 380), (630, 450), (590, 500),
             (570, 560), (560, 620), (530, 670), (480, 684), (440, 660), (424, 610), (420, 560), (392, 528), (350, 500), (318, 440), (300, 340), (300, 250)]
    luk = zarys[1:12]  # obręcz od czubka do tyłu i w dół
    parts = [(poly([(60, 760), (240, 600), (640, 600), (790, 760)]), sn, dict(kind="gladki", edge=3)),
             (poly(zarys), sn, dict(kind="gladki", edge=3)),
             (poly(wgl(luk, 26) + wgl(luk, 62)[::-1]), cien, dict(kind="gladki"))]          # rowek pod obręczą
    s_ = 0.55 + 0.45 * a
    muszla = [(C[0] + (x - C[0]) * s_, 350 + (y - 350) * s_) for x, y in
              ((380, 330), (420, 270), (500, 262), (568, 300), (590, 370), (560, 440), (490, 476), (420, 466), (384, 420))]
    parts += [(poly([(560, 300), (600, 150), (630, 150), (596, 312)]), obr, dict(kind="gladki", edge=2)),   # przeciwobręcz
              (poly([(470, 160), (600, 150), (606, 176), (480, 190)]), obr, dict(kind="gladki", edge=2)),
              (poly(muszla), cien, dict(kind="gladki")),
              (ell(410, 396, 16, 20), ciemny),
              (poly([(330, 360), (372, 366), (390, 404), (368, 440), (334, 432)]), sn, dict(kind="gladki", edge=2)),   # skrawek przed kanałem
              (poly([(368, 470), (402, 470), (412, 500), (380, 512)]), cien, dict(kind="gladki"))]                       # wcięcie nad płatkiem
    for n in range(8):
        parts.append((_band((140 + n * 80, 760), (170 + n * 80, 690 - 20 * (n % 3)), 8), (110, 116, 134)))
    return Sprite(stack(w, h, parts, seed=884), f"ucho-fjeld6-{k}", rim=2, clean=False)


# ---- reżyser 4.12 (akt IV 0:07): „zrób szybkie wybieranie domu jak w grze, do zbudowania, w naszym stylu, tak dla śmiechu”
# — papierowy pasek wyboru budowli (igloo, zamek, wieżowiec, chata), ramka wyboru, niebieski plan chaty i chata w etapach

@lru_cache(None)
def karta_budowy(v=0):
    """Papierowa karta paska budowy 130 × 130 z ikoną: 0 igloo, 1 zamek, 2 wieżowiec, 3 chata z bali."""
    w = h = 130
    kremowy = (240, 232, 214)
    parts = [(rect(0, 0, w, h), kremowy, dict(edge=2, shade=0.12)), (rect(8, 8, w - 8, h - 8), (222, 230, 236), dict(kind="gladki"))]
    if v == 0:  # igloo z bloków śniegu i ciemnym wejściem
        parts += [(ell(65, 100, 50, 46), (250, 252, 255), dict(edge=2)), (rect(10, 100, 120, 122), (222, 230, 236), dict(kind="gladki"))]
        for y in (66, 84):
            parts.append((rect(24, y, 106, y + 2), (170, 190, 210)))
        parts += [(ell(65, 100, 15, 16), (60, 70, 90)), (rect(46, 100, 84, 122), (222, 230, 236), dict(kind="gladki")),
                  (rect(14, 100, 116, 104), (200, 214, 226))]
    elif v == 1:  # zamek z blankami
        sz = (150, 150, 160)
        parts += [(rect(28, 52, 102, 112), sz, dict(edge=2)), (rect(20, 30, 44, 112), sz, dict(edge=2)), (rect(86, 30, 110, 112), sz, dict(edge=2))]
        for x0 in (20, 32, 86, 98):
            parts.append((rect(x0, 22, x0 + 8, 32), sz))
        parts += [(ell(65, 96, 13, 14), (60, 50, 46)), (rect(52, 96, 78, 112), (60, 50, 46)), (poly([(30, 30), (32, 8), (44, 16)]), (190, 50, 46))]
    elif v == 2:  # wieżowiec z oknami
        parts += [(rect(42, 14, 88, 116), (110, 130, 150), dict(edge=2)), (rect(62, 4, 66, 14), (90, 90, 96))]
        for y in range(22, 108, 12):
            for x0 in (48, 60, 72):
                parts.append((rect(x0, y, x0 + 8, y + 6), (250, 214, 130)))
    else:  # chata z bali (ta, którą postawią cieśle)
        bale = (128, 92, 62)
        parts += [(rect(22, 64, 108, 112), bale, dict(edge=2))]
        for y in range(70, 112, 9):
            parts.append((rect(22, y, 108, y + 2), _shade(bale, 0.7)))
        parts += [(poly([(14, 66), (65, 26), (116, 66)]), (110, 64, 46), dict(edge=2)), (rect(72, 74, 96, 94), (246, 200, 110)),
                  (rect(36, 84, 56, 112), (70, 52, 40))]
    return Sprite(stack(w, h, parts, seed=990 + v), f"karta-budowy-{v}", rim=2, clean=False)


@lru_cache(None)
def ramka_wyboru():
    """Złota papierowa ramka wybranej karty (150 × 150)."""
    w = h = 150
    zl = (250, 204, 60)
    parts = [(rect(0, 0, w, 12), zl, dict(edge=2)), (rect(0, h - 12, w, h), zl, dict(edge=2)), (rect(0, 0, 12, h), zl, dict(edge=2)),
             (rect(w - 12, 0, w, h), zl, dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=995), "ramka-wyboru", rim=2, clean=False)


@lru_cache(None)
def chata_plan():
    """Niebieski plan chaty z bali (obrys J.chata(0) 900 × 560) w kratkę — duch budowli przed postawieniem."""
    w, h = 900, 560
    nb, kr = (120, 186, 246), (232, 244, 255)
    parts = [(rect(40, 170, 860, 560), nb, dict(kind="gladki", edge=3)), (poly([(0, 186), (450, 30), (900, 186)]), nb, dict(kind="gladki", edge=3))]
    for x in range(100, 860, 90):
        parts.append((rect(x, 170, x + 4, 560), kr))
    for y in range(230, 560, 70):
        parts.append((rect(40, y, 860, y + 4), kr))
    parts += [(rect(300, 300, 450, 560), kr, dict(kind="gladki")), (rect(306, 306, 444, 560), nb, dict(kind="gladki")),
              (rect(560, 270, 690, 380), kr, dict(kind="gladki")), (rect(566, 276, 684, 374), nb, dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=996), "chata-plan", rim=2, clean=False)


@lru_cache(None)
def chata_etap(e=1):
    """Chata z bali J.chata(0) w etapach budowy (ta sama geometria 900 × 560): 1 — dolne bale z drzwiami, 2 — całe ściany
    z oknem, bez dachu; etap 3 to już J.chata(0)."""
    w, h = 900, 560
    bale = (96, 74, 58)
    y0 = 365 if e == 1 else 170
    parts = [(rect(40, y0, 860, 560), bale, dict(edge=2, shade=0.2))]
    for y in range(180, 560, 30):
        if y >= y0:
            parts.append((rect(40, y, 860, y + 5), _shade(bale, 0.7)))
    for x in (40, 860):
        for y in range(180, 560, 30):
            if y >= y0:
                parts.append((ell(x, y + 14, 16, 12), _shade(bale, 1.1)))
    if e >= 2:
        parts += [(rect(560, 270, 690, 380), (246, 200, 110)), (rect(621, 270, 629, 380), (70, 54, 42)), (rect(560, 322, 690, 328), (70, 54, 42))]
    parts.append((rect(300, max(300, y0), 450, 560), (70, 52, 40), dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=380), f"chata-etap-{e}", rim=2, clean=False)


# =====================================================================================================================
# ---------- Warren Buffett (szkic B „Dom”, 8.12.2026): lalki i wycinki tego filmu — własne, bez arkuszy poprzednich ----------
# Księga świata: docs/filmy/warren-buffett/ujecia/ksiega.py. Wygląd Warrena: W1 chłopiec w kaszkiecie i krótkich spodenkach
# (1936–1946), W2 student w za dużym garniturze i okularach (1950), W3 garnitur i grube okulary (lata 50. i 60.), W4 siwiejące
# skronie i szeroki krawat (lata 70. i 80.), W5 białe włosy, krzaczaste brwi, duże okulary, sweter (2008–2026).
# =====================================================================================================================

BAZA.update(brwi=None, okulary_duze=False, sweter_v=None, szorty=False, podkolanowki=None, za_duzy=False, plakietka=None,
            mucha=None, szelki=None, kokarda=None, peleryna=None)
_kapelusz_wb0 = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — zielony daszek urzędnika giełdowego (1942)
    k, c = s["kapelusz"], s["kapelusz_kolor"]
    if k == "daszek":
        parts += [(poly([(108, 104), (198, 98), (200, 110), (110, 116)]), _shade(c, 0.7)),
                  (poly([(150, 100), (234, 90), (238, 104), (178, 116)]), c, dict(edge=2, kind="gladki"))]
    else:
        _kapelusz_wb0(s, parts)


_korpus_img_wb0 = _korpus_img
WB_NAKLADKI = ("brwi", "okulary_duze", "sweter_v", "szorty", "za_duzy", "plakietka", "mucha", "szelki", "kokarda", "peleryna")


def _korpus_img(s, seed_spec=None):  # noqa: F811 — sweter w serek, krzaczaste brwi, duże okulary, krótkie spodenki, za duży garnitur
    im = _korpus_img_wb0(s, seed_spec)
    if not any(s.get(x) for x in WB_NAKLADKI):
        return im
    k = s["szer"]
    w, h = im.size
    L = s["nogi"]
    X = lambda x: w / 2 + (x - 150) * k
    Y = lambda y: y + L if y >= BIODRO else y
    im = im.copy()
    if s["szorty"]:  # nogawki spodni kończą się nad kolanem: dół nogawek znika, zostają chude nogi w podkolanówkach
        a = np.asarray(im.getchannel("A")).copy()
        m = Image.new("L", (w, h), 0)
        ImageDraw.Draw(m).rectangle([X(76), Y(524), X(224), Y(648)], fill=255)
        a[np.asarray(m) > 0] = 0
        im.putalpha(Image.fromarray(a))
    parts = []
    if s["szorty"]:
        sk, sk2 = s["skora"], s["podkolanowki"] or (66, 62, 64)
        for x0, x1, x2, x3, kk in ((108, 140, 137, 112, 1.0), (162, 194, 190, 166, 0.9)):
            parts.append((poly([(X(x0), Y(516)), (X(x1), Y(516)), (X(x2), Y(652)), (X(x3), Y(652))]), _shade(sk, 0.95 * kk)))
            parts.append((poly([(X(x0 + 1), Y(572)), (X(x1 - 1), Y(572)), (X(x2), Y(652)), (X(x3), Y(652))]), _shade(sk2, kk), dict(edge=2)))
            parts.append((rect(X(x0 + 1), Y(572), X(x1 - 1), Y(581)), _shade(sk2, 0.72 * kk)))
        parts.append((rect(X(92), Y(506), X(208), Y(526)), _shade(s["dol"], 0.86), dict(edge=2)))  # mankiet spodenek
    if s["za_duzy"]:  # marynarka o dwa numery za duża: szersza w ramionach i dłuższa
        g = s["gora"]
        parts.append((poly([(X(78), 198), (X(222), 198), (X(234), 300), (X(238), 492), (X(62), 492), (X(68), 300)]), g, dict(edge=2, shade=0.12)))
        parts.append((poly([(X(126), 200), (X(176), 200), (X(151), 264)]), s["koszula"]))
        if s["krawat"]:
            parts.append((poly([(X(146), 210), (X(157), 210), (X(161), 286), (X(151), 298), (X(141), 286)]), s["krawat"]))
        kl = _shade(g, 0.82)
        parts += [(poly([(X(116), 200), (X(134), 200), (X(151), 272), (X(138), 306), (X(120), 252)]), kl),
                  (poly([(X(168), 200), (X(186), 200), (X(182), 252), (X(164), 306), (X(151), 272)]), kl)]
    if s["sweter_v"]:  # sweter w serek na koszuli z krawatem (Warren W5)
        c = s["sweter_v"]
        parts.append((poly([(X(90), 200), (X(210), 200), (X(218), 300), (X(222), 426), (X(78), 426), (X(82), 300)]), c,
                      dict(edge=2, kind="gnieciony", contrast=0.8)))
        parts.append((poly([(X(122), 200), (X(180), 200), (X(151), 276)]), s["koszula"]))
        parts += [(poly([(X(126), 200), (X(150), 212), (X(138), 226)]), _shade(s["koszula"], 0.92)),
                  (poly([(X(176), 200), (X(152), 212), (X(164), 226)]), _shade(s["koszula"], 0.86))]
        if s["krawat"]:
            parts.append((poly([(X(146), 212), (X(157), 212), (X(159), 264), (X(151), 276), (X(143), 264)]), s["krawat"]))
        parts.append((rect(X(78), 408, X(222), 426), _shade(c, 0.76)))  # ściągacz
    if s["peleryna"]:  # peleryna fryzjerska od szyi do kolan
        parts.append((poly([(X(124), 194), (X(180), 194), (X(240), Y(600)), (X(60), Y(600))]), s["peleryna"], dict(edge=2, kind="gladki", contrast=0.5)))
    if s["szelki"]:
        parts += [(_band((X(122), 204), (X(126), 404), 9), s["szelki"]), (_band((X(180), 204), (X(176), 404), 9), s["szelki"])]
    if s["plakietka"]:  # identyfikator maklera na piersi
        parts += [(rect(X(164), 232, X(196), 262), s["plakietka"], dict(kind="gladki", edge=1)), (rect(X(167), 250, X(193), 256), (246, 244, 238))]
    if s["mucha"]:
        m_ = s["mucha"]
        parts += [(poly([(X(151), 211), (X(132), 200), (X(132), 222)]), m_), (poly([(X(151), 211), (X(170), 200), (X(170), 222)]), m_),
                  (ell(X(151), 211, 6, 7), _shade(m_, 0.8))]
    if s["kokarda"]:
        parts += [(ell(X(178), 82, 15, 11), s["kokarda"], dict(edge=2)), (ell(X(204), 84, 15, 11), s["kokarda"], dict(edge=2)),
                  (ell(X(191), 83, 6, 7), _shade(s["kokarda"], 0.8))]
    if s["brwi"]:  # krzaczaste brwi nad okularami
        parts += [(poly([(X(124), 114), (X(129), 103), (X(146), 102), (X(153), 110), (X(146), 114), (X(131), 117)]), s["brwi"],
                   dict(kind="gnieciony", contrast=1.6, edge=1)),
                  (poly([(X(158), 110), (X(163), 99), (X(181), 99), (X(188), 107), (X(181), 111), (X(164), 113)]), _shade(s["brwi"], 0.94),
                   dict(kind="gnieciony", contrast=1.6, edge=1))]
    if parts:
        im.alpha_composite(stack(w, h, parts, seed=_ziarno_spec(s, seed_spec) % 991 + 5))
    d = ImageDraw.Draw(im)
    if s["okulary_duze"]:
        for cx in (137, 171):
            d.rounded_rectangle([X(cx - 17), 108, X(cx + 17), 138], radius=7, outline=(46, 36, 32, 245), width=4)
            d.rectangle([X(cx - 12), 112, X(cx - 6), 116], fill=(255, 255, 255, 90))
        d.line([(X(120), 118), (X(110), 124)], fill=(46, 36, 32, 235), width=3)
    if s["za_duzy"]:
        for yy in (330, 384, 438):
            d.ellipse([X(147), yy, X(155), yy + 8], fill=_shade(s["gora"], 0.55) + (230,))
    if s["peleryna"]:
        for x in range(96, 220, 22):
            d.line([(X(151 + (x - 151) * 0.3), 214), (X(x), Y(590))], fill=_shade(s["peleryna"], 0.8) + (140,), width=2)
    return im


_ramie_img_wb0 = _ramie_img


def _ramie_img(s):  # noqa: F811 — rękawy za dużej marynarki zachodzą na dłoń; rękawy koszuli podwinięte nad łokieć
    im = _ramie_img_wb0(s)
    if not s.get("za_duzy") and not s.get("podwiniete"):
        return im
    k = s["szer"]
    w, h = im.size
    X = lambda x: w / 2 + (x - 55) * k
    im = im.copy()
    if s.get("podwiniete"):  # gołe przedramię od łokcia (LOKIEC_V 120) do dłoni, wałek podwiniętego rękawa przy łokciu
        a = np.asarray(im.getchannel("A")).copy()
        a[124:212, :] = 0
        im.putalpha(Image.fromarray(a))
        rek = s["rekaw"] or s["koszula"]
        im.alpha_composite(stack(w, h, [(poly([(X(39), 118), (X(71), 118), (X(68), 216), (X(42), 216)]), s["skora"], dict(kind="gladki", contrast=0.6)),
                                         (poly([(X(31), 102), (X(79), 102), (X(78), 128), (X(32), 128)]), _shade(rek, 0.93), dict(edge=2))], seed=38))
    if not s.get("za_duzy"):
        return im
    im.alpha_composite(stack(w, h, [(poly([(X(34), 190), (X(76), 190), (X(79), 228), (X(31), 228)]), s["gora"], dict(edge=2))], seed=37))
    return im


WB_SIWE = (242, 240, 234)
LALKI.update({
    # Warren — ta sama faktura we wszystkich wariantach jednego wieku (pole „ziarno”)
    "wb_warren5": dict(fryzura="siwe", wlosy=WB_SIWE, siwe=True, brwi=(214, 208, 200), okulary_duze=True, stroj="koszula", gora=(132, 60, 52),
                       dol=(82, 80, 88), koszula=(238, 238, 232), krawat=(58, 70, 112), sweter_v=(132, 60, 52), rekaw=(132, 60, 52),
                       buty=(42, 32, 28), szer=1.06, ziarno="warren5"),
    "wb_warren1": dict(fryzura="krotkie", wlosy=(160, 116, 72), kapelusz="kaszkiet", kapelusz_kolor=(126, 116, 102), stroj="koszula",
                       gora=(238, 234, 222), dol=(112, 94, 76), koszula=(238, 234, 222), krawat=None, szelki=(126, 62, 48), szorty=True,
                       podkolanowki=(72, 66, 62), buty=(62, 42, 32), szer=0.86, nogi=-40, ziarno="warren1"),
    "wb_warren2": dict(fryzura="zaczesane", wlosy=(112, 82, 58), okulary=True, stroj="garnitur", gora=(98, 98, 108), dol=(98, 98, 108),
                       koszula=(242, 240, 232), krawat=(124, 42, 40), za_duzy=True, buty=(40, 30, 26), szer=0.92, ziarno="warren2"),
    # maklerzy na parkiecie 2008: kolorowe kurtki parkietu, identyfikatory
    "wb_makler1": dict(fryzura="krotkie", wlosy=(72, 52, 38), stroj="garnitur", gora=(52, 92, 162), dol=(58, 58, 68), koszula=(238, 238, 232),
                       krawat=(172, 42, 40), plakietka=(240, 210, 80), szer=1.02),
    "wb_makler2": dict(fryzura="lysy", wlosy=(124, 104, 84), wasy=True, stroj="garnitur", gora=(60, 122, 82), dol=(50, 50, 58),
                       krawat=(232, 200, 80), plakietka=(204, 60, 60), szer=1.14),
    "wb_makler3": dict(fryzura="zaczesane", wlosy=(42, 32, 28), okulary=True, stroj="koszula", gora=(204, 214, 232), dol=(50, 50, 62),
                       koszula=(204, 214, 232), krawat=(40, 62, 122), plakietka=(82, 160, 222), szer=0.96, nogi=10),
    "wb_makler4": dict(kobieta=True, fryzura="fala", wlosy=(164, 112, 62), stroj="garnitur", gora=(178, 60, 60), dol=(52, 52, 60),
                       kolnierzyk=(244, 242, 236), plakietka=(60, 122, 202), buty=(30, 26, 26), szer=0.96),
    "wb_makler5": dict(fryzura="krotkie", wlosy=(214, 182, 122), stroj="garnitur", gora=(232, 192, 72), dol=(60, 56, 52), koszula=(242, 242, 238),
                       krawat=(50, 50, 62), plakietka=(62, 122, 202), szer=0.98, nogi=-12),
    # Omaha 1936: dziadek w fartuchu sklepikarza, przechodzień w słomkowym kapeluszu
    "wb_dziadek": dict(fryzura="lysy", wlosy=(216, 212, 204), okulary=True, wasy=True, stroj="kamizelka", gora=(72, 68, 62), dol=(82, 78, 72),
                       koszula=(242, 238, 228), krawat=(62, 52, 52), fartuch=(246, 242, 230), buty=(52, 42, 34), szer=1.08),
    "wb_przechodzien": dict(kapelusz="slomkowy", kapelusz_kolor=(228, 202, 142), stroj="garnitur", gora=(204, 194, 164), dol=(204, 194, 164),
                            koszula=(242, 238, 228), krawat=(142, 52, 42), wasy=True, szer=1.0),
    # biuro maklerskie 1942: makler za ladą, urzędnik w zielonym daszku na drabince, siostra w ławie
    "wb_makler42": dict(fryzura="zaczesane", wlosy=(62, 50, 42), wasy=True, stroj="kamizelka", gora=(62, 58, 62), dol=(62, 58, 62),
                        koszula=(242, 238, 228), krawat=(92, 42, 42), szer=1.1),
    "wb_urzednik42": dict(fryzura="krotkie", wlosy=(184, 142, 92), kapelusz="daszek", kapelusz_kolor=(72, 144, 92), stroj="koszula",
                          gora=(238, 234, 224), dol=(72, 72, 78), koszula=(238, 234, 224), krawat=(62, 62, 92), szer=0.94, nogi=12),
    "wb_siostra": dict(kobieta=True, fryzura="loki", wlosy=(152, 102, 62), kokarda=(192, 62, 72), stroj="sukienka", gora=(92, 122, 162),
                       dol=(92, 122, 162), kolnierzyk=(246, 242, 232), wzor="kropki", wzor_kolor=(242, 238, 228), szer=0.86, nogi=-30),
    # Waszyngton 1943 i kuchnia 1944
    "wb_ojciec": dict(fryzura="zaczesane", wlosy=(82, 62, 46), kapelusz="fedora", kapelusz_kolor=(62, 58, 56), stroj="garnitur",
                      gora=(56, 58, 68), dol=(56, 58, 68), krawat=(112, 42, 42), szer=1.02),
    "wb_mama": dict(kobieta=True, fryzura="fala", wlosy=(122, 86, 56), stroj="sukienka", gora=(152, 72, 82), dol=(152, 72, 82),
                    kolnierzyk=(246, 242, 232), fartuch=(242, 238, 226), szer=0.98),
    # zakład fryzjerski 1946
    "wb_kolega": dict(fryzura="krotkie", wlosy=(212, 172, 112), kapelusz="kaszkiet", kapelusz_kolor=(62, 82, 112), stroj="koszula",
                      gora=(172, 72, 62), dol=(62, 66, 82), koszula=(172, 72, 62), krawat=None, szer=0.9, nogi=-24),
    "wb_fryzjer": dict(fryzura="zaczesane", wlosy=(42, 36, 32), wasy=True, stroj="koszula", gora=(246, 246, 242), dol=(62, 62, 68),
                       koszula=(246, 246, 242), krawat=None, mucha=(42, 42, 62), fartuch=(252, 252, 250), szer=1.06),
    "wb_klient": dict(fryzura="krotkie", wlosy=(92, 72, 52), stroj="koszula", gora=(242, 242, 238), dol=(72, 72, 78), koszula=(242, 242, 238),
                      krawat=None, peleryna=(246, 246, 250), szer=1.1),
    # Chicago i Columbia 1950
    "wb_rekruter": dict(fryzura="siwe", wlosy=(202, 198, 192), siwe=True, okulary=True, wasy=True, stroj="garnitur", gora=(72, 60, 56),
                        dol=(72, 60, 56), krawat=None, mucha=(112, 32, 42), szer=1.04),
    "wb_graham": dict(fryzura="zaczesane", wlosy=(172, 166, 158), stroj="garnitur", gora=(46, 50, 64), dol=(46, 50, 64), koszula=(242, 240, 234),
                      krawat=(42, 72, 122), szer=1.0, ziarno="graham"),
    "wb_student1": dict(fryzura="krotkie", wlosy=(62, 46, 36), stroj="garnitur", gora=(112, 98, 82), dol=(82, 76, 72), krawat=(62, 92, 62), szer=0.96),
    "wb_student2": dict(fryzura="zaczesane", wlosy=(222, 192, 132), okulary=True, stroj="kamizelka", gora=(72, 82, 102), dol=(62, 62, 72),
                        koszula=(242, 238, 228), krawat=(152, 42, 42), szer=0.92),
    "wb_student3": dict(fryzura="krotkie", wlosy=(32, 28, 26), stroj="garnitur", gora=(52, 62, 52), dol=(52, 62, 52), krawat=(142, 112, 52),
                        szer=1.04, nogi=8),
})


# ---------- wspólne drobiazgi tego filmu ----------

def _okna_siatka(parts, x0, y0, kol, rzedy, dx, dy, ow, oh, rama, szyba, swiatlo=None, r=None):
    """Siatka okien: rama i szyba; swiatlo — barwa okien zapalonych (losowo co drugie, ziarno r)."""
    for j in range(rzedy):
        for i in range(kol):
            x, y = x0 + i * dx, y0 + j * dy
            parts.append((rect(x - 4, y - 4, x + ow + 4, y + oh + 4), rama))
            zap = swiatlo is not None and (r is None or r.random() < 0.55)
            parts.append((rect(x, y, x + ow, y + oh), swiatlo if zap else szyba))


@lru_cache(None)
def niebo_wb(pora="dzien"):
    """Niebo tego filmu (2200 × 1000): pionowy przejaw barwy z kartonu, z ziarnem; pora: dzien, noc, swit, ranek, upal."""
    gora, dol = {"dzien": ((118, 168, 214), (214, 226, 232)), "noc": ((18, 22, 48), (60, 62, 100)), "swit": ((92, 112, 168), (246, 188, 150)),
                 "ranek": ((150, 190, 226), (250, 226, 188)), "upal": ((120, 170, 210), (246, 230, 180)),
                 "zima": ((138, 154, 178), (212, 218, 228)), "zmrok": ((40, 48, 82), (128, 116, 140)),
                 "jesien": ((120, 116, 136), (236, 196, 146))}[pora]
    w, h = 2200, 1000
    im = Image.new("RGBA", (w, h))
    a = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(gora)[None, None, :] * (1 - a) + np.array(dol)[None, None, :] * a) * np.ones((1, w, 1))
    im = Image.fromarray(np.dstack([arr, np.full((h, w), 255)]).astype(np.uint8), "RGBA")
    ziarno = stack(w, h, [(rect(0, 0, w, h), (128, 128, 128), dict(kind="gnieciony", contrast=0.5, edge=0))], seed=701)
    im = Image.blend(im, ziarno, 0.12)
    return Sprite(im, f"niebo-wb-{pora}", rim=0, clean=False, pad=0)


@lru_cache(None)
def chmura_wb(v=0):
    """Chmura z kartonu na nitce: kłąb z kółek z obwódką (trzy kształty)."""
    r = random.Random(710 + v)
    w, h = 520, 220
    pts = [(80 + i * 72 + r.uniform(-10, 10), 140 - r.uniform(0, 60) * math.sin(math.pi * (i + 0.5) / 6)) for i in range(6)]
    parts = [(_kolka(pts, 64 + 6 * (v % 2)), (246, 244, 240), dict(edge=3, kind="gladki", contrast=0.6)),
             (rect(40, 150, 480, 200), (246, 244, 240), dict(edge=3, kind="gladki", contrast=0.6))]
    return Sprite(stack(w, h, parts, seed=711 + v), f"chmura-wb-{v}", rim=2, clean=False)


@lru_cache(None)
def slonce_wb():
    """Papierowe słońce z promieniami na nitce."""
    w = h = 300
    pr_ = [(150 + 140 * math.cos(math.radians(a + d)), 150 + 140 * math.sin(math.radians(a + d))) for a in range(0, 360, 30) for d in (-7, 7)]
    promienie = [(poly([(150, 150), pr_[2 * i], pr_[2 * i + 1]]), (250, 196, 80)) for i in range(12)]
    parts = promienie + [(ell(150, 150, 84, 84), (252, 214, 96), dict(edge=3, kind="gladki")), (ell(150, 150, 60, 60), (254, 232, 140))]
    return Sprite(stack(w, h, parts, seed=715), "slonce-wb", rim=2, clean=False)


@lru_cache(None)
def banknot(v=0, nominal="100"):
    """Banknot dolarowy bez portretu i napisów urzędowych: zieleń, owal, cyfra nominału w rogach (akt II: „1” u Grahama)."""
    w, h = 200, 86
    c = [(150, 176, 140), (160, 184, 150), (140, 168, 132)][v % 3]
    rozm = 16 if len(nominal) > 1 else 24
    parts = [(rect(2, 2, w - 2, h - 2), c, dict(kind="gladki", edge=2)), (rect(10, 10, w - 10, h - 10), _shade(c, 0.82)),
             (rect(14, 14, w - 14, h - 14), c), (ell(100, 43, 30, 26), _shade(c, 0.7)), _tekst("$", 34, (100, 44), (232, 240, 226)),
             _tekst(nominal, rozm, (30, 22 + (rozm - 16) // 3), _shade(c, 0.5)), _tekst(nominal, rozm, (170, 66 - (rozm - 16) // 3), _shade(c, 0.5))]
    return Sprite(stack(w, h, parts, seed=720 + v), f"banknot-{v}" if nominal == "100" else f"banknot-{v}-{nominal}", rim=2, clean=False)


@lru_cache(None)
def kartka_wb(v=0):
    """Kartka zlecenia z parkietu (fruwa)."""
    w, h = 90, 60
    kol = [(246, 244, 236), (250, 236, 170), (236, 210, 216)][v % 3]
    parts = [(rect(2, 2, w - 2, h - 2), kol, dict(kind="gladki", edge=2))] + [(rect(10, 12 + 10 * i, w - 14 - 12 * (i % 2), 15 + 10 * i), (90, 90, 110)) for i in range(4)]
    return Sprite(stack(w, h, parts, seed=724 + v), f"kartka-wb-{v}", rim=2, clean=False)


def tabliczka(txt, size=60, kolor=(240, 228, 198), farba=(48, 30, 24), ramka=None):
    """Tabliczka z napisem w kadrze (SELL!, $31,500, 99%, WHY?): gruby karton, opcjonalna barwna ramka."""
    return _tabliczka(txt, size, kolor, farba, ramka)


@lru_cache(None)
def _tabliczka(txt, size, kolor, farba, ramka):
    f = ImageFont.truetype(FONT_PL, size * 2, index=PL_IDX)
    tw = int(f.getlength(txt) / 2)
    w, h = tw + 70, size + 50
    parts = [(rect(3, 3, w - 3, h - 3), ramka or kolor, dict(kind="gladki", edge=4, contrast=1.2))]
    if ramka:
        parts.append((rect(12, 12, w - 12, h - 12), kolor, dict(kind="gladki")))
    parts.append((glyphs(txt, size, FONT_PL, PL_IDX, (w / 2, h / 2 + 2), "mm"), farba, dict(kind="gladki", rough=0.5)))
    return Sprite(stack(w, h, parts, seed=len(txt) + 7), f"tabliczka-{txt}", rim=2, clean=False)


@lru_cache(None)
def tabliczka_palik(txt="$31,500"):
    """Tabliczka na paliku wbita w trawnik (jak ogłoszenie sprzedaży domu): biała z czerwoną ramką."""
    sz = 54
    f = ImageFont.truetype(FONT_PL, sz * 2, index=PL_IDX)
    tw = int(f.getlength(txt) / 2)
    w, h = max(260, tw + 70), 300
    parts = [(rect(w / 2 - 7, 100, w / 2 + 7, h), (120, 92, 64), dict(edge=2)), (rect(4, 4, w - 4, 128), (190, 44, 40), dict(kind="gladki", edge=3)),
             (rect(14, 14, w - 14, 118), (246, 242, 234), dict(kind="gladki")), (glyphs(txt, sz, FONT_PL, PL_IDX, (w / 2, 66), "mm"), (40, 30, 26))]
    return Sprite(stack(w, h, parts, seed=730), f"palik-{txt}", rim=2, clean=False)


# ---------- parkiet giełdy, jesień 2008 ----------

@lru_cache(None)
def parkiet_sala():
    """Ściana sali parkietu (2200 × 820): wysokie okna z łukiem, pilastry, galeria z balustradą, ciemna boazeria."""
    w, h = 2200, 820
    sc = (96, 102, 96)
    parts = [(rect(0, 0, w, h), sc, dict(edge=0, shade=0.12, contrast=0.6))]
    for i in range(5):
        x = 160 + i * 470
        parts += [(rect(x - 20, 40, x + 180, 330), (60, 66, 62)), (rect(x, 70, x + 160, 330), (186, 204, 214)),
                  (ell(x + 80, 76, 80, 50), (186, 204, 214)), (rect(x + 76, 40, x + 84, 330), (60, 66, 62)), (rect(x, 190, x + 160, 196), (60, 66, 62))]
    for i in range(6):
        x = 50 + i * 470
        parts.append((rect(x, 0, x + 60, h), _shade(sc, 1.12), dict(edge=2)))
    parts += [(rect(0, 360, w, 382), (176, 150, 96), dict(edge=2)), (rect(0, 382, w, 470), (70, 52, 40))]
    for x in range(0, w, 40):
        parts.append((rect(x, 382, x + 10, 470), (176, 150, 96)))
    parts.append((rect(0, 600, w, h), (84, 60, 44), dict(edge=2, shade=0.1)))
    return Sprite(stack_d(w, h, parts, seed=740), "parkiet-sala", rim=0, clean=False, pad=0)


TABLICE_KURSY = [[("BNK", "41.20", -1), ("INS", "18.75", -1), ("MTG", "3.10", -1), ("AUTO", "9.42", -1)],
                 [("STL", "22.05", -1), ("OIL", "61.90", -1), ("TEL", "27.33", -1), ("RET", "12.66", 1)],
                 [("FIN", "7.88", -1), ("HSG", "1.95", -1), ("TECH", "35.40", -1), ("FOOD", "44.10", 1)]]


@lru_cache(None)
def tablica_kursow(v=0):
    """Elektroniczna tablica kursów nad parkietem (720 × 230): czarny panel, bursztynowe skróty i kursy, trójkąty w dół."""
    w, h = 720, 230
    parts = [(rect(0, 0, w, h), (40, 42, 44), dict(edge=3)), (rect(10, 10, w - 10, h - 10), (16, 16, 18), dict(kind="gladki"))]
    for j, (sym, cena, kier) in enumerate(TABLICE_KURSY[v % 3]):
        x, y = 30 + (j % 2) * 350, 38 + (j // 2) * 98
        kol = (200, 60, 50) if kier < 0 else (80, 190, 110)
        parts += [_tekst(sym, 40, (x, y + 22), (250, 196, 80), "lm"), _tekst(cena, 40, (x + 140, y + 22), (250, 196, 80), "lm")]
        tri = [(x + 290, y + 10), (x + 322, y + 10), (x + 306, y + 36)] if kier < 0 else [(x + 290, y + 36), (x + 322, y + 36), (x + 306, y + 10)]
        parts.append((poly(tri), kol, dict(kind="gladki")))
    return Sprite(stack(w, h, parts, seed=742 + v), f"tablica-kursow-{v}", rim=2, clean=False)


@lru_cache(None)
def fasada_banku(pekla=False):
    """Fasada banku w głębi parkietu (760 × 660): tympanon, belkowanie z napisem BANK, cztery kolumny, schody; pekla —
    rysy na kolumnach i belkowaniu."""
    w, h = 760, 660
    k = (226, 220, 204)
    parts = [(poly([(40, 150), (380, 20), (720, 150)]), k, dict(edge=3)), (poly([(90, 140), (380, 46), (670, 140)]), _shade(k, 0.9)),
             (rect(30, 150, 730, 230), k, dict(edge=3)), _tekst("BANK", 54, (380, 192), (70, 64, 60)),
             (rect(70, 230, 690, 250), _shade(k, 0.88)), (rect(60, 590, 700, 620), _shade(k, 0.94), dict(edge=2)),
             (rect(30, 620, 730, 660), _shade(k, 0.86), dict(edge=2)), (rect(110, 250, 650, 590), (92, 84, 76))]
    for i in range(4):
        x = 110 + i * 170
        parts += [(rect(x, 250, x + 70, 590), k, dict(edge=2)), (rect(x - 10, 250, x + 80, 268), _shade(k, 0.9)),
                  (rect(x - 10, 572, x + 80, 590), _shade(k, 0.9))]
        for j in range(3):
            parts.append((rect(x + 12 + j * 20, 272, x + 16 + j * 20, 570), _shade(k, 0.84)))
    def det(d, im):
        if pekla:
            r = random.Random(743)
            for i in range(4):
                x = 110 + i * 170 + 35
                pts = [(x + r.uniform(-20, 20), 260 + j * 40) for j in range(9)]
                d.line(pts, fill=(40, 34, 30, 255), width=5)
            d.line([(200, 160), (240, 190), (230, 226), (300, 246)], fill=(40, 34, 30, 255), width=6)
            d.line([(520, 156), (500, 200), (560, 236)], fill=(40, 34, 30, 255), width=6)
    return Sprite(stack_d(w, h, parts, seed=744, detale=det), f"fasada-banku-{pekla}", rim=2, clean=False)


@lru_cache(None)
def stanowisko():
    """Stanowisko handlu na parkiecie (400 × 460): obła lada na nodze, nad nią monitory na wysięgniku."""
    w, h = 400, 460
    parts = [(rect(196, 60, 206, 200), (60, 60, 64)), (rect(40, 40, 360, 64), (70, 70, 76), dict(edge=2))]
    for i in range(3):
        x = 56 + i * 104
        parts += [(rect(x, 70, x + 92, 140), (30, 32, 36), dict(edge=2)), (rect(x + 6, 76, x + 86, 134), (40, 80, 70))]
        for j in range(3):
            parts.append((rect(x + 12, 84 + j * 16, x + 50 + 20 * (j % 2), 88 + j * 16), (120, 230, 160)))
    parts += [(poly([(20, 250), (380, 250), (360, 300), (40, 300)]), (150, 120, 90), dict(edge=2)), (rect(60, 300, 340, 460), (120, 94, 70), dict(edge=2)),
              (rect(60, 300, 340, 316), (176, 150, 96))]
    return Sprite(stack(w, h, parts, seed=746), "stanowisko", rim=2, clean=False)


@lru_cache(None)
def wozek_sklepowy():
    """Czerwony wózek sklepowy (380 × 300): kosz z drucianej siatki, rączka po lewej, cztery kółka."""
    w, h = 380, 300
    c = (196, 44, 40)
    parts = [(poly([(60, 40), (370, 40), (330, 200), (90, 200)]), _shade(c, 0.35), dict(kind="gladki")),
             (_band((10, 30), (64, 40), 12), c), (rect(0, 22, 22, 42), (40, 36, 36)),
             (_band((90, 200), (80, 260), 8), c), (_band((330, 200), (330, 260), 8), c), (_band((84, 252), (334, 252), 8), c)]
    for x in range(60, 371, 31):
        parts.append((_band((x, 40), (90 + (x - 60) * 240 / 310, 200), 5), c))
    for y in range(40, 201, 32):
        x0 = 60 + (y - 40) * 30 / 160
        x1 = 370 - (y - 40) * 40 / 160
        parts.append((_band((x0, y), (x1, y), 5), c))
    parts += [(ell(96, 276, 20, 20), (36, 32, 32)), (ell(320, 276, 20, 20), (36, 32, 32)), (ell(96, 276, 7, 7), (180, 176, 170)),
              (ell(320, 276, 7, 7), (180, 176, 170))]
    return Sprite(stack(w, h, parts, seed=748), "wozek-sklepowy", rim=2, clean=False, crop=False)


WOZEK_RACZKA = (12, 32)  # punkt arkusza wózka, za który trzyma dłoń
WOZEK_KOSZ = (215, 40)  # środek górnej krawędzi kosza (tam wpadają wieżowce)


@lru_cache(None)
def wiezowiec(v=0):
    """Wieżowiec banku jak zabawka (180 × 560): v0 szklany z koroną, v1 kamienny art déco z iglicą."""
    w, h = 180, 560
    if v % 2 == 0:
        c = (110, 150, 180)
        parts = [(rect(20, 90, 160, 560), c, dict(edge=2)), (poly([(20, 90), (90, 20), (160, 90)]), _shade(c, 0.8), dict(edge=2))]
        _okna_siatka(parts, 32, 110, 4, 13, 32, 34, 20, 22, _shade(c, 0.7), (180, 210, 226))
    else:
        c = (204, 192, 170)
        parts = [(rect(14, 200, 166, 560), c, dict(edge=2)), (rect(36, 110, 144, 200), c, dict(edge=2)), (rect(60, 50, 120, 110), c, dict(edge=2)),
                 (poly([(80, 50), (90, 0), (100, 50)]), (160, 150, 130))]
        _okna_siatka(parts, 26, 220, 5, 10, 28, 33, 14, 22, _shade(c, 0.8), (90, 96, 110))
    return Sprite(stack(w, h, parts, seed=750 + v), f"wiezowiec-{v}", rim=2, clean=False, crop=False)


# ---------- Omaha nocą i rano, 2008: rezydencje, skromny dom, stary sedan, limuzyny ----------

REZ_OKNA = {0: [(170, 300), (330, 300), (570, 300), (730, 300), (170, 440), (730, 440)],
            1: [(160, 250), (330, 330), (520, 330), (700, 250), (330, 450), (520, 450)],
            2: [(200, 330), (420, 330), (640, 330), (300, 460), (560, 460)]}


@lru_cache(None)
def rezydencja(v=0):
    """Rezydencja sąsiadów (900 × 620): v0 biała z kolumnadą, v1 kamienny pałacyk z wieżyczkami, v2 nowoczesna z przeszkleniem.
    Okna — REZ_OKNA (zapalane w scenie)."""
    w, h = 900, 620
    if v == 0:
        c = (236, 232, 222)
        parts = [(rect(60, 220, 840, 620), c, dict(edge=2, shade=0.1)), (poly([(30, 230), (450, 90), (870, 230)]), (72, 70, 76), dict(edge=2)),
                 (poly([(300, 230), (450, 150), (600, 230)]), c, dict(edge=2))]
        for x in (310, 390, 470, 550):
            parts.append((rect(x, 230, x + 34, 600), _shade(c, 1.02), dict(edge=2)))
        parts.append((rect(420, 470, 480, 600), (90, 64, 50)))
    elif v == 1:
        c = (186, 170, 146)
        parts = [(rect(100, 200, 800, 620), c, dict(edge=2, shade=0.12)), (poly([(80, 210), (450, 70), (820, 210)]), (82, 92, 108), dict(edge=2))]
        for x in (60, 760):
            parts += [(rect(x, 140, x + 90, 620), c, dict(edge=2)), (poly([(x - 10, 150), (x + 45, 40), (x + 100, 150)]), (82, 92, 108), dict(edge=2))]
        parts.append((poly([(410, 620), (410, 500), (450, 470), (490, 500), (490, 620)]), (90, 64, 50)))
    else:
        c = (232, 234, 236)
        parts = [(rect(80, 260, 820, 620), c, dict(edge=2)), (rect(40, 240, 860, 270), (60, 60, 64), dict(edge=2)),
                 (rect(300, 140, 820, 250), c, dict(edge=2)), (rect(280, 124, 840, 146), (60, 60, 64), dict(edge=2))]
    r = random.Random(760 + v)
    for x, y in REZ_OKNA[v]:
        parts += [(rect(x - 38, y - 46, x + 38, y + 46), (60, 56, 56)), (rect(x - 32, y - 40, x + 32, y + 40), (250, 214, 132))]
    if v == 2:
        parts.append((rect(120, 500, 300, 600), (250, 214, 132)))
    return Sprite(stack_d(w, h, parts, seed=761 + v), f"rezydencja-{v}", rim=2, clean=False, crop=False)


# Okno, w którym stoi Warren (x0, y0, x1, y1 w arkuszu domu): trzecie okno piętra. Reżyser 11.12.2026 (b_koniec): „nie może
# być coś takiego, że nachodzi okno na okno” — dawne (500, 250, 620, 350) wisiało między piętrami i zachodziło do połowy na
# to okno; teraz jest nim (Wytyczne 1.29: elementy arkusza nie nachodzą na siebie).
DOM_WB_OKNO = (440, 200, 540, 300)
DOM_WB_OKNA = ((140, 200, 240, 300), (290, 200, 390, 300), DOM_WB_OKNO, (140, 380, 240, 480), (640, 330, 720, 470))  # wszystkie okna
DOM_WB_DRZWI = (330, 360, 410, 520)


@lru_cache(None)
def _dom_wb_arkusz(noc):
    """Arkusz domu dom_wb bez wycięć (760 × 560) i jego kawałki: (obraz, parts, indeks ramy okna DOM_WB_OKNO w parts)."""
    w, h = 760, 560
    c = (214, 204, 186)
    szyba = (250, 214, 132) if noc else (176, 196, 206)
    parts = [(rect(80, 150, 620, 520), c, dict(edge=2, shade=0.12)), (poly([(40, 160), (190, 40), (510, 40), (660, 160)]), (84, 74, 70), dict(edge=2)),
             (rect(470, 0, 520, 80), (150, 96, 76), dict(edge=2)), (rect(620, 290, 740, 520), _shade(c, 0.95), dict(edge=2)),
             (poly([(610, 300), (680, 250), (750, 300)]), (84, 74, 70), dict(edge=2)), (rect(80, 510, 740, 532), _shade(c, 0.8))]
    i_okno = 0
    for x0, y0, x1, y1 in DOM_WB_OKNA:
        if (x0, y0, x1, y1) == DOM_WB_OKNO:
            i_okno = len(parts)  # kawałki tego okna: rama, szyba, słupek, poprzeczka
        parts += [(rect(x0 - 8, y0 - 8, x1 + 8, y1 + 8), (244, 242, 236)), (rect(x0, y0, x1, y1), szyba),
                  (rect((x0 + x1) / 2 - 3, y0, (x0 + x1) / 2 + 3, y1), (244, 242, 236)), (rect(x0, (y0 + y1) / 2 - 3, x1, (y0 + y1) / 2 + 3), (244, 242, 236))]
    x0, y0, x1, y1 = DOM_WB_DRZWI
    parts += [(rect(x0 - 10, y0 - 10, x1 + 10, y1), (244, 242, 236)), (rect(x0, y0, x1, y1), (92, 60, 48), dict(edge=2)), (ell(x1 - 14, 440, 5, 5), GOLD),
              (rect(x1 + 16, y0 + 10, x1 + 32, y0 + 34), (250, 220, 150) if noc else (200, 190, 170)), (rect(300, 520, 440, 540), (180, 176, 170))]
    return stack_d(w, h, parts, seed=770 + noc), parts, i_okno


DOM_WB_LATA = 24  # okno_dom_wb: łata ściany wokół okna DOM_WB_OKNO (px arkusza); otwór w dom_wb jest o połowę mniejszy


@lru_cache(None)
def dom_wb(noc=False, otwor=False):
    """Skromny dom w Omaha (760 × 560): jasny tynk, ciemny dach czterospadowy, komin, oszklony ganek po prawej, białe okna,
    drzwi z lampką. Okno DOM_WB_OKNO, drzwi DOM_WB_DRZWI.
    otwor — okno DOM_WB_OKNO z ramą wycięte prostokątem; ramę z krzyżem kładzie na nim okno_dom_wb (ta sama kotwica, ten sam
    plan, z=1), za szybkami wnętrze i lalka."""
    im, _, _ = _dom_wb_arkusz(noc)
    if otwor:
        im = im.copy()
        a = np.asarray(im.getchannel("A")).copy()
        x0, y0, x1, y1 = DOM_WB_OKNO
        m = DOM_WB_LATA // 2
        a[y0 - m:y1 + m, x0 - m:x1 + m] = 0
        im.putalpha(Image.fromarray(a))
    return Sprite(im, f"dom-wb-{noc}-{otwor}", rim=2, clean=False, crop=False)


@lru_cache(None)
def okno_dom_wb(noc=False):
    """Okno DOM_WB_OKNO z ramą i krzyżem do domu z otworem (dom_wb otwor=True): łata ściany ±DOM_WB_LATA wokół okna, ten sam
    papier co arkusz, z wyciętymi tylko czterema szybkami — rama i krzyż wyglądają jak w oknach obok. Kłaść tą samą kotwicą co
    dom, na P_DOM z z=1, z tym samym tint, bez cienia.
    Reżyser 11.12.2026 (b_dom): „ono ma być tak jak te ramy obok […], a nie, że ona jest też podświetlona i ma inny kolor” —
    krzyż był osobnym wycinkiem na wierzchu, bez nocnego przyciemnienia, a brzeg otworu miał jasny rąbek (_bez_rabka)."""
    im, parts, i = _dom_wb_arkusz(noc)
    w, h = im.size

    def maska(j):  # kształt j-tego kawałka arkusza (ten sam los co w stack: seed + j·7)
        a_ = np.asarray(piece(w, h, parts[j][0], parts[j][1], seed=770 + noc + j * 7).getchannel("A")).astype(np.float32) / 255
        return np.clip((a_ - 0.35) / 0.3, 0, 1)

    szybki = maska(i + 1) * (1 - np.maximum(maska(i + 2), maska(i + 3)))  # szyba bez krzyża ramy
    x0, y0, x1, y1 = DOM_WB_OKNO
    m = DOM_WB_LATA
    lata = np.zeros((h, w), np.float32)
    lata[y0 - m:y1 + m, x0 - m:x1 + m] = 1
    a = np.asarray(im.getchannel("A")).astype(np.float32) * lata * (1 - szybki)
    im = im.copy()
    im.putalpha(Image.fromarray(a.astype(np.uint8)))
    return _bez_rabka(Sprite(im, f"okno-dom-wb-{noc}", rim=0, clean=False, crop=False))


def _bez_rabka(spr):
    """Mipmapy wycinka w trybie RGBa (alfa wymnożona). Sprite trzyma alfę wymnożoną w obrazie RGBA, a Pillow przy skalowaniu
    RGBA mnoży kolor przez alfę drugi raz — półprzezroczysty brzeg dostaje pełny kolor i świeci jasnym rąbkiem. W trybie RGBa
    Pillow skaluje wprost. Tylko dla wycinków kładzionych bez cienia (cień silnika czyta kanał „A”)."""
    m = Image.frombytes("RGBa", spr.mips[0].size, spr.mips[0].tobytes())
    spr.mips = [m]
    while min(spr.mips[-1].size) > 40:
        spr.mips.append(spr.mips[-1].reduce(2))
    return spr


@lru_cache(None)
def szyba_dom_wb(noc=False):
    """Szyba okna DOM_WB_OKNO (arkusz domu 760 × 560): półprzezroczyste szkło z odblaskiem w czterech szybkach. Bez krzyża
    i bez jasnej krawędzi — krzyż ramy jest częścią ściany dom_wb, jak w oknach obok (reżyser 11.12.2026)."""
    w, h = 760, 560
    x0, y0, x1, y1 = DOM_WB_OKNO
    parts = [(rect(x0, y0, x1, y1), (250, 214, 132) if noc else (190, 210, 220), dict(kind="gladki", edge=0)),
             (_band((x0 + 14, y1 - 10), (x0 + 44, y0 + 10), 8), (250, 252, 252))]
    szklo = stack(w, h, parts, seed=773)
    a = np.asarray(szklo.getchannel("A")).astype(np.float32) * 0.22
    mx, my = round((x0 + x1) / 2), round((y0 + y1) / 2)
    a[:, mx - 6:mx + 6] = 0  # szkło nie wchodzi na krzyż ramy (ten ma ±3 px i postrzępiony brzeg)
    a[my - 6:my + 6, :] = 0
    szklo.putalpha(Image.fromarray(a.astype(np.uint8)))
    return _bez_rabka(Sprite(szklo, f"szyba-dom-{noc}", rim=0, clean=False, crop=False))


@lru_cache(None)
def drzwi_dom_wb():
    """Skrzydło drzwi domu (80 × 160, wymiar DOM_WB_DRZWI) z klamką — otwiera się na zawiasie po lewej."""
    x0, y0, x1, y1 = DOM_WB_DRZWI
    w, h = x1 - x0, y1 - y0
    parts = [(rect(0, 0, w, h), (92, 60, 48), dict(edge=2)), (rect(10, 12, w - 10, 70), (104, 70, 56)), (rect(10, 84, w - 10, h - 12), (104, 70, 56)),
             (ell(w - 14, 80, 5, 5), GOLD)]
    return Sprite(stack(w, h, parts, seed=775), "drzwi-dom-wb", rim=2, clean=False, crop=False)


@lru_cache(None)
def wnetrze_dom_wb(noc=False):
    """Wnętrze za oknem i drzwiami domu (300 × 240): ściana z obrazkiem i lampą; nocą ciemniejsze."""
    w, h = 300, 240
    c = (150, 120, 96) if noc else (214, 190, 150)
    parts = [(rect(0, 0, w, h), c, dict(edge=0, shade=0.2)), (rect(60, 40, 130, 100), (120, 96, 70)), (rect(66, 46, 124, 94), (176, 196, 170)),
             (rect(210, 60, 218, 200), (90, 70, 56)), (poly([(190, 60), (238, 60), (228, 30), (200, 30)]), (236, 214, 160))]
    return Sprite(stack(w, h, parts, seed=776 + noc), f"wnetrze-dom-{noc}", rim=0, clean=False, pad=0)


SEDAN_DRZWI = (250, 92, 400, 196)  # przednie drzwi kierowcy w arkuszu sedana (zawias po lewej)


@lru_cache(None)
def sedan_wb(drzwi=True):
    """Stary sedan Warrena (640 × 240), szampański, kanciasty; drzwi=False — bez przednich drzwi (otwarte drzwi to osobny wycinek)."""
    w, h = 640, 240
    c = (200, 180, 140)
    parts = [(poly([(20, 120), (40, 96), (170, 86), (220, 36), (430, 36), (480, 86), (600, 96), (624, 130), (620, 196), (24, 196)]), c, dict(edge=2)),

             (rect(20, 150, 624, 160), _shade(c, 0.7)), (rect(596, 112, 624, 130), (250, 240, 196)), (rect(20, 110, 44, 128), (200, 60, 50))]
    if drzwi:
        x0, y0, x1, y1 = SEDAN_DRZWI
        parts += [(rect(x0, y0, x1, y0 + 2), _shade(c, 0.6)), (rect(x0, y0, x0 + 2, y1), _shade(c, 0.6)), (rect(x1 - 2, y0, x1, y1), _shade(c, 0.6)),
                  (rect(x1 - 40, y0 + 30, x1 - 16, y0 + 36), _shade(c, 0.55))]
    for x in (140, 500):
        parts += [(ell(x, 196, 42, 42), (30, 28, 28)), (ell(x, 196, 18, 18), (176, 172, 166))]
    im = stack(w, h, parts, seed=780 + drzwi)
    a = np.asarray(im.getchannel("A")).copy()  # szyby wycięte: kierowcę widać przez okna (szkło kładzie się osobno, sedan_szyby)
    m = Image.new("L", (w, h), 0)
    for pts in SEDAN_SZYBY:
        ImageDraw.Draw(m).polygon(pts, fill=255)
    a[np.asarray(m) > 0] = 0
    im.putalpha(Image.fromarray(a))
    return Sprite(im, f"sedan-wb-{drzwi}", rim=2, clean=False, crop=False)


SEDAN_SZYBY = [[(232, 44), (318, 44), (318, 104), (190, 104)], [(330, 44), (424, 44), (470, 104), (330, 104)]]


@lru_cache(None)
def sedan_szyby():
    """Szyby sedana (ten sam arkusz 640 × 240): półprzezroczyste, z odblaskiem — na wierzch lalki kierowcy."""
    w, h = 640, 240
    parts = [(poly(pts), (170, 196, 214), dict(kind="gladki", edge=0)) for pts in SEDAN_SZYBY]
    parts += [(_band((250, 86), (276, 56), 6), (246, 250, 252)), (_band((350, 86), (372, 56), 6), (246, 250, 252))]
    return Sprite(stack(w, h, parts, seed=783), "sedan-szyby", rim=0, clean=False, crop=False)


@lru_cache(None)
def drzwi_sedana():
    x0, y0, x1, y1 = SEDAN_DRZWI
    c = (200, 180, 140)
    w, h = x1 - x0, y1 - y0
    parts = [(rect(0, 0, w, h), c, dict(edge=2)), (rect(w - 40, 30, w - 16, 36), _shade(c, 0.55))]
    return Sprite(stack(w, h, parts, seed=784), "drzwi-sedana", rim=2, clean=False, crop=False)


@lru_cache(None)
def limuzyna(v=0):
    """Czarna limuzyna (1000 × 240) z przyciemnionymi szybami i chromem; v1 — biała."""
    w, h = 1000, 240
    c = (26, 26, 30) if v == 0 else (236, 236, 232)
    parts = [(poly([(20, 130), (60, 100), (200, 90), (260, 46), (760, 46), (820, 90), (960, 100), (984, 134), (980, 196), (24, 196)]), c, dict(edge=2)),
             (rect(24, 150, 980, 158), (200, 200, 204))]
    for x0 in (280, 420, 560, 680):
        parts.append((rect(x0, 58, x0 + 120, 92), (54, 60, 72)))
    for x in (150, 850):
        parts += [(ell(x, 196, 42, 42), (20, 20, 22)), (ell(x, 196, 18, 18), (200, 200, 204))]
    return Sprite(stack(w, h, parts, seed=786 + v), f"limuzyna-{v}", rim=2, clean=False)


@lru_cache(None)
def latarnia_wb(gazowa=False):
    """Latarnia uliczna (90 × 460): współczesna z kloszem albo gazowa z lat 40. z latarenką."""
    w, h = 90, 460
    if gazowa:
        parts = [(rect(40, 90, 50, 460), (40, 44, 42)), (poly([(22, 40), (68, 40), (60, 96), (30, 96)]), (60, 64, 60), dict(edge=2)),
                 (poly([(28, 48), (62, 48), (56, 90), (34, 90)]), (250, 226, 160)), (poly([(20, 40), (45, 18), (70, 40)]), (40, 44, 42))]
    else:
        parts = [(rect(40, 60, 50, 460), (70, 74, 78)), (_band((45, 60), (80, 40), 8), (70, 74, 78)), (ell(70, 44, 18, 9), (250, 236, 190))]
    return Sprite(stack(w, h, parts, seed=790 + gazowa), f"latarnia-wb-{gazowa}", rim=2, clean=False)


@lru_cache(None)
def foto_rodzina():
    """Sepiowe zdjęcie młodej rodziny z 1958 (320 × 240): para z dzieckiem przed domem, biała ramka."""
    w, h = 320, 240
    s_ = (150, 116, 80)
    parts = [(rect(0, 0, w, h), (244, 238, 222), dict(edge=2)), (rect(16, 16, w - 16, h - 40), (206, 176, 132)),
             (poly([(30, 130), (130, 60), (230, 130)]), s_), (rect(50, 130, 210, 200), _shade(s_, 1.2)),
             (ell(220, 120, 16, 18), _shade(s_, 0.7)), (rect(206, 138, 234, 200), _shade(s_, 0.7)),
             (ell(262, 124, 15, 17), _shade(s_, 0.62)), (rect(248, 140, 276, 200), _shade(s_, 0.62)), (ell(244, 150, 10, 10), _shade(s_, 0.8))]
    return Sprite(stack(w, h, parts, seed=794), "foto-rodzina", rim=2, clean=False)


@lru_cache(None)
def zraszacz():
    w, h = 120, 70
    parts = [(rect(10, 56, 110, 70), (70, 120, 70)), (rect(56, 20, 64, 60), (120, 124, 128)), (_band((30, 22), (90, 22), 8), (150, 154, 160))]
    return Sprite(stack(w, h, parts, seed=796), "zraszacz", rim=2, clean=False)


@lru_cache(None)
def stos_banknotow(v=0):
    """Stos związanych pliczków banknotów (240 × 480), v — inny układ."""
    r = random.Random(800 + v)
    w, h = 240, 480
    parts = []
    y = h
    while y > 40:
        x0 = 20 + r.uniform(-14, 14)
        c = (150 + r.randint(-12, 12), 180 + r.randint(-10, 10), 140 + r.randint(-10, 10))
        parts += [(rect(x0, y - 38, x0 + 200, y), c, dict(edge=2)), (rect(x0 + 90, y - 38, x0 + 112, y), (232, 220, 190))]
        y -= 40
    return Sprite(stack(w, h, parts, seed=801 + v), f"stos-banknotow-{v}", rim=2, clean=False)


@lru_cache(None)
def stosik():
    w, h = 200, 84
    parts = [(rect(4, 44, 196, 84), (150, 182, 140), dict(edge=2)), (rect(14, 4, 186, 44), (160, 186, 146), dict(edge=2)),
             (rect(90, 4, 112, 84), (232, 220, 190))]
    return Sprite(stack(w, h, parts, seed=806), "stosik", rim=2, clean=False)


# ---------- okienko drive-thru o poranku ----------

@lru_cache(None)
def okienko_drive(otwor=False):
    """Budka drive-thru (760 × 560): cegła, daszek w czerwono-białe pasy, przesuwane okienko, lada pod okienkiem; bez logo."""
    w, h = 760, 560
    parts = [(rect(60, 120, 700, 560), (168, 92, 70), dict(edge=2, shade=0.12)), (poly([(30, 120), (730, 120), (700, 60), (60, 60)]), (240, 236, 228), dict(edge=2))]
    for i in range(10):
        parts.append((poly([(60 + i * 64, 60), (92 + i * 64, 60), (78 + i * 70 - 18, 120), (44 + i * 70 - 18, 120)]), (196, 48, 44)))
    for y in range(140, 560, 28):
        parts.append((rect(60, y, 700, y + 3), (130, 70, 56)))
    parts += [(rect(230, 220, 530, 420), (238, 234, 222), dict(edge=2)), (rect(246, 236, 514, 404), (92, 78, 62)),
              (rect(210, 420, 550, 444), (176, 178, 182), dict(edge=2)), _tekst("ORDER HERE", 34, (380, 180), (246, 240, 226))]
    im = stack_d(w, h, parts, seed=810)
    if otwor:  # okienko wycięte: za nim wnętrze budki (wnetrze_budki), z którego wysuwa się kanapka
        a = np.asarray(im.getchannel("A")).copy()
        x0, y0, x1, y1 = OKIENKO_OTWOR
        a[y0:y1, x0:x1] = 0
        im.putalpha(Image.fromarray(a))
    return Sprite(im, f"okienko-drive-{otwor}", rim=2, clean=False, crop=False)


@lru_cache(None)
def wnetrze_budki():
    """Wnętrze budki za okienkiem (300 × 200): ciemne ściany, półka z kubkami, ekspres."""
    w, h = 300, 200
    parts = [(rect(0, 0, w, h), (78, 64, 52), dict(edge=0, shade=0.2)), (rect(0, 70, w, 80), (120, 96, 70)),
             (rect(190, 90, 260, 170), (150, 150, 156), dict(edge=1)), (rect(206, 120, 244, 150), (40, 40, 44))]
    for x in (30, 70, 110, 150):
        parts.append((rect(x, 44, x + 26, 70), (236, 232, 220)))
    return Sprite(stack(w, h, parts, seed=815), "wnetrze-budki", rim=0, clean=False, pad=0)


OKIENKO_LADA = (380, 420)  # środek lady pod okienkiem w arkuszu budki
OKIENKO_OTWOR = (246, 236, 514, 404)


@lru_cache(None)
def menu_tablica():
    """Tablica menu na słupku (300 × 520): kawa, kanapka, placek — ceny bez nazw firm."""
    w, h = 300, 520
    parts = [(rect(140, 260, 160, 520), (70, 70, 74)), (rect(10, 10, 290, 270), (40, 40, 44), dict(edge=3)), (rect(22, 22, 278, 258), (236, 226, 196))]
    for j, (a, b) in enumerate((("COFFEE", "1.09"), ("SANDWICH", "2.19"), ("HASH BROWN", ".99"), ("OJ", "1.29"))):
        parts += [_tekst(a, 22, (32, 58 + j * 54), (60, 40, 30), "lm"), _tekst(b, 22, (268, 58 + j * 54), (160, 40, 36), "rm")]
    return Sprite(stack(w, h, parts, seed=812), "menu-tablica", rim=2, clean=False, crop=False)


@lru_cache(None)
def wykres_karta(kier=0):
    """Mały wykres na desce rozdzielczej (240 × 170): kartka na podstawce z linią kursu; kier −1 spada, 1 rośnie, 0 drży."""
    w, h = 240, 170
    parts = [(rect(20, 130, 220, 170), (60, 56, 56), dict(edge=2)), (rect(10, 10, 230, 140), (246, 242, 232), dict(edge=2))]
    pts = [(24 + i * 20, 76 + (i * 3 % 7 - 3) * 6 - kier * i * 4) for i in range(11)]
    parts.append((lambda d, s: d.line([(x * s, y * s) for x, y in pts], fill=255, width=int(6 * s)), (200, 50, 44) if kier < 0 else (40, 130, 70)))
    return Sprite(stack(w, h, parts, seed=814 + kier), f"wykres-karta-{kier}", rim=2, clean=False)


@lru_cache(None)
def strzalka(kolor=(200, 50, 44)):
    w, h = 160, 60
    parts = [(rect(0, 22, 110, 38), kolor), (poly([(104, 4), (160, 30), (104, 56)]), kolor)]
    return Sprite(stack(w, h, parts, seed=816), f"strzalka-{kolor}", rim=2, clean=False)


@lru_cache(None)
def moneta(v=0):
    """Moneta (ćwierćdolarówka) — srebrna, z rantem; v1 — miedziana (cent)."""
    w = h = 60
    c = (200, 200, 196) if v == 0 else (190, 120, 80)
    parts = [(ell(30, 30, 28, 28), _shade(c, 0.8)), (ell(30, 30, 23, 23), c, dict(kind="gladki")), (ell(27, 26, 8, 10), _shade(c, 0.86))]
    return Sprite(stack(w, h, parts, seed=818 + v), f"moneta-{v}", rim=2, clean=False)


@lru_cache(None)
def kanapka(wielka=False):
    """Kanapka śniadaniowa (240 × 170); wielka — dwa razy wyższa (gag)."""
    w, h = 240, 340 if wielka else 170
    k = 2.0 if wielka else 1.0
    parts = [(ell(120, h - 26, 104, 26), (214, 160, 90), dict(edge=2))]
    y = h - 44
    for c, t_ in [((240, 200, 90), 18), ((150, 80, 60), 22), ((246, 230, 160), 16), ((120, 170, 80), 12)] * (2 if wielka else 1):
        parts.append((rect(22, y - t_ * k * 0.6, 218, y), c, dict(edge=1)))
        y -= t_ * k * 0.6
    parts.append((ell(120, y - 10, 106, 40), (222, 168, 96), dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=820 + wielka), f"kanapka-{wielka}", rim=2, clean=False)


@lru_cache(None)
def torebka():
    w, h = 130, 170
    parts = [(poly([(10, 20), (120, 20), (124, 170), (6, 170)]), (196, 160, 110), dict(edge=2)), (poly([(10, 20), (30, 4), (100, 4), (120, 20)]), (176, 140, 96))]
    return Sprite(stack(w, h, parts, seed=824), "torebka", rim=2, clean=False)


@lru_cache(None)
def kubek_kawy():
    w, h = 70, 96
    parts = [(poly([(6, 12), (64, 12), (56, 96), (14, 96)]), (242, 240, 234), dict(edge=2)), (rect(2, 4, 68, 16), (90, 70, 56)), (rect(10, 40, 60, 60), (150, 110, 80))]
    return Sprite(stack(w, h, parts, seed=826), "kubek-kawy", rim=2, clean=False)


@lru_cache(None)
def auto_wb(v=0):
    """Auta w kolejce do okienka (2008): v0 niebieski hatchback, v1 zielony minivan, v2 czerwone kombi."""
    w, h = 560, 240
    c = [(70, 100, 150), (90, 130, 100), (170, 60, 56)][v % 3]
    if v % 3 == 1:
        body = [(30, 196), (30, 110), (110, 50), (500, 50), (536, 110), (540, 196)]
    else:
        body = [(24, 196), (30, 120), (130, 104), (190, 54), (420, 54), (470, 104), (540, 118), (544, 196)]
    parts = [(poly(body), c, dict(edge=2)), (rect(24, 150, 544, 158), _shade(c, 0.7)), (poly([(200, 66), (300, 66), (300, 104), (160, 104)]), (150, 176, 196)),
             (poly([(312, 66), (410, 66), (452, 104), (312, 104)]), (150, 176, 196))]
    for x in (130, 450):
        parts += [(ell(x, 196, 40, 40), (30, 28, 28)), (ell(x, 196, 16, 16), (176, 172, 166))]
    return Sprite(stack(w, h, parts, seed=830 + v), f"auto-wb-{v}", rim=2, clean=False)


# ---------- Omaha 1936: ulica przed sklepem dziadka ----------

SKLEP_DRZWI = (700, 300, 800, 560)  # drzwi sklepu w arkuszu (x0, y0, x1, y1)


@lru_cache(None)
def sklep_dziadka():
    """Sklep spożywczy dziadka (1000 × 600): cegła, szyld BUFFETT & SON (list Buffetta z 1989: „Buffett & Son, the family
    grocery store”), witryna z puszkami i słojami, markiza w zielono-białe pasy, drzwi SKLEP_DRZWI."""
    w, h = 1000, 600
    parts = [(rect(20, 40, 980, 600), (156, 84, 62), dict(edge=2, shade=0.12)), (rect(0, 20, w, 60), (110, 60, 46), dict(edge=2)),
             (rect(60, 80, 940, 160), (40, 60, 46), dict(edge=3)), _tekst("BUFFETT & SON", 56, (500, 112), (236, 210, 140)),
             _tekst("GROCERIES", 26, (500, 146), (236, 226, 200))]
    for y in range(60, 600, 26):
        parts.append((rect(20, y, 980, y + 3), (120, 64, 48)))
    for i in range(12):
        parts.append((poly([(60 + i * 74, 170), (98 + i * 74, 170), (92 + i * 76, 236), (52 + i * 76, 236)]), (62, 122, 74) if i % 2 == 0 else (242, 238, 226)))
    parts += [(rect(80, 260, 640, 520), (236, 232, 220), dict(edge=2)), (rect(96, 276, 624, 504), (150, 170, 166))]
    r = random.Random(840)
    for j in range(3):
        for i in range(9):
            x, y = 120 + i * 56, 300 + j * 66
            c = [(190, 60, 50), (220, 190, 80), (90, 120, 160), (236, 232, 214)][r.randint(0, 3)]
            parts += [(rect(x, y, x + 40, y + 50), c, dict(edge=1)), (rect(x, y + 18, x + 40, y + 30), (246, 242, 232))]
    x0, y0, x1, y1 = SKLEP_DRZWI
    parts += [(rect(x0 - 10, y0 - 10, x1 + 10, y1), (236, 232, 220)), (rect(x0, y0, x1, y1), (92, 66, 50), dict(edge=2)),
              (rect(x0 + 14, y0 + 16, x1 - 14, y0 + 140), (150, 170, 166)), (ell(x1 - 16, y0 + 160, 5, 5), GOLD), (rect(60, 560, 940, 600), (120, 112, 104))]
    return Sprite(stack_d(w, h, parts, seed=841), "sklep-dziadka", rim=2, clean=False, crop=False)


@lru_cache(None)
def kamienica_wb(v=0):
    """Kamienice w głębi ulicy lat 30. i 40. (640 × 560): cegła, kamień albo tynk, gzyms, okna."""
    w, h = 640, 560
    c = [(150, 96, 74), (190, 176, 150), (120, 110, 104)][v % 3]
    parts = [(rect(20, 60, 620, 560), c, dict(edge=2, shade=0.12)), (rect(0, 40, w, 70), _shade(c, 0.75), dict(edge=2))]
    _okna_siatka(parts, 60, 110, 5, 4, 110, 108, 60, 72, _shade(c, 0.7), (150, 170, 176), (246, 220, 150) if v == 2 else None, random.Random(850 + v))
    return Sprite(stack_d(w, h, parts, seed=851 + v), f"kamienica-wb-{v}", rim=2, clean=False)


@lru_cache(None)
def chodnik_wb(kolor=(176, 168, 152)):
    """Chodnik z krawężnikiem i pas jezdni (2200 × 220)."""
    w, h = 2200, 220
    parts = [(rect(0, 0, w, 120), kolor, dict(shade=0.12)), (rect(0, 120, w, 140), _shade(kolor, 0.8), dict(edge=2)), (rect(0, 140, w, h), (96, 92, 90), dict(shade=0.1))]
    for x in range(0, w, 110):
        parts.append((rect(x, 0, x + 3, 120), _shade(kolor, 0.84)))
    return Sprite(stack_d(w, h, parts, seed=856), f"chodnik-wb-{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def butelka(pelna=True):
    """Butelka napoju bez etykiety (44 × 140): ciemne szkło, czerwony kapsel."""
    w, h = 44, 140
    szklo = (98, 132, 112)
    parts = [(poly([(16, 6), (28, 6), (30, 40), (40, 70), (38, 136), (6, 136), (4, 70), (14, 40)]), szklo, dict(kind="gladki", edge=2))]
    if pelna:
        parts.append((poly([(8, 70), (36, 70), (35, 132), (9, 132)]), (66, 36, 30)))
    parts += [(rect(13, 0, 31, 10), (200, 44, 40), dict(edge=1)), (rect(10, 50, 14, 120), (190, 214, 200))]
    return Sprite(stack(w, h, parts, seed=860 + pelna), f"butelka-{pelna}", rim=2, clean=False)


@lru_cache(None)
def skrzynka_butelek(n=6):
    """Drewniana skrzynka (260 × 170) z n butelkami (zostaje ich coraz mniej)."""
    w, h = 260, 170
    parts = []
    for i in range(n):
        x = 30 + i * 38
        parts += [(rect(x + 8, 4, x + 22, 14), (200, 44, 40), dict(edge=1)), (poly([(x + 6, 12), (x + 24, 12), (x + 30, 60), (x, 60)]), (98, 132, 112))]
    parts += [(rect(0, 50, w, h), (172, 130, 84), dict(edge=2)), (rect(0, 50, w, 62), (140, 102, 66)), _tekst("BOTTLES", 22, (130, 112), (110, 70, 46))]
    return Sprite(stack(w, h, parts, seed=862 + n), f"skrzynka-butelek-{n}", rim=2, clean=False)


@lru_cache(None)
def szesciopak():
    """Tekturowy nosidełko na sześć butelek z uchwytem (200 × 180)."""
    w, h = 200, 180
    parts = []
    for i in range(3):
        x = 30 + i * 52
        parts += [(rect(x + 8, 20, x + 26, 32), (200, 44, 40), dict(edge=1)), (poly([(x + 6, 30), (x + 28, 30), (x + 34, 90), (x, 90)]), (98, 132, 112))]
    parts += [(poly([(10, 84), (190, 84), (184, 180), (16, 180)]), (196, 168, 120), dict(edge=2)), (rect(80, 4, 120, 20), (196, 168, 120), dict(edge=2)),
              (rect(96, 10, 104, 84), (196, 168, 120))]
    return Sprite(stack(w, h, parts, seed=866), "szesciopak", rim=2, clean=False)


@lru_cache(None)
def sloik(n=0):
    """Słoik na monety (140 × 170): szkło, zakrętka, n monet na dnie."""
    w, h = 140, 170
    parts = [(rect(20, 30, 120, 166), (200, 224, 226), dict(kind="gladki", edge=2)), (rect(28, 6, 112, 32), (150, 150, 156), dict(edge=2))]
    for i in range(n):
        parts.append((ell(40 + (i * 23) % 70, 156 - (i // 3) * 9, 13, 5), (210, 200, 160) if i % 2 else (190, 120, 80)))
    parts.append((rect(30, 40, 38, 150), (236, 244, 246)))
    return Sprite(stack(w, h, parts, seed=868 + n), f"sloik-{n}", rim=2, clean=False)


@lru_cache(None)
def osa(faza=0):
    w, h = 60, 40
    parts = [(ell(30, 24, 16, 9), (230, 190, 50)), (rect(26, 15, 30, 33), (30, 26, 24)), (rect(36, 16, 40, 32), (30, 26, 24)), (ell(14, 24, 7, 6), (30, 26, 24)),
             (ell(30 + (6 if faza else -6), 10, 12, 6), (220, 236, 244))]
    return Sprite(stack(w, h, parts, seed=870 + faza), f"osa-{faza}", rim=2, clean=False)


# ---------- biuro maklerskie, 1942 ----------

@lru_cache(None)
def biuro42_sciana():
    """Ściana biura maklerskiego (2200 × 820): kremowy tynk, ciemna boazeria, wysokie okna, złoty napis STOCKS · BONDS."""
    w, h = 2200, 820
    parts = [(rect(0, 0, w, h), (222, 210, 180), dict(edge=0, shade=0.12, contrast=0.6)), (rect(0, 470, w, h), (98, 70, 50), dict(edge=2)),
             (rect(0, 462, w, 476), (176, 150, 96))]
    for x in range(40, w, 140):
        parts.append((rect(x, 500, x + 100, 790), (110, 80, 58), dict(edge=2)))
    for x in (120, 1880):
        parts += [(rect(x - 12, 60, x + 212, 420), (98, 70, 50)), (rect(x, 72, x + 200, 408), (186, 206, 212)), (rect(x + 96, 72, x + 104, 408), (98, 70, 50))]
    parts.append(_tekst("STOCKS · BONDS", 46, (1100, 52), (176, 140, 60)))
    return Sprite(stack_d(w, h, parts, seed=880), "biuro42-sciana", rim=0, clean=False, pad=0)


TABLICA_WYKRES = (600, 110, 860, 440)  # pole wykresu kursu w arkuszu tablicy (kreda dopisuje linię w scenie)


@lru_cache(None)
def tablica_kredowa():
    """Kredowa tablica kursów (900 × 520): ramka z drewna, nagłówki, cztery wiersze akcji kredą, pole wykresu po prawej."""
    w, h = 900, 520
    kr = (232, 232, 222)
    parts = [(rect(0, 0, w, h), (120, 86, 58), dict(edge=3)), (rect(18, 18, w - 18, h - 18), (46, 62, 54), dict(kind="gnieciony", contrast=0.7)),
             _tekst("STOCK", 30, (40, 60), kr, "lm"), _tekst("LAST", 30, (330, 60), kr, "lm"), _tekst("CHG", 30, (470, 60), kr, "lm"),
             (rect(36, 82, 560, 85), kr)]
    for j, (a, b, c) in enumerate((("RAIL", "21", "-1"), ("STEEL", "54", "+2"), ("MOTORS", "38", "-3"), ("CITIES SVC", "", ""))):
        parts += [_tekst(a, 30, (40, 130 + j * 84), kr, "lm"), _tekst(b, 30, (330, 130 + j * 84), kr, "lm"), _tekst(c, 30, (470, 130 + j * 84), kr, "lm"),
                  (rect(36, 168 + j * 84, 560, 170 + j * 84), _shade(kr, 0.7))]
    x0, y0, x1, y1 = TABLICA_WYKRES
    parts += [(rect(x0, y0, x0 + 3, y1), kr), (rect(x0, y1 - 3, x1, y1), kr)]
    return Sprite(stack_d(w, h, parts, seed=882), "tablica-kredowa", rim=2, clean=False, crop=False)


@lru_cache(None)
def lada42():
    """Lada maklera z mosiężną kratką (1000 × 360); blat na y = LADA42_BLAT."""
    w, h = 1000, 360
    parts = [(rect(0, 150, w, 172), (150, 112, 76), dict(edge=2)), (rect(20, 172, 980, 360), (110, 80, 58), dict(edge=2))]
    for x in range(40, 980, 120):
        parts.append((rect(x, 190, x + 100, 340), (124, 92, 66), dict(edge=2)))
    for x in range(560, 960, 22):
        parts.append((rect(x, 0, x + 4, 150), (196, 160, 80)))
    parts += [(rect(550, 0, 970, 8), (196, 160, 80)), (rect(550, 70, 970, 76), (196, 160, 80))]
    return Sprite(stack(w, h, parts, seed=884), "lada42", rim=2, clean=False, crop=False)


LADA42_BLAT = 150


@lru_cache(None)
def lawa42():
    w, h = 520, 220
    parts = [(rect(0, 60, w, 84), (120, 86, 60), dict(edge=2)), (rect(0, 0, w, 20), (120, 86, 60), dict(edge=2)), (rect(20, 20, 32, 60), (100, 72, 50)),
             (rect(488, 20, 500, 60), (100, 72, 50)), (rect(20, 84, 36, 220), (100, 72, 50)), (rect(484, 84, 500, 220), (100, 72, 50))]
    return Sprite(stack(w, h, parts, seed=886), "lawa42", rim=2, clean=False, crop=False)


LAWA42_SIEDZISKO = 60


@lru_cache(None)
def drabinka():
    w, h = 160, 560
    parts = [(_band((30, 0), (10, 560), 12), (150, 112, 76)), (_band((130, 0), (150, 560), 12), (150, 112, 76))]
    for y in range(40, 560, 70):
        x0, x1 = 30 - 20 * y / 560, 130 + 20 * y / 560
        parts.append((rect(x0, y, x1, y + 10), (170, 130, 90)))
    return Sprite(stack(w, h, parts, seed=888), "drabinka", rim=2, clean=False, crop=False)


@lru_cache(None)
def akcja_papier(v=0):
    """Papierowa akcja (230 × 150): kremowy papier, zielona ramka, pieczęć."""
    w, h = 230, 150
    c = [(240, 232, 206), (236, 228, 200), (244, 236, 212)][v % 3]
    parts = [(rect(2, 2, w - 2, h - 2), c, dict(kind="gladki", edge=2)), (rect(10, 10, w - 10, h - 10), (90, 130, 100)), (rect(16, 16, w - 16, h - 16), c),
             _tekst("SHARE", 26, (115, 46), (60, 90, 70)), (ell(180, 108, 18, 18), (190, 60, 50)), (rect(30, 96, 140, 100), (90, 90, 90)),
             (rect(30, 112, 120, 116), (90, 90, 90))]
    return Sprite(stack(w, h, parts, seed=890 + v), f"akcja-{v}", rim=2, clean=False)


@lru_cache(None)
def zeszyt_wb(napis=True):
    """Otwarty zeszyt w linie (360 × 240) z napisem ołówkiem BE PATIENT."""
    w, h = 360, 240
    parts = [(rect(0, 0, 178, h), (246, 244, 236), dict(kind="gladki", edge=2)), (rect(182, 0, w, h), (246, 244, 236), dict(kind="gladki", edge=2))]
    for y in range(30, h, 26):
        parts += [(rect(8, y, 172, y + 2), (170, 190, 220)), (rect(188, y, w - 8, y + 2), (170, 190, 220))]
    if napis:
        parts.append(_tekst("BE PATIENT", 40, (90 + 90, 110), (70, 64, 70)))
    return Sprite(stack(w, h, parts, seed=894 + napis), f"zeszyt-wb-{napis}", rim=2, clean=False)


@lru_cache(None)
def olowek(polowa=0):
    """Ołówek (220 × 26); polowa 1 / 2 — złamany: przednia albo tylna połowa."""
    w, h = 220, 26
    parts = [(rect(20, 2, 200, 24), (230, 190, 60), dict(edge=1)), (poly([(200, 2), (220, 13), (200, 24)]), (220, 190, 150)), (rect(0, 2, 22, 24), (210, 120, 120))]
    if polowa:
        parts = parts[1:2] + [(rect(110, 2, 200, 24), (230, 190, 60), dict(edge=1))] if polowa == 1 else [parts[0], parts[2]]
    return Sprite(stack(w, h, parts, seed=896 + polowa), f"olowek-{polowa}", rim=2, clean=False)


@lru_cache(None)
def kreda_tekst(txt, size=40):
    """Napis kredą (biały, nierówny) do dopisywania na tablicy."""
    f = ImageFont.truetype(FONT_PL, size * 2, index=PL_IDX)
    w, h = int(f.getlength(txt) / 2) + 20, size + 20
    return Sprite(stack(w, h, [(glyphs(txt, size, FONT_PL, PL_IDX, (w / 2, h / 2), "mm"), (232, 232, 222), dict(kind="gladki", rough=0.8))], seed=898),
                  f"kreda-{txt}", rim=0, clean=False)


# ---------- Waszyngton 1943: szeregowce o świcie, pociąg, Kapitol, rower gazeciarza, pies ----------

GANEK = {0: (130, 470), 1: (130, 470), 2: (130, 470)}  # środek progu ganku w arkuszu szeregowca (tam ląduje gazeta)


@lru_cache(None)
def szeregowiec(v=0):
    """Dom szeregowy (520 × 560): ceglany, jasny albo malowany; schodki i ganek po lewej, wykusz, gzyms."""
    w, h = 520, 560
    c = [(160, 84, 64), (204, 190, 160), (236, 232, 222)][v % 3]
    parts = [(rect(10, 60, 510, 560), c, dict(edge=2, shade=0.12)), (rect(0, 40, w, 76), _shade(c, 0.7), dict(edge=2)),
             (rect(80, 300, 180, 470), (70, 50, 40), dict(edge=2)), (rect(70, 290, 190, 304), _shade(c, 0.8)),
             (rect(60, 470, 200, 490), (180, 176, 170), dict(edge=2)), (rect(70, 490, 190, 510), (170, 166, 160)), (rect(80, 510, 180, 530), (160, 156, 150)),
             (poly([(260, 280), (470, 280), (490, 300), (490, 470), (240, 470), (240, 300)]), _shade(c, 0.9), dict(edge=2))]
    for x in (270, 360, 410):
        parts += [(rect(x, 310, x + 60, 440), (150, 170, 180))]
    for x in (90, 260, 380):
        parts += [(rect(x - 6, 120, x + 76, 240), _shade(c, 0.72)), (rect(x, 126, x + 70, 234), (150, 170, 180))]
    return Sprite(stack_d(w, h, parts, seed=900 + v), f"szeregowiec-{v}", rim=2, clean=False, crop=False)


@lru_cache(None)
def kapitol():
    """Kopuła Kapitolu jak papierowy model (720 × 440): bęben z kolumnami, kopuła z żebrami, latarnia i posąg."""
    w, h = 720, 440
    c = (240, 238, 230)
    parts = [(rect(40, 330, 680, 440), c, dict(edge=2)), (rect(150, 250, 570, 340), c, dict(edge=2)), (ell(360, 252, 200, 120), c, dict(edge=2)),
             (rect(330, 100, 390, 150), c, dict(edge=2)), (poly([(340, 100), (360, 60), (380, 100)]), _shade(c, 0.9)), (rect(354, 30, 366, 64), (150, 140, 120))]
    for x in range(170, 560, 34):
        parts.append((rect(x, 262, x + 12, 334), _shade(c, 0.86)))
    for x in range(60, 680, 40):
        parts.append((rect(x, 350, x + 14, 434), _shade(c, 0.88)))
    for a in range(-60, 61, 20):
        x = 360 + 190 * math.sin(math.radians(a))
        parts.append((_band((360, 140), (x, 250), 4), _shade(c, 0.82)))
    return Sprite(stack(w, h, parts, seed=904), "kapitol", rim=2, clean=False)


POCIAG_OKNO = (560, 70, 620, 118)  # okno wagonu z ojcem (x0, y0, x1, y1)


@lru_cache(None)
def pociag(ojciec=True):
    """Pociąg w głębi (1000 × 220): parowóz z kominem i wagon; w oknie wagonu ojciec w kapeluszu (POCIAG_OKNO)."""
    w, h = 1000, 220
    c = (40, 70, 56)
    parts = [(rect(10, 70, 330, 190), (30, 30, 34), dict(edge=2)), (rect(220, 30, 330, 120), (30, 30, 34), dict(edge=2)), (rect(40, 20, 80, 72), (30, 30, 34)),
             (ell(330, 140, 26, 30), (60, 60, 64)), (rect(380, 50, 990, 190), c, dict(edge=2)), (rect(370, 40, 1000, 56), _shade(c, 0.7))]
    for x in range(420, 960, 80):
        parts.append((rect(x, 70, x + 60, 118), (236, 214, 160)))
    if ojciec:
        x0, y0, x1, y1 = POCIAG_OKNO
        parts += [(ell((x0 + x1) / 2, y1 - 19, 14, 17), SKORA), (poly([(x0 + 6, y1 - 31), (x1 - 6, y1 - 31), (x1 - 14, y1 - 47), (x0 + 14, y1 - 47)]), (62, 58, 56)),
                  (rect(x0 + 2, y1 - 33, x1 - 2, y1 - 29), (62, 58, 56))]  # głowa w kapeluszu cała w oknie
    for x in (70, 170, 270, 440, 560, 860, 940):
        parts += [(ell(x, 192, 26, 26), (24, 24, 26)), (ell(x, 192, 9, 9), (150, 146, 140))]
    return Sprite(stack(w, h, parts, seed=906 + ojciec), f"pociag-{ojciec}", rim=2, clean=False, crop=False)


@lru_cache(None)
def raczka(kolor=(56, 58, 68)):
    """Machająca ręka w rękawie (do okna pociągu)."""
    w, h = 40, 90
    parts = [(rect(10, 30, 30, 90), kolor, dict(edge=1)), (ell(20, 22, 12, 16), SKORA)]
    return Sprite(stack(w, h, parts, seed=908), f"raczka-{kolor}", rim=2, clean=False)


ROWER_SIODELKO = (150, 70)  # punkt siodełka w arkuszu roweru
ROWER_KIEROWNICA = (318, 52)


@lru_cache(None)
def rower_wb(faza=0, gazety=True):
    """Rower gazeciarza (420 × 270): rama, koła ze szprychami (faza — obrót szprych), koszyk z gazetami na kierownicy."""
    w, h = 420, 270
    c = (40, 70, 120)
    parts = []
    for cx in (90, 330):
        parts += [(ell(cx, 196, 70, 70), (36, 34, 34)), (ell(cx, 196, 62, 62), (0, 0, 0, 0))]
    def kola(d, s):
        for cx in (90, 330):
            d.ellipse([(cx - 70) * s, (196 - 70) * s, (cx + 70) * s, (196 + 70) * s], outline=255, width=int(9 * s))
            for a in range(0, 180, 30):
                aa = math.radians(a + faza * 15)
                d.line([((cx - 62 * math.cos(aa)) * s, (196 - 62 * math.sin(aa)) * s), ((cx + 62 * math.cos(aa)) * s, (196 + 62 * math.sin(aa)) * s)],
                       fill=255, width=int(2 * s))
    parts = [(kola, (36, 34, 34)), (_band((90, 196), (170, 110), 9), c), (_band((170, 110), (300, 110), 9), c), (_band((90, 196), (200, 196), 9), c),
             (_band((200, 196), (170, 110), 9), c), (_band((200, 196), (300, 110), 9), c), (_band((300, 110), (330, 196), 9), c),
             (_band((300, 110), (318, 52), 8), c), (_band((300, 52), (340, 46), 7), (60, 60, 64)), (_band((150, 110), (150, 74), 7), c),
             (ell(150, 68, 26, 8), (60, 46, 40)), (ell(200, 196, 14, 14), (60, 60, 64))]
    if gazety:
        parts += [(rect(330, 50, 410, 104), (150, 112, 70), dict(edge=2))] + [(rect(338 + i * 14, 36, 352 + i * 14, 70), (236, 230, 214), dict(edge=1)) for i in range(5)]
    return Sprite(stack(w, h, parts, seed=910 + faza + 10 * gazety), f"rower-wb-{faza}-{gazety}", rim=2, clean=False, crop=False)


@lru_cache(None)
def gazeta_rulon():
    w, h = 110, 40
    parts = [(rect(4, 4, 106, 36), (236, 230, 214), dict(edge=2)), (rect(40, 4, 48, 36), (190, 60, 50))] + [(rect(10, 10 + 6 * i, 36, 12 + 6 * i), (90, 86, 80)) for i in range(4)]
    return Sprite(stack(w, h, parts, seed=914), "gazeta-rulon", rim=2, clean=False)


@lru_cache(None)
def pies_wb(faza=0, siwy=False):
    """Kudłaty terier w biegu (240 × 160): faza 0/1 — nogi; siwy — ten sam pies trzydzieści lat później (1973): sierść
    posiwiała, łaty szare."""
    w, h = 240, 160
    c, c2 = ((214, 196, 160), (120, 86, 60)) if not siwy else ((214, 212, 204), (150, 146, 140))
    nogi = [(60, 100, 40, 156), (90, 100, 110, 156), (160, 100, 150, 156), (186, 100, 206, 156)] if faza == 0 else [(70, 100, 70, 156), (96, 100, 96, 156), (166, 100, 176, 156), (190, 100, 184, 156)]
    parts = [(_band((a, b), (c_, d_), 12), c2) for a, b, c_, d_ in nogi]
    parts += [(_kolka([(70, 80), (110, 74), (150, 76), (180, 84)], 34), c, dict(edge=2, kind="gnieciony", contrast=1.5)), (_band((40, 70), (12, 40), 10), c),
              (_kolka([(204, 60), (224, 70)], 24), c, dict(edge=2)), (ell(226, 50, 10, 16), c2), (ell(216, 58, 4, 4), (24, 20, 18)), (ell(236, 72, 6, 5), (24, 20, 18)),
              (ell(130, 80, 20, 16), c2)]
    return Sprite(stack(w, h, parts, seed=916 + faza), f"pies-wb-{faza}{'-siwy' if siwy else ''}", rim=2, clean=False)


@lru_cache(None)
def kratka_sciekowa():
    w, h = 240, 40
    parts = [(rect(0, 0, w, h), (70, 70, 72), dict(edge=2))] + [(rect(14 + i * 22, 8, 24 + i * 22, 32), (30, 30, 32)) for i in range(10)]
    return Sprite(stack(w, h, parts, seed=918), "kratka-sciekowa", rim=2, clean=False)


@lru_cache(None)
def plot_wb():
    """Biały płot ze sztachet (620 × 200) — zza niego wyskakuje pies."""
    w, h = 620, 200
    parts = [(rect(0, 80, w, 96), (230, 228, 220), dict(edge=2)), (rect(0, 150, w, 166), (230, 228, 220), dict(edge=2))]
    for x in range(10, w, 46):
        parts.append((poly([(x, 200), (x, 30), (x + 15, 10), (x + 30, 30), (x + 30, 200)]), (242, 240, 234), dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=920), "plot-wb", rim=2, clean=False)


# ---------- kuchnia, 1944 ----------

@lru_cache(None)
def kuchnia_sciana():
    """Ściana kuchni (2200 × 820): kafle do połowy, nad nimi farba w kremowy wzór, półka ze słojami."""
    w, h = 2200, 820
    parts = [(rect(0, 0, w, h), (236, 226, 192), dict(edge=0, shade=0.12, contrast=0.6)), (rect(0, 430, w, h), (226, 236, 232), dict(edge=2))]
    for x in range(0, w, 60):
        parts.append((rect(x, 430, x + 3, h), (180, 196, 190)))
    for y in range(430, h, 60):
        parts.append((rect(0, y, w, y + 3), (180, 196, 190)))
    parts += [(rect(0, 424, w, 436), (120, 60, 50))]
    for x in range(30, w, 120):
        for y in range(40, 400, 120):
            parts.append((ell(x + (60 if (y // 120) % 2 else 0), y, 6, 6), (200, 120, 100)))
    parts += [(rect(1500, 200, 1860, 216), (130, 96, 66), dict(edge=2))]
    for i, c in enumerate(((200, 80, 60), (230, 190, 80), (120, 150, 90), (200, 80, 60), (236, 230, 214))):
        parts.append((rect(1520 + i * 66, 130, 1570 + i * 66, 200), c, dict(edge=2)))
    return Sprite(stack_d(w, h, parts, seed=930), "kuchnia-sciana", rim=0, clean=False, pad=0)


@lru_cache(None)
def okno_kuchnia():
    """Okno kuchni (300 × 360): biała rama, niebo wieczoru, doniczka na parapecie."""
    w, h = 300, 360
    parts = [(rect(0, 0, w, h - 30), (244, 242, 236), dict(edge=2)), (rect(16, 16, w - 16, h - 46), (120, 130, 170)), (rect(146, 16, 154, h - 46), (244, 242, 236)),
             (rect(16, 150, w - 16, 158), (244, 242, 236)), (rect(-0, h - 30, w, h), (220, 214, 200), dict(edge=2)), (rect(200, h - 80, 250, h - 30), (190, 90, 60)),
             (_kolka([(212, h - 96), (236, h - 104), (224, h - 116)], 16), (90, 140, 80))]
    return Sprite(stack(w, h, parts, seed=932), "okno-kuchnia", rim=2, clean=False)


@lru_cache(None)
def firanka(v=0):
    w, h = 320, 150
    parts = [(rect(0, 0, w, 14), (200, 60, 60))]
    for i in range(8):
        x = i * 40
        parts.append((poly([(x, 10), (x + 40, 10), (x + 44 + 4 * (v % 2), 150), (x - 2, 146)]), (244, 238, 226) if i % 2 else (236, 228, 214), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=934 + v), f"firanka-{v}", rim=2, clean=False)


@lru_cache(None)
def kuchenka_wb():
    """Kuchnia węglowo-gazowa (420 × 420) z piekarnikiem; garnek stawia scena."""
    w, h = 420, 420
    parts = [(rect(10, 60, 410, 420), (236, 234, 226), dict(edge=2)), (rect(0, 50, w, 70), (60, 60, 64), dict(edge=2)), (rect(40, 140, 250, 360), (200, 200, 196), dict(edge=2)),
             (rect(60, 160, 230, 340), (40, 40, 44)), (rect(280, 140, 380, 360), (210, 208, 200), dict(edge=2)), (rect(40, 100, 380, 112), (180, 180, 176))]
    for x in (80, 160, 240, 320):
        parts.append((ell(x, 92, 14, 10), (30, 30, 32)))
    return Sprite(stack(w, h, parts, seed=936), "kuchenka-wb", rim=2, clean=False, crop=False)


@lru_cache(None)
def garnek_wb():
    w, h = 200, 130
    parts = [(rect(20, 20, 180, 130), (170, 60, 50), dict(edge=2)), (rect(10, 12, 190, 26), (140, 46, 40)), (rect(0, 40, 22, 52), (40, 40, 44)), (rect(178, 40, 200, 52), (40, 40, 44))]
    return Sprite(stack(w, h, parts, seed=938), "garnek-wb", rim=2, clean=False)


@lru_cache(None)
def lyzka():
    w, h = 30, 200
    parts = [(rect(12, 0, 18, 160), (150, 112, 76)), (ell(15, 176, 13, 22), (150, 112, 76))]
    return Sprite(stack(w, h, parts, seed=939), "lyzka", rim=2, clean=False)


@lru_cache(None)
def stol_kuchenny():
    """Stół kuchenny w kratkę (640 × 280); blat na y = STOL_KUCH_BLAT."""
    w, h = 640, 280
    parts = [(rect(0, 20, w, 80), (240, 236, 226), dict(edge=2))]
    for x in range(0, w, 40):
        parts.append((rect(x, 20, x + 20, 80), (200, 70, 66)))
    parts += [(rect(30, 80, 54, 280), (150, 112, 76)), (rect(586, 80, 610, 280), (150, 112, 76))]
    return Sprite(stack(w, h, parts, seed=940), "stol-kuchenny", rim=2, clean=False, crop=False)


STOL_KUCH_BLAT = 20


@lru_cache(None)
def krzeslo_wb(v=0):
    """Krzesło (220 × 400) — v0 kuchenne drewniane, v1 biurowe z lat 50. z zieloną tapicerką; siedzisko na y = 230."""
    w, h = 220, 400
    c = (150, 112, 76) if v == 0 else (110, 86, 64)
    parts = [(rect(20, 0, 36, 240), c), (rect(184, 0, 200, 240), c), (rect(20, 30, 200, 60), c, dict(edge=2)), (rect(20, 110, 200, 130), c),
             (rect(10, 224, 210, 244), (60, 110, 90) if v else c, dict(edge=2)), (rect(20, 244, 36, 400), c), (rect(184, 244, 200, 400), c)]
    return Sprite(stack(w, h, parts, seed=942 + v), f"krzeslo-wb-{v}", rim=2, clean=False, crop=False)


KRZESLO_SIEDZISKO = 224


@lru_cache(None)
def formularz():
    """Formularz zeznania podatkowego (280 × 220): nagłówek TAX RETURN 1944, rubryki."""
    w, h = 280, 220
    parts = [(rect(2, 2, w - 2, h - 2), (240, 236, 220), dict(kind="gladki", edge=2)), _tekst("TAX RETURN 1944", 26, (140, 30), (60, 50, 50))]
    for y in range(60, 200, 24):
        parts += [(rect(16, y, 200, y + 2), (150, 140, 130)), (rect(212, y - 14, 264, y + 2), (226, 222, 206))]
    return Sprite(stack(w, h, parts, seed=944), "formularz", rim=2, clean=False)


@lru_cache(None)
def stempel(txt, kolor=(190, 40, 40), size=40):
    """Odcisk pieczątki: tekst w ramce, czerwony tusz, nierówny."""
    f = ImageFont.truetype(FONT_PL, size * 2, index=PL_IDX)
    tw = int(f.getlength(txt) / 2)
    w, h = tw + 50, size + 40
    def det(d, s):
        d.rectangle([4 * s, 4 * s, (w - 4) * s, (h - 4) * s], outline=255, width=int(6 * s))
    parts = [(det, kolor, dict(kind="gnieciony", contrast=1.4)), (glyphs(txt, size, FONT_PL, PL_IDX, (w / 2, h / 2 + 2), "mm"), kolor, dict(kind="gnieciony", contrast=1.4))]
    return Sprite(stack(w, h, parts, seed=946 + len(txt)), f"stempel-{txt}", rim=0, clean=False)


@lru_cache(None)
def pieczatka():
    w, h = 90, 150
    parts = [(ell(45, 24, 26, 22), (130, 40, 40), dict(edge=2)), (rect(38, 40, 52, 100), (150, 112, 76)), (rect(10, 100, 80, 136), (60, 50, 44), dict(edge=2)),
             (rect(14, 134, 76, 150), (40, 30, 30))]
    return Sprite(stack(w, h, parts, seed=948), "pieczatka", rim=2, clean=False)


@lru_cache(None)
def lampa_wisz():
    w, h = 220, 160
    parts = [(rect(106, 0, 114, 60), (40, 40, 40)), (poly([(30, 140), (110, 50), (190, 140)]), (60, 110, 90), dict(edge=2)), (ell(110, 142, 30, 14), (252, 236, 180))]
    return Sprite(stack(w, h, parts, seed=950), "lampa-wisz", rim=2, clean=False)


@lru_cache(None)
def zegar_tarcza(styl=0):
    """Tarcza zegara bez wskazówek (wskazówki rysuje scena): styl 0 kuchenny w czerwonej obwódce, 1 biurowy czarny."""
    w = h = 200
    obw = (190, 60, 50) if styl == 0 else (40, 40, 44)
    parts = [(ell(100, 100, 98, 98), obw, dict(edge=2)), (ell(100, 100, 84, 84), (246, 244, 236), dict(kind="gladki"))]
    for k in range(12):
        a = math.radians(k * 30)
        parts.append((ell(100 + 70 * math.sin(a), 100 - 70 * math.cos(a), 5 if k % 3 else 8, 5 if k % 3 else 8), (40, 36, 34)))
    return Sprite(stack(w, h, parts, seed=952 + styl), f"zegar-{styl}", rim=2, clean=False)


@lru_cache(None)
def rower_dzwonek():
    w, h = 40, 34
    parts = [(ell(20, 18, 16, 14), (200, 200, 196), dict(edge=1)), (rect(16, 28, 24, 34), (90, 90, 96))]
    return Sprite(stack(w, h, parts, seed=954), "dzwonek", rim=2, clean=False)


# ---------- zakład fryzjerski, 1946 ----------

@lru_cache(None)
def zaklad_sciana():
    """Ściana zakładu fryzjerskiego (2200 × 820): biało-czarne kafle, okno tuż za drzwiami (miejsce na flipper), trzy lustra
    w ramach z półką z butelkami toniku po prawej (za fotelem)."""
    w, h = 2200, 820
    parts = [(rect(0, 0, w, h), (232, 230, 222), dict(edge=0, shade=0.12, contrast=0.6))]
    for x in range(0, w, 50):
        for y in range(470, h, 50):
            if (x // 50 + y // 50) % 2:
                parts.append((rect(x, y, x + 50, y + 50), (52, 52, 56)))
    for x in (1220, 1560, 1900):
        parts += [(rect(x - 14, 110, x + 274, 430), (160, 120, 70), dict(edge=2)), (rect(x, 124, x + 260, 416), (196, 214, 222), dict(kind="gladki"))]
    parts += [(rect(1200, 440, 2180, 456), (150, 112, 76), dict(edge=2))]
    r = random.Random(960)
    for i in range(16):
        x = 1220 + i * 58
        c = [(120, 180, 140), (200, 120, 60), (90, 130, 200), (220, 200, 120)][r.randint(0, 3)]
        parts.append((rect(x, 396 + r.randint(0, 10), x + 22, 440), c, dict(edge=1)))
    parts += [(rect(760, 120, 1100, 500), (244, 242, 236)), (rect(776, 136, 1084, 484), (170, 196, 210))]
    return Sprite(stack_d(w, h, parts, seed=961), "zaklad-sciana", rim=0, clean=False, pad=0)


@lru_cache(None)
def slup_fryzjerski(faza=0):
    """Słupek fryzjerski (90 × 380): biało-czerwono-niebieskie pasy; faza 0..7 — pasy przesunięte (obrót)."""
    w, h = 90, 380
    parts = [(rect(10, 30, 80, 350), (246, 246, 242), dict(edge=2))]
    for k in range(-2, 12):
        y = 30 + k * 40 + faza * 5
        parts.append((poly([(10, y), (80, y - 30), (80, y - 12), (10, y + 18)]), (196, 40, 40) if k % 2 else (40, 70, 150)))
    parts += [(rect(0, 0, w, 30), (200, 200, 196), dict(edge=2)), (rect(0, 350, w, 380), (200, 200, 196), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=964), f"slup-fryz-{faza}", rim=2, clean=False)


FOTEL_SIEDZISKO = 210  # y siedziska w arkuszu fotela


@lru_cache(None)
def fotel_fryzjerski():
    """Fotel fryzjerski (380 × 440): czerwona skóra, chromowane ramiona, podnóżek, noga."""
    w, h = 380, 440
    parts = [(rect(60, 20, 300, 210), (170, 40, 40), dict(edge=2)), (rect(40, 200, 330, 250), (170, 40, 40), dict(edge=2)), (rect(20, 150, 60, 170), (200, 200, 204)),
             (rect(310, 150, 350, 170), (200, 200, 204)), (rect(170, 250, 210, 400), (200, 200, 204), dict(edge=2)), (ell(190, 420, 110, 20), (180, 180, 184), dict(edge=2)),
             (rect(250, 300, 370, 316), (200, 200, 204))]
    return Sprite(stack(w, h, parts, seed=966), "fotel-fryzjerski", rim=2, clean=False, crop=False)


FLIPPER_LAMPY = [(90, 60), (150, 48), (210, 60), (270, 48), (330, 60), (120, 260), (210, 230), (300, 260)]  # lampki w arkuszu flippera


@lru_cache(None)
def flipper_wb():
    """Flipper z lat 40. (420 × 480): nadstawka z lampkami, pochyłe pole gry z grzybkami, nogi."""
    w, h = 420, 480
    parts = [(rect(30, 0, 390, 130), (60, 40, 70), dict(edge=2)), (rect(44, 14, 376, 116), (240, 200, 90)), _tekst("PIN·BALL", 40, (210, 90), (120, 40, 60)),
             (poly([(10, 190), (410, 150), (410, 300), (10, 330)]), (60, 40, 70), dict(edge=2)), (poly([(30, 196), (390, 162), (390, 290), (30, 318)]), (120, 170, 200)),
             (rect(196, 130, 224, 170), (60, 40, 70))]
    for x, y in FLIPPER_LAMPY:
        parts.append((ell(x, y, 12, 12), (250, 240, 200) if y < 120 else (230, 80, 70)))
    for x in (40, 380):
        parts.append((rect(x - 8, 300, x + 8, 480), (40, 30, 30)))
    return Sprite(stack(w, h, parts, seed=968), "flipper-wb", rim=2, clean=False, crop=False)


@lru_cache(None)
def miska_piany():
    w, h = 170, 120
    parts = [(_kolka([(40, 50), (70, 34), (100, 36), (130, 50)], 30), (250, 250, 248), dict(edge=2)), (poly([(10, 60), (160, 60), (140, 120), (30, 120)]), (220, 220, 214), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=970), "miska-piany", rim=2, clean=False)


@lru_cache(None)
def piana(v=0):
    w, h = 140, 100
    r = random.Random(972 + v)
    parts = [(_kolka([(r.uniform(30, 110), r.uniform(30, 70)) for _ in range(7)], 26), (250, 250, 248), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=973 + v), f"piana-{v}", rim=2, clean=False)


@lru_cache(None)
def wozek_platforma():
    """Wózek-platforma do przewożenia flippera (500 × 120)."""
    w, h = 500, 120
    parts = [(rect(0, 30, w, 60), (130, 100, 70), dict(edge=2)), (ell(60, 90, 28, 28), (30, 30, 30)), (ell(440, 90, 28, 28), (30, 30, 30)), (_band((0, 40), (-0, 0), 8), (80, 80, 84))]
    return Sprite(stack(w, h, parts, seed=975), "wozek-platforma", rim=2, clean=False)


@lru_cache(None)
def drzwi_szklane(napis="", kolor=(110, 80, 58)):
    """Drzwi z szybą (240 × 520) z napisem na szybie (napis odwrócony nie jest: czytamy od strony kadru)."""
    w, h = 240, 520
    parts = [(rect(0, 0, w, h), kolor, dict(edge=2)), (rect(26, 26, w - 26, 300), (190, 206, 214), dict(kind="gladki")), (ell(w - 30, 330, 7, 7), GOLD)]
    if napis:
        parts.append(_tekst(napis, 26, (w / 2, 160), (60, 50, 40)))
    return Sprite(stack(w, h, parts, seed=977 + len(napis)), f"drzwi-szklane-{napis}-{kolor}", rim=2, clean=False, crop=False)


# ---------- Chicago 1950: pokój rozmów i korytarz ----------

@lru_cache(None)
def biuro50_sciana():
    """Pokój rozmów i korytarz (2600 × 820): bladozielona ściana z żaluzjami i panoramą miasta za oknem po lewej, ściana
    działowa z otworem drzwi w środku (BIURO50_DRZWI), korytarz w beżu z tablicą ogłoszeń po prawej."""
    w, h = 2600, 820
    parts = [(rect(0, 0, 1400, h), (190, 206, 186), dict(edge=0, shade=0.12, contrast=0.6)), (rect(1400, 0, w, h), (214, 200, 170), dict(edge=0, shade=0.12)),
             (rect(0, 520, 1400, h), (150, 130, 100)), (rect(1400, 520, w, h), (130, 110, 84)),
             (rect(160, 90, 640, 430), (230, 230, 224)), (rect(176, 106, 624, 414), (176, 196, 214))]
    for i, (x, hh) in enumerate(((190, 200), (250, 260), (300, 170), (360, 290), (430, 210), (500, 250), (560, 180))):
        parts.append((rect(x, 414 - hh, x + 50, 414), (110, 120, 140)))
    for y in range(110, 414, 22):
        parts.append((rect(176, y, 624, y + 8), (236, 236, 230)))
    parts += [(rect(1340, 0, 1460, h), (120, 104, 84), dict(edge=2)), (rect(1660, 140, 2060, 420), (150, 112, 76), dict(edge=2)),
              (rect(1676, 156, 2044, 404), (196, 170, 120))]
    r = random.Random(980)
    for i in range(7):
        x, y = 1700 + (i % 4) * 86, 176 + (i // 4) * 110
        parts.append((rect(x, y, x + 64, y + 84), (244, 240, 226), dict(edge=1)))
    return Sprite(stack_d(w, h, parts, seed=981), "biuro50-sciana", rim=0, clean=False, pad=0)


@lru_cache(None)
def biurko50():
    """Dębowe biurko (600 × 300): blat na y = BIURKO_BLAT, szuflady."""
    w, h = 600, 300
    parts = [(rect(0, 20, w, 50), (150, 110, 72), dict(edge=2)), (rect(20, 50, 220, 300), (130, 94, 62), dict(edge=2)), (rect(380, 50, 580, 300), (130, 94, 62), dict(edge=2))]
    for y in (80, 150, 220):
        parts += [(rect(36, y, 204, y + 56), (140, 102, 68), dict(edge=1)), (rect(396, y, 564, y + 56), (140, 102, 68), dict(edge=1)), (rect(110, y + 24, 130, y + 30), GOLD),
                  (rect(470, y + 24, 490, y + 30), GOLD)]
    return Sprite(stack(w, h, parts, seed=984), "biurko50", rim=2, clean=False, crop=False)


BIURKO_BLAT = 20


@lru_cache(None)
def teczka50(otwarta=False):
    """Teczka kandydata na Harvard (zamknięta 230 × 170, otwarta 440 × 170): napis HARVARD na okładce — lektor mówi
    „Harvard” w chwili, gdy rekruter ją otwiera (Wytyczne 1.32: nazwa z lektora czytelna w kadrze)."""
    w, h = (440, 170) if otwarta else (230, 170)
    c = (222, 192, 120)
    napis = (120, 30, 36)  # karmazyn Harvardu
    parts = [(rect(0, 10, 220, h), c, dict(edge=2)), (rect(14, 0, 90, 16), c, dict(edge=2)), _tekst("HARVARD", 35, (110, 74), napis),
             _tekst("BUSINESS SCHOOL", 19, (110, 116), napis)]
    if otwarta:
        parts += [(rect(220, 10, 440, h), _shade(c, 1.05), dict(edge=2)), (rect(240, 24, 420, h - 14), (246, 244, 236))] + [(rect(256, 40 + 16 * i, 400, 44 + 16 * i), (120, 120, 120)) for i in range(6)]
    return Sprite(stack(w, h, parts, seed=986 + otwarta), f"teczka50-{otwarta}", rim=2, clean=False)


@lru_cache(None)
def plik_dok():
    """Gruby plik dokumentów (240 × 130)."""
    w, h = 240, 130
    parts = [(rect(4 + (i % 3) * 3, h - 10 - i * 8, 230 - (i % 2) * 4, h - i * 8), (246, 242, 230) if i % 2 else (236, 230, 214), dict(edge=1)) for i in range(14)]
    parts.append((rect(100, 0, 120, h), (190, 60, 50)))
    return Sprite(stack(w, h, parts, seed=988), "plik-dok", rim=2, clean=False)


@lru_cache(None)
def stos_teczek():
    w, h = 460, 230
    r = random.Random(990)
    parts = []
    for i in range(12):
        x = 20 + r.uniform(-14, 30)
        parts.append((rect(x, h - 18 - i * 17, x + 400 + r.uniform(-20, 20), h - i * 17), (222, 192, 120) if i % 2 else (200, 170, 110), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=991), "stos-teczek", rim=2, clean=False)


@lru_cache(None)
def smiglo():
    """Łopaty wentylatora sufitowego widziane z boku (420 × 40) — scena ściska je w poziomie, kiedy się obracają."""
    w, h = 420, 40
    parts = [(poly([(0, 14), (200, 8), (220, 26), (0, 30)]), (150, 112, 76), dict(edge=2)), (poly([(420, 14), (220, 8), (200, 26), (420, 30)]), (140, 104, 70), dict(edge=2)),
             (ell(210, 20, 24, 18), (60, 60, 64))]
    return Sprite(stack(w, h, parts, seed=993), "smiglo", rim=2, clean=False)


@lru_cache(None)
def sprezyna():
    w, h = 80, 200
    def zw(d, s):
        pts = [((40 + 30 * (1 if i % 2 else -1)) * s, (10 + i * 15) * s) for i in range(13)]
        d.line(pts, fill=255, width=int(7 * s), joint="curve")
    return Sprite(stack(w, h, [(zw, (170, 170, 176), dict(kind="gladki"))], seed=995), "sprezyna", rim=2, clean=False)


# ---------- Columbia 1950: korytarz pod salą i sala wykładowa ----------

@lru_cache(None)
def korytarz_col():
    """Korytarz Columbii (2200 × 820): ceglana ściana nad boazerią, lampy, drzwi sali z okienkami w środku (KOR_DRZWI)."""
    w, h = 2200, 820
    parts = [(rect(0, 0, w, h), (170, 110, 84), dict(edge=0, shade=0.12, contrast=0.8)), (rect(0, 480, w, h), (110, 80, 58), dict(edge=2)), (rect(0, 470, w, 486), (176, 150, 96))]
    for y in range(0, 470, 30):
        parts.append((rect(0, y, w, y + 3), (140, 90, 70)))
    for x in range(30, w, 150):
        parts.append((rect(x, 510, x + 110, 790), (122, 90, 66), dict(edge=2)))
    parts += [(rect(300, 160, 640, 400), (150, 112, 76), dict(edge=2)), (rect(316, 176, 624, 384), (196, 170, 120))]
    for i in range(5):
        parts.append((rect(336 + i * 56, 196 + (i % 2) * 70, 380 + i * 56, 260 + (i % 2) * 70), (244, 240, 226)))
    return Sprite(stack_d(w, h, parts, seed=1000), "korytarz-col", rim=0, clean=False, pad=0)


@lru_cache(None)
def sala_col():
    """Sala wykładowa (2200 × 820): zielona tablica przez środek, wysokie okna po bokach, katedra."""
    w, h = 2200, 820
    parts = [(rect(0, 0, w, h), (214, 204, 180), dict(edge=0, shade=0.12, contrast=0.6)), (rect(0, 540, w, h), (120, 88, 62), dict(edge=2)),
             (rect(560, 120, 1640, 480), (110, 80, 58), dict(edge=3)), (rect(576, 136, 1624, 464), (46, 64, 56), dict(kind="gnieciony", contrast=0.7)),
             (rect(560, 470, 1640, 486), (150, 112, 76))]
    for x in (120, 1880):
        parts += [(rect(x - 12, 80, x + 212, 460), (110, 80, 58)), (rect(x, 92, x + 200, 448), (186, 206, 212))]
    return Sprite(stack_d(w, h, parts, seed=1002), "sala-col", rim=0, clean=False, pad=0)


@lru_cache(None)
def lawka_szkolna():
    """Ławka z pulpitem (640 × 240); pulpit na y = LAWKA_BLAT, siedzisko z tyłu."""
    w, h = 640, 240
    parts = [(poly([(0, 30), (640, 30), (630, 60), (10, 60)]), (150, 112, 76), dict(edge=2)), (rect(20, 60, 620, 200), (130, 94, 62), dict(edge=2)),
             (rect(40, 200, 60, 240), (90, 66, 46)), (rect(580, 200, 600, 240), (90, 66, 46))]
    return Sprite(stack(w, h, parts, seed=1004), "lawka-szkolna", rim=2, clean=False, crop=False)


LAWKA_BLAT = 30


@lru_cache(None)
def ksiazka_wb():
    """Zaczytana książka (130 × 170) z nazwiskiem autora na okładce."""
    w, h = 130, 170
    parts = [(rect(4, 4, 126, 166), (60, 80, 120), dict(edge=2)), (rect(4, 4, 18, 166), (40, 56, 90)), _tekst("BENJAMIN", 16, (72, 42), (236, 220, 170)),
             _tekst("GRAHAM", 25, (72, 72), (236, 220, 170)), (rect(30, 100, 114, 104), (236, 220, 170))]
    return Sprite(stack(w, h, parts, seed=1006), "ksiazka-wb", rim=2, clean=False)


@lru_cache(None)
def skrzydlo_drzwi(okienko=True):
    """Skrzydło drzwi wahadłowych sali (180 × 500) z okrągłym okienkiem."""
    w, h = 180, 500
    parts = [(rect(0, 0, w, h), (120, 86, 60), dict(edge=2)), (rect(20, 300, 160, 480), (130, 94, 66), dict(edge=1))]
    if okienko:
        parts += [(ell(90, 140, 56, 56), (176, 150, 96)), (ell(90, 140, 46, 46), (200, 214, 214), dict(kind="gladki"))]
    im = stack(w, h, parts, seed=1008 + okienko)
    if okienko:  # szybka okienka półprzezroczysta: przez nią widać to, co za drzwiami (za_drzwiami_col)
        a = np.asarray(im.getchannel("A")).astype(np.float32)
        yy, xx = np.mgrid[0:h, 0:w]
        a[(xx - 90) ** 2 + (yy - 140) ** 2 < 46 ** 2] *= 0.18
        im.putalpha(Image.fromarray(a.astype(np.uint8)))
    return Sprite(im, f"skrzydlo-drzwi-{okienko}", rim=2, clean=False, crop=False)


@lru_cache(None)
def drzewo_wb(v=0):
    """Drzewo przy ulicy (340 × 520): pień i korona z kółek; v — kształt i barwa (klon, dąb, młode drzewko)."""
    r = random.Random(1020 + v)
    w, h = 340, 520
    kol = [(92, 130, 78), (110, 140, 70), (80, 116, 84)][v % 3]
    pts = [(170 + r.uniform(-110, 110), 160 + r.uniform(-110, 90)) for _ in range(9)]
    parts = [(poly([(156, 520), (184, 520), (178, 250), (162, 250)]), (110, 82, 60), dict(edge=2)), (_kolka(pts, 70 - 10 * (v == 2)), kol, dict(edge=2, kind="gnieciony", contrast=1.3))]
    return Sprite(stack(w, h, parts, seed=1021 + v), f"drzewo-wb-{v}", rim=2, clean=False)


@lru_cache(None)
def trawnik(w=2200, h=240, kolor=(108, 142, 82)):
    """Trawnik z chodnikiem i jezdnią (2200 × 240): pas trawy, chodnik, krawężnik, asfalt."""
    parts = [(rect(0, 0, w, 90), kolor, dict(shade=0.12, kind="gnieciony", contrast=0.8)), (rect(0, 90, w, 150), (184, 178, 166), dict(edge=2)),
             (rect(0, 150, w, 164), (150, 146, 140)), (rect(0, 164, w, h), (84, 84, 88), dict(shade=0.1))]
    for x in range(0, w, 120):
        parts.append((rect(x, 90, x + 3, 150), (150, 146, 140)))
    return Sprite(stack_d(w, h, parts, seed=1024), f"trawnik-{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def magazyn():
    """Magazyn z twarzą siwego pana w okularach na okładce — bez winiety (260 × 340)."""
    w, h = 260, 340
    parts = [(rect(2, 2, w - 2, h - 2), (236, 230, 214), dict(kind="gladki", edge=2)), (rect(14, 60, w - 14, h - 14), (196, 120, 90)),
             (ell(130, 190, 62, 74), SKORA), (poly([(70, 160), (80, 116), (130, 104), (184, 116), (192, 160), (176, 140), (86, 140)]), (242, 240, 234)),
             (rect(84, 168, 124, 196), (60, 50, 46)), (rect(136, 168, 176, 196), (60, 50, 46)), (rect(90, 172, 118, 192), (200, 214, 220)),
             (rect(142, 172, 170, 192), (200, 214, 220)), (poly([(60, 340), (90, 262), (170, 262), (200, 340)]), (132, 60, 52)), (rect(20, 18, 240, 46), (180, 40, 40))]
    return Sprite(stack(w, h, parts, seed=1026), "magazyn", rim=2, clean=False)


@lru_cache(None)
def gwiazda_wb():
    w = h = 40
    parts = [(poly([(20 + (18 if k % 2 == 0 else 7) * math.cos(math.radians(-90 + k * 36)), 20 + (18 if k % 2 == 0 else 7) * math.sin(math.radians(-90 + k * 36)))
                    for k in range(10)]), (252, 236, 170), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=1028), "gwiazda-wb", rim=2, clean=False)


@lru_cache(None)
def ksiezyc_wb():
    """Papierowy sierp księżyca na nitce (160 × 160): kremowy, z dwiema plamkami."""
    w = h = 160
    im = stack(w, h, [(ell(80, 80, 70, 70), (244, 236, 200), dict(kind="gladki", edge=2)), (ell(60, 64, 10, 8), (226, 214, 176)),
                      (ell(70, 110, 7, 6), (226, 214, 176))], seed=1030)
    a = np.asarray(im.getchannel("A")).copy()
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).ellipse([42, -6, 186, 138], fill=255)  # wycięcie sierpa
    a[np.asarray(m) > 0] = 0
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "ksiezyc-wb", rim=2, clean=False)


@lru_cache(None)
def posadzka_wb(rodzaj="parkiet"):
    """Posadzka przed lalkami (2200 × 260): parkiet giełdy (szare płyty z rozsypanymi kartkami), deski biura, kafle zakładu."""
    w, h = 2200, 260
    r = random.Random(1032)
    if rodzaj == "parkiet":
        parts = [(rect(0, 0, w, h), (120, 116, 110), dict(edge=0, shade=0.15))]
        for x in range(0, w, 180):
            parts.append((rect(x, 0, x + 3, h), (96, 92, 88)))
        for _ in range(40):
            x, y = r.uniform(20, w - 60), r.uniform(10, h - 30)
            parts.append((poly([(x, y), (x + 44, y + r.uniform(-6, 6)), (x + 46, y + 28), (x + 2, y + 30)]), (236, 232, 220)))
    elif rodzaj == "kafle":
        parts = [(rect(0, 0, w, h), (236, 234, 226), dict(edge=0, shade=0.12))]
        for i, x in enumerate(range(0, w, 40)):
            for j, y in enumerate(range(0, h, 40)):
                if (i + j) % 2:
                    parts.append((rect(x, y, x + 40, y + 40), (40, 40, 44)))
    else:
        parts = [(rect(0, 0, w, h), (132, 98, 70), dict(edge=0, shade=0.15))]
        for y in range(0, h, 26):
            parts.append((rect(0, y, w, y + 2), (104, 76, 54)))
    return Sprite(stack_d(w, h, parts, seed=1033), f"posadzka-{rodzaj}", rim=0, clean=False, pad=0)


@lru_cache(None)
def tablica_cenowa(txt):
    """Metka z ceną na sznurku (wisi na wieżowcu w wózku): biały karton z dziurką i czerwonym napisem."""
    f = ImageFont.truetype(FONT_PL, 40, index=PL_IDX)
    tw = int(f.getlength(txt))
    w, h = tw + 60, 80
    parts = [(poly([(0, 14), (14, 0), (w, 0), (w, h), (14, h), (0, h - 14)]), (246, 242, 230), dict(edge=2)), (ell(20, h / 2, 6, 6), (90, 80, 70)),
             _tekst(txt, 40, (w / 2 + 12, h / 2), (190, 40, 40))]
    return Sprite(stack(w, h, parts, seed=1035 + len(txt)), f"metka-{txt}", rim=2, clean=False)


@lru_cache(None)
def filar_wb(kolor=(118, 84, 60), w=120, h=820):
    w, h = int(round(w)), int(round(h))
    """Filar ściany działowej (szerokość 120): łączy dwie dekoracje w jednym świecie (pokój | korytarz, korytarz | sala)."""
    parts = [(rect(0, 0, w, h), kolor, dict(edge=2, shade=0.15)), (rect(0, 0, 10, h), _shade(kolor, 0.8)), (rect(w - 10, 0, w, h), _shade(kolor, 0.8))]
    return Sprite(stack(w, h, parts, seed=1040), f"filar-{kolor}", rim=2, clean=False, pad=0)


@lru_cache(None)
def za_drzwiami_col():
    """Kawałek sali widziany przez okienka drzwi z korytarza (300 × 420): kremowa ściana, zielona tablica z kredą."""
    w, h = 300, 420
    parts = [(rect(0, 0, w, h), (214, 204, 180), dict(edge=0, shade=0.12)), (rect(0, 60, w, 300), (110, 80, 58)), (rect(0, 72, w, 288), (46, 64, 56)),
             (_band((40, 120), (150, 132), 3), (232, 232, 222)), (_band((50, 170), (210, 160), 3), (232, 232, 222)),
             (_band((40, 220), (120, 226), 3), (232, 232, 222))]
    return Sprite(stack(w, h, parts, seed=1042), "za-drzwiami-col", rim=0, clean=False, pad=0)


@lru_cache(None)
def plama_wb():
    """Biały prostokąt (64 × 36) — barwę daje tint (wnętrze za otwartymi drzwiami, smuga)."""
    return Sprite(Image.new("RGBA", (64, 36), (255, 255, 255, 255)), "plama-wb", rim=0, clean=False, pad=0)


# ---------- akt II: sala Grahama 1951 (graham) — katedra pod tablicą, most kredą ----------

KREDA = (232, 232, 222)


@lru_cache(None)
def katedra():
    """Drewniana katedra pod prawą częścią tablicy (900 × 110): blat z listwą, płyciny frontu. Stoi w części sali, której
    akt I nie pokazał (kamery „columbia” i „przyjety” kończą się na x ≈ 2700 planu lalek)."""
    w, h = 900, 110
    c = (138, 100, 66)
    parts = [(rect(0, 0, w, 18), _shade(c, 1.12), dict(edge=2)), (rect(8, 18, w - 8, h), c, dict(edge=2, shade=0.15))]
    for x in range(30, w - 100, 145):
        parts.append((rect(x, 34, x + 112, h - 14), _shade(c, 0.9), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1100), "katedra", rim=2, clean=False, crop=False)


def _kreda_linie(d, s, linie, gr=9):
    for pts in linie:
        d.line([(x * s, y * s) for x, y in pts], fill=255, width=int(gr * s), joint="curve")


def _luk_kreda(x0, x1, y0, yg, n=14):
    """Łuk mostu od (x0, y0) do (x1, y0) ze szczytem na yg (półelipsa)."""
    cx, rx = (x0 + x1) / 2, (x1 - x0) / 2
    return [(cx - rx * math.cos(math.pi * i / n), y0 - (y0 - yg) * math.sin(math.pi * i / n)) for i in range(n + 1)]


MOST_FILARY = ((40, 120), (300, 380), (560, 640), (820, 900))  # filary mostu kredą (x od–do na arkuszu 940 × 430)
MOST_POMOST = (132, 168)  # pomost: góra i dół na arkuszu (ciężarówka jedzie po y = 132)


@lru_cache(None)
def most_kreda(ozyl=False):
    """Masywny most narysowany kredą na tablicy (940 × 430): pomost z balustradą, cztery grube filary, łuki.
    ozyl=True — ten sam most „ożywiony”: wypełniony kamieniem, z kredowym konturem (Graham stuka w niego kredą)."""
    w, h = 940, 430
    g0, g1 = MOST_POMOST
    linie = [[(10, g0), (930, g0)], [(10, g1), (930, g1)], [(10, g0 - 34), (930, g0 - 34)]]
    linie += [[(x, g0 - 34), (x, g0)] for x in range(20, 930, 46)]
    for a, b in MOST_FILARY:
        linie += [[(a, g1), (a, 420)], [(b, g1), (b, 420)], [(a - 14, 420), (b + 14, 420)]]
        linie += [[(a + 10, y), (b - 10, y)] for y in range(g1 + 60, 420, 60)]
    for (a0, b0), (a1, b1) in zip(MOST_FILARY, MOST_FILARY[1:]):
        linie.append(_luk_kreda(b0, a1, 420, g1 + 40))
    parts = []
    if ozyl:
        kam = (150, 146, 138)
        parts.append((rect(10, g0, 930, g1), _shade(kam, 1.08), dict(edge=0)))
        for a, b in MOST_FILARY:
            parts.append((rect(a, g1, b, 420), kam, dict(edge=0, shade=0.15)))
        for (a0, b0), (a1, b1) in zip(MOST_FILARY, MOST_FILARY[1:]):
            parts.append((poly([(b0, g1)] + _luk_kreda(b0, a1, 420, g1 + 40) + [(a1, g1)]), _shade(kam, 0.94), dict(edge=0)))
    parts.append((lambda d, s: _kreda_linie(d, s, linie), KREDA, dict(kind="gladki", rough=0.8)))
    return Sprite(stack(w, h, parts, seed=1102 + ozyl), f"most-kreda-{ozyl}", rim=0, clean=False, crop=False)


@lru_cache(None)
def ciezarowka_kreda():
    """Malutka ciężarówka kredą (200 × 120, przodem w prawo): skrzynia, kabina, dwa koła — wypełniona, z konturem."""
    w, h = 200, 120
    linie = [[(8, 18), (120, 18), (120, 88), (8, 88), (8, 18)], [(120, 40), (160, 40), (190, 66), (190, 88), (120, 88)],
             [(130, 48), (156, 48), (174, 66), (130, 66), (130, 48)]]
    parts = [(rect(8, 18, 120, 88), (196, 92, 70), dict(edge=0)), (poly([(120, 40), (160, 40), (190, 66), (190, 88), (120, 88)]), (220, 190, 90)),
             (lambda d, s: _kreda_linie(d, s, linie, 6), KREDA, dict(kind="gladki", rough=0.6)),
             (ell(44, 96, 18, 18), (60, 60, 64)), (ell(160, 96, 18, 18), (60, 60, 64)), (ell(44, 96, 7, 7), KREDA), (ell(160, 96, 7, 7), KREDA)]
    return Sprite(stack(w, h, parts, seed=1104), "ciezarowka-kreda", rim=1, clean=False, crop=False)


@lru_cache(None)
def kreda_patyk():
    """Kawałek kredy (60 × 18) — leży na półce tablicy albo w dłoni Grahama."""
    w, h = 60, 18
    parts = [(rect(2, 3, w - 2, h - 3), KREDA, dict(kind="gladki", edge=1)), (rect(w - 12, 3, w - 2, h - 3), _shade(KREDA, 0.9))]
    return Sprite(stack(w, h, parts, seed=1106), "kreda-patyk", rim=1, clean=False)


@lru_cache(None)
def monety_stos(n=4):
    """Stosik monet (dziesięciocentówki) widziany z boku (70 × 14·n): n krążków jeden na drugim."""
    w, h = 70, 14 * n + 4
    parts = []
    for i in range(n):
        y = h - 2 - 14 * (i + 1)
        parts += [(rect(4 + (i % 2) * 2, y, 64 + (i % 2) * 2, y + 13), (176, 176, 172), dict(kind="gladki", edge=1)),
                  (rect(8 + (i % 2) * 2, y + 4, 60 + (i % 2) * 2, y + 6), (214, 214, 208))]
    return Sprite(stack(w, h, parts, seed=1108 + n), f"monety-stos-{n}", rim=1, clean=False)



# ---------- akt II: siedziba GEICO w Waszyngtonie, zimowa sobota 1951 (geico_drzwi, zamkniete, wozny) ----------

GEICO_DRZWI = (260, 880, 480, 1274)  # otwór drzwi na arkuszu fasady (x0, y0, x1, y1)
GEICO_SZYLD = (370, 800)  # środek pasa pod szyld nad portalem (arkusz fasady)


@lru_cache(None)
def geico_fasada():
    """Fasada siedziby ubezpieczalni (1100 × 1300): jasny wapień w poziome fugi, cokół, portal z wyciętym otworem drzwi
    (GEICO_DRZWI; skrzydło, hol i lalki we wnętrzu stoją za fasadą), gzyms nad parterem ze śniegiem, okna parteru i dwóch
    pięter z zaspami na parapetach."""
    w, h = 1100, 1300
    kam = (198, 192, 180)
    parts = [(rect(0, 0, w, h), kam, dict(edge=0, shade=0.1, contrast=0.7))]
    for y in range(40, h - 120, 44):
        parts.append((rect(0, y, w, y + 3), _shade(kam, 0.84)))
    parts.append((rect(0, h - 120, w, h), _shade(kam, 0.8), dict(edge=2)))
    x0, y0, x1, y1 = GEICO_DRZWI
    parts += [(rect(x0 - 50, y0 - 140, x1 + 50, h), _shade(kam, 0.9), dict(edge=3)), (rect(x0 - 24, y0 - 30, x1 + 24, h), _shade(kam, 1.05), dict(edge=2)),
              (rect(x0, y0, x1, y1), (46, 40, 38), dict(edge=0, kind="gladki")), (rect(x0 - 40, h - 26, x1 + 40, h), _shade(kam, 0.75), dict(edge=2))]

    def okno(x, y, ow, oh):
        parts.extend([(rect(x - 10, y - 10, x + ow + 10, y + oh + 14), _shade(kam, 0.78), dict(edge=2)), (rect(x, y, x + ow, y + oh), (62, 70, 84), dict(kind="gladki")),
                      (rect(x + ow / 2 - 3, y, x + ow / 2 + 3, y + oh), _shade(kam, 0.86)),
                      (rect(x - 14, y + oh + 6, x + ow + 14, y + oh + 22), (244, 246, 250), dict(edge=1))])
    for x in (640, 860):
        okno(x, 780, 150, 250)
    for y in (90, 380):
        for x in (90, 330, 640, 880):
            okno(x, y, 130, 200)
    parts += [(rect(0, 660, w, 692), _shade(kam, 1.08), dict(edge=2)), (rect(0, 646, w, 664), (244, 246, 250), dict(edge=1))]
    im = stack_d(w, h, parts, seed=1120)
    a = np.asarray(im.getchannel("A")).copy()  # otwór drzwi wycięty: za nim skrzydło, hol i lalki we wnętrzu
    a[y0:y1, x0:x1] = 0
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "geico-fasada", rim=0, clean=False, pad=0, crop=False)


GEICO_KLAMKA = (190, 205)  # klamka na arkuszu skrzydła


@lru_cache(None)
def drzwi_geico():
    """Skrzydło drzwi wejściowych (220 × 394): ciemny dąb, matowa szyba w górnej połowie, mosiężna klamka po prawej."""
    w, h = 220, 394
    c = (92, 62, 44)
    parts = [(rect(0, 0, w, h), c, dict(edge=2)), (rect(22, 22, w - 22, 186), (178, 190, 198), dict(kind="gladki")),
             (rect(22, 212, w - 22, h - 22), _shade(c, 1.1), dict(edge=1)), (ell(GEICO_KLAMKA[0], GEICO_KLAMKA[1], 12, 12), GOLD, dict(edge=1)),
             (rect(GEICO_KLAMKA[0] - 30, GEICO_KLAMKA[1] - 4, GEICO_KLAMKA[0], GEICO_KLAMKA[1] + 4), GOLD)]
    return Sprite(stack(w, h, parts, seed=1122), "drzwi-geico", rim=2, clean=False, crop=False)


@lru_cache(None)
def szyld_geico():
    """Szyld nad wejściem (520 × 110): ciemnozielona płyta w mosiężnej ramce, nazwa GEICO jasnymi literami — sama nazwa,
    bez znaku firmowego (KARTA, zasady obrazu)."""
    w, h = 520, 110
    parts = [(rect(0, 0, w, h), (176, 140, 70), dict(edge=2)), (rect(9, 9, w - 9, h - 9), (40, 70, 56), dict(kind="gladki")),
             (glyphs("G E I C O", 60, FONT_PL, PL_IDX, (w / 2, h / 2 + 3), "mm"), (236, 222, 176), dict(kind="gladki", rough=0.4))]
    return Sprite(stack(w, h, parts, seed=1124), "szyld-geico", rim=2, clean=False)


@lru_cache(None)
def kartka_closed():
    """Kartka „CLOSED” (220 × 110) — zjeżdża na sznurku przed nos studenta."""
    w, h = 220, 110
    parts = [(rect(3, 3, w - 3, h - 3), (246, 242, 230), dict(kind="gladki", edge=3)),
             (glyphs("CLOSED", 42, FONT_PL, PL_IDX, (w / 2, h / 2 + 3), "mm"), (176, 36, 36), dict(kind="gladki", rough=0.5))]
    return Sprite(stack(w, h, parts, seed=1126), "kartka-closed", rim=2, clean=False)


@lru_cache(None)
def zaspa_wb(v=0):
    """Pas zaspy śnieżnej (600 × 70) pod ścianą i na krawędzi chodnika."""
    w, h = 600, 70
    r = random.Random(1128 + v)
    pts = [(0, h)] + [(x, h - 24 - r.uniform(0, 30)) for x in range(0, w + 1, 40)] + [(w, h)]
    return Sprite(stack(w, h, [(poly(pts), (242, 245, 250), dict(kind="gladki", edge=1, shade=0.12))], seed=1129 + v), f"zaspa-{v}", rim=1, clean=False)


LALKI.update({
    # GEICO 1951: woźny w uniformie i czapce (w 1996 ten sam, siwy), pracownik z szóstego piętra w koszuli z szelkami
    "wb_wozny": dict(fryzura="krotkie", wlosy=(92, 82, 72), wasy=True, kapelusz="czapka", kapelusz_kolor=(60, 68, 92), stroj="kamizelka",
                     gora=(82, 90, 112), dol=(82, 90, 112), koszula=(224, 220, 206), krawat=None, buty=(40, 34, 30), szer=1.06, nogi=-8),
    "wb_dyrektor": dict(fryzura="zaczesane", wlosy=(76, 64, 54), stroj="koszula", gora=(240, 238, 230), dol=(70, 66, 72),
                        koszula=(240, 238, 230), krawat=(64, 84, 132), szelki=(92, 62, 48), buty=(36, 30, 28), szer=1.0,
                        podwiniete=True),
})


# ---------- akt II: biuro na szóstym piętrze GEICO, 1951 (szoste_pietro) — orzech, krem w pasy, bordowe zasłony ----------

ORZECH = (104, 68, 44)  # boazeria z orzecha
BORDO = (116, 38, 42)  # zasłony
MOSIADZ = (196, 160, 90)
B6_X0, B6_Y0 = -360, -240  # lewy górny róg arkusza ściany w kadrze (arkusz 2000 × 940, 1 px arkusza = 1 px kadru)
B6_OKNO = (700, 140, 1060, 560)  # okno w kadrze (x0, y0, x1, y1): szyby wycięte
B6_SZPROS = 336  # środek poprzeczki okna (y w kadrze)
B6_DRZWI = (147, 330, 354, 700)  # otwór drzwi w kadrze (skrzydło drzwi_geico 220 × 394 w wysokości 370)


@lru_cache(None)
def biuro6_sciana():
    """Ściana biura na szóstym piętrze (2000 × 940; 1 px arkusza = 1 px kadru na planie ściany): kremowa tapeta w pasy nad
    boazerią z orzecha, listwa krzesłowa, cokół; okno w ościeżu z orzecha, z białą ramą, poprzeczką, szprosem
    i parapetem — szyby wycięte (za nimi zimowe niebo, Kapitol i dachy), dwie smugi odblasku; z lewej otwór drzwi na
    korytarz (wycięty: skrzydło, korytarz i lalki w drzwiach stoją za ścianą) w opasce z orzecha, nad nim matowe
    nadświetle ze złotym napisem „GEICO · 6” (to samo miejsce, szóste piętro)."""
    w, h = 2000, 940
    U = lambda x: x - B6_X0  # noqa: E731
    V = lambda y: y - B6_Y0  # noqa: E731
    krem = (222, 206, 172)
    parts = [(rect(0, 0, w, h), krem, dict(edge=0, shade=0.1, contrast=0.6))]
    for x in range(0, w, 56):
        parts.append((rect(x, 0, x + 18, V(450)), _shade(krem, 0.93)))
    parts += [(rect(0, V(450), w, h), ORZECH, dict(edge=0, shade=0.12)), (rect(0, V(444), w, V(466)), _shade(ORZECH, 1.22), dict(edge=2))]
    for x in range(14, w, 170):
        parts += [(rect(x, V(488), x + 142, V(636)), _shade(ORZECH, 0.84), dict(edge=2)), (rect(x + 10, V(498), x + 132, V(626)), _shade(ORZECH, 1.08), dict(edge=1))]
    parts.append((rect(0, V(652), w, h), _shade(ORZECH, 0.68), dict(edge=2)))
    # okno: lambrekin z orzecha, ościeże, biała rama z poprzeczką i szprosem, parapet
    x0, y0, x1, y1 = B6_OKNO
    cx = (x0 + x1) / 2
    rama = (236, 230, 214)
    parts += [(rect(U(x0 - 34), V(y0 - 34), U(x1 + 34), V(y1 + 6)), _shade(ORZECH, 0.92), dict(edge=3)),
              (rect(U(x0 - 6), V(y0 - 6), U(x1 + 6), V(y1)), rama, dict(edge=2)),
              (rect(U(x0 - 60), V(y0 - 74), U(x1 + 60), V(y0 - 30)), _shade(ORZECH, 1.1), dict(edge=3)),
              (rect(U(x0 - 46), V(y1), U(x1 + 46), V(y1 + 24)), _shade(ORZECH, 1.2), dict(edge=2))]
    # drzwi: opaska z orzecha, nadświetle z napisem
    d0, e0, d1, e1 = B6_DRZWI
    parts += [(rect(U(d0 - 24), V(e0 - 112), U(d1 + 24), V(e1)), _shade(ORZECH, 0.8), dict(edge=3)),
              (rect(U(d0), V(e0 - 92), U(d1), V(e0 - 14)), (204, 208, 204), dict(kind="gladki", edge=1)),
              (glyphs("GEICO · 6", 34, FONT_PL, PL_IDX, (U((d0 + d1) / 2), V(e0 - 52)), "mm"), (196, 150, 62), dict(kind="gladki", rough=0.4))]
    im = stack_d(w, h, parts, seed=1140)
    a = np.asarray(im.getchannel("A")).copy()
    rgb = np.asarray(im.convert("RGB")).copy()
    # szyby: cztery tafle między ramą (16 px), poprzeczką (14 px) i szprosem (10 px) — wycięte; dwie smugi odblasku
    yy, xx = np.mgrid[0:h, 0:w]
    tafle = np.zeros((h, w), bool)
    for (px0, px1) in ((x0 + 16, cx - 5), (cx + 5, x1 - 16)):
        for (py0, py1) in ((y0 + 16, B6_SZPROS - 7), (B6_SZPROS + 7, y1 - 16)):
            tafle[int(V(py0)):int(V(py1)), int(U(px0)):int(U(px1))] = True
    a[tafle] = 0
    for c0 in (U(x0) + V(y0) + 120, U(x0) + V(y0) + 360):
        smuga = tafle & (xx + yy > c0) & (xx + yy < c0 + 46)
        a[smuga] = 34
        rgb[smuga] = (255, 255, 255)
    a[V(e0):V(e1), U(d0):U(d1)] = 0  # otwór drzwi
    im = Image.fromarray(np.dstack([rgb, a]).astype(np.uint8), "RGBA")
    return Sprite(im, "biuro6-sciana", rim=0, clean=False, pad=0, crop=False)


ZEGAR6 = (180, 460)  # arkusz zegara z wahadłem
ZEGAR6_TARCZA = (90, 112, 66)  # środek i promień tarczy na arkuszu
ZEGAR6_OKNO = (40, 208, 140, 404)  # okienko wahadła na arkuszu (wycięte: za nim ciemne wnętrze skrzynki i wahadło)
ZEGAR6_OS = (90, 196)  # zawieszenie wahadła na arkuszu


@lru_cache(None)
def zegar6():
    """Zegar ścienny z wahadłem (180 × 460): skrzynka z ciemnego orzecha z frontonem, mosiężna obwódka kremowej tarczy
    z kreskami godzin (wskazówki rysuje scena), przeszklone okienko wahadła wycięte (wahadło i ciemne wnętrze za skrzynką),
    cokół z sopelkiem."""
    w, h = ZEGAR6
    c = _shade(ORZECH, 0.78)
    tx, ty, tr = ZEGAR6_TARCZA
    o0, p0, o1, p1 = ZEGAR6_OKNO
    parts = [(poly([(4, 40), (90, 0), (176, 40)]), c, dict(edge=2)), (rect(10, 36, 170, 424), c, dict(edge=2, shade=0.14)),
             (rect(26, 196, 154, 414), _shade(c, 1.18), dict(edge=2)), (ell(tx, ty, tr + 12, tr + 12), MOSIADZ, dict(edge=2)),
             (ell(tx, ty, tr, tr), (246, 240, 222), dict(kind="gladki")), (rect(20, 424, 160, 446), c, dict(edge=2)),
             (poly([(70, 446), (110, 446), (90, 460)]), c, dict(edge=1))]
    for k in range(12):
        an = math.radians(k * 30)
        r_ = 5 if k % 3 else 8
        parts.append((ell(tx + (tr - 12) * math.sin(an), ty - (tr - 12) * math.cos(an), r_, r_), (40, 36, 34)))
    im = stack(w, h, parts, seed=1142)
    a = np.asarray(im.getchannel("A")).copy()
    a[p0:p1, o0:o1] = 0
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "zegar6", rim=2, clean=False, crop=False)


@lru_cache(None)
def wahadlo6():
    """Wahadło zegara (40 × 190): mosiężny pręt i soczewka; zawieszenie na środku górnej krawędzi."""
    w, h = 40, 190
    parts = [(rect(17, 0, 23, 160), (150, 120, 64)), (ell(20, 162, 18, 18), MOSIADZ, dict(edge=2)), (ell(15, 157, 6, 6), (236, 214, 150))]
    return Sprite(stack(w, h, parts, seed=1144), "wahadlo6", rim=2, clean=False, crop=False)


@lru_cache(None)
def zaslona6():
    """Bordowa zasłona (150 × 560) w fałdach, zebrana mosiężnym sznurem z chwostem; dla prawej strony scena odbija ją."""
    w, h = 150, 560
    parts = [(poly([(0, 0), (150, 0), (128, 300), (150, 560), (0, 560)]), BORDO, dict(edge=2, shade=0.15))]
    for i, x in enumerate(range(14, 140, 26)):
        parts.append((poly([(x, 0), (x + 10, 0), (x * 0.86 + 8, 300), (x + 10, 560), (x, 560), (x * 0.86, 300)]), _shade(BORDO, 0.78)))
    parts += [(rect(0, 290, 132, 304), MOSIADZ, dict(edge=1)), (poly([(120, 296), (134, 296), (140, 350), (114, 350)]), MOSIADZ, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1146), "zaslona6", rim=2, clean=False)


BIURKO6_BLAT = 20  # górna krawędź blatu na arkuszu biurka (rzeczy stoją dnem na tej linii)


@lru_cache(None)
def biurko6():
    """Biurko dyrektora z ciemnego orzecha (520 × 300): gruby blat z mosiężną listwą, dwie szafki z szufladami
    i mosiężnymi uchwytami, płycina pośrodku."""
    w, h = 520, 300
    c = _shade(ORZECH, 0.92)
    parts = [(rect(0, BIURKO6_BLAT, w, 56), _shade(c, 1.12), dict(edge=2)), (rect(0, 50, w, 56), MOSIADZ),
             (rect(14, 56, 178, 300), c, dict(edge=2, shade=0.14)), (rect(342, 56, 506, 300), c, dict(edge=2, shade=0.14)),
             (rect(178, 56, 342, 230), _shade(c, 0.82), dict(edge=2)), (rect(196, 76, 324, 210), _shade(c, 0.95), dict(edge=1))]
    for y in (84, 156, 228):
        for x in (28, 356):
            parts += [(rect(x, y, x + 136, y + 60), _shade(c, 1.06), dict(edge=1)), (rect(x + 53, y + 26, x + 83, y + 33), MOSIADZ)]
    return Sprite(stack(w, h, parts, seed=1148), "biurko6", rim=2, clean=False, crop=False)


@lru_cache(None)
def lampa6(swieci=False):
    """Lampka biurowa (130 × 150): mosiężna stopa i trzonek, klosz z zielonego szkła; świecąca — spód klosza jasny."""
    w, h = 130, 150
    parts = [(ell(65, 140, 46, 10), MOSIADZ, dict(edge=2)), (rect(60, 60, 70, 140), MOSIADZ, dict(edge=1)),
             (poly([(6, 66), (24, 26), (106, 26), (124, 66)]), (44, 104, 76), dict(edge=2, kind="gladki")),
             (rect(10, 62, 120, 72), (252, 238, 180) if swieci else (40, 70, 54), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=1150 + swieci), f"lampa6-{swieci}", rim=2, clean=False)


@lru_cache(None)
def raport6(v=0):
    """Kartka raportu ubezpieczalni (120 × 84): rubryki cyfr albo słupki wykresu (v 0 — tabela, 1 — słupki, 2 — notatki)."""
    w, h = 120, 84
    parts = [(rect(2, 2, w - 2, h - 2), (246, 242, 230), dict(kind="gladki", edge=2))]
    if v == 1:
        parts += [(rect(14 + 18 * i, 70 - 10 * i - 4 * (i % 2), 26 + 18 * i, 72), (60, 110, 80)) for i in range(5)]
    else:
        parts += [(rect(12, 12 + 11 * i, w - 16 - (14 * (i % 3) if v else 0), 15 + 11 * i), (90, 90, 110)) for i in range(6)]
        if v == 0:
            parts.append((rect(62, 10, 64, 74), (90, 90, 110)))
    return Sprite(stack(w, h, parts, seed=1152 + v), f"raport6-{v}", rim=2, clean=False)


@lru_cache(None)
def litera_z():
    """Litera „Z” wycięta z granatowego papieru (słownik znaków 1.20: sen) — unosi się nad głową śpiącego; ciemna, żeby
    odcięła się i od kremowej ściany, i od jasnego korytarza."""
    w, h = 90, 100
    parts = [(glyphs("Z", 92, FONT_PL, PL_IDX, (w / 2, h / 2 + 4), "mm"), (52, 58, 88), dict(kind="gladki", edge=3, rough=0.5))]
    return Sprite(stack(w, h, parts, seed=1154), "litera-z", rim=2, clean=False)


# ---------- akt II: gabinet Grahama na Wall Street, 1951 (za_darmo, odmowa) — łupkowy błękit, mahoń, zielona skóra,
# kość słoniowa; za łukowym oknem fasada z piaskowca, po ulicy jadą taksówka, sedany i autobus ----------

LUPEK = (92, 110, 128)  # ściany gabinetu
MAHON = (114, 52, 38)  # regał, biurko, drzwi, cokół
SKORA_GR = (52, 98, 76)  # zielona skóra fotela i blatu
KOSC = (234, 226, 204)  # gzyms, pilastry, opaski
PIASKOWIEC = (214, 192, 152)  # fasada po drugiej stronie ulicy
GR_X0, GR_Y0 = -360, -240  # lewy górny róg arkusza ściany (2000 × 940, 1 px arkusza = 1 px kadru na planie ściany)
GR_OKNO = (640, 130, 920, 590)  # okno: x0, wierzchołek łuku, x1, parapet (szyby wycięte)
GR_LUK = (780, 270, 140)  # łuk okna: środek i promień
GR_SZCZEBEL = 430  # poprzeczka dolnej części okna (y w kadrze)
GR_PILASTRY = (604, 956)  # osie pilastrów przy oknie
GR_DRZWI = (120, 320, 318, 700)  # otwór drzwi (skrzydło drzwi_gr 198 × 380 w wysokości 380)
GR_AKT = (1030, 186, 1214, 318)  # oprawiony akt akcji na ścianie nad fotelem Grahama


@lru_cache(None)
def gabinet_gr_sciana():
    """Ściana gabinetu Grahama (2000 × 940; 1 px arkusza = 1 px kadru na planie ściany): tynk w łupkowym błękicie,
    gzyms z ząbkami i listwa krzesłowa w kości słoniowej, ciemniejsza lamperia, mahoniowy cokół; okno zamknięte łukiem
    między dwoma żłobkowanymi pilastrami, w opasce z kluczem — szyby wycięte (za nimi fasada z piaskowca i ulica), białe
    szczebliny z wachlarzem w łuku, kamienny parapet, dwie smugi odblasku; z lewej otwór drzwi (wycięty) w opasce
    z trójkątnym naczółkiem; nad fotelem oprawiony akt akcji w złotej ramie (zielona gilosza)."""
    w, h = 2000, 940
    U = lambda x: x - GR_X0  # noqa: E731
    V = lambda y: y - GR_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), LUPEK, dict(edge=0, shade=0.1, contrast=0.6)),
             (rect(0, V(462), w, V(652)), _shade(LUPEK, 0.84), dict(edge=0, shade=0.1)),
             (rect(0, V(448), w, V(464)), KOSC, dict(edge=2)),
             (rect(0, V(652), w, h), _shade(MAHON, 0.8), dict(edge=2)),
             (rect(0, V(12), w, V(56)), KOSC, dict(edge=2)), (rect(0, V(2), w, V(16)), _shade(KOSC, 0.9), dict(edge=1))]
    for x in range(0, w, 22):
        parts.append((rect(x, V(56), x + 11, V(66)), _shade(KOSC, 0.92)))
    for cx in GR_PILASTRY:  # żłobkowane pilastry z głowicą i bazą
        parts += [(rect(U(cx - 17), V(66), U(cx + 17), V(652)), KOSC, dict(edge=2)),
                  (rect(U(cx - 25), V(66), U(cx + 25), V(90)), _shade(KOSC, 1.03), dict(edge=2)),
                  (rect(U(cx - 23), V(626), U(cx + 23), V(652)), _shade(KOSC, 1.03), dict(edge=2))]
        for dx in (-8, 0, 8):
            parts.append((rect(U(cx + dx - 1.5), V(100), U(cx + dx + 1.5), V(616)), _shade(KOSC, 0.82)))
    # okno: opaska z kluczem, rama (szyby wytnie maska), parapet
    x0, y0, x1, y1 = GR_OKNO
    lx, ly, lr = GR_LUK
    rama = (244, 241, 232)
    parts += [(rect(U(x0 - 24), V(ly), U(x1 + 24), V(y1)), KOSC, dict(edge=2)), (ell(U(lx), V(ly), lr + 24, lr + 24), KOSC, dict(edge=2)),
              (rect(U(x0), V(ly), U(x1), V(y1)), rama), (ell(U(lx), V(ly), lr, lr), rama),
              (poly([(U(lx - 15), V(y0 - 28)), (U(lx + 15), V(y0 - 28)), (U(lx + 20), V(y0 + 8)), (U(lx - 20), V(y0 + 8))]), _shade(KOSC, 0.94),
               dict(edge=2)),
              (rect(U(x0 - 34), V(y1), U(x1 + 34), V(y1 + 18)), _shade(KOSC, 0.96), dict(edge=2))]
    # drzwi: opaska z naczółkiem
    d0, e0, d1, e1 = GR_DRZWI
    dc = (d0 + d1) / 2
    parts += [(rect(U(d0 - 22), V(e0 - 22), U(d1 + 22), V(e1)), KOSC, dict(edge=2)),
              (poly([(U(d0 - 34), V(e0 - 20)), (U(d1 + 34), V(e0 - 20)), (U(dc), V(e0 - 76))]), KOSC, dict(edge=2)),
              (poly([(U(d0 - 12), V(e0 - 30)), (U(d1 + 12), V(e0 - 30)), (U(dc), V(e0 - 64))]), _shade(KOSC, 0.9))]
    # oprawiony akt akcji: złota rama, kremowy papier w zielonej giloszy, winieta, wiersze
    a0, b0, a1, b1 = GR_AKT
    parts += [(rect(U(a0), V(b0), U(a1), V(b1)), (196, 160, 84), dict(edge=2)),
              (rect(U(a0 + 12), V(b0 + 12), U(a1 - 12), V(b1 - 12)), (238, 232, 210), dict(kind="gladki", edge=1)),
              (rect(U(a0 + 20), V(b0 + 20), U(a1 - 20), V(b1 - 20)), (92, 140, 108), dict(kind="gladki")),
              (rect(U(a0 + 26), V(b0 + 26), U(a1 - 26), V(b1 - 26)), (240, 236, 218), dict(kind="gladki")),
              (ell(U((a0 + a1) / 2), V(b0 + 56), 18, 18), (92, 140, 108)),
              (rect(U(a0 + 44), V(b0 + 84), U(a1 - 44), V(b0 + 87)), (120, 116, 110)),
              (rect(U(a0 + 54), V(b0 + 93), U(a1 - 54), V(b0 + 96)), (120, 116, 110))]
    im = stack_d(w, h, parts, seed=1160)
    a = np.asarray(im.getchannel("A")).copy()
    rgb = np.asarray(im.convert("RGB")).copy()
    yy, xx = np.mgrid[0:h, 0:w]
    X, Y = xx + GR_X0, yy + GR_Y0  # współrzędne kadru
    m = 12  # szerokość ramy
    tafle = (((X - lx) ** 2 + (Y - ly) ** 2 <= (lr - m) ** 2) & (Y <= ly)) | ((X >= x0 + m) & (X <= x1 - m) & (Y >= ly) & (Y <= y1 - m))
    szczebel = (np.abs(X - lx) < 5) | (np.abs(Y - ly) < 6) | (np.abs(Y - GR_SZCZEBEL) < 6)
    for kat in (45, 135):  # promienie wachlarza w łuku
        r_ = math.radians(kat)
        szczebel |= (np.abs((X - lx) * math.sin(r_) + (Y - ly) * math.cos(r_)) < 4) & (Y <= ly)
    tafle &= ~szczebel
    a[tafle] = 0
    for c0 in (x0 + y0 + 230, x0 + y0 + 470):
        smuga = tafle & (X + Y > c0) & (X + Y < c0 + 44)
        a[smuga] = 34
        rgb[smuga] = (255, 255, 255)
    a[V(e0):V(e1), U(d0):U(d1)] = 0  # otwór drzwi
    im = Image.fromarray(np.dstack([rgb, a]).astype(np.uint8), "RGBA")
    return Sprite(im, "gabinet-gr-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def drzwi_gr():
    """Skrzydło drzwi gabinetu (198 × 380): mahoń, sześć płycin, mosiężna gałka po prawej (zawias po lewej)."""
    w, h = 198, 380
    c = MAHON
    parts = [(rect(0, 0, w, h), c, dict(edge=2, shade=0.12))]
    for (py0, py1) in ((18, 110), (126, 250), (266, 362)):
        for (px0, px1) in ((18, 92), (106, 180)):
            parts += [(rect(px0, py0, px1, py1), _shade(c, 0.82), dict(edge=2)), (rect(px0 + 8, py0 + 8, px1 - 8, py1 - 8), _shade(c, 1.08), dict(edge=1))]
    parts += [(ell(178, 196, 9, 9), MOSIADZ, dict(edge=1)), (rect(172, 206, 184, 224), _shade(MOSIADZ, 0.8))]
    return Sprite(stack(w, h, parts, seed=1162), "drzwi-gr", rim=2, clean=False, crop=False)


REGAL_GR = (260, 560)  # arkusz regału


@lru_cache(None)
def regal_gr():
    """Regał z mahoniu (260 × 560): gzyms, cztery półki z książkami (grzbiety ze złotymi paskami, stosik leżących, jedna
    oparta ukośnie), na dole szafka z dwojgiem drzwiczek. Grzbiety rysowane wprost na arkuszu (Wytyczne 1.33)."""
    w, h = REGAL_GR
    c = MAHON
    przegrody = ((36, 140), (152, 246), (258, 352), (364, 458))
    parts = [(rect(8, 22, w - 8, h), _shade(c, 0.62), dict(shade=0.15)),
             (rect(0, 0, w, 26), _shade(c, 1.1), dict(edge=2)), (rect(4, 26, w - 4, 36), _shade(c, 0.9)),
             (rect(8, 22, 24, h), c, dict(edge=1)), (rect(w - 24, 22, w - 8, h), c, dict(edge=1))]
    for _, y in przegrody:
        parts.append((rect(16, y, w - 16, y + 12), c, dict(edge=1)))
    parts += [(rect(16, 470, w - 16, h - 14), c, dict(edge=2)), (rect(24, 480, 126, h - 24), _shade(c, 1.1), dict(edge=1)),
              (rect(134, 480, w - 24, h - 24), _shade(c, 1.1), dict(edge=1)), (ell(118, 515, 4, 4), MOSIADZ), (ell(142, 515, 4, 4), MOSIADZ),
              (rect(0, h - 14, w, h), _shade(c, 0.85), dict(edge=2))]

    def detale(d, im):
        r = random.Random(1164)
        kolory = [(124, 40, 36), (40, 54, 94), (48, 86, 60), (176, 130, 54), (180, 156, 116), (44, 40, 42), (222, 208, 172)]
        zloto = (214, 180, 96, 230)
        for i, (y0, y1) in enumerate(przegrody):
            x = 26.0
            while x < w - 34:
                c_ = _shade(r.choice(kolory), r.uniform(0.82, 1.06))
                if i == 1 and abs(x - 120) < 10:  # stosik leżących książek
                    for k in range(4):
                        bw = r.uniform(46, 62)
                        d.rectangle([x, y1 - 11 * (k + 1), x + bw, y1 - 11 * k - 1], fill=_shade(r.choice(kolory), 0.95) + (255,),
                                    outline=(30, 24, 22, 255))
                    x += 66
                    continue
                if i == 2 and abs(x - 170) < 9:  # książka oparta ukośnie
                    bh = (y1 - y0) * 0.78
                    d.polygon([(x, y1), (x + 13, y1), (x + 13 + bh * 0.34, y1 - bh * 0.94), (x + bh * 0.34, y1 - bh * 0.94)], fill=c_ + (255,),
                              outline=(30, 24, 22, 255))
                    x += 13 + bh * 0.34 + 2
                    continue
                bw, bh = r.uniform(9, 16), (y1 - y0) * r.uniform(0.62, 0.9)
                d.rectangle([x, y1 - bh, x + bw - 2, y1], fill=c_ + (255,), outline=_shade(c_, 0.62) + (255,))
                for yb in (y1 - bh + 7, y1 - 9):
                    d.line([(x + 2, yb), (x + bw - 4, yb)], fill=zloto, width=2)
                x += bw
    return Sprite(stack_d(w, h, parts, seed=1165, detale=detale), "regal-gr", rim=2, clean=False, crop=False)


@lru_cache(None)
def popiersie_gr():
    """Gipsowe popiersie brodatego filozofa (110 × 150) na regale Grahama — miłośnika klasyków: cokolik, udrapowane ramiona,
    głowa z brodą i lokami, profil w prawo."""
    w, h = 110, 150
    c = (232, 228, 216)
    parts = [(rect(30, 124, 82, 150), _shade(c, 0.9), dict(edge=2)), (rect(24, 118, 88, 128), c, dict(edge=1)),
             (poly([(12, 120), (24, 92), (56, 82), (90, 92), (100, 120)]), c, dict(edge=2, kind="gladki")),
             (poly([(30, 96), (62, 116), (58, 100), (84, 94)]), _shade(c, 0.88)),
             (rect(46, 70, 64, 90), _shade(c, 0.95)),
             (ell(56, 44, 24, 28), c, dict(edge=2, kind="gladki")), (poly([(76, 40), (88, 52), (78, 56)]), c),
             (poly([(40, 56), (76, 58), (72, 82), (56, 92), (42, 80)]), _shade(c, 0.93), dict(edge=1)),
             (ell(50, 24, 22, 12), _shade(c, 0.9))]
    im = stack(w, h, parts, seed=1166)
    d = ImageDraw.Draw(im)
    for (u_, v_) in ((44, 66), (52, 74), (60, 70), (48, 82), (62, 80)):  # loki brody
        d.arc([u_ - 5, v_ - 5, u_ + 5, v_ + 5], 0, 300, fill=(170, 164, 152, 230), width=2)
    d.line([(64, 42), (74, 42)], fill=(120, 116, 108, 230), width=2)  # oko w profilu
    return Sprite(im, "popiersie-gr", rim=2, clean=False)


BIURKO_GR_BLAT = 16  # linia, na której stoją rzeczy na blacie (środek widocznej skóry), na arkuszu biurka


@lru_cache(None)
def biurko_gr():
    """Biurko Grahama (560 × 300): blat z zielonej skóry widoczny z lekka z góry, mahoniowa krawędź z listwą, dwie szafki
    z szufladami i żłobkowanymi narożnikami, mosiężne uchwyty-kabłąki, płycina ze środkową szufladą, stopki-kule."""
    w, h = 560, 300
    c = MAHON
    parts = [(poly([(12, 4), (w - 12, 4), (w, 26), (0, 26)]), SKORA_GR, dict(edge=1, kind="gladki")),
             (poly([(26, 9), (w - 26, 9), (w - 18, 21), (18, 21)]), _shade(SKORA_GR, 1.18)),
             (poly([(30, 11), (w - 30, 11), (w - 24, 19), (24, 19)]), SKORA_GR),
             (rect(0, 26, w, 54), _shade(c, 1.08), dict(edge=2)), (rect(0, 46, w, 52), _shade(c, 0.8)),
             (rect(14, 54, 190, 286), c, dict(edge=2, shade=0.14)), (rect(w - 190, 54, w - 14, 286), c, dict(edge=2, shade=0.14)),
             (rect(190, 54, w - 190, 206), _shade(c, 0.8), dict(edge=2)), (rect(206, 66, w - 206, 104), _shade(c, 1.04), dict(edge=1)),
             (rect(206, 116, w - 206, 194), _shade(c, 0.94), dict(edge=1)), (rect(w / 2 - 14, 80, w / 2 + 14, 86), MOSIADZ)]
    for x in (14, 176, w - 190, w - 28):  # żłobkowane narożniki szafek
        parts += [(rect(x, 54, x + 14, 286), _shade(c, 1.12), dict(edge=1)), (rect(x + 6, 62, x + 8, 278), _shade(c, 0.78))]
    for y in (64, 138, 212):
        for x in (32, w - 172):
            parts += [(rect(x, y, x + 140, y + 64), _shade(c, 1.05), dict(edge=1)),
                      (poly([(x + 54, y + 26), (x + 86, y + 26), (x + 82, y + 38), (x + 58, y + 38)]), MOSIADZ, dict(edge=1))]
    for x in (40, 164, w - 164, w - 40):
        parts.append((ell(x, 290, 14, 10), _shade(c, 0.85), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1168), "biurko-gr", rim=2, clean=False, crop=False)


FOTEL_GR = (240, 460, 292)  # arkusz fotela Grahama: szerokość, wysokość, siedzisko (y od góry)


@lru_cache(None)
def fotel_gr():
    """Fotel Grahama z zielonej skóry (240 × 460): wysokie oparcie pikowane guzikami, obwiedzione mosiężnymi ćwiekami,
    zwinięte podłokietniki, mahoniowe nogi; siedzisko na y = 292."""
    w, h, sy = FOTEL_GR
    c = SKORA_GR
    obrys = [(26, 300), (22, 40), (48, 8), (120, 0), (192, 8), (218, 40), (214, 300)]
    parts = [(poly(obrys), c, dict(edge=2, shade=0.14))]
    for j, y in enumerate(range(46, 260, 44)):
        for x in range(60 + 22 * (j % 2), 190, 44):
            parts.append((ell(x, y, 5, 5), _shade(c, 0.62)))
    parts += [(rect(8, sy - 8, w - 8, sy + 30), _shade(c, 1.12), dict(edge=2)),
              (rect(2, 206, 48, sy + 4), _shade(c, 0.94), dict(edge=2)), (ell(25, 206, 23, 16), _shade(c, 1.08), dict(edge=2)),
              (rect(w - 48, 206, w - 2, sy + 4), _shade(c, 0.94), dict(edge=2)), (ell(w - 25, 206, 23, 16), _shade(c, 1.08), dict(edge=2)),
              (rect(28, sy + 30, 44, h), MAHON, dict(edge=1)), (rect(w - 44, sy + 30, w - 28, h), MAHON, dict(edge=1))]
    for i in range(len(obrys) - 1):  # ćwieki wzdłuż oparcia
        (ax, ay), (bx, by) = obrys[i], obrys[i + 1]
        n = max(1, int(math.hypot(bx - ax, by - ay) / 16))
        for k in range(n):
            f = k / n
            parts.append((ell(ax + (bx - ax) * f + (6 if ax < 120 else -6) * (i in (0, 5)), ay + (by - ay) * f + 6, 3, 3), MOSIADZ))
    return Sprite(stack(w, h, parts, seed=1169), "fotel-gr", rim=2, clean=False, crop=False)


@lru_cache(None)
def tabliczka_gr():
    """Plakietka na biurku (320 × 56): mahoniowa podstawka i mosiężna płytka z nazwiskiem „BENJAMIN GRAHAM”."""
    w, h = 320, 56
    parts = [(poly([(6, 10), (w - 6, 10), (w, h), (0, h)]), _shade(MAHON, 0.9), dict(edge=2)),
             (rect(14, 14, w - 14, h - 8), MOSIADZ, dict(edge=1, kind="gladki")),
             _tekst("BENJAMIN GRAHAM", 21, (w / 2, 32), (44, 32, 24))]
    return Sprite(stack(w, h, parts, seed=1171), "tabliczka-gr", rim=2, clean=False)


@lru_cache(None)
def kartka_zero():
    """Kartka „$0” (120 × 84): student kładzie ją Grahamowi na biurku — będzie pracował za darmo."""
    w, h = 120, 84
    parts = [(rect(2, 2, w - 2, h - 2), (248, 246, 238), dict(kind="gladki", edge=2)), _tekst("$0", 60, (w / 2, h / 2 + 3), (34, 38, 46))]
    return Sprite(stack(w, h, parts, seed=1172), "kartka-zero", rim=2, clean=False)


@lru_cache(None)
def gazeta_gr():
    """Rozłożona gazeta finansowa (260 × 180): belka nagłówka bez winiety (D5), cztery kolumny tabel kursów drobnym drukiem."""
    w, h = 260, 180
    parts = [(rect(2, 2, w - 2, h - 2), (236, 230, 212), dict(kind="gladki", edge=2)), (rect(14, 12, w - 14, 28), (64, 60, 56)),
             (rect(w / 2 - 1, 4, w / 2 + 1, h - 4), (196, 190, 172))]
    im = stack(w, h, parts, seed=1173)
    d = ImageDraw.Draw(im)
    r = random.Random(1173)
    for col in range(4):
        cx0 = 16 + col * 58 + (6 if col >= 2 else 0)
        for row in range(18):
            y = 38 + row * 7.4
            d.line([(cx0, y), (cx0 + r.uniform(26, 44), y)], fill=(110, 106, 100, 220), width=2)
    return Sprite(im, "gazeta-gr", rim=2, clean=False)


@lru_cache(None)
def fasada_ws():
    """Fasada z piaskowca po drugiej stronie ulicy (1700 × 720): rząd wielkich kolumn z głowicami, wysokie okna z naczółkami
    między nimi, belkowanie z gzymsem, boniowany parter."""
    w, h = 1700, 720
    c = PIASKOWIEC
    parts = [(rect(0, 60, w, h), c, dict(edge=0, shade=0.12)), (rect(0, 30, w, 62), _shade(c, 1.06), dict(edge=2)),
             (rect(0, 62, w, 120), _shade(c, 0.94), dict(edge=1)), (rect(0, 112, w, 124), _shade(c, 1.05))]
    for x in range(40, w, 170):  # okna między kolumnami
        parts += [(rect(x + 52, 196, x + 118, 560), _shade(c, 0.86), dict(edge=1)), (rect(x + 58, 204, x + 112, 552), (58, 70, 88)),
                  (rect(x + 83, 204, x + 87, 552), (200, 196, 186)), (rect(x + 58, 370, x + 112, 376), (200, 196, 186)),
                  (poly([(x + 44, 192), (x + 126, 192), (x + 85, 162)]), _shade(c, 1.04), dict(edge=1))]
    for x in range(40, w + 60, 170):  # kolumny (między oknami)
        parts += [(rect(x - 30, 136, x + 30, 640), _shade(c, 1.08), dict(edge=2, shade=0.1)),
                  (rect(x - 42, 124, x + 42, 148), _shade(c, 1.12), dict(edge=2)), (ell(x - 34, 140, 8, 8), _shade(c, 0.9)),
                  (ell(x + 34, 140, 8, 8), _shade(c, 0.9)), (rect(x - 38, 630, x + 38, 650), _shade(c, 1.1), dict(edge=2))]
        for dx in (-16, -5, 6, 17):
            parts.append((rect(x + dx - 1.5, 156, x + dx + 1.5, 622), _shade(c, 0.86)))
    for y in range(652, h, 22):  # boniowanie parteru
        parts.append((rect(0, y, w, y + 4), _shade(c, 0.8)))
    return Sprite(stack_d(w, h, parts, seed=1174), "fasada-ws", rim=0, clean=False, pad=0, crop=False)


AUTO51 = (520, 200)  # arkusz auta z 1951 (przodem w prawo); koła na y 160, r 34


@lru_cache(None)
def auto51(v=0):
    """Auto z 1951 r. z boku (520 × 200, przodem w prawo): zaokrąglona karoseria, chromowane zderzaki i listwa, kołpaki.
    v0 — żółta taksówka z szachownicą na boku i lampką na dachu (bez napisu: jedzie w obie strony), v1 — czarny sedan,
    v2 — butelkowa zieleń z kremowym dachem, v3 — auto Buffettów z 1958 r.: gołębi błękit z kremowym dachem."""
    w, h = AUTO51
    kol = ((240, 194, 52), (34, 34, 40), (52, 96, 78), (118, 156, 184))[v]
    dach = (232, 226, 206) if v in (2, 3) else kol
    parts = [(poly([(8, 124), (30, 98), (150, 90), (196, 42), (330, 38), (392, 86), (500, 98), (516, 126), (512, 162), (10, 162)]), kol,
              dict(edge=2, shade=0.1)),
             (poly([(196, 42), (330, 38), (338, 50), (190, 54)]), dach, dict(edge=1)),
             (poly([(208, 54), (276, 52), (276, 88), (176, 90)]), (150, 178, 196)), (poly([(288, 52), (328, 50), (374, 86), (288, 88)]), (150, 178, 196)),
             (rect(40, 118, 492, 122), (214, 214, 210)), (rect(2, 140, 34, 152), (214, 214, 210), dict(edge=1)),
             (rect(492, 138, 520, 150), (214, 214, 210), dict(edge=1)), (ell(506, 112, 6, 9), (250, 240, 196)),
             (ell(118, 160, 36, 36), (24, 24, 26)), (ell(412, 160, 36, 36), (24, 24, 26)),
             (ell(118, 160, 15, 15), (206, 206, 204)), (ell(412, 160, 15, 15), (206, 206, 204))]
    if v == 0:  # szachownica i lampka na dachu
        parts += [(rect(234, 26, 292, 40), (250, 244, 214), dict(edge=1))]
        for k in range(20):
            parts.append((rect(150 + 14 * k, 124 + 7 * (k % 2), 164 + 14 * k, 131 + 7 * (k % 2)), (30, 30, 34)))
    return Sprite(stack(w, h, parts, seed=1175 + v), f"auto51-{v}", rim=2, clean=False, crop=False)


AUTOBUS51 = (700, 280)  # arkusz autobusu (przodem w prawo); koła na y 236


@lru_cache(None)
def autobus51():
    """Autobus miejski z 1951 r. (700 × 280, przodem w prawo): zielony dół, kremowy pas okien, zaokrąglony dach, bez napisów."""
    w, h = AUTOBUS51
    ziel, krem = (56, 108, 84), (232, 226, 206)
    parts = [(poly([(6, 40), (34, 10), (660, 10), (694, 44), (694, 236), (6, 236)]), ziel, dict(edge=2, shade=0.1)),
             (rect(8, 50, 692, 132), krem, dict(edge=1)), (rect(8, 150, 692, 156), (214, 214, 210))]
    for x in range(28, 600, 84):
        parts.append((rect(x, 60, x + 66, 122), (92, 112, 126)))
    parts += [(poly([(618, 58), (676, 58), (688, 128), (618, 128)]), (150, 178, 196)), (ell(682, 196, 7, 9), (250, 240, 196)),
              (ell(140, 236, 38, 38), (24, 24, 26)), (ell(570, 236, 38, 38), (24, 24, 26)),
              (ell(140, 236, 16, 16), (206, 206, 204)), (ell(570, 236, 16, 16), (206, 206, 204))]
    return Sprite(stack(w, h, parts, seed=1178), "autobus51", rim=2, clean=False, crop=False)


_kapelusz_wb1 = _kapelusz


def _kapelusz(s, parts):  # noqa: F811 — biret absolwenta (1951)
    if s["kapelusz"] == "biret":  # czapeczka, kwadratowa deska widziana z ukosa, guzik, sznurek i chwost z tyłu głowy
        c = s["kapelusz_kolor"]
        zloto = (214, 170, 60)
        parts += [(poly([(116, 88), (190, 86), (188, 60), (118, 62)]), c, dict(edge=2)),  # zsunięty ku tyłowi: widać czoło
                  (poly([(90, 62), (150, 48), (214, 58), (156, 74)]), _shade(c, 1.3), dict(edge=2, kind="gladki")),
                  (ell(152, 60, 5, 4), zloto), (poly([(152, 59), (100, 64), (100, 68), (152, 62)]), zloto),
                  (poly([(97, 66), (104, 66), (106, 96), (95, 96)]), zloto), (ell(100, 100, 6, 8), zloto)]
    else:
        _kapelusz_wb1(s, parts)


LALKI.update({
    # absolwent Columbii 1951 (za_darmo, odmowa): ten sam student W2, na głowie biret
    "wb_warren2_biret": dict(LALKI["wb_warren2"], kapelusz="biret", kapelusz_kolor=(34, 34, 40)),
})


# ---------- akt II: sala kursu przemawiania, Omaha 1952 (carnegie) — mięta lat 50., ciemny turkus, jasny dąb, musztarda ----------

KU_MIETA = (154, 194, 172)  # malowane ściany
KU_TURKUS = (40, 94, 98)  # kurtyna podestu
KU_DAB = (200, 160, 104)  # jasny dąb: boazeria, podest, mównica
KU_MUSZT = (214, 166, 58)  # siedziska krzeseł, frędzla kurtyny
KU_RDZA = (172, 74, 58)  # napis transparentu
KU_KREM = (240, 232, 206)
KU_GRAFIT = (64, 66, 72)  # stelaże krzeseł, reflektor
KU_X0, KU_Y0 = -360, -240  # lewy górny róg arkusza ściany w kadrze (2000 × 940)
KU_OKNA = ((60, 130, 210, 420), (390, 130, 540, 420))  # okna (malowane: wieczór, żaluzje do połowy)
KU_ZEGAR = (300, 176, 32)
KU_KOTARA = (720, 20, 1660, 664)  # kurtyna za podestem (arkusz 940 × 644)
KRZ_SKL = (150, 250, 118)  # składane krzesło: szerokość, wysokość arkusza, y siedziska
MOWNICA = (150, 200)
PODEST = (1000, 62, 14)  # szerokość, wysokość, grubość pasa deski na wierzchu


@lru_cache(None)
def kurs_sciana():
    """Ściana sali kursu (2000 × 940; 1 px arkusza = 1 px kadru): miętowy tynk, kremowy gzyms, listwa obrazowa, boazeria
    z jasnego dębu w pionowe deski; dwa okna wieczorem (granat za szybą, kremowe żaluzje opuszczone do połowy, sznurek),
    między nimi okrągły zegar (wpół do ósmej). Prawą część zasłania kurtyna podestu."""
    w, h = 2000, 940
    U = lambda x: x - KU_X0  # noqa: E731
    V = lambda y: y - KU_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), KU_MIETA, dict(edge=0, shade=0.1, contrast=0.6)),
             (rect(0, V(20), w, V(52)), KU_KREM, dict(edge=2)), (rect(0, V(52), w, V(60)), _shade(KU_KREM, 0.9), dict(edge=1)),
             (rect(0, V(108), w, V(116)), _shade(KU_DAB, 0.86), dict(edge=1)),
             (rect(0, V(484), w, h), KU_DAB, dict(edge=2, shade=0.12)),
             (rect(0, V(470), w, V(486)), _shade(KU_DAB, 1.08), dict(edge=2)),
             (rect(0, V(672), w, h), _shade(KU_DAB, 0.7), dict(edge=2))]
    for x0, y0, x1, y1 in KU_OKNA:
        cx = (x0 + x1) / 2
        parts += [(rect(U(x0 - 14), V(y0 - 14), U(x1 + 14), V(y1 + 10)), KU_KREM, dict(edge=2)),
                  (rect(U(x0), V(y0), U(x1), V(y1)), (34, 44, 74), dict(kind="gladki", edge=1)),
                  (rect(U(cx - 4), V(y0), U(cx + 4), V(y1)), KU_KREM), (rect(U(x0), V(y0 + 170), U(x1), V(y0 + 178)), KU_KREM),
                  (rect(U(x0 - 24), V(y1 + 6), U(x1 + 24), V(y1 + 22)), _shade(KU_KREM, 0.94), dict(edge=2)),
                  (rect(U(x0 - 6), V(y0 - 8), U(x1 + 6), V(y0 + 6)), _shade(KU_KREM, 0.86), dict(edge=1))]
    zx, zy, zr = KU_ZEGAR
    parts += [(ell(U(zx), V(zy), zr + 7, zr + 7), _shade(KU_DAB, 0.8), dict(edge=2)), (ell(U(zx), V(zy), zr, zr), KU_KREM, dict(kind="gladki"))]

    def detale(d, im):
        r = random.Random(1170)
        for x in range(0, w, 26):  # pionowe deski boazerii
            d.line([(x + r.uniform(-1, 1), V(488)), (x, V(670))], fill=_shade(KU_DAB, 0.72) + (200,), width=2)
        for x0, y0, x1, y1 in KU_OKNA:  # żaluzje: listewki do połowy okna, sznurek
            for y in range(y0 + 4, y0 + int((y1 - y0) * 0.46), 9):
                d.rectangle([U(x0 + 2), V(y), U(x1 - 2), V(y + 6)], fill=(232, 222, 196, 255), outline=(176, 166, 142, 255))
            d.line([(U(x1 - 14), V(y0 + 4)), (U(x1 - 14), V(y0 + 230))], fill=(120, 110, 96, 255), width=2)
            d.ellipse([U(x1 - 18), V(y0 + 228), U(x1 - 10), V(y0 + 240)], fill=(176, 166, 142, 255))
        for i in range(12):  # tarcza zegara: kreski godzin, wskazówki 7:32
            a = math.radians(i * 30)
            d.line([(U(zx + math.sin(a) * (zr - 3)), V(zy - math.cos(a) * (zr - 3))),
                    (U(zx + math.sin(a) * (zr - 9)), V(zy - math.cos(a) * (zr - 9)))], fill=(60, 52, 46, 255), width=2)
        for kat, dl, gr in ((225 + 16, zr * 0.55, 4), (192, zr * 0.82, 2)):
            a = math.radians(kat)
            d.line([(U(zx), V(zy)), (U(zx + math.sin(a) * dl), V(zy - math.cos(a) * dl))], fill=(40, 34, 30, 255), width=gr)
        d.ellipse([U(zx - 3), V(zy - 3), U(zx + 3), V(zy + 3)], fill=(40, 34, 30, 255))
    im = stack_d(w, h, parts, seed=1170, detale=detale)
    return Sprite(im, "kurs-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def kotara_kurs():
    """Kurtyna za podestem (940 × 644): ciemny turkus w pionowe fałdy (jaśniejsze i ciemniejsze pasy), u góry lambrekin
    z trzema festonami i musztardową frędzlą."""
    w, h = KU_KOTARA[2] - KU_KOTARA[0], KU_KOTARA[3] - KU_KOTARA[1]
    parts = [(rect(0, 40, w, h), KU_TURKUS, dict(edge=2, shade=0.14))]
    for x in range(10, w, 58):
        parts += [(rect(x, 60, x + 18, h), _shade(KU_TURKUS, 1.18)), (rect(x + 34, 60, x + 48, h), _shade(KU_TURKUS, 0.74))]
    fw = w / 5
    for i in range(5):  # festony lambrekinu
        x0 = i * fw
        parts.append((poly([(x0 - 6, 0), (x0 + fw + 6, 0), (x0 + fw + 6, 40), (x0 + fw * 0.75, 74), (x0 + fw * 0.5, 84), (x0 + fw * 0.25, 74),
                            (x0 - 6, 40)]), _shade(KU_TURKUS, 1.1), dict(edge=2)))

    def detale(d, im):
        for i in range(5):
            x0 = i * fw
            pts = [(x0, 42), (x0 + fw * 0.25, 76), (x0 + fw * 0.5, 86), (x0 + fw * 0.75, 76), (x0 + fw, 42)]
            for a, b in zip(pts, pts[1:]):
                n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 5)
                for j in range(n):
                    x = a[0] + (b[0] - a[0]) * j / n
                    y = a[1] + (b[1] - a[1]) * j / n
                    d.line([(x, y), (x, y + 12)], fill=KU_MUSZT + (255,), width=2)
            d.line([(x0 + 4, 40), (x0 + fw - 4, 40)], fill=_shade(KU_MUSZT, 0.8) + (255,), width=3)
    im = stack_d(w, h, parts, seed=1172, detale=detale)
    return Sprite(im, "kotara-kurs", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def transparent_kurs():
    """Transparent nad podestem (560 × 132): kremowe płótno na drążku, „PUBLIC SPEAKING” rdzawą farbą, niżej mniejsze
    „EVENING COURSE” w turkusie."""
    w, h = 560, 132
    parts = [(poly([(14, 8), (w - 14, 8), (w - 14, h - 10), (w * 0.75, h - 4), (w / 2, h - 10), (w * 0.25, h - 4), (14, h - 10)]), KU_KREM,
              dict(edge=2)),
             (rect(0, 0, w, 12), _shade(KU_DAB, 0.78), dict(edge=2)), (ell(6, 6, 8, 8), _shade(KU_DAB, 0.6)), (ell(w - 6, 6, 8, 8), _shade(KU_DAB, 0.6)),
             _tekst("PUBLIC SPEAKING", 46, (w / 2, 56), KU_RDZA), _tekst("EVENING COURSE", 20, (w / 2, 102), KU_TURKUS)]
    return Sprite(stack(w, h, parts, seed=1174), "transparent-kurs", rim=2, clean=False)


@lru_cache(None)
def podest_kurs():
    """Podest z jasnego dębu (1000 × 62): wąski pas wierzchu z deskami, przednia ściana w pionowe deski, ciemniejsza krawędź."""
    w, h, g = PODEST
    parts = [(rect(0, 0, w, g), _shade(KU_DAB, 1.12), dict(edge=2)), (rect(0, g, w, h), _shade(KU_DAB, 0.86), dict(edge=2, shade=0.14)),
             (rect(0, g - 2, w, g + 5), _shade(KU_DAB, 0.66))]

    def detale(d, im):
        for x in range(30, w, 62):
            d.line([(x, g + 6), (x, h - 2)], fill=_shade(KU_DAB, 0.6) + (210,), width=2)
        d.line([(0, g / 2), (w, g / 2 + 1)], fill=_shade(KU_DAB, 0.9) + (200,), width=1)
    return Sprite(stack_d(w, h, parts, seed=1176, detale=detale), "podest-kurs", rim=2, clean=False, crop=False)


@lru_cache(None)
def mownica_kurs():
    """Mównica na kolumnie (150 × 200) z jasnego dębu: pochylony pulpit (wyżej od strony sali, niżej od mówcy po prawej),
    mosiężny medalion, toczona kolumna, krzyżowa stopa."""
    w, h = MOWNICA
    c = KU_DAB
    parts = [(poly([(4, 4), (146, 24), (142, 64), (8, 64)]), c, dict(edge=2, shade=0.12)),
             (poly([(4, 4), (146, 24), (146, 32), (4, 12)]), _shade(c, 1.15), dict(edge=1)),
             (rect(12, 56, 140, 66), _shade(c, 0.78), dict(edge=1)),
             (ell(70, 40, 11, 11), MOSIADZ, dict(edge=1)), (ell(70, 40, 6, 6), _shade(MOSIADZ, 0.8)),
             (rect(64, 64, 86, 182), _shade(c, 0.9), dict(edge=2)), (ell(75, 76, 17, 7), _shade(c, 1.05), dict(edge=1)),
             (ell(75, 170, 17, 7), _shade(c, 1.05), dict(edge=1)), (rect(18, 182, 132, 198), _shade(c, 0.82), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=1178), "mownica-kurs", rim=2, clean=False)


@lru_cache(None)
def krzeslo_skl(v=0):
    """Składane krzesło z lat 50. widziane z boku, zwrócone w prawo (oparcie z lewej; 150 × 250, siedzisko na y = 118):
    grafitowy stelaż z nogami na krzyż, musztardowe siedzisko i oparcie (warianty v: odcień i łata na siedzisku)."""
    w, h, ys = KRZ_SKL
    sied = [KU_MUSZT, (198, 150, 62), (222, 178, 84)][v % 3]
    ram = _shade(KU_GRAFIT, [1.0, 1.12, 0.9][v % 3])
    parts = [(poly([(14, 2), (26, 2), (36, ys + 10), (24, ys + 10)]), ram, dict(edge=1)),
             (poly([(8, 10), (40, 8), (46, 66), (14, 70)]), sied, dict(edge=2)),
             (poly([(26, ys + 10), (38, ys + 10), (136, h - 4), (124, h - 4)]), ram, dict(edge=1)),
             (poly([(124, ys + 10), (136, ys + 10), (32, h - 4), (20, h - 4)]), _shade(ram, 0.85), dict(edge=1)),
             (rect(18, ys, 146, ys + 14), sied, dict(edge=2)), (ell(79, 186, 5, 5), (190, 190, 196)),
             (rect(14, h - 6, 40, h), (40, 40, 44)), (rect(116, h - 6, 142, h), (40, 40, 44))]
    if v == 1:
        parts.append((rect(70, ys + 2, 96, ys + 12), _shade(sied, 0.8)))
    return Sprite(stack(w, h, parts, seed=1180 + v), f"krzeslo-skl-{v}", rim=2, clean=False)


@lru_cache(None)
def reflektor_statyw():
    """Statyw reflektora (140 × 440): trzy nogi, rura, widełki u góry (głowica osobno, obraca się na osi w (70, 22))."""
    w, h = 140, 440
    c = KU_GRAFIT
    parts = [(poly([(66, 300), (74, 300), (12, h), (2, h)]), c, dict(edge=1)), (poly([(66, 300), (74, 300), (138, h), (128, h)]), c, dict(edge=1)),
             (rect(66, 300, 74, h), _shade(c, 0.8)), (rect(64, 40, 76, 310), c, dict(edge=1)), (rect(58, 296, 82, 312), _shade(c, 1.2), dict(edge=1)),
             (poly([(46, 22), (54, 22), (64, 44), (76, 44), (86, 22), (94, 22), (84, 52), (56, 52)]), _shade(c, 1.1), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1182), "reflektor-statyw", rim=2, clean=False, crop=False)


@lru_cache(None)
def reflektor_glowa():
    """Głowica reflektora (170 × 100), świeci w prawo: grafitowa tuba z żeberkami, jasny pierścień i soczewka; oś w (80, 50)."""
    w, h = 170, 100
    c = (58, 60, 66)
    parts = [(ell(22, 50, 12, 36), _shade(c, 0.8), dict(edge=1)), (rect(22, 14, 142, 86), c, dict(edge=2, shade=0.15)),
             (rect(138, 6, 158, 94), (150, 150, 156), dict(edge=2)), (ell(158, 50, 8, 40), (255, 238, 186), dict(kind="gladki")),
             (rect(66, 2, 96, 16), _shade(c, 1.2), dict(edge=1))]

    def detale(d, im):
        for x in range(36, 132, 12):
            d.line([(x, 20), (x, 80)], fill=(34, 36, 40, 255), width=3)
    return Sprite(stack_d(w, h, parts, seed=1184, detale=detale), "reflektor-glowa", rim=2, clean=False, crop=False)


@lru_cache(None)
def snop_kurs():
    """Snop światła reflektora (720 × 300, mode='add'): wierzchołek w (0, 150), rozszerza się w prawo, gaśnie z odległością,
    miękkie brzegi."""
    w, h = 720, 300
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    pol = 12 + (h / 2 - 12) * xx / w  # półszerokość stożka
    brzeg = np.clip((pol - np.abs(yy - h / 2)) / (pol * 0.35 + 1), 0, 1)
    a = brzeg * (1 - xx / w) ** 0.7 * 0.9
    rgb = np.ones((h, w, 3), np.float32) * np.array([255, 236, 190], np.float32) / 255
    return Sprite(Image.fromarray((np.dstack([rgb, a]) * 255).astype(np.uint8), "RGBA"), "snop-kurs", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def _kartka_mowa_img():
    w, h = 100, 130
    im = stack(w, h, [(rect(2, 2, w - 2, h - 2), (246, 242, 228), dict(kind="gladki", edge=2))], seed=1186)
    d = ImageDraw.Draw(im)
    r = random.Random(1186)
    for y in range(18, h - 12, 12):  # pismo odręczne: falujące linie niebieskim atramentem
        x1 = w - 12 - r.uniform(0, 26)
        pts = [(x, y + 2 * math.sin(x * 0.5 + y)) for x in np.arange(12, x1, 3)]
        d.line(pts, fill=(52, 70, 140, 230), width=2)
    d.line([(w / 2, 4), (w / 2, h - 4)], fill=(200, 194, 176, 160), width=1)  # zgięcie
    return im


@lru_cache(None)
def kartka_mowa():
    """Kartka z przemówieniem (100 × 130): pismo odręczne niebieskim atramentem, zgięcie na pół."""
    return Sprite(_kartka_mowa_img().copy(), "kartka-mowa", rim=2, clean=False)


@lru_cache(None)
def kartka_mowa_pol(i):
    """Połówka kartki z przemówieniem (skrzydło, kiedy kartka fruwa jak ptak): 0 — lewa, 1 — prawa."""
    im = _kartka_mowa_img()
    w, h = im.size
    return Sprite(im.crop((0, 0, w // 2, h) if i == 0 else (w // 2, 0, w, h)), f"kartka-mowa-{i}", rim=2, clean=False)


LALKI.update({
    # W3 — młody inwestor 21–34 lata: garnitur w kolorze taupe, okulary w grubych oprawkach, ta sama faktura we wszystkich ujęciach
    "wb_warren3": dict(fryzura="zaczesane", wlosy=(96, 70, 50), okulary_duze=True, stroj="garnitur", gora=(150, 138, 116), dol=(150, 138, 116),
                       koszula=(244, 242, 234), krawat=(150, 52, 44), buty=(36, 28, 24), szer=0.96, ziarno="warren3"),
    # słuchacze kursu (Omaha 1952): każdy inny strój, fryzura i nakrycie głowy
    "wb_kurs1": dict(fryzura="krotkie", wlosy=(176, 108, 58), stroj="garnitur", gora=(124, 90, 62), dol=(110, 84, 62), koszula=(238, 232, 214),
                     krawat=(62, 96, 72), buty=(52, 38, 30), szer=1.08),
    "wb_kurs2": dict(kobieta=True, fryzura="kok", wlosy=(204, 198, 190), kapelusz="kapelusik", kapelusz_kolor=(112, 60, 92), stroj="garnitur",
                     gora=(74, 108, 140), dol=(74, 108, 140), kolnierzyk=(244, 242, 236), buty=(40, 32, 30), szer=1.02),
    "wb_kurs3": dict(fryzura="lysy", wlosy=(150, 130, 110), okulary=True, stroj="garnitur", gora=(98, 100, 104), dol=(88, 90, 94),
                     koszula=(236, 236, 230), krawat=(132, 40, 40), buty=(34, 30, 28), szer=1.1),
    "wb_kurs4": dict(kobieta=True, fryzura="fala", wlosy=(222, 190, 120), stroj="garnitur", gora=(178, 64, 72), dol=(60, 56, 62),
                     kolnierzyk=(246, 242, 236), buty=(44, 30, 30), szer=0.94),
    "wb_kurs5": dict(fryzura="zaczesane", wlosy=(40, 32, 28), stroj="garnitur", gora=(54, 72, 118), dol=(54, 72, 118), koszula=(240, 240, 236),
                     krawat=(226, 184, 80), buty=(30, 26, 24), szer=0.98, nogi=-10),
})


# ---------- akt II: małe biuro w Omaha, 1952–1964 (dyplom; wraca w akcie II) — gołębioszary, stal, linoleum, ochra ----------

B64_SCIANA = (172, 166, 184)  # gołębioszary z nutą lilii
B64_STAL = (112, 126, 118)  # szarozielona stal biurka i szafki
B64_LINO = (58, 90, 74)  # linoleum blatu
B64_CHROM = (204, 206, 210)
B64_OCHRA = (224, 176, 62)  # akcent: kalendarz, klosz lampki
B64_DRZWI_KOL = (122, 86, 60)
B64_X0, B64_Y0 = -360, -240
B64_DRZWI = (60, 300, 250, 700)  # drzwi (malowane, zamknięte) z matową szybą i szparą na listy
B64_KALENDARZ = (966, 232, 1066, 374)
B64_BIURKO = (336, 200)  # arkusz biurka widzianego z boku: korpus od x = 18, front szuflad po lewej (x 10–18)
B64_SZUFLADY = ((30, 80), (86, 136), (142, 186))  # y szuflad na arkuszu biurka; górna się wysuwa (osobny wycinek)


@lru_cache(None)
def biuro64_sciana():
    """Ściana małego biura w Omaha (2000 × 940; 1 px arkusza = 1 px kadru): gołębioszary tynk, grafitowa listwa obrazowa
    i cokół; z lewej drzwi z ciemnego drewna z matową szybą i mosiężną szparą na listy; kalendarz ścienny „1952”
    z ochrowym nagłówkiem."""
    w, h = 2000, 940
    U = lambda x: x - B64_X0  # noqa: E731
    V = lambda y: y - B64_Y0  # noqa: E731
    lis = (70, 68, 76)
    parts = [(rect(0, 0, w, h), B64_SCIANA, dict(edge=0, shade=0.1, contrast=0.6)),
             (rect(0, V(30), w, V(44)), _shade(B64_SCIANA, 1.1), dict(edge=1)), (rect(0, V(118), w, V(126)), lis, dict(edge=1)),
             (rect(0, V(662), w, h), lis, dict(edge=2))]
    d0, e0, d1, e1 = B64_DRZWI
    parts += [(rect(U(d0 - 16), V(e0 - 16), U(d1 + 16), V(e1)), lis, dict(edge=2)),
              (rect(U(d0), V(e0), U(d1), V(e1)), B64_DRZWI_KOL, dict(edge=2, shade=0.12)),
              (rect(U(d0 + 22), V(e0 + 20), U(d1 - 22), V(e0 + 190)), (212, 220, 218), dict(kind="gladki", edge=2)),
              (rect(U(d0 + 22), V(e0 + 220), U(d1 - 22), V(e1 - 24)), _shade(B64_DRZWI_KOL, 1.1), dict(edge=1)),
              (rect(U(d0 + 60), V(e0 + 268), U(d1 - 60), V(e0 + 282)), MOSIADZ, dict(edge=1)),
              (rect(U(d0 + 64), V(e0 + 273), U(d1 - 64), V(e0 + 278)), (40, 32, 28)),
              (ell(U(d1 - 22), V(e0 + 210), 8, 8), MOSIADZ, dict(edge=1))]
    k0, l0, k1, l1 = B64_KALENDARZ
    parts += [(rect(U(k0), V(l0), U(k1), V(l1)), (246, 242, 232), dict(kind="gladki", edge=2)),
              (rect(U(k0), V(l0), U(k1), V(l0 + 42)), B64_OCHRA, dict(edge=1)),
              _tekst("1952", 26, (U((k0 + k1) / 2), V(l0 + 22)), (60, 40, 30)), (ell(U((k0 + k1) / 2), V(l0 - 6), 4, 4), lis)]

    def detale(d, im):
        for y in range(l0 + 56, l1 - 8, 14):  # siatka dni
            for x in range(k0 + 10, k1 - 10, 13):
                d.rectangle([U(x), V(y), U(x + 8), V(y + 7)], outline=(150, 140, 130, 255))
        x0, x1 = U(d0 + 22), U(d1 - 22)  # matowa szyba: delikatne pionowe smugi (na warstwie — ImageDraw na RGBA dziurawił arkusz)
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dw = ImageDraw.Draw(warstwa)
        for x in range(x0 + 8, x1 - 4, 18):
            dw.line([(x, V(e0 + 26)), (x + 6, V(e0 + 184))], fill=(236, 240, 238, 120), width=3)
        im.alpha_composite(warstwa)
    return Sprite(stack_d(w, h, parts, seed=1190, detale=detale), "biuro64-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def rama64():
    """Pusta rama z ciemnego orzecha (124 × 160) z kremowym passe-partout; otwór 88 × 116 w (18, 22)."""
    w, h = 124, 160
    c = (82, 54, 40)
    parts = [(rect(0, 0, w, h), c, dict(edge=2, shade=0.15)), (rect(8, 8, w - 8, h - 8), _shade(c, 1.2), dict(edge=1)),
             (rect(12, 14, w - 12, h - 14), (232, 226, 206), dict(kind="gladki", edge=1)),
             (rect(18, 22, w - 18, h - 22), (206, 200, 184), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=1192), "rama64", rim=2, clean=False, crop=False)


@lru_cache(None)
def dyplom_kursu():
    """Dyplom kursu przemawiania (88 × 116): kremowy papier, „DIPLOMA”, niżej „PUBLIC SPEAKING”, czerwona pieczęć ze
    wstążkami i podpis."""
    w, h = 88, 116
    parts = [(rect(1, 1, w - 1, h - 1), (248, 244, 226), dict(kind="gladki", edge=1)), (rect(5, 5, w - 5, h - 5), (176, 140, 70), dict(kind="gladki")),
             (rect(7, 7, w - 7, h - 7), (248, 244, 226), dict(kind="gladki")), _tekst("DIPLOMA", 14, (w / 2, 26), (60, 44, 36)),
             _tekst("PUBLIC", 8, (w / 2, 46), KU_RDZA), _tekst("SPEAKING", 8, (w / 2, 56), KU_RDZA),
             (poly([(56, 92), (52, 110), (58, 104), (62, 110)]), (176, 40, 40)), (poly([(64, 92), (68, 110), (62, 104), (58, 110)]), (150, 34, 34)),
             (ell(60, 88, 10, 10), (196, 46, 44), dict(edge=1))]
    im = stack(w, h, parts, seed=1194)
    ImageDraw.Draw(im).line([(14, 96), (20, 90), (26, 98), (32, 90), (40, 96)], fill=(52, 70, 140, 230), width=2)
    return Sprite(im, "dyplom-kursu", rim=2, clean=False, crop=False)


@lru_cache(None)
def dyplomy_uczelni():
    """Dwa dyplomy uczelni w cienkich ramkach, jeden na drugim (96 × 84): „NEBRASKA” i „COLUMBIA”."""
    w, h = 100, 88
    parts = []
    for i, (txt, c) in enumerate((("NEBRASKA", (150, 40, 44)), ("COLUMBIA", (52, 90, 150)))):
        x0, y0 = 2 + 14 * i, 2 + 20 * i
        parts += [(rect(x0, y0, x0 + 80, y0 + 62), (52, 40, 34), dict(edge=1)), (rect(x0 + 5, y0 + 5, x0 + 75, y0 + 57), (246, 240, 222), dict(kind="gladki")),
                  _tekst(txt, 9, (x0 + 40, y0 + 13), c), (ell(x0 + 62, y0 + 44, 6, 6), (196, 160, 70))]
    return Sprite(stack(w, h, parts, seed=1196), "dyplomy-uczelni", rim=2, clean=False)


@lru_cache(None)
def biurko64():
    """Stalowe biurko z lat 50. widziane z boku (336 × 200): blat z zielonego linoleum w chromowanej obwódce, szarozielony
    korpus z płyciną, chromowane stopki; z lewej fronty szuflad z uchwytami — górnej brak (osobny wycinek, wysuwa się)."""
    w, h = B64_BIURKO
    parts = [(rect(18, 14, w, h - 8), B64_STAL, dict(edge=2, shade=0.12)), (rect(34, 30, w - 16, h - 22), _shade(B64_STAL, 1.08), dict(edge=1)),
             (rect(10, 0, w, 16), B64_LINO, dict(edge=2)), (rect(10, 0, w, 4), B64_CHROM, dict(edge=1)),
             (rect(24, h - 10, 44, h), B64_CHROM, dict(edge=1)), (rect(w - 30, h - 10, w - 10, h), B64_CHROM, dict(edge=1))]
    for i, (y0, y1) in enumerate(B64_SZUFLADY):
        if i == 0:
            continue
        parts += [(rect(10, y0, 20, y1), _shade(B64_STAL, 0.9), dict(edge=1)), (rect(2, (y0 + y1) / 2 - 6, 12, (y0 + y1) / 2 + 6), B64_CHROM, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1198), "biurko64", rim=2, clean=False, crop=False)


@lru_cache(None)
def szuflada64():
    """Górna szuflada biurka z boku (200 × 52): front z chromowanym uchwytem po lewej (x 0–18), stalowy bok skrzynki."""
    w, h = 200, 52
    parts = [(rect(14, 6, w, h - 2), _shade(B64_STAL, 0.82), dict(edge=2)), (rect(14, 6, w, 12), _shade(B64_STAL, 0.95)),
             (rect(8, 0, 18, h), _shade(B64_STAL, 0.9), dict(edge=1)), (rect(0, h / 2 - 6, 10, h / 2 + 6), B64_CHROM, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1200), "szuflada64", rim=2, clean=False, crop=False)


@lru_cache(None)
def maszyna64():
    """Maszyna do pisania z boku (130 × 86): czarny korpus, wałek z kartką, klawisze."""
    w, h = 130, 86
    c = (36, 36, 40)
    parts = [(rect(60, 6, 92, 40), (246, 242, 230), dict(kind="gladki", edge=1)), (poly([(8, 84), (124, 84), (120, 40), (20, 50)]), c, dict(edge=2)),
             (rect(50, 34, 112, 48), _shade(c, 1.4), dict(edge=1)), (ell(46, 41, 7, 7), B64_CHROM), (ell(116, 41, 7, 7), B64_CHROM)]
    for i in range(5):
        parts.append((ell(24 + 10 * i, 66 - 3 * i, 4, 3), (210, 206, 196)))
    return Sprite(stack(w, h, parts, seed=1202), "maszyna64", rim=2, clean=False)


@lru_cache(None)
def wentylator_noga():
    """Podstawa wentylatora (70 × 80): okrągła stopa, kolumna, przegub u góry w (35, 6)."""
    w, h = 70, 80
    parts = [(ell(35, 72, 32, 8), _shade(B64_STAL, 0.8), dict(edge=2)), (rect(30, 6, 40, 70), B64_CHROM, dict(edge=1)), (ell(35, 8, 8, 8), _shade(B64_STAL, 0.7))]
    return Sprite(stack(w, h, parts, seed=1204), "wentylator-noga", rim=2, clean=False, crop=False)


@lru_cache(None)
def wentylator_klatka():
    """Głowica wentylatora od frontu (100 × 100): chromowana klatka w promienie i pierścienie (łopatki osobno)."""
    w, h = 100, 100
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for r in (46, 32, 18):
        d.ellipse([50 - r, 50 - r, 50 + r, 50 + r], outline=(190, 192, 198, 255), width=3 if r == 46 else 2)
    for i in range(12):
        a = math.radians(i * 30)
        d.line([(50 + 10 * math.cos(a), 50 + 10 * math.sin(a)), (50 + 46 * math.cos(a), 50 + 46 * math.sin(a))], fill=(190, 192, 198, 230), width=1)
    d.ellipse([42, 42, 58, 58], fill=(70, 72, 78, 255))
    return Sprite(im, "wentylator-klatka", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def wentylator_lopatki():
    """Trzy łopatki wentylatora (100 × 100), środek w (50, 50) — kręcą się (rot), półprzezroczyste od ruchu."""
    w, h = 100, 100
    parts = []
    for i in range(3):
        a = math.radians(i * 120)
        ca, sa = math.cos(a), math.sin(a)
        pts = [(50 + ca * 8 - sa * 6, 50 + sa * 8 + ca * 6), (50 + ca * 42 - sa * 14, 50 + sa * 42 + ca * 14),
               (50 + ca * 44 + sa * 10, 50 + sa * 44 - ca * 10), (50 + ca * 8 + sa * 6, 50 + sa * 8 - ca * 6)]
        parts.append((poly(pts), B64_OCHRA, dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1206), "wentylator-lopatki", rim=0, clean=False, pad=0, crop=False)


# ---------- akt II: salon w Omaha, 1956 (spolka, sto_dolarow) — przygaszony koral, tik, oliwkowe zasłony, krem ----------

SA_KORAL = (186, 98, 80)  # tapeta: przygaszony koral (twarze i jasne kołnierzyki odcinają się od niej)
SA_KREM = (240, 226, 196)  # gzyms, opaski drzwi i okna, gwiazdki tapety
SA_TIK = (160, 98, 56)  # tik: stół, krzesła, drzwi, fotel, cokół
SA_AWOKADO = (118, 126, 54)  # zasłony i obicia
SA_CZERN = (34, 32, 32)  # lampa z wysięgnikiem
SA_X0, SA_Y0 = -360, -240
SA_DRZWI = (96, 330, 286, 700)  # otwór drzwi na przedpokój (wycięty)
SA_OKNO = (420, 150, 720, 420)  # okno wieczorem (malowane): granat za szybą
SA_ZEGAR = (1196, 196, 30)  # zegar-słońce: środek tarczy, promień tarczy
SA_STOL = (800, 520, 112)  # stół: x środka, szerokość, wysokość; blat (wierzch) od y = STOPY - 112 w dół o 16 px
SA_BLAT_GL = 16  # głębokość widocznego wierzchu blatu
KRZ_TIK = (120, 200, 112)  # krzesło z boku: szerokość, wysokość arkusza, y siedziska
FOTEL_TIK = (210, 240, 132)  # fotel z boku: szerokość, wysokość arkusza, y siedziska
KOPERTA_SP = (70, 34)


@lru_cache(None)
def salon_sciana():
    """Ściana salonu w Omaha, 1956 (2000 × 940; 1 px arkusza = 1 px kadru): tapeta w przygaszonym koralu w „atomowe”
    kremowe gwiazdki i tikowe bumerangi, kremowy gzyms, tikowy cokół; z lewej otwór drzwi (wycięty) w kremowej opasce;
    obok szerokie okno wieczorem (granat za szybą, dwa słupki) z oliwkowymi zasłonami w fałdy i tikowym lambrekinem;
    z prawej zegar-słońce z mosiężnymi promieniami (pięć po ósmej)."""
    w, h = 2000, 940
    U = lambda x: x - SA_X0  # noqa: E731
    V = lambda y: y - SA_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), SA_KORAL, dict(edge=0, shade=0.1, contrast=0.6)),
             (rect(0, V(4), w, V(34)), SA_KREM, dict(edge=2)), (rect(0, V(34), w, V(42)), _shade(SA_KREM, 0.88), dict(edge=1)),
             (rect(0, V(664), w, h), SA_TIK, dict(edge=2, shade=0.12)), (rect(0, V(660), w, V(668)), _shade(SA_TIK, 1.15), dict(edge=1))]
    d0, e0, d1, e1 = SA_DRZWI
    parts += [(rect(U(d0 - 18), V(e0 - 18), U(d1 + 18), V(e1)), SA_KREM, dict(edge=2)),
              (rect(U(d0 - 26), V(e0 - 30), U(d1 + 26), V(e0 - 14)), _shade(SA_KREM, 0.92), dict(edge=2))]
    o0, p0, o1, p1 = SA_OKNO
    parts += [(rect(U(o0 - 16), V(p0 - 16), U(o1 + 16), V(p1 + 12)), SA_KREM, dict(edge=2)),
              (rect(U(o0), V(p0), U(o1), V(p1)), (30, 42, 78), dict(kind="gladki", edge=1)),
              (rect(U(o0), V(p1 - 70), U(o1), V(p1)), (44, 56, 92), dict(kind="gladki")),
              (rect(U(o0 + 96), V(p0), U(o0 + 104), V(p1)), SA_KREM), (rect(U(o1 - 104), V(p0), U(o1 - 96), V(p1)), SA_KREM),
              (rect(U(o0 - 28), V(p1 + 8), U(o1 + 28), V(p1 + 24)), _shade(SA_KREM, 0.94), dict(edge=2))]
    for x0, x1 in ((o0 - 84, o0 + 14), (o1 - 14, o1 + 84)):  # zasłony w fałdy
        parts.append((rect(U(x0), V(p0 - 24), U(x1), V(p1 + 80)), SA_AWOKADO, dict(edge=2, shade=0.14)))
        for i, x in enumerate(range(x0 + 6, x1 - 6, 16)):
            parts.append((rect(U(x), V(p0 - 20), U(x + 7), V(p1 + 78)), _shade(SA_AWOKADO, 0.8 if i % 2 else 1.12)))
    parts += [(rect(U(o0 - 98), V(p0 - 50), U(o1 + 98), V(p0 - 14)), SA_TIK, dict(edge=2)),
              (rect(U(o0 - 98), V(p0 - 18), U(o1 + 98), V(p0 - 12)), _shade(SA_TIK, 0.75))]
    zx, zy, zr = SA_ZEGAR
    parts += [(ell(U(zx), V(zy), zr + 6, zr + 6), SA_TIK, dict(edge=2)), (ell(U(zx), V(zy), zr, zr), SA_KREM, dict(kind="gladki"))]

    def detale(d0, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))  # półprzezroczyste kreski na osobnej warstwie: ImageDraw na
        d = ImageDraw.Draw(warstwa)  # arkuszu RGBA podmienia piksele (dziury w papierze), a nie miesza barw
        r = random.Random(1210)
        gw = _shade(SA_KREM, 0.96) + (150,)
        bm = _shade(SA_TIK, 0.9) + (130,)
        for j, y in enumerate(range(70, h - 300, 92)):  # tapeta: gwiazdki i bumerangi w przesuniętej siatce
            for x in range((j % 2) * 60, w, 120):
                if U(o0 - 100) < x < U(o1 + 100) and V(p0 - 54) < y < V(p1 + 84):
                    continue
                cx, cy = x + r.uniform(-6, 6), y + r.uniform(-6, 6)
                for a in range(0, 180, 45):
                    ra = math.radians(a + 10)
                    L = 9 if a % 90 else 13
                    d.line([(cx - L * math.cos(ra), cy - L * math.sin(ra)), (cx + L * math.cos(ra), cy + L * math.sin(ra))], fill=gw, width=2)
                bx, by = cx + 56, cy + 40
                d.arc([bx - 16, by - 10, bx + 16, by + 10], 200, 340, fill=bm, width=4)
        for i in range(24):  # zegar-słońce: mosiężne promienie, kreski godzin, wskazówki (pięć po ósmej)
            a = math.radians(i * 15)
            L = 46 if i % 2 else 64
            d.line([(U(zx + (zr + 8) * math.sin(a)), V(zy - (zr + 8) * math.cos(a))), (U(zx + L * math.sin(a)), V(zy - L * math.cos(a)))],
                   fill=MOSIADZ + (255,), width=4 if i % 2 == 0 else 2)
            if i % 2 == 0:
                d.ellipse([U(zx + L * math.sin(a)) - 3, V(zy - L * math.cos(a)) - 3, U(zx + L * math.sin(a)) + 3, V(zy - L * math.cos(a)) + 3],
                          fill=MOSIADZ + (255,))
        for kat, dl, gr in ((240 + 2.5, zr * 0.55, 4), (30, zr * 0.8, 2)):
            a = math.radians(kat)
            d.line([(U(zx), V(zy)), (U(zx + math.sin(a) * dl), V(zy - math.cos(a) * dl))], fill=(40, 34, 30, 255), width=gr)
        d.ellipse([U(zx - 3), V(zy - 3), U(zx + 3), V(zy + 3)], fill=(40, 34, 30, 255))
        for x in range(0, w, 8):  # słoje cokołu
            d.line([(x, V(672) + r.uniform(-2, 2)), (x + 40, V(672) + r.uniform(-2, 2))], fill=_shade(SA_TIK, 0.82) + (90,), width=1)
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1210, detale=detale)
    a = np.asarray(im.getchannel("A")).copy()
    a[V(e0):V(e1), U(d0):U(d1)] = 0  # otwór drzwi
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "salon-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def drzwi_salon():
    """Skrzydło drzwi salonu (190 × 370): gładki tik w pionowe słoje, trzy małe bursztynowe szybki schodkami, mosiężna gałka
    po prawej (zawias po lewej)."""
    w, h = SA_DRZWI[2] - SA_DRZWI[0], SA_DRZWI[3] - SA_DRZWI[1]
    parts = [(rect(0, 0, w, h), SA_TIK, dict(edge=2, shade=0.12)), (rect(10, 10, w - 10, h - 10), _shade(SA_TIK, 1.06), dict(edge=1))]
    for i in range(3):
        x0, y0 = 46 + 30 * i, 70 + 34 * i
        parts += [(rect(x0, y0, x0 + 24, y0 + 24), _shade(SA_TIK, 0.7), dict(edge=1)), (rect(x0 + 3, y0 + 3, x0 + 21, y0 + 21), (230, 176, 84), dict(kind="gladki"))]
    parts += [(ell(w - 22, h * 0.52, 9, 9), MOSIADZ, dict(edge=1))]
    im = stack(w, h, parts, seed=1212)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    r = random.Random(1212)
    for x in range(20, w - 14, 17):
        d.line([(x + r.uniform(-1, 1), 14), (x + r.uniform(-2, 2), h - 14)], fill=_shade(SA_TIK, 0.8) + (70,), width=1)
    im.alpha_composite(warstwa)
    return Sprite(im, "drzwi-salon", rim=2, clean=False, crop=False)


@lru_cache(None)
def stol_tik():
    """Stół z tiku widziany z boku, trochę z góry (520 × 112): jaśniejszy wierzch blatu (16 px), ciemniejsza krawędź,
    cofnięta oskrzynia, cztery stożkowe nogi rozstawione na skos z mosiężnymi okuciami."""
    w, h = SA_STOL[1], SA_STOL[2]
    g = SA_BLAT_GL
    parts = [(rect(0, 0, w, g), _shade(SA_TIK, 1.14), dict(edge=2)), (rect(0, g, w, g + 12), _shade(SA_TIK, 0.9), dict(edge=2)),
             (rect(18, g + 12, w - 18, g + 24), _shade(SA_TIK, 0.7))]
    for x0, dx, k in ((60, -10, 0.8), (w - 60, 10, 0.8), (34, -16, 1.0), (w - 34, 16, 1.0)):
        parts += [(poly([(x0 - 9, g + 20), (x0 + 9, g + 20), (x0 + dx + 4, h - 8), (x0 + dx - 4, h - 8)]), _shade(SA_TIK, k), dict(edge=2)),
                  (rect(x0 + dx - 4, h - 10, x0 + dx + 4, h), MOSIADZ, dict(edge=1))]
    im = stack(w, h, parts, seed=1214)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    r = random.Random(1214)
    for y in (4, 8, 12):  # słoje wierzchu
        d.line([(6, y + r.uniform(-1, 1)), (w - 6, y + r.uniform(-1, 1))], fill=_shade(SA_TIK, 0.85) + (70,), width=1)
    im.alpha_composite(warstwa)
    return Sprite(im, "stol-tik", rim=2, clean=False, crop=False)


@lru_cache(None)
def krzeslo_tik():
    """Krzesło z tiku z boku (120 × 200), zwrócone w prawo: wygięte oparcie po lewej, siedzisko z oliwkowym obiciem
    (y = 112), stożkowe nogi na skos."""
    w, h, s = KRZ_TIK
    parts = [(poly([(14, 0), (30, 0), (34, s), (20, s)]), SA_TIK, dict(edge=2)), (rect(8, 18, 34, 58), SA_TIK, dict(edge=2)),
             (rect(14, s - 6, w - 6, s + 10), SA_AWOKADO, dict(edge=2)), (rect(14, s + 8, w - 6, s + 18), SA_TIK, dict(edge=1)),
             (poly([(18, s + 16), (30, s + 16), (16, h), (8, h)]), SA_TIK, dict(edge=1)),
             (poly([(w - 30, s + 16), (w - 18, s + 16), (w - 4, h), (w - 12, h)]), SA_TIK, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1216), "krzeslo-tik", rim=2, clean=False, crop=False)


@lru_cache(None)
def fotel_tik():
    """Fotel z tiku z boku (210 × 240), zwrócony w prawo: oliwkowe poduchy oparcia (po lewej) i siedziska (y = 132),
    tikowa rama z podłokietnikiem, nogi na skos."""
    w, h, s = FOTEL_TIK
    parts = [(poly([(10, 10), (50, 0), (62, s), (22, s)]), SA_AWOKADO, dict(edge=2, shade=0.12)),
             (rect(18, s - 14, w - 12, s + 14), _shade(SA_AWOKADO, 1.06), dict(edge=2)),
             (rect(18, s + 12, w - 10, s + 26), SA_TIK, dict(edge=2)), (rect(60, s - 46, w - 6, s - 34), SA_TIK, dict(edge=2)),
             (rect(w - 26, s - 40, w - 14, s + 14), SA_TIK, dict(edge=1)),
             (poly([(26, s + 24), (40, s + 24), (22, h), (12, h)]), SA_TIK, dict(edge=1)),
             (poly([(w - 36, s + 24), (w - 22, s + 24), (w - 4, h), (w - 14, h)]), SA_TIK, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1218), "fotel-tik", rim=2, clean=False, crop=False)


@lru_cache(None)
def lampa_luk():
    """Lampa stojąca z wysięgnikiem (430 × 548): czarna okrągła stopa (środek u dołu w x = 30), pionowy pręt, łuk wysięgnika
    zakończony uchem w (416, 12) — stamtąd na łańcuszku wisi klosz (osobny wycinek)."""
    w, h = 430, 548
    parts = [(ell(30, h - 8, 30, 8), SA_CZERN, dict(edge=2)), (rect(26, 70, 34, h - 10), SA_CZERN, dict(edge=1)),
             (rect(22, 160, 38, 170), MOSIADZ, dict(edge=1))]
    pts = [(30 + 386 * f, 70 - 100 * f * (1 - f) - 58 * f) for f in [i / 14 for i in range(15)]]  # łuk: najwyżej y ≈ 8
    for a, b in zip(pts, pts[1:]):
        parts.append((_band(a, b, 7), SA_CZERN))
    parts.append((ell(416, 12, 6, 6), MOSIADZ, dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1220), "lampa-luk", rim=2, clean=False, crop=False, pad=0)


LAMPA_LUK = (430, 548, (30, 548), (416, 12))  # arkusz, stopa, ucho wysięgnika


@lru_cache(None)
def klosz_luk():
    """Klosz lampy (80 × 76): czarny stożek z mosiężnym brzegiem, w środku ciepłe światło; zaczep u góry w (40, 0)."""
    w, h = 80, 76
    parts = [(poly([(30, 4), (50, 4), (78, 66), (2, 66)]), SA_CZERN, dict(edge=2)), (rect(34, 0, 46, 8), MOSIADZ, dict(edge=1)),
             (ell(40, 66, 38, 7), (252, 226, 160), dict(kind="gladki")), (poly([(2, 62), (78, 62), (78, 68), (2, 68)]), MOSIADZ)]
    return Sprite(stack(w, h, parts, seed=1222), "klosz-luk", rim=2, clean=False, crop=False)


@lru_cache(None)
def snop_lampy():
    """Stożek światła spod klosza (300 × 300, mode='add'): wierzchołek u góry w (150, 0), rozszerza się w dół, gaśnie."""
    w, h = 300, 300
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    pol = 30 + (w / 2 - 30) * yy / h
    brzeg = np.clip((pol - np.abs(xx - w / 2)) / (pol * 0.4 + 1), 0, 1)
    a = brzeg * (1 - yy / h) ** 0.8 * 0.8
    rgb = np.ones((h, w, 3), np.float32) * np.array([255, 226, 168], np.float32) / 255
    return Sprite(Image.fromarray((np.dstack([rgb, a]) * 255).astype(np.uint8), "RGBA"), "snop-lampy", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def koperta_sp(v=0):
    """Koperta wspólnika (70 × 34): papier pakowy albo kremowy, trójkąt klapki, dwie linijki adresu atramentem."""
    w, h = KOPERTA_SP
    c = [(226, 200, 150), (240, 232, 212), (218, 190, 140), (236, 222, 190)][v % 4]
    parts = [(rect(1, 1, w - 1, h - 1), c, dict(kind="gladki", edge=2)), (poly([(2, 2), (w / 2, h * 0.55), (w - 2, 2)]), _shade(c, 0.9), dict(kind="gladki"))]
    im = stack(w, h, parts, seed=1224 + v)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    r = random.Random(1224 + v)
    for i, y in enumerate((22, 28)):
        x1 = w - 14 - r.uniform(0, 16)
        d.line([(x, y + 1.2 * math.sin(x * 0.6 + v)) for x in np.arange(20 + 6 * i, x1, 2)], fill=(52, 66, 130, 220), width=1)
    im.alpha_composite(warstwa)
    return Sprite(im, f"koperta-sp-{v}", rim=1, clean=False)


@lru_cache(None)
def portfel():
    """Skórzany portfel otwarty (96 × 40): dwie połówki z brązowej skóry ze szwem, w środku kremowe przegródki."""
    w, h = 96, 40
    c = (110, 66, 40)
    parts = [(rect(0, 2, w, h), c, dict(edge=2)), (rect(4, 6, w / 2 - 2, h - 4), _shade(c, 1.15), dict(edge=1)),
             (rect(w / 2 + 2, 6, w - 4, h - 4), _shade(c, 1.15), dict(edge=1)), (rect(w / 2 + 8, 0, w - 10, 12), (236, 226, 200), dict(kind="gladki", edge=1)),
             (rect(w / 2 - 1, 2, w / 2 + 1, h), _shade(c, 0.7))]
    return Sprite(stack(w, h, parts, seed=1226), "portfel", rim=2, clean=False)


LALKI.update({
    # spółka 1956 (salon w Omaha): siedmioro wspólników — każdy inny strój, fryzura i barwa, chłodne barwy na koralowej ścianie
    "wb_doris": dict(kobieta=True, fryzura="fala", wlosy=(118, 80, 50), stroj="sukienka", gora=(52, 72, 122), dol=(52, 72, 122),
                     kolnierzyk=(246, 244, 238), buty=(40, 32, 30), szer=0.9),  # siostra
    "wb_alice": dict(kobieta=True, fryzura="kok", wlosy=(214, 210, 204), okulary=True,
                     stroj="sukienka", gora=(96, 100, 116), dol=(96, 100, 116), kolnierzyk=(248, 246, 240), buty=(36, 32, 30), szer=0.98),  # ciotka
    "wb_thompson": dict(fryzura="lysy", wlosy=(196, 192, 186), okulary=True, stroj="garnitur", gora=(70, 70, 78), dol=(66, 66, 74),
                        koszula=(244, 242, 236), krawat=None, mucha=(132, 34, 42), buty=(30, 28, 26), szer=1.04),  # teść
    "wb_peterson": dict(fryzura="krotkie", wlosy=(196, 150, 92), stroj="garnitur", gora=(70, 96, 122), dol=(66, 88, 112),
                        koszula=(240, 238, 230), krawat=(176, 74, 52), buty=(44, 34, 28), szer=1.0),  # przyjaciel
    "wb_peterson_m": dict(kobieta=True, fryzura="fala", wlosy=(184, 174, 164), stroj="sukienka", gora=(104, 58, 88), dol=(104, 58, 88),
                          kolnierzyk=(246, 242, 236), buty=(40, 30, 32), szer=0.96),  # jego matka
    "wb_wood": dict(fryzura="zaczesane", wlosy=(52, 40, 32), wasy=True, stroj="garnitur", gora=(60, 80, 72), dol=(56, 72, 66),
                    koszula=(240, 238, 230), krawat=(40, 58, 100), buty=(36, 30, 26), szer=1.06),  # szwagier
    "wb_monen": dict(fryzura="krotkie", wlosy=(32, 28, 26), stroj="garnitur", gora=(40, 44, 60), dol=(40, 44, 60), koszula=(246, 246, 242),
                     krawat=(124, 34, 40), buty=(28, 26, 24), szer=0.96),  # prawnik
})



# ---------- akt II: dom przy Farnam Street w 1958, dzień (dom_b, cena_znasz) — ten sam dom, skromni sąsiedzi, młode drzewo ----------

DRZEWO_MLODE = (300, 440, (262, 196))  # arkusz młodego drzewa, zaczep huśtawki na końcu bocznego konaru
HUSTAWKA = (70, 150)  # arkusz huśtawki: liny od zaczepu (35, 0), deska na y = 140


@lru_cache(None)
def bungalow58(v=0):
    """Parterowy domek sąsiadów z lat 50. (620 × 300): v0 bladożółty siding i brązowy dach, v1 szarozielony z grafitowym
    dachem; szerokie okno, drzwi, niski komin — tej samej skali co dom Buffettów (rezydencje wyrosną dopiero później)."""
    w, h = 620, 300
    c, d = (((236, 222, 160), (112, 82, 64)), ((176, 190, 170), (70, 72, 78)))[v]
    parts = [(rect(40, 120, 580, 300), c, dict(edge=2, shade=0.1)), (poly([(10, 128), (170, 40), (450, 40), (610, 128)]), d, dict(edge=2)),
             (rect(400, 10, 436, 70), (150, 100, 80), dict(edge=2))]
    for y in range(136, 296, 14):
        parts.append((rect(42, y, 578, y + 2), _shade(c, 0.88)))
    ox = (90, 330) if v == 0 else (330, 90)
    parts += [(rect(ox[0], 160, ox[0] + 180, 250), (236, 232, 222), dict(edge=2)), (rect(ox[0] + 8, 168, ox[0] + 172, 242), (176, 196, 206)),
              (rect(ox[0] + 88, 168, ox[0] + 92, 242), (236, 232, 222)), (rect(ox[1] + 40, 170, ox[1] + 100, 300), _shade(d, 1.2), dict(edge=2))]
    return Sprite(stack_d(w, h, parts, seed=1240 + v), f"bungalow58-{v}", rim=2, clean=False, crop=False)


@lru_cache(None)
def drzewo_mlode():
    """Młode drzewo w ogródku (300 × 440): smukły pień, jasna, niewielka korona z kółek, w prawo boczny konar — na jego końcu
    (DRZEWO_MLODE[2]) wisi huśtawka."""
    w, h = DRZEWO_MLODE[:2]
    r = random.Random(1244)
    pts = [(130 + r.uniform(-70, 70), 120 + r.uniform(-70, 50)) for _ in range(7)]
    kx, ky = DRZEWO_MLODE[2]
    parts = [(poly([(122, h), (140, h), (136, 150), (126, 150)]), (120, 90, 64), dict(edge=2)),
             (_band((134, 226), (kx + 8, ky - 2), 9), (120, 90, 64)), (_kolka(pts, 54), (128, 168, 84), dict(edge=2, kind="gnieciony", contrast=1.3)),
             (_kolka([(kx - 30, ky - 40), (kx - 4, ky - 30)], 30), (128, 168, 84), dict(edge=2, kind="gnieciony", contrast=1.3))]
    return Sprite(stack(w, h, parts, seed=1244), "drzewo-mlode", rim=2, clean=False, crop=False)


@lru_cache(None)
def hustawka():
    """Huśtawka na linach (70 × 150): dwie równoległe liny od pętli na konarze (zaczep w (35, 0)) do deski z czerwonego
    drewna na dole."""
    w, h = HUSTAWKA
    parts = [(rect(8, 0, 12, 138), (196, 180, 140)), (rect(58, 0, 62, 138), (196, 180, 140)), (rect(4, 0, 66, 5), (120, 90, 64)),
             (rect(2, 136, 68, 148), (176, 64, 54), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=1246), "hustawka", rim=1, clean=False, crop=False)


@lru_cache(None)
def karton(v=0):
    """Karton przeprowadzkowy (90 × 70): szara tektura, pasek taśmy, zagięte klapy; v — odcień i rozmiar napisu flamastrem."""
    w, h = 90, 70
    c = [(196, 160, 116), (184, 150, 108), (204, 172, 128)][v % 3]
    parts = [(rect(2, 8, w - 2, h - 2), c, dict(edge=2, shade=0.12)), (poly([(2, 8), (24, 0), (66, 0), (w - 2, 8)]), _shade(c, 1.1), dict(edge=1)),
             (rect(w / 2 - 6, 4, w / 2 + 6, h - 2), (220, 200, 150))]
    im = stack(w, h, parts, seed=1248 + v)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    r = random.Random(1248 + v)
    x0 = 10 if v % 2 else 56
    d.line([(x0 + i * 4, 40 + r.uniform(-2, 2)) for i in range(6)], fill=(40, 36, 40, 220), width=2)
    im.alpha_composite(warstwa)
    return Sprite(im, f"karton-{v}", rim=1, clean=False)


@lru_cache(None)
def lampka58():
    """Lampka stołowa (60 × 110) z salonu Buffettów: tikowa noga, kremowy abażur-bęben, mosiężny przycisk."""
    w, h = 60, 110
    parts = [(ell(30, 104, 24, 6), SA_TIK, dict(edge=2)), (rect(26, 46, 34, 104), SA_TIK, dict(edge=1)), (ell(30, 60, 8, 12), _shade(SA_TIK, 1.1)),
             (poly([(8, 0), (52, 0), (58, 48), (2, 48)]), SA_KREM, dict(edge=2, shade=0.1))]
    return Sprite(stack(w, h, parts, seed=1250), "lampka58", rim=2, clean=False)


@lru_cache(None)
def serwetka(n=3):
    """Papierowa serwetka (80 × 64) z rachunkiem ołówkiem: n wierszy cyfr (0–3), pod kreską suma."""
    w, h = 80, 64
    parts = [(poly([(2, 4), (76, 2), (78, 60), (4, 62)]), (248, 246, 240), dict(kind="gladki", edge=2))]
    im = stack(w, h, parts, seed=1252)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    r = random.Random(1252)
    for i in range(min(n, 3)):
        y = 12 + 12 * i
        x = 14
        for _ in range(4 + i % 2):  # cyfry jako krótkie zakrętasy
            d.arc([x, y, x + 7, y + 9], r.uniform(0, 120), r.uniform(220, 360), fill=(70, 70, 80, 230), width=2)
            x += 10
    if n >= 3:
        d.line([(12, 47), (66, 46)], fill=(70, 70, 80, 230), width=2)
        d.line([(14, 54), (60, 54)], fill=(70, 70, 80, 120), width=1)
    im.alpha_composite(warstwa)
    return Sprite(im, f"serwetka-{n}", rim=1, clean=False)


@lru_cache(None)
def olowek58():
    """Ołówek (8 × 56) do rachunku na serwetce: żółty, zaostrzony grafit u dołu w (4, 56). (Inny niż olowek(polowa) z aktu I.)"""
    w, h = 8, 56
    parts = [(rect(0, 0, w, 44), (236, 190, 60), dict(edge=1)), (rect(0, 0, w, 6), (210, 120, 120)), (poly([(0, 44), (w, 44), (4, h)]), (230, 206, 160)),
             (poly([(2, 51), (6, 51), (4, h)]), (50, 50, 56))]
    return Sprite(stack(w, h, parts, seed=1254), "olowek", rim=1, clean=False, crop=False)


@lru_cache(None)
def klucze58():
    """Klucze od domu na kółku (56 × 52): mosiężne kółko, dwa klucze z ząbkami, papierowa przywieszka."""
    w, h = 56, 52
    parts = [(ell(16, 14, 12, 12), MOSIADZ, dict(edge=1)), (ell(16, 14, 8, 8), (0, 0, 0)),
             (poly([(22, 20), (48, 40), (44, 44), (18, 24)]), (204, 190, 150), dict(edge=1)), (poly([(14, 24), (22, 50), (17, 51), (10, 26)]), (184, 176, 160), dict(edge=1)),
             (rect(36, 2, 54, 14), (240, 232, 206), dict(kind="gladki", edge=1))]
    im = stack(w, h, parts, seed=1256)
    a = np.asarray(im).copy()
    yy, xx = np.mgrid[0:h, 0:w]
    a[((xx - 16) ** 2 + (yy - 14) ** 2) < 60, 3] = 0  # dziurka kółka
    return Sprite(Image.fromarray(a, "RGBA"), "klucze58", rim=1, clean=False)


LALKI.update({
    # rodzina Buffettów w 1958 (dom_b, cena_znasz): żona w czerwonej sukience w kropki, córka (5 lat) i syn (4 lata)
    "wb_susie": dict(kobieta=True, fryzura="fala", wlosy=(62, 44, 34), stroj="sukienka", gora=(192, 56, 66), dol=(192, 56, 66),
                     wzor="kropki", wzor_kolor=(246, 240, 230), kolnierzyk=(246, 244, 238), buty=(150, 40, 48), szer=0.92),
    "wb_corka": dict(kobieta=True, fryzura="loki", wlosy=(126, 88, 56), kokarda=(236, 196, 70), stroj="sukienka", gora=(240, 204, 92),
                     dol=(240, 204, 92), kolnierzyk=(250, 248, 240), buty=(150, 60, 50), szer=0.84, nogi=-28),
    "wb_syn": dict(fryzura="krotkie", wlosy=(156, 110, 66), stroj="ogrodniczki", gora=(236, 238, 242), dol=(70, 100, 160), krawat=None,
                   buty=(70, 50, 40), szer=0.84, nogi=-28),
})


# ---------- akt II: przędzalnia Berkshire Hathaway w New Bedford, zima 1962 (berkshire, niedopalek) ----------
# paleta lokacji: cegła wołowej krwi, sadza, granit, bursztynowe okna hali (lampy nad krosnami), żelazo w zieleni butelkowej,
# zimowe szare niebo — inna niż salon (koral i tik), biura w Omaha (oliwka) i dom 1958 (błękit i zieleń trawnika)
NB_CEGLA = (146, 64, 46)
NB_SADZA = (58, 54, 56)
NB_GRANIT = (178, 174, 164)
NB_SZKLO = (222, 172, 96)
NB_ZELAZO = (50, 72, 62)
FABRYKA_NB = (1800, 560)  # arkusz hali: szerokość, wysokość (dół hali = dół arkusza)
NB_BRAMA = (770, 290, 1030, 560)  # otwór bramy w arkuszu hali (x0, y0, x1, y1), łuk u góry
NB_OKNA = tuple((x, y, x + 56, y + 72) for y in (140, 236, 332) for x in range(42, 1760, 98)
                if not (1160 <= x <= 1300) and not (y > 200 and 690 <= x <= 1060)) + tuple((x, 446, x + 56, 518) for x in range(42, 1760, 98) if not (690 <= x <= 1060))
NB_SZYLD_Y = 222  # górna krawędź szyldu w arkuszu hali (nad łukiem bramy)


@lru_cache(None)
def fabryka_nb():
    """Hala przędzalni (1800 × 560): długi ceglany gmach na cztery kondygnacje, rzędy okien z granitowymi parapetami
    (bursztynowe światło lamp nad krosnami, w oknach ciemne ramy krosien — czółenka stawia scena), wieża schodowa
    z piramidalnym dachem, gzyms z granitu, w parterze łukowa brama z odsuniętymi żelaznymi skrzydłami (otwór NB_BRAMA:
    ciemne wnętrze z poświatą)."""
    w, h = FABRYKA_NB
    c = NB_CEGLA
    parts = [(rect(0, 116, w, h), c, dict(edge=2, shade=0.12)), (rect(0, 96, w, 120), (70, 74, 84), dict(edge=2)),
             (rect(0, 112, w, 124), NB_GRANIT, dict(edge=1)), (rect(1150, 44, 1310, 120), c, dict(edge=2, shade=0.1)),
             (poly([(1140, 50), (1230, 2), (1320, 50)]), (70, 74, 84), dict(edge=2)), (rect(1140, 44, 1320, 54), NB_GRANIT, dict(edge=1))]
    r = random.Random(1260)
    for y in range(130, h, 12):  # rzędy cegieł (spoina w ciemniejszym odcieniu)
        parts.append((rect(0, y, w, y + 2), _shade(c, 0.78)))
    for y in range(62, 116, 12):
        parts.append((rect(1150, y, 1310, y + 2), _shade(c, 0.78)))
    for x0, y0, x1, y1 in NB_OKNA + ((1202, 60, 1258, 104),):
        parts += [(rect(x0 - 4, y0 - 8, x1 + 4, y0), _shade(c, 0.86)), (rect(x0, y0, x1, y1), NB_SZKLO, dict(edge=1)),
                  (rect(x0, y0, x1, y0 + 12), _shade(NB_SZKLO, 0.84)),  # górna szyba w cieniu nadproża
                  (rect(x0 + 6, y0 + 52, x1 - 6, y1 - 4), _shade(NB_SADZA, 1.15)),  # korpus krosna pod parapetem okna
                  (rect(x0 + 10, y0 + 22, x0 + 14, y1 - 4), NB_SADZA), (rect(x1 - 14, y0 + 22, x1 - 10, y1 - 4), NB_SADZA),  # słupki krosna
                  (rect(x0 + 6, y0 + 24, x1 - 6, y0 + 29), NB_SADZA),  # belka bidła, po niej biega czółenko
                  (rect(x0 + 27, y0, x0 + 29, y1), (120, 100, 70)), (rect(x0, y0 + 40, x1, y0 + 42), (120, 100, 70)),  # szprosy
                  (rect(x0 - 6, y1, x1 + 6, y1 + 8), NB_GRANIT, dict(edge=1))]
    bx0, by0, bx1, by1 = NB_BRAMA
    parts += [(rect(bx0 - 30, by0 - 20, bx1 + 30, by1), NB_GRANIT, dict(edge=2)), (ell((bx0 + bx1) / 2, by0 + 10, (bx1 - bx0) / 2 + 30, 50), NB_GRANIT, dict(edge=2)),
              (rect(bx0, by0 + 10, bx1, by1), (40, 33, 31)), (ell((bx0 + bx1) / 2, by0 + 10, (bx1 - bx0) / 2, 36), (40, 33, 31)),
              (rect(bx0 + 64, by0 + 70, bx1 - 64, by1 - 84), (62, 50, 42)),  # tylna ściana hali w półmroku
              (poly([(bx0, by1), (bx1, by1), (bx1 - 64, by1 - 84), (bx0 + 64, by1 - 84)]), (84, 70, 58)),  # posadzka w głąb
              (rect(bx0 + 112, by0 + 130, bx1 - 112, by1 - 84), (196, 150, 84))]  # uchylone drzwi w głębi: bursztynowe światło
    for k in range(3):  # krosna w głębi hali: ciemne ramy na tle tylnej ściany
        kx = bx0 + 74 + k * 44
        if k == 1:
            continue
        parts += [(rect(kx, by1 - 150, kx + 4, by1 - 84), (30, 26, 26)), (rect(kx + 30, by1 - 150, kx + 34, by1 - 84), (30, 26, 26)),
                  (rect(kx - 2, by1 - 152, kx + 36, by1 - 146), (30, 26, 26)), (rect(kx + 2, by1 - 120, kx + 32, by1 - 92), (36, 30, 28))]
    for k in range(3):
        kx = bx1 - 108 + k * 44 - 44
        if k == 1:
            continue
        parts += [(rect(kx, by1 - 150, kx + 4, by1 - 84), (30, 26, 26)), (rect(kx + 30, by1 - 150, kx + 34, by1 - 84), (30, 26, 26)),
                  (rect(kx - 2, by1 - 152, kx + 36, by1 - 146), (30, 26, 26)), (rect(kx + 2, by1 - 120, kx + 32, by1 - 92), (36, 30, 28))]
    for lx in (bx0 + 90, (bx0 + bx1) / 2, bx1 - 90):  # lampy na długich przewodach
        parts += [(rect(lx - 1, by0 + 40, lx + 1, by0 + 112), (30, 26, 26)), (ell(lx, by0 + 116, 12, 6), (236, 196, 120))]
    for side in (-1, 1):  # odsunięte skrzydła bramy: żelazne pręty
        xa = bx0 - 26 if side < 0 else bx1 + 2
        parts.append((rect(xa, by0 + 30, xa + 24, by1), NB_ZELAZO, dict(edge=1)))
        for k in range(4):
            parts.append((rect(xa + 3 + 5 * k, by0 + 36, xa + 5 + 5 * k, by1 - 4), _shade(NB_ZELAZO, 1.4)))
    parts.append((rect(0, h - 18, w, h), NB_GRANIT, dict(edge=1)))  # granitowy cokół
    return Sprite(stack_d(w, h, parts, seed=1260), "fabryka-nb", rim=2, clean=False, crop=False, pad=0)


@lru_cache(None)
def mlyny_dal():
    """Dalsze przędzalnie nad zatoką (2200 × 300): sine bryły hal z kominami i wieżą, bez detalu (plan miasta)."""
    w, h = 2200, 300
    c = (128, 116, 120)
    parts = []
    for x, bw, bh in ((0, 420, 150), (380, 300, 190), (700, 520, 140), (1180, 380, 210), (1520, 460, 160), (1940, 300, 180)):
        parts.append((rect(x, h - bh, x + bw, h), c, dict(edge=2)))
        for k in range(int(bw / 60)):
            parts.append((rect(x + 20 + 60 * k, h - bh + 24, x + 44 + 60 * k, h - bh + 50), _shade(c, 1.18)))
    for x, ch in ((300, 260), (980, 230), (1700, 280)):
        parts.append((poly([(x - 16, h), (x + 16, h), (x + 10, h - ch), (x - 10, h - ch)]), _shade(c, 0.92), dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=1262), "mlyny-dal", rim=2, clean=False, crop=False, pad=0)


KOMIN_NB = (150, 760, 40)  # arkusz komina: szerokość, wysokość, y wylotu (środek)


@lru_cache(None)
def komin_nb():
    """Wysoki komin przędzalni (150 × 760): zwężający się ceglany trzon, granitowe opaski, poczerniały wylot."""
    w, h, _ = KOMIN_NB
    c = _shade(NB_CEGLA, 0.95)
    parts = [(poly([(14, h), (w - 14, h), (w - 40, 50), (40, 50)]), c, dict(edge=2, shade=0.14)),
             (rect(30, 30, w - 30, 58), NB_GRANIT, dict(edge=2)), (rect(36, 22, w - 36, 32), NB_SADZA, dict(edge=1))]
    for y in range(80, h, 14):
        f = (y - 50) / (h - 50)
        x0, x1 = 40 - 26 * f, w - 40 + 26 * f
        parts.append((rect(x0 + 2, y, x1 - 2, y + 2), _shade(c, 0.78)))
    for y in (300, 560):
        f = (y - 50) / (h - 50)
        parts.append((rect(40 - 26 * f - 4, y, w - 40 + 26 * f + 4, y + 14), NB_GRANIT, dict(edge=1)))
    parts.append((rect(40, 58, w - 40, 120), _shade(NB_SADZA, 1.2)))  # sadza pod wylotem
    return Sprite(stack(w, h, parts, seed=1264), "komin-nb", rim=2, clean=False, crop=False)


SZYLD_NB = (440, 76, (24, 14), (416, 14))  # arkusz szyldu: szerokość, wysokość, lewa i prawa śruba


@lru_cache(None)
def szyld_nb():
    """Szyld nad bramą (440 × 76): tablica w zieleni butelkowej w żelaznej ramie, kremowe litery „BERKSHIRE HATHAWAY”
    (zwykłe litery, bez firmowego kroju), dwie śruby u góry."""
    w, h, (lx, ly), (rx, ry) = SZYLD_NB
    parts = [(rect(0, 6, w, h), _shade(NB_ZELAZO, 0.8), dict(edge=2)), (rect(8, 14, w - 8, h - 8), NB_ZELAZO, dict(edge=1)),
             _tekst("BERKSHIRE HATHAWAY", 26, (w / 2, 44), (238, 226, 194)),
             (ell(lx, ly, 7, 7), (150, 150, 146), dict(edge=1)), (ell(rx, ry, 7, 7), (150, 150, 146), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1266), "szyld-nb", rim=2, clean=False, crop=False)


@lru_cache(None)
def sruba():
    """Śruba z łbem (24 × 44): szary łeb sześciokątny, gwintowany trzpień."""
    w, h = 24, 44
    parts = [(poly([(2, 4), (8, 0), (16, 0), (22, 4), (22, 12), (2, 12)]), (150, 150, 146), dict(edge=1)), (rect(8, 12, 16, 42), (130, 128, 124), dict(edge=1))]
    for y in range(16, 40, 5):
        parts.append((rect(7, y, 17, y + 2), (96, 94, 92)))
    return Sprite(stack(w, h, parts, seed=1268), "sruba", rim=1, clean=False, crop=False)


@lru_cache(None)
def bela_nb(obrot=0):
    """Bela niesprzedanego płótna widziana z boku (180 × 180): spirala zwojów w szarym beżu, kurz; obrot 0..3 — co 22,5°
    (toczy się)."""
    w = h = 180
    c = (222, 210, 182)  # surowe płótno bawełniane, przykurzone
    parts = [(ell(90, 90, 86, 86), c, dict(edge=3, shade=0.16)), (ell(90, 90, 22, 22), (150, 112, 72), dict(edge=2)), (ell(90, 90, 10, 10), (60, 50, 44))]
    im = stack(w, h, parts, seed=1270)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    a0 = obrot * math.pi / 8
    pts = [(90 + (24 + 62 * s / 6.0) * math.cos(a0 + s * 2 * math.pi), 90 + (24 + 62 * s / 6.0) * math.sin(a0 + s * 2 * math.pi)) for s in [i / 60 for i in range(0, 361)]]
    d.line(pts, fill=(170, 154, 124, 210), width=2)
    d.line([(90 + 86 * math.cos(a0 + 0.3), 90 + 86 * math.sin(a0 + 0.3)), (90 + 70 * math.cos(a0 + 0.5), 90 + 70 * math.sin(a0 + 0.5))], fill=(120, 106, 86, 220), width=3)
    im.alpha_composite(warstwa)
    return Sprite(im, f"bela-nb-{obrot}", rim=2, clean=False, crop=False)


@lru_cache(None)
def niedopalek():
    """Niedopałek cygara (60 × 16): brązowy ogarek z opaską, szary popiół na końcu."""
    w, h = 60, 16
    parts = [(rect(2, 3, 44, 13), (112, 72, 46), dict(edge=1)), (rect(16, 3, 24, 13), (176, 40, 40)), (rect(44, 3, 58, 13), (180, 176, 170), dict(edge=1)),
             (rect(52, 5, 58, 11), (220, 90, 50))]
    return Sprite(stack(w, h, parts, seed=1272), "niedopalek", rim=1, clean=False, crop=False)


@lru_cache(None)
def teczka_nb():
    """Skórzana teczka (210 × 160), bez napisów: brązowa skóra, mosiężne zamki, rączka u góry."""
    w, h = 210, 160
    c = (120, 76, 48)
    parts = [(rect(78, 0, 132, 26), _shade(c, 0.8), dict(edge=2)), (rect(90, 8, 120, 26), (0, 0, 0)),
             (rect(0, 22, w, h), c, dict(edge=2, shade=0.14)), (rect(0, 22, w, 64), _shade(c, 1.1), dict(edge=2)),
             (rect(40, 56, 60, 74), MOSIADZ, dict(edge=1)), (rect(w - 60, 56, w - 40, 74), MOSIADZ, dict(edge=1))]
    im = stack(w, h, parts, seed=1274)
    a = np.asarray(im).copy()
    a[8:26, 90:120, 3] = 0  # dziura rączki
    return Sprite(Image.fromarray(a, "RGBA"), "teczka-nb", rim=2, clean=False, crop=False)


LALKI.update({
    # W3 w kapeluszu (wyjazdy do New Bedford 1962–1965): ten sam garnitur taupe, szary fedora
    "wb_warren3k": dict(fryzura="zaczesane", wlosy=(96, 70, 50), okulary_duze=True, stroj="garnitur", gora=(150, 138, 116), dol=(150, 138, 116),
                        koszula=(244, 242, 234), krawat=(150, 52, 44), buty=(36, 28, 24), szer=0.96, ziarno="warren3", kapelusz="fedora",
                        kapelusz_kolor=(96, 92, 86)),
})


# ---------- akt II: gabinet prezesa przędzalni w New Bedford, 1964 (stanton, umowa, dluto, przejecie, m200, tonie) —
# ciemny dąb, bordowa skóra, tynk pożółkły od cygar, mosiądz; za wewnętrznym oknem tkalnia w bursztynowym świetle ----------

GB_DAB = (78, 50, 32)  # ciemny dąb boazerii i drzwi
GB_DAB_J = (128, 86, 52)  # jaśniejszy dąb opasek i listew
GB_MAHON = (150, 78, 48)  # mahoń biurka (jaśniejszy i cieplejszy od boazerii: biurko odcina się od ściany)
GB_TYNK = (196, 174, 128)  # tynk pożółkły od dymu cygar
GB_BORDO = (116, 34, 42)  # bordowa skóra fotela
GB_X0, GB_Y0 = -360, -240
GB_DRZWI = (70, 290, 260, 700)  # otwór drzwi na korytarz (wycięty); skrzydło osobno, zawias z lewej
GB_OKNO = (690, 120, 1210, 440)  # wewnętrzne okno na tkalnię (wycięte); rama ze szprosami osobno
GB_OBRAZ = (338, 150, 562, 318)  # obraz: statek wielorybniczy pod żaglami (New Bedford)
GB_HALA = (760, 560)  # arkusz tkalni za oknem (większy od okna: hala może się przechylić)
GB_HALA_POZ = (570, -60)  # lewy górny róg arkusza tkalni na scenie (środek arkusza = środek okna)
GB_KROSNA = (tuple((x, 400, 0.55) for x in (70, 190, 310, 430, 550, 670)) + tuple((x, 462, 0.75) for x in (40, 210, 380, 550, 720))
             + tuple((x, 560, 1.0) for x in (120, 360, 600)))  # krosna na arkuszu tkalni: x, dół, skala (od tylnego rzędu)
GB_BIURKO = (440, 170)  # biurko od frontu: szerokość, wysokość (blat 16 px)
GB_FOTEL = (200, 330, 196)  # fotel obrotowy z boku (oparcie z prawej): szerokość, wysokość arkusza, y siedziska


@lru_cache(None)
def gabinet_sciana():
    """Ściana gabinetu prezesa (2000 × 940; 1 px arkusza = 1 px kadru): tynk pożółkły od cygar, ciemnodębowy gzyms
    i listwa obrazowa, dębowa boazeria w płyciny do wysokości blatu; z lewej otwór drzwi na korytarz (wycięty) w jasnej
    dębowej opasce z naczółkiem; między drzwiami a oknem obraz w złoconej ramie — statek wielorybniczy pod pełnymi
    żaglami na sinym morzu; z prawej szerokie wewnętrzne okno na tkalnię (wycięte) z parapetem."""
    w, h = 2000, 940
    U = lambda x: x - GB_X0  # noqa: E731
    V = lambda y: y - GB_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), GB_TYNK, dict(edge=0, shade=0.06, contrast=0.35)),
             (rect(0, V(-40), w, V(26)), GB_DAB, dict(edge=2, shade=0.1)), (rect(0, V(26), w, V(34)), GB_DAB_J, dict(edge=1)),
             (rect(0, V(108), w, V(116)), GB_DAB, dict(edge=1)),
             (rect(0, V(430), w, h), GB_DAB, dict(edge=2, shade=0.12)), (rect(0, V(424), w, V(438)), GB_DAB_J, dict(edge=2)),
             (rect(0, V(676), w, h), _shade(GB_DAB, 0.7), dict(edge=2))]
    for x in range(-340, 1640, 150):  # płyciny boazerii
        parts += [(rect(U(x + 14), V(458), U(x + 136), V(660)), _shade(GB_DAB, 1.12), dict(edge=1)),
                  (rect(U(x + 26), V(470), U(x + 124), V(648)), _shade(GB_DAB, 0.9), dict(edge=1))]
    d0, e0, d1, e1 = GB_DRZWI
    parts += [(rect(U(d0 - 22), V(e0 - 22), U(d1 + 22), V(e1)), GB_DAB_J, dict(edge=2)),
              (rect(U(d0 - 34), V(e0 - 40), U(d1 + 34), V(e0 - 18)), _shade(GB_DAB_J, 0.86), dict(edge=2))]
    o0, p0, o1, p1 = GB_OKNO
    parts += [(rect(U(o0 - 24), V(p0 - 24), U(o1 + 24), V(p1 + 18)), GB_DAB_J, dict(edge=2)),
              (rect(U(o0 - 38), V(p1 + 12), U(o1 + 38), V(p1 + 30)), _shade(GB_DAB_J, 0.84), dict(edge=2))]
    b0, c0, b1, c1 = GB_OBRAZ
    morze = c1 - 50
    parts += [(rect(U(b0 - 14), V(c0 - 14), U(b1 + 14), V(c1 + 14)), MOSIADZ, dict(edge=2)),
              (rect(U(b0), V(c0), U(b1), V(c1)), (156, 158, 140), dict(edge=1)),  # niebo w werniksie
              (rect(U(b0), V(morze), U(b1), V(c1)), (64, 82, 86), dict(edge=0)),
              (poly([(U(b0 + 52), V(morze - 4)), (U(b0 + 170), V(morze - 4)), (U(b0 + 156), V(morze + 14)), (U(b0 + 64), V(morze + 14))]), (52, 36, 28))]
    for mx, mh in ((b0 + 84, 106), (b0 + 112, 118), (b0 + 140, 96)):  # trzy maszty z żaglami
        parts += [(rect(U(mx - 2), V(morze - mh), U(mx + 2), V(morze - 2)), (52, 36, 28))]
        for k in range(3):
            y0 = morze - mh + 10 + k * 30
            parts.append((poly([(U(mx - 16 + 2 * k), V(y0)), (U(mx + 16 - 2 * k), V(y0)), (U(mx + 19 - 2 * k), V(y0 + 24)), (U(mx - 13 + 2 * k), V(y0 + 24))]),
                          (232, 222, 196), dict(edge=1)))
    parts.append((poly([(U(b0 + 140), V(morze - 92)), (U(b0 + 196), V(morze - 6)), (U(b0 + 142), V(morze - 6))]), (226, 214, 186), dict(edge=1)))

    def detale(d0_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        r = random.Random(1300)
        for y in range(V(130), V(420), 6):  # zacieki dymu na tynku: smugi ciemniejszej żółci pod sufitem
            a = int(60 * (1 - (y - V(130)) / (V(420) - V(130))))
            d.line([(0, y + r.uniform(-1, 1)), (w, y + r.uniform(-1, 1))], fill=(150, 120, 70, a // 5), width=3)
        for x in range(0, w, 9):  # słoje boazerii
            d.line([(x, V(440)), (x + r.uniform(-3, 3), V(676))], fill=_shade(GB_DAB, 0.82) + (60,), width=1)
        for k in range(14):  # fale na morzu obrazu
            x = U(b0 + 10 + r.uniform(0, b1 - b0 - 40))
            y = V(morze + 14 + r.uniform(0, 30))
            d.line([(x, y), (x + 18, y - 3), (x + 30, y)], fill=(196, 206, 200, 170), width=2)
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1300, detale=detale)
    a = np.asarray(im.getchannel("A")).copy()
    a[V(e0):V(e1), U(d0):U(d1)] = 0  # otwór drzwi
    a[V(p0):V(p1), U(o0):U(o1)] = 0  # otwór okna na tkalnię
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "gabinet-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gabinet_okno():
    """Rama wewnętrznego okna na tkalnię (520 × 320, wymiar otworu): dębowa rama, szprosy na sześć szyb, na szybach
    delikatne refleksy i przydymienie (szyby półprzejrzyste — za nimi tkalnia)."""
    o0, p0, o1, p1 = GB_OKNO
    w, h = o1 - o0, p1 - p0
    c = GB_DAB_J
    parts = [(rect(0, 0, w, 10), c, dict(edge=1)), (rect(0, h - 10, w, h), c, dict(edge=1)), (rect(0, 0, 10, h), c, dict(edge=1)),
             (rect(w - 10, 0, w, h), c, dict(edge=1)), (rect(0, h / 2 - 3, w, h / 2 + 3), c, dict(edge=1))]
    for x in (w / 3, 2 * w / 3):
        parts.append((rect(x - 3, 0, x + 3, h), c, dict(edge=1)))
    im = stack(w, h, parts, seed=1302)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    d.rectangle([10, 10, w - 10, h - 10], fill=(214, 206, 180, 34))  # przydymione szkło
    for i in range(6):  # refleksy: ukośne smugi w każdej szybie
        cx = (i % 3) * w / 3 + w / 6
        cy = (i // 3) * h / 2 + h / 4
        d.line([(cx - 40, cy + 30), (cx + 10, cy - 40)], fill=(255, 250, 236, 70), width=6)
        d.line([(cx - 8, cy + 36), (cx + 30, cy - 18)], fill=(255, 250, 236, 50), width=3)
    im.alpha_composite(warstwa)
    return Sprite(im, "gabinet-okno", rim=0, clean=False, pad=0, crop=False)


def _krosno(parts, x, yb, k):
    """Krosno mechaniczne w skali k: ciemne żeliwne ramy, koło zamachowe z boku, osnowa (cienkie nitki rysuje detale)
    i nawój płótna — jasny pas; batan i czółenko rusza scena."""
    ram = (40, 44, 44)
    parts += [(rect(x - 60 * k, yb - 112 * k, x + 60 * k, yb - 104 * k), ram, dict(edge=1)),
              (rect(x - 60 * k, yb - 110 * k, x - 52 * k, yb), ram, dict(edge=1)), (rect(x + 52 * k, yb - 110 * k, x + 60 * k, yb), ram, dict(edge=1)),
              (rect(x - 52 * k, yb - 98 * k, x + 52 * k, yb - 92 * k), (90, 66, 46), dict(edge=1)),
              (rect(x - 50 * k, yb - 44 * k, x + 50 * k, yb - 30 * k), (226, 216, 190), dict(edge=1)),
              (rect(x - 58 * k, yb - 14 * k, x + 58 * k, yb), _shade(ram, 0.8), dict(edge=1)),
              (ell(x + 62 * k, yb - 50 * k, 24 * k, 24 * k), ram, dict(edge=1)), (ell(x + 62 * k, yb - 50 * k, 15 * k, 15 * k), (84, 70, 56)),
              (ell(x + 62 * k, yb - 50 * k, 5 * k, 5 * k), ram)]


@lru_cache(None)
def gabinet_hala():
    """Tkalnia za oknem gabinetu (760 × 560): ciepły półmrok, ceglana ściana w głębi, wał transmisyjny pod sufitem
    z pasami do krosien, lampy na długich przewodach z plamami światła, posadzka z desek; trzy rzędy krosien
    (GB_KROSNA) — ciemne żeliwne sylwetki z jasnym pasem płótna."""
    w, h = GB_HALA
    parts = [(rect(0, 0, w, h), (74, 50, 40), dict(edge=0, shade=0.14)),
             (rect(0, 380, w, h), (110, 88, 66), dict(edge=0, shade=0.12))]
    parts.append((rect(0, 214, w, 222), (36, 32, 30), dict(edge=1)))  # wał transmisyjny
    for x, yb, k in GB_KROSNA:  # pasy z kół wału do kół zamachowych krosien
        kx, ky = x + 62 * k, yb - 50 * k
        parts += [(poly([(kx - 14 * k - 2, 218), (kx - 14 * k + 2, 218), (kx - 20 * k + 2, ky), (kx - 20 * k - 2, ky)]), (58, 40, 30)),
                  (poly([(kx + 14 * k - 2, 218), (kx + 14 * k + 2, 218), (kx + 20 * k + 2, ky), (kx + 20 * k - 2, ky)]), (58, 40, 30)),
                  (ell(kx, 218, 15 * k + 2, 8), (52, 48, 46), dict(edge=1))]
    for x in range(60, w, 180):  # lampy
        parts += [(rect(x - 1, 0, x + 1, 250), (36, 30, 28)), (poly([(x - 18, 252), (x + 18, 252), (x + 9, 238), (x - 9, 238)]), (52, 62, 56)),
                  (ell(x, 254, 11, 4), (252, 216, 132))]
    for x, yb, k in GB_KROSNA:
        _krosno(parts, x, yb, k)

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        for x in range(60, w, 180):  # bursztynowe plamy światła lamp
            d.ellipse([x - 90, 240, x + 90, 330], fill=(250, 200, 110, 36))
            d.ellipse([x - 120, 390, x + 120, 450], fill=(250, 200, 110, 30))
        for y in range(392, h, 18):  # deski posadzki
            d.line([(0, y), (w, y)], fill=(80, 64, 50, 110), width=2)
        for x, yb, k in GB_KROSNA:  # osnowa: cienkie jasne nitki
            for i in range(9):
                xx = x - 46 * k + i * 11.5 * k
                d.line([(xx, yb - 92 * k), (xx, yb - 44 * k)], fill=(236, 226, 200, 160), width=1)
        im.alpha_composite(warstwa)
    return Sprite(stack_d(w, h, parts, seed=1304, detale=detale), "gabinet-hala", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gabinet_drzwi():
    """Skrzydło drzwi gabinetu (190 × 410): ciemny dąb w dwie płyciny, w górnej matowa szyba, mosiężna klamka po prawej
    (zawias po lewej)."""
    w, h = GB_DRZWI[2] - GB_DRZWI[0], GB_DRZWI[3] - GB_DRZWI[1]
    parts = [(rect(0, 0, w, h), GB_DAB, dict(edge=2, shade=0.12)), (rect(22, 22, w - 22, 190), (214, 206, 180), dict(kind="gladki", edge=2)),
             (rect(22, 220, w - 22, h - 24), _shade(GB_DAB, 1.12), dict(edge=1)), (rect(34, 232, w - 34, h - 36), _shade(GB_DAB, 0.9), dict(edge=1)),
             (rect(w - 34, h * 0.5 - 4, w - 12, h * 0.5 + 4), MOSIADZ, dict(edge=1)), (ell(w - 24, h * 0.5, 8, 8), MOSIADZ, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1306), "gabinet-drzwi", rim=2, clean=False, crop=False)


@lru_cache(None)
def biurko_gb():
    """Biurko prezesa od frontu (440 × 170): mahoń, gruby blat, dwa kontenery po trzy szuflady z mosiężnymi uchwytami,
    cofnięta płycina pośrodku, cokół."""
    w, h = GB_BIURKO
    c = GB_MAHON
    parts = [(rect(10, 16, w - 10, h), c, dict(edge=2, shade=0.12)), (rect(0, 0, w, 18), _shade(c, 1.24), dict(edge=2)),
             (rect(160, 26, w - 160, h - 26), _shade(c, 0.78), dict(edge=1)), (rect(176, 40, w - 176, h - 40), _shade(c, 0.92), dict(edge=1)),
             (rect(0, h - 12, w, h), _shade(c, 0.66), dict(edge=2))]
    for x0 in (20, w - 150):
        parts.append((rect(x0, 24, x0 + 130, h - 14), _shade(c, 1.1), dict(edge=1)))
        for k in range(3):
            y0 = 30 + k * 42
            parts += [(rect(x0 + 8, y0, x0 + 122, y0 + 36), _shade(c, 1.0), dict(edge=1)),
                      (rect(x0 + 50, y0 + 15, x0 + 80, y0 + 21), MOSIADZ, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1308), "biurko-gb", rim=2, clean=False, crop=False)


@lru_cache(None)
def fotel_gb():
    """Fotel obrotowy prezesa z boku (200 × 330; siedzący zwrócony w lewo, oparcie z prawej): wysokie oparcie z bordowej
    skóry pikowanej mosiężnymi ćwiekami, poręcz, siedzisko, kolumna i pięcioramienna podstawa na kółkach."""
    w, h, sy = GB_FOTEL
    c = GB_BORDO
    parts = [(poly([(132, 196), (128, 30), (140, 10), (174, 6), (190, 22), (192, 200)]), c, dict(edge=2, shade=0.16)),
             (rect(24, sy - 18, 192, sy + 14), _shade(c, 1.1), dict(edge=2)),
             (rect(30, 126, 170, 142), _shade(c, 0.86), dict(edge=2)), (rect(140, 142, 152, sy - 16), (52, 44, 42), dict(edge=1)),
             (rect(102, sy + 14, 114, 286), (60, 56, 54), dict(edge=1)),
             (poly([(108, 282), (14, 304), (16, 312), (108, 292), (196, 312), (198, 304)]), (60, 56, 54), dict(edge=1)),
             (ell(20, 316, 10, 10), (40, 38, 38)), (ell(190, 316, 10, 10), (40, 38, 38)), (ell(108, 318, 9, 9), (40, 38, 38))]
    for y in range(28, 196, 26):
        for x in (146, 170):
            parts.append((ell(x + (y % 52) / 4, y, 3.5, 3.5), _shade(c, 0.7)))
    for y in range(16, 200, 14):
        parts.append((ell(134, y, 2.6, 2.6), MOSIADZ))
    return Sprite(stack(w, h, parts, seed=1310), "fotel-gb", rim=2, clean=False, crop=False)


@lru_cache(None)
def popielniczka_gb():
    """Mosiężna popielniczka (80 × 26): płaska misa z rowkami na cygara."""
    w, h = 80, 26
    parts = [(ell(40, 16, 38, 9), MOSIADZ, dict(edge=1)), (ell(40, 13, 30, 6), _shade(MOSIADZ, 0.7)),
             (rect(8, 6, 18, 12), MOSIADZ, dict(edge=1)), (rect(62, 6, 72, 12), MOSIADZ, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1312), "popielniczka-gb", rim=1, clean=False, crop=False)


LALKI.update({
    # prezes przędzalni, 1964: siwy, w ciemnej kamizelce z dewizką, koszula z podwiniętymi rękawami nie — mankiety i bordowa
    # mucha; tęgi (szerszy korpus)
    "wb_stanton": dict(fryzura="siwe", wlosy=(206, 202, 196), siwe=True, wasy=True, stroj="kamizelka", gora=(58, 56, 64), dol=(58, 56, 64),
                       koszula=(240, 236, 226), krawat=None, mucha=(112, 30, 40), buty=(30, 24, 22), szer=1.16),
})


# ---------- list prezesa przędzalni, 1964 (list, wscieklosc, dluto) ----------

KOPERTA_BH = (76, 38)
LIST_BH = (280, 364)  # arkusz listu (rysowany ok. 3,5 raza mniejszy: w dłoni ok. 80 × 104)


@lru_cache(None)
def koperta_bh():
    """Koperta przędzalni (76 × 38): kremowa, w lewym górnym rogu czerwony nadruk nadawcy, adres atramentem, znaczek."""
    w, h = KOPERTA_BH
    c = (240, 232, 212)
    parts = [(rect(1, 1, w - 1, h - 1), c, dict(kind="gladki", edge=2)),
             (poly([(2, 2), (w / 2, h * 0.5), (w - 2, 2)]), _shade(c, 0.9), dict(kind="gladki")),
             (rect(w - 16, 4, w - 5, 15), (176, 52, 48), dict(kind="gladki", edge=1)), (rect(w - 14, 6, w - 7, 13), (214, 120, 96))]
    im = stack(w, h, parts, seed=1240)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    for y in (6, 9):  # nadruk nadawcy
        d.line([(4, y), (24 - 4 * (y == 9), y)], fill=(150, 40, 40, 230), width=1)
    for i, y in enumerate((23, 28)):  # adres
        d.line([(x, y + 1.2 * math.sin(x * 0.6)) for x in np.arange(24 + 5 * i, w - 16 - 6 * i, 2)], fill=(52, 66, 130, 220), width=1)
    im.alpha_composite(warstwa)
    return Sprite(im, "koperta-bh", rim=1, clean=False)


@lru_cache(None)
def list_bh():
    """List prezesa (280 × 364): nagłówek „BERKSHIRE HATHAWAY INC. · NEW BEDFORD, MASS.”, maszynopis w szarych wierszach,
    na środku duża cena „$11 3/8”, podpis atramentem."""
    w, h = LIST_BH
    c = (246, 242, 230)
    parts = [(rect(2, 2, w - 2, h - 2), c, dict(kind="gladki", edge=3)),
             (glyphs("BERKSHIRE HATHAWAY INC.", 17, FONT_MASZ, 0, (w / 2, 30), "mm"), (150, 40, 40), dict(kind="gladki", rough=0.3)),
             (glyphs("NEW BEDFORD, MASS.", 11, FONT_MASZ, 0, (w / 2, 48), "mm"), (150, 40, 40), dict(kind="gladki", rough=0.3)),
             (rect(24, 58, w - 24, 60), (150, 40, 40)),
             (glyphs("Dear Mr. Buffett,", 14, FONT_MASZ, 0, (26, 86), "lm"), INK, dict(kind="gladki", rough=0.3)),
             (glyphs("$11 3/8", 54, FONT_MASZ, 0, (w / 2, 186), "mm"), INK, dict(kind="gladki", rough=0.4)),
             (glyphs("per share", 14, FONT_MASZ, 0, (w / 2, 222), "mm"), INK, dict(kind="gladki", rough=0.3))]
    im = stack(w, h, parts, seed=1242)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    r = random.Random(1242)
    for y in (108, 122, 136, 244, 258, 272):  # wiersze maszynopisu
        d.line([(26, y), (w - 26 - r.uniform(0, 70), y)], fill=(120, 116, 110, 170), width=3)
    pts = [(150 + 4 * i, 312 + 7 * math.sin(i * 1.3) - 0.4 * i) for i in range(24)]  # podpis
    d.line(pts, fill=(40, 52, 110, 230), width=2)
    im.alpha_composite(warstwa)
    return Sprite(im, "list-bh", rim=2, clean=False)


@lru_cache(None)
def nozyk64():
    """Nożyk do listów (70 × 12): chromowane ostrze zwężone w szpic, rączka z ciemnego drewna z mosiężną skuwką."""
    w, h = 70, 12
    parts = [(poly([(24, 3), (68, 6), (24, 9)]), B64_CHROM, dict(kind="gladki", edge=1)),
             (rect(2, 2, 22, 10), (70, 44, 30), dict(edge=1)), (rect(20, 2, 26, 10), MOSIADZ, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1244), "nozyk64", rim=1, clean=False)


@lru_cache(None)
def kalendarz64_rok(rok):
    """Ochrowy nagłówek kalendarza ściennego w biurze w Omaha z rokiem (ściana ma namalowany „1952”); 100 × 42, kładzie się
    na nagłówek z B64_KALENDARZ."""
    k0, l0, k1, l1 = B64_KALENDARZ
    w, h = k1 - k0, 42
    parts = [(rect(0, 0, w, h), B64_OCHRA, dict(edge=1)), _tekst(rok, 26, (w / 2, 22), (60, 40, 30))]
    return Sprite(stack(w, h, parts, seed=1246), f"kalendarz64-{rok}", rim=0, clean=False, pad=0, crop=False)


MONETA_W = 200  # arkusz wielkiej monety (srebrny dolar), środek (100, 100), promień 96
MONETA_KLIN = (-90.0, -45.0)  # wycinana ósemka: kąty (°, oś y w dół) — prawy górny klin, od strony prezesa


def _moneta_wielka_im():
    w = MONETA_W
    c = (206, 206, 200)
    parts = [(ell(100, 100, 96, 96), _shade(c, 0.78), dict(kind="gladki", edge=2)), (ell(100, 100, 86, 86), c, dict(kind="gladki")),
             (ell(100, 100, 78, 78), _shade(c, 0.92), dict(kind="gladki")), (ell(100, 100, 74, 74), c, dict(kind="gladki")),
             (glyphs("$1", 66, FONT_PL, PL_IDX, (100, 92), "mm"), _shade(c, 0.74), dict(kind="gladki", rough=0.3)),
             (glyphs("ONE DOLLAR", 15, FONT_MASZ, 0, (100, 148), "mm"), _shade(c, 0.7), dict(kind="gladki", rough=0.2)),
             (glyphs("LIBERTY", 14, FONT_MASZ, 0, (100, 44), "mm"), _shade(c, 0.7), dict(kind="gladki", rough=0.2))]
    for i in range(13):  # gwiazdki w otoku
        a = math.radians(200 + i * 140 / 12)
        parts.append((ell(100 + 81 * math.cos(a), 100 + 81 * math.sin(a), 2.6, 2.6), _shade(c, 0.75)))
    return stack(w, w, parts, seed=1250)


def _klin_maska(w, odstep=0.0):
    yy, xx = np.mgrid[0:w, 0:w]
    kat = np.degrees(np.arctan2(yy - 100, xx - 100))
    r = np.hypot(xx - 100, yy - 100)
    a0, a1 = MONETA_KLIN
    return (kat >= a0 - odstep) & (kat <= a1 + odstep) & (r <= 99)


@lru_cache(None)
def moneta_wielka(wycieta=False):
    """Wielki srebrny dolar od frontu (200 × 200): otok, gwiazdki, „LIBERTY”, „$1”, „ONE DOLLAR”; wycieta — bez prawej
    górnej ósemki (klin odcięty dłutem, brzegi cięcia lekko poszarpane)."""
    im = _moneta_wielka_im()
    if wycieta:
        a = np.asarray(im).copy()
        a[_klin_maska(MONETA_W, 1.5)] = 0
        im = Image.fromarray(a, "RGBA")
    return Sprite(im, f"moneta-wielka-{int(wycieta)}", rim=2, clean=False, pad=0, crop=False)


def klinik_box():
    """Prostokąt klina na arkuszu monety (x0, y0, x1, y1) — klinik leży dokładnie tam, gdzie był w monecie."""
    ys, xs = np.where(_klin_maska(MONETA_W))
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


@lru_cache(None)
def klinik_monety():
    """Odcięta ósemka dolara: klin wycięty z arkusza monety (kawałek otoku, gwiazdek i „$1”)."""
    a = np.asarray(_moneta_wielka_im()).copy()
    a[~_klin_maska(MONETA_W)] = 0
    x0, y0, x1, y1 = klinik_box()
    return Sprite(Image.fromarray(a[y0:y1, x0:x1], "RGBA"), "klinik-monety", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def dluto():
    """Dłuto ślusarskie (90 × 14): stalowy przecinak ze ściętym ostrzem (z prawej), drewniana rączka z obręczą (z lewej)."""
    w, h = 90, 14
    parts = [(poly([(34, 3), (80, 3), (88, 7), (80, 11), (34, 11)]), (150, 152, 160), dict(kind="gladki", edge=1)),
             (rect(2, 1, 34, 13), (128, 86, 50), dict(edge=1)), (rect(28, 1, 34, 13), (90, 92, 98), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1252), "dluto", rim=1, clean=False)


@lru_cache(None)
def podstawka_monety():
    """Drewniany klocek z wpustem (80 × 22): trzyma wielką monetę pionowo na biurku."""
    w, h = 80, 22
    parts = [(rect(0, 4, w, h), (112, 72, 44), dict(edge=2)), (rect(26, 0, 54, 8), (70, 44, 28), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1254), "podstawka-monety", rim=2, clean=False)


# ---------- czajnik w biurze w Omaha, 1964 (list, wscieklosc) ----------

CZAJNIK = (110, 100)  # arkusz czajnika z boku (dzióbek w lewo, ku Warrenowi); stopa na y 96
CZAJNIK_DZIOB = (7, 33)  # wylot dzióbka na arkuszu (tu siedzi gwizdek)
CZAJNIK_POKR = (62, 40)  # środek pokrywki na arkuszu
CZAJNIK_KOLOR = (198, 120, 52)  # emalia: palona ochra — ciepła plama przy gołębioszarej ścianie


@lru_cache(None)
def czajnik64():
    """Emaliowany czajnik z gwizdkiem, z boku (110 × 100): pękaty korpus, dzióbek w górę i w lewo, czarny bakelitowy kabłąk;
    pokrywka i gwizdek osobno (podskakują, kiedy czajnik gwiżdże)."""
    w, h = CZAJNIK
    c = CZAJNIK_KOLOR
    parts = [(poly([(30, 84), (31, 64), (16, 42), (5, 37), (4, 29), (13, 27), (24, 37), (44, 58), (42, 84)]), _shade(c, 0.92),
              dict(kind="gladki", edge=2)),
             (poly([(24, 96), (100, 96), (96, 70), (84, 50), (72, 42), (52, 42), (40, 50), (28, 70)]), c, dict(kind="gladki", edge=2)),
             (poly([(26, 96), (98, 96), (97, 86), (25, 86)]), _shade(c, 0.72), dict(kind="gladki")),
             (ell(80, 62, 3, 9), _shade(c, 1.25), dict(kind="gladki"))]  # odblask
    im = stack(w, h, parts, seed=1260)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    d.line([(44, 46), (46, 22), (62, 12), (78, 22), (80, 46)], fill=(30, 28, 30, 255), width=7, joint="curve")  # kabłąk
    im.alpha_composite(warstwa)
    return Sprite(im, "czajnik64", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def pokrywka64():
    """Pokrywka czajnika (40 × 16): płaski dekiel z czarną gałką; środek dołu w (20, 14)."""
    w, h = 40, 16
    parts = [(ell(20, 13, 18, 4), _shade(CZAJNIK_KOLOR, 0.85), dict(kind="gladki", edge=2)), (ell(20, 6, 5, 5), (30, 28, 30), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1262), "pokrywka64", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def gwizdek64():
    """Chromowany gwizdek na dzióbek (20 × 12): kapturek z otworem; środek nasady w (4, 6), otwór z prawej."""
    w, h = 20, 12
    parts = [(poly([(1, 2), (14, 1), (19, 4), (19, 8), (14, 11), (1, 10)]), B64_CHROM, dict(kind="gladki", edge=1)),
             (ell(15, 6, 2, 2), (40, 40, 44))]
    return Sprite(stack(w, h, parts, seed=1264), "gwizdek64", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def plytka64():
    """Elektryczna płytka pod czajnikiem (90 × 16): czarna obudowa na nóżkach, czerwona lampka (włączona)."""
    w, h = 90, 16
    parts = [(rect(2, 2, w - 2, 12), (44, 44, 48), dict(edge=2)), (rect(6, 12, 12, 16), (30, 30, 32)), (rect(w - 12, 12, w - 6, 16), (30, 30, 32)),
             (ell(w - 14, 7, 3, 3), (226, 60, 40), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1266), "plytka64", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def kulka_listu():
    """List zgnieciony w kulkę (60 × 56): kremowy, kanciasty, z łamaniami i strzępem czerwonego nagłówka."""
    w, h = 60, 56
    r = random.Random(1268)
    pts = [(30 + (24 + r.uniform(-5, 4)) * math.cos(math.radians(a)), 28 + (22 + r.uniform(-5, 4)) * math.sin(math.radians(a)))
           for a in range(0, 360, 30)]
    c = (240, 234, 216)
    parts = [(poly(pts), c, dict(kind="gladki", edge=2)), (poly([(16, 20), (30, 12), (40, 22), (28, 30)]), _shade(c, 0.86), dict(kind="gladki")),
             (poly([(30, 34), (46, 30), (44, 44), (32, 46)]), _shade(c, 0.8), dict(kind="gladki")), (rect(14, 34, 24, 36), (150, 40, 40))]
    im = stack(w, h, parts, seed=1268)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    for a, b in (((12, 26), (26, 22)), ((34, 14), (38, 26)), ((40, 34), (50, 28)), ((22, 40), (34, 36))):  # łamania
        d.line([a, b], fill=(150, 140, 122, 200), width=1)
    im.alpha_composite(warstwa)
    return Sprite(im, "kulka-listu", rim=2, clean=False)


@lru_cache(None)
def maska_skory(key, v_od=60, v_do=208):
    """Skóra twarzy i szyi lalki: arkusz korpusu (cw × ch) z samymi pikselami w barwie skóry między wierszami v_od i v_do —
    nakładka rumieńca (tryb mul) kładzie się dokładnie na twarz, nie na włosy, okulary, kołnierz ani tło."""
    f = figura(key)
    im = f.body.mips[0].convert("RGBA")
    if im.size != (f.cw, f.ch):
        im = im.resize((f.cw, f.ch), Image.LANCZOS)
    a = np.asarray(im).astype(int)
    r, g, b, al = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    v = np.arange(f.ch)[:, None]
    skora = (al > 128) & (r > 170) & (r - b > 35) & (r >= g) & (g > 120) & (v >= v_od) & (v <= v_do)
    out = np.zeros((f.ch, f.cw, 4), np.uint8)
    out[skora] = (255, 255, 255, 255)
    return Sprite(Image.fromarray(out, "RGBA"), f"skora-{key}-{v_od}-{v_do}", rim=0, clean=False, pad=0, crop=False)


# ---------- przejęcie przędzalni, 1965 (przejecie, m200, tonie) ----------

HAK = (520, 90)  # arkusz haka sceny: drąg w prawo, zakrzywiony hak z lewej
HAK_CHWYT = (42, 38)  # wnętrze zakrzywienia pod drągiem: tu wchodzi kołnierz, hak oplata pierś, drąg idzie na wysokości kołnierza


@lru_cache(None)
def hak_teatralny():
    """Hak zza kulis (520 × 90): długi drewniany drąg, na lewym końcu stalowy hak pasterski zagięty w dół i z powrotem."""
    w, h = HAK
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(70, 24), (w - 4, 24)], fill=(120, 80, 44, 255), width=12)  # drąg
    for x in range(90, w - 10, 46):  # słoje
        d.line([(x, 21), (x + 22, 21)], fill=(96, 62, 34, 255), width=1)
    d.line([(44, 26), (70, 24)], fill=(150, 150, 156, 255), width=9)  # szyjka haka do okucia
    d.rectangle([62, 16, 84, 32], fill=(150, 150, 156, 255))  # okucie
    d.arc([10, 22, 82, 94], 180, 270, fill=(150, 150, 156, 255), width=9)  # zakrzywienie: z góry w lewo
    d.arc([10, 22, 82, 94], 90, 180, fill=(150, 150, 156, 255), width=9)  # i w dół
    d.line([(46, 90), (64, 80)], fill=(150, 150, 156, 255), width=8)  # czubek wraca w prawo
    im = im.filter(ImageFilter.GaussianBlur(0.5))
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(warstwa).arc([10, 22, 82, 94], 120, 250, fill=(210, 210, 216, 255), width=2)  # połysk stali
    im.alpha_composite(warstwa)
    return Sprite(im, "hak-teatralny", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def worek_akcji(pelny=True):
    """Worek z akcjami (180 × 240): jutowy worek przewiązany sznurem, z wylotu sterczą trzy papierowe akcje, na boku „$”.
    Pusty — sflaczały, bez akcji."""
    w, h = 180, 240
    c = (164, 132, 86)
    if pelny:
        parts = [(poly([(70, 70), (84, 6), (118, 10), (104, 74)]), (240, 232, 206), dict(kind="gladki", edge=2)),
                 (poly([(80, 72), (60, 14), (92, 4), (106, 70)]), (236, 228, 200), dict(kind="gladki", edge=2)),
                 (poly([(86, 72), (110, 18), (138, 30), (110, 78)]), (244, 236, 212), dict(kind="gladki", edge=2)),
                 (rect(88, 26, 104, 30), (90, 130, 100)), (rect(70, 22, 84, 26), (90, 130, 100)),
                 (ell(90, 160, 80, 76), c, dict(kind="gnieciony", edge=2)), (rect(70, 60, 110, 96), c), (rect(64, 78, 116, 88), (110, 70, 40)),
                 _tekst("$", 70, (90, 168), (96, 66, 36))]
    else:
        parts = [(ell(90, 200, 62, 38), c, dict(kind="gnieciony", edge=2)), (poly([(70, 170), (60, 110), (120, 106), (112, 170)]), c, dict(kind="gnieciony")),
                 (rect(62, 116, 118, 124), (110, 70, 40))]
    return Sprite(stack(w, h, parts, seed=1270 + pelny), f"worek-akcji-{pelny}", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def stos_akcji():
    """Niski stos papierowych akcji rzuconych na blat (200 × 50): kilkanaście arkuszy krzywo jeden na drugim."""
    w, h = 200, 50
    r = random.Random(1272)
    parts = []
    for i in range(14):
        cx, cy = r.uniform(30, 170), 44 - i * 2.2 - r.uniform(0, 6)
        a = math.radians(r.uniform(-14, 14))
        dx, dy = 30 * math.cos(a), 30 * math.sin(a)
        ex, ey = -6 * math.sin(a), 6 * math.cos(a)
        c = [(240, 232, 206), (236, 228, 200), (244, 236, 212)][i % 3]
        parts.append((poly([(cx - dx - ex, cy - dy - ey), (cx + dx - ex, cy + dy - ey), (cx + dx + ex, cy + dy + ey), (cx - dx + ex, cy - dy + ey)]), c,
                      dict(kind="gladki", edge=1)))
        parts.append((poly([(cx - dx * 0.8 - ex * 0.4, cy - dy * 0.8 - ey * 0.4), (cx + dx * 0.8 - ex * 0.4, cy + dy * 0.8 - ey * 0.4),
                            (cx + dx * 0.8 - ex * 0.3, cy + dy * 0.8 - ey * 0.3), (cx - dx * 0.8 - ex * 0.3, cy - dy * 0.8 - ey * 0.3)]), (90, 130, 100)))
    return Sprite(stack(w, h, parts, seed=1272), "stos-akcji", rim=2, clean=False, pad=0, crop=False)


KAL_Z = (90, 112)  # zrywany kalendarz na nitce: arkusz; kartka z rokiem na (6, 30)–(84, 106)
KAL_Z_KARTKA = (6, 30, 84, 106)


@lru_cache(None)
def kartka_kalendarza(rok):
    """Kartka zrywanego kalendarza (78 × 76): biała, wielki rok czerwonym drukiem, kreska miesięcy."""
    k0, l0, k1, l1 = KAL_Z_KARTKA
    w, h = k1 - k0, l1 - l0
    parts = [(rect(1, 1, w - 1, h - 1), (246, 242, 232), dict(kind="gladki", edge=1)), _tekst(str(rok), 24, (w / 2, h / 2 - 2), (176, 40, 36)),
             (rect(12, h - 16, w - 12, h - 14), (120, 116, 110))]
    return Sprite(stack(w, h, parts, seed=1280 + int(rok) % 97), f"kartka-kal-{rok}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def kalendarz_zrywany():
    """Grzbiet zrywanego kalendarza (90 × 112): ciemnobordowa okładka z dwoma kółkami u góry; kartki kładzie ujęcie."""
    w, h = KAL_Z
    parts = [(rect(0, 18, w, h), (110, 34, 32), dict(edge=2)), (rect(0, 18, w, 30), (80, 24, 22)),
             (ell(28, 18, 6, 9), (190, 192, 198), dict(edge=1)), (ell(62, 18, 6, 9), (190, 192, 198), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1282), "kalendarz-zrywany", rim=2, clean=False, pad=0, crop=False)


# ---------- akt III: młyn jesienią 1967 (mlyn_traci) — W4, liście, dziura w murze, worek monet, gołębie, ubezpieczalnia ----------

_korpus_img_wb1 = _korpus_img


def _korpus_img(s, seed_spec=None):  # noqa: F811 — W4: siwiejące skronie i szeroki krawat z lat 70.
    im = _korpus_img_wb1(s, seed_spec)
    if not (s.get("skronie") or s.get("krawat_szeroki")):
        return im
    k = s["szer"]
    w, h = im.size
    X = lambda x: w / 2 + (x - 150) * k  # noqa: E731
    im = im.copy()
    parts = []
    if s.get("krawat_szeroki"):  # szeroki krawat w skośne pasy, klapy marynarki znów na wierzchu
        c = s["krawat_szeroki"]
        parts.append((poly([(X(141), 210), (X(163), 210), (X(170), 286), (X(152), 306), (X(134), 286)]), c, dict(edge=1)))
        for y0 in (226, 252, 278):
            parts.append((poly([(X(136), y0 + 10), (X(168), y0 - 4), (X(169), y0 + 4), (X(137), y0 + 18)]), _shade(c, 0.7)))
        parts.append((poly([(X(144), 204), (X(160), 204), (X(158), 216), (X(146), 216)]), _shade(c, 0.84), dict(edge=1)))  # węzeł
        kl = _shade(s["gora"], 0.82)
        parts += [(poly([(X(120), 204), (X(136), 204), (X(152), 270), (X(140), 300), (X(126), 250)]), kl),
                  (poly([(X(168), 204), (X(184), 204), (X(178), 250), (X(164), 300), (X(152), 270)]), kl)]
    if s.get("skronie"):  # siwiejące skronie nad uszami
        c = s["skronie"]
        parts += [(poly([(X(112), 100), (X(119), 97), (X(125), 106), (X(119), 118), (X(112), 123)]), c, dict(kind="gladki", contrast=0.5)),
                  (poly([(X(189), 92), (X(196), 86), (X(199), 101), (X(190), 107)]), _shade(c, 0.95), dict(kind="gladki", contrast=0.5))]
    im.alpha_composite(stack(w, h, parts, seed=_ziarno_spec(s, seed_spec) % 991 + 9))
    return im


LALKI.update({
    # W4 — dojrzały 37–62 lata: stalowoniebieski garnitur, jasnoniebieska koszula, szeroki musztardowy krawat, siwiejące skronie
    "wb_warren4": dict(fryzura="zaczesane", wlosy=(104, 86, 70), okulary_duze=True, stroj="garnitur", gora=(84, 92, 110), dol=(84, 92, 110),
                       koszula=(226, 234, 244), krawat=(178, 128, 56), krawat_szeroki=(178, 128, 56), skronie=(208, 204, 198),
                       buty=(36, 28, 24), szer=1.0, ziarno="warren4"),
})


@lru_cache(None)
def lisc_wb(v=0):
    """Jesienny liść dębu (44 × 44): klapy z kółek wzdłuż nerwu, ogonek; v — barwa (rdza, ochra, czerwień, brąz)."""
    c = [(196, 92, 40), (214, 160, 58), (168, 48, 36), (134, 88, 50)][v % 4]
    w = h = 44
    pts = [(22 + (6.5 if i % 2 else -6.5) * (1 - abs(i - 3) / 5), 8 + i * 4.4) for i in range(7)]
    parts = [(_kolka(pts, 6.5), c, dict(edge=1, kind="gnieciony", contrast=0.8)), (ell(22, 22, 5, 14), c),
             (_band((22, 4), (22, 42), 1.6), _shade(c, 0.6))]
    return Sprite(stack(w, h, parts, seed=1300 + v), f"lisc-wb-{v}", rim=1, clean=False, crop=False)


@lru_cache(None)
def dziura_muru():
    """Dziura wybita w ceglanym murze (80 × 64): poszarpany otwór w ciemnej czerwieni, w środku czerń, na brzegu wyłupane
    cegły jaśniejsze od muru."""
    w, h = 80, 64
    r = random.Random(1302)
    brzeg = [(40 + (34 + r.uniform(-5, 4)) * math.cos(math.radians(a)), 32 + (27 + r.uniform(-5, 4)) * math.sin(math.radians(a)))
             for a in range(0, 360, 24)]
    srodek = [(40 + (26 + r.uniform(-4, 3)) * math.cos(math.radians(a)), 32 + (20 + r.uniform(-4, 3)) * math.sin(math.radians(a)))
              for a in range(0, 360, 24)]
    parts = [(poly(brzeg), _shade(NB_CEGLA, 1.25), dict(edge=2, kind="gnieciony", contrast=1.2)),
             (poly(srodek), (26, 18, 16), dict(kind="gladki", contrast=0.4))]
    for i in range(5):
        a = math.radians(r.uniform(0, 360))
        cx, cy = 40 + 30 * math.cos(a), 32 + 24 * math.sin(a)
        parts.append((rect(cx - 6, cy - 3, cx + 6, cy + 3), _shade(NB_CEGLA, 1.4), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1302), "dziura-muru", rim=2, clean=False, crop=False)


WOREK_M = (150, 200)  # worek monet: arkusz; wylot u góry (otwarty: brzeg 30–120 na y 30)


@lru_cache(None)
def worek_monet(pelny=0, otwarty=True):
    """Bankowy worek na monety z szarego płótna (150 × 200), na boku szablonowe „$”; pelny 0..2 (pusty, pół, pełny);
    otwarty — szeroki wylot z ciemnym wnętrzem (łapie monety), zamknięty — szyjka ściągnięta sznurkiem."""
    w, h = WOREK_M
    c = (196, 190, 172)
    bw = (44, 54, 64)[pelny]  # połowa szerokości brzucha
    by = (150, 146, 140)[pelny]  # środek brzucha
    bh = (40, 46, 54)[pelny]
    szyja = 47 if otwarty else 13
    y0 = 30 if otwarty else 40
    obrys = [(75 - szyja, y0), (75 - szyja - 2, y0 + 24)] + [(75 - (bw + 8) * math.cos(math.radians(a)), by + bh * math.sin(math.radians(a)))
                                                              for a in range(0, 181, 15)] + [(75 + szyja + 2, y0 + 24), (75 + szyja, y0)]  # brzuch: półelipsa przez dno
    parts = [(poly(obrys), c, dict(kind="gnieciony", edge=2))]
    for x0 in (-0.5, 0.0, 0.5):  # fałdy od wylotu w dół
        parts.append((_band((75 + szyja * x0, y0 + 6), (75 + bw * x0 * 0.9, by), 2.2), _shade(c, 0.86)))
    if otwarty:
        parts += [(ell(75, y0, szyja, 10), (44, 38, 34)), (ell(75, y0 - 4, szyja, 6), _shade(c, 0.92), dict(edge=1))]
        if pelny:
            parts.append((ell(75, y0 + 3, szyja - 9, 5), (190, 190, 186)))  # monety w wylocie
    else:
        parts += [(poly([(60, 12), (90, 12), (87, 42), (63, 42)]), c, dict(kind="gnieciony", edge=2)), (rect(58, 38, 92, 45), (112, 78, 46), dict(edge=1))]
    parts.append(_tekst("$", 40, (75, by + 6), (70, 84, 72)))
    return Sprite(stack(w, h, parts, seed=1304 + pelny + 3 * otwarty), f"worek-monet-{pelny}-{otwarty}", rim=2, clean=False, pad=0, crop=False)


GOLAB = (64, 52)  # gołąb z boku: arkusz; stopy na (30, 50)


@lru_cache(None)
def golab(dziob=False):
    """Gołąb miejski z boku (64 × 52), głową w prawo: szary tułów, ciemniejsze skrzydło z dwoma pręgami, opalizująca szyja,
    pomarańczowe nogi; dziob — głowa pochylona do ziemi (dziobie)."""
    w, h = GOLAB
    c = (150, 152, 160)
    parts = [(ell(28, 30, 20, 13), c, dict(edge=1, kind="gladki")),
             (poly([(8, 26), (0, 20), (2, 32), (12, 34)]), _shade(c, 0.7), dict(edge=1)),
             (poly([(14, 24), (40, 22), (36, 36), (18, 36)]), _shade(c, 0.82), dict(edge=1)),
             (rect(22, 28, 36, 30), (60, 60, 66)), (rect(22, 32, 34, 34), (60, 60, 66)),
             (_band((28, 42), (27, 50), 2), (210, 110, 80)), (_band((33, 42), (34, 50), 2), (210, 110, 80))]
    if dziob:
        parts += [(poly([(40, 26), (50, 34), (52, 44), (44, 40)]), (112, 128, 120)), (ell(52, 44, 6, 5), _shade(c, 0.9), dict(edge=1)),
                  (poly([(55, 46), (61, 50), (54, 48)]), (230, 200, 170))]
    else:
        parts += [(poly([(40, 26), (46, 14), (52, 16), (48, 30)]), (112, 128, 120)), (ell(50, 12, 7, 6), _shade(c, 0.9), dict(edge=1)),
                  (poly([(56, 11), (63, 13), (56, 15)]), (230, 200, 170)), (ell(52, 10, 1.4, 1.4), (230, 120, 60))]
    return Sprite(stack(w, h, parts, seed=1310 + dziob), f"golab-{dziob}", rim=1, clean=False, pad=0, crop=False)


UB = (260, 290)  # fasada ubezpieczalni: arkusz; otwór drzwi UB_DRZWI (x0, y0, x1, y1), dół fasady = dół arkusza
UB_DRZWI = (30, 112, 106, 290)
UB_KAMIEN = (222, 210, 182)  # jasny wapień — chłodny kontrast z cegłą młyna
UB_ZIELEN = (46, 82, 70)


@lru_cache(None)
def ubezpieczalnia():
    """Fasada parterowego biura ubezpieczeń (260 × 290): jasny wapień, gzyms, nad wejściem szeroki szyld „INSURANCE”
    w ciemnej zieleni, duże okno z markizą; w miejscu drzwi otwór (skrzydło stawia scena)."""
    w, h = UB
    dx0, dy0, dx1, dy1 = UB_DRZWI
    parts = [(rect(4, 30, w - 4, h), UB_KAMIEN, dict(edge=2, kind="gladki", contrast=0.8)),
             (rect(0, 18, w, 34), _shade(UB_KAMIEN, 0.84), dict(edge=2)), (rect(8, 6, w - 8, 20), _shade(UB_KAMIEN, 0.92), dict(edge=1))]
    for yy in range(126, h, 30):  # spoiny ciosów
        parts.append((rect(4, yy, w - 4, yy + 2), _shade(UB_KAMIEN, 0.86)))
    parts += [(rect(126, 120, 244, 246), _shade(UB_KAMIEN, 0.78), dict(edge=1)), (rect(132, 126, 238, 240), (70, 84, 96)),
              (rect(183, 126, 187, 240), _shade(UB_KAMIEN, 0.9)), (rect(132, 182, 238, 185), _shade(UB_KAMIEN, 0.9)),
              (poly([(120, 110), (250, 110), (242, 136), (128, 136)]), UB_ZIELEN, dict(edge=1))]
    for x in range(128, 244, 16):  # paski markizy
        parts.append((poly([(x, 110), (x + 8, 110), (x + 8, 136), (x, 136)]), (226, 220, 200)))
    parts += [(rect(dx0 - 8, dy0 - 10, dx1 + 8, dy1), _shade(UB_KAMIEN, 0.72), dict(edge=2)),
              (rect(8, 40, w - 8, 96), UB_ZIELEN, dict(edge=2)), (rect(14, 46, w - 14, 90), _shade(UB_ZIELEN, 1.15), dict(edge=1)),
              _tekst("INSURANCE", 32, (w / 2, 68), (236, 220, 170)), (rect(0, h - 10, w, h), _shade(UB_KAMIEN, 0.7), dict(edge=1))]
    im = stack(w, h, parts, seed=1320)
    a = np.asarray(im).copy()
    a[dy0:dy1, dx0:dx1, 3] = 0  # otwór drzwi
    return Sprite(Image.fromarray(a, "RGBA"), "ubezpieczalnia", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def drzwi_ub():
    """Skrzydło drzwi ubezpieczalni (76 × 178): ciemnozielone płyciny, szyba, mosiężna klamka."""
    dx0, dy0, dx1, dy1 = UB_DRZWI
    w, h = dx1 - dx0, dy1 - dy0
    parts = [(rect(0, 0, w, h), _shade(UB_ZIELEN, 0.9), dict(edge=2)), (rect(8, 10, w - 8, 80), (150, 170, 176), dict(kind="gladki")),
             (rect(8, 94, w - 8, h - 10), _shade(UB_ZIELEN, 1.1), dict(edge=1)), (ell(w - 12, 100, 4, 4), (200, 168, 80))]
    return Sprite(stack(w, h, parts, seed=1322), "drzwi-ub", rim=1, clean=False, pad=0, crop=False)


# ---------- akt III: biuro ubezpieczalni w Omaha, 1967 (float, beczka) ----------
# Paleta „ubezp67”: ściany w złocie żniw (granatowoszary garnitur Warrena W4 odcina się od nich), stolarka w butelkowej
# zieleni jak drzwi na fasadzie, bakelitowe czerwone telefony, szarozielona stal mebli, dąb beczki z czarnymi obręczami.
UI_ZLOTO = (214, 170, 70)
UI_ZIELEN = UB_ZIELEN
UI_KREM = (238, 228, 200)
UI_CZERWIEN = (186, 40, 36)
UI_STAL = (138, 146, 132)
UI_DAB = (150, 98, 54)
UI_ZELAZO = (42, 40, 42)
UI_X0, UI_Y0 = -360, -240
UI_DRZWI = (90, 300, 260, 700)  # otwór drzwi do sieni (wycięty); skrzydło osobno, zawias z lewej
UI_OKNO = (760, 130, 1060, 430)  # okno z żaluzjami (malowane): jesienne światło
UI_TABLICA = (300, 168, 462, 306)  # korkowa tablica z kartkami szkód
UI_BECZKA = (220, 320)  # arkusz beczki: korpus od y 30 do dołu, wylot (obrzeże) na y 46, środek x 110
UI_BECZKA_WYLOT = (110, 46, 92, 15)  # środek, półosie elipsy wylotu
UI_KRANIK = (110, 200)  # wylot kranika na arkuszu beczki (na wysokości dłoni dorosłego)
UI_OBRECZE = (64, 120, 236, 292)  # y obręczy (środek pasa) na arkuszu beczki
UI_BIURKO = (340, 170)  # biurko od frontu, blat 16 px
UI_TELEFON = (84, 50)  # aparat: widełki na (42, 10)
UI_WIATRAK = (80, 170)  # wiatrak sufitowy: pręt, silnik; oś łopatek na (40, 128)


def ui_beczka_hw(y):
    """Połowa szerokości beczki na wysokości y arkusza (klepki wybrzuszone pośrodku)."""
    return 92 + 16 * math.sin(math.pi * clamp((y - 30) / 290))


@lru_cache(None)
def ui_sciana():
    """Ściana biura ubezpieczalni (2000 × 940; 1 px arkusza = 1 px kadru): złoto żniw, kremowy gzyms, zielona listwa
    krzesłowa i cokół; z lewej otwór drzwi do sieni (wycięty) w zielonej opasce z naświetlem; korkowa tablica z kartkami
    szkód „CLAIMS”; okno z kremowymi żaluzjami, przez szczeliny jesienne niebo i rude korony drzew."""
    w, h = 2000, 940
    U = lambda x: x - UI_X0  # noqa: E731
    V = lambda y: y - UI_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), UI_ZLOTO, dict(edge=0, shade=0.06, contrast=0.22)),
             (rect(0, V(-60), w, V(16)), UI_KREM, dict(edge=2, shade=0.08)), (rect(0, V(16), w, V(24)), _shade(UI_KREM, 0.8), dict(edge=1)),
             (rect(0, V(482), w, h), _shade(UI_ZLOTO, 0.9), dict(edge=0)),
             (rect(0, V(470), w, V(484)), UI_ZIELEN, dict(edge=2)), (rect(0, V(650), w, h), UI_ZIELEN, dict(edge=2, shade=0.1))]
    d0, e0, d1, e1 = UI_DRZWI
    parts += [(rect(U(d0 - 20), V(e0 - 92), U(d1 + 20), V(e1)), UI_ZIELEN, dict(edge=2)),
              (rect(U(d0), V(e0 - 74), U(d1), V(e0 - 20)), (176, 190, 184), dict(kind="gladki", edge=1)),  # naświetle
              (rect(U(d0 - 30), V(e0 - 104), U(d1 + 30), V(e0 - 88)), _shade(UI_ZIELEN, 0.8), dict(edge=2))]
    o0, p0, o1, p1 = UI_OKNO
    parts += [(rect(U(o0 - 20), V(p0 - 20), U(o1 + 20), V(p1 + 14)), UI_KREM, dict(edge=2)),
              (rect(U(o0), V(p0), U(o1), V(p1)), (170, 186, 196), dict(edge=0)),
              (rect(U(o0 - 32), V(p1 + 8), U(o1 + 32), V(p1 + 24)), _shade(UI_KREM, 0.86), dict(edge=2))]
    for x, r_, c in ((o0 + 40, 70, (196, 104, 44)), (o0 + 150, 90, (212, 140, 52)), (o0 + 260, 64, (170, 80, 40))):  # korony za oknem (w szybie)
        kor = [(min(max(x + r_ * math.cos(a / 10), o0), o1), min(max(p1 - 30 + 0.8 * r_ * math.sin(a / 10), p0), p1)) for a in range(63)]
        parts.append((poly([(U(px), V(py)) for px, py in kor]), c))
    for y in range(p0 + 6, p1, 18):  # listewki żaluzji (szczeliny między nimi)
        parts.append((rect(U(o0), V(y), U(o1), V(y + 11)), (232, 222, 196), dict(edge=1)))
    parts += [(rect(U((o0 + o1) / 2 - 2), V(p0), U((o0 + o1) / 2 + 2), V(p1)), _shade(UI_KREM, 0.7)),  # sznurek żaluzji
              (rect(U(o0), V(p0), U(o1), V(p0 + 14)), _shade(UI_KREM, 0.9), dict(edge=1))]
    b0, c0, b1, c1 = UI_TABLICA
    parts += [(rect(U(b0 - 10), V(c0 - 10), U(b1 + 10), V(c1 + 10)), UI_DAB, dict(edge=2)),
              (rect(U(b0), V(c0), U(b1), V(c1)), (178, 136, 92), dict(kind="gnieciony", edge=0)),
              _tekst("CLAIMS", 24, (U((b0 + b1) / 2), V(c0 + 18)), (60, 40, 30))]
    r = random.Random(1330)
    for i in range(6):  # kartki szkód przypięte pinezkami
        x = b0 + 16 + (i % 3) * 50 + r.uniform(-4, 4)
        y = c0 + 40 + (i // 3) * 46 + r.uniform(-3, 3)
        parts += [(rect(U(x), V(y), U(x + 38), V(y + 40)), (244, 240, 228), dict(edge=1)),
                  (ell(U(x + 19), V(y + 4), 3, 3), UI_CZERWIEN)]
        for k in range(3):
            parts.append((rect(U(x + 6), V(y + 14 + k * 8), U(x + 32 - 6 * (k == 2)), V(y + 16 + k * 8)), (120, 120, 130)))

    def detale(d0_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        r2 = random.Random(1331)
        for x in range(0, w, 30):  # deski boazerii pod listwą (pionowe spoiny)
            d.line([(x, V(486)), (x, V(648))], fill=_shade(UI_ZLOTO, 0.74) + (120,), width=2)
        for k in range(40):  # plamki tynku
            x, y = r2.uniform(0, w), r2.uniform(V(30), V(460))
            d.ellipse([x, y, x + 3, y + 3], fill=_shade(UI_ZLOTO, 0.86) + (60,))
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1330, detale=detale)
    a = np.asarray(im.getchannel("A")).copy()
    a[V(e0):V(e1), U(d0):U(d1)] = 0  # otwór drzwi
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "ui-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def ui_drzwi():
    """Skrzydło drzwi od środka (170 × 400): butelkowa zieleń jak od ulicy, w górze matowa szyba z odwróconym napisem
    „INSURANCE”, dolna płycina, mosiężna klamka po prawej (zawias po lewej)."""
    w, h = UI_DRZWI[2] - UI_DRZWI[0], UI_DRZWI[3] - UI_DRZWI[1]
    parts = [(rect(0, 0, w, h), _shade(UI_ZIELEN, 0.95), dict(edge=2, shade=0.1)), (rect(18, 20, w - 18, 186), (176, 192, 190), dict(kind="gladki", edge=2)),
             (rect(18, 214, w - 18, h - 22), _shade(UI_ZIELEN, 1.12), dict(edge=1)), (rect(30, 226, w - 30, h - 34), _shade(UI_ZIELEN, 0.9), dict(edge=1)),
             (rect(w - 30, h * 0.5 - 4, w - 10, h * 0.5 + 4), MOSIADZ, dict(edge=1)), (ell(w - 20, h * 0.5, 7, 7), MOSIADZ, dict(edge=1))]
    im = stack(w, h, parts, seed=1332)
    napis = Image.new("RGBA", (w - 36, 40), (0, 0, 0, 0))
    ImageDraw.Draw(napis).text(((w - 36) / 2, 20), "INSURANCE", font=ImageFont.truetype(FONT_PL, 20), fill=(232, 216, 168, 200), anchor="mm")
    im.alpha_composite(napis.transpose(Image.FLIP_LEFT_RIGHT), (18, 90))  # napis z ulicy, od środka czytany wspak
    return Sprite(im, "ui-drzwi", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def beczka_ub(pelna=0):
    """Wielka dębowa beczka (220 × 320) od frontu, lekko z góry: klepki wybrzuszone pośrodku, cztery czarne obręcze,
    mosiężny kranik nisko z przodu, u góry obrzeże wylotu. pelna: 0 — ciemne wnętrze, 1 — srebro monet równo z obrzeżem,
    2 — kopiec monet nad obrzeżem (beczka pełna po brzegi)."""
    w, h = UI_BECZKA
    cx, cy, rx, ry = UI_BECZKA_WYLOT
    lewa = [(cx - ui_beczka_hw(y), y) for y in range(30, h + 1, 10)]
    obrys = lewa + [(2 * cx - x, y) for x, y in reversed(lewa)]
    parts = [(poly(obrys), UI_DAB, dict(edge=2, shade=0.18, kind="gnieciony"))]
    for s in (-0.78, -0.52, -0.26, 0.0, 0.26, 0.52, 0.78):  # spoiny klepek
        pts = [(cx + s * ui_beczka_hw(y), y) for y in range(40, h, 14)]
        for a, b in zip(pts, pts[1:]):
            parts.append((_band(a, b, 1.6), _shade(UI_DAB, 0.7)))
    for yo in UI_OBRECZE:  # obręcze: łuk w dół (patrzymy lekko z góry)
        hw = ui_beczka_hw(yo) + 3
        gora = [(cx + hw * u / 10, yo - 7 + 5 * (1 - (u / 10) ** 2)) for u in range(-10, 11)]
        dol = [(x, y + 14) for x, y in reversed(gora)]
        parts += [(poly(gora + dol), UI_ZELAZO, dict(edge=1)), (_band((cx - hw * 0.6, yo - 1), (cx - hw * 0.2, yo + 2), 1.4), (110, 106, 104))]
    kx, ky = UI_KRANIK
    parts += [(rect(kx - 9, ky - 26, kx + 9, ky - 12), MOSIADZ, dict(edge=1)), (rect(kx - 5, ky - 14, kx + 5, ky), MOSIADZ, dict(edge=1)),
              (rect(kx - 16, ky - 32, kx + 16, ky - 26), _shade(MOSIADZ, 0.8), dict(edge=1)), (ell(kx, ky, 6, 3), _shade(MOSIADZ, 0.6))]
    parts += [(ell(cx, cy, rx + 6, ry + 4), _shade(UI_DAB, 1.25), dict(edge=2)), (ell(cx, cy + 1, rx - 4, ry - 3), (34, 24, 18))]
    if pelna >= 1:
        parts.append((ell(cx, cy + 1, rx - 4, ry - 3), (176, 178, 176), dict(kind="gladki")))
    if pelna >= 2:
        parts.append((poly([(cx - rx + 4, cy + 2)] + [(cx + (rx - 4) * u / 8, cy - 28 * (1 - (u / 8) ** 2) ** 0.8) for u in range(-8, 9)] +
                           [(cx + rx - 4, cy + 2)]), (186, 188, 186), dict(edge=1, kind="gladki")))
    if pelna:
        r = random.Random(1334 + pelna)
        for k in range(26 if pelna == 1 else 46):  # krążki monet
            u = r.uniform(-1, 1)
            x = cx + (rx - 14) * u
            y = cy + r.uniform(-4, 4) - (24 * (1 - u * u) * r.random() if pelna == 2 else 0)
            parts.append((ell(x, y, 7, 3.4), (214, 216, 212) if k % 3 else (196, 170, 96), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1334 + pelna), f"beczka-ub-{pelna}", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def biurko_ub():
    """Biurko urzędnika od frontu (340 × 170): orzechowy blat, korpus ze szarozielonej stali, kontener z trzema szufladami
    po prawej, wnęka na nogi z lewej."""
    w, h = UI_BIURKO
    c = UI_STAL
    parts = [(rect(8, 14, w - 8, h), c, dict(edge=2, shade=0.1)), (rect(0, 0, w, 18), (120, 78, 48), dict(edge=2)),
             (rect(24, 30, 184, h - 8), _shade(c, 0.62), dict(edge=1)), (rect(200, 26, w - 18, h - 10), _shade(c, 1.08), dict(edge=1))]
    for k in range(3):
        y0 = 32 + k * 44
        parts += [(rect(206, y0, w - 24, y0 + 38), c, dict(edge=1)), (rect(250, y0 + 16, 290, y0 + 22), B64_CHROM, dict(edge=1)),
                  (rect(232, y0 + 6, 256, y0 + 12), (236, 232, 220))]
    return Sprite(stack(w, h, parts, seed=1336), "biurko-ub", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def telefon_ub():
    """Bakelitowy aparat z tarczą (84 × 50), czerwony; widełki na (42, 10) — tam leży słuchawka."""
    w, h = UI_TELEFON
    parts = [(poly([(10, 48), (74, 48), (66, 14), (18, 14)]), UI_CZERWIEN, dict(edge=2, kind="gladki")),
             (ell(42, 34, 15, 11), (240, 232, 214), dict(edge=1)), (ell(42, 34, 5, 4), UI_CZERWIEN)]
    for k in range(10):
        a = math.radians(30 + k * 30)
        parts.append((ell(42 + 10 * math.cos(a), 34 + 7.4 * math.sin(a), 2, 1.6), (60, 40, 36)))
    parts += [(rect(22, 6, 30, 16), _shade(UI_CZERWIEN, 0.7)), (rect(54, 6, 62, 16), _shade(UI_CZERWIEN, 0.7))]
    return Sprite(stack(w, h, parts, seed=1338), "telefon-ub", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def sluchawka_ub():
    """Słuchawka (96 × 26): grzbiet z dwiema muszlami na końcach."""
    parts = [(poly([(14, 8), (82, 8), (88, 4), (94, 12), (90, 24), (74, 22), (70, 14), (26, 14), (22, 22), (6, 24), (2, 12), (8, 4)]),
              _shade(UI_CZERWIEN, 0.92), dict(edge=2, kind="gladki"))]
    return Sprite(stack(96, 26, parts, seed=1339), "sluchawka-ub", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def szafa_akt_ub():
    """Stalowa szafa na akta (120 × 300): cztery szuflady z uchwytami i okienkami na etykiety."""
    w, h = 120, 300
    parts = [(rect(0, 0, w, h), UI_STAL, dict(edge=2, shade=0.1)), (rect(0, 0, w, 10), _shade(UI_STAL, 1.15), dict(edge=1))]
    for k in range(4):
        y0 = 14 + k * 70
        parts += [(rect(8, y0, w - 8, y0 + 64), _shade(UI_STAL, 1.05), dict(edge=1)), (rect(40, y0 + 30, 80, y0 + 38), B64_CHROM, dict(edge=1)),
                  (rect(46, y0 + 12, 74, y0 + 22), (240, 236, 224), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1340), "szafa-akt-ub", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def wiatrak_ub():
    """Wiatrak sufitowy z boku (80 × 170): mosiężny pręt, dzwon silnika, mleczna czasza lampy pod spodem; oś łopatek
    na (40, 128) — łopatki stawia scena."""
    w, h = UI_WIATRAK
    parts = [(rect(35, 0, 45, 112), MOSIADZ, dict(edge=1)), (poly([(18, 140), (62, 140), (54, 112), (26, 112)]), _shade(MOSIADZ, 0.9), dict(edge=2)),
             (rect(14, 124, 66, 134), _shade(MOSIADZ, 0.7), dict(edge=1)), (ell(40, 150, 20, 14), (240, 236, 222), dict(edge=1, kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=1341), "wiatrak-ub", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def lopatka_ub():
    """Łopatka wiatraka (160 × 18): orzechowa deska na mosiężnym ramieniu (ramię przy x 0 — tam oś)."""
    parts = [(rect(0, 6, 40, 12), MOSIADZ, dict(edge=1)), (poly([(34, 2), (156, 0), (160, 9), (156, 18), (34, 16)]), (110, 70, 44), dict(edge=1))]
    return Sprite(stack(160, 18, parts, seed=1342), "lopatka-ub", rim=1, clean=False, pad=0, crop=False)


_korpus_img_wb4 = _korpus_img


def _korpus_img(s, seed_spec=None):  # noqa: F811 — klienci ubezpieczalni „lata później”: bandaż na głowie, kołnierz ortopedyczny, plaster
    im = _korpus_img_wb4(s, seed_spec)
    if not (s.get("bandaz") or s.get("kolnierz_ort") or s.get("plaster")):
        return im
    k = s["szer"]
    w, h = im.size
    X = lambda x: w / 2 + (x - 150) * k  # noqa: E731
    im = im.copy()
    bial, parts = (244, 242, 236), []
    if s.get("bandaz"):  # bandaż: opaska przez czoło, pas przez czubek głowy, dwa końce węzła z tyłu (z lewej)
        parts += [(poly([(X(106), 96), (X(204), 88), (X(205), 104), (X(107), 112)]), bial, dict(edge=1, kind="gladki")),
                  (poly([(X(122), 108), (X(140), 70), (X(162), 68), (X(140), 110)]), _shade(bial, 0.95), dict(edge=1, kind="gladki")),
                  (poly([(X(106), 100), (X(90), 92), (X(94), 104)]), bial, dict(edge=1)), (poly([(X(106), 106), (X(92), 116), (X(100), 120)]), bial, dict(edge=1))]
    if s.get("kolnierz_ort"):  # kołnierz ortopedyczny na szyi, z paskiem
        c = s["kolnierz_ort"]
        parts += [(poly([(X(124), 166), (X(190), 160), (X(194), 204), (X(120), 208)]), c, dict(edge=2, kind="gladki")),
                  (rect(X(122), 184, X(192), 188), _shade(c, 0.8))]
    if s.get("plaster"):  # krzyżyk plastra na policzku
        parts += [(poly([(X(176), 140), (X(198), 150), (X(196), 156), (X(174), 146)]), (232, 206, 170), dict(edge=1)),
                  (poly([(X(178), 156), (X(194), 138), (X(199), 142), (X(183), 160)]), (232, 206, 170), dict(edge=1))]
    im.alpha_composite(stack(w, h, parts, seed=_ziarno_spec(s, seed_spec) % 991 + 17))
    return im


LALKI.update({
    # klienci ubezpieczalni w Omaha, 1967 („Customers pay today”) i ci sami „lata później” — z urazami („claims”)
    "wb_klientka67": dict(kobieta=True, fryzura="kok", wlosy=(74, 50, 38), kapelusz="kapelusik", kapelusz_kolor=(196, 64, 84), stroj="garnitur",
                          gora=(44, 112, 122), dol=(44, 112, 122), kolnierzyk=(246, 242, 234), buty=(52, 34, 30), szer=0.96, ziarno="klientka67"),
    "wb_robotnik67": dict(fryzura="krotkie", wlosy=(152, 96, 56), wasy=True, kapelusz="kaszkiet", kapelusz_kolor=(86, 78, 70), stroj="koszula",
                          gora=(156, 52, 46), dol=(58, 78, 118), koszula=(156, 52, 46), krawat=None, buty=(60, 44, 34), szer=1.12, ziarno="robotnik67"),
    "wb_emeryt67": dict(fryzura="lysy", wlosy=(204, 200, 194), siwe=True, okulary=True, stroj="garnitur", gora=(112, 84, 60), dol=(112, 84, 60),
                        koszula=(238, 234, 222), krawat=(52, 96, 70), buty=(40, 30, 26), szer=1.02, ziarno="emeryt67"),
})
LALKI.update({
    "wb_klientka67_gips": dict(LALKI["wb_klientka67"], kapelusz=None, bandaz=True),
    "wb_robotnik67_gips": dict(LALKI["wb_robotnik67"], kolnierz_ort=(236, 228, 208), plaster=True),
    "wb_emeryt67_gips": dict(LALKI["wb_emeryt67"], plaster=True),  # z kulą pod pachą (rekwizyt)
})


@lru_cache(None)
def kula_ortop():
    """Drewniana kula łokciowa pod pachę (40 × 260): wyściełana poprzeczka u góry, dwie żerdzie, uchwyt na dłoń (y 112),
    jedna noga z gumową stopką."""
    c = (176, 128, 80)
    parts = [(rect(4, 0, 36, 12), (60, 56, 60), dict(edge=1)), (_band((8, 10), (18, 150), 3), c), (_band((32, 10), (22, 150), 3), c),
             (rect(8, 108, 32, 116), _shade(c, 0.8), dict(edge=1)), (rect(17, 146, 23, 250), c, dict(edge=1)), (rect(15, 248, 25, 260), (40, 38, 38))]
    return Sprite(stack(40, 260, parts, seed=1344), "kula-ortop", rim=1, clean=False, pad=0, crop=False)


KULA_UCHWYT = (0.5, 112 / 260)  # chwyt kuli w ułamkach arkusza


@lru_cache(None)
def wiadro_ub(pelne=False):
    """Ocynkowane wiadro (90 × 110) z pałąkiem: pałąk zaczepiony u góry na (45, 4); pelne — kopiec monet nad brzegiem."""
    c = (176, 182, 186)
    parts = [(poly([(8, 40), (82, 40), (72, 108), (18, 108)]), c, dict(edge=2, kind="gladki", shade=0.18)),
             (rect(6, 36, 84, 44), _shade(c, 1.12), dict(edge=1)), (rect(12, 70, 78, 74), _shade(c, 0.82)), (rect(16, 94, 74, 98), _shade(c, 0.82)),
             (lambda d, s: d.arc([10 * s, 4 * s, 80 * s, 76 * s], 180, 360, fill=255, width=int(4 * s)), (70, 70, 74))]
    if pelne:
        parts.append((poly([(10, 40)] + [(45 + 35 * u / 6, 40 - 18 * (1 - (u / 6) ** 2)) for u in range(-6, 7)] + [(80, 40)]), (190, 192, 190), dict(edge=1)))
        r = random.Random(1346)
        for kk in range(14):
            u = r.uniform(-1, 1)
            parts.append((ell(45 + 30 * u, 38 - 14 * (1 - u * u) * r.random(), 6, 3), (214, 216, 212) if kk % 3 else (196, 170, 96), dict(edge=1)))
    else:
        parts.append((ell(45, 40, 36, 6), (70, 72, 76)))
    return Sprite(stack(90, 110, parts, seed=1346 + pelne), f"wiadro-ub-{pelne}", rim=1, clean=False, pad=0, crop=False)


# ---------- restauracja w Omaha wieczorem (munger, wspaniale) ----------
# Księga: miejsce „firmy” — stolik w restauracji w Omaha wieczorem. Paleta: bordo ścian ze złotym adamaszkiem, ciemny
# orzech boazerii, mosiądz kinkietów, biel obrusu, czerwone szkło świecy, srebro kubełka; za drzwiami granat wieczoru.
RE_BORDO = (104, 30, 40)
RE_ZLOTO = (200, 160, 88)
RE_ORZECH = (78, 50, 34)
RE_OBRUS = (244, 240, 230)
RE_SREBRO = (196, 200, 204)
RE_GRANAT = (36, 44, 82)
RE_X0, RE_Y0 = -360, -240  # lewy górny róg ściany w świecie (arkusz 2000 × 940, 1 px = 1 px kadru)
RE_DRZWI = (90, 300, 250, 700)  # otwór drzwi na ulicę: x0, y0, x1, y1
RE_OBRAZ = (560, 130, 760, 290)  # obraz w złotej ramie nad stolikiem
RE_KINKIETY = (420, 900)  # x kinkietów (klosz na y 250)
RE_KINKIET_Y = 250
RE_BOAZERIA_Y = 430  # górna krawędź boazerii (listwa)
RE_STOL = (280, 172)  # stolik dla dwojga: szerokość, wysokość arkusza (blat na górze, na y 12) — blat na wysokości łokci siedzących
RE_STOL_BLAT = 12
RE_KRZ = (220, 400, 224)  # krzesło od frontu (jak krzesła rozmów w Chicago): szerokość, wysokość arkusza, siedzisko (y)
RE_KUBELEK = (90, 130)  # kubełek z lodem: arkusz (dno na dole, szyjka butelki u góry)
RE_STOJAK = (80, 200)  # mosiężny trójnóg kubełka: pierścień na y 6


@lru_cache(None)
def re_sciana():
    """Ściana restauracji (2000 × 940): bordo ze złotym adamaszkiem, orzechowy gzyms ze złotą linią, orzechowa boazeria
    z płycinami pod listwą; z lewej otwór drzwi na ulicę (wycięty) w orzechowej opasce; nad stolikiem obraz w złotej ramie
    (wieczorna prerii z rzeką); dwa mosiężne kinkiety z kloszami."""
    w, h = 2000, 940
    U = lambda x: x - RE_X0  # noqa: E731
    V = lambda y: y - RE_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), RE_BORDO, dict(edge=0, shade=0.08, contrast=0.25)),
             (rect(0, V(-70), w, V(10)), RE_ORZECH, dict(edge=2, shade=0.1)), (rect(0, V(10), w, V(16)), RE_ZLOTO, dict(edge=1)),
             (rect(0, V(RE_BOAZERIA_Y), w, h), RE_ORZECH, dict(edge=0, shade=0.08)),
             (rect(0, V(RE_BOAZERIA_Y - 10), w, V(RE_BOAZERIA_Y + 6)), _shade(RE_ORZECH, 1.25), dict(edge=2)),
             (rect(0, V(RE_BOAZERIA_Y + 6), w, V(RE_BOAZERIA_Y + 10)), RE_ZLOTO, dict(edge=0))]
    for x in range(-340, 1640, 170):  # płyciny boazerii
        parts.append((rect(U(x + 18), V(RE_BOAZERIA_Y + 36), U(x + 152), V(650)), _shade(RE_ORZECH, 1.12), dict(edge=2)))
    d0, e0, d1, e1 = RE_DRZWI
    parts += [(rect(U(d0 - 22), V(e0 - 30), U(d1 + 22), V(e1)), _shade(RE_ORZECH, 0.9), dict(edge=2)),
              (rect(U(d0 - 34), V(e0 - 44), U(d1 + 34), V(e0 - 26)), _shade(RE_ORZECH, 1.2), dict(edge=2))]
    o0, p0, o1, p1 = RE_OBRAZ
    parts += [(rect(U(o0 - 16), V(p0 - 16), U(o1 + 16), V(p1 + 16)), RE_ZLOTO, dict(edge=2, shade=0.15)),
              (rect(U(o0), V(p0), U(o1), V(p1)), (232, 170, 110), dict(edge=0)),  # niebo o zachodzie
              (poly([(U(o0), V(p1 - 50)), (U(o0 + 60), V(p1 - 74)), (U(o0 + 130), V(p1 - 58)), (U(o1), V(p1 - 80)), (U(o1), V(p1)), (U(o0), V(p1))]),
               (112, 104, 62)),  # preria
              (poly([(U(o0 + 70), V(p1)), (U(o0 + 110), V(p1 - 40)), (U(o0 + 128), V(p1 - 40)), (U(o0 + 120), V(p1))]), (150, 176, 186)),  # rzeka
              (ell(U(o1 - 50), V(p0 + 50), 22, 22), (246, 214, 140))]  # słońce
    for x in RE_KINKIETY:  # kinkiety: mosiężna rozeta i ramię, plisowany klosz
        y = RE_KINKIET_Y
        parts += [(ell(U(x), V(y + 70), 12, 16), RE_ZLOTO, dict(edge=1)), (_band((U(x), V(y + 66)), (U(x), V(y + 22)), 6), RE_ZLOTO),
                  (poly([(U(x - 26), V(y + 26)), (U(x - 16), V(y - 14)), (U(x + 16), V(y - 14)), (U(x + 26), V(y + 26))]), (246, 222, 176),
                   dict(edge=1, kind="gladki"))]

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        zl = RE_ZLOTO + (64,)
        for j, y in enumerate(range(V(40), V(RE_BOAZERIA_Y - 30), 120)):  # adamaszek: romby z liliami, rząd co drugi przesunięty
            for x in range(-60 + 60 * (j % 2), w + 60, 120):
                d.polygon([(x, y - 34), (x + 20, y), (x, y + 34), (x - 20, y)], outline=zl, width=3)
                d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=zl)
                for s in (-1, 1):
                    d.arc([x + s * 18 - 14, y - 26, x + s * 18 + 14, y + 2], 0, 360, fill=RE_ZLOTO + (40,), width=2)
        for x in RE_KINKIETY:  # plisy klosza
            for k in range(-2, 3):
                d.line([(U(x + 8 * k), V(RE_KINKIET_Y - 12)), (U(x + 11 * k), V(RE_KINKIET_Y + 24))], fill=(200, 170, 120, 120), width=2)
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1360, detale=detale)
    a = np.asarray(im.getchannel("A")).copy()
    a[V(e0):V(e1), U(d0):U(d1)] = 0  # otwór drzwi
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "re-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def re_ulica():
    """Widok przez drzwi na wieczorną ulicę (200 × 420): granatowe niebo jaśniejące ku dołowi, naprzeciw ceglana kamienica
    z dwoma żółtymi oknami, latarnia z kulą światła, chodnik."""
    w, h = 200, 420
    parts = [(rect(0, 0, w, h), RE_GRANAT, dict(edge=0, shade=0.2)), (rect(0, 220, w, h), (52, 60, 98), dict(edge=0)),
             (rect(20, 60, w, 380), (96, 52, 46), dict(edge=2)), (rect(44, 110, 92, 176), (236, 196, 110), dict(edge=1)),
             (rect(120, 110, 168, 176), (236, 196, 110), dict(edge=1)), (rect(44, 230, 92, 296), (70, 50, 52), dict(edge=1)),
             (rect(120, 230, 168, 296), (236, 196, 110), dict(edge=1)), (rect(0, 380, w, h), (92, 92, 100), dict(edge=1)),
             (rect(28, 120, 34, 400), (40, 40, 46), dict(edge=1)), (ell(31, 112, 14, 14), (252, 232, 170), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1361), "re-ulica", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def re_drzwi():
    """Skrzydło drzwi od środka (160 × 400): orzech, duża szyba z granatem wieczoru i odbiciem, mosiężna płytka i klamka
    po prawej (zawias po lewej)."""
    w, h = RE_DRZWI[2] - RE_DRZWI[0], RE_DRZWI[3] - RE_DRZWI[1]
    parts = [(rect(0, 0, w, h), RE_ORZECH, dict(edge=2, shade=0.1)), (rect(18, 20, w - 18, 250), (58, 70, 112), dict(kind="gladki", edge=2)),
             (poly([(30, 36), (60, 36), (36, 140), (26, 140)]), (120, 134, 170), dict(kind="gladki")),  # odblask na szybie
             (rect(18, 274, w - 18, h - 22), _shade(RE_ORZECH, 1.15), dict(edge=1)),
             (rect(w - 34, 180, w - 14, 230), RE_ZLOTO, dict(edge=1)), (rect(w - 30, 210, w - 6, 218), RE_ZLOTO, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1362), "re-drzwi", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def stolik_re():
    """Stolik z boku (280 × 172): biały obrus z krótkim spadem (do y 44) i fałdami, blat na y 12; pod obrusem orzechowa kolumna
    i krzyżowa stopa (pod stolikiem widać podłogę)."""
    w, h = RE_STOL
    b = RE_STOL_BLAT
    d = 44  # dół spadu obrusa: krótki, spod niego widać uda siedzących
    parts = [(rect(w / 2 - 14, d - 8, w / 2 + 14, h - 14), RE_ORZECH, dict(edge=2)),
             (poly([(w / 2 - 96, h), (w / 2 - 60, h - 16), (w / 2 + 60, h - 16), (w / 2 + 96, h)]), RE_ORZECH, dict(edge=2)),
             (ell(w / 2, b, w / 2 - 4, 12), _shade(RE_OBRUS, 0.92), dict(kind="gladki", edge=1)),
             (poly([(4, b)] + [(4 + (w - 8) * u / 16, d + 6 * math.sin(u * math.pi / 2)) for u in range(17)] + [(w - 4, b)]), RE_OBRUS,
              dict(kind="gladki", edge=2, shade=0.08))]
    for x in (w * 0.18, w * 0.41, w * 0.62, w * 0.82):  # fałdy obrusa
        parts.append((poly([(x - 3, b + 14), (x + 3, b + 14), (x + 7, d - 2), (x - 5, d - 2)]), _shade(RE_OBRUS, 0.86)))
    return Sprite(stack(w, h, parts, seed=1363), "stolik-re", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def krzeslo_re():
    """Krzesło restauracyjne od frontu (220 × 400): orzechowe słupki oparcia z gałkami, wygięta górna listwa, oparcie
    i siedzisko (y 224) obite bordo z mosiężnymi ćwiekami, oskrzynia, cztery nogi — siedzisko widać po obu stronach lalki."""
    w, h, s = RE_KRZ
    c = _shade(RE_ORZECH, 1.12)
    tap = _shade(RE_BORDO, 1.25)
    parts = [(rect(18, 10, 38, s + 20), c, dict(edge=2)), (rect(182, 10, 202, s + 20), c, dict(edge=2)),
             (ell(28, 10, 12, 10), c, dict(edge=1)), (ell(192, 10, 12, 10), c, dict(edge=1)),
             (poly([(20, 30)] + [(20 + 180 * u / 10, 30 - 14 * math.sin(math.pi * u / 10)) for u in range(11)] + [(200, 52), (20, 52)]), c, dict(edge=2)),
             (rect(38, 56, 182, 156), tap, dict(edge=2)),
             (rect(8, s - 10, 212, s + 14), tap, dict(edge=2)), (rect(14, s + 14, 206, s + 30), c, dict(edge=2)),
             (rect(20, s + 30, 38, h), c, dict(edge=1)), (rect(182, s + 30, 200, h), c, dict(edge=1)),
             (rect(50, s + 30, 62, h - 6), _shade(c, 0.8), dict(edge=1)), (rect(158, s + 30, 170, h - 6), _shade(c, 0.8), dict(edge=1))]
    for x in range(46, 180, 16):  # ćwieki obicia oparcia
        parts.append((ell(x, 60, 3, 3), RE_ZLOTO))
    return Sprite(stack(w, h, parts, seed=1364), "krzeslo-re", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def kubelek_lod():
    """Srebrny kubełek z lodem (90 × 130), ten sam kształt co ocynkowane wiadro z beczki: zwężony ku dołowi, dwa
    pierścienie uszu, z lodu wystaje szyjka butelki w złotej folii."""
    w, h = RE_KUBELEK
    parts = [(rect(36, 0, 54, 40), (40, 70, 52), dict(edge=1)), (rect(34, 0, 56, 18), (214, 180, 90), dict(edge=1, kind="gladki")),
             (poly([(8, 60), (82, 60), (72, 128), (18, 128)]), RE_SREBRO, dict(edge=2, kind="gladki", shade=0.2)),
             (rect(6, 56, 84, 64), _shade(RE_SREBRO, 1.1), dict(edge=1)), (rect(14, 96, 76, 100), _shade(RE_SREBRO, 0.82)),
             (lambda d, s: d.arc([0, 70 * s, 14 * s, 88 * s], 90, 270, fill=255, width=int(3 * s)), (150, 154, 160)),
             (lambda d, s: d.arc([76 * s, 70 * s, 90 * s, 88 * s], 270, 90, fill=255, width=int(3 * s)), (150, 154, 160))]
    for x, y in ((22, 52), (36, 48), (60, 50), (70, 54)):  # kostki lodu nad brzegiem
        parts.append((rect(x - 7, y - 6, x + 7, y + 6), (226, 236, 242), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1365), "kubelek-lod", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def stojak_kubelka():
    """Mosiężny trójnóg pod kubełek (80 × 200): pierścień u góry (y 6), trzy nogi rozchodzące się do podłogi."""
    w, h = RE_STOJAK
    parts = [(rect(4, 2, 76, 12), RE_ZLOTO, dict(edge=1)), (_band((10, 10), (2, 198), 5), RE_ZLOTO), (_band((70, 10), (78, 198), 5), RE_ZLOTO),
             (_band((40, 10), (40, 198), 5), _shade(RE_ZLOTO, 0.85)), (rect(10, 120, 70, 126), _shade(RE_ZLOTO, 0.9), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1366), "stojak-kubelka", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def swieca_re():
    """Świeca w czerwonym kulistym szkle z siatką (40 × 50); płomień i poświatę dokłada ujęcie."""
    parts = [(ell(20, 30, 18, 18), (176, 34, 40), dict(edge=1, kind="gladki", shade=0.2)), (rect(8, 44, 32, 50), (60, 20, 24), dict(edge=1)),
             (ell(20, 14, 12, 4), (120, 24, 30))]
    im = stack(40, 50, parts, seed=1367)
    d = ImageDraw.Draw(im)
    for k in range(-3, 4):  # siatka na szkle
        d.line([(20 + 5 * k - 4, 14), (20 + 6 * k + 4, 46)], fill=(90, 20, 24, 150), width=1)
    for y in (22, 30, 38):
        d.line([(4, y), (36, y)], fill=(90, 20, 24, 110), width=1)
    return Sprite(im, "swieca-re", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def popielniczka_re():
    """Szklana popielniczka (90 × 28): gruba okrągła misa z rowkami na cygaro, zielonkawe szkło."""
    c = (190, 210, 206)
    parts = [(ell(45, 17, 42, 10), c, dict(edge=1, kind="gladki")), (ell(45, 14, 32, 6), _shade(c, 0.72), dict(kind="gladki")),
             (rect(6, 8, 16, 14), _shade(c, 0.85), dict(edge=1)), (rect(74, 8, 84, 14), _shade(c, 0.85), dict(edge=1)),
             (rect(14, 20, 76, 28), _shade(c, 0.9), dict(edge=1))]
    return Sprite(stack(90, 28, parts, seed=1368), "popielniczka-re", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def taca_re(pusta=False):
    """Srebrna taca kelnera (150 × 90): krążek tacy na dole (y 80), na nim dwa kieliszki wina i karafka; pusta=True —
    sama taca (pudełko czekoladek stawia na niej ujęcie)."""
    if pusta:
        return Sprite(stack(150, 90, [(ell(75, 82, 72, 8), RE_SREBRO, dict(edge=1, kind="gladki"))], seed=1371), "taca-re-pusta", rim=1, clean=False,
                      pad=0, crop=False)
    parts = [(ell(75, 82, 72, 8), RE_SREBRO, dict(edge=1, kind="gladki")),
             (poly([(30, 30), (50, 30), (46, 52), (34, 52)]), (220, 228, 232), dict(edge=1, kind="gladki")), (rect(39, 52, 41, 76), (200, 206, 210)),
             (poly([(30, 40), (50, 40), (46, 52), (34, 52)]), (150, 30, 44)),
             (poly([(96, 30), (116, 30), (112, 52), (100, 52)]), (220, 228, 232), dict(edge=1, kind="gladki")), (rect(105, 52, 107, 76), (200, 206, 210)),
             (poly([(96, 40), (116, 40), (112, 52), (100, 52)]), (150, 30, 44)),
             (rect(68, 6, 78, 30), (210, 220, 224), dict(edge=1, kind="gladki")), (ell(73, 54, 16, 22), (150, 30, 44), dict(edge=1))]
    return Sprite(stack(150, 90, parts, seed=1369), "taca-re", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def lupa(oko=False):
    """Lupa (150 × 76): ciemny drewniany trzonek z lewej, mosiężna obręcz (środek 108, 38, promień 34) z bladoniebieskim
    szkłem; oko=True — w szkle wielkie powiększone oko (białko, piwna tęczówka, źrenica, rzęsy)."""
    parts = [(_band((4, 40), (70, 39), 12), (70, 44, 32)), (rect(66, 32, 76, 46), RE_ZLOTO, dict(edge=1)),
             (ell(108, 38, 36, 36), RE_ZLOTO, dict(edge=1)), (ell(108, 38, 30, 30), (206, 226, 236), dict(kind="gladki"))]
    if oko:
        parts += [(ell(108, 40, 26, 16), (250, 248, 242), dict(kind="gladki", edge=1)), (ell(110, 40, 12, 12), (128, 92, 50)),
                  (ell(110, 40, 6, 6), (20, 16, 14)), (ell(106, 35, 3, 3), (255, 255, 255))]
    im = stack(150, 76, parts, seed=1370 + oko)
    d = ImageDraw.Draw(im)
    d.arc([86, 20, 130, 46], 200, 340, fill=(255, 255, 255, 170), width=2)  # odblask
    if oko:
        for k in range(-2, 3):
            d.line([(108 + 9 * k, 25), (108 + 11 * k, 19)], fill=(30, 24, 20, 230), width=2)
    return Sprite(im, f"lupa-{oko}", rim=1, clean=False, pad=0, crop=False)


LUPA_TRZONEK = (14 / 150, 40 / 76)  # chwyt lupy w ułamkach arkusza
LUPA_SZKLO = (108, 38)


LALKI.update({
    # Charlie Munger ok. 1970: wyższy i szczuplejszy od Warrena, ciemne zaczesane włosy z siwizną, okulary w grubych oprawkach,
    # brązowy garnitur (inny niż stalowy Warrena), bordowy krawat
    "wb_munger": dict(fryzura="zaczesane", wlosy=(70, 62, 58), skronie=(176, 172, 168), okulary_duze=True, stroj="garnitur",
                      gora=(132, 100, 70), dol=(132, 100, 70), koszula=(244, 240, 230), krawat=(120, 34, 44), buty=(34, 26, 22), szer=0.92,
                      ziarno="munger"),
    # kelner: biała marynarka, czarne spodnie, czarna mucha
    "wb_kelner": dict(fryzura="zaczesane", wlosy=(40, 32, 28), stroj="garnitur", gora=(240, 236, 226), dol=(32, 30, 34), koszula=(250, 248, 242),
                      krawat=None, mucha=(24, 22, 26), buty=(22, 20, 20), szer=0.94, ziarno="kelner"),
})


# pudełko czekoladek (wspaniale → sees, czekoladki, przekazanie): białe pudełko z czerwoną wstążką, bez logo
PUD = (160, 80, 34)  # arkusz dna: szerokość, wysokość, górna krawędź przedniej ścianki (nad nią wierzch, od y 10)
PUD_W = 70  # szerokość pudełka w kadrze na stoliku
PUD_KREM = (246, 242, 232)
PUD_WSTAZKA = (186, 36, 44)


@lru_cache(None)
def pudelko_dno(otwarte=False):
    """Pudełko czekoladek widziane z boku i lekko z góry (160 × 80): przednia ścianka (y 34–80) kremowa z pionowym pasem
    czerwonej wstążki; otwarte — na wierzchu (y 10–34) brązowe wnętrze z rzędem pralinek w złotych papilotkach."""
    w, h, f = PUD
    parts = [(rect(2, f, w - 2, h - 2), PUD_KREM, dict(edge=2, kind="gladki", shade=0.12)),
             (rect(w / 2 - 9, f, w / 2 + 9, h - 2), PUD_WSTAZKA, dict(edge=1))]
    if otwarte:
        parts += [(poly([(10, 10), (w - 10, 10), (w - 2, f), (2, f)]), (74, 44, 32), dict(edge=1))]
        for i in range(6):  # pralinki: ciemne i mleczne na przemian, w papilotkach
            x = 22 + i * 23
            parts += [(ell(x, f - 6, 11, 6), (206, 166, 84), dict(edge=1)),
                      (ell(x, f - 10, 9, 8), (64, 36, 26) if i % 2 == 0 else (138, 92, 58), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1372 + otwarte), f"pudelko-dno-{otwarte}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def pudelko_wieko(wnetrze=False):
    """Wieko pudełka (160 × 34): z zewnątrz kremowe z czerwoną wstążką i kokardą; od środka wyłożone złotym papierem."""
    w, h = PUD[0], PUD[2] - 2
    if wnetrze:
        parts = [(rect(2, 2, w - 2, h - 2), (214, 180, 100), dict(edge=2, kind="gladki", shade=0.15)), (rect(10, 8, w - 10, h - 8), (232, 206, 140))]
    else:
        parts = [(poly([(10, 4), (w - 10, 4), (w - 2, h - 2), (2, h - 2)]), PUD_KREM, dict(edge=2, kind="gladki", shade=0.1)),
                 (poly([(w / 2 - 9, 4), (w / 2 + 9, 4), (w / 2 + 11, h - 2), (w / 2 - 11, h - 2)]), PUD_WSTAZKA, dict(edge=1)),
                 (ell(w / 2 - 14, 12, 14, 8), PUD_WSTAZKA, dict(edge=1)), (ell(w / 2 + 14, 12, 14, 8), PUD_WSTAZKA, dict(edge=1)),
                 (ell(w / 2, 13, 6, 6), _shade(PUD_WSTAZKA, 0.8), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1374 + wnetrze), f"pudelko-wieko-{wnetrze}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def tabliczka_no():
    """Tabliczka Mungera „NO.” (130 × 190): biała karta z czarną ramką i grubym napisem, drewniany trzonek (chwyt u dołu)."""
    w, h = 130, 190
    f = ImageFont.truetype(FONT_PL, 2 * 56, index=PL_IDX)  # noqa: F841
    parts = [(rect(w / 2 - 7, 96, w / 2 + 7, h), (150, 112, 74), dict(edge=2)), (rect(2, 2, w - 2, 104), (36, 32, 30), dict(kind="gladki", edge=2)),
             (rect(9, 9, w - 9, 97), (248, 246, 240), dict(kind="gladki")), (glyphs("NO.", 56, FONT_PL, PL_IDX, (w / 2, 54), "mm"), (30, 26, 24))]
    return Sprite(stack(w, h, parts, seed=1376), "tabliczka-no", rim=2, clean=False, pad=0, crop=False)


TABL_NO_CHWYT = (0.5, 170 / 190)


@lru_cache(None)
def tabliczka_no_tyl():
    """Tabliczka Mungera „NO.” od tyłu (130 × 190, jak tabliczka_no): szara tektura w czarnej ramce, trzonek przyklejony
    taśmą wzdłuż tyłu karty — odwrócona tabliczka na pustym fotelu (krzeslo, architekt)."""
    w, h = 130, 190
    tektura = (176, 164, 140)
    parts = [(rect(2, 2, w - 2, 104), (36, 32, 30), dict(kind="gladki", edge=2)), (rect(8, 8, w - 8, 98), tektura, dict(edge=1, shade=0.1)),
             (rect(w / 2 - 7, 22, w / 2 + 7, h), (150, 112, 74), dict(edge=2)), (rect(w / 2 - 16, 30, w / 2 + 16, 42), (214, 200, 150)),
             (rect(w / 2 - 16, 74, w / 2 + 16, 86), (214, 200, 150))]
    return Sprite(stack(w, h, parts, seed=1377), "tabliczka-no-tyl", rim=2, clean=False, pad=0, crop=False)


# ---------- fabryka czekoladek, 1972 (sees, czekoladki) ----------
# Księga: miejsce „firmy” — fabryka czekoladek (taśma, polewarka, bez logo). Paleta: miętowe kafle, kakaowa boazeria
# z kremowym pasem, nierdzewna stal maszyn, miedź kotła i rur, czekolada; jasne okna fabryczne u góry.
FC_MIETA = (184, 214, 194)
FC_KAKAO = (106, 68, 48)
FC_KREM = (238, 230, 210)
FC_STAL = (178, 184, 188)
FC_MIEDZ = (184, 110, 62)
FC_CZEKOLADA = (84, 48, 32)
FC_NADZIENIE = (228, 198, 150)
FC_X0, FC_Y0 = -700, -240  # arkusz 2400 × 940 (kamera wchodzi z Warrenem zza lewej kulisy)
FC_OKNA = ((-540, -300), (-120, 120), (300, 540), (720, 960), (1140, 1380))  # okna fabryczne u góry: x0, x1 (y 40–210)
FC_POL_X = 360  # polewarka nad tylną taśmą
FC_POL = (220, 390, 142)  # arkusz polewarki: szerokość, wysokość, spód korpusu (stąd leje się czekolada)
FC_KOCIOL_X = 80


@lru_cache(None)
def fc_sciana():
    """Ściana fabryki czekoladek (2400 × 940): miętowe kafle z fugami, u góry rząd okien fabrycznych z mlecznymi szybkami
    w stalowych szprosach, kremowy pas i kakaowe kafle boazerii; miedziana rura z kotła biegnie do lejka polewarki."""
    w, h = 2400, 940
    U = lambda x: x - FC_X0  # noqa: E731
    V = lambda y: y - FC_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), FC_MIETA, dict(edge=0, shade=0.05, contrast=0.2)),
             (rect(0, V(430), w, h), FC_KAKAO, dict(edge=0, shade=0.06)), (rect(0, V(424), w, V(440)), FC_KREM, dict(edge=1))]
    for x0, x1 in FC_OKNA:
        parts += [(rect(U(x0 - 10), V(30), U(x1 + 10), V(220)), (120, 128, 132), dict(edge=2)),
                  (rect(U(x0), V(40), U(x1), V(210)), (226, 236, 236), dict(kind="gladki", edge=0))]
    py = 236  # rura: pozioma pod oknami, od kotła do polewarki, i w dół do lejka
    parts += [(rect(U(FC_KOCIOL_X), V(py - 9), U(FC_POL_X), V(py + 9)), FC_MIEDZ, dict(edge=2, kind="gladki")),
              (rect(U(FC_POL_X - 9), V(py - 9), U(FC_POL_X + 9), V(330)), FC_MIEDZ, dict(edge=2, kind="gladki")),
              (rect(U(FC_POL_X - 14), V(py - 14), U(FC_POL_X + 14), V(py + 14)), _shade(FC_MIEDZ, 0.85), dict(edge=1)),
              (rect(U(FC_KOCIOL_X - 9), V(py - 9), U(FC_KOCIOL_X + 9), V(708 - 300 + 4)), FC_MIEDZ, dict(edge=2, kind="gladki")),  # do pokrywy kotła (stoi na podłodze, y 708)
              (rect(U(FC_KOCIOL_X - 14), V(py - 14), U(FC_KOCIOL_X + 14), V(py + 14)), _shade(FC_MIEDZ, 0.85), dict(edge=1))]

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        for y in range(V(-40), V(424), 34):  # fugi kafli
            d.line([(0, y), (w, y)], fill=(236, 244, 238, 120), width=2)
        for j, y in enumerate(range(V(-40), V(424), 34)):
            for x in range(17 * (j % 2), w, 34):
                d.line([(x, y), (x, y + 34)], fill=(236, 244, 238, 90), width=2)
        for y in range(V(440), h, 40):
            d.line([(0, y), (w, y)], fill=_shade(FC_KAKAO, 0.8) + (140,), width=2)
            for x in range(0, w, 40):
                d.line([(x, y), (x, y + 40)], fill=_shade(FC_KAKAO, 0.8) + (110,), width=2)
        for x0, x1 in FC_OKNA:  # szprosy okien
            for x in range(U(x0), U(x1), 40):
                d.line([(x, V(40)), (x, V(210))], fill=(120, 128, 132, 230), width=3)
            for y in (V(96), V(152)):
                d.line([(U(x0), y), (U(x1), y)], fill=(120, 128, 132, 230), width=3)
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1380, detale=detale)
    return Sprite(im, "fc-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def kociol_fc():
    """Miedziany kocioł do topienia czekolady na nóżkach (220 × 300): misa z nitami, pokrywa z wylotem rury, mieszadło."""
    w, h = 220, 300
    parts = [(rect(30, 200, 44, 300), FC_STAL, dict(edge=1)), (rect(176, 200, 190, 300), FC_STAL, dict(edge=1)),
             (ell(110, 150, 100, 80), FC_MIEDZ, dict(edge=2, kind="gladki", shade=0.2)), (rect(10, 70, 210, 150), FC_MIEDZ, dict(edge=2, kind="gladki", shade=0.15)),
             (ell(110, 70, 100, 18), _shade(FC_MIEDZ, 1.15), dict(edge=2)), (rect(100, 0, 120, 60), FC_STAL, dict(edge=1)),
             (ell(110, 70, 80, 12), FC_CZEKOLADA, dict(edge=1))]
    for x in range(24, 200, 22):
        parts.append((ell(x, 84, 3, 3), _shade(FC_MIEDZ, 0.7)))
    return Sprite(stack(w, h, parts, seed=1381), "kociol-fc", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def polewarka_fc():
    """Polewarka (220 × 390): miedziany lejek u góry, korpus z nierdzewnej stali z nitami i manometrem, od spodu (y 142)
    leje się czekolada na taśmę; dwie wysokie nogi rozkroczone nad taśmą."""
    w, h, sp = FC_POL
    parts = [(rect(14, sp, 30, h), FC_STAL, dict(edge=1)), (rect(190, sp, 206, h), FC_STAL, dict(edge=1)),
             (poly([(70, 0), (150, 0), (128, 40), (92, 40)]), FC_MIEDZ, dict(edge=2, kind="gladki")),
             (rect(8, 40, 212, sp), FC_STAL, dict(edge=2, kind="gladki", shade=0.18)), (rect(8, sp - 14, 212, sp), _shade(FC_STAL, 0.8), dict(edge=1)),
             (ell(170, 80, 20, 20), (246, 244, 236), dict(edge=2)), (rect(60, 60, 130, 110), _shade(FC_STAL, 1.08), dict(edge=1))]
    for x in range(18, 210, 24):
        parts.append((ell(x, 48, 3, 3), _shade(FC_STAL, 0.65)))
    im = stack(w, h, parts, seed=1382)
    d = ImageDraw.Draw(im)
    d.line([(170, 80), (180, 68)], fill=(170, 30, 30, 255), width=3)  # wskazówka manometru
    return Sprite(im, "polewarka-fc", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def strumien_fc(i=0):
    """Strumień czekolady z polewarki (60 × 90): falująca brązowa zasłona, u dołu rozlewa się; i — klatka falowania."""
    w, h = 60, 90
    r = random.Random(1383 + i)
    lewa = [(6 + 4 * math.sin(y / 9 + i), y) for y in range(0, h - 8, 6)]
    prawa = [(54 + 4 * math.sin(y / 11 + i * 1.7), y) for y in range(h - 8, -1, -6)]
    parts = [(poly(lewa + [(0, h), (w, h)] + prawa), FC_CZEKOLADA, dict(edge=1, kind="gladki"))]
    for k in range(3):
        x = r.uniform(14, 46)
        parts.append((_band((x, 4), (x + r.uniform(-3, 3), h - 14), 3), _shade(FC_CZEKOLADA, 1.4)))
    return Sprite(stack(w, h, parts, seed=1384 + i), f"strumien-fc-{i}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def tasma_fc(dl, wys):
    """Taśma transportowa (dl × wys): na górze jasny pas taśmy na rolkach, pod nim stalowa rama, nogi do podłogi co ok. 220 px."""
    parts = [(rect(0, 8, dl, 30), FC_STAL, dict(edge=2, kind="gladki")), (rect(0, 0, dl, 9), (232, 230, 222), dict(edge=1, kind="gladki"))]
    n = max(2, round(dl / 220) + 1)
    for i in range(n):
        x = 10 + (dl - 36) * i / (n - 1)
        parts.append((rect(x, 28, x + 16, wys), _shade(FC_STAL, 0.9), dict(edge=1)))
    for x in range(10, dl, 60):
        parts.append((ell(x + 8, 19, 6, 6), _shade(FC_STAL, 0.72)))
    return Sprite(stack(dl, wys, parts, seed=1385 + dl % 97), f"tasma-fc-{dl}-{wys}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def pralinka(polana=True):
    """Pralinka (36 × 26): polana — kopułka ciemnej czekolady z jaśniejszym zawijasem; niepolana — kremowe nadzienie
    z orzechem na czubku."""
    if polana:
        parts = [(ell(18, 18, 16, 12), FC_CZEKOLADA, dict(edge=1, kind="gladki")), (rect(2, 18, 34, 26), FC_CZEKOLADA, dict(edge=1)),
                 (_band((10, 12), (26, 10), 3), _shade(FC_CZEKOLADA, 1.6))]
    else:
        parts = [(ell(18, 18, 15, 11), FC_NADZIENIE, dict(edge=1, kind="gladki")), (rect(3, 18, 33, 26), FC_NADZIENIE, dict(edge=1)),
                 (ell(18, 8, 6, 5), (150, 104, 60), dict(edge=1))]
    return Sprite(stack(36, 26, parts, seed=1386 + polana), f"pralinka-{polana}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def karton_fc():
    """Tekturowy karton wysyłkowy (180 × 120) z otwartymi klapami, na pudełka czekoladek."""
    c = (186, 150, 104)
    parts = [(rect(10, 20, 170, 120), c, dict(edge=2, shade=0.12)), (poly([(10, 20), (0, 0), (40, 0), (50, 20)]), _shade(c, 1.1), dict(edge=2)),
             (poly([(170, 20), (180, 0), (140, 0), (130, 20)]), _shade(c, 1.1), dict(edge=2)), (rect(10, 52, 170, 60), _shade(c, 0.85))]
    return Sprite(stack(180, 120, parts, seed=1387), "karton-fc", rim=2, clean=False, pad=0, crop=False)


LALKI.update({
    # cukierniczka w fabryce czekoladek: biały fartuch i papierowa czapeczka
    "wb_cukierniczka": dict(kobieta=True, fryzura="kok", wlosy=(120, 80, 52), kapelusz="papierowa", kapelusz_kolor=(246, 244, 238), stroj="sukienka",
                            gora=(246, 244, 238), dol=(246, 244, 238), fartuch=(236, 232, 222), buty=(236, 232, 226), szer=0.96, ziarno="cukierniczka"),
})


# ---------- drukarnia i redakcja gazety w Waszyngtonie, 1973 (post) ----------
# Księga: miejsce „post” — prasa drukarska, stos gazet, winieta nieczytelna (D5). Paleta lat 70.: musztardowe malowane
# pustaki, oliwkowa lamperia z pomarańczowym pasem, ciemnozielona stal prasy, czarna farba drukarska, papier gazetowy;
# szarozielone stalowe biurka redakcji pod świetlówkami.
PO_MUSZTARDA = (210, 178, 100)
PO_OLIWKA = (96, 102, 70)
PO_POMARANCZ = (204, 110, 50)
PO_STAL = (70, 92, 88)
PO_FARBA = (32, 32, 36)
PO_BIURKO = (152, 160, 150)
PO_X0, PO_Y0 = -560, -240  # arkusz ściany 2600 × 940
PO_ROLA = (-40, 600, 84)  # rola papieru: x, y środka, promień
PO_WIEZE = (150, 330)  # wieże drukujące: x środka (arkusz PO_WIEZA, stoją na podłodze y 708)
PO_WIEZA = (160, 330)
PO_WALCE = (520, 586, 32)  # walce w oknie wieży (okno y 474–628): y górnego i dolnego, promień
PO_SKL = (500, 150, 380)  # składarka: x środka, szerokość, wysokość (trójkątny lej u góry, wylot z prawej)
PO_WYLOT = (578, 525)  # wylot złożonych gazet ze składarki (nad stosem)
PO_STOL = (690, 190, 120)  # stół pod stosem gazet: x środka, szerokość, wysokość
PO_GAZ = (150, 10)  # złożona gazeta z boku (na stosie, w locie)
PO_BIURKA = (1040, 1380, 1720)  # biurka redakcji: x środka (arkusz 250 × 150)
PO_LAMPY = (1040, 1380, 1720)  # świetlówki nad biurkami (y 150)
PO_ZEGAR = (1210, 150)


@lru_cache(None)
def po_sciana():
    """Ściana drukarni i redakcji (2600 × 940): musztardowe pustaki w półcegłę, oliwkowa lamperia z pomarańczowym pasem,
    pod sufitem szara rura wentylacji; w redakcji korkowa tablica z przypiętymi kartkami."""
    w, h = 2600, 940
    U = lambda x: x - PO_X0  # noqa: E731
    V = lambda y: y - PO_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), PO_MUSZTARDA, dict(edge=0, shade=0.06, contrast=0.25)),
             (rect(0, V(452), w, h), PO_OLIWKA, dict(edge=0, shade=0.08)), (rect(0, V(436), w, V(452)), PO_POMARANCZ, dict(edge=1)),
             (rect(0, V(20), w, V(64)), (150, 150, 146), dict(edge=2, kind="gladki", shade=0.2)),
             (rect(U(1500), V(236), U(1660), V(352)), (176, 132, 84), dict(edge=2, kind="gnieciony"))]
    r = random.Random(1390)
    for i in range(6):  # kartki na tablicy (bez czytelnego pisma)
        x, y = U(1512 + (i % 3) * 48), V(248 + (i // 3) * 54)
        parts.append((rect(x, y, x + 38, y + 44), (240, 236, 222) if i % 2 else (236, 220, 150), dict(edge=1, kind="gladki")))
        parts.append((ell(x + 19, y + 4, 4, 4), (200, 40, 40)))
    for x in range(-500, 2000, 140):  # obejmy rury
        parts.append((rect(U(x), V(16), U(x + 10), V(68)), (110, 110, 108), dict(edge=1)))

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        for j, y in enumerate(range(V(64), V(436), 30)):  # spoiny pustaków
            d.line([(0, y), (w, y)], fill=_shade(PO_MUSZTARDA, 0.82) + (130,), width=2)
            for x in range(30 * (j % 2), w, 60):
                d.line([(x, y), (x, y + 30)], fill=_shade(PO_MUSZTARDA, 0.82) + (110,), width=2)
        for y in range(V(500), h, 48):
            d.line([(0, y), (w, y)], fill=_shade(PO_OLIWKA, 0.8) + (90,), width=2)
        for k in range(14):  # smugi farby drukarskiej nad prasą
            x = r.uniform(U(-300), U(560))
            y = r.uniform(V(300), V(440))
            d.line([(x, y), (x + r.uniform(-8, 8), y + r.uniform(30, 90))], fill=(40, 40, 44, 60), width=r.randint(3, 7))
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1391, detale=detale)
    return Sprite(im, "po-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def rola_po():
    """Rola papieru gazetowego od czoła (180 × 180): słoje nawiniętego papieru, tuleja, czerwona kreska (widać obrót)."""
    w = h = 180
    parts = [(ell(90, 90, 86, 86), GAZETA, dict(edge=2, kind="gladki")), (ell(90, 90, 22, 22), (150, 120, 84), dict(edge=2)),
             (ell(90, 90, 10, 10), (60, 50, 40)), (_band((90, 76), (90, 8), 5), (190, 60, 50))]
    im = stack(w, h, parts, seed=1392)
    d = ImageDraw.Draw(im)
    for rr in range(30, 84, 9):
        d.ellipse([90 - rr, 90 - rr, 90 + rr, 90 + rr], outline=(200, 192, 170, 200), width=1)
    return Sprite(im, "rola-po", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def wieza_po():
    """Wieża drukująca z boku (160 × 330): ciemnozielone płyty z nitami, okno, w którym kręcą się walce (rysowane osobno),
    u góry daszek z kałamarzem farby, u dołu podstawa."""
    w, h = PO_WIEZA
    parts = [(rect(0, 20, w, h), PO_STAL, dict(edge=2, kind="gladki", shade=0.16)), (rect(-6 + 6, 0, w, 26), _shade(PO_STAL, 1.18), dict(edge=2)),
             (rect(24, 96, w - 24, 250), (24, 26, 28), dict(edge=1)), (rect(0, h - 30, w, h), _shade(PO_STAL, 0.72), dict(edge=2)),
             (rect(30, 6, 130, 22), PO_FARBA, dict(edge=1))]
    for x in range(10, w, 24):
        parts += [(ell(x, 36, 3, 3), _shade(PO_STAL, 0.6)), (ell(x, h - 40, 3, 3), _shade(PO_STAL, 0.6))]
    return Sprite(stack(w, h, parts, seed=1393), "wieza-po", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def walec_po():
    """Walec drukarski od czoła (80 × 80): stal, czarny pierścień farby, piasta i jasna kreska (widać obrót)."""
    parts = [(ell(40, 40, 38, 38), PO_FARBA, dict(edge=1)), (ell(40, 40, 31, 31), (170, 176, 176), dict(edge=1, kind="gladki")),
             (ell(40, 40, 9, 9), (80, 84, 86)), (_band((40, 31), (40, 12), 5), (236, 236, 230))]
    return Sprite(stack(80, 80, parts, seed=1394), "walec-po", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def kolo_po():
    """Koło zębate na boku wieży (110 × 110)."""
    parts = []
    for k in range(14):
        a = 2 * math.pi * k / 14
        parts.append((_band((55 + 42 * math.cos(a), 55 + 42 * math.sin(a)), (55 + 53 * math.cos(a), 55 + 53 * math.sin(a)), 11), _shade(PO_STAL, 1.3)))
    parts += [(ell(55, 55, 45, 45), _shade(PO_STAL, 1.3), dict(edge=2)), (ell(55, 55, 30, 30), _shade(PO_STAL, 1.1), dict(edge=1)),
              (ell(55, 55, 10, 10), PO_FARBA)]
    for k in range(4):
        a = 2 * math.pi * k / 4
        parts.append((ell(55 + 20 * math.cos(a), 55 + 20 * math.sin(a), 5, 5), _shade(PO_STAL, 0.8)))
    return Sprite(stack(110, 110, parts, seed=1395), "kolo-po", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def skladarka_po():
    """Składarka (150 × 380): u góry jasny trójkątny lej, przez który wstęga papieru zjeżdża i składa się wpół, korpus
    z nitami, z prawej czarny wylot złożonych gazet (y 180–214 arkusza)."""
    _, w, h = PO_SKL
    parts = [(poly([(40, 0), (110, 0), (75, 130)]), (196, 200, 196), dict(edge=2, kind="gladki")),
             (rect(0, 120, w, h), PO_STAL, dict(edge=2, kind="gladki", shade=0.16)), (rect(0, h - 30, w, h), _shade(PO_STAL, 0.72), dict(edge=2)),
             (rect(w - 34, 180, w, 214), (20, 20, 22), dict(edge=1)), (rect(20, 230, 90, 290), _shade(PO_STAL, 1.15), dict(edge=1))]
    for x in range(10, w, 24):
        parts.append((ell(x, 134, 3, 3), _shade(PO_STAL, 0.6)))
    return Sprite(stack(w, h, parts, seed=1396), "skladarka-po", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def stol_po():
    """Stalowy stół odbiorczy pod stos gazet (190 × 150): blat z rantem, cztery nogi z poprzeczką."""
    w, h = PO_STOL[1], PO_STOL[2]
    parts = [(rect(10, 16, 24, h), (110, 116, 112), dict(edge=1)), (rect(w - 24, 16, w - 10, h), (110, 116, 112), dict(edge=1)),
             (rect(10, h - 40, w - 10, h - 30), (110, 116, 112), dict(edge=1)), (rect(0, 0, w, 18), (150, 156, 150), dict(edge=2, kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=1397), "stol-po", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def gazeta_zlozona():
    """Złożona gazeta z boku (150 × 10): papier gazetowy, ciemna krawędź druku."""
    w, h = PO_GAZ
    parts = [(rect(0, 0, w, h), GAZETA, dict(edge=1, kind="gladki")), (rect(0, h - 3, w, h), (150, 146, 134))]
    return Sprite(stack(w, h, parts, seed=1398), "gazeta-zlozona", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def gazeta_po_strona():
    """Pierwsza strona gazety z 1973 (220 × 300) bez czytelnej winiety (D5): u góry gruby gotycki zawijas zamiast tytułu,
    pod nim linie, czarne belki nagłówka, szare zdjęcie i szpalty drobnego druku."""
    w, h = 220, 300
    parts = [(rect(2, 2, w - 2, h - 2), GAZETA, dict(kind="gladki", edge=2)), (rect(12, 52, w - 12, 55), PO_FARBA), (rect(12, 60, w - 12, 61), PO_FARBA),
             (rect(14, 70, w - 14, 86), PO_FARBA), (rect(14, 92, w - 60, 104), PO_FARBA), (rect(14, 116, 128, 196), (120, 118, 112), dict(edge=1)),
             (ell(70, 150, 26, 22), (90, 88, 84)), (rect(40, 170, 100, 196), (96, 94, 90))]
    im = stack(w, h, parts, seed=1399)
    d = ImageDraw.Draw(im)
    r = random.Random(1399)
    x = 18
    while x < w - 24:  # winieta: gotyckie kreski bez liter
        sz = r.uniform(12, 18)
        d.polygon([(x, 44), (x + 3, 16), (x + sz * 0.6, 12), (x + sz, 18), (x + sz * 0.8, 44)], fill=PO_FARBA + (255,))
        d.line([(x - 2, 20), (x + sz * 0.5, 10)], fill=PO_FARBA + (255,), width=2)
        x += sz + r.uniform(2, 5)
    for col, (x0, x1, y0) in enumerate(((136, 206, 116), (14, 66, 206), (76, 136, 206), (146, 206, 206))):
        for y in range(y0, h - 14, 7):
            d.line([(x0, y), (x0 + r.uniform(0.7, 1.0) * (x1 - x0), y)], fill=(110, 106, 100, 220), width=2)
    return Sprite(im, "gazeta-po-strona", rim=2, clean=False)


GAZETA_1951 = (228, 218, 190)  # papier gazetowy z zimy 1951: pożółkły, cieplejszy od strony z 1973
FARBA_1951 = (38, 40, 52)  # druk szarogranatowy


@lru_cache(None)
def gazeta_1951():
    """Rozłożona gazeta z zimy 1951, którą wiatr niesie pod drzwiami GEICO (200 × 260) — własna tego filmu zamiast arkusza
    gazety z „Bonnie and Clyde” (Wytyczne 1.33; kontrola_filmu 11.12.2026, reżyser: „tak, narysuj”). Bez czytelnej winiety
    (D5): gotyckie kreski zamiast tytułu, dwie linie, czarna belka z białym słowem SNOW, ramka pogody ze śnieżynkami
    i szpaltą obok, w dole dwie kolumny tabel kursów (strona, którą czytał student Warren) — wiersz: nazwa, dwie liczby."""
    w, h = 200, 260
    parts = [(rect(2, 2, w - 2, h - 2), GAZETA_1951, dict(kind="gladki", edge=2, contrast=1.1)),
             (rect(10, 44, w - 10, 46), FARBA_1951), (rect(10, 50, w - 10, 51), FARBA_1951),
             (rect(10, 58, w - 10, 82), FARBA_1951),  # belka nagłówka
             (rect(12, 90, 92, 150), (200, 202, 206), dict(edge=1)),  # ramka pogody
             (rect(w / 2 - 1, 160, w / 2 + 1, h - 10), (150, 146, 132))]  # linia między kolumnami kursów
    im = stack(w, h, parts, seed=1951)
    d = ImageDraw.Draw(im)
    r = random.Random(1951)
    x = 16
    while x < w - 22:  # winieta: gotyckie kreski bez liter (D5)
        sz = r.uniform(10, 15)
        d.polygon([(x, 38), (x + 2, 14), (x + sz * 0.55, 10), (x + sz, 15), (x + sz * 0.8, 38)], fill=FARBA_1951 + (255,))
        d.line([(x - 2, 17), (x + sz * 0.5, 8)], fill=FARBA_1951 + (255,), width=2)
        x += sz + r.uniform(2, 4)
    from PIL import ImageFont
    f = ImageFont.truetype(FONT_PL, 20, index=PL_IDX)
    d.text((w / 2, 70), "SNOW", font=f, fill=GAZETA_1951 + (255,), anchor="mm")  # napis EN (Wytyczne 1.13)
    for cx, cy, s in ((32, 108, 7), (58, 100, 9), (78, 120, 6), (40, 134, 8), (68, 140, 6)):  # śnieżynki w ramce pogody
        for a in range(3):
            ka = math.radians(a * 60)
            d.line([(cx - s * math.cos(ka), cy - s * math.sin(ka)), (cx + s * math.cos(ka), cy + s * math.sin(ka))],
                   fill=(70, 80, 110, 255), width=2)
    for y in range(92, 150, 6):  # szpalta obok pogody
        d.line([(100, y), (100 + r.uniform(0.7, 1.0) * 88, y)], fill=(104, 100, 94, 220), width=2)
    for x0 in (12, w / 2 + 6):  # tabele kursów: nazwa spółki, kurs, zmiana; co piąty wiersz cienka linia
        for i, y in enumerate(range(162, h - 12, 6)):
            d.line([(x0, y), (x0 + r.uniform(22, 34), y)], fill=(70, 68, 66, 230), width=2)
            d.line([(x0 + 46, y), (x0 + 46 + r.uniform(12, 18), y)], fill=(70, 68, 66, 230), width=2)
            d.line([(x0 + 70, y), (x0 + 70 + r.uniform(6, 12), y)], fill=(70, 68, 66, 230), width=2)
            if i % 5 == 4:
                d.line([(x0, y + 3), (x0 + 84, y + 3)], fill=(150, 146, 132, 200), width=1)
    return Sprite(im, "gazeta-1951", rim=2, clean=False)


@lru_cache(None)
def deski_sceny(kolor=(58, 44, 36)):
    """Deski pustej sceny teatru (2200 × 200) w „smierc” — własne tego filmu zamiast podłogi z „Bonnie and Clyde”
    (Wytyczne 1.33; kontrola_filmu 11.12.2026, reżyser: „tak, narysuj”). Wąskie deski (16 px) z przesuniętymi stykami
    i główkami gwoździ na stykach, środek wydeptany jaśniej (tu grało się latami), klapa zapadni z zawiasami z lewej,
    a pod reflektorem dwa małe, przygaszone narożniki taśmy — znaczniki miejsc aktorów. Bez gagu (scena poważna)."""
    w, h = 2200, 200
    im = stack(w, h, [(rect(0, 0, w, h), kolor, dict(shade=0.2))], seed=2612)
    px = np.asarray(im).astype(np.float32)
    xs = (np.arange(w) - w / 2) / 560.0
    ys = np.arange(h) / h
    wyd = np.exp(-(xs[None, :] ** 2)) * (0.55 + 0.45 * ys[:, None])  # wydeptany środek: jaśniej pośrodku, mocniej z przodu
    px[..., :3] *= (1 + 0.22 * wyd)[..., None]
    im = Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    r = random.Random(2612)
    ciemna = _shade(kolor, 0.62) + (210,)
    for row, y in enumerate(range(0, h, 16)):
        d.line([(0, y), (w, y)], fill=ciemna, width=2)  # szpara między deskami
        x = r.uniform(-300, 0)
        while x < w:  # styki desek, w każdym rzędzie gdzie indziej
            x += r.uniform(260, 420)
            d.line([(x, y + 1), (x, y + 15)], fill=ciemna, width=2)
            for xx in (x - 6, x + 6):
                d.ellipse([xx - 1.5, y + 7, xx + 1.5, y + 10], fill=(30, 26, 24, 220))  # gwoździe
    zx0, zy0, zx1, zy1 = 1460, 40, 1720, 150  # klapa zapadni
    d.rectangle([zx0, zy0, zx1, zy1], outline=_shade(kolor, 0.5) + (230,), width=3)
    for yy in (zy0 + 18, zy1 - 18):
        d.rectangle([zx0 - 4, yy - 6, zx0 + 14, yy + 6], fill=(70, 66, 60, 230))  # zawiasy
    for cx, cy, s in ((960, 46, 1), (1250, 58, -1)):  # narożniki taśmy pod reflektorem: małe i przygaszone (krzyżyki w zbliżeniu
        # świeciły jak plusy i rozpraszały w scenie powagi)
        d.line([(cx, cy), (cx + 9 * s, cy)], fill=(150, 140, 122, 190), width=3)
        d.line([(cx, cy), (cx, cy + 6)], fill=(150, 140, 122, 190), width=3)
    return Sprite(im, f"deski-sceny-{kolor}", rim=0, clean=False, pad=0)


@lru_cache(None)
def biurko_po():
    """Stalowe biurko redakcyjne z lat 70. (250 × 150): szarozielony blat, szafka z trzema szufladami z prawej."""
    w, h = 250, 150
    parts = [(rect(0, 0, w, 16), _shade(PO_BIURKO, 1.08), dict(edge=2, kind="gladki")), (rect(150, 16, 240, h), PO_BIURKO, dict(edge=2, kind="gladki")),
             (rect(12, 16, 28, h), _shade(PO_BIURKO, 0.85), dict(edge=1)), (rect(28, 16, 150, 60), _shade(PO_BIURKO, 0.92), dict(edge=1))]
    for y in (30, 70, 110):
        parts += [(rect(156, y, 234, y + 34), _shade(PO_BIURKO, 1.04), dict(edge=1)), (rect(184, y + 14, 206, y + 19), (70, 70, 72))]
    return Sprite(stack(w, h, parts, seed=1400), "biurko-po", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def maszyna_po():
    """Elektryczna maszyna do pisania z lat 70. (110 × 70): oliwkowa obudowa, czarna klawiatura, wkręcona kartka."""
    w, h = 110, 70
    parts = [(rect(28, 0, 82, 30), (246, 244, 236), dict(edge=1, kind="gladki")), (rect(4, 24, 106, 46), (120, 126, 84), dict(edge=2, kind="gladki")),
             (rect(0, 44, 110, 70), (132, 138, 92), dict(edge=2, kind="gladki")), (rect(12, 50, 98, 62), (40, 40, 42), dict(edge=1)),
             (ell(100, 34, 5, 5), PO_POMARANCZ)]
    return Sprite(stack(w, h, parts, seed=1401), "maszyna-po", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def swietlowka_po():
    """Świetlówka (300 × 90): dwa pręty pod sufit, blaszana oprawa, mleczna rura świetlna od spodu."""
    w, h = 300, 90
    parts = [(rect(40, 0, 46, 60), (120, 120, 118)), (rect(254, 0, 260, 60), (120, 120, 118)),
             (rect(0, 58, w, 76), (190, 192, 188), dict(edge=2, kind="gladki")), (rect(10, 74, w - 10, 88), (250, 252, 240), dict(edge=1, kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=1402), "swietlowka-po", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def zegar_po():
    """Okrągły zegar ścienny (100 × 100): czarna obręcz, biała tarcza z kreskami godzin (wskazówki rysowane osobno)."""
    parts = [(ell(50, 50, 48, 48), (40, 40, 42), dict(edge=2)), (ell(50, 50, 40, 40), (246, 244, 236), dict(edge=1, kind="gladki"))]
    for k in range(12):
        a = 2 * math.pi * k / 12
        parts.append((_band((50 + 32 * math.cos(a), 50 + 32 * math.sin(a)), (50 + 37 * math.cos(a), 50 + 37 * math.sin(a)), 3), (40, 40, 42)))
    return Sprite(stack(100, 100, parts, seed=1403), "zegar-po", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def rama_po():
    """Czarna ramka (250 × 330) na oprawioną pierwszą stronę na ścianie redakcji."""
    w, h = 250, 330
    parts = [(rect(0, 0, w, h), (34, 32, 30), dict(edge=2, kind="gladki")), (rect(14, 14, w - 14, h - 14), (226, 222, 210), dict(kind="gladki"))]
    return Sprite(stack(w, h, parts, seed=1404), "rama-po", rim=2, clean=False, pad=0, crop=False)


LALKI.update({
    # drukarz w czapce złożonej z gazety, w fartuchu poplamionym farbą; reporter w musztardowej koszuli z szerokim krawatem
    "wb_drukarz73": dict(fryzura="krotkie", wlosy=(70, 54, 40), kapelusz="papierowa", kapelusz_kolor=GAZETA, stroj="koszula",
                         gora=(176, 96, 56), dol=(70, 66, 62), koszula=(176, 96, 56), fartuch=(120, 116, 108), szer=1.0, ziarno="drukarz73"),
    "wb_reporter73": dict(fryzura="krotkie", wlosy=(96, 66, 40), stroj="koszula", gora=(214, 178, 84), dol=(110, 84, 60), koszula=(214, 178, 84),
                          krawat=(120, 60, 36), wasy=True, szer=0.96, ziarno="reporter73"),
})


# ---------- sklep meblowy pani B w Omaha, 1983 (pani_b; wózek wraca w grizzly, naprzeciwko, kupil_tez) ----------
# Paleta hali (księga: „sklep_b”): brzoskwiniowa daleka ściana, kremowy sufit z panelami w kratce, turkusowa wykładzina,
# kanapy w barwach przełomu lat 70. i 80. (rdza, złoto, awokado, brąz, krem, wino), czerwony wózek pani B.
FM_BRZOSKWINIA = (232, 186, 152)
FM_SUFIT = (236, 230, 212)
FM_KRATKA = (176, 170, 156)
FM_WYKLADZINA = (58, 104, 112)
FM_ALEJKA = (88, 134, 138)
FM_KANAPY = ((186, 88, 52), (206, 158, 60), (122, 136, 62), (124, 86, 58), (222, 206, 178), (150, 62, 74))
FM_CENY = ("$299", "$149", "$399", "$199", "$249", "$349")
FM_WOZEK = (190, 44, 46)
FM_X0, FM_Y0 = -560, -240  # lewy górny róg tła (2600 × 940)
FM_ZB = (640, 352)  # punkt zbiegu perspektywy (koniec środkowej alejki)
FM_HOR = 372  # linia podłogi przy dalekiej ścianie
FM_KAN = (300, 160, 88)  # arkusz kanapy: szerokość, wysokość, górna krawędź siedziska
FM_WOZ = (280, 190)  # arkusz wózka (bokiem, przodem w prawo); koła osobno
FM_WOZ_KOLA = ((78, 160, 30), (226, 166, 24))  # tylne i przednie koło: środek (u, v), promień
FM_WOZ_SIEDZ = (80, 86)  # siedzisko (u, v)
FM_WOZ_STOPY = (160, 130)  # podest pod stopami
FM_WOZ_KIER = (212, 48)  # rączka kierownicy


def _kanapa_czesci(x, y, w, c, cena=None, detal=True):
    """Kanapa od frontu w arkuszu: dół-środek w (x, y), szerokość w (wysokość w × 160/300); oparcie z poduchami, trzy
    poduchy siedziska, poręcze, nóżki; cena na metce przy poręczy."""
    s = w / FM_KAN[0]
    X = lambda u: x + (u - 150) * s  # noqa: E731
    Y = lambda v: y - (160 - v) * s  # noqa: E731
    jasna, ciemna = _shade(c, 1.12), _shade(c, 0.78)
    e = dict(edge=1 if detal else 0, shade=0.1)
    parts = [(rect(X(24), Y(18), X(276), Y(98)), c, e),
             (rect(X(10), Y(96), X(290), Y(146)), ciemna, e),
             (rect(X(0), Y(52), X(44), Y(146)), c, e), (rect(X(256), Y(52), X(300), Y(146)), c, e),
             (ell(X(22), Y(54), 22 * s, 9 * s), jasna), (ell(X(278), Y(54), 22 * s, 9 * s), jasna)]
    for i in range(3):  # poduchy oparcia i siedziska
        x0 = 46 + i * 70
        parts.append((rect(X(x0), Y(28), X(x0 + 66), Y(86)), jasna if detal else c, dict(edge=1 if detal else 0)))
        parts.append((rect(X(x0 - 2), Y(FM_KAN[2]), X(x0 + 68), Y(112)), jasna, dict(edge=1 if detal else 0)))
    if detal:
        for u in (24, 276):
            parts.append((rect(X(u - 5), Y(146), X(u + 5), Y(160)), (60, 42, 30)))
    if cena and detal:
        parts.append((rect(X(262), Y(98), X(298), Y(122)), (248, 246, 238), dict(edge=1, kind="gladki")))
        parts.append((glyphs(cena, 11 * s, FONT_PL, PL_IDX, (X(280), Y(110)), "mm"), (180, 30, 34), dict(kind="gladki", rough=0.4)))
    return parts


@lru_cache(None)
def fm_tlo():
    """Tło hali (2600 × 940): sufit z kremowych paneli w kratce zbiegającej się w głąb, brzoskwiniowa daleka ściana,
    turkusowa wykładzina z jaśniejszą alejką środkiem, rzędy malutkich kanap aż po horyzont (rysowane w warstwie detali —
    każdy kawałek papieru to płótno całego tła, a kanap jest ponad sto)."""
    w, h = 2600, 940
    U = lambda x: x - FM_X0  # noqa: E731
    V = lambda y: y - FM_Y0  # noqa: E731
    zx, zy = FM_ZB
    parts = [(rect(0, 0, w, V(FM_HOR - 40)), FM_SUFIT, dict(edge=0, shade=0.05, contrast=0.2)),
             (rect(0, V(FM_HOR - 44), w, V(FM_HOR + 2)), FM_BRZOSKWINIA, dict(edge=0, shade=0.05)),
             (rect(0, V(FM_HOR), w, h), FM_WYKLADZINA, dict(edge=0, shade=0.08, contrast=0.3)),
             (poly([(U(zx - 20), V(FM_HOR)), (U(zx + 20), V(FM_HOR)), (U(zx + 300), h), (U(zx - 300), h)]), FM_ALEJKA, dict(edge=0))]
    ys = [V(FM_HOR - 44) - V(FM_HOR - 44) * (j / 9) ** 1.8 for j in range(10)]

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        for j in range(1, 8):  # świecące panele sufitu, rząd po rzędzie w głąb
            for i in range(-12, 13, 3):
                k = 46 + 254 * (j / 9) ** 1.8
                xa, xb = U(zx) + i * k, U(zx) + (i + 1) * k
                d.rectangle([xa + 2, ys[min(9, j + 1)] + 2, xb - 2, ys[j] - 2], fill=(252, 250, 238, 150))
        for j in range(1, 9):  # kratka sufitu
            d.line([(0, ys[j]), (w, ys[j])], fill=FM_KRATKA + (210,), width=max(1, int(5 * (j / 9) ** 1.8)))
        for i in range(-14, 15):
            d.line([(U(zx) + i * 46, ys[0]), (U(zx) + i * 300, 0)], fill=FM_KRATKA + (210,), width=2)
        r = random.Random(1830)
        for k in range(5):  # rzędy kanap po horyzont (bliższe rzędy są wycinkami przed tłem)
            y = V(FM_HOR + 10 + 12 * k + 6 * k * k)
            ww = 24 + 16 * k + 5 * k * k
            dx = ww * 1.5
            x = U(zx) - ww - int(U(zx) / dx + 1) * dx
            while x < w + ww:
                if abs(x - U(zx)) > ww * 0.95 + 12 * k:
                    c = r.choice(FM_KANAPY)
                    s = ww / 300
                    X = lambda u: x + (u - 150) * s  # noqa: E731
                    Y = lambda v: y - (160 - v) * s  # noqa: E731
                    d.rectangle([X(24), Y(18), X(276), Y(98)], fill=c + (255,), outline=_shade(c, 0.7) + (255,))
                    d.rectangle([X(10), Y(88), X(290), Y(146)], fill=_shade(c, 0.82) + (255,))
                    d.rectangle([X(0), Y(52), X(44), Y(146)], fill=_shade(c, 1.08) + (255,))
                    d.rectangle([X(256), Y(52), X(300), Y(146)], fill=_shade(c, 1.08) + (255,))
                    d.line([(X(10), Y(146)), (X(290), Y(146))], fill=(30, 50, 54, 160), width=max(1, int(4 * s)))
                x += dx
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1831, detale=detale)
    return Sprite(im, "fm-tlo", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def kanapa_fm(i):
    """Kanapa od frontu (300 × 160) w barwie FM_KANAPY[i], z metką ceny przy prawej poręczy."""
    w, h = FM_KAN[0], FM_KAN[1]
    parts = _kanapa_czesci(150, 160, 300, FM_KANAPY[i % len(FM_KANAPY)], cena=FM_CENY[i % len(FM_CENY)])
    return Sprite(stack(w, h, parts, seed=1840 + i), f"kanapa-fm-{i}", rim=2, clean=False, crop=False)


@lru_cache(None)
def baner_fm(txt="SALE"):
    """Baner pod sufitem (czerwone litery na kremowym płótnie z czerwoną lamówką)."""
    f = ImageFont.truetype(FONT_PL, 120, index=PL_IDX)
    tw = int(f.getlength(txt) / 2)
    w, h = tw + 120, 110
    parts = [(rect(4, 4, w - 4, h - 4), (196, 36, 40), dict(kind="gladki", edge=3)), (rect(14, 14, w - 14, h - 14), (246, 238, 218), dict(kind="gladki")),
             (glyphs(txt, 60, FONT_PL, PL_IDX, (w / 2, h / 2 + 2), "mm"), (196, 36, 40), dict(kind="gladki", rough=0.5))]
    return Sprite(stack(w, h, parts, seed=1850), f"baner-fm-{txt}", rim=2, clean=False)


@lru_cache(None)
def metka_fm(txt="$299"):
    """Metka ceny na sznurku (kartonik z dziurką), którą macha sprzedawca."""
    w, h = 96, 60
    parts = [(poly([(14, 4), (92, 4), (92, 56), (14, 56), (2, 30)]), (248, 244, 230), dict(kind="gladki", edge=2)),
             (ell(16, 30, 4, 4), (90, 80, 70)),
             (glyphs(txt, 24, FONT_PL, PL_IDX, (54, 31), "mm"), (180, 30, 34), dict(kind="gladki", rough=0.4))]
    return Sprite(stack(w, h, parts, seed=1851), f"metka-fm-{txt}", rim=1, clean=False)


@lru_cache(None)
def wozek_b():
    """Wózek elektryczny pani B bokiem, przodem w prawo (280 × 190, bez kół): czerwony podest z błotnikiem, siedzisko
    z oparciem z czarnego skaju, chromowana kolumna kierownicy, druciany koszyk z przodu, reflektor."""
    w, h = FM_WOZ
    c = FM_WOZEK
    chrom = (196, 198, 204)
    skaj = (52, 40, 38)
    parts = [(poly([(26, 124), (246, 124), (262, 146), (250, 158), (30, 158), (18, 140)]), c, dict(edge=2, shade=0.14)),
             (ell(78, 150, 42, 26), _shade(c, 0.86), dict(edge=1)),
             (rect(60, 96, 104, 126), (64, 60, 62), dict(edge=1)),
             (rect(34, 80, 124, 100), skaj, dict(edge=2, shade=0.2)), (rect(28, 26, 52, 98), skaj, dict(edge=2, shade=0.2)),
             (_band((40, 98), (40, 24), 4), chrom),
             (_band((228, 128), (206, 50), 10), chrom), (_band((192, 48), (230, 46), 9), (36, 34, 36)),
             (rect(230, 74, 276, 114), (204, 206, 210), dict(edge=1)), (rect(236, 80, 270, 108), _shade(c, 0.5)),
             (ell(262, 132, 9, 7), (252, 236, 160))]
    im = stack(w, h, parts, seed=1860)
    d = ImageDraw.Draw(im)
    for x in range(238, 272, 8):  # druciany koszyk
        d.line([(x, 76), (x, 112)], fill=(150, 152, 158, 230), width=2)
    return Sprite(im, "wozek-b", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def kolo_wozka():
    """Kółko wózka (100 × 100): czarna opona, szary kołpak, biała kreska — widać, że się kręci."""
    parts = [(ell(50, 50, 48, 48), (34, 32, 34), dict(edge=1)), (ell(50, 50, 26, 26), (176, 178, 184), dict(edge=1)),
             (ell(50, 50, 8, 8), (90, 90, 96)), (_band((50, 30), (50, 8), 6), (240, 238, 232))]
    return Sprite(stack(100, 100, parts, seed=1861), "kolo-wozka", rim=1, clean=False, pad=0, crop=False)


LALKI.update({
    # pani B (Rose Blumkin, 89 lat w 1983): drobna, siwy kok, okulary, śliwkowa sukienka z białym kołnierzykiem
    "wb_blumkin83": dict(kobieta=True, fryzura="kok", wlosy=(214, 210, 204), siwe=True, okulary=True, stroj="sukienka",
                         gora=(104, 56, 92), dol=(104, 56, 92), kolnierzyk=(246, 244, 238), buty=(40, 32, 30), szer=0.86, ziarno="blumkin83"),
    # sprzedawca w beżowym garniturze z szerokim krawatem i wąsem; klienci w strojach z początku lat 80.
    "wb_sprzedawca83": dict(fryzura="fala", wlosy=(96, 64, 40), wasy=True, stroj="garnitur", gora=(168, 132, 88), dol=(168, 132, 88),
                            koszula=(240, 228, 196), krawat=(130, 54, 40), krawat_szeroki=(130, 54, 40), buty=(70, 46, 30), szer=1.0,
                            ziarno="sprzedawca83"),
    "wb_klientka83": dict(kobieta=True, fryzura="loki", wlosy=(160, 100, 60), stroj="sukienka", gora=(170, 140, 200), dol=(170, 140, 200),
                          kolnierzyk=(250, 246, 240), buty=(60, 40, 36), szer=0.95, ziarno="klientka83"),
    "wb_klient83": dict(fryzura="krotkie", wlosy=(60, 44, 34), wasy=True, okulary_duze=True, stroj="koszula", gora=(214, 168, 96),
                        dol=(96, 70, 52), koszula=(214, 168, 96), krawat=None, buty=(50, 36, 28), szer=1.08, ziarno="klient83"),
})


# ---------- ring zapaśniczy — wyobrażenie z listu do akcjonariuszy, 1983 (grizzly) ----------
# Paleta: granatowo-fioletowa hala w półmroku, ciepły snop reflektora, płótno ringu w kolorze kości, liny kremowe z czerwoną
# górną, narożniki czerwone (lewe) i niebieskie (prawe), granatowa falbana ringu; tłum w przygaszonych barwach.
RG_HALA_G, RG_HALA_D = (16, 18, 38), (46, 42, 82)
RG_PLOTNO, RG_FALBANA, RG_SLUP = (228, 222, 206), (34, 46, 100), (126, 130, 140)
RG_LINA, RG_LINA_G = (236, 230, 214), (184, 40, 46)
RG_NAROZ_L, RG_NAROZ_P = (176, 38, 44), (40, 72, 156)
RG_X0, RG_Y0 = -160, -220  # lewy górny róg tła hali w świecie (2400 × 1000)
RG_RX0, RG_RY0 = 20, 420  # lewy górny róg arkusza ringu w świecie (1240 × 400)
RG_PRZOD = ((70, 730), (1210, 730))  # podstawy słupków przednich (świat)
RG_TYL = ((310, 600), (970, 600))  # podstawy słupków tylnych
RG_LINY_PRZOD = (650, 580, 510)  # wysokości lin na słupkach przednich (y świata)
RG_LINY_TYL = (548, 502, 456)  # i na tylnych
RG_SLUP_GORA = (488, 442)  # wierzchołki słupków: przednich, tylnych
RG_FALBANA_DOL = 820


def rg_lina_y(strona, i, x):
    """y i-tej liny (0 — dolna) bocznej strony ringu („l” albo „p”) na wysokości x świata."""
    xp = RG_PRZOD[0][0] if strona == "l" else RG_PRZOD[1][0]
    xt = RG_TYL[0][0] if strona == "l" else RG_TYL[1][0]
    k = clamp((x - xp) / (xt - xp))
    return RG_LINY_PRZOD[i] + (RG_LINY_TYL[i] - RG_LINY_PRZOD[i]) * k


def rg_krawedz_y(x):
    """y krawędzi płótna ringu (prawy bok) na wysokości x świata — poniżej niej falbana zasłania to, co stoi za ringiem."""
    (xt, yt), (xp, yp) = RG_TYL[1], RG_PRZOD[1]
    return yt + (yp - yt) * clamp((x - xt) / (xp - xt))


@lru_cache(None)
def rg_tlo():
    """Tło hali (2400 × 1000): granatowy półmrok gęstniejący ku górze, kratownica z lampami pod sufitem, trzy rzędy schodów
    trybun (tłum jest osobnymi wycinkami przed tłem)."""
    w, h = 2400, 1000
    V = lambda y: y - RG_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), RG_HALA_G, dict(edge=0, shade=0.04, contrast=0.2))]
    for j, y in enumerate((330, 400, 470, 540, 610)):  # stopnie trybun — coraz jaśniejsze ku ringowi
        c = tuple(int(a + (b - a) * (j + 1) / 6) for a, b in zip(RG_HALA_G, RG_HALA_D))
        parts.append((rect(0, V(y), w, V(y) + 74), c, dict(edge=0, shade=0.05)))

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        yk = V(20)
        d.rectangle([0, yk, w, yk + 10], fill=(70, 72, 84, 255))
        d.rectangle([0, yk + 40, w, yk + 50], fill=(70, 72, 84, 255))
        for x in range(0, w, 40):  # kratownica
            d.line([(x, yk + 10), (x + 40, yk + 40)], fill=(70, 72, 84, 255), width=3)
        for x in range(60, w, 180):  # lampy pod kratownicą
            d.rectangle([x - 14, yk + 50, x + 14, yk + 74], fill=(40, 40, 46, 255))
            d.ellipse([x - 10, yk + 66, x + 10, yk + 80], fill=(255, 238, 190, 255))
        im.alpha_composite(warstwa)
        blask = Image.new("L", im.size, 0)
        for x in range(60, w, 180):
            ImageDraw.Draw(blask).ellipse([x - 40, yk + 40, x + 40, yk + 110], fill=90)
        blask = blask.filter(ImageFilter.GaussianBlur(18))
        kol = Image.new("RGBA", im.size, (255, 232, 180, 0))
        kol.putalpha(blask)
        im.alpha_composite(kol)
    return Sprite(stack_d(w, h, parts, seed=1860, detale=detale), "rg-tlo", rim=0, clean=False, pad=0, crop=False)


RG_TLUM_KOL = ((74, 62, 96), (98, 52, 62), (58, 76, 92), (106, 94, 74), (84, 84, 110), (64, 50, 58))
RG_TWARZ = (176, 150, 140)


@lru_cache(None)
def rg_tlum(rzad, seg):
    """Odcinek rzędu kibiców (320 × 130): siedem postaci — ramiona i głowy w przygaszonych barwach hali, część z ręką
    w górze (pięść). Ziarno od rzędu i odcinka, więc rzędy nie powtarzają się co odcinek."""
    w, h = 320, 130
    r = random.Random(1870 + 31 * rzad + seg)
    parts = []
    for i in range(7):
        x = 24 + i * 45 + r.uniform(-6, 6)
        y = 64 + r.uniform(-6, 6)
        c = r.choice(RG_TLUM_KOL)
        if r.random() < 0.3:  # ręka w górze
            parts += [(_band((x + 14, y + 30), (x + 20 + r.uniform(-6, 10), y - 34), 6), c), (ell(x + 20, y - 36, 7, 7), RG_TWARZ)]
        parts += [(poly([(x - 22, h), (x - 20, y + 26), (x - 8, y + 18), (x + 8, y + 18), (x + 20, y + 26), (x + 22, h)]), c, dict(edge=1)),
                  (ell(x, y, 13, 15), RG_TWARZ, dict(kind="gladki", contrast=0.5))]
        wl = r.choice(((40, 30, 26), (90, 64, 40), (150, 140, 130), (30, 26, 24)))
        parts.append((poly([(x - 14, y - 2), (x - 12, y - 12), (x, y - 17), (x + 12, y - 12), (x + 14, y - 2), (x, y - 8)]), wl))
    return Sprite(stack(w, h, parts, seed=1871 + rzad * 7 + seg), f"rg-tlum-{rzad}-{seg}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def rg_ring():
    """Ring (1240 × 400, lewy górny róg w RG_RX0, RG_RY0 świata): płótno w perspektywie, falbana z przodu i po bokach,
    cztery słupki z narożnikami (lewe czerwone, prawe niebieskie), trzy liny z tyłu i po bokach (górna czerwona); lin
    z przodu nie ma — patrzymy na ring od strony widowni. Lalki stoją przed arkuszem."""
    w, h = 1240, 400
    U = lambda x: x - RG_RX0  # noqa: E731
    V = lambda y: y - RG_RY0  # noqa: E731
    (xl, yp), (xr, _) = RG_PRZOD
    (tl, yt), (tr, _) = RG_TYL
    parts = [(poly([(U(xl), V(yp)), (U(tl), V(yt)), (U(tl), V(yt + 100)), (U(xl), V(RG_FALBANA_DOL))]), _shade(RG_FALBANA, 0.8), dict(edge=1)),
             (poly([(U(xr), V(yp)), (U(tr), V(yt)), (U(tr), V(yt + 100)), (U(xr), V(RG_FALBANA_DOL))]), _shade(RG_FALBANA, 0.8), dict(edge=1)),
             (poly([(U(tl), V(yt)), (U(tr), V(yt)), (U(xr), V(yp)), (U(xl), V(yp))]), RG_PLOTNO, dict(edge=1, shade=0.12, contrast=0.4)),
             (rect(U(xl), V(yp), U(xr), V(RG_FALBANA_DOL)), RG_FALBANA, dict(edge=1, shade=0.1))]
    for (x, yb), top, sz in ((RG_TYL[0], RG_SLUP_GORA[1], 9), (RG_TYL[1], RG_SLUP_GORA[1], 9)):
        parts.append((rect(U(x) - sz, V(top), U(x) + sz, V(yb)), RG_SLUP, dict(edge=1)))
    for i in range(3):  # liny: tylne, potem boczne (od przedniego słupka do tylnego)
        c = RG_LINA_G if i == 2 else RG_LINA
        parts.append((_band((U(tl), V(RG_LINY_TYL[i])), (U(tr), V(RG_LINY_TYL[i])), 4), c))
        parts.append((_band((U(xl), V(RG_LINY_PRZOD[i])), (U(tl), V(RG_LINY_TYL[i])), 5), c))
        parts.append((_band((U(xr), V(RG_LINY_PRZOD[i])), (U(tr), V(RG_LINY_TYL[i])), 5), c))
    for (x, yb), top, sz in ((RG_PRZOD[0], RG_SLUP_GORA[0], 14), (RG_PRZOD[1], RG_SLUP_GORA[0], 14)):
        parts.append((rect(U(x) - sz, V(top), U(x) + sz, V(yb)), RG_SLUP, dict(edge=2)))
    for i in range(3):  # narożniki (poduszki) na słupkach
        for (x, _), yy, c, sz in ((RG_TYL[0], RG_LINY_TYL[i], RG_NAROZ_L, 12), (RG_TYL[1], RG_LINY_TYL[i], RG_NAROZ_P, 12),
                                  (RG_PRZOD[0], RG_LINY_PRZOD[i], RG_NAROZ_L, 19), (RG_PRZOD[1], RG_LINY_PRZOD[i], RG_NAROZ_P, 19)):
            parts.append((rect(U(x) - sz, V(yy) - sz * 1.3, U(x) + sz, V(yy) + sz * 1.3), c, dict(edge=1)))

    def detale(d, im):
        d.ellipse([U(640) - 230, V(668) - 44, U(640) + 230, V(668) + 44], outline=_shade(RG_PLOTNO, 0.9) + (255,), width=4)
        for x in range(U(xl) + 30, U(xr), 60):  # szwy falbany
            d.line([(x, V(yp) + 4), (x, h)], fill=_shade(RG_FALBANA, 0.75) + (200,), width=2)
    return Sprite(stack_d(w, h, parts, seed=1880, detale=detale), "rg-ring", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def rg_flesz():
    """Błysk flesza (90 × 90): czteroramienna gwiazdka z miękką poświatą."""
    w = h = 90
    a = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(a)
    d.ellipse([25, 25, 65, 65], fill=150)
    a = a.filter(ImageFilter.GaussianBlur(9))
    d = ImageDraw.Draw(a)
    d.polygon([(45, 4), (50, 40), (86, 45), (50, 50), (45, 86), (40, 50), (4, 45), (40, 40)], fill=255)
    im = Image.new("RGBA", (w, h), (255, 252, 236, 0))
    im.putalpha(a)
    return Sprite(im, "rg-flesz", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def rg_reflektor():
    """Snop reflektora (1000 × 900): ciepłe światło od wąskiej góry do szerokiej podstawy, miękkie brzegi."""
    w, h = 1000, 900
    a = Image.new("L", (w, h), 0)
    ImageDraw.Draw(a).polygon([(400, 0), (600, 0), (980, h), (20, h)], fill=255)
    a = a.filter(ImageFilter.GaussianBlur(40))
    grad = np.linspace(0.25, 1.0, h)[:, None]
    a = Image.fromarray((np.asarray(a) * grad).astype(np.uint8))
    im = Image.new("RGBA", (w, h), (255, 240, 206, 0))
    im.putalpha(a)
    return Sprite(im, "rg-reflektor", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def rg_dzwon():
    """Dzwonek rundy na przednim słupku (110 × 100): mosiężna czasza na wsporniku, młoteczek osobno (rg_mloteczek)."""
    w, h = 110, 100
    parts = [(rect(46, 60, 64, 100), (70, 70, 76), dict(edge=1)),
             (ell(55, 46, 44, 40), MOSIADZ, dict(edge=2, kind="gladki", contrast=0.7)),
             (ell(48, 38, 22, 18), _shade(MOSIADZ, 1.15), dict(kind="gladki")),
             (ell(55, 46, 8, 8), _shade(MOSIADZ, 0.7))]
    return Sprite(stack(w, h, parts, seed=1890), "rg-dzwon", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def rg_mloteczek():
    """Młoteczek dzwonka (70 × 20): pręt od osi (x 0) do kulki na końcu."""
    parts = [(rect(0, 8, 56, 12), (70, 70, 76)), (ell(60, 10, 9, 9), (60, 56, 58), dict(edge=1))]
    return Sprite(stack(70, 20, parts, seed=1891), "rg-mloteczek", rim=1, clean=False, pad=0, crop=False)


# niedźwiedź grizzly na tylnych łapach jako lalka: ten sam arkusz 300 × 690 (bark, biodro, stopa jak u ludzi), futro
GR_FUTRO, GR_CIEMNE, GR_BRZUCH, GR_PYSK = (122, 84, 52), (88, 60, 38), (156, 116, 76), (182, 146, 104)


def _grizzly_img(s, seed_spec=None):
    w, h = FIG_W, FIG_H
    f, ci, br, py = GR_FUTRO, GR_CIEMNE, GR_BRZUCH, GR_PYSK
    parts = [(ell(124, 88, 16, 16), ci, dict(edge=2)), (ell(172, 80, 16, 16), ci, dict(edge=2)),
             (ell(124, 90, 8, 8), (150, 108, 84)), (ell(172, 82, 8, 8), (150, 108, 84)),
             (poly([(84, 430), (148, 430), (154, 600), (144, 664), (86, 664), (78, 600)]), ci, dict(edge=2)),
             (poly([(150, 430), (216, 430), (224, 600), (216, 664), (156, 664), (150, 600)]), f, dict(edge=2)),
             (ell(112, 666, 38, 14), _shade(ci, 0.8), dict(edge=1)), (ell(194, 666, 42, 14), _shade(ci, 0.85), dict(edge=1)),
             (ell(126, 196, 62, 42), f, dict(edge=2)),
             (poly([(96, 186), (206, 192), (234, 300), (238, 400), (216, 470), (150, 492), (84, 470), (66, 400), (72, 296)]), f,
              dict(edge=2, shade=0.15)),
             (ell(172, 356, 46, 92), br, dict(kind="gladki", contrast=0.6)),
             (ell(152, 128, 48, 46), f, dict(edge=2)),
             (ell(196, 146, 28, 19), py, dict(kind="gladki", contrast=0.6)),
             (ell(219, 137, 9, 8), (30, 24, 22))]
    im = stack(w, h, parts, seed=_ziarno_spec(s, seed_spec) % 997)
    d = ImageDraw.Draw(im)
    d.ellipse([166, 110, 178, 122], fill=(24, 20, 18, 255))  # oko
    d.ellipse([170, 112, 174, 116], fill=(240, 236, 226, 255))
    d.line([(156, 102), (180, 106)], fill=_shade(ci, 0.7) + (255,), width=4)  # łuk brwiowy
    d.line([(196, 160), (214, 158)], fill=(40, 28, 24, 235), width=3)
    for x0 in (210, 222, 234):  # pazury przedniej łapy tylnej
        d.polygon([(x0, 670), (x0 + 6, 670), (x0 + 10, 680)], fill=(232, 226, 210, 255))
    r = random.Random(1895)
    for _ in range(140):  # siwe końcówki sierści („grizzly” — przyprószony)
        x, y = r.uniform(80, 228), r.uniform(150, 470)
        d.line([(x, y), (x + r.uniform(-4, 4), y + r.uniform(5, 9))], fill=(196, 170, 134, 150), width=2)
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


def _grizzly_ramie(s):
    w, h = RAMIE_W, RAMIE_H
    parts = [(ell(55, 30, 32, 30), GR_FUTRO), (poly([(24, 24), (86, 24), (82, 206), (30, 206)]), GR_FUTRO, dict(edge=2, shade=0.2)),
             (ell(56, 226, 25, 24), GR_CIEMNE, dict(edge=2))]
    im = stack(w, h, parts, seed=1896)
    d = ImageDraw.Draw(im)
    for x0 in (36, 48, 60, 72):  # pazury
        d.polygon([(x0, 244), (x0 + 7, 244), (x0 + 4, 262)], fill=(232, 226, 210, 255))
    r = random.Random(1897)
    for _ in range(40):
        x, y = r.uniform(32, 80), r.uniform(30, 200)
        d.line([(x, y), (x + r.uniform(-3, 3), y + 7)], fill=(196, 170, 134, 150), width=2)
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


_korpus_img_rg = _korpus_img
_ramie_img_rg = _ramie_img


def _korpus_img(s, seed_spec=None):  # noqa: F811 — grizzly z ringu; sędzia: pionowe pasy koszuli (mucha już jest)
    if s.get("zwierz") == "grizzly":
        return _grizzly_img(s, seed_spec)
    im = _korpus_img_rg(s, seed_spec)
    if not s.get("pasy_pion"):
        return im
    k = s["szer"]
    w, h = im.size
    X = lambda x: w / 2 + (x - 150) * k  # noqa: E731
    im = im.copy()
    d = ImageDraw.Draw(im)
    for x in range(102, 204, 16):
        d.line([(X(x), 224), (X(x + (x - 150) * 0.1), 416)], fill=(28, 26, 28, 235), width=max(2, round(7 * k)))
    return im


def _ramie_img(s):  # noqa: F811 — łapa grizzly; sędzia: pionowe pasy na rękawie
    if s.get("zwierz") == "grizzly":
        return _grizzly_ramie(s)
    im = _ramie_img_rg(s)
    if not s.get("pasy_pion"):
        return im
    im = im.copy()
    k = s["szer"]
    w, _ = im.size
    d = ImageDraw.Draw(im)
    for x in (44, 56, 68):
        d.line([(w / 2 + (x - 55) * k, 30), (w / 2 + (x - 55) * k, 192)], fill=(28, 26, 28, 235), width=max(2, round(6 * k)))
    return im


LALKI.update({
    # Warren w trykocie zapaśnika (wyobrażenie z listu, 1983): bordowy trykot, gołe ręce i nogi, zapaśnicze buty
    "wb_warren4_trykot": dict(LALKI["wb_warren4"], stroj="koszula", koszula=(138, 30, 44), gora=(138, 30, 44), rekaw=SKORA, dol=SKORA,
                              kozaki=True, krawat=None, krawat_szeroki=None),
    "wb_sedzia83": dict(fryzura="krotkie", wlosy=(50, 40, 34), wasy=True, stroj="koszula", gora=(240, 238, 232), koszula=(240, 238, 232),
                        dol=(30, 30, 34), krawat=None, buty=(24, 22, 22), pasy_pion=True, mucha=(20, 18, 20), ziarno="sedzia83"),
    "wb_grizzly": dict(zwierz="grizzly", szer=1.35, ziarno="grizzly"),
})
GR_PASZCZA_PKT = (205, 166)  # środek otwartej paszczy na arkuszu niedźwiedzia (przed rozciągnięciem szer)


@lru_cache(None)
def gr_paszcza():
    """Otwarta paszcza grizzly z kłami (66 × 40, już rozciągnięta jak arkusz, szer 1.35): nakładka na pysk przy ryku —
    ta sama lalka, bez zmiany arkusza."""
    parts = [(poly([(4, 4), (62, 6), (52, 38), (12, 32)]), (110, 30, 34), dict(edge=1)),
             (poly([(16, 6), (24, 6), (20, 20)]), (246, 242, 230)), (poly([(40, 7), (48, 7), (44, 21)]), (246, 242, 230)),
             (poly([(20, 32), (26, 32), (23, 22)]), (246, 242, 230)), (poly([(38, 34), (44, 34), (41, 24)]), (246, 242, 230))]
    return Sprite(stack(66, 40, parts, seed=1898), "gr-paszcza", rim=1, clean=False, pad=0, crop=False)


# ---------- hala młyna w New Bedford, 1985 (koniec_mlyna) ----------
# Paleta: zimna — wyblakła cegła, mleczne światło dzienne z wysokich okien (smugi z kurzem), szarozielone płachty na krosnach,
# żeliwo w szarości; ciepłe są już tylko lampy nad ostatnim pracującym rzędem.
HK_CEGLA, HK_OKNO, HK_RAMA, HK_SUFIT = (124, 104, 100), (204, 214, 222), (58, 64, 70), (66, 70, 78)
HK_POSADZKA, HK_PLACHTA, HK_ZELAZO = (100, 94, 88), (172, 180, 166), (46, 52, 56)
HK_X0, HK_Y0 = -560, -240  # lewy górny róg tła (2400 × 1000)
HK_PODLOGA = 540  # podstawa tylnej ściany
HK_OKNA = tuple(range(-500, 1900, 180))  # środki okien na tylnej ścianie (świat) — daleko: małe
HK_KR = (250, 200)  # arkusz krosna bez płachty
HK_KR_BATAN = (104, 186 - 95 * 1.6)  # środek bidła na arkuszu krosna (k = 1.6, x = 104, dół 186)
HK_KR_KOLO = (104 + 62 * 1.6, 186 - 50 * 1.6)  # oś koła zamachowego


@lru_cache(None)
def hk_tlo():
    """Tło hali (2400 × 1000): sufit z kratownicami, daleka tylna ściana z wyblakłej cegły z rzędem wąskich, zaokrąglonych
    okien (mleczne światło, szprosy), posadzka z szarych desek; pod ścianą trzy najdalsze rzędy krosien pod płachtami
    (warstwa detali)."""
    w, h = 2400, 1000
    U = lambda x: x - HK_X0  # noqa: E731
    V = lambda y: y - HK_Y0  # noqa: E731
    parts = [(rect(0, 0, w, V(HK_PODLOGA)), HK_CEGLA, dict(edge=0, shade=0.06, contrast=0.3)),
             (rect(0, 0, w, V(110)), HK_SUFIT, dict(edge=0, shade=0.05)),
             (rect(0, V(HK_PODLOGA), w, h), HK_POSADZKA, dict(edge=0, shade=0.1, contrast=0.3))]
    for x in HK_OKNA:
        parts += [(rect(U(x) - 46, V(290), U(x) + 46, V(486)), HK_RAMA, dict(edge=1)), (ell(U(x), V(290), 46, 42), HK_RAMA, dict(edge=1)),
                  (rect(U(x) - 39, V(290), U(x) + 39, V(480)), HK_OKNO, dict(kind="gladki", edge=0)), (ell(U(x), V(290), 39, 35), HK_OKNO, dict(kind="gladki"))]

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        for y in range(V(110), V(HK_PODLOGA), 10):  # spoiny cegieł
            d.line([(0, y), (w, y)], fill=_shade(HK_CEGLA, 0.82) + (110,), width=2)
        for x in HK_OKNA:  # szprosy
            d.line([(U(x), V(256)), (U(x), V(480))], fill=HK_RAMA + (255,), width=4)
            for yy in range(320, 480, 40):
                d.line([(U(x) - 39, V(yy)), (U(x) + 39, V(yy))], fill=HK_RAMA + (255,), width=4)
        for x in range(0, w, 100):  # kratownica sufitu
            d.line([(x, V(110)), (x + 50, V(60))], fill=_shade(HK_SUFIT, 0.7) + (255,), width=4)
            d.line([(x + 50, V(60)), (x + 100, V(110))], fill=_shade(HK_SUFIT, 0.7) + (255,), width=4)
        d.rectangle([0, V(56), w, V(64)], fill=_shade(HK_SUFIT, 0.6) + (255,))
        d.rectangle([0, V(106), w, V(116)], fill=_shade(HK_SUFIT, 0.6) + (255,))
        for y in range(V(HK_PODLOGA) + 8, h, 18):  # deski
            d.line([(0, y), (w, y)], fill=_shade(HK_POSADZKA, 0.8) + (130,), width=2)
        for k, (y, ww) in enumerate(((538, 40), (546, 52), (556, 66))):  # najdalsze rzędy krosien pod płachtami
            c = _shade(HK_PLACHTA, 0.74 + 0.07 * k)
            for x in range(-30 + 25 * k, w, int(ww * 1.45)):
                hh = ww * 0.62
                d.polygon([(x, V(y)), (x + 2, V(y) - hh + 6), (x + 6, V(y) - hh), (x + ww * 0.72, V(y) - hh), (x + ww * 0.8, V(y) - hh - 4),
                           (x + ww - 2, V(y) - hh + 8), (x + ww, V(y))], fill=c + (255,), outline=_shade(c, 0.75) + (255,))
                for f in (0.25, 0.5, 0.75):
                    d.line([(x + ww * f, V(y) - hh + 2), (x + ww * f + 2, V(y))], fill=_shade(c, 0.85) + (255,), width=2)
        im.alpha_composite(warstwa)
    return Sprite(stack_d(w, h, parts, seed=1900, detale=detale), "hk-tlo", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_plachta(i=0):
    """Krosno pod płachtą (240 × 180): szarozielone płótno zarzucone na kanciastą ramę — płaski wierzch, zaokrąglone
    rogi, wybrzuszenie koła zamachowego z prawej, płótno opada fałdami do podłogi i układa się na niej falbaną; i — wariant."""
    w, h = 240, 180
    r = random.Random(1910 + i)
    c = HK_PLACHTA
    zarys = [(10, h), (12, 52), (22, 36), (150, 34 + r.uniform(-3, 3)), (176, 36), (184, 52), (212, 56), (230, 76), (232, 112), (226, h)]
    parts = [(poly(zarys), c, dict(edge=2, shade=0.16)),
             (poly([(184, 52), (212, 56), (230, 76), (232, 112), (196, 116), (182, 84)]), _shade(c, 1.06), dict(edge=1))]
    for k in range(6):  # fałdy od rogów i krawędzi wierzchu do podłogi
        x = 22 + k * 34 + r.uniform(-6, 6)
        parts.append((poly([(x, 40), (x + 7, 40), (x + 14 + r.uniform(-6, 6), h - 4), (x + 2, h - 4)]), _shade(c, 0.82)))
    parts += [(poly([(4, h), (10, h - 14), (40, h - 8), (80, h - 16), (130, h - 8), (180, h - 15), (232, h - 10), (238, h)]), _shade(c, 0.9), dict(edge=1)),
              (_band((12, 104), (230, 110), 3), (120, 108, 86))]
    return Sprite(stack(w, h, parts, seed=1911 + i), f"hk-plachta-{i}", rim=1, clean=False, pad=0, crop=False)


def _krosno_hk(parts, x, yb, k):
    """Krosno jak w tkalni z 1964 (_krosno), ale bez bidła i bez szprych koła — te rusza scena (hk_batan, hk_kolo)."""
    ram = HK_ZELAZO
    parts += [(rect(x - 60 * k, yb - 112 * k, x + 60 * k, yb - 104 * k), ram, dict(edge=1)),
              (rect(x - 60 * k, yb - 110 * k, x - 52 * k, yb), ram, dict(edge=1)), (rect(x + 52 * k, yb - 110 * k, x + 60 * k, yb), ram, dict(edge=1)),
              (rect(x - 50 * k, yb - 44 * k, x + 50 * k, yb - 30 * k), (226, 216, 190), dict(edge=1)),
              (rect(x - 58 * k, yb - 14 * k, x + 58 * k, yb), _shade(ram, 0.8), dict(edge=1)),
              (ell(x + 62 * k, yb - 50 * k, 24 * k, 24 * k), ram, dict(edge=1)), (ell(x + 62 * k, yb - 50 * k, 18 * k, 18 * k), (84, 76, 66))]


@lru_cache(None)
def hk_krosno():
    """Pracujące krosno bez płachty (250 × 200, k = 1.6): żeliwna rama, nawój płótna, koło zamachowe; osnowa cienkimi nitkami."""
    w, h = HK_KR
    parts = []
    _krosno_hk(parts, 104, 186, 1.6)

    def detale(d, im):
        for i in range(13):
            xx = 104 - 48 * 1.6 + i * 8 * 1.6
            d.line([(xx, 186 - 104 * 1.6), (xx, 186 - 44 * 1.6)], fill=(232, 224, 200, 190), width=1)
    return Sprite(stack_d(w, h, parts, seed=1912, detale=detale), "hk-krosno", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_batan():
    """Bidło (płocha) krosna (170 × 22): dębowa listwa z grzebieniem stalowych zębów (z nich wystaje nitka przy gagu)."""
    w, h = 170, 22
    parts = [(rect(0, 0, w, 10), (98, 70, 46), dict(edge=1)), (rect(0, 10, w, 14), (150, 152, 150))]
    im = stack(w, h, parts, seed=1913)
    d = ImageDraw.Draw(im)
    for x in range(4, w - 2, 6):
        d.line([(x, 12), (x, 21)], fill=(170, 172, 170, 255), width=2)
    return Sprite(im, "hk-batan", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_czolenko():
    """Czółenko (48 × 12): drewniane, zaostrzone z obu końców, z jasnym nawojem wątku pośrodku."""
    parts = [(poly([(0, 6), (10, 1), (38, 1), (48, 6), (38, 11), (10, 11)]), (168, 120, 70), dict(edge=1)), (rect(18, 3, 30, 9), (238, 230, 210))]
    return Sprite(stack(48, 12, parts, seed=1914), "hk-czolenko", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_kolo():
    """Szprychy koła zamachowego (80 × 80) — obracają się na osi."""
    w = h = 80
    parts = [(ell(40, 40, 8, 8), HK_ZELAZO)]
    for a in range(0, 360, 60):
        parts.append((_band((40, 40), (40 + 36 * math.cos(math.radians(a)), 40 + 36 * math.sin(math.radians(a))), 4), HK_ZELAZO))
    return Sprite(stack(w, h, parts, seed=1915), "hk-kolo", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_lampa(swieci=True):
    """Lampa hali (70 × 44): emaliowany klosz, pod nim żarówka — ciepła, gdy świeci, szara po zgaszeniu."""
    parts = [(poly([(10, 30), (60, 30), (48, 8), (22, 8)]), (64, 80, 74), dict(edge=1)), (rect(32, 0, 38, 10), (40, 40, 42)),
             (ell(35, 32, 11, 9), (252, 226, 160) if swieci else (120, 118, 112))]
    return Sprite(stack(70, 44, parts, seed=1916 + swieci), f"hk-lampa-{int(swieci)}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_blask():
    """Ciepła plama światła lampy (240 × 140): miękka elipsa."""
    a = Image.new("L", (240, 140), 0)
    ImageDraw.Draw(a).ellipse([30, 20, 210, 120], fill=255)
    a = a.filter(ImageFilter.GaussianBlur(26))
    im = Image.new("RGBA", (240, 140), (255, 214, 140, 0))
    im.putalpha(a)
    return Sprite(im, "hk-blask", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_smuga():
    """Smuga dziennego światła z wysokiego okna (360 × 900): skośny pas, miękkie brzegi, jaśniejszy u góry."""
    w, h = 360, 900
    a = Image.new("L", (w, h), 0)
    ImageDraw.Draw(a).polygon([(20, 0), (150, 0), (340, h), (170, h)], fill=255)
    a = a.filter(ImageFilter.GaussianBlur(16))
    grad = np.linspace(1.0, 0.35, h)[:, None]
    a = Image.fromarray((np.asarray(a) * grad).astype(np.uint8))
    im = Image.new("RGBA", (w, h), (236, 240, 244, 0))
    im.putalpha(a)
    return Sprite(im, "hk-smuga", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_pylek():
    """Pyłek kurzu w smudze (10 × 10): jasna, miękka kropka."""
    a = Image.new("L", (10, 10), 0)
    ImageDraw.Draw(a).ellipse([2, 2, 8, 8], fill=255)
    a = a.filter(ImageFilter.GaussianBlur(1.2))
    im = Image.new("RGBA", (10, 10), (250, 248, 240, 0))
    im.putalpha(a)
    return Sprite(im, "hk-pylek", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_slup():
    """Żeliwny słup hali (70 × 900): trzon z głowicą u góry i stopą u dołu."""
    parts = [(rect(22, 0, 48, 900), HK_ZELAZO, dict(edge=2, shade=0.2)), (rect(8, 0, 62, 24), _shade(HK_ZELAZO, 1.1), dict(edge=1)),
             (rect(12, 870, 58, 900), _shade(HK_ZELAZO, 1.1), dict(edge=1))]
    return Sprite(stack(70, 900, parts, seed=1917), "hk-slup", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_skrzynka():
    """Rozdzielnia na słupie (150 × 200): szara stalowa skrzynka z nitami, żółty trójkąt z błyskawicą, szczelina dźwigni
    z lewej (oś dźwigni na (10, 100))."""
    w, h = 150, 200
    c = (128, 134, 132)
    parts = [(rect(0, 0, w, h), c, dict(edge=2, shade=0.14)), (rect(10, 12, w - 10, h - 12), _shade(c, 1.06), dict(edge=1)),
             (poly([(75, 30), (105, 82), (45, 82)]), (236, 196, 52), dict(edge=1)),
             (poly([(80, 42), (68, 62), (78, 62), (70, 76), (86, 54), (76, 54)]), (30, 28, 28)),
             (rect(4, 40, 16, 160), (34, 34, 36))]
    im = stack(w, h, parts, seed=1918)
    d = ImageDraw.Draw(im)
    for x, y in ((14, 16), (w - 14, 16), (14, h - 16), (w - 14, h - 16)):
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(84, 88, 88, 255))
    return Sprite(im, "hk-skrzynka", rim=1, clean=False, pad=0, crop=False)


HK_SKRZ_OS = (10, 100)  # oś dźwigni na arkuszu skrzynki


@lru_cache(None)
def hk_dzwignia():
    """Dźwignia wyłącznika (90 × 20): stalowy pręt od osi (x 0) do czerwonej rękojeści na końcu."""
    parts = [(rect(0, 7, 70, 13), (150, 154, 156), dict(edge=1)), (ell(4, 10, 7, 7), (60, 60, 62)),
             (poly([(64, 2), (88, 4), (90, 16), (64, 18)]), (184, 36, 40), dict(edge=1))]
    return Sprite(stack(90, 20, parts, seed=1919), "hk-dzwignia", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def hk_nitka():
    """Zerwana nitka wątku (12 × 170): czerwona (odcina się od jasnej osnowy), lekko skręcona — wisi z zębów płochy
    (zaczep u góry)."""
    im = Image.new("RGBA", (12, 170), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(6, 0), (7, 50), (4, 110), (7, 168)], fill=(176, 36, 40, 255), width=4, joint="curve")
    return Sprite(im, "hk-nitka", rim=0, clean=False, pad=0, crop=False)


# ---------- akt III–IV: gabinet Warrena w Omaha (1988: cola88, cwierc; ten sam gabinet w 2006 i 2026) ----------
# Paleta (inna niż biura 1952, 1964, 1967 i gabinet Grahama): szałwiowa zieleń tapety w pasy, miodowy dąb boazerii
# i opasek, orzechowe biurko, koniakowa skóra fotela, mosiądz, czerwone akcenty (proporczyk, kapsle).
GW_SZALWIA = (128, 138, 102)  # tapeta
GW_MIOD = (178, 134, 82)  # miodowy dąb boazerii, opasek, ram
GW_ORZECH = (92, 62, 44)  # orzech biurka i postumentu
GW_KONIAK = (166, 104, 58)  # skóra fotela
GW_BEZ = (222, 210, 182)  # beżowy plastik telefonu
GW_X0, GW_Y0 = -360, -240
GW_DRZWI = (90, 296, 270, 700)  # otwór drzwi na korytarz (wycięty); skrzydło osobno, zawias z lewej
GW_OKNO = (846, 120, 1206, 432)  # okno na miasto (wycięte); rama ze szprosami i podciągniętą żaluzją osobno
GW_DYPLOM = (414, 236)  # środek ramki z dyplomem kursu (sam dyplom kładzie scena)
GW_BIURKO = (1000, 140)  # długie biurko od frontu: szerokość, wysokość (prawy koniec za kadrem)
GW_FOTEL = (230, 330)  # fotel z wysokim oparciem, od frontu
GW_TICKER = (120, 160)  # ticker pod szklanym kloszem: szerokość, wysokość; szczelina taśmy (TICKER_SZCZ) na arkuszu
GW_TICKER_SZCZ = (104, 128)
GW_TICKER_KOLO = (56, 78)  # oś koła z czcionkami pod kloszem
GW_POSTUMENT = (96, 250)
GW_TASMA_TXT = "KO 41¾   KO 42   KO 41¾   KO 42¼   "  # ułamki tylko z Latin-1 (są w każdej czcionce napisów)


@lru_cache(None)
def gw_sciana():
    """Ściana gabinetu (2000 × 940; 1 px arkusza = 1 px kadru): szałwiowa tapeta w wąskie pasy, gzyms i listwa
    z miodowego dębu, boazeria w płyciny do wysokości blatu; z lewej otwór drzwi na korytarz (wycięty) w szerokiej
    opasce, między drzwiami a oknem ramka z dyplomem kursu (orzechowa rama, kremowe passe-partout); z prawej okno na
    miasto (wycięte) z parapetem."""
    w, h = 2000, 940
    U = lambda x: x - GW_X0  # noqa: E731
    V = lambda y: y - GW_Y0  # noqa: E731
    parts = [(rect(0, 0, w, h), GW_SZALWIA, dict(edge=0, shade=0.06, contrast=0.3)),
             (rect(0, V(-40), w, V(24)), GW_MIOD, dict(edge=2, shade=0.1)), (rect(0, V(24), w, V(32)), _shade(GW_MIOD, 0.78), dict(edge=1)),
             (rect(0, V(452), w, h), GW_MIOD, dict(edge=2, shade=0.1)), (rect(0, V(444), w, V(458)), _shade(GW_MIOD, 0.8), dict(edge=2)),
             (rect(0, V(672), w, h), _shade(GW_ORZECH, 0.9), dict(edge=2))]
    for x in range(-340, 1640, 140):  # płyciny boazerii
        parts += [(rect(U(x + 14), V(476), U(x + 126), V(652)), _shade(GW_MIOD, 1.1), dict(edge=1)),
                  (rect(U(x + 26), V(488), U(x + 114), V(640)), _shade(GW_MIOD, 0.9), dict(edge=1))]
    d0, e0, d1, e1 = GW_DRZWI
    parts += [(rect(U(d0 - 24), V(e0 - 24), U(d1 + 24), V(e1)), GW_MIOD, dict(edge=2)),
              (rect(U(d0 - 36), V(e0 - 42), U(d1 + 36), V(e0 - 20)), _shade(GW_MIOD, 0.84), dict(edge=2))]
    o0, p0, o1, p1 = GW_OKNO
    parts += [(rect(U(o0 - 24), V(p0 - 24), U(o1 + 24), V(p1 + 16)), GW_MIOD, dict(edge=2)),
              (rect(U(o0 - 40), V(p1 + 10), U(o1 + 40), V(p1 + 28)), _shade(GW_MIOD, 0.84), dict(edge=2))]
    dx, dy = GW_DYPLOM
    parts += [(rect(U(dx - 62), V(dy - 78), U(dx + 62), V(dy + 78)), GW_ORZECH, dict(edge=2)),
              (rect(U(dx - 52), V(dy - 68), U(dx + 52), V(dy + 68)), (236, 228, 206), dict(kind="gladki", edge=1))]

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        for x in range(0, w, 26):  # pasy tapety: wąski ciemniejszy i cienka złotawa nitka
            d.rectangle([x, V(32), x + 9, V(444)], fill=_shade(GW_SZALWIA, 0.9) + (90,))
            d.line([(x + 17, V(32)), (x + 17, V(444))], fill=(196, 182, 120, 70), width=1)
        r = random.Random(1950)
        for x in range(0, w, 8):  # słoje boazerii
            d.line([(x, V(462)), (x + r.uniform(-3, 3), V(672))], fill=_shade(GW_MIOD, 0.82) + (55,), width=1)
        im.alpha_composite(warstwa)
    im = stack_d(w, h, parts, seed=1950, detale=detale)
    a = np.asarray(im.getchannel("A")).copy()
    a[V(e0):V(e1), U(d0):U(d1)] = 0  # otwór drzwi
    a[V(p0):V(p1), U(o0):U(o1)] = 0  # otwór okna
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "gw-sciana", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_widok(pora="dzien"):
    """Widok z okna gabinetu (520 × 420, większy od otworu): Omaha z wysokiego piętra — niebo, w dole ulica dachów,
    w głębi wieżowce w chłodnych szarościach, jeden wyższy, ciemny. pora: "dzien" (1988: jasny błękit), "zima" (2006:
    perłowoszare niebo, śnieg na dachach i na wieżowcach)."""
    w, h = 520, 420
    zima = pora == "zima"
    niebo = (200, 208, 220) if zima else (172, 202, 226)
    parts = [(rect(0, 0, w, h), niebo, dict(edge=0, shade=0.05))]
    bud = [(20, 250, 70, (150, 160, 176)), (96, 214, 54, (128, 138, 156)), (160, 120, 62, (84, 92, 108)), (236, 236, 80, (156, 164, 178)),
           (330, 196, 58, (122, 132, 150)), (400, 260, 90, (146, 154, 170)), (470, 230, 60, (130, 140, 158))]
    for x, y, bw, c in bud:  # wieżowce w głębi
        parts.append((rect(x, y, x + bw, h), c, dict(edge=1)))
    parts += [(rect(160, 104, 222, 120), _shade((84, 92, 108), 1.2), dict(edge=1)), (rect(189, 70, 193, 104), (70, 76, 90))]  # wyższa wieża z masztem
    parts.append((rect(0, 330, w, h), (112, 100, 92), dict(edge=1, shade=0.08)))  # dachy niższych domów
    if zima:  # śnieg na wieżowcach i na dachach
        for x, y, bw, c in bud:
            parts.append((rect(x - 2, y - 6, x + bw + 2, y + 4), (244, 246, 250), dict(edge=1)))
        parts.append((rect(0, 326, w, 342), (244, 246, 250), dict(edge=1)))

    def detale(d_, im):
        d = ImageDraw.Draw(im)
        for x, y, bw, c in bud:  # rzędy okien
            for yy in range(y + 10, 330, 14):
                for xx in range(x + 6, x + bw - 6, 12):
                    d.rectangle([xx, yy, xx + 6, yy + 6], fill=_shade(c, 1.18) + (255,))
        for x in range(0, w, 34):  # kominy i attyki niskich dachów
            d.rectangle([x + 8, 318 - (x * 7) % 16, x + 20, 332], fill=(96, 86, 80, 255))
    return Sprite(stack_d(w, h, parts, seed=1952, detale=detale), f"gw-widok-{pora}", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_chmura(i=0):
    """Papierowa chmurka (160 × 60) za oknem."""
    r = random.Random(1954 + i)
    parts = [(ell(80, 40, 70, 18), (246, 246, 240), dict(edge=1))]
    for k in range(3):
        parts.append((ell(40 + 40 * k + r.uniform(-6, 6), 30 - r.uniform(0, 8), 26 + r.uniform(0, 8), 20 + r.uniform(0, 6)), (246, 246, 240), dict(edge=1)))
    return Sprite(stack(160, 60, parts, seed=1954 + i), f"gw-chmura-{i}", rim=1, clean=False, pad=0)


@lru_cache(None)
def gw_okno():
    """Rama okna gabinetu (360 × 312, wymiar otworu): miodowy dąb, krzyż szprosów na cztery szyby, u góry podciągnięta
    żaluzja (kremowy pakiet listewek) ze sznurkiem i chwostem; na szybach refleksy."""
    o0, p0, o1, p1 = GW_OKNO
    w, h = o1 - o0, p1 - p0
    c = GW_MIOD
    parts = [(rect(0, 0, w, 12), c, dict(edge=1)), (rect(0, h - 12, w, h), c, dict(edge=1)), (rect(0, 0, 12, h), c, dict(edge=1)),
             (rect(w - 12, 0, w, h), c, dict(edge=1)), (rect(0, h * 0.56 - 4, w, h * 0.56 + 4), c, dict(edge=1)),
             (rect(w / 2 - 4, 0, w / 2 + 4, h), c, dict(edge=1)),
             (rect(8, 8, w - 8, 44), (232, 226, 206), dict(edge=2)), (rect(8, 44, w - 8, 50), (196, 188, 166), dict(edge=1)),
             (rect(w - 40, 50, w - 37, 150), (200, 192, 170)), (ell(w - 38.5, 156, 5, 8), (200, 192, 170), dict(edge=1))]
    im = stack(w, h, parts, seed=1956)
    warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(warstwa)
    for y in range(14, 44, 6):  # listewki żaluzji
        d.line([(10, y), (w - 10, y)], fill=(170, 160, 136, 200), width=1)
    for i in range(4):  # refleksy
        cx = (i % 2) * w / 2 + w / 4
        cy = 50 + (i // 2) * (h * 0.56 - 50) + (h * 0.56 - 50) / 2 if i < 2 else h * 0.56 + (h * 0.44) / 2
        d.line([(cx - 40, cy + 34), (cx + 14, cy - 40)], fill=(255, 255, 250, 64), width=6)
        d.line([(cx - 6, cy + 38), (cx + 34, cy - 16)], fill=(255, 255, 250, 44), width=3)
    im.alpha_composite(warstwa)
    return Sprite(im, "gw-okno", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_drzwi():
    """Skrzydło drzwi gabinetu (180 × 404): orzech w dwie płyciny, w górnej matowa szyba, mosiężna klamka po prawej
    (zawias po lewej)."""
    w, h = GW_DRZWI[2] - GW_DRZWI[0], GW_DRZWI[3] - GW_DRZWI[1]
    parts = [(rect(0, 0, w, h), GW_ORZECH, dict(edge=2, shade=0.12)), (rect(22, 22, w - 22, 186), (220, 222, 210), dict(kind="gladki", edge=2)),
             (rect(22, 216, w - 22, h - 24), _shade(GW_ORZECH, 1.14), dict(edge=1)), (rect(34, 228, w - 34, h - 36), _shade(GW_ORZECH, 0.9), dict(edge=1)),
             (rect(w - 34, h * 0.5 - 4, w - 12, h * 0.5 + 4), MOSIADZ, dict(edge=1)), (ell(w - 24, h * 0.5, 8, 8), MOSIADZ, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1958), "gw-drzwi", rim=2, clean=False, crop=False)


@lru_cache(None)
def gw_proporzec():
    """Czerwony filcowy proporczyk drużyny z Nebraski (230 × 76) na drewnianym drążku, biały napis „NEBRASKA”."""
    w, h = 230, 76
    parts = [(rect(0, 4, 12, 72), (120, 84, 52), dict(edge=1)), (poly([(10, 6), (228, 38), (10, 70)]), (190, 36, 40), dict(edge=2)),
             _tekst("NEBRASKA", 17, (90, 39), (246, 240, 228))]
    return Sprite(stack(w, h, parts, seed=1960), "gw-proporzec", rim=2, clean=False, pad=0)


@lru_cache(None)
def gw_biurko():
    """Długie biurko od frontu (1000 × 140): orzech, gruby blat z zieloną skórzaną wstawką na krawędzi, z lewej kontener
    trzech szuflad z mosiężnymi uchwytami, dalej płyciny, cokół."""
    w, h = GW_BIURKO
    c = GW_ORZECH
    parts = [(rect(8, 16, w - 8, h), c, dict(edge=2, shade=0.12)), (rect(0, 0, w, 18), _shade(c, 1.28), dict(edge=2)),
             (rect(4, 2, w - 4, 6), SKORA_GR, dict(edge=0)), (rect(0, h - 12, w, h), _shade(c, 0.66), dict(edge=2)),
             (rect(18, 24, 158, h - 14), _shade(c, 1.12), dict(edge=1))]
    for k in range(3):
        y0 = 28 + k * 32
        parts += [(rect(26, y0, 150, y0 + 28), c, dict(edge=1)), (rect(72, y0 + 12, 104, y0 + 17), MOSIADZ, dict(edge=1))]
    for x0 in range(176, w - 20, 170):
        parts += [(rect(x0, 28, x0 + 150, h - 18), _shade(c, 0.84), dict(edge=1)), (rect(x0 + 12, 40, x0 + 138, h - 30), _shade(c, 0.96), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1962), "gw-biurko", rim=2, clean=False, crop=False)


@lru_cache(None)
def gw_fotel():
    """Fotel gabinetowy z wysokim oparciem, od frontu (230 × 330): koniakowa skóra pikowana guzikami, mosiężne ćwieki
    wzdłuż brzegu, poręcze, kolumna i krzyżak na kółkach (dół zasłania biurko)."""
    w, h = GW_FOTEL
    c = GW_KONIAK
    parts = [(poly([(30, 210), (24, 30), (50, 6), (180, 6), (206, 30), (200, 210)]), c, dict(edge=2, shade=0.16)),
             (rect(0, 150, 36, 214), _shade(c, 0.86), dict(edge=2)), (rect(194, 150, 230, 214), _shade(c, 0.86), dict(edge=2)),
             (rect(14, 206, 216, 236), _shade(c, 1.08), dict(edge=2)), (rect(108, 236, 122, 300), (60, 56, 54), dict(edge=1)),
             (poly([(115, 296), (20, 316), (22, 324), (115, 306), (208, 324), (210, 316)]), (60, 56, 54), dict(edge=1))]
    for y in range(40, 200, 34):
        for x in range(56 + (y // 34) % 2 * 18, 180, 36):
            parts.append((ell(x, y, 4, 4), _shade(c, 0.66)))
    im = stack(w, h, parts, seed=1964)
    d = ImageDraw.Draw(im)
    for y in range(36, 206, 14):  # ćwieki wzdłuż boków oparcia
        for x in (30, 200):
            d.ellipse([x - 2.5, y - 2.5, x + 2.5, y + 2.5], fill=MOSIADZ + (255,))
    return Sprite(im, "gw-fotel", rim=2, clean=False, crop=False)


@lru_cache(None)
def gw_telefon():
    """Aparat z klawiszami (96 × 46), beżowy plastik z lat 80.; widełki na (48, 10) — tam leży słuchawka."""
    w, h = 96, 46
    parts = [(poly([(8, 44), (88, 44), (80, 12), (16, 12)]), GW_BEZ, dict(edge=2, kind="gladki")),
             (rect(30, 20, 66, 40), _shade(GW_BEZ, 0.9), dict(edge=1))]
    for r in range(4):
        for k in range(3):
            parts.append((rect(34 + k * 11, 22 + r * 4.6, 41 + k * 11, 25 + r * 4.6), (92, 86, 80)))
    parts += [(rect(18, 6, 28, 14), _shade(GW_BEZ, 0.76)), (rect(68, 6, 78, 14), _shade(GW_BEZ, 0.76))]
    return Sprite(stack(w, h, parts, seed=1966), "gw-telefon", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_sluchawka():
    """Słuchawka (100 × 26), beżowa: grzbiet z dwiema muszlami."""
    parts = [(poly([(14, 8), (86, 8), (92, 4), (98, 12), (94, 24), (78, 22), (74, 14), (26, 14), (22, 22), (6, 24), (2, 12), (8, 4)]),
              _shade(GW_BEZ, 0.96), dict(edge=2, kind="gladki"))]
    return Sprite(stack(100, 26, parts, seed=1967), "gw-sluchawka", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_postument():
    """Orzechowy postument pod ticker (96 × 250): toczona kolumna, szeroka stopa, płyta u góry."""
    w, h = GW_POSTUMENT
    c = GW_ORZECH
    parts = [(rect(4, 0, w - 4, 16), _shade(c, 1.24), dict(edge=2)), (rect(30, 16, w - 30, h - 26), c, dict(edge=2, shade=0.14)),
             (rect(22, 40, w - 22, 52), _shade(c, 1.16), dict(edge=1)), (rect(22, h - 60, w - 22, h - 46), _shade(c, 1.16), dict(edge=1)),
             (rect(0, h - 26, w, h), _shade(c, 0.8), dict(edge=2))]
    return Sprite(stack(w, h, parts, seed=1968), "gw-postument", rim=2, clean=False, crop=False)


@lru_cache(None)
def gw_ticker():
    """Ticker giełdowy pod szklanym kloszem (120 × 160): czarna żeliwna podstawa ze złotymi liniami na nóżkach,
    mosiężny mechanizm, rolka papieru; szczelina taśmy z prawej (GW_TICKER_SZCZ). Koło z czcionkami rysuje scena,
    klosz — gw_klosz (przed kołem)."""
    w, h = GW_TICKER
    parts = [(poly([(8, 160), (16, 130), (104, 130), (112, 160)]), (34, 32, 34), dict(edge=2)),
             (rect(10, 124, 110, 136), (50, 48, 50), dict(edge=1)), (rect(18, 112, 104, 126), MOSIADZ, dict(edge=1)),
             (rect(98, 124, 112, 132), (24, 22, 24)),  # szczelina
             (ell(80, 92, 16, 16), (244, 240, 226), dict(edge=1)), (ell(80, 92, 5, 5), MOSIADZ),  # rolka taśmy
             (rect(40, 96, 46, 114), MOSIADZ, dict(edge=1)), (rect(66, 96, 72, 114), MOSIADZ, dict(edge=1))]
    im = stack(w, h, parts, seed=1970)
    d = ImageDraw.Draw(im)
    for x in (18, 102):
        d.line([(x, 158), (x + (4 if x < 60 else -4), 134)], fill=(200, 164, 92, 255), width=2)
    return Sprite(im, "gw-ticker", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_klosz():
    """Szklany klosz tickera (104 × 116): przejrzysty dzwon z gałką, refleks na lewym boku."""
    w, h = 104, 116
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 14, w - 4, h - 2], radius=46, fill=(220, 236, 240, 46), outline=(236, 246, 248, 170), width=2)
    d.rectangle([4, 60, w - 4, h - 2], fill=(220, 236, 240, 46))
    d.line([(4, 60), (4, h - 2)], fill=(236, 246, 248, 170), width=2)
    d.line([(w - 4, 60), (w - 4, h - 2)], fill=(236, 246, 248, 170), width=2)
    d.ellipse([w / 2 - 9, 0, w / 2 + 9, 18], fill=(196, 214, 220, 200), outline=(236, 246, 248, 200))
    d.arc([14, 22, 60, 96], 180, 250, fill=(255, 255, 255, 170), width=5)
    d.line([(16, 60), (16, 100)], fill=(255, 255, 255, 120), width=4)
    return Sprite(im, "gw-klosz", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_kolo():
    """Koło z czcionkami tickera (40 × 40): mosiężna tarcza z czterema szprychami i ciemnym wieńcem."""
    parts = [(ell(20, 20, 19, 19), (60, 56, 52), dict(edge=1)), (ell(20, 20, 15, 15), MOSIADZ, dict(edge=1)),
             (rect(18, 4, 22, 36), (96, 80, 50)), (rect(4, 18, 36, 22), (96, 80, 50)), (ell(20, 20, 4, 4), (60, 56, 52))]
    return Sprite(stack(40, 40, parts, seed=1972), "gw-kolo", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def _gw_tasma_pelna():
    """Cała taśma z kursami (dł. 1400 × 24): kremowy papier, ciemny druk notowań Coca-Coli."""
    from PIL import ImageFont
    w, h = 1400, 24
    im = Image.new("RGBA", (w, h), (244, 238, 218, 255))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_PL, 16, index=PL_IDX)
    x = w - 14  # od czoła taśmy (prawy koniec) w lewo: czoło kończy się pełnym notowaniem i marginesem
    while x > 0:
        x -= int(d.textlength(GW_TASMA_TXT, font=f))
        d.text((x, 3), GW_TASMA_TXT.rstrip() + "   ", font=f, fill=(46, 40, 36, 255))
    d.line([(0, 0), (w, 0)], fill=(200, 192, 170, 255), width=1)
    d.line([(0, h - 1), (w, h - 1)], fill=(200, 192, 170, 255), width=1)
    return im


@lru_cache(None)
def gw_tasma(n):
    """Wysunięty kawałek taśmy (n × 24, n co 8 px): czoło taśmy — pierwsze notowania z prawej."""
    im = _gw_tasma_pelna()
    n = max(8, min(im.width, int(n)))
    return Sprite(im.crop((im.width - n, 0, im.width, im.height)), f"gw-tasma-{n}", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_kosz():
    """Wiklinowy kosz na taśmę (120 × 86) z kłębem skręconej taśmy na wierzchu."""
    w, h = 120, 86
    parts = [(poly([(6, 22), (114, 22), (102, 86), (18, 86)]), (176, 140, 88), dict(edge=2, shade=0.1)), (rect(2, 18, 118, 28), (150, 116, 70), dict(edge=1))]
    im = stack(w, h, parts, seed=1974)
    d = ImageDraw.Draw(im)
    for y in range(34, 84, 9):  # splot wikliny
        d.line([(12, y), (108, y)], fill=(130, 98, 58, 200), width=2)
    r = random.Random(1975)
    for _ in range(9):  # pętle taśmy
        cx, cy = r.uniform(26, 94), r.uniform(4, 22)
        d.arc([cx - 18, cy - 10, cx + 18, cy + 10], r.uniform(0, 180), r.uniform(200, 360), fill=(244, 238, 218, 255), width=5)
    return Sprite(im, "gw-kosz", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_butelka_otwarta():
    """Butelka bez kapsla (44 × 140), pełna — jak butelka(True), z gołą szyjką."""
    w, h = 44, 140
    szklo = (98, 132, 112)
    parts = [(poly([(16, 6), (28, 6), (30, 40), (40, 70), (38, 136), (6, 136), (4, 70), (14, 40)]), szklo, dict(kind="gladki", edge=2)),
             (poly([(8, 70), (36, 70), (35, 132), (9, 132)]), (66, 36, 30)), (rect(15, 4, 29, 9), _shade(szklo, 1.2), dict(edge=1)),
             (rect(10, 50, 14, 120), (190, 214, 200))]
    return Sprite(stack(w, h, parts, seed=1976), "gw-butelka-otwarta", rim=2, clean=False)


@lru_cache(None)
def gw_kapsel():
    """Kapsel (20 × 9): czerwony, ząbkowany brzeg."""
    im = Image.new("RGBA", (20, 9), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([2, 1, 18, 6], fill=(200, 44, 40, 255))
    for x in range(2, 19, 3):
        d.polygon([(x, 6), (x + 1.5, 9), (x + 3, 6)], fill=(170, 36, 34, 255))
    d.line([(3, 2), (17, 2)], fill=(236, 120, 110, 255), width=1)
    return Sprite(im, "gw-kapsel", rim=0, clean=False, pad=0, crop=False)


GW_COLA = (112, 52, 30)  # cola w sylwetce: rudawy brąz (odcina się od orzecha i wykładziny)


@lru_cache(None)
def gw_cola_sylwetka(key, q, faza=0):
    """Sylwetka lalki key napełniona colą do q % wysokości (od stóp): dolna część arkusza korpusu w barwie coli,
    poziom faluje (faza 0..5), u góry pasek kremowej pianki, wzdłuż lewego brzegu nóg jasny refleks jak na szkle;
    reszta przezroczysta. Kładzie się dokładnie na korpus (ta sama kotwica i skala)."""
    f = figura(key)
    al = np.asarray(f.body.mips[0].getchannel("A")).astype(np.float32) / 255.0
    r = al.shape[0] / f.ch
    hgt, wid = al.shape
    xs = np.arange(wid, dtype=np.float32)[None, :]
    ys = np.arange(hgt, dtype=np.float32)[:, None]
    row = (f.stopa - q / 100.0 * f.wys) * r + 6 * r * np.sin(xs / (18 * r) + faza * math.pi / 3)
    m = np.where(ys >= row, al, 0.0)
    rgb = np.zeros((hgt, wid, 3), np.float32)
    k = np.clip((ys - row) / max(1.0, (q / 100.0 * f.wys * r)), 0, 1)
    for i, c in enumerate(GW_COLA):
        rgb[..., i] = c * (1.0 - 0.3 * k)  # ciemniej ku dołowi
    piana = (ys >= row) & (ys < row + 8 * r)
    rgb[np.broadcast_to(piana, (hgt, wid))] = (240, 226, 198)
    lewy = np.roll(al, int(7 * r), axis=1) < 0.5  # refleks: pas tuż przy lewym brzegu każdej nogawki
    refl = (al > 0.5) & lewy & (ys >= row + 8 * r)
    rgb[refl] = rgb[refl] * 0.4 + np.array((236, 170, 130), np.float32) * 0.6
    im = Image.fromarray(np.dstack([rgb, m * 0.95 * 255]).clip(0, 255).astype(np.uint8), "RGBA")
    return Sprite(im, f"gw-cola-{key}-{q}-{faza}", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_babel():
    """Bąbelek coli (48 × 48): przezroczysty, bursztynowy brzeg, biały odblask."""
    im = Image.new("RGBA", (48, 48), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([3, 3, 45, 45], fill=(176, 104, 60, 70), outline=(120, 62, 36, 235), width=3)
    d.arc([10, 9, 36, 35], 200, 280, fill=(255, 255, 250, 240), width=4)
    d.ellipse([30, 30, 35, 35], fill=(255, 255, 250, 200))
    return Sprite(im, "gw-babel", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_cola_babelki_pkt(key):
    """Punkty (u, v) arkusza korpusu w nogach lalki (alfa > 0,8), z których rosną bąbelki coli."""
    f = figura(key)
    al = np.asarray(f.body.mips[0].getchannel("A")).astype(np.float32) / 255.0
    r = al.shape[0] / f.ch
    rnd = random.Random(1980)
    out = []
    v_lo, v_hi = f.stopa - 0.24 * f.wys, f.stopa - 8
    for _ in range(400):
        u, v = rnd.uniform(0, f.cw), rnd.uniform(v_lo, v_hi)
        if al[min(al.shape[0] - 1, int(v * r)), min(al.shape[1] - 1, int(u * r))] > 0.8:
            out.append((u, v))
        if len(out) >= 14:
            break
    return tuple(out)


@lru_cache(None)
def gw_podzialka():
    """Papierowa podziałka jak na termometrze (56 × 300): kremowy pasek z kreskami co ósmą część, dłuższe przy ¼, ½, ¾
    i u góry, z ułamkami; na górze uszko na nitkę. Dół paska = stopy, góra = czubek głowy."""
    w, h = 84, 300
    parts = [(rect(4, 6, 80, h), (244, 238, 220), dict(edge=2)), (ell(42, 6, 7, 7), (200, 190, 170), dict(edge=1))]
    for i in range(9):
        y = h - 6 - i * (h - 20) / 8
        dl = 26 if i % 2 == 0 else 14
        parts.append((rect(4, y - 2, 4 + dl, y + 2), (60, 50, 44)))
    for i, txt in ((2, "¼"), (4, "½"), (6, "¾")):
        y = h - 6 - i * (h - 20) / 8
        parts.append(_tekst(txt, 26, (56, y), (60, 50, 44)))
    return Sprite(stack(w, h, parts, seed=1982), "gw-podzialka", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_obwodka():
    """Czerwone kółko obwiedzione ołówkiem (40 × 32) — zakreśla „¼” na podziałce."""
    im = Image.new("RGBA", (40, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([3, 3, 37, 29], outline=(196, 40, 40, 255), width=3)
    d.arc([1, 5, 35, 31], 200, 330, fill=(196, 40, 40, 255), width=2)
    return Sprite(im, "gw-obwodka", rim=0, clean=False, pad=0, crop=False)


# ---------- akt III: ulica z dwoma sklepami naprzeciw siebie, Omaha 1989–1992 (naprzeciwko, kupil_tez) ----------
# Paleta (złota godzina — żadna inna ulica filmu nie ma tego światła): brzoskwiniowe niebo, nisko słońce na końcu ulicy,
# czerwona cegła salonu meblowego, kremowy tynk sklepu naprzeciwko z morską markizą w pasy, fioletowoszary asfalt.
# Kadr wzorcowy: fasady stoją na linii UM_BAZA (za chodnikiem), między nimi ulica ucieka do punktu zbiegu UM_VP.
UM_CEGLA = (164, 92, 68)
UM_TYNK = (234, 218, 186)
UM_MORSKI = (46, 124, 118)
UM_ASFALT = (98, 90, 104)
UM_CHODNIK = (208, 192, 168)
UM_VP = (640, 440)  # punkt zbiegu ulicy w głąb (horyzont na wysokości oczu lalek)
UM_SLONCE = (640, 402, 36)  # nisko słońce na końcu ulicy: x, y, promień
UM_BAZA = 640  # linia, na której fasady stoją na chodniku
UM_L = (-560, 470)  # fasada salonu meblowego: x od–do
UM_L_DACH = 170  # górna krawędź muru salonu (nad nią gzyms i tablica na dachu)
UM_DRZWI_L = (276, 310, 456, 640)  # otwór drzwi salonu (wycięty; skrzydło na zawiasie z prawej)
UM_OKNA_L = ((-520, 300, -90, 590), (-50, 300, 226, 590))
UM_SZYLD_L = (366, 184)  # punkt zawieszenia szyldu „SINCE 1937” pod gzymsem (środek między łańcuszkami)
UM_P = (810, 1760)  # fasada sklepu naprzeciwko
UM_P_DACH = 236  # górna krawędź attyki (sklep niższy od salonu: nad nim wyrasta szyld)
UM_DRZWI_P = (986, 356, 1126, 640)
UM_OKNA_P = ((836, 366, 960, 600), (1150, 366, 1420, 600), (1446, 366, 1700, 600))
UM_MARKIZA = (826, 286, 1704, 334)  # markiza w pasy: x od–do, y góry i dołu (falbana pod spodem)
UM_ROG = ((470, 170), (810, 236))  # narożniki fasad przy ulicy: x, góra muru
UM_GLEBIA = 0.8  # jaka część drogi do punktu zbiegu widać ściany boczne ulicy


def um_pas(y):
    """Ulica w głąb na wysokości y (na ziemi): (x lewego krawężnika, x prawego krawężnika, szerokość pasa ruchu)."""
    f = max(0.0, (y - UM_VP[1]) / (720 - UM_VP[1]))
    return UM_VP[0] - 120 * f, UM_VP[0] + 120 * f, 120 * f


@lru_cache(None)
def um_niebo():
    """Niebo złotej godziny (2600 × 980, od y −300 do 680 sceny): u góry brzoskwinia, przy horyzoncie jasne złoto, smugi chmur
    i nisko słońce nad końcem ulicy (jedyne ciało niebieskie)."""
    w, h = 2600, 980
    a = np.zeros((h, w, 4), np.uint8)
    k = np.clip(np.linspace(0, 1.4, h), 0, 1)[:, None]
    for i, (c0, c1) in enumerate(zip((214, 128, 112), (252, 222, 166))):
        a[..., i] = (c0 + (c1 - c0) * k ** 0.9).astype(np.uint8)
    a[..., 3] = 255
    im = Image.fromarray(a, "RGBA")
    r = random.Random(1990)
    sx, sy, sr = UM_SLONCE[0] + w / 2 - 640, UM_SLONCE[1] + 300, UM_SLONCE[2]
    warstwy = [[("e", (x, y, 170, 10), (244, 170, 146, 170)), ("e", (x - 10, y + 5, 100, 7), (255, 214, 170, 150))]
               for x, y in ((r.uniform(0, w), r.uniform(80, 560)) for _ in range(12))]  # smugi chmur, podświetlone od dołu
    warstwy += [[("e", (sx, sy, sr * 3.2, sr * 3.2), (255, 236, 190, 45))], [("e", (sx, sy, sr * 2, sr * 2), (255, 238, 194, 70))],
                [("e", (sx, sy, sr, sr), (255, 242, 200, 255))]]
    for wars in warstwy:  # każda warstwa nakładana z przezroczystością (ImageDraw na RGBA podmienia piksele zamiast mieszać)
        lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for _, (x, y, rx, ry), c in wars:
            d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=c)
        im = Image.alpha_composite(im, lay)
    return Sprite(im, "um-niebo", rim=0, clean=False, pad=0, crop=False)


UM_ULICA_X0, UM_ULICA_Y0 = 440, 150


@lru_cache(None)
def um_ulica():
    """Ulica w głąb (400 × 600 od (440, 150) sceny): na końcu sylwetki dalekich domów w mgiełce, ściany boczne obu sklepów
    uciekające do punktu zbiegu (rzędy okien), chodniki, fioletowoszary asfalt z żółtą przerywaną linią, przed rampą zebra."""
    w, h = 400, 600
    U = lambda x: x - UM_ULICA_X0  # noqa: E731
    V = lambda y: y - UM_ULICA_Y0  # noqa: E731
    vx, vy = UM_VP
    g = UM_GLEBIA
    (lx, lt), (px, pt) = UM_ROG
    lfx, pfx = lx + (vx - lx) * g, px + (vx - px) * g
    ltf, ptf = lt + (vy - lt) * g, pt + (vy - pt) * g
    bf = UM_BAZA + (vy - UM_BAZA) * g
    parts = []
    r = random.Random(1992)
    x = U(lfx - 10)
    while x < U(pfx + 10):  # daleka zabudowa na końcu ulicy
        bw = r.uniform(8, 18)
        parts.append((rect(x, V(vy - r.uniform(14, 46)), x + bw, V(bf)), (190, 132, 130), dict(edge=1)))
        x += bw + r.uniform(0, 3)
    parts += [(poly([(U(lx), V(UM_BAZA)), (U(lfx), V(bf)), (U(pfx), V(bf)), (U(px), V(UM_BAZA)), (U(px), V(720)), (U(lx), V(720))]), _shade(UM_CHODNIK, 0.8), dict(edge=0)),
              (poly([(U(lx - 16), V(lt)), (U(lx - 16), V(UM_BAZA)), (U(lfx), V(bf)), (U(lfx), V(ltf))]), _shade(UM_CEGLA, 0.72), dict(edge=1, shade=0.1)),
              (poly([(U(px + 16), V(pt)), (U(px + 16), V(UM_BAZA)), (U(pfx), V(bf)), (U(pfx), V(ptf))]), _shade(UM_TYNK, 0.74), dict(edge=1, shade=0.1))]
    a0, b0, _ = um_pas(720)
    a1, b1, _ = um_pas(bf)
    parts += [(poly([(U(a0), V(720)), (U(b0), V(720)), (U(b1), V(bf)), (U(a1), V(bf))]), UM_ASFALT, dict(edge=1, shade=0.06))]

    def detale(d_, im):
        d = ImageDraw.Draw(im)
        for i in range(1, 9):  # okna na ścianach bocznych: pionowe paski zbiegające się do punktu zbiegu
            f = (i / 9) ** 1.25 * g
            for xc, top, c in ((lx, lt, (250, 206, 140)), (px, pt, (236, 214, 166))):
                xx = xc + (vx - xc) * f
                y0 = top + (vy - top) * f + 70 * (1 - f / g * 0.7)
                y1 = UM_BAZA + (vy - UM_BAZA) * f - 60 * (1 - f / g * 0.7)
                ww = 7 * (1 - f / g * 0.75)
                if y1 > y0:
                    d.rectangle([U(xx) - ww, V(y0), U(xx) + ww, V(y1)], fill=c + (255,))
        for i in range(10):  # przerywana linia środkowa
            f0, f1 = (i / 10) ** 1.7, ((i + 0.45) / 10) ** 1.7
            y0, y1 = 720 - (720 - bf) * f0, 720 - (720 - bf) * f1
            d.line([(U(vx), V(y0)), (U(vx), V(y1))], fill=(236, 196, 70, 255), width=max(1, int(7 * (1 - f0))))
        for j in range(7):  # zebra: pasy wzdłuż ulicy, od krawężnika do krawężnika
            for yy0, yy1 in ((646, 700),):
                xa, xb, _ = um_pas(yy0)
                xc, xd, _ = um_pas(yy1)
                u0, u1 = (j + 0.2) / 7, (j + 0.7) / 7
                d.polygon([(U(xa + (xb - xa) * u0), V(yy0)), (U(xa + (xb - xa) * u1), V(yy0)), (U(xc + (xd - xc) * u1), V(yy1)),
                           (U(xc + (xd - xc) * u0), V(yy1))], fill=(240, 234, 222, 255))
    return Sprite(stack_d(w, h, parts, seed=1993, detale=detale), "um-ulica", rim=0, clean=False, pad=0, crop=False)


UM_L_Y0 = 40


@lru_cache(None)
def um_fasada_l():
    """Salon meblowy (1030 × 720 od (−560, 40) sceny): czerwona cegła, kremowy gzyms, na dachu czerwona tablica
    „FURNITURE MART”, dwie szerokie witryny z kanapami i metkami za szybą, otwór drzwi (wycięty), chodnik."""
    X0, Y0 = UM_L[0], UM_L_Y0
    w, h = UM_L[1] - X0, 760 - Y0
    U = lambda x: x - X0  # noqa: E731
    V = lambda y: y - Y0  # noqa: E731
    parts = [(rect(0, V(UM_L_DACH), w, V(UM_BAZA)), UM_CEGLA, dict(edge=2, shade=0.1)),
             (rect(U(-210), V(14 + Y0), U(420), V(UM_L_DACH - 14)), (246, 238, 220), dict(edge=2)),
             (rect(U(-200), V(22 + Y0), U(410), V(UM_L_DACH - 22)), (178, 40, 44), dict(edge=1)),
             _tekst("FURNITURE MART", 58, (U(105), V((Y0 + UM_L_DACH) / 2 + 2)), (250, 244, 228)),
             (rect(U(-160), V(UM_L_DACH - 14), U(-148), V(UM_L_DACH)), (70, 60, 56)), (rect(U(360), V(UM_L_DACH - 14), U(372), V(UM_L_DACH)), (70, 60, 56)),
             (rect(0, V(UM_L_DACH - 14), w, V(UM_L_DACH + 12)), (232, 214, 180), dict(edge=2)),
             (rect(0, V(UM_BAZA), w, h), UM_CHODNIK, dict(edge=1, shade=0.08)), (rect(0, V(UM_BAZA), w, V(UM_BAZA + 6)), _shade(UM_CHODNIK, 0.8))]
    for x0, y0, x1, y1 in UM_OKNA_L:
        parts += [(rect(U(x0) - 10, V(y0) - 10, U(x1) + 10, V(y1) + 10), (232, 214, 180), dict(edge=2)),
                  (rect(U(x0), V(y0), U(x1), V(y1)), (84, 70, 72), dict(edge=1))]
        for i, xs in enumerate(range(x0 + 16, x1 - 110, 140)):  # kanapy za szybą z metkami
            c = FM_KANAPY[(i + x0 // 7) % len(FM_KANAPY)]
            parts += [(rect(U(xs), V(y1 - 100), U(xs + 120), V(y1 - 46)), c, dict(edge=1)), (rect(U(xs), V(y1 - 132), U(xs + 120), V(y1 - 96)), _shade(c, 0.86), dict(edge=1)),
                      (rect(U(xs + 46), V(y1 - 166), U(xs + 78), V(y1 - 146)), (250, 246, 230), dict(edge=1))]
    d0, e0, d1, e1 = UM_DRZWI_L
    parts += [(rect(U(d0) - 14, V(e0) - 16, U(d1) + 14, V(e1)), (232, 214, 180), dict(edge=2))]

    def detale(d_, im):
        d = ImageDraw.Draw(im)
        for y in range(V(UM_L_DACH + 24), V(UM_BAZA), 14):  # spoiny cegieł
            d.line([(0, y), (w, y)], fill=_shade(UM_CEGLA, 0.8) + (110,), width=1)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        for x0, y0, x1, y1 in UM_OKNA_L:  # odblask zachodu na szybach (warstwa mieszana, nie podmiana pikseli)
            dl.polygon([(U(x0) + 60, V(y0)), (U(x0) + 120, V(y0)), (U(x0) + 50, V(y1)), (U(x0) - 10, V(y1))], fill=(255, 220, 160, 60))
        im.alpha_composite(lay)
    im = stack_d(w, h, parts, seed=1994, detale=detale)
    a = np.asarray(im.getchannel("A")).copy()
    a[V(e0):V(e1), U(d0):U(d1)] = 0
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "um-fasada-l", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def um_drzwi_l():
    """Skrzydło drzwi salonu (180 × 330, zawias z prawej): mosiężna rama, duża szyba (półprzezroczysta — przez nią widać
    wnętrze i ludzi), poprzeczka-klamka."""
    w, h = UM_DRZWI_L[2] - UM_DRZWI_L[0], UM_DRZWI_L[3] - UM_DRZWI_L[1]
    im = stack(w, h, [(rect(0, 0, w, h), MOSIADZ, dict(edge=2)), (rect(16, h * 0.53 - 5, w - 16, h * 0.53 + 5), _shade(MOSIADZ, 0.78), dict(edge=1))], seed=1995)
    a = np.asarray(im).copy()
    a[14:h - 16, 14:w - 14] = (150, 170, 176, 96)  # szyba
    a[int(h * 0.53) - 5:int(h * 0.53) + 5, 16:w - 16] = np.asarray(im)[int(h * 0.53) - 5:int(h * 0.53) + 5, 16:w - 16]
    im = Image.fromarray(a, "RGBA")
    ImageDraw.Draw(im).line([(30, h - 40), (w - 50, 30)], fill=(255, 240, 210, 120), width=8)
    return Sprite(im, "um-drzwi-l", rim=1, clean=False, pad=0, crop=False)


UM_P_Y0 = 150


@lru_cache(None)
def um_fasada_p():
    """Sklep naprzeciwko (950 × 610 od (810, 150) sceny): kremowy tynk, attyka, morska markiza w białe pasy nad witrynami
    i drzwiami, chodnik. Witryny ciemne (pusty lokal); światło w nich zapala scena."""
    X0, Y0 = UM_P[0], UM_P_Y0
    w, h = UM_P[1] - X0, 760 - Y0
    U = lambda x: x - X0  # noqa: E731
    V = lambda y: y - Y0  # noqa: E731
    parts = [(rect(0, V(UM_P_DACH), w, V(UM_BAZA)), UM_TYNK, dict(edge=2, shade=0.08)),
             (rect(0, V(UM_P_DACH - 12), w, V(UM_P_DACH + 12)), _shade(UM_TYNK, 0.84), dict(edge=2)),
             (rect(0, V(UM_BAZA), w, h), UM_CHODNIK, dict(edge=1, shade=0.08)), (rect(0, V(UM_BAZA), w, V(UM_BAZA + 6)), _shade(UM_CHODNIK, 0.8))]
    for x0, y0, x1, y1 in UM_OKNA_P:
        parts += [(rect(U(x0) - 9, V(y0) - 9, U(x1) + 9, V(y1) + 9), _shade(UM_TYNK, 0.8), dict(edge=2)),
                  (rect(U(x0), V(y0), U(x1), V(y1)), (70, 74, 84), dict(edge=1))]
    d0, e0, d1, e1 = UM_DRZWI_P
    parts += [(rect(U(d0) - 9, V(e0) - 9, U(d1) + 9, V(e1)), _shade(UM_TYNK, 0.8), dict(edge=2)),
              (rect(U(d0), V(e0), U(d1), V(e1)), UM_MORSKI, dict(edge=1)), (rect(U(d0) + 16, V(e0) + 16, U(d1) - 16, V(e0) + 150), (84, 96, 104), dict(edge=1)),
              (rect(U(d0) + 16, V(e0) + 200, U(d1) - 16, V(e1) - 24), _shade(UM_MORSKI, 0.84), dict(edge=1)), (ell(U(d1) - 18, V((e0 + e1) / 2 + 10), 7, 7), MOSIADZ)]
    mx0, my0, mx1, my1 = UM_MARKIZA
    n = int((mx1 - mx0) // 54)
    sz = (mx1 - mx0) / n
    for i in range(n):  # markiza w pasy
        x0 = U(mx0) + i * sz
        parts.append((poly([(x0, V(my0)), (x0 + sz, V(my0)), (x0 + sz + 4, V(my1)), (x0 + 4, V(my1))]), UM_MORSKI if i % 2 == 0 else (246, 242, 232), dict(edge=1)))
    for i in range(2 * n):  # falbana markizy
        x0 = U(mx0) + i * sz / 2
        parts.append((ell(x0 + sz / 4 + 4, V(my1), sz / 4, 9), UM_MORSKI if (i // 2) % 2 == 0 else (246, 242, 232), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=1996), "um-fasada-p", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def um_szyld_mrsb():
    """Szyld „MRS. B'S” (340 × 360): biała tablica z czerwonymi literami w czerwonej ramie z żarówkami, na dwóch stalowych
    słupkach (dół słupków — spód arkusza, chowa się za attyką)."""
    w, h = 340, 360
    parts = [(rect(62, 118, 76, h), (92, 96, 100), dict(edge=1)), (rect(264, 118, 278, h), (92, 96, 100), dict(edge=1)),
             (rect(0, 0, w, 126), (196, 40, 44), dict(edge=2)), (rect(12, 12, w - 12, 114), (250, 246, 236), dict(edge=1)),
             _tekst("MRS. B'S", 64, (w / 2, 64), (196, 40, 44))]
    im = stack(w, h, parts, seed=1997)
    d = ImageDraw.Draw(im)
    for x in range(14, w - 8, 22):
        for y in (6, 120):
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 238, 160, 255))
    return Sprite(im, "um-szyld-mrsb", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def um_szyld_1937():
    """Wiszący szyld salonu (150 × 90): kremowa tablica w ciemnej ramie, „SINCE 1937”, u góry dwa uszka na łańcuszki
    (w 24 i 126 px)."""
    w, h = 150, 90
    parts = [(rect(0, 10, w, h), (58, 44, 40), dict(edge=2)), (rect(8, 18, w - 8, h - 8), (244, 232, 206), dict(edge=1)),
             _tekst("SINCE", 18, (w / 2, 36), (178, 40, 44)), _tekst("1937", 28, (w / 2, 62), (58, 44, 40)),
             (ell(24, 8, 6, 6), (58, 44, 40)), (ell(w - 24, 8, 6, 6), (58, 44, 40))]
    return Sprite(stack(w, h, parts, seed=1998), "um-szyld-1937", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def um_kartka():
    """Kartka „FOR RENT” w pustej witrynie (120 × 70)."""
    w, h = 120, 70
    parts = [(rect(0, 0, w, h), (246, 240, 222), dict(kind="gladki", edge=1)), _tekst("FOR", 20, (w / 2, 22), (180, 40, 40)),
             _tekst("RENT", 26, (w / 2, 48), (180, 40, 40))]
    return Sprite(stack(w, h, parts, seed=2003), "um-kartka", rim=1, clean=False, pad=0, crop=False)


UM_AUTA = ((150, 40, 44), (226, 222, 210), (60, 84, 120), (120, 124, 120))


@lru_cache(None)
def um_auto(v=0, przod=False):
    """Auto z końca lat 80. od tyłu albo od przodu (120 × 86): kanciaste nadwozie, szyba, światła (tył — czerwone,
    przód — żółte reflektory i chromowany grill), tablica, opony."""
    c = UM_AUTA[v % 4]
    w, h = 120, 86
    parts = [(rect(6, 74, 28, 86), (30, 28, 30)), (rect(92, 74, 114, 86), (30, 28, 30)),
             (poly([(22, 8), (98, 8), (106, 34), (14, 34)]), _shade(c, 0.86), dict(edge=2)), (poly([(28, 12), (92, 12), (98, 32), (22, 32)]), (70, 80, 96), dict(edge=1)),
             (rect(2, 32, 118, 76), c, dict(edge=2, shade=0.1)), (rect(2, 66, 118, 76), (60, 60, 64), dict(edge=1))]
    if przod:
        parts += [(rect(8, 42, 30, 56), (255, 236, 160), dict(edge=1)), (rect(90, 42, 112, 56), (255, 236, 160), dict(edge=1)),
                  (rect(36, 42, 84, 58), (196, 196, 200), dict(edge=1)), (rect(48, 60, 72, 68), (240, 236, 220), dict(edge=1))]
    else:
        parts += [(rect(6, 42, 30, 54), (220, 50, 40), dict(edge=1)), (rect(90, 42, 114, 54), (220, 50, 40), dict(edge=1)),
                  (rect(46, 50, 74, 62), (240, 236, 220), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=1999 + v + 10 * przod), f"um-auto-{v}-{int(przod)}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def czek_b():
    """Czek (90 × 40): jasnozielony papier, linie, kwota w ramce, podpis."""
    w, h = 90, 40
    im = stack(w, h, [(rect(0, 0, w, h), (214, 232, 206), dict(kind="gladki", edge=1)), (rect(56, 8, 84, 18), (246, 250, 240), dict(edge=1))], seed=2001)
    d = ImageDraw.Draw(im)
    for y in (14, 24):
        d.line([(6, y), (50, y)], fill=(90, 110, 90, 255), width=1)
    d.line([(40, 33), (50, 28), (58, 34), (70, 28), (84, 32)], fill=(40, 50, 110, 255), width=2)
    return Sprite(im, "czek-b", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def ksiazeczka_czekowa():
    """Książeczka czekowa (96 × 50), otwarta: ciemnozielona okładka, na niej blok jasnozielonych czeków."""
    w, h = 96, 50
    parts = [(rect(0, 4, w, h), (34, 66, 50), dict(edge=2)), (rect(6, 0, w - 6, h - 8), (214, 232, 206), dict(kind="gladki", edge=1)),
             (rect(10, 30, w - 10, 33), (120, 140, 120))]
    return Sprite(stack(w, h, parts, seed=2002), "ksiazeczka-czekowa", rim=1, clean=False, pad=0, crop=False)


LALKI.update({
    # wnukowie pani B, 1989: starszy w granatowym garniturze z wąsem, młodszy w szarym, w okularach
    "wb_wnuk89a": dict(fryzura="krotkie", wlosy=(70, 52, 40), wasy=True, stroj="garnitur", gora=(46, 56, 96), dol=(46, 56, 96),
                       koszula=(236, 236, 230), krawat=(170, 40, 48), krawat_szeroki=(170, 40, 48), buty=(36, 30, 28), szer=1.02, ziarno="wnuk89a"),
    "wb_wnuk89b": dict(fryzura="zaczesane", wlosy=(120, 86, 54), okulary=True, stroj="garnitur", gora=(130, 130, 136), dol=(130, 130, 136),
                       koszula=(226, 232, 244), krawat=(46, 96, 70), krawat_szeroki=(46, 96, 70), buty=(50, 36, 28), szer=0.98, ziarno="wnuk89b"),
})


# ---------- akt IV: drzwi GEICO latem 1996 (geico96) ----------
FLAGA = (150, 96)
FLAGA_FAZY = 8


@lru_cache(None)
def flaga_wb(v=0, faza=0):
    """Flaga na wietrze (150 × 96, drzewce z lewej): v 0 — pasy czerwono-białe i granatowy kanton z białymi kropkami,
    v 1 — granatowa z białą gwiazdą. Faza 0..FLAGA_FAZY−1 — klatka falowania (fala biegnie od drzewca, amplituda rośnie ku
    swobodnemu końcowi; jaśniejsze i ciemniejsze pasy fałd)."""
    w, h = FLAGA
    m = 14  # zapas na falę
    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    if v == 0:
        for i in range(13):
            d.rectangle([0, i * h / 13, w, (i + 1) * h / 13], fill=(188, 40, 48, 255) if i % 2 == 0 else (246, 242, 234, 255))
        d.rectangle([0, 0, w * 0.42, h * 7 / 13], fill=(40, 52, 108, 255))
        for r_ in range(4):
            for c_ in range(5):
                d.ellipse([8 + c_ * 11 - 2, 7 + r_ * 11 - 2, 8 + c_ * 11 + 2, 7 + r_ * 11 + 2], fill=(246, 242, 234, 255))
    else:
        d.rectangle([0, 0, w, h], fill=(40, 60, 120, 255))
        cx, cy, R = w * 0.5, h * 0.5, 26
        pts = [(cx + (R if k % 2 == 0 else R * 0.42) * math.sin(math.pi * k / 5), cy - (R if k % 2 == 0 else R * 0.42) * math.cos(math.pi * k / 5)) for k in range(10)]
        d.polygon(pts, fill=(246, 242, 234, 255))
    a = np.asarray(base).astype(np.float32)
    out = np.zeros((h + 2 * m, w, 4), np.float32)
    ph = 2 * math.pi * faza / FLAGA_FAZY
    for x in range(w):
        f = x / w
        dy = 9 * f * math.sin(2 * math.pi * f * 1.3 - ph)
        sh = 1 + 0.16 * math.cos(2 * math.pi * f * 1.3 - ph)
        y0 = int(round(m + dy))
        col = a[:, x].copy()
        col[:, :3] = np.clip(col[:, :3] * sh, 0, 255)
        out[y0:y0 + h, x] = col
    im = Image.fromarray(out.astype(np.uint8), "RGBA")
    return Sprite(im, f"flaga-{v}-{faza}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def drzewce():
    """Drzewce flagi (8 × 200) z mosiężną gałką."""
    im = stack(12, 212, [(rect(2, 10, 10, 212), (176, 140, 70), dict(edge=1)), (ell(6, 7, 6, 6), MOSIADZ)], seed=2010)
    return Sprite(im, "drzewce", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def dywan_pas():
    """Rozwinięty czerwony dywan (600 × 26): czerwień ze złotymi brzegami, lekki meszek."""
    w, h = 600, 26
    parts = [(rect(0, 0, w, h), (172, 30, 40), dict(edge=1, shade=0.08)), (rect(0, 2, w, 5), (214, 170, 80)), (rect(0, h - 5, w, h - 2), (214, 170, 80))]
    return Sprite(stack(w, h, parts, seed=2011), "dywan-pas", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def dywan_rolka():
    """Zwinięty dywan od czoła (80 × 80): czerwona spirala ze złotym brzegiem."""
    w = 80
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([2, 2, w - 2, w - 2], fill=(162, 28, 38, 255), outline=(214, 170, 80, 255), width=3)
    pts = [(w / 2 + (4 + 34 * k / 120) * math.cos(k * 0.42), w / 2 + (4 + 34 * k / 120) * math.sin(k * 0.42)) for k in range(120)]
    d.line(pts, fill=(110, 16, 24, 255), width=2)
    return Sprite(im, "dywan-rolka", rim=1, clean=False, pad=0, crop=False)


LALKI.update({
    # GEICO 1996: ten sam woźny 45 lat później — siwe włosy i wąs, ten sam uniform i czapka
    "wb_wozny96": dict(LALKI["wb_wozny"], wlosy=(226, 224, 218), siwe=True, ziarno="wozny96"),
})


# ---------- akt IV: hala zgromadzenia akcjonariuszy, Omaha od 1996 (oracle, tysiace; pusta: krzeslo, architekt) ----------
# Paleta (inna niż granatowy półmrok ringu z listu): jasna, odświętna hala w miodowym świetle — trybuny w kolorze miodu
# i musztardy pod ciemnoczekoladowym sufitem z rampą lamp, tłum w pełnym świetle i żywych barwach; scena ze śliwkową
# kotarą ze złotą frędzlą, stół z białym obrusem, czarne skórzane fotele, mosiężny zegar na kotarze, czerwony chodnik.
HA_X0, HA_Y0 = -560, -260  # lewy górny róg tła hali w świecie (2600 × 1000)
HA_KOT_X0 = 700  # lewa krawędź kotary sceny (świat); kotara 1000 × 1000 od HA_Y0
HA_SUFIT = (52, 34, 30)
HA_TRYB = ((150, 104, 52), (214, 164, 82))  # stopnie trybun: górny (ciemniejszy) → dolny (jaśniejszy)
HA_SLIWKA = (108, 40, 76)
HA_ZLOTO = (214, 172, 84)
HA_TLUM_KOL = ((44, 70, 140), (190, 52, 52), (236, 228, 206), (60, 128, 84), (220, 170, 60), (120, 170, 210), (150, 60, 110),
               (70, 70, 78), (236, 120, 64))
HA_TWARZE = ((236, 196, 170), (214, 170, 140), (170, 120, 90), (120, 82, 60), (240, 206, 184))
HA_STOL = (460, 130)  # stół na scenie: szerokość, wysokość arkusza (blat y 12, obrus do ziemi) — niski: nad blatem tors siedzących
HA_FOTEL = (200, 400, 215)  # fotel: szerokość, wysokość arkusza, siedzisko (y) — oparcie kończy się za barkami siedzącego
HA_ZEGAR_R = 64


@lru_cache(None)
def ha_tlo():
    """Tło hali (2600 × 1000): ciemnoczekoladowy sufit z kratownicą i rampą lamp w ciepłych poświatach, pod nim pięć stopni
    trybun w kolorze miodu (coraz jaśniejsze ku dołowi), z lewej wielki ekran na łańcuchach, w dole ciemna posadzka
    (tłum to osobne wycinki przed tłem)."""
    w, h = 2600, 1000
    V = lambda y: y - HA_Y0  # noqa: E731
    U = lambda x: x - HA_X0  # noqa: E731
    parts = [(rect(0, 0, w, h), HA_SUFIT, dict(edge=0, shade=0.05, contrast=0.3))]
    for j, y in enumerate((300, 360, 420, 480, 540)):
        c = tuple(int(a + (b - a) * j / 4) for a, b in zip(*HA_TRYB))
        parts.append((rect(0, V(y), w, V(y) + 60), c, dict(edge=0, shade=0.05)))
        parts.append((rect(0, V(y), w, V(y) + 7), _shade(c, 0.7)))  # przednia krawędź stopnia
    parts.append((rect(0, V(600), w, h), (64, 46, 40), dict(edge=0, shade=0.06)))
    for x in (U(-300), U(240)):  # schody przejść między sektorami
        parts.append((rect(x, V(300), x + 36, V(600)), (120, 84, 46), dict(edge=1)))
    ex, ey = U(-40), V(90)  # ekran
    parts += [(rect(ex - 8, ey - 8, ex + 328, ey + 188), (30, 26, 28), dict(edge=2)), (rect(ex, ey, ex + 320, ey + 180), (120, 160, 196), dict(kind="gladki", shade=0.25)),
              (rect(ex + 90, ey + 112, ex + 230, ey + 140), (246, 244, 236)), (ell(ex + 130, ey + 92, 16, 20), (60, 50, 50)),
              (ell(ex + 192, ey + 92, 16, 20), (60, 50, 50))]

    def detale(d_, im):
        warstwa = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(warstwa)
        yk = V(10)
        d.rectangle([0, yk, w, yk + 10], fill=(96, 76, 54, 255))
        d.rectangle([0, yk + 40, w, yk + 50], fill=(96, 76, 54, 255))
        for x in range(0, w, 40):
            d.line([(x, yk + 10), (x + 40, yk + 40)], fill=(96, 76, 54, 255), width=3)
        for x in range(60, w, 150):
            d.rectangle([x - 14, yk + 50, x + 14, yk + 74], fill=(50, 40, 34, 255))
            d.ellipse([x - 10, yk + 66, x + 10, yk + 80], fill=(255, 240, 200, 255))
        for x in (ex + 60, ex + 260):  # łańcuchy ekranu
            d.line([(x, yk + 50), (x, ey - 8)], fill=(70, 60, 50, 255), width=3)
        im.alpha_composite(warstwa)
        blask = Image.new("L", im.size, 0)
        for x in range(60, w, 150):
            ImageDraw.Draw(blask).ellipse([x - 70, yk + 40, x + 70, yk + 200], fill=110)
        blask = blask.filter(ImageFilter.GaussianBlur(30))
        kol = Image.new("RGBA", im.size, (255, 226, 160, 0))
        kol.putalpha(blask)
        im.alpha_composite(kol)
    return Sprite(stack_d(w, h, parts, seed=2101, detale=detale), "ha-tlo", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def ha_tlum(rzad, seg, duzy=False):
    """Odcinek rzędu widzów (320 × 110): siedem siedzących postaci w pełnym świetle, w żywych barwach, głowy zwrócone
    w prawo ku scenie (nos z prawej); część z aparatem przy oku. duzy — bliski rząd (ten sam rysunek, inne ziarno)."""
    w, h = 320, 110
    r = random.Random(2110 + 37 * rzad + seg + (500 if duzy else 0))
    parts = []
    for i in range(7):
        x = 24 + i * 45 + r.uniform(-5, 5)
        y = 46 + r.uniform(-5, 5)
        c = r.choice(HA_TLUM_KOL)
        tw = r.choice(HA_TWARZE)
        parts += [(poly([(x - 22, h), (x - 20, y + 26), (x - 8, y + 18), (x + 8, y + 18), (x + 20, y + 26), (x + 22, h)]), c, dict(edge=1)),
                  (ell(x, y, 13, 15), tw, dict(kind="gladki", contrast=0.5)), (poly([(x + 11, y - 2), (x + 17, y + 3), (x + 11, y + 6)]), tw)]
        wl = r.choice(((40, 30, 26), (100, 70, 44), (196, 190, 180), (30, 26, 24), (170, 120, 60), (230, 226, 216)))
        if r.random() < 0.18:  # czapka z daszkiem
            cz = r.choice(((190, 40, 40), (40, 60, 120), (240, 236, 226)))
            parts += [(poly([(x - 14, y - 2), (x - 12, y - 13), (x, y - 18), (x + 12, y - 13), (x + 14, y - 4)]), cz),
                      (rect(x + 6, y - 6, x + 24, y - 2), cz)]
        else:
            parts.append((poly([(x - 14, y + 2), (x - 13, y - 12), (x, y - 17), (x + 12, y - 12), (x + 10, y - 4), (x - 2, y - 8)]), wl))
        if r.random() < 0.22:  # aparat przy oku
            parts += [(rect(x + 8, y - 6, x + 26, y + 6), (36, 34, 36)), (rect(x + 10, y + 6, x + 16, y + 24), c)]
    return Sprite(stack(w, h, parts, seed=2111 + rzad * 7 + seg), f"ha-tlum-{rzad}-{seg}-{int(duzy)}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def ha_kotara(ciemna=False):
    """Kotara sceny (1000 × 1000, lewy górny róg w HA_KOT_X0, HA_Y0): śliwkowe fałdy, u góry lambrekin ze złotą frędzlą
    (na y 30–110 świata), z lewej ciemny drewniany pilaster obramienia sceny. ciemna — ta sama kotara w półmroku pustej
    sali (2023)."""
    w, h = 1000, 1000
    V = lambda y: y - HA_Y0  # noqa: E731
    k = _shade(HA_SLIWKA, 0.55) if ciemna else HA_SLIWKA
    parts = [(rect(0, 0, w, h), k, dict(edge=0, shade=0.08))]
    for x in range(40, w, 70):  # fałdy
        parts += [(rect(x, 0, x + 22, h), _shade(k, 0.78)), (rect(x + 22, 0, x + 30, h), _shade(k, 1.14))]
    parts += [(rect(0, 0, w, V(110)), _shade(k, 0.9), dict(edge=2)),
              (poly([(0, V(110))] + [(w * u / 40, V(110) + 26 * abs(math.sin(math.pi * u / 4))) for u in range(41)] + [(w, V(110))]),
               _shade(k, 0.9), dict(edge=1)),
              (rect(0, V(96), w, V(104)), HA_ZLOTO)]
    for x in range(6, w, 12):  # frędzla
        parts.append((rect(x, V(110), x + 5, V(110) + 16 + 26 * abs(math.sin(math.pi * x / w * 10))), HA_ZLOTO))
    parts += [(rect(0, 0, 34, h), (70, 46, 34), dict(edge=2)), (rect(34, 0, 40, h), HA_ZLOTO)]
    return Sprite(stack(w, h, parts, seed=2120 + int(ciemna)), f"ha-kotara-{int(ciemna)}", rim=0, clean=False, pad=0, crop=False)


@lru_cache(None)
def ha_stol():
    """Stół na scenie z boku (460 × 172): biały obrus do ziemi z fałdami i złotą lamówką u dołu, blat na y 12."""
    w, h = HA_STOL
    b = 12
    biel = (246, 244, 236)
    parts = [(ell(w / 2, b, w / 2 - 4, 12), _shade(biel, 0.92), dict(kind="gladki", edge=1)),
             (rect(4, b, w - 4, h), biel, dict(kind="gladki", edge=2, shade=0.08)), (rect(4, h - 12, w - 4, h - 4), HA_ZLOTO)]
    for x in (0.1, 0.24, 0.38, 0.52, 0.66, 0.8, 0.92):
        xx = w * x
        parts.append((poly([(xx - 3, b + 16), (xx + 3, b + 16), (xx + 8, h - 12), (xx - 6, h - 12)]), _shade(biel, 0.86)))
    return Sprite(stack(w, h, parts, seed=2121), "ha-stol", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def ha_fotel():
    """Fotel z wysokim oparciem z przodu (200 × 400): koniakowa skóra z pikowaniem (odcina się od śliwkowej kotary
    i od włosów siedzących), zaokrąglone oparcie, siedzisko na y 215, chromowana kolumna i krzyżak na kółkach."""
    w, h, s = HA_FOTEL
    skora = (132, 78, 46)
    chrom = (176, 180, 188)
    parts = [(poly([(30, s + 10), (26, 60), (50, 14), (100, 4), (150, 14), (174, 60), (170, s + 10)]), skora, dict(edge=2, shade=0.14)),
             (rect(14, s - 14, 186, s + 26), _shade(skora, 1.2), dict(edge=2)), (rect(92, s + 26, 108, h - 40), chrom, dict(edge=1, kind="gladki")),
             (poly([(20, h - 14), (96, h - 46), (104, h - 46), (180, h - 14), (180, h - 6), (20, h - 6)]), chrom, dict(edge=1, kind="gladki"))]
    for x in (26, 174):
        parts.append((ell(x, h - 8, 9, 8), (30, 28, 30)))
    for yy in range(60, s - 20, 48):  # pikowanie
        for xx in (70, 100, 130):
            parts.append((ell(xx, yy, 3, 3), _shade(skora, 0.6)))
    return Sprite(stack(w, h, parts, seed=2122), "ha-fotel", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def ha_mikrofon():
    """Mikrofon na stole (40 × 110): okrągła podstawka, giętka szyjka, czarna główka."""
    w, h = 40, 110
    parts = [(ell(20, h - 6, 18, 6), (40, 38, 40), dict(edge=1)), (_band((20, h - 8), (24, 20), 4), (60, 58, 62)),
             (ell(26, 14, 9, 13), (30, 28, 30), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=2123), "ha-mikrofon", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def ha_zegar():
    """Tarcza zegara nad sceną (140 × 140): mosiężny pierścień, biała tarcza, 12 kresek (wskazówki rysuje scena)."""
    w = 140
    parts = [(ell(70, 70, 68, 68), MOSIADZ, dict(edge=2)), (ell(70, 70, 58, 58), (250, 248, 240), dict(kind="gladki"))]
    for k in range(12):
        a = math.pi * k / 6
        r0 = 44 if k % 3 else 38
        parts.append((_band((70 + r0 * math.sin(a), 70 - r0 * math.cos(a)), (70 + 54 * math.sin(a), 70 - 54 * math.cos(a)), 4 if k % 3 == 0 else 2),
                      (40, 36, 34)))
    parts.append((ell(70, 70, 5, 5), (40, 36, 34)))
    return Sprite(stack(w, w, parts, seed=2124), "ha-zegar", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def szyld_oracle():
    """Tabliczka „ORACLE OF OMAHA” (520 × 100) zjeżdżająca nad scenę: kremowa karta w granatowej ramce, granatowe litery."""
    w, h = 520, 100
    parts = [(rect(2, 2, w - 2, h - 2), (40, 52, 96), dict(kind="gladki", edge=3)), (rect(10, 10, w - 10, h - 10), (246, 238, 214), dict(kind="gladki")),
             (glyphs("ORACLE OF OMAHA", 38, FONT_PL, PL_IDX, (w / 2, h / 2 + 2), "mm"), (40, 52, 96), dict(kind="gladki", rough=0.4))]
    return Sprite(stack(w, h, parts, seed=2125), "szyld-oracle", rim=2, clean=False)


@lru_cache(None)
def tabliczka_nic():
    """Tabliczka Mungera „NOTHING TO ADD.” (190 × 200): ta sama karta co „NO.” (czarna ramka, drewniany trzonek), napis
    w dwóch wierszach."""
    w, h = 190, 200
    parts = [(rect(w / 2 - 7, 106, w / 2 + 7, h), (150, 112, 74), dict(edge=2)), (rect(2, 2, w - 2, 114), (36, 32, 30), dict(kind="gladki", edge=2)),
             (rect(9, 9, w - 9, 107), (248, 246, 240), dict(kind="gladki")),
             (glyphs("NOTHING", 29, FONT_PL, PL_IDX, (w / 2, 38), "mm"), (30, 26, 24)), (glyphs("TO ADD.", 29, FONT_PL, PL_IDX, (w / 2, 78), "mm"), (30, 26, 24))]
    return Sprite(stack(w, h, parts, seed=2126), "tabliczka-nic", rim=2, clean=False, pad=0, crop=False)


TABL_NIC_CHWYT = (0.5, 180 / 200)

LALKI.update({
    # Charlie Munger od 1996 (72+): łysy, biały wianuszek włosów, te same grube okulary i brązowy garnitur
    "wb_munger96": dict(LALKI["wb_munger"], fryzura="lysy", wlosy=(226, 222, 214), skronie=(226, 222, 214), siwe=True, brwi=(214, 208, 200),
                        ziarno="munger96"),
})


# ---------- akt IV: gabinet zimą 2006 (rozdaje_b, jeden_procent) ----------
AKCJE_KREM = (242, 236, 214)
AKCJE_ZIELEN = (84, 128, 96)


@lru_cache(None)
def stos_akcji_wys(n=18, v=0):
    """Równy stos akcji od frontu (130 × 8n+14): kremowe arkusze z zieloną ramką na brzegach, lekko przesunięte, w połowie
    przewiązane czerwoną banderolą z pieczęcią."""
    w, h = 130, 8 * n + 14
    r = random.Random(2140 + 31 * v + n)
    parts = []
    for i in range(n):
        y = h - 8 * (i + 1) - 2
        dx = r.uniform(-4, 4)
        parts += [(rect(8 + dx, y, w - 8 + dx, y + 8), AKCJE_KREM, dict(edge=1)), (rect(8 + dx, y + 5, w - 8 + dx, y + 7), AKCJE_ZIELEN)]
    yb = h * 0.5
    parts += [(rect(54, 4, 76, h - 2), (190, 44, 44), dict(edge=1)), (ell(65, yb, 13, 13), (214, 172, 84), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=2141 + v + n), f"stos-akcji-{n}-{v}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def wozek_akcji():
    """Płaski wózek biurowy (190 × 120): orzechowa platforma na czterech kółkach, z tyłu (z prawej) pałąk do pchania."""
    w, h = 190, 120
    parts = [(_band((168, 92), (180, 8), 7), (150, 152, 160)), (_band((180, 8), (150, 8), 6), (150, 152, 160)),
             (rect(4, 84, 180, 100), (110, 76, 50), dict(edge=2)), (rect(4, 84, 180, 88), (140, 100, 66))]
    for x in (24, 66, 120, 162):
        parts.append((ell(x, 108, 10, 10), (40, 38, 40), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=2142), "wozek-akcji", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def list_2006():
    """List z przyrzeczeniem (220 × 290): kremowy papier, u góry „PLEDGE”, maszynopis w szarych wierszach, „Sincerely,”
    i miejsce na podpis (podpis rysuje scena)."""
    w, h = 220, 290
    parts = [(rect(2, 2, w - 2, h - 2), (248, 244, 232), dict(kind="gladki", edge=2)),
             (glyphs("PLEDGE", 26, FONT_MASZ, 0, (w / 2, 34), "mm"), (40, 40, 44), dict(kind="gladki", rough=0.3))]
    for i in range(9):
        parts.append((rect(24, 66 + i * 16, w - 24 - (40 if i == 8 else 0), 70 + i * 16), (130, 130, 136)))
    parts.append((glyphs("Sincerely,", 14, FONT_MASZ, 0, (26, 226), "lm"), (60, 60, 66), dict(kind="gladki")))
    return Sprite(stack(w, h, parts, seed=2143), "list-2006", rim=2, clean=False, pad=0, crop=False)


LIST06_PODPIS = (30, 262, 190, 262)  # linia podpisu na arkuszu listu (od, do)


@lru_cache(None)
def pioro_wieczne():
    """Wieczne pióro (16 × 120): czarna obsadka, złoty klips i obrączka, złota stalówka u dołu."""
    w, h = 16, 120
    parts = [(rect(3, 4, 13, 92), (24, 22, 26), dict(edge=1, kind="gladki")), (ell(8, 6, 5, 4), (24, 22, 26)),
             (rect(12, 10, 15, 44), (214, 176, 90)), (rect(3, 70, 13, 76), (214, 176, 90)),
             (poly([(4, 92), (12, 92), (9, 118), (7, 118)]), (220, 186, 100), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=2144), "pioro-wieczne", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def ramka_rodzina():
    """Ramka ze zdjęciem rodziny na biurku (200 × 170): złocona ramka, na zdjęciu pięcioro uśmiechniętych — Warren
    w okularach, żona i troje dzieci — na błękitnym tle; z tyłu podpórka."""
    w, h = 200, 170
    parts = [(rect(0, 0, w, h - 10), (196, 156, 84), dict(edge=2)), (rect(12, 12, w - 12, h - 22), (170, 204, 226), dict(kind="gladki")),
             (rect(w / 2 - 30, h - 12, w / 2 + 30, h), (120, 84, 52), dict(edge=1))]
    osoby = ((46, 70, 1.0, (90, 96, 110), (186, 160, 140), True), (86, 74, 0.95, (190, 70, 90), (120, 80, 50), False),
             (122, 92, 0.75, (70, 120, 180), (150, 110, 70), False), (150, 96, 0.7, (220, 180, 70), (120, 80, 50), False),
             (174, 100, 0.65, (90, 150, 100), (80, 60, 40), False))
    for x, y, k, ub, wl, okul in osoby:
        parts += [(ell(x, y + 50 * k, 22 * k, 30 * k), ub), (ell(x, y, 15 * k, 17 * k), (236, 200, 172), dict(kind="gladki")),
                  (poly([(x - 15 * k, y - 2 * k), (x - 12 * k, y - 14 * k), (x, y - 19 * k), (x + 12 * k, y - 14 * k), (x + 15 * k, y - 2 * k),
                         (x, y - 9 * k)]), wl)]

    def detale(d_, im):
        d = ImageDraw.Draw(im)
        for x, y, k, ub, wl, okul in osoby:
            d.arc([x - 8 * k, y - 2 * k, x + 8 * k, y + 10 * k], 20, 160, fill=(60, 30, 30, 255), width=2)  # uśmiech
            for e in (-1, 1):
                d.ellipse([x + e * 6 * k - 2, y - 5 * k - 2, x + e * 6 * k + 2, y - 5 * k + 2], fill=(40, 30, 30, 255))
            if okul:
                for e in (-1, 1):
                    d.rectangle([x + e * 6 * k - 6, y - 5 * k - 5, x + e * 6 * k + 6, y - 5 * k + 4], outline=(30, 26, 26, 255), width=2)
        d.rectangle([12, h - 22 - 30, w - 12, h - 22], fill=(130, 170, 120, 255))
    return Sprite(stack_d(w, h, parts, seed=2145, detale=detale), "ramka-rodzina", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def gw_szuflada(otwarta=False):
    """Środkowa szuflada biurka (150 × 46) widziana od frontu: orzechowy front z mosiężnym uchwytem; otwarta — front
    zsunięty w dół, nad nim ciemne wnętrze skrzynki i jasne brzegi boków."""
    w, h = 150, 46
    c = GW_ORZECH
    if not otwarta:
        parts = [(rect(0, 14, w, 44), _shade(c, 1.08), dict(edge=1)), (rect(w / 2 - 18, 26, w / 2 + 18, 32), MOSIADZ, dict(edge=1))]
    else:
        parts = [(rect(2, 0, w - 2, 18), (36, 26, 20), dict(edge=0)), (rect(2, 0, 8, 18), _shade(c, 1.3)), (rect(w - 8, 0, w - 2, 18), _shade(c, 1.3)),
                 (rect(0, 16, w, 46), _shade(c, 1.08), dict(edge=1)), (rect(w / 2 - 18, 28, w / 2 + 18, 34), MOSIADZ, dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=2146 + int(otwarta)), f"gw-szuflada-{int(otwarta)}", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def etykieta_1proc():
    """Kremowa etykieta „1%” (70 × 40) przypięta z przodu malutkiego stosika: czerwone cyfry w czerwonej ramce."""
    w, h = 70, 40
    parts = [(rect(2, 2, w - 2, h - 2), (190, 44, 44), dict(kind="gladki", edge=2)), (rect(6, 6, w - 6, h - 6), (248, 242, 222), dict(kind="gladki")),
             (glyphs("1%", 28, FONT_PL, PL_IDX, (w / 2, h / 2 + 1), "mm"), (190, 44, 44), dict(kind="gladki", rough=0.3))]
    return Sprite(stack(w, h, parts, seed=2147), "etykieta-1proc", rim=1, clean=False, pad=0, crop=False)


LALKI.update({
    # tragarz, który w 2006 wyciąga wózki ze stosami akcji za drzwi gabinetu (wózek ma swój napęd: Wytyczne 1.6)
    "wb_tragarz06": dict(fryzura="krotkie", wlosy=(70, 56, 46), kapelusz="czapka", kapelusz_kolor=(168, 52, 40), stroj="kamizelka",
                         gora=(46, 88, 70), dol=(78, 74, 70), koszula=(226, 220, 204), krawat=None, buty=(40, 34, 30), szer=1.1,
                         ziarno="tragarz06"),
})


# ---------- akt IV: gabinet 1.01.2026 (przekazanie) ----------
# Ten sam gabinet co w 1988 i 2006: Nowy Rok, za oknem zima i noworoczne konfetti nad miastem. Na ścianie za fotelem
# mosiężny kołek z płaszczem Warrena (grafitowy — odcina się od szałwiowej tapety). Następca w drzwiach: Greg Abel.
LALKI.update({
    # Greg Abel (1.01.2026, 63 lata): krótkie siwe włosy, bez okularów, granatowy garnitur, jasnoniebieska koszula,
    # bordowy krawat — wyższy od Warrena, wyprostowany
    "wb_abel": dict(fryzura="krotkie", wlosy=(168, 164, 158), skronie=(196, 192, 186), siwe=True, brwi=(120, 112, 104), stroj="garnitur",
                    gora=(40, 52, 82), dol=(40, 52, 82), koszula=(212, 226, 242), krawat=(128, 38, 52), buty=(28, 24, 22), szer=1.0,
                    ziarno="abel"),
})


@lru_cache(None)
def kolek_scienny():
    """Mosiężny kołek na płaszcz (34 × 40): okrągła drewniana podkładka na ścianie, wygięty haczyk z gałką."""
    w, h = 34, 40
    parts = [(ell(17, 14, 14, 12), (150, 104, 62), dict(edge=2)), (_band((17, 14), (24, 34), 6), MOSIADZ, dict(edge=1)),
             (ell(25, 34, 5, 5), _shade(MOSIADZ, 1.15), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=2161), "kolek-scienny", rim=1, clean=False, pad=0, crop=False)


PLASZCZ_WB = (110, 240)  # płaszcz Warrena: szerokość, wysokość arkusza; wieszaczek u góry w (55, 6)


@lru_cache(None)
def plaszcz_wb():
    """Grafitowy płaszcz Warrena wiszący za wieszaczek (110 × 240): kołnierz, ramiona, rękawy wzdłuż boków, guziki."""
    w, h = PLASZCZ_WB
    c = (64, 64, 72)
    parts = [(poly([(36, 14), (74, 14), (104, 46), (100, h - 6), (10, h - 6), (6, 46)]), c, dict(edge=2, shade=0.14)),
             (poly([(6, 46), (22, 40), (26, h - 40), (8, h - 36)]), _shade(c, 0.85), dict(edge=1)),
             (poly([(104, 46), (88, 40), (84, h - 40), (102, h - 36)]), _shade(c, 0.85), dict(edge=1)),
             (poly([(36, 14), (55, 52), (74, 14), (66, 10), (55, 34), (44, 10)]), _shade(c, 1.25), dict(edge=1)),
             (_band((55, 2), (55, 14), 3), (40, 40, 44))]
    for y in (78, 118, 158):
        parts.append((ell(60, y, 4, 4), (30, 30, 34), dict(edge=1)))
    return Sprite(stack(w, h, parts, seed=2163), "plaszcz-wb", rim=2, clean=False, pad=0, crop=False)


PLASZCZ_CHWYT = (0.5, 6 / 240)
KONFETTI_KOL = ((214, 52, 60), (236, 196, 62), (60, 140, 214), (74, 170, 96), (236, 236, 228), (200, 90, 170))


@lru_cache(None)
def konfetti(v=0):
    """Listek konfetti (14 × 9) w jednym z kolorów KONFETTI_KOL."""
    return Sprite(stack(14, 9, [(rect(1, 1, 13, 8), KONFETTI_KOL[v % len(KONFETTI_KOL)], dict(kind="gladki", edge=0))], seed=2165 + v),
                  f"konfetti-{v}", rim=0, clean=False, pad=0, crop=False)


# ---------- akt IV: pusta scena teatru (smierc) ----------
# Księga: „pusta scena” — sam teatr papierowy bez dekoracji: czarna ściana sceny, deski, czarne kulisy, nad sceną ruszt
# ze sztankietami i worek ze śniegiem. Paleta: czerń i grafit, ciepłe światło reflektora, jedyny kolor — czerwony
# sweter Warrena na oparciu krzesła i zielonkawe szkło coli.
SWETER_WB = (132, 60, 52)  # sweter W5 (zestaw lalek: sweter_v)


@lru_cache(None)
def sweter_na_oparciu():
    """Czerwony sweter z dekoltem w serek przewieszony przez oparcie krzesła (220 × 200, szerokość jak krzeslo_wb):
    tułów zwisa z górnej poprzeczki (y 30–60 krzesła) do połowy oparcia, rękawy opadają po bokach."""
    w, h = 220, 200
    c = SWETER_WB
    parts = [(poly([(30, 20), (190, 20), (198, 132), (22, 132)]), c, dict(edge=2, shade=0.16)),
             (poly([(84, 20), (110, 70), (136, 20)]), _shade(c, 0.7), dict(edge=1)),
             (rect(22, 120, 198, 138), _shade(c, 0.85), dict(edge=1)),
             (poly([(22, 34), (4, 46), (2, 186), (24, 190), (34, 60)]), _shade(c, 0.92), dict(edge=2)),
             (poly([(198, 34), (216, 46), (218, 186), (196, 190), (186, 60)]), _shade(c, 0.92), dict(edge=2)),
             (rect(2, 176, 24, 192), _shade(c, 0.8)), (rect(196, 176, 218, 192), _shade(c, 0.8))]
    return Sprite(stack(w, h, parts, seed=2171), "sweter-na-oparciu", rim=2, clean=False, pad=0, crop=False)


@lru_cache(None)
def worek_sniegu():
    """Worek ze śniegiem na sztankiecie (360 × 70): płócienne koryto zawieszone na dwóch linkach, z dna wystaje
    papierowy śnieg."""
    w, h = 360, 70
    plotno = (176, 168, 150)
    parts = [(_band((20, 0), (40, 40), 3), (60, 56, 52)), (_band((340, 0), (320, 40), 3), (60, 56, 52)),
             (poly([(20, 30), (340, 30), (320, 58), (40, 58)]), plotno, dict(edge=2, shade=0.18)),
             (rect(60, 54, 300, 64), (236, 236, 232))]
    return Sprite(stack(w, h, parts, seed=2173), "worek-sniegu", rim=1, clean=False, pad=0, crop=False)


# ---------- akt IV: długie zbocze zimą (kula, zbocze) ----------
# Księga: „zbocze” — długi stok pod bladym zimowym niebem, w dole równina z miniaturami dekoracji całego filmu.
# Paleta: biel i chłodne błękity śniegu, sine wzgórza, ciemna zieleń świerków; jedyne ciepłe barwy — brązowy płaszcz
# chłopca i czerwone rękawiczki.
ZB_STOK = (4400, 1000)  # arkusz stoku: szerokość, wysokość; płaski szczyt do x 700 (wierzch na y 40), dalej w dół 0,17
ZB_SPAD = 0.17
LALKI.update({
    # Warren W1 zimą (1936): kaszkiet, brązowy wełniany płaszczyk, długie spodnie, czerwone rękawiczki stawia ujęcie
    "wb_warren1_zima": dict(LALKI["wb_warren1"], stroj="plaszcz", gora=(110, 74, 54), dol=(86, 76, 70), kolnierzyk=(150, 120, 92),
                            szelki=None, szorty=False, podkolanowki=None, buty=(50, 36, 28), ziarno="warren1z"),
})


def zb_wierzch(u):
    """Wierzch stoku na arkuszu ZB_STOK w kolumnie u (łagodnie zaokrąglona krawędź szczytu między u 560 a 840)."""
    if u <= 560:
        return 40.0
    if u >= 840:
        return 40.0 + ZB_SPAD * (u - 700)
    f = (u - 560) / 280
    return 40.0 + ZB_SPAD * 140 * f * f


@lru_cache(None)
def zb_stok():
    """Długi stok (3800 × 900): płaski szczyt, zaokrąglona krawędź i długi spadek w prawo; biel z chłodnym cieniem,
    smugi zawianego śniegu wzdłuż zbocza, kilka sinych kęp."""
    w, h = ZB_STOK
    top = [(u, zb_wierzch(u)) for u in range(0, w + 1, 20)]
    parts = [(poly(top + [(w, h), (0, h)]), (236, 240, 247), dict(edge=2, shade=0.08))]
    r = random.Random(2177)
    for _ in range(26):  # smugi wzdłuż zbocza (sastrugi)
        u = r.uniform(100, w - 200)
        d = r.uniform(30, 160)
        y = zb_wierzch(u) + d
        parts.append((_band((u, y), (u + r.uniform(140, 320), y + ZB_SPAD * 200 + r.uniform(-6, 6)), r.uniform(3, 6)), (208, 218, 234)))
    return Sprite(stack(w, h, parts, seed=2179), "zb-stok", rim=2, clean=False, pad=0, crop=False)


ZB_WZGORZA_W = 5200


@lru_cache(None)
def zb_wzgorza():
    """Dalekie wzgórza (ZB_WZGORZA_W × 280): sine grzbiety pod śniegiem, ciemniejsze pasma lasu u podnóża."""
    w, h = ZB_WZGORZA_W, 280
    r = random.Random(2181)
    pts = [(0, h)]
    for u in range(0, w + 1, 60):
        pts.append((u, 90 + 50 * math.sin(u / 380) + 30 * math.sin(u / 157 + 1) + r.uniform(-6, 6)))
    pts.append((w, h))
    las = [(0, h)] + [(u, 210 + 14 * math.sin(u / 90) + r.uniform(-8, 8)) for u in range(0, w + 1, 30)] + [(w, h)]
    parts = [(poly(pts), (206, 216, 232), dict(edge=1, shade=0.06)), (poly(las), (150, 166, 184), dict(edge=1))]
    return Sprite(stack(w, h, parts, seed=2183), "zb-wzgorza", rim=1, clean=False, pad=0, crop=False)


@lru_cache(None)
def sniezka(k=1):
    """Śnieżka (120 × 120): biała kula z błękitnym cieniem z prawej u dołu, grudki i ciemna gałązka — widać, jak się toczy.
    k: ten sam rysunek k razy gęściej (k = 3: 360 × 360) dla kuli dwa razy większej w skrócie „zap_kula” (11.12.2026) —
    wycinek 120 px rozciągnięty do ok. 400 px na ekranie robił się miękki; k = 1 to dotychczasowy wycinek bez zmian."""
    w = h = 120 * k
    parts = [(ell(60 * k, 60 * k, 57 * k, 57 * k), (244, 246, 250), dict(edge=2 * k, shade=0.1)),
             (ell(72 * k, 74 * k, 40 * k, 36 * k), (214, 224, 238)),
             (ell(44 * k, 40 * k, 16 * k, 14 * k), (252, 252, 254)), (ell(30 * k, 78 * k, 8 * k, 7 * k), (222, 230, 242), dict(edge=k)),
             (ell(84 * k, 30 * k, 7 * k, 6 * k), (222, 230, 242), dict(edge=k)), (_band((70 * k, 52 * k), (96 * k, 44 * k), 3 * k), (96, 74, 58)),
             (ell(52 * k, 92 * k, 3 * k, 3 * k), (120, 110, 100))]
    return Sprite(stack(w, h, parts, seed=2185), "sniezka" if k == 1 else f"sniezka-{k}", rim=k, clean=False, pad=0, crop=False)


@lru_cache(None)
def snieg_dom_wb():
    """Śnieg na domu (arkusz 760 × 560, jak dom_wb): czapa na dachu i na kominie, na daszku ganku, na parapetach okien
    i zaspa pod ścianą — kładzie się na arkusz domu tą samą kotwicą (sam dom zostaje bez zmian)."""
    w, h = 760, 560
    r = random.Random(2191)
    dol = [(664 - i * 32, 150 + r.uniform(-5, 7)) for i in range(20)] + [(36, 152)]
    parts = [(poly([(36, 152), (188, 34), (512, 34), (664, 152)] + dol), (240, 244, 250), dict(kind="gladki", edge=2, contrast=0.6)),
             (rect(464, 0, 526, 12), (240, 244, 250), dict(kind="gladki", edge=2)),
             (poly([(612, 294), (680, 244), (748, 294), (712, 298), (680, 292), (646, 298)]), (240, 244, 250), dict(kind="gladki", edge=2))]
    for x0, y0, x1, y1 in DOM_WB_OKNA:
        parts.append((rect(x0 - 10, y1 + 6, x1 + 10, y1 + 14), (240, 244, 250), dict(kind="gladki", edge=1)))
    zaspa_ = [(80, 532)] + [(u, 500 + r.uniform(-8, 8)) for u in range(80, 741, 40)] + [(740, 532)]
    parts.append((poly(zaspa_), (236, 240, 248), dict(kind="gladki", edge=2, contrast=0.6)))
    return Sprite(stack(w, h, parts, seed=2193), "snieg-dom-wb", rim=1, clean=False, crop=False)


@lru_cache(None)
def obraczka(v=0):
    """Złota obrączka leżąca płasko (40 × 24, widziana z ukosa): pierścień z jasnym odblaskiem na górnym łuku."""
    w, h = 40, 24
    zloto = (222, 178, 84) if v == 0 else (210, 166, 76)

    def pierscien(d, s):
        d.ellipse([2 * s, 2 * s, (w - 2) * s, (h - 2) * s], fill=255)
        d.ellipse([9 * s, 8 * s, (w - 9) * s, (h - 7) * s], fill=0)
    parts = [(pierscien, zloto, dict(kind="gladki", edge=1)), (_band((12, 6), (24, 4), 2), (255, 244, 200))]
    return Sprite(stack(w, h, parts, seed=2195 + v), f"obraczka-{v}", rim=1, clean=False)


@lru_cache(None)
def rekawiczka():
    """Czerwona dziana rękawiczka z jednym palcem (30 × 34) i białym ściągaczem."""
    parts = [(ell(15, 15, 12, 13), (186, 46, 46), dict(edge=1)), (ell(4, 17, 5, 7), (186, 46, 46), dict(edge=1)),
             (rect(5, 24, 25, 33), (236, 232, 222), dict(edge=1))]
    return Sprite(stack(30, 34, parts, seed=2187), "rekawiczka", rim=1, clean=False, pad=0, crop=False)
