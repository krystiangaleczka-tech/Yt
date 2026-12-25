"""Lalki i wspólne wycinki filmu „Star Wars Was Never Planned” (teatr papierowy).

Lalka: profil 3/4 z papierowym nosem, oczy jako ciemne kropki bez białek (Wytyczne 1.38), sześć min, głowa osobno od
tułowia, ręce z łokciem (układ sceny: uklad.py). Głowa jest większa niż w poprzednich filmach, żeby mina czytała się
na telefonie. Jedna osoba = jedna lalka: kolejne lata to warianty tego samego klucza (`lucas75`, `lucas78`…).
"""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pracownia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import klocki as KL  # noqa: E402
import zestaw as Z0  # noqa: E402
from klocki import E, L, P as Pk, R, sh  # noqa: E402
from papier import Sprite  # noqa: E402

P = Z0.P
KL.ustaw(HERE / "build" / "klocki", "gw")
TUSZ = (34, 26, 24)
SKORA = (236, 200, 166)

# ---------- wymiary arkusza (te same punkty czyta uklad.py) ----------
FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 40
BARK = {"przod": (184, 226), "tyl": (118, 226)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)
SZYJA_V = 206  # głowa obraca się wokół szyi: punkt (151, SZYJA_V)
MINY = ("neutral", "radosc", "zdziwienie", "zlosc", "strach", "placz", "zmeczenie")

BAZA = dict(skora=SKORA, wlosy=(46, 34, 28), fryzura="bujne", broda=False, wasy=False, okulary=False, oprawki=(30, 24, 22),
            stroj="koszula", gora=(120, 60, 50), krata=None, spod=None, dol=(64, 84, 118), buty=(92, 60, 38), szer=1.0, siwizna=0.0, ziarno="",
            nakrycie=None, nakr_kol=(120, 84, 52), krawat=(120, 34, 40), apaszka=None, rekaw=None, podwiniete=False, glowa_sk=1.0, spodnica=None, paski=None, pas=None)
