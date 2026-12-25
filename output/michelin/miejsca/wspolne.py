"""Wspólne narzędzia miejsc filmu o Brasie (szybka pracownia, Podręcznik rozdz. 15).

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
sys.path.insert(0, str(FILM.parents[1] / "docs/filmy/michelin/ujecia"))
sys.path.append(str(FILM.parent / "pierwszy-cesarz"))

from PIL import Image, ImageChops, ImageDraw  # noqa: E402

import aktor as A  # noqa: E402
import klocki as KL  # noqa: E402
import rzeczy as RZ  # noqa: E402
import scena as SW  # noqa: E402
import uklad as U  # noqa: E402
import uklad_mi as K  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_mi as J  # noqa: E402
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia  # noqa: E402
from papier import CX, CY, clamp, noise  # noqa: E402
from scena import P, RAMPA, STOPY, okrzyk, podpis, rampa, swiatlo, zawieszka_czas  # noqa: E402,F401

KL.ustaw(FILM / "build" / "klocki", "mi")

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


# ---------- skróty filmu: wnętrze z opisu, rzeczy w ruchu, auta, krowa ----------

def wnetrze(st, kolor, wzor="gladka", wzor_kolor=None, gzyms=None, cokol=None, boaz=None, okna=(), drzwi_=(), podl=("deski", (150, 110, 74)), opaska=None,
            seed=1, fuga=None):
    """Ściana, okna i podłoga jednym opisem. okna: [(prostokąt, barwa ramy, szprosy, obraz widoku)]; drzwi_: prostokąty otworów
    (skrzydło kładzie ujęcie przez drzwi()); podl: (rodzaj, barwa[, druga barwa])."""
    otw = [("okno", o[0]) for o in okna] + [("drzwi", d) for d in drzwi_]
    sciana(st, KL.sciana(SC_W, SC_H, kolor, wzor=wzor, wzor_kolor=wzor_kolor, gzyms=gzyms, cokol=cokol, boazeria=boaz, otwory=otw, opaska=opaska,
                         x0=SC_X0, y0=SC_Y0, seed=seed, fuga=fuga))
    for prost, rama, szpr, wid in okna:
        okno(st, prost, KL.okno(int(prost[2] - prost[0]), int(prost[3] - prost[1]), rama, szpr=szpr, seed=seed + 1), wid)
    podloga(st, KL.podloga(2400, 200, podl[0], podl[1], podl[2] if len(podl) > 2 else None, seed=seed + 2))


def rz(st, t, nazwa, img, x, y, h=None, w=None, p=None, anchor=(0.5, 1.0), rot=0.0, sx=1.0, z=0.0, rodzaj="rzecz", napisy=False, oprocz=(), crop=True, **kw):
    """Rzecz z klocka w (x, y): h albo w (domyślnie szerokość arkusza); napisy=True — kontrola „napis cały i odsłonięty”."""
    u = K.uk(st, t)
    p = P_LALKI + 0.004 if p is None else p
    wym = dict(h=h) if h else dict(w=w or img.size[0])
    u.put(nazwa, KL.spr(nazwa, img) if crop else KL.spr(nazwa, img, crop=False, pad=0), x, y, p, rodzaj, anchor=anchor, rot=rot, sx=sx, z=z, **wym, **kw)
    if napisy:
        for x0, y0, x1, y1, txt in KL.napisy(img):
            a = ark(nazwa, img)
            u.napis(nazwa, a.ulamek(x0, y0) + a.ulamek(x1, y1), txt, oprocz)
    k = (h / img.size[1]) if h else (w or img.size[0]) / img.size[0]
    return U.Geo(x, y, k, (anchor[0] * img.size[0], anchor[1] * img.size[1]), rot, sx, p)


def nitka(st, t, nazwa, pts, p, width=1.7, color=(236, 226, 200), alpha=0.95, z=0.0):
    """Nitka (łamana) należąca do obiektu `nazwa`."""
    with K.uk(st, t).obiekt(nazwa, "nitka", p=p):
        st.line(pts, p, width=width, color=color, alpha=alpha, z=z)


def gwiazda(st, t, nazwa, x, y, d, p=None, rot=0.0, nitka_do=None, sx=1.0, z=0.0, kolor=RZ.ZLOTO, seed=11, **kw):
    """Papierowa gwiazda (x, y — środek); nitka_do — punkt, do którego biegnie nitka od górnego ramienia. Zwraca czubek."""
    p = P_LALKI - 0.004 if p is None else p
    rz(st, t, nazwa, RZ.gwiazda(260 if d > 130 else 130, kolor, seed), x, y, w=d, p=p, anchor=(0.5, 0.53), rot=rot, sx=sx, z=z, **kw)
    dx, dy = SW._off(0, -d * 0.41, rot)
    if nitka_do:
        nitka(st, t, nazwa + " nitka", [(x + dx * abs(sx), y + dy), nitka_do], p, z=z - 0.001)
    return x + dx, y + dy


def opona(st, t, nazwa, x, y, d, p=None, felga="szprychy", droga=None, rot=0.0, sx=1.0, z=0.0, zuzycie=0.0, **kw):
    """Opona z boku (x, y — środek); droga — przebyta droga w px: obrót bez poślizgu (Wytyczne 1.22)."""
    if droga is not None:
        rot = rot + math.degrees(droga / (d / 2))
    rz(st, t, nazwa, RZ.opona(240, felga, zuzycie=round(zuzycie * 8) / 8), x, y, w=d, p=p, anchor=(0.5, 0.5), rot=rot, sx=sx, z=z, **kw)


def upadek(t, t0, y0, y1, dl=0.35, odb=0.12, dl_odb=0.22):
    """Ciężka rzecz spada z y0 na y1 (przyspiesza), odbija się raz o `odb` drogi i staje."""
    if t <= t0:
        return y0
    if t < t0 + dl:
        return y0 + (y1 - y0) * ((t - t0) / dl) ** 2
    k = (t - t0 - dl) / dl_odb
    return y1 - (y1 - y0) * odb * math.sin(math.pi * k) if k < 1 else y1


def auto(st, t, nazwa, x, y, h, rodzaj="1900", kolor=None, p=None, droga=None, ludzie=(), sx=1.0, skok=0.0, typ="hatchback", przechyl=0.0, felga=None, seed=91,
         swiatla=0.0):
    """Auto z obracającymi się kołami; (x, y) — środek dołu kół. Koła kręcą się z drogi `droga` (domyślnie x). ludzie: [(klucz, ułamek u, kw)] — siedzą
    w aucie (1900: nad burtą, dziś: za szybą). skok — podskok nadwozia (px)."""
    p = P_LALKI if p is None else p
    st_ = rodzaj == "1900"
    img = RZ.auto1900(kolor=kolor or (150, 62, 46), seed=seed) if st_ else RZ.auto_dzis(kolor=kolor or (90, 122, 128), typ=typ, seed=seed)
    kola, dk = (RZ.KOLA_1900, RZ.KOLO_1900) if st_ else (RZ.KOLA_DZIS, RZ.KOLO_DZIS)
    iw, ih = img.size
    k = h / ih
    dkp = dk * h
    dol = kola[0][1] * h + dkp / 2  # dół koła mierzony od góry arkusza
    gora = y - dol
    droga = x if droga is None else droga
    for i, (key, u, kw) in enumerate(ludzie):
        kw = dict(kw)
        hl = kw.pop("h", h * (1.02 if st_ else 0.95))
        bx = x + sx * (u - 0.5) * iw * k
        yb = gora + h * (0.42 if st_ else 0.62) - skok
        f = J.figura(key)
        K.lalka(st, t, kw.pop("nazwa", f"{nazwa} {key}"), key, bx, h=hl, y=yb + (f.stopa - J.BIODRO) * hl / f.wys, siedzi=True, flip=kw.pop("flip", sx), rzad=kw.pop("rzad", "lalki"),
                glebia=-0.9 + 0.1 * i if p == P_LALKI else kw.pop("glebia", -0.9), **kw)
    rz(st, t, nazwa, img, x, gora - skok, h=h, p=p, anchor=(0.5, 0.0), sx=sx, rot=przechyl)
    for i, (u, v) in enumerate(kola):
        opona(st, t, f"{nazwa} koło {i + 1}", x + sx * (u - 0.5) * iw * k, y - dkp / 2, dkp, p=p + 0.0006, felga=felga or ("szprychy" if st_ else "stal"), droga=droga * 1.0, z=0.01)
    if swiatla > 0:
        fx, fy = x + sx * (0.45 if st_ else 0.46) * iw * k, gora + h * (0.26 if st_ else 0.6) - skok
        st.put(J.glow(), fx, fy, p + 0.002, w=h * 0.9, anchor=(0.5, 0.5), mode="add", alpha=0.5 * swiatla, shadow=None, tint=(1.0, 0.9, 0.62))
    return dict(gora=gora, w=iw * k, przod=x + sx * 0.5 * iw * k, tyl=x - sx * 0.5 * iw * k)


def krowa(st, t, nazwa, x, y, h, p=None, sx=1.0, glowa=0.0, oczy="otwarte", idzie=0.0):
    """Krowa z ruchomą głową (glowa — stopnie, dodatnie w dół); (x, y) — środek dołu kopyt. Zwraca punkt pyska."""
    p = P_LALKI - 0.006 if p is None else p
    img = RZ.krowa()
    iw, ih = img.size
    k = h / ih
    hop = 3 * abs(math.sin(t * 7)) * idzie
    rz(st, t, nazwa, img, x, y - hop, h=h, p=p, anchor=(0.5, 1.0), sx=sx)
    kx, ky = x + sx * (RZ.KARK_KROWY[0] - 0.5) * iw * k, y - hop - (1 - RZ.KARK_KROWY[1]) * h
    g = RZ.krowa_glowa(oczy=oczy)
    r = sx * (glowa + 1.5 * noise(t, 17, 0.4))
    rz(st, t, nazwa + " głowa", g, kx, ky, h=h * 0.66, p=p + 0.0008, anchor=(0.16, 0.56), rot=r, sx=sx)
    dx, dy = SW._off(sx * h * 0.66 * 0.74, h * 0.66 * 0.12, r)
    return kx + dx, ky + dy


def mgla(st, t, y, p, h=200, w=1700, v=14.0, alpha=0.8, seed=131, x0=0.0, kolor=(244, 246, 240)):
    """Pas mgły płynący w poprzek (v px/s)."""
    st.put(KL.spr(f"mgła {seed}", RZ.mgla(seed=seed, kolor=kolor), rim=0, crop=False, pad=0), CX + x0 + v * (t - 3), y, p, w=w, anchor=(0.5, 0.5), sy=h / (w * 220 / 1400), alpha=alpha, shadow=None)


def platki(st, t, n=70, p=None, seed=5, v=(60, 130), kolor=(1.0, 1.0, 1.0), wiatr=20.0, alpha=0.95):
    """Płatki śniegu w całym kadrze (bibułowe kulki, trzy głębie)."""
    import random
    r = random.Random(seed)
    kul = Z0.prop("kulka")
    for i in range(n):
        x0, y0, vv, d, f = r.uniform(-100, 1380), r.uniform(0, 780), r.uniform(*v), r.uniform(5, 12), r.uniform(0, 6)
        y = (y0 + vv * (t + 3)) % 800 - 40
        x = (x0 + wiatr * t + 16 * math.sin(t * 1.1 + f) + 100) % 1480 - 100
        st.put(kul, x, y, (p or P.rekwizyty) - 0.004 * (i % 3), h=d, anchor=(0.5, 0.5), alpha=alpha, tint=kolor, shadow=None)


def poswiata(st, x, y, w, p, alpha=0.4, tint=(1.0, 0.86, 0.56)):
    st.put(J.glow(), x, y, p, w=w, anchor=(0.5, 0.5), mode="add", alpha=alpha, shadow=None, tint=tint)


def cien_w_rogu(st, sila=0.5):
    """Ciemność poza środkiem kadru (światło punktowe sceny): (x, y, p, promień, siła) ustawia ujęcie przez st.spot."""
    st.spot = (CX, CY, P_LALKI, 620, sila)


def sypie(t, t0, i, n, x0, y0, vx, vy, g=900.0):
    """Położenie i-tej z n lekkich rzeczy wyrzuconych w chwili t0: (x, y, obrót, czas) albo None przed startem."""
    dt = t - t0
    if dt < 0:
        return None
    a = ((i * 0.618) % 1.0) * 2 - 1
    b = ((i * 0.377 + 0.13) % 1.0)
    return x0 + vx * (0.4 + b) * dt + a * 120 * dt, y0 + vy * (0.6 + 0.5 * b) * dt + g * dt * dt / 2, 200 * a * dt, dt


def stolik(h=150, w=230, obrus=(240, 234, 222), do_ziemi=True, seed=161):
    """Okrągły stolik z obrusem do ziemi: (arkusz, powierzchnia blatu)."""
    return _stolik(h, w, obrus, do_ziemi, seed), {"blat": (w * 0.06, w * 0.94, h * 0.075)}


@KL.klocek
def _stolik(h, w, obrus, do_ziemi, seed):
    e = h * 0.075
    parts = []
    if not do_ziemi:
        parts += [(KL.R(w / 2 - 8, h * 0.3, w / 2 + 8, h - 8), (86, 60, 44), dict(edge=1)), (KL.P([(w * 0.28, h), (w * 0.72, h), (w * 0.56, h - 14), (w * 0.44, h - 14)]), (86, 60, 44), dict(edge=1))]
    d = h if do_ziemi else h * 0.5
    parts.append((KL.P([(3, e), (w - 3, e), (w - (0 if do_ziemi else 8), d - 6), (w * 0.8, d - 1), (w * 0.62, d - 8), (w * 0.44, d - 1), (w * 0.26, d - 8), (w * 0.1, d - 1), (0 if do_ziemi else 8, d - 6)]), obrus, dict(edge=2, shade=0.16)))
    parts.append((KL.E(w / 2, e, w / 2 - 2, e * 0.9), KL.sh(obrus, 1.06), dict(edge=1, kind="gladki")))
    im = KL.sklej(w, h, parts, seed)

    def rys(dr):
        for i in range(1, 7):  # fałdy obrusa
            x = w * i / 7
            dr.line([(x, e * 2.2), (x + (x - w / 2) * 0.06, d - 12)], fill=KL.sh(obrus, 0.8) + (130,), width=3)
    return KL.warstwa(im, rys)


# ---------- gra: siadanie, mieszanie, pęk gwiazd, krople ----------

def siada(key, t, t0, y_siedziska, h=312, dl=0.35, nogi=True):
    """Odwrotność wstaje(): od t0 lalka siada na siedzisku y_siedziska. Do lalki: **siada(...)."""
    k = A.gladko(A.okno(t, t0, t0 + dl))
    ys = y_siedzi(key, h, y_siedziska)
    siedzi = k >= 0.5
    return dict(y=STOPY + (ys - STOPY) * k, siedzi=siedzi, nogi=STOPY if (siedzi and nogi) else None)


def krag(t, x, y, rx=16, ry=5, v=5.0, f=0.0):
    """Punkt krążący po elipsie: dłoń mieszająca w garnku."""
    return x + rx * math.cos(v * t + f), y + ry * math.sin(v * t + f)


def krople(st, t, t0, x, y, n=8, vx=120, vy=-330, g=1100, kolor=(206, 120, 52), p=None, d=(8, 15), dl=0.9, seed=1, y_dol=None, nazwa="krople"):
    """Papierowe krople (okruszki, wióry) wyrzucone w chwili t0 z punktu (x, y); gasną po dl s albo na linii y_dol."""
    dt = t - t0
    if dt < 0 or dt > dl:
        return
    p = P.rekwizyty if p is None else p
    for i in range(n):
        a = SW._rnd(seed * 7 + i * 3) * 2 - 1
        b = 0.55 + 0.6 * SW._rnd(seed * 11 + i * 5)
        px, py = x + vx * a * dt * 1.6, y + vy * b * dt + g * dt * dt / 2
        if y_dol is not None and py > y_dol:
            continue
        s = d[0] + (d[1] - d[0]) * SW._rnd(seed + i)
        st.put(KL.spr(f"kropla {kolor}", kropla(kolor)), px, py, p, h=s, anchor=(0.5, 0.5), alpha=clamp((dl - dt) / 0.2), shadow=(1, 2, 2, 0.3))


@KL.klocek
def kropla(kolor=(206, 120, 52), seed=171):
    return KL.sklej(40, 40, [(KL.E(20, 20, 17, 17), kolor, dict(edge=1))], seed)


def pek(st, t, nazwa, x, y, d=64, kat=0.0, p=None, z=0.06, dl=(46, 84, 60), rozst=(-26, 4, 34)):
    """Pęk trzech gwiazd na nitkach z jednego węzła (x, y); kat — wychylenie pęku (stopnie, + w prawo)."""
    for i in range(3):
        k = math.radians(kat + 5 * math.sin(t * 2.3 + i))
        gx = x + rozst[i] * d / 64 + math.sin(k) * dl[i] * d / 64
        gy = y + (dl[i] * math.cos(k) + 20) * d / 64
        nitka(st, t, nazwa, [(x, y), (gx, gy - d * 0.36)], p or P_LALKI, z=z + 0.001 * i)
        gwiazda(st, t, nazwa, gx, gy, d, p=p or P_LALKI, rot=kat * 0.5 + 6 * math.sin(t * 1.9 + i * 2), z=z + 0.002 + 0.001 * i)


def plama_swiatla(st, x, y, w, h=None, p=None, kolor=(255, 232, 180), alpha=0.4):
    """Plama światła na podłodze albo ścianie (dodawana)."""
    st.put(KL.spr(f"plama {kolor}", KL.plama(420, 90, tuple(kolor))), x, y, P.droga + 0.002 if p is None else p, w=w, anchor=(0.5, 0.5), sy=(h or w * 90 / 420) / (w * 90 / 420),
           mode="add", alpha=alpha, shadow=None)


def snop(st, x, y, h, w=None, p=None, kolor=(255, 236, 196), alpha=0.35, rot=0.0):
    """Snop światła z punktu (x, y) w dół (dodawany)."""
    st.put(KL.spr(f"snop {kolor}", KL.snop(300, 520, tuple(kolor))), x, y, P_LALKI + 0.02 if p is None else p, h=h, anchor=(0.5, 0.0), sx=(w or h * 300 / 520) / (h * 300 / 520),
           rot=rot, mode="add", alpha=alpha, shadow=None)


def czapka(st, t, szk, key, rot=0.0, dy=0.0, dx=0.0, z=0.03, nazwa="czapka"):
    """Kapelusz lalki narysowanej bez kapelusza (klucz z goly(key)): leży na głowie, można go przechylić i unieść."""
    _, hat = U.bez_kapelusza(key)
    f = J.figura(key)
    x, y = szk["punkt_g"](150, 104)
    K.uk(st, t).put(nazwa, hat, x + dx, y - dy, szk["p"], "rzecz", h=f.ch * szk["sc"], anchor=((f.cw / 2) / f.cw, 104 / f.ch), rot=szk["rot"] + rot * szk["flip"], sx=szk["flip"], z=z, shadow=(2, 3, 2.5, 0.42))


def goly(key):
    """Klucz tej samej lalki bez nakrycia głowy (kapelusz kładzie czapka())."""
    return U.bez_kapelusza(key)[0]


_SKL = {}


def skl(w, h, parts, seed=0):
    """Drobiazg sklejony wprost w ujęciu: raz na zawsze (ten sam opis = ten sam arkusz, nie nowy w każdej klatce)."""
    k = (w, h, repr(parts), seed)
    if k not in _SKL:
        _SKL[k] = KL.sklej(w, h, parts, seed)
    return _SKL[k]


def przytnij(img, x0, y0, x1, y1):
    """Kawałek arkusza zapamiętany po wymiarach (KL.spr pamięta wycinki po obrazie, więc obraz musi żyć)."""
    k = (id(img), int(x0), int(y0), int(x1), int(y1))
    if k not in _SKL:
        _SKL[k] = (img.crop(k[1:]), img)
    return _SKL[k][0]


def niebo_barwy(st, gora, dol, chmury=None, y=-60, v=5.0, t=0.0, seed=181, **kw):
    """Niebo z dwóch barw odsłony (chmury płyną powoli razem z arkuszem)."""
    st.put(KL.spr(f"niebo {gora} {seed}", RZ.niebo2(2800, 780, tuple(gora), tuple(dol), chmury=tuple(chmury) if chmury else None, seed=seed, **kw), rim=0, crop=False, pad=0), CX + v * (t - 3), y, P.niebo, w=2800, anchor=(0.5, 0.0), shadow=None)


def pas(st, y, p, kolor, amp=40, faza=0.0, h=360, w=2600, trawa=True, okresy=1.4, snieg=False, seed=107, blur=None):
    """Pas ziemi (łąka, wzgórze, śnieg) w planie p; y — wysokość górnej fali."""
    st.put(KL.spr(f"pas {kolor} {seed} {p}", RZ.zbocze(w, h, tuple(kolor), amp=amp, faza=faza, trawa=trawa, okresy=okresy, snieg=snieg, seed=seed)), CX, y, p, w=w, anchor=(0.5, 0.0), shadow=(0, -3, 6, 0.25), blur=blur)


# ---------- książka-postać (przewodnik na cienkich nogach) ----------

def ksiazka_postac(st, t, nazwa, x, y, h, gr=18, flip=1, lean=0.0, hop=0.0, oczy="otwarte", patrzy=0.0, nogi=True, rece=(20, 20), rok="", p=None, z=0.0, ukl=0.0, mina=0.0, tytul="GUIDE"):
    """Przewodnik jako postać: zielona okładka, dwie nogi i ręce z pasków papieru, oczy-kropki nad etykietą.
    (x, y) — ziemia między stopami; ukl — ukłon w stopniach; rece — kąty rąk (0 zwisa, 90 w bok); gr — grubość w px arkusza."""
    p = P_LALKI if p is None else p
    nog = h * 0.2 if nogi else 0.0
    hb = h - nog
    img = RZ.ksiazka(120, 170, gr, tytul=tytul, rok=rok)
    podsk = abs(math.sin(t * 9)) * hop
    rot = lean + flip * ukl
    bx, by = x, y - nog - podsk
    k = hb / 170
    if nogi:
        for s in (-1, 1):
            sx_ = x + s * hb * 0.16
            krok_ = s * math.sin(t * 9) * hop * 0.9
            nitka(st, t, nazwa, [(bx + s * hb * 0.13, by - 3), (sx_ + krok_ * 0.5, y - nog * 0.45), (sx_ + krok_, y - 2)], p, width=max(2.4, h * 0.026), color=(58, 46, 40), alpha=1.0, z=z - 0.002)
            nitka(st, t, nazwa, [(sx_ + krok_ - 1, y - 2), (sx_ + krok_ + flip * h * 0.06, y - 2)], p, width=max(3, h * 0.032), color=(58, 46, 40), alpha=1.0, z=z - 0.002)
    rz(st, t, nazwa, img, bx, by, h=hb, p=p, rot=rot, z=z, napisy=False)
    g = lambda u, v: (bx + SW._off((u - 60) * k, (v - 170) * k, rot)[0], by + SW._off((u - 60) * k, (v - 170) * k, rot)[1])  # noqa: E731
    for i, s in enumerate((-1, 1)):
        a = g(18 if s < 0 else 112, 104)
        kat = math.radians(rece[i])
        L = hb * 0.3
        b = (a[0] + s * L * 0.55 * math.sin(kat), a[1] + L * 0.55 * math.cos(kat))
        c = (b[0] + s * L * 0.5 * math.sin(kat + 0.35), b[1] + L * 0.5 * math.cos(kat + 0.35))
        nitka(st, t, nazwa, [a, b, c], p, width=max(2.4, h * 0.024), color=(58, 46, 40), alpha=1.0, z=z + 0.003)
        with K.uk(st, t).obiekt(nazwa, "rzecz", p=p):
            st.put(KL.spr("dłoń książki", kropla((232, 190, 150))), c[0], c[1], p, h=h * 0.06, anchor=(0.5, 0.5), z=z + 0.004, shadow=(1, 1, 1, 0.3))
    mr = U.mrugniecia(17 + len(nazwa), t)
    for s in (-1, 1):
        ex, ey = g(64 + 17 * s + 5 * patrzy, 22 + 2 * mina)
        with K.uk(st, t).obiekt(nazwa, "rzecz", p=p):
            st.put(KL.spr("oko książki", kropla((250, 240, 214))), ex, ey, p, h=h * (0.05 if oczy == "otwarte" and not mr else 0.012), w=None, anchor=(0.5, 0.5), z=z + 0.005, shadow=None)
    return dict(punkt=g, gora=g(64, 4), rot=rot, k=k)


@KL.klocek
def ogniwo(d=22, kolor=(176, 150, 96), seed=173):
    im = KL.sklej(d, d, [(KL.E(d / 2, d / 2, d / 2 - 1, d * 0.34), kolor, dict(edge=1))], seed)
    a = Image.new("L", im.size, 255)
    ImageDraw.Draw(a).ellipse([d * 0.24, d * 0.34, d * 0.76, d * 0.66], fill=0)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), a))
    return im


def lancuch(st, t, nazwa, a, b, zwis=20.0, n=9, d=15, p=None, z=0.0, kolor=(176, 150, 96)):
    """Łańcuch z papierowych ogniw między punktami a i b (zwis w środku) albo zwisający swobodnie, gdy b leży pod a."""
    p = P_SC + 0.03 if p is None else p
    pts = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n + zwis * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
    with K.uk(st, t).obiekt(nazwa, "rzecz", p=p):
        for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
            st.put(KL.spr(f"ogniwo {kolor}", ogniwo(kolor=kolor)), (x0 + x1) / 2, (y0 + y1) / 2, p, w=d, anchor=(0.5, 0.5), rot=math.degrees(math.atan2(y1 - y0, x1 - x0)), sy=1.0 if i % 2 else 0.55, z=z + 0.0002 * i, shadow=(1, 2, 2, 0.35))


def rampa_dluga(st, *xs):
    """Rampa pod długą jazdą: kolejne odcinki desek na środkach xs (każdy 2200 px, na zakładkę)."""
    rampa(st)
    for x in xs:
        K.uk(st, st.t).put("rampa", J.stage_floor(), x, RAMPA, P.rampa - 0.0002, w=2200, anchor=(0.5, 0.0), shadow=None)
