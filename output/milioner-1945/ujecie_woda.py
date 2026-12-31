"""Ujęcie próbne filmu „The Weirdest Way to Get Rich in 1945”: długopis, który pisze pod wodą (otwarcie, 8,0 s, 1920 × 1080).

Reżyser 31.12.2026: „weź tego gościa i zrób tego Shortsa, pokaż mi jedno ujęcie, jak to będzie wyglądać; zachować nasz styl
papierowy, ale z animacją z tego linku”; potem: „nie dumbest, tylko weirdest i zrób film, a nie Shorts”. Z filmu z linku: ruch kreskówkowy (zamach, przestrzał, spłaszczenie), drgający
kontur tuszem, kreskowanie, wiszący licznik pieniędzy, promienie słońca na bogactwo. Nasze: papier, lalka, teatr, rampa.

Elementy: bohater wyskakuje zza lady z długopisem · szyldy z tytułem i PROFIT zjeżdżają na nitkach · zamach i ręka w kulę z wodą, plusk ·
pisze pod wodą HI FISH · rybka czyta, „?!” · klienci (kapelusz, marynarz, dama) wychylają się i się śmieją, HA! · na „buys” ręce
z banknotami w górę · słońce rozkłada się jak wachlarz, wyrasta złoty Nowy Jork · licznik do $541,000, DAY 1 → DAY 30 ·
banknoty lecą do niego, długopisy do nich · cylinder spada mu na głowę.

Kwestie lektora (nie wypalane w obrazie, Podręcznik „Rytm”): KWESTIE niżej.

Fakty (The New Yorker, 17.02.1951, o Miltonie Reynoldsie): sprzedaż od 29.10.1945 w Gimbels w Nowym Jorku po $12.50; hasło „It
writes under water”; pomysł z kartką na dnie miski z wodą; „the object was to make people tell each other what a ridiculous thing
it was to boast about”; po pierwszym miesiącu zysk netto po podatkach $541,000. Inscenizacja: bohater, rybka, „HI FISH”, cylinder.

python3 ujecie_woda.py arkusz | klatka 2.4 | klip [numery sekund do przerysowania, np. 0 5]     (Q=0.75 szkic 960 × 540, Q=1.5 pełny 1920 × 1080)
KRESKOWKA=1 — wariant minimalnie bardziej kreskówkowy (build/kreskowka/); KRESKOWKA=3 — to samo z wybranym bohaterem
„ostra karykatura” (build/karykatura/); bez zmiennej oryginał.
"""
import math
import os
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

import rysunki as R
from silnik import FPS, H, INK, KRES, NOWY, Q, W, WARIANT, Kamera, Spr, back, cien, clamp, drga, ease, klad, lerp, lokiec, obrys, pr, szum, tor, wej, wyh

HERE = Path(__file__).resolve().parent
BUD = HERE / "build" / {"1": "kreskowka", "3": "karykatura"}.get(WARIANT, "")
T = 8.0
SK = R.SK
OW, OH = int(round(W * Q)), int(round(H * Q))
# ---------- oś czasu ----------
ZAMACH, PLUSK = 1.14, 1.60
PISZE = (1.84, 3.02)
RYBA_CZYTA = 3.08
WYJMUJE = 3.46
TLUM, SMIECH, KUPUJE = 3.72, 4.02, 5.14
SLONCE = 5.44
LICZY = (5.56, 6.98)
RADOSC = 5.92
CYL = 6.62
KWESTIE = [(0.20, 1.70, "The weirdest way to get rich in 1945?"), (1.75, 3.40, "A pen that writes… under water."), (3.96, 5.02, "Everybody laughs."), (5.12, 6.72, "Then everybody buys one.")]
# ---------- geometria (jednostki sceny) ----------
HX, HY = 236, 448 if NOWY else 440  # środek twarzy
BARK_L, BARK_P = ((150, 366), (290, 366)) if NOWY else ((142, 356), (298, 356))  # zawiasy ramion w jednostkach lalki
LADA_Y = 806
KULA = (510, 694)
KART = (512, 762)
LU, LF = R.L.LU * SK, R.L.LF * SK


# ---------- pismo pod wodą ----------
def _litery(txt, x, y, h):
    """Kreski liter w kolejności pisania."""
    def luk(cx, cy, rx, ry, a, b, n=9):
        return [(cx + rx * math.cos(math.radians(a + (b - a) * j / n)), cy + ry * math.sin(math.radians(a + (b - a) * j / n))) for j in range(n + 1)]
    wz = {"H": (0.66, [[(0, 0), (0.02, 1)], [(0.64, 0), (0.62, 1)], [(0, 0.52), (0.64, 0.48)]]), "I": (0.12, [[(0.06, 0), (0.05, 1)]]),
          "F": (0.56, [[(0.02, 0), (0, 1)], [(0.02, 0.02), (0.56, 0)], [(0.02, 0.5), (0.44, 0.48)]]),
          "S": (0.56, [luk(0.28, 0.26, 0.27, 0.26, -30, -270) + luk(0.28, 0.75, 0.28, 0.25, -90, 150)])}
    out = []
    for c in txt:
        if c == " ":
            x += 0.42 * h
            continue
        sz, kr = wz[c]
        out += [[(x + u * h, y + v * h) for u, v in k] for k in kr]
        x += (sz + 0.24) * h
    return out, x


_, _x = _litery("HI FISH", 0, 0, 42)
PISMO, _ = _litery("HI FISH", KART[0] - _x / 2 + 5, KART[1] - 21, 42)


def _droga():
    """Punkty drogi pióra: (czas względny, x, y, czy pisze) — przeloty między kreskami szybsze."""
    pkt, czas, t = [], [], 0.0
    pop = PISMO[0][0]
    for k in PISMO:
        t += math.dist(pop, k[0]) / 2.4
        pkt.append((k[0], False)); czas.append(t)
        for a, b in zip(k, k[1:]):
            t += math.dist(a, b)
            pkt.append((b, True)); czas.append(t)
        pop = k[-1]
    return [c / t for c in czas], pkt


CZAS, DROGA = _droga()


