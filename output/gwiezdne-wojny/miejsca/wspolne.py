"""Wspólne narzędzia miejsc filmu (szybka pracownia, Podręcznik rozdz. 15) i motyw przewodni: czerwona okładka
z naklejką numeru, maszynopis i pieczątka REJECTED.

Każde miejsce to jeden plik: `scena(st, t, …)` buduje dekorację (warianty w tym samym pliku), a `s_<klucz>(st, w, t, T)`
gra w niej ujęcie. Układ wnętrza, meble i najazd są przejęte z filmu o firmie NVIDIA.
"""
import functools
import hashlib
import inspect
import math
import re
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
sys.path.insert(0, str(FILM))
sys.path.insert(0, str(FILM.parent / "pracownia"))
sys.path.insert(0, str(FILM.parents[1] / "docs/filmy/gwiezdne-wojny/ujecia"))
sys.path.append(str(FILM.parent / "pierwszy-cesarz"))

import numpy as np  # noqa: E402
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont  # noqa: E402

import aktor as A  # noqa: E402
import klocki as KL  # noqa: E402
import scena as SW  # noqa: E402
import uklad as U  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_gw as J  # noqa: E402
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia  # noqa: E402
from papier import CX, CY, H, W, Cam, clamp, noise  # noqa: E402,F401
from scena import P, RAMPA, STOPY, kreski, kurz, podpis, rampa, swiatlo  # noqa: E402,F401

KL.ustaw(FILM / "build" / "klocki", "gw")


# ---------- pamięć klocków widzi też to, z czego klocek jest złożony ----------
_klocek0 = getattr(KL, "_klocek_zwykly", KL.klocek)
KL._klocek_zwykly = _klocek0  # przeładowanie modułu w podglądzie nie owija dwa razy


def _nazwy(kod):
    """Nazwy użyte w kodzie funkcji, razem z funkcjami w środku."""
    return set(kod.co_names).union(*(_nazwy(c) for c in kod.co_consts if hasattr(c, "co_names")))


def _zaleznosci(fn, byly):
    """Źródła funkcji filmu i stałe, z których korzysta fn (przechodnio)."""
    out = []
    for n in sorted(_nazwy(fn.__code__)):
        v = fn.__globals__.get(n)
        f = inspect.unwrap(v) if callable(v) else None
        if isinstance(v, (int, float, str, tuple, list, dict)):
            out.append(f"{n}={v!r}")
        elif inspect.isfunction(f) and f not in byly and str(FILM) in f.__code__.co_filename:
            byly.add(f)
            out += [inspect.getsource(f)] + _zaleznosci(f, byly)
    return out


def _klocek(fn):
    """KL.klocek z kluczem, który zmienia się także po zmianie klocka albo stałej użytej w środku. Bez tego kartka złożona
    z innej kartki zostawała w pamięci w starej wersji (ujęcie 81, 23.12.2026)."""
    skrot = []

    @functools.wraps(fn)
    def rysuj(*a, _skrot=None, **kw):
        return fn(*a, **kw)
    zapamietany = _klocek0(rysuj)

    @functools.wraps(fn)
    def wrap(*a, **kw):
        if not skrot:  # dopiero przy rysowaniu: moduł jest już cały wczytany
            skrot.append(hashlib.sha1("\n".join(_zaleznosci(fn, {fn})).encode()).hexdigest()[:10])
        return zapamietany(*a, _skrot=skrot[0], **kw)
    return wrap


KL.klocek = _klocek

# ---------- układ wnętrza w kadrze wzorcowym 1280 × 720 ----------
SC_X0, SC_Y0, SC_W, SC_H = -400, -300, 2080, 1020  # arkusz ściany: x od -400 do 1680, y od -300 do 720
POD_Y = 598  # górna krawędź podłogi (plan P.droga)
P_SC = U.RZEDY_WNETRZA["sciana"]
P_WIDOK = P_SC - 0.07
P_DEKO = P_SC + 0.004
P_LALKI = U.RZEDY_WNETRZA["lalki"]
P_PRZOD = U.RZEDY_WNETRZA["przod"]
RZEDY = dict(U.RZEDY_WNETRZA, za_meblem=P_LALKI - 0.015)

_UJ = {u[2]: u for u in ujecia()}


def uk(st, t):
    u = getattr(st, "uklad", None)
    return u if u is not None and u.st is st else U.Uklad(st, t, RZEDY)


