"""Dźwięk Shortsa „Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts” bez lektora: muzyka (Studio: Muzyka, a2)
i efekty (Efekty, a3) + podgląd z lektorem.

Dźwięki bazowe (kurtyna, nitki, tabliczki, pukanie, drzwi, kot, moneta, kasa, pieczątka, BOING, oklaski, tłum, flesze,
świerszcze, blacha, bas, perkusja) to synteza z silnika dźwięku „Szamila” (output/szamil-diuna/efekty.py — rodzaje dźwięków
już zatwierdzone przez reżysera), wczytana bez jego rozpiski. Nowe jest brzmienie muzyki (Litwa 1992, 1.12): własny „jam”
zespołu z garażu w San Francisco w duchu rocka psychodelicznego końca lat 60. — organy Hammonda z wirującym głośnikiem,
gitara szarpana z lekkim przesterem, bas i perkusja w shufflu, akordy E–D–A–E (miksolidyjski), i krótki chorał blachy
ZSRR w c-moll z werblem przy złocie z 1988 r. Ten rodzaj dźwięku idzie do reżysera jako próbka (Podręcznik → Dźwięk; zgoda
zapisywana w Studio). Melodie i układy są własne (bez cudzych utworów, bez cytatów z Grateful Dead).

Muzyka w opowieści: hala w Barcelonie — szmer tłumu, „jam” wchodzi razem z zerwaniem dresów (0,5 s); Sabonis 1988 — chorał
ZSRR, na „1992” zgrzyt płyty i powrót „jamu”; mapa — „jam” ścichnięty, na „broke” urywa się; San Francisco — „jam”;
garaż i czek — metal (reżyser 1.12: „to zrób jakiś metal”): własny riff na E z przesterem, podwójna stopa, przez
bramę głucho, po jej podniesieniu na całego (to oni grają), przy czeku ciszej; stragan — „jam” jasny z tłumem;
półfinał — muzyka milknie przed Dream Teamem (ciężkie kroki, gwizdek, cisza); mecz o brąz — bicie serca i bas;
wynik — werbel, wsad, syrena, „jam” wraca; koniec — „jam” do kurtyny (pętla: początek ma szmer tłumu).

Efekty stoją na słowach lektora (scena_lt.sl ze znaczników nagrań) — te same chwile co wydarzenia w rysunku; każdy znak
(tabliczka, zawieszka, dymek, „+1”) ma swój dźwięk z podsłuchu ujęć (scena_lt.ZNAKI), przejścia między ujęciami — szum
przelotu, trzask spalanego papieru albo dzwoneczek pierścienia.

  python3 -I efekty_lt.py   → dzwiek_en/muzyka.wav, dzwiek_en/efekty.wav, dzwiek_en/podglad_z_lektorem.wav
  python3 -I efekty_lt.py probka   → dzwiek_en/probka_muzyki.wav (sama muzyka: chorał ZSRR, zgrzyt, „jam” z gitarą)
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
import scena_lt as S  # noqa: E402
import ujecia as U  # noqa: E402
from dane import LEKTOR  # noqa: E402

SR = K.SR
DUR = R.DUR
NS = int(math.ceil(DUR * SR)) + SR


def ustaw(i):
    """Kwestia ujęcia i (do scena_lt.sl) — tak jak render.uloz; zwraca początek ujęcia w Shortsie."""
    a, b, txt, vs, vl = R.SCENES[i]
    S.KWESTIA.update(klucz=R.KOL[i], start=vs, dl=vl, txt=txt, slowa=R.slowa(R.KOL[i]))
    return a


def ujecie(k):
    i = R.KOL.index(k)
    return ustaw(i), R.SCENES[i][1]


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


def tt(n):
    return np.arange(n) / SR


def N(sec):
    return max(1, int(round(sec * SR)))


RNG = np.random.default_rng(1992)
try:
    from scipy.signal import lfilter as _lfilter
except ImportError:  # bez scipy: jednobiegunowy filtr próbka po próbce
    def _lfilter(b, a, x):
        out, acc = np.empty_like(x), 0.0
        for j, v in enumerate(x):
            acc = b[0] * v - a[1] * acc
            out[j] = acc
        return out


# ---------- instrumenty (nowe brzmienie: „jam” z garażu i blacha ZSRR) ----------

def organy(nuty, dur, vel=0.5):
    """Organy z wirującym głośnikiem: suwaki 16'–8'–5⅓'–4'–2' (harmoniczne 1, 2, 3, 4, 8), drżenie 6,3 Hz, klik klawisza."""
    n = N(dur + 0.12)
    t = tt(n)
    les = 2 * math.pi * 6.3 * t
    out = np.zeros(n)
    for j, m in enumerate(nuty):
        f = mtof(m)
        ph = 2 * math.pi * f * t + 0.6 * np.sin(les + j)  # wirujący głośnik: lekka modulacja fazy
        for h, a in ((0.5, 0.45), (1, 1.0), (1.5, 0.55), (2, 0.5), (4, 0.22)):
            if f * h < 6000:
                out += a * np.sin(h * ph)
    out *= 1 + 0.18 * np.sin(les)  # drżenie głośności
    out += K.band(RNG.normal(0, 1, n), 1500, 6000) * np.exp(-t / 0.006) * 0.6  # klik
    obw = np.minimum(1, t / 0.012) * np.clip(1 - (t - dur) / 0.1, 0, 1)
    return out * obw * vel * 0.045 / max(1, len(nuty)) ** 0.5


def gitara(m, dur=0.3, vel=0.5, slide=0.0):
    """Gitara elektryczna, szarpana: struna Karplusa–Stronga, piórko, lekki przester i barwa przez filtr; slide — podciągnięcie
    struny o tyle półtonów na początku (do nuty)."""
    f = mtof(m)
    n = N(dur + 0.25)
    L = max(2, int(round(SR / f)))
    y = np.zeros(n + L + 1)
    y[:L] = RNG.uniform(-1, 1, L) * np.hanning(L) ** 0.3
    d = 0.996
    y[L] = 0.5 * y[0] * d
    k = L + 1
    while k < n + 1:
        e = min(k + L, n + 1)
        y[k:e] = 0.5 * (y[k - L:e - L] + y[k - L - 1:e - L - 1]) * d
        k = e
    y = y[:n]
    if slide:
        t = tt(n)
        # podciągnięcie: czytamy strunę szybciej na początku (przesunięcie wysokości)
        r = 2 ** (-slide / 12 * np.exp(-t / 0.06))
        idx = np.clip(np.cumsum(r), 0, n - 1)
        y = np.interp(idx, np.arange(n), y)
    y = np.tanh(2.2 * y) / math.tanh(2.2)
    # barwa: jednobiegunowy dolnoprzepustowy (wzmacniacz)
    a = math.exp(-2 * math.pi * 3200 / SR)
    z = _lfilter([1 - a], [1, -a], y)
    t = tt(n)
    z *= np.clip(1 - (t - dur) / 0.12, 0, 1)
    return z * vel * 0.22


