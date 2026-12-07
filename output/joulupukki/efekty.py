"""Joulupukki — dźwięk filmu bez lektora: muzyka (ścieżka Muzyka) i efekty (ścieżka Efekty), synteza w numpy/scipy.
Wszystko liczone tu, bez cudzych próbek i nagrań: dźwięk jest wolny od licencji.

Muzyka — jeden motyw kozła (8 taktów: A B A C) w różnych przebraniach, jak sam kozioł w filmie:
  zapowiedź   bęben i dzwonki na każdym cięciu, niski burdon
  dom         dziś, Wigilia: pozytywka i kantele w D-dur, spokojnie
  koziol      XIX w.: motyw w D-dorycku, fagot staccato, kantele, bęben obręczowy, dzwoneczki (ujęcia akcji: mocniej)
  myra        ciepłe południe: ud (szarpana struna) w E-frygijskiej dominancie, bęben doum-tek
  ameryka     G-dur, pozytywka, dzwonki sań, kroczący bas pizzicato, szybciej
  laponia     radio, fjeldy: kantele powoli, plama smyczków, dzwoneczki
  dzis        motyw kozła w D-dur (kozioł zrobił się dobry): kantele, pozytywka, dzwonki sań
  final       pozytywka i ostatni akord na puencie
Pod kwestiami lektora muzyka ściszona o 8 dB (miękkie wejście i wyjście), na zmianach przebrania twarde cięcie z ogonem
0,3 s i akcentem — tak jak obraz (twarde cięcia aktów).

Efekty — tło miejsca (zamieć, izba z kominkiem, port, noc ze świerszczami …, bez stałych buczeń), budowa dekoracji
(papier i drewno teatru), ściemnienia, uderzenia zapowiedzi i wydarzenia ujęć z ZDARZENIA na słowach lektora: chwila
słowa w tempie rozpiski (ujecia_a.sl — ta sama co w rysunku), przełożona na czas ujęcia z prawdziwym nagraniem
(render.czas_ujecia), więc dźwięk trafia w obraz.

uruchom (po nagraniu lektora):  python -I output/joulupukki/efekty.py   → dzwiek_en/muzyka.wav, dzwiek_en/efekty.wav
                                 DZWIEK_DO=katalog …                      → próba w innym katalogu
"""
import math
import os
import sys
import wave
import zlib
from pathlib import Path

import numpy as np
from scipy.signal import lfilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/joulupukki/ujecia"))
from dane import HAK, okno_kwestii, ujecia  # noqa: E402

SR = 44100
OUT = Path(os.environ.get("DZWIEK_DO") or HERE / "dzwiek_en")


def N(sec):
    return max(1, int(round(sec * SR)))


def tt(n):
    return np.arange(n) / SR


def R(seed):
    return np.random.default_rng(seed if isinstance(seed, int) else zlib.crc32(str(seed).encode()))


def band(x, lo, hi):
    """Filtr pasmowy przez FFT z łagodnymi zboczami."""
    n = len(x)
    if n < 4:
        return x
    f = np.fft.rfftfreq(n, 1 / SR)
    X = np.fft.rfft(x)
    X *= np.clip((f - lo * 0.7) / (lo * 0.3 + 1), 0, 1) * np.clip((hi * 1.3 - f) / (hi * 0.3 + 1), 0, 1)
    return np.fft.irfft(X, n)


def lowpass(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x)


def reson(x, f, bw):
    """Rezonator dwubiegunowy (formant): środek f, szerokość bw (Hz)."""
    r = math.exp(-math.pi * bw / SR)
    c = 2 * r * math.cos(2 * math.pi * f / SR)
    return lfilter([1 - r], [1, -c, r * r], x)


def ad(n, a=0.005, d=0.3):
    t = tt(n)
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))


def fade(x, a=0.01, b=0.05):
    x = x.copy()
    na, nb = min(len(x), N(a)), min(len(x), N(b))
    x[:na] *= np.linspace(0, 1, na)
    x[len(x) - nb:] *= np.linspace(1, 0, nb)
    return x


def norm(x, peak=0.5):
    return x / (np.abs(x).max() + 1e-9) * peak


def mix_at(out, i, s):
    if i >= len(out) or i + len(s) <= 0:
        return
    if i < 0:
        s, i = s[-i:], 0
    out[i:i + len(s)] += s[:len(out) - i]


def suma(*xs):
    """Suma sygnałów różnej długości (krótsze dopełnione ciszą)."""
    n = max(len(x) for x in xs)
    out = np.zeros(n)
    for x in xs:
        out[:len(x)] += x
    return out


def szum(r, n):
    return r.normal(0, 1, n)


def rozowy(r, n, lo=60, hi=12000):
    X = np.fft.rfft(r.normal(0, 1, n))
    f = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / np.sqrt(np.maximum(f, lo)) * np.clip((hi * 1.3 - f) / (hi * 0.3), 0, 1)
    x = np.fft.irfft(X, n)
    return x / (np.std(x) + 1e-9)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# =====================================================================================================================
# instrumenty muzyki
# =====================================================================================================================

def struna(f, sec, jasnosc=0.6, wygas=0.996, r=None, szarpniecie=None):
    """Karplus-Strong ze strojeniem ułamkowym (przepróbkowanie): kantele, ud, pizzicato."""
    r = r or R(int(f * 1000))
    n = N(sec)
    p_dokl = SR / f - 0.5
    p = max(2, int(p_dokl))
    exc = r.uniform(-1, 1, p)
    exc = lowpass(exc, 800 + 9000 * jasnosc)
    if szarpniecie is not None:  # miejsce szarpnięcia: grzebień (ciemniej przy środku struny)
        d = max(1, int(p * szarpniecie))
        exc = exc - np.roll(exc, d) * 0.6
    m = int(n * p / p_dokl) + 2
    x = np.zeros(m)
    x[:p] = exc
    a = np.zeros(p + 2)
    a[0], a[p], a[p + 1] = 1, -wygas / 2, -wygas / 2
    y = lfilter([1], a, x)
    y = np.interp(np.arange(n) * (p / p_dokl), np.arange(m), y)  # dostrojenie do dokładnej wysokości
    return fade(y, 0.002, 0.03)


def kantele(f, sec=2.2, g=1.0, r=None):
    """Kantele: dwie struny lekko rozstrojone, jasny atak, długie wybrzmienie."""
    y = struna(f, sec, 0.75, 0.9965, r) + 0.6 * struna(f * 1.0017, sec, 0.6, 0.996, r)
    return norm(y, 0.35 * g)


def ud(f, sec=1.4, g=1.0, r=None):
    """Ud / lutnia: struna szarpana piórkiem, krótszy dźwięk, ciepły korpus."""
    y = struna(f, sec, 0.85, 0.993, r, szarpniecie=0.13)
    y = y + 0.3 * reson(y, 280, 120) + 0.2 * reson(y, 1100, 300)
    return norm(fade(y, 0.002, 0.1), 0.33 * g)


def pizz(f, sec=0.7, g=1.0, r=None):
    """Kontrabas pizzicato."""
    y = struna(f, sec, 0.25, 0.991, r, szarpniecie=0.3)
    y = y + 0.5 * reson(y, 110, 60)
    return norm(fade(y, 0.003, 0.15), 0.42 * g)


def pozytywka(f, sec=1.6, g=1.0):
    """Pozytywka / celesta: grzebień stalowy — tony 1 · 2,76 · 5,4 · 8,93 z szybkim wygasaniem wyższych, klik ataku."""
    n = N(sec)
    t = tt(n)
    y = sum(a * np.sin(2 * math.pi * f * m * t) * np.exp(-t / d)
            for m, a, d in ((1, 1.0, 0.9), (2.76, 0.35, 0.25), (5.4, 0.18, 0.08), (8.93, 0.08, 0.04)))
    y *= np.minimum(1, t / 0.002)
    return fade(y * 0.22 * g, 0.001, 0.08)


def fagot(f, sec=0.25, g=1.0, vib=5.5):
    """Fagot staccato (głos kozła w muzyce): piła ograniczona pasmem przez formanty 500 i 1100 Hz, lekkie vibrato."""
    n = N(sec + 0.08)
    t = tt(n)
    fi = 2 * math.pi * np.cumsum(f * (1 + 0.006 * np.sin(2 * math.pi * vib * t))) / SR
    x = sum(np.sin(k * fi) / k for k in range(1, int(min(40, 9000 / f))))
    e = np.minimum(1, t / 0.025) * np.clip((sec + 0.08 - t) / 0.08, 0, 1)
    y = reson(x * e, 500, 260) * 1.0 + reson(x * e, 1150, 400) * 0.6 + reson(x * e, 2600, 900) * 0.15
    return norm(y, 0.3 * g)


def smyczki(f, sec, g=1.0, r=None):
    """Plama smyczków (pad): kilka rozstrojonych pił, przyciemnionych, z wolnym wejściem i wyjściem."""
    r = r or R(int(f))
    n = N(sec)
    t = tt(n)
    y = np.zeros(n)
    for det in (-0.006, -0.002, 0.003, 0.007):
        fi = 2 * math.pi * f * (1 + det) * t + r.uniform(0, 6)
        y += sum(np.sin(k * fi) / k for k in range(1, int(min(14, 5000 / f))))
    y = lowpass(lowpass(y, 1800), 2400)
    e = np.minimum(1, t / min(0.8, sec / 3)) * np.clip((sec - t) / min(0.9, sec / 3), 0, 1)
    return y * e * 0.03 * g


def beben(sec=0.5, f=85, g=1.0, r=None):
    """Bęben obręczowy: ton opadający + plask skóry."""
    r = r or R(int(f * 7))
    n = N(sec)
    t = tt(n)
    fi = 2 * math.pi * np.cumsum(f * (1 + 0.8 * np.exp(-t / 0.03))) / SR
    y = np.sin(fi) * np.exp(-t / 0.18) + band(szum(r, n), 150, 2500) * np.exp(-t / 0.025) * 0.35
    return y * 0.5 * g


def tek(g=1.0, r=None):
    """Brzeg bębna (tek): krótko, sucho, wysoko."""
    r = r or R(91)
    n = N(0.12)
    t = tt(n)
    y = band(szum(r, n), 1200, 7000) * np.exp(-t / 0.012) * 0.5 + np.sin(2 * math.pi * 420 * t) * np.exp(-t / 0.02) * 0.3
    return y * 0.45 * g