def pioro(t):
    """(położenie końcówki, narysowane odcinki) w chwili t."""
    k = pr(t, PISZE[0], PISZE[1] - PISZE[0])
    odc = []
    for i in range(1, len(CZAS)):
        a, b = DROGA[i - 1][0], DROGA[i][0]
        if k >= CZAS[i]:
            if DROGA[i][1]:
                odc.append((a, b))
            continue
        q = (k - CZAS[i - 1]) / max(1e-6, CZAS[i] - CZAS[i - 1])
        p = (lerp(a[0], b[0], q), lerp(a[1], b[1], q))
        if DROGA[i][1] and k > 0:
            odc.append((a, p))
        return p, odc
    return DROGA[-1][0], odc


# ---------- kamera ----------
def kamera(t):
    x, y, z = tor(t, [(0, (330, 560, 1.16)), (0.62, (380, 584, 1.04)), (1.42, (400, 592, 1.0)), (1.80, (404, 604, 1.36), wyh), (3.46, (412, 608, 1.40)),
                      (3.90, (400, 592, 1.0), ease), (5.30, (400, 592, 1.02)), (5.52, (400, 592, 1.0), wyh), (6.55, (396, 590, 1.01)), (8.0, (352, 566, 1.10))])
    if KRES:  # większa głowa: na zbliżeniu kadr odrobinę wyżej, żeby nie ciąć włosów
        y -= tor(t, [(1.42, 0), (1.80, 30), (3.40, 30), (3.52, 48), (3.68, 48), (3.98, 0)]) * (1.4 if NOWY else 1)
    if NOWY:  # wyższa głowa: najazdy odrobinę szersze
        z = 1 + (z - 1) * 0.8
        x += tor(t, [(1.20, 0), (1.50, -44), (1.80, -64), (3.70, -60), (3.98, 0)])
        y -= tor(t, [(0, 50), (0.36, 46), (0.80, 0), (1.20, 0), (1.44, 30), (1.80, 0), (5.20, 0), (5.36, 22), (5.60, 0)])
    ws = 5.0 * math.exp(-7 * (t - PLUSK)) * (t > PLUSK) + 7 * math.exp(-7 * (t - SLONCE)) * (t > SLONCE) + 6 * math.exp(-8 * (t - CYL)) * (t > CYL)
    return Kamera(x, y, z, ws * math.sin(t * 71), ws * math.cos(t * 57))


# ---------- bohater ----------
def stan(t):
    """Poza bohatera: (przesunięcie y, spłaszczenie, przechył, głowa: obrót, przesunięcie, mina, wzrok, mrugnięcie)."""
    dy = tor(t, [(0, 165), (0.30, -26, wyh), (0.52, 6), (0.70, 0), (ZAMACH, 0), (1.40, -20), (PLUSK, 16, wej), (1.84, 0, back), (3.44, 0), (3.60, -14, wyh), (3.80, 0),
                 (KUPUJE, 0), (5.24, 12), (5.40, -34, wyh), (5.62, 0), (CYL, 0), (CYL + 0.07, 16, wyh), (CYL + 0.30, 0, back)])
    sq = tor(t, [(0, 0.10), (0.30, 0.07), (0.50, -0.05), (0.72, 0.0), (ZAMACH, 0), (1.40, 0.055), (PLUSK, -0.05, wej), (1.88, 0, back), (3.44, 0), (3.60, 0.035), (3.84, 0),
                 (KUPUJE, 0), (5.24, -0.05), (5.40, 0.07, wyh), (5.66, 0, back), (CYL, 0), (CYL + 0.07, -0.085, wyh), (CYL + 0.32, 0, back)])
    lean = tor(t, [(0, 0), (ZAMACH, 0), (1.40, -5), (PLUSK, 7, wej), (1.86, 4), (3.40, 4.6), (3.66, -3), (3.95, 0), (5.2, 0), (5.42, -3), (5.7, 0)])
    if t > RADOSC:  # taniec radości
        f = (t - RADOSC) * 2 * math.pi * 1.7
        dy += -9 * abs(math.sin(f)) * (1 if t < CYL - 0.12 or t > CYL + 0.35 else 0)
        lean += 2.2 * math.sin(f) * pr(t, RADOSC, 0.3)
    if KRES:  # kreskówka: ta sama gra, mocniejsza sprężystość
        sq *= 1.2 if NOWY else 1.7
    krok = 0
    if NOWY:  # długa głowa: łagodniejsze podskoki, a przy pisaniu krok w lewo, żeby łokieć nie wchodził na brodę
        dy += tor(t, [(0, 0), (0.30, 40), (0.60, 0), (5.24, 0), (5.40, 18), (5.62, 0)])
        lean -= tor(t, [(1.42, 0), (PLUSK, 5), (3.40, 4), (3.66, 0)])
        krok = tor(t, [(1.52, 0), (PLUSK + 0.06, -62), (3.40, -62), (3.66, 0)])
    sq += 0.007 * math.sin(t * 2 * math.pi / 3.3)
    grot = tor(t, [(0, -6), (0.45, 5), (0.8, 3), (ZAMACH, 3), (1.40, -9), (PLUSK, 9, wej), (1.9, 6), (3.0, 7), (3.2, 2), (3.8, -4), (4.3, -3), (4.5, 4), (5.1, 3), (5.36, -6), (5.6, 0), (8, 0)])
    grot += 1.2 * szum(t, 3, 1.4) + (3.0 * math.sin((t - RADOSC) * 2 * math.pi * 1.7 + 0.6) if t > RADOSC else 0)
    gdy = drga(t, 0.34, 7) + drga(t, PLUSK, 8) + drga(t, 5.4, 9) + drga(t, CYL, 10, 5, 6)
    mrug = any(a <= t < a + 0.125 for a in (0.86, 3.30, 4.46, 4.74))
    if t < 0.62:
        mina, wz = "zdziwienie", (0, 0)
    elif t < ZAMACH:
        mina, wz = "neutral", (4, -3)
    elif t < PLUSK:
        mina, wz = "zdziwienie", (4, -3) if t < 1.44 else (5, 4)
    elif t < RYBA_CZYTA:
        mina, wz = "neutral", (5, 5)
    elif t < WYJMUJE:
        mina, wz = "radosc", (0, 0)
    elif t < 3.9:
        mina, wz = "neutral", (0, 0)
    elif t < KUPUJE + 0.06:
        mina, wz = "neutral", ((-4, 5) if t < 4.46 else (4, 5) if t < 4.86 else (0, 0))
    elif t < RADOSC:
        mina, wz = "zdziwienie", (0, 3)
    elif CYL - 0.30 < t < CYL + 0.16:
        mina, wz = "zdziwienie", (0, -5)
    else:
        mina, wz = "radosc", (0, 0)
    if mina == "radosc":
        wz, mrug = (0, 0), False
    return dy, sq, lean, grot, gdy, mina, wz, mrug, krok


