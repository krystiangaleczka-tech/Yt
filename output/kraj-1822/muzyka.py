"""Muzyka filmu „Kraj 1822”: skomponowana w kodzie, zagrana nagranymi próbkami orkiestry (orkiestra.py, VSCO 2 CE, CC0).

Dwa tematy z tych samych nut. PRZEKRĘT (c-moll: G–C–D–Es–D) należy do oszustwa i zmienia przebrania: skradanka na fagocie, cyrk, marsz banku, hymn obrońców, walc paryski, dżingiel z reklamy.
RODZINA to ten sam początek w dur (C–D–E–D), wolno i ciepło; na pustym brzegu tercja opada i temat zostaje w moll. W ostatnim ujęciu motyw urywa się przed piątą nutą.

Każdy odcinek (odc_*) ma kotwice: uderzenie → sekunda filmu, liczone z rozpiski (dane.py) i z chwil zdarzeń w scenach, więc po zmianie długości ujęć muzyka sama trafia w cięcia.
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

    def umpa(self, b, akordy, gl=0.5, bas="cbp", gora="vap vlp", okt=36, srodek=62, krok=1.0, miara=2, kwinta=True):
        """Akompaniament: bas na mocną, akord na słabą (miara 2: um-pa, 3: um-pa-pa); bas naprzemiennie pryma i kwinta."""
        for nazwa, d in akordy:
            kl, bk = akord(nazwa)
            lo = okt + (bk - okt) % 12
            g_ = [srodek + (k - srodek) % 12 for k in kl[:3]]
            n = round(d / krok)
            for j in range(n):
                t = self.t(b + j * krok)
                if j % miara == 0:
                    m = lo if not (kwinta and (j // miara) % 2) else (lo + 7 if lo + 7 < okt + 12 else lo - 5)
                    for i in bas.split():
                        self.O.nuta(i, t, m, 0.3, gl + 0.10)
                else:
                    for i in gora.split():
                        for m in g_:
                            self.O.nuta(i, t, m, 0.2, gl - 0.10, db=-4)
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

    def stuk(self, plik, b, gl=0.5, db=-14, pan=0.1):
        self.O.perk(plik, self.t(b), gl, db, pan)


KLAW, TROJ, BICZ = "Percussion/Claves1_Hit_v2_rr1_Sum.wav", "Percussion/Triangle3-Hit_v1_rr1_Sum.wav", W + "varWood/slapstick1.wav"
TAMB, KOWAD = "Percussion/Tamb1-Hit_v1_rr1_Sum.wav", "Percussion/Anvil_Hit1_v2_Sum.wav"
DUR, MOL = (0, 2, 4, 5, 7, 9, 11), (0, 2, 3, 5, 7, 8, 11)
sk = lambda pryma, s: [(pryma + x) % 12 for x in s]

# ---- tematy (w C; tr() przenosi) ----
PRZ1 = "C5:1! D5:.5' Eb5:.5' D5:1' -:.5 G4:.5' |"
PRZ2 = "C5:.5' D5:.5' Eb5:.5' F#5:.5' G5:1! -:.5 G4:.5' |"
PRZ3 = "Ab5:1! G5:.5' F5:.5' Eb5:.5' D5:.5' C5:.5' B4:.5' |"
PRZ4 = "C5:1' Eb5:.5' D5:.5' C5:1! -:1 |"
ROD1 = "C5:1.5~ D5:.5~ E5:1~ D5:1~ |"
ROD2 = "A5:2~ G5:1~ E5:1~ |"


def odc_idea(O):
    """0:00 Hak: przekręt od pierwszej sekundy; pałac odpada — tuba; komar; klaps i cisza; komar siada."""
    q = Odc(O, [(0, 0.0), (8, 3.98), (10, 5.06), (12, 6.02), (14, 7.0)])
    q.bum(0, 0.80, "C3", talerz="mp")
    q.graj("cb vc", 0, "C2:.5!", 0.7)
    q.graj("hp", 0, "C3+G3+C4+Eb4:1", 0.6)
    q.graj("vlp", 0, PRZ1 + " C5:.5' D5:.5' Eb5:.5' F#5:.5' G5:1!", 0.66)
    q.graj("fgs", 0, tr(PRZ1 + " C5:.5' D5:.5' Eb5:.5' F#5:.5' G5:1!", -12), 0.60)
    q.graj("cls", 4, "C5:.5' D5:.5' Eb5:.5' F#5:.5' G5:1!", 0.45)
    q.umpa(0, [("Cm", 4), ("Cm/Eb", 2), ("G", 1)], 0.50)
    for j in range(7):
        q.stuk(KLAW if j % 2 else TAMB, j + 0.5, 0.34, -19)
    q.graj("tus fgs", 7, "F#2:.5!", 0.74)
    q.graj("vlt", 8, "F#5+Ab5:2<", 0.24)
    q.graj("fl", 8, "G5:.25~ Ab5:.25~ G5:.25~ F#5:.25~ G5:.25~ Ab5:.25~ G5:.25~ F#5:.25~", 0.34, rosnie=0.2)
    q.stuk(BICZ, 10, 0.80, -9)
    q.graj("tbs tus vcp cbp", 10, "C3:.5!", 0.74)
    q.graj("tps hns vlp", 10, "Eb4+G4+B4:.5!", 0.62)
    q.graj("gl vlp", 12, "G5:.5'", 0.36)
    q.stuk(TROJ, 12, 0.32, -18)
    q.graj("fgs", 12.75, "G2:.25' C3:.5'", 0.40)
    q.gliss("hp", 13, 14, "C4", "B6", sk(0, DUR), 0.30, 0.15)


def odc_budzisz(O):
    """0:07 Sen otwiera się jak książka: lśnienie, zawis, spadek, ląduje w kałuży; deszcz nad Londynem, samotny klarnet z motywem."""
    a = P0["budzisz"]
    lad, kon = zd("budzisz", 1.86), a + 8.7
    q = Odc(O, [(0, a), (1, zd("budzisz", 0.98)), (2, lad), (2.25, a + 2.05), (10, kon)])
    q.graj("vlt", 0, "E5+G5+B5:.98<", 0.22)
    q.graj("gl", 0, "E6:.3 G6:.3 B6:.3", 0.30)
    q.graj("hp", 0, "C3+G3+E4:1", 0.4)
    q.gliss("hp", 1, 1.96, "C7", "C3", range(0, 12, 2), 0.42, 0.2)
    q.gliss("vls", 1, 1.96, "C6", "G3", range(12), 0.40, 0.2)
    O.perk(WZBIERA["k"], lad, 0.62, -15, 0.2, -6, szczyt=True)
    q.bum(2, 0.74, "C3")
    q.graj("tus cbp fn", 2, "C2:.5!", 0.66)
    q.tlo("vat vlt vlt", 2.25, [("Cm", 2), ("AbM7", 2), ("Fm", 2), ("G", 1.75)], 0.22, "cb:28", srodek=66, db=-2)
    q.graj("cl", 2.25, "-:.5 G4:.5~ C5:1~ Eb5:1.5~ D5:.5~ C5:1~ Ab4:1~ B4:.9~ D5:.85>", 0.46)
    wzor = {"Cm": "C4 Eb4 G4 C5", "Ab": "C4 Eb4 Ab4 C5", "Fm": "C4 F4 Ab4 C5", "G": "B3 D4 G4 B4"}
    for i, k in enumerate(wzor):
        N = wzor[k].split()
        for j in range(8 if k != "G" else 5):
            q.graj("hp", 2.25 + 2 * i + j * 0.25, f"{N[(0, 2, 1, 3, 2, 3, 1, 2)[j]]}:.25", 0.24 + 0.05 * (j % 4 == 0))
    q.graj("vlp", q_b(q, zd("budzisz", 3.62)), "G5:.2' F#5:.2' G5:.2'", 0.26)
    q.gliss("hp fls", q_b(q, zd("budzisz", 7.92)), 10, "G4", "G6", sk(0, MOL), 0.28, 0.22)


def q_b(q, t):
    """Odwrotność q.t: które to uderzenie."""
    lo, hi = q.b[0], q.b[-1]
    for _ in range(40):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if q.t(m) < t else (lo, m)
    return lo


def odc_stawka(O):
    """0:16 Licznik: tykanie, sześć worków w górę skali, £200,000 pełną blachą; potem temat rodziny w zapowiedzi i mgła."""
    a = P0["stawka"]
    q = Odc(O, [(0, a), (6, a + 3.2), (10, a + 5.02), (18, a + 11.0)])
    q.graj("vcs", 0, "C3:.5! C3:.5 G3:.5 C3:.5 Eb3:.5! C3:.5 G3:.5 C3:.5 F3:.5! C3:.5 G3:.5 D3:.5", 0.46, rosnie=0.26)
    q.graj("vas", 2, "C4:.25 C4:.25 Eb4:.25 C4:.25 C4:.25 C4:.25 Eb4:.25 C4:.25 D4:.25 D4:.25 F4:.25 D4:.25 D4:.25 D4:.25 F4:.25 D4:.25", 0.36, rosnie=0.3)
    q.graj("cbp", 0, "C2:1 C2:1 C2:1 C2:1 F2:1 G2:1", 0.56, rosnie=0.2)
    q.graj("vlp xy", 3.5, "Eb5:.5! F5:.5! F#5:.5! G5:.5! B5:.5!", 0.44, rosnie=0.25)
    q.graj("tps", 3.5, "G4:.5' Ab4:.5' A4:.5' B4:.5' D5:.5'", 0.34, rosnie=0.3)
    for j in range(12):
        q.stuk(KLAW, j * 0.5, 0.28 + 0.02 * j, -19)
    O.nuta("timr", q.t(4), 43, q.t(6) - q.t(4), 0.34, do=0.72)
    O.perk(WZBIERA["k"], q.t(6), 0.6, -16, 0.2, -6, szczyt=True)
    q.bum(6, 0.86, "C3", talerz="mf")
    q.graj("tp", 6, "G4+C5+E5:1.5!>", 0.66)
    q.graj("hn", 6, "C4+E4+G4:1.5!>", 0.66)
    q.graj("tb tu", 6, "C3:1.5!>", 0.66)
    q.graj("vl vl2", 6, "E5+C6:1.5>", 0.60)
    q.graj("gl", 6, "C6:.25 E6:.25 G6:.5", 0.44)
    q.graj("fls cls", 7.6, "C5:.2' D5:.2' E5:.2' G5:.2' A5:.2' C6:.4'", 0.44)
    q.graj("vcp", 8.5, "C3:.5' G2:.5'", 0.42)
    # statek: temat rodziny po raz pierwszy, w Es
    q.tlo("va vl2", 10, [("Eb", 2), ("Bb/D", 2), ("Cm", 1.6)], 0.34, "vc:43 cb:31", srodek=60)
    q.graj("hn", 10, tr("C4:1.5~ D4:.5~ E4:1~ D4:1~ G4:1.6>", 3), 0.50)
    q.graj("ob", 11.96, tr("E5:1~ D5:1~ G5:1.6>", 3), 0.34)
    q.graj("hp", 10, "Eb3:.5 Bb3:.5 G4:.5 Bb4:.5 D3:.5 Bb3:.5 F4:.5 Bb4:.5 C3:.5 G3:.5 Eb4:.5", 0.34)
    # ucieka za kadr: pizzicato na palcach
    b = q_b(q, zd("stawka", 6.92))
    q.graj("vcp fgs", b, "Bb3:.33' A3:.33' Ab3:.33' G3:.33'", 0.36)
    # rodzina szuka, mgła
    q.graj("vlt", 15.6, "B4+Gb5:2.3", 0.20)
    q.graj("vct cbt", 15.6, "Eb2:2.3", 0.30)
    q.graj("cl", 16, "Gb4:1~ F4:1.2>", 0.34)


def odc_pytanie(O):
    """0:27 Skradanka do FOR SALE; mapa pęka — tryton i cisza nad dziurą; komar prowadzi do statku; złapany na krawędzi."""
    z = lambda s: zd("pytanie", s)
    q = Odc(O, [(0, z(0)), (2, z(1.10)), (5, z(2.56)), (8.5, z(4.34)), (11, z(5.66)), (12, z(6.04)), (14, z(7.14)), (15, z(7.5))])
    q.graj("vlp", 0, "G4:.5' C5:.5' D5:.5' Eb5:.5' D5:1! G4:.5' C5:.5' D5:.5' F#5:.5'", 0.56)
    q.graj("fgs", 0, "G3:.5' C4:.5' D4:.5' Eb4:.5' D4:1! G3:.5' C4:.5' D4:.5' F#4:.5'", 0.54)
    q.umpa(0, [("Cm", 2), ("G", 2), ("Cm", 1)], 0.44)
    q.graj("tpm", 2, "D5:.9!", 0.42)
    q.stuk(TROJ, 2, 0.46, -16)
    q.graj("tbs tus", 5, "C3+F#3:.5!", 0.66)
    q.bum(5, 0.66, "F#2")
    q.graj("fg", 5.5, "C4:.3~ B3:.3~ Bb3:.3~ A3:.3~ Ab3:.3~ G3:.3~ F#3:1.2>", 0.42)
    q.graj("vct", 6, "C3+F#3:2.6", 0.24)
    for j in range(3):
        q.graj("vlp", 6.6 + 0.55 * j, f"{('C5', 'Eb5', 'F#5')[j]}:.3'", 0.34)
    q.graj("vls", 8.5, "G5:.25 Ab5:.25 G5:.25 F#5:.25 G5:.25 Ab5:.25 Bb5:.25 B5:.25 C6:.25 B5:.25", 0.34, rosnie=0.15)
    q.graj("hn", 8.5, "G3:1~ C4:1~ D4:.5~", 0.40)
    q.graj("vlt vat", 11, "B4+F5:1<", 0.30)
    q.graj("vcp cbp", 12, "G2:.5!", 0.60)
    q.graj("fgs", 12.6, "G2:.5' -:.4 C3:.5'", 0.40)
    q.gliss("hp", 14, 15, "G6", "C3", sk(0, MOL), 0.34)


def odc_glupcy(O):
    """0:34 Cyrk dla głupców; puste kieszenie na tłumiku; dla ostrożnych — skradanka pod drzwiami banku i lawina kartek."""
    z = lambda s: zd("glupcy", s)
    q = Odc(O, [(0, z(0)), (4, z(1.74)), (8, z(3.42)), (16, z(7.36)), (18, z(8.3))])
    q.graj("xy picc", 0, "C6:.5! A5:.25 Bb5:.25 C6:.5 F5:.5 D6:.5! Bb5:.25 C6:.25 D6:.5 E6:.5 F6:.3!", 0.56)
    q.graj("cls", 0, "C5:.5! A4:.25 Bb4:.25 C5:.5 F4:.5 D5:.5! Bb4:.25 C5:.25 D5:.5 E5:.5 F5:.3!", 0.50)
    q.umpa(0, [("F", 2), ("Bb", 1), ("C7", 1)], 0.60, "tus cbp", "hns vap", 34, 60, krok=0.5, kwinta=False)
    q.werbel(0, 16, 0.25, 0.30)
    q.bum(0, 0.66, talerz="mp")
    q.bum(4, 0.62, "F2")
    q.graj("tbs", 4, "F3:.3!", 0.6)
    for j, n in enumerate(("A4", "Ab4", "G4")):  # trzy pary pustych kieszeni
        q.graj("tpm", 4.55 + 0.95 * j, f"{n}:.7>", 0.44)
        q.graj("fgs", 4.55 + 0.95 * j, f"{('F3', 'E3', 'Eb3')[j]}:.3'", 0.40)
    q.graj("fl", 7.2, "C6:.1~ Db6:.1~ C6:.1~ Db6:.1~ C6:.1~ Db6:.1~ Eb6:.2>", 0.26)
    q.graj("fgs", 8, tr(PRZ1 + " " + PRZ2, -7), 0.54)
    q.graj("vlp", 8, tr(PRZ1 + " " + PRZ2, 5), 0.42)
    q.umpa(8, [("Fm", 4), ("Fm/Ab", 2), ("C", 2)], 0.42)
    b = q_b(q, z(5.34))
    q.graj("vlp vap", b, "F4+Ab4+C5+F5:.4!", 0.50)
    b = q_b(q, z(6.06))
    for j, n in enumerate("C6 Ab5 Bb5 G5 Ab5 F5 G5 E5 F5 C5 E5 C5".split()):  # lawina kartek
        q.graj("fls gl", b + 0.2 * j, f"{n}:.2'", 0.34 - 0.008 * j)
    q.graj("vap fgs", 16, "F3:.5' E3:.5' F3:1!", 0.40)


def odc_krol(O):
    """0:42 Wybrzeże Moskitów: habanera na marimbie; pieczęć jak gong; królewski zadzior blachy; przerwana w pół nuty."""
    z = lambda s: zd("krol", s)
    q = Odc(O, [(0, z(0)), (10, z(4.70)), (20, z(9.1))])
    q.gliss("hp", 0, 0.9, "C4", "C6", sk(5, DUR), 0.30)
    ak = [("F", 2), ("F", 2), ("C7", 2), ("C7", 2), ("F", 2), ("F", 2), ("Bb", 2), ("F", 2), ("C7", 2), ("F", 2)]
    b = 0
    for nz, d in ak:
        kl, bk = akord(nz)
        lo = 36 + (bk - 36) % 12
        wys = [55 + (k - 55) % 12 for k in kl[:3]]
        if b != 10:
            for x, m in ((0, lo), (0.75, lo + 7), (1.0, lo + 7), (1.5, lo + 4 if lo + 4 < 50 else lo)):
                O.nuta("cbp", q.t(b + x), m if m < 52 else m - 12, 0.3, 0.52)
            for x in (0.5, 1.0, 1.5):
                for m in wys:
                    O.nuta("vap", q.t(b + x), m, 0.2, 0.30, db=-3)
        for x in (0, 0.5, 0.75, 1.0, 1.5):
            O.perk(W + f"varMetal/various/cabasa_{1 + int(x * 4) % 6}.wav", q.t(b + x), 0.34 + 0.10 * (x in (0, 1.0)), -19, -0.3)
        O.perk("Percussion/Conga-HitN_v1_rr1_Sum.wav", q.t(b + 1.5), 0.40, -17, 0.35)
        b += d
    m1 = "C5:.5 F5:.75 E5:.25 F5:.5 A5:1! G5:.5 F5:.5 G5:.75 F5:.25 E5:.5 D5:.5 C5:1.5 -:.5"
    q.graj("mr", 0, m1, 0.58)
    q.graj("fl", 2, "A5:1~ G5:.5~ F5:.5~ G5:.75~ F5:.25~ E5:.5~ D5:.5~ C5:1.5>", 0.38)
    q.graj("mr xy", 8, "C5:.25 D5:.25 E5:.25 F5:.25 G5:.25 A5:.25 Bb5:.25 B5:.25", 0.42, rosnie=0.2)
    q.bum(10, 0.86, "F2", talerz="mf")
    O.perk("Percussion/gongHit_mf.wav", q.t(10), 0.5, -18, 0.1, -6, dl=1.0, zanik=1.0)
    q.graj("tp", 10, "F4+A4+C5:.75! C4+F4+A4:.25' F4+A4+C5:.9!", 0.56)
    q.graj("hn tb", 10, "F3:.75! F3:.25' F3:.9!", 0.56)
    q.graj("mr", 12, "D5:.75 F5:.25 Bb5:.5 D6:.5 C6:1! A5:.5 F5:.5 E5:.75 G5:.25 Bb5:.5 D6:.5 C6:.5! A5:.25 F5:.25 G5:.25 A5:.25 Bb5:.25 C6:.25", 0.58)
    q.graj("fl cl", 12, "D5:1.5~ F5:.5~ A5:1~ F5:1~ E5:1.5~ G5:.5~ F5:1.9~", 0.34)


def odc_dzungla(O):
    """0:52 Tabliczka w bagnie, tuba tonie razem z nim; rój na tremolo; ukąszenia; komar na nosie."""
    z = lambda s: zd("dzungla", s)
    q = Odc(O, [(0, z(0)), (2, z(0.86)), (2.5, z(1.10)), (4.5, z(1.80)), (8, z(3.44)), (10, z(4.3))])
    q.graj("mr fgs", 0, "F3:.5! Ab3:.5 B3:.5 C4:.5", 0.50)
    q.bum(2, 0.60, "F2")
    q.graj("tbs tus cbp", 2, "F2:.4!", 0.62)
    q.graj("tu fg", 2.6, "F2:.3~ E2:.3~ Eb2:.3~ D2:.3~ Db2:.3~ C2:1.6>", 0.50)
    q.graj("vlt", 4.5, "C5+Db5:3.4<", 0.20)
    q.graj("vat", 5.5, "F#4+G4:2.4<", 0.20)
    for j, s in enumerate((2.14, 2.42, 2.60, 2.76, 2.90, 3.02)):
        q.graj("picc xy", q_b(q, z(s)), f"{('F6', 'E6', 'F#6', 'F6', 'G6', 'F#6')[j]}:.12'", 0.38 + 0.03 * j)
    q.graj("gl", 8, "F#6:.5'", 0.50)
    q.graj("vcp cbp", 8, "C2:.4'", 0.52)
    q.graj("fgs", 9.2, "G2:.4' B2:.4'", 0.42)


def odc_bieg(O):
    """0:56 Bieg przez kłamstwo: przewodnik, plan, opera, flaga, prasa, ambasada, kolejka, schody. Tonacja rośnie z ceną: c, Es, d, F, e, f."""
    K = "przewodnik plan opera szewc prasa ambasada drozej schody bank".split()
    B = [0, 5, 11, 21, 27, 31, 45, 51, 57]
    q = Odc(O, [(b, P0[k]) for b, k in zip(B, K)])
    for b in range(1, 51):
        if not 11 <= b < 21 and not 31 <= b < 45:
            q.stuk(TAMB, b + 0.5, 0.30, -20, -0.2)
    # przewodnik: książka spada, motyw rusza
    q.graj("vlp vcp", 0, "G3:.25' B3:.25' D4:.25' G4:.25'", 0.48)
    q.bum(1, 0.80, "C3", talerz="mp")
    q.graj("tbs hns", 1, "C3+G3+Eb4:.5!", 0.60)
    linia = PRZ1 + " " + PRZ2 + " Ab5:1! G5:.5' F5:.5'"
    q.graj("vlp", 1, linia, 0.62)
    q.graj("fgs", 1, tr(linia, -12), 0.58)
    q.graj("cls", 5, PRZ2 + " Ab5:1! G5:.5' F5:.5'", 0.42)
    q.umpa(1, [("Cm", 4), ("Cm/Eb", 2), ("G", 2), ("Fm", 1), ("Bb7", 1)], 0.50)
    q.gliss("fls", 9.5, 11, "G4", "D6", sk(3, DUR), 0.40, 0.2)
    # opera: udawana arena wielkiej opery w Es
    q.bum(11, 0.62, "Eb3", talerz="mf")
    q.graj("vl", 11, "G5:1.5~ F5:.25~ G5:.25~ Bb5:1~ Eb6:1.2~ D6:.3~ C6:.5~ Bb5:.5~ Ab5:.5~ G5:1~", 0.64)
    q.graj("vl2 hn", 11, tr("G5:1.5~ F5:.25~ G5:.25~ Bb5:1~ Eb6:1.2~ D6:.3~ C6:.5~ Bb5:.5~ Ab5:.5~ G5:1~", -12), 0.56)
    q.tlo("va va tp", 11, [("Eb", 2), ("Bb7", 1), ("Eb", 2), ("Ab", 1), ("Eb/Bb", 1)], 0.42, "vc:43 cb:34 tb:43", srodek=60)
    q.graj("dzw", q_b(q, zd("opera", 6.02)), "Eb4:1", 0.44)
    b = q_b(q, zd("opera", 7.10))
    q.gliss("hp", b, b + 1.4, "Eb6", "Bb3", sk(3, DUR), 0.40)  # rzeka ze złotem
    q.graj("gl", b, "G6:.25 Bb5:.25 Eb6:.25 G6:.25 Bb6:.5", 0.34)
    q.graj("vlp vap", 18.4, "G4:.35' Gb4:.35' F4:.35' E4:.35'", 0.46)
    q.bum(19.8, 0.62, "A2")
    q.graj("tbs fgs", 19.8, "A2+C#4:.4!", 0.56)
    q.graj("fgs vcp", 20.5, "A3:.5'", 0.48)
    # szewc: d-moll, opera potrzebuje kraju
    SZ = PRZ1 + " C5:.5' D5:.5' Eb5:.5' F#5:.5'"
    q.graj("vlp", 21, tr(SZ, 2), 0.64)
    q.graj("cls fgs", 21, tr(SZ, -10), 0.58)
    q.umpa(21, [("Dm", 4), ("Dm/F", 2)], 0.54)
    q.graj("hns", q_b(q, zd("szewc", 1.86)), "D4+A4:.5!", 0.56)
    # prasa: maszyna
    q.graj("vcs cbs", 27, "D2:.25! D3:.25 D2:.25 D3:.25 Eb2:.25! Eb3:.25 Eb2:.25 Eb3:.25 E2:.25! E3:.25 E2:.25 E3:.25 C2:.25! C3:.25 E2:.25 G2:.25", 0.62)
    q.graj("tbs tus", 27, "D2:.5! -:.5 Eb2:.5! -:.5 E2:.5! -:.5 C2:.5! -:.5", 0.62)
    q.graj("xy", 27, "D5:.25 A4:.25 D5:.25 A4:.25 Eb5:.25 Bb4:.25 Eb5:.25 Bb4:.25 E5:.25 B4:.25 E5:.25 B4:.25 E5:.25 G5:.25 Bb5:.25 C6:.25", 0.44, rosnie=0.14)
    for j in range(4):
        q.stuk(KOWAD, 27.5 + j, 0.40, -19, 0.3)
        q.bum(27 + j, 0.5)
    # ambasada: dworski gawot w F, order jak fanfara, siada pod ciężarem
    q.bum(31, 0.72, "F2", talerz="mp")
    q.graj("tp", 31, "C5:.75! C5:.25' F5:.9!", 0.50)
    q.graj("hn", 31, "A3+F4:.75! A3+F4:.25' C4+A4:.9!", 0.50)
    gaw = "A5:.5' G5:.5' F5:.5' E5:.5' | D5:.5' G5:.5' E5:1' | F5:.5' D5:.5'"
    q.graj("ob", 33, gaw, 0.48)
    q.graj("fls", 33, gaw, 0.36)
    q.graj("fgs", 33, "F3:1' D3:1' G3:1' C3:1' Bb2:1'", 0.50)
    q.graj("vap", 33.5, "A3+C4:1' A3+D4:1' B3+D4:1' G3+Bb3:1'", 0.34)
    b = q_b(q, zd("ambasada", 7.60))  # order
    q.graj("tp", b, "C5:.25' C5:.25' C5:.25' F5:1.4!", 0.58)
    q.graj("hn", b, "A4:.25' A4:.25' A4:.25' C4+A4:1.4!", 0.54)
    q.graj("tb", b + 0.75, "F3+C4:1.4!", 0.54)
    q.werbel(b, 3, 0.25, 0.42)
    q.bum(b + 0.75, 0.66, "F2", talerz="mp")
    b = q_b(q, zd("ambasada", 9.26))  # siada
    q.graj("tu fg", b, "F2:.35~ E2:.35~ Eb2:.35~ D2:.5>", 0.52)
    q.graj("vlp", 43.5, "D#4:.5' F#4:.5' B4:.5'", 0.50)
    q.graj("cbp vcp", 43.5, "B2:.5' -:.5 B2:.5'", 0.52)
    # drożej: e-moll, kolejka wiwatuje
    q.graj("vlp vls", 45, tr(SZ, 4), 0.64)
    q.graj("fgs cls", 45, tr(SZ, -8), 0.60)
    q.umpa(45, [("Em", 4), ("Em/G", 2)], 0.58)
    q.bum(45, 0.66, "E3")
    b = q_b(q, zd("drozej", 1.98))
    q.graj("tps", b, "B4+E5:.25' B4+E5:.25' E5+G5:.5!", 0.56)
    q.graj("hns", b, "G4:.25' G4:.25' B4:.5!", 0.54)
    # schody: wszystko w górę, każdy stopień wyżej, aż do drzwi
    N = "F4 G4 Ab4 A4 Bb4 B4 C5 Db5 D5 Eb5 E5 F5 F#5 G5 Ab5 A5 Bb5 B5 C6 C#6 D6 Eb6 E6 F6".split()
    for j, n in enumerate(N):
        q.graj("vls", 51 + j * 0.25, f"{n}:.25{'!' if j % 4 == 0 else ''}", 0.42 + 0.016 * j)
        q.graj("vas", 51 + j * 0.25, tr(f"{n}:.25", -12), 0.38 + 0.016 * j)
    for j in range(6):
        q.graj("tps hns", 51 + j, f"{('C4', 'Db4', 'D4', 'Eb4', 'F4', 'A4')[j]}:.5'", 0.42 + 0.05 * j)
        q.graj("tbs tus", 51 + j, "F2:.5'", 0.46 + 0.05 * j)
    O.nuta("timr", q.t(53), 41, q.t(57) - q.t(53), 0.30, do=0.74)
    q.werbel(53, 16, 0.25, 0.20, 0.40)
    O.perk(WZBIERA["s"], q.t(57), 0.66, -14, 0.2, -6, szczyt=True)


def odc_bank(O):
    """1:21 Powaga banku: marsz w B z motywem przekrętu w dur; młotek; licznik; sześć procent; obligacja i fagot, który wie."""
    z = lambda s: zd("bank", s)
    q = Odc(O, [(0, z(0)), (2, z(0.98)), (6, z(3.20)), (7, z(3.72)), (10, z(4.98)), (11, z(5.66)), (12.5, z(6.50)), (15, z(7.9))])
    q.bum(0, 0.90, "Bb2", talerz="ff")
    q.tlo("hn hn tp tp", 0, [("Bb", 2)], 0.68, "tb:46 tu:34 cb:34", srodek=65)
    q.graj("vl vl2", 0, "D5+Bb5:2>", 0.60)
    mel = "Bb4:1! C5:.5 D5:.5 C5:1 F5:1!"
    q.graj("tp", 2, mel, 0.66)
    q.graj("hn", 2, tr(mel, -12), 0.62)
    q.graj("vl", 2, tr(mel, 12), 0.54)
    q.tlo("tb hn vl2", 2, [("Bb", 1), ("Gm", 1), ("F", 1), ("F7", 1)], 0.50, "tu:34 cb:34 vc:46", srodek=58, leg=0.8)
    for j in range(4):
        O.nuta("timp", q.t(2 + j), (46, 41, 41, 41)[j], 0.6, 0.56)
    q.werbel(2, 16, 0.25, 0.26)
    q.bum(6, 0.86, "Bb2")
    q.graj("tbs tus vcp", 6, "Bb2:.4!", 0.66)
    # licznik
    for j in range(12):
        q.graj("vls", 7 + j * 0.25, f"{'Bb4 C5 Db5 D5 Eb5 E5 F5 F#5 G5 Ab5 A5 B5'.split()[j]}:.25", 0.36 + 0.03 * j)
        q.graj("vas", 7 + j * 0.25, f"{'Bb3 C4 Db4 D4 Eb4 E4 F4 F#4 G4 Ab4 A4 B4'.split()[j]}:.25", 0.34 + 0.03 * j)
    O.nuta("timr", q.t(7), 41, q.t(10) - q.t(7), 0.26, do=0.72)
    q.werbel(7, 12, 0.25, 0.22, 0.42)
    q.graj("tps hns", 10, "Bb4+D5+F5:.4!", 0.72)
    q.graj("tbs tus", 10, "Bb2:.4!", 0.72)
    q.bum(10, 0.84, "Bb2", talerz="mf")
    q.graj("gl", 11, "F6:.5 Bb6:.5", 0.48)
    q.stuk(TROJ, 11, 0.48, -16)
    q.graj("vlp", 11, "D5+F5:.5' ", 0.40)
    q.graj("fgs", 12.5, "F3:.5' Bb3:.75! C4:.35' Db4:.35' C4:.55'", 0.52)
    q.graj("cbp", 13, "Bb1:1 F2:.9", 0.46)


def odc_polowa(O):
    """1:29 Nowe kraje: każda flaga ma własną fanfarę, coraz wyżej; flaga Poyais — werble, trzask, taśma i puzon, który opada razem z nią."""
    z = lambda s: zd("polowa", s)
    q = Odc(O, [(0, z(0)), (1, z(0.52))] + [(2 + i, z(s)) for i, s in enumerate((1.06, 1.48, 1.90, 2.26, 2.62))] + [(8, z(3.62)), (10, z(4.76)), (12, z(5.74)), (14, z(6.84)), (15.5, z(7.7))])
    q.graj("vap vcp", 0, "F3:.5' F3:.5'", 0.40)
    q.gliss("fls", 1, 1.95, "F4", "F6", sk(10, DUR), 0.40, 0.2)
    for j, (a, b_, c) in enumerate((("Bb3", "D4", "F4"), ("C4", "E4", "G4"), ("D4", "F#4", "A4"), ("E4", "G#4", "B4"), ("F#4", "A#4", "C#5"))):
        h = f"{a}+{b_}+{c}"
        q.graj("tps", 2 + j, f"{h}:.25' {h}:.25' {h}:.5!", 0.54 + 0.03 * j)
        q.graj("hns", 2 + j, f"{a}:.25' {a}:.25' {a}:.5!", 0.54 + 0.03 * j)
        q.graj("tbs", 2 + j, tr(f"{a}:.25' {a}:.25' {a}:.5!", -12), 0.50 + 0.03 * j)
        q.graj("gl", 2.5 + j, tr(f"{c}:.5", 24), 0.30)
        q.werbel(2 + j, 3, 0.25, 0.36)
        q.bum(2 + j, 0.54)
    q.graj("vlp", 7, "C#5:.25' A4:.25' F4:.25' C4:.25'", 0.44)
    q.werbel(8, 16, 0.125, 0.18, 0.40)
    O.nuta("timr", q.t(8), 41, q.t(10) - q.t(8), 0.28, do=0.66)
    q.bum(10, 0.80, "F2", talerz="mf")
    q.graj("tp", 10, "F4+A4+C5:.8!", 0.60)
    q.graj("hn tb", 10, "C4:.8!", 0.58)
    q.stuk(BICZ, 10.05, 0.55, -13)
    q.graj("vlp", 10 + (z(5.10) - z(4.76)) / (z(5.74) - z(4.76)) * 2, "C5:.2'", 0.42)
    q.graj("vlp", 10 + (z(5.36) - z(4.76)) / (z(5.74) - z(4.76)) * 2, "E5:.2'", 0.42)
    q.graj("tb tpm", 12, "C4:.4~ B3:.4~ Bb3:.4~ A3:1.1>", 0.46)
    q.graj("fgs cbp", 14, "D3:.5' -:.25 G2:.5'", 0.42)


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
    O.nuta("vc", a + 3.9, midi("D2"), 4.0, 0.16, atak=0.9, do=0.08)
    for t, n, d, g in ((0.55, "D4", 1.1, 0.34), (1.60, "E4", 0.75, 0.30), (2.35, "F4", 1.1, 0.32), (3.45, "E4", 2.0, 0.26), (5.9, "A3", 2.6, 0.26), (5.9, "D3", 2.6, 0.24)):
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


def odc_walc(O):
    """2:59 Paryż: ten sam przekręt w 3/4; kolejka zastyga i muzyka razem z nią; paszporty; globus zwalnia; podejrzenia rosną do NON."""
    z = lambda s: zd("paryz", s)
    q = Odc(O, [(0, P0["powoz"]), (6, P0["paryz"]), (15, z(4.96)), (17, z(5.60)), (26, P0["urzednik"]), (32, P0["globus"]), (38, P0["pieczatka"]), (47, zd("pieczatka", 6.90))])
    q.stuk(BICZ, 0, 0.62, -13)
    q.bum(0, 0.60, "A2")
    w = dict(bas="cbp", gora="vap vlp", okt=33, srodek=60, miara=3)
    q.umpa(0, [("Am", 6), ("Am", 6), ("E7", 3)], 0.50, **w)
    q.umpa(17, [("Am", 3), ("Dm", 3), ("E7", 3)], 0.54, **w)
    q.umpa(26, [("Am", 3), ("Am/C", 3)], 0.44, **w)
    for b in (0, 3, 6, 9, 12, 17, 20, 23):
        for j in (1, 2):
            q.stuk(TAMB, b + j, 0.26, -21, -0.25)
    q.gliss("fls", 0, 2, "A4", "E6", sk(9, MOL), 0.40, 0.1)
    q.graj("hns", 2.6, "E4:.4' E4:.4' E4:.6' A4:1.2!", 0.46)
    q.graj("vl cl", 5, "E5:1' | A5:2~ B5:1~ | C6:2~ B5:1~ | G#5:1' B5:1' E5:.8!", 0.56)
    q.graj("tpm", 5, "E4:1' | A4:2~ B4:1~ | C5:2~ B4:1~ | G#4:1' B4:1' E4:.8!", 0.44)
    q.graj("vls vas", 17, "C5:.5 B4:.5 C5:.5 D5:.5 E5:.5 C5:.5 F5:.5 E5:.5 F5:.5 A5:.5 D6:.5 A5:.5 G#5:.5 B5:.5 G#5:.5 E5:.5 D5:.5 B4:.5", 0.48)
    q.graj("cl", 17, "A4:1' C5:1' E5:1' | F4:1' A4:1' D5:1' | B4:1' G#4:1' E4:.7!", 0.46)
    q.graj("fgs", 26, "A3:2! B3:1' | C4:2! B3:1'", 0.56)
    q.stuk(TROJ, 32, 0.34, -19)
    for j in range(14):  # globus: zwalniający wir
        b = 32 + 5.2 * (j / 14) ** 1.35
        q.graj("hp fls", b, f"{'A5 G#5 E5 C5 B4 C5 E5 G#5 A5 E5 C5 B4 C5 D#5'.split()[j]}:.3'", 0.36 - 0.01 * j)
    q.graj("vlt", 35, "E5+Bb5:2.8", 0.18)
    q.graj("vcs vap", 38, "A2:.5 A2:.5 B2:.5 B2:.5 C3:.5 C3:.5 C3:.5 D3:.5 D3:.5 Eb3:.5 E3:.5 E3:.5 F3:.5 F3:.5 F#3:.5 F#3:.5 G3:.5 G#3:.5", 0.38, rosnie=0.34)
    q.graj("vlt", 41, "E5+G#5:5.8<", 0.20)
    O.nuta("timr", q.t(43), 45, q.t(47) - q.t(43), 0.24, do=0.68)
    q.bum(47, 0.92, "A2", talerz="mp")
    q.graj("tbs tus cbs vcs", 47, "A2:.5!", 0.84)
    q.graj("tps hns vls", 47, "C4+E4+A4:.5!", 0.74)
    q.graj("fgs cbp", 47 + (zd("pieczatka", 8.0) - q.t(47)) / (q.t(47) - q.t(46)), "E3:.6'", 0.36)


def odc_odpowiedz(O):
    """3:16 Ostrożni ludzie: tykanie, trzy ptaszki coraz pewniejsze, rząd palców po skali — i puste krzesło bez ostatniej nuty."""
    z = lambda s: zd("odpowiedz", s)
    q = Odc(O, [(0, z(0)), (7, z(3.90)), (9, z(5.02)), (11, z(6.14)), (13, P0["rzad"]), (18, P0["dziura"]), (22, P0["pogrzeb"])])
    for j in range(26):
        q.graj("vap" if j % 2 else "vcp", j * 0.5, ("G4:.3'" if j % 4 == 1 else "Eb4:.3'") if j % 2 else ("C3:.3'" if j % 4 == 0 else "G2:.3'"), 0.30 + 0.004 * j)
        if j % 2:
            q.stuk(KLAW, j * 0.5, 0.22, -21)
    q.graj("cls", 0.5, "G3:.5 C4:1 D4:.5 Eb4:.5 D4:1", 0.40)
    b = q_b(q, z(1.96))
    q.graj("fgs", b, "F#3:.3! G3:.4'", 0.46)
    for j, (a, c) in enumerate((("C5+Eb5+G5", "G5"), ("D5+F#5+A5", "A5"), ("D5+G5+B5", "B5"))):  # cena, bank, umowa
        q.graj("vlp", 7 + 2 * j, f"{a}:.4!", 0.44 + 0.05 * j)
        q.graj("gl", 7 + 2 * j, tr(f"{c}:.6", 12), 0.34)
        q.graj("cbp", 7 + 2 * j, f"{('C2', 'D2', 'G1')[j]}:.5!", 0.46)
        q.stuk(TROJ, 7 + 2 * j, 0.38, -18)
    from u_nowe2 import GDZIE, RZ_N
    for i in range(RZ_N):  # każdy wskazuje następnego
        t = zd("rzad", GDZIE(i) + 0.06)
        n = ("C5", "D5", "Eb5", "F#5", "G5", "B5")[i]
        O.nuta("vlp", t, midi(n), 0.3, 0.46 + 0.02 * i)
        O.nuta("fgs", t, midi(n) - 24, 0.3, 0.44 + 0.02 * i)
        O.nuta("cls", t, midi(n) - 12, 0.3, 0.36 + 0.02 * i)
    q.graj("vct cbt", 18.3, "C3:3.6<", 0.24)
    q.graj("vat", 18.3, "F#3:3.6<", 0.24)
    for j in range(3):  # ślepia w dziurze
        q.graj("vlp", 18.9 + 0.45 * j, f"{('C5', 'Eb5', 'F#5')[j]}:.3'", 0.32)
    b = q_b(q, zd("dziura", 11.10))
    q.graj("tbs tus cbp", b, "G2:.4!", 0.54)


def odc_pogrzeb(O):
    """3:29 Wyrok lekki jak pizzicato; Wenezuela — fanfara z motywu w dur; organy; papierowa katedra pada, a prawdziwa stoi w C-dur."""
    z = lambda s: zd("pogrzeb", s)
    q = Odc(O, [(0, z(0)), (4, z(2.62)), (8, z(5.36)), (9.5, z(6.30)), (13, z(8.50)), (14, z(9.14)), (16, z(10.62)), (17, z(11.4))])
    q.bum(0, 0.66, "C3")
    q.tlo("va vl2 vl2", 0, [("Cm", 1.4)], 0.40, "vc:43 cb:31", srodek=62)
    q.graj("fgs vcp", 1.4, "G3:.4' C4:.8! D4:.4' E4:.4'", 0.50)
    q.graj("cls", 1.4, "G4:.4' C5:.8! D5:.4' E5:.4'", 0.42)
    q.gliss("hp", 3.2, 4, "G3", "G5", sk(0, DUR), 0.28)
    fan = "G4:.5' C5:1! D5:.5 | E5:.5! D5:.5 G5:.95!"
    q.graj("tp", 4, fan, 0.60)
    q.graj("hn", 4, "E4:.5' G4:1! B3:.5 | C4:.5! B3:.5 E4:.95!", 0.54)
    q.tlo("tb tb hn", 4.5, [("C", 1), ("G/B", .5), ("Am", .5), ("G", .5), ("C", 1)], 0.46, "tu:31 cb:31", srodek=55, leg=0.85)
    q.werbel(4, 16, 0.25, 0.32)
    for b in (4.5, 5.5, 6.5, 7.5):
        O.nuta("timp", q.t(b), 48 if b != 5.5 else 43, 0.5, 0.52)
    q.graj("gl", 8, "E6:.25 G6:.25 C6:.5", 0.34)
    q.graj("vlp", 8, "E4+G4:.5' C4:.5'", 0.36)
    # katafalk
    ah = [("F", 1), ("C/E", 1), ("Dm7", .75), ("G", .75)]
    q.tlo("org org org org", 9.5, ah, 0.50, "orgp:36", srodek=64)
    q.tlo("va vl2", 9.5, ah, 0.30, "vc:43", srodek=60)
    q.graj("dzw", 9.5, "C5:1", 0.44)
    q.graj("vap", 13, "B4:.25' G4:.25' D4:.25' B3:.25'", 0.40)
    O.perk(WZBIERA["k"], q.t(14), 0.5, -17, 0.2, -6, szczyt=True)
    q.bum(14, 0.72, "C3", talerz="mp")
    q.tlo("org org org org", 14, [("C", 2.2)], 0.60, "orgp:36", srodek=67)
    q.tlo("tb hn hn tp", 14, [("C", 2)], 0.50, "tu:36 cb:36 vc:48", srodek=62)
    q.graj("vl", 14, "G5:1~ E5:1~", 0.50)
    q.graj("dzw", 14, "C5:1 G4:1", 0.50)
    q.gliss("hp", 16, 17, "C6", "C3", range(0, 12, 2), 0.34)


def odc_kanapa(O):
    """3:40 Własna kanapa: ciepły akord; reklama gra habanerę z Wybrzeża Moskitów na dzwonkach; przy KUP wraca fagot."""
    z = lambda s: zd("kanapa", s)
    q = Odc(O, [(0, z(0.62)), (3, z(2.10)), (6, z(3.52)), (18, P0["klamra"])])
    q.graj("cbp vcp", 0, "C2:.5!", 0.60)
    q.bum(0, 0.46)
    q.tlo("va vl2 vl", 0.5, [("C", 2.5)], 0.26, "vc:43", srodek=64)
    q.graj("gl", 3, "G5:.4 C6:.6 D6:.4 E6:.4 D6:.9", 0.40)
    q.graj("vlp", 3, "G4:.4' C5:.6' D5:.4' E5:.4' D5:.9'", 0.36)
    b = 6
    for nz in ("C", "C", "G7", "G7"):  # habanera z ujęcia z królem
        kl, bk = akord(nz)
        lo = 36 + (bk - 36) % 12
        lo = lo if lo < 43 else lo - 12
        for x, m in ((0, lo), (0.75, lo + 7), (1.0, lo + 7), (1.5, lo + 4)):
            O.nuta("cbp", q.t(b + x), m, 0.3, 0.42)
        for x in (0.5, 1.0, 1.5):
            for k in kl[:3]:
                O.nuta("vap", q.t(b + x), 55 + (k - 55) % 12, 0.2, 0.26, db=-3)
        for x in (0, 0.5, 1.0, 1.5):
            O.perk(W + f"varMetal/various/cabasa_{1 + int(x * 2)}.wav", q.t(b + x), 0.30, -21, -0.3)
        b += 2
    q.graj("mr", 6, "G4:.5 C5:.75 B4:.25 C5:.5 E5:1! D5:.5 C5:.5 D5:.75 C5:.25 B4:.5 A4:.5 G4:1.5 -:.5", 0.52)
    q.graj("gl", 8, "E6:1 D6:.5 C6:.5 D6:.75 C6:.25 B5:.5 A5:.5 G5:1", 0.28)
    b = q_b(q, z(7.36))  # BUY: moll
    q.graj("fgs", b, "G2:.5' C3:1! D3:.5' Eb3:.5' D3:.8'", 0.52)
    q.graj("vlt", b, "C5+Eb5:3.4", 0.18)
    q.graj("cbp", b + 0.5, "C2:1 -:.5 G1:1", 0.46)


def odc_klamra(O):
    """3:49 Kciuk nad przyciskiem: motyw na dzwonkach, pałac odpada, dziura; fagot zaczyna jeszcze raz i nie dogrywa ostatniej nuty."""
    z = lambda s: zd("klamra", s)
    q = Odc(O, [(0, z(0)), (4, z(1.84)), (7, z(3.10)), (12, z(5.2))])
    for b, n in ((0.3, "G5"), (1.5, "C6"), (2.3, "D6"), (3.1, "Eb6")):
        q.graj("gl hp", b, f"{n}:.8", 0.36)
    q.graj("vlt", 0, "G4+C5:3.9<", 0.18)
    q.graj("tbs fgs", 4, "F#3:.4!", 0.50)
    q.graj("vct", 4.3, "C3+F#3:2.6>", 0.28)
    q.graj("vlp", 5.2, "C5:.5' Eb5:.5'", 0.28)
    q.graj("fgs", 7.9, "G2:.6' C3:1.1! D3:.6' Eb3:.9'", 0.48)
    q.graj("vcp", 7.9, "G2:.6' C3:1.1! D3:.6' Eb3:.9'", 0.40)


ODCINKI = [odc_idea, odc_budzisz, odc_stawka, odc_pytanie, odc_glupcy, odc_krol, odc_dzungla, odc_bieg, odc_bank, odc_polowa, odc_rodzina, odc_kapelusz, odc_brzeg, odc_czekaja, odc_prawda, odc_ofiary, odc_flota, odc_hymn, odc_walc, odc_odpowiedz,
           odc_pogrzeb, odc_kanapa, odc_klamra]

# stół mikserski: ile dB w górę albo w dół gra cały odcinek
ODC_DB = dict(pytanie=1.5, glupcy=1.0, rodzina=1.5, kapelusz=-2.5, ofiary=3.0, hymn=1.0, walc=3.0, odpowiedz=2.0, kanapa=1.5, klamra=1.5)


def _jeden(a):
    """Jeden odcinek w osobnym procesie: nagrany kawałek ścieżki bez pogłosu i do pogłosu."""
    i, okno = a
    O = Orkiestra(CALY, seed=40 + i)
    if okno:
        sl = {n: getattr(O, n) for n in ("nuta", "perk")}
        O.nuta = lambda ins, t, *b, **k: sl["nuta"](ins, t, *b, **k) if okno[0] - 2 < t < okno[1] else None
        O.perk = lambda p, t, *b, **k: sl["perk"](p, t, *b, **k) if okno[0] - 2 < t < okno[1] + 3 else None
    ODCINKI[i](O)
    x = np.flatnonzero(np.abs(O.sucho).max(1) > 0)
    a0, a1 = (x[0], x[-1] + 1) if len(x) else (0, 0)
    g = np.float32(10 ** (ODC_DB.get(ODCINKI[i].__name__[4:], 0) / 20))
    return i, a0, O.sucho[a0:a1] * g, O.mokro[a0:a1] * g, O.ile, O.dalekie, O.spis


def zagraj(okno=None):
    from multiprocessing import Pool
    O = Orkiestra(CALY)
    spis = []
    with Pool(4) as p:
        for i, a0, s, m, ile, dal, sp in p.imap_unordered(_jeden, [(i, okno) for i in range(len(ODCINKI))]):
            O.sucho[a0:a0 + len(s)] += s
            O.mokro[a0:a0 + len(m)] += m
            O.ile += ile
            O.dalekie |= dal
            spis += [(ODCINKI[i].__name__, *n) for n in sp]
    return O, spis


# głośność całości: środek −19 LUFS; w pokazie bez lektora gra pełnym głosem, pod lektorem 8 dB ciszej (Podręcznik, rozdział 8)
POZIOM = -19.0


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
    O, spis = zagraj(okno)
    a = O.miks()
    k0, k1 = (int(okno[0] * SR), int(okno[1] * SR)) if okno else (0, int(CALY * SR))
    b = a[k0:k1] if okno else a[: int((CALY) * SR)]
    g = 10 ** ((POZIOM - lufs(waga_k(b))) / 20)
    b, zysk = ogranicz(b * g)
    print(f"nut {O.ile}, wzmocnienie {20 * np.log10(g):.1f} dB, ogranicznik najwyżej {20 * np.log10(zysk.min()):.1f} dB, czynny w {100 * (zysk < 0.99).mean():.1f} % czasu; poza skalą próbek: {sorted(O.dalekie) or 'brak'}")
    if not okno:
        b[-int(0.35 * SR):] *= np.linspace(1, 0, int(0.35 * SR))[:, None]
        tabela(b, "muzyka")
        import json
        (HERE / "build/muzyka_nuty.json").write_text(json.dumps(spis))
    if "--lektor" in sys.argv:
        b = b * pod_lektora(len(b))
        tabela(b, "pod lektorem")
    zapisz(b, HERE / "build" / ("muzyka_wycinek.wav" if okno else "muzyka_lektor.wav" if "--lektor" in sys.argv else "muzyka.wav"))