def dzwoneczek(r, g=1.0):
    """Jeden dzwoneczek sań: kilka nieharmonicznych tonów 3–9 kHz, 40–90 ms."""
    n = N(0.12)
    t = tt(n)
    f0 = r.uniform(3200, 4600)
    y = sum(a * np.sin(2 * math.pi * f0 * m * t + r.uniform(0, 6)) * np.exp(-t / d)
            for m, a, d in ((1, 1, 0.07), (1.47, 0.7, 0.05), (2.09, 0.45, 0.035), (2.83, 0.25, 0.02)))
    return y * np.minimum(1, t / 0.0005) * g


def dzwonki(sec=0.25, g=1.0, r=None, gestosc=40):
    """Potrząśnięcie dzwonkami sań."""
    r = r or R(5)
    n = N(sec + 0.15)
    y = np.zeros(n)
    for _ in range(max(3, int(sec * gestosc))):
        mix_at(y, N(r.uniform(0, sec) ** 1.3 / sec ** 0.3), dzwoneczek(r, r.uniform(0.3, 1.0)))
    y += band(szum(r, n), 5000, 12000) * ad(n, 0.003, sec * 0.5) * 0.08
    return y * 0.12 * g


# ---------------------------------------------------------------------------------------------------------------------
# motyw i tryby
# ---------------------------------------------------------------------------------------------------------------------
TRYB = {"dur": [0, 2, 4, 5, 7, 9, 11], "dorycki": [0, 2, 3, 5, 7, 9, 10], "frygdom": [0, 1, 4, 5, 7, 8, 10],
        "eolski": [0, 2, 3, 5, 7, 8, 10], "miksolid": [0, 2, 4, 5, 7, 9, 10]}
# motyw kozła: (stopień skali, ósemki); 2 takty na frazę, forma A B A C (8 taktów 4/4)
FRAZY = {
    "A": [(0, 1), (2, 1), (3, 1), (4, 2), (6, 1), (4, 1), (3, 1), (2, 1), (1, 1), (0, 2), (-3, 2), (0, 2)],
    "B": [(4, 1), (5, 1), (6, 2), (7, 1), (6, 1), (5, 1), (4, 1), (3, 1), (2, 1), (1, 1), (2, 1), (0, 4)],
    "C": [(4, 2), (4, 1), (3, 1), (2, 2), (0, 2), (1, 2), (2, 1), (1, 1), (0, 4)],
}
FORMA = "ABAC"
AKORDY = {"A": [0, 6], "B": [4, 0], "C": [3, 4]}  # pierwiastek akordu (stopień) na takt


def stopien(tonika, tryb, s):
    o, i = divmod(s, 7)
    return tonika + 12 * o + TRYB[tryb][i]


STYLE = {
    # tonika MIDI, tryb, BPM, głos melodii, akompaniament, perkusja, głośność
    "zapowiedz": dict(ton=50, tryb="dorycki", bpm=112, mel=None, akomp="burdon", perk="ciecia", g=1.0),
    "dom": dict(ton=62, tryb="dur", bpm=84, mel="pozytywka", akomp="arpeggio", perk=None, g=0.8, pol=True),
    "koziol": dict(ton=62, tryb="dorycki", bpm=104, mel="fagot", akomp="kantele", perk="folk", g=1.0),
    "myra": dict(ton=64, tryb="frygdom", bpm=92, mel="ud", akomp="burdon_ud", perk="doum", g=0.9),
    "ameryka": dict(ton=67, tryb="dur", bpm=124, mel="pozytywka", akomp="walking", perk="sanie", g=1.0),
    "futro": dict(ton=62, tryb="dorycki", bpm=110, mel="fagot", akomp="kantele", perk="folk", g=1.0),
    "laponia": dict(ton=57, tryb="dorycki", bpm=76, mel="kantele", akomp="smyczki", perk="iskry", g=0.85, pol=True),
    "dzis": dict(ton=62, tryb="dur", bpm=108, mel="kantele", akomp="arpeggio_pizz", perk="sanie_lekko", g=1.0),
    "final": dict(ton=62, tryb="dur", bpm=96, mel="pozytywka", akomp="arpeggio", perk=None, g=0.8),
}
# zmiany przebrania muzyki: od tego ujęcia gra styl (kolejność jak w filmie)
CUES = [("zap_stroj", "zapowiedz"), ("tytul", "dom"), ("b_prog", "koziol"), ("myra", "myra"), ("ameryka", "ameryka"),
        ("futro", "futro"), ("korva", "laponia"), ("roosevelt", "dzis"), ("b_koniec", "final")]


def glos(nazwa, f, dl, g, r):
    if nazwa == "fagot":
        return fagot(f / 2, min(dl * 0.55, 0.32), g)
    if nazwa == "pozytywka":
        return pozytywka(f * 2, 1.4, g)
    if nazwa == "ud":
        return ud(f, 1.2, g, r)
    if nazwa == "kantele":
        return kantele(f, 2.4, g, r)
    raise KeyError(nazwa)


