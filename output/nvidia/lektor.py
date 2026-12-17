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


def sciszanie(okna, n, sr, db, przerwa=3.0, przed=0.25, wejscie=0.3, wyjscie=0.9):
    """Mnożnik głośności (n próbek) ściszający ścieżkę o `db` pod kwestiami lektora — Podręcznik → Dźwięk, zasada 5.
    `okna`: (od, do) kwestii na osi filmu w sekundach. Łagodnie: ściszenie zaczyna się `przed` s przed kwestią, schodzi
    w `wejscie` s i wraca w `wyjscie` s, a przerwy krótsze niż `przerwa` s zostają ściszone (muzyka nie podskakuje między
    zdaniami). Obwiednia liczy się co 10 ms i dopiero potem rozciąga na próbki."""
    import math

    import numpy as np
    k = int(math.ceil(n / sr * 100)) + 1
    m = np.zeros(k, bool)
    for a, b in okna:
        m[max(0, int(a * 100)):min(k, int(math.ceil(b * 100)))] = True
    d = np.diff(m.astype(np.int8))
    on, off = np.flatnonzero(d == 1) + 1, np.flatnonzero(d == -1) + 1
    for o in off:
        nx = on[on > o]
        if len(nx) and nx[0] - o < przerwa * 100:
            m[o:nx[0]] = True
    for o in np.flatnonzero(np.diff(m.astype(np.int8)) == 1) + 1:
        m[max(0, o - int(przed * 100)):o] = True
    lo = 10 ** (db / 20)
    cel = np.where(m, lo, 1.0)
    g, v = np.empty(k), 1.0
    a_dol, a_gora = (1 - lo) / (wejscie * 100), (1 - lo) / (wyjscie * 100)
    for i in range(k):
        v = max(cel[i], v - a_dol) if cel[i] < v else min(cel[i], v + a_gora) if cel[i] > v else v
        g[i] = v
    return np.interp(np.arange(n) * (100 / sr), np.arange(k), g).astype(np.float32)


def okna_glosu(sceny):
    """(od, do) każdej kwestii na osi filmu z render.SCENES: (początek, koniec, ruch, tekst, start kwestii, długość)."""
    return [(a + vs, a + vs + vl) for a, _b, _r, txt, vs, vl in sceny if txt and vl]