def _na_kadr(u, v, st):
    """Punkt lalki (jednostki lalki) → kadr, z podskokiem, spłaszczeniem i przechyłem wokół pasa."""
    dy, sq, lean = st[:3]
    x, y = (u - 220) * SK * (1 - 0.7 * sq), (v - 580) * SK * (1 + sq)
    r = math.radians(lean)
    return HX + st[8] + x * math.cos(r) - y * math.sin(r), HY + (580 - 211) * SK + dy + x * math.sin(r) + y * math.cos(r)


def cel_prawej(t, bark):
    """Dłoń z długopisem: (punkt, strona łokcia, kierunek pióra w stopniach od pionu w dół, albo None = wzdłuż przedramienia)."""
    (kx, ky), _ = pioro(t)
    odch = 14.0
    pis = (kx + R.PIORO * math.sin(math.radians(odch)) * -1, ky - R.PIORO * math.cos(math.radians(odch)))
    pokaz = (404 + 5 * szum(t, 8, 1.2), 372 + 6 * math.sin(t * 5.2))
    if t < 1.42:
        p = tor(t, [(0, (404, 505)), (0.28, (408, 300), wyh), (0.5, pokaz), (ZAMACH, pokaz), (1.40, (432, 272), wyh)])
        return p, 1, None
    if t < PISZE[0]:
        a, b = (432, 272), (DROGA[0][0][0] - R.PIORO * math.sin(math.radians(odch)), DROGA[0][0][1] - R.PIORO * math.cos(math.radians(odch)))
        k = wej(pr(t, 1.42, PLUSK - 1.42) * 0.86 + 0.14 * pr(t, 1.42, 0.05))
        q = tuple((1 - k) ** 2 * p + 2 * k * (1 - k) * s + k * k * n for p, s, n in zip(a, (628, 380), (526, 616)))
        return (q if t < PLUSK else tor(t, [(PLUSK, (526, 616)), (PLUSK + 0.09, (508, 664), wyh), (PISZE[0], b)])), -1, lerp(150, odch, k)
    if t < WYJMUJE:
        g = szum(t, 5, 6) * 1.2
        return (pis[0] + g, pis[1] + g), -1, odch
    kon = (DROGA[-1][0][0] - R.PIORO * math.sin(math.radians(odch)), DROGA[-1][0][1] - R.PIORO * math.cos(math.radians(odch)))
    if t < 3.74:
        return tor(t, [(WYJMUJE, kon), (3.60, (548, 500), wej), (3.74, (438, 284), wyh)]), -1, lerp(odch, 170, pr(t, 3.56, 0.18))
    opad = tor(t, [(3.74, (438, 284)), (3.98, (402, 392), ease), (5.12, (404, 404)), (5.36, (416, 330), wyh), (RADOSC, (400, 372)), (T, (400, 372))])
    if t > RADOSC:
        opad = (opad[0] + 5 * math.sin((t - RADOSC) * 10.7), opad[1] - 15 * abs(math.sin((t - RADOSC) * 2 * math.pi * 1.7)))
    return opad, 1, None


def cel_lewej(t):
    """Lewa dłoń: w dole za ladą, w radości łukiem na zewnątrz i w górę. Reżyser (kreska na klatce): łokieć na zewnątrz,
    ok. (2, 520), przedramię od niego w górę do środka — jak w lustrze prawej ręki."""
    if t < RADOSC - 0.18:
        return (108, 1000)
    p = tor(t, [(RADOSC - 0.18, (90, 985)), (RADOSC - 0.06, (-70, 720), wej), (RADOSC + 0.06, (-44, 440), lambda k: k), (RADOSC + 0.22, (78, 338), back), (T, (78, 338))])
    return p[0] + 4 * math.sin((t - RADOSC) * 10.7 + 1), p[1] - 15 * abs(math.sin((t - RADOSC) * 2 * math.pi * 1.7)) * pr(t, RADOSC + 0.1, 0.3)


def rysuj_bohatera(can, t, v, kam, st):
    """Tułów, ramiona, kaptur i głowa jako jeden kształt z jednym drgającym konturem; prawe przedramię osobno (idzie do kuli)."""
    dy, sq, lean, grot, gdy, mina, wz, mrug = st[:8]
    sx, sy = 1 - 0.7 * sq, 1 + sq
    w = Image.new("RGBA", can.size, (0, 0, 0, 0))
    pas = _na_kadr(220, 580, st)
    klad(w, R.bohater("tulow"), *pas, kam, 1, lean, sx, sy)
    bl, bp = _na_kadr(*BARK_L, st), _na_kadr(*BARK_P, st)
    c, strona, kpi = cel_prawej(t, bp)
    lok, dlon, kr, kp = lokiec(bp, c, LU, LF, strona)
    ll, dl, klr, klp = lokiec(bl, cel_lewej(t), LU, LF, -1)
    klad(w, R.bohater("ramie"), *bl, kam, 1, klr, -1)
    klad(w, R.bohater("przed", "piesc"), *ll, kam, 1, klp, -1)
    klad(w, R.bohater("ramie"), *bp, kam, 1, kr)
    klad(w, R.bohater("kaptur"), *pas, kam, 1, lean, sx, sy)
    szy = _na_kadr(220, 283, st)
    hsx, hsy = 1 - 0.5 * sq + 0.004 * gdy, 1 + 0.9 * sq - 0.006 * gdy
    if KRES and not NOWY:
        hsx, hsy = hsx * 1.07, hsy * 1.07
    klad(w, R.bohater("glowa", mina, wz, mrug, *((t >= CYL,) if NOWY else ())), szy[0], szy[1] + gdy * 0.4, kam, 1, lean + grot, hsx, hsy)
    w = obrys(w, 2.5 * Q, v)
    can.alpha_composite(cien(w, (9 * Q, 13 * Q), 9 * Q, 0.40))
    # czubek głowy (dla cylindra)
    r = math.radians(lean + grot)
    hh = (266 if NOWY else 180 * SK) * hsy
    czub = (szy[0] + math.sin(r) * hh, szy[1] + gdy * 0.4 - math.cos(r) * hh, lean + grot)
    return dict(lok=lok, dlon=dlon, kp=kp, kpi=kpi, czub=czub, bark=bp)