_LUC = dict(broda=True, okulary=True, ziarno="lucas", spod=(232, 226, 210))
_SIWY = dict(_LUC, wlosy=(188, 184, 176), siwizna=1.0, fryzura="krotkie", oprawki=(46, 40, 40), dol=(70, 78, 96), buty=(70, 52, 42))
_PIZAMA = dict(stroj="pizama", gora=(222, 234, 236), paski=(96, 150, 170), dol=(206, 222, 226), buty=(150, 70, 60))
_BIURO = dict(stroj="garnitur", fryzura="krotkie", dol=(54, 54, 62), buty=(40, 32, 30))
LALKI = {
    # prolog i lata 70.: ciemna, gęsta broda, bujne włosy na uszach, okulary, miodowa koszula w kratę (odcina się od czerwonej okładki), sprane dżinsy
    "lucas75": dict(broda=True, okulary=True, gora=(212, 156, 66), krata=((104, 58, 36), (250, 230, 182)), spod=(232, 226, 210), ziarno="lucas"),
    # Lucas w innych latach: ta sama twarz, inna koszula w kratę i siwizna (księga świata: chłopiec w piżamie, 1981–1999 siwiejąca broda, od 2008 siwy i sweter)
    "lucas_dz": dict(_PIZAMA, wlosy=(58, 40, 30), fryzura="krotkie", glowa_sk=1.2, szer=1.12, ziarno="lucasdz"),
    "lucas71": dict(_LUC, gora=(74, 104, 142), krata=((36, 50, 84), (206, 220, 232)), dol=(112, 84, 60)),
    "lucas77": dict(_LUC, gora=(96, 122, 84), krata=((46, 66, 44), (232, 230, 190)), dol=(74, 92, 124)),
    "lucas77p": dict(_LUC, **{**_PIZAMA, "ziarno": "lucas"}),
    "lucas_szpital": dict(_LUC, **{**_PIZAMA, "ziarno": "lucas", "gora": (196, 206, 216), "paski": (150, 166, 186), "kurtka": (74, 62, 58)}),
    "lucas78": dict(_LUC, gora=(146, 58, 54), krata=((82, 28, 34), (240, 210, 170)), dol=(74, 84, 110)),
    "lucas85": dict(_LUC, wlosy=(84, 72, 64), siwizna=0.7, gora=(74, 116, 128), krata=((36, 62, 78), (226, 232, 214)), dol=(86, 100, 128)),
    "lucas08": dict(_SIWY, stroj="sweter", gora=(66, 74, 86), krata=None),
    "lucas08m": dict(_SIWY, stroj="garnitur", gora=(78, 64, 58), krawat=None, spod=(66, 74, 86), dol=(70, 78, 96), szer=1.12),
    "lucas12": dict(_SIWY, stroj="sweter", gora=(112, 52, 56)),
    "lucas26": dict(_SIWY, wlosy=(226, 224, 218), stroj="sweter", gora=(60, 84, 104)),
    # przyjaciele i współpracownicy
    "coppola": dict(_BIURO, fryzura="bujne", broda=True, okulary=True, wlosy=(26, 22, 24), gora=(120, 74, 44), spod=(238, 226, 200), krawat=None, dol=(70, 50, 42), szer=1.24, ziarno="cop"),
    "kurtz": dict(_BIURO, fryzura="krotkie", broda="bez_wasow", okulary=True, wlosy=(112, 70, 42), gora=(132, 104, 66), spod=(206, 214, 212), krawat=None, dol=(84, 74, 62), oprawki=(70, 50, 36), ziarno="kur"),
    "kurtz_bez": dict(_BIURO, fryzura="krotkie", broda="bez_wasow", wlosy=(112, 70, 42), gora=(132, 104, 66), spod=(206, 214, 212), krawat=None, dol=(84, 74, 62), oprawki=(70, 50, 36), ziarno="kur"),
    "kurtz_p": dict(_PIZAMA, fryzura="krotkie", broda="bez_wasow", okulary=True, wlosy=(112, 70, 42), oprawki=(70, 50, 36), ziarno="kur"),
    "ladd": dict(_BIURO, fryzura="gladkie", wlosy=(96, 72, 50), gora=(128, 132, 140), spod=(244, 242, 236), krawat=(124, 34, 48), dol=(104, 108, 118), ziarno="lad"),
    "christian": dict(stroj="kurtka", krawat=None, fryzura="do_ramion", wlosy=(92, 62, 40), gora=(84, 104, 66), spod=(222, 208, 180), dol=(70, 82, 106), buty=(60, 46, 36), ziarno="chr"),
    "marcia": dict(fryzura="fala", wlosy=(48, 32, 28), gora=(236, 226, 204), apaszka=(190, 42, 44), dol=(72, 84, 116), podwiniete=True, ziarno="mar"),
    "chew": dict(stroj="golf", fryzura="krotkie", wlosy=(24, 22, 26), okulary="okragle", gora=(64, 96, 108), dol=(72, 64, 60), skora=(230, 192, 150), ziarno="che"),
    "hirsch": dict(fryzura="bujne", wlosy=(66, 46, 34), wasy=True, gora=(166, 186, 206), dol=(92, 74, 58), podwiniete=True, ziarno="hir"),
    "brackett": dict(fryzura="fala_krotka", wlosy=(196, 190, 182), siwizna=1.0, gora=(206, 128, 84), krata=((132, 62, 44), (250, 226, 190)), apaszka=(62, 140, 138), dol=(92, 70, 58), ziarno="bra"),
    "iger": dict(_BIURO, fryzura="gladkie", wlosy=(158, 156, 156), siwizna=0.8, gora=(42, 58, 98), spod=(246, 246, 244), krawat=(78, 104, 150), dol=(38, 52, 88), ziarno="ige"),
    "kennedy": dict(_BIURO, fryzura="do_ramion", wlosy=(170, 124, 78), gora=(232, 224, 208), spod=(108, 132, 140), krawat=None, dol=(76, 78, 92), ziarno="ken"),
    # odmowy i urzędy
    "agent": dict(_BIURO, fryzura="boki", wlosy=(120, 96, 72), okulary="okragle", gora=(116, 84, 62), krawat=(196, 152, 66), dol=(98, 70, 54), szer=0.94, ziarno="age"),
    "urzednik1": dict(stroj="kamizelka", fryzura="gladkie", wlosy=(52, 40, 36), wasy=True, gora=(236, 230, 214), kamizelka=(92, 44, 48), nakrycie="daszek", nakr_kol=(52, 118, 84), dol=(56, 56, 66), ziarno="ua"),
    "urzednik2": dict(stroj="kamizelka", fryzura="boki", wlosy=(150, 146, 140), okulary="okragle", gora=(232, 236, 238), kamizelka=(56, 70, 98), nakrycie="daszek", nakr_kol=(52, 118, 84), dol=(56, 56, 66), szer=1.14, ziarno="uni"),
    "urzednik3": dict(stroj="kamizelka", fryzura="kok", wlosy=(140, 70, 44), gora=(240, 228, 206), kamizelka=(66, 92, 70), nakrycie="daszek", nakr_kol=(52, 118, 84), dol=(56, 56, 66), ziarno="trz"),
    "prawnik": dict(_BIURO, fryzura="boki", wlosy=(176, 170, 162), wasy=True, gora=(64, 58, 74), krawat=(150, 122, 60), ziarno="pra"),
    "prezes": dict(_BIURO, fryzura="boki", wlosy=(202, 198, 190), wasy=True, gora=(58, 62, 78), krawat=(170, 60, 54), szer=1.26, ziarno="pre"),
    "zarzad1": dict(_BIURO, fryzura="gladkie", wlosy=(70, 62, 60), okulary=True, gora=(94, 78, 66), krawat=(70, 110, 120), ziarno="za1"),
    "zarzad2": dict(_BIURO, fryzura="boki", wlosy=(120, 84, 56), gora=(74, 92, 88), krawat=(206, 160, 80), szer=1.14, ziarno="za2"),
    "zarzad3": dict(_BIURO, fryzura="krotkie", wlosy=(206, 176, 120), gora=(98, 92, 116), krawat=(220, 206, 170), szer=0.94, ziarno="za3"),
    "pielegniarka": dict(stroj="suknia", fryzura="kok", wlosy=(72, 46, 36), nakrycie="toczek", nakr_kol=(246, 248, 248), gora=(232, 240, 242), spodnica=(222, 232, 236), dol=(226, 192, 166), buty=(240, 242, 242), ziarno="pie"),
    "sekretarka": dict(stroj="suknia", fryzura="kok", wlosy=(104, 58, 38), okulary="okragle", gora=(176, 74, 66), spodnica=(150, 58, 54), dol=(222, 178, 148), buty=(80, 36, 36), ziarno="sek"),
    "bankier": dict(_BIURO, fryzura="gladkie", wlosy=(60, 54, 56), wasy=True, okulary="okragle", gora=(52, 52, 60), krawat=(60, 104, 82), szer=1.08, ziarno="ban"),
    # restauracja, sklep, ulica
    "kelner": dict(stroj="fartuch", fryzura="gladkie", wlosy=(40, 32, 32), wasy=True, gora=(244, 240, 230), kamizelka=(40, 38, 44), fartuch=(240, 236, 224), krawat=(30, 28, 34), dol=(40, 40, 48), ziarno="kel"),
    "kelner11": dict(stroj="fartuch", fryzura="krotkie", wlosy=(120, 78, 48), gora=(244, 240, 230), kamizelka=(84, 110, 92), fartuch=(240, 236, 224), krawat=(84, 110, 92), dol=(56, 60, 66), ziarno="ke2"),
    "sprzedawca": dict(stroj="kamizelka", fryzura="boki", wlosy=(214, 210, 204), okulary="okragle", wasy=True, gora=(222, 214, 196), kamizelka=(112, 82, 58), dol=(78, 66, 58), ziarno="spr"),
    "stroz": dict(stroj="plaszcz", fryzura="krotkie", wlosy=(150, 144, 138), broda="krotka", nakrycie="kaszkiet", nakr_kol=(66, 72, 84), gora=(80, 88, 104), dol=(66, 62, 60), szer=1.1, ziarno="str"),
    "bileter": dict(stroj="kurtka", krawat=None, fryzura="gladkie", wlosy=(40, 32, 30), nakrycie="toczek", nakr_kol=(172, 40, 48), gora=(172, 40, 48), spod=(246, 236, 214), dol=(40, 42, 66), ziarno="bil"),
    "barman": dict(stroj="fartuch", fryzura="krotkie", wlosy=(176, 110, 60), gora=(246, 242, 232), kamizelka=(246, 242, 232), fartuch=(226, 120, 60), krawat=None, dol=(70, 80, 104), ziarno="brm"),
    # Japonia: ogólne postacie teatru, nie podobizny aktorów
    "general": dict(stroj="kimono", fryzura="czub", wlosy=(34, 28, 30), broda="krotka", gora=(62, 70, 88), spod=(236, 226, 206), pas=(178, 60, 48), dol=(70, 62, 60), buty=(60, 44, 36), szer=1.12, ziarno="gen"),
    "ksiezniczka": dict(stroj="kimono", fryzura="kucyk", wlosy=(26, 22, 26), gora=(216, 112, 84), spod=(246, 236, 220), pas=(238, 196, 96), spodnica=(200, 92, 74), dol=(232, 220, 200), buty=(90, 50, 44), ziarno="ksi"),
    "chlop1": dict(stroj="kimono", fryzura="czub", wlosy=(52, 42, 40), gora=(166, 140, 98), spod=(206, 186, 150), pas=(96, 78, 58), nakrycie="opaska", nakr_kol=(232, 222, 200), dol=(150, 128, 94), buty=(120, 90, 60), szer=0.94, wasy=True, ziarno="ch1"),
    "chlop2": dict(stroj="kimono", fryzura="lysy", wlosy=(60, 48, 44), gora=(112, 126, 116), spod=(196, 190, 166), pas=(82, 70, 54), nakrycie="opaska", nakr_kol=(200, 96, 70), dol=(98, 108, 100), buty=(120, 90, 60), szer=1.12, ziarno="ch2"),
    # finałowy pojedynek (reżyser 25.12.2026): lalki tego teatru w prostych szatach, bez podobieństwa do aktorów
    "obiwan": dict(stroj="kimono", fryzura="gladkie", wlosy=(168, 104, 52), broda="krotka", gora=(232, 214, 178), spod=(188, 150, 100), pas=(112, 72, 44), dol=(176, 144, 102), buty=(88, 58, 40), ziarno="obi"),
    "anakin": dict(stroj="kimono", fryzura="do_ramion", wlosy=(122, 82, 48), gora=(74, 54, 52), spod=(128, 88, 62), pas=(196, 148, 84), dol=(58, 48, 54), buty=(38, 30, 32), ziarno="ana"),
    # efekty i plany zdjęciowe
    "efekciarz": dict(stroj="kombinezon", fryzura="boki", wlosy=(210, 204, 196), okulary=True, gora=(206, 176, 112), kombinezon=(86, 98, 122), dol=(86, 98, 122), ziarno="efe"),
    "studentka": dict(stroj="kombinezon", fryzura="afro", wlosy=(44, 30, 28), skora=(168, 116, 82), gora=(240, 196, 70), kombinezon=(70, 110, 140), dol=(70, 110, 140), ziarno="stu"),
    "brodacz": dict(fryzura="do_ramion", broda=True, wlosy=(176, 104, 52), gora=(232, 224, 206), paski=(196, 82, 58), dol=(74, 92, 124), podwiniete=True, szer=1.1, ziarno="bro"),
    "basenowiec": dict(fryzura="krotkie", wlosy=(222, 186, 110), wasy=True, okulary="ciemne", gora=(238, 120, 90), krata=((210, 80, 60), (252, 232, 190)), dol=(236, 220, 186), podwiniete=True, ziarno="bas"),
    "ekipa1": dict(fryzura="krotkie", wlosy=(80, 56, 40), nakrycie="slomkowy", nakr_kol=(226, 194, 128), gora=(245, 237, 219), dol=(176, 146, 100), podwiniete=True, ziarno="ek1"),
    "ekipa2": dict(fryzura="do_ramion", wlosy=(120, 76, 44), nakrycie="slomkowy", nakr_kol=(208, 170, 104), gora=(240, 232, 214), dol=(98, 112, 124), podwiniete=True, ziarno="ek2"),
    "ekipa3": dict(fryzura="boki", broda=True, wlosy=(52, 42, 38), nakrycie="slomkowy", nakr_kol=(236, 206, 146), gora=(250, 242, 226), dol=(120, 100, 76), podwiniete=True, szer=1.16, ziarno="ek3"),
    "technik1": dict(stroj="kamizelka", fryzura="krotkie", wlosy=(120, 70, 44), nakrycie="kaszkiet", nakr_kol=(112, 98, 84), wasy=True, gora=(214, 206, 188), kamizelka=(84, 72, 64), dol=(74, 72, 76), ziarno="te1"),
    "technik2": dict(stroj="kombinezon", fryzura="boki", wlosy=(188, 182, 174), gora=(170, 96, 72), kombinezon=(72, 84, 106), dol=(72, 84, 106), szer=1.16, ziarno="te2"),
    "technik3": dict(stroj="sweter", fryzura="do_ramion", wlosy=(60, 46, 40), gora=(150, 132, 72), dol=(66, 72, 90), ziarno="te3"),
    "modelarz1": dict(stroj="fartuch", fryzura="bujne", wlosy=(96, 64, 42), gora=(96, 132, 150), kamizelka=(96, 132, 150), fartuch=(190, 150, 96), krawat=None, dol=(72, 82, 104), ziarno="mo1"),
    "modelarz2": dict(stroj="kombinezon", fryzura="fala_krotka", wlosy=(40, 32, 34), gora=(232, 224, 208), kombinezon=(176, 88, 66), dol=(176, 88, 66), ziarno="mo2"),
    "modelarz3": dict(fryzura="boki", broda=True, wlosy=(150, 140, 130), okulary=True, gora=(120, 148, 96), krata=((62, 90, 56), (236, 232, 196)), dol=(84, 74, 66), szer=1.12, ziarno="mo3"),
    "programistka": dict(stroj="golf", fryzura="kucyk", wlosy=(150, 78, 44), okulary=True, gora=(214, 100, 74), dol=(62, 74, 104), ziarno="prg"),
    "operator": dict(stroj="kamizelka", fryzura="krotkie", wlosy=(90, 80, 74), broda="krotka", nakrycie="kaszkiet", nakr_kol=(112, 62, 48), gora=(196, 182, 150), kamizelka=(80, 58, 48), dol=(60, 58, 62), podwiniete=True, ziarno="ope"),
    "dziecko": dict(fryzura="kucyk", wlosy=(150, 100, 56), gora=(238, 186, 70), paski=(214, 96, 66), dol=(82, 110, 150), buty=(196, 70, 60), glowa_sk=1.2, szer=1.12, ziarno="dzi"),
    "olbrzym": dict(_BIURO, fryzura="gladkie", wlosy=(84, 86, 98), gora=(46, 62, 104), spod=(246, 246, 244), krawat=(222, 178, 76), dol=(40, 54, 90), szer=1.08, ziarno="olb"),
    "narada1": dict(_BIURO, fryzura="krotkie", wlosy=(70, 50, 40), okulary=True, gora=(72, 88, 96), krawat=None, spod=(222, 216, 204), ziarno="na1"),
    "narada2": dict(stroj="golf", fryzura="do_ramion", wlosy=(40, 30, 32), gora=(150, 74, 88), dol=(60, 62, 78), ziarno="na2"),
    # widownia przed kinem
    "widz1": dict(fryzura="afro", wlosy=(38, 28, 28), skora=(150, 102, 74), gora=(236, 140, 60), dol=(70, 90, 130), ziarno="wi1"),
    "widz2": dict(fryzura="do_ramion", wlosy=(212, 168, 96), gora=(80, 150, 150), paski=(240, 226, 190), dol=(196, 176, 140), ziarno="wi2"),
    "widz3": dict(stroj="kurtka", krawat=None, fryzura="krotkie", wlosy=(60, 44, 36), okulary=True, gora=(70, 92, 132), spod=(238, 206, 96), dol=(96, 74, 58), ziarno="wi3"),
    "widz4": dict(stroj="sweter", fryzura="fala", wlosy=(120, 62, 40), gora=(196, 76, 104), dol=(74, 70, 92), ziarno="wi4"),
    "widz5": dict(stroj="golf", fryzura="bujne", wlosy=(90, 66, 46), broda="krotka", gora=(108, 140, 86), dol=(84, 88, 108), szer=1.14, ziarno="wi5"),
}