def bas(m, dur=0.3, vel=0.6):
    return K.bas(m, vel, dur) * 1.1


def stopa(vel=0.6):
    return K.stopa(vel) * 1.6


def werbel(vel=0.5):
    return K.werbel(vel) * 0.9


def hihat(vel=0.4, otwarty=False):
    n = N(0.35 if otwarty else 0.06)
    t = tt(n)
    return K.band(RNG.normal(0, 1, n), 6000, 14000) * np.exp(-t / (0.12 if otwarty else 0.018)) * vel * 0.16


def talerz(vel=0.6, sec=1.6):
    n = N(sec)
    t = tt(n)
    x = K.band(RNG.normal(0, 1, n), 3000, 13000) * np.exp(-t / 0.55)
    x += K.band(RNG.normal(0, 1, n), 400, 2500) * np.exp(-t / 0.05) * 0.5
    return x * vel * 0.22


def blacha(m, dur=0.5, vel=0.6):
    return K.blacha(m, dur, vel)


def kotly(vel=0.6, f=55):
    return K.drum(1.2, f) * vel * 0.9


# ---------- muzyka ----------

BPM = 112
BEAT = 60 / BPM
TAKT = 4 * BEAT
POCZ = U.ZRYW  # pierwszy takt „jamu” na zerwaniu dresów — siatka taktów wspólna dla całego Shortsa
SWING = 0.62  # ósemki w shufflu: pierwsza 62 % ćwierćnuty

# akordy taktów (E–D–A–E, miksolidyjski), głosy organów i bas
AKORDY = [(52, (56, 59, 64, 68)), (50, (54, 57, 62, 66)), (45, (57, 61, 64, 69)), (52, (56, 59, 64, 71))]
# własna melodia gitary na cztery takty (ósemki: (midi albo None, ile ósemek, podciągnięcie))
GITARA = [
    [(76, 1, 0), (None, 1, 0), (79, 1, 1), (81, 1, 0), (83, 2, 2), (81, 1, 0), (79, 1, 0)],
    [(78, 1, 0), (81, 1, 0), (83, 1, 0), (86, 2, 2), (83, 1, 0), (81, 1, 0), (78, 1, 0)],
    [(76, 2, 2), (73, 1, 0), (76, 1, 0), (81, 2, 0), (None, 2, 0)],
    [(83, 1, 0), (81, 1, 0), (79, 1, 0), (76, 1, 0), (79, 1, 1), (76, 3, 0)],
]
# chorał ZSRR (własny): c-moll, ćwierćnuty po 0,8 s
CHORAL = [((48, 55, 60, 63), 67), ((41, 53, 56, 60), 68), ((48, 55, 60, 63), 67), ((43, 55, 59, 62), 65), ((48, 55, 60, 63), 72),
          ((44, 56, 60, 63), 72), ((43, 55, 59, 62), 71), ((48, 55, 60, 63), 72)]


def osemki(t0, t1):
    """Chwile ósemek w shufflu od t0 do t1 na wspólnej siatce: (czas, numer ósemki w takcie, numer taktu)."""
    k0 = math.floor((t0 - POCZ) / BEAT)
    for k in range(k0, int((t1 - POCZ) / BEAT) + 2):
        b = POCZ + k * BEAT
        for j, off in enumerate((0.0, SWING * BEAT)):
            t = b + off
            if t0 <= t < t1:
                yield t, (k % 4) * 2 + j, k // 4


def jam(tor, t0, t1, poziom=1.0, perkusja=True, organy_on=True, gitara_on=False, bas_on=True, solo=False):
    """„Jam” od t0 do t1 na wspólnej siatce taktów: organy grają akord na raz i „i” dwójki, bas pryma–kwinta–oktawa,
    perkusja: stopa na 1 i 3, werbel na 2 i 4, hi-hat na ósemkach; gitara — melodia na cztery takty (solo: oktawę wyżej
    i gęściej)."""
    for t, e, takt in osemki(t0, t1):
        root, glosy = AKORDY[takt % 4]
        if organy_on and e in (0, 3):
            wstaw(tor, t, organy(glosy, BEAT * (1.4 if e == 0 else 1.0), 0.55 * poziom))
        if bas_on:
            if e == 0:
                wstaw(tor, t, bas(root - 12 if root > 47 else root, BEAT * 0.9, 0.75 * poziom))
            elif e == 3:
                wstaw(tor, t, bas(root - 12 + 7 if root > 47 else root + 7, BEAT * 0.4, 0.55 * poziom))
            elif e == 4:
                wstaw(tor, t, bas(root if root > 47 else root + 12, BEAT * 0.8, 0.6 * poziom))
            elif e == 7:
                wstaw(tor, t, bas((root - 12 if root > 47 else root) + 10, BEAT * 0.3, 0.45 * poziom))
        if perkusja:
            if e in (0, 4) or (e == 5 and takt % 2):
                wstaw(tor, t, stopa(0.8 * poziom))
            if e in (2, 6):
                wstaw(tor, t, werbel(0.6 * poziom))
            wstaw(tor, t, hihat((0.55 if e % 2 == 0 else 0.35) * poziom, otwarty=(e == 7 and takt % 4 == 3)))
    if gitara_on:
        k = math.floor((t0 - POCZ) / TAKT)
        while POCZ + k * TAKT < t1:
            tb = POCZ + k * TAKT
            pos = 0
            for m, d, sl in GITARA[k % 4]:
                beat_i, half = divmod(pos, 2)
                tn = tb + beat_i * BEAT + (SWING * BEAT if half else 0.0)
                if m is not None and t0 <= tn < t1:
                    wstaw(tor, tn, gitara(m + (12 if solo else 0), BEAT * d * 0.5 * 0.95, (0.6 if solo else 0.45) * poziom, slide=sl))
                pos += d
            k += 1
    # ogon za t1 wyciszony
    a1 = int(t1 * SR)
    if a1 < len(tor):
        tor[a1:] *= 0


def choral(tor, t0, t1, krok=0.8, poziom=1.0):
    """Chorał blachy ZSRR: akordy co `krok` s, melodia trąbki na górze, kotły na każdy akord."""
    t, i = t0, 0
    while t < t1 - 0.1:
        akord, mel = CHORAL[i % len(CHORAL)]
        d = min(krok, t1 - t) * 0.97
        for m in akord:
            wstaw(tor, t, blacha(m, d, 0.42 * poziom))
        wstaw(tor, t, blacha(mel, d, 0.6 * poziom))
        wstaw(tor, t, kotly(0.45 * poziom, 49 if i % 2 == 0 else 55))
        t += krok
        i += 1


# ---------- metal w garażu (reżyser 1.12: „Jaką oni tam grają muzykę w tej bramie?” → „To zrób jakiś metal”) ----------

BPM_M = 160
S16 = 60 / BPM_M / 4
# własny riff na dwa takty szesnastek: None — pauza, (m, otwarty): akord kwintowy (m, m+7, m+12); stłumiony = krótkie „czug”
_C = (40, False)
RIFF = [_C, _C, _C, _C, _C, _C, (43, True), None, _C, _C, _C, _C, _C, _C, (46, True), (45, True),
        _C, _C, _C, _C, _C, _C, (43, True), None, _C, _C, (41, True), None, (40, True), None, None, None]


