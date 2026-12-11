"""Chwile słów lektora w ujęciu (z nagrania albo z tempa rozpiski) — dla dźwięku (efekty.py, dzwiek_baza.py).
Ujęcia w miejsca/*.py liczą to samo przez wspolne.sl."""
import re

from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia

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


def po_kw(klucz, d=0.18):
    """Chwila tuż po końcu kwestii lektora w ujęciu."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl + d
