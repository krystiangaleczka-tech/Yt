"""Muzyka filmu „Kraj 1822”: skomponowana w kodzie, zagrana nagraniami prawdziwych instrumentów, w trzech aktach z jednym motywem.

akt_przekret (0:00–1:37) i akt_epilog (2:58–3:54): po jednym długim utworze na skład kameralny (kameralna.py). Motyw PRZEKRĘT (c-moll: G–C–D–Es–D) jest krokiem kontrabasu.
odc_* (1:37–2:58): dramat na orkiestrę (orkiestra.py, VSCO 2 CE), zatwierdzony przez reżysera i nietykany; RODZINA to ten sam początek motywu w dur (C–D–E–D), wolno i ciepło.

Każda część ma kotwice: uderzenie → sekunda filmu, liczone z rozpiski (dane.py) i z chwil zdarzeń w scenach, więc po zmianie długości ujęć muzyka sama trafia w cięcia.
python3 muzyka.py                → build/muzyka.wav (cały film, bez ściszania pod lektora)
python3 muzyka.py 97 122         → build/muzyka_wycinek.wav (tylko to okno; szybka próba)
python3 muzyka.py --lektor       → build/muzyka_lektor.wav (8 dB ciszej pod kwestiami)
"""
import itertools
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/kraj-1822/ujecia"))
import dane  # noqa: E402
import film  # noqa: E402
from kameralna import Kameralna  # noqa: E402
from orkiestra import SR, Orkiestra, midi, zapisz  # noqa: E402

P0, _t = {}, 0.0
for _u in dane.ujecia():
    P0[_u[2]] = _t
    _t += round(dane.CZAS[_u[2]] * 24) / 24  # klip ma całą liczbę klatek, więc cięcia w filmie też
CALY = _t
W = "VSCO 1 Percussion/"
STOPA, WERBEL, TALERZ = "Percussion/BDrumNewhit_v{}_rr1_Sum.wav", "Percussion/Snare2-HitSN_v{}_rr{}_Sum.wav", "Percussion/cymbal-crash1_{}_rr1.wav"
WZBIERA = {"k": "Percussion/susCymb1-cresc-Short_v1.wav", "s": "Percussion/susCymb1-cresc-Median_v1.wav", "d": "Percussion/susCymb1-cresc-Long_v1.wav"}


def zd(k, s=0.0):
    """Sekunda filmu dla chwili s (czas rozpisany sceny, jak stałe w u_*.py) ujęcia k."""
    return P0[k] + (s - film.WYCINEK.get(k, (0, 0, 0))[1]) / film.TEMPO(k)


def tr(tekst, n):
    """Transpozycja zapisu o n półtonów (n = 12: oktawa wyżej)."""
    return " ".join(f"^{n}{x}" if x[0] not in "-|" else x for x in tekst.split())


AK = {"": (0, 4, 7), "m": (0, 3, 7), "7": (0, 4, 7, 10), "m7": (0, 3, 7, 10), "M7": (0, 4, 7, 11), "dim": (0, 3, 6), "o7": (0, 3, 6, 9), "sus": (0, 5, 7), "m6": (0, 3, 7, 9), "5": (0, 7), "6": (0, 4, 7, 9), "7s": (0, 5, 7, 10)}
KL_ = {"C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3, "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8, "Ab": 8, "A": 9, "Bb": 10, "B": 11, "Cb": 11}


def akord(n):
    """"Fm/C" → (klasy dźwięków, klasa basu)."""
    a, _, b = n.partition("/")
    p = a[:2] if a[1:2] in ("#", "b") else a[:1]
    return tuple((KL_[p] + i) % 12 for i in AK[a[len(p):]]), KL_[b or p]


class Odc:
    """Odcinek muzyki: kotwice [(uderzenie, sekunda filmu), …]; między nimi tempo równe."""

    def __init__(self, O, kotwice):
        self.O, self.b, self.s = O, [k[0] for k in kotwice], [k[1] for k in kotwice]

    def t(self, b):
        B, S = self.b, self.s
        i = min(max(0, sum(x <= b for x in B) - 1), len(B) - 2)
        return S[i] + (b - B[i]) * (S[i + 1] - S[i]) / (B[i + 1] - B[i])

    def graj(self, ins, b, tekst, gl=0.55, leg=0.92, db=0.0, atak=None, rosnie=0.0):
        """Zapis: nuta[+nuta]:uderzenia[flagi]; flagi: ! akcent, ' krótko, ~ łączone, > cichnie, < wzbiera; - pauza, | kreska. ins: instrument albo kilka „vl fl”."""
        czes = [x for x in tekst.split() if x != "|"]
        ile = sum(float(x.split(":")[1].rstrip("!'~<>")) for x in czes)
        b0 = b
        for x in czes:
            n, d = x.split(":")
            fl = d[len(d.rstrip("!'~<>")):]
            d = float(d.rstrip("!'~<>"))
            if n != "-":
                skok = 0
                if n[0] == "^":
                    j = 2 if n[1] == "-" else 1
                    while n[j].isdigit():
                        j += 1
                    skok, n = int(n[1:j]), n[j:]
                g = gl + rosnie * (b - b0) / max(ile, 1e-6) + (0.16 if "!" in fl else 0) + (0.03 if (b % 1) < 0.01 else 0)
                dl = self.t(b + d * (0.45 if "'" in fl else 1.06 if "~" in fl else leg)) - self.t(b)
                for h in n.split("+"):
                    for i in ins.split():
                        self.O.nuta(i, self.t(b), midi(h) + skok, dl, min(1, max(0.05, g)), db=db, atak=atak, do=(g + 0.28) if "<" in fl else (g - 0.28) if ">" in fl else None)
            b += d
        return b

    def tlo(self, glosy, b, akordy, gl=0.4, bas=None, leg=1.03, srodek=62, wzb=None, db=0.0, pow_=0.0):
        """Plama akordowa: glosy = instrumenty od najniższego („va vl2 vl”), prowadzenie głosów najkrótszą drogą; bas = instrumenty basu i jego oktawa („cb:36 vc:48”)."""
        G = glosy.split()
        prz = None
        n_ = sum(a[1] for a in akordy)
        b0 = b
        for nazwa, d in akordy:
            kl, bk = akord(nazwa)
            kand = [m for m in range(srodek - 14, srodek + 17) if m % 12 in kl]
            naj = None
            for w in itertools.combinations(kand, len(G)):
                if max(y - x for x, y in zip(w, w[1:])) > 9 or min(y - x for x, y in zip(w, w[1:])) < 3:
                    continue
                brak = len(set(kl[:3]) - {m % 12 for m in w}) if len(G) >= 3 else 0
                kosz = (sum(abs(x - y) for x, y in zip(w, prz)) if prz else 2.0 * abs(sum(w) / len(w) - srodek)) + 9 * brak
                if naj is None or kosz < naj[0]:
                    naj = (kosz, w)
            prz = naj[1]
            g = gl + pow_ * (b - b0) / n_
            dl = self.t(b + d * leg) - self.t(b)
            for i, m in zip(G, prz):
                self.O.nuta(i, self.t(b), m, dl, g, db=db, do=None if wzb is None else g + wzb)
            for x in (bas or "").split():
                i, okt = x.split(":")
                okt = int(okt)
                self.O.nuta(i, self.t(b), okt + (bk - okt) % 12, dl, g + 0.04, db=db, do=None if wzb is None else g + wzb)
            b += d
        return b

    def gliss(self, ins, b0, b1, m0, m1, skala=range(12), gl=0.4, rosnie=0.0, db=0.0):
        """Przebieg po skali między dwiema wysokościami (harfa, flet, smyczki)."""
        m0, m1 = (midi(x) if isinstance(x, str) else x for x in (m0, m1))
        N = [m for m in range(min(m0, m1), max(m0, m1) + 1) if m % 12 in skala]
        N = N if m1 > m0 else N[::-1]
        for j, m in enumerate(N):
            b = b0 + (b1 - b0) * j / len(N)
            for i in ins.split():
                self.O.nuta(i, self.t(b), m, max(0.09, (self.t(b1) - self.t(b0)) / len(N)), gl + rosnie * j / len(N), luz=0.002, db=db)

    def bum(self, b, gl=0.7, kociol=None, stopa=True, talerz=None, db=0.0):
        t = self.t(b)
        if stopa:
            self.O.perk(STOPA.format(5 if gl > 0.6 else 3), t, gl, -5 + db)
        if kociol:
            self.O.nuta("timp", t, midi(kociol), 1.0, gl, db=db)
        if talerz:
            self.O.perk(TALERZ.format(talerz), t, gl, -15 + db, 0.2, -6)

    def werbel(self, b, ile, krok=0.25, gl=0.3, rosnie=0.0, db=-16):
        for j in range(ile):
            g = gl + rosnie * j / max(1, ile - 1) + (0.10 if j % 4 == 0 else 0)
            self.O.perk(WERBEL.format(3 if g < 0.5 else 5, 1 + j % 2), self.t(b + j * krok), g, db, 0.18)

