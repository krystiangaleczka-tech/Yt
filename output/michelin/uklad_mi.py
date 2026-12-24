"""Pomocnicze funkcje układu filmu o Brasie na silniku uklad.py (Wytyczne 1.28 i 1.32).

Każda lalka ma ręce z łokciem (odwrotna kinematyka), meble mają powierzchnie blatu bez szpar,
a kontrola każdej klatki (kontrola_ukladu.py) weryfikuje zasięg dłoni i widoczność.
"""
import math

import scena as SW
import uklad as U
from scena import P, STOPY

RZEDY = dict(U.RZEDY_WNETRZA, tlo=P.miasto - 0.02, ekran=P.miasto + 0.008, za_meblem=P.lalki - 0.015)


def uk(st, t):
    u = getattr(st, "uklad", None)
    return u if u is not None and u.st is st else U.Uklad(st, t, RZEDY)


LUZ = 16.0  # px: o tyle cel dłoni może wypaść za zasięgiem ręki (kołysanie korpusu) — dłoń staje wtedy na końcu zasięgu


def _w_zasiegu(cel, reka):
    """Cel dłoni przycięty do zasięgu ręki, kiedy brakuje najwyżej LUZ px; większy brak zostaje błędem kontroli układu."""
    if cel is None or isinstance(cel, (int, float)):
        return cel

    def f(szk):
        c = cel(szk) if callable(cel) else cel
        if isinstance(c, (int, float)):
            return c
        S = szk["bark_" + reka]
        dx, dy = c[0] - S[0], c[1] - S[1]
        d, L = math.hypot(dx, dy), sum(szk["L"]) - 0.6
        lo = abs(szk["L"][0] - szk["L"][1]) + 1.0  # za blisko barku: dłoń na najmniejszym promieniu łokcia
        if 0.1 < d < lo:
            return S[0] + dx * lo / d, S[1] + dy * lo / d
        return (S[0] + dx * L / d, S[1] + dy * L / d) if L < d <= L + LUZ else c
    return f


def lalka(st, t, nazwa, key, x, h=312, przod=0.0, tyl=0.0, **kw):
    return uk(st, t).lalka(nazwa, key, x, h, przod=_w_zasiegu(przod, "przod"), tyl=_w_zasiegu(tyl, "tyl"), **kw)


def mebel(st, t, nazwa, key, x, h=175, y=STOPY, rzad="przod", glebia=0.0, k=1.0):
    return uk(st, t).mebel(nazwa, key, x, h, y=y, rzad=rzad, glebia=glebia, k=k)
