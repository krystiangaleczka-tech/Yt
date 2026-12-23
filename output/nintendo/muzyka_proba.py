"""Muzyka filmu o Nintendo: 15 własnych tematów zagranych na nagranych instrumentach → dzwiek_proba/muzyka.m4a.

Wersja robocza, obok dzwiek_baza.py: film (zloz.py) jej nie używa, wynik trafia do osobnego katalogu dzwiek_proba.

Dwa motywy prowadzą film. MOTYW YOKOIA (wznosi się pięcioma nutami i wraca niżej; pierwszy raz gwiżdże go konserwator
w warsztacie) wraca w gwiazdce, przeróbce, pobudce, scenach poważnych i w muzeum. MOTYW PLANU PREZESA (kroczący, w dół,
na puzonie) gra przy nowej tablicy PLANS i rozpada się w długu. Zmiana tematu zawsze stoi na cięciu (dane.MUZYKA),
tempo dobiera się tak, żeby temat kończył się równo z ujęciem. Melodie są nowe: żaden temat nie cytuje muzyki z gier.

  python3 output/nintendo/muzyka_proba.py            — cała ścieżka (wymaga surowca: brzmienia.py)
  python3 output/nintendo/muzyka_proba.py --nuty     — tylko kontrola nut: melodia zgodna z akordem, skale instrumentów
"""
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "docs/filmy/nintendo/ujecia")]

import brzmienia as B  # noqa: E402
import dane  # noqa: E402
import dzwieki  # noqa: E402
import os_lektora as L  # noqa: E402

MUZYKA_DB = -24.0       # głośność (ważona) każdego tematu bez lektora
POD_LEKTOREM_DB = -8.0  # muzyka ciszej pod kwestią (Podręcznik → Dźwięk, zasada 5)
STYL = {"powaga": -4.0, "dlug": -1.5, "zapowiedz": 2.5, "pobudka": 1.0, "magazyn": -0.5}  # zamierzone różnice, w dB

# ---------- zapis nut ----------

_ST = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
AKORDY = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "maj7": (0, 4, 7, 11), "m7": (0, 3, 7, 10), "6": (0, 4, 7, 9), "m6": (0, 3, 7, 9),
          "9": (0, 4, 7, 10, 14), "add9": (0, 4, 7, 14), "sus4": (0, 5, 7), "7sus4": (0, 5, 7, 10), "7b9": (0, 4, 7, 10, 13), "5": (0, 7)}


def nuta(s):
    m = re.fullmatch(r"([a-g])([#b]?)(-?\d)", s)
    return _ST[m[1]] + {"#": 1, "b": -1, "": 0}[m[2]] + 12 * (int(m[3]) + 1)


def akord(s):
    """„F#m7/A” → (pryma, składniki jako klasy wysokości, bas)."""
    gl, _, bas = s.partition("/")
    m = re.fullmatch(r"([A-G])([#b]?)(.*)", gl)
    pc = lambda a, b: (_ST[a.lower()] + {"#": 1, "b": -1, "": 0}[b]) % 12  # noqa: E731
    r = pc(m[1], m[2])
    return r, tuple((r + i) % 12 for i in AKORDY[m[3]]), pc(bas[0], bas[1:]) if bas else r


def melodia(tekst, od=0.0, sila=84, wys=0):
    """„c5/1 r/.5 e5/.5!” → nuty (uderzenie, długość, wysokość, siła); „|” to tylko kreska taktowa, „!” akcent."""
    out, t = [], od
    for x in tekst.replace("|", " ").split():
        n, dl = x.rstrip("!").split("/")
        dl = float(dl)
        if n != "r":
            out += [(t, dl * 0.94, nuta(p) + wys, sila + (12 if x.endswith("!") else 0) + (5 if abs(t % 1) < 1e-6 else 0)) for p in n.split("+")]
        t += dl
    return out


def takty(tekst, na_takt=4):
    """„Dm | Gm7 C7” → [(uderzenie, długość, akord)] : akordy w takcie dzielą go po równo."""
    out = []
    for i, t in enumerate(tekst.split("|")):
        a = t.split()
        for j, x in enumerate(a):
            out.append((i * na_takt + j * na_takt / len(a), na_takt / len(a), x))
    return out