def spec(key):
    return dict(BAZA, **LALKI[key])


def stack(w, h, parts, seed=0):
    return KL.sklej(w, h, parts, seed)


def glow(color=(255, 214, 150), r=256):
    return Z0.glow(r=int(r), color=tuple(color))


# ---------- drobna robota na arkuszu ----------

def _w_ksztalcie(im, ksztalt, rysuj, sila=1.0):
    """Detale (krata, włosy, szwy) tylko w środku kształtu i tylko na papierze, który tam już leży."""
    m = Image.new("L", im.size, 0)
    ksztalt.rysuj(ImageDraw.Draw(m), 1)
    m = m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
    w = Image.new("RGBA", im.size, (0, 0, 0, 0))
    rysuj(ImageDraw.Draw(w))
    a = ImageChops.multiply(ImageChops.multiply(w.getchannel("A"), m), im.getchannel("A"))
    w.putalpha(a.point(lambda v: int(v * sila)))
    im.alpha_composite(w)


def _krata(d, w, h, kolory, x0=0, krok=26):
    """Flanela: szerokie ciemne pasy i cienkie jasne nitki, w pionie i w poziomie."""
    ciemny, jasny = kolory
    for x in range(x0 - krok, w + krok, krok):
        d.rectangle([x, 0, x + 9, h], fill=ciemny + (120,))
        d.line([(x + 17, 0), (x + 17, h)], fill=jasny + (120,), width=2)
    for y in range(0, h + krok, krok):
        d.rectangle([0, y, w, y + 9], fill=ciemny + (105,))
        d.line([(0, y + 17), (w, y + 17)], fill=jasny + (110,), width=2)