MOL = (0, 2, 3, 5, 7, 8, 11)
sk = lambda pryma, s: [(pryma + x) % 12 for x in s]

# ---- tematy (w C; tr() przenosi) ----
PRZ1 = "C5:1! D5:.5' Eb5:.5' D5:1' -:.5 G4:.5' |"
PRZ2 = "C5:.5' D5:.5' Eb5:.5' F#5:.5' G5:1! -:.5 G4:.5' |"
ROD1 = "C5:1.5~ D5:.5~ E5:1~ D5:1~ |"
ROD2 = "A5:2~ G5:1~ E5:1~ |"


def q_b(q, t):
    """Odwrotność q.t: które to uderzenie."""
    lo, hi = q.b[0], q.b[-1]
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if q.t(m) < t else (lo, m)
    return lo


def odc_rodzina(O):
    """1:37 Liczy pieniądze; puk, puk; rodzina — ten sam motyw, ale w dur i od serca; złoto znika pod papierem i harmonia go zdradza."""
    z = lambda s: zd("mieszkac", s)
    q = Odc(O, [(0, z(0)), (1, z(0.62)), (2.5, z(1.42)), (4, z(2.28))])
    q.graj("vlp", 0, "D4:.5' G4:.5'", 0.42)
    q.graj("cbp", 0, "G2:.5'", 0.44)
    for s in (0.62, 0.84):
        O.perk(W + "varWood/wood_click3.wav", z(s), 0.5, -14, 0.3)
    for j, s in enumerate((1.42, 1.70, 1.94)):
        q.graj("vap vcp", q_b(q, z(s)), f"{('A3', 'C#4', 'E4')[j]}:.3'", 0.42)
    q = Odc(O, [(0, z(2.28)), (6, P0["zamiana"]), (14, P0["stol"]), (16, P0["zloto"]), (18, P0["macgregor"])])
    # wejście: flet i klarnet z harfą
    a = tr("C5:1.5~ D5:.5~ E5:1~ D5:1~ G5:1.9>", 2)
    q.graj("fl", 0, a, 0.46)
    q.graj("cl", 0, tr("C5:1.5~ D5:.5~ E5:1~ D5:1~ G4:1.9>", -10), 0.40)
    q.tlo("va vl2 vl2", 0, [("D", 2), ("A/C#", 2), ("Bm", 2)], 0.28, "vc:45", srodek=64)
    b = q_b(q, z(4.40))  # pałac odpada: zgrzyt pod spodem
    q.graj("fgs vcp", b, "G#2:.3! A2:.5'", 0.44)
    # kolejka na pomoście: pełne smyczki
    ak = [("D", 2), ("A/C#", 2), ("G", 2), ("D/F#", 2)]
    q.graj("vl", 6, tr(ROD1 + " " + ROD2, 2), 0.60)
    q.graj("svl", 6, tr(ROD1 + " " + ROD2, 2), 0.40)
    q.graj("vl2", 6, "F#4:2~ E4:2~ G4:2~ A4:2~", 0.46)
    q.graj("va", 6, "A3:2~ A3:2~ B3:2~ D4:2~", 0.46)
    q.graj("vc", 6, "D3:2~ C#3:2~ G2:2~ F#2:2~", 0.52)
    q.graj("cb", 6, "D2:2~ C#2:2~ G1:2~ F#1:2~", 0.50)
    q.graj("hn", 6, "A3:1~ D4:1~ C#4:2~ D4:1~ G4:1~ F#4:1~ A4:1>", 0.46)
    for i, (nz, d) in enumerate(ak + [("Em", 1), ("A7", 1)]):
        N = (("D3", "A3", "D4", "F#4"), ("C#3", "A3", "C#4", "E4"), ("G2", "D3", "B3", "D4"), ("F#2", "D3", "A3", "D4"), ("E3", "B3", "E4", "G4"), ("A2", "E3", "C#4", "G4"))[i]
        b0 = 6 + 2 * i if i < 4 else 10 + i
        for j in range(round(d * 2)):
            q.graj("hp", b0 + j * 0.5, f"{N[j % 4]}:.5", 0.38)
    for j, s in enumerate((3.04, 3.52, 3.90)):  # złoto: ojciec, matka, dziecko
        q.graj("gl", q_b(q, zd("zamiana", s)), f"{('A5', 'F#6', 'D6')[j]}:.5", 0.34 - 0.03 * j)
    # stół: papier zakrywa złoto
    q.graj("vl", 14, "G5:1~ F#5:1~", 0.50)
    q.graj("vl2 va", 14, "B3:1~ C#4:1~", 0.42)
    q.graj("vc", 14, "E3:1~ A2:1~", 0.48)
    q.graj("vlp", 14, "E5:.5' D5:.5' C#5:.5' A4:.5'", 0.38)
    q.graj("vl", 16, "D5:1.9>", 0.44)
    q.graj("vl2 va", 16, "F4:1.9>", 0.36)
    q.graj("vc cb", 16, "Bb2:1.9>", 0.46)
    q.graj("hp", 16, "Bb2+F3+D4:1", 0.36)