# reżyser 2.12: „zamień muzykę metal na metal w naszym stylu, ale piosenki Spooky Scary Skeleton” — piosenka Andrew Golda
# jest chroniona (Content ID), więc własny „taniec kościotrupów” w tym klimacie: d-moll, riff z trytonem (D–As), ksylofon
# z kości gra upiorną chromatyczną melodię (własna, nie z tej piosenki)
_D = (38, False)
RIFF_KOSCI = [_D, _D, _D, None, _D, _D, (44, True), None, _D, _D, _D, None, (41, True), None, (40, True), (39, True),
              _D, _D, _D, None, _D, _D, (44, True), None, _D, (45, True), None, (44, True), (43, True), None, (38, True), None]
KOSCI = [(74, 1), (77, 1), (81, 1), (80, 1), (81, 2), (None, 1), (77, 1), (74, 1), (73, 1), (74, 1), (77, 1), (76, 2), (None, 2),
         (81, 1), (80, 1), (79, 1), (78, 1), (77, 2), (None, 1), (76, 1), (74, 1), (77, 1), (73, 2), (74, 2), (None, 2)]


def ksylofon(m, vel=0.6):
    """Ksylofon z kości: drewniane uderzenie (alikwoty sztabki 1 : 3,93 : 9,6), szybkie wygaszanie i stuknięcie pałki."""
    f = mtof(m)
    n = N(0.4)
    t = tt(n)
    x = np.sin(2 * math.pi * f * t) * np.exp(-t / 0.13) + 0.5 * np.sin(2 * math.pi * 3.93 * f * t) * np.exp(-t / 0.04)
    if 9.6 * f < SR / 2:
        x += 0.22 * np.sin(2 * math.pi * 9.6 * f * t) * np.exp(-t / 0.012)
    x += K.band(RNG.normal(0, 1, n), 2000, 8000) * np.exp(-t / 0.004) * 0.4
    return x * vel * 0.3