def _kosmyki(d, pts, kol, n, dl, seed, wd=2):
    """Kosmyki: krótkie kreski wzdłuż kierunku (kąt) w pobliżu punktów (włosy i broda nie są płaską plamą)."""
    r = random.Random(seed)
    for _ in range(n):
        x, y, kat = r.choice(pts)
        x, y = x + r.uniform(-9, 9), y + r.uniform(-8, 8)
        a = math.radians(kat + r.uniform(-16, 16))
        d.line([(x, y), (x + math.cos(a) * dl, y + math.sin(a) * dl)], fill=kol, width=wd)


# ---------- głowa ----------
WLOSY_TYL = ((112, 78, 26), (100, 104, 25), (98, 134, 24), (104, 160, 20), (130, 60, 26))
WLOSY_PRZOD = ((122, 74, 22), (146, 60, 24), (170, 62, 21), (188, 78, 17), (108, 98, 18), (106, 122, 13))
BRODA = ((110, 142), (120, 138), (132, 156), (150, 160), (176, 150), (198, 150), (201, 170), (192, 192), (172, 205), (146, 205), (124, 192), (112, 168))


PUSTE = Pk([(150, 100), (152, 100), (152, 102)])  # fryzura bez włosów z przodu albo z tyłu
_CZ = [(108, 126), (107, 98), (116, 72), (134, 56), (160, 51), (184, 60), (199, 82), (201, 98)]  # czubek głowy: od ucha po czoło


def _wlosy(s, przod):
    f = s["fryzura"]
    if f == "bujne":
        k = [E(x, y, r_, r_ * 0.95) for x, y, r_ in (WLOSY_PRZOD if przod else WLOSY_TYL)]
        return KL.M(*k)
    if przod:
        return {
            "krotkie": KL.M(Pk(_CZ + [(188, 92), (170, 82), (146, 84), (131, 100), (126, 122), (116, 132)]), E(150, 66, 34, 15)),
            "gladkie": Pk(_CZ[:-1] + [(192, 84), (168, 78), (140, 84), (128, 104), (125, 126), (115, 134)]),
            "boki": KL.M(E(112, 120, 13, 24), E(118, 104, 11, 12)),
            "fala": KL.M(Pk(_CZ + [(190, 94), (172, 82), (150, 88), (134, 108), (128, 150), (118, 186), (102, 180), (98, 140)]), E(138, 66, 30, 17), E(176, 70, 24, 14)),
            "fala_krotka": KL.M(*[E(x, y, r_, r_ * 0.86) for x, y, r_ in ((116, 78, 20), (140, 64, 21), (166, 63, 20), (188, 78, 15), (106, 100, 18), (107, 126, 15), (114, 146, 11))]),
            "do_ramion": Pk(_CZ + [(190, 94), (170, 80), (148, 86), (133, 106), (128, 146), (126, 200), (104, 198), (98, 140)]),
            "kok": Pk(_CZ + [(188, 92), (168, 80), (146, 84), (130, 102), (125, 126), (114, 134)]),
            "kucyk": Pk(_CZ + [(188, 92), (168, 80), (146, 84), (130, 102), (125, 126), (114, 134)]),
            "czub": Pk([(110, 126), (109, 98), (118, 76), (136, 62), (158, 60), (150, 78), (134, 92), (126, 120), (116, 132)]),
            "afro": KL.M(*[E(x, y, r_, r_) for x, y, r_ in ((112, 74, 25), (140, 54, 26), (170, 56, 24), (192, 76, 16), (100, 104, 22), (102, 132, 17))]),
            "lysy": PUSTE}[f]
    return {
        "krotkie": E(116, 108, 21, 44), "gladkie": E(116, 108, 20, 42), "boki": E(110, 122, 14, 30), "lysy": PUSTE, "czub": KL.M(E(114, 112, 18, 36), E(132, 47, 15, 11), R(126, 46, 138, 66)),
        "fala": KL.M(E(108, 120, 24, 52), E(108, 172, 22, 26), E(126, 186, 20, 18)), "fala_krotka": KL.M(E(108, 112, 23, 40), E(112, 148, 15, 18)),
        "do_ramion": Pk([(98, 74), (130, 52), (160, 60), (150, 150), (150, 226), (124, 234), (90, 226), (86, 150)]),
        "kok": KL.M(E(114, 110, 20, 40), E(92, 84, 21, 20)), "kucyk": KL.M(E(114, 110, 20, 40), Pk([(100, 84), (78, 92), (66, 130), (72, 170), (84, 176), (88, 140), (104, 112)])),
        "afro": KL.M(*[E(x, y, r_, r_) for x, y, r_ in ((98, 96, 28), (106, 70, 26), (100, 128, 24), (120, 150, 18))])}[f]


def _nakrycie(s, przod):
    """Nakrycie głowy przyklejone do lalki: [(kształt, barwa, opcje)]."""
    n, k = s["nakrycie"], s["nakr_kol"]
    if not n or not przod:
        return []
    o = dict(edge=2, rough=1.0)
    return {
        "kaszkiet": [(Pk([(104, 90), (106, 58), (130, 42), (168, 42), (194, 62), (198, 84)]), k, o), (Pk([(150, 78), (196, 76), (226, 90), (222, 97), (170, 92), (140, 90)]), sh(k, 0.72), dict(edge=1))],
        "daszek": [(Pk([(106, 92), (196, 78), (199, 88), (108, 103)]), sh(k, 0.7), dict(edge=1)), (Pk([(160, 80), (198, 76), (234, 92), (228, 100), (186, 96)]), k, dict(kind="gladki", edge=1))],
        "slomkowy": [(Pk([(112, 82), (118, 44), (138, 32), (170, 32), (188, 46), (194, 78)]), k, o), (Pk([(112, 82), (113, 70), (193, 66), (194, 78)]), (150, 70, 52), dict(edge=1)),
                     (Pk([(72, 88), (110, 76), (196, 72), (240, 82), (236, 92), (194, 88), (112, 92), (78, 98)]), sh(k, 0.94), dict(edge=2, rough=1.8))],
        "toczek": [(Pk([(122, 74), (118, 40), (176, 34), (180, 68)]), k, o), (Pk([(119, 48), (177, 42), (177, 49), (120, 55)]), (222, 180, 92), dict(kind="gladki", edge=1))],
        "opaska": [(Pk([(106, 100), (130, 82), (170, 74), (198, 84), (200, 94), (170, 86), (134, 94), (110, 112)]), k, dict(edge=1)), (Pk([(108, 100), (86, 96), (74, 112), (84, 114), (92, 126), (108, 110)]), sh(k, 0.9), dict(edge=1))],
    }[n]


