"""Zestaw dźwięków z syntezy dla ujęć filmu „Kraj 1822” (bez nagrań). Ścieżka ujęcia: S = Slad(sekundy); S.dodaj(dźwięk, chwila, głośność, x)."""
import math
import wave

import numpy as np

SR = 48000
rng = np.random.default_rng(11)
cz = lambda d: np.arange(int(d * SR)) / SR


def pasmo(s, lo, hi):
    f, q = np.fft.rfft(s), np.fft.rfftfreq(len(s), 1 / SR)
    return np.fft.irfft(f / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4), len(s))


def ton(f0, f1, d, gas=8.0, atak=0.004, harm=((1, 1.0),)):
    t = cz(d)
    fi = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * t / d) / SR
    return sum(a * np.sin(fi * h) for h, a in harm) * np.minimum(1, t / atak) * np.exp(-gas * t) * np.minimum(1, (d - t) / 0.01)


def szum(d, lo, hi, obw=lambda u: np.ones_like(u)):
    s = pasmo(rng.standard_normal(int(d * SR)), lo, hi)
    u = cz(d) / d
    return s / (np.abs(s).max() + 1e-9) * obw(u) * np.minimum(1, np.minimum(u, 1 - u) * d / 0.02 + 0.02)


swist = lambda d=0.25, lo=500, hi=2600: szum(d, lo, hi, lambda u: np.sin(np.pi * u) ** 2)
stuk = lambda f=170, d=0.14: ton(f * 1.5, f, d, 30, 0.001, ((1, 1), (2.7, 0.35))) + 0.35 * szum(d, 300, 3000, lambda u: np.exp(-18 * u))
papier = lambda d=0.2: szum(d, 1400, 7500, lambda u: np.sin(np.pi * u) ** 0.7 * (0.55 + 0.45 * np.sign(np.sin(u * 60))))
dzwon = lambda f, d=1.0, gas=5: ton(f, f, d, gas, 0.002, ((1, 1), (2.76, 0.45), (5.4, 0.2)))
pop = lambda f=420, d=0.09: ton(f * 0.55, f * 1.5, d, 26, 0.002)
moneta = lambda f=2600: dzwon(f, 0.5, 9) + 0.6 * dzwon(f * 1.34, 0.5, 11)
skrzyp = lambda f=300, d=0.3: ton(f, f * 1.35, d, 3, 0.03, ((1, 1), (2, 0.6), (3, 0.5), (5, 0.3))) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 46 * cz(d))))
fale = lambda d: szum(d, 120, 1500, lambda u: 0.55 + 0.45 * np.sin(u * d * 2.1))
deszcz = lambda d: szum(d, 1800, 9000) * 0.7 + szum(d, 300, 1200) * 0.3
pisz = lambda d=0.5: szum(d, 2200, 5200, lambda u: 0.4 + 0.6 * np.abs(np.sin(u * d * 26)))


def plusk(d=0.6, g=1.0):
    s = szum(d, 250, 5200, lambda u: np.minimum(1, u / 0.012) * np.exp(-6.5 * u)) + 0.8 * np.pad(ton(170, 62, 0.22, 14), (0, int(d * SR) - int(0.22 * SR)))
    return s * g


def komar(d):
    t = cz(d)
    fi = 2 * np.pi * np.cumsum(560 + 60 * np.sin(2 * np.pi * 1.7 * t) + 30 * np.sin(2 * np.pi * 7 * t)) / SR
    return (np.sin(fi) + 0.6 * np.sin(2 * fi) + 0.4 * np.sin(3 * fi)) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.05)


def cykady(d):
    t = cz(d)
    s = pasmo(rng.standard_normal(len(t)), 4200, 6800) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 19 * t))) * (0.6 + 0.4 * np.sin(2 * np.pi * 2.6 * t))
    return s / np.abs(s).max() * np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.05)


class Slad:
    def __init__(self, T, tempo=1.0):
        """tempo: ile sekund rozpisanych zdarzeń mieści się w sekundzie ujęcia (film.TEMPO); `T` i chwile w `dodaj` są w czasie rozpisanym."""
        self.T, self.n, self.tempo = T * tempo, int(round(T * SR)), tempo
        self.mix = np.zeros((self.n, 2))

    def dodaj(self, s, t, g=1.0, x=400):
        i = int(max(0, t) / self.tempo * SR)
        s = s[:max(0, self.n - i)] * g
        p = min(1, max(0, (x + 420) / 1640)) * 0.7 + 0.15
        self.mix[i:i + len(s), 0] += s * math.cos(p * math.pi / 2)
        self.mix[i:i + len(s), 1] += s * math.sin(p * math.pi / 2)

    def zapisz(self, plik):
        m = self.mix / max(1, np.abs(self.mix).max() / 0.92)
        with wave.open(str(plik), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((m * 32767).astype("<i2").tobytes())
