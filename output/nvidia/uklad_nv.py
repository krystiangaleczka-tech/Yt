"""Pomocnicze funkcje układu filmu NVIDIA na silniku uklad.py (Wytyczne 1.28 i 1.32).

Każda lalka ma ręce z łokciem (odwrotna kinematyka), meble mają powierzchnie blatu bez szpar,
a kontrola każdej klatki (kontrola_ukladu.py) weryfikuje zasięg dłoni i widoczność.
"""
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
