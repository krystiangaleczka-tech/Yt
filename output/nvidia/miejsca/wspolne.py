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


def deko(st, nazwa, img, x, y, h=None, w=None, p=P_DEKO, anchor=(0.5, 0.0), rot=0.0, rim=2, cien=(2, 4, 5, 0.42),
         napisy=True, oprocz=()):
    """Rzecz na ścianie albo przy niej (obraz, tablica, plakat, zegar, regał): wpis w układzie jako dekoracja.
    napisy — każdy napis narysowany w klocku (KL.napis) dostaje kontrolę „cały i odsłonięty” (Wytyczne 1.36);
    False — dekoracja bez napisów do czytania (tło, wzór); oprocz — obiekty, które zasłaniają napis celowo."""
    u = K.uk(st, st.t)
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


def w_dloni(st, t, nazwa, img, szk, chwyt, h, rot=0.0, reka="przod", z=0.08, napis=True, **kw):
    """Rzecz z klocka w dłoni: punkt chwytu (ułamek arkusza) w dłoni lalki. napis — rzecz z napisem nie odbija się
    lustrzanie, gdy lalka patrzy w lewo (czytelny HYDRO BILL, GTX 580); chwyt przechodzi na drugą stronę arkusza."""
    if szk is None:
        return None
    u = K.uk(st, t)
    hx, hy = szk[reka]["dlon"]
    fl = szk["flip"]
    lustro = napis and fl < 0
    kotw = ((1 - chwyt[0]) if lustro else chwyt[0], chwyt[1])
    u.put(nazwa, KL.spr(nazwa, img), hx, hy, szk["p"] + 0.002, "rzecz", h=h, anchor=kotw, rot=rot * (1 if fl >= 0 else -1),
          sx=1.0 if napis else fl, z=z, **kw)
    u.dotyka(nazwa, (hx, hy, szk["p"]), f"{nazwa}: w dłoni", 3.0)
    return hx, hy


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