def odc_kapelusz(O):
    """1:52 Tu byś przestał: róg solo, prawie cisza; rękawiczka — serce w kotle; kapelusz na głowie i przekręt w pełnej orkiestrze; statek odbija."""
    m, r, k = P0["macgregor"], P0["rekawiczka"], zd("kapelusz", 3.12)
    q = Odc(O, [(0, m), (1, r), (2, k), (10, zd("kapelusz", 7.60)), (14, P0["brzeg"])])
    O.nuta("vl", m + 0.1, 81, r - m + 1.2, 0.14, atak=0.5)
    for t, n, d in ((m + 0.45, "A3", 0.55), (zd("macgregor", 0.90), "D4", 0.62), (zd("macgregor", 1.46), "E4", 0.4), (r - 0.24, "F4", 0.5), (r + 0.24, "E4", 1.0)):
        O.nuta("hn", t, midi(n), d, 0.42, do=0.36)
    O.nuta("cb", r, midi("D2"), k - r, 0.30, do=0.66)
    O.nuta("vct", r, midi("Bb2"), k - r, 0.26, do=0.68)
    O.nuta("vat", r, midi("D4"), k - r, 0.22, do=0.66)
    for t, g in ((r + 0.02, 0.34), (r + 0.24, 0.26), (r + 0.78, 0.46), (r + 1.0, 0.38)):  # dłoń na rondzie
        O.nuta("timp", t, 50, 0.5, g)
    O.nuta("timr", r + 1.0, 50, k - r - 1.0, 0.36, do=0.84)
    O.perk(WZBIERA["s"], k, 0.74, -12, 0.2, -6, szczyt=True)
    # pełna orkiestra, d-moll
    q.bum(2, 0.94, "D3", talerz="ff")
    A = tr(PRZ1 + " " + PRZ2, 2)
    q.graj("tp", 2, A, 0.70)
    q.graj("vl", 2, tr(PRZ1 + " " + PRZ2, 14), 0.62)
    q.graj("vl2 hn", 2, tr(PRZ1 + " " + PRZ2, -10), 0.66)
    q.graj("tbs", 2, "D3+A3:.5! -:.5 D3+A3:.5! -:.5 C#3+A3:.5! -:.5 C#3+A3:.5! -:.5 D3+A3:.5! -:.5 D3+A3:.5! -:.5 E3+A3:.5! -:.5 C#3+A3:.5! -:.5", 0.64)
    q.graj("tus cbp cbs", 2, "D2:1! D2:1 A1:1! A1:1 D2:1! F2:1 A1:1! A1:1", 0.66)
    q.graj("vcs vas", 2, " ".join(f"{n}:.25 A3:.25 {n}:.25 A3:.25" for n in ("D3", "D3", "E3", "C#3", "D3", "F3", "E3", "C#3")), 0.50)
    for j in range(8):
        O.nuta("timp", q.t(2 + j), (50, 50, 45, 45, 50, 53, 45, 45)[j], 0.5, 0.58)
    q.werbel(2, 32, 0.25, 0.28)
    q.bum(8, 0.80, None, talerz="mf")
    # statek odbija: fala akordów i cięcie w pustkę
    q.tlo("va vl2 vl vl", 10, [("Bb", 1.5), ("Gm", 1), ("A7", 1.5)], 0.52, "vc:45 cb:33 tu:33", srodek=70, wzb=0.10, pow_=0.16)
    q.tlo("tb hn tp", 10, [("Bb", 1.5), ("Gm", 1), ("A7", 1.5)], 0.48, srodek=60, wzb=0.10, pow_=0.18)
    q.graj("hn", 10, "D4:1.5~ Bb3:.5~ D4:.5~ E4:1.4~", 0.56, rosnie=0.2)
    O.nuta("timr", q.t(10.5), 45, q.t(14) - q.t(10.5), 0.30, do=0.84)
    O.perk(WZBIERA["d"], q.t(14), 0.72, -13, 0.2, -6, szczyt=True, dl=None)
    q.gliss("hp", 12.2, 14, "A2", "A6", sk(2, MOL), 0.40, 0.2)


def odc_brzeg(O):
    """2:02 Pusty brzeg: jeden wysoki dźwięk; obój zaczyna temat rodziny w dur i tercja mu opada."""
    a = P0["brzeg"]
    z = lambda s: zd("brzeg", s)
    O.nuta("vl", a + 0.35, 86, 5.0, 0.16, atak=0.9, do=0.10)
    O.nuta("hp", a + 0.35, midi("D3"), 2, 0.34)
    for t, n, d, g in ((a + 0.62, "D5", 0.98, 0.42), (a + 1.56, "E5", 0.34, 0.40), (a + 1.90, "F#5", 0.86, 0.44), (a + 2.74, "E5", 1.0, 0.38), (z(4.0), "F5", 0.72, 0.40), (z(4.72), "E5", 0.60, 0.38), (z(5.32), "D5", 1.7, 0.36)):
        O.nuta("ob", t, midi(n), d, g, do=g - 0.06)
    for i, n, t, d in (("va", "Bb3", z(4.0), 1.35), ("vl2", "D4", z(4.0), 1.35), ("vc", "G2", z(4.0), 1.35), ("va", "Bb3", z(5.32), 3.1), ("vl2", "F4", z(5.32), 3.1), ("vc", "D3", z(5.32), 3.1), ("cb", "D2", z(5.32), 3.1)):
        O.nuta(i, t, midi(n), d, 0.30, atak=0.3, do=0.20 if d > 2 else None)
    for s in (2.1, 3.0):  # nie ma opery, są drzewa
        O.nuta("hp", z(s), midi("A4") if s < 2.5 else midi("D4"), 1, 0.26)
    O.nuta("timp", z(6.5), 50, 1, 0.26)
    O.nuta("vcp", z(6.5), midi("D2"), 1, 0.40)


def odc_czekaja(O):
    """2:11 Temat rodziny w moll na wiolonczelach; pozytywka w namiocie; świece gasną i z każdą milknie głos."""
    a = P0["czekaja"]
    q = Odc(O, [(0, a), (12, P0["prawda"])])
    q.graj("vc", 0, "D4:1.5~ E4:.5~ F4:1~ E4:1~ | A4:2~ F4:1~ D4:1~ | Bb3:1.5~ C4:.5~ D4:1~ F4:1>", 0.56)
    G = [zd("swiece", s) for s in (8.30, 8.92, 9.52)]
    kon = [q_b(q, t) for t in G]
    for i, tx in (("va", "A3:2~ A3:2~ C4:2~ A3:2~ G3:2~"), ("vl2", "D4:2~ C#4:2~ F4:2~ D4:2~ D4:2~"), ("cb", "D2:2~ C#2:2~ F2:2~ D2:2~ G1:2~")):
        q.graj(i, 0, tx, 0.32)
    q.graj("vl2", 10, f"D4:{kon[0] - 10:.3f}>", 0.28, leg=1)
    q.graj("va", 10, f"Bb3:{kon[1] - 10:.3f}>", 0.28, leg=1)
    q.graj("cb", 10, f"G1:{kon[2] - 10:.3f}>", 0.30, leg=1)
    for j in range(4):  # cztery namioty
        q.graj("vap", q_b(q, zd("czekaja", (2.10, 2.50, 2.90, 3.30)[j])), f"{('D4', 'E4', 'F4', 'A4')[j]}:.4'", 0.28)
    # cień opery na płótnie: pozytywka
    b = q_b(q, P0["namiot"] + 0.15)
    q.graj("gl", b, "A5:.55 G5:.18 A5:.18 C6:.45 F6:.6", 0.28)
    q.graj("hp", b, "F4+A4:1", 0.20)
    for t, n in zip(G, ("A5", "F5", "D5")):
        O.nuta("hp", t, midi(n), 1, 0.30)


def odc_prawda(O):
    """2:21 Żagiel: smyczki chcą wrócić do dur, aż urzędnik składa mapę i wszystko milknie na raz."""
    z = lambda s: zd("prawda", s)
    q = Odc(O, [(0, z(0)), (4, z(3.40)), (6, z(5.06)), (7.5, z(6.10)), (10, z(8.3))])
    q.graj("vl", 0, "D5:1.5~ E5:.5~ F5:1~ G5:1~ A5:1.95<", 0.38, rosnie=0.14)
    q.graj("vl2", 0, "F4:2~ G4:2~ A4:1.95", 0.34, rosnie=0.14)
    q.graj("va", 0, "D4:2~ C4:1~ E4:1~ F4:1.95", 0.34, rosnie=0.14)
    q.graj("vc", 0, "Bb2:2~ C3:2~ F3:1.95", 0.38, rosnie=0.14)
    q.graj("cb", 0, "Bb1:2~ C2:2~ F2:1.95", 0.36, rosnie=0.12)
    q.graj("hn", 2, "G3:1~ C4:1~ C4:1.95", 0.36, rosnie=0.1)
    q.graj("hp", 4, "F3:.25 C4:.25 F4:.25 A4:.25 C5:.25 F5:.25 A5:.4", 0.32)
    q.graj("hp", 6.02, "G#2:1", 0.30)
    q.graj("vc", 7.5, "F4:.8~ E4:.7~ D4:.95>", 0.40)
    q.graj("va", 8.3, "A3:1.6>", 0.24)
    q.graj("cb", 9, "D2:1.2>", 0.28)