class Utwor:
    """Nuty tematu w uderzeniach; `ile` uderzeń to cała długość między cięciami."""

    def __init__(self, ile, bpm, seed):
        self.ile, self.bpm, self.s, self.r = ile, bpm, {}, np.random.default_rng(seed)
        self.kontrola = []  # (nuty melodii, akordy) do sprawdzenia harmonii

    def graj(self, nazwa, prog, nuty, gl=90, pan=0.0, pogl=45, luz=0.012):
        """Dokłada nuty do ścieżki; luz: ludzka niedokładność w uderzeniach."""
        kan = 9 if nazwa.startswith("perk") else [k for k in range(16) if k != 9][[*[n for n in self.s if not n.startswith("perk")], nazwa].index(nazwa)]
        _, _, _, _, _, lista = self.s.setdefault(nazwa, (kan, prog, gl, pan, pogl, []))
        for u, dl, w, v in nuty:
            if u >= self.ile - 1e-6:
                continue
            j = 0.0 if u < 1e-6 else float(self.r.normal(0, luz))
            lista.append((max(0.0, u + j), min(dl, self.ile - u), w, float(np.clip(v + self.r.normal(0, 4), 8, 124))))

    def temat(self, nazwa, prog, tekst, akordy, od=0.0, wys=0, **kw):
        n = melodia(tekst, od, kw.pop("sila", 84), wys)
        self.kontrola.append((nazwa, [x for x in n if x[0] < self.ile], [(od + a, d, transpozycja(c, wys)) for a, d, c in akordy]))
        self.graj(nazwa, prog, n, **kw)
        return n

    # --- akompaniament ---
    def bas(self, prog, akordy, styl, od=0.0, gl=96, sila=86, oktawa=2, **kw):
        out = []
        for i, (a, d, c) in enumerate(akordy):
            r, sk, b = akord(c)
            dol = 12 * (oktawa + 1)
            g = lambda pc: dol + (pc - 4) % 12 + 4 - (12 if (pc - 4) % 12 > 8 else 0)  # noqa: E731  od E do D#
            nast = g(akord(akordy[(i + 1) % len(akordy)][2])[2])
            t0, p, kw5 = od + a, g(b), g(sk[2])
            if styl == "dwa":
                out += [(t0 + u, 0.8, p if (u // 2) % 2 == 0 else (kw5 if kw5 < p + 6 else kw5 - 12), sila) for u in np.arange(0, d, 2)]
            elif styl == "kroczacy":
                kroki = [p, g(sk[1]), g(sk[2]), nast + (1 if nast < g(sk[2]) else -1)]
                out += [(t0 + u, 0.92, (kroki if d > 2 else [p, kroki[3]])[u % 4], sila + (6 if u % 2 == 0 else 0)) for u in range(int(d))]
            elif styl == "osemki":
                out += [(t0 + u, 0.42, p + (12 if int(u * 2) % 8 == 7 else 0), sila - (0 if u % 1 == 0 else 12)) for u in np.arange(0, d, 0.5)]
            elif styl == "synkopa":
                out += [(t0 + u, dl, w, sila) for u, dl, w in ((0, 1.2, p), (1.5, 0.4, p), (2, 0.9, kw5 if kw5 < p + 6 else kw5 - 12), (3, 0.4, p), (3.5, 0.45, nast + (2 if nast < p else -1))) if u < d]
            elif styl == "calka":
                out += [(t0, d * 0.98, p, sila)]
            elif styl == "walc":
                out += [(t0, 1.0, p, sila)]
        self.graj("bas", prog, out, gl=gl, pogl=20, **kw)

    def glosy(self, akordy, srodek, n=3):
        """Układy akordów blisko siebie: każdy następny jak najbliżej poprzedniego."""
        out, pop = [], None
        for a, d, c in akordy:
            _, sk, _ = akord(c)
            sk = sk[1:] if len(sk) > n else sk  # przy czterech składnikach prymę gra bas
            naj, wyn = 1e9, None
            for ob in range(len(sk)):
                for baza in range(srodek - 14, srodek + 8):
                    if baza % 12 != sk[ob]:
                        continue
                    uk = [baza]
                    for k in range(1, len(sk)):
                        pc = sk[(ob + k) % len(sk)]
                        uk.append(uk[-1] + ((pc - uk[-1]) % 12 or 12))
                    koszt = sum(abs(x - y) for x, y in zip(uk, pop)) if pop else abs(np.mean(uk) - srodek) * 3
                    koszt += abs(np.mean(uk) - srodek) * 0.7
                    if koszt < naj:
                        naj, wyn = koszt, uk
            pop = wyn
            out.append((a, d, wyn))
        return out

    def rytm(self, nazwa, prog, akordy, wzor, od=0.0, srodek=62, dl=0.45, sila=62, krok=0.5, strun=0.0, n=3, **kw):
        """Akordy w rytmie wzoru („x.x.”, X mocno); strun: rozłożenie akordu w uderzeniach."""
        out = []
        for a, d, uk in self.glosy(akordy, srodek, n):
            for i in range(int(round(d / krok))):
                z = wzor[int(round((a / krok + i))) % len(wzor)]
                if z in "xX":
                    out += [(od + a + i * krok + strun * j, dl, w, sila + (12 if z == "X" else 0)) for j, w in enumerate(uk)]
        self.graj(nazwa, prog, out, **kw)

    def rozlozone(self, nazwa, prog, akordy, wzor, od=0.0, srodek=64, krok=0.5, dl=None, sila=66, n=3, **kw):
        """Akord rozłożony: cyfry wzoru to kolejne składniki od dołu (3+ = o oktawę wyżej), „.” to pauza."""
        out = []
        for a, d, uk in self.glosy(akordy, srodek, n):
            for i in range(int(round(d / krok))):
                z = wzor[int(round((a / krok + i))) % len(wzor)]
                if z.isdigit():
                    k = int(z)
                    out.append((od + a + i * krok, dl or krok * 0.95, uk[k % len(uk)] + 12 * (k // len(uk)), sila + (9 if i * krok % 1 == 0 else 0)))
        self.graj(nazwa, prog, out, **kw)

    def plama(self, nazwa, prog, akordy, od=0.0, srodek=60, sila=52, n=3, **kw):
        self.graj(nazwa, prog, [(od + a, d * 1.02, w, sila) for a, d, uk in self.glosy(akordy, srodek, n) for w in uk], luz=0.004, **kw)

    def perkusja(self, prog, wzory, od=0.0, do=None, krok=0.25, sila=78, gl=88, bez=()):
        """wzory: {nuta perkusyjna: wzór taktu}; x zwykle, X mocno, o cicho."""
        do = self.ile if do is None else min(do, self.ile)
        out = []
        for nr, wz in wzory.items():
            ile = len(wz.replace(" ", ""))
            for i in range(int(round((do - od) / krok))):
                z = wz.replace(" ", "")[i % ile]
                if z in "xXo":
                    out.append((od + i * krok, 0.2, nr, sila + {"X": 16, "x": 0, "o": -26}[z]))
        self.graj("perk", prog, out, gl=gl, pogl=25, luz=0.008)

    def uderz(self, prog, zd, gl=88):
        self.graj("perk", prog, [(u, 0.3, n, v) for u, n, v in zd], gl=gl, luz=0.002)

    def sciezki(self):
        return [(k, p, g, pan, pg, sorted(l)) for k, p, g, pan, pg, l in self.s.values()]


def transpozycja(c, o):
    if not o:
        return c
    N = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
    f = lambda m: N[(_ST[m[1].lower()] + {"#": 1, "b": -1, "": 0}[m[2]] + o) % 12]  # noqa: E731
    gl, _, bas = c.partition("/")
    m = re.fullmatch(r"([A-G])([#b]?)(.*)", gl)
    return f(m) + m[3] + ("/" + f(re.fullmatch(r"([A-G])([#b]?)", bas)) if bas else "")


def tr(akordy, o):
    return [(a, d, transpozycja(c, o)) for a, d, c in akordy]


def petla(akordy, ile, na):
    """Powtarza progresję długości `na` uderzeń aż do `ile`."""
    out, i = [], 0
    while i * na < ile:
        out += [(a + i * na, min(d, ile - a - i * na), c) for a, d, c in akordy if a + i * na < ile]
        i += 1
    return out


# ---------- motywy ----------
# MOTYW YOKOIA (F-dur): pierwsze dwa takty tematu warsztatu
YOKOI = "c5/.5 d5/.5 f5/1! a5/.75 g5/.25 f5/1 | g5/1 d5/.5 f5/.5 c5/2"
WARSZTAT_A = YOKOI + (" | c5/.5 d5/.5 f5/1! a5/.75 c6/.25 a5/1 | d5/1 f5/.5 a5/.5 g5/1.5 r/.5"
                      " | bb5/1 a5/.5 f5/.5 d5/1 f5/1 | a5/1 g5/.5 f5/.5 d5/1 c5/1 | bb4/.5 d5/.5 f5/1 g5/1 f5/.5 d5/.5 | f5/1 g5/1 e5/1 r/1")
WARSZTAT_AK = takty("F | Gm7 C7 | F | Dm7 G7 | Bb | F/A Dm7 | Gm7 | C7sus4 C7")
WARSZTAT_B = ("a5/1.5 f5/.5 d5/1 r/1 | g5/1 e5/.5 c5/.5 e5/2 | d5/.5 f5/.5 bb5/1 a5/1 f5/1 | c5/2 a4/1 r/1"
              " | bb4/.5 d5/.5 g5/1 f5/.5 d5/.5 bb4/1 | c#5/1 e5/1 a5/1.5 r/.5 | f5/.5 a5/.5 d6/1 b5/1 g5/1 | bb5/1 a5/.5 g5/.5 e5/1 r/1")
WARSZTAT_BK = takty("Dm7 | Am7 | Bbmaj7 | F | Gm7 | A7 | Dm7 G7 | Gm7 C7")
# MOTYW PLANU PREZESA (d-moll)
PLAN = ("d3/1! d3/.5 e3/.5 f3/1 a2/1 | bb2/1! f3/1 d3/2 | e3/1! e3/.5 f3/.5 g3/1 c#3/1 | d3/1! e3/.5 f3/.5 d3/2"
        " | g3/1! g3/.5 a3/.5 bb3/1 g3/1 | a3/1! f3/1 d3/2 | b3/1! g#3/1 e3/1 d3/1 | c#3/1 e3/1 a3/2")
PLAN_AK = takty("Dm | Bb Dm | A7 | Dm | Gm | Dm/F | E7 | A7")


# ---------- tematy ----------
# Każda funkcja: (sekundy, chwile cięć w temacie, które to wystąpienie) → Utwor

def _u(sek, bpm, na=2, seed=1):
    """Liczba uderzeń (wielokrotność `na`) i tempo, przy którym temat kończy się równo z ostatnim ujęciem."""
    ile = max(na, round(sek * bpm / 60 / na) * na)
    return Utwor(ile, ile * 60 / sek, seed)


def t_zapowiedz(sek, ciecia, nr):
    """Uderzenie na każdym cięciu, pod nim narastające smyczki — jak zwiastun."""
    u = Utwor(sek * 2, 120.0, 11)  # jedno uderzenie = 0,5 s
    akt = ["Dm", "Eb", "Gm6", "A7"]
    for i, a in enumerate(ciecia):
        b = ciecia[i + 1] if i + 1 < len(ciecia) else sek
        r, sk, _ = akord(akt[i % 4])
        low = 36 + r % 12
        u.graj("kocioł", 47, [(a * 2, 1.5, low, 112)], gl=112, pogl=60)
        u.graj("taiko", 116, [(a * 2, 1.0, 40, 118)], gl=118, pogl=55)
        u.graj("fortepian dół", 0, [(a * 2, 2.0, low - 12, 108), (a * 2, 2.0, low, 104)], gl=96, pogl=50)
        k = 0
        while a + k * 0.2 < b - 0.12:  # szesnastki smyczków od cięcia do cięcia, coraz głośniej
            w = [0, 0, 7, 0, 12, 7][k % 6]
            u.graj("smyczki", 48, [((a + k * 0.2) * 2, 0.24, low + 12 + w, 62 + 9 * i + 3 * k)], gl=96, pogl=40)
            if k % 2:
                u.graj("pizz", 45, [((a + k * 0.2) * 2, 0.3, low + 36 + [0, 3 if 3 in [(x - r) % 12 for x in sk] else 4, 7][k // 2 % 3], 58 + 8 * i)], gl=84, pan=0.3)
            k += 1
        u.graj("blacha", 61, [(a * 2, 0.7, 48 + (pc - 48) % 12, 74 + 10 * i) for pc in sk[:3]], gl=84, pogl=55)
    return u


def t_magazyn(sek, ciecia, nr):
    """Zagadka: pizzicato w a-moll, klarnet nisko, kontrabas i miotełki."""
    u = _u(sek, 100, seed=12)
    ak = takty("Am | Am7/G | F | E7 | Am | C | Dm6 | E7")
    mel = ("r/1 e4/.5 a4/.5 c5/1 b4/.5 a4/.5 | g4/1.5 e4/.5 r/2 | r/1 a4/.5 c5/.5 f5/1 e5/.5 c5/.5 | b4/1.5 g#4/.5 e4/2"
           " | r/1 a4/.5 c5/.5 e5/1 d5/.5 c5/.5 | g4/1 c5/1 e5/1.5 r/.5 | f5/.5 e5/.5 d5/1 b4/1 a4/1 | g#4/2 e4/1 r/1")
    P = petla(ak, u.ile, 32)
    u.rozlozone("pizz", 45, P, "0212 0312", srodek=62, sila=60, gl=92, pan=-0.25, dl=0.3)
    u.bas(32, P, "synkopa", sila=80)
    u.temat("klarnet", 71, mel, ak, od=0, sila=74, gl=94, pan=0.15, pogl=60)
    u.temat("wibrafon", 11, mel, ak, od=32, sila=70, gl=92, pan=0.2, pogl=65, wys=0)
    u.graj("klarnet", 71, [(32 + 8 * i, 6, w, 50) for i, w in enumerate((57, 57, 57, 56))])
    u.perkusja(40, {42: "o.x. o.x. o.x. o.xo", 36: "x... .... ..x. ....", 37: ".... x... .... x..o"}, sila=58)
    u.perkusja(40, {82: "x.o. x.o. x.o. x.oo"}, od=16, sila=48)
    return u


def t_fabryka(sek, ciecia, nr):
    """Kioto 1965: lekki jazz z koto i wibrafonem; w taksówkach i ryżu trąbka z tłumikiem robi miny."""
    u = _u(sek, 132, seed=13)
    a1 = takty("G6 | Em7 | Am7 | D7 | G6 | C6 | A7 | D7")
    b1 = takty("Em | B7 | Em | A7 | Am7 | D7 | Bm7 E7 | Am7 D7")
    ma = ("d5/.66 e5/.34 g5/1 e5/.66 d5/.34 b4/1 | g4/1 b4/.66 d5/.34 e5/2 | c5/.66 e5/.34 a5/1 g5/.66 e5/.34 c5/1 | a4/1 c5/.66 d5/.34 f#5/1 r/1"
          " | d5/.66 e5/.34 g5/1 b5/.66 a5/.34 g5/1 | e5/1 c5/.66 e5/.34 g5/2 | e5/.66 g5/.34 a5/1 c#6/1 a5/1 | a5/.66 f#5/.34 d5/1 r/2")
    mb = ("r/1 e5/.66 d#5/.34 e5/1 b4/1 | r/1 d#5/.66 c5/.34 b4/2 | r/1 g5/.66 f#5/.34 g5/1 e5/1 | r/1 c#5/.66 e5/.34 g5/1 r/1"
          " | e5/.66 c5/.34 a4/1 c5/.66 e5/.34 a5/1 | f#5/1 d5/1 a4/2 | d5/.66 b4/.34 f#4/1 g#4/.66 b4/.34 e5/1 | c5/.66 a4/.34 e5/1 f#5/1 d5/1")
    P = (a1 + [(a + 32, d, c) for a, d, c in b1] + [(a + 64, d, c) for a, d, c in takty("G6 | Cm6")])
    P = [(a, d, c) for a, d, c in P if a < u.ile]
    u.temat("koto", 107, ma, a1, sila=86, gl=100, pan=-0.2, pogl=45)
    u.temat("wibrafon", 11, ma, a1, sila=62, gl=84, pan=0.25, pogl=55, wys=0)
    u.temat("trąbka", 59, mb, b1, od=32, sila=80, gl=88, pan=0.1, pogl=45)
    u.temat("koto", 107, "d5/.66 e5/.34 g5/1 b5/1 g5/1 | g5/1 eb5/1 c5/2", takty("G6 | Cm6"), od=64, sila=80)
    u.rytm("gitara", 26, P, "..x...x.", srodek=60, sila=56, dl=0.35, strun=0.015, gl=80, pan=0.3)
    u.bas(32, P, "kroczacy", sila=84)
    u.perkusja(40, {51: "x..x.xx..x.x", 44: "...x.....x..", 36: "o.....o.....", 38: ".....o.....o"}, krok=1 / 3, sila=60)
    return u


def t_powaga(sek, ciecia, nr):
    """Sceny poważne: sam fortepian i wiolonczela. Motyw Yokoia w wolnym tempie, nigdy nie domknięty."""
    u = Utwor(sek, 60.0, 14 + nr)  # uderzenie = sekunda
    F, V = 0, 42
    if nr == 0:  # plan_upadek: motyw planu rozpada się, potem gaśnie lampa i zapada cisza
        u.graj("fortepian", (8, 0), [(0, 3.5, 38, 58), (0, 3.4, 57, 46), (0.9, 1.2, 65, 50), (1.7, 1.6, 64, 46), (2.6, 2.4, 34, 54), (2.6, 2.2, 62, 48), (3.5, 1.8, 57, 42)], gl=104, pogl=80)
        u.graj("wiolonczela", V, [(0.2, 2.5, 50, 40), (2.6, 2.4, 46, 40)], gl=82, pan=-0.2, pogl=75)
        return u
    c = ciecia  # vb_klapa, yo_odejscie, yo_droga, yo_stol
    n = [(0, 4.0, 41, 50), (0, 3.8, 60, 42), (0.8, 0.8, 72, 50), (1.5, 0.8, 74, 48), (2.2, 2.2, 77, 52),       # motyw: c d f…
         (c[1], 4.6, 34, 52), (c[1], 4.4, 58, 42), (c[1] + 0.6, 1.2, 81, 50), (c[1] + 1.7, 0.6, 79, 44), (c[1] + 2.3, 2.6, 77, 46), (c[1] + 3.3, 1.7, 74, 40),
         (c[2], 3.8, 38, 50), (c[2] + 0.1, 3.6, 57, 40), (c[2] + 1.0, 2.6, 72, 40)]
    n += [(c[3] + 0.2, 3.0, 60, 44), (c[3] + 1.0, 1.2, 72, 48), (c[3] + 1.8, 1.2, 74, 48), (c[3] + 2.7, 3.0, 77, 52), (c[3] + 2.7, 3.0, 46, 46), (c[3] + 3.9, 1.6, 81, 44)]  # przy ramieniu: c d f a… i cisza
    u.graj("fortepian", (8, 0), n, gl=104, pogl=85)
    u.graj("wiolonczela", V, [(0.3, 4.2, 53, 38), (c[1], 4.8, 50, 44), (c[2], 3.4, 50, 42)], gl=84, pan=-0.2, pogl=80)
    return u


def t_warsztat(sek, ciecia, nr):
    """Yokoi przy stole: gitara i gwizdanie, marimba, drewienka. Tu motyw słychać pierwszy raz w całości."""
    u = _u(sek, 104 if nr == 0 else 112, seed=15 + nr)
    a, b = WARSZTAT_AK, WARSZTAT_BK
    if nr == 0:
        P = petla(a + [(x + 32, d, c) for x, d, c in b] + [(x + 64, d, c) for x, d, c in a], u.ile, 96)
        od = 8  # dwa takty samej marimby, zanim zacznie gwizdać
        P = [(0, 4, "F"), (4, 4, "C7sus4")] + [(x + od, d, c) for x, d, c in P if x + od < u.ile]
        u.temat("gwizd", 78, WARSZTAT_A, a, od=od, sila=66, gl=78, pan=0.1, pogl=60)
        u.temat("gitara", 24, WARSZTAT_A, a, od=od, wys=-12, sila=84, gl=98, pan=-0.15)
        u.temat("ocarina", 79, WARSZTAT_B, b, od=od + 32, sila=72, gl=82, pan=0.15, pogl=55)
    else:  # po sławie: ten sam temat na fortepianie i klarnecie
        P = petla(a + [(x + 32, d, c) for x, d, c in b], u.ile, 64)
        u.temat("fortepian", 1, WARSZTAT_A, a, sila=78, gl=96, pan=-0.1)
        u.temat("klarnet", 71, WARSZTAT_A, a, wys=-12, sila=60, gl=80, pan=0.2, pogl=55)
        u.temat("gitara", 24, WARSZTAT_B, b, od=32, sila=82, gl=98, pan=-0.15)
    u.rozlozone("marimba", 12, P, "0.21.2.1", srodek=62, sila=64, gl=92, pan=0.3, dl=0.4)
    u.bas(32, P, "dwa", sila=84)
    u.perkusja(40, {38: "..o. x..o ..o. x..o", 36: "x... .... x.o. ....", 76: "x.....o. ..x....."}, sila=54, od=0 if nr else 8)
    u.perkusja(40, {77: "x... ..x. .... x..."}, do=8, sila=60)
    return u


def t_gwiazdka(sek, ciecia, nr):
    """Gwiazdka 1966: czelesta, dzwoneczki, smyczki pizzicato; w środku motyw Yokoia na całej orkiestrze."""
    u = _u(sek, 132, seed=17)
    a = takty("C | G/B | Am | Em | F | C/E | Dm7 | G7")
    m = ("g5/1 e5/.5 g5/.5 c6/1! b5/.5 a5/.5 | b5/1 g5/1 d5/2 | c6/1 a5/.5 c6/.5 e6/1! d6/.5 c6/.5 | b5/1 g5/1 e5/2"
         " | a5/.5 g5/.5 a5/1 c6/1 a5/1 | g5/1 e5/.5 g5/.5 c6/2 | d5/.5 f5/.5 a5/1 d6/1 c6/.5 a5/.5 | b5/1 a5/.5 g5/.5 f5/1 d5/1")
    w = tr(WARSZTAT_AK, -5)  # motyw w C-dur
    P = petla(a + [(x + 32, d, c) for x, d, c in w] + [(x + 64, d, c) for x, d, c in a], u.ile, 96)
    u.temat("czelesta", 8, m, a, sila=80, gl=104, pan=-0.2, pogl=60)
    u.temat("dzwonki", 9, m, a, sila=52, gl=70, pan=0.25, pogl=70, wys=0)
    u.temat("smyczki", 48, WARSZTAT_A, WARSZTAT_AK, od=32, wys=-5, sila=80, gl=92, pan=-0.1, pogl=55)
    u.temat("róg", 60, WARSZTAT_A, WARSZTAT_AK, od=32, wys=-17, sila=66, gl=78, pan=0.2, pogl=60)
    u.temat("czelesta", 8, m, a, od=64, sila=74)
    u.temat("flet", 73, m, a, od=64, sila=66, gl=82, pan=0.15, pogl=55)
    u.rytm("pizz", 45, P, ".x.x.x.x", srodek=62, sila=58, dl=0.25, gl=90, pan=0.2)
    u.plama("smyczki tło", 49, P, srodek=58, sila=44, gl=70, pogl=60)
    u.bas(32, P, "dwa", sila=82)
    u.perkusja(40, {83: "x.x.x.x.x.x.x.xx", 38: "....o.......o..o", 36: "x.......x......."}, sila=60)
    u.uderz(48, [(31, 49, 40), (32, 49, 84), (64, 49, 70)])
    return u


def t_plan(sek, ciecia, nr):
    """Motyw planu prezesa: marsz na tubę, puzon i werbel, z piccolo, które trochę się z niego śmieje."""
    u = _u(sek, 114, seed=18)
    P = petla(PLAN_AK, u.ile, 32)
    u.temat("puzon", 57, PLAN, PLAN_AK, sila=84, gl=96, pan=0.1, pogl=50)
    u.temat("rogi", 60, PLAN, PLAN_AK, wys=12, sila=54, gl=72, pan=-0.2, pogl=60)
    u.bas(58, P, "dwa", sila=88, oktawa=1, gl=100)
    u.rytm("smyczki", 48, P, ".X.x.X.x", srodek=60, sila=58, dl=0.22, gl=84, pan=-0.1)
    u.temat("piccolo", 72, "r/3 a5/.25 c#6/.25 d6/.5 | r/3 f6/.25 e6/.25 d6/.5 | r/3 e6/.25 c#6/.25 a5/.5 | r/2 f6/.5 e6/.5 d6/1"
            " | r/3 bb5/.25 d6/.25 g6/.5 | r/3 f6/.25 d6/.25 a5/.5 | r/2 e6/.5 d6/.5 b5/.5 g#5/.5 | r/2 a5/.5 c#6/.5 e6/1", PLAN_AK, sila=70, gl=74, pan=0.35, pogl=50)
    u.perkusja(48, {38: "x..o x.oo x..o xoxo", 36: "X....... X.......", 49: "o" + "." * 63}, sila=66)
    return u


def t_dlug(sek, ciecia, nr):
    """Dług: ten sam motyw planu, ale połamany i nisko; kontrabas, elektryczne pianino i tykanie."""
    u = _u(sek, 80, seed=19)
    ak = petla(takty("Gm | Gm/F | Ebmaj7 | D7b9 | Gm"), u.ile, 20)
    u.rozlozone("pianino", 4, ak, "0121 0121", srodek=60, sila=52, gl=86, pan=-0.2, pogl=60, dl=0.9)
    u.temat("wiolonczela", 42, "r/1 d4/1 bb3/1 a3/1 | g3/3 r/1 | r/1 g4/1 eb4/1 d4/1 | c4/1.5 a3/.5 f#3/2 | g3/4", takty("Gm | Gm/F | Ebmaj7 | D7b9 | Gm"), sila=76, gl=96, pan=0.1, pogl=60)
    u.bas(43, ak, "calka", sila=70, gl=92, oktawa=1)
    u.plama("tremolo", 44, ak, srodek=62, sila=40, gl=62, pan=0.2, pogl=65)
    u.perkusja(48, {76: "x.......o.......", 77: "....o.......o..."}, sila=52)
    u.graj("kocioł", 47, [(8 * i, 1.5, 43 if i % 2 == 0 else 38, 62) for i in range(3)], gl=92, pogl=60)
    return u


def t_podroz(sek, ciecia, nr):
    """Limuzyna i pociąg: lekki groove przełomu lat 70. i 80. — elektryczne pianino, gitara jazzowa, flet."""
    u = _u(sek, 108, seed=20)
    a = takty("Dmaj7 | Bm7 | Em7 | A7sus4 A7 | Dmaj7 | F#m7 | Gmaj7 | A7sus4")
    b = takty("Gmaj7 | F#m7 | Em7 | A7 | Gmaj7 | A7")
    ma = ("r/.5 a4/.5 d5/.5 e5/.5 f#5/1.5! e5/.5 | d5/1 b4/1 f#4/1 r/1 | r/.5 b4/.5 e5/.5 f#5/.5 g5/1.5! f#5/.5 | e5/1 d5/1 c#5/1 r/1"
          " | r/.5 a4/.5 d5/.5 f#5/.5 a5/1.5! f#5/.5 | e5/1 c#5/1 a4/2 | b4/.5 d5/.5 g5/1 f#5/.5 d5/.5 b4/1 | a4/1 d5/1 e5/1 r/1")
    mb = "d5/2 b4/2 | c#5/2 a4/2 | b4/1 d5/1 g5/2 | e5/2 c#5/2 | b4/.5 d5/.5 g5/1 b5/2 | c#6/2 a5/1 e5/1"
    P = [(x, d, c) for x, d, c in a + [(x + 32, d, c) for x, d, c in b] if x < u.ile]
    u.temat("gitara", 26, ma, a, sila=80, gl=100, pan=0.2)
    u.temat("flet", 73, mb, b, od=32, sila=74, gl=90, pan=-0.1, pogl=60)
    u.rytm("pianino", 4, P, "x..x..x.", srodek=60, sila=56, dl=0.6, gl=88, pan=-0.25, n=4)
    u.bas(33, P, "synkopa", sila=82, gl=96)
    u.perkusja(8, {42: "x.x.x.x.x.x.x.xo", 38: "....x.......x..o", 36: "x.....x.x.......", 70: "o.xoo.xoo.xoo.xo"}, sila=60)
    return u


def t_kieszen(sek, ciecia, nr):
    """Kieszonkowa gra: miękki kwadratowy syntezator, marimba i klaskanie. Własna melodia, bez cytatów z gier."""
    u = _u(sek, 120, seed=21 + nr)
    a = takty("C | Am7 | Dm7 | G7 | Cmaj7 | E7 | Am7 D7 | G7")
    b = takty("F | G | Em7 | Am7 | Dm7 | G7 | C | G7")
    ma = ("e5/.5 r/.5 g5/.5 e5/.5 c5/1! r/.5 d5/.5 | e5/.5 r/.5 a5/.5 g5/.5 e5/1 r/1 | f5/.5 r/.5 a5/.5 f5/.5 d5/1! r/.5 e5/.5 | f5/.5 d5/.5 b4/.5 d5/.5 g5/1 r/1"
          " | e5/.5 r/.5 g5/.5 c6/.5 b5/1! g5/1 | g#5/.5 r/.5 b5/.5 g#5/.5 e5/1 r/1 | a5/.5 c6/.5 a5/.5 e5/.5 f#5/.5 a5/.5 d5/1 | b4/.5 d5/.5 f5/.5 a5/.5 g5/1 r/1")
    mb = ("c5/.5 f5/.5 a5/1! g5/.5 f5/.5 c5/1 | d5/.5 g5/.5 b5/1! a5/.5 g5/.5 d5/1 | b5/1 g5/.5 e5/.5 d5/1 e5/1 | c5/.5 e5/.5 a5/1 g5/1 e5/1"
          " | f5/1 a5/1 d6/1! c6/.5 a5/.5 | b5/1 g5/1 f5/1 d5/1 | e5/1 c5/.5 e5/.5 g5/1 c6/1 | b5/.5 a5/.5 g5/1 r/2")
    P = petla(a + [(x + 32, d, c) for x, d, c in b] + [(x + 64, d, c) for x, d, c in a], u.ile, 96)
    u.temat("kwadrat", 80, ma, a, sila=62, gl=70, pan=0.1, pogl=40)
    u.temat("ksylofon", 13, ma, a, sila=56, gl=76, pan=-0.3, pogl=40)
    u.temat("klarnet", 71, mb, b, od=32, sila=78, gl=92, pan=0.1, pogl=50)
    u.temat("kwadrat", 80, ma, a, od=64, sila=62)
    u.temat("fortepian", 1, ma, a, od=64, sila=66, gl=84, pan=-0.2)
    u.rozlozone("marimba", 12, P, "0.1.2.1.", srodek=60, krok=0.25, sila=56, gl=88, pan=0.3, dl=0.3)
    u.bas(32 if nr else 33, P, "osemki" if nr else "synkopa", sila=78, gl=92)
    u.perkusja(8, {42: "x.o.x.o.x.o.x.oo", 39: "....x.......x...", 36: "x.....x...x....."}, sila=56)
    return u


def t_ocean(sek, ciecia, nr):
    """Frachtowiec: walc na akordeon i smyczki; w salonie w Seattle brzmi już jak kręcąca się karuzela."""
    u = _u(sek, 152, na=3, seed=23)
    a = takty("Dm|Dm|C|C|Bb|Bbmaj7|A7|A7|Dm|F|C|Gm|Bb|A7|Dm|A7", 3)
    m = ("d5/2 e5/1 | f5/2! d5/1 | e5/2 c5/1 | g4/2 c5/1 | d5/2 f5/1 | bb5/2! a5/1 | g5/1 e5/1 c#5/1 | a4/3"
         " | a5/2! f5/1 | c6/2 a5/1 | g5/2 e5/1 | d5/1 g5/1 bb5/1 | bb5/1! f5/1 d5/1 | e5/1 c#5/1 e5/1 | d5/3 | r/1 a4/1 c#5/1")
    P = petla(a, u.ile, 48)
    u.temat("akordeon", 21, m, a, sila=74, gl=88, pan=-0.1, pogl=50)
    u.temat("wibrafon", 11, m, a, od=48, sila=72, gl=96, pan=0.2, pogl=55)
    u.temat("akordeon", 21, m, a, od=48, wys=-12, sila=58)
    u.rytm("pizz", 45, P, ".xx", srodek=60, krok=1, sila=58, dl=0.3, gl=90, pan=0.25)
    u.plama("smyczki", 49, P, srodek=58, sila=46, gl=76, pogl=65)
    u.bas(35, P, "walc", sila=80, gl=94)
    u.perkusja(40, {36: "x.....", 44: "..o.o.", 38: "....o.", 54: "......" + "..o.x."}, krok=0.5, sila=50, od=24)
    return u


def t_pracownia(sek, ciecia, nr):
    """Miyamoto przy desce: fortepian i klarnet, a przy gorylu fagot z tubą."""
    u = _u(sek, 92, seed=24)
    a = takty("Dmaj7 | B7 | Em7 | A7 | F#m7 | B7 | Em7 A7 | D6")
    b = takty("Bm | F#7 | Bm | E7 | G | D/F# | Em7 | A7")
    ma = ("f#5/.75 a5/.25 f#5/.5 d5/.5 c#5/1! d5/1 | d#5/.75 f#5/.25 a5/.5 f#5/.5 b4/1 r/1 | g5/.75 b5/.25 g5/.5 e5/.5 d5/1 e5/1 | c#5/.5 e5/.5 g5/.5 e5/.5 a4/1 r/1"
          " | a5/.75 c#6/.25 a5/.5 f#5/.5 e5/1! c#5/1 | d#5/.5 f#5/.5 a5/.5 b5/.5 a5/1 f#5/1 | g5/.5 e5/.5 b4/1 c#5/.5 e5/.5 g5/1 | f#5/1 d5/.5 b4/.5 d5/1 r/1")
    mb = ("b3/.75 d4/.25 b3/.5 f#3/.5 b3/1! r/1 | c#4/.75 e4/.25 a#3/.5 c#4/.5 f#3/1 r/1 | b3/.75 d4/.25 f#4/.5 d4/.5 b3/1! r/1 | g#3/.5 b3/.5 d4/.5 b3/.5 e4/1 r/1"
          " | d4/.5 b3/.5 g3/1 b3/.5 d4/.5 g4/1 | f#4/1 d4/.5 a3/.5 d4/1 r/1 | e4/.5 g4/.5 b4/1 g4/.5 e4/.5 b3/1 | c#4/.5 e4/.5 g4/1 a4/1 r/1")
    P = petla(a + [(x + 32, d, c) for x, d, c in b], u.ile, 64)
    u.temat("klarnet", 71, ma, a, sila=78, gl=94, pan=0.15, pogl=50)
    u.temat("fagot", 70, mb, b, od=32, sila=84, gl=100, pan=0.1, pogl=45)
    u.temat("pizz melodia", 45, mb, b, od=32, wys=12, sila=66, gl=84, pan=-0.2)
    u.temat("klarnet", 71, ma, a, od=64, sila=78)
    u.rytm("fortepian", 0, P, "x.x.xx.x", srodek=60, sila=52, dl=0.4, gl=90, pan=-0.2, strun=0.01)
    u.bas(32, P, "dwa", sila=82)
    u.perkusja(40, {38: "..o.x..o..o.x.oo", 36: "x.......x.x.....", 75: "......o.......x."}, sila=52)
    return u


def t_przerobka(sek, ciecia, nr):
    """Przeróbka automatów: kręcąca się marimba, bębny i smyczki; motyw Yokoia w moll rośnie aż do pobudki."""
    u = _u(sek, 126, seed=25)
    ak = takty("Em | Em | C | D | Em | G | Am | B7 | Em | C | Am | B7 | B7")
    m = ("b4/.5 d5/.5 e5/1! g5/.75 f#5/.25 e5/1 | f#5/1 d5/.5 e5/.5 b4/2 | c5/.5 d5/.5 e5/1! g5/.75 f#5/.25 e5/1 | f#5/1 d5/.5 e5/.5 a5/2"
         " | b5/1.5! g5/.5 e5/1 r/1 | d5/.5 g5/.5 b5/1 a5/.5 g5/.5 d5/1 | c6/1! a5/.5 e5/.5 a5/1 c6/1 | b5/1 a5/1 f#5/1 d#5/1"
         " | b4/.5 d5/.5 e5/1! g5/.75 f#5/.25 e5/1 | e5/.5 g5/.5 c6/1 b5/.5 a5/.5 g5/1 | a5/.5 c6/.5 e6/1! d6/.5 c6/.5 a5/1 | b5/1 d#6/1 f#6/2")
    P = petla(ak, u.ile, 52)
    u.rozlozone("marimba", 12, P, "0212 3212 0212 3121", srodek=64, krok=0.25, sila=60, gl=96, pan=-0.3, dl=0.22)
    u.temat("rogi", 60, m, ak, wys=-12, sila=80, gl=92, pan=0.15, pogl=55)
    u.temat("trąbka", 59, m, ak, sila=64, gl=74, pan=0.25, pogl=50)
    u.rytm("smyczki", 48, P, "X.xxX.xx", srodek=57, sila=58, dl=0.2, gl=88, pan=-0.1)
    u.bas(33, P, "osemki", sila=82, gl=94)
    u.perkusja(8, {42: "xoxoxoxoxoxoxoxo", 36: "x.....x.x.......", 38: "....x.......x...", 45: "..........o...x.", 75: "x..x..x...x.x..."}, sila=60)
    for i in range(int((u.ile - 8) * 4), int(u.ile * 4)):  # werbel narasta przed pobudką
        k = (i / 4 - (u.ile - 8)) / 8
        u.graj("perk", 8, [(i / 4, 0.1, 38, 34 + 62 * k)])
    return u


def t_pobudka(sek, ciecia, nr):
    """Automaty się budzą: motyw Yokoia w G-dur na blachę, smyczki i taneczny rytm z 1981 roku."""
    u = _u(sek, 124, seed=26)
    a = tr(WARSZTAT_AK, 2)
    kon = takty("C | G/B Em7 | Am7 | D7sus4 D7".replace("D7sus4", "D7sus4"))
    P = [(x, d, c) for x, d, c in a + [(x + 32, d, c) for x, d, c in kon] if x < u.ile]
    u.temat("trąbki", 56, WARSZTAT_A, WARSZTAT_AK, wys=2, sila=84, gl=92, pan=0.15, pogl=50)
    u.temat("blacha", 61, WARSZTAT_A, WARSZTAT_AK, wys=-10, sila=74, gl=88, pan=-0.15, pogl=50)
    u.temat("fortepian", 1, "g5/1 e5/.5 g5/.5 c6/2 | b5/1 g5/.5 b5/.5 e5/2 | c6/1 a5/.5 e5/.5 g5/1 a5/1 | g5/1 a5/1 f#5/2", kon, od=32, sila=76, gl=92, pan=-0.1)
    u.plama("smyczki", 48, P, srodek=69, sila=62, gl=88, pogl=55)
    u.rytm("pianino", 4, P, ".x.x.x.x", srodek=62, sila=56, dl=0.3, gl=80, pan=0.3)
    u.bas(33, P, "osemki", sila=86, gl=98)
    u.perkusja(16, {36: "X...x...X...x...", 38: "....x.......x...", 46: "..x...x...x...x.", 42: "x...x...x...x..."}, sila=68, do=32)
    u.perkusja(16, {36: "x.......x.......", 42: "x.o.x.o.x.o.x.o.", 38: "....o.......o..."}, sila=58, od=32)
    u.uderz(16, [(0, 49, 100), (16, 49, 74), (32, 49, 80)])
    return u


def t_muzeum(sek, ciecia, nr):
    """Finał: motyw Yokoia na fortepian, smyczki i dzwonki. Ostatni akord zostaje zawieszony — ramię wciąż sięga."""
    u = _u(sek, 100, seed=27)
    a = takty("F | Gm7 C7 | F | Dm7 G7 | Bb | F/A Dm7 | C7sus4")
    m = YOKOI + (" | c5/.5 d5/.5 f5/1! a5/.75 c6/.25 a5/1 | d5/1 f5/.5 a5/.5 g5/1.5 r/.5"
                 " | bb5/1 a5/.5 f5/.5 d5/1 f5/1 | a5/1 g5/.5 f5/.5 d5/1 c5/1 | c5/.5 d5/.5 f5/1 g5/2")
    P = [(x, d, c) for x, d, c in petla(a, 28, 28) if x < u.ile]
    u.temat("fortepian", 0, m, a, sila=80, gl=102, pan=-0.05, pogl=60)
    u.temat("gwizd", 78, m, a, sila=56, gl=66, pan=0.2, pogl=70)
    u.temat("dzwonki", 9, m, a, sila=44, gl=62, pan=0.3, pogl=70)
    u.plama("smyczki", 49, P, srodek=60, sila=58, gl=88, pogl=65)
    u.rozlozone("gitara", 24, P[:-1], "0121 3121", srodek=60, sila=60, gl=88, pan=-0.3, dl=0.5)
    u.bas(32, P, "dwa", sila=78)
    u.perkusja(40, {38: "..o.o..o..o.o.oo", 36: "x.......x......."}, sila=46, do=24)
    return u


TEMATY = {k[2:]: v for k, v in globals().items() if k.startswith("t_")}
# instrumenty: skala, w której grają naturalnie (najniższa i najwyższa nuta)
SKALA = {"klarnet": (50, 91), "wibrafon": (53, 89), "koto": (55, 91), "trąbka": (54, 92), "gwizd": (67, 98), "gitara": (40, 88), "ocarina": (60, 91), "fortepian": (28, 105),
         "czelesta": (60, 108), "dzwonki": (72, 108), "smyczki": (43, 96), "róg": (41, 79), "rogi": (41, 82), "flet": (60, 96), "puzon": (40, 72), "piccolo": (74, 104),
         "wiolonczela": (36, 76), "kwadrat": (48, 96), "ksylofon": (65, 108), "akordeon": (53, 96), "fagot": (34, 75), "pizz melodia": (55, 96), "trąbki": (55, 86), "blacha": (43, 82)}


def bloki():
    """[(początek, koniec, temat, chwile cięć w bloku, które wystąpienie tematu)]"""
    start, t = {}, 0.0
    for uj in dane.ujecia():
        start[uj[2]] = t
        t += uj[5]
    out, ile = [], {}
    for i, (k, n) in enumerate(dane.MUZYKA):
        b = start[dane.MUZYKA[i + 1][0]] if i + 1 < len(dane.MUZYKA) else t
        out.append((start[k], b, n, [s - start[k] for s in start.values() if start[k] - 1e-6 <= s < b - 1e-6], ile.get(n, 0)))
        ile[n] = ile.get(n, 0) + 1
    return out


def kontrola_nut():
    """Długie nuty na mocnych częściach taktu mają należeć do akordu (albo być 9, 11/6 nad nim), a instrument grać w swojej skali."""
    bledy, ile = [], 0
    for a, b, n, c, nr in bloki():
        u = TEMATY[n](b - a, c, nr)
        for nazwa, nuty, akordy in u.kontrola:
            lo, hi = SKALA[nazwa]
            for t, dl, w, _ in nuty:
                if not lo <= w <= hi:
                    bledy.append(f"{n}: {nazwa} gra {w} poza skalą {lo}–{hi}")
                if dl < 0.9 or abs(t - round(t)) > 0.01:
                    continue
                ak = next((x for s, d, x in akordy if s - 1e-6 <= t < s + d - 1e-6), None)
                if ak is None:
                    continue
                ile += 1
                r, sk, _ = akord(ak)
                od = (w - r) % 12
                if w % 12 not in sk and od not in (2, 9) and not (od == 5 and 3 in [(x - r) % 12 for x in sk]):
                    bledy.append(f"{n}: {nazwa}, uderzenie {t:g}: nuta {w} nie pasuje do {ak}")
    print(f"kontrola nut: {ile} długich nut melodii, {len(bledy)} błędów")
    print("\n".join(sorted(set(bledy))))
    return not bledy


def _blok(x):
    a, b, n, c, nr = x
    sek = b - a
    u = TEMATY[n](sek, c, nr)
    y = B.zagraj(u.sciezki(), u.bpm, sek + 1.2, sala=0.75 if n in ("powaga", "ocean", "muzeum") else 0.5)
    glosno = B.rms_db(y[: int(sek * B.SR)])
    y *= B.db(MUZYKA_DB + STYL.get(n, 0.0) - glosno)
    ogon = 0.9 if n in ("powaga", "muzeum") else 0.22  # stary temat kończy się na cięciu, zostaje tylko krótkie wybrzmienie
    return a, B.zanik(y[: int((sek + ogon) * B.SR)], 0.002, ogon), n, u.ile, u.bpm


def main():
    if "--nuty" in sys.argv:
        sys.exit(0 if kontrola_nut() else 1)
    B.przygotuj()
    if not kontrola_nut():
        raise SystemExit(1)
    B_ = bloki()
    dur = B_[-1][1]
    buf = np.zeros((int(round(dur * B.SR)), 2), np.float32)
    with ThreadPoolExecutor(4) as p:
        for a, y, n, ile, bpm in p.map(_blok, B_):
            B.dodaj(buf, y, a)
            print(f"  {int(a // 60)}:{a % 60:04.1f} {n:<10} {ile:5.1f} uderzeń, tempo {bpm:.1f}")
    g = L.sciszanie(L.okna_glosu(), len(buf), B.SR, POD_LEKTOREM_DB) * L.przystanki(dzwieki.przystanki(), dzwieki.cisze(), len(buf), B.SR)
    buf *= g[:, None]
    B.zapisz("muzyka", B.ogranicz(buf))
    print(f"muzyka: {dur:.1f} s, {len(B_)} bloków, {len(TEMATY)} tematów")


if __name__ == "__main__":
    main()
