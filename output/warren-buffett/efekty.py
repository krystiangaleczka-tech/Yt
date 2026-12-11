"""Dźwięk filmu „The Richest Man on Earth Lived in a $31,500 House” (Warren Buffett) bez lektora: muzyka (ścieżka Muzyka)
i efekty (ścieżka Efekty).

Reżyser 11.12.2026: „Czy nagrałeś już dźwięki i muzykę? Jeśli nie, to zrób to.” — wybrana synteza w kodzie, bez paczki
plików; potem: „I mają być super zrobione oryginalnie”. Z silnika „Bonnie and Clyde” (output/bonnie-i-clyde/efekty.py,
gałąź bonnie-i-clyde) zostało narzędzie: tempo z cięć, ściszanie pod lektora, cisza przed szczytem, przystanki na gagach,
skan rysunku i ogólna biblioteka efektów. Muzyka jest własna tego filmu (opis: docs/filmy/warren-buffett/DZWIEK.md):
- instrumenty syntezą: ukulele (struny Karplusa–Stronga — instrument Buffetta), fortepian z filcem, celesta, dzwonki,
  wibrafon, Rhodes, klarnet, smyczki, kontrabas, pizzicato; perkusja: ride, hi-hat, shaker, ticker, krosno, czółenko;
- „Kula” — temat Warrena: główka co takt dokłada nutę (procent składany), w brzmieniu czterech epok (s_kula, era 1–4);
- „Dom” — zawsze ten sam (fortepian z filcem, F-dur, stałe tempo); tematy miejsc i ludzi: giełda, mentor (Graham),
  krosna (młyn, Stanton), napięcie, duet (Munger), cukierki (See's), żal (bez akcentów — POWAGA), śnieżka;
- napisy i liczby brzmią jak biuro Buffetta: tabliczka — ticker, podpis — maszyna do pisania, liczba — sumator.
- Efekty zsynchronizowane z rysunkiem bez przepisywania czasów: skrypt „przegląda” film (render.uloz co 0,08 s)
  z podsłuchem funkcji ujęć — sedan i limuzyny (prędkość → silnik), lalki (ruch → drewniane kroki), napisy na nitce
  (data, imię, okrzyk „WOOF!” → szczek psa, „HONK!” → klakson), błyski (pieczątka, kreda, iskra), rekwizyty na nitkach.
  Do tego tło miejsca (TLO) i wydarzenia ręczne w chwilach rysunku (słowa lektora: ujecia_a.sl, gagi: ujecia_a.po_kw).
- Głosu człowieka (śmiech, kaszel, wiwaty, chrapanie) tu nie ma: wytyczne 1.14 — tylko z nagrania/modelu mowy, osobno,
  po akceptacji. Zwierzęta (pies, niedźwiedź, gołębie) są syntezą, jak kot i indyki w „Bonnie and Clyde”.

uruchom:  python3 -I efekty.py      → dzwiek_en/muzyka.wav, dzwiek_en/efekty.wav (cały film, 44,1 kHz mono)
"""
import math
import os
import sys
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/warren-buffett/ujecia"))
from dane import okno_kwestii, ujecia  # noqa: E402


class Sek(float):
    """Sekunda na osi Studio (z markera reżysera), nie w rytmie akcji ujęcia — nie przechodzi przez render.czas_ujecia."""


def rr(s):
    return Sek(s)

SR = 44100
OUT = Path(os.environ.get("DZWIEK_DO", HERE / "dzwiek_en"))
RNG = np.random.default_rng(19)


def N(sec):
    return max(1, int(round(sec * SR)))


def tt(n):
    return np.arange(n) / SR


def band(x, lo, hi):
    """Filtr pasmowy przez FFT (wystarcza dla krótkich dźwięków i tła liczonego kawałkami)."""
    n = len(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X = np.fft.rfft(x)
    X *= np.clip((f - lo * 0.7) / (lo * 0.3 + 1), 0, 1) * np.clip((hi * 1.3 - f) / (hi * 0.3 + 1), 0, 1)
    return np.fft.irfft(X, n)


def env(n, a=0.005, d=0.3):
    t = tt(n)
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))


# ---------- dźwięki ----------

def gong(sec=4.0, f0=110):
    n, t = N(sec), tt(N(sec))
    out = sum(a * np.sin(2 * math.pi * f0 * r * t + 3 * np.sin(2 * math.pi * 0.7 * t) * (r > 2)) * np.exp(-t / d)
              for r, a, d in ((1, 1, 2.5), (2.32, 0.6, 1.8), (2.98, 0.5, 1.4), (4.1, 0.3, 0.9), (5.4, 0.2, 0.6)))
    return out * np.minimum(1, t / 0.01) * 0.5


def whoosh(sec=0.5, lo=400, hi=3000):
    n = N(sec)
    x = band(RNG.normal(0, 1, n), lo, hi)
    e = np.sin(np.linspace(0, math.pi, n)) ** 2
    return x / (np.abs(x).max() + 1e-9) * e * 0.35


def knock(f=260, sec=0.25):
    n, t = N(sec), tt(N(sec))
    return (np.sin(2 * math.pi * f * t) * np.exp(-t / 0.05) + band(RNG.normal(0, 1, n), 1500, 5000) * np.exp(-t / 0.008) * 0.4) * 0.5


def drum(sec=0.9, f=70):
    n, t = N(sec), tt(N(sec))
    ph = 2 * math.pi * np.cumsum(f * (1 + 1.2 * np.exp(-t / 0.04))) / SR
    return (np.sin(ph) * np.exp(-t / 0.35) + band(RNG.normal(0, 1, n), 80, 600) * np.exp(-t / 0.05) * 0.5) * 0.8


def crack(sec=0.35):
    n, t = N(sec), tt(N(sec))
    return band(RNG.normal(0, 1, n), 300, 6000) * np.exp(-t / 0.04) * 0.7 + knock(140, sec) * 0.6


def clash(sec=0.8):
    n, t = N(sec), tt(N(sec))
    return sum(np.sin(2 * math.pi * f * t) * np.exp(-t / d) for f, d in ((1870, 0.3), (2630, 0.22), (3410, 0.15), (4950, 0.1))) * 0.18 \
        + band(RNG.normal(0, 1, n), 2000, 9000) * np.exp(-t / 0.02) * 0.4


def coin(sec=0.9):
    n, t = N(sec), tt(N(sec))
    return sum(np.sin(2 * math.pi * f * t) * np.exp(-t / d) for f, d in ((2340, 0.4), (3790, 0.25), (5120, 0.15))) * 0.15


def thud(sec=0.6):
    n, t = N(sec), tt(N(sec))
    return (np.sin(2 * math.pi * 55 * t) * np.exp(-t / 0.15) + band(RNG.normal(0, 1, n), 60, 400) * np.exp(-t / 0.08) * 0.6) * 0.9


def fire(sec):
    n = N(sec)
    x = band(RNG.normal(0, 1, n), 200, 2500) * 0.12
    clicks = np.zeros(n)
    for i in RNG.integers(0, n, int(sec * 25)):
        L = min(n - i, N(0.01))
        clicks[i:i + L] += RNG.uniform(0.2, 0.8) * np.exp(-tt(L) / 0.002) * RNG.choice((-1, 1))
    return (x + band(clicks, 800, 8000) * 0.6) * np.minimum(1, tt(n) / 0.3) * np.minimum(1, (sec - tt(n)) / 0.4)


def hooves(sec, rate=6.0):
    n = N(sec)
    out = np.zeros(n)
    k = 0.0
    while k < sec - 0.2:
        for dt in (0, 0.07, 0.15):
            i = N(k + dt)
            s = knock(RNG.uniform(180, 240), 0.15) * RNG.uniform(0.5, 0.9)
            out[i:i + len(s)] += s[:n - i]
        k += 1 / rate * 3
    return out * 0.6


def marching(sec):
    n = N(sec)
    out = np.zeros(n)
    k = 0.0
    while k < sec - 0.3:
        s = thud(0.3) * 0.25 + band(RNG.normal(0, 1, N(0.3)), 300, 3000) * env(N(0.3), 0.002, 0.04) * 0.25
        i = N(k)
        out[i:i + len(s)] += s[:n - i]
        k += 0.42
    return out + 0.15 * clash(sec)[:n] * 0  # bez metalu: sam krok


def splash(sec=1.2):
    n = N(sec)
    return band(RNG.normal(0, 1, n), 300, 5000) * env(n, 0.02, 0.35) * 0.5


def sword(sec=0.4):
    return whoosh(sec, 1500, 8000) * 1.3


def _dzwon_kolka(r, g):
    """Jedno kółko kurtyny stuka o drążek: krótki, nieharmoniczny brzęk metalu (ok. 2–6 kHz, 15–35 ms)."""
    L = N(0.06)
    t = tt(L)
    f0 = r.uniform(1900, 2600)
    x = sum(a * np.sin(2 * math.pi * f0 * m * t + r.uniform(0, 6)) * np.exp(-t / d)
            for m, a, d in ((1.0, 1.0, 0.03), (1.62, 0.6, 0.02), (2.27, 0.4, 0.014), (3.1, 0.2, 0.01)))
    return x * np.minimum(1, t / 0.0008) * g


def _rozowy(r, n, lo, hi):
    """Szum z naturalnym spadkiem wysokich tonów (ok. −3 dB na oktawę) w paśmie lo–hi — jak szelest materiału."""
    X = np.fft.rfft(r.normal(0, 1, n))
    f = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / np.sqrt(np.maximum(f, lo)) * np.clip((f - lo * 0.6) / (lo * 0.4), 0, 1) * np.clip((hi * 1.4 - f) / (hi * 0.4), 0, 1)
    x = np.fft.irfft(X, n)
    return x / (np.abs(x).max() + 1e-9)


def kurtyna_nowa(zasuwa, sec=1.25):
    """Kurtyna teatru (reżyser 16.11: „dodaj wszędzie, gdzie jest kurtyna, dźwięk zaciągania i rozciągania kurtyny”):
    ciężki aksamit sunie po scenie (szelest materiału rośnie i opada z prędkością kurtyny, nieregularnie faluje na
    fałdach), kółka stukają o drążek tym gęściej, im szybciej kurtyna jedzie, a drążek turkocze. Zasuwanie
    (zasuwa=True) kończy się miękkim „fump” spotykających się połów i ostatnim brzękiem kółek; rozsuwanie zaczyna się
    szarpnięciem kółek. Czas ruchu jak w render.KURTYNA (0,8 s zasuwa, 0,85 s rozsuwa). Własne losowanie."""
    r = np.random.default_rng(311 if zasuwa else 312)
    n = N(sec)
    t = tt(n)
    ruch = 0.8 if zasuwa else 0.85
    v = np.sin(math.pi * np.clip(t / ruch, 0, 1)) ** 1.3  # prędkość kurtyny 0 → 1 → 0
    wezly = r.uniform(0.55, 1.0, int(sec * 18) + 2)  # fałdy aksamitu: nieregularne falowanie szelestu
    fald = np.interp(t, np.linspace(0, sec, len(wezly)), wezly)
    material = _rozowy(r, n, 120, 5500) * v ** 0.8 * fald * 0.75
    material += band(r.normal(0, 1, n), 3000, 8000) * v ** 2.2 * fald * 0.05  # szelest brzegu materiału
    turkot = band(r.normal(0, 1, n), 1400, 4200) * (np.sin(2 * math.pi * 34 * t) > 0.2) * v ** 1.2 * 0.10  # kółka toczą się
    out = material + turkot
    k = 0.02 if not zasuwa else 0.05
    while k < ruch:  # kółka: do ok. 30 stuknięć na sekundę przy pełnej prędkości
        vk = math.sin(math.pi * min(1.0, k / ruch)) ** 1.3
        if vk > 0.08:
            s_ = _dzwon_kolka(r, (0.10 + 0.16 * vk) * r.uniform(0.5, 1.0))
            i = N(k)
            out[i:i + len(s_)] += s_[:n - i]
        k += 1 / (8 + 30 * vk) * r.uniform(0.6, 1.4)
    if zasuwa:  # połowy spotykają się na środku: miękkie uderzenie ciężkiego materiału i ostatnie kółka
        i = N(ruch - 0.03)
        L = n - i
        tl = tt(L)
        fump = (np.sin(2 * math.pi * 80 * tl) * np.exp(-tl / 0.10) * 0.55
                + _rozowy(r, L, 70, 900) * np.exp(-tl / 0.08) * 0.5)
        out[i:] += fump
        for d in (0.0, 0.03, 0.065):
            s_ = _dzwon_kolka(r, 0.18)
            j = N(ruch - 0.06 + d)
            out[j:j + len(s_)] += s_[:n - j]
    else:  # szarpnięcie na starcie: kółka ruszają naraz
        for d in (0.0, 0.022, 0.045, 0.075):
            s_ = _dzwon_kolka(r, 0.2)
            j = N(d)
            out[j:j + len(s_)] += s_[:n - j]
    return out / (np.abs(out).max() + 1e-9) * 0.68


def klaps():
    """Drewniane klapki teatru (hyoshigi): dwa suche uderzenia przy tytule aktu."""
    a = knock(1150, 0.18) + knock(1600, 0.18) * 0.5
    out = np.zeros(N(0.5))
    for d in (0.0, 0.22):
        i = N(d)
        out[i:i + len(a)] += a[:len(out) - i]
    return out * 1.1


def buzz(sec=0.32):
    """Brzęczyk „źle”: czerwony X nad postacią."""
    n, t = N(sec), tt(N(sec))
    sq = np.sign(np.sin(2 * math.pi * 110 * t)) * 0.5 + np.sign(np.sin(2 * math.pi * 165 * t)) * 0.3
    return band(sq, 90, 2400) * env(n, 0.005, 0.25) * np.minimum(1, (sec - t) / 0.04) * 0.35


def rattle(sec=1.4):
    """Ostatnie tchnienie: niski, rzężący wydech."""
    n, t = N(sec), tt(N(sec))
    x = band(RNG.normal(0, 1, n), 90, 900) * (0.5 + 0.5 * np.sin(2 * math.pi * 22 * t) ** 2)
    return x * np.sin(np.linspace(0, math.pi, n)) ** 1.5 * np.exp(-t / 0.9) * 0.45


def shout(sec=0.6):
    """Okrzyk wojska przy uniesieniu włóczni: wiele gardeł naraz."""
    n, t = N(sec), tt(N(sec))
    x = sum(band(np.sign(np.sin(2 * math.pi * f * t + RNG.uniform(0, 6))), 250, 1600) for f in (118, 131, 147, 165))
    return x * env(n, 0.04, 0.3) * 0.12 + clash(sec)[:n] * 0.3


def kurtyna_zasuwa():
    return kurtyna_nowa(True)


def kurtyna_rozsuwa():
    return kurtyna_nowa(False)




# =====================================================================================================================
# INSTRUMENTY (synteza addytywna, wektorowo; nuty w pamięci podręcznej — te same wysokości wracają setki razy)
# =====================================================================================================================

def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def _q(x, s=0.05):
    return round(round(x / s) * s, 3)


@lru_cache(maxsize=8192)
def _piano(m, dur, vel, honky):
    f = mtof(m)
    L = N(dur + 0.35)
    t = tt(L)
    tau0 = float(np.clip(1.5 * (262 / f) ** 0.6, 0.25, 3.0))
    ph = np.random.default_rng(int(m) * 7 + 1).uniform(0, 6.28, 40)
    out = np.zeros(L)
    for k in range(1, 13):
        fk = k * f * math.sqrt(1 + 0.0004 * k * k)
        if fk > 9000:
            break
        a = (0.45 + 0.5 * vel) ** (k - 1) / k ** 1.1
        tau = tau0 / (1 + 0.35 * (k - 1))
        for j, c in enumerate((-honky, honky) if honky else (0.0,)):
            out += a * np.sin(2 * math.pi * fk * 2 ** (c / 1200) * t + ph[2 * k + j]) * np.exp(-t / tau) * (0.5 if honky else 1.0)
    nh = N(0.02)
    out[:nh] += band(np.random.default_rng(int(m)).normal(0, 1, nh), 800, 5000) * env(nh, 0.001, 0.004) * 0.25
    out *= np.minimum(1, t / 0.002) * np.clip(1 - (t - dur) / 0.25, 0, 1)
    return out * vel * 0.2


def piano(m, dur=0.4, vel=0.6, honky=0.0):
    return _piano(int(m), _q(dur), _q(vel), float(honky))


@lru_cache(maxsize=4096)
def _banjo(m, vel):
    f = mtof(m)
    L = N(0.9)
    t = tt(L)
    ph = np.random.default_rng(int(m) + 3).uniform(0, 6.28, 20)
    out = np.zeros(L)
    for k in range(1, 17):
        if k * f > 10000:
            break
        out += (1 / k ** 0.7) * (1 + 0.6 * math.sin(k * 1.3)) * np.sin(2 * math.pi * k * f * t + ph[k]) * np.exp(-t / (0.45 / (1 + 0.22 * k)))
    npick = N(0.012)
    out[:npick] += band(np.random.default_rng(int(m) + 9).normal(0, 1, npick), 2000, 7000) * 0.5
    return out * np.minimum(1, t / 0.001) * vel * 0.085


def banjo(m, vel=0.5):
    return _banjo(int(m), _q(vel))


@lru_cache(maxsize=4096)
def _bas(m, vel, dur):
    f = mtof(m)
    L = N(max(dur, 0.3) + 0.2)
    t = tt(L)
    out = sum(a * np.sin(2 * math.pi * k * f * t) * np.exp(-t / (0.6 / (1 + 0.5 * (k - 1)))) for k, a in ((1, 1.0), (2, 0.5), (3, 0.25), (4, 0.12)))
    out += np.sin(2 * math.pi * 2 * f * t) * np.exp(-t / 0.02) * 0.3
    out *= np.minimum(1, t / 0.006) * np.clip(1 - (t - dur) / 0.15, 0, 1)
    return out * vel * 0.3


def bas(m, vel=0.6, dur=0.5):
    return _bas(int(m), _q(vel), _q(dur))


def _dech(m, dur, vel, formanty, vib=14.0, bend=0.0, atak=0.07, szum=0.04, seed=0):
    """Instrument dęty (harmonijka, saksofon, puzon): fala z harmonicznych ważonych formantami, vibrato, podciągnięcie."""
    f0 = mtof(m)
    L = N(dur + 0.15)
    t = tt(L)
    cents = vib * np.sin(2 * math.pi * 5.2 * t) * np.clip((t - 0.25) / 0.3, 0, 1)
    if bend:
        cents += bend * np.clip(1 - t / 0.18, 0, 1)
    f = f0 * 2 ** (cents / 1200)
    ph = 2 * math.pi * np.cumsum(f) / SR
    out = np.zeros(L)
    for k in range(1, 18):
        if k * f0 > 9000:
            break
        w = sum(g * math.exp(-((k * f0 - fc) / bw) ** 2) for fc, bw, g in formanty) + 0.25 / k
        out += w * np.sin(k * ph)
    out /= np.abs(out).max() + 1e-9
    out += band(np.random.default_rng(seed + int(m)).normal(0, 1, L), 900, 4000) * szum
    e = np.minimum(1, t / atak) * np.clip(1 - (t - dur) / 0.12, 0, 1)
    return out * e * vel


@lru_cache(maxsize=2048)
def _harmonijka(m, dur, vel, bend):
    return _dech(m, dur, vel, ((1400, 900, 1.0), (2600, 700, 0.5)), bend=-100 if bend else 0, seed=11) * 0.16


def harmonijka(m, dur=1.0, vel=0.5, bend=True):
    return _harmonijka(int(m), _q(dur), _q(vel), bool(bend))


@lru_cache(maxsize=1024)
def _saks(m, dur, vel):
    return _dech(m, dur, vel, ((650, 300, 1.0), (1500, 500, 0.6), (2800, 600, 0.25)), vib=18, bend=-60, atak=0.04, szum=0.06, seed=21) * 0.17


def saks(m, dur=0.4, vel=0.6):
    return _saks(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=1024)
def _calliope(m, dur, vel):
    f = mtof(m)
    L = N(dur + 0.1)
    t = tt(L)
    out = sum(a * np.sin(2 * math.pi * k * f * t) for k, a in ((1, 1.0), (2, 0.55), (3, 0.3), (4, 0.12)))
    out *= 1 + 0.12 * np.sin(2 * math.pi * 6.5 * t)
    out += band(np.random.default_rng(int(m)).normal(0, 1, L), 1500, 6000) * 0.05
    return out * np.minimum(1, t / 0.02) * np.clip(1 - (t - dur) / 0.06, 0, 1) * vel * 0.12


def calliope(m, dur=0.4, vel=0.5):
    return _calliope(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=1024)
def _chip(m, dur, vel, duty):
    f = mtof(m)
    L = N(dur + 0.03)
    t = tt(L)
    x = np.where((t * f) % 1.0 < duty, 1.0, -1.0)
    return x * np.minimum(1, t / 0.003) * np.clip(1 - (t - dur) / 0.03, 0, 1) * np.exp(-t / 1.5) * vel * 0.08


def chip(m, dur=0.2, vel=0.5, duty=0.5):
    return _chip(int(m), _q(dur, 0.02), _q(vel), duty)


@lru_cache(maxsize=512)
def _blacha(m, dur, vel):
    """Trąbka fanfary: jasność rośnie przy ataku."""
    f = mtof(m)
    L = N(dur + 0.12)
    t = tt(L)
    vib = 1 + 0.004 * np.sin(2 * math.pi * 5.5 * t) * np.clip((t - 0.2) / 0.2, 0, 1)
    ph = 2 * math.pi * np.cumsum(f * vib) / SR
    out = sum((1 / k) * (1 - np.exp(-t / (0.012 * k))) * np.sin(k * ph) for k in range(1, 13) if k * f < 9000)
    return out * np.minimum(1, t / 0.015) * np.clip(1 - (t - dur) / 0.1, 0, 1) * vel * 0.14


def blacha(m, dur=0.3, vel=0.6):
    return _blacha(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=None)
def miotelka(vel=0.5):
    n = N(0.18)
    return band(np.random.default_rng(31).normal(0, 1, n), 2500, 9000) * env(n, 0.025, 0.07) * 0.12 * vel


@lru_cache(maxsize=None)
def werbel(vel=0.5):
    n, t = N(0.22), tt(N(0.22))
    return (band(np.random.default_rng(32).normal(0, 1, n), 1500, 7000) * np.exp(-t / 0.07) * 0.32
            + np.sin(2 * math.pi * 190 * t) * np.exp(-t / 0.04) * 0.2) * vel


@lru_cache(maxsize=None)
def stopa(vel=0.5):
    return drum(0.4, 52) * 0.5 * vel


@lru_cache(maxsize=None)
def obrecz(vel=0.5):
    return knock(1700, 0.06) * 0.6 * vel


@lru_cache(maxsize=None)
def tyk(vel=0.5, f=2600):
    return knock(f, 0.05) * 0.3 * vel


# =====================================================================================================================
# INSTRUMENTY BUFFETTA (reżyser 11.12.2026: „I mają być super zrobione oryginalnie”). Własne brzmienie tego filmu zamiast
# fortepianu stride, banjo i harmonijki z „Bonnie and Clyde”: ukulele (Buffett gra na nim od 1949), fortepian z filcem
# (dom), celesta i dzwonki (dzieciństwo), wibrafon i kontrabas (lata 50.–60.), Rhodes (lata 70.–80.), smyczki (dziś),
# klarnet, perkusja z tickera giełdowego i krosien. Tylko numpy: struny z modelu Karplusa–Stronga, Rhodes z FM.
# =====================================================================================================================

def _eq(x, punkty, zapas=4096):
    """Korektor przez FFT: punkty (Hz, dB), pomiędzy nimi liniowo w skali log częstotliwości. Zapas zer chroni przed
    zawinięciem ogona na początek dźwięku."""
    n = len(x)
    xp = np.concatenate([x, np.zeros(zapas)])
    f = np.fft.rfftfreq(len(xp), 1 / SR)
    hz = np.log2(np.array([p[0] for p in punkty], float))
    db = np.array([p[1] for p in punkty], float)
    g = 10 ** (np.interp(np.log2(np.maximum(f, 1.0)), hz, db) / 20)
    return np.fft.irfft(np.fft.rfft(xp) * g, len(xp))[:n]


def _struna(f, dur, tau, jasnosc, poz, seed):
    """Struna szarpana (Karplus–Strong): pętla opóźnienia o okres i uśrednianie dwóch próbek (wyższe składowe gasną
    szybciej, jak w prawdziwej strunie). Okres całkowity, a dokładna wysokość przez przepróbkowanie. tau — czas gaśnięcia
    podstawy, jasnosc — ile razy wygładzić pobudzenie (0 jasno, 4 ciemno), poz — miejsce szarpnięcia (0–0,5)."""
    P = max(2, int(SR / f))
    f_wew = SR / (P + 0.5)  # uśrednianie dwóch próbek opóźnia pętlę o pół próbki
    k = f / f_wew
    n_out = N(dur)
    nb = int(n_out * k) // P + 3
    r = np.random.default_rng(seed)
    exc = r.uniform(-1, 1, P)
    for _ in range(jasnosc):
        exc = 0.5 * (exc + np.roll(exc, 1))
    exc = exc - np.roll(exc, max(1, int(round(poz * P))))
    exc -= exc.mean()
    g = math.exp(-1.0 / (tau * f_wew))
    y = np.zeros(nb * P + 1)  # y[j + 1] = próbka j (y[0] — próbka −1)
    y[1:P + 1] = exc
    for b in range(1, nb):
        prev = y[(b - 1) * P:b * P + 1]
        y[b * P + 1:(b + 1) * P + 1] = g * 0.5 * (prev[1:] + prev[:-1])
    out = np.interp(np.arange(n_out) * k, np.arange(nb * P), y[1:])
    return out / (np.abs(out).max() + 1e-9)