def odc_ofiary(O):
    """2:29 Walizki: prawie nic. Nuta pod spodem i cztery dźwięki fortepianu, potem jeden."""
    a = P0["ofiary"]
    O.nuta("cb", a - 0.1, midi("D2"), 4.2, 0.18, atak=0.6, do=0.14)
    O.nuta("vc", a + 3.9, midi("D2"), 3.4, 0.16, atak=0.9, do=0.08)
    for t, n, d, g in ((0.55, "D4", 1.1, 0.34), (1.60, "E4", 0.75, 0.30), (2.35, "F4", 1.1, 0.32), (3.45, "E4", 2.0, 0.26), (5.9, "A3", 2.0, 0.26), (5.9, "D3", 2.0, 0.24)):
        O.nuta("fn", a + t, midi(n), d, g)


def odc_flota(O):
    """2:37 Pięć statków płynie dalej: niskie ostinato i kocioł; okręt staje w poprzek — rogi; zawracają i puls gaśnie."""
    z = lambda s: zd("flota", s)
    q = Odc(O, [(0, z(0)), (5, z(2.70)), (8, z(4.30)), (12, z(6.8))])
    q.graj("vcs", 0, "D3:.5! D3:.5 F3:.5 D3:.5 E3:.5! D3:.5 C#3:.5 D3:.5 D3:.5! D3:.5", 0.44, rosnie=0.10)
    q.graj("vcs", 5, "D3:.5! D3:.5 F3:.5 D3:.5 Bb3:.5! D3:.5", 0.54, rosnie=0.10)
    q.graj("vcs", 8, "G2:.5! G2:.5 D3:.5 G2:.5 A2:.5! A2:.5 C#3:.5 A2:.5", 0.50, rosnie=-0.28)
    q.graj("cbs", 0, "D2:1! D2:1 D2:1 D2:1 D2:1 Bb1:1! Bb1:1 Bb1:1 G1:1! G1:1 A1:1 A1:1", 0.48)
    for b in (0, 0.5, 2, 2.5, 4, 4.5, 6, 6.5):
        O.nuta("timp", q.t(b), 50 if b < 5 else 46, 0.5, 0.40 if b % 1 == 0 else 0.28)
    q.graj("hn", 5, "D4:1~ F4:1~ G4:1~ A4:1.8>", 0.56)
    q.graj("tb", 5, "F3+Bb3:2.9~ G3+D4:1.9>", 0.44)
    q.graj("vat", 5, "D4+F4:2.9 D4+E4:1.9>", 0.34)
    q.bum(5, 0.56, "Bb2")
    q.bum(8, 0.60, "G2")
    for j in range(4):  # statki stają jeden po drugim
        q.graj("hn", 10 + 0.5 * j, f"{('E4', 'D4', 'C#4', 'A3')[j]}:.5", 0.42 - 0.06 * j)


def odc_hymn(O):
    """2:44 Ocaleni bronią oszusta: motyw przekrętu jako hymn na blachę i organy, pięknie i fałszywie; potem wstyd na wiolonczelach."""
    q = Odc(O, [(0, P0["bronia"]), (3, P0["podpisy"]), (6, P0["portret"]), (12, P0["wstyd"]), (19, P0["powoz"])])
    ak = [("Gm", 1), ("Bb", 2), ("F/A", 1), ("Gm", 1), ("Eb", 1), ("Bb/F", 2), ("Eb", 1), ("F", 1), ("Gm", 2)]
    mel = "D4:1~ F4:1~ Bb4:1~ | C5:1~ D5:1~ Eb5:1~ | D5:1~ F5:1~ Eb5:1~ C5:1~ Bb4:1.9>"
    q.graj("hn", 0, mel, 0.44, rosnie=0.16)
    q.graj("vl2", 3, "C5:1~ D5:1~ Eb5:1~ | D5:1~ F5:1~ Eb5:1~ C5:1~ Bb4:1.9>", 0.36, rosnie=0.14)
    q.tlo("tb tb hn", 0, ak, 0.38, "tu:33 cb:33", srodek=57, pow_=0.12)
    q.tlo("org org org", 0, ak, 0.34, "orgp:33", srodek=60, db=-4)
    from u_nowe2 import PODP
    for j, s in enumerate(PODP[:6]):  # sześć podpisów
        O.nuta("hp", zd("podpisy", s), midi(("C5", "D5", "F5", "Eb5", "G5", "Bb5")[j]), 1, 0.30)
    for s in (5.10, 5.96, 6.82):  # gazety się odbijają
        O.nuta("timp", zd("portret", s), 46, 0.5, 0.34)
    # wstyd
    q.graj("vc", 12, "G3:1.5~ A3:.5~ Bb3:1~ A3:1~ | D4:1.5~ C4:.5~ Bb3:1>", 0.50)
    q.graj("va", 12, "D4:2~ D4:2~ G4:2.9>", 0.26)
    q.graj("vl2", 12, "G4:2~ F#4:2~ Bb4:2.9>", 0.24)
    q.graj("cb", 12, "G2:2~ F#2:2~ Eb2:2.9>", 0.30)


# ---- akt I i epilog: skład kameralny ----
class Akt(Odc):
    """Jeden długi utwór w równym tempie: takty 4/4 liczone od zera, grany składem kameralnym."""

    # linia kontrabasu: (uderzenie, długość, stopień); stopnie: pryma 1, 5 pod prymą, motyw przekrętu 1-2-3-2, prowadzący do następnego akordu „>”
    BAS = {"motyw": ((0, 1.1, "1"), (1.5, .4, "5"), (2, .4, "1"), (2.5, .4, "2"), (3, .45, "3"), (3.5, .4, "2")), "odp": ((0, 1.1, "1"), (1.5, .4, "5"), (2.5, .4, "4#"), (3, .4, "5"), (3.5, .4, ">")),
           "rzadko": ((0, 1.5, "1"), (2.5, .4, "5"), (3.5, .4, ">")), "pol": ((0, 1.8, "1"), (2, 1.5, "5")), "krok": ((0, .8, "1"), (1, .8, "3"), (2, .8, "5"), (3, .8, ">")), "raz": ((0, 2.2, "1"),)}

    def bas(self, takt, akordy, wzor, gl=0.55, ins="kb"):
        """akordy i wzory po jednym na takt, rozdzielone spacją; następny akord wyznacza nutę prowadzącą."""
        A, Z = akordy.split(), wzor.split()
        for i, a in enumerate(A):
            kl, r = akord(a)
            lo = 31 + (r - 31) % 12
            nizej, wyzej = max(m for m in range(lo - 9, lo - 2) if m % 12 in kl), min(m for m in range(lo + 2, lo + 8) if m % 12 in kl)
            nast = 31 + (akord(A[i + 1])[1] - 31) % 12 if i + 1 < len(A) else lo
            for b, d, st in self.BAS[Z[i % len(Z)]]:
                m = {"1": lo, "2": next(m for m in range(lo + 1, lo + 4) if m % 12 in sk(0, (0, 2, 3, 5, 7, 8, 10))), "3": wyzej, "4#": nizej - 1, "5": nizej, ">": nast - 1 if nast > 31 else nast + 1}[st]
                self.O.nuta(ins, self.t(4 * (takt + i) + b), m if m >= 27 else m + 12, self.t(4 * (takt + i) + b + d) - self.t(4 * (takt + i) + b), gl + (0.07 if b == 0 else 0))

    def zegar(self, takt, akordy, ins="alp", gl=0.34, kiedy=(0.5, 1.5, 2.5, 3.5), okt=55):
        """Ciche dwudźwięki między uderzeniami: trzymają ruch, a nie zajmują pasma głosu."""
        for i, a in enumerate(akordy.split()):
            kl = [okt + (k - okt) % 12 for k in akord(a)[0]]
            for j, b in enumerate(kiedy):
                for m in sorted(kl[:3])[:2] if j % 2 == 0 else sorted(kl[:3])[1:]:
                    self.O.nuta(ins, self.t(4 * (takt + i) + b), m, 0.22, gl + (0.05 if j == 1 else 0))

    def akordy(self, b, lista, ins="pn", gl=0.36, okt=48, bas=None):
        """[(akord, ile uderzeń)]: jedno uderzenie, niech wybrzmi."""
        for a, d in lista:
            kl, r = akord(a)
            t, dl = self.t(b), self.t(b + d) - self.t(b)
            for j, m in enumerate(sorted(okt + (k - okt) % 12 for k in kl[:4])):
                self.O.nuta(ins, t + 0.008 * j, m, dl, gl)
            if bas:
                self.O.nuta(bas, t, 24 + r + (12 if r < 4 else 0), dl, gl + 0.04)
            b += d

    def miotelki(self, b0, b1, w=3, db=-23):
        """Pociągnięcie co takt, lekkie dotknięcia na 2 i 4, czasem szesnastka przed czwórką."""
        for b in range(b0, b1):
            if b % 4 == 0:
                self.O.miot(self.t(b), db=db - 3, rodzaj="snare_stir", dl=self.t(b + 1.6) - self.t(b))
            if b % 2:
                self.O.miot(self.t(b), w, db)
            if b % 8 == 6:
                self.O.miot(self.t(b + 0.75), max(1, w - 2), db - 5)

    def luk(self, b0, glosy, d, gl=0.28, do=None, atak=0.5):
        """Długie ciche dźwięki smyczków: „wca:F3 ala:C4”."""
        for g in glosy.split():
            i, n = g.split(":")
            self.O.nuta(i, self.t(b0), midi(n), self.t(b0 + d) - self.t(b0), gl, atak=atak, do=do)