def _stroj(s, tors):
    """Kawałki stroju na tułowiu: (kawałki, czy guziki koszuli). Koszula z prologu idzie starą drogą w _korpus_img."""
    g, sp, n = s["gora"], s["spod"] or (244, 240, 230), s["stroj"]
    gl, o1, o2 = dict(kind="gladki", edge=1), dict(edge=1), dict(edge=2)
    krawat = [(Pk([(148, 206), (160, 206), (164, 284), (155, 300), (146, 286)]), s["krawat"], gl), (Pk([(146, 202), (162, 202), (158, 216), (150, 216)]), sh(s["krawat"] or (0, 0, 0), 0.8), gl)] if s["krawat"] else []
    kol = lambda b: [(Pk([(132, 200), (152, 204), (146, 226), (126, 214)]), sh(b, 1.04), o1), (Pk([(176, 200), (154, 204), (162, 226), (182, 214)]), sh(b, 1.0), o1)]  # noqa: E731
    klapy = [(Pk([(116, 201), (134, 199), (152, 316), (128, 268), (120, 250), (130, 240), (106, 224)]), sh(g, 1.12), o2), (Pk([(188, 201), (174, 199), (154, 316), (176, 268), (184, 250), (174, 240), (198, 222)]), sh(g, 0.94), o2)]
    if n in ("garnitur", "kurtka"):
        v = [(Pk([(132, 200), (178, 200), (160, 322), (148, 322)]), sp, gl)] + kol(sp) + krawat
        if n == "kurtka":
            klapy = [(Pk([(118, 201), (136, 198), (140, 226), (150, 424), (140, 426), (128, 250), (108, 222)]), sh(g, 1.1), o2), (Pk([(186, 201), (172, 198), (166, 226), (156, 424), (168, 426), (178, 250), (196, 222)]), sh(g, 0.92), o2),
                     (R(98, 268, 132, 304), sh(g, 0.92), o1), (R(98, 266, 132, 276), sh(g, 1.1), o1), (R(178, 268, 208, 304), sh(g, 0.84), o1), (R(178, 266, 208, 276), sh(g, 1.0), o1)]
            v[0] = (Pk([(132, 200), (178, 200), (158, 424), (148, 424)]), sp, gl)
        return v + klapy, False
    if n == "golf":
        return [(Pk([(130, 188), (174, 188), (176, 212), (128, 212)]), sh(g, 1.08), o2)], False
    if n == "sweter":
        return [(Pk([(128, 200), (180, 200), (156, 250)]), sp, gl)] + kol(sp) + [(Pk([(116, 200), (128, 199), (154, 252), (150, 264), (112, 214)]), sh(g, 1.14), o1), (Pk([(192, 200), (180, 199), (154, 252), (158, 264), (196, 214)]), sh(g, 1.0), o1),
                                                                                (Pk([(80, 410), (221, 410), (221, 428), (80, 428)]), sh(g, 0.84), o1)], False
    if n == "pizama":
        return [(Pk([(132, 200), (174, 200), (154, 250)]), s["skora"], gl), (Pk([(114, 200), (134, 198), (154, 254), (136, 262), (108, 220)]), sh(g, 1.05), o1), (Pk([(190, 200), (174, 198), (154, 254), (172, 262), (196, 220)]), sh(g, 0.98), o1),
                (R(176, 276, 206, 312), sh(g, 0.94), o1)], True
    if n == "kamizelka":
        k = s["kamizelka"]
        return kol(g) + krawat + [(Pk([(112, 206), (130, 201), (152, 300), (152, 430), (84, 430), (90, 300)]), k, o2), (Pk([(192, 206), (178, 201), (154, 300), (154, 430), (217, 430), (212, 300)]), sh(k, 0.88), o2)], False
    if n == "fartuch":
        k = s["kamizelka"]
        v = kol(g) + krawat + [(Pk([(110, 208), (128, 202), (146, 270), (146, 428), (84, 428), (90, 300)]), k, o2), (Pk([(194, 208), (180, 202), (160, 270), (160, 428), (217, 428), (212, 300)]), sh(k, 0.88), o2)]
        return v + [(Pk([(116, 262), (188, 262), (208, 372), (212, 560), (92, 560), (96, 372)]), s["fartuch"], dict(edge=2, shade=0.12)), (R(86, 366, 216, 380), sh(s["fartuch"], 0.86), o1)], False
    if n == "suknia":
        return [(Pk([(130, 200), (176, 200), (154, 244)]), s["skora"], gl), (Pk([(118, 200), (134, 198), (154, 248), (142, 256), (110, 214)]), (246, 238, 222), o1), (Pk([(188, 200), (174, 198), (154, 248), (166, 256), (196, 214)]), (240, 230, 212), o1)], False
    if n == "kimono":
        return [(Pk([(130, 200), (178, 200), (156, 262)]), sp, gl), (Pk([(178, 199), (192, 201), (150, 344), (128, 344)]), sh(g, 0.86), o2), (Pk([(116, 201), (132, 199), (178, 344), (152, 344)]), sh(g, 1.16), o2),
                (Pk([(82, 338), (220, 338), (222, 372), (80, 372)]), s["pas"], o2)], False
    if n == "kombinezon":
        k = s["kombinezon"]
        return kol(g) + [(Pk([(116, 276), (190, 276), (212, 330), (221, 430), (80, 430), (90, 330)]), k, o2), (Pk([(112, 206), (126, 203), (136, 282), (120, 282)]), sh(k, 1.08), o1), (Pk([(192, 206), (180, 203), (174, 282), (190, 282)]), sh(k, 0.94), o1),
                         (R(130, 290, 178, 330), sh(k, 1.1), o1)], False
    if n == "plaszcz":
        return [(Pk([(132, 200), (176, 200), (155, 240)]), sp, gl), (Pk([(112, 203), (134, 198), (155, 250), (150, 566), (74, 566), (84, 300)]), sh(g, 1.04), dict(edge=2, shade=0.14)), (Pk([(194, 203), (174, 198), (155, 250), (152, 566), (230, 566), (218, 300)]), sh(g, 0.92), dict(edge=2, shade=0.14)),
                (Pk([(110, 200), (134, 196), (152, 240), (128, 256), (104, 222)]), sh(g, 1.16), o1), (Pk([(196, 200), (174, 196), (158, 240), (180, 256), (200, 222)]), sh(g, 1.04), o1)], False
    raise KeyError(n)


