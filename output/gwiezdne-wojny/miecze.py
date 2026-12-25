"""Świetlne miecze w otwarciu (d_sekret, d_calosc, początek d_inny) i w finałowym pojedynku (d_pojedynek, d_ojciec05): buczenie, zamachy i zderzenia.

Reżyser 25.12.2026 po odsłuchu próbki: „Dodaj miecze”. Żadnej syntezy: buczenie to trzy nuty z banku FluidR3 odtwarzane szybciej w chwili zamachu,
zderzenie to `zap` z paczki Kenney Digital Audio z metalem i uderzeniem. Chwile bierze z cz_<klucz>() ujęć, więc idą razem z obrazem.
Dźwięk jest własny: bez próbek i naśladowania efektów z filmu. Do miksu dokłada go miks_efektow.py.
"""
import random

import numpy as np

import efekty as E
import paczka as Z
import render as R

SR = Z.SR
GLOSNOSC = 0.36      # poziom z zatwierdzonej próbki, liczony w gotowym miksie filmu


def _ujecie(k):
    a, b = R.SCENES[R.KOL.index(k)][:2]
    return a, b, E._cz(k)


def sciezka():
    """Miecze stereo od pierwszej klatki filmu, przed mnożnikiem GLOSNOSC."""
    P, rng = Z.Paczka(), random.Random(5)
    (a1, b1, c1), (a2, b2, c2), (_a3, b3, _c3) = (_ujecie(k) for k in ("d_sekret", "d_calosc", "d_inny"))
    n = int((b3 + .5) * SR)
    t = np.arange(n) / SR
    ciosy = [a1 + q for q in c1["ciosy"]] + [a1 + c1["spycha"]]
    kukly = [a2 + q for q in c2["macha"]]

    def garb(x0, w):
        return np.exp(-((t - x0) / w) ** 2)

    def buczenie(prog, nuta, p0, lp, faza, drugi):
        x = P.nuta(0, prog, nuta, 9.0)[int(.8 * SR):int(8.4 * SR)]
        x = Z.pasmo(x, 45, lp)
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
        z = int(.8 * SR)                                              # koniec pętli przenika w początek
        y = x[z:].copy()
        y[-z:] = y[-z:] * np.linspace(1, 0, z) + x[:z] * np.linspace(0, 1, z)
        wys, gl = np.full(n, p0), np.full(n, .55)
        for u, v in zip(ciosy[:-1], ciosy[1:]):                       # zamach między zderzeniami: wyżej i głośniej w połowie drogi
            m = (u + v) / 2 + faza
            wys += p0 * .34 * garb(m, .13)
            gl += 1.25 * garb(m, .12)
        for q in kukly:
            wys += p0 * .25 * garb(q - .12 + faza, .10)
            gl += .55 * garb(q - .12, .10)
        wys -= p0 * .16 * np.clip((t - a1 - c1["opuszcza"]) / .35, 0, 1) * (t < b1)
        gl *= np.where(t < b1, 1.0, .50)                              # kukiełki w rękach: ciszej i z daleka
        wys *= np.where(t > b2, np.clip(1 - .55 * (t - b2) / .5, .4, 1), 1)
        gl *= np.clip((b2 + (.55 if drugi else .30) - t) / .22, 0, 1) * np.clip(t / .03, 0, 1)   # w d_inny miecze spadają za płótno
        return np.interp(np.cumsum(wys) % (len(y) - 1), np.arange(len(y)), y).astype(np.float32) * gl

    sucho = buczenie(87, 33, .96, 1500, -.02, False) * .5 + buczenie(81, 40, 1.03, 1900, .03, True) * .42 + buczenie(38, 28, 1.0, 700, 0, True) * .4
    w = np.stack([sucho, sucho], 1)
    for j, q in enumerate(ciosy + kukly):
        x = P.zloz([Z.W("zap", .8, p=.62 if j % 2 else .74, lp=5200, dl=.34), Z.W("impact_metal_heavy", .5, p=1.35, dl=.22, hp=500),
                    Z.W("impact_punch_heavy", .5, p=.8, lp=1500), Z.D(49, .16, p=1.4, dl=.4, hp=2500)], rng)
        x = x / (Z._moc(x) + 1e-9) * (4.6 if q == ciosy[-1] else 1.6 if q in kukly else 3.4)
        i, kat = int(max(0, q) * SR), (.15 * (-1) ** j + 1) * np.pi / 4
        m = min(len(x), n - i)
        w[i:i + m, 0] += x[:m] * np.cos(kat) * 1.414
        w[i:i + m, 1] += x[:m] * np.sin(kat) * 1.414
    w *= 10 ** (-21 / 20) / np.sqrt(np.mean(w[:int(b1 * SR)] ** 2))
    return (np.tanh(w * 1.1) / 1.1).astype(np.float32)


