"""Efekty ujęcia 1 z syntezy (bez lektora i bez nagrań). Dziura w mapie = słychać dżunglę; pałac wraca na miejsce, dżungla milknie."""
import math
import wave

import numpy as np

import ujecie_01 as U

SR = 48000
rng = np.random.default_rng(7)
cz = lambda d: np.arange(int(d * SR)) / SR


def pasmo(s, lo, hi):
    f, q = np.fft.rfft(s), np.fft.rfftfreq(len(s), 1 / SR)
    return np.fft.irfft(f / (1 + (lo / np.maximum(q, 1)) ** 4) / (1 + (q / hi) ** 4), len(s))


def ton(f0, f1, d, gas=8.0, atak=0.004, harm=((1, 1.0),)):
    t = cz(d)
    fi = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * t / d) / SR
    return sum(a * np.sin(fi * h) for h, a in harm) * np.minimum(1, t / atak) * np.exp(-gas * t) * np.minimum(1, (d - t) / 0.01)


def szum(d, lo, hi, obw):
    s = pasmo(rng.standard_normal(int(d * SR)), lo, hi)
    return s / (np.abs(s).max() + 1e-9) * obw(cz(d) / d)


swist = lambda d, lo=500, hi=2600: szum(d, lo, hi, lambda u: np.sin(np.pi * u) ** 2)
stuk = lambda f=170, d=0.14: ton(f * 1.5, f, d, 30, 0.001, ((1, 1), (2.7, 0.35))) + 0.35 * szum(d, 300, 3000, lambda u: np.exp(-18 * u))
papier = lambda d=0.2: szum(d, 1400, 7500, lambda u: np.sin(np.pi * u) ** 0.7 * (0.55 + 0.45 * np.sign(np.sin(u * 60))))
dzwon = lambda f, d=1.0, gas=5: ton(f, f, d, gas, 0.002, ((1, 1), (2.76, 0.45), (5.4, 0.2)))


def zapisz(plik):
    n = int(U.T * SR)
    mix = np.zeros((n, 2))

    def dodaj(s, t, g=1.0, x=400):
        i = int(t * SR)
        s = s[:max(0, n - i)] * g
        p = min(1, max(0, (x + 420) / 1640)) * 0.7 + 0.15
        mix[i:i + len(s), 0] += s * math.cos(p * math.pi / 2)
        mix[i:i + len(s), 1] += s * math.sin(p * math.pi / 2)

    # tło ulicy: cichy gwar i dalekie kopyta; dzwon z katedry na otwarcie
    dodaj(szum(U.T, 120, 900, lambda u: 0.8 + 0.2 * np.sin(u * 40)), 0, 0.045)
    for i in range(18):
        dodaj(stuk(420 if i % 2 else 360, 0.05), 0.2 + i * 0.36 + (0.10 if i % 2 else 0), 0.028, 1100)
    dodaj(dzwon(196, 3.2, 1.3), 0.02, 0.11, -200)
    # sznurek, mapa z wałka, odbicie
    dodaj(papier(0.36), 0.02, 0.40, U.MX)
    dodaj(swist(0.32, 500, 3000), 0.04, 0.40, U.MX)
    for j in range(9):
        dodaj(stuk(520, 0.03), 0.04 + 0.32 * (j / 9) ** 0.6, 0.12, U.MX)
    dodaj(stuk(130, 0.22), U.ROZW, 0.62, U.MX)
    dodaj(stuk(190, 0.10), U.ROZW + 0.13, 0.20, U.MX)
    # lupa
    dodaj(swist(0.22, 900, 3600), 0.86, 0.20, 960)
    dodaj(dzwon(2100, 0.5, 9), 1.12, 0.09, 960)
    # „pay”: ręce z banknotami
    for i, (_, x, od, _s) in enumerate(U.KL):
        dodaj(swist(0.18, 900, 5200), U.PLACI + od, 0.26, x)
        dodaj(papier(0.09), U.PLACI + od + 0.11, 0.24, x)
    dodaj(dzwon(1568, 0.9, 5), U.PLACI + 0.12, 0.16)
    dodaj(dzwon(2093, 0.9, 5), U.PLACI + 0.20, 0.16)
    # pałac się odkleja, spada na jeden róg, kołysze się
    dodaj(papier(0.16), U.ODKL - 0.28, 0.30, U.PX)
    dodaj(ton(900, 260, 0.36, 1.0, 0.02), U.ODKL, 0.10, U.PX)
    dodaj(stuk(150, 0.16), 3.80, 0.50, U.ZX)
    for j, g in enumerate((0.16, 0.11, 0.07, 0.04)):
        dodaj(ton(620 - 40 * j, 540 - 30 * j, 0.12, 9, 0.02, ((1, 1), (3, 0.5))), 3.95 + j * 0.24, g, U.ZX)
    # dżungla słyszalna tylko przez dziurę
    d = U.CHLAST - 3.60
    t = cz(d)
    cyk = pasmo(rng.standard_normal(len(t)), 4200, 6800) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 19 * t))) * (0.6 + 0.4 * np.sin(2 * np.pi * 2.6 * t))
    cyk = cyk / np.abs(cyk).max() * np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.02)
    dodaj(cyk, 3.60, 0.20, U.PX)
    for t0, f0, f1 in ((3.92, 1500, 2300), (4.10, 2300, 1500), (4.50, 900, 1500), (4.62, 900, 1500), (4.74, 900, 1500)):
        dodaj(ton(f0, f1, 0.13, 4, 0.02, ((1, 1), (2, 0.3))), t0, 0.11, U.PX)
    # komar: bzyczenie z drogą, milknie przy lądowaniu
    d = U.SIADA - 3.98
    t = cz(d)
    fi = 2 * np.pi * np.cumsum(560 + 60 * np.sin(2 * np.pi * 1.7 * t) + 30 * np.sin(2 * np.pi * 7 * t)) / SR
    dodaj((np.sin(fi) + 0.6 * np.sin(2 * fi) + 0.4 * np.sin(3 * fi)) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.3 * t)) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.05), 3.98, 0.045, 560)
    # łapie i zatrzaskuje
    dodaj(swist(0.2, 400, 2600), 4.62, 0.28, 400)
    dodaj(swist(0.2, 700, 4200), 4.86, 0.55, 460)
    dodaj(stuk(92, 0.32), U.CHLAST, 1.0, U.PX)
    dodaj(papier(0.12), U.CHLAST, 0.40, U.PX)
    dodaj(dzwon(2350, 0.7, 7) + dzwon(3520, 0.7, 9), U.CHLAST + 0.34, 0.07, U.HX)
    mix /= max(1, np.abs(mix).max() / 0.92)
    with wave.open(str(plik), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((mix * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    zapisz(U.BUD / "efekty.wav")