@KL.klocek
def karta_gpu(w=240, h=74, oslona=(36, 36, 40), pasek=(186, 190, 198), napis="", wentylatory=1, seed=313):
    """Karta graficzna z boku: płytka, osłona z paskiem, wentylator(y), złącze na dole i śledź z lewej."""
    parts = [(KL.R(10, h * 0.72, w - 8, h * 0.86), (36, 96, 58), dict(kind="gladki", edge=1)),
             (KL.R(16, h * 0.86, w * 0.62, h - 1), (206, 170, 70), dict(kind="gladki", rough=0.5, cien=0.2)),
             (KL.R(0, 0, 12, h * 0.9), (176, 178, 184), dict(edge=1)),
             (KL.R(12, 2, w - 4, h * 0.74), oslona, dict(edge=2, shade=0.2)),
             (KL.R(12, h * 0.3, w - 4, h * 0.4), pasek, dict(kind="gladki", rough=0.7, cien=0.2))]
    for i in range(wentylatory):
        cx = w * (0.78 if wentylatory == 1 else 0.3 + 0.42 * i)
        parts += [(KL.E(cx, h * 0.38, h * 0.3, h * 0.3), KL.sh(oslona, 0.7), dict(edge=1)),
                  (KL.E(cx, h * 0.38, h * 0.09, h * 0.09), pasek, dict(kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)
    if napis:
        KL.warstwa(im, lambda d: KL.napis(d, (w * 0.36, h * 0.18), napis, h * 0.15, (220, 222, 226), waga=800))
    return im


def wentylator(st, t, geo_karty, w, h, p, obroty=0.0, wentylatory=1):
    """Łopatki wentylatora karty (kreski obracające się z prędkością `obroty` obrotów na sekundę)."""
    for i in range(wentylatory):
        cx = w * (0.78 if wentylatory == 1 else 0.3 + 0.42 * i)
        x, y = geo_karty(cx, h * 0.38)
        r = h * 0.27 * geo_karty.k
        for j in range(5):
            a = t * obroty * 2 * math.pi + j * 2 * math.pi / 5
            st.line([(x + math.cos(a) * r * 0.3, y + math.sin(a) * r * 0.3), (x + math.cos(a) * r, y + math.sin(a) * r)], p + 0.001,
                    width=1.6, color=(150, 152, 160), alpha=0.8, z=0.05)


@KL.klocek
def pieczatka(h=90, raczka=(120, 78, 48), guma=(180, 40, 36), seed=317):
    """Pieczątka: drewniana rączka z gałką, stopka, czerwona guma (chwyt w ułamku (0,5; 0,25))."""
    w = int(h * 0.8)
    parts = [(KL.E(w / 2, h * 0.14, w * 0.22, h * 0.13), raczka, dict(edge=1)),
             (KL.R(w / 2 - w * 0.1, h * 0.2, w / 2 + w * 0.1, h * 0.62), raczka, dict(edge=1, shade=0.2)),
             (KL.R(w * 0.06, h * 0.62, w * 0.94, h * 0.86), KL.sh(raczka, 0.85), dict(edge=2)),
             (KL.R(w * 0.1, h * 0.86, w * 0.9, h), guma, dict(kind="gladki"))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def zegar30(d=150, seed=319):
    """Zegar 30 DAYS (motyw przewodni: firma zawsze 30 dni od bankructwa): tarcza i tabliczka pod spodem;
    wskazówki rysuje scena (zegar30_wskazowki)."""
    from PIL import Image
    tarcza = KL.zegar_tarcza(d, obudowa=(48, 42, 38), tarcza=(238, 230, 210), seed=seed)
    tab = KL.sklej(int(d * 1.1), int(d * 0.32), [(KL.R(0, 0, d * 1.1, d * 0.32), (176, 52, 44), dict(edge=2))], seed + 1)
    KL.warstwa(tab, lambda dr: KL.napis(dr, (d * 0.55, d * 0.16), "30 DAYS", d * 0.17, (250, 240, 224), waga=900))
    im = Image.new("RGBA", (int(d * 1.1) + 4, int(d * 1.42) + 4), (0, 0, 0, 0))
    im.alpha_composite(tarcza, (int(d * 0.05) + 1, 0))
    im.alpha_composite(tab, (1, int(d * 1.08)))
    # napis tabliczki do kontroli „napis cały i odsłonięty” (Wytyczne 1.36): zegar to dwa arkusze sklejone tutaj, więc bez
    # tego wpisu napis „30 DAYS” nie był sprawdzany, a Jensen zasłaniał go głową i dłonią (ocena próbki 17.12, cz. 1 1:57)
    import json
    from PIL import ImageDraw
    x0, y0, x1, y1 = ImageDraw.Draw(tab).textbbox((d * 0.55, d * 0.16), "30 DAYS", font=KL.font(d * 0.17, 900), anchor="mm")
    oy = int(d * 1.08)
    im.info["napisy"] = json.dumps([[x0 + 1, y0 + oy, x1 + 1, y1 + oy, "30 DAYS", im.size[0], im.size[1]]])
    return im


def zegar30_wskazowki(st, t, x, y, d, p, tempo=1.0, tyk=None):
    """Wskazówki zegara 30 DAYS: (x, y) — środek tarczy w kadrze, d — średnica w kadrze; sekundnik tyka co sekundę.
    tyk — chwila ostatniego tyknięcia filmu: od 1,2 s przed nią sekundnik stoi (napięcie), w tej chwili przeskakuje."""
    sek = math.floor(t * tempo) + A.gladko(min(1.0, (t * tempo % 1.0) / 0.12))
    if tyk is not None and t >= tyk - 1.2:
        t0 = tyk - 1.2
        sek = math.floor(t0 * tempo) + 1 + A.gladko(min(1.0, max(0.0, t - tyk) / 0.06))
    for dl, kat, gr, kol in ((0.28, 300 + t * 2, 3.2, (40, 34, 30)), (0.38, 60 + t * 6, 2.4, (40, 34, 30)),
                             (0.42, sek * 6, 1.2, (180, 44, 36))):
        a = math.radians(kat)
        st.line([(x, y), (x + math.sin(a) * d * dl, y - math.cos(a) * d * dl)], p + 0.001, width=gr, color=kol, alpha=0.95,
                z=0.06)


@KL.klocek
def wydruk_wynikow(w=150, h=200, wyniki=(29.6, 27.0, 26.2, 15.3), naglowek="IMAGENET 2012", seed=331):
    """Kartka z wynikami konkursu: nagłówek i słupki błędu (najniższy zielony — AlexNet)."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (246, 244, 236), dict(kind="gladki", edge=1, contrast=0.4))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h * 0.09), naglowek, h * 0.07, (40, 40, 44), waga=800)
        n = len(wyniki)
        for i, v in enumerate(wyniki):
            x0 = w * 0.12 + i * w * 0.78 / n
            x1 = x0 + w * 0.78 / n * 0.7
            y1 = h * 0.88
            y0 = y1 - h * 0.66 * v / 32.0
            d.rectangle([x0, y0, x1, y1], fill=(60, 170, 90) if v == min(wyniki) else (170, 170, 176))
        d.line([(w * 0.1, h * 0.88), (w * 0.92, h * 0.88)], fill=(40, 40, 44), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def ramka_koperty(w=230, h=170, rama=(160, 120, 64), seed=337):
    """Oprawiona koperta z czerwonym NO z 2009 (pamiątka w finale)."""
    im = KL.rama(w, h, rama, motyw="brak", tlo=(228, 220, 200), seed=seed).copy()
    k = koperta(stempel=True)
    k = k.resize((int(w * 0.66), int(w * 0.66 * k.size[1] / k.size[0])))
    im.alpha_composite(k, (int((w - k.size[0]) / 2), int((h - k.size[1]) / 2)))
    return im


# ---------- szafa emulatora chipów (likwidacja96 → biuro96) ----------
EMU_DIODY = [(0.18 + 0.16 * (i % 5), 0.16 + 0.07 * (i // 5)) for i in range(20)]  # diody (ułamki arkusza)


@KL.klocek
def szafa_emulatora(w=230, h=430, seed=341):
    """Wielka czarna szafa emulatora chipów (1996): panel diod u góry, kratki, szczelina na schemat; diody zapala scena
    (EMU_DIODY), kartkę SOLD i czek kładzie scena."""
    parts = [(KL.R(0, 0, w, h), (34, 36, 40), dict(edge=3, shade=0.25)), (KL.R(14, 14, w - 14, h * 0.48), (22, 24, 28), dict(kind="gladki", edge=1)),
             (KL.R(w * 0.2, h * 0.53, w * 0.8, h * 0.56), (10, 10, 12)), (KL.R(0, h - 16, w, h), (20, 20, 22))]
    for k in range(5):
        y = h * (0.62 + 0.065 * k)
        parts.append((KL.R(22, y, w - 22, y + h * 0.035), (52, 54, 60), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for u, v in EMU_DIODY:
            d.ellipse([u * w - 4, v * h - 4, u * w + 4, v * h + 4], fill=(30, 70, 40, 255))
        KL.napis(d, (w / 2, h * 0.43), "EMULATOR", 20, (150, 156, 166), waga=800)
    return KL.warstwa(im, rys)


SZCZELINA_EMU = (0.5, 0.545)  # szczelina na schemat (ułamki arkusza)


def diody_emulatora(st, geo, t, p, tempo=4.0, alpha=0.9, seed=0):
    """Mrugające diody szafy emulatora (geo — położenie szafy z W.mebel/K.uk)."""
    for i, (u, v) in enumerate(EMU_DIODY):
        on = (int(t * tempo + i * 0.37 + seed) * 7 + i * 3) % 5 < 2
        if not on:
            continue
        x, y = geo(u * 230, v * 430)
        st.put(J.glow(), x, y, p, w=16, anchor=(0.5, 0.5), mode="add", alpha=alpha, shadow=None,
               tint=(0.4, 1.0, 0.45) if i % 4 else (1.0, 0.5, 0.3))


@KL.klocek
def schemat(w=90, h=64, seed=343):
    """Niebieska kartka schematu chipu (blueprint)."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (52, 92, 170), dict(kind="gladki", edge=1, contrast=0.4))], seed)

    def rys(d):
        for x in range(10, w - 8, 14):
            d.line([(x, 8), (x, h - 8)], fill=(200, 220, 250, 150), width=1)
        for y in range(10, h - 8, 12):
            d.line([(8, y), (w - 8, y)], fill=(200, 220, 250, 150), width=1)
        d.rectangle([w * 0.35, h * 0.3, w * 0.65, h * 0.7], outline=(240, 246, 255, 255), width=2)
        KL.napis(d, (w / 2, h * 0.5), "RIVA", 11, (240, 246, 255), waga=900)
    return KL.warstwa(im, rys)


# ---------- plener (klocki plenerowe; Podręcznik 15, zasada różnorodności) ----------
P_ZA_FASADA = P_SC - 0.012  # wnętrza za oknami fasady (widać je tylko przez wycięte otwory)


def niebo(st, pora="noc", seed=1, w=2800, y=-60, **kw):
    """Niebo pleneru na planie najdalszym (KL.niebo: gradient pory dnia, chmury, gwiazdy, księżyc)."""
    st.put(KL.spr(f"niebo {pora} {seed}", KL.niebo(w, 780, pora, seed=seed, **kw)), CX, y, P_WIDOK - 0.1, w=w,
           anchor=(0.5, 0.0), shadow=None)


def wnetrza_okien(st, okna, jasno, cieplo=(236, 200, 128), ciemno=(46, 50, 76), seed=1, p=P_ZA_FASADA):
    """Wnętrza za oknami fasady (wołać PRZED fasadą): jasne, a gdy okno gaśnie (jasno < 1) — ciemne na wierzchu.
    okna — {nazwa: (x0, y0, x1, y1)}, jasno — {nazwa: 0..1}."""
    for o, (x0, y0, x1, y1) in okna.items():
        ww, hh = int(x1 - x0 + 30), int(y1 - y0 + 40)
        j = jasno.get(o, 1.0)
        if j > 0.0:
            st.put(KL.spr(f"wnętrze {ww}x{hh} {cieplo}", KL.wnetrze_za_oknem(ww, hh, cieplo, seed=seed)), (x0 + x1) / 2, y0 - 12, p,
                   w=ww, anchor=(0.5, 0.0), shadow=None)
        if j < 1.0:
            st.put(KL.spr(f"wnętrze ciemne {ww}x{hh}", KL.wnetrze_za_oknem(ww, hh, ciemno, sufit=False, seed=seed)), (x0 + x1) / 2,
                   y0 - 12, p + 0.001, w=ww, anchor=(0.5, 0.0), shadow=None, alpha=1.0 - j)


def ramy_okien(st, okna, jasno, rama=(196, 198, 204), szpr=(2, 1), bez_szprosu=(), tint=(1.0, 0.82, 0.54), poswiata=0.3,
               smuga_y=None, seed=1):
    """Ramy okien fasady, poświata jasnych okien i smuga ich światła na ziemi (wołać PO fasadzie).
    bez_szprosu — okna, w których stoi postać (szpros nie tnie twarzy); smuga_y — y smugi na chodniku albo None."""
    for o, (x0, y0, x1, y1) in okna.items():
        sz = (1, 1) if o in bez_szprosu else szpr
        st.put(KL.spr(f"rama {int(x1 - x0)}x{int(y1 - y0)} {sz} {rama}", KL.okno(int(x1 - x0), int(y1 - y0), rama, szpr=sz, seed=seed)),
               (x0 + x1) / 2, (y0 + y1) / 2, P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
        j = jasno.get(o, 1.0)
        if j > 0.01 and poswiata > 0:
            st.put(J.glow(), (x0 + x1) / 2, (y0 + y1) / 2, P_SC + 0.004, w=(x1 - x0) * 2.1, anchor=(0.5, 0.5), mode="add",
                   alpha=poswiata * j, shadow=None, tint=tint)
            if smuga_y is not None:
                st.put(KL.spr("smuga z okna", KL.plama(240, 60, (255, 226, 170))), (x0 + x1) / 2 + 30, smuga_y, P.droga + 0.002,
                       w=(x1 - x0) * 2, anchor=(0.5, 0.5), mode="add", alpha=0.22 * j, shadow=None)


def latarnia(st, x, y=150, h=560, p=None, swieci=1.0, barwa=(1.0, 0.86, 0.6), styl="wysiegnik", plama_y=700, seed=233):
    """Latarnia uliczna z kloszem, snopem światła i plamą na ziemi (swieci 0..1)."""
    p = P.wzgorza + 0.004 if p is None else p
    deko(st, f"latarnia {x}", KL.latarnia(h, styl=styl, seed=seed), x, y, h=h, p=p, rim=1, napisy=False)
    if swieci <= 0.01:
        return
    kx = x + (64 if styl == "wysiegnik" else 0) * h / 560
    ky = y + (32 if styl == "wysiegnik" else 46) * h / 560
    kol = tuple(int(255 * c) for c in barwa)
    st.put(J.glow(), kx, ky, p + 0.002, w=300 * h / 560, anchor=(0.5, 0.5), mode="add", alpha=0.34 * swieci, shadow=None, tint=barwa)
    st.put(KL.spr(f"snop {kol}", KL.snop(300, 520, kol)), kx, ky + 4, p + 0.001, h=plama_y - ky, anchor=(0.5, 0.0),
           mode="add", alpha=0.3 * swieci, shadow=None)
    st.put(KL.spr(f"plama {kol}", KL.plama(460, 90, kol)), kx, plama_y, P.wzgorza - 0.002, w=460 * h / 560, anchor=(0.5, 0.5),
           mode="add", alpha=0.35 * swieci, shadow=None)


def przechodnie(st, t, ludzie, y=606, p=None):
    """Sylwetki tła idące chodnikiem przed fasadą: [(x0, prędkość px/s, wysokość, barwa, rodzaj, ziarno)] — x(t) = x0 + v·t,
    krok podskakuje; poza kadrem (±200 px) nie kładzie się nic."""
    p = P_SC + 0.008 if p is None else p
    for i, (x0, v, h, kol, rodzaj, sd) in enumerate(ludzie):
        x = x0 + v * t
        if x < -260 or x > 1540:
            continue
        hop = 3 * abs(math.sin(t * 8.5 + i)) if v else 0.0
        spr = KL.spr(f"przechodzień {sd}", KL.sylwetka(int(h), kol, rodzaj, seed=sd))
        st.put(spr, x, y - hop, p, h=h, anchor=(0.5, 1.0), shadow=None, sx=-1.0 if v < 0 else 1.0)


def pierwszy_plan(st, rodzaj, x, y=720, w=520, h=150, kolor=(34, 46, 40), seed=263, anchor=(0.5, 1.0)):
    """Ciemna rzecz tuż przed kamerą (krzaki w rogu, gałąź z góry, barierka): głębia planu ogólnego.
    Krzaki mają pod spodem KL.KRZAKI_ZAPAS px gęstwiny: arkusz schodzi o tyle niżej, pod dolną krawędź kadru."""
    if rodzaj == "krzaki":
        y += KL.KRZAKI_ZAPAS
    st.put(KL.spr(f"pierwszy plan {rodzaj} {seed}", KL.pierwszy_plan(rodzaj, w, h, kolor, seed=seed)), x, y, P.rampa + 0.01, w=w,
           anchor=anchor, shadow=None)


def deszcz(st, t, n=70, seed=5, kat=0.18, alpha=0.22, p=None):
    """Deszcz: krótkie ukośne kreski spadające przez cały kadr (alpha < 0,3 — nie zasłaniają twarzy ani napisów)."""
    import random
    p = P.rekwizyty - 0.005 if p is None else p
    r = random.Random(seed)
    for _ in range(n):
        x0, y0, v, dl = r.uniform(-200, 1480), r.uniform(0, 760), r.uniform(900, 1300), r.uniform(18, 34)
        y = (y0 + v * t) % 800 - 40
        x = x0 + kat * (y - y0)
        st.line([(x, y), (x + kat * dl, y + dl)], p, width=1.2, color=(200, 210, 230), alpha=alpha)


def najazd(st, t, t0, cel, p, m=2.6, dl=0.3, t1=None, dl1=0.45):
    """Szybki najazd na szczegół albo twarz (ocena 16.12.2026: „brakuje zbliżeń na emocje/detale… szybszych najazdów
    w kluczowych momentach”; drobne napisy „za drobne na ekran telefonu… bez szybkiego najazdu kamery”).
    Wołać PO A.kadr: od t0 w `dl` s kamera doskakuje (szybki start, miękkie hamowanie) do punktu `cel` planu `p`
    z powiększeniem `m` (plan Z = 1,72, D = 2,2); od t1 (opcjonalnie) wraca do kadru z A.kadr w `dl1` s."""
    from papier import Cam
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
    x, y = (szk.get("punkt_g") or szk["punkt"])(155, 138)
    return (x, y), szk["p"]
