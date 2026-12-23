"""Efekty i tła miejsc filmu o Nintendo → dzwiek_proba/efekty.m4a.

Wersja robocza, obok efekty.py: film (zloz.py) jej nie używa, wynik trafia do osobnego katalogu dzwiek_proba.

Co i kiedy brzmi, stoi w docs/filmy/nintendo/ujecia/dzwieki.py; tutaj jest, JAK to brzmi. Każdy efekt składa się z warstw:
nagranie z paczki CC0, uderzenie prawdziwego instrumentu z banku albo model (tarcie, wiatr, silnik, bąbelki). Warstwy są wyrównane
głośnością, więc 0 dB w dzwieki.py znaczy to samo dla każdego efektu. Powtórzenia lekko się różnią (wysokość, głośność, nagranie).
Każde ujęcie dostaje pogłos swojego miejsca. Głosy ludzi to tylko tłum z syntezatora mowy (nigdy szum), kichnięcie gra orkiestra.

  python3 output/nintendo/efekty_wg_rysunku.py                — cała ścieżka
  python3 output/nintendo/efekty_wg_rysunku.py --proba stempel chwyt … [plik.wav]   — same efekty, jeden po drugim
"""
import hashlib
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "docs/filmy/nintendo/ujecia")]

import brzmienia as B  # noqa: E402
import dane  # noqa: E402
import dzwieki as D  # noqa: E402
import os_lektora as L  # noqa: E402
from muzyka_proba import nuta  # noqa: E402

SR = B.SR
EFEKTY_DB = -26.0       # głośność (ważona) całej ścieżki bez lektora
WZOR_DB = -25.0         # najgłośniejsze 60 ms efektu „0 dB” przed wyrównaniem całości
POD_LEKTOREM_DB = -5.0  # efekty ciszej pod kwestią (Podręcznik → Dźwięk)


# ---------- modele: to, czego nie ma w nagraniach ----------

def _os(dl):
    return np.arange(max(8, int(dl * SR)), dtype=np.float32) / SR


def _wolno(r, n, co, lo=0.0, hi=1.0):
    """Powolna losowa krzywa: nowa wartość co `co` sekund, łagodne przejścia."""
    k = int(n / SR / co) + 4
    v = r.uniform(lo, hi, k)
    x = np.arange(n) / (co * SR) + r.uniform(0, 1)
    i = x.astype(int)
    f = x - i
    f = f * f * (3 - 2 * f)
    return (v[i] * (1 - f) + v[i + 1] * f).astype(np.float32)


def szum(lo, hi, narost=0.02, spad=None, chropy=0.0):
    """Szum w paśmie; chropy: ile „ziarna” ma tarcie (0–1)."""
    def f(dl, r):
        t = _os(dl)
        x = B.filtr(r.standard_normal(len(t)).astype(np.float32), lo, hi)
        if chropy:
            z = B.filtr(np.abs(r.standard_normal(len(t))).astype(np.float32), 12, 60, 1)
            x *= np.clip(1 + chropy * 2.2 * z / (z.std() + 1e-9), 0, 4)
        return x * np.minimum(1, t / narost) * (np.exp(-t / spad) if spad else np.minimum(1, (dl - t) / min(0.12, dl / 3)))
    return f


def _rezonans(x, tony, wyb):
    """Pobudzenie x przez drgające ciało: suma gasnących tonów."""
    t = _os(max(wyb) * 5)
    ir = sum(np.exp(-t / w) * np.sin(2 * np.pi * f * t) * g for (f, g), w in zip(tony, wyb))
    N = 1 << int(np.ceil(np.log2(len(x) + len(ir))))
    return np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[: len(x)].astype(np.float32)


def skrzyp(od, do, cialo=420, jasno=1.0):
    """Skrzypienie: szarpnięcia tarcia `od`–`do` na sekundę w drewnie albo zawiasie."""
    def f(dl, r):
        n = int(dl * SR)
        x, t = np.zeros(n, np.float32), 0.0
        while t < dl:
            q = t / dl
            x[int(t * SR)] = r.uniform(0.5, 1) * np.sin(np.pi * min(1, q * 1.05)) ** 0.6
            t += r.normal(1, 0.10) / (od + (do - od) * q ** 1.3)
        c = cialo * r.uniform(0.94, 1.06)
        return _rezonans(x, [(c, 1), (c * 2.17, 0.8 * jasno), (c * 3.61, 0.6 * jasno), (c * 5.3, 0.3 * jasno)], [0.012, 0.008, 0.005, 0.003])
    return f


def metal(f0, wyb=0.25, stukniecia=(0.0,), chwieje=0.0):
    """Blacha, garnek, śrubka: nieharmoniczne tony, wyższe gasną szybciej."""
    def f(dl, r):
        t = _os(max(stukniecia) + wyb * 5)
        y = np.zeros(len(t), np.float32)
        for k, s in enumerate(stukniecia):
            u = t[: len(t) - int(s * SR)]
            g = 0.75 ** k
            v = sum(np.exp(-u / (wyb / m ** 0.7)) * np.sin(2 * np.pi * f0 * m * d * u) / m ** 0.5 for m, d in zip((1, 1.58, 2.24, 2.92, 3.76, 5.1), r.uniform(0.985, 1.015, 6)))
            y[len(t) - len(u):] += g * v * np.minimum(1, u / 0.0006)
        if chwieje:
            y *= 1 + 0.5 * np.sin(2 * np.pi * chwieje * t * (1 + t))
        return y
    return f


def toczenie(nisko=90, wysoko=600, obroty=4.0, zwalnia=0.0):
    """Coś ciężkiego się toczy: pomruk podłogi i stuk przy każdym obrocie."""
    def f(dl, r):
        t = _os(dl)
        x = B.filtr(r.standard_normal(len(t)).astype(np.float32), nisko, wysoko)
        faza = obroty * (t - zwalnia * t * t / (2 * dl))
        x *= 0.6 + 0.4 * np.sin(2 * np.pi * faza) ** 8 + 0.3 * _wolno(r, len(t), 0.15)
        return x * np.minimum(1, t / 0.08) * np.minimum(1, (dl - t) / 0.1)
    return f


def silnik(od=28, do=28, moc=1.0, jasno=900):
    """Silnik: zapłony `od`→`do` na sekundę, rezonans wydechu i szum."""
    def f(dl, r):
        t = _os(dl)
        fz = np.cumsum((od + (do - od) * np.clip(t / dl, 0, 1) ** 0.7) * (1 + 0.03 * _wolno(r, len(t), 0.2, -1, 1))) / SR
        x = sum(np.sin(2 * np.pi * fz * k + p) / k ** 0.8 * a for k, p, a in zip((0.5, 1, 1.5, 2, 3, 4, 6, 8), r.uniform(0, 6, 8), (0.6, 1, 0.5, 0.9, 0.7, 0.5, 0.4, 0.25)))
        x = np.tanh(1.6 * moc * x / 2.2)
        x = B.filtr(x.astype(np.float32), 50, jasno, 1) + 0.12 * B.filtr(r.standard_normal(len(t)).astype(np.float32), 200, 2500) * (0.6 + 0.4 * np.sin(2 * np.pi * fz))
        return x * np.minimum(1, t / 0.06) * np.minimum(1, (dl - t) / 0.12)
    return f


def rozrusznik(dl, r):
    a, b = 0.5, max(0.3, dl - 0.5)
    t = _os(a)
    x = B.filtr((np.sign(np.sin(2 * np.pi * 11 * t)) * np.sin(2 * np.pi * 190 * t) + 0.5 * r.standard_normal(len(t))).astype(np.float32), 120, 1800)
    return np.concatenate([0.7 * x / np.abs(x).max(), 0.9 * silnik(46, 27)(b, r)])