def lalka(st, t, nazwa, key, x, h=330, **kw):
    return uk(st, t).lalka(nazwa, key, x, h, **kw)


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def sl(klucz, slowo, n=1):
    """Chwila (s od początku ujęcia) wypowiedzenia `slowo` z nagrania albo tempa rozpiski."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    ws = [_n(s) for s in slowa_kwestii(kwestia(_UJ[klucz][7]))]
    cel = _n(slowa_kwestii(slowo)[0])
    trafy = [i for i, s in enumerate(ws) if s.startswith(cel)]
    if not trafy:  # literówka w słowie albo zmieniona kwestia: głośny błąd zamiast cichego środka ujęcia
        raise ValueError(f"{klucz}: w kwestii nie ma słowa „{slowo}”")
    i = trafy[min(n, len(trafy)) - 1]
    real = slowa_nagrania(_UJ[klucz][7])
    if real and len(real) == len(ws):
        return start + real[i]
    return start + dl * i / max(1, len(ws))


def koniec_kw(klucz):
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl


def sciana(st, img, p=P_SC, x0=SC_X0, y0=SC_Y0):
    st.put(KL.spr("sciana", img, rim=0, crop=False, pad=0), x0, y0, p, w=img.size[0], anchor=(0, 0), shadow=None)


def okno(st, prost, rama, widok, p=P_SC, dx=0.0):
    """Okno w otworze ściany: widok na dalszym planie (z zapasem na paralaksę), rama w otworze."""
    x0, y0, x1, y1 = prost
    st.put(KL.spr("widok", widok, rim=0, crop=False, pad=0), (x0 + x1) / 2 + dx, (y0 + y1) / 2, P_WIDOK, w=widok.size[0],
           anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("rama", rama, rim=2, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, p + 0.002, w=x1 - x0,
           anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.4))


def podloga(st, img, y=POD_Y):
    st.put(KL.spr("podloga", img, rim=0, crop=False, pad=0), CX, y, P.droga, w=img.size[0], anchor=(0.5, 0.0), shadow=None)


def lampa(st, t, x, img, h=150, y=-30, seed=760, swiatlo_=(1.0, 0.86, 0.56), alpha=0.26, w_swiatla=460, p=None):
    """Lampa wisząca na kablu (kołysze się lekko) i jej światło (dodawane)."""
    p = P_SC + 0.03 if p is None else p
    Z0.hang(st, KL.spr("lampa", img), x, y, p, 1.0, t, seed, h=h, drop=200, sway=0.5, string=False)
    st.put(J.glow(), x, y + h * 0.92, p + 0.002, w=w_swiatla, anchor=(0.5, 0.5), mode="add", alpha=alpha, shadow=None,
           tint=swiatlo_)


def deko(st, nazwa, img, x, y, h=None, w=None, p=P_DEKO, anchor=(0.5, 0.0), rot=0.0, rim=2, cien=(2, 4, 5, 0.42),
         napisy=True, oprocz=()):
    """Rzecz na ścianie albo przy niej (obraz, tablica, plakat, zegar, regał): wpis w układzie jako dekoracja.
    napisy — każdy napis narysowany w klocku (KL.napis) dostaje kontrolę „cały i odsłonięty” (Wytyczne 1.36);
    False — dekoracja bez napisów do czytania (tło, wzór); oprocz — obiekty, które zasłaniają napis celowo."""
    u = uk(st, st.t)
    kw = dict(h=h) if h else dict(w=w or img.size[0])
    spr = KL.spr(nazwa, img, rim=rim)
    u.put(nazwa, spr, x, y, p, "dekoracja", anchor=anchor, rot=rot, shadow=cien, **kw)
    if napisy:
        for x0, y0, x1, y1, txt in KL.napisy(img):
            a = ark(nazwa, img)
            u.napis(nazwa, a.ulamek(x0, y0) + a.ulamek(x1, y1), txt, oprocz)


def y_siedzi(key, h, y_siedziska):
    """Linia stóp lalki siedzącej (korpus bez nóg), przy której biodro leży na wysokości y_siedziska."""
    f = J.figura(key)
    return y_siedziska + (f.stopa - J.BIODRO) * h / f.wys


def wstaje(key, t, t0, y_siedziska, h=312, dl=0.3, nogi=False):
    """Lalka wstaje z siedziska w chwili t0: słownik y/siedzi/nogi do lalki (**wstaje(...)); przed t0 siedzi.
    nogi — siedząca ma nogi zwieszone do podłogi (False: biodra zasłania przód siedziska, stolik albo lada)."""
    k = A.gladko(A.okno(t, t0, t0 + dl))
    ys = y_siedzi(key, h, y_siedziska)
    siedzi = k < 0.5
    return dict(y=ys + (STOPY - ys) * k, siedzi=siedzi, nogi=STOPY if (siedzi and nogi) else None)


def mebel(st, t, nazwa, key, klocek, x, h, rzad="przod", glebia=0.0, y=STOPY):
    """Mebel z klocka (arkusz, powierzchnie) na podłodze sceny: rejestr w układzie, wysuwa się jak każdy mebel."""
    img, pows = klocek
    U.rejestruj_mebel(key, img, pows)
    return uk(st, t).mebel(nazwa, key, x, h, y=y, rzad=rzad, glebia=glebia)


_ARK = {}


def ark(nazwa, img):
    """Rzecz z klocka jako arkusz układu (chwyt, dno, środek liczone z arkusza)."""
    k = (nazwa, id(img))
    if k not in _ARK:
        _ARK[k] = U.Ark(KL.spr(nazwa, img), img)
    return _ARK[k]


def rzecz(st, t, nazwa, img, x, y, h, p, anchor=(0.5, 1.0), rot=0.0, sx=1.0, z=0.0, **kw):
    """Rzecz z klocka w (x, y) planu p (kotwica jako ułamek arkusza): wpis w układzie jako rzecz."""
    u = uk(st, t)
    u.put(nazwa, KL.spr(nazwa, img), x, y, p, "rzecz", h=h, anchor=anchor, rot=rot, sx=sx, z=z, **kw)


def na_meblu(st, t, nazwa, img, mebel_n, fu, h, pow_="blat", **kw):
    """Rzecz z klocka stoi na powierzchni mebla (dno na blacie, bez szpary)."""
    return uk(st, t).na(nazwa, ark(nazwa, img), mebel_n, pow_, fu, h, **kw)


def w_dloni(st, t, nazwa, img, szk, chwyt, h, rot=0.0, reka="przod", z=0.08, napis=True, **kw):
    """Rzecz z klocka w dłoni: punkt chwytu (ułamek arkusza) w dłoni lalki. napis — rzecz z napisem nie odbija się
    lustrzanie, gdy lalka patrzy w lewo (czytelny HYDRO BILL, GTX 580); chwyt przechodzi na drugą stronę arkusza."""
    if szk is None:
        return None
    u = uk(st, t)
    hx, hy = szk[reka]["dlon"]
    fl = szk["flip"]
    lustro = napis and fl < 0
    kotw = ((1 - chwyt[0]) if lustro else chwyt[0], chwyt[1])
    u.put(nazwa, KL.spr(nazwa, img), hx, hy, szk["p"] + 0.002, "rzecz", h=h, anchor=kotw, rot=rot * (1 if fl >= 0 else -1),
          sx=1.0 if napis else fl, z=z, **kw)
    u.dotyka(nazwa, (hx, hy, szk["p"]), f"{nazwa}: w dłoni", 3.0)
    return hx, hy


def kadr(st, t, T, typ="PO", mnoznik=1.0, **kw):
    """Kamera A.kadr z dokładnym powiększeniem: mnoznik rozszerza typ planu (miejsca tego filmu mają różną skalę)."""
    r = A.kadr(st, t, T, typ, **kw)
    if mnoznik != 1.0:
        c = st.cam
        st.cam = Cam(x=c.x, y=c.y, m=c.m * mnoznik, pf=c.pf, truck=c.truck, dx=c.dx, dy=c.dy, trucky=0.0)
    return r


def najazd(st, t, t0, cel, p, m=2.6, dl=0.3, t1=None, dl1=0.45):
    """Szybki najazd na szczegół albo twarz (ocena 16.12.2026: „brakuje zbliżeń na emocje/detale… szybszych najazdów
    w kluczowych momentach”; drobne napisy „za drobne na ekran telefonu… bez szybkiego najazdu kamery”).
    Wołać PO A.kadr: od t0 w `dl` s kamera doskakuje (szybki start, miękkie hamowanie) do punktu `cel` planu `p`
    z powiększeniem `m` (plan Z = 1,72, D = 2,2); od t1 (opcjonalnie) wraca do kadru z A.kadr w `dl1` s."""
    k = 1.0 - (1.0 - A.okno(t, t0, t0 + dl)) ** 3
    if t1 is not None:
        k *= 1.0 - A.gladko(A.okno(t, t1, t1 + dl1))
    if k <= 0.0:
        return 0.0
    c = st.cam
    st.cam = Cam.mix(c, Cam(x=cel[0], y=cel[1], m=m, pf=p, truck=c.truck, dx=0.35 * c.dx, dy=0.35 * c.dy), k)
    st.focus = st.cam.pf
    return k


def twarz(szk):
    """Środek twarzy lalki (oczy–nos) w kadrze wzorcowym i jej plan: cel dla najazd()."""
    x, y = (szk.get("punkt_g") or szk["punkt"])(162, 130)
    return (x, y), szk["p"]


# =====================================================================================================================
# MOTYW PRZEWODNI: maszynopis, okładka, naklejka z numerem, pieczątka REJECTED
# =====================================================================================================================
MASZYNA = str(FILM / "fonty" / "SpecialElite.ttf")  # Special Elite, licencja Apache 2.0 (fonty/LICENCJA-specialelite.txt)
CZERWIEN, CZERWIEN_CIEN = (163, 38, 42), (112, 24, 30)
ZLOTO, BIEL, GRANAT, INKAUST = (208, 162, 76), (241, 233, 214), (31, 42, 68), (38, 34, 36)
STEMPEL = (194, 38, 46)


@lru_cache(None)
def czcionka(sz):
    return ImageFont.truetype(MASZYNA, int(sz))


def pisz(d, xy, txt, sz, kol=INKAUST, anchor="mm"):
    """Napis czcionką maszyny na arkuszu klocka; jego prostokąt trafia do kontroli napisów jak KL.napis()."""
    f = czcionka(sz)
    d.text(xy, txt, font=f, fill=tuple(kol[:3]) + ((kol[3],) if len(kol) > 3 else (255,)), anchor=anchor)
    if KL._NAPISY and txt.strip():
        KL._NAPISY[-1].append((*d.textbbox(xy, txt, font=f, anchor=anchor), txt, tuple(d.im.size)))


def _przetarcie(size, seed, sila=0.55, ziarno=3):
    """Maska starego tuszu: gdzieniegdzie prześwituje papier (0..255)."""
    r = np.random.default_rng(seed)
    w, h = size
    a = r.normal(0, 1, (h // ziarno + 2, w // ziarno + 2)).astype(np.float32)
    b = r.normal(0, 1, (h // 28 + 2, w // 28 + 2)).astype(np.float32)
    n = np.asarray(Image.fromarray(a).resize((w, h), Image.BICUBIC)) * 0.6 + np.asarray(Image.fromarray(b).resize((w, h), Image.BICUBIC)) * 0.8
    return Image.fromarray((np.clip(1.15 - sila * np.clip(n, 0, 2), 0.12, 1) * 255).astype(np.uint8))


def tusz(im, sila=0.5, seed=1):
    """Przeciera tusz całego arkusza (litery, odcisk pieczątki)."""
    im.putalpha(ImageChops.multiply(im.getchannel("A"), _przetarcie(im.size, seed, sila)))
    return im


@KL.klocek
def litera(ch, sz=120, mocno=False, kol=INKAUST, seed=0):
    """Jedna litera uderzona czcionką: przetarty tusz; mocno — cięższe uderzenie (grubsza i ciemniejsza)."""
    w, h = int(sz * 0.9), int(sz * 1.25)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = czcionka(sz)
    if mocno:
        d.text((w / 2, h * 0.78), ch, font=f, fill=(20, 16, 20, 255), anchor="ms", stroke_width=max(1, int(sz * 0.022)), stroke_fill=(20, 16, 20, 255))
    else:
        d.text((w / 2, h * 0.78), ch, font=f, fill=tuple(kol) + (255,), anchor="ms")
    return tusz(im, 0.22 if mocno else 0.42, seed + ord(ch[0]))


@KL.klocek
def odcisk(txt="REJECTED", w=360, kol=STEMPEL, seed=5, tlo=False):
    """Odcisk pieczątki: podwójna ramka, gruby napis, nierówny tusz. tlo — kremowy podkład (czytelny na czerwonej okładce)."""
    h = int(w * 0.32)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    g = max(3, w // 46)
    d.rounded_rectangle([g, g, w - g, h - g], radius=h // 7, outline=kol + (245,), width=g)
    d.rounded_rectangle([g * 2.6, g * 2.6, w - g * 2.6, h - g * 2.6], radius=h // 10, outline=kol + (225,), width=max(1, g // 3))
    sz = h * 0.62
    while KL.font(sz, 900).getlength(txt) > w - g * 9:
        sz -= 1
    KL.napis(d, (w / 2, h / 2 + 1), txt, sz, kol + (245,), waga=900)
    if tlo:
        pod = KL.sklej(w, h, [(KL.P([(2, 4), (w - 4, 1), (w - 1, h - 5), (4, h - 2)]), (246, 236, 214), dict(kind="gladki", edge=1, contrast=0.6))], seed)
        pod.alpha_composite(tusz(im, 0.25, seed))
        return pod
    return tusz(im, 0.42, seed)


@KL.klocek
def stempel(w=230, seed=9):
    """Drewniana pieczątka od przodu: gałka, toczona rączka, mosiężna obrączka, podstawa z gumą. Dno arkusza = guma."""
    h = int(w * 1.16)
    dr, ms = (126, 74, 44), (188, 146, 72)
    parts = [(KL.R(w * 0.45, h * 0.2, w * 0.55, h * 0.5), KL.sh(dr, 0.9), dict(edge=1)),
             (KL.E(w / 2, h * 0.15, w * 0.17, h * 0.14), dr, dict(edge=2, shade=0.2)),
             (KL.P([(w * 0.42, h * 0.3), (w * 0.58, h * 0.3), (w * 0.64, h * 0.6), (w * 0.36, h * 0.6)]), dr, dict(edge=2)),
             (KL.R(w * 0.34, h * 0.57, w * 0.66, h * 0.63), ms, dict(kind="gladki", edge=1)),
             (KL.P([(w * 0.08, h * 0.64), (w * 0.92, h * 0.64), (w * 0.99, h * 0.9), (w * 0.01, h * 0.9)]), KL.sh(dr, 0.78), dict(edge=2, shade=0.2)),
             (KL.R(w * 0.03, h * 0.89, w * 0.97, h * 0.99), STEMPEL, dict(kind="gladki", edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: (d.ellipse([w * 0.43, h * 0.07, w * 0.48, h * 0.13], fill=(240, 214, 170, 150)),
                                     d.line([(w * 0.12, h * 0.72), (w * 0.88, h * 0.72)], fill=(236, 200, 150, 90), width=3)))


def stempluje(st, t, t0, nazwa, x, y, p, w=230, rot=0.0, skad=560, seed=9, wraca=0.34, z=0.6, nitka=True):
    """Pieczątka spada z góry na (x, y — dół gumy), uderza w chwili t0 i odjeżdża w górę. Zwraca True od uderzenia."""
    if t < t0 - 0.16 or t > t0 + 0.08 + wraca:
        return t >= t0
    if t < t0:
        dy = -skad * (1 - A.okno(t, t0 - 0.16, t0)) ** 1.0
    elif t < t0 + 0.08:
        dy = 0.0
    else:
        dy = -skad * A.gladko(A.okno(t, t0 + 0.08, t0 + 0.08 + wraca)) ** 1.3
    zg = 1.0 - 0.12 * A.puls(t, t0 - 0.01, 0.02, 0.03, 0.05)
    im = stempel(230, seed)
    u = uk(st, t)
    with u.obiekt(nazwa, "rzecz", p=p):
        st.put(KL.spr("stempel", im), x, y + dy, p, w=w, anchor=(0.5, 0.995), rot=rot, sy=zg, shadow=(7, 10, 9, 0.45), z=z, blur=0 if abs(dy) < 60 else None)
        if nitka:
            st.line([(x, -240), (x + 2, y + dy - w * 1.1)], p, width=1.4, color=(70, 56, 44), alpha=0.75, z=z - 0.01)
    return t >= t0


@KL.klocek
def naklejka(txt, w=300, h=130, seed=21, kol=BIEL, rozmiar=None):
    """Papierowa naklejka z numerem: ręcznie przycięta, numer z maszyny, cień kleju przy brzegu."""
    im = KL.sklej(w, h, [(KL.P([(3, 6), (w * 0.4, 2), (w - 4, 5), (w - 2, h * 0.5), (w - 6, h - 5), (w * 0.55, h - 2), (5, h - 6), (2, h * 0.45)]), kol,
                          dict(kind="gladki", edge=2, contrast=0.7, rough=1.8))], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(14):
            x, y = r.uniform(8, w - 8), r.uniform(8, h - 8)
            d.line([(x, y), (x + r.uniform(-14, 14), y + r.uniform(-5, 5))], fill=(190, 172, 136, 70), width=1)
    KL.warstwa(im, rys)
    lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
    pisz(ImageDraw.Draw(lit), (w / 2, h * 0.56), txt, rozmiar or h * 0.72, (30, 26, 30))
    im.alpha_composite(tusz(lit, 0.25, seed))
    return im


def pogniec(im, seed=1, contrast=0.8, skala=1.0):
    """Zagniecenia na dużym arkuszu z jednej płytki faktury, bez lustrzanego szwu (płytka 540 × 510 powtarzana na
    okładce wielkości sceny układa się w symetryczne romby). skala > 1: większe fałdy."""
    lum = Z0._lum("gnieciony")
    th, tw = lum.shape
    w, h = im.size
    f = max(w / (tw - 8), h / (th - 8), 1.0) * skala
    r = np.random.default_rng(seed)
    cw, ch = min(tw, w / f), min(th, h / f)
    x0, y0 = r.uniform(0, tw - cw), r.uniform(0, th - ch)
    kaw = Image.fromarray(lum[::int(r.choice([-1, 1])), ::int(r.choice([-1, 1]))].astype(np.float32)).resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    a = np.asarray(im, np.float32).copy()
    a[..., :3] *= (1 + (np.asarray(kaw, np.float32) - 1) * contrast)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


@KL.klocek
def okladka(w=640, h=860, napis="EPISODE", nr_y=0.5, seed=31):
    """Czerwona okładka scenariusza z 1975 r.: gruby karton, ciemny grzbiet, trzy mosiężne nity, złota ramka i EPISODE.
    Numer to osobna naklejka (naklejka()) kładziona przez ujęcie w punkcie (0,54; nr_y)."""
    k = w / 640
    parts = [(KL.P([(4, 6), (w - 6, 3), (w - 3, h - 8), (6, h - 3)]), CZERWIEN, dict(kind="gladki", edge=3, contrast=1.1, shade=0.1)),
             (KL.R(5, 5, 74 * k, h - 5), CZERWIEN_CIEN, dict(kind="gladki", edge=1, contrast=1.1))]
    im = pogniec(KL.sklej(w, h, parts, seed), seed, 0.85)

    def rys(d):
        d.line([(78 * k, 8), (78 * k, h - 8)], fill=(70, 12, 18, 170), width=int(4 * k))
        d.rounded_rectangle([104 * k, 34 * k, w - 34 * k, h - 34 * k], radius=10 * k, outline=ZLOTO + (210,), width=max(2, int(4 * k)))
        d.rounded_rectangle([114 * k, 44 * k, w - 44 * k, h - 44 * k], radius=7 * k, outline=ZLOTO + (130,), width=max(1, int(1.6 * k)))
        for i, (x0, y0, x1, y1) in enumerate(((w * 0.93, 60, w * 0.99, 10), (w * 0.86, h - 6, w * 0.99, h * 0.93), (90, h * 0.7, 150, h * 0.72))):
            d.line([(x0, y0), (x1, y1)], fill=(236, 150, 130, 90), width=2)
        for v in (0.14, 0.5, 0.86):
            x, y, r_ = 40 * k, h * v, 15 * k
            d.ellipse([x - r_ + 3, y - r_ + 4, x + r_ + 3, y + r_ + 4], fill=(40, 10, 12, 150))
            d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(196, 152, 74, 255), outline=(110, 78, 34, 255), width=max(1, int(2 * k)))
            d.ellipse([x - r_ * 0.55, y - r_ * 0.6, x + r_ * 0.1, y], fill=(246, 222, 160, 200))
    KL.warstwa(im, rys)
    if napis:
        lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
        pisz(ImageDraw.Draw(lit), (w * 0.56, h * (nr_y - 0.17 * 640 / 860 * w / 640 * 860 / h)), napis, 92 * k, (246, 226, 180))
        im.alpha_composite(tusz(lit, 0.3, seed))
    return im


@KL.klocek
def kurtyna(w=2200, h=1100, kol=GRANAT, fala=74, fredzla=False, seed=41):
    """Welurowa kurtyna w głębokich fałdach: światło na grzbietach, ciemne doliny, u dołu cięższa."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), kol, dict(kind="gladki", contrast=1.3, rough=0, cien=0))], seed)
    a = np.asarray(im, np.float32).copy()
    x = np.arange(w, dtype=np.float32)
    r = np.random.default_rng(seed)
    faza = np.interp(x, np.linspace(0, w, 14), r.uniform(-1.4, 1.4, 14))
    f1 = 0.5 + 0.5 * np.cos(x / fala * math.pi + faza)
    f2 = 0.5 + 0.5 * np.cos(x / (fala * 0.37) * math.pi + faza * 2.1)
    lum = 0.42 + 0.72 * f1 ** 1.6 + 0.12 * f2
    pion = np.linspace(1.08, 0.72, h, dtype=np.float32)[:, None]
    a[..., :3] *= (lum[None, :] * pion)[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    if fredzla:
        KL._przyklej(im, KL.sklej(w, 40, [(KL.R(0, 0, w, 16), ZLOTO, dict(edge=1)), *[(KL.R(i, 12, i + 7, 38), KL.sh(ZLOTO, 0.8), dict(kind="gladki", cien=0.2))
                                                                                  for i in range(0, w, 11)]], seed + 3), 0, h - 42)
    return im


@KL.klocek
def deski(w=2400, h=260, kol=(96, 62, 44), krok=34, seed=43):
    """Podłoga proscenium w perspektywie: deski coraz szersze ku widzowi, łączenia i sęki."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), kol, dict(kind="gladki", contrast=1.2, rough=0, shade=-0.25, cien=0))], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        cx = w / 2
        for i in range(-30, 31):  # deski zbiegają się ku horyzontowi
            x0, x1 = cx + i * krok * 1.6, cx + i * krok * 2.5
            d.line([(x0, 0), (x1, h)], fill=KL.sh(kol, 0.5) + (190,), width=3)
            d.line([(x0 + 3, 0), (x1 + 4, h)], fill=KL.sh(kol, 1.35) + (70,), width=2)
            v = r.uniform(0.1, 0.9)
            xx, dx = x0 + (x1 - x0) * v, krok * (1.6 + 0.9 * v)
            d.line([(xx, h * v), (xx + dx, h * v)], fill=KL.sh(kol, 0.45) + (200,), width=3)
    return KL.warstwa(im, rys)


def cien_na(st, x, y, w, p, sila=0.5, sy=0.22, z=-0.2):
    """Miękki cień kontaktowy pod rzeczą albo lalką (rzecz nie wisi w powietrzu)."""
    st.put(KL.spr("cień", _cien(), rim=0, crop=False, pad=0), x, y, p, w=w, sy=sy, anchor=(0.5, 0.5), shadow=None, mode="mul", alpha=sila, blur=0, z=z)


@KL.klocek
def _cien(d=256):
    yy, xx = np.mgrid[0:d, 0:d].astype(np.float32)
    r_ = np.sqrt((xx - d / 2) ** 2 + (yy - d / 2) ** 2) / (d / 2)
    a = np.clip(1 - r_, 0, 1) ** 1.3
    return Image.fromarray((np.dstack([np.zeros((d, d, 3), np.float32) + np.array([24, 16, 18], np.float32) / 255, a]) * 255).astype(np.uint8), "RGBA")


def swieci(st, x, y, w, p, alpha=0.3, barwa=(1.0, 0.86, 0.56), sy=1.0, z=0.0, rot=0.0):
    """Poświata dodawana światłem."""
    st.put(J.glow(), x, y, p, w=w, sy=sy, anchor=(0.5, 0.5), mode="add", alpha=alpha, shadow=None, tint=barwa, z=z, rot=rot)


# =====================================================================================================================
# SKRÓTY MIEJSC (akty 1–7)
# =====================================================================================================================
GL = dict(kind="gladki", edge=1)
GL2 = dict(kind="gladki", edge=2)
TLO = dict(kind="gladki", contrast=0.6, rough=0, cien=0)


def klad(st, nazwa, img, x, y, p, w=None, h=None, rodzaj="rzecz", anchor=(0.5, 1.0), cien=(5, 8, 8, 0.42), napis=None, obszar=(0.05, 0.08, 0.95, 0.92),
         oprocz=(), rzad=None, blur=0, rim=2, **kw):
    """Rzecz z klocka pod własną nazwą w układzie: jeden wiersz zamiast obiekt + put + napis. anchor — ułamek arkusza."""
    u = uk(st, st.t)
    with u.obiekt(nazwa, rodzaj, p=p, **(dict(rzad=rzad) if rzad else {})):
        st.put(KL.spr(f"{nazwa} {id(img)}", img, rim=rim, crop=False, pad=0), x, y, p, anchor=anchor, shadow=cien, blur=blur, **(dict(w=w) if w else dict(h=h or img.size[1])), **kw)
    if napis:
        u.napis(nazwa, obszar, napis, oprocz)


def tlo(st, img, x0=-510, y0=-300, p=None, w=None):
    """Tło sceny (ściana, niebo) jednym arkuszem: lewy górny róg w (x0, y0)."""
    p = P_SC if p is None else p
    with uk(st, st.t).obiekt(f"tło {p:.3f} {x0}", "dekoracja", rzad="sciana", p=p):
        st.put(KL.spr(f"tło {id(img)}", img, rim=0, crop=False, pad=0), x0, y0, p, w=w or img.size[0], anchor=(0.0, 0.0), shadow=None)


def spada(t, t0, y0, y1, g=2600.0, odbicie=0.16):
    """Wysokość rzeczy, która spada od t0 z y0 na y1 i raz się odbija. Zwraca (y, chwila uderzenia)."""
    d = math.sqrt(2 * abs(y1 - y0) / g)
    if t <= t0:
        return y0, t0 + d
    if t < t0 + d:
        return y0 + (y1 - y0) * ((t - t0) / d) ** 2, t0 + d
    q = A.okno(t, t0 + d, t0 + d + 0.28)
    return y1 - (y1 - y0) * odbicie * math.sin(math.pi * q), t0 + d


def lisc(t, t0, x0, y0, x1, y1, dl=0.9, seed=0):
    """Kartka opada jak liść: (x, y, obrót, ściśnięcie w pionie)."""
    q = A.okno(t, t0, t0 + dl)
    e = q * q * (3 - 2 * q)
    zan = (1 - q) * math.sin(q * 13 + seed)
    return x0 + (x1 - x0) * e + 34 * zan, y0 + (y1 - y0) * q ** 1.6, 26 * zan, 1.0 - 0.45 * abs(math.sin(q * 11 + seed)) * (1 - q)


def idz(t, *klucze, krok=7.0, pochyl=2.5):
    """Marsz lalki z klatek kluczowych: x, hop, lean oraz flip w stronę ruchu (staje twarzą tam, dokąd szła)."""
    r = A.chod(t, *klucze, krok=krok, pochyl=pochyl)
    fl = 1.0
    for (a, xa), (b, xb) in zip(klucze, klucze[1:]):
        if t >= a and xa != xb:
            fl = 1.0 if xb > xa else -1.0
    return dict(r, flip=fl)


P_BLAT, RECE = P_LALKI + 0.0006, 0.0012  # blat przed korpusem siedzącej lalki, a pod jej dłońmi (lalka(..., rece=RECE))


def blisko(cel, reka="przod"):
    """Cel dłoni przycięty do długości ręki: gest sięga w stronę rzeczy, a kończy się tam, gdzie kończy się ręka.
    Tylko do gestów i rzeczy, które kładzie się w dłoni (rysowanych od szk[...]["dlon"]), nie do chwytania stałych rzeczy."""
    def g(szk):
        q = cel(szk) if callable(cel) else cel
        x, y = A.dlon_z_kata(szk, q, reka) if isinstance(q, (int, float)) else q  # liczba: kąt ręki (A.siega przed startem gestu)
        b = szk["bark_" + reka]
        d, L = math.hypot(x - b[0], y - b[1]), sum(szk["L"]) - 1.5
        k = min(1.0, L / max(d, 1e-6))
        return b[0] + (x - b[0]) * k, b[1] + (y - b[1]) * k
    return g


# ---------- kurtyna aktu: domyka się w 0,3 s, jedna krzywa naklejka z cyfrą, rozsuwa się w 0,35 s ----------
P_KURT = P.rampa + 0.05
KURT_DL, KURT_OTW = 0.3, 0.35


def odslona(st, t, akt):
    """Początek aktu: kurtyna już rusza w pierwszej klatce i znika w 0,35 s. Wołać na końcu ujęcia."""
    if t < KURT_OTW:
        _kurtyna_na_wierzch(st, 1.0 - A.okno(t, -0.04, KURT_OTW) ** 1.5, akt)


def zaslona(st, t, T, akt):
    """Koniec aktu: kurtyna domyka się w 0,3 s i trzyma do cięcia. akt — numer następnego aktu. Wołać na końcu ujęcia."""
    t0 = T - 0.62
    if t > t0:
        _kurtyna_na_wierzch(st, A.gladko(A.okno(t, t0, t0 + KURT_DL)), akt)


def _kurtyna_na_wierzch(st, k, akt):
    """Kurtyna wisi przed sceną i nie jedzie z kamerą: przelicza swój kadr na kadr bieżącej kamery."""
    if k <= 0:
        return
    c, u, p = st.cam, uk(st, st.t), P_KURT
    u.kontrole = [q for q in u.kontrole if q[0] not in ("twarz", "napis", "widac", "punkt", "dotyka")]  # kurtyna zasłania scenę celowo
    ox, oy = c.screen(0, 0, p)
    kx = c.screen(1, 0, p)[0] - ox
    m = 1.0 / kx
    q = lambda x, y: ((x - ox) * m, (y - oy) * m)  # noqa: E731  punkt ekranu → punkt sceny na planie p
    s = 700 * (1 - k)
    im = kurtyna(1100, 1000, (142, 30, 38), 62, True, 47)
    with u.obiekt("kurtyna", "dekoracja", p=p):
        for str_, sx in ((1, 1.0), (-1, -1.0)):  # lewa połowa kończy się w środku; prawa to jej lustro
            x, y = q(CX - str_ * (s - 16), 748)
            st.put(KL.spr("kurtyna aktu", im, rim=0, crop=False, pad=0), x, y, p, w=760 * m, sy=1.15, anchor=(1.0, 1.0), sx=sx, shadow=(str_ * 12, 6, 16, 0.6), blur=0, z=2.0 - 0.01 * str_)
    x, y = q(CX - s - 6, 330)
    with u.obiekt("naklejka aktu", "znak", p=p):
        st.put(KL.spr(f"naklejka aktu {akt}", naklejka(str(akt), 210, 210, seed=60 + akt, rozmiar=176), crop=False, pad=0), x, y, p, w=212 * m, anchor=(0.5, 0.5), rot=(-9, 7, -6)[akt % 3], z=2.2, shadow=(6, 9, 8, 0.5), blur=0)


# ---------- rekwizyty, które wędrują przez film ----------

@KL.klocek
def kapelusz(stempel_=False, w=250, seed=71, kol=(150, 116, 78)):
    """Filcowy kapelusz Lucasa; od alei wytwórni ma na główce odcisk REJECTED. Dno arkusza = rondo."""
    h = int(w * 0.52)
    im = KL.sklej(w, h, [(KL.P([(w * 0.2, h * 0.78), (w * 0.24, h * 0.2), (w * 0.36, h * 0.05), (w * 0.5, h * 0.13), (w * 0.64, h * 0.04), (w * 0.77, h * 0.2), (w * 0.8, h * 0.78)]), kol, dict(edge=2, shade=0.14)),
                         (KL.P([(w * 0.2, h * 0.62), (w * 0.8, h * 0.62), (w * 0.81, h * 0.8), (w * 0.19, h * 0.8)]), (74, 46, 38), GL),
                         (KL.P([(3, h * 0.82), (w * 0.2, h * 0.74), (w * 0.8, h * 0.74), (w - 3, h * 0.8), (w * 0.86, h * 0.95), (w * 0.14, h * 0.97)]), KL.sh(kol, 0.9), dict(edge=2, rough=1.6))], seed)
    if stempel_:
        o = odcisk(w=int(w * 0.56), seed=7, tlo=True).rotate(6, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(o, (int(w * 0.5 - o.size[0] / 2), int(h * 0.36 - o.size[1] / 2)))
    return im


def kapelusz_na(st, t, szk, stempel_=False, nazwa="kapelusz", dy=0.0, w=None):
    """Kapelusz na głowie lalki: jedzie z głową, napis nigdy nie jest w lustrze."""
    if szk is None:
        return
    gl = szk["glowa"]
    x, y = szk["punkt_g"](152, 92)
    rot = getattr(gl, "rot", szk["rot"])
    klad(st, nazwa, kapelusz(stempel_), x, y - dy, szk["p"] + 0.0005, w=w or 176 * szk["sc"], rot=rot - 3 * (1 if szk["flip"] > 0 else -1), z=0.06, cien=(2, 4, 4, 0.4))


@KL.klocek
def rakieta(cala=True, w=420, seed=73):
    """Papierowa rakieta z sobotniego serialu: srebrny kadłub, czerwone płetwy, okienka; bez dzioba po zatrzaśnięciu drzwi."""
    h = int(w * 0.36)
    s, c, z_ = (196, 202, 206), (196, 58, 48), (232, 176, 66)
    kad = KL.P([(w * 0.12, h * 0.34), (w * 0.3, h * 0.24), (w * 0.62, h * 0.24), (w * 0.72, h * 0.3), (w * 0.72, h * 0.7), (w * 0.62, h * 0.76), (w * 0.3, h * 0.76), (w * 0.12, h * 0.66)])
    parts = [(KL.P([(w * 0.1, h * 0.36), (w * 0.02, h * 0.02), (w * 0.12, h * 0.03), (w * 0.32, h * 0.3)]), c, GL2), (KL.P([(w * 0.1, h * 0.64), (w * 0.02, h * 0.98), (w * 0.12, h * 0.97), (w * 0.32, h * 0.7)]), KL.sh(c, 0.85), GL2),
             (KL.P([(w * 0.06, h * 0.38), (w * 0.14, h * 0.34), (w * 0.14, h * 0.66), (w * 0.06, h * 0.62)]), (92, 82, 80), GL), (kad, s, dict(kind="gladki", edge=2, shade=0.25)),
             (KL.R(w * 0.36, h * 0.24, w * 0.4, h * 0.76), z_, GL)]
    if cala:
        parts.append((KL.P([(w * 0.71, h * 0.29), (w * 0.86, h * 0.36), (w * 0.985, h * 0.5), (w * 0.86, h * 0.64), (w * 0.71, h * 0.71)]), c, GL2))
    else:
        parts.append((KL.P([(w * 0.705, h * 0.3), (w * 0.73, h * 0.4), (w * 0.712, h * 0.5), (w * 0.735, h * 0.6), (w * 0.705, h * 0.7)]), (120, 104, 92), dict(kind="gladki", rough=2.2)))
    for i in range(3):
        x = w * (0.46 + 0.085 * i)
        parts += [(KL.E(x, h * 0.45, w * 0.032, w * 0.032), z_, GL), (KL.E(x, h * 0.45, w * 0.021, w * 0.021), (60, 100, 120), dict(kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: [d.line([(w * x, h * 0.27), (w * x, h * 0.73)], fill=(120, 124, 130, 150), width=2) for x in (0.22, 0.32, 0.43)])


@KL.klocek
def dziob(w=130, seed=74):
    """Odcięty dziób rakiety."""
    h = int(w * 1.1)
    return KL.sklej(w, h, [(KL.P([(4, h * 0.14), (w * 0.5, h * 0.22), (w - 4, h * 0.5), (w * 0.5, h * 0.78), (4, h * 0.86), (12, h * 0.6), (3, h * 0.45)]), (196, 58, 48), dict(kind="gladki", edge=2, shade=0.2))], seed)


@KL.klocek
def banknot(w=150, seed=75, tyl=False):
    """Jeden mały banknot bez portretu i nominału: zielony papier, ramka, owal."""
    h = int(w * 0.46)
    im = KL.sklej(w, h, [(KL.P([(2, 4), (w - 3, 2), (w - 2, h - 4), (4, h - 2)]), (156, 184, 142), dict(kind="gladki", edge=2))], seed)

    def rys(d):
        z_ = (58, 98, 68)
        d.rectangle([8, 8, w - 9, h - 9], outline=z_ + (220,), width=2)
        if tyl:
            d.line([(20, h / 2), (w - 20, h / 2)], fill=z_ + (150,), width=2)
            d.line([(30, h / 2 - 12), (w - 30, h / 2 - 12)], fill=z_ + (110,), width=2)
        else:
            d.ellipse([w / 2 - 17, h / 2 - 19, w / 2 + 17, h / 2 + 19], outline=z_ + (230,), width=3, fill=(188, 208, 170, 255))
        for x in (20, w - 21):
            d.ellipse([x - 7, h / 2 - 7, x + 7, h / 2 + 7], outline=z_ + (210,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def kartka_praw(w=300, seed=76):
    """Cieniutka kartka SEQUEL RIGHTS."""
    h = int(w * 0.46)
    im = KL.sklej(w, h, [(KL.P([(3, 5), (w * 0.5, 2), (w - 4, 4), (w - 2, h - 5), (w * 0.6, h - 2), (4, h - 4)]), (248, 242, 222), dict(kind="gladki", edge=1, contrast=0.6))], seed)
    lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lit)
    pisz(d, (w / 2, h * 0.36), "SEQUEL", w * 0.18, (40, 34, 40))
    pisz(d, (w / 2, h * 0.70), "RIGHTS", w * 0.18, (40, 34, 40))
    im.alpha_composite(tusz(lit, 0.2, seed))
    return im


@KL.klocek
def mol(skrzydla=1.0, walizka=False, w=90, seed=77):
    """Mól z teczki: dwa beżowe skrzydła, tułów, czułki; w akcie 7 ma już walizkę."""
    h = int(w * 0.8)
    s = max(0.2, skrzydla)
    parts = [(KL.P([(w * 0.5, h * 0.3), (w * (0.5 - 0.44 * s), h * 0.12), (w * (0.5 - 0.48 * s), h * 0.52), (w * 0.48, h * 0.66)]), (206, 186, 148), dict(edge=1)),
             (KL.P([(w * 0.5, h * 0.3), (w * (0.5 + 0.44 * s), h * 0.12), (w * (0.5 + 0.48 * s), h * 0.52), (w * 0.52, h * 0.66)]), (190, 168, 130), dict(edge=1)),
             (KL.E(w * 0.5, h * 0.48, w * 0.06, h * 0.24), (112, 88, 66), GL)]
    if walizka:
        parts += [(KL.R(w * 0.36, h * 0.76, w * 0.64, h * 0.97), (134, 74, 44), GL)]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        d.arc([w * 0.36, h * 0.02, w * 0.5, h * 0.3], 270, 20, fill=(90, 68, 50, 255), width=2)
        d.arc([w * 0.5, h * 0.02, w * 0.64, h * 0.3], 160, 270, fill=(90, 68, 50, 255), width=2)
        for a in (-1, 1):
            d.ellipse([w * (0.5 + a * 0.27 * s) - 5, h * 0.36 - 5, w * (0.5 + a * 0.27 * s) + 5, h * 0.36 + 5], fill=(120, 92, 64, 200))
        if walizka:
            d.arc([w * 0.44, h * 0.68, w * 0.56, h * 0.82], 180, 360, fill=(84, 46, 28, 255), width=3)
    return KL.warstwa(im, rys)


def mol_leci(st, t, t0, x0, y0, p, dx=160, dy=-190, dl=1.2, walizka=False, w=70, nazwa="mól"):
    """Mól wylatuje falą i trzepocze (nitki nie ma: skrzydła go niosą)."""
    if not t0 <= t:
        return
    q = A.okno(t, t0, t0 + dl)
    klad(st, nazwa, mol((0.35, 0.7, 1.0, 0.7)[int(t * 16) % 4], walizka), x0 + dx * q + 16 * math.sin(q * 9), y0 + dy * A.gladko(q) + 12 * math.sin(t * 15), p, w=w, anchor=(0.5, 0.5), rot=8 * math.sin(t * 9), cien=(3, 5, 4, 0.3))


@KL.klocek
def parasol(w=300, seed=78, kol=(196, 60, 52), kol2=(240, 226, 196)):
    """Otwarty parasol na długim drążku, kliny na przemian; dno arkusza = koniec rączki."""
    h = int(w * 1.05)
    parts = [(KL.R(w / 2 - 3, h * 0.05, w / 2 + 3, h - 14), (96, 66, 44), GL), (KL.L([(w / 2, h - 16), (w / 2 + 4, h - 5), (w / 2 + 15, h - 8)], 7), (96, 66, 44), GL)]
    for i in range(6):
        x0, x1 = w * (0.02 + i * 0.16), w * (0.02 + (i + 1) * 0.16)
        parts.append((KL.P([(w / 2, 4), (x0, h * 0.34), ((x0 + x1) / 2, h * 0.31), (x1, h * 0.34)]), kol if i % 2 == 0 else kol2, GL2))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def maszynopis(w=230, h=290, tytul="", stron=5, seed=79, kol=(244, 238, 222)):
    """Plik maszynopisu od przodu: kilka kartek z linijkami pisma (bez czytelnej treści), opcjonalny tytuł."""
    parts = [(KL.P([(6 + i * 2, 4 + i), (w - 12 + i * 2, 3 + i), (w - 10 + i * 2, h - 12 + i), (8 + i * 2, h - 10 + i)]), KL.sh(kol, 0.86 + 0.03 * i), dict(kind="gladki", edge=1, contrast=0.5)) for i in range(stron)]
    im = KL.sklej(w, h, parts, seed)
    r = np.random.default_rng(seed)

    def rys(d):
        y = h * (0.42 if tytul else 0.12)
        while y < h - 34:
            x = w * 0.14 + (24 if r.random() < 0.2 else 0)
            while x < w * 0.84:
                q = r.uniform(12, 36)
                d.rectangle([x, y, min(x + q, w * 0.88), y + 4], fill=(70, 64, 70, 170))
                x += q + 7
            y += 13
    KL.warstwa(im, rys)
    if tytul:
        lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sz = w * 0.16
        while czcionka(sz).getlength(tytul) > w * 0.78:
            sz -= 1
        pisz(ImageDraw.Draw(lit), (w / 2, h * 0.22), tytul, sz)
        im.alpha_composite(tusz(lit, 0.2, seed))
    return im


@KL.klocek
def tabliczka(txt, w=300, h=90, kol=(246, 238, 216), tekst=(44, 34, 36), sz=None, seed=80, waga=800, maszyna=False, ramka=None):
    """Kartonik z napisem (kalendarz, karton, tabliczka na drzwiach)."""
    im = KL.sklej(w, h, [(KL.P([(3, 4), (w - 4, 2), (w - 2, h - 5), (4, h - 2)]), kol, dict(kind="gladki", edge=2, contrast=0.7))], seed)
    lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lit)
    s = sz or h * 0.6
    dl = (lambda q: czcionka(q).getlength(txt)) if maszyna else (lambda q: KL.font(q, waga).getlength(txt))
    while dl(s) > w * 0.86:
        s -= 1
    if ramka:
        d.rounded_rectangle([9, 9, w - 10, h - 10], radius=6, outline=tuple(ramka) + (235,), width=3)
    (pisz(d, (w / 2, h * 0.53), txt, s, tekst) if maszyna else KL.napis(d, (w / 2, h / 2), txt, s, tekst, waga=waga))
    im.alpha_composite(lit)
    return im


@KL.klocek
def drazek(w=2200, seed=81):
    return KL.sklej(w, 20, [(KL.R(0, 4, w, 16), (110, 76, 48), GL)], seed)


@KL.klocek
def krzeslo_giete(h=300, kol=(110, 66, 40), siedz=(150, 52, 50), seed=82):
    """Krzesło z giętego drewna od boku-przodu (oparcie z lewej): do stolików i pokojów."""
    w = int(h * 0.62)
    g = h * 0.045
    return KL.sklej(w, h, [(KL.L([(w * 0.2, h), (w * 0.17, h * 0.5), (w * 0.12, h * 0.08)], g), kol, GL), (KL.L([(w * 0.12, h * 0.06), (w * 0.4, h * 0.02), (w * 0.5, h * 0.2), (w * 0.44, h * 0.52)], g), KL.sh(kol, 0.85), GL),
                           (KL.L([(w * 0.82, h), (w * 0.78, h * 0.54)], g), kol, GL), (KL.L([(w * 0.56, h * 0.96), (w * 0.54, h * 0.56)], g * 0.8), KL.sh(kol, 0.7), GL),
                           (KL.P([(w * 0.12, h * 0.5), (w * 0.9, h * 0.5), (w * 0.94, h * 0.57), (w * 0.1, h * 0.57)]), siedz, GL2)], seed)


def wstega(st, t, nazwa, pts, img, p, krok, h=None, z=0.0, rodzaj="rzecz", przes=0.0, ile=None, cien=(3, 5, 5, 0.35)):
    """Wstęga z ogniw (taśma filmowa, rachunek): ogniwo img(i) co `krok` px wzdłuż łamanej pts; przes — przesunięcie wzdłuż wstęgi (jazda taśmy).
    i = 0 to ogniwo najbliżej pts[0]. Całość to jeden obiekt sceny."""
    dl = [0.0]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        dl.append(dl[-1] + math.hypot(c - a, d - b))
    if dl[-1] < 2:
        return
    u = uk(st, t)
    with u.obiekt(nazwa, rodzaj, p=p):
        j, s = 0, (przes % krok) + 0.0
        i0 = -int(przes // krok)
        n = 0
        while s <= dl[-1] and (ile is None or n < ile):
            while j < len(dl) - 2 and dl[j + 1] < s:
                j += 1
            q = (s - dl[j]) / max(1e-6, dl[j + 1] - dl[j])
            (a, b), (c, d) = pts[j], pts[j + 1]
            im = img(n + i0)
            st.put(KL.spr(nazwa, im, rim=0, crop=False, pad=0), a + (c - a) * q, b + (d - b) * q, p, w=krok + 1.5, anchor=(0.5, 0.5), rot=math.degrees(math.atan2(d - b, c - a)), shadow=cien, blur=0, z=z + 0.00001 * n)
            s += krok
            n += 1


def krzywa(*pkt, n=14):
    """Gładka krzywa przez punkty (Catmull–Rom) jako łamana do `wstega`."""
    P_ = [pkt[0], *pkt, pkt[-1]]
    out = []
    for k in range(1, len(P_) - 2):
        a, b, c, d = P_[k - 1], P_[k], P_[k + 1], P_[k + 2]
        for q in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * (2 * b[m] + (c[m] - a[m]) * q + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * q * q + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * q ** 3) for m in (0, 1)))
    return out + [pkt[-1]]


@KL.klocek
def ogniwo(jasne=0, w=68, h=56, seed=95, kol=(201, 131, 49)):
    """Jedna klatka taśmy filmowej: bursztyn, dwa rzędy perforacji, puste okienko."""
    im = Image.new("RGBA", (w, h), kol + (255,))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 11], fill=(92, 56, 28, 255))
    d.rectangle([0, h - 12, w, h], fill=(92, 56, 28, 255))
    for x in range(5, w, 17):
        d.rounded_rectangle([x, 3, x + 8, 8], radius=2, fill=(246, 230, 196, 255))
        d.rounded_rectangle([x, h - 9, x + 8, h - 4], radius=2, fill=(246, 230, 196, 255))
    d.rounded_rectangle([5, 15, w - 6, h - 16], radius=3, fill=((236, 190, 112), (224, 168, 88), (246, 210, 142))[jasne % 3] + (255,))
    return im
