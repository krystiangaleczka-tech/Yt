"""Dźwięk Shortsa „Italy Didn't Exist — How 7 States Became One” bez lektora: muzyka (Studio: Muzyka, a2) i efekty
(Efekty, a3) + podgląd z lektorem.

Dźwięki bazowe (kurtyna, nitki, tabliczki, BOING, moneta, kasa, drzwi, osioł, dzwony, werbel, bęben, wystrzał, ogień,
instrumenty) to synteza z silnika dźwięku „Szamila” (output/szamil-diuna/efekty.py — rodzaje dźwięków już zatwierdzone przez
reżysera), wczytana bez jego rozpiski. Nowe jest brzmienie muzyki (Włochy 1850–1870, reżyser 30.11): własna tarantela
w 6/8 (mandolina z tremolo, akordeon, tamburyn) na mapach i w wioskach, walczyk fortepianu w salonie w Plombières, werbel
i fanfara bersalierów przy wojnie 1859 r., fanfara blachy przy Królestwie Włoch — ten rodzaj dźwięku idzie do reżysera jako
próbka (Podręcznik → Dźwięk; zgoda zapisywana w Studio). Melodie są własne (bez cudzych utworów).

Efekty stoją na słowach lektora (scena_it.sl ze znaczników nagrań) — te same chwile co wydarzenia w rysunku; każdy znak
„à la After Effects” (tabliczka, dymek, wiadomość czatu, „+1”, X) ma swój dźwięk z podsłuchu ujęć (scena_it.ZNAKI), przejścia
między ujęciami — szum przelotu, trzask spalanego papieru albo dzwoneczek pierścienia.

  python3 -I efekty_it.py   → dzwiek_en/muzyka.wav, dzwiek_en/efekty.wav, dzwiek_en/podglad_z_lektorem.wav
"""
import importlib.util
import math
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "dzwiek_en"

# --- dźwięki bazowe z silnika „Szamila” (jego rozpiska tylko na czas wczytania) ---
_SZ = HERE.parent / "szamil-diuna"
_sciezka = list(sys.path)
sys.path[:0] = [str(_SZ), str(HERE.parents[1] / "docs/filmy/szamil-diuna/ujecia")]
_spec = importlib.util.spec_from_file_location("efekty_kz", _SZ / "efekty.py")
K = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(K)
for _n, _m in list(sys.modules.items()):
    if getattr(_m, "__file__", None) and "szamil-diuna" in str(_m.__file__) and _n != "efekty_kz":
        del sys.modules[_n]
sys.path[:] = _sciezka
sys.path.insert(0, str(HERE))

import render as R  # noqa: E402
import scena_it as S  # noqa: E402
from dane import LEKTOR  # noqa: E402

SR = K.SR
DUR = R.DUR
NS = int(math.ceil(DUR * SR)) + SR


def ustaw(i):
    """Kwestia ujęcia i (do scena_it.sl) — tak jak render.uloz."""
    a, b, txt, vs, vl = R.SCENES[i]
    S.KWESTIA.update(klucz=R.KOL[i], start=vs, dl=vl, txt=txt, slowa=R.slowa(R.KOL[i]))
    return a


def wstaw(tor, t, x, g=1.0):
    i = int(round(t * SR))
    if i >= len(tor) or len(x) == 0:
        return
    if i < 0:
        x, i = x[-i:], 0
    n = min(len(x), len(tor) - i)
    tor[i:i + n] += x[:n] * g


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# ---------- instrumenty (nowe brzmienie: Włochy 1850–1870) ----------

def mandolina(m, dur, vel=0.5):
    """Mandolina: szarpana struna z tremolo (szybko powtarzane uderzenia przez długość nuty)."""
    n = int((dur + 0.3) * SR)
    out = np.zeros(n)
    t, k = 0.0, 0
    while t < max(dur, 0.06):
        x = K.pandur(m, vel * (0.8 if k % 2 else 1.0), krotki=True) * 0.6
        i = int(t * SR)
        out[i:i + len(x)] += x[:n - i]
        t += 0.065
        k += 1
    return out