UKULELE_STRUNY = (67, 60, 64, 69)  # strój re-entrant G4 C4 E4 A4 (struna G wyżej niż C)


@lru_cache(maxsize=4096)
def _ukulele(m, dur, vel):
    f = mtof(m)
    x = _struna(f, dur + 0.3, 0.75 * (392 / f) ** 0.35, 2 if vel < 0.45 else 1, 0.21, int(m) * 13 + 5)
    x = _eq(x, ((60, -24), (150, -6), (240, 3), (420, 0), (1000, 2.5), (2600, 0), (6000, -7), (14000, -24)))  # pudło
    t = tt(len(x))
    nail = N(0.004)
    x[:nail] += band(np.random.default_rng(int(m)).normal(0, 1, nail), 2500, 8000) * 0.12
    x *= np.minimum(1, t / 0.0015) * np.clip(1 - (t - dur) / 0.12, 0, 1)  # dłoń tłumi strunę po nucie
    return x * vel * 0.2


def ukulele(m, dur=0.5, vel=0.5):
    return _ukulele(int(m), _q(dur), _q(vel))


def chwyt(kr, q):
    """Chwyt na ukulele: każda struna gra najbliższy dźwięk akordu nie niżej od pustej struny (do 7. progu)."""
    pc = {(kr + i) % 12 for i in Q_[q]}
    return [next(s + p for p in range(8) if (s + p) % 12 in pc) for s in UKULELE_STRUNY]


def brzdek_uk(P, at, kr, q, dur, vel=0.5, gora=False):
    """Uderzenie w struny: w dół od struny G do A (12 ms między strunami), w górę lżej i tylko trzy wysokie struny."""
    nuty = chwyt(kr, q)
    kol = (nuty[3], nuty[2], nuty[1]) if gora else tuple(nuty)
    for j, m in enumerate(kol):
        P(at + 0.012 * j, ukulele(m, dur, vel * (0.62 if gora else 1.0) * (1 - 0.06 * j)))


@lru_cache(maxsize=2048)
def _filc(m, dur, vel):
    """Fortepian z filcem między młotkiem a struną: miękki atak, mało wyższych składowych, dwie struny lekko rozstrojone."""
    f = mtof(m)
    L = N(dur + 1.4)
    t = tt(L)
    ph = np.random.default_rng(int(m) * 5 + 2).uniform(0, 6.28, 24)
    tau0 = float(np.clip(2.6 * (262 / f) ** 0.5, 0.7, 5.0))
    out = np.zeros(L)
    for k in range(1, 10):
        fk = k * f * math.sqrt(1 + 0.0003 * k * k)
        if fk > 5000:
            break
        a = (0.42 + 0.3 * vel) ** (k - 1) / k ** 1.4
        tau = tau0 / (1 + 0.55 * (k - 1))
        for j, c in enumerate((-0.7, 0.7)):
            out += a * 0.5 * np.sin(2 * math.pi * fk * 2 ** (c / 1200) * t + ph[k + 12 * j]) * np.exp(-t / tau)
    nh = N(0.06)
    out[:nh] += band(np.random.default_rng(int(m) + 77).normal(0, 1, nh), 70, 500) * env(nh, 0.002, 0.012) * 0.05
    out *= np.minimum(1, t / 0.006) * np.clip(1 - (t - dur) / 0.4, 0, 1)
    return out * vel * 0.3


def filc(m, dur=0.6, vel=0.5):
    return _filc(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=1024)
def _celesta(m, dur, vel):
    """Celesta: młoteczek w metalową płytkę nad drewnianym rezonatorem — czysta podstawa, krótki metaliczny błysk."""
    f = mtof(m)
    L = N(max(dur, 0.2) + 1.2)
    t = tt(L)
    x = (np.sin(2 * math.pi * f * t) * np.exp(-t / 1.1) + 0.28 * np.sin(2 * math.pi * 2 * f * t + 0.4) * np.exp(-t / 0.35)
         + (0.12 * np.sin(2 * math.pi * 4.03 * f * t + 1.0) * np.exp(-t / 0.09) if 4.03 * f < 12000 else 0))
    nh = N(0.006)
    x[:nh] += band(np.random.default_rng(int(m) + 4).normal(0, 1, nh), 3000, 9000) * 0.08
    x *= np.minimum(1, t / 0.0008) * np.clip(1 - (t - dur - 0.5) / 0.4, 0, 1)
    return x * vel * 0.2


def celesta(m, dur=0.4, vel=0.5):
    return _celesta(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=512)
def _dzwonki(m, vel):
    """Dzwonki (glockenspiel): sztabka stalowa, składowe nieharmoniczne 1 : 2,76 : 5,40."""
    f = mtof(m)
    L = N(1.6)
    t = tt(L)
    x = np.sin(2 * math.pi * f * t) * np.exp(-t / 1.2)
    for r_, a, d in ((2.76, 0.32, 0.3), (5.40, 0.14, 0.09)):
        if r_ * f < 15000:
            x += a * np.sin(2 * math.pi * r_ * f * t + r_) * np.exp(-t / d)
    return x * np.minimum(1, t / 0.0005) * np.clip((1.6 - t) / 0.3, 0, 1) * vel * 0.16


def dzwonki(m, vel=0.5):
    return _dzwonki(int(m), _q(vel))


@lru_cache(maxsize=1024)
def _wibrafon(m, dur, vel):
    """Wibrafon: sztabki strojone na 1 : 4 : 10, miękka pałka, tremolo z wirujących tarcz (5,3 Hz), pedał puszczony po nucie."""
    f = mtof(m)
    L = N(dur + 1.8)
    t = tt(L)
    x = (np.sin(2 * math.pi * f * t) * np.exp(-t / 3.0) + 0.2 * np.sin(2 * math.pi * 4 * f * t + 0.5) * np.exp(-t / 0.45)
         + (0.06 * np.sin(2 * math.pi * 10 * f * t + 1.1) * np.exp(-t / 0.08) if 10 * f < 15000 else 0))
    nh = N(0.008)
    x[:nh] += band(np.random.default_rng(int(m) + 6).normal(0, 1, nh), 800, 4000) * 0.05
    trem = 1 - 0.3 * (0.5 + 0.5 * np.sin(2 * math.pi * 5.3 * t))
    x *= trem * np.minimum(1, t / 0.0015) * np.clip(1 - (t - dur - 0.35) / 0.5, 0, 1)
    return x * vel * 0.2


def wibrafon(m, dur=0.6, vel=0.5):
    return _wibrafon(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=2048)
def _rhodes(m, dur, vel):
    """Fortepian elektryczny (Rhodes) z FM: para 1 : 1 daje ciepły ton, którego jasność gaśnie, para 1 : 14 — „dzwonek”
    stroika przy ataku. Mocniejsze uderzenie = jaśniej i z lekkim zgrzytem."""
    f = mtof(m)
    L = N(dur + 0.9)
    t = tt(L)
    i1 = (0.6 + 2.2 * vel) * np.exp(-t / 0.4) + 0.35
    x = np.sin(2 * math.pi * f * t + i1 * np.sin(2 * math.pi * f * t))
    if 14 * f < 9000:
        i2 = (0.8 + 1.6 * vel) * np.exp(-t / 0.025)
        x += 0.45 * np.sin(2 * math.pi * f * t + i2 * np.sin(2 * math.pi * 14 * f * t)) * np.exp(-t / 0.25)
    tau = float(np.clip(3.2 * (220 / f) ** 0.5, 0.9, 5.0))
    x *= np.exp(-t / tau) * (1 - 0.08 * (0.5 + 0.5 * np.sin(2 * math.pi * 4.6 * t)))
    x *= np.minimum(1, t / 0.002) * np.clip(1 - (t - dur) / 0.22, 0, 1)
    return x * vel * 0.17


def rhodes(m, dur=0.5, vel=0.5):
    return _rhodes(int(m), _q(dur), _q(vel))


KLARNET_HARM = {1: 1.0, 2: 0.06, 3: 0.62, 4: 0.05, 5: 0.36, 6: 0.04, 7: 0.2, 8: 0.03, 9: 0.11, 10: 0.02, 11: 0.06, 13: 0.03}


@lru_cache(maxsize=1024)
def _klarnet(m, dur, vel):
    """Klarnet: walcowa rura — przewaga nieparzystych harmonicznych, oddech, łagodne vibrato po wejściu."""
    f0 = mtof(m)
    L = N(dur + 0.15)
    t = tt(L)
    vib = 1 + 0.0028 * np.sin(2 * math.pi * 5.1 * t) * np.clip((t - 0.3) / 0.4, 0, 1)
    ph = 2 * math.pi * np.cumsum(f0 * vib) / SR
    x = np.zeros(L)
    for k, a in KLARNET_HARM.items():
        if k * f0 > 9000:
            break
        x += a * (0.55 + 0.45 * vel) ** (k - 1) * np.sin(k * ph)
    x /= np.abs(x).max() + 1e-9
    x += band(np.random.default_rng(int(m) + 8).normal(0, 1, L), 1200, 5000) * 0.025
    x *= np.clip(t / 0.05, 0, 1) ** 1.5 * np.clip(1 - (t - dur) / 0.09, 0, 1)
    return x * vel * 0.15


def klarnet(m, dur=0.5, vel=0.5):
    return _klarnet(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=1024)
def _smyczki(m, dur, vel, atak):
    """Sekcja smyczków: trzy głosy lekko rozstrojone, każdy z własnym vibrato; piła pasmowo ograniczona, pudło
    (korektor) i szum smyczka; narasta przez `atak` s, gaśnie 0,5 s po nucie."""
    f0 = mtof(m)
    L = N(dur + 0.6)
    t = tt(L)
    out = np.zeros(L)
    for j, det in enumerate((-6.0, 0.0, 5.0)):
        r = np.random.default_rng(int(m) * 3 + j)
        cents = det + 8 * np.sin(2 * math.pi * (5.0 + 0.35 * j) * t + r.uniform(0, 6.28)) * np.clip((t - 0.15) / 0.4, 0, 1)
        ph = 2 * math.pi * np.cumsum(f0 * 2 ** (cents / 1200)) / SR
        for k in range(1, 28):
            if k * f0 > 7500:
                break
            out += (1 / k ** 1.1) * np.sin(k * ph + r.uniform(0, 6.28))
    out /= np.abs(out).max() + 1e-9
    out = _eq(out, ((90, -14), (200, 0), (450, 2), (1200, 0), (2800, -2), (5000, -7), (9000, -20)))
    out += band(np.random.default_rng(int(m) + 9).normal(0, 1, L), 2500, 7000) * 0.012
    e = np.clip(t / max(atak, 0.02), 0, 1) ** 1.6 * np.clip(1 - (t - dur) / 0.5, 0, 1)
    return out * e * vel * 0.12


def smyczki(m, dur=1.0, vel=0.5, atak=0.3):
    return _smyczki(int(m), _q(dur, 0.25), _q(vel), _q(atak))


@lru_cache(maxsize=2048)
def _kontrabas(m, dur, vel):
    """Kontrabas pizzicato (Karplus–Strong): ciemne pobudzenie, długie gaśnięcie, pudło podbija dół."""
    f = mtof(m)
    x = _struna(f, dur + 0.25, 1.1, 3, 0.27, int(m) * 7 + 1)
    x = _eq(x, ((30, -12), (60, 2), (120, 3), (300, 0), (900, -4), (2500, -12), (6000, -30)))
    t = tt(len(x))
    x *= np.minimum(1, t / 0.003) * np.clip(1 - (t - dur) / 0.12, 0, 1)
    return x * vel * 0.32


def kontrabas(m, dur=0.5, vel=0.5):
    return _kontrabas(int(m), _q(dur), _q(vel))


@lru_cache(maxsize=1024)
def _pizz(m, vel):
    """Skrzypce pizzicato: krótka, jasna struna."""
    f = mtof(m)
    x = _struna(f, 0.6, 0.22, 1, 0.3, int(m) * 11 + 3)
    x = _eq(x, ((150, -18), (300, 0), (800, 2), (3000, 0), (8000, -12)))
    t = tt(len(x))
    return x * np.minimum(1, t / 0.002) * np.clip((0.6 - t) / 0.15, 0, 1) * vel * 0.2


def pizz(m, vel=0.5):
    return _pizz(int(m), _q(vel))


@lru_cache(maxsize=None)
def ride(vel=0.5):
    """Talerz ride: „ping” sztabki i szum blachy."""
    n, t = N(1.2), tt(N(1.2))
    r = np.random.default_rng(41)
    ping = sum(a * np.sin(2 * math.pi * f * t + r.uniform(0, 6.28)) * np.exp(-t / d)
               for f, a, d in ((2930, 0.5, 0.5), (4170, 0.3, 0.35), (5480, 0.22, 0.25), (6810, 0.15, 0.2)))
    szum = _eq(r.normal(0, 1, n), ((3000, -30), (5000, -6), (8000, 0), (12000, -3), (17000, -20))) * np.exp(-t / 0.7)
    return (ping * 0.05 + szum * 0.02) * np.minimum(1, t / 0.0005) * np.clip((1.2 - t) / 0.2, 0, 1) * vel


@lru_cache(maxsize=None)
def hihat(vel=0.5, otwarty=False):
    d = 0.22 if otwarty else 0.035
    n, t = N(d * 5), tt(N(d * 5))
    x = _eq(np.random.default_rng(42).normal(0, 1, n), ((4000, -30), (7000, -4), (10000, 0), (15000, -4), (19000, -24)))
    return x * np.exp(-t / d) * np.minimum(1, t / 0.0005) * 0.06 * vel


@lru_cache(maxsize=None)
def shaker(vel=0.5):
    n, t = N(0.12), tt(N(0.12))
    x = band(np.random.default_rng(43).normal(0, 1, n), 3000, 10000)
    return x * np.clip(t / 0.012, 0, 1) * np.exp(-t / 0.035) * 0.05 * vel


@lru_cache(maxsize=None)
def tik_ticker(vel=0.5):
    """Ticker giełdowy: kółko z czcionką uderza w taśmę — ostry trzask i cienki dźwięk metalu."""
    n, t = N(0.09), tt(N(0.09))
    r = np.random.default_rng(44)
    x = band(r.normal(0, 1, n), 2000, 9000) * np.exp(-t / 0.0025) * 0.5
    x += np.sin(2 * math.pi * 3150 * t) * np.exp(-t / 0.006) * 0.35 + np.sin(2 * math.pi * 4720 * t) * np.exp(-t / 0.018) * 0.08
    return x * 0.22 * vel


@lru_cache(maxsize=None)
def stuk_krosna(vel=0.5):
    """Krosno: płocha bije wątek — drewniany stuk z niskim uderzeniem ramy."""
    n, t = N(0.25), tt(N(0.25))
    r = np.random.default_rng(45)
    x = np.sin(2 * math.pi * 740 * t) * np.exp(-t / 0.018) * 0.5 + np.sin(2 * math.pi * 1130 * t) * np.exp(-t / 0.01) * 0.3
    x += np.sin(2 * math.pi * 92 * t) * np.exp(-t / 0.05) * 0.5 + band(r.normal(0, 1, n), 600, 4000) * np.exp(-t / 0.006) * 0.4
    return x * 0.3 * vel


@lru_cache(maxsize=None)
def czolenko(vel=0.5):
    """Czółenko przelatuje przez osnowę: krótki szelest."""
    n, t = N(0.16), tt(N(0.16))
    x = band(np.random.default_rng(46).normal(0, 1, n), 1500, 6000) * np.sin(np.pi * t / 0.16) ** 2
    return x * 0.04 * vel

# =====================================================================================================================
# MUZYKA: tematy (style) na siatce taktów; CUES mówią, który temat gra od którego ujęcia
# =====================================================================================================================

Q_ = {"M": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "o7": (0, 3, 6, 9), "m7": (0, 3, 7, 10)}


def akord(root, q, lo, hi):
    """Dźwięki akordu w przedziale [lo, hi) (wszystkie oktawy)."""
    pc = {(root + i) % 12 for i in Q_[q]}
    return [m for m in range(lo, hi) if m % 12 in pc]


class Pasmo:
    """Bufor tematu: nuty wstawiane w czasie bezwzględnym (sekundy od początku tematu). mapa — funkcja „czas muzyczny →
    czas filmu”: temat przyspiesza i zwalnia bez zmiany wysokości nut (nuta trwa tyle samo, zmienia się odstęp między nutami)."""

    def __init__(self, sec, mapa=None):
        self.x = np.zeros(N(sec + 3.0))
        self.mapa = mapa

    def __call__(self, at, s, g=1.0):
        if at < 0:
            return
        if self.mapa is not None:
            at = self.mapa(at)
        i = N(at)
        n = len(self.x)
        if i >= n:
            return
        self.x[i:i + len(s)] += s[:n - i] * g


def _melodia(r, chord, lo, hi, last):
    pool = akord(*chord, lo, hi)
    if not pool:
        return last
    near = sorted(pool, key=lambda m: abs(m - last))[:4]
    return int(r.choice(near))


# =====================================================================================================================
# MUZYKA BUFFETTA: własne tematy (reżyser 11.12.2026: „I mają być super zrobione oryginalnie”). Film niosą dwa motywy:
#  • „Kula” — temat Warrena. Zaczyna się od dwóch nut i w każdym takcie dokłada jedną (sol–do, sol–la–do, sol–la–si–do,
#    sol–la–si–do–mi), jak procent składany i jak śnieżka z jego powiedzenia, którym kończy się film. Gra go instrument
#    epoki: celesta chłopca (akt I), ukulele i wibrafon lat 50. (od Columbii; Buffett gra na ukulele od 1949), Rhodes
#    lat 70.–80. (akt III), ukulele i smyczki dziś (prolog i akt IV). Pętle filmu wracają tym samym brzmieniem:
#    cola 1936 = cola 1988, gazeciarz = Washington Post.
#  • „Dom” — fortepian z filcem, zawsze te same nuty, ta sama tonacja (F) i to samo tempo (bez tempa z montażu): dom się
#    nie zmienia, zmienia się tylko to, co gra wokół niego (sam w 2008, wibrafon w 1958, smyczki przy „najbogatszym”,
#    a na końcu śnieżka dotacza się pod dom i celesta gra pod nim zarodek „Kuli”).
# Oprócz nich: „Krosna” (młyn i prezes Stanton, 6/8, stuk krosien i czółenko; w 1985 krosna zwalniają do zatrzymania),
# „Giełda” (ticker zamiast talerzy), „Napięcie” (pizzicato wspina się o półton, zegar, burdon smyczków), „Mentor”
# (Graham i każda lekcja: chorał wibrafonu, nauczyciel gra pierwsze dwa takty „Kuli”), „Duet” (Munger: klarnet pyta,
# ukulele odpowiada, potem grają tercjami; przy pustym krześle klarnet gra sam), „Cukierki” (See's: walczyk celesty),
# „Żal” (smyczki; przy śmierci ukulele gra dwie pierwsze nuty „Kuli”) i „Śnieżka” (koniec: „Kula” co takt dokłada głos).
# =====================================================================================================================

Q_.update({"maj7": (0, 4, 7, 11), "7sus": (0, 5, 7, 10)})

_SOLO = None  # kontrola miksu: "mel" — sama melodia, "akomp" — akompaniament z perkusją, None — wszystko


def _glos(P, grupa):
    """Głos tematu (melodia, akompaniament, perkusja) — do kontroli proporcji miksu (_SOLO)."""
    if _SOLO is None or _SOLO == grupa or (_SOLO == "akomp" and grupa == "perk"):
        return P
    return lambda *a, **k: None


def _bas_nuta(kr):
    """Podstawa akordu w rejestrze kontrabasu (A1–G#2)."""
    return 33 + (kr - 9) % 12


def _melodia_takt(P, tb, b, takt, ton, graj, swing=0.0):
    """Takt melodii: (pozycja w ćwierćnutach, półtony od toniki, długość w ćwierćnutach); swing przesuwa ósemki na słabej części."""
    for pos, st, L in takt:
        p = pos + (swing if swing and abs(pos % 1 - 0.5) < 1e-6 else 0.0)
        graj(P, tb + p * b, ton + st, L * b)


# „Kula” (temat Warrena): takty 1–4 rosną o nutę, takty 5–8 odpowiadają i wracają do toniki
KULA = [
    [(0, 7, 1), (1, 12, 3)],
    [(0, 7, 1), (1, 9, 1), (2, 12, 2)],
    [(0, 7, .5), (.5, 9, .5), (1, 11, 1), (2, 12, 2)],
    [(0, 7, .5), (.5, 9, .5), (1, 11, .5), (1.5, 12, .5), (2, 16, 2)],
    [(0, 14, 1.5), (1.5, 12, .5), (2, 9, 1), (3, 7, 1)],
    [(0, 5, 1), (1, 9, 1), (2, 7, 2)],
    [(0, 4, .5), (.5, 5, .5), (1, 7, 1), (2, 9, .5), (2.5, 11, .5), (3, 14, 1)],
    [(0, 12, 3)],
]
KULA_AKORDY = [(0, "M"), (5, "maj7"), (9, "m7"), (0, "M"), (2, "m7"), (5, "M"), (7, "7"), (0, "M")]


def _gra(instr, vel, okt=0, **kw):
    """Graj nutę melodii instrumentem: funkcja (P, chwila, wysokość, długość)."""
    if instr is dzwonki:
        return lambda P, at, m, d: P(at, dzwonki(m + okt, vel))
    if instr is smyczki:
        return lambda P, at, m, d: P(at, smyczki(m + okt, d * 0.97, vel, kw.get("atak", 0.07)))
    return lambda P, at, m, d: P(at, instr(m + okt, d * 0.95, vel))


def _kula_glosy(era, pas, key):
    """Instrumenty melodii „Kuli” w danej epoce; od drugiego przejścia tematu dochodzi drugi głos. Oktawa tak, żeby
    najwyższa nuta tematu (mi, +16) mieściła się w skali instrumentu."""
    if era == 0:
        return [_gra(ukulele, 0.7)]
    if era == 1:
        return [_gra(celesta, 0.42, 12)] + ([_gra(dzwonki, 0.3, 24 if key <= 64 else 12)] if pas >= 1 else [])
    if era == 2:
        return [_gra(wibrafon, 0.48)] if pas % 2 == 0 else [_gra(ukulele, 0.6), _gra(wibrafon, 0.3)]
    if era == 3:
        return [_gra(rhodes, 0.95)] + ([_gra(klarnet, 0.42)] if pas >= 1 else [])
    if pas == 0:  # ukulele prowadzi, cichy unison smyczków podtrzymuje długie nuty (ukulele szybko gaśnie)
        return [_gra(ukulele, 1.25), _gra(smyczki, 0.32, 0, atak=0.12)]
    return [_gra(smyczki, 0.46, 12 if key <= 62 else 0), _gra(ukulele, 0.6)]


def _akomp(P, tb, b, era, kr, q, nast, ruch, swing=0.0):
    """Akompaniament „Kuli” w brzmieniu epoki (jeden takt 4/4)."""
    PA, PP = _glos(P, "akomp"), _glos(P, "perk")
    bn = _bas_nuta(kr)
    if era == 0:
        brzdek_uk(PA, tb, kr, q, 1.8 * b, 0.26)
        brzdek_uk(PA, tb + 2 * b, kr, q, 1.8 * b, 0.2)
    elif era == 1:  # dzieciństwo: kontrabas na raz i trzy, pizzicato skrzypiec na słabe części, grzechotka
        PA(tb, kontrabas(bn, 1.5 * b, 0.85))
        PA(tb + 2 * b, kontrabas(bn + 7, 1.5 * b, 0.7))
        for beat in (1, 3):
            for m in akord(kr, q, 60, 72)[:3]:
                PA(tb + beat * b, pizz(m, 0.48))
        if ruch >= 1:
            for e in range(8):
                PP(tb + e * 0.5 * b, shaker(0.62 if e % 2 else 0.38))
    elif era == 2:  # lata 50.: ukulele, kontrabas krokiem, talerz ride i miotełki na swingu
        wzor = ((0, 0), (1, 0), (1.5, 1), (2.5, 1), (3, 0), (3.5, 1)) if ruch >= 1 else ((0, 0), (2, 0))
        for pos, gora in wzor:
            p = pos + (swing if pos % 1 else 0.0)
            brzdek_uk(PA, tb + p * b, kr, q, (0.45 if ruch >= 1 else 1.8) * b, 0.42 if ruch >= 1 else 0.55, bool(gora))
        if ruch >= 1:
            nb = _bas_nuta(nast)
            krok = [bn, bn + Q_[q][1], bn + 7, nb - 1 if nb > 33 else nb + 1]
            for i, m in enumerate(krok):
                PA(tb + i * b, kontrabas(m, 0.9 * b, 0.6))
            for pos in (0, 1, 1.5 + swing, 2, 3, 3.5 + swing):
                PP(tb + pos * b, ride(0.5 if pos in (1, 3) else 0.38))
            for beat in (1, 3):
                PP(tb + beat * b, hihat(0.45))
                PP(tb + beat * b, miotelka(0.4))
        else:
            PA(tb, kontrabas(bn, 1.8 * b, 0.7))
            PA(tb + 2 * b, kontrabas(bn + 7, 1.8 * b, 0.55))
            for beat in range(4):
                PP(tb + beat * b, miotelka(0.4))
    elif era == 3:  # lata 70.–80.: Rhodes synkopami, bas ósemkami, perkusja prosto
        voic = akord(kr, q, 52, 66)[:4]
        for pos, L, v in ((0, 1.4, 0.15), (1.5, 0.45, 0.1), (2.5, 1.3, 0.13)):
            for m in voic:
                PA(tb + pos * b, rhodes(m, L * b, v))
        if ruch >= 1:
            for pos, m, L in ((0, bn, .9), (1.5, bn, .45), (2, bn + 7, .9), (3, bn + 12, .45), (3.5, bn + 7, .45)):
                PA(tb + pos * b, kontrabas(m, L * b, 0.42))
            PP(tb, stopa(0.26))
            PP(tb + 2.5 * b, stopa(0.19))
            for beat in (1, 3):
                PP(tb + beat * b, werbel(0.2))
            for e in range(8):
                PP(tb + e * 0.5 * b, hihat(0.38 if e % 2 == 0 else 0.24))
        else:
            PA(tb, kontrabas(bn, 1.8 * b, 0.5))
            PA(tb + 2 * b, kontrabas(bn + 7, 1.8 * b, 0.4))
            for beat in range(4):
                PP(tb + beat * b, hihat(0.28))
    else:  # dziś: smyczki, ukulele, kontrabas; przy ruchu stopa i grzechotka
        for m in akord(kr, q, 48, 64)[:3]:  # pod melodią, nie w jej rejestrze
            PA(tb, smyczki(m, 4 * b, 0.12, 0.5 * b))
        PA(tb, kontrabas(bn, 1.8 * b, 0.42))
        PA(tb + 2 * b, kontrabas(bn + 7, 1.8 * b, 0.34))
        brzdek_uk(PA, tb, kr, q, 0.9 * b, 0.14)
        brzdek_uk(PA, tb + 2 * b, kr, q, 0.9 * b, 0.11)
        if ruch >= 1:
            brzdek_uk(PA, tb + 1.5 * b, kr, q, 0.4 * b, 0.11, True)
            brzdek_uk(PA, tb + 3.5 * b, kr, q, 0.4 * b, 0.11, True)
            PP(tb, stopa(0.15))
            PP(tb + 2 * b, stopa(0.11))
            for e in range(8):
                PP(tb + e * 0.5 * b, shaker(0.38 if e % 2 else 0.22))