def babelki(gesto=26, f=420, rozrzut=1.6, dl_b=0.035):
    """Wrzenie, lanie wody, klej: pęcherzyki, każdy to krótki rosnący ton."""
    def g(dl, r):
        n = int(dl * SR)
        x = np.zeros(n + SR // 4, np.float32)
        for t in np.sort(r.uniform(0, dl, max(1, int(gesto * dl)))):
            f0, d = f * rozrzut ** r.normal(0, 1), dl_b * r.uniform(0.5, 1.6)
            u = _os(d * 4)
            b = np.sin(2 * np.pi * f0 * (u + 1.6 * u * u)) * np.exp(-u / d) * np.minimum(1, u / 0.002) * r.uniform(0.3, 1)
            i = int(t * SR)
            x[i:i + len(b)] += b[: len(x) - i]
        return x[:n]
    return g


def wiatr(nisko=180, wysoko=900, poryw=1.2, gwizd=0.0):
    def f(dl, r):
        n = int(dl * SR)
        w = r.standard_normal(n).astype(np.float32)
        y = B.filtr(w, nisko * 0.6, nisko * 1.5) * _wolno(r, n, poryw, 0.4, 1) + 0.8 * B.filtr(w, nisko, wysoko) * _wolno(r, n, poryw, 0.05, 1) ** 1.5
        if gwizd:
            fz = 2 * np.pi * np.cumsum(620 + 160 * _wolno(r, n, poryw, -1, 1)) / SR
            y += gwizd * y.std() * np.sin(fz) * _wolno(r, n, poryw, 0, 1) ** 3
        return y
    return f


def przydzwiek(f0=100, jasno=1600):
    """Buczenie transformatora i świetlówki."""
    def f(dl, r):
        t = _os(dl)
        x = sum(np.sin(2 * np.pi * f0 * k * t + p) * a for k, p, a in zip((1, 2, 3, 5, 7, 11, 15), r.uniform(0, 6, 7), (0.5, 1, 0.5, 0.45, 0.4, 0.3, 0.2)))
        return B.filtr(x.astype(np.float32), 90, jasno, 1) * (1 + 0.12 * _wolno(r, len(t), 0.4, -1, 1))
    return f


def ton(od, do, wyb=0.12, kwadrat=0.0, krzywa=1.0):
    """Ton ślizgający się `od`→`do` Hz (laser, gwizdek, zabawka)."""
    def f(dl, r):
        t = _os(dl)
        fz = 2 * np.pi * np.cumsum(od * (do / od) ** (np.clip(t / dl, 0, 1) ** krzywa)) / SR
        x = np.sin(fz)
        if kwadrat:
            x = (1 - kwadrat) * x + kwadrat * B.filtr(np.tanh(4 * np.sin(fz)).astype(np.float32), None, 6500)
        return x * np.minimum(1, t / 0.004) * np.exp(-t / wyb) * np.minimum(1, (dl - t) / 0.02)
    return f


def piski(rytm, wysokosci, dl_n=0.055, co=0.11):
    """Kieszonkowa gierka: pojedyncze piknięcia brzęczyka (własny układ, nie z żadnej gry)."""
    def f(dl, r):
        n = int(dl * SR)
        x = np.zeros(n + SR // 5, np.float32)
        for i in range(int(dl / co)):
            if rytm[i % len(rytm)] == ".":
                continue
            u = _os(dl_n)
            f0 = 440 * 2 ** ((nuta(wysokosci[(i * 7 + i // len(rytm)) % len(wysokosci)]) - 69) / 12)
            b = B.filtr(np.sign(np.sin(2 * np.pi * f0 * u)).astype(np.float32), 700, 5200) * np.minimum(1, u / 0.002) * np.minimum(1, (dl_n - u) / 0.01)
            k = int(i * co * SR)
            x[k:k + len(b)] += b[: len(x) - k] * (1 if i % 4 == 0 else 0.7)
        return x[:n]
    return f


def rozsyp(nazwy, ile, przez, v=(0.85, 1.25), gasnie=8.0):
    """Wiele drobnych nagrań rozsypanych w czasie `przez` sekund."""
    def f(dl, r):
        t = przez or dl
        y = np.zeros((int((t + 0.6) * SR), 2), np.float32)
        for i in range(ile):
            q = i / max(1, ile - 1)
            x = B.predkosc(B.nagranie(nazwy[r.integers(len(nazwy))]), r.uniform(*v))
            B.dodaj(y, x, q ** 1.2 * t + r.uniform(0, 0.02), -gasnie * q + r.uniform(-2, 2) - B.rms_db(x) - 30, r.uniform(-0.5, 0.5))
        return y
    return f


def klekot(ile, przez, od, do, rozped=1.0):
    """Drewniane nożyce ramienia: `ile` stuknięć krzyżaków, wysokość `od`→`do` (rozped < 1: coraz szybciej)."""
    def f(dl, r):
        t = przez or dl
        y = np.zeros((int((t + 0.25) * SR), 2), np.float32)
        kast, drew = B.zanik(B.zagraj([(0, (8, 115), 110, 0.0, 10, [(0, 0.3, 84, 112)])], 120, 0.22), 0.0005, 0.08), B.nagranie("foley-wood-touch")
        for i in range(ile):
            q = i / max(1, ile - 1)
            k = od * (do / od) ** q * r.uniform(0.97, 1.03)
            s = t * q ** rozped
            B.dodaj(y, B.predkosc(kast, k), s, -B.rms_db(kast) - 30 + (3 if i in (0, ile - 1) else 0) + r.uniform(-1.5, 1.5), 0.15 * (-1) ** i)
            B.dodaj(y, B.predkosc(drew, k * 0.8), s, -B.rms_db(drew) - 31, -0.15 * (-1) ** i)
        return y
    return f


def powtorz(nazwa, co, v=1.0):
    """Nagranie powtarzane co `co` s przez cały czas trwania zdarzenia."""
    def f(dl, r):
        y = np.zeros((int((dl + 0.5) * SR), 2), np.float32)
        for i in range(max(1, int(dl / co))):
            B.dodaj(y, B.predkosc(B.nagranie(nazwa), v * r.uniform(0.95, 1.05)), i * co, r.uniform(-1.5, 1.5))
        return y
    return f


ZDANIA = {
    "jp": ["sugoi desu ne", "kore wa nan desu ka", "omoshiroi na", "chotto matte kudasai", "hai hai wakarimashita", "ano hito wa dare", "mou ikkai yatte mite", "ikura desu ka", "so desu ne", "kirei da na",
           "hayaku hayaku", "doko e ikimasu ka", "minna kite kudasai", "honto ni sugoi", "ii tenki desu ne", "kodomo ga hoshigatte iru"],
    "en": ["look at that one over there", "can I have a go", "did you see his score", "one more quarter please", "that is a new machine", "I have never seen this before", "come on come on", "how much does it cost", "wait your turn",
           "you have to jump over it", "we came all the way from Tacoma", "let me try", "that was so close", "my brother is next", "what is it called", "I told you it was good"]}


@lru_cache(None)
def gwar(jezyk="jp", wysoko=1.0, ile=70, sek=24.0, pasmo=1900):
    """Gwar tłumu: kilkadziesiąt nakładających się zdań z syntezatora mowy, stłumionych tak, że nie słychać słów. Zapętla się."""
    kat = HERE / "build/dzwiek_nuty"
    kat.mkdir(parents=True, exist_ok=True)
    zd = ZDANIA[jezyk]

    def powiedz(i):
        glos = ("slt", "rms", "awb", "kal16")[i % 4]
        p = kat / f"flite_{glos}_{hashlib.sha1(zd[i % len(zd)].encode()).hexdigest()[:10]}.wav"
        if not p.exists():
            tmp = p.with_suffix(f".{i}.part.wav")
            subprocess.run(["flite", "-voice", glos, "-t", zd[i % len(zd)], "-o", str(tmp)], check=True, capture_output=True)
            tmp.replace(p)
        return B.wczytaj(p)
    with ThreadPoolExecutor(4) as p:
        glosy = list(p.map(powiedz, range(min(ile, 4 * len(zd)))))
    r = np.random.default_rng(len(jezyk) * 100 + ile)
    n = int(sek * SR)
    y = np.zeros((n, 2), np.float32)
    for i in range(ile):
        x = B.predkosc(glosy[i % len(glosy)], wysoko * r.uniform(0.82, 1.2))
        i0 = int(r.integers(n))
        idx = (i0 + np.arange(len(x))) % n
        kat_ = r.uniform(0, np.pi / 2)
        y[idx] += x * np.array([np.cos(kat_), np.sin(kat_)], np.float32) * r.uniform(0.3, 1)
    dwa = np.concatenate([y, y])  # pogłos przechodzi przez pętlę
    return B.poglos(B.filtr(dwa, 170, pasmo), 1.3, -4.0, 2200, 5)[n:2 * n]


def tlum(jezyk, wysoko=1.0, ile=70, pasmo=1900):
    def f(dl, r):
        g = gwar(jezyk, wysoko, ile, 24.0, pasmo)
        i = int(r.integers(len(g)))
        n = int(dl * SR)
        return np.take(g, np.arange(i, i + n), axis=0, mode="wrap")
    return f


def swierszcze(ile=5):
    def f(dl, r):
        n = int(dl * SR)
        t = _os(dl)[:n]
        y = np.zeros((n, 2), np.float32)
        for _ in range(ile):
            f0, co, faza, p = r.uniform(3900, 4900), r.uniform(0.55, 1.1), r.uniform(0, 1), r.uniform(0, np.pi / 2)
            q = ((t / co + faza) % 1)
            obw = (q < 0.42) * np.sin(np.pi * np.clip(q / 0.42, 0, 1)) * np.maximum(0, np.sin(2 * np.pi * 27 * t + faza * 6)) ** 2
            y += (np.sin(2 * np.pi * f0 * t) * obw * r.uniform(0.3, 1))[:, None] * np.array([np.cos(p), np.sin(p)], np.float32)
        return y
    return f


# ---------- warstwy ----------

class W:
    """Warstwa efektu: źródło (nagranie, lista wariantów, model, nuty), dB, opóźnienie, prędkość, pasmo, skrócenie."""

    def __init__(self, src, db=0.0, op=0.0, v=1.0, lo=None, hi=None, ile=None, pan=0.0, czas=None):
        self.src, self.db, self.op, self.v, self.lo, self.hi, self.ile, self.pan, self.czas = src, db, op, v, lo, hi, ile, pan, czas


class Gra:
    """Nuty na instrumencie z banku: „c5/.2@0 e5/.2@.08” (nuta/długość@opóźnienie w sekundach); perk=True: numery z zestawu."""

    def __init__(self, prog, nuty, sila=100, perk=False, sek=None):
        self.prog, self.sila, self.perk, self.n = prog, sila, perk, []
        for x in nuty.split():
            a, op = (x.split("@") + ["0"])[:2]
            w, dl = (a.split("/") + ["0.2"])[:2]
            self.n += [(float(op) * 2, float(dl) * 2, int(p) if perk else nuta(p), sila) for p in w.split("+")]
        self.sek = sek or max(u + d for u, d, _, _ in self.n) / 2 + 0.6

    def __call__(self, dl, r):
        return B.zanik(B.zagraj([(9 if self.perk else 0, self.prog, 110, 0.0, 25, self.n)], 120, self.sek), 0.0005, min(0.3, self.sek / 3))


def szczyt_db(x):
    """Najgłośniejsze 60 ms (ważone), a dla trzasków także szczyt − 14 dB."""
    m = B.wazone(x if x.ndim == 1 else x.mean(axis=1))
    k = int(0.03 * SR)
    m = np.pad(m, (0, (-len(m)) % k + k))
    p = np.square(m).reshape(-1, k).mean(axis=1)
    p = (p[:-1] + p[1:]) / 2 if len(p) > 1 else p
    return max(10 * np.log10(p.max() + 1e-20), 20 * np.log10(np.abs(x).max() + 1e-10) - 14)


S = W
K_DREWNO = "foley-wood-touch"

EFEKTY = {
    # --- teatr papierowy ---
    "nitka": ("dekoracja zjeżdża na nitkach", [S("foley-card-slide", hi=6000), S(Gra(45, "b4/.12@.1 e5/.15@.2", 70), -7)]),
    "szyld_zjazd": ("tablica zjeżdża na nitkach i staje", [S("foley-card-slide", v=0.85), S("swish-soft", -6), S(K_DREWNO, 0, 0.3, 0.85), S(Gra(45, "g4/.12@.28 d5/.2@.34", 74), -7)]),
    "ubranie": ("szelest ubrania", [S(["foley-fabric-slide", "foley-fabric-touch"])]),
    "ubranie_dlugie": ("przebieranie się", [S("foley-fabric-slide"), S("foley-fabric-slide", -2, 0.3, 0.9), S("foley-fabric-touch", -1, 0.62)]),
    "kartka": ("kartka papieru", [S(["foley-paper-touch", "foley-card-touch", "foley-paper-slide", "props-page-turn"])]),
    "kartka_zrywa": ("zerwana kartka", [S("foley-paper-slide", v=1.3), S("props-tape", -7, 0.03, 1.4)]),
    "kartka_w_gore": ("kartka uniesiona w górę", [S("swipe-fast-soft", -3), S("foley-card-touch", 0, 0.05)]),
    "papier_sypie": ("sypią się kartki", [S(rozsyp(["foley-paper-touch", "foley-card-touch", "foley-paper-slide"], 16, 0.8))]),
    "papier_szarp": ("szarpnięcie papieru", [S("foley-paper-slide", v=1.3), S("foley-paper-touch", -2, 0.1, 1.2)]),
    "papier_na_biurko": ("kartki lądują na blacie", [S("foley-paper-slide"), S("foley-card-touch", 0, 0.18), S("impact-light-soft", -4, 0.18)]),
    "papier_rozwija": ("rozwija się wielki arkusz", [S(rozsyp(["foley-paper-slide", "foley-paper-touch"], 9, 0.95, (0.7, 1.0), 2)), S("foley-card-touch", 2, 1.02, 0.7)]),
    "papier_scierny": ("papier ścierny po drewnie", [S(szum(1500, 7500, 0.05, chropy=0.8), czas=0.2), S(szum(400, 1400, 0.05), -9, czas=0.2)]),
    "plask_papieru": ("papier plaska o deskę albo szybę", [S("click-clap-soft", v=0.9), S("foley-card-touch"), S("impact-light-firm", -4)]),
    "gazeta": ("gazeta", [S("props-page-turn", v=0.9), S("foley-paper-slide", -3, 0.06, 0.9)]),
    "karton_stuk": ("kartonowe pudełko staje na stole", [S("foley-card-touch", v=0.7), S("impact-medium-soft", -2, v=1.1)]),
    "karton_szur": ("kartonowe pudełko się przesuwa", [S("foley-card-slide", v=0.8)]),
    # --- kroki ---
    "krok_drewno": ("krok na deskach", [S(K_DREWNO, v=0.62, hi=3500), S("impact-light-soft", -2, v=0.9, hi=1400)]),
    "krok_dywan": ("krok na dywanie", [S("impact-light-soft", v=0.72, hi=750), S("foley-fabric-touch", -9)]),
    "krok_beton": ("krok na betonie", [S("impact-light-firm", v=0.9, hi=3200), S("impact-light-soft", -4, hi=900)]),
    "krok_zwir": ("krok na żwirze", [S(szum(900, 6000, 0.01, 0.045, 1.0), czas=0.16), S("impact-light-soft", -4, hi=900)]),
    "krok_ciezki": ("ciężki krok", [S("impact-heavy-soft", hi=600), S(K_DREWNO, -6, v=0.5)]),
    "kroczek": ("kroczek papierowych nóżek", [S("foley-card-touch", v=1.5), S(Gra(0, "76/.08", 70, True), -6)]),
    "pieta": ("obrót na pięcie", [S(szum(500, 4000, 0.03, chropy=0.6), czas=0.16), S("impact-light-firm", 0, 0.14)]),
    # --- składane ramię: znak rozpoznawczy filmu ---
    "ramie_wysuw": ("składane ramię wystrzeliwuje: drewniany klekot coraz wyżej", [S(klekot(9, 0.26, 0.8, 1.5, 0.75)), S("mechanical-ratchet-light", -8, v=1.2), S("swipe-medium-firm", -8)]),
    "ramie_powrot": ("ramię się składa: klekot coraz niżej", [S(klekot(8, 0.3, 1.4, 0.75, 1.2)), S("swipe-medium-soft", -9)]),
    "ramie_strzal": ("ramię dziecka strzela", [S(klekot(7, 0.17, 0.9, 1.7, 0.7)), S("swipe-fast-firm", -7), S(K_DREWNO, 1, 0.19, 1.2)]),
    "ramie_wolno": ("ramię rozwija się powoli, krzyżak po krzyżaku", [S(klekot(10, None, 0.75, 1.35)), S(skrzyp(14, 34, 520, 0.6), -11)]),
    "nozyce_drewno": ("krzyżaki ramienia otwierają się i zamykają", [S(klekot(3, 0.12, 0.8, 1.05))]),
    "harmonijka": ("ramię składa się jak harmonijka", [S(klekot(12, 0.34, 1.6, 0.7, 1.4))]),
    "chwyt": ("szczęki ramienia łapią", [S(Gra(0, "75/.1", 112, True)), S("mechanical-latch-heavy", -2), S(K_DREWNO, 0, 0.01, 0.75), S("impact-medium-firm", -5)]),
    "szczypce": ("szczęki kłapią", [S(Gra((8, 115), "c6/.1", 105)), S(K_DREWNO, -3, 0.01, 1.1)]),
    # --- dłonie i drobne rzeczy ---
    "swist_reki": ("szybki ruch ręki", [S(["swish-soft", "swish-medium", "swipe-medium-soft"])]),
    "swist_dlugi": ("coś leci przez kadr", [S("whoosh-medium-soft", v=0.8), S("swish-soft", -8, 0.15, 0.8)]),
    "chwyt_dlonie": ("dłonie łapią", [S("click-clap-medium", v=0.85), S("foley-fabric-touch", -5)]),
    "klepniecie": ("klepnięcie w kieszeń", [S("click-clap-soft", v=0.8), S("foley-fabric-touch", -3)]),
    "lap_karte": ("karta złapana w locie", [S("click-clap-medium"), S("foley-card-touch", 0, 0.01, 1.2)]),
    "linijka": ("drewniana linijka", [S(K_DREWNO, v=1.4), S(Gra((8, 24), "e5/.2", 80), -8, 0.02)]),
    "olowek": ("kreska ołówkiem", [S(["writing-pencil-tick", "writing-marker-tick"], v=1.0)]),
    "olowek_dlugi": ("ołówek rysuje", [S("writing-pencil-draw")]),
    "pioro": ("podpis piórem", [S("writing-pen-draw", v=1.2, ile=0.42)]),
    "gabka": ("rękaw ściera kredę z tablicy", [S(powtorz("writing-eraser", 0.7, 1.1))]),
    "kreda_kreska": ("kreska kredą", [S("writing-chalk-tick")]),
    "kreda_peka": ("kreda pęka", [S("click-snap-firm", v=0.85), S("sp:perc_snap", -2), S("writing-chalk-tick", -4, v=1.2)]),
    "kreda_pada": ("kawałek kredy spada", [S(rozsyp(["click-tap-firm", K_DREWNO], 4, 0.25, (1.3, 1.7), 10))]),
    "przeciera": ("rękaw przeciera układ", [S("writing-wipe", v=1.25, hi=6000)]),
    "stempel": ("stempel", [S("impact-medium-firm", v=0.8), S(K_DREWNO, -1, v=0.6), S("foley-paper-touch", -6, 0.02)]),
    "stempel_duzy": ("wielki stempel", [S("impact-heavy-hard", v=0.8), S(K_DREWNO, -2, v=0.5), S("cinematic-drum-big", -6), S("foley-paper-touch", -7, 0.02)]),
    "pinezka": ("pinezka w tablicę", [S("click-snap-medium", v=0.8), S("impact-light-hard", -1)]),
    "pinezki": ("pinezki w dłoni", [S(rozsyp(["click-snap-soft", "click-tap-firm"], 5, 0.3, (1.2, 1.7), 3))]),
    "pinezka_wbita": ("pinezka wbita jak wyrok", [S("click-snap-firm", v=0.8), S("impact-medium-hard", v=0.8), S(Gra(47, "d2/.8", 100), -4)]),
    "teczka": ("teczka stuka o prasę", [S("props-book-close", v=0.9), S("mechanical-latch-light", -5, 0.05), S("impact-light-firm", -3)]),
    "okulary": ("okulary na nos", [S("foley-plastic-touch", v=1.2), S("foley-glass-touch", -9, 0.03, 1.4)]),
    "zegarek": ("tyknięcie zegarka", [S("mechanical-switch-light", v=1.2), S(Gra(0, "76/.05", 70, True), -8)]),
    "kubek": ("czarka na blacie", [S("foley-glass-touch", v=0.75, hi=5000), S("impact-light-soft", -6)]),
    "lyzka": ("drewniana łyżka o garnek", [S(metal(760, 0.1)), S(K_DREWNO, 0, v=1.1)]),
    "miska_szur": ("miska przesuwa się po ladzie", [S("foley-glass-slide", v=0.75, hi=5000, ile=0.35), S("foley-glass-touch", -3, 0.2, 0.8)]),
    "szklo_upada": ("lusterko spada i pęka", [S("foley-glass-touch", v=1.2), S(rozsyp(["foley-glass-touch"], 9, 0.4, (1.3, 2.2), 12), 0, 0.03), S("impact-light-hard", -3)]),
    "kladzie_plastik": ("plastikowe urządzenie na stole", [S("foley-plastic-touch", v=0.7), S("impact-light-soft", -1)]),
    "pudelko_szur": ("pudełeczko odsuwane po stole", [S("foley-plastic-slide", v=0.9), S("foley-card-slide", -5)]),
    "polka": ("ramię staje na półce", [S(K_DREWNO, v=0.75), S("impact-light-firm", -2)]),
    "klawisz": ("klawisz kalkulatora", [S(["keyboard-letter-firm", "keyboard-space-firm"], v=1.1)]),
    "klawisz_pada": ("klawisz spada na stół", [S(["foley-plastic-touch", "click-tap-firm"], v=1.35)]),
    "guzik": ("wielki guzik", [S("mechanical-switch-heavy", v=0.65), S("click-button-firm", v=0.6), S("pop-large-in", -3)]),
    "guzik_swieci": ("guzik albo ekranik się zapala", [S("click-toggle-on-medium", -3), S("tone-ding-mid", 0, 0.02, 1.0, ile=0.7)]),
    "winietka": ("wizytówka wyskakuje", [S(Gra(0, "76/.08", 96, True)), S("click-snap-medium", -3), S("swipe-fast-soft", -8)]),
    "kasownik": ("konduktor kasuje bilet", [S("mechanical-shutter-heavy", v=0.85), S("mechanical-latch-heavy", 0, 0.07), S("impact-light-hard", -3, 0.07)]),
    "kosz": ("papierowa kula wpada do kosza", [S("foley-paper-touch", v=0.9), S("impact-light-soft", -1, 0.02), S("foley-card-touch", -4, 0.12, 1.2)]),
    # --- stół, drewno, meble ---
    "drewno_stuk": ("stuknięcie w drewno", [S(K_DREWNO, v=0.8), S("impact-light-firm", -3)]),
    "drewno_cicho": ("ramię cicho kładzie się na stole", [S(K_DREWNO, v=0.7, hi=2500), S("impact-light-soft", -4)]),
    "klap_drewna": ("łapie jak deska o deskę", [S(K_DREWNO, v=0.65), S("impact-medium-firm", -2), S(Gra(0, "77/.1", 100, True), -4)]),
    "deska": ("deska spada na pokład", [S("impact-medium-hard", v=0.75), S(K_DREWNO, 0, v=0.5), S(K_DREWNO, -5, 0.13, 0.6)]),
    "drewno_prostuje": ("blat się prostuje", [S(skrzyp(26, 90, 380), czas=0.42), S(K_DREWNO, 1, 0.42, 0.7), S("move-spring", -6, 0.4, 1.2, ile=0.5)]),
    "peka_drewno": ("blat pęka", [S("impact-heavy-hard", v=0.8), S("sp:perc_snap2", 0, 0.0, 0.6), S(rozsyp([K_DREWNO, "sp:perc_snap"], 8, 0.3, (0.6, 1.1), 10), -1, 0.03), S("cinematic-drum-big", -8)]),
    "drzazgi": ("lecą drzazgi", [S(rozsyp([K_DREWNO, "click-tap-firm"], 11, 0.6, (1.0, 1.8), 12))]),
    "peka_kosz": ("kosz pęka", [S("sp:perc_snap2", v=0.8), S("foley-card-slide", 0, 0.02, 1.3), S(skrzyp(60, 160, 700), -4, czas=0.22)]),
    "peka_plastik": ("obudowa kalkulatora puszcza", [S("click-snap-firm", v=0.8), S("foley-plastic-touch", 0, 0.01, 1.2), S("pop-medium-out", -5)]),
    "peka_plyta": ("płyta chodnika pęka", [S("impact-heavy-hard", v=0.6), S("sp:perc_impact1", -6), S(rozsyp(["impact-light-hard", "sp:perc_snap"], 9, 0.35, (0.5, 0.9), 11), -2, 0.04), S("impact-deep-soft", -4)]),
    "stolek": ("siada na stołku", [S(K_DREWNO, v=0.7), S(skrzyp(20, 45, 460, 0.7), -7, 0.03, czas=0.22), S("foley-fabric-touch", -4)]),
    "fotel": ("skórzany fotel", [S(skrzyp(40, 24, 240, 0.4), -2, czas=0.35, hi=1800), S("foley-fabric-slide")]),
    "szuflada": ("szuflada", [S("mechanical-slider-heavy", v=0.9, hi=5000), S(K_DREWNO, 0, 0.42, 0.7), S(rozsyp(["click-tap-firm", "foley-plastic-touch"], 7, 0.35, (1.2, 1.8), 4), -7, 0.1)]),
    "wieko": ("wieko skrzyni", [S(skrzyp(18, 60, 340), -2, czas=0.4), S("foley-wood-slide", -2), S("impact-light-soft", 0, 0.42)]),
    "stuk_ciezki": ("ciężka rzecz staje na podłodze", [S("impact-heavy-firm", v=0.7), S("impact-deep-soft", -7), S(K_DREWNO, -6, v=0.5)]),
    "stuk_miekki": ("miękkie lądowanie", [S("impact-medium-soft", v=0.9), S("foley-fabric-touch", -4)]),
    "szuranie_ciezkie": ("ciężar szoruje po podłodze", [S(szum(90, 1100, 0.08, chropy=1.0)), S(szum(700, 3200, 0.08, chropy=0.8), -9)]),
    "skrzyp_maly": ("ciche skrzypnięcie", [S(skrzyp(22, 48, 560, 0.6), czas=0.3)]),
    "skrzyp_szyldu": ("szyld buja się na zawiasie", [S(skrzyp(26, 60, 780), czas=0.34), S(skrzyp(60, 28, 700), -3, 0.42, czas=0.34)]),
    "skrzyp_dzwigni": ("stara dźwignia", [S(skrzyp(16, 40, 330), czas=0.45), S("mechanical-ratchet-heavy", -8, v=0.7)]),
    "naprezenie": ("coś napina się do granic", [S(skrzyp(18, 75, 300, 0.7), czas=0.7), S(Gra(0, "79/.4@.25", 60, True), -9)]),
    "nadwozie": ("samochód kołysze się na resorach", [S(skrzyp(18, 32, 260, 0.6), czas=0.4), S("impact-heavy-soft", -3), S("move-spring", -10, 0.05, 0.6, ile=0.5)]),
    # --- drzwi ---
    "klamka": ("klamka", [S("mechanical-latch-light", v=0.8), S("mechanical-slider-light", -5, v=1.2), S("mechanical-latch-heavy", -3, 0.12)]),
    "drzwi_skrzyp": ("ciężkie drzwi się otwierają", [S(skrzyp(13, 38, 270), czas=1.0), S(szum(90, 500, 0.1), -10, czas=1.0)]),
    "drzwi_cicho": ("drzwi domykają się powoli", [S(skrzyp(22, 11, 230, 0.4), -3, czas=0.8, hi=1500), S("mechanical-latch-light", 0, 0.8, 0.7), S("impact-light-soft", -1, 0.8, 0.7)]),
    "drzwi_rosna": ("drzwi skokiem robią się większe albo mniejsze", [S("impact-deep-soft", v=1.1), S("transform-stretch", -7, v=0.7, hi=2500), S("foley-wood-slide", -4, v=0.7, ile=0.3)]),
    "drzwi_szczeka": ("drzwi kłapią jak szczęki", [S("impact-heavy-hard", v=0.75), S(K_DREWNO, 0, v=0.45), S(Gra((8, 115), "c5/.1@0 g4/.1@.09", 110), -3), S("cinematic-slam-big", -6)]),
    "drzwi_auta": ("drzwi taksówki", [S("impact-medium-soft", v=0.7), S("mechanical-latch-heavy", -4, 0.01, 0.8)]),
    "zamek_auta": ("zamek limuzyny: nie ma ucieczki", [S("mechanical-lock-heavy", v=0.85), S("impact-medium-hard", 0, 0.05, 0.75)]),
    "zamek_klik": ("kliknięcie", [S(["mechanical-latch-light", "click-latch-firm"])]),
    "brama": ("brama muzeum jedzie na szynie", [S(toczenie(120, 1500, 7)), S(powtorz("mechanical-ratchet-heavy", 0.42, 0.7), -9), S(skrzyp(30, 22, 900, 0.7), -13)]),
    # --- prąd i automaty ---
    "dzwignia": ("wielka dźwignia prądu", [S("mechanical-switch-heavy", v=0.55), S("mechanical-latch-heavy", 0, 0.015, 0.7), S("impact-medium-hard", -2, v=0.7), S("boom-hit-soft", -9)]),
    "lampa": ("lampa w hali zapala się", [S("click-rocker-firm", v=0.7), S("impact-light-firm", -5, v=0.8), S(przydzwiek(100, 2600), -9, 0.02, czas=0.3)]),
    "lampka": ("lampka", [S("click-toggle-on-firm", v=0.9), S("tone-ding-high", -8, 0.01, 0.9, ile=0.5)]),
    "lampka_gora": ("krzyżaki zapalają się po kolei", [S("click-toggle-on-firm"), S("tone-step-4", -4, 0.01)]),
    "wylacznik": ("lampka gaśnie", [S("click-toggle-off-firm", v=0.75), S("mechanical-switch-light", 0, v=0.8)]),
    "wylacznik_lampki": ("prezes gasi lampę", [S("mechanical-switch-light", v=0.65), S("click-toggle-off-medium", 0, 0.05, 0.7)]),
    "prad": ("prąd wraca, światło mruga", [S("digital-power-up", v=0.7, hi=2200), S(przydzwiek(100, 2600), -4, czas=0.5)]),
    "prad_brzeczy": ("miernik brzęczy", [S(przydzwiek(100, 1400))]),
    "automat_budzi": ("automat się budzi", [S([Gra(80, x, 84, sek=0.7) for x in ("g4/.07@0 b4/.07@.08 d5/.14@.16", "d5/.07@0 g5/.07@.08 b5/.14@.16", "b4/.07@0 e5/.07@.08 g5/.14@.16", "g5/.07@0 d5/.07@.08 g5/.14@.16")]),
                                            S("click-rocker-firm", 1, v=0.7), S("digital-power-up", -8, v=1.3, ile=0.6)]),
    "fala_kolorow": ("kolor wraca do hali", [S("shimmer-long-bright"), S("appear-materialise", -5), S(Gra(46, "g4/.4 b4/.4@.06 d5/.4@.12 g5/.5@.18 b5/.5@.24 d6/.6@.3", 78), -3)]),
    "neon": ("neon się zapala", [S("click-rocker-firm"), S(przydzwiek(120, 3800), -5, 0.03, czas=0.6), S("shimmer-short-soft", -7, 0.05)]),
    "neon_gasnie": ("neon gaśnie", [S(przydzwiek(120, 3000), -4, czas=0.35), S("digital-power-down", -2, 0.05, 0.9, hi=3500)]),
    "gasnie_cicho": ("światło odpływa", [S("faller-1s-soft", hi=1500), S("click-toggle-off-soft", -6, v=0.7)]),
    "gasnie_hala": ("hala targowa gaśnie", [S("digital-power-down", v=0.5, hi=2200), S("mechanical-switch-heavy", 0, 0.0, 0.6), S("mechanical-switch-heavy", -2, 0.16, 0.6), S("boom-drop-soft", -8, 0.05)]),
    "gasnie_zabawka": ("kolorowej konsoli kończą się baterie", [S(ton(990, 110, 0.6, 0.5, 1.6), czas=0.75), S("click-toggle-off-firm", -3, 0.72)]),
    "przegrana": ("koniec gry", [S(Gra(80, "e5/.09@0 c5/.09@.12 a4/.09@.24 d#4/.3@.36", 92))]),
    "gra_pika": ("kieszonkowa gierka pika", [S(piski("x.x.x..xx.x..x.x", ("c6", "e6", "g6", "d6", "a6")))]),
    "gra_szara": ("szara konsola gra dalej", [S(Gra(80, "c5/.08@0 g5/.08@.1 e5/.08@.2 c6/.16@.3", 78), hi=3800)]),
    "drazek": ("drążek w automacie", [S("mechanical-switch-light", v=0.85), S("foley-plastic-touch", -2, v=0.9)]),
    "mechanizm": ("mechanizm strzelnicy", [S("mechanical-ratchet-heavy", v=0.9), S("mechanical-slider-heavy", -4, 0.1)]),
    "laser": ("strzał światłem", [S(ton(2600, 420, 0.1, 0.35, 0.5), czas=0.24), S("click-button-firm", -3)]),
    "rzutka": ("rzutka pęka", [S("foley-glass-touch", v=0.8), S("sp:perc_snap", 0), S(rozsyp(["foley-glass-touch", "click-tap-firm"], 9, 0.3, (1.2, 2.0), 12), -2, 0.02)]),
    "maszyna_zero": ("licznik dokłada zero", [S("keyboard-return-firm", v=0.85), S("mechanical-latch-heavy", -4, v=1.1)]),
    "licznik": ("licznik się kręci", [S(powtorz("click-toggle-on-firm", 0.055, 1.0)), S(powtorz("mechanical-ratchet-light", 0.3, 1.1), -6)]),
    # --- pieniądze ---
    "kasa": ("kasa", [S("money-register"), S("sp:perc_till", -4)]),
    "moneta": ("moneta wpada do automatu", [S("money-coin-drop", v=1.0, ile=0.5), S("mechanical-latch-light", -6, 0.05)]),
    "monety_garsc": ("garść monet", [S("money-coins-pour")]),
    "zeton": ("żeton toczy się i pada", [S("money-coin-spin", v=1.2, ile=0.9), S("foley-plastic-touch", -5)]),
    "skarbonka_szur": ("skarbonka jedzie po ladzie", [S("foley-glass-slide", v=0.6, hi=3500), S(rozsyp(["money-coin-drop", "money-coin-stack"], 5, 0.7, (1.0, 1.3), 2), -4)]),
    "paczka_banknotow": ("paczka banknotów na blat", [S("money-notes", v=1.2, ile=0.3), S("impact-medium-soft", 0, 0.02), S("foley-card-touch", -3, 0.02)]),
    # --- metal ---
    "blacha_stuk": ("blacha", [S(metal(310, 0.16)), S("impact-light-firm", -3)]),
    "metal_stuk": ("metal o metal", [S(metal(640, 0.09)), S("impact-light-hard", -2)]),
    "metal_brzek": ("brzęk oliwiarki albo narzędzia", [S(metal(920, 0.16)), S("mechanical-latch-heavy", -5)]),
    "gwozdz": ("gwóźdź", [S(metal(1500, 0.05)), S("impact-medium-hard", 0, v=1.1)]),
    "mlotek": ("młotek spłaszcza drążek", [S("impact-heavy-hard", v=0.9), S(metal(520, 0.22), -2), S("boom-hit-soft", -6)]),
    "srubka": ("śrubka dokręcana", [S(powtorz("mechanical-ratchet-light", 0.24, 1.25)), S(szum(2500, 7000, 0.02, chropy=0.7), -14)]),
    "srubka_pada": ("śrubka do pojemnika", [S(metal(2600, 0.045, (0, 0.07, 0.115)))]),
    "wkretak": ("śrubokręt", [S("mechanical-ratchet-light", v=1.15)]),
    "skrob_metal": ("śrubokręt drapie obudowę", [S(szum(2200, 7000, 0.02, chropy=0.9), czas=0.17), S(metal(1800, 0.03), -6)]),
    "pokrywka_stuka": ("pokrywka podskakuje na garnku", [S(metal(880, 0.05)), S("click-tap-firm", -5)]),
    "wybuch_pokrywki": ("pokrywka wystrzeliwuje", [S("pop-large-out", v=0.7), S("impact-heavy-firm", 0), S(szum(700, 6000, 0.01, 0.16), -3, czas=0.6), S(metal(700, 0.2), -4)]),
    "brzek_blachy": ("pokrywka uderza o okap", [S(metal(430, 0.35)), S("impact-medium-hard", -2)]),
    "brzek_garnka": ("pokrywka wiruje na garnku", [S(metal(560, 0.12, tuple(np.cumsum([0] + [0.13 * 0.86 ** i for i in range(12)])))), S("impact-medium-firm", -3)]),
    "drzwi_blacha": None,
    # --- kuchnia, ciecze, żywioły ---
    "wrzenie": ("ryż bulgocze", [S(babelki(34, 330)), S(szum(1800, 6500), -17)]),
    "plask": ("ryż spada na miski i ludzi", [S("props-splash", v=1.7, hi=3200, ile=0.25), S("pop-small-bubble", -2, v=0.8)]),
    "kropla": ("kropla oliwy", [S("props-drip", v=0.85, ile=0.32)]),
    "kropla_echo": ("jedna kropla w ciszy", [S("props-drip", v=0.75, ile=0.32)], {"pog": (1.8, -5)}),
    "rozlewa": ("atrament się rozlewa", [S(babelki(16, 240, 1.4, 0.05)), S(szum(300, 1500, 0.15), -12)]),
    "kalamarz": ("kałamarz się przewraca", [S("foley-glass-touch", v=0.7), S("impact-light-firm"), S("props-splash", -4, 0.05, 1.3, ile=0.3)]),
    "mieszadlo": ("mieszadło w gęstym kleju, które się zacina", [S(babelki(9, 130, 1.4, 0.09)), S(powtorz("foley-wood-slide", 0.62, 0.55), -4, hi=1500), S(toczenie(70, 300, 1.6), -6)]),
    "mieszadlo_gladko": ("mieszadło chodzi gładko", [S(babelki(14, 190, 1.3, 0.06)), S(toczenie(80, 420, 3.2), -3)]),
    "odklejanie": ("coś się odkleja", [S("props-tape", v=0.75), S("transform-stretch", -8, 0.05, 0.8)]),
    "podlewanie": ("konewka", [S(babelki(75, 900, 1.5, 0.014)), S(szum(1500, 7000, 0.15), -8)]),
    "rosnie": ("roślina wyrasta", [S("transform-grow", -2), S(Gra(46, "c5/.3 e5/.3@.07 g5/.3@.14 c6/.5@.21", 82))]),
    "syk": ("dym ze stempla", [S(szum(2200, 9000, 0.03, 0.45))]),
    "podmuch": ("dmuchnięcie w cewkę", [S(Gra(121, "c5/.22", 110, sek=0.4))]),
    "snieg_spada": ("śnieg z daszku na głowę", [S("impact-deep-soft", v=1.3), S(szum(300, 3500, 0.02, 0.16), -1, czas=0.6), S("impact-medium-soft", -2, 0.1, 0.8)]),
    "poryw_wiatru": ("poryw wiatru", [S(wiatr(260, 1500, 0.7, 0.4))]),
    "liny": ("liny i kadłub trzeszczą", [S(skrzyp(9, 17, 210, 0.5))]),
    "syrena": ("syrena statku", [S(Gra(58, "f1+c2/1.3", 112, sek=2.0)), S(Gra(57, "f2/1.3", 90, sek=2.0), -5)], {"pog": (2.0, -9)}),
    "skrzynie_jada": ("skrzynie jadą po pokładzie", [S(szum(110, 1300, 0.12, chropy=1.0)), S(toczenie(60, 260, 3), -4)]),
    "skrzynie_stop": ("skrzynie uderzają o burtę", [S("impact-heavy-hard", v=0.65), S(K_DREWNO, -2, 0.03, 0.5), S(K_DREWNO, -4, 0.11, 0.6), S("impact-deep-soft", -5)]),
    "mewa": ("mewa", [S("sp:misc_crow", v=1.75, ile=0.45), S("sp:misc_crow", -3, 0.4, 1.9, ile=0.4)], {"pog": (0.8, -14)}),
    "piskleta": ("pisklęta", [S(Gra(123, "c7/.18@0 e7/.12@.16 c7/.15@.3 g7/.12@.42 d7/.2@.55", 100, sek=1.0))]),
    "jajko": ("jajko pęka", [S("sp:perc_snap", v=1.5), S("foley-card-touch", -4, 0.02, 1.6), S("click-tap-firm", -3, 0.05, 1.3)]),
    "lisc": ("suchy liść na asfalcie", [S("foley-paper-touch", v=1.6, hi=6500), S("foley-paper-touch", -5, 0.2, 1.9, hi=6500)]),
    # --- pojazdy ---
    "silnik_jedzie": ("silnik samochodu", [S(silnik(30, 34))]),
    "silnik_start": ("limuzyna rusza", [S(rozrusznik, czas=1.7)]),
    "ciezarowka": ("ciężarówka podjeżdża", [S(silnik(19, 22, 1.3, 700)), S(toczenie(70, 420, 3), -6)]),
    "pisk_opon": ("hamowanie", [S(ton(1040, 860, 0.5, 0.25), -2, czas=0.42), S(ton(1330, 1130, 0.5, 0.2), -5, czas=0.4), S(szum(900, 4500, 0.02), -6, czas=0.42)]),
    "klakson": ("klakson", [S(Gra(61, "a3+c#4/.1@0 a3+c#4/.22@.17", 112, sek=0.7), hi=3500)]),
    "siada_na_masce": ("siada na masce", [S("impact-heavy-soft"), S(metal(170, 0.12), -4), S("foley-fabric-touch", -6)]),
    "mija": ("coś mija samochód", [S("whoosh-medium-soft", v=0.9, lo=150, hi=1600)]),
    "kolka": ("deska na kółkach", [S(toczenie(200, 1800, 9)), S(skrzyp(34, 30, 1100, 0.6), -14)]),
    "kula_toczy": ("kula toczy się po torze", [S(toczenie(70, 520, 3.4))]),
    "kregiel": ("kręgiel spada", [S("sp:elec_wood", v=1.1), S("impact-medium-hard", -2, v=1.2), S(Gra(0, "77/.1", 100, True), -3)]),
    "pilka_toczy": ("piłeczka toczy się", [S(toczenie(350, 2200, 7, 0.3))]),
    "pilka_skok": ("piłeczka odbija się", [S("pop-medium-out", v=0.8), S(K_DREWNO, -3, v=1.25)]),
    # --- telefon, tłum ---
    "telefon": ("telefon dzwoni", [S("phone-ring-classic", hi=6000)]),
    "kabel_napiety": ("kabel napina się jak struna", [S(Gra((8, 24), "c4/.5", 100)), S(skrzyp(40, 90, 640), -9, czas=0.25)]),
    "oklaski": ("oklaski premiery", [S("celebration-applause-big")]),
    "tlum_radosc": ("tłum się cieszy", [S("celebration-applause-small", -2), S(tlum("en", 1.25, 60, 2600), 0)]),
    "pomruk": ("sala mruczy", [S(tlum("jp", 0.85, 30, 1500))]),
    "flesz": ("flesz aparatu", [S("mechanical-shutter-light", v=0.9), S(szum(1200, 9000, 0.002, 0.03), -1, 0.02, czas=0.15), S("impact-light-soft", -5, 0.02)]),
    "dzwonek_sklepu": ("dzwonek w drzwiach sklepu", [S("props-shop-bell")]),
    "janczary": ("dzwoneczki", [S(Gra(0, "83/.2@0 83/.2@.14 83/.3@.28", 84, True))]),
    # --- znaki muzyczne i światło ---
    "swiatlo": ("światło rośnie", [S("shimmer-medium-soft"), S("reverse-whoosh-short-soft", -9)]),
    "polysk": ("błysk", [S("shimmer-short-bright"), S(Gra(0, "81/.4", 60, True), -8)]),
    "wspomnienie": ("wspomnienie magazynu z 1981 roku", [S("shimmer-long-soft"), S(Gra(80, "e5/.08@.1 b4/.08@.2 g5/.16@.3", 60), -8)], {"pog": (2.0, -6)}),
    "male_ping": ("największa fabryka kart jest malutka", [S(Gra(10, "e7/.4", 96)), S("pop-small-in", -4)]),
    "gong": ("tytuł filmu", [S("cinematic-metal-big", -3), S(Gra(116, "e2/1", 118), 0), S(Gra(14, "d4/1.5", 92), -5)]),
    "uderzenie_dol": ("głębokie uderzenie", [S("boom-hit-medium"), S(Gra(116, "e2/.8", 112), -3)]),
    "uderzenie_lekkie": ("lekkie uderzenie", [S("impact-deep-soft", v=1.1), S(Gra(116, "a2/.5", 92), -4)]),
    "tecza": ("tęcza z kolorowego ekranu", [S("shimmer-long-sparkle"), S(Gra(9, "c6/.2 e6/.2@.06 g6/.2@.12 b6/.2@.18 c7/.5@.24", 84), -2)]),
    "pasuje": ("wszystko pasuje do ramki", [S(Gra(9, "g5+c6/.15@0 e6+g6/.5@.12", 90)), S("mechanical-latch-light", -2)]),
    "dzwonek_milosci": ("miernik miłości wskazuje „bardzo”", [S(Gra(9, "e6/.15 g#6/.15@.09 b6/.5@.18", 96)), S("tone-ding-high", -4, 0.18)]),
    "cien_rosnie": ("cień rośnie na ścianie", [S("sp:ambi_dark_woosh", hi=900, ile=1.2), S(Gra(44, "d3+ab3/1.0", 76, sek=1.5), -5)]),
    "cien_kuli": ("cień się kuli", [S("transform-shrink", v=0.7, hi=2500), S(Gra(45, "d4/.1 c4/.1@.1 ab3/.2@.2", 80), -3)]),
    "wydech_hali": ("magazyn wydycha powietrze", [S("faller-1s-soft", hi=700), S(wiatr(120, 500, 0.6), -2, czas=1.0)]),
    "zjazd_w_dol": ("kamera zjeżdża piętro niżej", [S("whoosh-slow-medium", hi=2500), S("faller-1s-soft", -5, hi=1200)]),
    "oddala": ("kadr się oddala", [S("whoosh-slow-soft", v=0.6, hi=2000)]),
    # --- gagi: prawdziwe instrumenty i sprężyny ---
    "sprezyna": ("krawat wraca jak na sprężynie", [S("move-spring", v=0.95)]),
    "sprezyna_mala": ("mała sprężynka", [S("move-spring", v=1.6)]),
    "skok": ("wyskok", [S("move-spring", v=1.15, ile=0.6), S("swish-medium", -5), S(Gra(13, "c5/.06 e5/.06@.04 g5/.06@.08 c6/.1@.12", 96), -4)]),
    "hop": ("mały podskok", [S("pop-medium-in"), S(Gra(13, "g5/.05 c6/.08@.04", 88), -2)]),
    "ladowanie": ("lądowanie", [S("impact-medium-soft"), S(K_DREWNO, -2, v=0.7)]),
    "stol_laduje": ("biurko spada z podskoku", [S("impact-heavy-firm", v=0.8), S(rozsyp([K_DREWNO, "foley-card-touch", "foley-plastic-touch"], 7, 0.25, (0.8, 1.2), 8), -3, 0.03)]),
    "balon": ("policzki się nadymają", [S("transform-inflate", v=1.1)]),
    "beben_piers": ("goryl bije się w pierś", [S(Gra(116, "g2/.2", 104, sek=0.6)), S("impact-deep-soft", -5, v=1.4)]),
    "kichniecie_wdech": ("zaraz kichnie: orkiestra nabiera powietrza", [S(Gra(45, "c4/.1 e4/.1@.22 g4/.1@.42 bb4/.1@.6 c#5/.2@.76", 92)), S("reverse-whoosh-medium-soft", -7, 0.1)]),
    "kichniecie": ("kichnięcie zagrane na talerzu, puzonie i konfetti", [S(Gra(48, "55/.3@0 38/.1@0", 118, True)), S(Gra(57, "f3+b2/.16", 118), -2), S("celebration-popper", -8, 0.02)]),
    "osuwa_sie": ("szofer osuwa się po drzwiach", [S("foley-fabric-slide", v=0.7), S(Gra(70, "f3/.12 e3/.12@.12 eb3/.12@.24 d3/.3@.36", 84), -3)]),
    # --- karty, księgi ---
    "talia_na_stos": ("ostatnia talia na stosie", [S("foley-card-touch", v=0.8), S("impact-light-soft", -2)]),
    "ksiega_spada": ("księga długów spada na biurko", [S("impact-heavy-firm", v=0.55), S("props-book-close", 0, v=0.6), S("boom-hit-soft", -5), S("foley-paper-touch", -8, 0.05)]),
    "ksiega_otwarcie": ("księga się otwiera", [S("props-page-turn", v=0.7), S("foley-card-touch", 0, 0.28, 0.7)]),
    "ksiega_peka": ("grzbiet księgi puszcza", [S("props-tape", v=0.9), S("sp:perc_snap2", 0, 0.05, 0.75), S(rozsyp(["foley-paper-touch", "foley-card-touch"], 8, 0.4), -3, 0.1)]),
    "ksiazka_szur": ("książka zsuwa się ze stosu", [S("foley-card-slide", v=0.75), S("foley-wood-slide", -5)]),
    "puk": ("stuknięcie w pustą półkę", [S(K_DREWNO, v=0.7), S(Gra(0, "77/.1", 92, True), -3)]),
}
del EFEKTY["drzwi_blacha"]
DLUGIE = {"wrzenie", "szuranie_ciezkie", "mieszadlo", "mieszadlo_gladko", "ramie_wolno", "prad_brzeczy", "rozlewa", "silnik_jedzie", "ciezarowka", "kolka", "kula_toczy", "pilka_toczy", "gra_pika", "licznik", "podlewanie", "srubka",
          "skarbonka_szur", "liny", "syk", "poryw_wiatru", "skrzynie_jada", "brama", "tlum_radosc", "pomruk", "gabka", "telefon", "oklaski", "swist_dlugi", "cien_rosnie", "oddala", "zjazd_w_dol"}  # długość podaje zdarzenie


@lru_cache(None)
def _zrodlo(nazwa, k, wariant):
    """Nagranie warstwy wyrównane głośnością."""
    w = EFEKTY[nazwa][1][k]
    src = w.src[wariant] if isinstance(w.src, list) else w.src
    x = B.nagranie(src) if isinstance(src, str) else src(0.3, np.random.default_rng(wariant))
    x = np.array(x if x.ndim == 2 else np.stack([x, x], 1), np.float32)
    prog = np.abs(x).max() * 0.02  # bez ciszy na początku: uderzenie ma trafić w swoją klatkę
    x = x[max(0, int(np.argmax(np.abs(x).max(axis=1) > prog)) - 48):]
    if w.lo or w.hi:
        x = B.filtr(x, w.lo, w.hi)
    if w.ile:
        x = B.zanik(x[: int(w.ile * SR)], 0.0005, min(0.12, w.ile / 2))
    return x * B.db(-szczyt_db(x))


def efekt(nazwa, dl=None, seed=0):
    """Jeden efekt: stereo, „0 dB” = WZOR_DB w najgłośniejszych 60 ms."""
    r = np.random.default_rng(seed)
    warstwy, opcje = EFEKTY[nazwa][1], (EFEKTY[nazwa][2] if len(EFEKTY[nazwa]) > 2 else {})
    czesci, v0 = [], r.uniform(0.95, 1.05)
    for k, w in enumerate(warstwy):
        nagr = isinstance(w.src, (str, Gra)) or (isinstance(w.src, list))
        if nagr:
            x = _zrodlo(nazwa, k, int(r.integers(len(w.src))) if isinstance(w.src, list) else 0)
            gra = isinstance(w.src, Gra) or isinstance(w.src, list) and isinstance(w.src[0], Gra)
            x = B.predkosc(x, w.v * (1.0 if gra else v0))
            if nazwa in DLUGIE and dl and len(x) > dl * SR:
                x = B.zanik(x[: int(dl * SR)], 0.002, min(0.35, dl / 3))
        else:
            x = w.src(w.czas or dl or 0.5, r)
            x = np.array(x if x.ndim == 2 else np.stack([x, x], 1), np.float32)
            x = B.zanik(x, 0.001, 0.02)
            if w.lo or w.hi:
                x = B.filtr(x, w.lo, w.hi)
            x = B.predkosc(x, w.v) * B.db(-szczyt_db(x))
        czesci.append((w, x))
    y = np.zeros((max(int(w.op * SR) + len(x) for w, x in czesci) + 64, 2), np.float32)
    for w, x in czesci:
        B.dodaj(y, x, w.op, w.db, w.pan)
    if "pog" in opcje:
        y = B.poglos(y, *opcje["pog"], jasnosc=3500, seed=9)
    return y * B.db(WZOR_DB - szczyt_db(y))


# ---------- tła miejsc ----------
# (głośność w dB, pogłos miejsca: sekundy i dB, warstwy: model, dB)

def _maszyny(dl, r):
    """Rytm hali kart: trzy prasy w różnych cyklach, para i lecące karty."""
    y = np.zeros((int((dl + 2) * SR), 2), np.float32)
    for naz, co, p, g, v in (("impact-heavy-soft", 0.92, -0.4, 0, 0.7), ("mechanical-latch-heavy", 0.46, -0.3, -5, 0.6), ("impact-medium-soft", 1.38, 0.5, -3, 0.6), ("foley-card-slide", 0.23, 0.3, -9, 1.4), ("mechanical-slider-heavy", 1.84, 0.1, -7, 0.7)):
        x = B.nagranie(naz)
        x = B.predkosc(x * B.db(-szczyt_db(x) - 30), v)
        for i in range(int(dl / co) + 1):
            B.dodaj(y, x, i * co + r.normal(0, 0.006), g + r.uniform(-1.5, 1.5), p)
    B.dodaj(y, 0.004 * toczenie(60, 320, 2.2)(dl + 1, r) / 0.3, 0)
    return y[: int(dl * SR)]


def _zegar(co=1.0, glucho=2200):
    def f(dl, r):
        y = np.zeros((int((dl + 1) * SR), 2), np.float32)
        a, b = (B.filtr(B.predkosc(B.nagranie("mechanical-switch-light"), v), None, glucho) for v in (0.75, 0.62))
        for i in range(int(dl / co) + 1):
            B.dodaj(y, a if i % 2 else b, i * co + 0.2, -20 + r.uniform(-1, 1), 0.35)
        return y[: int(dl * SR)]
    return f


def _szyny(dl, r):
    """Stukot kół: dwa podwójne uderzenia co złącze szyn i szum wagonu."""
    y = np.zeros((int((dl + 1) * SR), 2), np.float32)
    x = B.filtr(B.nagranie("impact-heavy-soft"), None, 900) * 0.5 + 0.25 * np.pad(B.filtr(B.predkosc(B.nagranie("impact-medium-hard"), 0.8), 200, 2200), ((0, SR), (0, 0)))[: len(B.nagranie("impact-heavy-soft"))]
    for i in range(int(dl / 1.15) + 1):
        for d, g in ((0, 0), (0.13, -2), (0.46, -3), (0.59, -5)):
            B.dodaj(y, x, i * 1.15 + d, g + r.uniform(-1, 1) - 6, -0.3 if d < 0.3 else 0.3)
    n = B.filtr(r.standard_normal((len(y), 2)).astype(np.float32), 70, 420) * (0.8 + 0.2 * _wolno(r, len(y), 0.5))[:, None]
    return (y + n * 0.10)[: int(dl * SR)]


def _salon(dl, r):
    """Salon gier: kilkanaście automatów gra naraz, każdy swoje (nuty losowe w jednej tonacji), za nimi gwar."""
    y = np.zeros((int((dl + 1) * SR), 2), np.float32)
    for m in range(9):
        rytm = "".join(r.choice(list("xx.."), 16))
        wys = [str(r.choice(["g", "a", "b", "d", "e"])) + str(r.integers(4, 7)) for _ in range(6)]
        x = piski(rytm, wys, float(r.uniform(0.04, 0.09)), float(r.uniform(0.09, 0.19)))(dl, r)
        B.dodaj(y, B.filtr(x, 200, r.uniform(1200, 3200)), 0, -30 + r.uniform(-5, 0) - B.rms_db(x), r.uniform(-0.9, 0.9))
    g = tlum("en", 1.0, 70)(dl, r)
    y[: len(g)] += g * B.db(-28 - B.rms_db(g))
    return y[: int(dl * SR)]


def _ptaki(gesto=0.5):
    def f(dl, r):
        y = np.zeros((int((dl + 1.5) * SR), 2), np.float32)
        for t in np.sort(r.uniform(0, dl, max(1, int(gesto * dl)))):
            n = " ".join(f"{r.choice(['c', 'e', 'g', 'a'])}{r.integers(6, 8)}/.12@{i * r.uniform(0.11, 0.2):.2f}" for i in range(int(r.integers(2, 5))))
            x = Gra(123, n, 70, sek=1.2)(0, r)
            B.dodaj(y, x, t, -34 - szczyt_db(x) + r.uniform(-8, 0), r.uniform(-0.9, 0.9))
        return y[: int(dl * SR)]
    return f


def _morze(dl, r):
    n = int(dl * SR)
    w = r.standard_normal((n, 2)).astype(np.float32)
    f = _wolno(r, n, 1.7, 0.15, 1)[:, None]
    return B.filtr(w, 60, 500) * (0.4 + 0.6 * f) + 0.5 * B.filtr(w, 500, 3800, 1) * f ** 2


TLA = {
    "hala_noc": (-45, (1.9, -11), [(przydzwiek(100, 1300), 0), (wiatr(90, 380, 2.0), 2)]),
    "ulica_noc": (-43, (0.5, -20), [(wiatr(110, 420, 2.5), 0), (swierszcze(5), -4)]),
    "pracownia": (-47, (0.35, -17), [(_zegar(1.0), 0), (wiatr(100, 350, 2.0), 0)]),
    "korytarz": (-46, (1.1, -11), [(wiatr(90, 420, 1.8), 0)]),
    "hala_maszyn": (-37, (1.0, -13), [(_maszyny, 0)]),
    "gabinet": (-46, (0.45, -16), [(_zegar(1.0, 1800), 0), (wiatr(80, 300, 2.0), -1)]),
    "gabinet_noc": (-46, (0.45, -16), [(_zegar(1.35, 1600), 0), (swierszcze(3), -8), (wiatr(80, 300, 2.0), 0)]),
    "slonce": (-41, (0.2, -24), [(wiatr(200, 1100, 1.6), 0), (_ptaki(0.7), 0)]),
    "ulica_dzien": (-40, (0.4, -20), [(silnik(24, 26, 1, 350), -2), (wiatr(90, 700, 1.4), 0), (_ptaki(0.5), -2)]),
    "kuchnia": (-42, (0.5, -16), [(szum(300, 2600), -3), (babelki(12, 300), 0), (toczenie(70, 260, 2), 0)]),
    "warsztat": (-46, (0.4, -17), [(przydzwiek(100, 1500), -3), (wiatr(90, 350, 2.0), 0), (_zegar(1.35, 1500), -2)]),
    "zima": (-38, (0.3, -22), [(wiatr(260, 1300, 1.3), 0), (tlum("jp", 1.2, 70), 1)]),
    "sypialnia": (-48, (0.25, -20), [(_zegar(0.5, 2600), 0), (swierszcze(2), -10), (wiatr(80, 260, 2.0), -1)]),
    "kregielnia": (-42, (2.0, -9), [(toczenie(60, 300, 1.2), 0), (tlum("jp", 0.95, 30, 1100), -2)]),
    "stacja": (-41, (0.4, -20), [(wiatr(220, 1000, 1.2, 0.3), 0), (silnik(14, 14, 0.8, 320), -2)]),
    "limuzyna": (-40, (0.12, -20), [(silnik(26, 27, 0.7, 260), 0), (szum(80, 600), 0)]),
    "pociag": (-38, (0.3, -18), [(_szyny, 0)]),
    "sala": (-45, (0.8, -13), [(wiatr(90, 420, 1.8), 0), (tlum("jp", 0.9, 16, 1000), -7)]),
    "ocean": (-38, (0.5, -20), [(_morze, 0), (skrzyp(3, 5, 170, 0.4), -12)]),
    "salon_gier": (-36, (0.8, -14), [(_salon, 0)]),
    "targi": (-39, (1.5, -11), [(tlum("jp", 1.0, 80), 0)]),
    "premiera": (-38, (0.9, -14), [(tlum("en", 1.05, 90), 0)]),
    "droga": (-43, (0.3, -24), [(wiatr(170, 800, 1.9, 0.25), 0)]),
    "muzeum_zewn": (-41, (0.4, -20), [(wiatr(160, 900, 1.6), -2), (_ptaki(0.8), 1), (tlum("jp", 1.5, 40, 2200), -2)]),
    "muzeum": (-41, (1.6, -11), [(tlum("jp", 1.35, 45, 2000), 0), (toczenie(260, 1500, 5), -5)]),
    "tlum_lato": (-38, (0.4, -19), [(tlum("jp", 1.15, 90), 0), (wiatr(150, 700, 1.5), -4)]),
}


def tlo(nazwa, dl, seed=0):
    r = np.random.default_rng(seed)
    gl, _, warstwy = TLA[nazwa]
    y = np.zeros((int(dl * SR), 2), np.float32)
    for f, g in warstwy:
        x = f(dl + 0.05, r)
        if x.ndim == 1:  # szerokość: drugi kanał lekko przesunięty w czasie
            x = np.stack([x, np.roll(x, 331)], 1)
        x = np.array(x[: len(y)], np.float32)
        y[: len(x)] += x * B.db(g - 40 - B.rms_db(x))
    return y * B.db(gl - B.rms_db(y))


# ---------- oś filmu ----------

def _ujecie(k, i):
    """Wszystkie zdarzenia jednego ujęcia z pogłosem jego miejsca."""
    T = L.dlugosc(k)
    y = np.zeros((int((T + 2.6) * SR), 2), np.float32)
    for j, z in enumerate(D.ZDARZENIA[k]):
        naz, g, pan, dl = z[1], z[2], z[3], (z[4] if len(z) > 4 else None)
        x = efekt(naz, dl, 1000 * i + j)
        B.dodaj(y, x, D.chwila(k, z[0]), g + float(np.random.default_rng(7 * i + j).uniform(-0.8, 0.8)), pan)
    sek, mokro = TLA[D.TLO[k]][1]
    return B.poglos(y, sek, mokro, 4200, 3)


def _tlo_grupy(x):
    i, (naz, a, b) = x
    return tlo(naz, b - a + 0.12, i)


def zbuduj():
    b = D.kontrola(EFEKTY)
    if b:
        raise SystemExit("\n".join(b))
    st = D.starty()
    kol = dane.KOLEJNOSC
    dur = st[kol[-1]] + L.dlugosc(kol[-1])
    n = int(round(dur * SR))
    zdarz, tla = np.zeros((n, 2), np.float32), np.zeros((n, 2), np.float32)
    for jezyk in ZDANIA:  # głosy tłumu raz, zanim ruszą procesy
        gwar(jezyk)
    with ProcessPoolExecutor(4) as p:
        for k, y in zip(kol, p.map(_ujecie, kol, range(len(kol)))):
            B.dodaj(zdarz, y, st[k])
        grupy = []
        for k in kol:  # sąsiednie ujęcia w tym samym miejscu mają jedno ciągłe tło
            if grupy and grupy[-1][0] == D.TLO[k]:
                grupy[-1][2] = st[k] + L.dlugosc(k)
            else:
                grupy.append([D.TLO[k], st[k], st[k] + L.dlugosc(k)])
        for (naz, a, b_), y in zip(grupy, p.map(_tlo_grupy, enumerate(grupy))):
            B.dodaj(tla, B.zanik(y, 0.05, 0.12), a)
    y = zdarz + tla
    y *= B.db(EFEKTY_DB - B.rms_db(y))
    y *= L.sciszanie(L.okna_glosu(), n, SR, POD_LEKTOREM_DB)[:, None]
    return B.ogranicz(y)


def main():
    B.przygotuj()
    if "--proba" in sys.argv:
        a = sys.argv[sys.argv.index("--proba") + 1:]
        cel = a.pop() if a[-1].endswith(".wav") else str(HERE / "build/proba.wav")
        x = np.concatenate([np.pad(efekt(e, 1.0 if e in DLUGIE else None), ((0, SR // 3), (0, 0))) for e in a])
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", cel], input=x.astype("<f4").tobytes(), check=True)
        return print(cel)
    y = zbuduj()
    B.zapisz("efekty", y)
    print(f"efekty: {len(y) / SR:.1f} s, {sum(map(len, D.ZDARZENIA.values()))} zdarzeń, {len(EFEKTY)} brzmień, szczyt {20 * np.log10(np.abs(y).max()):.1f} dB")


if __name__ == "__main__":
    main()
