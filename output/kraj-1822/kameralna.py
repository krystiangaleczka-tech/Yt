"""Skład kameralny: kontrabas, solowe skrzypce, altówka i wiolonczela, klawesyn, pianino z filcem, werbel miotełkami. Nagrania z bliska (kameralne_przygotuj.py), mały pokój zamiast sali.

Reżyser 1.01.2027: orkiestra w pierwszej połowie i w Paryżu brzmiała „jak darmowa biblioteka ze stocka”. Stąd: każda nuta z innego nagrania (kilka strun i siły dociśnięcia),
drobne nierówności czasu i siły jak u ludzi, prawie bez pogłosu, a w paśmie głosu (1–3 kHz) 4 dB mniej, żeby lektor miał miejsce.
"""
import functools
import json
import os
import re
from pathlib import Path

import numpy as np

from orkiestra import SR, Orkiestra, obwiednia, przestroj, wczytaj

KAT = Path(os.environ.get("KAMERALNE", Path.home() / "kameralne"))

# instrument: (nuty ze spisu, położenie −1…1, poziom dB, pogłos dB, wybrzmienie po puszczeniu s, zwykłe spóźnienie s)
SKLAD = {"kb": ("kbp", 0.04, -4.0, -17, 0.10, 0.006), "kba": ("kba", 0.04, -7.0, -13, 0.25, 0.0), "wcp": ("wcp", 0.26, -3.0, -13, 0.22, 0.002), "wca": ("wca", 0.24, -3.5, -10, 0.28, 0.0),
         "alp": ("alp", 0.14, -2.0, -12, 0.22, 0.003), "ala": ("ala", 0.14, -6.0, -10, 0.28, 0.0), "skp": ("skp", -0.26, -3.0, -12, 0.22, 0.0), "ska": ("ska", -0.26, -6.0, -10, 0.28, 0.0),
         "kl": ("kl", -0.34, -7.0, -12, 0.07, 0.0), "lut": ("kll", -0.34, -1.0, -12, 0.12, 0.0), "pn": ("pi", -0.10, -3.0, -12, 0.30, 0.004)}
SMYK = {"kba", "wca", "ala", "ska"}
FILC = 2400  # Hz: pianino tłumione filcem


@functools.cache
def spis():
    return json.loads((KAT / "gotowe/spis.json").read_text())


@functools.lru_cache(None)
def proba(ins, i):
    k = SKLAD[ins][0]
    a = np.load(KAT / "gotowe" / spis()[k][i]["plik"])
    if ins == "pn":
        f = np.fft.rfftfreq(len(a), 1 / SR)
        a = np.fft.irfft(np.fft.rfft(a, axis=0) / np.sqrt(1 + (f / FILC) ** 4)[:, None], len(a), axis=0).astype(np.float32)
    if ins in SMYK:  # cicho narastający smyk: poziom z 0,2–1,2 s
        p = float(np.sqrt((a[int(0.2 * SR):int(1.2 * SR)] ** 2).mean()))
    else:
        p = float(np.sqrt((a[:int(0.25 * SR)] ** 2).mean()))
    return a, p


@functools.lru_cache(None)
def miotelka(rodzaj, w, i):
    """Uderzenie miotełką (w = siła 1–12) albo pociągnięcie po naciągu."""
    L = sorted((KAT / "swirly/Samples" / rodzaj).glob("*.wav"))
    if rodzaj == "snare_main":
        L = [p for p in L if f"_vl{w}_" in p.name and p.name.endswith("_top.wav")]
    a, sr = wczytaj(L[i % len(L)])
    o, k = obwiednia(a, sr, 0.005)
    a = a[max(0, int(np.argmax(o > 0.25 * o.max())) * k - int(0.004 * sr)):]
    return a if sr == SR else przestroj(np.pad(a, ((1, 4), (0, 0))), sr / SR, 10**9)