def akt_przekret(O):
    """0:00–1:37 Budowa przekrętu: jeden utwór w c-moll, ok. 106 na minutę. Motyw G–C–D–Es–D siedzi w kontrabasie, reszta dochodzi warstwami i odpada, kiedy obraz wstrzymuje oddech."""
    q = Akt(O, [(0, 0.0), (28, P0["stawka"]), (60, P0["glupcy"]), (100, zd("przewodnik", 0.46)), (144, P0["bank"]), (172, P0["mieszkac"])])
    u = lambda k, s=0.0: q_b(q, zd(k, s))
    # 0:00 hak: bas, klawesyn, filc; przy klapsie w komara wszystko milknie
    q.akordy(0, [("Cm", 3.5)], "pn", 0.44, 48, "pn")
    q.bas(0, "Cm Cm", "motyw odp", 0.60)
    q.graj("lut", 1, "G4:.5' -:.5 Eb4:.5' -:2 C4:.5' | -:.5 G4:.5' -:.5 C5:.5' -:.5", 0.42)
    q.graj("wcp", 6.5, "F#3:.4 G3:.5", 0.44)
    q.graj("kb", 8, "C2:.9", 0.60)
    q.graj("pn", 9, "C2+G2:1.4", 0.40)
    q.graj("lut", u("zap_idea", 6.02), "G4:.4'", 0.34)
    # 0:07 Londyn: filc i wiolonczela, prawie bez ruchu
    b = u("budzisz", 1.86)
    q.graj("ala ska", 12.4, "G4:3.2<", 0.20, atak=0.8)
    q.graj("kb", b, "C2:2.5", 0.58)
    q.graj("pn", b, "C2+C3:3", 0.42)
    for i, (nz, m) in enumerate((("C3 G3 Eb4 G3 C4 G3", 0), ("Ab2 Eb3 C4 Eb3 G3 Eb3", 4), ("F2 C3 Ab3 C3", 8), ("G2 D3 B3 D3", 10))):
        for j, n in enumerate(nz.split()):
            q.graj("pn", 16 + m + 0.5 + j * (0.5 if i < 2 else 0.45), f"{n}:{1.2 if m < 8 else 0.5}", 0.34 + 0.05 * (j == 2))
    q.graj("wca", 16.5, "G3:.5~ C4:1~ Eb4:1.5~ D4:.5~ C4:1.5~ Ab3:2~ Bb3:.5~ C4:1~ Ab3:1~ B3:1~ G3:.7>", 0.46, atak=0.12)
    q.graj("kb", 20, "Ab1:2.4 -:1.6 F1:1.8 G1:1.5", 0.50)
    # 0:16 stawka: ruszają ósemki, suma rośnie, akord na £200,000
    q.bas(7, "Cm", "motyw", 0.56)
    q.graj("kb", 32, "G1:1.3", 0.54)
    q.zegar(7, "Cm", "alp", 0.36)
    q.graj("lut", 28, "C4:.25' -:.75 D4:.25' -:.75 Eb4:.25' -:.75 F4:.25' -:.25 F#4:.25' -:.25", 0.40)
    b = u("stawka", 3.2)
    q.graj("lut alp", 32, "G4:.25' -:.25 G4:.25' -:.25 Ab4:.25'", 0.40)
    q.akordy(b, [("Ab/C", 2.4)], "pn", 0.50, 51, "pn")
    q.akordy(b, [("Ab", 2.0)], "kl", 0.46, 60)
    q.graj("kb", b, "C2:2", 0.66)
    # 0:20 rodzina w zapowiedzi: ta sama melodia, którą potem gra cała orkiestra, tu na jednej wiolonczeli
    q.graj("wca", 36.5, "Eb3:1.3~ F3:.5~ G3:1~ F3:1~ Bb3:1.6~ G3:1.6>", 0.42, atak=0.12)
    q.akordy(36.5, [("Eb", 2), ("Bb/D", 2), ("Cm", 2)], "pn", 0.34, 51, "pn")
    q.graj("kb", 36.5, "Eb2:1.8 -:.2 D2:1.8 -:.2 C2:1.8", 0.48)
    q.luk(43.6, "wca:F2 ala:Ab3", 4.0, 0.24, 0.16)  # mgła
    q.graj("lut", 45, "C5:.4' -:.6 B4:.4'", 0.30)
    # 0:27 pytanie: motyw sam w basie; mapa pęka i zostaje dziura
    q.bas(12, "Cm", "motyw", 0.58)
    q.zegar(12, "Cm", "lut", 0.32, (0.5, 1.5, 2.5))
    b = u("pytanie", 2.56)
    q.graj("pn", b, "F#2+C3:3.5", 0.46)
    q.graj("kb", b, "F#1:1.5", 0.58)
    for j, n in enumerate(("C4", "Eb4", "F#4")):
        q.graj("alp", b + 1.5 + 0.75 * j, f"{n}:.4'", 0.38)
    q.graj("kb", 56, "G1:.8 A1:.8 B1:.8", 0.50, rosnie=0.1)
    q.zegar(14, "G7", "alp", 0.32, (0.5, 1.5, 2.5))
    # 0:34 ostrożni ludzie: wchodzą miotełki, przekręt idzie własnym krokiem
    q.bas(15, "Cm Cm/Eb Fm G7", "motyw odp rzadko odp", 0.58)
    q.zegar(15, "Cm Cm Fm G7", "alp", 0.34)
    q.miotelki(61, 76, 3, -24)
    q.graj("lut", 61, "G4:.25' Eb4:.25' -:1.5 C5:.25' -:3.25 G4:.25' F#4:.25' G4:.25' -:3.25 Ab4:.25' F4:.25' -:2.5 B4:.25' D5:.25'", 0.38)
    q.graj("pn", 64, "Eb2+Eb3:3 -:1 F2+F3:3", 0.34)
    q.graj("skp", 72.6, "G4:.4' C5:.4' D5:.4' Eb5:.4' D5:.5'", 0.42)  # przerwa lektora: motyw na wierzchu
    # 0:42 król: klawesyn po dworsku, kropkowany rytm, bas połówkami
    q.bas(19, "Ab Eb/G Fm G", "pol pol pol rzadko", 0.52)
    for b, a in ((76, "Ab"), (80, "Eb/G"), (84, "Fm"), (88, "G")):
        q.akordy(b, [(a, 0.7)], "kl", 0.40, 58)
        q.akordy(b + 0.75, [(a, 0.2)], "kl", 0.30, 58)
        q.akordy(b + 1, [(a, 1.6)], "kl", 0.42, 58)
    q.graj("lut", 79, "C4:.25' Db4:.25' D4:.25' -:.25 | -:3 Bb3:.25' B3:.25' C4:.25' -:.25 | -:3 Ab3:.25' G3:.25' F3:.25'", 0.34)
    q.miotelki(77, 91, 2, -27)
    q.graj("pn", u("krol", 4.70), "F1+F2:2", 0.50)  # pieczęć
    # 0:52 dżungla: puls znika, tabliczka tonie razem z basem
    b = u("dzungla", 0.86)
    q.graj("kb", b, "F2:.45 E2:.45 Eb2:.45 D2:.45 Db2:1.2", 0.52, rosnie=-0.14)
    q.luk(92, "wca:Ab2 ala:F3", 7.4, 0.22, 0.34, 1.0)
    q.luk(b + 2, "kba:Db2", 97.4 - b, 0.24, 0.36, 0.5)
    for x, n in ((95.2, "C5"), (95.75, "Db5"), (97.3, "B4"), (97.6, "C5"), (98.6, "Gb4")):
        q.graj("lut", x, f"{n}:.2'", 0.30)
    # 0:56 kłamstwa jedno po drugim: pełny krok, motyw w basie i oktawę wyżej na wiolonczeli
    q.bas(25, "Cm Cm Eb Ab Cm Fm", "motyw odp rzadko pol motyw rzadko", 0.62)
    q.graj("pn", 100, "C2+C3:3.4", 0.46)
    q.graj("wcp", 100, "C3:1.1 -:.4 G2:.4' C3:.5' D3:.5' Eb3:.5' D3:.5'", 0.46)
    q.zegar(25, "Cm Cm", "alp", 0.38)
    q.graj("lut", 101, "G4:.25' -:.25 G4:.25' -:1.25 C5:.25' B4:.25' -:2.5 Eb5:.25' D5:.25' C5:.25' -:.25", 0.40)
    q.miotelki(101, 143, 4, -23)
    for b, a, d in ((108, "Eb", 3.6), (112, "Ab", 1.8), (114, "Bb7", 2)):  # opera z papieru: kwartet na chwilę gra poważnie
        q.akordy(b, [(a, d)], "kl", 0.36, 58)
    q.graj("wca", 108, "G3:3.8~ Ab3:1.9~ F3:1.9>", 0.34, atak=0.25)
    q.graj("ala", 108, "Bb3:3.8~ C4:1.9~ D4:1.9>", 0.30, atak=0.25)
    q.graj("ska", 108, "Eb4:3.8~ Eb4:1.9~ F4:1.9>", 0.26, atak=0.3)
    q.graj("wcp", 116, "C3:1.1 -:.4 G2:.4' C3:.5' D3:.5' Eb3:.5' D3:.5'", 0.46)  # szewc i prasa
    q.zegar(29, "Cm Fm", "alp", 0.38)
    q.graj("lut", 120, " ".join(f"{n}:.25'" for n in "F3 C4 F3 C4 F3 C4 Ab3 C4 F3 C4 F3 C4 G3 B3 G3 D4".split()), 0.36)
    q.bas(31, "Ab Eb/G", "pol pol", 0.54)  # ambasada
    q.bas(33, "F7/A", "rzadko", 0.56)
    q.graj("kl", 125, "C5:.5' Bb4:.5' Ab4:.5' G4:.5' Ab4:1' -:1 | Bb4:.5' Ab4:.5' G4:.5' F4:.5' G4:1'", 0.34)
    q.zegar(31, "Ab Eb F7", "alp", 0.32, (1, 3))
    b = u("ambasada", 7.60)
    q.akordy(b, [("Eb/G", 1.5)], "pn", 0.44, 51, "pn")  # order
    # 1:16 cena rośnie: bas wspina się półtonami do drzwi banku i urywa się przed nimi
    for j, n in enumerate("G1 Ab1 A1 Bb1 B1 C2 Db2 D2 Eb2 E2 F2 F#2 G2 G2 G2".split()):
        q.graj("kb", 136 + j * 0.5, f"{n}:.42", 0.50 + 0.015 * j)
        if j % 2 == 0:
            q.graj("wcp", 136 + j * 0.5, tr(f"{n}:.42", 12), 0.40 + 0.015 * j)
    for j, n in enumerate("B3 C4 C4 Db4 D4 Eb4 E4 F4 F#4 G4 Ab4 A4 B4 B4".split()):
        q.graj("alp lut" if j % 2 else "alp", 136.5 + j * 0.5, f"{n}:.2'", 0.34 + 0.012 * j)
    q.graj("kl", u("drozej", 1.98), "G4+G5:.6'", 0.38)
    # 1:21 bank: powaga, połówki, klawesyn i smyczki; motyw czeka pod spodem
    q.akordy(144, [("Eb", 3.5), ("Bb/D", 3.8), ("Cm", 3.8)], "pn", 0.46, 51, "pn")
    q.akordy(144, [("Eb", 3.5), ("Bb/D", 3.8)], "kl", 0.42, 58)
    q.bas(36, "Eb Bb/D Cm", "pol pol rzadko", 0.58)
    q.graj("wca", 144, "Bb2:1~ Eb3:1~ G3:1.8~ | F3:1~ D3:1~ Bb2:1.8~", 0.40, atak=0.1)
    q.graj("ala", 144, "G3:3.8~ F3:3.8>", 0.28, atak=0.25)
    for j, n in enumerate("C4 D4 Eb4 F4 G4 Ab4".split()):  # licznik obligacji
        q.graj("lut", u("bank", 3.72) + 0.35 * j, f"{n}:.2'", 0.34 + 0.02 * j)
    q.akordy(u("bank", 4.98), [("Cm", 2)], "kl", 0.42, 62)
    q.graj("lut", u("bank", 5.66), "G4:.5' -:.25 Eb4:.5'", 0.34)
    # 1:29 nowe kraje: motyw rusza znowu, każda flaga to jeden akord wyżej, ostatnia spada razem z basem
    q.bas(39, "G7 Cm", "odp motyw", 0.56)
    q.miotelki(157, 166, 3, -24)
    for j, s in enumerate((1.06, 1.48, 1.90, 2.26, 2.62)):
        q.akordy(u("polowa", s), [(("Cm", "Fm", "G", "Ab", "Bb")[j], 0.3)], "lut", 0.38 + 0.02 * j, 55 + 2 * j)
    q.zegar(41, "Fm", "alp", 0.34, (0.5, 1.5))
    q.graj("kb", 164, "F1:2.7", 0.54)
    q.graj("pn", 156, "G2+B3:3.6", 0.36)
    b = u("polowa", 4.76)
    q.graj("kb", b, "C2:.5 B1:.5 Bb1:.5 A1:.5 Ab1:.7", 0.54, rosnie=-0.1)
    q.graj("pn", b, "G3+C4+Eb4:2.4", 0.40)
    q.graj("wcp", u("polowa", 5.74) + 0.3, "D3:.4' -:.35 G2:2.2", 0.46)
    q.graj("pn", u("polowa", 5.74) + 1.1, "G2+D3:2.4", 0.40)  # wybrzmiewa do wejścia rodziny