def styl_muzyki(nazwa, sec, ciecia, akcja, r, start_takt=0):
    """Muzyka jednego przebrania przez sec sekund; ciecia — chwile cięć (zapowiedź), akcja — przedziały ujęć akcji."""
    S = STYLE[nazwa]
    n = N(sec + 2.5)
    out = np.zeros(n)
    e8 = 60.0 / S["bpm"] / 2  # ósemka
    pol = 2 if S.get("pol") else 1  # pół tempa melodii (spokojne style)
    ton, tryb = S["ton"], S["tryb"]
    if S["akomp"] == "burdon":  # zapowiedź: niski burdon kwinty i bęben na cięciach
        t = tt(n)
        dr = smyczki(hz(ton - 12), sec + 0.5, 1.6, r)[:n] if True else 0
        out[:len(dr)] += dr
        for k, c in enumerate(ciecia):
            mix_at(out, N(c), suma(beben(0.7, 62, 1.5, r), dzwonki(0.18, 0.7, r)))
            if k % 2:
                mix_at(out, N(c), pizz(hz(ton - 12 + (7 if k % 4 == 3 else 0)), 0.8, 0.9, r))
        return out
    takt = 8 * e8
    k = 0
    while True:
        t_takt = k * takt
        if t_takt >= sec:
            break
        fraza = FORMA[((start_takt + k) // 2) % 4]
        polowa = (start_takt + k) % 2
        w_akcji = any(a <= t_takt < b for a, b in akcja)
        # melodia (spokojne style: co druga fraza tylko akompaniament — oddech pod lektorem)
        if S["mel"] and not (pol == 2 and fraza == "C"):
            nuty, pos = FRAZY[fraza], 0
            for s, d in nuty:
                if pos // 8 == polowa:
                    tn = t_takt + (pos % 8) * e8 * pol / pol
                    if tn < sec:
                        f = hz(stopien(ton, tryb, s))
                        mix_at(out, N(tn), glos(S["mel"], f, d * e8, 0.9 * S["g"], r))
                        if S["mel"] == "fagot":  # kantele dubluje fagot oktawę wyżej, cicho
                            mix_at(out, N(tn), kantele(f, 1.2, 0.35, r))
                pos += d
        # akompaniament
        root = AKORDY[fraza][polowa]
        akord = [stopien(ton, tryb, root + x) for x in (0, 2, 4)]
        if S["akomp"] in ("kantele", "arpeggio", "arpeggio_pizz"):
            wzor = [0, 1, 2, 1, 0, 2, 1, 2] if S["akomp"] != "kantele" else [0, 2, 1, 2, 0, 2, 1, 2]
            for j, w in enumerate(wzor):
                tj = t_takt + j * e8
                if tj < sec:
                    f = hz(akord[w] - 12 + (12 if S["akomp"] == "arpeggio" else 0))
                    mix_at(out, N(tj), kantele(f, 1.6, 0.32 if j % 2 else 0.42, r) if S["akomp"] != "arpeggio"
                           else pozytywka(f, 1.0, 0.45))
            if S["akomp"] in ("kantele", "arpeggio_pizz"):
                for j in (0, 4):
                    if t_takt + j * e8 < sec:
                        mix_at(out, N(t_takt + j * e8), pizz(hz(akord[0 if j == 0 else 2] - 24), 0.7, 0.9, r))
            if S["akomp"] == "arpeggio":
                mix_at(out, N(t_takt), smyczki(hz(akord[0] - 12), min(takt, sec - t_takt) + 0.4, 1.0, r))
        elif S["akomp"] == "walking":
            for j, st_ in enumerate((0, 2, 4, 5)):
                tj = t_takt + j * 2 * e8
                if tj < sec:
                    mix_at(out, N(tj), pizz(hz(stopien(ton, tryb, root + st_) - 24), 0.5, 1.0, r))
            for j in (1, 3):
                tj = t_takt + j * 2 * e8
                if tj < sec:
                    for m in akord:
                        mix_at(out, N(tj), pozytywka(hz(m), 0.6, 0.25))
        elif S["akomp"] == "burdon_ud":
            mix_at(out, N(t_takt), smyczki(hz(ton - 12), min(takt, sec - t_takt) + 0.3, 1.1, r))
            for j in (0, 3, 6):
                if t_takt + j * e8 < sec:
                    mix_at(out, N(t_takt + j * e8), ud(hz(ton - 12 + (7 if j == 6 else 0)), 0.9, 0.6, r))
        elif S["akomp"] == "smyczki":
            mix_at(out, N(t_takt), smyczki(hz(akord[0] - 12), min(takt, sec - t_takt) + 0.6, 1.4, r))
            mix_at(out, N(t_takt), smyczki(hz(akord[2] - 12), min(takt, sec - t_takt) + 0.6, 0.9, r))
            for j in (0, 3, 5):
                if t_takt + j * e8 < sec:
                    mix_at(out, N(t_takt + j * e8), kantele(hz(akord[j % 3]), 2.4, 0.35, r))
        # perkusja
        perk = S["perk"]
        for j in range(8):
            tj = t_takt + j * e8
            if tj >= sec or not perk:
                continue
            if perk == "folk":
                if j in (0, 3, 6) or (w_akcji and j == 4):
                    mix_at(out, N(tj), beben(0.45, 80 if j == 0 else 95, (0.9 if j == 0 else 0.6) * (1.25 if w_akcji else 1), r))
                if j in (2, 6) or (w_akcji and j % 2):
                    mix_at(out, N(tj), dzwonki(0.08, 0.6, r))
            elif perk == "doum":
                if j in (0, 3):
                    mix_at(out, N(tj), beben(0.5, 70, 0.9, r))
                if j in (2, 5, 6, 7):
                    mix_at(out, N(tj), tek(0.6 if j != 6 else 0.9, r))
            elif perk == "sanie":
                mix_at(out, N(tj), dzwonki(0.07, 0.55 if j % 2 else 0.85, r))
                if j in (0, 4):
                    mix_at(out, N(tj), beben(0.3, 110, 0.4, r))
            elif perk == "sanie_lekko":
                if j % 2 == 0:
                    mix_at(out, N(tj), dzwonki(0.08, 0.5 if j % 4 else 0.75, r))
            elif perk == "iskry":
                if j in (0, 5):
                    mix_at(out, N(tj), dzwonki(0.5, 0.35, r, gestosc=14))
        k += 1
    return out


def akcent(r, ton=62):
    """Akcent na zmianie przebrania: bęben i dzwonki."""
    return suma(beben(0.6, 70, 1.2, r), dzwonki(0.2, 0.7, r), kantele(hz(ton - 12), 1.8, 0.6, r))


def muzyka(us, starts, total):
    n = N(total)
    out = np.zeros(n)
    klucze = [u[2] for u in us]
    akcja_set = set(__import__("dane").AKCJA)
    for ci, (klucz, styl) in enumerate(CUES):
        i0 = klucze.index(klucz)
        i1 = klucze.index(CUES[ci + 1][0]) if ci + 1 < len(CUES) else len(us)
        t0, t1 = starts[i0], (starts[i1] if i1 < len(us) else total)
        ciecia = [starts[i] - t0 for i in range(i0, i1)]
        akcja = [(starts[i] - t0, starts[i] - t0 + us[i][5]) for i in range(i0, i1) if us[i][2] in akcja_set]
        r = R(styl)
        seg = styl_muzyki(styl, t1 - t0, ciecia, akcja, r)
        # twarde cięcie na końcu przebrania z ogonem 0,3 s
        koniec = N(t1 - t0)
        if i1 < len(us):
            seg[koniec:koniec + N(0.3)] *= np.linspace(1, 0, len(seg[koniec:koniec + N(0.3)]))
            seg[koniec + N(0.3):] = 0
        else:  # koniec filmu: wygaszenie 1,2 s
            seg[koniec:] = 0
            seg[max(0, koniec - N(1.2)):koniec] *= np.linspace(1, 0, len(seg[max(0, koniec - N(1.2)):koniec]))
        seg[:N(0.02)] *= np.linspace(0, 1, N(0.02))
        mix_at(out, N(t0), seg * STYLE[styl]["g"])
        if ci > 0 and styl != "final":
            mix_at(out, N(t0), akcent(r, STYLE[styl]["ton"]) * 0.8)
    # puenta: ostatni akord D-dur na kantele i pozytywce przy geście z rogami
    return out


# =====================================================================================================================
# efekty — dźwięki wydarzeń
# =====================================================================================================================

def puk(r, g=1.0, f=None):
    """Uderzenie kłykciami w drewniane drzwi: ton deski + trzask + pogłos sieni."""
    n = N(0.35)
    t = tt(n)
    f = f or r.uniform(150, 190)
    y = (np.sin(2 * math.pi * f * t) * np.exp(-t / 0.045) + 0.5 * np.sin(2 * math.pi * f * 2.3 * t) * np.exp(-t / 0.025)
         + band(szum(r, n), 600, 4000) * np.exp(-t / 0.006) * 0.8)
    y = y + 0.25 * reson(y, 320, 90)
    return y * g


def puk3(r, g=1.0, ile=3, odstep=0.24, mocno=False):
    n = N(odstep * ile + 0.4)
    y = np.zeros(n)
    for k in range(ile):
        mix_at(y, N(k * odstep * r.uniform(0.93, 1.07)), puk(r, (1.0 if not mocno else 1.5) * r.uniform(0.85, 1.0),
                                                          f=r.uniform(110, 140) if mocno else None))
    if mocno:  # drzwi drżą: brzęk zasuwy
        y += band(szum(r, n), 2000, 6000) * ad(n, 0.01, 0.3) * 0.08
    return norm(y, 0.55 * g)


def whoosh(r, sec=0.45, lo=300, hi=3000, g=1.0):
    n = N(sec)
    x = band(szum(r, n), lo, hi)
    e = np.sin(np.linspace(0, math.pi, n)) ** 2
    return norm(x * e, 0.3 * g)


def papier(r, sec=0.35, g=1.0):
    """Papierowa tabliczka/dekoracja zjeżdża na nitce: szelest kartonu i stuk o drążek."""
    n = N(sec + 0.1)
    x = band(rozowy(r, n, 400, 9000), 800, 8000) * np.sin(np.linspace(0, math.pi, n)) ** 1.5
    x *= 0.6 + 0.4 * np.interp(tt(n), np.linspace(0, sec, 12), r.uniform(0, 1, 12))
    y = norm(x, 0.18)
    mix_at(y, N(sec * 0.85), puk(r, 0.12, f=r.uniform(600, 800)))
    return y * g


def skrzyp(r, sec=0.7, g=1.0):
    """Skrzypienie zawiasów: impulsy tarcia o zmiennej częstości przez rezonanse drzwi."""
    n = N(sec)
    t = tt(n)
    rate = 180 + 220 * np.sin(np.linspace(0.2, 2.6, n)) + 40 * np.sin(2 * math.pi * 7 * t)
    fi = np.cumsum(rate) / SR
    imp = (np.diff(np.floor(fi), prepend=0) > 0).astype(float) * r.uniform(0.5, 1, n)
    y = reson(imp, 900, 200) + 0.7 * reson(imp, 1900, 300) + 0.4 * reson(imp, 3400, 500)
    return norm(y * np.sin(np.linspace(0, math.pi, n)) ** 0.5, 0.25 * g)


def zamiec(r, sec=1.6, g=1.0):
    """Podmuch zamieci przez otwarte drzwi."""
    n = N(sec)
    x = band(rozowy(r, n, 100, 6000), 150, 5000)
    e = np.minimum(1, tt(n) / 0.15) * np.exp(-tt(n) / (sec * 0.45))
    swist = band(szum(r, n), 1500, 2600) * e * 0.3
    return norm((x + swist) * e, 0.35 * g)


def swieczki(r, g=1.0, ile=3):
    """Zapalanie świeczek: draśnięcie zapałki i miękkie „fyp” płomyka, po kolei."""
    n = N(0.4 * ile + 0.5)
    y = np.zeros(n)
    for k in range(ile):
        L = N(0.25)
        s = band(szum(r, L), 2500, 9000) * ad(L, 0.002, 0.04) * 0.6 + band(szum(r, L), 200, 1200) * ad(L, 0.03, 0.08) * 0.8
        mix_at(y, N(k * 0.32), s * r.uniform(0.7, 1))
    return norm(y, 0.22 * g)


def sypie(r, sec=1.2, g=1.0, lo=1500, hi=9000):
    """Sypanie (sadza, siano, śnieg): gęste drobne ziarna."""
    n = N(sec)
    x = np.zeros(n)
    for i in r.integers(0, n, int(sec * 400)):
        L = min(n - i, N(0.004))
        x[i:i + L] += r.uniform(-1, 1) * np.exp(-tt(L) / 0.001)
    x = band(x, lo, hi) + band(szum(r, n), lo, hi) * 0.05
    return norm(x * np.sin(np.linspace(0, math.pi, n)) ** 0.7, 0.18 * g)


def tupot(r, sec=1.0, g=1.0, krok=0.13, snieg=False):
    """Bieg dzieci / kozłów: drobne kroki (po śniegu — chrzęst)."""
    n = N(sec + 0.3)
    y = np.zeros(n)
    k = 0.0
    while k < sec:
        L = N(0.12)
        if snieg:
            s = band(szum(r, L), 800, 5000) * ad(L, 0.01, 0.05) * 0.8 + band(szum(r, L), 100, 500) * ad(L, 0.003, 0.03)
        else:
            s = puk(r, 0.5, f=r.uniform(90, 130))[:L] * 0.7
        mix_at(y, N(k), s * r.uniform(0.6, 1.0))
        k += krok * r.uniform(0.75, 1.25)
    return norm(y * np.minimum(1, tt(n) / 0.1), 0.3 * g)


def klak(r, g=1.0, f=700):
    """Drewniany stuk (miotła na wieszaku, maska z kory, łyżka)."""
    n = N(0.2)
    t = tt(n)
    y = np.sin(2 * math.pi * f * t) * np.exp(-t / 0.02) + band(szum(r, n), 1500, 7000) * np.exp(-t / 0.004)
    return norm(y, 0.4 * g)


def chlup(r, g=1.0, sec=0.5):
    """Płyn: chlupnięcie / nalewanie — bąbelki o rosnącej wysokości."""
    n = N(sec)
    y = np.zeros(n)
    for k in range(int(sec * 30)):
        L = N(r.uniform(0.02, 0.05))
        f0 = r.uniform(500, 1400)
        tl = tt(L)
        s = np.sin(2 * math.pi * np.cumsum(f0 * (1 + 2.5 * tl / tl[-1])) / SR) * np.exp(-tl / (tl[-1] / 2.5))
        mix_at(y, N(r.uniform(0, sec * 0.8)), s * r.uniform(0.3, 1))
    y += band(szum(r, n), 300, 3000) * ad(n, 0.01, sec * 0.4) * 0.3
    return norm(y, 0.3 * g)


def siorb(r, g=1.0):
    """Siorbanie z chochli."""
    n = N(0.7)
    t = tt(n)
    x = band(szum(r, n), 1200, 6000) * (0.6 + 0.4 * np.sin(2 * math.pi * 9 * t)) * np.sin(np.linspace(0, math.pi, n))
    return norm(x + chlup(r, 0.6, 0.7)[:n], 0.3 * g)


def glos_zwierza(r, sec, f0, formanty, szum_=0.2, vib=(0, 0), opad=0.0, g=1.0):
    """Źródło (impulsy krtani z drganiem) przez formanty: beczenie, szczek, ryk, beknięcie."""
    n = N(sec)
    t = tt(n)
    f = f0 * (1 - opad * t / sec) * (1 + vib[1] * np.sin(2 * math.pi * vib[0] * t)) * (1 + 0.02 * r.normal(0, 1, n).cumsum() / np.sqrt(n))
    fi = np.cumsum(f) / SR
    imp = (np.diff(np.floor(fi), prepend=0) > 0).astype(float)
    src = lowpass(imp, 4000) * 3 + band(szum(r, n), 300, 6000) * szum_
    y = sum(a * reson(src, ff, bw) for ff, bw, a in formanty)
    am = (1 + vib[1] * 6 * np.sin(2 * math.pi * vib[0] * t)) if vib[0] else 1
    e = np.minimum(1, t / 0.03) * np.clip((sec - t) / 0.12, 0, 1)
    return norm(y * e * am, 0.35 * g)


def beczenie(r, g=1.0, sec=0.9):
    """Meee-e-e: kozioł."""
    return glos_zwierza(r, sec, r.uniform(330, 400), [(650, 120, 1.0), (1250, 160, 0.7), (2600, 300, 0.25)],
                        0.25, vib=(11, 0.06), opad=0.15, g=g)


def szczek(r, g=1.0, ile=2):
    """Hau! hau! pies."""
    n = N(0.32 * ile + 0.2)
    y = np.zeros(n)
    for k in range(ile):
        s = glos_zwierza(r, 0.16, r.uniform(420, 520), [(700, 150, 1.0), (1500, 250, 0.8), (2800, 400, 0.3)], 0.6,
                         opad=0.45)
        mix_at(y, N(k * 0.3), s)
    return norm(y, 0.35 * g)


def yip(r, g=1.0):
    return glos_zwierza(r, 0.18, 900, [(1100, 200, 1.0), (2300, 300, 0.6)], 0.3, opad=0.3, g=g * 0.9)


def ryk(r, g=1.0, wysoko=False):
    """Ryk kosmatego Mikołaja (nisko) albo dziewczynki (wysoko, głośniej)."""
    if wysoko:
        return glos_zwierza(r, 0.9, 420, [(900, 200, 1.0), (1600, 250, 0.8), (3000, 400, 0.4)], 0.9,
                            vib=(17, 0.05), opad=0.1, g=g)
    return glos_zwierza(r, 1.0, 95, [(450, 150, 1.0), (950, 200, 0.7), (2400, 400, 0.3)], 1.2, vib=(23, 0.08), g=g)


def bek(r, g=1.0):
    """Beknięcie."""
    return glos_zwierza(r, 0.55, 78, [(380, 120, 1.0), (1050, 200, 0.5)], 0.5, vib=(31, 0.15), opad=0.2, g=g)


def boing(r, g=1.0, f0=220, sec=0.5):
    """Sprężynka (rogi wskakują, guzik): ton z vibrato o malejącej głębi."""
    n = N(sec)
    t = tt(n)
    f = f0 * (1 + 0.6 * np.exp(-t / 0.08)) * (1 + 0.12 * np.sin(2 * math.pi * 18 * t) * np.exp(-t / 0.2))
    y = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18)
    return norm(y, 0.25 * g)


def plask(r, g=1.0, mocno=True):
    """PLASK: dłoń / łyżka / ręcznik."""
    n = N(0.4)
    t = tt(n)
    y = band(szum(r, n), 700, 9000) * np.exp(-t / (0.01 if mocno else 0.006)) + np.sin(2 * math.pi * 180 * t) * np.exp(-t / 0.03) * 0.4
    y = y + 0.15 * band(szum(r, n), 300, 3000) * np.exp(-t / 0.12)
    return norm(y, (0.6 if mocno else 0.35) * g)


def bonk(r, g=1.0):
    """BONK: twarde w głowę — drewniany ton z opadem."""
    n = N(0.45)
    t = tt(n)
    f = 520 * (1 - 0.35 * t / 0.45)
    y = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t / 0.09) + band(szum(r, n), 1000, 6000) * np.exp(-t / 0.005)
    return norm(y, 0.45 * g)