def _fanfara(P, key, b):
    """Fanfara z zarodka „Kuli” (GEICO 1996): sol–do, sol–la–do, sol–la–si–do–mi na blasze, z werblem."""
    PM, PP = _glos(P, "mel"), _glos(P, "perk")
    for pos, st, L in ((0, 7, .4), (.5, 12, .4), (1, 7, .22), (1.25, 9, .22), (1.5, 12, .4), (2, 7, .2), (2.25, 9, .2),
                       (2.5, 11, .2), (2.75, 12, .2), (3, 16, 1.6)):
        PM(pos * b, blacha(key + st, L * b, 0.68))
    for st in (7, 12):
        PM(3 * b, blacha(key + st, 1.6 * b, 0.48))
    for j in range(8):
        PP(2 * b + j * b / 8, werbel(0.18 + 0.03 * j))
    PP(3 * b, stopa(0.9))
    return 5 * b


def s_kula(P, sec, r, o):
    """„Kula” w brzmieniu epoki (era 0 — samo ukulele, 1 — dzieciństwo, 2 — lata 50., 3 — lata 70.–80., 4 — dziś).
    Opcje: bpm, key (tonika), ruch (0 spokojnie, 1, 2 żwawo), od (od którego taktu tematu), fanfara, ticker (taśma giełdy
    szesnastkami), krosna (stuk krosien pod tematem: Warren przejmuje młyn), dzwonki (flipper), przekazanie (w połowie
    melodię przejmują smyczki)."""
    era, bpm, key, ruch = o.get("era", 4), o.get("bpm", 120), o.get("key", 60), o.get("ruch", 1)
    b = 60.0 / bpm
    sw = 0.12 if era == 2 else 0.0
    PM, PP = _glos(P, "mel"), _glos(P, "perk")
    t0 = _fanfara(P, key, b) if o.get("fanfara") else 0.0
    k = 0
    while t0 + k * 4 * b < sec:
        tb = t0 + k * 4 * b
        bar = o.get("od", 0) + k
        idx, pas = bar % 8, bar // 8
        if o.get("przekazanie"):
            pas = 0 if tb < sec / 2 else 1
        root, q = KULA_AKORDY[idx]
        kr = (key + root) % 12
        _akomp(P, tb, b, era, kr, q, (key + KULA_AKORDY[(idx + 1) % 8][0]) % 12, ruch, sw)
        for graj in _kula_glosy(era, pas, key):
            _melodia_takt(PM, tb, b, KULA[idx], key, graj, sw)
        if o.get("ticker"):
            for s16 in range(16):
                PP(tb + s16 * b / 4, tik_ticker((0.5, 0.2, 0.32, 0.2)[s16 % 4]))
        if o.get("krosna"):
            PP(tb, stuk_krosna(0.55))
            PP(tb + 2 * b, stuk_krosna(0.4))
            PP(tb + b, czolenko(0.6))
            PP(tb + 3 * b, czolenko(0.6))
        if o.get("dzwonki"):
            for pos in r.choice([0.5, 1.5, 2.5, 3.5], 2, replace=False):
                PP(tb + float(pos) * b, dzwonki(int(r.choice(akord(kr, q, 84, 97))), 0.32))
        k += 1


def s_sniezka(P, sec, r, o):
    """Koniec (kula, zbocze): chłopiec toczy śnieżkę. „Kula” zaczyna się samą celestą i co takt dokłada głos —
    pizzicato, ukulele, kontrabas, smyczki — jak śnieżka, która rośnie, tocząc się ze zbocza."""
    b, key = 60.0 / o.get("bpm", 92), o.get("key", 60)
    PM, PA, PP = _glos(P, "mel"), _glos(P, "akomp"), _glos(P, "perk")
    k = 0
    while k * 4 * b < sec:
        tb = k * 4 * b
        idx = k % 8
        root, q = KULA_AKORDY[idx]
        kr = (key + root) % 12
        bn = _bas_nuta(kr)
        glosy = [_gra(celesta, 0.55, 12)] if k < 3 else ([_gra(ukulele, 0.6), _gra(celesta, 0.3, 12)] if k < 5
                                                          else [_gra(smyczki, 0.5, 12), _gra(ukulele, 0.4)])
        for graj in glosy:
            _melodia_takt(PM, tb, b, KULA[idx], key, graj)
        if k >= 1:
            for beat in (1, 3):
                for m in akord(kr, q, 60, 72)[:3]:
                    PA(tb + beat * b, pizz(m, 0.28))
        if k >= 2:
            brzdek_uk(PA, tb, kr, q, 1.8 * b, 0.34)
            brzdek_uk(PA, tb + 2 * b, kr, q, 1.8 * b, 0.28)
        if k >= 3:
            PA(tb, kontrabas(bn, 1.8 * b, 0.5))
            PA(tb + 2 * b, kontrabas(bn + 7, 1.8 * b, 0.4))
        if k >= 4:
            for m in akord(kr, q, 55, 72)[:3]:
                PA(tb, smyczki(m, 4 * b, 0.34, 0.6 * b))
        if k >= 5:
            PP(tb, stopa(0.16))
            for e in range(8):
                PP(tb + e * 0.5 * b, shaker(0.36 if e % 2 else 0.2))
        k += 1


# „Dom”: F-dur, F4 = 65; absolutne wysokości — nigdy nie przenoszony do innej tonacji
DOM = [
    [(0, 72, 1.5), (1.5, 69, .5), (2, 67, 1), (3, 69, 1)],
    [(0, 65, 3)],
    [(0, 74, 1.5), (1.5, 72, .5), (2, 69, 1), (3, 72, 1)],
    [(0, 67, 3)],
    [(0, 72, 1.5), (1.5, 69, .5), (2, 67, 1), (3, 69, 1)],
    [(0, 65, 1), (1, 67, 1), (2, 69, 2)],
    [(0, 70, 1.5), (1.5, 69, .5), (2, 67, 1), (3, 64, 1)],
    [(0, 65, 3)],
]
DOM_AKORDY = [[(0, 5, "M")], [(0, 5, "M")], [(0, 2, "m7")], [(0, 0, "M")], [(0, 5, "M")], [(0, 2, "m")],
              [(0, 7, "m7"), (2, 0, "7")], [(0, 5, "M")]]
DOM_BPM = 66
STALE_TEMPO = {"dom"}  # tematy bez tempa z montażu


def s_dom(P, sec, r, o):
    """„Dom”: fortepian z filcem, lewa ręka rozkłada akord. Opcje: pod ("wibrafon" — 1958, "smyczki" — bogactwo wokół),
    echo ("kula" — celesta gra pod domem zarodek „Kuli”: śnieżka dotoczyła się do domu)."""
    b = 60.0 / DOM_BPM
    PM, PA = _glos(P, "mel"), _glos(P, "akomp")
    k = 0
    while k * 4 * b < sec:
        tb = k * 4 * b
        idx = k % 8
        segs = DOM_AKORDY[idx]
        for (pos, root, q), kon in zip(segs, [s[0] for s in segs[1:]] + [4]):
            bn = 36 + root % 12
            ter = bn + 12 + Q_[q][1]
            wzor = ((0, bn, 2.0, 0.26), (0.5, bn + 7, 1.5, 0.17), (1, ter, 3.0, 0.17), (2, bn + 12, 1.5, 0.15), (3, bn + 7, 1.0, 0.14))
            for p, m, L, v in wzor:
                if p < kon - pos:
                    PA(tb + (pos + p) * b, filc(m, min(L, kon - pos - p + 0.5) * b, v))
            if o.get("pod") == "wibrafon":
                for m in akord(root % 12, q, 57, 69)[:3]:
                    PA(tb + pos * b, wibrafon(m, (kon - pos) * 0.9 * b, 0.2))
            elif o.get("pod") == "smyczki":
                for m in akord(root % 12, q, 53, 65)[:3]:
                    PA(tb + pos * b, smyczki(m, (kon - pos) * b, 0.3, 1.0 * b))
        for pos, m, L in DOM[idx]:
            PM(tb + pos * b, filc(m, L * b, 0.6))
        k += 1
    if o.get("echo") == "kula":
        for pos, st, L in KULA[0]:
            PM(5 * b + pos * b, celesta(77 + st, L * b, 0.38))


# „Krosna”: d-moll, 6/8 — (pozycja w ósemkach, wysokość, długość w ósemkach); klarnet nisko, gra prezes Stanton
KROSNA = [
    [(0, 50, 3), (3, 52, 1), (4, 53, 2)],
    [(0, 52, 3), (3, 49, 3)],
    [(0, 50, 2), (2, 53, 1), (3, 57, 3)],
    [(0, 55, 2), (2, 53, 1), (3, 52, 3)],
]
KROSNA_AKORDY = [(2, "m"), (9, "7"), (2, "m"), (9, "7")]


def s_krosna(P, sec, r, o):
    """Młyn: stuk krosien na raz i cztery, czółenko, kontrabas; melodia klarnetu (Stanton). Opcje: bpm (ćwierćnuty
    z kropką), bez_melodii, nasiono (młody Warren pod młynem: wibrafon gra zarodek „Kuli”), ciemno (burdon smyczków),
    zwalnia (koniec młyna: krosna zwalniają i stają)."""
    e0 = 60.0 / o.get("bpm", 56) / 3
    PM, PA, PP = _glos(P, "mel"), _glos(P, "akomp"), _glos(P, "perk")
    t, k = 0.0, 0
    if o.get("ciemno"):
        PA(0.0, smyczki(38, sec, 0.55, min(3.0, sec * 0.4)))
        PA(0.0, smyczki(45, sec, 0.4, min(3.0, sec * 0.4)))
    while t < sec:
        f = (1 + 2.2 * (t / sec) ** 2) if o.get("zwalnia") else 1.0
        if o.get("zwalnia") and t > 0.86 * sec:
            break
        e = e0 * f
        root, q = KROSNA_AKORDY[k % 4]
        bn = _bas_nuta(root)
        v = 1.0 / f ** 0.5
        PP(t, stuk_krosna(1.0 * v))
        PP(t + 3 * e, stuk_krosna(0.62 * v))
        PP(t + e, czolenko(0.7 * v))
        PP(t + 4 * e, czolenko(0.7 * v))
        PA(t, kontrabas(bn, 2.6 * e, 0.7))
        PA(t + 3 * e, kontrabas(bn + 7, 2.6 * e, 0.52))
        if not o.get("bez_melodii"):
            for pos, m, L in KROSNA[k % 4]:
                PM(t + pos * e, klarnet(m, L * e * 0.95, 0.42))
        if o.get("nasiono") and k % 4 == 1:
            PM(t, wibrafon(69, 2.5 * e, 0.5))
            PM(t + 3 * e, wibrafon(74, 3.0 * e, 0.5))
        t += 6 * e
        k += 1
    if o.get("zwalnia"):
        PA(t, kontrabas(38, 3.0, 0.5))
        PP(t, stuk_krosna(0.3))


def s_gielda(P, sec, r, o):
    """Giełda: ticker szesnastkami zamiast talerzy, kontrabas ósemkami, pizzicato. Opcje: panika (2008: stopa na
    każdą ćwierćnutę, smyczki narastają wysoko), dur (1942: chłopiec kupuje pierwsze akcje), nasiono (celesta gra zarodek
    „Kuli”)."""
    b = 60.0 / o.get("bpm", 132)
    dur_, panika = o.get("dur", False), o.get("panika", False)
    key = o.get("key", 57)
    PM, PA, PP = _glos(P, "mel"), _glos(P, "akomp"), _glos(P, "perk")
    tryb = "M" if dur_ else "m"
    prog = [(0, tryb), (0, tryb), (5, tryb), (7, "7")]
    if panika:
        PA(0.0, smyczki(key + 24, sec, 0.26, sec * 0.8))
        PA(0.0, smyczki(key + 31, sec, 0.18, sec * 0.9))
    k = 0
    while k * 4 * b < sec:
        tb = k * 4 * b
        root, q = prog[k % 4]
        kr = (key + root) % 12
        bn = _bas_nuta(kr)
        ter = Q_[q][1]
        wzor = (0, 0, ter, 0, 5, ter, 7, 9) if dur_ else (0, 0, ter, 0, 5, ter, 7, 6)
        for j, d in enumerate(wzor):
            PA(tb + j * b / 2, kontrabas(bn + d, 0.45 * b, 0.5 if j % 2 == 0 else 0.38))
        nap = min(1.0, tb / max(sec, 1.0)) if panika else 0.0
        for s16 in range(16):
            if panika or r.random() < 0.85:
                PP(tb + s16 * b / 4, tik_ticker((0.55, 0.22, 0.36, 0.22)[s16 % 4] * (1 + 0.6 * nap) * (1.5 if panika else 1.0)))
        for pos in ((1.5, 3.5) if panika else (1.5,)):
            for m in akord(kr, q, 62, 74)[:3]:
                PA(tb + pos * b, pizz(m, 0.38))
        if panika:
            for beat in range(4):
                PP(tb + beat * b, stopa(0.12 + 0.08 * nap))
        if o.get("nasiono") and k % 4 in (1, 2):
            for pos, st, L in KULA[k % 4 - 1]:
                PM(tb + pos * b, celesta(key + 12 + st, L * b, 0.5))
        k += 1