def akt_epilog(O):
    """2:58–3:54 Epilog: ten sam motyw, 96 na minutę, sucho i z kamienną twarzą; w Paryżu staccato, przy lupach skradane pizzicato, na końcu motyw bez ostatniej nuty."""
    q = Akt(O, [(0, P0["powoz"]), (28, P0["odpowiedz"]), (48, P0["pogrzeb"]), (68, zd("kanapa", 0.62) + 0.35), (89, CALY)])
    u = lambda k, s=0.0: q_b(q, zd(k, s))
    # Paryż: ta sama sztuczka drugi raz
    q.bas(0, "Cm Fm", "motyw rzadko", 0.58)
    q.graj("pn", 0, "C2+C3:3", 0.42)
    for b0, a in ((0, "C4+Eb4"), (4, "C4+F4")):
        x, y = a.split("+")
        q.graj("vas", b0 + 1, f"{x}:.25' {x}:.25' -:1.5 {x}:.25'", 0.30)
        q.graj("sks", b0 + 1, f"{tr(y, 12)}:.25' -:1.75 {tr(y, 12)}:.25'", 0.28)
    q.miotelki(1, 8, 3, -24)
    q.graj("lut", 3, "G4:.25' C5:.25' D5:.25' Eb5:.25' | D5:.4' -:2 C5:.25' Ab4:.25'", 0.36)
    b = u("paryz", 4.96)  # kolejka zastyga przy pytaniu o paszporty
    q.graj("pn", b, "B1+F2+B2:1.5", 0.42)
    q.graj("lut", u("paryz", 5.60) + 0.2, "B3:.25' -:.25 C4:.25' -:.25 D4:.25' -:.25 F4:.5'", 0.32, rosnie=0.06)
    q.bas(3, "G7", "odp", 0.50)
    # urzędnik: tykanie, kontrabas smyczkiem i wiolonczela, która co uderzenie podejrzewa o pół tonu więcej
    q.luk(16, "kba:G1", 9, 0.24, 0.42, 1.2)
    st = u("pieczatka", 6.90)
    N = "G2 Ab2 A2 Bb2 B2 C3 Db3 D3 Eb3 E3 F3".split()
    for j, n in enumerate(N):
        q.graj("wcp", st - len(N) + j, f"{n}:.45", 0.36 + 0.022 * j)
        q.graj("alp", st - len(N) + j + 0.5, f"{'G3' if j % 2 else 'B3'}:.2'", 0.26 + 0.016 * j)
    q.graj("kb", st, "G1:.5", 0.80)
    q.graj("wcp", st, "G2:.5", 0.78)  # NON
    q.graj("pn", st, "G1+G2+B2+F3:.6", 0.66)
    q.graj("kl", st, "B3+D4+F4+G4:.5'", 0.56)
    q.graj("pn", u("pieczatka", 8.0), "G2:1.5", 0.32)
    # odpowiedź: skradane pizzicato przy lupach
    for j in range(23):
        q.graj("alp" if j % 2 else "wcp", 28 + 0.5 * j, ("G3:.3'" if j % 4 == 1 else "Eb4:.3'") if j % 2 else ("C3:.35'" if j % 4 == 0 else "G2:.35'"), 0.36 + 0.004 * j)
    q.bas(7, "Cm Cm Cm", "raz raz raz", 0.46)
    for j, (s, a) in enumerate(((3.90, "C5+Eb5+G5"), (5.02, "D5+F#5+A5"), (6.14, "D5+G5+B5"))):  # cena, bank, umowa
        q.graj("skp", u("odpowiedz", s), f"{a}:.4'", 0.40 + 0.03 * j)
        q.graj("lut", u("odpowiedz", s), f"{tr(a, -12).replace('+^-12', '+')}:.5", 0.34)
    from u_nowe2 import GDZIE, RZ_N
    for i in range(RZ_N):  # każdy wskazuje następnego
        t, n = zd("rzad", GDZIE(i) + 0.06), ("C4", "D4", "Eb4", "F#4", "G4", "B4")[i]
        O.nuta("alp", t, midi(n), 0.3, 0.42 + 0.02 * i)
        O.nuta("wcp", t, midi(n) - 12, 0.3, 0.42 + 0.02 * i)
    b = q_b(q, P0["dziura"])
    q.luk(b, "kba:C2 wca:F#2 ala:C4", 3.4, 0.34, 0.44, 0.25)
    for j in range(3):  # ślepia w dziurze
        q.graj("lut", b + 0.9 + 0.5 * j, f"{('C4', 'Eb4', 'F#4')[j]}:.25'", 0.32)
    q.graj("kb", u("dziura", 11.10), "G1:.6", 0.56)
    # sąd i Wenezuela: temat rodziny na wiolonczeli, filc pod spodem; katedra staje w C-dur
    q.graj("pn", 48, "C2+G2+Eb3:1.8", 0.44)
    q.graj("kb", 48, "C2:1.2 -:.3 G1:.4 C2:.6 D2:.4 E2:1.7", 0.50)
    b = u("pogrzeb", 2.62)
    k0 = u("pogrzeb", 9.14)
    kr = (k0 - b) / 10  # dziesięć równych kroków do chwili, gdy katedra stanie
    q.akordy(b, [("C", 2 * kr), ("G/B", 2 * kr), ("Am", 2 * kr), ("F", 2 * kr), ("G", 2 * kr)], "pn", 0.36, 52, "pn")
    q.graj("wca", b, " ".join(f"{n}:{d * kr:.3f}~" for n, d in (("C3", 1.5), ("D3", .5), ("E3", 1), ("D3", 1), ("A3", 1.5), ("G3", .5), ("F3", 1.5), ("E3", .5), ("D3", 2))), 0.42, atak=0.12)
    q.graj("kb", b, " ".join(f"{n}:{2 * kr:.3f}" for n in ("C2", "B1", "A1", "F1", "G1")), 0.46)
    q.graj("ala", b + 4 * kr, f"E4:{2 * kr:.3f}~ C4:{2 * kr:.3f}~ B3:{2 * kr:.3f}~", 0.28, atak=0.3)
    q.luk(k0, "kba:C2 wca:G2 ala:E3 ska:C4", 3.4, 0.42, 0.26, 0.10)  # „A real one.”
    q.akordy(k0, [("C", q_b(q, P0["kanapa"]) - k0)], "pn", 0.50, 52, "pn")
    # kanapa: pierwszy krok basu z początku filmu, reklama w dur na klawesynie
    k = u("kanapa", 0.62)
    q.graj("kb", k, "C2:1.5", 0.52)
    q.graj("pn", k, "C2+C3:2", 0.36)
    q.bas(18, "C", "pol", 0.48)
    q.graj("kb", 76, "G1:1.9", 0.50)
    q.graj("lut", u("kanapa", 2.10), "G4:.4' -:.1 C5:.4' -:.1 D5:.4' -:.1 E5:.4' -:.1 D5:.5'", 0.38)
    q.graj("lut", 73, "E4:.25' G4:.25' -:.5 E4:.25' -:.75 F4:.25' | -:.75 D4:.25' F4:.25' -:.5 B3:.25' -:.5 D4:.25'", 0.34)
    q.zegar(18, "C G7", "alp", 0.28, (1.5,))
    b = u("kanapa", 7.36)  # przy KUP dur gaśnie w moll
    for i, o in (("kb", 0), ("wcp", 12)):
        q.graj(i, b, tr("G1:.45 C2:.9 D2:.45 Eb2:.45 D2:.8", o), 0.50 - o / 120)
    q.luk(b, "ala:Eb3", 3.4, 0.20, 0.28, 0.8)
    # kciuk nad przyciskiem: motyw urywa się przed ostatnią nutą
    a = P0["klamra"]
    for s, n, d in ((0.10, "G3", 0.5), (0.58, "C4", 0.38), (0.94, "D4", 0.32), (1.28, "Eb4", 1.2)):
        O.nuta("pn", a + s, midi(n), d, 0.36)
    b = u("klamra", 1.84)
    q.graj("pn", b, "F#2+C3:3", 0.38)
    q.luk(b + 0.3, "wca:C2", 2.2, 0.20, 0.10, 0.5)
    for s, n, d in ((3.52, "G1", 0.34), (3.90, "C2", 0.50), (4.44, "D2", 0.34), (4.80, "Eb2", 0.40)):
        O.nuta("kb", zd("klamra", s), midi(n), d, 0.52)


