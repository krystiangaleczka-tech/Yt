"""Efekty dźwiękowe ujęcia „woda” z syntezy (bez nagrań i bez lektora): każde zdarzenie z osi czasu ma dźwięk w tej samej chwili."""
import math
import wave
from pathlib import Path

import numpy as np

import ujecie_woda as U

SR = 48000
N = int(U.T * SR)
mix = np.zeros((N, 2), np.float64)
rng = np.random.default_rng(5)


def dodaj(s, t, g=1.0, x=360):
    i = int(t * SR)
    s = s[:max(0, N - i)] * g
    p = min(1, max(0, x / 720)) * 0.6 + 0.2
    mix[i:i + len(s), 0] += s * math.cos(p * math.pi / 2)
    mix[i:i + len(s), 1] += s * math.sin(p * math.pi / 2)


def cz(d):
    return np.arange(int(d * SR)) / SR


def pasmo(s, lo, hi):
    f = np.fft.rfft(s)
    q = np.fft.rfftfreq(len(s), 1 / SR)
    return np.fft.irfft(f * (1 / (1 + (lo / np.maximum(q, 1)) ** 4)) * (1 / (1 + (q / hi) ** 4)), len(s))


def ton(f0, f1, d, gas=8.0, atak=0.004, harm=((1, 1.0),), krz=1.0):
    t = cz(d)
    f = f0 + (f1 - f0) * (t / d) ** krz
    fi = 2 * np.pi * np.cumsum(f) / SR
    return sum(a * np.sin(fi * h) for h, a in harm) * np.minimum(1, t / atak) * np.exp(-gas * t) * np.minimum(1, (d - t) / 0.01)


def szum(d, lo, hi, obw):
    t = cz(d)
    s = pasmo(rng.standard_normal(len(t)), lo, hi)
    return s / (np.abs(s).max() + 1e-9) * obw(t / d)


swist = lambda d, lo=500, hi=2600: szum(d, lo, hi, lambda u: np.sin(np.pi * u) ** 2)
pop = lambda f=420, d=0.09: ton(f * 0.55, f * 1.5, d, 26, 0.002)
stuk = lambda f=170, d=0.14: ton(f * 1.5, f, d, 30, 0.001, ((1, 1), (2.7, 0.35))) + 0.35 * szum(d, 300, 3000, lambda u: np.exp(-18 * u))
dzwon = lambda f, d=0.9, gas=5: ton(f, f, d, gas, 0.002, ((1, 1), (2.76, 0.45), (5.4, 0.2)))


def sprezyna(f=190, d=0.42):
    t = cz(d)
    fi = 2 * np.pi * np.cumsum(f * (1 + 0.35 * np.sin(2 * np.pi * 17 * t) * np.exp(-5 * t)) * (1 + 0.5 * t)) / SR
    return (np.sin(fi) + 0.4 * np.sin(2 * fi)) * np.exp(-7 * t) * np.minimum(1, t / 0.003)


def plusk(d=0.75, g=1.0):
    s = szum(d, 250, 5200, lambda u: np.minimum(1, u / 0.012) * np.exp(-6.5 * u)) + 0.8 * np.pad(ton(170, 62, 0.22, 14), (0, int(d * SR) - int(0.22 * SR)))
    for _ in range(int(16 * g)):
        i = int(rng.uniform(0.08, d - 0.1) * SR)
        b = ton(rng.uniform(600, 1300), rng.uniform(1400, 2600), 0.05, 40) * rng.uniform(0.08, 0.25)
        s[i:i + len(b)] += b
    return s


# wyskok zza lady i szyld na nitkach
dodaj(swist(0.32, 400, 2200), 0.0, 0.50, 236)
dodaj(sprezyna(), 0.28, 0.26, 236)
dodaj(swist(0.36, 900, 5000), 0.05, 0.22, 568)
dodaj(stuk(210), 0.34, 0.42, 568)
for t0 in (0.52, 0.80, 7.10):
    dodaj(dzwon(2350, 0.6, 9) + dzwon(3520, 0.6, 11), t0, 0.07, 410)
# zamach, zanurzenie, plusk
dodaj(ton(420, 980, 0.28, 0.6, 0.05), U.ZAMACH, 0.10, 400)
dodaj(swist(0.22, 700, 4200), 1.41, 0.60, 480)
dodaj(plusk(), U.PLUSK, 0.62, 510)
# bąbelki i skrobanie pióra po kartce tylko wtedy, gdy pióro pisze
for i in range(15):
    t0 = 1.75 + i * 0.115 + rng.uniform(-0.03, 0.03)
    f = rng.uniform(300, 620)
    dodaj(ton(f, f * 1.9, 0.06, 26), t0, 0.12, 520 + rng.uniform(-40, 60))