def s_napiecie(P, sec, r, o):
    """Napięcie: zegar na ćwierćnuty, pizzicato ósemkami między dwoma półtonami, co dwa takty o półton wyżej, burdon
    smyczków i niski klarnet; narasta. Opcje: bpm (stałe albo (od, do) — przyspiesza), lekko (bez burdonu i klarnetu),
    bebny (stopa na każdą ćwierćnutę: ring z niedźwiedziem)."""
    bpm0, bpm1 = o.get("bpm", (60, 60)) if isinstance(o.get("bpm"), tuple) else (o.get("bpm", 60),) * 2
    base = o.get("key", 62)
    PA, PP = _glos(P, "akomp"), _glos(P, "perk")
    lekko = o.get("lekko", False)
    if not lekko:
        PA(0.0, smyczki(38, sec, 0.36, sec * 0.6))
        PA(0.0, smyczki(45, sec, 0.26, sec * 0.6))
    t, k = 0.0, 0
    while t < sec:
        b = 60.0 / (bpm0 + (bpm1 - bpm0) * t / max(sec, 1.0))
        cr = 0.55 + 0.45 * t / max(sec, 1.0)
        up = min(7, k // 8)
        PP(t, tyk(0.5 if k % 2 == 0 else 0.38, 2600 if k % 2 == 0 else 2150))
        PA(t, pizz(base + up, 0.5 * cr))
        PA(t + b / 2, pizz(base + up + 1, 0.4 * cr))
        if not lekko and k % 4 == 0:
            PA(t, klarnet(base - 12 + up, 3.8 * b, 0.22 * cr))
        if o.get("bebny"):
            PP(t, stopa(0.2 * cr))
        t += b
        k += 1


def s_zal(P, sec, r, o):
    """Żal: smyczki nisko (d — B — g — A), akord na takt, wolno. Opcje: bpm, echo ("duet" — klarnet sam gra pytanie
    z duetu z Mungerem; "kula" — ukulele gra dwie pierwsze nuty „Kuli” i milknie)."""
    b = 60.0 / o.get("bpm", 54)
    PM, PA = _glos(P, "mel"), _glos(P, "akomp")
    prog = [(2, "m"), (10, "M"), (7, "m"), (9, "M")]
    k = 0
    while k * 4 * b < sec:
        tb = k * 4 * b
        root, q = prog[k % 4]
        PA(tb, smyczki(_bas_nuta(root) + 12, 4 * b, 0.42, 1.2 * b))
        for m in akord(root, q, 57, 70)[:3]:
            PA(tb, smyczki(m, 4 * b, 0.3, 1.5 * b))
        k += 1
    if o.get("echo") == "duet":
        for i in (0, 1):
            for pos, st, L in DUET[i]:
                PM((1 + i) * 4 * b + pos * b, klarnet(65 + st, L * b * 0.95, 0.45))  # F-dur: pasuje do B i g
    elif o.get("echo") == "kula":
        for pos, st, L in KULA[0]:
            PM(b + pos * b, ukulele(62 + st, L * b, 0.8))


def s_mentor(P, sec, r, o):
    """Mentor (Graham, każda lekcja): chorał wibrafonu półnutami, kontrabas, miotełki; w taktach 2–3 nauczyciel gra
    zarodek „Kuli”. Opcja moll (Graham odmawia): akordy molowe i westchnienie klarnetu zamiast lekcji."""
    b, key = 60.0 / o.get("bpm", 96), o.get("key", 60)
    moll = o.get("moll", False)
    PM, PA, PP = _glos(P, "mel"), _glos(P, "akomp"), _glos(P, "perk")
    prog = [(9, "m7"), (2, "m7"), (4, "7"), (9, "m")] if moll else [(0, "maj7"), (9, "m7"), (2, "m7"), (7, "7sus")]
    k = 0
    while k * 4 * b < sec:
        tb = k * 4 * b
        root, q = prog[k % 4]
        kr = (key + root) % 12
        bn = _bas_nuta(kr)
        for pos in (0, 2):
            for m in akord(kr, q, 55, 72)[:4]:
                PA(tb + pos * b, wibrafon(m, 1.7 * b, 0.16))
        PA(tb, kontrabas(bn, 1.8 * b, 0.5))
        PA(tb + 2 * b, kontrabas(bn + 7, 1.8 * b, 0.42))
        for beat in (1, 3):
            PP(tb + beat * b, miotelka(0.34))
        if not moll and k % 4 in (1, 2):
            for pos, st, L in KULA[k % 4 - 1]:
                PM(tb + pos * b, wibrafon(key + 12 + st, L * b, 0.6))
        if moll and k % 4 == 1:
            PM(tb, klarnet(key + 17, 1.4 * b, 0.55))
            PM(tb + 1.5 * b, klarnet(key + 16, 2.2 * b, 0.5))
        k += 1


# „Duet” (Munger): klarnet pyta (takty 1–2), ukulele odpowiada (3–4), potem klarnet z ukulele tercją wyżej (5–8)
DUET = [
    [(0, 4, 1), (1, 7, .5), (1.5, 9, .5), (2, 7, 2)],
    [(0, 5, 1), (1, 4, 1), (2, 2, 2)],
    [(0, 2, .5), (.5, 4, .5), (1, 5, 1), (2, 7, 1), (3, 11, 1)],
    [(0, 12, 3)],
    [(0, 4, 1), (1, 5, 1), (2, 7, 2)],
    [(0, 9, 1), (1, 7, 1), (2, 4, 2)],
    [(0, 5, 1), (1, 4, 1), (2, 2, 1), (3, 7, 1)],
    [(0, 0, 3)],
]
DUET_AKORDY = [[(0, 0, "M")], [(0, 7, "7")], [(0, 7, "7")], [(0, 0, "M")], [(0, 0, "M")], [(0, 9, "m7")],
               [(0, 2, "m7"), (2, 7, "7")], [(0, 0, "M")]]
_DUR = (0, 2, 4, 5, 7, 9, 11)


def _tercja(st):
    """Tercja wyżej w skali durowej (półtony od toniki)."""
    o_, pc = divmod(st, 12)
    i = _DUR.index(pc)
    return o_ * 12 + _DUR[(i + 2) % 7] + (12 if i + 2 >= 7 else 0)


def s_duet(P, sec, r, o):
    """Duet (Munger): klarnet i ukulele rozmawiają, kontrabas, miotełki, lekki swing."""
    b, key = 60.0 / o.get("bpm", 112), o.get("key", 60)
    sw = 0.1
    PM, PA, PP = _glos(P, "mel"), _glos(P, "akomp"), _glos(P, "perk")
    k = 0
    while k * 4 * b < sec:
        tb = k * 4 * b
        idx = k % 8
        segs = DUET_AKORDY[idx]
        for (pos, root, q), kon in zip(segs, [s[0] for s in segs[1:]] + [4]):
            kr = (key + root) % 12
            bn = _bas_nuta(kr)
            PA(tb + pos * b, kontrabas(bn, (kon - pos) * 0.45 * b, 0.62))
            if kon - pos >= 4:
                PA(tb + (pos + 2) * b, kontrabas(bn + 7, 1.8 * b, 0.52))
            if idx not in (2, 3):
                brzdek_uk(PA, tb + pos * b, kr, q, 1.2 * b, 0.34)
        for beat in (1, 3):
            PP(tb + beat * b, miotelka(0.3))
        for pos, st, L in DUET[idx]:
            p = tb + (pos + (sw if abs(pos % 1 - 0.5) < 1e-6 else 0)) * b
            if idx in (2, 3):
                PM(p, ukulele(key + st, L * b * 0.95, 0.6))
            else:
                PM(p, klarnet(key + st, L * b * 0.95, 0.4))
                if idx >= 4:
                    PM(p, ukulele(key + _tercja(st), L * b * 0.95, 0.42))
        k += 1


# „Cukierki” (See's, 1972): walczyk 3/4, w melodii zarodek „Kuli” w rytmie walca
CUKIERKI = [
    [(0, 7, 1), (1, 12, 2)],
    [(0, 7, 1), (1, 9, 1), (2, 12, 1)],
    [(0, 7, .5), (.5, 9, .5), (1, 11, 1), (2, 12, 1)],
    [(0, 16, 3)],
    [(0, 14, 1), (1, 12, 1), (2, 9, 1)],
    [(0, 7, 3)],
    [(0, 9, 1), (1, 11, 1), (2, 14, 1)],
    [(0, 12, 3)],
]
CUKIERKI_AKORDY = [(0, "M"), (5, "M"), (9, "m"), (0, "M"), (2, "m"), (0, "M"), (7, "7"), (0, "M")]


def s_cukierki(P, sec, r, o):
    """See's: kontrabas na raz, Rhodes na dwa i trzy, celesta śpiewa, dzwonki na końcach fraz."""
    b, key = 60.0 / o.get("bpm", 150), o.get("key", 65)
    PM, PA, PP = _glos(P, "mel"), _glos(P, "akomp"), _glos(P, "perk")
    k = 0
    while k * 3 * b < sec:
        tb = k * 3 * b
        idx = k % 8
        root, q = CUKIERKI_AKORDY[idx]
        kr = (key + root) % 12
        PA(tb, kontrabas(_bas_nuta(kr), 0.9 * b, 0.5))
        for beat in (1, 2):
            for m in akord(kr, q, 57, 70)[:3]:
                PA(tb + beat * b, rhodes(m, 0.6 * b, 0.26))
        for pos, st, L in CUKIERKI[idx]:
            PM(tb + pos * b, celesta(key + 12 + st, L * b, 0.5))
        if idx in (3, 7):
            PP(tb, dzwonki(key + 24 + (16 if idx == 3 else 12), 0.3))
        k += 1


# Styl → (funkcja, zamierzona różnica głośności w dB). Każdy temat jest najpierw wyrównany do tej samej głośności
# (MUZYKA_DB), dopiero potem dostaje swoją różnicę: „Dom” i „Żal” ciszej, napięcie odrobinę głośniej.
STYLE = {"kula": (s_kula, 0.0), "dom": (s_dom, -1.0), "krosna": (s_krosna, 0.0), "gielda": (s_gielda, 0.0),
         "napiecie": (s_napiecie, 0.5), "zal": (s_zal, -1.5), "mentor": (s_mentor, -0.5), "duet": (s_duet, 0.0),
         "cukierki": (s_cukierki, 0.0), "sniezka": (s_sniezka, 0.0)}
MUZYKA_DB = -17.5     # RMS tematu poza kwestią lektora (Buffett: +2 dB — lektor mówi przez 70 % filmu, więc ściszanie
                      # zabiera więcej niż w „Bonnie and Clyde”; cel z Podręcznika: muzyka ok. −24 dB w pliku)
CICHO_DB = -2.5       # opcja „cicho” (śmierć)
AKCENT_G = 10 ** ((MUZYKA_DB + 22.0) / 20)  # akcent na cięciu jak w temacie o surowym RMS −22 dB
SZCZYT_TEMATU = 1.0   # najwyższy szczyt tematu po wyrównaniu (przed ogranicznikiem tanh w zapisz: 1,0 → 0,75)
POD_KWESTIA_MUZYKA, POD_KWESTIA_EFEKTY = -8.0, -5.0
# Od którego ujęcia gra który temat (do następnego wpisu). Opcje tematów w ich opisach (s_kula, s_dom, s_krosna…);
# wspólne: cicho (CICHO_DB), bez_akcentu (POWAGA: temat wchodzi bez uderzenia na cięciu). Pętle filmu wracają tym
# samym brzmieniem: cola 1936 = cola 1988, gazeciarz = Washington Post, dom 2008 = dom 1958 = najbogatszy = koniec.
CUES = [
    ("zap_dom", "cisza", {}),                                                    # zapowiedź: same uderzenia na cięciach
    ("tytul", "gielda", {"panika": True, "bpm": 132}),                           # parkiet 2008: ticker w panice
    ("b_zakupy", "kula", {"era": 4, "bpm": 132, "key": 60, "ticker": True}),     # staruszek pod prąd: jego temat w dur
    ("b_dom", "dom", {}),                                                        # dom nocą: sam fortepian z filcem
    ("b_sniadanie", "kula", {"era": 4, "bpm": 116, "key": 62, "od": 4}),
    ("b_pytanie", "dom", {}),                                                    # ten sam dom rano: ten sam motyw
    ("b_why", "cisza", {}),                                                      # „Why?” w ciszy (sting z ZDARZENIA)
    # akt I (1936–1950): celesta chłopca, pizzicato, kontrabas
    ("cola", "kula", {"era": 1, "bpm": 144, "key": 60}),
    ("akcje", "gielda", {"dur": True, "bpm": 120, "key": 60, "nasiono": True}),  # 1942: pierwsze akcje
    ("gazety", "kula", {"era": 1, "bpm": 100, "key": 65, "ruch": 0, "od": 4}),   # świt, ojciec
    ("gazeciarz", "kula", {"era": 1, "bpm": 150, "key": 62, "ruch": 2}),
    ("podatki", "kula", {"era": 1, "bpm": 132, "key": 67, "od": 4}),
    ("flipper", "kula", {"era": 1, "bpm": 144, "key": 65, "dzwonki": True}),
    ("harvard", "napiecie", {"bpm": (80, 96)}),
    ("columbia", "kula", {"era": 2, "bpm": 96, "key": 62, "ruch": 0}),           # 1950: wchodzi ukulele
    # akt II (1950–1964): ukulele, wibrafon, kontrabas krokiem, miotełki
    ("graham", "mentor", {"bpm": 96, "key": 60}),
    ("geico_drzwi", "napiecie", {"bpm": (76, 84), "lekko": True, "key": 60, "cicho": True}),  # zamknięte drzwi w sobotę
    ("wozny", "kula", {"era": 2, "bpm": 144, "key": 60}),
    ("szoste_pietro", "mentor", {"bpm": 112, "key": 65}),                        # cztery godziny lekcji ubezpieczeń
    ("za_darmo", "mentor", {"bpm": 84, "key": 60, "moll": True}),                # Graham odmawia
    ("carnegie", "napiecie", {"bpm": (72, 90)}),
    ("dyplom", "kula", {"era": 2, "bpm": 144, "key": 62, "od": 4}),
    ("spolka", "kula", {"era": 2, "bpm": 126, "key": 65}),
    ("dom_b", "dom", {"pod": "wibrafon"}),                                       # 1958: ten sam motyw, wibrafon epoki
    ("berkshire", "krosna", {"bez_melodii": True, "nasiono": True}),
    ("stanton", "krosna", {}),
    ("wscieklosc", "napiecie", {"bpm": (96, 116)}),
    ("przejecie", "kula", {"era": 2, "bpm": 150, "key": 62, "krosna": True}),    # jego temat na rytmie młyna
    ("m200", "zal", {}),
    ("tonie", "krosna", {"bez_melodii": True, "ciemno": True, "bpm": 50}),
    # akt III (1965–1989): Rhodes, klarnet, perkusja
    ("mlyn_traci", "krosna", {"bez_melodii": True, "bpm": 48}),
    ("float", "kula", {"era": 3, "bpm": 120, "key": 62}),
    ("munger", "duet", {"bpm": 112, "key": 60}),
    ("sees", "cukierki", {"bpm": 150, "key": 65}),
    ("post", "kula", {"era": 1, "bpm": 150, "key": 62, "ruch": 2}),              # pętla: muzyka gazeciarza
    ("pani_b", "kula", {"era": 3, "bpm": 132, "key": 65, "od": 4}),
    ("grizzly", "napiecie", {"bpm": (100, 120), "bebny": True}),
    ("koniec_mlyna", "krosna", {"bez_melodii": True, "zwalnia": True, "ciemno": True, "bpm": 52}),  # krosna stają, zostaje burdon
    ("cola88", "kula", {"era": 1, "bpm": 144, "key": 60, "ticker": True}),       # pętla: muzyka coli z 1936
    ("naprzeciwko", "kula", {"era": 3, "bpm": 140, "key": 62}),
    # akt IV (1996–2026): ukulele i smyczki
    ("geico96", "kula", {"era": 4, "bpm": 132, "key": 60, "fanfara": True}),     # pętla: drzwi GEICO otwarte
    ("oracle", "kula", {"era": 4, "bpm": 120, "key": 62, "od": 4}),
    ("rozdaje_b", "kula", {"era": 4, "bpm": 96, "key": 65, "ruch": 0}),
    ("najbogatszy_b", "dom", {"pod": "smyczki"}),                                # bogactwo wokół, dom ten sam
    ("krzeslo", "zal", {"echo": "duet", "bez_akcentu": True}),                   # puste krzesło: klarnet bez ukulele
    ("przekazanie", "kula", {"era": 4, "bpm": 112, "key": 60, "przekazanie": True}),  # melodię przejmują smyczki
    ("smierc", "zal", {"bpm": 48, "cicho": True, "bez_akcentu": True, "echo": "kula"}),
    ("kula", "sniezka", {"bpm": 92, "key": 60, "bez_akcentu": True}),           # śnieżka rośnie, temat rośnie
    ("b_koniec", "dom", {"pod": "smyczki", "echo": "kula", "bez_akcentu": True}),  # śnieżka pod domem
]

# Cisza muzyki przed szczytem (od, do — sekundy od początku ujęcia); po niej muzyka wraca głośniej (powrot=True) albo zwyczajnie.
# Uzupełniana niżej, gdy znane są chwile słów lektora (ujecia_a.sl).
CISZA = {}


# ---- tempo z cięć (reżyser 20.11: „powinno liczyć tempo cięć”) ----
# Tempo montażu (60 / długość ujęcia, wygładzone) względem mediany filmu daje mnożnik tempa tematu:
# szybkie cięcia → temat szybciej, długie ujęcia → wolniej. Wysokość nut się nie zmienia (Pasmo.mapa).
TEMPO_WYKL, TEMPO_MIN, TEMPO_MAX = 0.5, 0.85, 1.2


def gestosc_ciec(ciecia, total, krok=0.25, sigma=5.0):
    """Tempo montażu w czasie filmu (siatka co `krok` s): 60 / długość bieżącego ujęcia, wygładzone gaussem (sigma s).
    W obrębie ujęcia stałe, między ujęciami przechodzi płynnie — muzyka nie „kołysze się” od cięcia do cięcia."""
    tg = np.arange(0.0, total + krok, krok)
    c = np.asarray(sorted(ciecia) + [total])
    dl = np.diff(c)
    idx = np.clip(np.searchsorted(c, tg, side="right") - 1, 0, len(dl) - 1)
    raw = 60.0 / np.maximum(dl[idx], 0.3)
    k = np.arange(-int(3 * sigma / krok), int(3 * sigma / krok) + 1) * krok
    g = np.exp(-0.5 * (k / sigma) ** 2)
    g /= g.sum()
    pad = len(k) // 2
    sm = np.convolve(np.pad(raw, pad, mode="edge"), g, mode="valid")
    return tg, sm


def mapa_tempa(a0, sec, tg, cpm, ref):
    """(czas muzyczny potrzebny na odcinek, funkcja czas muzyczny → czas od początku tematu)."""
    t_real = np.arange(0.0, sec + 0.05, 0.05)
    r = np.clip((np.interp(a0 + t_real, tg, cpm) / ref) ** TEMPO_WYKL, TEMPO_MIN, TEMPO_MAX)
    m = np.concatenate([[0.0], np.cumsum((r[1:] + r[:-1]) / 2 * np.diff(t_real))])
    return float(m[-1]), (lambda at: float(np.interp(at, m, t_real, right=t_real[-1] + (at - m[-1]))))


# ---- zmiana tematu na cięciu (reżyser 20.11: „zmiana tematu też powinna być”): stary temat kończy się na cięciu, nowy
# zaczyna się na nim od mocnej części taktu z akcentem; wcześniej przenikały się przez pół sekundy niezależnie od obrazu ----
CIECIE_WYJSCIE, CIECIE_WEJSCIE = 0.12, 0.03

# ---- gagi: muzyka robi przystanek na puencie gagu, żeby jego dźwięk wybrzmiał (Podręcznik → Humor i gagi). Sekundy od
# początku ujęcia — chwila puenty, a nie początek gagu. Lekko: −9 dB na 0,6 s, bez muzycznych „mickey-mousingów” na każdym
# kroku (przy 46 gagach muzyka by się jąkała).
GAG_PRZYSTANEK_DB, GAG_PRZYSTANEK_S = -9.0, 0.6


def czas_ujecia(klucz, ta):
    """Chwila ujęcia z prawdziwym nagraniem lektora dla chwili ta w rytmie akcji ujęcia (render.czas_ujecia)."""
    import render as R
    return R.czas_ujecia(R.KOL.index(klucz), ta) if klucz in R.KOL else ta


def muzyka(total, starts, durs, voice, ciecia=None):
    n = N(total)
    out = np.zeros(n)
    ciecia = sorted(starts.values()) if ciecia is None else ciecia
    tg, cpm = gestosc_ciec(ciecia, total)
    ref = float(np.median(cpm[(tg > 10) & (tg < total - 10)]))
    global TEMPA
    TEMPA = {}
    for c, (klucz, styl, o) in enumerate(CUES):
        if klucz not in starts or styl == "cisza":
            continue
        a0 = starts[klucz]
        nast = [starts[k] for k, _, _ in CUES[c + 1:] if k in starts]
        a1 = min(nast) if nast else total
        fn, odchyl = STYLE[styl]
        sec = a1 - a0 + CIECIE_WYJSCIE
        dl_muz, mapa = (sec, None) if styl in STALE_TEMPO else mapa_tempa(a0, sec, tg, cpm, ref)  # „Dom” się nie zmienia
        TEMPA[klucz] = round(dl_muz / sec, 3)
        P = Pasmo(sec, mapa)
        fn(P, dl_muz + 0.5, np.random.default_rng(100 + c), o)
        x = P.x[:N(sec)]
        L = len(x)
        # wyrównanie: każdy temat tak samo głośny (RMS bez cichych brzegów), plus zamierzona różnica stylu
        srodek = x[N(0.5):max(N(0.5) + 1, L - N(0.6))]
        rms = float(np.sqrt(np.mean(srodek ** 2))) + 1e-9
        g = 10 ** ((MUZYKA_DB + odchyl + (CICHO_DB if o.get("cicho") else 0.0)) / 20) / rms
        g = min(g, SZCZYT_TEMATU / (float(np.abs(x).max()) + 1e-9))  # rzadki temat (same stuki) nie wchodzi w ogranicznik
        tl = tt(L)
        fade = np.minimum(1, tl / CIECIE_WEJSCIE) * np.clip((sec - tl) / CIECIE_WYJSCIE, 0, 1)
        i0 = N(a0)
        y = x * fade * g
        if not o.get("bez_akcentu"):  # POWAGA (Buffett: krzesło Mungera, śmierć, koniec) — bez uderzenia na cięciu
            # akcent na cięciu: nowy temat wchodzi mocną częścią taktu; stała głośność, dodany po wyrównaniu tematu —
            # wcześniej wyrównanie podbijało go razem z rzadkim tematem (zamknięte drzwi GEICO, młyn: szczyt 0,89)
            ak = stopa(0.9) * 1.3 * AKCENT_G
            y[:len(ak)] += ak[:L]
        out[i0:i0 + L] += y[:n - i0]
    # cisza przed szczytami
    gain = np.ones(n)
    for klucz, (a, b, powrot) in CISZA.items():
        if klucz not in starts:
            continue
        a, b = [float(v) if isinstance(v, Sek) else czas_ujecia(klucz, v) for v in (a, b)]  # rytm akcji → nagranie
        i0, i1 = max(0, N(starts[klucz] + a)), min(n, N(starts[klucz] + b))
        r = N(0.12)
        gain[i0:i1] = 0.0
        gain[max(0, i0 - r):i0] = np.minimum(gain[max(0, i0 - r):i0], np.linspace(1, 0, i0 - max(0, i0 - r)))
        j = min(n, i1 + N(2.5))
        gain[i1:j] = (np.linspace(1.5, 1.0, j - i1) if powrot else np.linspace(0, 1, j - i1))
    out *= gain
    # przystanek na puencie gagu
    gg = np.ones(n)
    lo = 10 ** (GAG_PRZYSTANEK_DB / 20)
    for klucz, tp in GAG_PUENTA.items():
        if klucz not in starts:
            continue
        a = starts[klucz] + (float(tp) if isinstance(tp, Sek) else czas_ujecia(klucz, tp))
        i0, i1, i2 = N(a - 0.06), N(a + GAG_PRZYSTANEK_S), N(a + GAG_PRZYSTANEK_S + 0.5)
        if i0 < 0 or i2 >= n:
            continue
        gg[i0:i1] = np.minimum(gg[i0:i1], lo)
        gg[i1:i2] = np.minimum(gg[i1:i2], np.linspace(lo, 1.0, i2 - i1))
    out *= gg
    out *= sciszanie(voice, POD_KWESTIA_MUZYKA)
    return out


TEMPA = {}


def sciszanie(voice, db, przerwa=3.0, przed=0.25, wejscie=0.3, wyjscie=0.9):
    """Łagodne ściszenie pod kwestie lektora: przerwy krótsze niż `przerwa` s zostają ściszone (muzyka nie podskakuje
    między zdaniami), ściszenie zaczyna się `przed` s przed kwestią i schodzi w `wejscie` s, wraca w `wyjscie` s.
    Wcześniej był twardy przeskok o 8 dB na każdym brzegu kwestii (190 razy w filmie; przegląd 19.11)."""
    krok = 441                                   # obwiednia co 10 ms
    m = voice[::krok].astype(bool).copy()
    k = len(m)
    d = np.diff(m.astype(np.int8))
    on, off = np.flatnonzero(d == 1) + 1, np.flatnonzero(d == -1) + 1
    for o in off:                                # zasypanie krótkich przerw
        nx = on[on > o]
        if len(nx) and nx[0] - o < przerwa * 100:
            m[o:nx[0]] = True
    for o in np.flatnonzero(np.diff(m.astype(np.int8)) == 1) + 1:
        m[max(0, o - int(przed * 100)):o] = True
    cel = np.where(m, 10 ** (db / 20), 1.0)
    g = np.empty(k)
    v = 1.0
    a_dol, a_gora = 1 / (wejscie * 100), 1 / (wyjscie * 100)
    lo = 10 ** (db / 20)
    for i in range(k):                          # liniowo w dół i w górę, bez skoków
        if cel[i] < v:
            v = max(cel[i], v - (1 - lo) * a_dol)
        elif cel[i] > v:
            v = min(cel[i], v + (1 - lo) * a_gora)
        g[i] = v
    return np.interp(np.arange(len(voice)), np.arange(k) * krok, g)


# =====================================================================================================================
# EFEKTY: dźwięki krótkie (gain) i długie (czas w sekundach)
# =====================================================================================================================

def _s(*xs):
    """Suma dźwięków różnej długości (krótsze dopełnione ciszą)."""
    n = max(len(x) for x in xs)
    out = np.zeros(n)
    for x in xs:
        out[:len(x)] += x
    return out


def _r(seed):
    return np.random.default_rng(seed)


def _szum(n, lo, hi, seed=0):
    return band(_r(seed).normal(0, 1, n), lo, hi)


def _sweep(f0, f1, sec, harm=((1, 1.0),), curve=1.0):
    n = N(sec)
    t = tt(n)
    f = f0 + (f1 - f0) * (t / sec) ** curve
    ph = 2 * math.pi * np.cumsum(f) / SR
    return sum(a * np.sin(k * ph) for k, a in harm)


def _klawisz(r, g=1.0):
    """Czcionka maszyny do pisania uderza w wałek: suchy trzask, metal dźwigni i stuk korpusu."""
    n, t = N(0.08), tt(N(0.08))
    x = band(r.normal(0, 1, n), 1500, 7500) * np.exp(-t / 0.0035) * 0.6
    x += np.sin(2 * math.pi * r.uniform(1900, 2500) * t) * np.exp(-t / 0.009) * 0.22
    x += np.sin(2 * math.pi * r.uniform(160, 210) * t) * np.exp(-t / 0.014) * 0.35
    return x * g


def tab_snd():
    """Tabliczka z okrzykiem (Buffett): szelest papieru, krótki trzask tickera i suchy stuk drewna."""
    r = np.random.default_rng(int(RNG.integers(1 << 30)))
    out = np.zeros(N(0.45))
    out[:N(0.25)] += whoosh(0.25, 1500, 6000) * 0.4
    for j in range(3):
        s = tik_ticker(0.9 - 0.2 * j)
        i = N(0.06 + 0.028 * j)
        out[i:i + len(s)] += s[:len(out) - i]
    s = _s(knock(900, 0.12) * 0.7, knock(1350, 0.1) * 0.3)
    out[N(0.15):N(0.15) + len(s)] += s[:len(out) - N(0.15)]
    return out


def podpis_snd():
    """Podpis (Buffett): papier wsuwa się, potem trzy–cztery uderzenia maszyny do pisania — listy do wspólników
    i akcjonariuszy pisał sam, a maszyna do pisania stoi w jego biurze w rysunku (Omaha 1952–1964)."""
    r = np.random.default_rng(int(RNG.integers(1 << 30)))
    out = np.zeros(N(0.7))
    out[:N(0.4)] += whoosh(0.4, 700, 3200) * 0.2
    t_ = 0.3
    for j in range(int(r.integers(3, 5))):
        s = _klawisz(r, 0.28 * r.uniform(0.8, 1.1))
        i = N(t_)
        out[i:i + len(s)] += s[:len(out) - i]
        t_ += r.uniform(0.06, 0.1)
    return out


def zawieszka_snd():
    """Liczba albo data na nitce (Buffett): zjeżdża, a sumator mechaniczny przelicza — grzechotka korbki i dzwonek
    na wyniku."""
    out = np.zeros(N(1.0))
    out[:N(0.5)] += whoosh(0.5, 400, 2500) * 0.28
    t_ = 0.26
    for j in range(6):
        s = knock(2600 - 140 * j, 0.03) * 0.2
        i = N(t_)
        out[i:i + len(s)] += s
        t_ += 0.034 - 0.003 * j
    n, t = N(0.45), tt(N(0.45))
    d = (np.sin(2 * math.pi * 2793 * t) * np.exp(-t / 0.3) + 0.25 * np.sin(2 * math.pi * 7180 * t) * np.exp(-t / 0.06)) * 0.1
    i = N(t_ + 0.02)
    out[i:i + n] += d[:len(out) - i]
    return out


def stempel():
    """Pieczątka dnia polowania (DAY 1, DAY 20…): ciężkie, suche „tump”."""
    n, t = N(0.5), tt(N(0.5))
    return _s(thud(0.5) * 0.6, knock(220, 0.3) * 0.7, _szum(n, 400, 4000, 3) * np.exp(-t / 0.01) * 0.4)


def nitka():
    out = np.zeros(N(0.6))
    out[:N(0.45)] += whoosh(0.45, 800, 4000) * 0.25
    s = knock(700, 0.1) * 0.14
    out[N(0.42):N(0.42) + len(s)] += s
    return out


def wahwah(krotko=False):
    """Puzon z tłumikiem: „łaa-łaa-łaa-łaaa” (porażka, komiczny zawód)."""
    nuty = ((55, 0.32), (54, 0.32), (53, 0.32), (52, 1.1)) if not krotko else ((52, 0.25), (50, 0.6))
    out = np.zeros(N(sum(d for _, d in nuty) + 0.3))
    t0 = 0.0
    for j, (m, d) in enumerate(nuty):
        s = _dech(m, d, 0.6, ((500, 250, 1.0), (1100, 400, 0.5)), vib=25 if j == len(nuty) - 1 else 6, atak=0.03, szum=0.03, seed=40 + j)
        L = len(s)
        wah = 0.55 + 0.45 * np.sin(np.pi * np.clip(tt(L) / max(d, 0.1), 0, 1))
        out[N(t0):N(t0) + L] += (s * wah)[:len(out) - N(t0)]
        t0 += d
    return out * 0.32


def smiech_p():
    """„HA HA!” fortepianem: szybki, opadający chichot nut."""
    out = np.zeros(N(1.2))
    for j, m in enumerate((84, 88, 83, 86, 81, 84, 79, 83)):
        s = piano(m, 0.09, 0.55)
        out[N(0.075 * j):N(0.075 * j) + len(s)] += s[:len(out) - N(0.075 * j)]
    return out * 1.3


def klakson():
    """Klakson Forda lat 30.: „a-uuu-ga”."""
    sec = 0.75
    n = N(sec)
    t = tt(n)
    f = np.interp(t, (0, 0.14, 0.5, 0.75), (200, 360, 350, 255))
    ph = 2 * math.pi * np.cumsum(f * (1 + 0.01 * np.sin(2 * math.pi * 31 * t))) / SR
    x = sum(np.sin(k * ph) / k ** 0.6 for k in range(1, 14))
    x = band(x, 300, 3200)
    return x / (np.abs(x).max() + 1e-9) * env(n, 0.02, 2.0) * np.clip((sec - t) / 0.06, 0, 1) * 0.42


def beep(ile=1):
    out = np.zeros(N(0.32 * ile + 0.1))
    for j in range(ile):
        n = N(0.22)
        t = tt(n)
        x = sum(np.sin(2 * math.pi * f * k * t) / k for f in (330, 415) for k in range(1, 8))
        x = band(x, 250, 3000)
        x = x / (np.abs(x).max() + 1e-9) * np.minimum(1, t / 0.01) * np.clip((0.22 - t) / 0.03, 0, 1) * 0.35
        out[N(0.32 * j):N(0.32 * j) + n] += x
    return out


def pisk():
    """Pisk opon."""
    sec = 0.9
    n = N(sec)
    t = tt(n)
    x = _sweep(2600, 1900, sec, ((1, 1.0), (2, 0.3))) * (0.6 + 0.4 * np.sin(2 * math.pi * 23 * t)) * 0.4
    x += _szum(n, 2000, 7000, 5) * 0.5
    return x * env(n, 0.02, 0.5) * np.clip((sec - t) / 0.2, 0, 1) * 0.5


def szklo():
    n = N(1.0)
    t = tt(n)
    r = _r(7)
    out = _szum(n, 2500, 9000, 8) * np.exp(-t / 0.05) * 0.5
    for _ in range(22):
        i = int(r.uniform(0, N(0.5)))
        L = N(0.25)
        out[i:i + L] += np.sin(2 * math.pi * r.uniform(3000, 8000) * tt(L)) * np.exp(-tt(L) / r.uniform(0.03, 0.1)) * r.uniform(0.05, 0.15)
    return out * 0.9


def krach():
    """Zgniatany metal: uderzenie, brzęk blach, opadające części."""
    n = N(1.6)
    t = tt(n)
    out = thud(0.6) * 1.0
    out = np.concatenate([out, np.zeros(n - len(out))])
    out += _szum(n, 150, 4000, 9) * np.exp(-t / 0.25) * 0.6
    out[:N(0.8)] += clash(0.8) * 0.6
    r = _r(10)
    for _ in range(9):
        i = int(r.uniform(N(0.15), N(1.2)))
        s = knock(r.uniform(300, 900), 0.2) * r.uniform(0.2, 0.45)
        out[i:i + len(s)] += s[:n - i]
    return out * 0.8


def boom():
    return drum(1.4, 42) * 1.1 + np.concatenate([thud(0.6), np.zeros(N(1.4) - N(0.6))]) * 0.7


def strzal(cien=False):
    """Strzał; za parawanem przytłumiony, z pogłosem sali."""
    n = N(1.2)
    t = tt(n)
    x = np.zeros(n)
    x[:N(0.35)] += crack(0.35) * 1.0
    x[:N(0.5)] += drum(0.5, 95) * 0.6
    x += _szum(n, 200, 3000, 12) * np.exp(-t / 0.35) * 0.18
    if cien:
        x = band(x, 60, 1800) * 0.75
    return x * 0.85


def flesz():
    """Flesz lat 30.: trzask żarówki i syk."""
    n = N(0.6)
    t = tt(n)
    x = _szum(n, 400, 5000, 13) * np.exp(-t / 0.08) * 0.35 + np.sin(2 * math.pi * 3400 * t) * np.exp(-t / 0.25) * 0.04
    k = knock(1800, 0.05) * 0.5
    x[:len(k)] += k
    return x


def aparat():
    out = np.zeros(N(0.15))
    for d, f in ((0, 2000), (0.04, 1400)):
        s = knock(f, 0.05) * 0.4
        out[N(d):N(d) + len(s)] += s
    return out


def drzwi():
    n = N(0.7)
    out = np.zeros(n)
    sk = _sweep(300, 520, 0.4, ((1, 1.0), (2, 0.5), (3, 0.3))) * (0.6 + 0.4 * np.sign(np.sin(2 * math.pi * 38 * tt(N(0.4))))) * 0.06
    out[:len(sk)] += sk * env(len(sk), 0.05, 0.4)
    s = _s(thud(0.3) * 0.5, knock(240, 0.2) * 0.3)
    out[N(0.42):N(0.42) + len(s)] += s[:n - N(0.42)]
    return out


def kajdanki():
    out = np.zeros(N(0.6))
    for d, f in ((0, 2900), (0.08, 3300), (0.25, 3000), (0.33, 3500)):
        s = knock(f, 0.06) * 0.35
        out[N(d):N(d) + len(s)] += s
    return out + np.concatenate([coin(0.6) * 0.3])


def kasa():
    """Kasa sklepowa: szuflada i „dzyń”."""
    n = N(1.4)
    out = np.zeros(n)
    out[:N(0.3)] += _szum(N(0.3), 300, 2500, 14) * env(N(0.3), 0.02, 0.1) * 0.25
    t = tt(N(1.2))
    bell = sum(a * np.sin(2 * math.pi * f * t) * np.exp(-t / d) for f, a, d in ((2093, 1, 0.8), (4186, 0.4, 0.4), (5300, 0.2, 0.2)))
    out[N(0.18):N(0.18) + len(bell)] += bell[:n - N(0.18)] * 0.18
    return out


def indyk():
    """Gulgotanie indyka: szybkie wibrato krtaniowe."""
    sec = 0.55
    n = N(sec)
    t = tt(n)
    f = 420 + 160 * np.sin(2 * math.pi * 24 * t) * np.exp(-t / 0.4) + 80 * (1 - t / sec)
    ph = 2 * math.pi * np.cumsum(f) / SR
    x = band(sum(np.sin(k * ph) / k for k in range(1, 10)), 300, 3000)
    return x / (np.abs(x).max() + 1e-9) * env(n, 0.01, 0.35) * 0.3


def osiol():
    """Muł: „ii-oo” — wdech wysoko z szumem, wydech nisko, nosowo."""
    out = np.zeros(N(2.0))
    t0 = 0.0
    for j in range(3):
        for f0, f1, d, s in ((900, 1100, 0.28, 0.5), (330, 260, 0.38, 0.15)):
            x = band(_sweep(f0, f1, d, tuple((k, 1 / k) for k in range(1, 9))), 250, 3500)
            x = x / (np.abs(x).max() + 1e-9) * np.sin(np.pi * tt(len(x)) / d) ** 0.5 * 0.3
            x += _szum(len(x), 1000, 5000, 15 + j) * s * 0.3
            out[N(t0):N(t0) + len(x)] += x[:len(out) - N(t0)]
            t0 += d + 0.02
    return out


def gwizdek():
    """Gwizdek policjanta z kulką: dwa tony i trel."""
    sec = 0.9
    n = N(sec)
    t = tt(n)
    x = (np.sin(2 * math.pi * 2800 * t) + 0.8 * np.sin(2 * math.pi * 3150 * t)) * (0.6 + 0.4 * np.sin(2 * math.pi * 26 * t))
    return x * env(n, 0.02, 2.0) * np.clip((sec - t) / 0.05, 0, 1) * 0.12


def skrzydla():
    n = N(1.4)
    t = tt(n)
    return _szum(n, 300, 2500, 16) * (np.sin(2 * math.pi * 6.5 * t) > 0.3) * np.exp(-t / 0.9) * 0.35


def oklaski(sec):
    n = N(sec)
    out = np.zeros(n)
    r = _r(17)
    cl = _szum(N(0.025), 800, 5000, 18) * env(N(0.025), 0.001, 0.006)
    for _ in range(int(sec * 34)):
        i = int(r.uniform(0, n - len(cl)))
        out[i:i + len(cl)] += cl * r.uniform(0.15, 0.35)
    t = tt(n)
    return out * np.minimum(1, t / 0.4) * np.clip((sec - t) / 0.8, 0, 1) * 0.6


def boing(maly=False):
    sec = 0.6 if not maly else 0.35
    n = N(sec)
    t = tt(n)
    f = (180 if not maly else 320) * (1 + 0.35 * np.sin(2 * math.pi * 13 * t) * np.exp(-t / 0.25)) * (1 + 0.6 * t)
    ph = 2 * math.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * env(n, 0.003, 0.25) * (0.28 if not maly else 0.16)


def dzwoneczki(sec=1.0, n_=5, seed=19):
    n = N(sec + 0.6)
    out = np.zeros(n)
    r = _r(seed)
    for j in range(n_):
        i = N(j * sec / max(1, n_))
        L = N(0.6)
        f = r.uniform(1800, 3200)
        out[i:i + L] += sum(a * np.sin(2 * math.pi * f * k * tt(L)) for k, a in ((1, 1), (2.76, 0.3))) * np.exp(-tt(L) / 0.25) * 0.06
    return out


def brama(sec=1.4):
    """Skrzypienie ciężkich zawiasów bramy."""
    n = N(sec)
    t = tt(n)
    f = 110 + 50 * np.sin(2 * math.pi * 0.6 * t) + 30 * _r(20).uniform(-1, 1, 1)[0]
    ph = 2 * math.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 20)) * (0.5 + 0.5 * (np.sin(2 * math.pi * 17 * t) > 0))
    return band(x, 200, 2500) * np.sin(np.pi * t / sec) * 0.12


