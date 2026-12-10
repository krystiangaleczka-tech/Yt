"""Wspólne narzędzia miejsc filmu NVIDIA (szybka pracownia, Podręcznik rozdz. 15).

Każde miejsce to jeden plik w tym katalogu: `scena(st, t, …)` buduje dekorację z klocków (output/pracownia/klocki.py),
a funkcje `s_<klucz>(st, w, t, T)` grają w niej ujęcia (aktor i kamera: output/pracownia/aktor.py). Tu jest to, co
wspólne: układ wnętrza (ściana, okno z widokiem, drzwi, podłoga, lampa), chwile słów lektora i rejestr mebli.
"""
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILM = HERE.parent
sys.path.insert(0, str(FILM))
sys.path.insert(0, str(FILM.parent / "pracownia"))
sys.path.insert(0, str(FILM.parents[1] / "docs/filmy/nvidia/ujecia"))
sys.path.append(str(FILM.parent / "pierwszy-cesarz"))

import aktor as A  # noqa: E402
import klocki as KL  # noqa: E402
import scena as SW  # noqa: E402
import uklad as U  # noqa: E402
import uklad_nv as K  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_nv as J  # noqa: E402
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia  # noqa: E402
from papier import CX, CY, clamp, noise  # noqa: E402
from scena import P, RAMPA, STOPY, okrzyk, podpis, rampa, swiatlo, zawieszka_czas  # noqa: E402,F401

KL.ustaw(FILM / "build" / "klocki", "nv")

# ---------- układ wnętrza w kadrze wzorcowym 1280 × 720 ----------
SC_X0, SC_Y0, SC_W, SC_H = -400, -300, 2080, 1020  # arkusz ściany: x od -400 do 1680, y od -300 do 720
POD_Y = 598  # górna krawędź podłogi (plan P.droga); listwa przypodłogowa ściany kończy się pod nią
P_SC = U.RZEDY_WNETRZA["sciana"]
P_KOR = U.RZEDY_WNETRZA["korytarz"]
P_WIDOK = P_SC - 0.07
P_DEKO = P_SC + 0.004
P_LALKI = U.RZEDY_WNETRZA["lalki"]
P_PRZOD = U.RZEDY_WNETRZA["przod"]
P_TEKST = P.rekwizyty + 0.02