def akordeon(m, dur, vel=0.5):
    return K.akordeon(m, dur, vel) * 0.55


def tamburyn(vel=0.5, seed=0):
    """Tamburyn: uderzenie w membranę (bendir) i brzęk blaszek (dzwoneczki), zrównane do dłuższego."""
    a, b = K.bendir(vel * 0.6), K.dzwoneczki(0.12, 2, 70 + seed % 7) * vel * 0.5
    n = max(len(a), len(b))
    return np.pad(a, (0, n - len(a))) + np.pad(b, (0, n - len(b)))


def trabka(m, dur, vel=0.6):
    return K.blacha(m, dur, vel)


def werbel(vel=0.6):
    return K.werbel(vel) * 1.1


def tremolo(sec, vel=0.5, krok=0.055):
    """Werbel na tremolo (warkot)."""
    out = np.zeros(int((sec + 0.3) * SR))
    t = 0.0
    while t < sec:
        x = K.werbel(vel * (0.55 + 0.45 * (t / max(sec, 0.01))))
        i = int(t * SR)
        out[i:i + len(x)] += x[:len(out) - i]
        t += krok
    return out * 0.5


def beben(vel=0.7, f=60):
    return K.drum(0.9, f) * vel


def fortepian(m, dur=0.4, vel=0.5):
    return K.piano(m, dur, vel) * 0.8


# ---------- muzyka ----------

def fraza(tor, t0, nuty, krok, instr, vel=0.6, legato=0.9):
    """nuty: lista (midi albo None — pauza, długość w krokach)."""
    t = t0
    for m, d in nuty:
        if m is not None:
            wstaw(tor, t, instr(m, krok * d * legato, vel))
        t += krok * d
    return t


def marsz(tor, t0, t1, krok, vel=0.5):
    """Werbel marszowy: raz-dwa z przednutką, stopa na raz."""
    b, i = t0, 0
    while b < t1 - 0.05:
        wstaw(tor, b, werbel(vel * (1.0 if i % 4 == 0 else 0.7)))
        if i % 4 == 3:
            wstaw(tor, b + krok * 0.5, werbel(vel * 0.5))
        if i % 4 == 0:
            wstaw(tor, b, beben(0.35 * vel / 0.5, 70))
        b += krok
        i += 1


# własna tarantela w a-moll, 6/8 (ósemki po trzy), druga fraza w C-dur; walczyk i fanfary też własne
TARANTELA = [(69, 1), (72, 1), (76, 1), (81, 1), (79, 1), (76, 1), (77, 1), (76, 1), (74, 1), (76, 2), (69, 1),
             (74, 1), (77, 1), (81, 1), (79, 1), (77, 1), (76, 1), (74, 1), (72, 1), (71, 1), (69, 3)]
TARANTELA_C = [(72, 1), (76, 1), (79, 1), (84, 1), (83, 1), (79, 1), (81, 1), (79, 1), (77, 1), (76, 2), (72, 1),
               (74, 1), (77, 1), (81, 1), (79, 1), (77, 1), (74, 1), (72, 1), (71, 1), (74, 1), (72, 3)]
AKORDY_A = [(45, 57, 60, 64), (45, 57, 60, 64), (50, 57, 62, 65), (52, 56, 59, 64)]  # a, a, d, E
AKORDY_C = [(48, 60, 64, 67), (53, 60, 65, 69), (55, 59, 62, 67), (48, 60, 64, 67)]  # C, F, G, C
WALC = [(72, 2), (76, 1), (79, 2), (77, 1), (76, 2), (74, 1), (72, 3), (74, 2), (77, 1), (81, 2), (79, 1), (77, 2), (76, 1), (74, 3)]
FANFARA_B = [(64, 0.5), (64, 0.5), (69, 1), (72, 0.5), (76, 1.5), (74, 0.5), (72, 0.5), (71, 0.5), (69, 2)]  # bersalierzy
FANFARA_K = [(60, 0.5), (64, 0.5), (67, 0.5), (72, 1.5), (67, 0.5), (72, 0.5), (76, 2), (74, 0.5), (76, 0.5), (79, 3)]