class Kameralna(Orkiestra):
    def __init__(self, sek, seed=7):
        super().__init__(sek, seed=seed)
        self.ost, self.licz = {}, 0

    def nuta(self, ins, t, m, dl, gl=0.5, luz=None, atak=None, do=None, db=0.0, pan=None):
        if ins not in SKLAD:  # krótki smyk (sks, vas): nagrania z paczki VSCO, tu w małym pokoju
            return super().nuta(ins, t + self.r.gauss(0, 0.006), m, dl, gl, db=db + 4)
        k, p0, poz, pogl, rel, spoz = SKLAD[ins]
        self.spis.append((ins, t, m, dl, gl))
        gl = min(1, max(0.05, gl + self.r.gauss(0, 0.025)))
        S = spis()[k]
        W = max(s["w"] for s in S)
        chce = min(W, int(gl * (W + 1)))
        # najbliższa wysokość, pasująca siła, a z równych: ta, która grała najdawniej
        kand = sorted(range(len(S)), key=lambda i: (round(abs(S[i]["m"] - m)) + 0.9 * abs(S[i]["w"] - chce), self.ost.get((k, i), -1)))
        naj = [i for i in kand[:8] if round(abs(S[i]["m"] - m)) + 0.9 * abs(S[i]["w"] - chce) <= 1.0] or kand[:1]
        i = min(naj, key=lambda i: self.ost.get((k, i), -1))
        self.licz += 1
        self.ost[k, i] = self.licz
        if abs(S[i]["m"] - m) > 3.6:
            self.dalekie.add((ins, m))
        a, p = proba(ins, i)
        n = int((dl + 5 * rel) * SR)
        krok = 2 ** ((m - S[i]["m"] + self.r.gauss(0, 0.025)) / 12)
        d = przestroj(np.pad(a[:int(n * krok) + 8], ((1, 4), (0, 0))), krok, n).copy()
        x = np.arange(len(d)) / SR
        g = np.where(x < dl, 1, np.exp(-(x - dl) / rel * 2.3))
        if ins in SMYK:
            g = g * np.minimum(1, x / (atak or 0.09))
            if do is not None:
                g = g * 10 ** (26 * (do - gl) * np.clip(x / max(dl, 0.05), 0, 1) / 20)
        z = min(len(d), int(0.03 * SR))
        g[-z:] *= np.linspace(1, 0, z)
        self._poloz(d * g[:, None].astype(np.float32) * (0.1 / max(p, 1e-5)), t + spoz + self.r.gauss(0, 0.006 if luz is None else luz), p0 if pan is None else pan, poz + db - 26 * (1 - gl), pogl)
        self.ile += 1

    def miot(self, t, w=4, db=-22.0, rodzaj="snare_main", dl=None):
        self.licz += 1
        d = miotelka(rodzaj, w, self.licz * 7).copy()
        if dl:
            d = d[:int((dl + 0.15) * SR)]
            z = min(len(d), int(0.15 * SR))
            d[-z:] *= np.linspace(1, 0, z)[:, None]
        self._poloz(d * (0.1 / max(1e-5, float(np.sqrt((d[:int(0.08 * SR)] ** 2).mean())))), t + self.r.gauss(0, 0.005), 0.16, db + self.r.gauss(0, 0.8), -14)
        self.ile += 1

    def miks(self):
        """Mały pokój (0,35 s), −4 dB w paśmie głosu, mniej dudnienia na dole."""
        F = np.fft
        N, rg, d = self.n + SR, np.random.default_rng(11), int(0.5 * SR)
        x, f = np.arange(d) / SR, F.rfftfreq(d, 1 / SR)
        ir = np.zeros((d, 2))
        for lo, hi, rt in ((120, 500, 0.40), (500, 2500, 0.34), (2500, 8000, 0.20)):
            for c in (0, 1):
                ir[:, c] += F.irfft(F.rfft(rg.standard_normal(d)) / (1 + (lo / np.maximum(f, 1)) ** 6) / (1 + (f / hi) ** 6), d) * np.exp(-6.9 * x / rt)
        ir *= np.minimum(1, np.maximum(0, (x - 0.004) / 0.008))[:, None]
        pas = (f > 200) & (f < 4000)
        ir /= np.sqrt(np.mean([(np.abs(F.rfft(ir[:, c])[pas]) ** 2).mean() for c in (0, 1)]))
        for j, (ms, g) in enumerate(((4.1, 0.5), (6.7, 0.42), (9.3, 0.36), (12.9, 0.3), (17.0, 0.22))):
            ir[int(ms * SR / 1000), j % 2] += g
            ir[int((ms + 0.9) * SR / 1000), 1 - j % 2] += g * 0.6
        q = F.rfftfreq(N, 1 / SR)
        okt = np.log2(np.maximum(q, 1) / 1750)
        eq = 10 ** (-4.0 / 20 * np.exp(-(np.abs(okt) / 0.95) ** 4)) / (1 + (34 / np.maximum(q, 1)) ** 6) / np.sqrt(1 + (q / 13000) ** 4)
        eq *= 10 ** ((4.5 / (1 + (2600 / np.maximum(q, 1)) ** 3) - 3.0 / (1 + (q / 170) ** 3)) / 20)  # bez tego nuty z bliska są ciemne, a na telefonie słychać by było mało
        w = np.zeros((self.n, 2), np.float32)
        for c in (0, 1):
            w[:, c] = F.irfft((F.rfft(self.mokro[:, c], N) * F.rfft(ir[:, c], N) + F.rfft(self.sucho[:, c], N)) * eq, N)[:self.n]
        return w
