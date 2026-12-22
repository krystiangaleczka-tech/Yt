"""Wspólna scena filmu: plany głębi, rampa, światło, tabliczki w strefie bezpiecznej, kurz i kreski uderzenia.

Dekoracje buduje się w miejsca/*.py z klocków; tu jest tylko to, co ma wyglądać tak samo w całym filmie.
"""
import math
import sys
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/gwiezdne-wojny/ujecia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import dane  # noqa: E402
import klocki as KL  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_gw as J  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, noise, settle  # noqa: E402,F401

P = J.P
RAMPA, STOPY = 676, 708  # górna krawędź rampy i linia stóp lalek (za rampą)
UJ = dane.ujecia()
KOL = [u[2] for u in UJ]
I = {k: i for i, k in enumerate(KOL)}


def pr(t, a, b):
    return clamp((t - a) / max(1e-6, b - a))


def _off(du, dv, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return c * du - s * dv, s * du + c * dv


def wejscie(k=1.0):
    return k


def stan(i):
    """Stan świata w ujęciu i: klucz, miejsce i wariant, powaga (sceny bez gagu)."""
    k = KOL[i]
    m, v = dane.WARIANT[k]
    return SimpleNamespace(klucz=k, idx=i, miejsce=m, wariant=v, powaga=k in dane.POWAGA)


# ---------- rampa z jasnych desek proscenium ----------

@KL.klocek
def _rampa(w=2400, h=150, kolor=(124, 80, 52), seed=7301):
    """Czoło sceny: jasna krawędź deski, pod nią ciemniejsze czoło z łączeniami i gwoździami."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), KL.sh(kolor, 0.55), dict(kind="gladki", contrast=1.2, rough=0, cien=0)),
                         (KL.R(-6, 0, w + 6, 20), KL.sh(kolor, 1.18), dict(kind="gladki", contrast=1.1, edge=1, rough=1.0))], seed)

    def rys(d):
        for y in range(4, 20, 5):
            d.line([(0, y), (w, y + 1)], fill=KL.sh(kolor, 0.8) + (110,), width=1)
        for x in range(90, w, 236):
            d.line([(x, 0), (x, h)], fill=(20, 12, 10, 190), width=3)
            for dx in (-14, 14):
                d.ellipse([x + dx - 3, 34, x + dx + 3, 40], fill=(24, 18, 16, 220))
    return KL.warstwa(im, rys)


def rampa(st, kolor=(124, 80, 52)):
    u = getattr(st, "uklad", None)
    kw = dict(w=2300, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))
    spr = KL.spr("rampa", _rampa(kolor=kolor), rim=0, crop=False, pad=0)
    if u is not None:
        u.put("rampa", spr, CX, RAMPA, P.rampa, **kw)
    else:
        st.put(spr, CX, RAMPA, P.rampa, **kw)


# ---------- napisy przed sceną ----------

def _w_kadrze(st, x, y, p, szer, wys=46, m=6):
    """Tabliczka w strefie bezpiecznej (Wytyczne 1.36): 64 px od boków, 48 px od góry, dół najwyżej y = 576."""
    for _ in range(3):
        sx, sy = st.cam.screen(x, y, p)
        kx = (st.cam.screen(x + 1, y, p)[0] - sx) or 1.0
        ky = (st.cam.screen(x, y + 1, p)[1] - sy) or 1.0
        hw, hh = szer * kx / 2 + m, wys * ky + m
        x += (clamp(sx, 64 + hw, W - 64 - hw) - sx) / kx
        y += (clamp(sy, 48 + m, 576 - hh) - sy) / ky
    return x, y


def zawies(st, spr, x, y, p, k, t, seed, nazwa, **kw):
    if k <= 0:
        return
    Z0.hang(st, spr, x, y, p, k, t, seed, **kw)
    u = getattr(st, "uklad", None)
    if u is not None and u.st is st and st.items:
        u.wl[len(st.items) - 1] = nazwa
        u.obiekty.setdefault(nazwa, {}).update(rodzaj="tekst" if k >= 0.98 else "znak", p=p)


def podpis(st, t, tekst, x, y, t0=0.4, trwanie=2.4, h=46):
    """Papierowa tabliczka na nitce: imię, miejsce, rok."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.65:
        return
    k = pr(dt, 0.0, 0.5) * (1.0 - pr(dt, trwanie, trwanie + 0.45))
    if k <= 0.01:
        return
    spr = Z0.tag(tekst, 34)
    p = P.rekwizyty + 0.02
    x_, y_ = _w_kadrze(st, x, y, p, spr.w * h / spr.h, wys=h)
    zawies(st, spr, x_, y_, p, k, t, 90 + len(tekst), f"podpis „{tekst}”", drop=420, sway=1.5, h=h, shadow=(4, 6, 6, 0.4), blur=0)


# ---------- uderzenia i kurz ----------

@lru_cache(None)
def _klebek():
    """Obłoczek kurzu z bibuły: miękki brzeg, kilka zachodzących kół."""
    im = KL.sklej(120, 100, [(KL.M(KL.E(44, 58, 32, 28), KL.E(72, 46, 34, 30), KL.E(80, 66, 26, 22)), (214, 204, 186), dict(kind="gladki", rough=2.6, cien=0)),
                             (KL.E(60, 44, 18, 14), (234, 226, 210), dict(kind="gladki", cien=0, rough=2.6))], 7311)
    return Sprite(im, "gw-kurz", rim=0, clean=False)


def kurz(st, t, t0, x, y, p, sila=1.0, ile=7, seed=1, trwa=0.7, barwa=(1.0, 0.97, 0.9), h=34):
    """Kurz po upadku albo uderzeniu: kłębki rozchodzą się na boki po ziemi i opadają."""
    dt = t - t0
    if not 0.0 <= dt <= trwa:
        return
    k = dt / trwa
    for i in range(ile):
        r = ((seed * 131 + i * 77) % 100) / 100.0
        kier = -1 if i % 2 else 1
        xx = x + kier * (14 + (60 + 90 * r) * (1 - (1 - k) ** 2.2)) * sila
        yy = y - (10 + 26 * r) * math.sin(math.pi * min(1.0, k * 1.1)) * sila
        st.put(_klebek(), xx, yy, p, h=h * (0.5 + 0.9 * k) * (0.7 + 0.5 * r) * sila, anchor=(0.5, 0.7), rot=kier * 40 * k + 60 * r,
               alpha=0.85 * (1 - k) ** 1.2, tint=barwa, shadow=(2, 3, 4, 0.2), blur=0, z=0.3 + 0.001 * i)


def kreski(st, t, t0, x, y, p, r=70, ile=9, trwa=0.22, kolor=(250, 236, 200), od=0.0, do=360.0, gr=3.2):
    """Kreski uderzenia rozchodzące się promieniście (krótko, jak nacięcia w papierze)."""
    dt = t - t0
    if not 0.0 <= dt <= trwa:
        return
    k = dt / trwa
    for i in range(ile):
        a = math.radians(od + (do - od) * (i + 0.5) / ile)
        r0, r1 = r * (0.55 + 0.5 * k), r * (0.8 + 0.75 * k)
        st.line([(x + math.cos(a) * r0, y + math.sin(a) * r0), (x + math.cos(a) * r1, y + math.sin(a) * r1)], p, width=gr * (1 - k) + 0.6,
                color=kolor, alpha=0.95 * (1 - k * 0.6), z=0.5)


# ---------- światło ----------

def swiatlo(st, w, t, barwa=(1.0, 1.0, 1.0), dim=1.0, reflektor=None, migot=0.012):
    """Końcowe światło sceny. reflektor — (x, y, plan, promień, ciemność poza plamą 0..1)."""
    pw = 0.45 if w.powaga else 0.0
    st.grade = (barwa[0] * (1 - 0.08 * pw), barwa[1] * (1 - 0.05 * pw), barwa[2])
    st.dim = dim * (1.0 + migot * noise(t, 5, 5.0))
    st.spot = reflektor