def brama_hit():
    n = N(2.2)
    t = tt(n)
    x = sum(a * np.sin(2 * math.pi * f * t) * np.exp(-t / d) for f, a, d in ((147, 1, 1.2), (311, 0.6, 0.8), (587, 0.4, 0.5), (1210, 0.2, 0.3)))
    x[:N(0.6)] += thud(0.6) * 1.2
    return x * 0.45


def chop():
    return np.concatenate([thud(0.4) * 0.8, np.zeros(N(0.1))])[:N(0.5)] + np.concatenate([crack(0.35) * 0.5, np.zeros(N(0.15))])[:N(0.5)]


def bloto(sec):
    n = N(sec)
    t = tt(n)
    return (_szum(n, 100, 900, 21) * (0.5 + 0.5 * np.sin(2 * math.pi * 6 * t)) * 0.18 + _szum(n, 1500, 5000, 22) * 0.05) * np.minimum(1, t / 0.2)


def pisanie(sec, glosno=0.05):
    n = N(sec)
    t = tt(n)
    am = np.clip(np.interp(t, np.linspace(0, sec, int(sec * 9) + 2), _r(23).uniform(0, 1, int(sec * 9) + 2)), 0, 1)
    return _szum(n, 2000, 7000, 24) * am * glosno


def trzepot():
    n = N(0.6)
    t = tt(n)
    return _szum(n, 1000, 6000, 25) * (0.5 + 0.5 * np.sin(2 * math.pi * 21 * t)) * np.sin(np.pi * t / 0.6) * 0.2


def saks_riff():
    out = np.zeros(N(3.2))
    for j, (m, d, L) in enumerate(((65, 0.0, 0.3), (68, 0.33, 0.3), (70, 0.66, 0.2), (71, 0.88, 0.2), (72, 1.1, 0.9), (70, 2.1, 0.25), (65, 2.4, 0.7))):
        s = saks(m, L, 0.6)
        out[N(d):N(d) + len(s)] += s[:len(out) - N(d)]
    return out


def karty():
    n = N(0.9)
    out = np.zeros(n)
    k = 0.0
    r = _r(26)
    while k < 0.75:
        s = _szum(N(0.01), 2000, 8000, int(k * 1000)) * env(N(0.01), 0.001, 0.003) * r.uniform(0.15, 0.3)
        out[N(k):N(k) + len(s)] += s
        k += r.uniform(0.012, 0.03)
    return out


def klik():
    return knock(2400, 0.04) * 0.3


def plask():
    n = N(0.15)
    return _szum(n, 500, 5000, 27) * env(n, 0.001, 0.02) * 0.4 + np.concatenate([thud(0.1)[:n] * 0.2, np.zeros(max(0, n - N(0.1)))])[:n]


def slide(w_dol=True, sec=0.7):
    t = tt(N(sec))
    f0, f1 = (1400, 380) if w_dol else (380, 1400)
    x = _sweep(f0, f1, sec, ((1, 1.0), (2, 0.08)), 0.8) * (1 + 0.02 * np.sin(2 * math.pi * 6 * t))
    return x * np.minimum(1, t / 0.03) * np.clip((sec - t) / 0.08, 0, 1) * 0.13


def sting(ciemny=True):
    """Dramatyczny akcent: niski oktawowy fortepian + akord + kocioł."""
    out = np.zeros(N(3.0))
    for m in ((38, 50, 57, 62, 65) if ciemny else (45, 57, 64, 69, 72)):
        s = piano(m, 2.4, 0.75)
        out[:len(s)] += s
    out[:N(1.4)] += drum(1.4, 46) * 0.7
    return out


def sting_tajemnica():
    out = np.zeros(N(3.0))
    for j, m in enumerate((69, 72, 76, 83)):
        s_ = piano(m, 2.0, 0.4)
        out[N(0.06 * j):N(0.06 * j) + len(s_)] += s_[:len(out) - N(0.06 * j)]
    d = dzwoneczki(1.2, 4, 33)[:len(out)]
    out[:len(d)] += d
    return out


def sting_lowcy():
    out = np.zeros(N(3.0))
    for j, m in enumerate((45, 50, 53)):
        s = piano(m, 0.35 if j < 2 else 2.0, 0.6)
        out[N(0.3 * j):N(0.3 * j) + len(s)] += s[:len(out) - N(0.3 * j)]
    return out


def syk(sec):
    n = N(sec)
    t = tt(n)
    return _szum(n, 3000, 9000, 28) * (0.6 + 0.4 * np.sin(2 * math.pi * 11 * t)) * np.sin(np.pi * t / sec) * 0.12


def wiadro():
    t = tt(N(0.5))
    return sum(a * np.sin(2 * math.pi * f * t) * np.exp(-t / d) for f, a, d in ((640, 1, 0.2), (1130, 0.6, 0.12), (1790, 0.3, 0.08))) * 0.15 + thud(0.5) * 0.2


def lanie(sec):
    n = N(sec)
    t = tt(n)
    return _szum(n, 400, 3000, 29) * (0.7 + 0.3 * np.sin(2 * math.pi * 9 * t)) * np.sin(np.pi * t / sec) ** 0.5 * 0.12


def drut():
    sec = 0.7
    t = tt(N(sec))
    return np.sin(2 * math.pi * (1900 + 200 * np.sin(2 * math.pi * 7 * t)) * t) * np.sin(np.pi * t / sec) * 0.05


def metal():
    out = np.zeros(N(0.35))
    for d, f in ((0, 1500), (0.15, 2200)):
        s = knock(f, 0.08) * 0.35
        out[N(d):N(d) + len(s)] += s
    return out


def zamek():
    """Przeładowanie karabinu: zgrzyt zamka i dwa trzaski."""
    out = np.zeros(N(0.5))
    out[N(0.05):N(0.25)] += _szum(N(0.2), 1500, 6000, 30) * 0.12
    for d, f in ((0.0, 1500), (0.27, 2200)):
        s = knock(f, 0.08) * 0.5
        out[N(d):N(d) + len(s)] += s
    return out


def krzaki():
    n = N(0.7)
    t = tt(n)
    return _szum(n, 1000, 6000, 31) * (0.5 + 0.5 * np.sin(2 * math.pi * 17 * t)) * env(n, 0.03, 0.3) * 0.3


def lomot():
    out = np.concatenate([thud(0.5) * 0.9, np.zeros(N(0.3))])
    c = coin(0.6) * 0.5
    out[N(0.05):N(0.05) + len(c)] += c[:len(out) - N(0.05)]
    return out


def szuflada():
    n = N(0.6)
    out = _szum(n, 300, 2000, 32) * env(n, 0.05, 0.25) * 0.25
    out[N(0.4):N(0.4) + N(0.2)] += thud(0.2) * 0.4
    return out


def stuk():
    return knock(300, 0.15) * 0.45


def teczka():
    n = N(0.4)
    return _szum(n, 200, 2000, 33) * env(n, 0.005, 0.06) * 0.4 + np.concatenate([thud(0.3) * 0.3, np.zeros(N(0.1))])[:n]


def kubek():
    return knock(900, 0.1) * 0.4 + np.concatenate([coin(0.6) * 0.15])[:N(0.1)]


def krzeslo():
    sec = 0.5
    t = tt(N(sec))
    return band(_sweep(150, 230, sec, tuple((k, 1 / k) for k in range(1, 12))), 300, 2500) * (np.sin(2 * math.pi * 30 * t) > 0) * np.sin(np.pi * t / sec) * 0.05


def dzwonek():
    t = tt(N(1.6))
    return sum(a * np.sin(2 * math.pi * f * t) * np.exp(-t / d) for f, a, d in ((2093, 1, 0.9), (5650, 0.35, 0.4), (4186, 0.2, 0.5))) * 0.14


def dzwon(f=196):
    t = tt(N(5.0))
    return sum(a * np.sin(2 * math.pi * f * k * t) * np.exp(-t / d) for k, a, d in ((0.5, 0.5, 4), (1, 1, 3), (1.19, 0.6, 2.2), (1.5, 0.4, 1.6), (2.0, 0.5, 1.2), (2.66, 0.2, 0.8))) * 0.12


def dzwony(sec):
    out = np.zeros(N(sec + 5))
    k, j = 0.0, 0
    while k < sec:
        s = band(dzwon((392, 523, 440)[j % 3]), 100, 2500) * 0.35
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 1.1
        j += 1
    return out[:N(sec)] * np.clip((sec - tt(N(sec))) / 1.0, 0, 1)


def zgniot():
    n = N(0.7)
    out = np.zeros(n)
    r = _r(34)
    for _ in range(60):
        i = int(r.uniform(0, n - N(0.01)))
        out[i:i + N(0.01)] += _szum(N(0.01), 1000, 8000, int(i)) * r.uniform(0.05, 0.2)
    return out


def komary(sec):
    n = N(sec)
    t = tt(n)
    f = 610 + 40 * np.sin(2 * math.pi * 0.7 * t) + 15 * np.sin(2 * math.pi * 9 * t)
    ph = 2 * math.pi * np.cumsum(f) / SR
    return sum(np.sin(k * ph) / k for k in (1, 2, 3)) * (0.3 + 0.7 * np.sin(2 * math.pi * 0.23 * t) ** 2) * 0.012


def klaps_reka():
    n = N(0.15)
    return _szum(n, 800, 5000, 35) * env(n, 0.001, 0.015) * 0.5


def lewarek(sec):
    out = np.zeros(N(sec))
    k = 0.0
    while k < sec - 0.05:
        s = knock(1200, 0.05) * 0.3
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 0.16
    return out


def papierek(sec):
    out = np.zeros(N(sec))
    k = 0.5
    while k < sec - 0.7:
        s = zgniot() * 0.35
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 2.2
    return out


def zwir(sec):
    n = N(sec)
    out = _szum(n, 80, 600, 36) * 0.06
    r = _r(37)
    for _ in range(int(sec * 120)):
        i = int(r.uniform(0, n - N(0.005)))
        out[i:i + N(0.005)] += _szum(N(0.005), 1000, 5000, i % 997) * r.uniform(0.02, 0.08)
    return out * np.clip((sec - tt(n)) / 0.5, 0, 1)


def zgrzyt(sec):
    n = N(sec)
    t = tt(n)
    x = _szum(n, 300, 3000, 38) * 0.15 + band(np.sign(np.sin(2 * math.pi * (380 + 30 * np.sin(2 * math.pi * 3 * t)) * t)), 300, 2000) * 0.04
    return x * np.sin(np.pi * t / sec) ** 0.5


def nozyczki():
    out = np.zeros(N(0.4))
    for d in (0.0, 0.16):
        s = _s(_szum(N(0.08), 3000, 9000, 39) * env(N(0.08), 0.005, 0.03) * 0.3, knock(3200, 0.05) * 0.2)
        out[N(d):N(d) + len(s)] += s
    return out


def tlum(sec):
    """Szuranie tłumu (bez głosów)."""
    n = N(sec)
    out = _szum(n, 200, 1500, 40) * 0.03
    r = _r(41)
    for _ in range(int(sec * 9)):
        s = knock(r.uniform(300, 500), 0.1) * r.uniform(0.04, 0.09)
        i = int(r.uniform(0, n - len(s)))
        out[i:i + len(s)] += s
    return out


def rekawiczka():
    n = N(0.12)
    return _szum(n, 800, 6000, 42) * env(n, 0.001, 0.02) * 0.35


def karuzela(sec):
    out = np.zeros(N(sec))
    k = 0.3
    while k < sec - 0.6:
        s = krzeslo() * 0.6
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 2.4
    return out


def podlewanie(sec):
    n = N(sec)
    t = tt(n)
    out = _szum(n, 2000, 8000, 43) * 0.04
    r = _r(44)
    for _ in range(int(sec * 30)):
        i = int(r.uniform(0, n - N(0.02)))
        out[i:i + N(0.02)] += np.sin(2 * math.pi * r.uniform(1500, 3500) * tt(N(0.02))) * np.exp(-tt(N(0.02)) / 0.006) * 0.05
    return out * np.minimum(1, t / 0.3) * np.clip((sec - t) / 0.5, 0, 1)


def szum_ekranu(sec):
    n = N(sec)
    t = tt(n)
    return _szum(n, 500, 8000, 45) * (0.5 + 0.5 * (np.sin(2 * math.pi * 12 * t) > 0)) * 0.08


def chip_start():
    out = np.zeros(N(0.7))
    for j, m in enumerate((60, 64, 67, 72, 76, 79, 84)):
        s = chip(m, 0.07, 0.8, 0.5)
        out[N(0.07 * j):N(0.07 * j) + len(s)] += s[:len(out) - N(0.07 * j)]
    return out * 1.6


def gwizdanie(sec):
    """Gwizdana melodyjka (♪): czysty ton z wibrato, bez szumu głosu."""
    out = np.zeros(N(sec))
    nuty = ((79, 0.3), (76, 0.3), (79, 0.3), (81, 0.6), (79, 0.3), (76, 0.3), (72, 0.9), (74, 0.3), (76, 0.3), (79, 0.6))
    k = 0.0
    for m, d in nuty:
        if k > sec - d:
            break
        t = tt(N(d))
        f = mtof(m) * (1 + 0.006 * np.sin(2 * math.pi * 6 * t))
        x = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.minimum(1, t / 0.03) * np.clip((d - t) / 0.05, 0, 1) * 0.06
        out[N(k):N(k) + len(x)] += x[:len(out) - N(k)]
        k += d
    return out


def skrzyp(sec):
    out = np.zeros(N(sec))
    k = 0.2
    while k < sec - 0.6:
        s = krzeslo() * 0.7
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 0.8
    return out


def nalewanie(sec):
    n = N(sec)
    t = tt(n)
    x = _szum(n, 500, 3000, 46) * 0.08 + np.sin(2 * math.pi * (400 + 600 * t / sec) * t) * 0.01
    return x * np.sin(np.pi * t / sec) ** 0.4


def mieszanie(sec):
    out = np.zeros(N(sec))
    k = 0.1
    while k < sec - 0.3:
        s = coin(0.3) * 0.25
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 0.36
    return out


def ziew():
    return slide(True, 1.1) * 0.8


def brr():
    t = tt(N(0.9))
    return (np.sin(2 * math.pi * 98 * t) + 0.5 * np.sin(2 * math.pi * 196 * t)) * (0.5 + 0.5 * np.sin(2 * math.pi * 28 * t)) * np.sin(np.pi * t / 0.9) * 0.08


def zegar(sec):
    out = np.zeros(N(sec))
    k, j = 0.0, 0
    while k < sec:
        s = tyk(0.5, 2600 if j % 2 == 0 else 2150)
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 0.5
        j += 1
    return out


def prasa(sec):
    """Maszyna rotacyjna: łoskot w rytmie wałków i szum papieru."""
    n = N(sec)
    out = _szum(n, 300, 4000, 47) * 0.04
    k = 0.0
    while k < sec:
        for d, f, g in ((0, 120, 0.55), (0.22, 180, 0.3)):
            s = knock(f, 0.2) * g + _szum(N(0.2), 600, 3000, int(k * 10)) * env(N(0.2), 0.002, 0.04) * 0.15
            if N(k + d) < n:
                out[N(k + d):N(k + d) + len(s)] += s[:n - N(k + d)]
        k += 0.45
    return out * np.minimum(1, tt(n) / 0.3)


def projektor(sec):
    n = N(sec)
    t = tt(n)
    return (_szum(n, 1000, 5000, 48) * (np.sin(2 * math.pi * 24 * t) > 0.6) * 0.05 + np.sin(2 * math.pi * 120 * t) * 0.006)


def kola(sec):
    out = np.zeros(N(sec))
    k, d = 0.0, 0.08
    while k < sec:
        s = knock(1500, 0.03) * 0.15
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += d
        d *= 1.04
    return out


def brodzenie(sec):
    out = np.zeros(N(sec + 1.3))
    k = 0.0
    while k < sec:
        s = splash(1.2) * 0.35
        out[N(k):N(k) + len(s)] += s
        k += 0.7
    return out[:N(sec)]


def woda(sec):
    n = N(sec)
    return band(RNG.normal(0, 1, n), 200, 3000) * 0.07 * (0.6 + 0.4 * np.sin(2 * math.pi * tt(n) / 2.3) ** 2) * np.minimum(1, tt(n) / 0.5)


def bujak(sec):
    out = np.zeros(N(sec))
    k = 0.0
    while k < sec - 0.4:
        s = krzeslo() * 0.8
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += 0.95
    return out


def kopanie(sec):
    out = np.zeros(N(sec))
    k = 0.0
    while k < sec - 0.3:
        s = _szum(N(0.25), 300, 3000, int(k * 100)) * env(N(0.25), 0.01, 0.08) * 0.2
        out[N(k):N(k) + len(s)] += s
        k += 0.35
    return out


def silnik_jalowy(sec):
    n = N(sec)
    t = tt(n)
    ph = 2 * math.pi * 26 * t
    return (sum(np.sin(k * ph) / k for k in range(1, 7)) * 0.02 + _szum(n, 80, 600, 49) * 0.01) * np.minimum(1, t / 0.5)


# ---------- głos człowieka z modelu mowy (wytyczne 1.14), bez głosu reżysera ----------
# glosy.py → dzwiek_probki/<rodzaj>_N.wav (Chatterbox Turbo na referencjach z syntetycznych głosów Kokoro); kolejne użycia
# biorą kolejne próbki. Bez próbek — cisza i ostrzeżenie (nigdy szum udający człowieka).
PROBKI = HERE / "dzwiek_probki"
_GLOSY, _ILE = {}, {}


def _probki(rodzaj):
    if os.environ.get("BEZ_GLOSOW") == "1":  # wersja bez głosów (zanim reżyser zatwierdzi próbkę głosów)
        return []
    if rodzaj not in _GLOSY:
        _GLOSY[rodzaj] = []
        for f in sorted(PROBKI.glob(f"{rodzaj}_*.wav"), key=lambda f: int(f.stem.rsplit("_", 1)[1])):
            with wave.open(str(f)) as w:
                x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
            _GLOSY[rodzaj].append(x / (np.abs(x).max() + 1e-9))
        if not _GLOSY[rodzaj]:
            print(f"UWAGA: brak próbek {rodzaj}_*.wav w {PROBKI} (glosy.py) — w tym miejscu cisza", flush=True)
    return _GLOSY[rodzaj]


def glos(rodzaj, g=0.5):
    pr_ = _probki(rodzaj)
    if not pr_:
        return np.zeros(N(0.1))
    n = _ILE.get(rodzaj, 0)
    _ILE[rodzaj] = n + 1
    return pr_[n % len(pr_)] * g


def _sala(x, mokro=0.35):
    """Pogłos sali (kilka odbić) i pasmo jak z drugiego planu."""
    y = band(np.concatenate([x, np.zeros(N(0.4))]), 180, 3500)
    out = y.copy()
    for d, g in ((0.023, 0.5), (0.041, 0.4), (0.067, 0.32), (0.11, 0.22), (0.17, 0.15)):
        i = N(d)
        out[i:] += y[:len(y) - i] * g * mokro / 0.5
    return out


def gwar(sec, gestosc=2.2, g=0.16):
    """Gwar tłumu: krótkie zdania różnymi głosami, gęsto i stłumione — słychać ludzi, nie słowa."""
    pr_ = _probki("gwar")
    n = N(sec)
    out = np.zeros(n + N(6))
    if not pr_:
        return np.zeros(n)
    r = _r(61 + int(sec * 10))
    for _ in range(int(sec * gestosc)):
        x = pr_[int(r.integers(len(pr_)))] * r.uniform(0.5, 1.0)
        i = int(r.uniform(-0.5 * len(x), n))
        a, b = max(0, i), min(len(out), i + len(x))
        out[a:b] += x[a - i:b - i]
    out = _sala(out[:n], 0.45)[:n]
    t = tt(n)
    return out / (np.abs(out).max() + 1e-9) * g * np.minimum(1, t / 0.6) * np.clip((sec - t) / 0.8, 0, 1)