def _dolnoprzepust(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    return _lfilter([1 - a], [1, -a], x)


def akord_przester(m, dur, vel=0.6, tlumiony=False):
    """Gitara z mocnym przesterem: trzy struny Karplusa–Stronga (pryma, kwinta, oktawa) przez tanh i filtr kolumny;
    stłumiony dłonią — szybko gasnący i ciemniejszy."""
    n = N(dur + (0.04 if tlumiony else 0.25))
    out = np.zeros(n)
    d = 0.982 if tlumiony else 0.997
    for j, mm in enumerate((m, m + 7, m + 12)):
        L = max(2, int(round(SR / mtof(mm))))
        y = np.zeros(n + L + 1)
        y[:L] = RNG.uniform(-1, 1, L)
        y[L] = 0.5 * y[0] * d
        k = L + 1
        while k < n + 1:
            e_ = min(k + L, n + 1)
            y[k:e_] = 0.5 * (y[k - L:e_ - L] + y[k - L - 1:e_ - L - 1]) * d
            k = e_
        out += y[:n] * (1.0 if j == 0 else 0.75)
    t = tt(n)
    out *= np.clip(1 - (t - dur) / 0.03, 0, 1)
    x = np.tanh(9.0 * out)
    x = _dolnoprzepust(_dolnoprzepust(x, 1700 if tlumiony else 3400), 4800)
    return x * vel * 0.5


def metal(tor, t0, t1, kotwica, poziom=1.0, przez_brame=False, riff=None, kosci=False):
    """Metal od t0 do t1 na siatce szesnastek od `kotwica` (riff ciągnie się przez cięcia): gitara z riffu, bas na
    ósemkach, podwójna stopa na szesnastkach, werbel na 2 i 4, crash na raz, hi-hat na ósemkach. przez_brame — głucho,
    przez zamkniętą bramę garażu (tylko doły)."""
    x = np.zeros(len(tor))
    riff = riff or RIFF
    mel = {}
    pos = 0
    for m_, d_ in KOSCI:  # melodia ksylofonu na 32 szesnastki
        if m_ is not None:
            mel[pos] = m_
        pos += d_
    i = math.ceil((t0 - kotwica) / S16 - 1e-6)
    while kotwica + i * S16 < t1:
        t = kotwica + i * S16
        krok = i % 32
        ev = riff[krok]
        if kosci and krok in mel:
            wstaw(x, t, ksylofon(mel[krok], 0.75))
        if ev:
            m, otw = ev
            dl = S16 * (2.8 if otw else 0.85)
            wstaw(x, t, akord_przester(m, dl, 0.7, not otw))
        if krok % 2 == 0:
            wstaw(x, t, bas(ev[0] if ev else riff[0][0], S16 * 1.7, 0.85))
        wstaw(x, t, stopa(0.8 if krok % 2 == 0 else 0.55))
        if krok % 8 == 4:
            wstaw(x, t, werbel(0.85))
        if krok % 16 == 0:
            wstaw(x, t, talerz(0.75, 1.0))
        elif krok % 2 == 0:
            wstaw(x, t, hihat(0.5))
        i += 1
    if przez_brame:
        x = _dolnoprzepust(_dolnoprzepust(x, 420), 420) * 1.6
    a1 = int(t1 * SR)
    x[a1:] = 0
    tor += x * poziom


def zgrzyt_plyty():
    """Zgrzyt płyty (scratch): szum z szybko opadającą wysokością, dwa pociągnięcia."""
    out = np.zeros(N(0.45))
    for t0, d, w_dol in ((0.0, 0.16, False), (0.18, 0.22, True)):
        n = N(d)
        t = tt(n)
        f = np.linspace(400, 2200, n) if not w_dol else np.linspace(2200, 250, n)
        ph = 2 * math.pi * np.cumsum(f) / SR
        x = (np.sin(ph) * 0.5 + K.band(RNG.normal(0, 1, n), 800, 5000) * 0.6) * np.sin(math.pi * t / d)
        i = N(t0)
        out[i:i + n] += x[:len(out) - i]
    return out * 0.35


def muzyka(gagi, cisza):
    tor = np.zeros(NS)
    czesci = []

    def odcinek(t0, t1, fn, ogon=0.25):
        x = np.zeros(NS)
        fn(x)
        a0, a1 = int(max(0, t0) * SR), int(t1 * SR)
        x[:a0] = 0
        x[a1 + int(ogon * SR):] = 0
        czesci.append(x)

    pa, pa1 = ujecie("podium_a")
    pb, pb1 = ujecie("podium_b")
    t92 = pb + S.sl("1992")
    # 1) hala: „jam” wchodzi na zerwaniu dresów, z talerzem
    def hak(x):
        wstaw(x, POCZ, talerz(0.8))
        jam(x, POCZ, pb + 0.2, 1.0, gitara_on=False)
        a = ustaw(0)
        jam(x, a + S.sl("Grateful") - 0.1, pb + 0.2, 0.9, perkusja=False, organy_on=False, bas_on=False, gitara_on=True)
    odcinek(0.0, pb + 0.2, hak)
    # 2) Sabonis 1988: chorał ZSRR, na „1992” zgrzyt płyty i „jam” wraca
    def sab(x):
        choral(x, pb + 0.15, t92 - 0.1, krok=0.78)
        wstaw(x, t92 - 0.15, zgrzyt_plyty())
        wstaw(x, t92 + 0.1, talerz(0.6))
        jam(x, t92 + 0.1, pb1, 0.85, gitara_on=True)
    odcinek(pb, pb1, sab)
    # 3) mapa: „jam” ścichnięty (bez perkusji), urywa się na „broke”
    ma, ma1 = ujecie("mapa")
    t_broke = ma + S.sl("broke", n=1)
    odcinek(ma, t_broke - 0.05, lambda x: jam(x, ma - 0.1, t_broke - 0.05, 0.6, perkusja=False), ogon=0.05)
    odcinek(t_broke + 0.9, ma1, lambda x: jam(x, t_broke + 0.9, ma1 + 0.2, 0.5, perkusja=False, organy_on=False))
    # 4) San Francisco: „jam” z perkusją
    dr, dr1 = ujecie("drzwi")
    odcinek(dr - 0.2, dr1, lambda x: jam(x, dr - 0.2, dr1 + 0.2, 0.75))
    # 5) garaż (reżyser 1.12: „to zrób jakiś metal”): przez zamkniętą bramę metal słychać głucho, po otwarciu na całego
    ga, ga1 = ujecie("garaz")
    t_otw = ga + S.sl("garage") + 0.3
    odcinek(ga, t_otw, lambda x: metal(x, ga, t_otw + 0.05, t_otw, 0.12, przez_brame=True, riff=RIFF_KOSCI, kosci=True), ogon=0.05)
    odcinek(t_otw, ga1, lambda x: metal(x, t_otw, ga1 + 0.05, t_otw, 0.55, riff=RIFF_KOSCI, kosci=True), ogon=0.05)
    # 6) czek: dalej w garażu — ten sam riff ciszej, w tle
    cz, cz1 = ujecie("czek")
    odcinek(cz, cz1, lambda x: metal(x, cz, cz1 + 0.05, t_otw, 0.33, riff=RIFF_KOSCI, kosci=True), ogon=0.05)
    # 7) stragan: „jam” jasny, z gitarą
    ko, ko1 = ujecie("koszulki")
    odcinek(ko - 0.3, ko1, lambda x: (jam(x, ko - 0.3, ko1 + 0.1, 0.9), jam(x, ko - 0.3, ko1 + 0.1, 0.8, perkusja=False,
                                                                               organy_on=False, bas_on=False, gitara_on=True)))
    # 8) półfinał: „jam” do „Dream Team”, potem kroki i cisza (efekty)
    pf, pf1 = ujecie("polfinal")
    t_dt = pf + S.sl("Dream")
    odcinek(pf - 0.2, t_dt - 0.3, lambda x: jam(x, pf - 0.2, t_dt - 0.3, 0.7), ogon=0.08)
    # 9) mecz o brąz: bicie serca (stopa) i bas na E, organy cicho
    br, br1 = ujecie("braz")
    t_g_br = br + S.po_kw(0.0)

    def serce(x):
        t = br + 0.1
        while t < t_g_br - 0.4:
            wstaw(x, t, stopa(0.7))
            wstaw(x, t + 0.22, stopa(0.45))
            wstaw(x, t, bas(40, 0.5, 0.5))
            t += 0.72
        wstaw(x, br + 0.1, organy((52, 59, 64), t_g_br - br - 0.5, 0.35))
    odcinek(br, t_g_br - 0.3, serce, ogon=0.1)
    # 10) wynik: werbel do wsadu, „jam” wraca na „82”
    wy, wy1 = ujecie("wynik")
    t_won = wy + S.sl("Lithuania", koniec=True)
    t_82 = wy + U.sl_liczba("82", "eighty")
    odcinek(wy, t_won + 0.4, lambda x: wstaw(x, wy + 0.05, U_tremolo(t_won + 0.35 - wy - 0.05, 0.5)))
    odcinek(t_82 - 0.05, wy1, lambda x: (wstaw(x, t_82 - 0.05, talerz(0.8)), jam(x, t_82 - 0.05, wy1 + 0.3, 1.0),
                                         jam(x, t_82 - 0.05, wy1 + 0.3, 0.9, perkusja=False, organy_on=False, bas_on=False,
                                             gitara_on=True)))
    # 11) koniec: „jam” do kurtyny, ostatni akord wybrzmiewa
    kn, kn1 = ujecie("koniec")

    def fin(x):
        jam(x, kn - 0.2, kn1 - 0.5, 1.0)
        jam(x, kn - 0.2, kn1 - 0.5, 0.9, perkusja=False, organy_on=False, bas_on=False, gitara_on=True)
        wstaw(x, kn1 - 0.5, organy(AKORDY[0][1], 0.5, 0.5))
        wstaw(x, kn1 - 0.5, bas(40, 0.45, 0.6))
    odcinek(kn - 0.2, kn1, fin, ogon=0.0)
    for x in czesci:
        tor += x
    # szmer na początku jest w efektach (tłum hali) — pętla: koniec → początek bez szwu
    g = np.ones(NS)
    for t in gagi:
        i0, i1 = int(t * SR), int((t + 0.6) * SR)
        g[i0:i1] = np.minimum(g[i0:i1], 10 ** (-9 / 20))
    for t0, t1 in cisza:
        g[int(t0 * SR):int(t1 * SR)] = np.minimum(g[int(t0 * SR):int(t1 * SR)], 0.25)
    sm = np.convolve(g, np.ones(2205) / 2205, mode="same")
    return tor * sm * 0.6  # poziom jak w Shortsie o Włoszech (muzyka ok. −26 dB RMS)


def U_tremolo(sec, vel=0.5, krok=0.055):
    """Werbel na tremolo (warkot) narastający do wsadu."""
    out = np.zeros(N(sec + 0.3))
    t = 0.0
    while t < sec:
        x = K.werbel(vel * (0.4 + 0.6 * (t / max(sec, 0.01))))
        i = N(t)
        out[i:i + len(x)] += x[:len(out) - i]
        t += krok
    return out * 0.5


# ---------- efekty na słowach ----------

def znaki():
    """Podsłuch ujęć: każdy znak (scena_lt.ZNAKI) z chwilą wyskoku, w czasie Shortsa."""
    S.ZNAKI.clear()
    for i, (a, b, *_) in enumerate(R.SCENES):
        t = a
        while t < b:
            R.uloz(t)
            t += 0.25
    start = {k: R.SCENES[i][0] for i, k in enumerate(R.KOL)}
    return sorted((start[k] + t0, txt) for k, t0, txt in S.ZNAKI if k in start)


def kroki(sec, krok=0.2, vel=0.4, f=180):
    out = np.zeros(N(sec + 0.3))
    t, i = 0.0, 0
    while t < sec:
        x = K.knock(f + 40 * (i % 2), 0.08) * vel
        j = N(t)
        out[j:j + len(x)] += x[:len(out) - j]
        t += krok
        i += 1
    return out


def kozlowanie(chwile, vel=0.5):
    """Odbicia piłki od parkietu w podanych chwilach (od początku dźwięku)."""
    out = np.zeros(N(max(chwile) + 0.4))
    for c in chwile:
        x = (K.knock(140, 0.12) + K.thud(0.12) * 0.4) * vel
        j = N(c)
        out[j:j + len(x)] += x[:len(out) - j]
    return out


def kot_wrzask():
    """Kot trafiony piłką za kadrem: krótkie, wysokie, wściekłe „MRAAU!” (miauknięcie z silnika Szamila o kwintę wyżej,
    szybsze i ostrzejsze) i syknięcie."""
    x = K.kot_snd()
    idx = np.arange(0, len(x) - 1, 1.5)
    y = np.interp(idx, np.arange(len(x)), x)
    y = np.tanh(y * 6) * 0.3
    t = tt(len(y))
    y *= 1 + 0.4 * np.sin(2 * math.pi * 28 * t)  # drżenie wrzasku
    out = np.zeros(len(y) + N(0.5))
    out[:len(y)] += y
    s_ = K.syk(0.4) * 2.2
    i = N(0.3)
    out[i:i + len(s_)] += s_[:len(out) - i]
    return out


def swish():
    """Piłka przez siatkę: krótki szelest."""
    n = N(0.3)
    t = tt(n)
    return K.band(RNG.normal(0, 1, n), 2500, 9000) * np.sin(math.pi * t / 0.3) * 0.25


def toczenie(sec):
    """Piłka toczy się po ramionach: niski szum z falowaniem obrotu."""
    n = N(sec)
    t = tt(n)
    return K.band(RNG.normal(0, 1, n), 80, 600) * (0.6 + 0.4 * np.sin(2 * math.pi * 9 * t)) * np.sin(math.pi * t / sec) * 0.35


def syrena(sec=0.9):
    """Syrena końca meczu: dwa tony prostokątne naraz."""
    n = N(sec)
    t = tt(n)
    x = np.sign(np.sin(2 * math.pi * 330 * t)) + 0.7 * np.sign(np.sin(2 * math.pi * 415 * t))
    x = K.band(x, 200, 3000)
    return x * np.minimum(1, t / 0.02) * np.clip((sec - t) / 0.05, 0, 1) * 0.12


def wiwat(sec):
    """Wiwat tłumu: oklaski i szum głosów rosnący i opadający."""
    n = N(sec)
    t = tt(n)
    glosy = K.band(RNG.normal(0, 1, n), 300, 2800) * (0.7 + 0.3 * np.sin(2 * math.pi * 1.3 * t)) * 0.18
    return (K.oklaski(sec) * 0.9 + glosy) * np.minimum(1, t / 0.25) * np.clip((sec - t) / 0.8, 0, 1)


def gwizdek_sedziego():
    return K.gwizdek() * 0.7


# znaki-gagi: dźwięk puenty (pozostałe tabliczki — sam „pop”)
ZNAK_DZWIEK = {
    "WAIT… WHAT?": lambda: K.slide(False, 0.45) * 0.45,
    "IT'S COMPLICATED.": lambda: K.slide(True, 0.3) * 0.25,  # krótko — zaraz po nim wrzeszczy kot za kadrem
    "NO!": lambda: K.drzwi() * 0.0,  # trzask drzwi stoi w efektach ujęcia
    "OUCH!": lambda: K.dzwoneczki(0.8, 4, 61) * 0.5,
    "THESE GUYS? FAMOUS?": lambda: K.slide(False, 0.4) * 0.3,
    "$5,000": lambda: K.kasa() * 0.6,
    "LICENSE TO SELL": lambda: K.stempel() * 0.8,
    "?": lambda: K.boing(True) * 0.7,
    "DREAM TEAM WHO?": lambda: K.boing(True) * 0.7,
    "*DUSTS OFF*": lambda: K.miotelka(0.6) * 1.2,
    "HI…": lambda: K.swierszcze(1.2) * 0.9,
    "+1 BRONZE": lambda: K.coin() * 0.6,
    "+2": lambda: K.coin() * 0.45,
    "BLOCKADE": lambda: K.stempel() * 0.7,
}
GAGI = ("WAIT… WHAT?", "IT'S COMPLICATED.", "OUCH!", "THESE GUYS? FAMOUS?", "?", "DREAM TEAM WHO?", "*DUSTS OFF*", "HI…")
ZAWIESZKI = ("BARCELONA 1992", "SEOUL 1988", "1990", "GRATEFUL DEAD")
PISANE = ("THESE GUYS? FAMOUS?",)


def efekty():
    tor = np.zeros(NS)
    gagi = []

    def e(t, x, g=1.0):
        wstaw(tor, t, x, g)

    pierwsza_barcelona = True
    for t, txt in znaki():
        if txt in ZAWIESZKI and (txt != "BARCELONA 1992" or pierwsza_barcelona):
            e(t, K.zawieszka_snd(), 0.5)
            pierwsza_barcelona = pierwsza_barcelona and txt != "BARCELONA 1992"
        else:
            e(t + 0.02, K.tab_snd(), 0.35)
        if txt in PISANE:
            e(t + 0.12, K.pisanie(len(txt) / S.PISANIE, 0.05), 0.5)
        if txt in ZNAK_DZWIEK:
            e(t + 0.08, ZNAK_DZWIEK[txt]())
        if txt in GAGI:
            gagi.append(t + 0.08)
    # przejścia między ujęciami
    for i, (rodzaj, d) in R.PRZ.items():
        a = R.SCENES[i][0]
        if rodzaj == "zoom":
            e(a - d / 2, K.whoosh(d + 0.2, 300, 4000), 0.7)
        elif rodzaj == "spal":  # trzask kończy się przed pierwszym słowem (Whisper na miksie 1.12: „Tie-dye” → „Pie die”)
            ogien = K.fire(d)
            ogien *= np.clip(np.linspace(1.6, 0.0, len(ogien)), 0, 1)
            e(a - d - 0.05, ogien, 0.6)  # cały przed cięciem — pod pierwszym słowem robił z „Tie-dye” „I died”
            e(a - d - 0.05, K.papierek(d * 0.8), 0.5)  # też przed cięciem
        elif rodzaj == "pierscien":
            e(a - d / 2, K.whoosh(d, 600, 2500), 0.5)
            e(a - 0.05, K.dzwoneczki(0.5, 3, 31 + i), 0.5)
        elif rodzaj == "przetarcie":
            e(a - d / 2, K.whoosh(d + 0.1, 800, 5000), 0.7)

    # 1 podium (hak): kurtyna, tłum hali, zerwanie dresów, flaga, skok, medale, kosz i kościotrup
    a, a1 = ujecie("podium_a")
    e(0.0, K.kurtyna_rozsuwa(), 0.25)
    e(0.0, K.tlum(a1 - a + 0.3), 0.8)
    for i in range(3):
        tr = U.ZRYW + 0.08 * i
        e(tr - 0.05, K.papierek(0.25), 0.7)
        e(tr, K.whoosh(0.5, 500, 3500), 0.45)
    e(U.ZRYW + 0.1, wiwat(1.6), 0.7)
    t_lit = a + S.sl("Lithuania")
    e(t_lit - 0.12, K.whoosh(0.55, 300, 2500), 0.5)  # flaga wystrzeliwuje na maszt
    e(t_lit + 0.4, K.dzwoneczki(0.6, 3, 11), 0.45)
    t_up = a + S.sl("up")
    for i in range(3):
        e(t_up - 0.14 + 0.07 * i + 0.4, K.thud(0.3), 0.35)  # lądowanie po skoku
    t_br = a + S.sl("bronze")
    for i in range(3):
        e(t_br + 0.09 * i + 0.42, K.coin(0.6), 0.35)
    for c in (S.sl("1992"), S.sl("Olympic"), S.sl("bronze") + 0.4):
        e(a + c, K.aparat(), 0.5)
        e(a + c + 0.05, K.flesz(), 0.25)
    t_dr = a + S.sl("dressed")
    for i in range(3):
        e(t_dr + 0.06 * i + 0.3, K.thud(0.25), 0.25)
    t_gd, t_dd = a + S.sl("Grateful"), a + S.sl("Dead")
    e(t_gd - 0.45, K.nitka(), 0.5)  # kosz zjeżdża
    e(t_gd - 0.1, K.whoosh(0.4, 200, 1800), 0.55)  # kościotrup wyskakuje
    e(t_dd + 0.3, K.obrecz(0.9), 1.0)
    e(t_dd + 0.33, swish(), 0.9)
    e(t_dd + 0.35, wiwat(1.4), 0.8)
    t_g = a + S.po_kw(0.05)
    e(t_g + 0.1, K.trzepot(), 0.35)  # Amerykanin obraca się

    # 2 Sabonis: wjazd, kozłowanie, podrzut, złoto, flaga ZSRR, obrót jak kartka, równoważnia z piłką, strzępy flagi
    b, b1 = ujecie("podium_b")
    e(b, K.whoosh(0.5, 300, 2500), 0.55)
    e(b + 0.45, K.thud(0.4), 0.5)
    t_won = b + S.sl("won")
    KOZ0, KOZ_T = 0.55, 0.42
    chw = []
    c = KOZ0 + KOZ_T / 2
    while b + c < t_won - 0.05:
        chw.append(c)
        c += KOZ_T
    if chw:
        e(b, kozlowanie(chw, 0.55), 0.8)
    e(t_won - 0.05, K.whoosh(0.5, 400, 3000), 0.5)  # podrzut za kadr
    e(t_won, K.papierek(1.2), 0.35)  # konfetti
    t_gold = b + S.sl("gold")
    e(t_gold - 0.35, K.nitka(), 0.5)
    e(t_gold + 0.1, K.coin(0.8), 0.6)
    for cc in (t_won, t_gold):
        e(cc, K.aparat(), 0.5)
    t_sov = b + S.sl("Soviet")
    e(t_sov - 0.1, K.whoosh(0.9, 200, 1500), 0.4)  # flaga ZSRR w górę
    e(t_sov + 0.6, K.trzepot(), 0.4)
    t92 = b + S.sl("1992")
    e(t92 - 0.1, K.trzepot(), 0.6)  # obrót jak kartka
    e(t92 + 0.15, K.whoosh(0.8, 1500, 300), 0.4)  # flaga ZSRR spada
    e(t92 + 0.9, K.thud(0.4), 0.3)
    ROZ0 = t92 + 0.3
    B_LAD, T_SP = ROZ0 + 0.3, ROZ0 + 0.35
    T_N, T_L = T_SP + 0.4, T_SP + 0.85
    T_R = T_L + 0.85
    e(B_LAD - 0.45, K.nitka(), 0.45)
    e(B_LAD, K.coin(0.7), 0.45)
    e(T_SP, K.whoosh(0.4, 1800, 400), 0.4)  # piłka spada zza kadru
    e(T_N, toczenie(T_L - T_N + 0.1), 0.8)
    e(T_L + 0.1, toczenie(T_R - T_L - 0.1), 0.8)
    # reżyser 1.12: „jak ta piłka z ramienia spada za kadr, zrób dźwięk, jakby walnął kota” — głuche uderzenie za kadrem
    # i wrzask trafionego kota z syknięciem
    e(T_R + 0.42, K.thud(0.4), 0.9)
    e(T_R + 0.47, kot_wrzask(), 1.0)
    t_beat = b + S.sl("beat")
    e(t_beat + 0.1, K.papierek(0.7), 0.5)

    # 3 mapa: lot, oderwanie Litwy, strzałka, szlaban, beczki, skarbonka, licznik do zera, ćma
    m, m1 = ujecie("mapa")
    t_brk = m + S.sl("broken")
    e(t_brk - 0.05, K.zgniot(), 0.4)
    e(t_brk, K.papierek(0.4), 0.6)  # papier się odrywa
    e(t_brk + 0.35, K.dzwoneczki(0.5, 3, 21), 0.45)
    t_new = m + S.sl("new")
    e(t_new - 0.1, K.slide(True, 0.5), 0.3)  # strzałka
    e(t_new + 0.25, K.metal(), 0.5)  # szlaban
    e(t_new + 0.2, K.kola(0.9), 0.35)  # beczki jadą i zawracają
    t_bk = m + S.sl("broke", n=1)
    e(t_bk - 0.15, K.boing(True), 0.4)  # skarbonka wyskakuje
    e(t_bk, K.zegar(0.7), 0.5)  # licznik leci w dół
    e(t_bk + 0.75, K.thud(0.4), 0.5)  # $0
    e(m + S.po_kw(0.0), K.trzepot(), 0.4)  # ćma

    # 4 San Francisco: kroki, pukanie, drzwi, tramwaj, kot, uderzenie w nadproże
    d, d1 = ujecie("drzwi")
    t_kn, t_san = d + S.sl("knocking"), d + S.sl("San")
    # reżyser 2.12: chód równym tempem — pukania na „NBA” i na „knocking on doors” (chwile jak w ujecia.s_drzwi)
    T_K1, T_K2 = d + S.sl("star") - 0.6, t_kn + 0.25
    t_g_d = d + S.po_kw(0.0)
    for a_, b_ in ((d, T_K1 - 0.2), (T_K1 + 0.5, T_K2 - 0.2), (T_K2 + 0.45, t_g_d - 0.1)):
        e(a_, kroki(b_ - a_, 0.24, 0.3), 0.6)
    for tk in (T_K1, T_K2):
        for j in range(3):
            e(tk - 0.2 + 0.08 * j, K.knock(230, 0.15), 0.6)
    e(T_K1 + 0.05, K.skrzyp(0.2), 0.3)
    e(T_K1 + 0.43, K.drzwi(), 0.7)
    e(T_K2 + 0.1, K.kot_snd(), 0.7)
    e(T_K2 + 0.53, K.drzwi(), 0.6)
    e(t_san - 0.25, K.dzwonek(), 0.5)
    e(t_san - 0.05, K.dzwonek(), 0.45)
    e(t_san - 0.2, K.kola(1.3), 0.3)  # tramwaj
    # gag (reżyser 1.12): chłopak z okna żółtego domu zrzuca piłkę na głowę — rzut, „bonk”, odbicia w dół ulicy
    t_traf = d + S.po_kw(0.0) + 0.1
    e(t_traf - 0.45, K.whoosh(0.4, 500, 2500), 0.4)
    e(t_traf, K.knock(170, 0.2), 1.0)
    e(t_traf + 0.02, K.boing(True), 0.55)
    e(t_traf + 0.05, kozlowanie([0.32, 0.62, 0.86], 0.35), 0.7)

    # 5 garaż: pukanie w bramę, brama rolowana w górę, „COME IN!”, dymek
    g, g1 = ujecie("garaz")
    t_gar = g + S.sl("garage")
    for j in range(3):
        e(t_gar - 0.7 + 0.12 * j, K.knock(520, 0.12), 0.5)
    e(t_gar - 0.05, K.zgrzyt(0.8), 0.35)
    e(t_gar - 0.05, kroki(0.8, 0.05, 0.25, 900), 0.4)  # klekot listew bramy
    # reżyser 1.12: „i pierdolnij w talerz z perkusji” — na końcu kwestii pałeczka wali w crash: talerz + uderzenie bębna
    t_tal = g + S.sl("rehearsing", koniec=True) - 0.05
    e(t_tal - 0.12, K.whoosh(0.15, 1500, 6000), 0.4)  # zamach pałeczki
    e(t_tal, talerz(1.0, 2.6), 1.5)
    e(t_tal, stopa(1.0), 1.0)
    e(t_tal, K.drum(0.6, 90), 0.5)

    # 6 czek: podpis, licznik, kasa, karton, koszulki, tie-dye
    c0, c1 = ujecie("czek")
    t_ch = c0 + S.sl("check")
    e(t_ch - 0.25, K.podpis_snd(), 0.6)
    e(t_ch + 0.15, K.zegar(0.5), 0.4)
    t_sell, t_sh = c0 + S.sl("sell"), c0 + S.sl("shirts")
    e(t_sell - 0.4, K.whoosh(0.45, 1500, 300), 0.4)
    e(t_sell + 0.02, K.thud(0.5), 0.6)  # karton ląduje
    for i in range(3):
        e(t_sh + 0.08 * i, K.boing(True), 0.2)
    e(c0 + S.po_kw(-0.35), K.dzwoneczki(0.3, 3, 41), 0.4)  # czek robi się tie-dye (krótko: dzwonki brzmiały pod „Tie-dye”)

    # 7 stragan: tłum, koszulki na sznurku, kościotrup i kosz, kibice, licznik
    k0, k1 = ujecie("koszulki")
    t_td = k0 + S.sl("Tie")
    # Whisper na miksie 1.12: trzask, szmer i kliknięcia pod „Tie-dye” robiły z niego „I died” — tłum dopiero po słowie,
    # kliknięcia koszulek na sznurku zaraz po „dye”
    e(t_td + 0.55, K.tlum(k1 - t_td - 0.55), 0.6)
    for i in range(5):
        e(t_td + 0.62 + 0.12 * i, K.klik(), 0.6)
    t_col = k0 + S.sl("colors")
    e(t_col, K.dzwoneczki(0.7, 3, 47), 0.45)
    t_sk = k0 + S.sl("skeleton")
    e(t_sk - 0.4, K.nitka(), 0.4)
    e(t_sk - 0.1, K.whoosh(0.35, 200, 1800), 0.5)
    e(t_sk + 0.65, K.obrecz(0.9), 1.0)
    e(t_sk + 0.67, swish(), 0.9)
    t_fan = k0 + S.sl("Fans")
    e(t_fan - 0.1, kroki(0.6, 0.11, 0.4), 0.6)
    e(t_fan + 0.4, K.zegar(1.2), 0.35)
    e(t_fan + 1.6, K.kasa(), 0.5)
    e(t_fan + 0.55, K.trzepot(), 0.5)  # kibic obraca się jak kartka
    e(t_fan, wiwat(1.5), 0.5)

    # 8 półfinał: hala, kozłowanie, tablica, ciężkie kroki Dream Teamu, „crushed”, otrzepywanie
    p0, p1 = ujecie("polfinal")
    e(p0, K.tlum(p1 - p0), 0.8)
    t_cr = p0 + S.sl("crushed")
    # reżyser 1.12: mini dwutakt, wyskok i rzut do kosza (chwile jak w ujecia.s_polfinal)
    DWU0, KROK = 0.15, 0.2
    T_WYS = DWU0 + 2 * KROK
    T_RZ, T_KOSZ = T_WYS + 0.17, T_WYS + 0.17 + 0.55
    for j in range(2):
        e(p0 + DWU0 + KROK * j + 0.15, K.knock(210, 0.08), 0.5)  # kroki
    e(p0 + DWU0 + KROK + 0.12, K.pisk(), 0.12)  # pisk buta przed wyskokiem
    e(p0 + T_RZ - 0.05, K.whoosh(0.5, 400, 2500), 0.45)
    e(p0 + T_KOSZ, K.obrecz(0.6), 0.8)
    e(p0 + T_KOSZ + 0.02, swish(), 0.9)
    e(p0 + T_KOSZ + 0.4, kozlowanie([0.0, 0.3, 0.52], 0.35), 0.6)
    e(p0 + T_KOSZ + 0.05, K.oklaski(1.0), 0.35)
    e(p0 + S.sl("semifinal") - 0.5, K.nitka(), 0.45)
    t_dt = p0 + S.sl("Dream")
    for i in range(3):
        for j in range(2):
            e(t_dt - 0.35 + 0.1 * i + 0.25 * j, stopa(0.9), 0.9)  # ciężkie kroki olbrzymów
    e(t_dt + 0.1, K.dzwoneczki(0.8, 4, 53), 0.35)  # gwiazdki
    e(t_cr + 0.05, syrena(0.5), 0.8)
    e(t_cr + 0.05, K.klik(), 0.8)  # tablica przeskakuje
    # reżyser 1.12: zawodnik Dream Teamu wali Litwina w głowę i wbija go w parkiet (chwile jak w ujecia.s_polfinal)
    t_wal = t_cr + 0.4
    e(t_wal - 0.35, K.whoosh(0.35, 300, 2500), 0.5)  # zamach
    e(t_wal, K.knock(110, 0.25), 0.9)  # „bonk” w głowę
    e(t_wal, K.boom(), 0.5)
    e(t_wal + 0.03, K.crack(0.35), 0.8)  # pękające klepki
    e(t_wal + 0.05, K.papierek(0.4), 0.5)  # drzazgi
    e(t_wal + 0.35, K.wahwah(False), 0.35)
    e(p0 + S.po_kw(0.15), K.boing(True), 0.6)  # wyskakuje z dziury

    # 9 mecz o brąz: tablica, medal na nitce, wbiegają EUN, złote medale z 1988 r., zdjęcie z Seulu, „HI…”
    z0, z1 = ujecie("braz")
    e(z0, K.tlum(z1 - z0), 0.7)
    t_bg = z0 + S.sl("bronze")
    e(t_bg - 0.5, K.nitka(), 0.45)
    e(t_bg - 0.2, K.nitka(), 0.35)
    t_team = z0 + S.sl("team")
    e(t_team - 0.25, kroki(0.5, 0.06, 0.4, 260), 0.6)
    e(t_team - 0.25, K.whoosh(0.5, 400, 3000), 0.5)
    t_four = z0 + U.sl_liczba("4", "four")
    for i in range(8):
        e(t_four + 0.05 * i, K.coin(0.4), 0.18)
    e(t_four + 0.35, K.aparat(), 0.6)
    e(t_four + 0.4, K.flesz(), 0.3)

    # 10 wynik: bieg, wyskok, wsad, syrena, wiwat, flagi, kościotrup, „+1 BRONZE”
    w0, w1 = ujecie("wynik")
    t_won2 = w0 + S.sl("Lithuania", koniec=True)
    e(t_won2 - 0.6, kroki(0.6, 0.12, 0.45), 0.6)
    e(t_won2, K.whoosh(0.4, 300, 2500), 0.6)
    e(t_won2 + 0.4, K.obrecz(1.0), 1.1)
    e(t_won2 + 0.42, K.krach(), 0.3)  # kosz się trzęsie
    e(t_won2 + 0.45, swish(), 0.9)
    t_82b = w0 + U.sl_liczba("82", "eighty")
    e(t_82b, syrena(0.9), 0.9)
    e(t_82b, K.klik(), 0.8)
    e(t_82b + 0.05, wiwat(w1 - t_82b + 0.5), 1.0)
    e(t_82b + 0.1, K.papierek(1.2), 0.4)  # flagi spadają
    e(t_82b + 0.5, K.whoosh(0.3, 200, 1600), 0.4)  # kościotrup wyskakuje

    # 11 koniec: tłum, kosz, kościotrup i wsad, kurtyna (pętla)
    n0, n1 = ujecie("koniec")
    e(n0, K.tlum(n1 - n0), 0.8)
    t_gdk, t_ddk = n0 + S.sl("Grateful"), n0 + S.sl("Dead")
    e(t_gdk - 0.45, K.nitka(), 0.5)
    e(t_gdk - 0.1, K.whoosh(0.4, 200, 1800), 0.55)
    e(t_ddk + 0.3, K.obrecz(0.9), 1.0)
    e(t_ddk + 0.33, swish(), 0.9)
    e(t_ddk + 0.35, wiwat(1.4), 0.8)
    # Gemini 1.12: bez ogonka po puencie — „fump” spotykającej się kurtyny (0,8 s od startu dźwięku) na ostatniej klatce
    e(R.DUR - 0.8, K.kurtyna_zasuwa(), 0.25)
    # cisza muzyki: półfinał od „crushed” (muzyka i tak milknie) i chwila zgrzytu płyty
    # cisza muzyki: chwila zgrzytu płyty i pierwsze słowo stoiska — „Tie-dye” (Whisper na miksie 1.12: „I die”)
    return tor, gagi, [(t92 - 0.2, t92 + 0.05), (t_td - 0.12, t_td + 0.4)]


def ease_out_lektora(x, sr, sek, db):
    """Łagodne ściszenie końca kwestii (dane.LEKTOR_EASE_OUT): od `sek` s przed końcem głosu do jego końca wzmocnienie
    schodzi krzywą ease z 1 do 10^(db/20) i tak zostaje do końca pliku."""
    import numpy as _np
    glos = _np.nonzero(_np.abs(x) > 0.01)[0]
    if not len(glos):
        return x
    koniec = glos[-1] / sr
    t = _np.arange(len(x)) / sr
    u = _np.clip((t - (koniec - sek)) / sek, 0, 1)
    u = u * u * (3 - 2 * u)
    return x * (1 + (10 ** (db / 20) - 1) * u)


def lektor():
    from dane import LEKTOR_EASE_OUT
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
        if R.KOL[i] in LEKTOR_EASE_OUT:
            x = ease_out_lektora(x, SR, *LEKTOR_EASE_OUT[R.KOL[i]])
        wstaw(tor, a + vs, x)
    return tor


def zapisz(path, x):
    x = np.tanh(x * 1.2) * 0.9
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def probka():
    """Sama muzyka do zgody reżysera: chorał ZSRR (4 s), zgrzyt płyty, „jam” z gitarą (8 taktów), metal z garażu (4 takty)."""
    global NS
    sec = 4.0 + 0.4 + 8 * TAKT + 64 * (60 / 160 / 4) + 1.0
    NS = N(sec)
    tor = np.zeros(NS)
    choral(tor, 0.1, 4.0, krok=0.78)
    wstaw(tor, 3.95, zgrzyt_plyty())
    global POCZ
    pocz0 = POCZ
    POCZ = 4.3
    t1 = POCZ + 8 * TAKT
    wstaw(tor, POCZ, talerz(0.8))
    jam(tor, POCZ, t1, 1.0)
    x = np.zeros(NS)
    jam(x, POCZ, t1, 0.9, perkusja=False, organy_on=False, bas_on=False, gitara_on=True)
    tor += x
    # metal z garażu (reżyser 1.12): 4 takty riffu po „jamie”
    metal(tor, t1, t1 + 4 * 4 * 4 * S16, t1, 0.55, riff=RIFF_KOSCI, kosci=True)
    POCZ = pocz0
    OUT.mkdir(exist_ok=True)
    zapisz(OUT / "probka_muzyki.wav", tor * 0.75)
    print(f"próbka muzyki: {sec:.1f} s, szczyt {np.abs(tor).max():.2f}")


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
    wycisz = np.clip(np.linspace(1, 0, N(0.04)) , 0, 1)  # bez trzasku na ostatniej próbce (pętla)
    mu[-len(wycisz):] *= wycisz
    ef[-len(wycisz):] *= wycisz
    zapisz(OUT / "muzyka.wav", mu)
    zapisz(OUT / "efekty.wav", ef)
    zapisz(OUT / "podglad_z_lektorem.wav", vo + 0.8 * mu + ef)
    print(f"dźwięk: {DUR:.1f} s, gagi {len(gagi)}, muzyka {np.abs(mu).max():.2f}, efekty {np.abs(ef).max():.2f}, lektor {np.abs(vo).max():.2f}")


if __name__ == "__main__":
    if sys.argv[1:] == ["probka"]:
        probka()
    else:
        main()
