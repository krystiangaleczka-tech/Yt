"""Wspólne narzędzia miejsc filmu (szybka pracownia, Podręcznik rozdz. 15) i motyw przewodni: czerwona okładka
z naklejką numeru, maszynopis i pieczątka REJECTED.

Każde miejsce to jeden plik: `scena(st, t, …)` buduje dekorację (warianty w tym samym pliku), a `s_<klucz>(st, w, t, T)`
gra w niej ujęcie. Układ wnętrza, meble i najazd są przejęte z filmu o firmie NVIDIA.
"""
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