def smiech_tlum():
    """Widownia się śmieje: kilka śmiechów naraz, z pogłosem sali."""
    pr_ = _probki("smiech_m")
    out = np.zeros(N(4.0))
    r = _r(62)
    for j, x in enumerate(pr_):
        i = N(r.uniform(0, 0.45))
        out[i:i + len(x)] += x[:len(out) - i] * r.uniform(0.35, 0.6)
    return _sala(out, 0.5)[:N(4.0)] / (np.abs(out).max() + 1e-9) * 0.55


def wiwat_tlum(sec):
    pr_ = _probki("wiwat")
    n = N(sec)
    out = np.zeros(n + N(4))
    r = _r(63)
    for _ in range(int(sec * 1.4)) if pr_ else ():
        x = pr_[int(r.integers(len(pr_)))] * r.uniform(0.4, 0.8)
        i = int(r.uniform(0, max(1, n - N(1.0))))
        out[i:i + len(x)] += x[:len(out) - i]
    return _sala(out[:n], 0.5)[:n] / (np.abs(out).max() + 1e-9) * 0.3 * np.clip((sec - tt(n)) / 1.0, 0, 1)


def kaszel_silnika():
    """Gag 13: Ford gaśnie — trzy niskie kaszlnięcia silnika i pyknięcie z rury."""
    n = N(0.6)
    t = tt(n)
    out = np.zeros(n)
    r = np.random.default_rng(1301)
    for i, c in enumerate((0.0, 0.15, 0.31)):
        j, m = N(c), N(0.13)
        seg = band(r.normal(0, 1, m), 45, 480) * np.exp(-tt(m) / 0.045) * (1.0 - 0.25 * i)
        seg += np.sin(2 * math.pi * (58 - 6 * i) * tt(m)) * np.exp(-tt(m) / 0.06) * 0.9
        out[j:j + m] += seg[:n - j]
    out += band(r.normal(0, 1, n), 300, 2600) * np.exp(-((t - 0.47) / 0.05) ** 2) * 0.35
    return out / (np.abs(out).max() + 1e-9) * 0.7


def zapalka():
    """Gag 25: pocieranie zapałki o draskę i krótki płomień."""
    n = N(0.6)
    t = tt(n)
    r = np.random.default_rng(2501)
    drask = band(r.normal(0, 1, n), 2200, 9000) * np.clip(t / 0.02, 0, 1) * np.exp(-np.clip(t - 0.03, 0, None) / 0.05) * (t < 0.16)
    plomien = band(r.normal(0, 1, n), 250, 1800) * np.clip((t - 0.12) / 0.04, 0, 1) * np.exp(-np.clip(t - 0.16, 0, None) / 0.18)
    out = drask * 0.8 + plomien * 0.6
    return out / (np.abs(out).max() + 1e-9) * 0.55


def kot():
    """Rozzłoszczony kot poza kadrem (marker reżysera 21.11, ujęcie 18: „dźwięk kota, bo dostał tym papierem”): „mrrrAAAU!”
    — ton z harmonicznymi, wysokość w górę i w dół, formant przechodzi i→a→u, na końcu krótkie syknięcie."""
    sec = 0.8
    n, t = N(sec), tt(N(sec))
    f0 = np.interp(t, [0, 0.1, 0.32, 0.6, sec], [430, 760, 900, 640, 380]) * (1 + 0.025 * np.sin(2 * math.pi * 9 * t))
    ph = 2 * math.pi * np.cumsum(f0) / SR
    F1 = np.interp(t, [0, 0.15, 0.45, sec], [600, 1250, 1000, 520])
    x = np.zeros(n)
    for k in range(1, 12):
        a = np.exp(-((k * f0 - F1) / 380.0) ** 2) + 0.35 * np.exp(-((k * f0 - 2.6 * F1) / 600.0) ** 2) + 0.05
        x += a * np.sin(k * ph) / k ** 0.3
    x *= np.minimum(1, t / 0.05) * np.clip((sec - 0.08 - t) / 0.25, 0, 1) ** 0.7
    x += np.concatenate([np.zeros(N(0.55)), _szum(n - N(0.55), 2500, 8000, 77) * np.exp(-tt(n - N(0.55)) / 0.08) * 0.5])
    return x / (np.abs(x).max() + 1e-9) * 0.7




def swierszcze(sec):
    """Świerszcze nocą — od chwili, w której zapada noc (tło miejsca liczy noc dla całego ujęcia, ujęcia 20–21 mają dzień i noc)."""
    n = N(sec)
    r = _r(int(sec * 100) + 7)
    x = np.zeros(n)
    for _ in range(int(sec * 2.2)):
        L = N(0.35)
        i = int(r.uniform(0, max(1, n - L)))
        x[i:i + L] += np.sin(2 * math.pi * r.uniform(4200, 4800) * tt(L)) * (np.sin(2 * math.pi * 28 * tt(L)) > 0) * 0.016
    t = tt(n)
    return x * np.minimum(1, t / 0.8) * np.clip((sec - t) / 0.4, 0, 1)


def pew():
    """Strzał w grze 8-bit: krótki zjazd prostokątnej fali z wysoka w dół (pikselowe kule, ujęcie 117)."""
    n = N(0.16)
    t = tt(n)
    f = 1800 * (300 / 1800) ** (t / 0.16)
    ph = 2 * math.pi * np.cumsum(f) / SR
    return np.sign(np.sin(ph)) * np.exp(-t / 0.08) * 0.1


def deszcz(sec):
    """Deszcz przy słońcu (ujęcie 112): szum kropli z pojedynczymi pacnięciami, wchodzi i wychodzi łagodnie."""
    n = N(sec)
    t = tt(n)
    r = _r(int(sec * 10) + 3)
    x = band(r.normal(0, 1, n), 900, 7000) * 0.05
    for _ in range(int(sec * 14)):
        L = N(0.03)
        i = int(r.uniform(0, max(1, n - L)))
        x[i:i + L] += band(r.normal(0, 1, L), 2000, 8000) * env(L, 0.001, 0.01) * r.uniform(0.05, 0.15)
    return x * np.minimum(1, t / 1.2) * np.clip((sec - t) / 0.6, 0, 1)


def tada():
    """Mała fanfara „ta-da!” (ukłon Bonnie na podium): dwa akordy blachy."""
    a = sum(blacha(m, 0.14, 0.5) for m in (67, 72, 76))
    b = sum(blacha(m, 0.7, 0.6) for m in (72, 76, 79))
    return np.concatenate([a, np.zeros(N(0.04)), b]) * 0.8


KROTKIE = {
    "tab": tab_snd, "podpis": podpis_snd, "zawieszka": zawieszka_snd, "stempel": stempel, "nitka": nitka, "wahwah": wahwah,
    "wahwah_k": lambda: wahwah(True), "smiech_p": smiech_p, "klakson": klakson, "beep": beep, "beep2": lambda: beep(2), "pisk": pisk,
    "szklo": szklo, "krach": krach, "boom": boom, "strzal": strzal, "strzal_cien": lambda: strzal(True), "flesz": flesz,
    "aparat": aparat, "drzwi": drzwi, "kajdanki": kajdanki, "kasa": kasa, "indyk": indyk, "osiol": osiol, "gwizdek": gwizdek,
    "skrzydla": skrzydla, "boing": boing, "boing_m": lambda: boing(True), "gwiazdka": lambda: dzwoneczki(0.6, 4, 50),
    "brama_hit": brama_hit, "chop": chop, "cios": lambda: np.concatenate([whoosh(0.3, 600, 4000) * 0.6, thud(0.5)]), "kula": lambda: knock(220, 0.15) * 0.45,
    "trzepot": trzepot, "saks": saks_riff, "karty": karty, "klik": klik, "plask": plask, "slide_down": lambda: slide(True),
    "slide_up": lambda: slide(False, 0.45), "sting": sting, "sting_t": sting_tajemnica, "sting_l": sting_lowcy, "wiadro": wiadro,
    "drut": drut, "metal": metal, "zamek": zamek, "krzaki": krzaki, "lomot": lomot, "szuflada": szuflada, "stuk": stuk,
    "teczka": teczka, "kubek": kubek, "krzeslo": krzeslo, "dzwonek": dzwonek, "dzwon": lambda: band(dzwon(110), 60, 3000) * 0.9,
    "zgniot": zgniot, "klaps_reka": klaps_reka, "nozyczki": nozyczki, "rekawiczka": rekawiczka, "chip_start": chip_start,
    "ziew": ziew, "brr": brr, "pytanie": lambda: slide(False, 0.35) * 0.8, "pff": lambda: knock(500, 0.08) * 0.4,
    "whoosh": whoosh, "thud": thud, "knock": knock, "coin": coin, "splash": splash, "plusk": lambda: splash(0.8) * 0.8,
    "kurtyna_z": kurtyna_zasuwa, "kurtyna_r": kurtyna_rozsuwa, "klaps": klaps, "skok": lambda: thud(0.3) * 0.5,
    "papier": lambda: whoosh(0.5, 1200, 7000) * 0.6, "strona": lambda: whoosh(1.4, 500, 6000) * 0.9,
    "kaszel_silnika": kaszel_silnika, "werbel_fx": lambda: werbel(0.9) * 1.3, "zapalka": zapalka, "kot": kot, "tada": tada, "pew": pew,
}
DLUGIE = {
    "ogien": fire, "woda": woda, "brodzenie": brodzenie, "bloto": bloto, "pisanie": pisanie, "oklaski": oklaski, "brama": brama,
    "lanie": lanie, "syk": syk, "dzwony": dzwony, "komary": komary, "lewarek": lewarek, "papierek": papierek, "zwir": zwir,
    "zgrzyt": zgrzyt, "tlum": tlum, "karuzela": karuzela, "podlewanie": podlewanie, "szum_ekranu": szum_ekranu,
    "gwizdanie": gwizdanie, "skrzyp": skrzyp, "nalewanie": nalewanie, "mieszanie": mieszanie, "zegar": zegar, "prasa": prasa,
    "projektor": projektor, "kola": kola, "bujak": bujak, "kopanie": kopanie, "silnik_jalowy": silnik_jalowy, "kopyta": hooves,
    "olowek": lambda s: pisanie(s, 0.07), "swierszcze": swierszcze, "deszcz": deszcz, "gwar": gwar, "gwar_cichy": lambda s: gwar(s, 1.4, 0.09), "wiwat": wiwat_tlum, "gwiazdki": lambda s: dzwoneczki(s, int(s * 4), 51),
}



# =====================================================================================================================
# BUFFETT: dźwięki, których „Bonnie and Clyde” nie miało (synteza; bez głosów ludzi)
# =====================================================================================================================

def telefon(sec=1.1):
    """Dzwonek telefonu biurowego: młoteczek bije w dwa dzwonki 20 razy na sekundę, dwa „brrr” z przerwą."""
    n = N(sec)
    t = tt(n)
    nosna = np.sin(2 * math.pi * 1180 * t) + 0.7 * np.sin(2 * math.pi * 1490 * t) + 0.25 * np.sin(2 * math.pi * 2950 * t)
    x = nosna * np.exp(-((t * 20) % 1) * 4.0) * ((t % 0.55) < 0.38) * np.clip((sec - t) / 0.05, 0, 1)
    return band(x, 600, 6000) * 0.15


def ticker(sec):
    """Taśma tickera giełdowego: szybkie, nierówne stuknięcia czcionki i szelest wysuwanego papieru."""
    n = N(sec)
    out = _szum(n, 2000, 7000, 81) * 0.006
    r = _r(82)
    k = 0.0
    while k < sec - 0.05:
        s = knock(r.uniform(2200, 2800), 0.03) * r.uniform(0.05, 0.09)
        i = N(k)
        out[i:i + len(s)] += s[:n - i]
        k += r.uniform(0.05, 0.13)
    return out * np.minimum(1, tt(n) / 0.1)


def krosna(sec, g=1.0):
    """Krosna tkackie: czółenko klaszcze tam i z powrotem, bijak dobija wątek, pod spodem warkot hali."""
    n = N(sec)
    out = band(_r(84).normal(0, 1, n), 60, 300) * 0.02
    k, j = 0.0, 0
    while k < sec:
        s = _s(knock(820 if j % 2 else 760, 0.06) * 0.2, knock(140, 0.15) * 0.25)
        i = N(k)
        out[i:i + len(s)] += s[:n - i]
        k += 0.42
        j += 1
    t = tt(n)
    return out * np.minimum(1, t / 0.3) * np.clip((sec - t) / 0.15, 0, 1) * g


def tasma(sec):
    """Taśmociąg fabryki czekoladek: niski szum silnika, wałki stukają co 0,6 s."""
    n = N(sec)
    t = tt(n)
    x = (np.sin(2 * math.pi * 55 * t) + 0.5 * np.sin(2 * math.pi * 110 * t)) * 0.012 + band(_r(85).normal(0, 1, n), 200, 1200) * 0.012
    k = 0.0
    while k < sec:
        s = knock(380, 0.08) * 0.08
        i = N(k)
        x[i:i + len(s)] += s[:n - i]
        k += 0.6
    return x * np.minimum(1, t / 0.3)


def czajnik(sec=1.6):
    """Gwizdek czajnika: syk pary przechodzi w przenikliwy gwizd (dwa tony, drżenie)."""
    n = N(sec)
    t = tt(n)
    f = 1650 + 250 * np.minimum(1, t / 0.5) + 15 * np.sin(2 * math.pi * 7 * t)
    ph = 2 * math.pi * np.cumsum(f) / SR
    ton = (np.sin(ph) + 0.4 * np.sin(ph * 1.19)) * np.clip((t - 0.1) / 0.4, 0, 1)
    para = _szum(n, 2500, 8000, 86) * 0.5
    return (ton * 0.6 + para * 0.4) * np.minimum(1, t / 0.15) * np.clip((sec - t) / 0.25, 0, 1) * 0.12


def fajerwerk(seed=0):
    """Fajerwerk u sąsiada, za ścianą: świst w górę, głuchy wybuch, trzaski iskier."""
    r = _r(90 + seed)
    out = np.zeros(N(1.6))
    gw = _sweep(900, 2200, 0.35) * np.linspace(0.2, 1, N(0.35)) * 0.04
    out[:len(gw)] += gw
    b = _s(thud(0.6) * 0.5, _szum(N(0.3), 200, 3000, 91 + seed) * np.exp(-tt(N(0.3)) / 0.04) * 0.3)
    out[N(0.35):N(0.35) + len(b)] += b
    for _ in range(18):
        L = N(0.02)
        i = N(0.45 + r.uniform(0, 0.9))
        out[i:i + L] += _szum(L, 2000, 8000, int(r.integers(1000))) * env(L, 0.001, 0.008) * r.uniform(0.05, 0.12)
    return band(out, 80, 3500)


def otwieranie():
    """Butelka coli: kapsel odskakuje (klik metalu), syk gazu."""
    n = N(0.7)
    t = tt(n)
    out = _szum(n, 3000, 9000, 87) * np.exp(-t / 0.18) * 0.25
    kl = knock(2600, 0.05) * 0.35
    out[:len(kl)] += kl
    return out


def brzdek(f=3100):
    """Szkło o szkło: butelki stukają się, butelka staje na blacie."""
    t = tt(N(0.5))
    return (np.sin(2 * math.pi * f * t) + 0.5 * np.sin(2 * math.pi * f * 2.71 * t) + 0.3 * np.sin(2 * math.pi * f * 1.53 * t)) * np.exp(-t / 0.09) * 0.12


def butelki():
    """Skrzynka butelek: kilka stuknięć szkła w różnej wysokości."""
    out = np.zeros(N(0.8))
    r = _r(89)
    for j in range(5):
        s = brzdek(r.uniform(2600, 3600)) * r.uniform(0.5, 1.0)
        i = N(0.06 * j + r.uniform(0, 0.04))
        out[i:i + len(s)] += s[:len(out) - i]
    return out


def monety():
    """Garść monet sypie się na ladę: kilkanaście brzdęków w nierównym rytmie."""
    out = np.zeros(N(1.4))
    r = _r(92)
    for j in range(14):
        s = coin(0.5) * r.uniform(0.25, 0.6)
        i = N(r.uniform(0, 0.45) + 0.02 * j)
        out[i:i + len(s)] += s[:len(out) - i]
    return out


def pociag(sec=2.5):
    """Malutki pociąg na nitce: gwizdek parowozu i sapanie pary (cztery „czuch” na sekundę)."""
    n = N(sec)
    t = tt(n)
    out = np.zeros(n)
    k = 0.3
    while k < sec:
        s = _szum(N(0.12), 300, 3000, int(k * 100)) * env(N(0.12), 0.005, 0.05) * 0.12
        i = N(k)
        out[i:i + len(s)] += s[:n - i]
        k += 0.25
    L = N(0.5)
    tl = tt(L)
    gw = (np.sin(2 * math.pi * 880 * tl) + 0.8 * np.sin(2 * math.pi * 1110 * tl)) * env(L, 0.03, 1.0) * np.clip((0.5 - tl) / 0.1, 0, 1) * 0.04
    out[:L] += gw[:n]
    return out * np.minimum(1, t / 0.2) * np.clip((sec - t) / 0.4, 0, 1)


def alarm(sec=1.4):
    """Alarm limuzyny „WEE-OO!”: dwa tony na zmianę."""
    n = N(sec)
    t = tt(n)
    f = np.where((t * 2.5) % 1 < 0.5, 1250.0, 880.0)
    ph = 2 * math.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * 0.5 + np.sin(ph) * 0.5
    return band(x, 500, 4000) * np.minimum(1, t / 0.02) * np.clip((sec - t) / 0.05, 0, 1) * 0.18  # jak klakson (puenta gagu)


def kreda():
    """Kreda stuka o tablicę i lekko skrzypi."""
    n = N(0.12)
    return _s(knock(1900, 0.04) * 0.3, _szum(n, 3000, 8000, 93) * env(n, 0.002, 0.04) * 0.12)


def pies(stary=False):
    """Szczeknięcie psa „hau-hau” (synteza tonu z formantem, nie głos człowieka); stary pies — niżej, ciszej, raz."""
    out = np.zeros(N(0.6))
    for j, d in enumerate((0.0,) if stary else (0.0, 0.2)):
        sec = 0.13
        n, t = N(sec), tt(N(sec))
        f0 = np.interp(t, [0, 0.03, sec], [260, 420, 300]) * (0.8 if stary else 1.0)
        ph = 2 * math.pi * np.cumsum(f0) / SR
        x = np.zeros(n)
        for k in range(1, 14):
            x += (np.exp(-((k * f0 - 900) / 400.0) ** 2) + 0.3 * np.exp(-((k * f0 - 2200) / 600.0) ** 2) + 0.05) * np.sin(k * ph) / k ** 0.3
        x += _szum(n, 800, 4000, 94 + j) * 0.4
        x *= np.minimum(1, t / 0.01) * np.clip((sec - t) / 0.06, 0, 1)
        i = N(d)
        out[i:i + n] += x / (np.abs(x).max() + 1e-9) * (0.32 if stary else 0.42)
    return out


def ryk():
    """Pomruk niedźwiedzia na ringu: niski, chropawy ton z formantem i szumem (synteza)."""
    sec = 1.1
    n, t = N(sec), tt(N(sec))
    f0 = np.interp(t, [0, 0.2, 0.7, sec], [70, 110, 95, 60]) * (1 + 0.06 * np.sin(2 * math.pi * 23 * t))
    ph = 2 * math.pi * np.cumsum(f0) / SR
    x = sum(np.sin(k * ph) * (np.exp(-((k * f0 - 500) / 250.0) ** 2) + 0.1) / k ** 0.2 for k in range(1, 30))
    x = x / (np.abs(x).max() + 1e-9) + _szum(n, 150, 1500, 95) * 0.5
    return x * np.minimum(1, t / 0.08) * np.clip((sec - t) / 0.3, 0, 1) * 0.3


def iskra():
    """Iskry spod dłuta: krótki trzask i syczące drobinki."""
    n = N(0.35)
    t = tt(n)
    r = _r(96)
    x = np.zeros(n)
    for _ in range(14):
        L = N(0.008)
        i = int(r.uniform(0, n - L))
        x[i:i + L] += _szum(L, 4000, 9000, int(r.integers(1000))) * r.uniform(0.1, 0.25)
    return x * np.exp(-t / 0.15)


def buch():
    """Komin bucha czarnym kłębem i „kaszle”: głuchy puf z szumem (bez głosu)."""
    n = N(0.45)
    return _s(thud(0.4) * 0.45, _szum(n, 120, 1500, 97) * env(n, 0.01, 0.12) * 0.35)


def flipper():
    """Flipper ożywa: trzy szybkie dzwonki lampek i sprężyna kulki."""
    out = np.zeros(N(1.0))
    for j, f in enumerate((1568, 2093, 2637)):
        t = tt(N(0.4))
        s = (np.sin(2 * math.pi * f * t) + 0.3 * np.sin(2 * math.pi * 2 * f * t)) * np.exp(-t / 0.12) * 0.15
        out[N(0.09 * j):N(0.09 * j) + len(s)] += s
    b = boing(True) * 0.6
    out[N(0.35):N(0.35) + len(b)] += b[:len(out) - N(0.35)]
    return out


def klucze():
    """Pęk kluczy: kilka cienkich brzdęków metalu."""
    out = np.zeros(N(0.7))
    r = _r(98)
    for j in range(6):
        t = tt(N(0.3))
        f = r.uniform(3800, 6000)
        s = np.sin(2 * math.pi * f * t) * np.exp(-t / 0.05) * r.uniform(0.04, 0.08)
        i = N(0.05 * j + r.uniform(0, 0.03))
        out[i:i + len(s)] += s[:len(out) - i]
    return out + _szum(len(out), 3000, 9000, 99) * env(len(out), 0.005, 0.15) * 0.05


def pyk():
    """Mały „pyk”: pęka bąbelek, czekoladka znika w ustach."""
    t = tt(N(0.12))
    f = 900 * np.exp(-t / 0.03) + 300
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t / 0.03) * 0.22


def bulgot(sec=1.4):
    """Cola wypełnia sylwetkę jak termometr: bąbelki w górę, ciche bulgotanie."""
    n = N(sec)
    out = np.zeros(n)
    r = _r(100)
    for _ in range(int(sec * 14)):
        s = pyk() * r.uniform(0.15, 0.4)
        i = int(r.uniform(0, max(1, n - len(s))))
        out[i:i + len(s)] += s
    return out + _szum(n, 1500, 6000, 101) * 0.015


def wozek(sec):
    """Wózek na kółkach (sklepowy, z flipperem, z akcjami): grzechot kółek i piskliwa oś."""
    n = N(sec)
    t = tt(n)
    out = _szum(n, 600, 3000, 102) * (0.5 + 0.5 * np.sin(2 * math.pi * 13 * t)) * 0.025
    k = 0.0
    r = _r(103)
    while k < sec:
        s = knock(r.uniform(900, 1300), 0.03) * 0.08
        i = N(k)
        out[i:i + len(s)] += s[:n - i]
        k += r.uniform(0.07, 0.12)
    out += _sweep(1900, 2100, sec) * (np.sin(2 * math.pi * 1.6 * t) > 0.7) * 0.01
    return out * np.minimum(1, t / 0.1) * np.clip((sec - t) / 0.15, 0, 1) * 2.0


def wozek_el(sec):
    """Elektryczny wózek pani B: buczenie silniczka rośnie z prędkością, kółka cicho szurają."""
    n = N(sec)
    t = tt(n)
    f = 180 + 60 * np.minimum(1, t / 0.6)
    ph = 2 * math.pi * np.cumsum(f) / SR
    x = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * 0.05 + _szum(n, 300, 1500, 104) * 0.02
    return x * np.minimum(1, t / 0.15) * np.clip((sec - t) / 0.2, 0, 1)


def rower(sec):
    """Rower: łańcuch i wolnobieg cyka, opony szumią po bruku."""
    n = N(sec)
    t = tt(n)
    out = _szum(n, 300, 1800, 105) * 0.024
    k = 0.0
    while k < sec:
        s = knock(3000, 0.015) * 0.12
        i = N(k)
        out[i:i + len(s)] += s[:n - i]
        k += 0.09
    return out * np.minimum(1, t / 0.15) * np.clip((sec - t) / 0.2, 0, 1)


def osa(sec):
    """Osa krąży nad skrzynką: brzęczenie, które przybliża się i oddala."""
    n = N(sec)
    t = tt(n)
    f = 210 + 25 * np.sin(2 * math.pi * 0.7 * t)
    ph = 2 * math.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 10))
    g = 0.5 + 0.5 * np.sin(2 * math.pi * 0.35 * t) ** 2
    return band(x, 300, 4000) * g * np.minimum(1, t / 0.5) * np.clip((sec - t) / 0.5, 0, 1) * 0.024


def zegar_szybko(sec):
    """Zegar pędzi (cztery godziny w sekundę): tykanie coraz gęściej."""
    out = np.zeros(N(sec))
    k, d, j = 0.0, 0.18, 0
    while k < sec:
        s = tyk(0.45, 2600 if j % 2 == 0 else 2150)
        out[N(k):N(k) + len(s)] += s[:len(out) - N(k)]
        k += d
        d = max(0.045, d * 0.86)
        j += 1
    return out


def snieg():
    """Skrzypnięcie śniegu w rękawiczkach (lepienie śnieżki)."""
    n = N(0.35)
    t = tt(n)
    return _szum(n, 1500, 6000, 106) * (0.5 + 0.5 * np.sin(2 * math.pi * 40 * t)) * env(n, 0.02, 0.15) * 0.18


