"""Orkiestra w kodzie: gra nagranymi próbkami prawdziwych instrumentów (Versilian Studios Chamber Orchestra 2: Community Edition, licencja CC0, github.com/sgossner/VSCO-2-CE, gałąź SFZ).

Paczka próbek leży poza repo (3 GB): zmienna środowiskowa VSCO albo katalog ~/vsco obok repo; pobiera ją pobierz_probki.sh.
Użycie: O = Orkiestra(sekundy); O.nuta("vl", t, midi, dlugosc, glosnosc 0–1); O.perk("timp", …); O.miks() → tablica stereo 48 kHz.
"""
import math
import os
import random
import re
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np

SR = 48000
PACZKA = next((p for p in (Path(os.environ.get("VSCO", "/brak")), Path(__file__).resolve().parents[3] / "vsco", Path.home() / "vsco") if (p / "Strings").exists()), None)

# instrument: (plik sfz, położenie −1…1, poziom dB, ile pogłosu dB, wybrzmienie po puszczeniu s)
INSTR = {
    "vl": ("ViolinEnsSusVib", -0.32, -6, -9, 0.30), "vl2": ("ViolinEnsSusVib", -0.10, -8, -9, 0.30), "vlt": ("ViolinEnsTrem", -0.26, -11, -8, 0.30), "vlp": ("ViolinEnsPizz", -0.24, -2, -11, 9), "vls": ("ViolinEnsSpic", -0.26, -8, -11, 9),
    "va": ("ViolaEnsSusVib", 0.18, -7, -9, 0.30), "vat": ("ViolaEnsTrem", 0.18, -11, -8, 0.30), "vap": ("ViolaEnsPizz", 0.18, -3, -11, 9), "vas": ("ViolaEnsSpic", 0.18, -9, -11, 9),
    "vc": ("CelloEnsSusVib", 0.24, -6, -10, 0.34), "vct": ("CelloEnsTrem", 0.24, -10, -9, 0.34), "vcp": ("CelloEnsPizz", 0.22, -2, -12, 9), "vcs": ("CelloEnsSpic", 0.22, -7, -12, 9),
    "cb": ("ContrabassSusVB", 0.20, -6, -13, 0.34), "cbt": ("ContrabassTrem", 0.20, -9, -11, 0.34), "cbp": ("ContrabassPizz", 0.16, -1, -14, 9), "cbs": ("ContrabassSpic", 0.16, -6, -13, 9),
    "svl": ("SViolinVib", -0.12, -6, -7, 0.34), "sks": ("SViolinSpic", -0.26, -11, -12, 9), "fl": ("FluteSusVib", -0.14, -6, -9, 0.16), "fls": ("FluteStac", -0.14, -6, -10, 9), "picc": ("PiccoloStac", -0.10, -14, -10, 9), "ob": ("OboeSusVib", 0.08, -7, -9, 0.14), "obs": ("OboeStac", 0.08, -11, -10, 9),
    "cl": ("ClarinetSus", -0.14, -4, -10, 0.14), "cls": ("ClarinetStac", -0.14, -5.5, -11, 9), "fg": ("BassoonVib", 0.16, -6, -11, 0.14), "fgs": ("BassoonStac", 0.12, -4, -12, 9),
    "hn": ("FHornSus", -0.30, -6, -7, 0.24), "hns": ("FHornStac", -0.30, -8, -8, 9), "tp": ("TrumpetSusVib", 0.28, -8, -9, 0.18), "tps": ("TrumpetStac", 0.28, -11.5, -10, 9), "tpm": ("TrumpetHarmonMuteSus", 0.28, -9, -9, 0.16),
    "tb": ("TromboneSus", 0.28, -8, -9, 0.20), "tbs": ("TromboneStac", 0.28, -11, -10, 9), "tu": ("TubaSus", 0.24, -8, -11, 0.20), "tus": ("TubaStac", 0.24, -6, -12, 9),
    "hp": ("Harp", -0.36, -4, -8, 9), "gl": ("Glockenspiel", -0.20, -17, -8, 9), "xy": ("Xylophone", 0.22, -12, -11, 9), "mr": ("Marimba", -0.26, -1, -10, 9), "fn": ("UprightPiano", -0.04, -5, -8, 0.9),
    "timp": ("Timpani", 0.06, -4, -8, 9), "timr": ("TimpaniRolls", 0.06, -8, -8, 0.5), "org": ("OrganQuiet", 0.0, -6, -7, 0.5), "orgp": ("OrganQuietPedal", 0.0, -7, -8, 0.5), "dzw": ("TubularBells", -0.34, -12, -5, 9),
}
CZEKA = {"vl", "vl2", "va", "vc", "cb", "svl", "vlt", "vat", "vct", "cbt"}  # smyczki długie: wejście miękkie