# (odcinek, ziarno drobnych nierówności gry): środek filmu w orkiestrze, oba akty w składzie kameralnym
ODCINKI = [(odc_rodzina, 50), (odc_kapelusz, 51), (odc_brzeg, 52), (odc_czekaja, 53), (odc_prawda, 54), (odc_ofiary, 55), (odc_flota, 56), (odc_hymn, 57), (akt_przekret, 7), (akt_epilog, 8)]

# stół mikserski: ile dB w górę albo w dół gra cały odcinek
ODC_DB = dict(odc_rodzina=1.5, odc_kapelusz=-2.5, odc_ofiary=3.0, odc_hymn=1.0, akt_przekret=2.6, akt_epilog=3.4)


def _jeden(a):
    """Jeden odcinek w osobnym procesie. Orkiestra: kawałek bez pogłosu i do pogłosu (sala jest wspólna); skład kameralny: gotowy kawałek ze swoim małym pokojem."""
    i, okno = a
    f, ziarno = ODCINKI[i]
    kam = f.__name__.startswith("akt_")
    O = (Kameralna if kam else Orkiestra)(CALY, seed=ziarno)
    if okno:
        sl = {n: getattr(O, n) for n in ("nuta", "perk") + (("miot",) if kam else ())}
        for n in sl:
            setattr(O, n, lambda *b, _n=n, **k: sl[_n](*b, **k) if okno[0] - 2 < b[0 if _n == "miot" else 1] < okno[1] + 1 else None)
    f(O)
    s, m = (O.miks(), np.zeros((1, 2), np.float32)) if kam else (O.sucho, O.mokro)
    x = np.flatnonzero(np.abs(s).max(1) > 1e-6)
    a0, a1 = (x[0], x[-1] + 1) if len(x) else (0, 0)
    g = np.float32(10 ** (ODC_DB.get(f.__name__, 0) / 20))
    return i, kam, a0, s[a0:a1] * g, m[a0:a1] * g, O.ile, O.dalekie, O.spis