def brzdek(r, g=1.0, ile=7):
    """Sakiewka złota: brzęk monet."""
    n = N(0.9)
    y = np.zeros(n)
    for _ in range(ile):
        L = N(0.5)
        tl = tt(L)
        f = r.uniform(2200, 4200)
        s = sum(a * np.sin(2 * math.pi * f * m * tl) * np.exp(-tl / d) for m, a, d in ((1, 1, 0.25), (1.62, 0.5, 0.15), (2.4, 0.3, 0.08)))
        mix_at(y, N(r.uniform(0, 0.25)), s * r.uniform(0.3, 1))
    y += band(szum(r, n), 1500, 6000) * ad(n, 0.002, 0.03) * 0.6  # sakiewka uderza
    return norm(y, 0.32 * g)


def wazon(r, g=1.0):
    """Wazon spada w domu i tłucze się (za ścianą — przytłumiony): łup o podłogę, trzask i skorupy — reżyser 3.12 (zloto):
    „po wrzuceniu do okna dźwięk czegoś, co spada w domu (wazon)”."""
    n = N(1.0)
    y = np.zeros(n)
    mix_at(y, 0, thud(r, 0.7, 90, 0.35))
    for _ in range(12):  # skorupy
        L = N(0.25)
        tl = tt(L)
        f = r.uniform(1400, 3600)
        s_ = sum(a * np.sin(2 * math.pi * f * m * tl) * np.exp(-tl / d) for m, a, d in ((1, 1, 0.06), (2.3, 0.5, 0.03), (3.7, 0.3, 0.02)))
        mix_at(y, N(0.03 + r.uniform(0, 0.35)), s_ * r.uniform(0.3, 1))
    y += band(szum(r, n), 800, 5000) * ad(n, 0.003, 0.08) * 0.8  # trzask
    return norm(band(y, 120, 5000), 0.45 * g)


def thud(r, g=1.0, f=60, sec=0.5):
    n = N(sec)
    t = tt(n)
    y = np.sin(2 * math.pi * f * t) * np.exp(-t / 0.12) + band(szum(r, n), 60, 500) * np.exp(-t / 0.06) * 0.6
    return norm(y, 0.5 * g)


def snieg_spad(r, g=1.0):
    """Czapa śniegu z dachu: szelest zsuwu i miękkie łup."""
    y = np.concatenate([sypie(r, 0.5, 0.6, 800, 6000), np.zeros(N(0.5))])
    mix_at(y, N(0.45), thud(r, 0.9, 70, 0.45) + band(szum(r, N(0.45)), 300, 3000) * ad(N(0.45), 0.005, 0.1) * 0.2)
    return norm(y, 0.5 * g)


def gag(r, g=1.0):
    """Komediowy akcent pod gag: dwa szarpnięcia kantele w dół (tu-dum)."""
    y = np.zeros(N(1.0))
    mix_at(y, 0, kantele(hz(74), 0.8, 0.7, r))
    mix_at(y, N(0.16), kantele(hz(69), 1.0, 0.8, r))
    return y * g


def gag_pytanie(r, g=1.0):
    """Zdziwienie (MATTI?!): pizzicato w górę."""
    y = np.zeros(N(1.0))
    mix_at(y, 0, pizz(hz(50), 0.5, 0.8, r))
    mix_at(y, N(0.18), pizz(hz(57), 0.7, 0.9, r))
    return y * g


def blysk(r, g=1.0):
    """Lampa magnezjowa: syk spalania (puff) i migawka."""
    n = N(0.9)
    t = tt(n)
    puff = band(szum(r, n), 400, 7000) * np.minimum(1, t / 0.01) * np.exp(-t / 0.22)
    y = puff + band(szum(r, n), 60, 300) * np.exp(-t / 0.08) * 0.7
    mix_at(y, N(0.02), migawka(r, 0.8))
    return norm(y, 0.5 * g)


def migawka(r, g=1.0):
    y = np.zeros(N(0.15))
    mix_at(y, 0, klak(r, 0.6, 2400))
    mix_at(y, N(0.05), klak(r, 0.4, 1800))
    return y * g


def lod_kroki(r, sec=2.0, g=1.0):
    return tupot(r, sec, g * 0.7, krok=0.35, snieg=True)