def wczytaj(p):
    with wave.open(str(p), "rb") as w:
        n, k, b, sr = w.getnframes(), w.getnchannels(), w.getsampwidth(), w.getframerate()
        r = w.readframes(n)
    if b == 2:
        a = np.frombuffer(r, "<i2").astype(np.float32) / 32768
    elif b == 3:
        q = np.frombuffer(r, np.uint8).reshape(-1, 3).astype(np.int32)
        a = ((q[:, 0] | q[:, 1] << 8 | q[:, 2] << 16) ^ 0x800000).astype(np.float32) / 8388608 - 1
    else:
        a = np.frombuffer(r, "<i4").astype(np.float32) / 2147483648
    a = a.reshape(-1, k)
    return (a if k == 2 else np.repeat(a[:, :1], 2, 1)), sr


def obwiednia(a, sr, okno=0.02):
    m = (a ** 2).mean(1)
    k = max(1, int(okno * sr))
    return np.sqrt(np.add.reduceat(m, np.arange(0, len(m), k)) / k), k


@lru_cache(None)
def probka(p, dluga):
    """(dźwięk, częstotliwość próbkowania, początek nuty w próbkach, poziom): początek = gdzie próbka naprawdę się odzywa, żeby nuta trafiała w miarę."""
    a, sr = wczytaj(p)
    o, k = obwiednia(a, sr)
    sz = o[: int(2.5 * sr / k)].max() if dluga else o.max()
    pocz = int(np.argmax(o > sz * (0.16 if dluga else 0.25))) * k
    poziom = np.sort(o[int(pocz / k):int(pocz / k) + int((1.6 if dluga else 0.12) * sr / k) + 1])[-max(1, int((0.6 if dluga else 0.03) * sr / k)):].mean()
    return a, sr, max(0, pocz - int(0.012 * sr)), float(poziom)


@lru_cache(None)
def sfz(nazwa):
    s = re.sub(r"//.*", "", (PACZKA / f"{nazwa}.sfz").read_text(errors="replace"))
    kat = (re.search(r"default_path=([^\r\n]*)", s) or [0, ""])[1].strip().replace("\\", "/")
    R, grupa = [], {}
    for blok in re.split(r"(?=<(?:region|group|global|control)>)", s):
        d = dict(re.findall(r"(\w+)=([^\r\n]+?)(?=\s+\w+=|\s*[\r\n]|\s*$)", blok))
        if blok.startswith("<group>"):
            grupa = d
        if blok.startswith("<region>") and "sample" in d:
            d = {**grupa, **d}
            p = PACZKA / (kat + d["sample"].strip().replace("\\", "/"))
            if p.exists():
                R.append(dict(p=p, lo=int(d.get("lokey", d.get("key", 0))), hi=int(d.get("hikey", d.get("key", 127))), klucz=int(d.get("pitch_keycenter", d.get("key", 60))), lv=int(d.get("lovel", 0)), hv=int(d.get("hivel", 127)), st=float(d.get("tune", 0))))
    assert R, nazwa
    return R


def przestroj(a, krok, n):
    """Odczyt próbki z innym krokiem (wysokość dźwięku), splajn Catmulla-Roma, najwyżej n próbek wyniku."""
    n = min(n, int((len(a) - 4) / krok))
    if n <= 0:
        return np.zeros((0, 2), np.float32)
    x = np.arange(n) * krok + 1
    i = x.astype(np.int64)
    f = (x - i).astype(np.float32)[:, None]
    p0, p1, p2, p3 = a[i - 1], a[i], a[i + 1], a[i + 2]
    return p1 + 0.5 * f * (p2 - p0 + f * (2 * p0 - 5 * p1 + 4 * p2 - p3 + f * (3 * (p1 - p2) + p3 - p0)))