def rysuj_przedramie(can, t, v, kam, b):
    w = Image.new("RGBA", can.size, (0, 0, 0, 0))
    if b["kpi"] is None:
        kat = b["kp"] + 16
    else:
        kat = -b["kpi"]
    klad(w, R.dlugopis()[v], *b["dlon"], kam, 1, kat)
    klad(w, R.bohater("przed", "piesc"), *b["lok"], kam, 1, b["kp"])
    m = Image.new("L", can.size, 255)  # kontur znika przy łokciu, żeby ręka była jednym rękawem
    X, Y = kam.pkt(*b["lok"])
    rr = 62 * Q * kam.zp(1)
    ImageDraw.Draw(m).ellipse([X - rr, Y - rr, X + rr, Y + rr], fill=0)
    w = obrys(w, 2.5 * Q, v, maska=m.filter(ImageFilter.GaussianBlur(9 * Q)))
    can.alpha_composite(cien(w, (6 * Q, 9 * Q), 6 * Q, 0.34))
    r = math.radians(kat)
    return b["dlon"][0] - math.sin(r) * R.PIORO, b["dlon"][1] + math.cos(r) * R.PIORO


# ---------- tło: wieczór i złote słońce ----------
DOMY = [("empire", -470, 0.80, 7), ("blok", -330, 1.0, 6), ("chrysler", -205, 0.86, 5), ("waski", -80, 1.02, 3), ("schodki", 60, 0.98, 2), ("blok", 214, 0.92, 0), ("empire", 400, 1.0, 1), ("waski", 512, 1.0, 2),
        ("chrysler", 640, 0.98, 3), ("schodki", 790, 0.90, 4), ("blok", 940, 0.98, 5), ("empire", 1090, 0.84, 6), ("schodki", 1250, 0.80, 7)]