def zorza(r, sec=2.5, g=1.0):
    """Zorza na nitkach: lśniące, wznoszące się dzwoneczki."""
    y = np.zeros(N(sec + 0.5))
    for k in range(10):
        mix_at(y, N(k * sec / 10), pozytywka(hz(74 + [0, 2, 4, 7, 9][k % 5] + 12 * (k // 5)), 1.0, 0.25))
    return y * g


def dzwon(r, g=1.0, f=196):
    """Dzwon kościelny w oddali."""
    n = N(3.0)
    t = tt(n)
    y = sum(a * np.sin(2 * math.pi * f * m * t) * np.exp(-t / d) for m, a, d in ((0.5, 0.6, 2.5), (1, 1, 1.8), (1.19, 0.6, 1.4), (1.5, 0.4, 1.0), (2, 0.35, 0.8), (2.52, 0.2, 0.5)))
    return norm(lowpass(y * np.minimum(1, t / 0.004), 3000), 0.18 * g)


def mewa(r, g=1.0):
    """Krzyk mewy: piskliwe „kia” z opadem."""
    n = N(0.5)
    t = tt(n)
    f = 1500 * (1 + 0.3 * np.exp(-t / 0.05)) * (1 - 0.25 * t / 0.5)
    fi = 2 * math.pi * np.cumsum(f) / SR
    y = (np.sin(fi) + 0.5 * np.sin(2 * fi) + 0.3 * np.sin(3 * fi)) * np.minimum(1, t / 0.02) * np.clip((0.5 - t) / 0.15, 0, 1)
    y += band(szum(r, n), 1500, 5000) * 0.15 * np.exp(-t / 0.2)
    return norm(y, 0.2 * g)


def mole(r, g=1.0):
    """Mole wylatują z sakiewki: cichy trzepot."""
    n = N(1.2)
    y = np.zeros(n)
    for k in range(18):
        L = N(0.05)
        mix_at(y, N(r.uniform(0, 1.0)), band(szum(r, L), 1500, 6000) * ad(L, 0.005, 0.015) * r.uniform(0.3, 1))
    return norm(y, 0.15 * g)


def palce(r, g=1.0, ile=5):
    """Skradanie na palcach: pizzicato w krokach (muzyczny gest teatru)."""
    y = np.zeros(N(0.3 * ile + 0.8))
    for k in range(ile):
        mix_at(y, N(k * 0.3), pizz(hz(45 + [0, 3, 0, 5, 7][k % 5]), 0.4, 0.7, r))
    return y * g


def szelest(r, sec=0.5, g=1.0):
    n = N(sec)
    return norm(band(rozowy(r, n, 300, 8000), 500, 7000) * np.sin(np.linspace(0, math.pi, n)), 0.15 * g)


def bak(r, g=1.0, sec=1.2):
    """Bąk: heretyk kręci się — świst o rosnącej wysokości."""
    n = N(sec)
    t = tt(n)
    f = 300 + 500 * t / sec
    y = np.sin(2 * math.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * math.pi * 14 * t)) * np.sin(np.linspace(0, math.pi, n))
    return norm(y, 0.15 * g)


def wieko(r, g=1.0, sec=0.9):
    """Kamienne wieko sarkofagu: zgrzyt."""
    n = N(sec)
    x = band(szum(r, n), 80, 1200) * (0.6 + 0.4 * np.abs(np.sin(2 * math.pi * 23 * tt(n))))
    return norm(x * np.sin(np.linspace(0, math.pi, n)) ** 0.6, 0.35 * g)


def zagiel(r, g=1.0, sec=1.2):
    """Żagiel łopocze."""
    n = N(sec)
    y = np.zeros(n)
    k = 0.0
    while k < sec:
        L = N(0.08)
        mix_at(y, N(k), band(szum(r, L), 200, 2500) * ad(L, 0.004, 0.025))
        k += r.uniform(0.07, 0.14)
    return norm(y, 0.28 * g)


def sandal(r, g=1.0):
    y = whoosh(r, 0.35, 600, 2500, 0.5)
    mix_at(y, N(0.3), plask(r, 0.6, False))
    return np.concatenate([y, np.zeros(N(0.3))]) * g


def fale(r, sec, g=1.0):
    n = N(sec)
    t = tt(n)
    sw = 0.5 + 0.5 * np.sin(2 * math.pi * t / 5.5 + r.uniform(0, 6)) ** 2
    return band(rozowy(r, n, 100, 4000), 120, 3000) * sw * 0.05 * g


def ogien(r, sec, g=1.0):
    """Ogień: szum i trzaski polan."""
    n = N(sec)
    x = band(rozowy(r, n, 100, 3000), 150, 2500) * 0.25
    cl = np.zeros(n)
    for i in r.integers(0, n, int(sec * 18)):
        L = min(n - i, N(0.012))
        cl[i:i + L] += r.uniform(0.2, 1) * np.exp(-tt(L) / 0.0025) * r.choice((-1, 1))
    y = x + band(cl, 900, 9000) * 1.5
    return y * np.minimum(1, tt(n) / 0.3) * np.clip((sec - tt(n)) / 0.4, 0, 1) * g


def zaplon(r, g=1.0):
    """Słoma zajmuje się ogniem: wznoszący się szum (WHOOMP) i trzask."""
    n = N(1.6)
    t = tt(n)
    x = band(rozowy(r, n, 60, 4000), 70, 3000) * np.minimum(1, t / 0.25) * np.exp(-t / 0.7)
    return norm(x + ogien(r, 1.6, 0.6), 0.6 * g)


def licznik(r, g=1.0, ile=8):
    """Licznik mechaniczny przeskakuje: seria klików."""
    y = np.zeros(N(0.06 * ile + 0.3))
    for k in range(ile):
        mix_at(y, N(k * 0.06), klak(r, 0.5, 3000 + 200 * (k % 3)))
    mix_at(y, N(0.06 * ile), pozytywka(hz(81), 0.6, 0.8))
    return y * g


def syk(r, g=1.0, sec=1.0):
    n = N(sec)
    return norm(band(szum(r, n), 2000, 9000) * np.exp(-tt(n) / (sec * 0.4)), 0.25 * g)


def mlotki(r, sec=1.8, g=1.0):
    """Cieśle w przyspieszonym tempie: szybkie uderzenia młotków."""
    n = N(sec + 0.3)
    y = np.zeros(n)
    k = 0.0
    while k < sec:
        mix_at(y, N(k), suma(puk(r, r.uniform(0.6, 1.0), f=r.uniform(300, 420)), klak(r, 0.3, r.uniform(1800, 2600))))
        k += r.uniform(0.09, 0.16)
    return norm(y, 0.38 * g)


def kalendarz(r, g=1.0, ile=8):
    y = np.zeros(N(0.1 * ile + 0.4))
    for k in range(ile):
        mix_at(y, N(k * 0.1), suma(szelest(r, 0.09, 1.0), klak(r, 0.1, 1500)))
    return norm(y, 0.22 * g)


def worki(r, g=1.0, ile=4):
    y = np.zeros(N(0.3 * ile + 0.6))
    for k in range(ile):
        mix_at(y, N(k * r.uniform(0.22, 0.35)), suma(thud(r, r.uniform(0.6, 1.0), r.uniform(55, 75), 0.4), szelest(r, 0.3, 0.6)))
    return norm(y, 0.45 * g)


def koperty(r, g=1.0, sec=1.6):
    y = np.zeros(N(sec + 0.3))
    for k in range(14):
        mix_at(y, N(r.uniform(0, sec)), szelest(r, r.uniform(0.08, 0.2), r.uniform(0.4, 1)))
    return norm(y, 0.22 * g)


def radio(r, g=1.0, sec=1.4):
    """Strojenie radia 1927: szum i gwizd przestrajania, potem ton nośnej przechodzący w melodyjkę."""
    n = N(sec)
    t = tt(n)
    f = 2400 - 1800 * (t / sec) ** 0.6
    gw = np.sin(2 * math.pi * np.cumsum(f) / SR) * 0.15
    sz = band(szum(r, n), 800, 5000) * 0.3 * np.exp(-t / (sec * 0.6))
    return norm((gw + sz) * np.clip((sec - t) / 0.2, 0, 1), 0.25 * g)


def fala(r, g=1.0, sec=1.6):
    """Fala z głośnika leci ku horyzontowi: wibrujący ton oddalający się."""
    n = N(sec)
    t = tt(n)
    y = np.sin(2 * math.pi * np.cumsum(660 * (1 + 0.05 * np.sin(2 * math.pi * 6 * t))) / SR) * np.exp(-t / (sec * 0.4))
    return norm(lowpass(y, 2500), 0.15 * g)


def dudnienie(r, g=1.0, sec=1.4):
    """Fjeld wyrasta zza horyzontu: niskie dudnienie ziemi."""
    n = N(sec)
    x = band(szum(r, n), 30, 160)
    return norm(x * np.minimum(1, tt(n) / 0.3) * np.clip((sec - tt(n)) / 0.5, 0, 1), 0.45 * g)


def glosiki(r, g=1.0):
    """Życzenia dzieci wlatują do ucha: krótkie wysokie „piu” po kolei."""
    y = np.zeros(N(1.4))
    for k in range(4):
        n = N(0.2)
        t = tt(n)
        f = 1300 + 600 * t / 0.2 + 150 * k
        mix_at(y, N(k * 0.28), np.sin(2 * math.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, math.pi, n)) * 0.3)
    return y * g


def parskanie(r, g=1.0):
    """Renifer parska: szum przez nos z drganiem."""
    n = N(0.6)
    t = tt(n)
    x = band(szum(r, n), 300, 4000) * (0.6 + 0.4 * np.sin(2 * math.pi * 28 * t)) * np.exp(-t / 0.2) * np.minimum(1, t / 0.02)
    return norm(x, 0.35 * g)


def kopyta(r, g=1.0, sec=1.0):
    y = np.zeros(N(sec + 0.3))
    k = 0.0
    while k < sec:
        mix_at(y, N(k), klak(r, r.uniform(0.4, 0.7), r.uniform(900, 1300)))
        k += r.uniform(0.08, 0.13)
    return norm(y, 0.3 * g)


def przebranie(r, g=1.0):
    """Jedno szarpnięcie stroju: świst materiału i błysk dzwoneczków."""
    y = whoosh(r, 0.4, 400, 4000, 0.9)
    y = np.concatenate([y, np.zeros(N(0.6))])
    mix_at(y, N(0.3), dzwonki(0.3, 0.9, r) * 3)
    return y * g


def utyk(r, g=1.0):
    """Mikołaj utyka w kominie: łomot cegieł i szurganie."""
    y = np.zeros(N(1.0))
    mix_at(y, 0, thud(r, 1.0, 80, 0.5))
    mix_at(y, N(0.1), sypie(r, 0.6, 0.6, 300, 3000))
    mix_at(y, N(0.4), wieko(r, 0.5, 0.5))
    return norm(y, 0.5 * g)


def korek(r, g=1.0):
    """Wyrwanie z komina: POP."""
    n = N(0.25)
    t = tt(n)
    y = np.sin(2 * math.pi * np.cumsum(400 * (1 + 2 * np.exp(-t / 0.01))) / SR) * np.exp(-t / 0.03) + band(szum(r, n), 1000, 6000) * np.exp(-t / 0.004)
    return norm(y, 0.45 * g)


def olowek(r, g=1.0, sec=1.6):
    """Ołówek kreśli po kartonie."""
    n = N(sec)
    y = np.zeros(n)
    k = 0.0
    while k < sec:
        L = N(r.uniform(0.08, 0.22))
        mix_at(y, N(k), band(szum(r, L), 2500, 9000) * np.sin(np.linspace(0, math.pi, L)) * r.uniform(0.4, 1))
        k += r.uniform(0.1, 0.25)
    return norm(y, 0.13 * g)


def nadmuch(r, g=1.0, sec=0.8):
    """Mikołaj nadyma się: rozciągany ton w górę (balon)."""
    n = N(sec)
    t = tt(n)
    f = 140 * (1 + 1.2 * (t / sec) ** 1.5)
    y = glos_zwierza(r, sec, 140, [(500, 200, 1.0), (1200, 300, 0.4)], 0.4)
    y = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, math.pi, n)) * 0.5 + y * 0.5
    return norm(y, 0.25 * g)


def ping(r, g=1.0):
    """Guzik odskakuje: PING."""
    return pozytywka(hz(88), 0.6, 2.0) * g


