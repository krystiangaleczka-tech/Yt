"""Dźwięk Shortsa „USA vs Great Britain — When the White House Burned” bez lektora: muzyka (Studio: Muzyka, a2) i efekty
(Efekty, a3) + podgląd z lektorem.

Dźwięki bazowe (kurtyna, nitki, zawieszki, BOING, werbel, bęben, wystrzał, ogień, gwizdek, instrumenty dęte) to synteza
z silnika dźwięku „Szamila” (output/szamil-diuna/efekty.py — rodzaje dźwięków już zatwierdzone przez reżysera), wczytana bez
jego rozpiski. Nowe jest tylko brzmienie muzyki (wojna 1812 r.): piszczałka i werbel — „Yankee Doodle” przy Amerykanach,
„The British Grenadiers” przy Brytyjczykach, menuet w salonie, bębny przy pożarze, a od świtu nad Fort McHenry melodia
„To Anacreon in Heaven” (melodia hymnu USA, XVIII w.) na trąbkach — ten rodzaj dźwięku idzie do reżysera jako próbka
(Podręcznik → Dźwięk; zgoda zapisywana w Studio). Wszystkie melodie są z XVIII w. (domena publiczna).

Efekty stoją na słowach lektora (scena_bd.sl ze znaczników nagrań) — te same chwile co wydarzenia w rysunku.
Muzyka schodzi o 8 dB pod lektorem (efekty o 4 dB), na puentach gagów robi krótki przystanek.

  python3 -I efekty_bd.py   → dzwiek_en/muzyka.wav, dzwiek_en/efekty.wav, dzwiek_en/podglad_z_lektorem.wav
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
import scena_bd as S  # noqa: E402
from dane import LEKTOR  # noqa: E402

SR = K.SR
DUR = R.DUR
NS = int(math.ceil(DUR * SR)) + SR


def ustaw(i):
    """Kwestia ujęcia i (do scena_bd.sl) — tak jak render.uloz."""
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


# ---------- instrumenty (nowe brzmienie: piszczałka i werbel, 1812) ----------

PISZCZALKA = ((1400, 900, 1.0), (2900, 1300, 0.3))  # piszczałka wojskowa (fife): jasna, z oddechem


def piszczalka(m, dur, vel=0.6):
    return K._dech(m, dur, vel, PISZCZALKA, vib=8, atak=0.02, szum=0.09, seed=11) * 0.13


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


G4, A4, B4, C5, D5, E5, F5s, G5 = 67, 69, 71, 72, 74, 76, 78, 79
YANKEE = [(G4, 1), (G4, 1), (A4, 1), (B4, 1), (G4, 1), (B4, 1), (A4, 1), (62, 1), (G4, 1), (G4, 1), (A4, 1), (B4, 1), (G4, 2), (66, 2),
          (G4, 1), (G4, 1), (A4, 1), (B4, 1), (C5, 1), (B4, 1), (A4, 1), (G4, 1), (66, 1), (62, 1), (64, 1), (66, 1), (G4, 2), (G4, 2)]
GRENADIERS = [(62, 1), (G4, 1.5), (G4, 0.5), (A4, 1), (A4, 1), (B4, 1.5), (B4, 0.5), (C5, 1), (B4, 1), (A4, 1.5), (A4, 0.5), (G4, 1),
              (A4, 1), (B4, 2), (G4, 1), (62, 1), (G4, 1.5), (G4, 0.5), (A4, 1), (A4, 1), (B4, 1.5), (B4, 0.5), (C5, 1), (B4, 1),
              (A4, 1), (G4, 1), (66, 1), (A4, 1), (G4, 3)]
MENUET = [(D5, 1), (G4, 0.5), (A4, 0.5), (B4, 0.5), (C5, 0.5), (D5, 1), (G4, 1), (G4, 1), (E5, 1), (C5, 0.5), (D5, 0.5), (E5, 0.5),
          (F5s, 0.5), (G5, 1), (G4, 1), (G4, 1)]
# melodia „To Anacreon in Heaven” (J. S. Smith, ok. 1773) — melodia hymnu USA, w B-dur, takt 3/4
ANAKREON = [[(65, 0.75), (62, 0.25), (58, 1), (62, 1), (65, 1), (70, 2)],
            [(74, 0.75), (72, 0.25), (70, 1), (62, 1), (64, 1), (65, 2)],
            [(65, 0.5), (65, 0.5), (74, 1.5), (72, 0.5), (70, 1), (69, 2)],
            [(67, 0.75), (69, 0.25), (70, 1), (70, 1), (65, 1), (62, 1), (58, 2)]]


def muzyka(gagi, cisza):
    tor = np.zeros(NS)
    st = {k: R.SCENES[R.KOL.index(k)][0] for k in R.KOL}
    ko = {k: R.SCENES[R.KOL.index(k)][1] for k in R.KOL}
    # 1) mapa, Amerykanie: „Yankee Doodle” na piszczałce z werblem marszowym (kanada, york)
    krok = 0.24
    t = fraza(tor, 0.6, YANKEE, krok, piszczalka, 0.6)
    marsz(tor, 0.6, ko["york"] - 0.2, krok * 2, 0.45)
    # 2) Brytyjczycy płyną: „The British Grenadiers” (zemsta)
    fraza(tor, st["zemsta"] + 0.1, GRENADIERS, 0.2, piszczalka, 0.65)
    marsz(tor, st["zemsta"] + 0.1, ko["zemsta"] - 0.1, 0.4, 0.5)
    # 3) Bladensburg: „Yankee Doodle” dwa razy szybciej (wyścig), werbel na tremolo przy mecie, fanfara NEW RECORD
    fraza(tor, st["bladensburg"] + 0.3, YANKEE, 0.15, piszczalka, 0.6)
    marsz(tor, st["bladensburg"] + 0.3, ko["bladensburg"] - 1.2, 0.3, 0.5)
    a = ustaw(R.KOL.index("bladensburg"))
    wstaw(tor, a + S.sl("Races") - 0.6, tremolo(0.7, 0.5))
    fraza(tor, a + S.po_kw(-0.2) + 0.1, [(67, 1), (71, 1), (74, 1), (79, 3)], 0.12, trabka, 0.6)
    # 4) salon i jadalnia: menuet na fortepianie (cicho), przy toaście „Grenadiers” na piszczałce
    fraza(tor, st["portret"] + 0.2, MENUET * 2, 0.3, fortepian, 0.45)
    for k in range(0, int((ko["portret"] - st["portret"]) / 0.6)):
        wstaw(tor, st["portret"] + 0.2 + 0.6 * k, fortepian([43, 50, 47, 50][k % 4], 0.5, 0.3))
    fraza(tor, st["obiad"] + 0.2, MENUET, 0.32, fortepian, 0.4)
    a = ustaw(R.KOL.index("obiad"))
    fraza(tor, a + S.sl("toasted") - 0.1, GRENADIERS[:10], 0.18, piszczalka, 0.5)
    # 5) pożar: bębny wojenne i niski warkot, bez melodii; cisza przed szczytem (Wytyczne 1.23), uderzenie na „Capitol”
    a = ustaw(R.KOL.index("pozar"))
    b, i = st["pozar"], 0
    while b < ko["pozar"] - 0.3:
        wstaw(tor, b, beben(0.8 if i % 2 == 0 else 0.5, 52 if i % 2 == 0 else 60))
        b += 0.45
        i += 1
    wstaw(tor, a + S.sl("Capitol"), K.gong(3.0, 55) * 0.45)
    wstaw(tor, st["pozar"] + 0.2, tremolo(ko["pozar"] - st["pozar"] - 0.4, 0.35, 0.07))
    # 6) tornado: niski bęben, opadająca piszczałka przy ucieczce
    a = ustaw(R.KOL.index("tornado"))
    wstaw(tor, a + S.sl("tornado"), tremolo(2.0, 0.4, 0.06))
    fraza(tor, a + S.sl("left"), [(79, 0.5), (78, 0.5), (76, 0.5), (74, 0.5), (72, 0.5), (71, 0.5), (69, 0.5), (67, 1)], 0.16, piszczalka, 0.5)
    # 7) Fort McHenry: werbel i bęben nocą, od świtu melodia hymnu na trąbkach
    a = ustaw(R.KOL.index("mchenry"))
    marsz(tor, st["mchenry"] + 0.2, a + S.sl("hours"), 0.5, 0.35)
    t = fraza(tor, a + S.sl("flag") - 0.4, ANAKREON[0], 0.38, trabka, 0.45)
    t = fraza(tor, t, ANAKREON[1], 0.38, trabka, 0.5)
    # 8) hymn: dalej melodia hymnu, ostatnia fraza pełna (trąbki + piszczałka + werbel), akord na zasunięciu kurtyny
    t = fraza(tor, max(t, st["hymn"] + 0.1), ANAKREON[2], 0.38, trabka, 0.55)
    t4 = max(t, R.DUR - R.KURTYNA_KONIEC - 7 * 0.38 * 0.95)
    fraza(tor, t4, ANAKREON[3], 0.36, trabka, 0.7)
    fraza(tor, t4, [(m + 12, d) for m, d in ANAKREON[3]], 0.36, piszczalka, 0.4)
    wstaw(tor, t4, tremolo(7 * 0.36, 0.4))
    for m in (58, 62, 65, 70):
        wstaw(tor, R.DUR - 1.0, trabka(m, 1.0, 0.5))
    # przystanki muzyki na puentach gagów (−9 dB na 0,6 s) i cisza przed pożarem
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


# tabliczki-gagi: dźwięk puenty (pozostałe tabliczki — sam stuk zawieszki)
ZNAK_DZWIEK = {
    "WAR!": lambda: K.boom() * 0.4,
    "SORRY!": lambda: K.boing(True) * 0.9,
    "NOTED.": lambda: K.pisanie(0.8, 0.08),
    "TORONTO": lambda: K.slide(True, 0.4) * 0.4,
    "PAYBACK!": lambda: K.sting(True) * 0.5,
    "NEW RECORD!": lambda: K.gwizdek() * 0.8,
    "RUN!": lambda: K.pisk() * 0.5,
    "NOT WITHOUT GEORGE!": lambda: K.stuk() * 0.6,
    "PHEW!": lambda: K.whoosh(0.5, 300, 1600) * 0.5,
    "TO THE PRESIDENT!": lambda: K.dzwoneczki(0.6, 3, 7) * 0.6,
    "HIC!": lambda: K.boing(True) * 1.0,
    "SOUVENIR!": lambda: K.dzwoneczki(0.5, 2, 11) * 0.6,
    "TIME TO GO!": lambda: K.slide(False, 0.5) * 0.5,
    "STILL THERE?!": lambda: K.wahwah(True) * 0.7,
    "OOPS.": lambda: K.boing(True) * 0.8,
}


def efekty():
    tor = np.zeros(NS)
    gagi = []

    def e(t, x, g=1.0):
        wstaw(tor, t, x, g)

    for t, txt in znaki():
        e(t + 0.1, K.zawieszka_snd(), 0.45)
        if txt in ZNAK_DZWIEK:
            e(t + 0.3, ZNAK_DZWIEK[txt]())
            gagi.append(t + 0.3)
    # 1 kanada
    a = ustaw(0)
    e(0.0, K.kurtyna_rozsuwa(), 0.8)
    e(a + 0.5, K.stuk(), 0.5)
    e(a + 0.7, K.stuk(), 0.5)
    e(a + S.sl("declared") - 0.3, K.stuk(), 0.6)
    e(a + S.sl("invaded") - 0.2, K.marching(1.5), 0.6)
    t_g = a + S.po_kw(-0.25)
    e(t_g, K.stuk(), 0.6)
    e(t_g + 0.1, K.stuk(), 0.6)
    e(t_g + 0.45, kroki(1.0, 0.11), 0.7)
    e(t_g + 0.5, K.whoosh(0.4, 600, 3000), 0.4)
    # 2 york
    a = ustaw(1)
    e(a + S.sl("Americans") - 0.6, K.splash(1.2), 0.25)
    e(a + S.sl("burned") - 0.35, K.whoosh(0.4, 500, 2500), 0.4)
    e(a + S.sl("burned"), K.fire(R.SCENES[1][1] - R.SCENES[1][0] - S.sl("burned")), 0.9)
    e(a + S.po_kw(-0.1), K.stuk(), 0.5)
    # 3 zemsta
    a = ustaw(2)
    e(a + S.sl("British") - 0.5, K.splash(2.4), 0.3)
    e(a + S.sl("British") - 0.3, K.skrzyp(1.5), 0.25)
    e(a + S.sl("Washington"), K.stuk(), 0.5)
    e(a + S.po_kw(-0.3) + 0.25, K.zgrzyt(0.25), 0.5)  # zapałka trze o burtę
    e(a + S.po_kw(-0.3) + 0.3, K.whoosh(0.5, 300, 2000), 0.6)  # i zapala się
    e(a + 1.2, K.trzepot(), 0.3)  # mewa
    # 4 bladensburg
    a = ustaw(3)
    e(a, K.whoosh(0.6, 300, 2500), 0.4)
    t_r = S.sl("ran")
    for t0 in (0.7, 1.6, t_r - 0.5, t_r + 0.4):
        e(a + t0, K.whoosh(1.1, 900, 6000), 0.6)  # rakieta
        e(a + t0 + 1.1, K.strzal(), 0.45)  # pęka
    e(a + t_r, kroki(2.0, 0.1, 0.5), 0.8)
    e(a + t_r + 0.05, K.whoosh(0.4, 1500, 5000), 0.4)  # kapelusze w górę
    e(a + S.sl("Races") - 0.4, K.stuk(), 0.5)
    e(a + S.po_kw(-0.2), K.klaps(), 0.7)  # taśma mety pęka
    e(a + S.po_kw(-0.2) + 0.2, K.trzepot(), 0.5)  # flaga w szachownicę
    e(a + S.po_kw(-0.2) + 0.5, K.oklaski(1.2), 0.5)
    # 5 portret
    a = ustaw(4)
    e(a + 0.1, K.whoosh(0.5, 300, 2500), 0.35)  # salon się buduje
    e(a + S.sl("Dolley") - 0.5, kroki(0.8, 0.22, 0.3), 0.6)
    e(a + S.sl("leave") - 0.7, kroki(0.6, 0.12, 0.45), 0.7)
    e(a + S.sl("portrait") - 0.35, K.whoosh(0.3, 600, 3000), 0.5)
    e(a + S.sl("portrait"), K.krach(), 0.5)  # rama pęka
    e(a + S.sl("portrait") + 0.02, K.chop(), 0.7)
    e(a + S.po_kw(-0.2) + 0.15, K.papierek(0.5), 0.6)  # płótno z ramy
    e(a + S.po_kw(-0.2) + 0.2, kroki(1.2, 0.12, 0.45), 0.7)
    # 6 obiad
    a = ustaw(5)
    e(a + 0.1, K.whoosh(0.5, 300, 2500), 0.35)
    e(a + S.sl("British") - 0.5, K.marching(1.4), 0.5)
    e(a + S.sl("dinner"), K.syk(0.8), 0.25)
    for k in range(3):
        e(a + S.sl("ate") + 0.3 * k, K.zgniot(), 0.5)  # kęsy
    e(a + S.sl("toasted") + 0.15, K.szklo(), 0.5)  # brzdęk kieliszków
    e(a + S.po_kw(-0.15) + 0.3, K.krzeslo(), 0.6)
    # 7 pożar
    a = ustaw(6)
    e(a + S.sl("Then") - 0.4, kroki(1.0, 0.12, 0.45), 0.6)
    e(a + S.sl("Then") - 0.2, K.whoosh(0.5, 400, 2000), 0.5)  # pochodnie
    e(a + S.sl("White"), K.fire(R.SCENES[6][1] - R.SCENES[6][0] - S.sl("White")), 1.2)
    e(a + S.sl("Capitol"), K.fire(R.SCENES[6][1] - R.SCENES[6][0] - S.sl("Capitol")), 0.9)
    e(a + S.sl("Capitol") + 0.3, K.krach(), 0.35)
    # 8 tornado
    a = ustaw(7)
    dl = R.SCENES[7][1] - R.SCENES[7][0]
    e(a, deszcz(dl), 0.4)
    e(a + S.sl("tornado") - 0.3, wiatr(dl - S.sl("tornado") + 0.3), 1.0)
    e(a + S.sl("tornado"), K.boom(), 0.5)  # grom
    e(a + S.sl("tornado") + 0.3, K.syk(1.5), 0.35)  # płomienie gasną
    e(a + S.sl("hit") - 0.1, K.wahwah(False), 0.4)
    e(a + S.sl("hit"), K.metal(), 0.4)  # armata w górę
    e(a + S.sl("left") - 0.2, kroki(1.4, 0.11, 0.5), 0.7)
    e(a + S.po_kw(-0.2) + 0.45, K.thud(0.4), 0.6)  # porwany spada
    # 9 Fort McHenry
    a = ustaw(8)
    t_m, t_h = S.sl("McHenry", koniec=True), S.sl("hours")
    for t0 in (0.7, 1.5):  # ciche rakiety przed ostrzałem (pod lektorem)
        e(a + t0, K.whoosh(1.0, 900, 5000), 0.2)
        e(a + t0 + 1.0, K.crack(0.35), 0.15)
    for i, t0 in enumerate(t0 for t0 in (t_m + 0.05 + 0.5 * k for k in range(4)) if t0 < t_h + 0.6):
        if i == 2:
            e(a + t0, K.whoosh(1.0, 900, 5000), 0.4)
            e(a + t0 + 1.0, K.crack(0.35), 0.4)
        else:
            e(a + t0, K.strzal(), 0.55)
            e(a + t0 + 1.0, K.boom(), 0.4)
    e(a + t_h + 0.2, K.trzepot(), 0.3)  # świt: ptaki
    e(a + S.sl("flag") - 0.25, K.trzepot(), 0.5)  # flaga łopocze
    # 10 hymn
    a = ustaw(9)
    e(a + S.sl("lawyer") - 0.4, K.stuk(), 0.4)
    e(a + S.sl("wrote"), K.pisanie(1.6, 0.08), 1.0)
    e(a + S.sl("wrote") + 0.2, K.dzwoneczki(1.2, 6, 23), 0.5)  # nuty
    for k, t0 in enumerate((S.sl("anthem") - 0.1, S.sl("anthem") + 0.3, S.sl("anthem") + 0.7, S.sl("anthem") + 1.1)):
        e(a + t0, K.crack(0.35), 0.35)  # fajerwerki
        e(a + t0 + 0.05, K.dzwoneczki(0.6, 4, 40 + k), 0.4)
    e(R.DUR - R.KURTYNA_KONIEC, K.kurtyna_zasuwa(), 0.8)
    poz = R.SCENES[R.KOL.index("pozar")]
    pa = ustaw(R.KOL.index("pozar"))
    return tor, gagi, [(pa + S.sl("White") - 0.4, pa + S.sl("White") - 0.05)]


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