# kotły i ich tremola nagrano obok wysokości zapisanej w pliku SFZ; tu wysokość zmierzona z widma (MIDI)
ZMIERZONE = {"Timpani1_Hit": 41.5, "Timpani2_Hit": 46.7, "Timpani3_Hit": 49.4, "Timpani4_Hit": 52.2, "Timpani5_Hit": 54.5, "Timpani1_Roll": 41.8, "Timpani2_Roll": 47.3, "Timpani3_Roll": 48.6, "Timpani4_Roll": 52.1}

NUTY = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def midi(s):
    """"A4" → 69, "Bb3" → 58, "C#5" → 73."""
    m = re.fullmatch(r"([A-G])([#b]?)(-?\d)", s)
    return 12 * (int(m[3]) + 1) + NUTY[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]]


class Orkiestra:
    def __init__(self, sek, ogon=4.0, seed=5):
        self.sek, self.n = sek, int((sek + ogon) * SR)
        self.sucho, self.mokro = np.zeros((self.n, 2), np.float32), np.zeros((self.n, 2), np.float32)
        self.r, self.ile, self.kolej, self.dalekie, self.spis = random.Random(seed), 0, {}, set(), []

    def _poloz(self, d, t, pan, db, pogl):
        i = int(t * SR)
        if i < 0:
            d, i = d[-i:], 0
        d = d[: max(0, self.n - i)]
        if not len(d):
            return
        k = (pan + 1) * math.pi / 4
        sr_ = d.mean(1, keepdims=True)
        d = (0.35 * d + 0.65 * sr_) * np.array([math.cos(k), math.sin(k)], np.float32) * 1.35 * 10 ** (db / 20)
        self.sucho[i:i + len(d)] += d
        self.mokro[i:i + len(d)] += d * 10 ** (pogl / 20)

    def nuta(self, ins, t, m, dl, gl=0.6, luz=0.006, atak=None, do=None, db=0.0, pan=None):
        """Jedna nuta: t w sekundach filmu, m = MIDI, dl sekundy, gl 0–1 (barwa próbki i głośność); do: głośność na końcu (wzbieranie / cichnięcie)."""
        nazwa, p0, poz, pogl, rel = INSTR[ins]
        self.spis.append((ins, t, m, dl, gl))
        v = max(1, min(127, int(20 + 107 * gl)))
        R = sfz(nazwa)
        kand = [r for r in R if r["lo"] <= m <= r["hi"]] or [r for r in R if abs(r["klucz"] - m) == min(abs(q["klucz"] - m) for q in R)]
        if abs(kand[0]["klucz"] - m) > 7:
            self.dalekie.add((ins, m))
        w = [r for r in kand if r["lv"] <= v <= r["hv"]] or [min(kand, key=lambda r: abs(r["lv"] - v))]
        k = (ins, m)
        self.kolej[k] = self.kolej.get(k, -1) + 1
        r = w[self.kolej[k] % len(w)]
        dluga = rel < 5
        a, sr, pocz, poziom = probka(r["p"], dluga)
        klucz = ZMIERZONE.get("_".join(r["p"].name.split("_")[:2]), r["klucz"])
        krok = 2 ** ((m - klucz + r["st"] / 100 + self.r.uniform(-0.03, 0.03)) / 12) * sr / SR
        n = int((dl + (rel if dluga else 3.5)) * SR)
        d = przestroj(a[pocz:], krok, n).copy()
        if not len(d):
            return
        x = np.arange(len(d)) / SR
        g = 1.0
        if dluga:
            at = atak if atak is not None else (0.05 if ins in CZEKA else 0.012)
            g = np.minimum(1, x / at) * np.where(x < dl, 1, np.exp(-(x - dl) * 4.6 / rel))
            if do is not None:
                g = g * 10 ** (30 * (do - gl) * np.clip(x / max(dl, 0.05), 0, 1) / 20)
        else:
            g = np.minimum(1, x / 0.002)
        ogon = min(len(d), int(0.02 * SR))
        g[-ogon:] *= np.linspace(1, 0, ogon)
        d = d * g[:, None].astype(np.float32) * (0.1 / max(poziom, 1e-5))
        self._poloz(d, t + self.r.uniform(-luz, luz), p0 if pan is None else pan, poz + db - 30 * (1 - gl), pogl)
        self.ile += 1

    def perk(self, plik, t, gl=0.6, db=-8.0, pan=0.0, pogl=-9.0, szczyt=False, dl=None, zanik=0.3):
        """Próbka perkusji z pliku; szczyt: chwila t to najgłośniejszy moment (narastający talerz), a nie początek."""
        p = PACZKA / plik
        a, sr, pocz, poziom = probka(p, False)
        d = przestroj(a[0 if szczyt else pocz:], sr / SR, int(20 * SR)).copy()
        if szczyt:
            o, k = obwiednia(d, SR, 0.05)
            t -= int(np.argmax(o)) * k / SR
        if dl is not None and len(d) > dl * SR:
            d = d[: int((dl + zanik) * SR)]
            z = len(d) - int(dl * SR)
            d[-z:] *= np.linspace(1, 0, z)[:, None] ** 2
        self._poloz(d * (0.1 / max(poziom, 1e-5)), t, pan, db - 30 * (1 - gl), pogl)
        self.ile += 1

    def miks(self):
        import numpy.fft as F
        N = self.n + 3 * SR
        rg = np.random.default_rng(3)
        d = int(2.9 * SR)
        x = np.arange(d) / SR
        # sala: wczesne odbicia i zanik, który szybciej gaśnie w górze pasma
        ir = np.zeros((d, 2), np.float32)
        f = F.rfftfreq(d, 1 / SR)
        for lo, hi, rt, gg in ((90, 300, 2.1, 0.75), (300, 1200, 2.1, 1.0), (1200, 4000, 1.7, 0.95), (4000, 11000, 0.95, 0.75)):
            for c in (0, 1):
                s = F.irfft(F.rfft(rg.standard_normal(d)) / (1 + (lo / np.maximum(f, 1)) ** 6) / (1 + (f / hi) ** 6), d)
                ir[:, c] += gg * s * np.exp(-6.9 * x / rt) / math.sqrt(rt)
        ir *= np.minimum(1, np.maximum(0, (x - 0.018) / 0.03))[:, None]
        pas = (f > 200) & (f < 4000)  # średnie wzmocnienie sali w środku pasma = 1, więc poziom pogłosu w INSTR mówi prawdę
        ir /= np.sqrt(np.mean([(np.abs(F.rfft(ir[:, c])[pas]) ** 2).mean() for c in (0, 1)]))
        for j, (ms, g) in enumerate(((13, 0.34), (19, 0.30), (27, 0.24), (34, 0.20), (43, 0.17), (57, 0.12))):
            ir[int(ms * SR / 1000), j % 2] += g
            ir[int((ms + 2.3) * SR / 1000), 1 - j % 2] += g * 0.7
        wy = np.zeros((self.n, 2), np.float32)
        q = F.rfftfreq(N, 1 / SR)
        gora = 1 / (1 + (28 / np.maximum(q, 1)) ** 6) * (1 + 0.30 / (1 + (3800 / np.maximum(q, 1)) ** 2))  # cięcie pod 28 Hz, odrobina powietrza u góry
        for c in (0, 1):
            M_ = F.rfft(self.mokro[:, c], N) * F.rfft(ir[:, c], N)
            wy[:, c] = F.irfft((M_ * 1.5 + F.rfft(self.sucho[:, c], N)) * gora, N)[: self.n]
        return wy


def zapisz(a, plik):
    a = np.clip(a, -1, 1)
    with wave.open(str(plik), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((a * 32767 + np.random.default_rng(1).uniform(-0.5, 0.5, a.shape)).astype("<i2").tobytes())