def toczenie(sec):
    """Śnieżka toczy się w dół: niski chrzęst, który rośnie razem z kulą."""
    n = N(sec)
    t = tt(n)
    ros = np.minimum(1, t / sec) ** 0.7
    szum = _r(107).normal(0, 1, n)
    x = (band(szum, 60, 600) + band(szum, 600, 1400) * (1 - ros)) * (0.075 + 0.125 * ros)  # mała kula chrzęści wyżej, duża dudni
    x += _szum(n, 1500, 5000, 108) * (0.5 + 0.5 * np.sin(2 * math.pi * 6 * t)) * 0.012
    return x * np.minimum(1, t / 0.2) * np.clip((sec - t) / 0.3, 0, 1)


def dzwonek_ring():
    """Dzwonek bokserski na ringu."""
    t = tt(N(1.2))
    return sum(a * np.sin(2 * math.pi * f * t) * np.exp(-t / d) for f, a, d in ((1320, 1, 0.6), (3560, 0.4, 0.3), (2210, 0.3, 0.4))) * 0.16


NOWE = set()  # Buffett: cały dźwięk filmu idzie najpierw do reżysera jako próbka (zasada „nowy rodzaj dźwięku → próbka”)
NOWE_ZATWIERDZONE = set()

KROTKIE.update({
    "telefon": telefon, "czajnik_k": lambda: czajnik(1.2), "fajerwerk": fajerwerk, "fajerwerk2": lambda: fajerwerk(1),
    "fajerwerk3": lambda: fajerwerk(2), "otwieranie": otwieranie, "brzdek": brzdek, "butelki": butelki, "monety": monety,
    "alarm": alarm, "kreda": kreda, "pies": pies, "pies_m": lambda: pies(True), "ryk": ryk, "iskra": iskra, "buch": buch,
    "flipper": flipper, "klucze": klucze, "pyk": pyk, "snieg": snieg, "dzwonek_ring": dzwonek_ring,
    "dzwonek2": lambda: _s(dzwonek(), np.concatenate([np.zeros(N(0.22)), dzwonek()])),
    "trzask": lambda: crack(0.2) * 0.45, "gwozdz": lambda: _s(knock(900, 0.1) * 0.6, metal() * 0.5),
})
DLUGIE.update({
    "ticker": ticker, "krosna": krosna, "tasma": tasma, "czajnik": czajnik, "pociag": pociag, "alarm_d": alarm, "bulgot": bulgot,
    "wozek": wozek, "wozek_el": wozek_el, "rower": rower, "osa": osa, "zegar_szybko": zegar_szybko, "toczenie": toczenie,
})

# Dźwięk napisu na nitce (scena.podpis) według tekstu; daty i miejsca — zawieszka, imiona — podpis, okrzyki — swój dźwięk.
PODPIS_DZWIEK = {"WOOF!": "pies", "woof.": "pies_m", "WEE-OO! WEE-OO!": "alarm", "SPLAT!": "plusk", "SELL! SELL! SELL!": "tab",
                 "OH!": "pytanie", "HONK!": "klakson", "DING-DING!": "dzwonek2", "DING!": "dzwonek", "?": "pytanie", "AW!": "boing_m",
                 "FLOAT": "tab", "$5 BILLION": "kasa", "$3 BILLION": "kasa", "$2.61": "coin", "$3.17": "coin"}


def podpis_dzwiek(txt):
    if txt in PODPIS_DZWIEK:
        return PODPIS_DZWIEK[txt]
    return "zawieszka" if any(c.isdigit() for c in txt) else "podpis"  # „Omaha, 1936”, „1967” — zawieszka; imię — podpis


# Dźwięk błysku (scena.blysk) według ujęcia: pieczątka, kreda, iskra, gwiazdka; None — dźwięk robi napis albo zdarzenie.
BLYSK = {"cola_butelki": "gwiazdka", "akcje2": "gwiazdka", "cierpliwosc": "trzask", "podatki": "stempel", "flipper": None,
         "odrzucony": "stempel", "odmowa": "stempel", "dyplom": "gwozdz",
         "graham": lambda r: "kreda" if r < 100 else "gwiazdka"}

# Tło miejsca na ujęcie (rodzaj z tlo()); None — bez tła (zapowiedź: same uderzenia).
TLO = {"tytul": "gielda", "b_panika": "gielda", "b_banki": "gielda", "b_zakupy": "gielda", "b_miliardy": "gielda",
       "b_dom": "noc_ulica", "b_sniadanie": "ulica", "b_pytanie": "ogrod", "b_why": "ogrod",
       "cola": "upal", "cola_butelki": "upal", "akcje": "maklerzy", "akcje_spadek": "maklerzy", "akcje2": "maklerzy",
       "cierpliwosc": "maklerzy", "gazety": "swit", "gazeciarz": "swit", "podatki": "kuchnia", "flipper": "fryzjer",
       "harvard": "biuro_zegar", "odrzucony": "biuro_zegar", "columbia": "aula", "przyjety": "aula", "graham": "aula",
       "geico_drzwi": "zima", "zamkniete": "zima", "wozny": "zima", "szoste_pietro": "biuro_zegar", "za_darmo": "gabinet",
       "odmowa": "gabinet", "carnegie": "sala", "dyplom": "biuro", "spolka": "pokoj", "sto_dolarow": "pokoj", "dom_b": "ogrod",
       "cena_znasz": "ogrod", "berkshire": "fabryka", "niedopalek": "fabryka", "stanton": "gabinet_mlyn", "umowa": "gabinet_mlyn",
       "list": "biuro", "dluto": "gabinet_mlyn", "wscieklosc": "biuro", "przejecie": "gabinet_mlyn", "m200": "gabinet_mlyn",
       "tonie": "gabinet_mlyn", "mlyn_traci": "fabryka", "float": "biuro", "beczka": "biuro", "munger": "restauracja",
       "wspaniale": "restauracja", "sees": "czekolada", "czekoladki": "czekolada", "post": "drukarnia", "pani_b": "hala",
       "grizzly": "arena", "koniec_mlyna": "pusta_hala", "cola88": "biuro_ticker", "cwierc": "biuro_ticker",
       "naprzeciwko": "ulica", "kupil_tez": "ulica", "geico96": "ulica", "oracle": "arena", "tysiace": "arena",
       "rozdaje_b": "pokoj_zima", "jeden_procent": "pokoj_zima", "najbogatszy_b": "noc_ulica", "zostal": "noc_ulica",
       "krzeslo": "pusta_sala", "architekt": "pusta_sala", "przekazanie": "pokoj", "smierc": "pusta_sala", "kula": "zima",
       "zbocze": "zima", "b_koniec": "zima_cicho", "obraczki": "zima_cicho"}

# =====================================================================================================================
# ZDARZENIA RĘCZNE (sekunda od początku ujęcia w rytmie akcji, dźwięk, głośność — albo czas trwania dla dźwięków długich).
# Chwile z kodu ujęć: słowo lektora (ujecia_a.sl), gag po kwestii (ujecia_a.po_kw) i stałe gagów — dźwięk trafia w klatkę.
# =====================================================================================================================
import ujecia_a as UA  # noqa: E402


def sl(k, slowo, d=0.0, n=1):
    return UA.sl(k, slowo, n) + d


def pk(k, d=0.0):
    return UA.po_kw(k, d)


ZDARZENIA = {
    "tytul": [(0.1, "kurtyna_r", 1.0), (sl("tytul", "money"), "papier", 0.35), (sl("tytul", "money", 0.3), "papier", 0.25)],
    "b_panika": [(1.8, "thud", 0.35), (1.85, "papier", 0.5), (2.05, "papier", 0.35)],
    "b_banki": [(sl("b_banki", "banks"), "drut", 0.5), (sl("b_banki", "collapsing", -0.2), "krach", 0.6),
                (sl("b_banki", "collapsing"), "lomot", 0.8), (sl("b_banki", "selling"), "papier", 0.6),
                (pk("b_banki", 0.1) + 0.28, "thud", 0.5)],
    "b_zakupy": [(sl("b_zakupy", "old"), "wozek", 2.6), (sl("b_zakupy", "omaha"), "boing_m", 0.5), (sl("b_zakupy", "omaha", 0.3), "boing_m", 0.4),
                 (sl("b_zakupy", "opposite"), "whoosh", 0.4)],
    "b_miliardy": [(0.0, "wozek", 4.0), (sl("b_miliardy", "five", 0.35), "thud", 0.7), (sl("b_miliardy", "three", 0.35), "thud", 0.7),
                   (sl("b_miliardy", "three", 0.45), "skrzyp", 0.8)],
    "b_dom": [(sl("b_dom", "1958"), "papier", 0.3), (sl("b_dom", "thirty"), "slide_up", 0.4), (sl("b_dom", "thirty", 0.25), "thud", 0.3),
              (pk("b_dom", 0.05) + 0.1, "zamek", 0.4), (pk("b_dom", 0.05) + 0.38, "drzwi", 0.8), (pk("b_dom", 0.05) + 0.4, "metal", 0.5)],
    "b_sniadanie": [(0.0, "silnik_jalowy", 8.6)] + [(sl("b_sniadanie", "two", 0.2 + 0.18 * j), "coin", 0.45) for j in range(3)]
                   + [(sl("b_sniadanie", "three", 0.3), "coin", 0.6), (pk("b_sniadanie", 0.15), "slide_up", 0.5),
                      (pk("b_sniadanie", 0.15) + 0.38, "boing_m", 0.4), (pk("b_sniadanie", 0.15) + 0.5, "klik", 0.25),
                      (pk("b_sniadanie", 0.15) + 0.72, "klik", 0.25)],
    "b_pytanie": [(3.0, "skrzyp", 0.5), (3.8, "drzwi", 0.6), (sl("b_pytanie", "bought"), "slide_up", 0.6),
                  (sl("b_pytanie", "give"), "whoosh", 0.4), (sl("b_pytanie", "give", 0.3), "whoosh", 0.3)],
    "b_why": [(0.0, "podlewanie", 3.1), (sl("b_why", "why"), "sting_t", 0.6)],
    "cola": [(0.0, "osa", 4.6), (sl("cola", "at", -0.1), "dzwonek", 0.35), (sl("cola", "business", 0.2), "butelki", 0.7)],
    "cola_butelki": [(0.0, "osa", 7.9), (sl("cola_butelki", "bought", 0.3), "butelki", 0.5), (sl("cola_butelki", "sold"), "butelki", 0.3),
                     (sl("cola_butelki", "one", 0.1), "coin", 0.8), (pk("cola_butelki", 0.15) + 0.6, "papier", 0.25)],
    "akcje": [(sl("akcje", "eleven", 0.1), "monety", 1.0)] + [(sl("akcje", "first", 0.2 + 0.25 * j), "coin", 0.2) for j in range(3)],
    "akcje_spadek": [(sl("akcje_spadek", "almost"), "olowek", 0.8), (sl("akcje_spadek", "price"), "olowek", 0.5),
                     (sl("akcje_spadek", "fell", 0.2), "slide_down", 0.4), (pk("akcje_spadek", 0.1) + 0.2, "stuk", 0.5),
                     (pk("akcje_spadek", 0.1) + 0.42, "stuk", 0.4), (pk("akcje_spadek", 0.1) + 0.55, "wahwah_k", 0.4)],
    "akcje2": [(sl("akcje2", "sold", 0.2), "monety", 0.6)] + [(sl("akcje2", "shot", 0.15 * j), "kreda", 0.4) for j in range(8)]
              + [(pk("akcje2", 0.1), "skrzyp", 0.5), (pk("akcje2", 0.1) + 0.15, "slide_down", 0.6), (pk("akcje2", 0.1) + 0.7, "thud", 0.6)],
    "cierpliwosc": [(sl("cierpliwosc", "lesson"), "olowek", 0.8), (sl("cierpliwosc", "patience"), "olowek", 0.3),
                    (sl("cierpliwosc", "patience", 0.3), "olowek", 0.3)],
    "gazety": [(0.2, "syk", 1.5), (sl("gazety", "father"), "pociag", 2.5)],
    "gazeciarz": [(sl("gazeciarz", "delivered"), "rower", 3.4)] + [(sl("gazeciarz", "delivered", 0.3 + 0.3 * j), "plask", 0.4) for j in range(3)],
    "podatki": [(sl("podatki", "fourteen", 0.3), "krzeslo", 0.5), (sl("podatki", "bicycle"), "rower", 1.2)],
    "flipper": [(sl("flipper", "friend"), "wozek", 1.4),  # dzwonek drzwi zakładu: napis „DING!” (podsłuch) (sl("flipper", "pinball"), "flipper", 0.8),
                (pk("flipper", 0.1), "boing_m", 0.5)],
    "harvard": [(sl("harvard", "nineteen", 0.3), "krzeslo", 0.5), (sl("harvard", "applied", 0.2), "teczka", 0.8),
                (sl("harvard", "harvard"), "papier", 0.4)],
    "odrzucony": [(sl("odrzucony", "ten", 0.1), "klik", 0.6), (sl("odrzucony", "ten", 0.4), "teczka", 0.6),
                  (sl("odrzucony", "rejected", 0.05), "boing", 0.9), (sl("odrzucony", "rejected", 0.1), "whoosh", 0.6),
                  (sl("odrzucony", "rejected", 0.65), "lomot", 0.6), (sl("odrzucony", "rejected", 0.7), "papier", 0.5)],
    "przyjety": [(sl("przyjety", "got", -0.1), "drzwi", 0.6), (sl("przyjety", "got", 0.15), "skrzyp", 0.4),
                 (sl("przyjety", "got", 0.5), "krzeslo", 0.4)],
    "graham": [(sl("graham", "dollar", 0.2), "klik", 0.4), (sl("graham", "forty", 0.2), "coin", 0.4), (sl("graham", "cents"), "kreda", 0.5),
               (sl("graham", "margin", 0.4), "silnik_jalowy", 1.2)],
    "geico_drzwi": [(0.3, "papier", 0.4), (sl("geico_drzwi", "train"), "pociag", 2.5)],
    "zamkniete": [(sl("zamkniete", "door", 0.1 + 0.25 * j), "zamek", 0.6) for j in range(3)] + [(pk("zamkniete", 0.25) + 0.9, "klik", 0.2)],
    "wozny": [(sl("wozny", "pounded", 0.18 * j), "lomot", 0.6) for j in range(4)]
             + [(sl("wozny", "janitor"), "skrzyp", 0.8), (3.3, "drzwi", 0.7)],
    "szoste_pietro": [(sl("szoste_pietro", "talked", 0.2), "papier", 0.4), (sl("szoste_pietro", "four"), "zegar_szybko", 1.2),
                      (pk("szoste_pietro", 0.25) + 0.12, "slide_down", 0.3)],
    "za_darmo": [(sl("za_darmo", "graduating", -0.1), "drzwi", 0.5), (sl("za_darmo", "free"), "plask", 0.35)],
    "odmowa": [(sl("odmowa", "said", 0.1), "papier", 0.3), (pk("odmowa", 0.25), "boing_m", 0.4)],
    "carnegie": [(sl("carnegie", "terrified", 0.12 * j), "stuk", 0.25) for j in range(6)]
                + [(sl("carnegie", "hundred", 0.05), "nitka", 0.6), (sl("carnegie", "hundred", 0.6), "papier", 0.3),
                   (pk("carnegie") + 0.12, "trzepot", 0.6), (pk("carnegie") + 0.34, "skrzydla", 0.6)],
    "dyplom": [(sl("dyplom", "office"), "klik", 0.3), (sl("dyplom", "wall"), "szuflada", 0.6), (pk("dyplom") + 0.45, "lomot", 0.5)],
    "spolka": [(sl("spolka", "1956"), "drzwi", 0.5)] + [(sl("spolka", "partnership", 0.2 + 0.2 * j), "papier", 0.3) for j in range(4)]
              + [(sl("spolka", "family"), "papier", 0.3)],
    "sto_dolarow": [(sl("sto_dolarow", "put"), "papier", 0.3), (sl("sto_dolarow", "hundred", 0.2), "papier", 0.3),
                    (pk("sto_dolarow") + 0.3, "slide_down", 0.3), (pk("sto_dolarow") + 0.48, "plask", 0.6)],
    "dom_b": [(sl("dom_b", "five", 0.3), "thud", 0.3), (sl("dom_b", "five", 0.5), "papier", 0.3), (sl("dom_b", "omaha", 0.6), "skrzyp", 1.5)],
    "cena_znasz": [(sl("cena_znasz", "already"), "olowek", 0.8), (sl("cena_znasz", "price", 0.15), "thud", 0.6),
                   (pk("cena_znasz") + 0.16, "papier", 0.3), (pk("cena_znasz") + 0.36, "klucze", 0.6)],
    "berkshire": [(sl("berkshire", "struggling"), "lomot", 0.4), (sl("berkshire", "struggling", 0.1), "skrzyp", 1.0),
                  (sl("berkshire", "berkshire"), "skrzyp", 0.8), (sl("berkshire", "berkshire", 0.3), "metal", 0.3),
                  (pk("berkshire", 0.3) - 0.3, "metal", 0.3), (pk("berkshire", 0.3) + 0.3, "stuk", 0.7),
                  (pk("berkshire", 0.3) + 0.32, "boing_m", 0.4)],
    "niedopalek": [(sl("niedopalek", "free", 0.2), "syk", 0.5)] + [(sl("niedopalek", "puff", 0.4 + 0.25 * j), "pff", 0.4) for j in range(3)]
                  + [(sl("niedopalek", "throw"), "whoosh", 0.3)] + [(pk("niedopalek", 0.3) + 0.26 * j, "buch", 0.8) for j in range(3)],
    "stanton": [(sl("stanton", "shares"), "teczka", 0.5)],
    "umowa": [(sl("umowa", "eleven"), "stuk", 0.6), (sl("umowa", "fine", 0.3), "krzeslo", 0.5), (sl("umowa", "deal", 0.2), "zgniot", 0.8),
              (pk("umowa", 0.05), "trzepot", 0.4)],
    "list": [(sl("list", "written"), "metal", 0.35), (sl("list", "written", 0.05), "papier", 0.4), (sl("list", "arrived", 0.1), "papier", 0.5)],
    "dluto": [(sl("dluto", "chiseled"), "metal", 0.9), (sl("dluto", "chiseled", 0.02), "iskra", 1.0), (sl("dluto", "eighth", 0.1), "coin", 0.4),
              (sl("dluto", "dollar", 0.4), "papier", 0.3), (pk("dluto", 0.1) + 0.15, "plask", 0.25), (pk("dluto", 0.1) + 0.4, "plask", 0.25),
              (pk("dluto", 0.1) + 0.55, "pff", 0.3)],
    "wscieklosc": [(0.2, "coin", 0.5), (sl("wscieklosc", "mad"), "syk", 1.0), (sl("wscieklosc", "mad", 0.2), "zgniot", 0.6),
                   (pk("wscieklosc", 0.2), "czajnik", 1.6)],
    "przejecie": [(0.1, "drzwi", 0.5)] + [(sl("przejecie", "more", 0.1 * j), "papier", 0.25) for j in range(6)]
                 + [(sl("przejecie", "took", 0.3), "krzeslo", 0.4), (sl("przejecie", "control"), "skrzyp", 0.8), (sl("przejecie", "fired"), "whoosh", 0.6),
                    (sl("przejecie", "fired", 0.15), "boing", 0.6), (pk("przejecie", 0.28) + 0.16, "coin", 0.6)],
    "m200": [(sl("m200", "decades", 0.34 + 0.2 * j), "papier", 0.2) for j in range(5)]
            + [(sl("m200", "two", 0.16), "zgniot", 0.8), (sl("m200", "two", 0.28), "thud", 0.4), (pk("m200", 0.33) + 0.2, "slide_up", 0.3)],
    "tonie": [(sl("tonie", "sinking"), "skrzyp", 1.5), (sl("tonie", "sinking", 0.2), "zgrzyt", 1.0), (sl("tonie", "dragging", 0.2), "slide_down", 0.6),
              (sl("tonie", "dragging", 0.8), "thud", 0.6)],
    "mlyn_traci": [(sl("mlyn_traci", "took"), "monety", 1.0), (sl("mlyn_traci", "took", 0.4), "monety", 0.7)]
                  + [(sl("mlyn_traci", "losing", 0.3 * j), "klik", 0.3) for j in range(4)]
                  + [(pk("mlyn_traci", 0.05) + 0.15 * j, "coin", 0.2) for j in range(6)] + [(pk("mlyn_traci", 0.05) + 1.0, "skrzydla", 0.5)],
    "float": [(0.3, "telefon", 0.8), (sl("float", "insurance", 0.4), "monety", 0.5), (pk("float", 0.1), "slide_up", 0.4),
              (pk("float", 0.1) + 0.4, "plask", 0.5)],
    "beczka": [(0.6, "telefon", 0.6), (4.2, "telefon", 0.5)] + [(sl("beczka", "customers", 0.3 * j), "coin", 0.4) for j in range(4)]
              + [(sl("beczka", "years", 0.4 * j), "coin", 0.3) for j in range(3)] + [(sl("beczka", "invested"), "wiadro", 0.7),
                                                                                    (pk("beczka", 0.1) + 0.3, "monety", 0.6)],
    "munger": [(sl("munger", "charlie", 0.3), "krzeslo", 0.4), (sl("munger", "cigar", 0.4), "syk", 0.4)],
    "wspaniale": [(sl("wspaniale", "wonderful"), "papier", 0.4), (pk("wspaniale", 0.35) + 0.28, "tab", 0.8)],
    "sees": [(sl("sees", "see"), "lanie", 1.5)],
    "czekoladki": [(sl("czekoladki", "chocolate", 0.3 * j), "stuk", 0.25) for j in range(3)]
                  + [(sl("czekoladki", "paying"), "monety", 0.8), (sl("czekoladki", "paying", 0.4), "monety", 0.6)]
                  + [(pk("czekoladki", 0.1) + 0.35 * j, "pyk", 0.6) for j in range(3)],
    "post": [(sl("post", "1973"), "plask", 0.5), (sl("post", "washington"), "papier", 0.4), (sl("post", "delivered"), "rower", 2.0),
             (sl("post", "delivered"), "dzwonek", 0.35)],
    "pani_b": [(sl("pani_b", "rose", -0.2), "wozek_el", 2.0), (sl("pani_b", "handshake", 0.2), "zgniot", 0.8),
               (pk("pani_b", 0.2), "trzepot", 0.4)],
    "grizzly": [(sl("grizzly", "wrote", d), "dzwonek_ring", 0.6) for d in (0.0, 0.13, 0.26)]
               + [(sl("grizzly", "grizzlies"), "ryk", 0.8), (sl("grizzly", "mrs", -0.3), "wozek_el", 1.5), (sl("grizzly", "mrs", 0.5), "whoosh", 0.4),
                  (sl("grizzly", "mrs", 0.7), "boing", 0.5), (pk("grizzly", 0.25), "dzwonek_ring", 0.8), (pk("grizzly", 0.25) + 0.13, "dzwonek_ring", 0.7)],
    "koniec_mlyna": [(0.0, "krosna", sl("koniec_mlyna", "shut", 0.1)), (sl("koniec_mlyna", "shut"), "metal", 0.9),
                     (sl("koniec_mlyna", "shut", 0.05), "lomot", 0.6)] + [(sl("koniec_mlyna", "shut", 0.3 + 0.25 * j), "klik", 0.35) for j in range(4)]
                    + [(pk("koniec_mlyna", 0.3) - 0.3, "skrzyp", 1.0), (pk("koniec_mlyna", 0.3), "zgrzyt", 0.6)],
    "cola88": [(sl("cola88", "1988", 0.2), "butelki", 0.7), (sl("cola88", "coca"), "ticker", 1.5), (sl("cola88", "sold", -0.2), "drzwi", 0.5),
               (sl("cola88", "six", 0.2), "brzdek", 0.4), (pk("cola88", 0.14), "otwieranie", 0.9), (pk("cola88", 0.14) + 0.06, "otwieranie", 0.7),
               (pk("cola88", 0.14) + 0.4, "brzdek", 0.9)],
    "cwierc": [(sl("cwierc", "five", 0.12 * j), "brzdek", 0.3) for j in range(5)] + [(sl("cwierc", "one"), "bulgot", 1.5),
                                                                                    (pk("cwierc", 0.08) + 0.5, "pyk", 0.7)],
    "naprzeciwko": [(0.2, "wozek_el", 1.5), (sl("naprzeciwko", "quit", 0.2), "drzwi", 1.0), (sl("naprzeciwko", "rival"), "slide_up", 0.5),
                    (sl("naprzeciwko", "store", 0.2), "thud", 0.5)],
    "kupil_tez": [(sl("kupil_tez", "too"), "papier", 0.4), (pk("kupil_tez"), "wozek_el", 0.8)],
    "geico96": [(0.4 + 1.6 * j, "trzepot", 0.25) for j in range(4)] + [(sl("geico96", "that"), "strona", 0.6), (pk("geico96", 0.1), "tada", 0.5)],
    "oracle": [(sl("oracle", "oracle", 0.5), "gwiazdka", 0.5)],
    "tysiace": [(sl("tysiace", "thousands"), "tlum", 2.0), (sl("tysiace", "answer", 0.5), "tab", 0.7), (sl("tysiace", "hours"), "zegar_szybko", 1.0),
                (pk("tysiace", 0.1) + 0.14, "otwieranie", 0.8), (pk("tysiace", 0.1) + 0.46, "brzdek", 0.6)],
    "rozdaje_b": [(0.0, "olowek", 1.0), (sl("rozdaje_b", "pledged"), "olowek", 1.2), (sl("rozdaje_b", "charity"), "wozek", 1.6)],
    "jeden_procent": [(sl("jeden_procent", "reason", 0.2), "klik", 0.3), (pk("jeden_procent", 0.05) + 0.66, "szuflada", 0.5),
                      (pk("jeden_procent", 0.05) + 0.8, "brzdek", 0.3), (pk("jeden_procent", 0.05) + 1.12, "szuflada", 0.6)],
    "najbogatszy_b": [(sl("najbogatszy_b", "forbes", 0.4), "plask", 0.6), (sl("najbogatszy_b", "richest"), "slide_up", 0.8),
                      (sl("najbogatszy_b", "richest", 0.2), "skrzyp", 1.2), (sl("najbogatszy_b", "world"), "skrzyp", 0.8)],
    "zostal": [(sl("zostal", "stayed", 0.5), "drzwi", 0.6)] + [(pk("zostal", 0.06) + dt - 0.35, k_, 0.7) for dt, k_ in
                                                               ((0.0, "fajerwerk"), (0.18, "fajerwerk2"), (0.36, "fajerwerk3"))]
              + [(pk("zostal", 0.06) + 0.2, "klik", 0.4)],
    "przekazanie": [(sl("przekazanie", "new"), "fajerwerk", 0.3), (sl("przekazanie", "new", 0.5), "fajerwerk2", 0.25),
                    (sl("przekazanie", "ninety", 0.3), "krzeslo", 0.4), (sl("przekazanie", "ninety", 0.8), "papier", 0.3),
                    (sl("przekazanie", "handed"), "szuflada", 0.5), (sl("przekazanie", "handed", 0.3), "klucze", 0.6),
                    (sl("przekazanie", "greg"), "klucze", 0.5), (pk("przekazanie"), "brzdek", 0.4), (pk("przekazanie") + 0.14, "papier", 0.2)],
    "kula": [(sl("kula", "once", 0.2), "snieg", 0.8), (sl("kula", "once", 0.7), "snieg", 0.6), (sl("kula", "snowball"), "snieg", 0.6)],
    "zbocze": [(sl("zbocze", "wet", 0.3), "snieg", 0.6), (sl("zbocze", "really"), "toczenie", 2.2)],
    "b_koniec": [(sl("b_koniec", "that"), "toczenie", 1.0), (sl("b_koniec", "third", 0.15), "thud", 0.5), (sl("b_koniec", "ever"), "klik", 0.35)],
    "obraczki": [(sl("obraczki", "wedding"), "gwiazdka", 0.6)],
}
# Zapowiedź: każde cięcie akcentuje uderzenie (jak w zwiastunie), pierwsze mocniej.
for _k in ("zap_dom", "zap_pies", "zap_katapulta", "zap_dluto", "zap_hak", "zap_beczka", "zap_grizzly", "zap_flipper", "zap_czekoladki", "zap_kula"):
    ZDARZENIA.setdefault(_k, []).append((0.0, "boom", 0.55))