def tlo(t, v, kam, can):
    can.paste(R.tlo_papier((58, 112, 118), 7).crop((60, 60, 60 + OW, 60 + OH)), (0, 0))
    par = 0.35
    C = kam.pkt(HX, HY + 20, par)
    if t > SLONCE - 0.02:
        n, S = 26, 2
        cala = Image.new("L", (OW // S, OH // S), 0)
        ciem = Image.new("L", cala.size, 0)
        a, b = ImageDraw.Draw(cala), ImageDraw.Draw(ciem)
        obr = 5.0 * (t - SLONCE) + 14 * (1 - wyh(pr(t, SLONCE, 0.7)))
        for i in range(n):
            r = 1650 * Q / S * wyh(pr(t, SLONCE + 0.011 * i, 0.34))
            if r < 2:
                continue
            k0, k1 = math.radians(-90 + 360 * i / n + obr), math.radians(-90 + 360 * (i + 1.04) / n + obr)
            q = [(C[0] / S, C[1] / S), (C[0] / S + r * math.cos(k0), C[1] / S + r * math.sin(k0)), (C[0] / S + r * math.cos(k1), C[1] / S + r * math.sin(k1))]
            a.polygon(q, fill=255)
            if i % 2:
                b.polygon(q, fill=255)
        cala, ciem = (m.resize((OW, OH), Image.BICUBIC) for m in (cala, ciem))
        jas, zl = (R.tlo_papier(c, s).crop((40, 40, 40 + OW, 40 + OH)) for c, s in (((250, 216, 128), 8), ((236, 172, 62), 9)))
        sl = Image.composite(zl, jas, ciem)
        kr = obrys(_z_maska(sl, cala), 3.2 * Q, v) if t < SLONCE + 0.62 else sl
        can.alpha_composite(kr.convert("RGBA"))
    for zloty in (False, True):
        for i, (rodz, x, sk, kol) in enumerate(DOMY):
            if zloty:
                k = back(pr(t, SLONCE + 0.05 + 0.05 * kol, 0.42), 2.2)
                if k <= 0:
                    continue
                klad(can, R.wiezowiec(rodz, True)[0], x, 880, kam, 0.55, 0, sk * (1.12 - 0.12 * k), sk * k)
            elif t < SLONCE + 0.05 + 0.05 * kol + 0.42:
                klad(can, R.wiezowiec(rodz, False)[0], x, 880, kam, 0.55, 0, sk, sk)


def _z_maska(im, m):
    im = im.copy()
    im.putalpha(m)
    return im


# ---------- szyldy: tytuł i licznik ----------
TX, SZX = -152, 962
def licznik(t):
    k = pr(t, *(LICZY[0], LICZY[1] - LICZY[0]))
    return 541000 * (k ** 2.2 * (1 - k) + k * (1 - (1 - k) ** 2.6))


def szyld(can, t, v):
    kam = Kamera()
    d = ImageDraw.Draw(can)

    def nitki(x0, x, y, r, rozst):
        for dx in (-rozst, rozst):
            d.line([kam.pkt(x0 + dx, 90), kam.pkt(x + dx * math.cos(r), y + dx * math.sin(r) + 4)], fill=(236, 226, 200, 235), width=max(1, int(1.6 * Q)))
    ty = lerp(-130, 164, back(pr(t, 0.0, 0.42), 1.4))
    tk = -2 + drga(t, 0.30, 6, 1.3, 1.6) + 0.9 * math.sin(t * 1.6 + 1) + drga(t, SLONCE, 4, 2.4, 2)
    nitki(TX, TX, ty, math.radians(tk), 130)
    klad(can, R.tytul()[v], TX, ty, kam, 1, tk)
    zj = back(pr(t, 0.08, 0.46), 1.4)
    x, y = SZX, lerp(-150, 164, zj)
    kat = drga(t, 0.36, 7, 1.5, 1.6) + 1.0 * math.sin(t * 1.9) + drga(t, LICZY[1], 5, 3.2, 3) + (1.4 * math.sin(t * 47) if LICZY[0] < t < LICZY[1] else 0)
    s = 1.28 * (1 + 0.10 * math.exp(-6 * (t - LICZY[1])) * (t > LICZY[1]))
    r = math.radians(kat)
    nitki(SZX, x, y, r, 84 * 1.28)
    dz = 1 + int(29 * pr(t, *(LICZY[0], LICZY[1] - LICZY[0])) + 0.02)
    skok = (LICZY[0] < t < LICZY[1]) * 0.05 * (int(t * 12) % 2)
    klad(can, R.kartonik(f"DAY {dz}", 27), x - math.sin(r) * 151 * s, y + math.cos(r) * 151 * s, kam, 1, kat * 1.5, s + skok, s + skok)
    klad(can, R.szyld()[v], x, y, kam, 1, kat, s, s)
    # cyfry jak bębenki: każda przewija się w swoim okienku
    val = licznik(t)
    n = len(str(int(val)))
    f = R.font(int(43 * Q * 2))
    znaki = [("$", None)]
    for i in range(n - 1, -1, -1):
        p = val / 10 ** i
        c = p % 10
        niz = (val % 10 ** i) / 10 ** i if i else c % 1
        fr = c % 1 if (i <= 2 and LICZY[0] < t < LICZY[1]) else clamp((niz - 0.9) / 0.1)
        znaki.append((int(c), fr if t < LICZY[1] else 0.0))
        if i == 3:
            znaki.append((",", None))
    cw = {c: f.getlength(c) for c in "$,0"}
    sz = sum(cw["$"] if z == "$" else cw[","] if z == "," else cw["0"] * 1.03 for z, _ in znaki)
    ww, hh = int(196 * Q * 2), int(50 * Q * 2)
    pas = Image.new("RGBA", (ww, hh), (250, 243, 222, 0))
    dp = ImageDraw.Draw(pas)
    xx = (ww - sz) / 2
    for z, fr in znaki:
        if fr is None:
            dp.text((xx + cw[z] / 2, hh / 2), z, font=f, fill=(40, 96, 54, 255) if z == "$" else (48, 28, 22, 255), anchor="mm")
            xx += cw[z]
        else:
            for j in (0, 1):
                dp.text((xx + cw["0"] / 2, hh / 2 - (fr - j) * hh), str((z + j) % 10), font=f, fill=(48, 28, 22, 255), anchor="mm")
            xx += cw["0"] * 1.03
    klad(can, Spr(pas, 2 * Q, ww / 2, hh / 2), x - math.sin(r) * 83 * s, y + math.cos(r) * 83 * s, kam, 1, kat, s, s)


# ---------- kula, rybka, pismo ----------
def ryba(t):
    """(x, y, obrót, odbicie, tempo ogona)."""
    x, y = 588 + 7 * math.sin(t * 2.1), 688 + 5 * math.sin(t * 3.0)
    rot, sx = 4 * math.sin(t * 2.2), 1.0
    if t > PLUSK:
        k = tor(t, [(PLUSK, 0.0), (PLUSK + 0.14, 1.0, wyh), (2.05, 1.0), (2.45, 0.0)])
        x, y, rot = x + 14 * k, y - 16 * k, rot - 26 * k
    if t > RYBA_CZYTA - 0.1:
        k = tor(t, [(RYBA_CZYTA - 0.1, 0.0), (RYBA_CZYTA + 0.12, 1.0, back), (3.9, 1.0), (4.3, 0.0)])
        y, rot, x = y + 2 * k - 12 * k * abs(math.sin((t - RYBA_CZYTA) * 11)) * math.exp(-3 * max(0, t - RYBA_CZYTA)), rot - 20 * k, x + 2 * k
    if t > SLONCE:
        y -= 10 * abs(math.sin((t - SLONCE) * 8))
    return x, y, rot, sx, 16 if PLUSK < t < 2.4 else 8


def kula(can, t, v, kam, reka):
    """Kula z wodą; ręka w środku jest za przednim szkłem."""
    kol = drga(t, PLUSK, 4.5, 3.4, 4.2) + drga(t, WYJMUJE + 0.1, 2.5, 3.4, 5) + drga(t, SLONCE, 2.5, 4, 4)
    kx, ky = KULA
    r = math.radians(kol)
    ob = lambda x, y: (kx + (x - kx) * math.cos(r) - (y - ky - 130) * math.sin(r), ky + 130 + (x - kx) * math.sin(r) + (y - ky - 130) * math.cos(r))
    srodek = ob(kx, ky)
    klad(can, R.kula_tyl()[v], *srodek, kam, 1, kol)
    fala = drga(t, PLUSK, 7, 2.6, 2.6) + drga(t, WYJMUJE + 0.12, 5, 2.6, 3) + 0.8 * math.sin(t * 3)
    klad(can, R.woda("tafla"), *ob(kx, ky + R.WODA_Y), kam, 1, kol + fala * 0.35, 1, 1 + 0.05 * fala)
    klad(can, R.kartka(), *ob(*KART), kam, 1, kol - 1.5)
    _, odc = pioro(t)
    d = ImageDraw.Draw(can)
    gr = 5.6 * Q * kam.zp(1)
    for a, b in odc:
        A, B = kam.pkt(*ob(*a)), kam.pkt(*ob(*b))
        d.line([A, B], fill=(26, 54, 150, 255), width=int(round(gr)))
        for p in (A, B):
            d.ellipse([p[0] - gr / 2, p[1] - gr / 2, p[0] + gr / 2, p[1] + gr / 2], fill=(26, 54, 150, 255))
    x, y, rot, sx, tem = ryba(t)
    rr = math.radians(rot)
    ogx, ogy = x + 24 * math.cos(rr), y + 24 * math.sin(rr)
    klad(can, R.rybka("ogon")[v], ogx, ogy, kam, 1, rot + 16 * math.sin(t * tem), 0.86 + 0.14 * math.cos(t * tem))
    klad(can, R.rybka("cialo")[v], x, y, kam, 1, rot + 2 * math.sin(t * tem + 1))
    kon = rysuj_przedramie(can, t, v, kam, reka) if PLUSK - 0.05 <= t < 3.60 else None
    # bąbelki: przy dłoni i przy rybce
    rb = random.Random(4)
    for i in range(18):
        t0 = PLUSK + 0.02 + 0.13 * i * (1 if i > 5 else 0.25)
        u, zyc = t - t0, 0.75 + rb.random() * 0.4
        x0, y0, rz = 500 + rb.uniform(-46, 60), 752 - rb.random() * 60, rb.uniform(0.28, 0.62)
        if 0 < u < zyc and t0 < 3.6:
            yy = y0 - 150 * u
            if yy > ky + R.WODA_Y + 6:
                klad(can, R.babel(), x0 + 6 * math.sin(u * 14 + i), yy, kam, 1, 0, rz, rz)
    klad(can, R.woda("przod"), *srodek, kam, 1, kol)
    return kon


def krople(can, t, kam):
    r = random.Random(12)
    for t0, n, sila in ((PLUSK, 20, 1.0), (WYJMUJE + 0.12, 9, 0.6)):
        for i in range(n):
            u = t - t0 - 0.008 * (i % 4)
            vx, vy, sk, kol = r.uniform(-330, 330) * sila, -r.uniform(420, 960) * sila, r.uniform(0.7, 1.5), i % 2
            x0 = 510 + r.uniform(-70, 70)
            if 0 < u < 1.1:
                x, y = x0 + vx * u, 622 + vy * u + 1250 * u * u
                if y < 860:
                    klad(can, R.kropla(kol), x, y, kam, 1.05, math.degrees(math.atan2(-vx, vy + 2500 * u)) , sk, sk)


# ---------- klienci ----------
KLIENCI = [(("dama", 0), 384, 0.14, 0.92, 1150, 1), (("dama", 1), -66, 0.10, 0.96, 1160, 1), (("lysy", 0), 866, 0.18, 1.0, 1166, -1), (("kapelusz", 0), 108, 0.00, 1.0, 1176, 1), (("marynarz", 0), 634, 0.07, 0.96, 1176, -1),
           (("kapelusz", 1), -292, 0.20, 1.03, 1180, 1), (("dama", 2), 1096, 0.24, 1.0, 1172, -1)]  # (kto, x, spóźnienie, skala, linia kotwicy, strona ręki)
KROK = 0.075  # co tyle odlatuje następny banknot


def klienci(can, t, v, kam):
    """Tłum przy ladzie, od tyłu: wyskakują z dołu, trzęsą się ze śmiechu, na „buys” ręce w górę: banknot, potem długopis."""
    if t < TLUM:
        return
    for i, (kto, x, op, sk, dol, str_) in enumerate(KLIENCI):
        k = back(pr(t, TLUM + op, 0.36), 2.0)
        sm = pr(t, SMIECH + op, 0.15) * (1 - pr(t, 4.98, 0.12))
        f = (t - SMIECH) * 2 * math.pi * (5.2 + 0.6 * i) + i * 2
        kup = pr(t, KUPUJE + op * 0.6, 0.14)
        y = dol + 460 * (1 - k) - 13 * sm * abs(math.sin(f)) - 14 * drga(t, KUPUJE + op * 0.6, 1, 2.6, 4) - 9 * abs(math.sin((t - RADOSC) * 2 * math.pi * 1.7 + i)) * pr(t, RADOSC, 0.3)
        rot = 5.0 * sm * math.sin(f * 0.5 + i) + 1.4 * szum(t, 20 + i, 1.1) + (2.2 * math.sin((t - RADOSC) * 5.3 + i * 2) if t > RADOSC else 0)
        sq = (0.06 if KRES else 0.03) * sm * math.sin(f) + (0.10 * drga(t, KUPUJE + op * 0.6, 1, 2.6, 4) if KRES else 0)
        if kup > 0:  # ręka w górę, z barku tej postaci
            r = math.radians(rot)
            bx, by = 92 * str_ * 0.92 * sk, -196 * 0.92 * sk
            bark = (x + bx * math.cos(r) - by * math.sin(r), y + bx * math.sin(r) + by * math.cos(r))
            kr = lerp(105 * str_, -10 if x == 108 else 9 * str_, back(kup, 2.2)) + 7 * math.sin((t - KUPUJE) * 11 + i * 2)
            dl = 254 * 0.92 * sk
            rr = math.radians(kr)
            pie = (bark[0] + math.sin(rr) * dl, bark[1] - math.cos(rr) * dl)
            odd = LICZY[0] + 0.05 + KROK * i
            if t < odd:
                klad(can, R.banknot(), pie[0], pie[1] - 26, kam, 1.12, kr * 0.6 + 6 * math.sin(t * 17 + i), sk, sk)
            else:
                u = pr(t, odd, 0.42)  # banknot leci łukiem do niego
                if u < 1:
                    p = (lerp(pie[0], 190, u), lerp(pie[1] - 26, 720, u) - 80 * math.sin(math.pi * u))
                    klad(can, R.banknot(), *p, kam, 1.05, 420 * u, 1 - 0.35 * u, (1 - 0.35 * u) * math.cos(u * 9))
                w = pr(t, odd + 0.16, 0.40)  # a długopis łukiem do jego ręki
                if w > 0:
                    a = (404, 372)
                    s = (470, 640) if x < 236 else ((a[0] + pie[0]) / 2, 300)  # na lewo dołem, obok twarzy
                    p = tuple((1 - w) ** 2 * m + 2 * w * (1 - w) * q + w * w * n for m, q, n in zip(a, s, pie))
                    klad(can, R.dlugopis()[v], *p, kam, 1.08, lerp(180, 540 + 14 * str_, wyh(w)))
            klad(can, R.reka_klienta(kto)[v], *bark, kam, 1.12, kr, sk, sk)
        klad(can, R.klient(kto)[v], x, y, kam, 1.12, rot, sk * (1 - sq), sk * (1 + sq))


def deszcz(can, t, kam, przod):
    """Banknoty z góry, od chwili gdy licznik się rozpędza; przed bohaterem lecą tylko obok twarzy, reszta za nim."""
    r = random.Random(31)
    for i in range(64):
        t0 = 5.95 + 0.028 * i
        prz = i % 2 == 0
        x = r.choice((r.uniform(-420, 50), r.uniform(440, 1220), r.uniform(440, 1220))) if prz else r.uniform(-420, 1220)
        vy, f, sk, par = r.uniform(330, 520), r.uniform(0, 6), r.uniform(0.62, 0.95), 1.08 if prz else 0.8
        u = t - t0
        if u > 0 and prz == przod:
            y = 90 + vy * u
            if y < 1250:
                klad(can, R.banknot(), x + 34 * math.sin(u * 3.2 + f), y, kam, par, 28 * math.sin(u * 3.2 + f + 0.8), sk, sk * (0.35 + 0.65 * abs(math.cos(u * 4.1 + f))))


HA = [(SMIECH + 0.04, 5.04, 40, 650, 46, "HA!", -9), (SMIECH + 0.20, 5.08, 742, 640, 54, "HA!", 7), (SMIECH + 0.32, 5.02, -232, 610, 54, "HA!", -6), (SMIECH + 0.44, 5.12, 1010, 610, 46, "HA!", 10),
      (RYBA_CZYTA + 0.06, 3.84, 640, 566, 42, "?!", 9)]


def tabliczki(can, t, kam):
    for t0, t1, x, y, r, txt, kat in HA:
        k = back(pr(t, t0, 0.20), 3.0)
        if t < t0 or k <= 0:
            continue
        pad = wej(pr(t, t1, 0.24))
        if pad >= 1:
            continue
        g = math.sin((t - t0) * 30) * 3 * (txt == "HA!")
        klad(can, R.kartonik(txt, r), x, y + pad * 260, kam, 1.05, kat + g + 50 * pad, k * (1 - 0.5 * pad), k * (1 - 0.5 * pad))


def cylinder(can, t, v, kam, czub):
    t0 = CYL - 0.36
    if t < t0:
        return
    k = pr(t, t0, 0.36)
    cx, cy, rot = czub
    # siada na włosach (30 j. pod czubkiem)
    r = math.radians(rot)
    sx, sy = cx - math.sin(r) * 44, cy + math.cos(r) * 44
    if k < 1:
        x, y, a, s = lerp(330, sx, k), lerp(-80, sy, k ** 1.8), lerp(200, 0, k), 0.0
    else:
        x, y, a = sx, sy - 16 * abs(math.sin((t - CYL) * 9)) * math.exp(-7 * (t - CYL)), rot + drga(t, CYL, 9, 3.4, 5)
        s = -0.22 * math.exp(-14 * (t - CYL)) + drga(t, CYL, 0.08, 6, 7)
    klad(can, R.cylinder()[v], x, y, kam, 1, a, 1 - 0.6 * s, 1 + s)


def blyski(can, t, kam, kon):
    for t0, dx, dy, sk in ((0.52, 0, 0, 1.0), (0.80, 8, 14, 0.7), (6.05, 0, 0, 0.8), (7.1, 0, 0, 0.9)):
        u = pr(t, t0, 0.34)
        if 0 < u < 1:
            s = sk * math.sin(math.pi * u)
            klad(can, R.blysk(), kon[0] + dx, kon[1] + dy, kam, 1, 90 * u, s, s)


# ---------- wariant kreskówkowy: smugi za ręką i kreski uderzenia ----------
def _tusz(can, wielokat):
    d = ImageDraw.Draw(can)
    d.polygon(wielokat, fill=(255, 248, 226, 255))
    d.line(wielokat + wielokat[:2], fill=INK + (255,), width=max(1, round(2.2 * Q)), joint="curve")


def smugi(can, t, kam, st):
    """Trzy zwężające się smugi tam, gdzie dłoń była przed chwilą; pod bohaterem, więc twarzy nie zasłaniają."""
    bark = _na_kadr(*BARK_P, st)
    for od, do, cel in ((1.46, PLUSK + 0.04, lambda s: cel_prawej(s, bark)[0]), (RADOSC - 0.06, RADOSC + 0.20, cel_lewej)):
        if not od < t < do:
            continue
        for o, krok in ((-30, 0.012), (0, 0.024), (30, 0.015)):  # środkowa najdłuższa, żeby nie wyglądały jak zadrapania
            sl = [cel(max(od - 0.04, t - 0.02 - krok * j)) for j in range(6)]
            pkt = []
            for j, (p, n) in enumerate(zip(sl, sl[1:])):
                dx, dy = n[0] - p[0], n[1] - p[1]
                dl = math.hypot(dx, dy)
                if dl > 1:
                    pkt.append((p[0] - dy / dl * o, p[1] + dx / dl * o, -dy / dl, dx / dl, 11 * (1 - j / 5)))
            if len(pkt) > 2:
                _tusz(can, [kam.pkt(x + nx * g, y + ny * g) for x, y, nx, ny, g in pkt] + [kam.pkt(x - nx * g, y - ny * g) for x, y, nx, ny, g in pkt[::-1]])


def uderzenia(can, t, kam, czub):
    """Krótkie kreski rozchodzące się od miejsca uderzenia: plusk i cylinder."""
    for t0, x, y, r0, katy in ((PLUSK, KULA[0] + 40, 610, 150, (20, 40, 60, 80)), (CYL, czub[0], czub[1] - 60, 125, (-78, -48, 48, 78))):
        u = pr(t, t0, 0.26)
        if not 0 < u < 1:
            continue
        for k in katy:
            c, s = math.sin(math.radians(k)), -math.cos(math.radians(k))
            a, b, g = r0 + 95 * wyh(u), r0 + 95 * wyh(u) + 74 * (1 - u), 8 * (1 - u) + 1.5
            _tusz(can, [kam.pkt(x + c * a, y + s * a), kam.pkt(x + c * (a + b) / 2 - s * g, y + s * (a + b) / 2 + c * g), kam.pkt(x + c * b, y + s * b), kam.pkt(x + c * (a + b) / 2 + s * g, y + s * (a + b) / 2 - c * g)])


# ---------- klatka ----------
_winieta = None


def winieta():
    global _winieta
    if _winieta is None:
        y, x = np.mgrid[0:OH, 0:OW].astype(np.float32)
        r = np.sqrt(((x / OW - 0.42) / 0.62) ** 2 + ((y / OH - 0.42) / 0.60) ** 2)
        a = np.clip((r - 0.45) * 0.9, 0, 0.62)
        im = Image.new("RGBA", (OW, OH), (10, 18, 30, 0))
        im.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
        _winieta = im
    return _winieta


def klatka(t):
    v = int(t * 8 + 1e-6) % 3  # kreska przerysowana 8 razy na sekundę
    kam = kamera(t)
    can = Image.new("RGBA", (OW, OH), (58, 112, 118, 255))
    tlo(t, v, kam, can)
    st = stan(t)
    deszcz(can, t, kam, False)
    if KRES:
        smugi(can, t, kam, st)
    b = rysuj_bohatera(can, t, v, kam, st)
    klad(can, R.lada()[0], 400, LADA_Y, kam, 1)
    kon = kula(can, t, v, kam, b)
    klad(can, R.cena(), 266, 780, kam, 1, -8 + drga(t, 0.4, 10, 2.5, 3) + drga(t, PLUSK, 9, 3, 3) + drga(t, SLONCE, 12, 3, 2.5))
    if kon is None:
        kon = rysuj_przedramie(can, t, v, kam, b)
    cylinder(can, t, v, kam, b["czub"])
    krople(can, t, kam)
    blyski(can, t, kam, kon)
    if KRES:
        uderzenia(can, t, kam, b["czub"])
    noc = 1 - pr(t, SLONCE, 0.25)
    if noc > 0:
        w = winieta()
        can.alpha_composite(w if noc == 1 else _z_maska(w, w.getchannel("A").point(lambda q: int(q * noc))))
    deszcz(can, t, kam, True)
    klienci(can, t, v, kam)
    tabliczki(can, t, kam)
    klad(can, R.rampa(), 400 + 0.35 * (400 - kam.x), 998, Kamera(), 1, 0, 1.2, 1.2)
    szyld(can, t, v)
    can = can.convert("RGB")
    return ImageEnhance.Color(can).enhance(1.16) if KRES else can


# ---------- uruchamianie ----------
def rozgrzej():
    """Arkusze liczone równolegle do build/."""
    from concurrent.futures import ProcessPoolExecutor
    zad = [("tlo_papier", ((58, 112, 118), 7)), ("tlo_papier", ((250, 216, 128), 8)), ("tlo_papier", ((236, 172, 62), 9)), ("rampa", ()), ("tytul", ()), ("lada", ()), ("kula_tyl", ()), ("woda", ("tafla",)), ("woda", ("przod",)),
           ("kartka", ()), ("rybka", ("cialo",)), ("rybka", ("ogon",)), ("dlugopis", ()), ("szyld", ()), ("cena", ()), ("banknot", ()), ("cylinder", ()), ("kropla", (0,)), ("kropla", (1,)), ("babel", ()), ("blysk", ()),
           ("bohater", ("tulow",)), ("bohater", ("kaptur",)), ("bohater", ("ramie",)), ("bohater", ("przed", "piesc"))]
    zad += [(f, (k,)) for f in ("klient", "reka_klienta") for k in R.PLASZCZE]
    zad += [("wiezowiec", (d, z)) for d in ("empire", "chrysler", "blok", "schodki", "waski") for z in (False, True)]
    zad += [("bohater", g) for g in {("glowa",) + stan(i / FPS)[5:8] + ((i / FPS >= CYL,) if NOWY else ()) for i in range(int(T * FPS))}]
    zad = [z for z in zad if not (R.SKLAD / (z[0] + "_" + R.hashlib.md5(repr(z[1]).encode()).hexdigest()[:8] + ".pkl")).exists()]
    if zad:
        with ProcessPoolExecutor(4) as ex:
            list(ex.map(_licz, zad))


def _licz(z):
    getattr(R, z[0])(*z[1])


def _czesc(arg):
    i, n, kat = arg
    kl = range(i * n, min((i + 1) * n, int(T * FPS)))
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-", "-threads", "1", "-c:v", "libx264", "-crf", "16",
                          "-preset", "fast", "-pix_fmt", "yuv420p", f"{kat}/cz{i}.mp4"], stdin=subprocess.PIPE)
    for f in kl:
        p.stdin.write(klatka(f / FPS).tobytes())
    p.stdin.close()
    return p.wait()