def auto_drzwi(r, g=1.0):
    """Drzwi auta z 1950: metaliczne ciężkie trzaśnięcie."""
    n = N(0.6)
    t = tt(n)
    y = thud(r, 1.0, 90, 0.6) + band(szum(r, n), 1500, 5000) * np.exp(-t / 0.03) * 0.5 + np.sin(2 * math.pi * 1250 * t) * np.exp(-t / 0.12) * 0.12
    return norm(y, 0.5 * g)


def obrot(r, g=1.0):
    """Tabliczka obraca się na nitce: furkot i stuk."""
    y = np.zeros(N(0.7))
    mix_at(y, 0, whoosh(r, 0.35, 800, 5000, 0.6))
    mix_at(y, N(0.35), klak(r, 0.4, 1100))
    return y * g


def drewno_sypie(r, g=1.0):
    """Stos drew sypie się: polana jedno po drugim."""
    y = np.zeros(N(1.4))
    for k in range(7):
        mix_at(y, N(k * r.uniform(0.09, 0.16) + k * 0.03), puk(r, r.uniform(0.6, 1.0), f=r.uniform(180, 320)))
    return norm(y, 0.5 * g)


def sanie(r, g=1.0, sec=1.6):
    """Sanie: płozy po śniegu i dzwonki."""
    n = N(sec)
    x = band(rozowy(r, n, 200, 5000), 300, 4000) * np.sin(np.linspace(0, math.pi, n)) ** 0.7 * 0.4
    y = norm(x, 0.2)
    k = 0.0
    while k < sec - 0.2:
        mix_at(y, N(k), dzwonki(0.1, 0.8, r))
        k += 0.17
    return y * g


def miotla(r, g=1.0):
    y = np.zeros(N(0.9))
    for k in range(3):
        mix_at(y, N(k * 0.25), whoosh(r, 0.2, 1500, 7000, 0.7))
    return y * g


def kurtyna_srodek(r, g=1.0):
    n = N(0.9)
    x = band(rozowy(r, n, 120, 5000), 120, 4000) * np.sin(np.linspace(0, math.pi, n)) ** 1.3
    return norm(x, 0.3 * g)


def kurtyna_r(r, g=1.0):
    """Kurtyna startu rozsuwa się: aksamit i kółka na drążku."""
    y = kurtyna_srodek(r, 1.0)
    for k in range(10):
        mix_at(y, N(k * 0.07), dzwoneczek(r, 0.04))
    return y * g


def uderzenie(r, g=1.0):
    """Uderzenie zapowiedzi na cięciu: głęboki bęben, trzask kartonu."""
    y = suma(beben(0.9, 55, 1.4, r), plask(r, 0.5) * 0.5)
    return norm(y, 0.55 * g)


def przemiana(r, g=1.0):
    """Światło sinieje, czas cofa się: odwrócony pogłos dzwoneczków."""
    y = zorza(r, 1.2, 1.0)[::-1].copy()
    return norm(y, 0.2 * g)


def dzban(r, g=1.0):
    y = np.zeros(N(0.8))
    mix_at(y, 0, klak(r, 0.6, 420))
    mix_at(y, N(0.05), chlup(r, 0.5, 0.5))
    return y * g


def dzban_upadek(r, g=1.0):
    y = np.zeros(N(0.9))
    mix_at(y, 0, whoosh(r, 0.2, 500, 2500, 0.4))
    mix_at(y, N(0.2), suma(klak(r, 1.0, 380), thud(r, 0.5, 90, 0.3)))
    return y * g


def klik(r, g=1.0):
    """Klik papierowej karty (pasek budowli w „roosevelt”): krótki trzask i cienki ton."""
    n = N(0.08)
    t = tt(n)
    y = band(szum(r, n), 2500, 9000) * np.exp(-t / 0.003) + 0.5 * np.sin(2 * math.pi * 2600 * t) * np.exp(-t / 0.012)
    return norm(y, 0.3 * g)


def budowa(r, g=1.0):
    """Kawałek budowli wskakuje na miejsce: drewniany stuk, głuche tąpnięcie i krótki świst w górę."""
    y = np.zeros(N(0.4))
    mix_at(y, 0, whoosh(r, 0.12, 900, 5000, 0.35))
    mix_at(y, N(0.08), suma(klak(r, 1.0, 520), thud(r, 0.6, 110, 0.25)))
    return y * g


def drzenie(r, g=1.0, sec=1.0):
    """Szczękanie zębami ze strachu (Mikołaj w „koniec3”): gęste drobne stuki z falującą głośnością."""
    y = np.zeros(N(sec + 0.1))
    k = 0.0
    while k < sec:
        mix_at(y, N(k), klak(r, r.uniform(0.25, 0.5), r.uniform(1500, 2300)) * (0.6 + 0.4 * math.sin(k * 19)))
        k += r.uniform(0.035, 0.055)
    return norm(y, 0.25 * g)


EF = {name: fn for name, fn in globals().items() if callable(fn) and name in (
    "puk", "puk3", "whoosh", "papier", "skrzyp", "zamiec", "swieczki", "sypie", "tupot", "klak", "chlup", "siorb",
    "beczenie", "szczek", "yip", "ryk", "bek", "boing", "plask", "bonk", "brzdek", "thud", "snieg_spad", "gag",
    "gag_pytanie", "blysk", "migawka", "lod_kroki", "zorza", "dzwon", "mewa", "mole", "palce", "szelest", "bak", "wieko",
    "zagiel", "sandal", "zaplon", "licznik", "syk", "mlotki", "kalendarz", "worki", "koperty", "radio", "fala",
    "dudnienie", "glosiki", "parskanie", "kopyta", "przebranie", "utyk", "korek", "olowek", "nadmuch", "ping",
    "auto_drzwi", "obrot", "drewno_sypie", "sanie", "miotla", "kurtyna_srodek", "kurtyna_r", "uderzenie", "przemiana",
    "dzban", "dzban_upadek", "wazon", "klik", "budowa", "drzenie")}
EF["dzwonki"] = lambda r, g=1.0: dzwonki(0.35, g * 3, r)
EF["puk3_mocno"] = lambda r, g=1.0: puk3(r, g, mocno=True)
EF["puk2"] = lambda r, g=1.0: puk3(r, g, ile=2, odstep=0.3)
EF["ryk_wysoki"] = lambda r, g=1.0: ryk(r, g, wysoko=True)
EF["snieg_kroki"] = lambda r, g=1.0: tupot(r, 1.8, g, krok=0.3, snieg=True)
EF["szur"] = lambda r, g=1.0: szelest(r, 0.6, g * 1.5)
EF["ogien_dlugi"] = lambda r, g=1.0: norm(ogien(r, 3.0), 0.3 * g)