_UJ = {u[2]: u for u in ujecia()}


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def sl(klucz, slowo, n=1):
    """Chwila (s od początku ujęcia) wypowiedzenia `slowo` z nagrania albo tempa rozpiski."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    ws = [_n(s) for s in slowa_kwestii(kwestia(_UJ[klucz][7]))]
    cel = _n(slowa_kwestii(slowo)[0])
    trafy = [i for i, s in enumerate(ws) if s.startswith(cel)]
    if not trafy:
        return start + dl * 0.5
    i = trafy[min(n, len(trafy)) - 1]
    real = slowa_nagrania(_UJ[klucz][7])
    if real and len(real) == len(ws):
        return start + real[i]
    return start + dl * i / max(1, len(ws))


def koniec_kw(klucz):
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl


# ---------- dekoracja ----------

def sciana(st, img, p=P_SC, x0=SC_X0, y0=SC_Y0):
    st.put(KL.spr("sciana", img, rim=0, crop=False, pad=0), x0, y0, p, w=img.size[0], anchor=(0, 0), shadow=None)


def okno(st, prost, rama, widok, p=P_SC, dx=0.0):
    """Okno w otworze ściany: widok na dalszym planie (z zapasem na paralaksę), rama w otworze."""
    x0, y0, x1, y1 = prost
    st.put(KL.spr("widok", widok, rim=0, crop=False, pad=0), (x0 + x1) / 2 + dx, (y0 + y1) / 2, P_WIDOK, w=widok.size[0],
           anchor=(0.5, 0.5), shadow=None)
    st.put(KL.spr("rama", rama, rim=2, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, p + 0.002, w=x1 - x0,
           anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.4))


def snieg(st, t, prost, n=22, szyb=1.0, seed=3):
    """Śnieg za szybą: płatki między widokiem a ramą."""
    x0, y0, x1, y1 = prost
    kul = Z0.prop("kulka")
    for k in range(n):
        f = ((k * 0.618 + seed * 0.1) % 1.0)
        px = x0 - 30 + (x1 - x0 + 60) * ((f + 0.03 * math.sin(t * 0.9 + k)) % 1.0)
        py = y0 - 20 + (y1 - y0 + 40) * (((k * 0.377) + t * (0.10 + 0.05 * (k % 3)) * szyb) % 1.0)
        st.put(kul, px, py, P_WIDOK + 0.02, h=5 + (k % 3) * 2, alpha=0.85, tint=(0.96, 0.98, 1.0), shadow=None)


def drzwi(st, prost, skrzydlo, korytarz, otwarcie=0.0, p=P_SC):
    """Drzwi w otworze: korytarz za ścianą, skrzydło na zawiasie z lewej (otwarcie 0..1 zwęża skrzydło)."""
    x0, y0, x1, y1 = prost
    st.put(KL.spr("korytarz", korytarz, rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 4, P_KOR, w=korytarz.size[0],
           anchor=(0.5, 1.0), shadow=None)
    sx = max(0.06, math.cos(math.radians(80 * clamp(otwarcie))))
    st.put(KL.spr("skrzydlo", skrzydlo, rim=2), x0, y1, p + 0.015, w=x1 - x0, anchor=(0.0, 1.0), sx=sx,
           shadow=(3, 2, 5, 0.45))


def podloga(st, img, y=POD_Y):
    st.put(KL.spr("podloga", img, rim=0, crop=False, pad=0), CX, y, P.droga, w=img.size[0], anchor=(0.5, 0.0), shadow=None)


def lampa(st, t, x, img, h=150, y=-30, seed=760, swiatlo_=(1.0, 0.86, 0.56), alpha=0.26, w_swiatla=460, p=None):
    """Lampa wisząca na kablu (kołysze się lekko) i jej światło (dodawane)."""
    p = P_SC + 0.03 if p is None else p
    Z0.hang(st, KL.spr("lampa", img), x, y, p, 1.0, t, seed, h=h, drop=200, sway=0.5, string=False)
    st.put(J.glow(), x, y + h * 0.92, p + 0.002, w=w_swiatla, anchor=(0.5, 0.5), mode="add", alpha=alpha, shadow=None,
           tint=swiatlo_)


def deko(st, nazwa, img, x, y, h=None, w=None, p=P_DEKO, anchor=(0.5, 0.0), rot=0.0, rim=2, cien=(2, 4, 5, 0.42)):
    """Rzecz na ścianie albo przy niej (obraz, tablica, plakat, zegar, regał): wpis w układzie jako dekoracja."""
    u = K.uk(st, st.t)
    kw = dict(h=h) if h else dict(w=w or img.size[0])
    u.put(nazwa, KL.spr(nazwa, img, rim=rim), x, y, p, "dekoracja", anchor=anchor, rot=rot, shadow=cien, **kw)


def mebel(st, t, nazwa, key, klocek, x, h, rzad="przod", glebia=0.0, y=STOPY):
    """Mebel z klocka (arkusz, powierzchnie) na podłodze sceny: rejestr w układzie, wysuwa się jak każdy mebel."""
    img, pows = klocek
    U.rejestruj_mebel(key, img, pows)
    return K.mebel(st, t, nazwa, key, x, h=h, y=y, rzad=rzad, glebia=glebia)


_ARK = {}


def ark(nazwa, img):
    """Rzecz z klocka jako arkusz układu (chwyt, dno, środek liczone z arkusza)."""
    k = (nazwa, id(img))
    if k not in _ARK:
        _ARK[k] = U.Ark(KL.spr(nazwa, img), img)
    return _ARK[k]


def rzecz(st, t, nazwa, img, x, y, h, p, anchor=(0.5, 1.0), rot=0.0, sx=1.0, z=0.0, **kw):
    """Rzecz z klocka w (x, y) planu p (kotwica jako ułamek arkusza): wpis w układzie jako rzecz."""
    u = K.uk(st, t)
    u.put(nazwa, KL.spr(nazwa, img), x, y, p, "rzecz", h=h, anchor=anchor, rot=rot, sx=sx, z=z, **kw)


def na_meblu(st, t, nazwa, img, mebel_n, fu, h, pow_="blat", **kw):
    """Rzecz z klocka stoi na powierzchni mebla (dno na blacie, bez szpary)."""
    return K.uk(st, t).na(nazwa, ark(nazwa, img), mebel_n, pow_, fu, h, **kw)


def w_dloni(st, t, nazwa, img, szk, chwyt, h, rot=0.0, reka="przod", z=0.08, **kw):
    """Rzecz z klocka w dłoni: punkt chwytu (ułamek arkusza) w dłoni lalki."""
    if szk is None:
        return None
    a = ark(nazwa, img)
    return K.uk(st, t).w_dloni(nazwa, a, szk, (a.x0 + chwyt[0] * a.ws, a.y0 + chwyt[1] * a.hs), h, rot, reka=reka, z=z, **kw)


def ekran(st, img, geo, prost, p, nazwa="ekran", alpha=1.0, mode="over"):
    """Obraz na ekranie urządzenia: prostokąt `prost` (u0, v0, u1, v1) arkusza urządzenia położonego w `geo`."""
    u0, v0, u1, v1 = prost
    x, y = geo((u0 + u1) / 2, (v0 + v1) / 2)
    st.put(KL.spr(nazwa, img, rim=0), x, y, p, h=(v1 - v0) * geo.k, anchor=(0.5, 0.5), rot=geo.rot, shadow=None,
           alpha=alpha, mode=mode, z=0.02)


# ---------- rekwizyty wspólne wielu miejsc ----------

@KL.klocek
def koperta(w=180, h=112, strona="przod", napis="FREE GPU?", stempel=False, kolor=(240, 232, 212), seed=301):
    """Koperta e-maila prof. Hintona (motyw przewodni): przód z napisem, tył z listą; stempel — czerwone NO."""
    from PIL import Image, ImageDraw
    parts = [(KL.R(0, 0, w, h), kolor, dict(kind="gladki", edge=2, contrast=0.5))]
    if strona == "przod":
        parts.append((KL.P([(2, 2), (w / 2, h * 0.52), (w - 2, 2)]), KL.sh(kolor, 0.9), dict(kind="gladki", edge=1, cien=0.3)))
    else:
        parts += [(KL.P([(2, h - 2), (w / 2, h * 0.42), (w - 2, h - 2)]), KL.sh(kolor, 0.93), dict(kind="gladki", cien=0.25)),
                  (KL.P([(2, 2), (w / 2, h * 0.5), (w - 2, 2)]), KL.sh(kolor, 0.88), dict(kind="gladki", edge=1, cien=0.3))]
    im = KL.sklej(w, h, parts, seed)
    if napis:
        linie = napis.split("\n")
        y0 = h * (0.74 if strona == "przod" else 0.3) - (len(linie) - 1) * h * 0.09
        for i, ln in enumerate(linie):
            KL.warstwa(im, lambda d, ln=ln, i=i: KL.napis(d, (w / 2, y0 + i * h * 0.19), ln, h * 0.16, (52, 42, 36), waga=800))
    if stempel:
        st_ = Image.new("RGBA", (int(w * 0.62), int(h * 0.56)), (0, 0, 0, 0))
        d = ImageDraw.Draw(st_)
        d.rounded_rectangle([3, 3, st_.size[0] - 4, st_.size[1] - 4], radius=8, outline=(196, 40, 36, 235), width=5)
        KL.napis(d, (st_.size[0] / 2, st_.size[1] / 2 + 2), "NO", st_.size[1] * 0.62, (196, 40, 36, 235), waga=900)
        st_ = st_.rotate(-14, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(st_, (int(w * 0.5 - st_.size[0] / 2), int(h * 0.36 - st_.size[1] / 2)))
    return im


@KL.klocek
def ekran_crt(linie, w=300, h=200, kursor=False, tlo=(16, 40, 30), kolor=(126, 238, 150), rozmiar=None):
    """Zawartość ekranu monitora CRT: zielone litery, linie obrazu, poświata (rysowane, nie papier — to światło)."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    im = Image.new("RGBA", (w, h), tlo + (255,))
    d = ImageDraw.Draw(im)
    sz = rozmiar or h * 0.13
    for i, ln in enumerate(linie):
        txt = ln + ("_" if kursor and i == len(linie) - 1 else "")
        KL.napis(d, (w * 0.08, h * 0.14 + i * sz * 1.35), txt, sz, kolor, anchor="lm", waga=600)
    glow = im.filter(ImageFilter.GaussianBlur(3))
    im = Image.blend(im, glow, 0.35)
    a = np.asarray(im).astype(np.float32)
    a[::3, :, :3] *= 0.82  # linie obrazu
    yy, xx = np.mgrid[0:h, 0:w]
    vin = 1 - 0.35 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a[..., :3] *= np.clip(vin, 0.5, 1)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


@KL.klocek
def klawiatura(w=170, h=30, kolor=(214, 208, 192), seed=307):
    parts = [(KL.P([(6, 0), (w - 6, 0), (w, h), (0, h)]), kolor, dict(edge=1, shade=0.2))]
    for r in range(3):
        y = 4 + r * 8
        for x in range(10 + r * 3, w - 14, 12):
            parts.append((KL.R(x, y, x + 9, y + 6), KL.sh(kolor, 1.08), dict(kind="gladki", rough=0.5, cien=0.25)))
    return KL.sklej(w, h + 2, parts, seed)