def _korpus_img(s, seed_spec=None, twarz=True, skaluj=True):
    """Cała lalka na arkuszu 300 × 690 bez rąk; twarz=False: bez oczu, okularów i ust (dorysowuje je _twarz())."""
    sk, g, d_, bt, wl = s["skora"], s["gora"], s["dol"], s["buty"], s["wlosy"]
    seed = (sum(map(ord, s["ziarno"] or "x")) * 13) % 997 + 17
    tors = Pk([(92, 214), (118, 203), (184, 203), (210, 214), (217, 300), (221, 428), (80, 428), (86, 300)])
    parts = [
        (Pk([(90, 408), (152, 408), (147, 656), (101, 656)]), d_, dict(edge=2, shade=0.16)),
        (Pk([(150, 408), (212, 408), (206, 656), (157, 656)]), sh(d_, 0.88), dict(edge=2, shade=0.16)),
        (Pk([(94, 648), (146, 648), (170, 664), (166, 676), (94, 676)]), bt, dict(edge=1)),
        (Pk([(155, 648), (207, 648), (231, 664), (227, 676), (155, 676)]), sh(bt, 0.88), dict(edge=1)),
        *([(Pk([(86, 408), (215, 408), (232, 590), (70, 590)]), s["spodnica"], dict(edge=2, shade=0.16))] if s["spodnica"] else []),
        (_wlosy(s, False), wl, dict(edge=2)),
        (R(134, 168, 168, 220), sh(sk, 0.88)),
        (tors, g, dict(edge=2, shade=0.14)),
    ]
    im = KL.sklej(FIG_W, FIG_H, parts, seed)
    if not s["spodnica"]:
        _w_ksztalcie(im, KL.M(Pk([(90, 412), (212, 412), (206, 650), (101, 650)])), lambda d: [
        d.line([(151, 440), (152, 650)], fill=sh(d_, 0.6) + (150,), width=2), d.arc([104, 404, 146, 452], 20, 160, fill=sh(d_, 1.35) + (150,), width=2),
        d.arc([160, 404, 202, 452], 20, 160, fill=sh(d_, 1.35) + (150,), width=2)])
    if s["krata"]:
        _w_ksztalcie(im, tors, lambda d: _krata(d, FIG_W, 430, s["krata"], x0=8))
    if s["paski"]:
        _w_ksztalcie(im, KL.M(tors, *([Pk([(90, 412), (212, 412), (206, 650), (101, 650)])] if s["stroj"] == "pizama" else [])),
                     lambda d: [d.rectangle([x, 0, x + 7, FIG_H], fill=tuple(s["paski"]) + (170,)) for x in range(4, FIG_W, 21)] if s["stroj"] == "pizama"
                     else [d.rectangle([0, y, FIG_W, y + 11], fill=tuple(s["paski"]) + (220,)) for y in range(236, 420, 30)])
    kol = [(Pk([(136, 202), (170, 202), (154, 246)]), s["spod"] or sh(g, 0.8), dict(kind="gladki")),
           (Pk([(116, 200), (138, 200), (153, 242), (132, 256), (110, 220)]), sh(g, 1.08), dict(edge=1)),
           (Pk([(168, 200), (188, 200), (194, 220), (174, 256), (153, 242)]), sh(g, 1.0), dict(edge=1))]
    guziki = True
    if s["stroj"] != "koszula":
        kol, guziki = _stroj(s, tors)
    if s.get("kurtka"):  # płaszcz narzucony na strój (szpital)
        kk = s["kurtka"]
        kol = kol + [(Pk([(92, 214), (120, 201), (134, 260), (128, 560), (76, 560), (84, 300)]), kk, dict(edge=2, shade=0.14)), (Pk([(210, 214), (184, 201), (174, 260), (180, 560), (228, 560), (218, 300)]), sh(kk, 0.88), dict(edge=2, shade=0.14))]
    if s["apaszka"]:
        kol = kol + [(Pk([(128, 196), (180, 196), (184, 212), (156, 224), (126, 212)]), s["apaszka"], dict(edge=1)), (Pk([(150, 212), (164, 212), (174, 250), (160, 244), (150, 254)]), sh(s["apaszka"], 0.86), dict(edge=1))]
    gora = KL.sklej(FIG_W, FIG_H, kol, seed + 91)
    KL._przyklej(im, gora, 0, 0)
    dd = ImageDraw.Draw(im)
    if guziki:
        dd.line([(153, 246), (152, 424)], fill=sh(g, 0.55) + (170,), width=2)  # zapięcie i guziki
        for y in (268, 306, 344, 382):
            dd.ellipse([149, y, 156, y + 7], fill=(236, 226, 204, 235), outline=sh(g, 0.5) + (200,))
    elif s["stroj"] == "garnitur":
        for y in (330, 362):
            dd.ellipse([150, y, 158, y + 8], fill=sh(g, 0.6) + (255,), outline=sh(g, 1.3) + (200,))
    glowa = [(E(109, 134, 11, 15), sh(sk, 0.94), dict(edge=1)),
             (Pk([(112, 100), (126, 78), (156, 70), (184, 80), (197, 104), (198, 140), (194, 168), (176, 190), (150, 192), (126, 176), (113, 146)]), sk,
              dict(kind="gladki", contrast=0.6 if s["ziarno"] == "lucas" else 0.25, edge=2))]
    if s["fryzura"] in ("boki", "lysy", "czub"):  # odsłonięte, okrągłe czoło
        glowa.append((E(154, 92, 43, 35), sk, dict(kind="gladki", contrast=0.6, cien=0)))
    if s["broda"] == "bez_wasow":
        glowa.append((Pk([(110, 142), (120, 138), (132, 160), (150, 180), (176, 186), (197, 180), (194, 194), (172, 209), (146, 208), (124, 193), (112, 168)]), wl, dict(edge=2, rough=2.0)))
    elif s["broda"]:
        glowa.append((Pk(BRODA), wl, dict(edge=2, rough=2.0 if s["broda"] is True else 1.2)))
    glowa.append((Pk([(188, 112), (199, 126), (211, 146), (203, 154), (186, 153)]), sh(sk, 1.02), dict(kind="gladki", contrast=0.6)))
    if s["broda"] in (True, "krotka") or s["wasy"]:
        glowa.append((Pk([(160, 160), (186, 152), (207, 155), (206, 165), (186, 165), (164, 170)]), sh(wl, 1.12), dict(edge=1, rough=1.8)))
    glowa.append((_wlosy(s, True), wl, dict(edge=2, rough=1.8)))
    KL._przyklej(im, KL.sklej(FIG_W, FIG_H, glowa, seed + 131), 0, 0)
    jas, ciem = sh(wl, 1.9) + (150,), sh(wl, 0.5) + (160,)
    if s["siwizna"]:
        jas = KL.mix(sh(wl, 1.9), (224, 222, 216), s["siwizna"]) + (190,)
    _w_ksztalcie(im, KL.M(_wlosy(s, True), _wlosy(s, False)), lambda d: (
        _kosmyki(d, [(x, y, 150 - x * 0.6) for x, y, _ in WLOSY_PRZOD + WLOSY_TYL[:3]], jas, 70, 13, seed),
        _kosmyki(d, [(x, y, 150 - x * 0.6) for x, y, _ in WLOSY_PRZOD + WLOSY_TYL[:3]], ciem, 60, 14, seed + 1)))
    if s["broda"] in (True, "krotka"):
        _w_ksztalcie(im, Pk(BRODA), lambda d: (_kosmyki(d, [(120, 160, 70), (136, 176, 75), (156, 182, 90), (178, 180, 100), (192, 170, 100)], jas, 60, 11, seed + 2),
                                               _kosmyki(d, [(120, 160, 70), (136, 176, 75), (156, 182, 90), (178, 180, 100)], ciem, 46, 12, seed + 3)))
    if s["nakrycie"]:  # po kosmykach: włosy nie rysują się na czapce
        KL._przyklej(im, KL.sklej(FIG_W, FIG_H, _nakrycie(s, True), seed + 151), 0, 0)
    rum = Image.new("L", im.size, 0)
    ImageDraw.Draw(rum).ellipse([163, 138, 189, 153], fill=58)
    cz = Image.new("RGBA", im.size, (222, 104, 88, 0))
    cz.putalpha(rum.filter(ImageFilter.GaussianBlur(5)))
    im.alpha_composite(cz)
    if twarz:
        _twarz(im, s)
    if skaluj and s["szer"] != 1.0:
        im = im.resize((round(FIG_W * s["szer"]), FIG_H), Image.LANCZOS)
    return im