def zagraj(okno=None):
    """Cała muzyka przed ustawieniem głośności: (tablica stereo, orkiestra z licznikiem nut, spis nut)."""
    from multiprocessing import Pool
    O, spis = Orkiestra(CALY), []
    K = np.zeros((O.n, 2), np.float32)
    with Pool(4) as p:
        for i, kam, a0, s, m, ile, dal, sp in p.imap_unordered(_jeden, [(i, okno) for i in range(len(ODCINKI))]):
            if kam:
                K[a0:a0 + len(s)] += s
            else:
                O.sucho[a0:a0 + len(s)] += s
                O.mokro[a0:a0 + len(m)] += m
            O.ile += ile
            O.dalekie |= dal
            spis += [(ODCINKI[i][0].__name__, *n) for n in sp]
    return O.miks() + K, O, spis


# stała głośność (dB): środek filmu, który reżyser zatwierdził, gra dokładnie tak samo, cokolwiek zmieni się w pozostałych aktach; pod lektorem 8 dB ciszej (Podręcznik, rozdział 8)
WZMOCNIENIE = 11.486


def waga_k(a):
    """Ważenie K (ITU-R BS.1770) przez widmo całej ścieżki; wynik: moc w oknach 0,1 s."""
    F = np.fft
    z = np.exp(-2j * np.pi * F.rfftfreq(len(a)))
    H = (1.53512485958697 - 2.69169618940638 * z + 1.19839281085285 * z**2) / (1 - 1.69065929318241 * z + 0.73248077421585 * z**2) * (1 - 2 * z + z**2) / (1 - 1.99004745483398 * z + 0.99007225036621 * z**2)
    y = np.stack([F.irfft(F.rfft(a[:, c]) * H, len(a)) for c in (0, 1)], 1)
    k = SR // 10
    n = len(y) // k
    return (y[: n * k].reshape(n, k, 2) ** 2).mean(1).sum(1)


def lufs(p):
    """Głośność całości z bramkami (bloki 0,4 s) z mocy okien 0,1 s."""
    b = np.convolve(p, np.ones(4) / 4, "valid")
    L = -0.691 + 10 * np.log10(b + 1e-12)
    g = b[L > -70]
    g = b[L > -0.691 + 10 * np.log10(g.mean()) - 10]
    return -0.691 + 10 * np.log10(g.mean())


def ogranicz(a, prog=0.89):
    """Łagodny ogranicznik szczytów: zysk liczony z wyprzedzeniem 4 ms, powrót 120 ms."""
    k = 96
    n = len(a) // k + 1
    s = np.array([np.abs(a[i * k:(i + 1) * k]).max() if i * k < len(a) else 0 for i in range(n)])
    c = np.minimum(1, prog / np.maximum(s, 1e-6))
    c = np.minimum(np.minimum(c, np.roll(c, -1)), np.roll(c, -2))
    g, w = np.empty(n), 1.0
    for i, x in enumerate(c):
        w = x if x < w else min(x, w + (1 - w) * 0.016 + 1e-5)
        g[i] = w
    return a * np.interp(np.arange(len(a)), np.arange(n) * k, g)[:, None], g


def pod_lektora(n):
    """Ściszenie pod kwestiami: −8 dB, w dół 0,3 s (zaczyna 0,25 s wcześniej), w górę 0,9 s, krótkie przerwy zostają ściszone."""
    K = []
    for k, t0 in P0.items():
        if (o := dane.okno_kwestii(k)):
            K.append([t0 + o[0], t0 + o[1]])
    K.sort()
    Z = [K[0]]
    for a, b in K[1:]:
        if a - Z[-1][1] < 1.2:
            Z[-1][1] = max(b, Z[-1][1])
        else:
            Z.append([a, b])
    x, g = np.arange(n) / SR, np.zeros(n)
    for a, b in Z:
        g = np.maximum(g, np.clip(np.minimum((x - a + 0.25) / 0.3, (b + 0.9 - x) / 0.9), 0, 1))
    return (10 ** (-8 * g / 20))[:, None]


def tabela(a, tytul=""):
    p = waga_k(a)
    print(f"{tytul}: całość {lufs(p):.1f} LUFS, szczyt {20 * np.log10(np.abs(a).max() + 1e-9):.1f} dB")
    wyn = []
    for k, t0 in P0.items():
        w = p[int(t0 * 10):max(int(t0 * 10) + 1, int((t0 + dane.CZAS[k]) * 10))]
        wyn.append(f"{k} {-0.691 + 10 * np.log10(w.mean() + 1e-12):.0f} ({-0.691 + 10 * np.log10(w.min() + 1e-12):.0f})")
    print(" | ".join(wyn))


if __name__ == "__main__":
    arg = [x for x in sys.argv[1:] if not x.startswith("-")]
    okno = (float(arg[0]), float(arg[1])) if arg else None
    a, O, spis = zagraj(okno)
    k0, k1 = (int(okno[0] * SR), int(okno[1] * SR)) if okno else (0, int(CALY * SR))
    b = a[k0:k1] if okno else a[: int((CALY) * SR)]
    g = 10 ** (WZMOCNIENIE / 20)
    b, zysk = ogranicz(b * g)
    print(f"nut {O.ile}, ogranicznik najwyżej {20 * np.log10(zysk.min()):.1f} dB, czynny w {100 * (zysk < 0.99).mean():.1f} % czasu; poza skalą próbek: {sorted(O.dalekie) or 'brak'}")
    if not okno:
        b[-int(0.35 * SR):] *= np.linspace(1, 0, int(0.35 * SR))[:, None]
        tabela(b, "muzyka")
        import json
        (HERE / "build/muzyka_nuty.json").write_text(json.dumps(spis))
    if "--lektor" in sys.argv:
        b = b * pod_lektora(len(b))
        tabela(b, "pod lektorem")
    zapisz(b, HERE / "build" / ("muzyka_wycinek.wav" if okno else "muzyka_lektor.wav" if "--lektor" in sys.argv else "muzyka.wav"))