# ---------------------------------------------------------------------------------------------------------------------
# wydarzenia ujęć: (słowo kwestii albo sekunda akcji, dźwięk, głośność) — słowo jak »…« w opisie ujęcia w dane.py,
# sekunda: chwila akcji (gagi po kwestii, jak w opisie). Krotka (słowo, przesunięcie) — chwila słowa + przesunięcie;
# krotka („po”, przesunięcie) — chwila po kwestii (po_kw), tak jak gag liczy się w kodzie ujęcia.
# ---------------------------------------------------------------------------------------------------------------------
ZDARZENIA = {
    "tytul": [(0.1, "kurtyna_r", 1.0), (0.6, "papier", 0.8), (0.9, "tupot", 0.4)],
    "b_wigilia": [("Christmas", "swieczki", 0.8), ("chimney", "sypie", 0.8), ("knocks", "puk3", 1.0),
                  (("knocks", 0.8), "tupot", 0.6), ("Santa", "szur", 0.4), (("knocks", 0.35), "papier", 0.5)],  # 4.12: więcej dźwięków
    "b_prog": [("open", "skrzyp", 0.9), ("open", "zamiec", 0.9), ("hundred", "przemiana", 0.8), (("hundred", 0.3), "snieg_kroki", 0.6),
               ("horns", "beczenie", 0.9), (("horns", 0.3), "szur", 0.5),
               ("take", "chlup", 0.8), (("take", 0.3), "tupot", 0.5), (("po", 0.1), "gag", 0.7), (("po", 0.5), "szur", 0.5),
               (("po", 0.95), "klak", 0.8)],
    "b_nazwa": [("never", "siorb", 0.9), ("Joulupukki", "papier", 0.7), ("Christmas", "papier", 0.6), (("Christmas", -0.35), "sypie", 0.6),
                (("Christmas", 0.45), "thud", 0.6), (("Christmas", 0.7), "plask", 0.6), (("Christmas", 0.95), "plask", 0.5),
                (("Christmas", 1.2), "plask", 0.5), (("Christmas", 1.45), "plask", 0.45), (("Christmas", -0.3), "skrzyp", 0.5),
                (("po", 0.2), "gag", 0.7)],
    "b_pytanie": [(0.05, "skrzyp", 0.5), (0.2, "tupot", 0.6), ("greedy", "sanie", 0.9), ("kindest", "puk", 0.8), (("kindest", 0.6), "zamiec", 1.0),
                  ("year", "papier", 0.6)],
    "wies": [(("ended", 0.15), "whoosh", 0.5), (("ended", 1.05), "snieg_spad", 0.5), (("young", -0.15), "tupot", 0.8),
             (("young", 0.3), "szczek", 0.8), ("across", "tupot", 0.6), (("turned", 0.2), "thud", 1.0), (("turned", 0.25), "dudnienie", 0.6),
             (("turned", 0.5), "beczenie", 0.6), (("turned", 0.65), "yip", 0.8), (("turned", 0.7), "gag", 0.6)],
    "stroj": [(0.0, "tupot", 0.7), ("inside", "szur", 0.8), ("birch", "klak", 0.6), (("horns", -0.2), "szur", 0.6), ("horns", "boing", 0.8),
              ("horns", "sypie", 0.5), (("horns", 1.45), "szur", 0.6), ("sauna", "szelest", 0.8), (("po", 0.5), "plask", 0.7),
              (("po", 0.55), "gag", 0.6)],
    "drzwi": [(0.0, "snieg_kroki", 0.9), ("pounding", "puk3_mocno", 1.0), ("demanding", "skrzyp", 0.6),
              (("po", 1.05), "snieg_spad", 1.0), (("demanding", 0.4), "tupot", 0.4), (("demanding", 1.4), "klak", 0.4),
              (("po", 0.35), "sypie", 0.5), (("po", 1.35), "beczenie", 0.5)],
    "stol": [(0.0, "sypie", 0.5), ("most", "whoosh", 0.4), ("something", "plask", 0.8), ("drink", "dzban", 0.7), (("drink", 0.95), "tupot", 0.5),
             (("drink", 1.35), "dzban_upadek", 0.7), ("dregs", "wieko", 0.4), ("bottom", "chlup", 0.9), (("po", 0.1), "bek", 1.0),
             (("po", 0.3), "syk", 0.3)],
    "psoty": [(0.0, "whoosh", 0.5), (0.75, "thud", 0.7), (0.87, "thud", 0.6), (0.4, "tupot", 0.5),
              ("troublemakers", "drewno_sypie", 0.9), (("troublemakers", 0.2), "szczek", 0.8), ("mischief", "sanie", 0.7),
              ("turned", "miotla", 0.8), ("turned", "tupot", 0.6), (("po", -0.15), "whoosh", 0.6), (("po", 0.32), "thud", 0.7),
              (("po", 0.35), "gag", 0.6), (("po", 0.6), "miotla", 0.5)],  # 4.12: gospodarz wskakuje na sanie
    "maska": [("Nobody", "szelest", 0.7), (("Nobody", 0.75), "papier", 0.5), (("Nobody", 1.05), "whoosh", 0.5), ("neighbour", "skrzyp", 0.35),
              ("neighbour", "gag_pytanie", 0.8), ("mask", "klak", 0.6),
              (("mask", 0.3), "tupot", 0.6)],
    "foto": [("nineteen", "papier", 0.7), ("camera", "blysk", 1.0), ("camera", "uderzenie", 0.5), (("camera", 3.0), "whoosh", 0.5),
             (("camera", 3.5), "migawka", 0.8), (("camera", 3.52), "gag", 0.5)],
    "koniec1": [(0.0, "lod_kroki", 0.8), ("destined", "zorza", 0.9), ("bishop", "dzwon", 0.9), (("bishop", 1.5), "klak", 0.4),
                (("bishop", 0.35), "boing", 0.4), (("bishop", 1.2), "klak", 0.35), (("bishop", 1.35), "klak", 0.3), (1.2, "beczenie", 0.4)],  # 4.12: zorza wcześniej, toast
    "myra": [(0.2, "mewa", 0.5), ("three", "mewa", 0.5), ("Nicholas", "papier", 0.5), ("port", "tupot", 0.3), ("Turkey", "papier", 0.6),
             (("po", 0.35), "mewa", 0.9), (("po", 0.4), "gag", 0.6), (("Nicholas", 0.3), "tupot", 0.3), (("port", 0.3), "szelest", 0.4)],
    "ojciec": [(0.0, "skrzyp", 0.5), (0.1, "tupot", 0.4), ("three", "boing", 0.5), (("three", 0.15), "boing", 0.5), (("three", 0.3), "boing", 0.5),
               ("no", "szelest", 0.6), (("po", 0.15), "mole", 1.0)],
    "zloto": [("crept", "palce", 0.8), ("gold", "whoosh", 0.4), (("gold", 0.7), "brzdek", 1.0), (("gold", 0.95), "wazon", 0.7),
              (("gold", 1.35), "dzwonki", 0.35), ("slipped", "whoosh", 0.4), (("po", 0.15), "szelest", 0.6), (("po", 0.2), "gag", 0.6)],
    "ponczochy": [(0.3, "thud", 0.5), (0.55, "brzdek", 0.7), ("later", "brzdek", 0.6), (("later", 1.2), "boing", 0.5), (("stockings", 0.0), "thud", 0.4), (("po", -0.4), "whoosh", 0.4),
                  (("po", 0.1), "bonk", 1.0), (("po", 0.15), "brzdek", 0.6), (("po", 0.35), "dzwonki", 0.35)],
    "policzek": [("much", "szelest", 0.5), ("slapped", "plask", 1.0), ("church", "szur", 0.5), (("po", 0.15), "bak", 0.9),
                 (("slapped", -0.2), "whoosh", 0.5), (("slapped", 0.15), "papier", 0.5), ("legend", "szelest", 0.4)],
    "bari": [(0.15, "palce", 0.6), ("bones", "wieko", 0.8), (("bones", 1.55), "dzwonki", 0.4), (("sailors", -0.2), "thud", 0.8),
             (("sailors", -0.2), "sypie", 0.4), (("sailors", -0.15), "tupot", 0.5), ("sailors", "tupot", 0.7),
             ("sailors", "miotla", 0.6), ("Italy", "zagiel", 0.8), (("po", 0.1), "whoosh", 0.5), (("po", 0.9), "chlup", 0.8)],
    "zderzenie": [(0.1, "kurtyna_srodek", 0.8), (("two", -0.25), "palce", 0.6), (("two", -0.15), "tupot", 0.5),
                  (("saint", 0.25), "szelest", 0.4), (("window", 0.12), "whoosh", 0.45), (("window", 0.67), "brzdek", 0.9),
                  (("goat", 0.15), "whoosh", 0.35), (("goat", 0.75), "klak", 0.6), ("door", "puk3_mocno", 1.0),
                  (("po", 0.25), "whoosh", 0.4), (("po", 0.9), "klak", 0.6), (("po", 1.1), "whoosh", 0.4), (("po", 1.85), "klak", 0.6),
                  (("po", 1.85), "gag", 0.7)],
    "koniec2": [(0.0, "kurtyna_r", 0.5), (0.5, "zagiel", 0.5), (("long", -0.15), "whoosh", 0.5), (("long", 0.4), "thud", 0.4),
                (("long", 0.5), "zagiel", 0.6), (("long", 0.9), "gag", 0.4), ("America", "papier", 0.5), (("name", -0.1), "obrot", 0.8),
                (("body", -0.1), "nadmuch", 0.7), (("coat", 0.0), "przebranie", 0.6), (("coat", 0.4), "whoosh", 0.5)],
    "ameryka": [(0.0, "zagiel", 0.6), (1.0, "whoosh", 0.4), (1.5, "thud", 0.5), (1.6, "zagiel", 0.4), (("Santa", -0.15), "przebranie", 1.0), (("Santa", 0.3), "whoosh", 0.5), (("Santa", 0.75), "whoosh", 0.5),
                (("Santa", 1.15), "whoosh", 0.4), (("Santa", 1.4), "blysk", 0.6), ("poem", "whoosh", 0.4), ("sleigh", "dzwonki", 0.9), ("reindeer", "kopyta", 0.7),
                (("chimney", -0.3), "whoosh", 0.6), (("chimney", 0.3), "utyk", 1.0), (("po", 0.25), "tupot", 0.5),
                (("po", 0.5), "whoosh", 0.4), (("po", 0.88), "skrzyp", 0.5), (("po", 1.15), "skrzyp", 0.5), (("po", 1.42), "skrzyp", 0.5),
                (("po", 1.55), "korek", 0.9), (("po", 1.65), "thud", 0.5), (("po", 2.1), "thud", 0.6)],
    "oboz": [(0.2, "olowek", 0.8), ("Nast", "olowek", 0.8), (("presents", -0.25), "dzwonki", 0.8), ("presents", "whoosh", 0.5),
             (("presents", 1.05), "thud", 0.6), (("soldiers", 0.4), "dzwonki", 0.4), (("soldiers", 0.6), "dzwonki", 0.4),
             (("soldiers", 0.8), "dzwonki", 0.4), ("rounder", "nadmuch", 0.8), ("jollier", "boing", 0.6), (("po", 0.1), "ping", 0.9),
             (("po", 0.85), "bonk", 0.8), (("po", 0.95), "dzwonki", 0.3), (("po", 0.55), "dzwonki", 0.5), (("po", 1.2), "dzwonki", 0.4)],
    "futro": [(0.0, "tupot", 0.5), (("swapped", 0.5), "dzban_upadek", 0.9), ("giving", "szelest", 0.6), (("giving", 1.7), "szur", 0.4),
              (("shaggy", 0.3), "szur", 0.8), (("scared", 0.2), "ryk", 1.0), (("scared", 0.3), "tupot", 0.7), (("po", 0.1), "ryk_wysoki", 1.0),
              (("po", 0.6), "boing", 0.7)],
    "korva": [("nineteen", "radio", 0.8), ("host", "skrzyp", 0.35), (("host", 0.1), "radio", 0.4), ("Uncle", "fala", 0.8), (("told", 0.05), "boing", 0.3), (("Santa", 0.1), "dudnienie", 0.8),
              ("Korvatunturi", "papier", 0.6), ("Ear", "boing", 0.5), ("every", "glosiki", 0.8)] + [(("Ear", 1.65 + 0.45 * n), "klak", 0.3) for n in range(3)]
             + [(("po", -0.25), "boing", 0.3), (("po", 0.0), "beczenie", 0.7), (("po", 0.9), "boing", 0.6)],  # 4.12: kozioł woła, ucho drga
    "koniec3": [(0.1, "sanie", 0.6), (0.9, "whoosh", 0.4), (1.25, "snieg_spad", 0.6), ("red", "dzwonki", 0.9), ("reindeer", "parskanie", 0.8),
                (("address", -0.1), "korek", 0.6), (("address", 0.2), "koperty", 1.0), (("address", 0.7), "koperty", 0.9),
                (("address", 1.25), "thud", 0.5), ("why", "papier", 0.4), (("goat", 0.0), "boing", 0.5),
                (("po", 0.05), "whoosh", 0.5), (("po", 0.05), "gag", 0.6), (("po", 0.3), "thud", 0.4), (("po", 0.3), "drzenie", 0.9)],  # 4.12
    "roosevelt": [("Eleanor", "auto_drzwi", 0.8), ("Arctic", "papier", 0.5), (("Arctic", 0.75), "boing", 0.3), (("cabin", -0.85), "tupot", 0.6), ("cabin", "mlotki", 0.9),
                  ("two", "kalendarz", 0.8), (("po", 0.3), "puk", 0.8), (("po", 0.4), "gag", 0.6), (("cabin", 0.0), "papier", 0.5)]
                 + [(("cabin", 0.15 + 0.13 * k), "klik", 0.8) for k in range(4)]
                 + [(("cabin", 0.62), "ping", 0.8), (("cabin", 0.76), "budowa", 0.9), (("cabin", 0.98), "budowa", 0.9),
                    (("cabin", 1.23), "budowa", 1.0)],  # 4.12: szybkie wybieranie domu jak w grze
    "wioska": [("Santa", "dzwonki", 0.6), ("Santa", "papier", 0.4), (("Santa", 0.5), "swieczki", 0.5), (("Santa", 1.4), "swieczki", 0.5),
               ("letters", "worki", 0.9), ("from", "koperty", 0.8), (("po", 0.45), "thud", 0.7), (("po", 0.5), "gag", 0.5),
               (("letters", 0.35), "thud", 0.6), (("letters", 0.6), "thud", 0.5)],
    "nuutti_dzis": [(0.0, "tupot", 0.7), ("dress", "boing", 0.5), ("goats", "tupot", 0.5), (("knocking", -0.25), "puk3", 0.8),
                    (("knocking", 0.35), "skrzyp", 0.6), (("knocking", 1.05), "szelest", 0.5), (("knocking", 1.75), "siorb", 0.6),
                    (("knocking", 1.95), "gag", 0.5), (("knocking", 2.35), "chlup", 0.6)],
    "gavle": [(0.73, "thud", 0.5), (1.08, "thud", 0.5), (1.43, "thud", 0.5), ("Sweden", "papier", 0.5), ("straw", "dudnienie", 0.6),
              ("burned", "zaplon", 1.0), ("burned", "ogien_dlugi", 0.8), (("burned", 0.2), "tupot", 0.5), ("nineteen", "licznik", 0.8),
              (("po", 0.3), "chlup", 0.9), (("po", 0.5), "syk", 0.8), (("straw", 0.3), "szelest", 0.5), (("po", 0.05), "whoosh", 0.4)],
    "puk": [(0.0, "snieg_kroki", 0.8), ("Christmas", "swieczki", 0.7), ("goats", "przemiana", 0.6), ("walks", "snieg_kroki", 0.6), ("knocks", "puk3", 1.0),
            (("knocks", 0.6), "gag", 0.5), (("knocks", 1.1), "klak", 0.4)],
    "grzeczne": [(0.0, "skrzyp", 0.5), (0.15, "zamiec", 0.5), ("question", "skrzyp", 0.4), (("question", 0.45), "whoosh", 0.5), ("child", "thud", 0.9),
                 (("knows", 0.12), "papier", 0.5), ("good", "szur", 0.4), (("here", 0.05), "gag", 0.6), (("here", 0.6), "plask", 0.5),
                 (("child", 0.15), "boing", 0.35)],
    "nazwa": [("American", "przebranie", 0.5)] + [(("bishop", -0.1 - 0.8 * k), "whoosh", 0.3) for k in range(5)]
              + [(("bishop", 0.45 - 0.8 * k), "klak", 0.4) for k in range(1, 5)]
              + [(("bishop", 0.18), "dzwon", 0.6), (("bishop", 0.45), "klak", 0.5), (("bishop", 1.4), "przebranie", 0.35),
                 (("Christmas", 0.35), "papier", 0.6), (("po", 0.5), "chlup", 0.4), (("po", 0.6), "papier", 0.5)],
    "b_koniec": [(0.3, "szelest", 0.4), (0.6, "whoosh", 0.4), (0.9, "skrzyp", 0.5), (1.25, "thud", 0.5), ("knocks", "puk3", 1.0),
                 (("door", 0.05), "skrzyp", 0.6), (("door", 0.05), "zamiec", 0.7), (("door", 0.3), "whoosh", 0.4),
                 ("horns", "boing", 0.9), (("horns", 0.15), "beczenie", 0.7), (("horns", 0.2), "tupot", 0.4), (("po", 0.55), "syk", 0.35),
                 (("po", 0.6), "tupot", 0.4)],
}