ZDARZENIA["zap_dom"].append((0.0, "whoosh", 0.6))

# Puenta gagu (chwila, w której gag „siada” w rysunku) — muzyka robi tam przystanek.
GAG_PUENTA = {"b_banki": pk("b_banki", 0.1) + 0.28, "b_dom": pk("b_dom", 0.05) + 0.38, "b_sniadanie": pk("b_sniadanie", 0.15) + 0.38,
              "cola_butelki": pk("cola_butelki", 0.15) + 0.45, "akcje_spadek": pk("akcje_spadek", 0.1) + 0.3, "akcje2": pk("akcje2", 0.1) + 0.7,
              "cierpliwosc": pk("cierpliwosc", 0.1), "gazeciarz": pk("gazeciarz", 0.3) + 0.05, "podatki": pk("podatki", 0.1) + 0.1,
              "flipper": pk("flipper", 0.1) + 0.62, "odrzucony": sl("odrzucony", "rejected", 0.65), "przyjety": pk("przyjety", 0.2) + 0.12,
              "graham": pk("graham", 0.25), "zamkniete": pk("zamkniete", 0.25) + 0.55, "szoste_pietro": pk("szoste_pietro", 0.25),
              "odmowa": pk("odmowa", 0.25), "dyplom": pk("dyplom") + 0.45, "sto_dolarow": pk("sto_dolarow") + 0.48,
              "cena_znasz": pk("cena_znasz") + 0.36, "berkshire": pk("berkshire", 0.3) + 0.3, "niedopalek": pk("niedopalek", 0.3),
              "umowa": pk("umowa", 0.05) + 0.2, "dluto": pk("dluto", 0.1) + 0.4, "wscieklosc": pk("wscieklosc", 0.2),
              "przejecie": pk("przejecie", 0.28) + 0.16, "m200": pk("m200", 0.33) + 0.45, "mlyn_traci": pk("mlyn_traci", 0.05) + 0.3,
              "float": pk("float", 0.1) + 0.4, "beczka": pk("beczka", 0.1) + 0.3, "wspaniale": pk("wspaniale", 0.35) + 0.28,
              "czekoladki": pk("czekoladki", 0.1) + 0.35, "post": pk("post") + 0.3, "pani_b": pk("pani_b", 0.2),
              "grizzly": pk("grizzly", 0.25), "koniec_mlyna": pk("koniec_mlyna", 0.3), "cola88": pk("cola88", 0.14) + 0.4,
              "cwierc": pk("cwierc", 0.08) + 0.5, "geico96": pk("geico96", 0.1), "tysiace": pk("tysiace", 0.1) + 0.46,
              "jeden_procent": pk("jeden_procent", 0.05) + 1.12, "zostal": pk("zostal", 0.06) + 0.2, "przekazanie": pk("przekazanie") + 0.14}
# Cisza przed „Rejected”: krzesło wystrzeliwuje studenta w ciszy, muzyka wraca głośniej.
CISZA["odrzucony"] = (sl("odrzucony", "rejected", -0.55), sl("odrzucony", "rejected", 0.05), True)
# Cisza przed tabliczką „$200,000,000,000” (szczyt aktu II: najgorsza decyzja), muzyka wraca z uderzeniem tabliczki.
CISZA["m200"] = (sl("m200", "two-hundred-billion-dollar", -0.55), sl("m200", "two-hundred-billion-dollar", 0.05), True)
# Cisza przed chłopcem z 1936 w drzwiach (szczyt aktu III: pętla coli się domyka), muzyka wraca głośniej z nim.
CISZA["cola88"] = (sl("cola88", "sold", -0.55), sl("cola88", "sold", 0.05), True)

SKAN_DT = 0.08
EFEKTY_DB = 3.0   # Buffett: efekty o 3 dB głośniej (cel z Podręcznika: ok. −26 dB w pliku; zapowiedź i szczyty najgłośniej)
TLO_G = 1.6       # tło miejsc +4 dB: przy −45…−55 dB ginęło pod efektami



def skan():
    """Przegląd filmu z podsłuchem funkcji ujęć Buffetta: auta (sedan, limuzyny, auto z kartonami), lalki (uklad_wb.lalka),
    napisy na nitce (scena.podpis), błyski (scena.blysk), rekwizyty na nitkach (zestaw.hang)."""
    import render as R
    import scena
    import ujecia_a as A
    import ujecia_b as B
    import uklad_wb as K
    import zestaw_wb as J
    S = {"t": 0.0, "i": 0, "na": {}, "nl": {}}
    auta, lalki, jedno, IDS = {}, {}, {}, {}

    def zrodlo(i):
        k = R.KOL[i]
        return R.WYCINEK[k][0] if k in R.WYCINEK else k

    def pierwszy(klucz, at, kind):
        a, b = R.SCENES[S["i"]][:2]
        if kind and klucz not in jedno and a - 0.01 <= at < b:  # skrót: tylko to, co dzieje się w jego oknie
            jedno[klucz] = (at, kind, S["i"])

    def chwila(t, t0):
        """Chwila filmu dla zdarzenia w sekundzie t0 akcji ujęcia (t — czas akcji w tej klatce). Skrót (WYCINEK) gra akcję
        oryginału bez przełożenia; zwykłe ujęcie przez render.czas_ujecia."""
        i = S["i"]
        if R.KOL[i] in R.WYCINEK:
            return S["t"] - t + t0
        return R.SCENES[i][0] + R.czas_ujecia(i, t0)

    def w_auto(orig, h):
        def f(st, t, x, *a, **kw):
            nazwa = (orig.__name__, kw.get("nazwa", ""))
            n = S["na"].get(nazwa, 0)
            S["na"][nazwa] = n + 1
            ident = IDS.setdefault((S["i"], nazwa, n), len(IDS))  # silniki(): klucz (ujęcie, numer toru)
            auta.setdefault((S["i"], ident), []).append((S["t"], x, h, "auto", None))
            return orig(st, t, x, *a, **kw)
        return f

    def w_lalka(orig):
        def f(st, t, nazwa, key, x, h=300, **kw):
            if not kw.get("siedzi") and kw.get("rzad") not in ("za autem", "w aucie") and kw.get("sink", 0) < 0.3:
                n = S["nl"].get(nazwa, 0)
                S["nl"][nazwa] = n + 1
                lalki.setdefault((S["i"], nazwa, n), []).append((S["t"], x, h))
            return orig(st, t, nazwa, key, x, h, **kw)
        return f

    def w_blysk(st, x, y, p, t, t0, r=260, kolor=(1.0, 0.9, 0.6), dl=0.12):
        kind = BLYSK.get(zrodlo(S["i"]), "iskra")
        kind = kind(r) if callable(kind) else kind
        pierwszy(("b", S["i"], round(t0, 2)), chwila(t, t0), kind)  # błysk jedzie z obiektem — liczy się chwila, nie miejsce

    def w_podpis(w, t, txt, x, y, t0, dur=2.8):
        if t0 >= 0:  # napis przeniesiony z poprzedniego ujęcia (t0 < 0) już zabrzmiał
            tekst = "#" if str(txt).isdigit() else str(txt)  # licznik lat zmienia napis co klatkę — to wciąż ten sam napis
            pierwszy(("p", S["i"], round(t0, 2), tekst), chwila(t, t0), podpis_dzwiek(str(txt)))  # napis jedzie z obiektem

    orig_hang = J.hang

    def w_hang(st, spr, x, y, p, k=1.0, t=0.0, seed=1, *a, **kw):
        b = scena.BUDOWA["t"]
        if 0 < k < 0.5 and (b is None or b > 1.8):
            pierwszy(("h", S["i"], seed), S["t"], "nitka")
        return orig_hang(st, spr, x, y, p, k, t, seed, *a, **kw)

    for nazwa, h in (("sedan", A.SEDAN_H), ("limuzyna", A.LIMO_H), ("db_auto", 200)):
        f_ = w_auto(getattr(A, nazwa), h)
        for M in (A, B):
            if hasattr(M, nazwa):
                setattr(M, nazwa, f_)
    for M in (A, B):
        for nazwa, fn in (("blysk", w_blysk), ("podpis", w_podpis)):
            if hasattr(M, nazwa):
                setattr(M, nazwa, fn)
    scena.podpis, scena.blysk = w_podpis, w_blysk
    K.lalka = w_lalka(K.lalka)
    J.hang = w_hang
    starts = [a for a, b, *_ in R.SCENES]
    import bisect
    t = 0.0
    while t < R.DUR:
        i = max(0, bisect.bisect_right(starts, t) - 1)
        S.update(t=t, i=i, na={}, nl={})
        R.uloz(t)
        t += SKAN_DT
    J.hang = orig_hang
    return auta, lalki, jedno


def _gladko(v, k=3):
    if len(v) < k:
        return v
    return np.convolve(v, np.ones(k) / k, mode="same")


def silniki(auta, n):
    """Silnik każdego auta z prędkości na ekranie (wolno: cicho, szybko: wyżej i głośniej); radiowóz z syreną; pisk przy
    gwałtownym hamowaniu."""
    out = np.zeros(n)
    piski = []
    for (i, k), rec in auta.items():
        if len(rec) < 3:
            continue
        ts = np.array([r[0] for r in rec])
        xs = np.array([r[1] for r in rec], float)
        h = rec[0][2]
        rodzaj, napis = rec[0][3], rec[0][4]
        v = np.abs(np.diff(xs)) / np.maximum(np.diff(ts), 1e-3)
        v = np.where(np.diff(ts) > 0.2, 0, v)
        v = _gladko(np.concatenate([v[:1], v]), 4)
        if v.max() < 60:
            continue
        a0, a1 = ts[0], ts[-1] + SKAN_DT
        i0 = N(a0)
        L = min(n - i0, N(a1 - a0))
        if L <= 0:
            continue
        tl = a0 + tt(L)
        s = np.clip(np.interp(tl, ts, v) / 650.0, 0, 1.6)
        f = (30.0 if rodzaj == "auto" else 58.0) * (1 + 0.85 * s)
        ph = 2 * math.pi * np.cumsum(f) / SR
        x = sum(np.sin(k_ * ph + 0.7 * k_) / k_ for k_ in range(1, 8)) + 0.5 * np.sin(0.5 * ph)
        x += _szum(L, 150, 1800, int(i * 10 + k)) * (0.4 + s) * 0.5
        glos = np.clip(s * 2.0, 0, 1) ** 1.5 * (0.13 if rodzaj == "auto" else 0.1) * np.clip(h / 230.0, 0.6, 1.3)
        glos *= np.minimum(1, tt(L) / 0.15) * np.clip((tl[-1] - tl) / 0.15, 0, 1)
        out[i0:i0 + L] += x * glos
        if napis == "SHERIFF":
            fs = 760 + 380 * (0.5 + 0.5 * np.sin(2 * math.pi * tl / 1.4))
            phs = 2 * math.pi * np.cumsum(fs) / SR
            out[i0:i0 + L] += (np.sin(phs) + 0.3 * np.sin(2 * phs)) * np.clip(s * 2, 0, 1) * 0.035
        for j in range(5, len(v)):  # gwałtowne hamowanie
            if v[j - 5] > 520 and v[j] < 140 and (not piski or ts[j] - piski[-1] > 1.5):
                piski.append(ts[j] - 0.3)
    for at in piski:
        s = pisk() * 0.55
        i = N(at)
        out[i:i + len(s)] += s[:n - i]
    return out


def kroki(lalki, n):
    """Drewniane kroki lalek: ruch po scenie stuka w deski teatru, tempo kroku rośnie z prędkością."""
    out = np.zeros(n)
    ile = 0
    for (i, key, nr), rec in lalki.items():
        if len(rec) < 3:
            continue
        ts = np.array([r[0] for r in rec])
        xs = np.array([r[1] for r in rec], float)
        h = rec[0][2]
        v = np.abs(np.diff(xs)) / np.maximum(np.diff(ts), 1e-3)
        v = np.where(np.diff(ts) > 0.2, 0, v)
        faza = 0.0
        r = _r(sum(map(ord, key)) + nr)
        for j, vj in enumerate(v):
            if vj < 55:
                faza = 0.0
                continue
            krok = float(np.clip(0.48 - vj / 1800, 0.22, 0.48))
            faza += SKAN_DT
            if faza >= krok:
                faza -= krok
                s = knock(r.uniform(330, 520), 0.12) * 0.2 * float(np.clip(h / 300.0, 0.5, 1.3))
                a = N(ts[j])
                out[a:a + len(s)] += s[:n - a]
                ile += 1
    print(f"kroki: {ile}")
    return out


def tlo(rodzaj, sec, seed):
    """Tło miejsca Buffetta: giełda (szuranie tłumu, ticker), ulica dniem i nocą, ogród z ptakami, upał z cykadami, świt,
    pokój, biuro z wentylatorem i zegarem, kuchnia z zegarem, zakład fryzjera (nożyczki), sala wykładowa (kreda), zima,
    hala fabryki z krosnami, gabinet prezesa (krosna za szybą), restauracja, taśmociąg, drukarnia, sklep, arena (flesze),
    pusta sala teatru."""
    n = N(sec)
    r = _r(seed)
    t = tt(n)
    slow = np.interp(t, np.linspace(0, sec, max(2, int(sec * 0.5) + 2)), r.uniform(0.4, 1.0, max(2, int(sec * 0.5) + 2)))

    def ptaki(gestosc, g):
        x = np.zeros(n)
        for _ in range(int(sec * gestosc)):
            L = N(r.uniform(0.08, 0.18))
            i = int(r.uniform(0, max(1, n - L)))
            f0 = r.uniform(2600, 4200)
            x[i:i + L] += _sweep(f0, f0 * r.uniform(0.8, 1.3), L / SR) * np.sin(np.pi * tt(L) / (L / SR)) * g
        return x

    def swierszcze_(g):
        x = np.zeros(n)
        for _ in range(int(sec * 1.6)):
            L = N(0.35)
            i = int(r.uniform(0, max(1, n - L)))
            x[i:i + L] += np.sin(2 * math.pi * r.uniform(4200, 4800) * tt(L)) * (np.sin(2 * math.pi * 28 * tt(L)) > 0) * g
        return x

    def co(okres, fn, g):
        """Dźwięk co `okres` s (z lekkim rozrzutem)."""
        x = np.zeros(n)
        k = r.uniform(0.1, okres)
        while k < sec:
            s = fn() * g
            i = N(k)
            x[i:i + len(s)] += s[:n - i]
            k += okres * r.uniform(0.7, 1.3)
        return x

    pokoj = band(r.normal(0, 1, n), 60, 300) * 0.018
    wentylator = np.sin(2 * math.pi * 120 * t) * 0.003 + band(r.normal(0, 1, n), 200, 900) * (0.7 + 0.3 * np.sin(2 * math.pi * 4 * t)) * 0.006
    ulica = band(r.normal(0, 1, n), 60, 400) * 0.03 * (0.7 + 0.3 * slow)
    wiatr = band(r.normal(0, 1, n), 150, 700) * slow * 0.05
    if rodzaj == "gielda":
        x = tlum(sec) * 0.8 + ticker(sec) * 0.4 + band(r.normal(0, 1, n), 80, 500) * 0.012
    elif rodzaj == "noc_ulica":
        x = ulica * 0.6 + swierszcze_(0.010)
    elif rodzaj == "ulica":
        x = ulica + ptaki(0.15, 0.006)
    elif rodzaj == "ogrod":
        x = band(r.normal(0, 1, n), 150, 900) * slow * 0.02 + ptaki(0.8, 0.010)
    elif rodzaj == "upal":
        x = band(r.normal(0, 1, n), 150, 900) * slow * 0.02 + band(r.normal(0, 1, n), 4000, 6500) * (0.5 + 0.5 * np.sin(2 * math.pi * 31 * t)) * 0.012
    elif rodzaj == "swit":
        x = ulica * 0.5 + ptaki(1.6, 0.010)
    elif rodzaj == "pokoj":
        x = pokoj
    elif rodzaj == "pokoj_zima":
        x = pokoj + wiatr * 0.25
    elif rodzaj == "biuro":
        x = pokoj + wentylator
    elif rodzaj == "biuro_zegar":
        x = pokoj + wentylator + zegar(sec) * 0.3
    elif rodzaj == "kuchnia":
        x = pokoj + zegar(sec) * 0.35
    elif rodzaj == "maklerzy":
        x = pokoj + co(1.3, kreda, 0.35)
    elif rodzaj == "fryzjer":
        x = pokoj + co(0.8, nozyczki, 0.25)
    elif rodzaj == "aula":
        x = band(r.normal(0, 1, n), 80, 500) * 0.012 + co(0.9, kreda, 0.3)
    elif rodzaj == "zima":
        x = wiatr
    elif rodzaj == "zima_cicho":
        x = wiatr * 0.45
    elif rodzaj == "gabinet":
        x = pokoj + ulica * 0.4
    elif rodzaj == "fabryka":
        x = band(r.normal(0, 1, n), 40, 220) * 0.04 + band(krosna(sec), 80, 2500) * 0.45
    elif rodzaj == "gabinet_mlyn":
        x = pokoj + wentylator + band(krosna(sec), 80, 1500) * 0.25
    elif rodzaj == "pusta_hala":
        x = band(r.normal(0, 1, n), 80, 500) * 0.012
    elif rodzaj == "restauracja":
        x = pokoj + co(1.7, lambda: brzdek(r.uniform(2400, 3400)), 0.25)
    elif rodzaj == "czekolada":
        x = tasma(sec)
    elif rodzaj == "drukarnia":
        x = prasa(sec)
    elif rodzaj == "hala":
        x = tlum(sec) * 0.45 + pokoj
    elif rodzaj == "arena":
        x = tlum(sec) * 0.9 + co(1.1, aparat, 0.35)
    elif rodzaj == "biuro_ticker":
        x = pokoj + wentylator + ticker(sec) * 0.45
    elif rodzaj == "pusta_sala":
        x = band(r.normal(0, 1, n), 80, 500) * 0.008
    elif rodzaj == "sala":
        x = band(r.normal(0, 1, n), 80, 500) * 0.012
    else:
        x = np.zeros(n)
    return x[:n]


def zapisz(path, x):
    x = np.tanh(x * 1.2) * 0.9
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def main():
    import render as R
    us = ujecia()
    total = R.DUR
    n = N(total)
    fx, voice = np.zeros(n), np.zeros(n, bool)
    starts, durs = {}, {}
    print("przegląd filmu (podsłuch ujęć)…", flush=True)
    auta, lalki, jedno = skan()
    print(f"auta: {len(auta)} torów, lalki: {len(lalki)} torów, znaki: {len(jedno)}", flush=True)
    events = 0
    for idx, (a, b, *_) in enumerate(R.SCENES):
        klucz = R.KOL[idx]
        sec = b - a
        starts[klucz], durs[klucz] = a, sec
        u = us[idx]
        vs, vl = okno_kwestii(u[7], klucz in R.HAK)
        if vl:
            voice[N(a + vs):N(a + vs + vl)] = True
        src, od = (R.WYCINEK[klucz][0], R.WYCINEK[klucz][1]) if klucz in R.WYCINEK else (klucz, 0.0)
        if TLO.get(klucz):
            amb = tlo(TLO[klucz], sec + 0.3, idx) * TLO_G
            i = N(a)
            fx[i:i + len(amb)] += amb[:n - i]
        if src == klucz:  # sekundy zdarzeń są w rytmie akcji ujęcia — przełożone na prawdziwe nagranie (render.czas_ujecia)
            evs = [(float(at) if isinstance(at, Sek) else R.czas_ujecia(idx, at), kind, g) for at, kind, g in ZDARZENIA.get(klucz, [])
                   if 0 <= at < (sec if isinstance(at, Sek) else R.SZKIC_CZAS[idx][0])]
        else:  # skrót innego ujęcia gra akcję oryginału w jej rytmie od chwili `od`
            evs = [(at - od, kind, g) for at, kind, g in ZDARZENIA.get(src, []) if od <= at < od + sec]
            evs += [e for e in ZDARZENIA.get(klucz, [])]
        g = R.GRANICE[idx]
        zam, dl, czekaj, otw = R.KURTYNA
        if g["ostatnie_aktu"] and idx < len(R.SCENES) - 1 and g["akt"] + 1 not in R.BEZ_KURTYNY:
            evs += [(sec - zam, "kurtyna_z", 1.0), (sec - zam + dl - 0.05, "klaps", 0.8)]
        elif g["pierwsze_aktu"] and idx > 0 and g["akt"] not in R.BEZ_KURTYNY:
            evs += [(czekaj, "kurtyna_r", 1.0)]
        if klucz in R.BUDUJ and klucz not in R.WYCINEK:
            evs += [(dd, "whoosh", 0.3) for dd in (0.0, 0.25, 0.45, 0.65, 0.9)] + [(dd, "knock", 0.25) for dd in (0.75, 1.05, 1.4, 1.7)]
        for at, kind, gg in evs:
            if at >= sec or at < 0:
                continue
            if kind in NOWE and kind not in NOWE_ZATWIERDZONE and os.environ.get("NOWE_DZWIEKI") != "1":
                continue  # nowy rodzaj dźwięku czeka na zgodę reżysera (próbka)
            if kind in DLUGIE:
                s = DLUGIE[kind](min(gg, sec - at))
            else:
                s = KROTKIE[kind]() * gg
            j = N(a + at)
            fx[j:j + len(s)] += s[:n - j]
            events += 1
    # znaki z podsłuchu: napisy, nitki, błyski
    nitki = {}
    for key, (at, kind, i) in sorted(jedno.items(), key=lambda kv: kv[1][0]):
        if kind == "nitka":  # kilka rekwizytów zjeżdża naraz (trzy akcje w „akcje”) — jeden dźwięk nitki
            if at - nitki.get(i, -9.0) < 0.3:
                continue
            nitki[i] = at
        s = KROTKIE[kind]() * (0.9 if kind in ("tab", "podpis", "zawieszka", "nitka") else 1.0)
        j = N(at)
        if 0 <= j < n:
            fx[j:j + len(s)] += s[:n - j]
            events += 1
    fx += silniki(auta, n)
    fx += kroki(lalki, n)
    fx *= sciszanie(voice, POD_KWESTIA_EFEKTY) * 10 ** (EFEKTY_DB / 20)
    mus = muzyka(total, starts, durs, voice)
    OUT.mkdir(exist_ok=True)
    zapisz(OUT / "efekty.wav", fx)
    zapisz(OUT / "muzyka.wav", mus)
    rms = lambda x: 20 * math.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)  # noqa: E731
    print(f"efekty: {events} zdarzeń + tło, silniki, kroki | muzyka: {len(CUES)} tematów | {total:.1f} s | "
          f"RMS muzyka {rms(mus):.1f} dB, efekty {rms(fx):.1f} dB", flush=True)
    return jedno


if __name__ == "__main__":
    main()