a, b = U.PISZE
for i in range(1, len(U.CZAS)):
    if U.DROGA[i][1]:
        t0, t1 = a + U.CZAS[i - 1] * (b - a), a + U.CZAS[i] * (b - a)
        if t1 - t0 > 0.004:
            dodaj(szum(t1 - t0 + 0.012, 1500, 4300, lambda u: np.sin(np.pi * np.clip(u, 0, 1)) ** 0.5), t0, 0.17, 510)
# rybka: „?!”
dodaj(pop(520), U.RYBA_CZYTA + 0.06, 0.34, 620)
dodaj(pop(780), U.RYBA_CZYTA + 0.17, 0.30, 620)
# wyjęcie ręki, krople
dodaj(plusk(0.5, 0.6), U.WYJMUJE + 0.10, 0.30, 510)
# klienci wyskakują, trzy „HA!” (bez głosu: tabliczki)
for kto, x, op, *_ in U.KLIENCI:
    dodaj(swist(0.2, 300, 1600), U.TLUM + op, 0.28, x)
    dodaj(stuk(120), U.TLUM + op + 0.22, 0.34, x)
for t0, f, x in ((0.04, 360, 92), (0.22, 470, 470), (0.42, 410, 628)):
    dodaj(pop(f, 0.12), U.SMIECH + t0, 0.46, x)
    for j in range(3):  # podrygiwanie
        dodaj(pop(f * 0.7, 0.05), U.SMIECH + t0 + 0.14 + j * 0.1, 0.12, x)
dodaj(swist(0.4, 1500, 7000), U.TLUM + 0.18, 0.24)  # baner spada
# „buys”: ręce z banknotami, słońce, miasto
for kto, x, op, *_ in U.KLIENCI:
    dodaj(swist(0.18, 900, 5200), U.KUPUJE + op * 0.6, 0.42, x)
dodaj(swist(0.34, 300, 3800), U.SLONCE - 0.08, 0.50)
dodaj(ton(150, 46, 0.7, 5.5, 0.002), U.SLONCE, 0.80)
for j, f in enumerate((523.25, 659.25, 783.99, 1046.5)):
    dodaj(dzwon(f, 1.4, 3.2), U.SLONCE + 0.03 + j * 0.055, 0.13)
for _, x, _, kol in U.DOMY:
    dodaj(stuk(190 + 34 * kol, 0.1), U.SLONCE + 0.06 + 0.07 * kol + 0.2, 0.26, x)
# licznik: terkot bębenków, zwalnia pod koniec, kasa
t = U.LICZY[0]
while t < U.LICZY[1]:
    k = (t - U.LICZY[0]) / (U.LICZY[1] - U.LICZY[0])
    dodaj(ton(1500 + 700 * k, 1200 + 600 * k, 0.025, 60, 0.001), t, 0.17, 568)
    t += 0.034 + 0.075 * k ** 4
dodaj(dzwon(1568, 1.0, 4), U.LICZY[1], 0.30, 568)
dodaj(dzwon(2093, 1.0, 4), U.LICZY[1] + 0.09, 0.30, 568)
dodaj(stuk(130, 0.2), U.LICZY[1] - 0.03, 0.42, 568)
for i, (kto, x, *_) in enumerate(U.KLIENCI):
    odd = U.LICZY[0] + 0.05 + 0.13 * i
    dodaj(swist(0.36, 1200, 6000), odd, 0.20, x)
    dodaj(pop(640), odd + 0.56, 0.26, x)
# cylinder: gwizd w dół, siada
dodaj(ton(1300, 420, 0.36, 0.3, 0.03), U.CYL - 0.36, 0.09, 280)
dodaj(stuk(105, 0.2), U.CYL, 0.70, 236)
dodaj(sprezyna(240, 0.34), U.CYL + 0.02, 0.22, 236)
# szelest banknotów do końca
dodaj(szum(2.0, 1800, 7000, lambda u: np.minimum(1, u / 0.1) * (0.55 + 0.45 * np.sin(u * 95) ** 2) * np.minimum(1, (1 - u) / 0.08)), 5.98, 0.055)

mix = np.tanh(mix * 1.1)
mix *= 0.86 / np.abs(mix).max()
p = Path(__file__).resolve().parent / "build" / "efekty.wav"
with wave.open(str(p), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print(p, "szczyt", round(float(np.abs(mix).max()), 2))