# skróty zapowiedzi: dźwięk charakterystyczny pod uderzeniem
ZAP = {"zap_stroj": "boing", "zap_stol": "chlup", "zap_zloto": "brzdek", "zap_dzieci": "sanie", "zap_bari": "sandal",
       "zap_komin": "utyk", "zap_policzek": "plask", "zap_korva": "dudnienie", "zap_gavle": "zaplon", "zap_futro": "ryk"}

# tło miejsca na ujęcie (bez buczeń: tylko szumy natury i izby)
TLO = {
    "izba": {"tytul", "b_wigilia", "b_nazwa", "stol", "grzeczne", "nazwa", "b_koniec", "futro"},
    "zamiec": {"b_prog", "drzwi", "psoty", "maska", "b_pytanie", "puk", "koniec3"},
    "wiatr": {"wies", "stroj", "foto", "korva", "nuutti_dzis", "roosevelt", "koniec1", "oboz", "ameryka", "wioska", "gavle"},
    "port": {"myra", "bari", "koniec2", "zderzenie"},
    "noc_poludnie": {"ojciec", "zloto", "ponczochy"},
    "sala": {"policzek"},
}


def tlo(kind, sec, seed):
    r = R(seed)
    n = N(sec)
    t = tt(n)
    wezly = max(3, int(sec * 0.6) + 2)
    slow = np.interp(t, np.linspace(0, sec, wezly), r.uniform(0.5, 1.0, wezly))
    if kind == "izba":  # kominek: ciche trzaski i szmer
        x = ogien(r, sec, 0.35) + band(rozowy(r, n, 100, 2000), 150, 1500) * 0.006
    elif kind == "zamiec":
        x = band(rozowy(r, n, 100, 5000), 150, 3500) * slow * 0.035 + band(szum(r, n), 600, 1200) * slow ** 3 * 0.01
    elif kind == "wiatr":
        x = band(rozowy(r, n, 100, 3000), 150, 1500) * slow * 0.025
    elif kind == "port":
        x = fale(r, sec, 1.0) * 0.7 + band(rozowy(r, n, 100, 2000), 150, 1200) * 0.01
    elif kind == "noc_poludnie":  # świerszcze
        x = band(rozowy(r, n, 100, 1500), 150, 900) * 0.01
        for _ in range(int(sec * 1.2)):
            i, L = int(r.uniform(0, max(1, n - N(0.4)))), N(0.3)
            x[i:i + L] += np.sin(2 * math.pi * r.uniform(4200, 4800) * tt(L)) * (np.sin(2 * math.pi * 28 * tt(L)) > 0) * 0.006
    else:  # sala: szmer ludzi, szelest szat
        x = band(rozowy(r, n, 100, 3000), 200, 2500) * 0.012 * slow
    return fade(x, 0.15, 0.15)


def zapisz(path, x):
    x = np.tanh(x * 1.1) / 1.1
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def rms_db(x):
    return 20 * math.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def main():
    import render as Rn
    import ujecia_a as A
    us = ujecia()
    total = sum(u[5] for u in us)
    n = N(total)
    fx, voice = np.zeros(n), np.zeros(n)
    starts, t0 = [], 0.0
    for u in us:
        starts.append(t0)
        t0 += u[5]
    zdarzen, pominiete = 0, []
    for idx, (akt, _, klucz, kadr, ruch, sec, opis, snd) in enumerate(us):
        t0 = starts[idx]
        vs, vl = okno_kwestii(snd, klucz in HAK)
        if vl:
            voice[N(t0 + vs):N(t0 + vs + vl)] = 1.0
        # tło miejsca
        kind = next((k for k, s in TLO.items() if klucz in s), None)
        if kind:
            mix_at(fx, N(t0), tlo(kind, sec + 0.15, idx))
        evs = []
        g = Rn.GRANICE[idx]
        if klucz in ZAP:  # zapowiedź: uderzenie na cięciu i dźwięk skrótu
            evs += [(0.0, "uderzenie", 1.0), (0.03, ZAP[klucz], 0.8)]
        if klucz in Rn.BUDUJ and klucz not in Rn.KURTYNA_START and klucz not in ZAP:  # dekoracja staje: papier i drewno teatru
            evs += [(d, "papier", 0.35) for d in (0.0, 0.3, 0.55)] + [(d, "klak", 0.2) for d in (0.75, 1.0)]
        if (g["ostatnie_sceny"] or g["ostatnie_aktu"]) and idx < len(us) - 1 and Rn.KOL[idx + 1] not in Rn.CIAGLOSC | Rn.TWARDE_CIECIE_AKTU:
            evs += [(sec - Rn.CIEMNO, "whoosh", 0.25)]
        for kiedy, kind_, gg in ZDARZENIA.get(klucz, []):
            try:
                if isinstance(kiedy, tuple) and kiedy[0] == "po":  # („po”, d): chwila po kwestii (gag), jak po_kw w rysunku
                    ta = A.po_kw(klucz, kiedy[1])
                elif isinstance(kiedy, tuple):
                    ta = A.sl(klucz, kiedy[0]) + kiedy[1]
                elif isinstance(kiedy, str):
                    ta = A.sl(klucz, kiedy)
                else:
                    ta = kiedy
            except (IndexError, KeyError):
                pominiete.append(f"{klucz}: {kiedy}")
                continue
            at = ta if klucz in Rn.STALA_DLUGOSC else Rn.czas_ujecia(idx, ta)
            evs.append((at, kind_, gg))
        for at, kind_, gg in evs:
            if at >= sec:
                pominiete.append(f"{klucz}: {kind_} w {at:.2f} s po końcu ujęcia ({sec} s)")
                continue
            s = EF[kind_](R(f"{klucz}/{kind_}/{at:.2f}"), gg)
            mix_at(fx, N(t0 + at), s)
            zdarzen += 1
    # wygładzona maska lektora: efekty −4 dB, muzyka −8 dB pod kwestiami
    k = N(0.25)
    gl = np.convolve(voice, np.ones(k) / k, mode="same")
    fx *= 10 ** (-4 * gl / 20)
    mus = muzyka(us, starts, total)
    mus *= 10 ** (-8 * gl / 20)
    # poziomy: muzyka ok. −27 dBFS RMS (przed głośnością 0,8 w zloz.py), efekty szczytowo do −3 dBFS
    mus *= 10 ** ((-27 - rms_db(mus)) / 20)
    fx /= max(1.0, np.abs(fx).max() / 0.7)
    OUT.mkdir(parents=True, exist_ok=True)
    zapisz(OUT / "efekty.wav", fx)
    zapisz(OUT / "muzyka.wav", mus)
    print(f"efekty: {zdarzen} zdarzeń + tło ({rms_db(fx):.1f} dBFS RMS), muzyka {len(CUES)} przebrań ({rms_db(mus):.1f} dBFS RMS),"
          f" {total:.1f} s → {OUT}")
    for p in pominiete:
        print("  pominięte:", p)


if __name__ == "__main__":
    main()