def final():
    """Pojedynek nad lawą: ten sam zatwierdzony dźwięk na chwilach d_pojedynek i d_ojciec05. Zwraca (początek w filmie, stereo przed GLOSNOSC)."""
    P, rng = Z.Paczka(), random.Random(11)
    (a1, b1, c1), (a2, b2, c2) = (_ujecie(k) for k in ("d_pojedynek", "d_ojciec05"))
    n = int((b2 - a1 + .1) * SR)
    t = np.arange(n) / SR
    B = b1 - a1                                                       # początek drugiego ujęcia na osi tej ścieżki
    ciosy = [*c1["ciosy"], c1["puszcza"], B + c2["wytraca"]]
    zw, pu, wp, os_, un = c1["zwarcie"], c1["puszcza"], B + c2["wpada"], B + c2["ostrze"], B + c2["unosi"]
    ton, tn, (r0, r1) = B + c2["tonie"], B + c2["tnie"], (B + q for q in c2["rozjazd"])

    def garb(x0, w):
        return np.exp(-((t - x0) / w) ** 2)

    def okno(a, b):
        return np.clip((t - a) / (b - a), 0, 1)

    def buczenie(prog, nuta, p0, lp, faza, kto):
        x = P.nuta(0, prog, nuta, 9.0)[int(.8 * SR):int(8.4 * SR)]
        x = Z.pasmo(x, 45, lp)
        x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9)
        z = int(.8 * SR)
        y = x[z:].copy()
        y[-z:] = y[-z:] * np.linspace(1, 0, z) + x[:z] * np.linspace(0, 1, z)
        wys, gl = np.full(n, p0), np.full(n, .55)
        for u, v in zip(ciosy[:-1], ciosy[1:]):
            if v - u < 1.2:                                           # w długim zwarciu nie ma zamachu
                m = (u + v) / 2 + faza
                wys += p0 * .34 * garb(m, .13)
                gl += 1.25 * garb(m, .12)
        zwarte = okno(zw, zw + .1) * (1 - okno(pu, pu + .1))
        wys += p0 * zwarte * (.10 + .05 * np.sin(2 * np.pi * 9.5 * t))
        gl += .55 * zwarte
        if kto == "anakin":                                           # wytrącony miecz wiruje, wpada do lawy i gaśnie
            wir = okno(B + c2["wytraca"], B + c2["wytraca"] + .05) * (1 - okno(wp, wp + .05))
            wys += p0 * wir * (.18 + .22 * np.sin(2 * np.pi * 3.4 * t))
            gl *= np.where(t > wp, np.clip(1 - (t - wp) / .12, 0, 1), 1)
        elif kto == "obi":
            gl *= (1 - .55 * okno(B + c2["kleka"], B + c2["kleka"] + .8)) * (1 - okno(ton - .05, ton + .10))   # wypada z dłoni i gaśnie w lawie
        else:                                                         # niski głos: miecz cienia zapala się i unosi
            gl *= np.where(t < B, .8, .25 + 1.0 * okno(os_, os_ + .25))
            wys *= np.where(t > B, .80 + .20 * okno(un, tn) + .45 * garb(tn + .16, .18), 1)
            gl *= np.where(t > B, (1 + 1.5 * garb(tn + .16, .20)) * (1 - okno(r0 + .1, r0 + .8)), 1)   # zamach przez kadr, potem odjeżdża z połówką
        gl *= np.clip(t / .03, 0, 1) * np.clip((b2 - a1 - t) / .25, 0, 1)
        return np.interp(np.cumsum(wys) % (len(y) - 1), np.arange(len(y)), y).astype(np.float32) * gl

    sucho = buczenie(87, 33, .96, 1500, -.02, "anakin") * .5 + buczenie(81, 40, 1.03, 1900, .03, "obi") * .42 + buczenie(38, 28, 1.0, 700, 0, "cien") * .4
    w = np.stack([sucho, sucho], 1)
    for j, q in enumerate([*ciosy, tn]):
        x = P.zloz([Z.W("zap", .8, p=.62 if j % 2 else .74, lp=5200, dl=.34), Z.W("impact_metal_heavy", .5, p=1.35, dl=.22, hp=500),
                    Z.W("impact_punch_heavy", .5, p=.8, lp=1500), Z.D(49, .16, p=1.4, dl=.4, hp=2500)], rng)
        x = x / (Z._moc(x) + 1e-9) * (4.6 if q >= ciosy[-1] else 3.4)
        i, kat = int(max(0, q) * SR), (.15 * (-1) ** j + 1) * np.pi / 4
        m = min(len(x), n - i)
        w[i:i + m, 0] += x[:m] * np.cos(kat) * 1.414
        w[i:i + m, 1] += x[:m] * np.sin(kat) * 1.414
    w *= 10 ** (-21 / 20) / np.sqrt(np.mean(w[:int(B * SR)] ** 2))
    return a1, (np.tanh(w * 1.1) / 1.1).astype(np.float32)
