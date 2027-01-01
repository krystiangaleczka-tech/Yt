"""Efekty do ujęć filmu „Kraj 1822” z prawdziwych nagrań (nagrania.py). Ścieżka ujęcia: S = Slad(sekundy); S.dodaj(dźwięk, chwila, głośność, x).

Funkcje opisują zdarzenie (co, jak długo, jak wysoko), a konkretne nagranie dobiera plan całego filmu: to samo zdarzenie nigdy nie dostaje
dwa razy z rzędu tego samego pliku, a każdy owad ma swoje (reżyser 1.01.2027: „za każdym razem mają mieć inny dźwięk, żeby nie nudziło widza”).
"""
import math
import wave

import numpy as np

import nagrania as N
import wzory as W

SR = 48000
Z = N.Z


def _rodzaj_stuku(f, d):
    if d <= 0.04 or f >= 420:
        return "tyk"
    if d <= 0.075 and 110 <= f <= 400:
        return "krok"
    if d >= 0.24 or f <= 110 and d >= 0.14:
        return "ciezkie"
    return "stuk_jasny" if f >= 200 else "stuk"


stuk = lambda f=170, d=0.14: Z(_rodzaj_stuku(f, d), d, f, lambda: W.stuk(f, d))
krok = lambda f=150, d=0.10: Z("krok", d, f, lambda: W.stuk(f, d))
papier = lambda d=0.2: Z("papier_k" if d <= 0.14 else "papier_s" if d < 0.3 else "papier_d", d, 0, lambda: W.papier(d))
swist = lambda d=0.25, lo=500, hi=2600: Z("swist", d, (lo * hi) ** 0.5, lambda: W.swist(d, lo, hi))
pop = lambda f=420, d=0.09: Z("pop", d, f, lambda: W.pop(f, d))
moneta = lambda f=2600: Z("moneta", 0.5, f, lambda: W.moneta(f))
skrzyp = lambda f=300, d=0.3: Z("skrzyp", d, f, lambda: W.skrzyp(f, d))
plusk = lambda d=0.6: Z("plusk", d, 0, lambda: W.plusk(d))
pisz = lambda d=0.5: Z("pioro", d, 0, lambda: W.pisz(d))
fale = lambda d: Z("tlo_morze", d, 0, lambda: W.fale(d))
deszcz = lambda d: Z("tlo_deszcz", d, 0, lambda: W.deszcz(d))
cykady = lambda d: Z("tlo_dzungla", d, 0, lambda: W.cykady(d))
komar = lambda d: Z("owad", d, 0, lambda: W.komar(d))
zalew = lambda d: Z("tlo_zalew", d, 0, lambda: W.swist(d, 200, 1400))  # fala przez cięcie, najgłośniej w środku
roj = lambda d: Z("roj", d, 0, lambda: W.komar(d))


def dzwon(f, d=1.0, gas=5):
    """Dzwonek: krótki brzęk, dzwon kościelny albo nuta (instrument dobiera plan, jeden na akord)."""
    return Z("dzyn" if gas >= 12 else "koscielny" if f < 500 and d >= 1.5 else "nuta", d, f, lambda: W.dzwon(f, d, gas))


def rzecz(rodzaj, jak=None, d=None, nr=None):
    """Zdarzenie z nazwanego rodzaju (drzwi_otw, mlotek, stempel, tkanina …); `jak`: dźwięk, z którego bierze głośność i długość; `nr`: konkretne nagranie."""
    jak = jak or stuk(170, 0.14)
    return Z(rodzaj, d or jak.d, 0, jak.wzor, nr)


class Slad:
    def __init__(self, T, tempo=1.0, ujecie=""):
        """tempo: ile sekund rozpisanych zdarzeń mieści się w sekundzie ujęcia (film.TEMPO); `T` i chwile w `dodaj` są w czasie rozpisanym."""
        self.T, self.n, self.tempo, self.ujecie, self.nr = T * tempo, int(round(T * SR)), tempo, ujecie, 0
        self.mix = np.zeros((self.n, 2))

    def _brzmi(self, s, u, x):
        if isinstance(s, Z):
            s = N.brzmi(self.ujecie, self.nr, s, u / self.tempo, self.tempo, x)
            self.nr += 1
        return s

    def dodaj(self, s, t, g=1.0, x=400):
        u = max(0, t)
        if isinstance(s, Z) and u >= self.T:  # po końcu ujęcia
            self.nr += 1
            return
        self.wloz(self._brzmi(s, u, x), u / self.tempo, g, x)

    def uciete(self, s, u, g=1.0, x=400):
        """Dźwięk, który zaczął się przed cięciem (u < 0): gra dalej od środka."""
        if isinstance(s, Z) and -u > s.d + 1.5:  # dawno wybrzmiał
            self.nr += 1
            return
        s, n = self._brzmi(s, u, x), int(-u / self.tempo * SR)
        if n < len(s) - 2400:
            s = s[n:].copy()
            s[:960] = (s[:960].T * np.linspace(0, 1, 960)).T
            self.wloz(s, 0, g, x)

    def wloz(self, s, sek, g, x):
        i = int(sek * SR)
        s = s[:max(0, self.n - i)] * g
        if s.ndim == 2:
            self.mix[i:i + len(s)] += s
            return
        p = min(1, max(0, (x + 420) / 1640)) * 0.7 + 0.15
        self.mix[i:i + len(s), 0] += s * math.cos(p * math.pi / 2)
        self.mix[i:i + len(s), 1] += s * math.sin(p * math.pi / 2)

    def zapisz(self, plik):
        from muzyka import ogranicz
        m = ogranicz(self.mix, 0.92)[0] if np.abs(self.mix).max() > 0.92 else self.mix  # ścina same szczyty, nie ścisza całego ujęcia
        with wave.open(str(plik), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((m * 32767).astype("<i2").tobytes())
