"""Chwile słów lektora w ujęciu i ściszanie pod głosem — wspólne dla muzyka.py i efekty.py (Podręcznik → Dźwięk, zasada 5).
Ujęcia w miejsca/*.py liczą chwile słów tak samo (wspolne.sl)."""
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
        raise KeyError(f"{klucz}: nie ma słowa „{slowo}” w kwestii")
    i = trafy[min(n, len(trafy)) - 1]
    real = slowa_nagrania(_UJ[klucz][7])
    if real and len(real) == len(ws):
        return start + real[i]
    return start + dl * i / max(1, len(ws))


def sciszanie(okna, n, sr, db, przerwa=3.0, przed=0.25, wejscie=0.3, wyjscie=0.9):
    """Mnożnik głośności (n próbek) ściszający ścieżkę o `db` pod kwestiami: schodzi w `wejscie` s od `przed` s przed kwestią,
    wraca w `wyjscie` s, a przerwy krótsze niż `przerwa` s zostają ściszone (muzyka nie podskakuje między zdaniami)."""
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


def os_filmu():
    """[(klucz, początek, długość)], długość filmu i okna kwestii (od, do) na osi filmu w sekundach."""
    t, out, okna = 0.0, [], []
    for u in ujecia():
        out.append((u[2], t, u[5]))
        if kwestia(u[7]):
            s, dl = okno_kwestii(u[7], u[2] in HAK)
            okna.append((t + s, t + s + dl))
        t += u[5]
    return out, t, okna