def _mala(t):
    im = klatka(t)
    return im.resize((640, 360), Image.LANCZOS)


if __name__ == "__main__":
    from multiprocessing import Pool
    co = sys.argv[1] if len(sys.argv) > 1 else "arkusz"
    rozgrzej()
    BUD.mkdir(parents=True, exist_ok=True)
    if co == "klatka":
        klatka(float(sys.argv[2])).save(BUD / "klatka.png")
    elif co == "arkusz":
        ts = [float(x) for x in sys.argv[2:]] or [i * 0.4 + 0.02 for i in range(20)]
        with Pool(4) as p:
            ims = p.map(_mala, ts, 1)
        kol = 4
        a = Image.new("RGB", (640 * kol, 360 * math.ceil(len(ts) / kol)))
        for i, (t, im) in enumerate(zip(ts, ims)):
            ImageDraw.Draw(im).text((6, 4), f"{t:.2f}", fill=(255, 255, 0))
            a.paste(im, (640 * (i % kol), 360 * (i // kol)))
        a.save(BUD / "arkusz.png")
    else:
        kat = BUD
        n = math.ceil(int(T * FPS) / 8)
        with Pool(4) as p:
            assert not any(p.map(_czesc, [(i, n, kat) for i in ([int(x) for x in sys.argv[2:]] or range(8))], 1))
        (kat / "lista.txt").write_text("".join(f"file 'cz{i}.mp4'\n" for i in range(8)))
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(kat / "lista.txt"), "-c", "copy", str(kat / "obraz.mp4")], check=True)
        if (HERE / "build/efekty.wav").exists():  # dźwięk z dzwiek.py, ok. −16 LUFS
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(kat / "obraz.mp4"), "-i", str(HERE / "build/efekty.wav"), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,volume=-1.7dB", "-ar", "48000", "-c:v", "copy",
                            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(kat / "ujecie_woda.mp4")], check=True)
