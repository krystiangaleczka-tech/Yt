"""Chwile słów lektora w ujęciach (z nagrania albo z tempa rozpiski) i głośność tła pod głosem — dla muzyka_proba.py i efekty_wg_rysunku.py.
Rysunek liczy słowa tak samo (miejsca/wspolne.sl), więc dźwięk trafia w tę samą klatkę także po nagraniu lektora."""
import re

import numpy as np
from dane import HAK, kwestia, okno_kwestii, slowa_kwestii, slowa_nagrania, ujecia

_UJ = {u[2]: u for u in ujecia()}


def _n(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def dlugosc(klucz):
    return _UJ[klucz][5]


def sl(klucz, slowo, n=1):
    """Chwila (s od początku ujęcia) n-tego wypowiedzenia `slowo`; słowo spoza kwestii to błąd, nie zgadywanie."""
    snd = _UJ[klucz][7]
    start, dl = okno_kwestii(snd, klucz in HAK)
    ws = [_n(s) for s in slowa_kwestii(kwestia(snd))]
    trafy = [i for i, s in enumerate(ws) if s.startswith(_n(slowo))]
    if len(trafy) < n:
        raise KeyError(f"{klucz}: w kwestii nie ma słowa „{slowo}”")
    i = trafy[n - 1]
    real = slowa_nagrania(snd)
    return start + (real[i] if real and len(real) == len(ws) else dl * i / max(1, len(ws)))


def koniec_kwestii(klucz):
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl


def okna_glosu():
    """(od, do) każdej kwestii na osi filmu."""
    out, t = [], 0.0
    for u in ujecia():
        a, dl = okno_kwestii(u[7], u[2] in HAK)
        if dl:
            out.append((max(0.0, t + a), t + a + dl))
        t += u[5]
    return out


def _biegnij(cel, w_dol, w_gore, start=1.0):
    """Obwiednia w 100 Hz goniąca `cel`: w dół w `w_dol` s, w górę w `w_gore` s (na pełną skalę 0–1)."""
    g, v, d, u = np.empty(len(cel)), start, 1 / (w_dol * 100), 1 / (w_gore * 100)
    for i, c in enumerate(cel):
        v = max(c, v - d) if c < v else min(c, v + u)
        g[i] = v
    return g


def _na_probki(g, n, sr):
    return np.interp(np.arange(n) * (100 / sr), np.arange(len(g)), g).astype(np.float32)


def sciszanie(okna, n, sr, db, przerwa=3.0, przed=0.25, wejscie=0.3, wyjscie=0.9):
    """Ściszenie ścieżki o `db` pod kwestiami, łagodnie; przerwy krótsze niż `przerwa` s zostają ściszone (Podręcznik → Dźwięk, 5)."""
    k = int(np.ceil(n / sr * 100)) + 1
    m, lo = np.zeros(k, bool), 10 ** (db / 20)
    laczone = []
    for a, b in sorted(okna):
        if laczone and a - laczone[-1][1] < przerwa:
            laczone[-1][1] = max(b, laczone[-1][1])
        else:
            laczone.append([a, b])
    for a, b in laczone:
        m[max(0, int((a - przed) * 100)):int(np.ceil(b * 100))] = True
    g = _biegnij(np.where(m, lo, 1.0), wejscie / (1 - lo), wyjscie / (1 - lo), lo if m[0] else 1.0)
    return _na_probki(g, n, sr)


def przystanki(gagi, cisze, n, sr, db=-9.0, dl=0.6):
    """Muzyka cichnie na puencie gagu o `db` na `dl` s (Podręcznik → Dźwięk, 9) i całkiem w celowej ciszy (od, do)."""
    k = int(np.ceil(n / sr * 100)) + 1
    cel, lo = np.ones(k), 10 ** (db / 20)
    for t in gagi:
        cel[max(0, int((t - 0.06) * 100)):int((t + dl) * 100)] = lo
    g = _biegnij(cel, 0.09, 0.8)
    c = np.ones(k)
    for a, b in cisze:
        c[int(a * 100):int(b * 100)] = 0.0
    return _na_probki(g * _biegnij(c, 0.5, 0.02), n, sr)
