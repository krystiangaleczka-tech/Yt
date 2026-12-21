"""Układ sceny filmu Nintendo na wspólnym silniku (output/pracownia/uklad.py; Wytyczne 1.28 i 1.32)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pracownia"))

import uklad as U  # noqa: E402
import zestaw_nt as J  # noqa: E402
from scena import P, STOPY  # noqa: E402

U.ustaw(J)
RZEDY = dict(U.RZEDY_WNETRZA, tlo=P.miasto - 0.02, za_meblem=P.lalki - 0.015)


def uk(st, t):
    """Układ klatki (jeden na Stage): rejestr lalek, mebli, rzeczy i kontroli."""
    u = getattr(st, "uklad", None)
    return u if u is not None and u.st is st else U.Uklad(st, t, RZEDY)


def lalka(st, t, nazwa, key, x, h=312, **kw):
    return uk(st, t).lalka(nazwa, key, x, h, **kw)


def mebel(st, t, nazwa, key, x, h=175, y=STOPY, rzad="przod", glebia=0.0, k=1.0):
    return uk(st, t).mebel(nazwa, key, x, h, y=y, rzad=rzad, glebia=glebia, k=k)