OCZY = ((146, 126), (181, 125))


def _twarz(im, s, mina="neutral", oczy="otwarte", usta=None):
    """Brwi, oczy (ciemna kropka i powieka, bez białek), okulary i usta. Miny: MINY; usta="mowi" otwiera je w mowie."""
    ss = 3  # rysowane trzy razy większe: gładkie kreski na zbliżeniu
    w = Image.new("RGBA", (120 * ss, 130 * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(w)
    q = lambda *p: [((x - 104) * ss, (y - 84) * ss) for x, y in p]  # noqa: E731
    kr = lambda pts, kol, wd: d.line(q(*pts), fill=kol, width=int(wd * ss), joint="curve")  # noqa: E731
    el = lambda x, y, rx, ry, **kw: d.ellipse(q((x - rx, y - ry), (x + rx, y + ry)), **kw)  # noqa: E731
    ink = TUSZ + (245,)
    brew = sh(s["wlosy"], 0.75) + (250,)
    if s["okulary"]:
        op = s["oprawki"] + (250,)
        for cx, cy in OCZY:
            if s["okulary"] == "okragle":
                d.ellipse(q((cx - 13, cy - 11), (cx + 13, cy + 15)), outline=op, width=int(2.6 * ss), fill=(214, 232, 236, 34))
                continue
            if s["okulary"] == "ciemne":
                d.rounded_rectangle(q((cx - 15, cy - 11), (cx + 15, cy + 13)), radius=8 * ss, outline=op, width=int(3 * ss), fill=(40, 36, 44, 250))
                continue
            d.rounded_rectangle(q((cx - 15, cy - 13), (cx + 15, cy + 16)), radius=11 * ss, outline=op, width=int(3.4 * ss), fill=(214, 232, 236, 34))
            kr([(cx - 9, cy + 9), (cx - 2, cy - 7)], (255, 255, 255, 60), 2.4)
        kr([(161, 124), (166, 124)], op, 3.4)
        kr([(131, 122), (112, 126)], op, 3.0)
    brwi = {"neutral": (0, 0), "radosc": (-4, 0), "zdziwienie": (-10, 0), "zlosc": (4, 7), "strach": (-7, -7), "placz": (-3, -6), "zmeczenie": (2, -4)}[mina]
    ciemne = s["okulary"] == "ciemne"
    for n, (cx, cy) in enumerate(OCZY):
        dy, skos = brwi  # skos > 0: wewnętrzny koniec niżej (złość); < 0: wyżej (lęk)
        x0, x1 = cx - 11, cx + 9
        yl, yr = cy - 17 + dy + (0 if n == 0 else skos), cy - 17 + dy + (skos if n == 0 else 0)
        kr([(x0, yl), ((x0 + x1) / 2, (yl + yr) / 2 - (3 if skos == 0 else 0)), (x1, yr)], brew, 5)
        if ciemne:
            kr([(cx - 9, cy + 7), (cx - 3, cy - 6)], (255, 255, 255, 110), 2.4)
        elif oczy == "zamkniete" and mina != "placz":
            kr([(cx - 7, cy + 1), (cx, cy + 5), (cx + 7, cy + 1)], ink, 2.8)
        elif mina == "radosc":
            kr([(cx - 7, cy + 4), (cx, cy - 3), (cx + 7, cy + 4)], ink, 3)
        elif mina == "placz":
            kr([(cx - 7, cy - 1), (cx, cy + 3), (cx + 7, cy - 1)], ink, 3)
            kr([(cx, cy + 8), (cx - 1, cy + 24)], (112, 166, 220, 235), 3.4)
        else:
            r_ = {"zdziwienie": 5.4, "strach": 5.6}.get(mina, 4.4)
            el(cx + 1, cy + 2, r_, r_ + 0.6, fill=ink)
            el(cx + 2.4, cy + 0.2, 1.3, 1.3, fill=(250, 244, 232, 235))  # błysk w oku, nie białko
            pow_ = {"zdziwienie": -7, "strach": -8, "zmeczenie": 1, "zlosc": -1}.get(mina, -3.5)
            kr([(cx - 8, cy + pow_ + 1), (cx + 1, cy + pow_ - 0.6), (cx + 8, cy + pow_ + 1.4)], ink, 2.6)
    kr([(203, 153), (194, 155)], sh(s["skora"], 0.62) + (190,), 2.0)  # cień pod nosem
    ux, uy = 187, 172
    war = (178, 92, 82, 245)
    if usta == "mowi":
        el(ux, uy + 1, 7.5, 6, fill=(72, 24, 26, 250), outline=war, width=2 * ss)
    elif mina in ("zdziwienie", "strach"):
        el(ux + 1, uy + 2, 5.5, 7, fill=(72, 24, 26, 250), outline=war, width=2 * ss)
    elif mina == "radosc":
        d.chord(q((ux - 13, uy - 11), (ux + 11, uy + 10)), 8, 172, fill=(72, 24, 26, 250), outline=war, width=2 * ss)
    elif mina in ("zlosc", "placz"):
        kr([(ux - 10, uy + 4), (ux, uy - 1), (ux + 9, uy + 4)], war, 3.4)
    elif mina == "zmeczenie":
        kr([(ux - 9, uy + 2), (ux + 8, uy + 3)], war, 3.0)
    else:
        kr([(ux - 9, uy), (ux, uy + 2), (ux + 9, uy - 1)], war, 3.2)
    im.alpha_composite(w.resize((120, 130), Image.LANCZOS), (104, 84))
    return im


def _z_rantem(img, rim=2):
    """Grubość papieru nałożona na cały arkusz przed pocięciem na głowę i tułów (szyja bez szwu)."""
    a = np.asarray(img.convert("RGBA")).astype(np.float32) / 255.0
    al, rgb = a[..., 3], a[..., :3].copy()
    hi = np.clip(al - np.roll(al, (rim, rim), (0, 1)), 0, 1)[..., None]
    lo = np.clip(al - np.roll(al, (-rim, -rim), (0, 1)), 0, 1)[..., None]
    rgb = (rgb + (np.array([1.0, 0.95, 0.84], np.float32) - rgb) * hi * 0.55) * (1 - 0.45 * lo)
    return Image.fromarray((np.dstack([np.clip(rgb, 0, 1), al]) * 255 + 0.5).astype(np.uint8), "RGBA")


def _wiersze(img, od, do):
    im = img.copy()
    a = np.asarray(im.getchannel("A")).copy()
    a[:max(0, od)] = 0
    a[do:] = 0
    im.putalpha(Image.fromarray(a))
    return im


def _ramie_img(s):
    g = s["rekaw"] or s.get("kurtka") or s["gora"]
    rek = KL.M(E(55, 27, 24, 22), Pk([(32, 24), (78, 24), (75, 200), (35, 200)]))
    if s["podwiniete"]:  # rękaw do łokcia, dalej skóra
        rek = KL.M(E(55, 27, 24, 22), Pk([(32, 24), (78, 24), (76, 138), (34, 138)]))
        im = KL.sklej(RAMIE_W, RAMIE_H, [(Pk([(39, 118), (71, 118), (69, 212), (43, 212)]), s["skora"], dict(kind="gladki", contrast=0.6, edge=1)), (rek, g, dict(edge=2, shade=0.16)), (Pk([(31, 122), (79, 122), (78, 142), (32, 142)]), sh(g, 0.9), dict(edge=1))], 41 + sum(g))
    else:
        im = KL.sklej(RAMIE_W, RAMIE_H, [(rek, g, dict(edge=2, shade=0.16))], 41 + sum(g))
    if s["paski"] and not s.get("kurtka"):
        _w_ksztalcie(im, rek, lambda d: [d.rectangle([x, 0, x + 6, 205], fill=tuple(s["paski"]) + (170,)) for x in range(36, 80, 17)] if s["stroj"] == "pizama"
                     else [d.rectangle([0, y, RAMIE_W, y + 10], fill=tuple(s["paski"]) + (220,)) for y in range(44, 120, 28)])
    if s["krata"]:
        _w_ksztalcie(im, rek, lambda d: _krata(d, RAMIE_W, 205, s["krata"], x0=2))
    dl = [(E(68, 222, 8, 13), sh(s["skora"], 0.92), dict(kind="gladki", contrast=0.6)),
          (KL.M(E(56, 230, 17, 18), R(43, 206, 68, 226)), s["skora"], dict(kind="gladki", contrast=0.6, edge=1)),
          *([] if s["podwiniete"] else [(Pk([(33, 188), (77, 188), (78, 208), (32, 208)]), sh((s["spod"] or (244, 240, 230)) if s["stroj"] == "garnitur" else g, 0.96 if s["stroj"] == "garnitur" else 0.84), dict(edge=1))])]
    KL._przyklej(im, KL.sklej(RAMIE_W, RAMIE_H, dl, 57 + sum(g)), 0, 0)
    dd = ImageDraw.Draw(im)
    for x in (50, 57, 64):  # palce
        dd.line([(x, 236), (x + 1, 246)], fill=sh(s["skora"], 0.7) + (170,), width=2)
    if s["szer"] != 1.0:
        im = im.resize((round(RAMIE_W * s["szer"]), RAMIE_H), Image.LANCZOS)
    return im


@KL.klocek
def _arkusz(key, opis, co):
    """Arkusz lalki z pamięci na dysku: opis (kolory, broda, krata) wchodzi do klucza."""
    s = spec(key)
    return _ramie_img(s) if co == "reka" else _korpus_img(s, twarz=False, skaluj=False)


class Figura:
    """Wycinki lalki dla uklad.Uklad.lalka: tułów (stojący, siedzący), głowa w minach, ręka."""

    def __init__(self, key):
        s = spec(key)
        self.key, self.s = key, s
        op = repr(sorted(s.items())) + _KOD
        self._baza = _arkusz(key, op, "korpus")
        arm = _arkusz(key, op, "reka")
        self.arm = Sprite(arm, f"gw-reka-{key}", rim=2, clean=False, crop=False)
        k = s["szer"]
        self.cw, self.ch = round(FIG_W * k), FIG_H
        self.stopa, self.wys = STOPA, STOPA - CZUBEK
        self.bark = {n: (FIG_W * k / 2 + (x - FIG_W / 2) * k, y) for n, (x, y) in BARK.items()}
        self.aw, self.ah = arm.size
        self.zawias = (RAMIE_ZAWIAS[0] * k + (self.aw - RAMIE_W * k) / 2, RAMIE_ZAWIAS[1])
        self.dlon = DLON[1] - RAMIE_ZAWIAS[1]
        self._tulow, self._glowy, self._nogi = {}, {}, None

    def _szer(self, im):
        k = self.s["szer"]
        return im if k == 1.0 else im.resize((round(im.size[0] * k), im.size[1]), Image.LANCZOS)

    def tulow(self, siedzi=False):
        if siedzi not in self._tulow:
            im = _wiersze(_z_rantem(self._szer(self._baza)), SZYJA_V - 2, BIODRO + 10 if siedzi else FIG_H)
            self._tulow[siedzi] = Sprite(im, f"gw-tulow-{self.key}-{int(siedzi)}", rim=0, clean=False, crop=False)
        return self._tulow[siedzi]

    def glowa(self, mina="neutral", oczy="otwarte", usta=None):
        kl = (mina, oczy, usta)
        if kl not in self._glowy:
            im = _twarz(self._baza.copy(), self.s, mina, oczy, usta)
            im = _wiersze(_z_rantem(self._szer(im)), 0, SZYJA_V + 2)
            q = self.s["glowa_sk"]
            if q != 1.0:  # dziecko: większa głowa, obrót i skala wokół szyi
                sx = im.size[0] / 2
                im = im.transform(im.size, Image.AFFINE, (1 / q, 0, sx - sx / q, 0, 1 / q, SZYJA_V - SZYJA_V / q), Image.BICUBIC)
            self._glowy[kl] = Sprite(im, f"gw-glowa-{self.key}-{mina}-{oczy}-{usta}", rim=0, clean=False, crop=False)
        return self._glowy[kl]

    @property
    def nogi(self):
        if self._nogi is None:
            self._nogi = Sprite(_wiersze(_z_rantem(self._szer(self._baza)), BIODRO, FIG_H), f"gw-nogi-{self.key}", rim=0, clean=False, crop=False)
        return self._nogi


_KOD = __import__("hashlib").sha1(Path(__file__).read_bytes()).hexdigest()[:10]  # zmiana rysunku lalki unieważnia arkusze


@lru_cache(None)
def figura(key):
    return Figura(key)


# uklad.py czyta stąd meble i rekwizyty zestawu; ten film ma wszystkie z klocków (miejsca/*.py, rejestr U.rejestruj_mebel)
MEBLE = {}


def mebel(key):
    raise KeyError(key)


rek = rek_img = mebel