def tarantela(tor, t0, t1, krok=0.13, dur_c=False, vel=0.55):
    """Tarantela od t0 do t1: mandolina gra melodię, akordeon akordy na „raz” taktu 6/8, tamburyn na każdą ósemkę."""
    mel = TARANTELA_C if dur_c else TARANTELA
    ak = AKORDY_C if dur_c else AKORDY_A
    t, k = t0, 0
    while t < t1 - 0.1:
        t = fraza(tor, t, mel, krok, mandolina, vel)
    b, i = t0, 0
    while b < t1 - 0.05:
        if i % 6 == 0:
            for m in ak[(i // 6) % 4][1:]:
                wstaw(tor, b, akordeon(m, krok * 2.6, vel * 0.5))
            wstaw(tor, b, K.bas(ak[(i // 6) % 4][0], vel * 0.7, krok * 2.5))
        if i % 6 == 3:
            wstaw(tor, b, K.bas(ak[(i // 6) % 4][0] + 7, vel * 0.5, krok * 2))
        wstaw(tor, b, tamburyn(vel * (1.0 if i % 3 == 0 else 0.55), i))
        b += krok
        i += 1
    # wycisz ogon za t1 (fraza mogła wyjść dalej)
    a1 = int(t1 * SR)
    if a1 < len(tor):
        tor[a1:] *= 0


def muzyka(gagi, cisza):
    tor = np.zeros(NS)
    st = {k: R.SCENES[R.KOL.index(k)][0] for k in R.KOL}
    ko = {k: R.SCENES[R.KOL.index(k)][1] for k in R.KOL}
    czesci = []

    def odcinek(t0, t1, fn):
        x = np.zeros(NS)
        fn(x)
        a0, a1 = int(t0 * SR), int(t1 * SR)
        x[:a0] = 0
        x[a1 + int(0.25 * SR):] = 0
        czesci.append(x)

    # 1–2) mapa świata, siedem państw, Metternich: tarantela w a-moll
    odcinek(0.0, st["plombieres"], lambda x: tarantela(x, 0.05, st["plombieres"] + 0.2))
    # 3) Plombières: walczyk fortepianu (salon), cicho
    def walc(x):
        t = fraza(x, st["plombieres"] + 0.15, WALC, 0.17, fortepian, 0.5)
        for k in range(int((ko["plombieres"] - st["plombieres"]) / 0.51) + 1):
            b = st["plombieres"] + 0.15 + 0.51 * k
            wstaw(x, b, fortepian([48, 43, 41, 43][k % 4], 0.3, 0.35))
            wstaw(x, b + 0.17, fortepian(64, 0.15, 0.25))
            wstaw(x, b + 0.34, fortepian(67, 0.15, 0.25))
    odcinek(st["plombieres"], st["wojna"], walc)
    # 4) wojna 1859: werbel marszowy, bęben, fanfara bersalierów
    def wojna(x):
        marsz(x, st["wojna"], ko["wojna"], 0.26, 0.55)
        a = ustaw(R.KOL.index("wojna"))
        fraza(x, a + S.sl("grabbed") - 0.2, FANFARA_B, 0.2, trabka, 0.6)
        fraza(x, a + S.sl("neighbours") + 0.2, FANFARA_B[-3:], 0.2, trabka, 0.6)
    odcinek(st["wojna"], st["tysiac"], wojna)
    # 5–6) wyprawa Tysiąca i Południe: tarantela szybciej
    odcinek(st["tysiac"], st["teano"], lambda x: tarantela(x, st["tysiac"] + 0.05, st["teano"] + 0.2, krok=0.115, vel=0.6))
    # 7) Teano: tarantela w C-dur, spokojniej
    odcinek(st["teano"], st["krolestwo"], lambda x: tarantela(x, st["teano"] + 0.05, st["krolestwo"] + 0.2, krok=0.15, dur_c=True, vel=0.45))
    # 8) Królestwo: fanfara blachy na koronie, werbel tremolo, dzwon
    def krol(x):
        a = ustaw(R.KOL.index("krolestwo"))
        wstaw(x, st["krolestwo"] + 0.1, tremolo(max(0.3, S.sl("Kingdom") - 0.2), 0.35))
        t = fraza(x, a + S.sl("Kingdom") - 0.1, FANFARA_K, 0.2, trabka, 0.7)
        for m in (60, 64, 67, 72):
            wstaw(x, a + S.sl("Kingdom") - 0.1, trabka(m, 1.0, 0.35))
        tarantela(x, t + 0.1, ko["krolestwo"] + 0.2, krok=0.13, dur_c=True, vel=0.5)
    odcinek(st["krolestwo"], st["wioska"], krol)
    # 9–10) wioski i dialekty: tarantela w a-moll (mandolina na pierwszym planie)
    odcinek(st["wioska"], st["szkola"], lambda x: tarantela(x, st["wioska"] + 0.05, st["szkola"] + 0.2, krok=0.14, vel=0.5))
    # 11–12) szkoła i kuchnia: tarantela w C-dur, a na koniec ta z pierwszej klatki (pętla)
    odcinek(st["szkola"], R.DUR - 1.6, lambda x: tarantela(x, st["szkola"] + 0.05, R.DUR - 1.4, krok=0.14, dur_c=True, vel=0.5))
    odcinek(R.DUR - 1.6, R.DUR, lambda x: tarantela(x, R.DUR - 1.55, R.DUR + 0.5, krok=0.13, vel=0.55))
    for x in czesci:
        tor += x
    g = np.ones(NS)
    for t in gagi:
        i0, i1 = int(t * SR), int((t + 0.6) * SR)
        g[i0:i1] = np.minimum(g[i0:i1], 10 ** (-9 / 20))
    for t0, t1 in cisza:
        g[int(t0 * SR):int(t1 * SR)] = np.minimum(g[int(t0 * SR):int(t1 * SR)], 0.25)
    sm = np.convolve(g, np.ones(2205) / 2205, mode="same")
    return tor * sm


# ---------- efekty na słowach ----------

def znaki():
    """Podsłuch ujęć: każda tabliczka (scena_bd.ZNAKI) z chwilą zjazdu, w czasie Shortsa."""
    S.ZNAKI.clear()
    for i, (a, b, *_) in enumerate(R.SCENES):
        t = a
        while t < b:
            R.uloz(t)
            t += 0.25
    start = {k: R.SCENES[i][0] for i, k in enumerate(R.KOL)}
    return sorted((start[k] + t0, txt) for k, t0, txt in S.ZNAKI if k in start)


def kroki(sec, krok=0.2, vel=0.4):
    """Szybkie kroki biegu."""
    out = np.zeros(int((sec + 0.3) * SR))
    t, i = 0.0, 0
    while t < sec:
        x = K.knock(180 + 40 * (i % 2), 0.08) * vel
        j = int(t * SR)
        out[j:j + len(x)] += x[:len(out) - j]
        t += krok
        i += 1
    return out


def wiatr(sec):
    """Wichura: szum z wolno falującym pasmem."""
    n = int(sec * SR)
    t = np.arange(n) / SR
    x = K.band(np.random.default_rng(5).normal(0, 1, n), 120, 1400) * (0.6 + 0.4 * np.sin(2 * math.pi * 0.7 * t))
    return x * np.minimum(1, t / 0.5) * np.minimum(1, (sec - t) / 0.6) * 0.3


def deszcz(sec):
    n = int(sec * SR)
    t = np.arange(n) / SR
    return K.band(np.random.default_rng(6).normal(0, 1, n), 2000, 9000) * np.minimum(1, t / 0.6) * np.minimum(1, (sec - t) / 0.4) * 0.12


# znaki-gagi: dźwięk puenty (pozostałe tabliczki i dymki — sam „pop”)
ZNAK_DZWIEK = {
    "X": lambda: K.stempel() * 0.8,
    "???": lambda: K.boing(True) * 0.8,
    "+1": lambda: K.coin() * 0.5,
    "HA HA!": lambda: K.smiech_p() * 0.6,
    "HOLD MY WINE.": lambda: K.szklo() * 0.6,
    "GULP.": lambda: K.boing(True) * 0.7,
    "DEAL!": lambda: K.tada() * 0.5,
    "THE PRICE.": lambda: K.kasa() * 0.7,
    "TO BE EXACT.": lambda: K.klik() * 0.8,
    "BYE!": lambda: K.slide(True, 0.5) * 0.5,
    "THANKS!": lambda: K.dzwoneczki(0.5, 3, 7) * 0.6,
    "NO REWARD!": lambda: K.boing(False) * 0.6,
    "NOPE.": lambda: K.drzwi() * 0.9,
    "FINALLY!": lambda: K.tada() * 0.5,
    "MAMMA MIA!": lambda: K.plask() * 0.8,
    "OK": lambda: K.tada() * 0.45,
    "NONNA!": lambda: K.wahwah(True) * 0.6,
    "1866": lambda: K.stuk() * 0.4,
    "1870": lambda: K.stuk() * 0.4,
    "1954": lambda: K.stuk() * 0.4,
}
PISANE = ("CÒS IT FAS?", "COSA TE FET?", "I CAPISSO NEN!", "CAPISSI MINGA!", "JUST A GEOGRAPHICAL EXPRESSION!", "BUONASERA!",
          "AÒ, CHE STAI A FÀ?", "HELP ME BEAT AUSTRIA?", "PRICE: NICE + SAVOY.", "...DEAL.")


def efekty():
    tor = np.zeros(NS)
    gagi = []

    def e(t, x, g=1.0):
        wstaw(tor, t, x, g)

    for t, txt in znaki():
        e(t + 0.02, K.tab_snd(), 0.35)
        if txt in PISANE:  # tekst pisany na oczach: stukanie liter
            e(t + 0.12, K.pisanie(len(txt) / S.PISANIE, 0.05), 0.5)
        if txt in ZNAK_DZWIEK:
            e(t + 0.08, ZNAK_DZWIEK[txt]())
            if txt not in ("+1", "X", "OK", "1866", "1870", "1954"):
                gagi.append(t + 0.08)
    # przejścia między ujęciami
    for i, (rodzaj, d) in R.PRZ.items():
        a = R.SCENES[i][0]
        if rodzaj == "zoom":
            e(a - d / 2, K.whoosh(d + 0.2, 300, 4000), 0.7)
        elif rodzaj == "spal":
            e(a - d / 2, K.fire(d + 0.4), 0.8)
            e(a - d / 2, K.papierek(d), 0.6)
        elif rodzaj == "pierscien":
            e(a - d / 2, K.whoosh(d, 600, 2500), 0.5)
            e(a - 0.05, K.dzwoneczki(0.5, 3, 31 + i), 0.5)
        elif rodzaj == "przetarcie":
            e(a - d / 2, K.whoosh(d + 0.1, 800, 5000), 0.7)
    # 1 świat
    a = ustaw(0)
    e(0.0, K.kurtyna_rozsuwa(), 0.25)  # krótki i cichy szelest: lektor od 0,3 s (zimne otwarcie)
    e(0.0, K.whoosh(2.0, 200, 1500), 0.5)  # lot nad mapą
    t7 = a + S.sl("seven")
    for k in range(7):
        e(t7 + 0.11 * k, K.klik(), 0.5)
        e(t7 + 0.11 * k, K.papierek(0.15), 0.4)
    # 2 Metternich
    a = ustaw(1)
    e(a + 0.5, K.whoosh(0.7, 300, 1200), 0.4)
    e(a + S.sl("chancellor") - 0.25, K.podpis_snd(), 0.5)
    e(a + S.po_kw(-0.3), K.trzepot(), 0.5)
    # 3 Plombières
    a = ustaw(2)
    e(a + S.sl("Piedmont") - 0.3, K.podpis_snd(), 0.5)
    e(a + S.sl("Napoleon") - 0.8, K.podpis_snd(), 0.5)
    e(a + S.po_kw(-0.45) + 0.25, kroki(0.5, 0.2, 0.35), 0.6)
    e(a + S.po_kw(-0.45) + 0.8, K.klaps_reka(), 0.8)
    # 4 wojna
    a = ustaw(3)
    tc = a + S.sl("crushed")
    e(tc - 0.4, K.marching(1.6), 0.6)
    e(tc + 0.1, K.boom(), 0.7)
    e(tc + 0.15, K.strzal(), 0.5)
    e(tc + 0.45, K.boom(), 0.6)
    e(tc + 0.5, K.clash(0.6), 0.4)
    e(tc + 0.3, kroki(1.4, 0.11, 0.45), 0.6)
    for k, t0 in enumerate([S.sl("Lombardy")] + [S.sl("neighbours") - 0.1 + 0.2 * n for n in range(4)]):
        e(a + t0, K.whoosh(0.4, 500, 2500), 0.4)
    tg = a + min(S.sl("neighbours") + 0.35, R.SCENES[3][1] - R.SCENES[3][0] - 1.5)
    e(tg, K.whoosh(0.6, 200, 1200), 0.5)  # kamera odjeżdża
    e(tg + 0.45, K.whoosh(0.7, 700, 3500), 0.6)  # Nicea i Sabaudia lecą
    # 5 Tysiąc
    a = ustaw(4)
    dl = R.SCENES[4][1] - R.SCENES[4][0]
    e(a, K.woda(dl), 0.5)
    e(a, K.kola(dl), 0.35)  # koła łopatkowe
    e(a + S.sl("Garibaldi") - 0.3, K.podpis_snd(), 0.5)
    e(a + S.sl("thousand") - 0.1, K.zegar(max(0.4, S.sl("red") - S.sl("thousand") + 0.3)), 0.5)  # licznik
    e(a + 0.6, K.skrzydla(), 0.3)  # mewy
    # 6 Południe
    a = ustaw(5)
    e(a + 0.15, K.slide(False, 0.7), 0.4)  # strzałka
    e(a + 0.2, K.splash(0.9), 0.3)
    e(a + S.sl("Sicily"), K.boom(), 0.5)
    e(a + S.sl("Sicily") + 0.1, kroki(0.9, 0.11, 0.4), 0.6)
    e(a + S.sl("Sicily") + 0.15, K.slide(False, 0.6), 0.3)
    e(a + S.sl("Naples"), K.boom(), 0.5)
    e(a + S.po_kw(-0.35) + 0.1, K.metal(), 0.5)  # muszkiet upada
    # 7 Teano
    a = ustaw(6)
    e(a + 0.05, kroki(0.9, 0.24, 0.35), 0.6)
    e(a + 0.45, kroki(0.9, 0.24, 0.35), 0.6)
    e(a + 0.9, K.podpis_snd(), 0.5)
    e(a + S.sl("handed") + 0.4, K.papierek(0.3), 0.6)
    e(a + S.sl("handed") + 0.4, K.tada(), 0.35)
    e(a + S.sl("left"), kroki(1.4, 0.24, 0.35), 0.6)
    # 8 Królestwo
    a = ustaw(7)
    tk = a + S.sl("Kingdom")
    e(tk - 0.35, K.whoosh(0.5, 2000, 400), 0.5)  # korona spada
    e(tk + 0.25, K.dzwon(262), 0.6)
    e(tk + 0.25, K.metal(), 0.4)
    e(tk + 0.45, K.trzepot(), 0.4)  # wstęga
    e(a + S.sl("Rome") - 0.05, K.boom(), 0.6)
    e(a + S.sl("Rome"), K.krach(), 0.4)
    e(a + min(S.po_kw(-0.45), R.SCENES[7][1] - R.SCENES[7][0] - 1.25) + 0.6, K.whoosh(0.3, 1500, 600), 0.4)  # papież się chowa
    # 9 wioski: dzwony dwóch wiosek (różna wysokość), osioł
    a = ustaw(8)
    e(a + 0.2, K.dzwon(330), 0.35)
    e(a + 0.55, K.dzwon(247), 0.35)
    e(a + S.sl("villages") - 0.2, K.podpis_snd(), 0.4)
    tg = a + min(S.po_kw(-0.6), R.SCENES[8][1] - R.SCENES[8][0] - 1.3)
    e(tg + 0.1, K.osiol(), 0.8)
    e(tg, kroki(1.5, 0.3, 0.25), 0.5)
    # 10 dialekty
    a = ustaw(9)
    for k in range(7):
        e(a + 0.1 + 0.11 * k, K.tab_snd(), 0.3)
    tf = a + S.sl("forty")
    e(tf - 0.35, K.whoosh(0.4, 600, 2500), 0.5)
    for k in range(0, 40, 4):
        e(tf - 0.25 + 0.012 * k, K.klik(), 0.3)
    e(tf + 0.15, K.dzwoneczki(0.6, 3, 51), 0.6)
    e(a + S.sl("made") - 0.35, K.trzepot(), 0.4)
    e(a + S.sl("weren") - 0.35, K.trzepot(), 0.4)
    # 11 szkoła
    a = ustaw(10)
    e(a + S.sl("Florence") - 0.1, K.pisanie(0.7, 0.08), 0.8)  # kreda
    e(a + S.sl("Florence") + 0.5, K.stempel(), 0.8)
    e(a + S.sl("TV") - 0.6, K.kola(0.5), 0.5)  # telewizor wjeżdża
    e(a + S.sl("TV") - 0.1, K.szum_ekranu(0.8), 0.4)
    # 12 kuchnia → mapa świata
    a = ustaw(11)
    dl = R.SCENES[11][1] - R.SCENES[11][0]
    e(a, K.szum_ekranu(dl - 1.4), 0.15)
    e(a + S.sl("under") - 0.2, K.slide(False, 0.8), 0.35)  # wykres się wypełnia
    e(R.DUR - R.ODLOT, K.whoosh(R.ODLOT, 2500, 200), 0.6)  # odlot na mapę świata
    e(R.DUR - R.KURTYNA_KONIEC, K.kurtyna_zasuwa(), 0.25)
    pa = ustaw(R.KOL.index("krolestwo"))
    return tor, gagi, [(pa + S.sl("Kingdom") - 0.45, pa + S.sl("Kingdom") - 0.1)]


def lektor():
    tor = np.zeros(NS)
    for i, (a, b, txt, vs, vl) in enumerate(R.SCENES):
        wav = LEKTOR / f"{R.KOL[i]}.wav"
        if not txt or not wav.exists():
            continue
        with wave.open(str(wav)) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            sr, ch = w.getframerate(), w.getnchannels()
        if ch > 1:
            x = x.reshape(-1, ch).mean(1)
        if sr != SR:
            x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x)
        wstaw(tor, a + vs, x)
    return tor


def zapisz(path, x):
    x = np.tanh(x * 1.2) * 0.9
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def main():
    OUT.mkdir(exist_ok=True)
    n = int(round(DUR * SR))
    ef, gagi, cisza = efekty()
    mu = muzyka(gagi, cisza)
    vo = lektor()
    glos = (np.abs(vo) > 0.01).astype(np.float32)
    mu = mu * K.sciszanie(glos, -8.0, przerwa=1.2)
    ef = ef * K.sciszanie(glos, -4.0, przerwa=1.2)
    mu, ef, vo = mu[:n], ef[:n], vo[:n]
    zapisz(OUT / "muzyka.wav", mu)
    zapisz(OUT / "efekty.wav", ef)
    zapisz(OUT / "podglad_z_lektorem.wav", vo + 0.8 * mu + ef)
    print(f"dźwięk: {DUR:.1f} s, gagi {len(gagi)}, muzyka {np.abs(mu).max():.2f}, efekty {np.abs(ef).max():.2f}, lektor {np.abs(vo).max():.2f}")


if __name__ == "__main__":
    main()
