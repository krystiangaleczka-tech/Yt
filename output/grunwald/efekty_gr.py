"""Dźwięk Shortsa „Grunwald 1410” bez lektora: muzyka (Studio: Muzyka, a2) i efekty (Efekty, a3) + podgląd z lektorem.

Dźwięki bazowe (kurtyna, tętent, nitki, zawieszki, BOING, metal, bęben, gong, instrument dęty) to synteza z silnika dźwięku
„Szamila” (output/szamil-diuna/efekty.py — rodzaje dźwięków już zatwierdzone przez reżysera), wczytana bez jego rozpiski.
Nowe jest tylko brzmienie muzyki (średniowiecze): szałamaja z burdonem i lutnią na mapie, bębny wojenne i rogi w bitwie,
cisza i niski gong przy śmierci Wielkiego Mistrza, fanfara przy hołdzie — ten rodzaj dźwięku idzie do reżysera jako
próbka (Podręcznik → Dźwięk; zgoda zapisywana w Studio).

Efekty stoją na słowach lektora (scena_gr.sl ze znaczników nagrań) — te same chwile co wydarzenia w rysunku.
Muzyka schodzi o 8 dB pod lektorem (efekty o 4 dB), na puentach gagów robi krótki przystanek.

  python3 -I efekty_gr.py   → dzwiek_en/muzyka.wav, dzwiek_en/efekty.wav, dzwiek_en/podglad_z_lektorem.wav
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
import scena_gr as S  # noqa: E402
from dane import LEKTOR  # noqa: E402

SR = K.SR
DUR = R.DUR
NS = int(math.ceil(DUR * SR)) + SR


def ustaw(i):
    """Kwestia ujęcia i (do scena_gr.sl) — tak jak render.uloz."""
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


# ---------- instrumenty (nowe brzmienie: średniowiecze) ----------

SZALAMAJA = ((900, 500, 1.0), (1900, 700, 0.7), (3000, 900, 0.3))  # nosowy, jasny dęty
ROG = ((480, 260, 1.0), (1100, 450, 0.55), (2200, 700, 0.15))  # róg/trąba
DUDY = ((700, 600, 1.0), (1600, 900, 0.5))  # burdon


def szalamaja(m, dur, vel=0.6):
    return K._dech(m, dur, vel, SZALAMAJA, vib=10, atak=0.03, szum=0.05, seed=3) * 0.15


def rog(m, dur, vel=0.6):
    return K._dech(m, dur, vel, ROG, vib=6, bend=-40, atak=0.05, szum=0.03, seed=5) * 0.18


def burdon(m, dur, vel=0.5):
    x = K._dech(m, dur, vel, DUDY, vib=2, atak=0.4, szum=0.02, seed=7) * 0.1
    n = len(x)
    e = np.clip(np.arange(n) / (0.5 * SR), 0, 1) * np.clip((n - np.arange(n)) / (0.6 * SR), 0, 1)
    return x * e


def lutnia(m, vel=0.5):
    return K.banjo(m, vel) * 0.8


def beben(vel=0.7, f=62):
    return K.drum(0.9, f) * vel


def bebenek(vel=0.5):
    return K.knock(420, 0.12) * vel * 0.5


# ---------- muzyka ----------

def fraza(tor, t0, nuty, krok, instr, vel=0.6, legato=0.92):
    """nuty: lista (midi albo None — pauza, długość w krokach)."""
    t = t0
    for m, d in nuty:
        if m is not None:
            wstaw(tor, t, instr(m, krok * d * legato, vel))
        t += krok * d
    return t


D_TEMAT = [(74, 1), (76, 1), (77, 1), (79, 1), (81, 2), (79, 1), (77, 1), (76, 1), (77, 1), (79, 1), (76, 1), (74, 3), (None, 1),
           (81, 1), (84, 1), (83, 1), (81, 1), (79, 1), (81, 1), (77, 1), (76, 1), (74, 1), (76, 1), (77, 1), (76, 1), (74, 3), (None, 1)]
FANFARA = [(62, 1), (66, 1), (69, 1), (74, 3), (None, 1), (69, 1), (74, 1), (78, 1), (81, 4)]


def muzyka(gagi, cisza):
    tor = np.zeros(NS)
    t_bitwa = R.SCENES[R.KOL.index("grunwald")][0]
    t_mistrz = R.SCENES[R.KOL.index("mistrz")][0]
    t_hold = R.SCENES[R.KOL.index("hold")][0]
    # 1) mapa: taniec — burdon D/A, lutnia na ćwierćnutach, bębenek, szałamaja z tematem
    krok = 0.25
    wstaw(tor, 0.2, burdon(50, t_bitwa - 0.4, 0.5))
    wstaw(tor, 0.2, burdon(57, t_bitwa - 0.4, 0.35))
    b = 0.4
    i = 0
    while b < t_bitwa - 0.3:
        wstaw(tor, b, lutnia([50, 57, 62, 57][i % 4], 0.45))
        if i % 2 == 0:
            wstaw(tor, b, bebenek(0.6 if i % 4 == 0 else 0.35))
        b += krok * 2
        i += 1
    fraza(tor, 0.9, D_TEMAT, krok * 2, szalamaja, 0.55)
    # 2) bitwa: bębny wojenne, burdon nisko, rogi na wejściach ujęć, ostinato lutni
    wstaw(tor, t_bitwa, burdon(38, t_mistrz - t_bitwa, 0.6))
    wstaw(tor, t_bitwa, burdon(45, t_mistrz - t_bitwa, 0.4))
    b, i = t_bitwa, 0
    while b < t_mistrz - 0.4:
        wstaw(tor, b, beben(0.9 if i % 4 == 0 else 0.55, 58 if i % 4 == 0 else 66))
        wstaw(tor, b + 0.3, lutnia(38 if i % 2 == 0 else 45, 0.4))
        b += 0.6
        i += 1
    for klucz in ("grunwald", "pogon", "sekretarz"):
        t0 = R.SCENES[R.KOL.index(klucz)][0]
        fraza(tor, t0 + 0.1, [(62, 1), (69, 1), (74, 2)], 0.3, rog, 0.7)
    # 3) śmierć Mistrza: muzyka milknie, burdon cicho, niski gong na „dead”
    a = ustaw(R.KOL.index("mistrz"))
    wstaw(tor, t_mistrz, burdon(38, R.SCENES[R.KOL.index("mistrz")][1] - t_mistrz, 0.25))
    wstaw(tor, a + S.sl("dead"), K.gong(4.0, 55) * 0.5)
    # 4) hołd: fanfara i temat w D-dur (mixolidyjsko), akord na zasunięciu kurtyny
    fraza(tor, t_hold + 0.3, FANFARA, 0.26, rog, 0.75)
    wstaw(tor, t_hold + 0.3, burdon(50, DUR - t_hold, 0.45))
    wstaw(tor, t_hold + 0.3, burdon(57, DUR - t_hold, 0.3))
    fraza(tor, t_hold + 3.4, [(74, 1), (78, 1), (81, 2), (79, 1), (78, 1), (76, 1), (74, 3)], 0.34, szalamaja, 0.5)
    for m in (50, 57, 62, 66):
        wstaw(tor, DUR - 1.0, rog(m, 1.0, 0.45))
    # przystanki muzyki na puentach gagów (−9 dB na 0,6 s) i cisza przed śmiercią Mistrza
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
    """Podsłuch ujęć: każda tabliczka (scena_gr.ZNAKI) z chwilą zjazdu, w czasie Shortsa."""
    S.ZNAKI.clear()
    for i, (a, b, *_) in enumerate(R.SCENES):
        t = a
        while t < b:
            R.uloz(t)
            t += 0.25
    start = {k: R.SCENES[i][0] for i, k in enumerate(R.KOL)}
    return sorted((start[k] + t0, txt) for k, t0, txt in S.ZNAKI if k in start)


def rog_fraza(nuty, krok=0.13, vel=0.6):
    out = np.zeros(int((len(nuty) * krok + 1.0) * SR))
    for n, m in enumerate(nuty):
        x = rog(m, krok * 0.9, vel)
        i0 = int(n * krok * SR)
        out[i0:i0 + len(x)] += x[:len(out) - i0]
    return out


# tabliczki-gagi: dźwięk puenty (pozostałe tabliczki — sam szelest papieru i stuk zawieszki)
ZNAK_DZWIEK = {
    "WELCOME!": lambda: rog_fraza([62, 69], 0.16, 0.5),
    "HEY!": lambda: K.pisk() * 0.5,
    "WAIT!": lambda: K.slide(False, 0.5) * 0.4,
    "HMPH!": lambda: K.whoosh(0.3, 600, 2500) * 0.5,
    "THANKS!": lambda: K.dzwoneczki(0.5, 2, 4) * 0.6,
    "OOF": lambda: K.thud(0.4) * 0.5,
    "HOT!": lambda: K.syk(0.6) * 0.4,
    "BYE!": lambda: K.whoosh(0.5, 400, 3000) * 0.6,
    "NOPE.": lambda: K.hooves(1.2, 8.0) * 0.5,
    "PROMOTED!": lambda: rog_fraza([62, 66, 69, 74], 0.12, 0.6),
    "FINALLY.": lambda: K.dzwoneczki(1.2, 6, 21) * 0.6,
    "?!": lambda: K.slide(False, 0.4) * 0.5,
}


def efekty():
    tor = np.zeros(NS)
    gagi = []

    def e(t, x, g=1.0):
        wstaw(tor, t, x, g)

    # każda tabliczka: stuk zawieszki przy zjeździe + dźwięk puenty
    for t, txt in znaki():
        e(t + 0.1, K.zawieszka_snd(), 0.45)
        if txt in ZNAK_DZWIEK:
            e(t + 0.3, ZNAK_DZWIEK[txt]())
            gagi.append(t + 0.3)
    # 1 zaproszenie
    a = ustaw(0)
    e(0.0, K.kurtyna_rozsuwa(), 0.8)
    e(a + S.sl("Polish") - 0.25, K.stuk(), 0.6)
    t_g = a + S.sl("German") - 0.2
    for n in range(3):
        e(t_g + 0.15 * n, K.nitka(), 0.5)
        e(t_g + 0.15 * n + 0.8, K.thud(0.3), 0.35)  # lądowanie na mapie
    e(a + S.sl("fight") - 0.1, K.sword(0.4), 0.6)
    e(a + S.sl("pagan") - 0.2, K.stuk(), 0.5)
    e(a + S.sl("pagan"), K.stuk(), 0.5)
    e(a + 1.6, K.trzepot(), 0.35)  # mewa nad Bałtykiem
    e(a + 3.6, K.trzepot(), 0.3)
    e(a + S.sl("never"), K.boing(), 0.8)
    gagi.append(a + S.sl("never") + 0.1)
    # 2 państwo
    a = ustaw(1)
    for n in range(4):
        e(a + S.sl("built") + 0.25 * n, K.whoosh(0.35, 1200, 6000), 0.35)
    e(a + S.sl("largest") - 0.1, K.slide(False, 0.9), 0.5)
    e(a + S.sl("largest") + 0.8, K.metal(), 0.8)
    e(a + S.sl("largest") + 0.85, K.dzwoneczki(0.8), 0.4)
    gagi.append(a + S.sl("largest") + 0.8)
    e(a + S.sl("largest") + 1.35, K.slide(True, 0.45), 0.35)  # zamek kurczy się zawstydzony
    e(a + S.sl("grabbed"), K.whoosh(0.4, 500, 3000), 0.5)
    e(a + S.sl("grabbed") + 0.25, K.rattle(0.9), 0.4)
    # 3 ślub
    a = ustaw(2)
    e(a + S.sl("queen") - 0.25, K.stuk(), 0.5)
    e(a + S.sl("ruler") - 0.25, K.stuk(), 0.5)
    t_g = a + S.po_kw(-0.2)
    e(t_g + 0.1, K.dzwoneczki(1.2, 7, 3), 0.6)
    e(t_g + 0.2, K.zawieszka_snd(), 0.6)
    for n in range(4):
        e(t_g + 0.12 + 0.18 * n, K.klik(), 0.4)  # serca
    e(t_g + 0.45, K.wahwah(True), 0.6)
    gagi.append(t_g + 0.45)
    # 4 Grunwald
    a = ustaw(3)
    e(a, K.whoosh(0.6, 300, 2500), 0.5)
    e(a + S.sl("lined") - 0.3, K.marching(2.5), 0.6)
    e(a + S.sl("lined") + 0.3, K.trzepot(), 0.5)
    t_b = a + S.sl("biggest") - 0.5
    for n in range(8):  # spóźniony krzyżak dzwoni zbroją
        e(t_b + 0.22 * n, K.knock(520 + 40 * (n % 2), 0.1), 0.35)
    # 5 miecze
    a = ustaw(4)
    e(a + S.sl("sent") - 0.6, K.marching(1.2), 0.4)
    e(a + S.sl("two") - 0.05, K.sword(0.4), 0.7)
    e(a + S.sl("two"), K.dzwoneczki(0.4, 2, 9), 0.5)
    t_g = a + S.po_kw(-0.1)
    e(t_g + 0.15, K.metal(), 0.5)
    # 6 upał
    a = ustaw(5)
    e(a + 0.1, K.slide(True, 1.1), 0.4)
    t_e = a + S.sl("sun") - 0.2
    e(t_e, K.whoosh(0.4, 1500, 6000), 0.4)
    e(t_e + 0.45, K.plask(), 0.6)  # jajko na hełmie
    e(t_e + 0.5, K.syk(2.0), 0.35)  # smaży się
    e(a + S.sl("armour"), K.syk(1.5), 0.3)
    e(a + S.sl("hours") + 0.4, K.klik(), 0.6)
    t_g = a + S.po_kw(-0.15)
    e(t_g + 0.1, K.syk(0.5), 0.5)
    e(t_g + 0.5, K.metal(), 0.9)
    gagi.append(t_g + 0.5)
    # 7 pogoń
    a = ustaw(6)
    e(a + S.sl("fled") - 0.1, K.hooves(1.6, 7.0), 0.6)
    e(a + S.sl("chased") - 0.3, K.hooves(2.0, 7.0), 0.6)
    e(a + S.sl("came") - 0.1, K.hooves(1.4, 7.0), 0.7)
    e(a + S.sl("came") + 0.3, K.wahwah(True), 0.6)
    gagi.append(a + S.sl("came") + 0.5)
    # 8 sekretarz
    a = ustaw(7)
    e(a + S.sl("charged") - 0.4, K.hooves(2.2, 8.0), 0.7)
    e(a + S.sl("secretary") - 0.3, K.whoosh(0.3, 800, 4000), 0.5)
    e(a + S.sl("knocked"), K.krach(), 0.6)
    e(a + S.sl("knocked") + 0.05, K.metal(), 0.7)
    e(a + S.sl("knocked") + 0.4, K.dzwoneczki(1.0), 0.4)
    gagi.append(a + S.sl("knocked") + 0.05)
    e(a + S.po_kw(-0.1) + 0.1, K.plask(), 0.5)  # król klepie sekretarza
    # 9 Mistrz (bez gagu)
    a = ustaw(8)
    e(a + S.sl("dead"), K.thud(0.8), 0.5)
    e(a + S.sl("dead") + 0.1, K.whoosh(1.2, 200, 1200), 0.3)
    for n in range(4):
        e(a + S.sl("dead") + 1.2 + 0.25 * n, K.thud(0.4), 0.25)
    # 10 hołd
    a = ustaw(9)
    e(a, K.whoosh(0.6, 300, 2500), 0.4)
    for n in range(5):
        e(a + S.sl("Grand") - 0.6 + 0.24 * n, K.stuk(), 0.4)
    e(a + S.sl("knelt"), K.thud(0.4), 0.5)
    e(a + S.sl("knelt") + 0.2, K.dzwoneczki(0.6, 4, 13), 0.45)  # straż podrzuca włócznie
    e(a + S.sl("king") + 0.25, K.dzwoneczki(1.5, 9, 31), 0.35)  # konfetti
    e(DUR - R.KURTYNA_KONIEC, K.kurtyna_zasuwa(), 0.8)
    mistrz = R.SCENES[R.KOL.index("mistrz")]
    return tor, gagi, [(mistrz[0] + 0.2, mistrz[1] - 0.1)]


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
