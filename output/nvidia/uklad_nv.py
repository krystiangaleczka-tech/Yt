"""Pomocnicze funkcje układu filmu NVIDIA na silniku uklad.py (Wytyczne 1.28 i 1.32).

Każda lalka ma ręce z łokciem (odwrotna kinematyka), meble mają powierzchnie blatu bez szpar,
a kontrola każdej klatki (kontrola_ukladu.py) weryfikuje zasięg dłoni i widoczność.
"""
from functools import lru_cache

import numpy as np

import scena as SW
import uklad as U
import zestaw_nv as J
from scena import P, STOPY

RZEDY = dict(U.RZEDY_WNETRZA, tlo=P.miasto - 0.02, ekran=P.miasto + 0.008, za_meblem=P.lalki - 0.015)


def uk(st, t):
    u = getattr(st, "uklad", None)
    return u if u is not None and u.st is st else U.Uklad(st, t, RZEDY)


def lalka(st, t, nazwa, key, x, h=312, **kw):
    return uk(st, t).lalka(nazwa, key, x, h, **kw)


def mebel(st, t, nazwa, key, x, h=175, y=STOPY, rzad="przod", glebia=0.0, k=1.0):
    return uk(st, t).mebel(nazwa, key, x, h, y=y, rzad=rzad, glebia=glebia, k=k)


def na(st, t, nazwa, key, mebel_n, fu, h, pow_="blat", **kw):
    return uk(st, t).na(nazwa, key, mebel_n, pow_, fu, h, **kw)


@lru_cache(None)
def _dol_rek(key):
    """Dokładny dolny brzeg alfy rekwizytu (ułamek wysokości), aby nie zostawiał szpary nad blatem."""
    sp = J.rek(key)
    a = np.array(sp.mips[0].getchannel("A"))
    ys = np.where(a.max(axis=1) > 20)[0]
    return float(ys[-1] + 1) / sp.h if len(ys) else 1.0


def blat_y(st, t, mebel_n):
    """Zwraca (y_blatu, p_nad_blatem) obliczone dokładnie z górnej krawędzi alfy mebla."""
    u = uk(st, t)
    _, by = u.powierzchnia(mebel_n, "blat", 0.5)
    p = u.obiekty[mebel_n]["p"] + 0.003
    return by, p


def na_blacie(st, t, nazwa, key, mebel_n, x, h, tekst="", dy=0.0, rot=0.0, sx=1.0, z=0.06,
              lustro=False, blur=None, shadow=(3, 5, 6, 0.36)):
    """Stawia rekwizyt bezpośrednio na górnej krawędzi blatu mebla bez żadnej szpary."""
    u = uk(st, t)
    by, p = blat_y(st, t, mebel_n)
    by = by + dy
    spr = J.rek(key, tekst=tekst, lustro=lustro)
    u.put(nazwa, spr, x, by, p, "rzecz", h=h, anchor=(0.5, _dol_rek(key)),
          rot=rot, sx=sx, z=z, blur=blur, shadow=shadow)
    return x, by, p


def rzecz_w_dloni(st, t, nazwa, key, szk, h, tekst="", chwyt=(0.5, 0.5), rot=0.0, reka="przod", z=0.08, napis=False):
    if szk is None:
        return None
    u = uk(st, t)
    hx, hy = szk[reka]["dlon"]
    lustro = bool(napis and szk["flip"] < 0)
    spr = J.rek(key, tekst=tekst, lustro=lustro)
    sx = 1 if lustro else (1 if szk["flip"] >= 0 else -1)
    if lustro:
        chwyt = (1 - chwyt[0], chwyt[1])
    u.put(nazwa, spr, hx, hy, szk["p"], "rzecz", h=h, anchor=chwyt, rot=rot * szk["flip"], sx=sx, z=z)
    u.dotyka(nazwa, (hx, hy, szk["p"]), f"{nazwa}: w dłoni", 3.0)
    return (hx, hy)
