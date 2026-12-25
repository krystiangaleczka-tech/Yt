r"""Muzyka filmu „Star Wars Was Never Planned”: oryginalne kompozycje dla tematów z rozpiski (`dane.temat_muzyki`).

Grają prawdziwe instrumenty z banku FluidR3_GM.sf2 (MIT) przez FluidSynth; spis licencji: docs/filmy/gwiezdne-wojny/LICENCJE_DZWIEKU.md.
W żadnym temacie nie ma cytatu ani naśladowania muzyki z „Gwiezdnych wojen”: fanfara to sobotni serial z lat 30., reszta to rytmy rzeczy z filmu.

Motyw przewodni „numer” (M1–M4) wystukuje jeden dźwięk i przeskakuje na inny, jak numer na okładce. Wraca w każdym temacie:
szybki w maszynie, w zwolnieniu w odmowie, a w ostatnim ujęciu na fortepianie, bez dźwięku, który by go zamknął.

Cięcia wypadają na „raz” (partytura.siatka), chwile gagów i uderzeń pochodzą z tych samych funkcji cz_<klucz>(), z których gra obraz.

  python3 -I output/gwiezdne-wojny/dzwiek_baza.py            → dzwiek_en/muzyka.m4a
  python3 -I output/gwiezdne-wojny/dzwiek_baza.py --nuty     — sama kontrola nut, bez grania
"""
import os
import shutil
import subprocess
import sys
import tempfile
import wave
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))

import render  # noqa: E402  (dokłada ścieżkę rozpiski)
import dane  # noqa: E402
import efekty  # noqa: E402
from lektor import okna_glosu, sciszanie, sl  # noqa: E402
from partytura import Partytura, siatka, st  # noqa: E402

SR = 44100
OUT = HERE / "dzwiek_en"
MUZYKA_DB = -21.5         # głośność tematu przed ściszeniem (jak w NVIDII i Nintendo)
POD_LEKTOREM_DB = -8.5    # Podręcznik → Dźwięk, zasada 5
STYL = {"maszyna": 0.6, "serial": 0.8, "pisanie": -1.0, "zlom": 0.6, "kryzys": 0.3, "numery": -0.2, "ranczo": -0.6, "kontrakt": -0.4, "odmowa": -1.6, "cisza": -5.0}

# Motyw „numer”: (ćwierćnuta w takcie, długość, stopień gamy)
M1 = [(0, .42, 1), (.5, .42, 1), (1, .42, 3), (1.5, .9, 2), (2.5, .42, 4), (3, .9, 5)]
M2 = [(0, .42, 5), (.5, .42, 5), (1, .42, 7), (1.5, .9, 6), (2.5, .42, 4), (3, .9, 3)]
M3 = [(0, .9, 4), (1, .42, 3), (1.5, .42, 2), (2, .9, 1), (3, .9, 0)]
M4 = [(0, .42, 1), (.5, .42, 2), (1, .42, 3), (1.5, .42, 4), (2, 1.8, 5)]
MOTYW = [M1, M2, M3, M4]


# ---------- narzędzia kompozytora ----------

class Blok:
    """Jeden temat na kolejnych ujęciach: partytura, takty i chwile z obrazu liczone od początku bloku."""

    def __init__(self, temat, a, b, ujecia, bpm, takt=4):
        self.temat, self.a, self.dur = temat, a, b - a
        self.p = Partytura(f"{temat}_{a:05.1f}", b - a)
        self.takty, self.tempo = siatka([(k, s) for k, _t, s in ujecia], bpm, takt)
        self.start = {k: t - a for k, t, _s in ujecia}
        self.sek = {k: s for k, _t, s in ujecia}
        self.klucze = [k for k, _t, _s in ujecia]
        self.przystanki, self.tlumiki = [], []     # (od, do, dB) i (od, do, górna granica Hz)

    def c(self, k):
        """Chwile ujęcia z rysunku (cz_<klucz>)."""
        if not hasattr(self, "_c"):
            self._c = {}
        if k not in self._c:
            self._c[k] = efekty._cz(k)
        return self._c[k]

    def t(self, k, s=0.0):
        return self.start[k] + s

    def slowo(self, k, w, n=1):
        return self.start[k] + sl(k, w, n)

    def kon(self, k):
        return self.start[k] + self.sek[k]

    def takty_uj(self, *klucze):
        return [x for x in self.takty if x.klucz in klucze]

    def cisza(self, od, do, db=-60.0):
        self.przystanki.append((od, do, db))


def troj(d, ton, skala="moll", odwr=0):
    """Trójdźwięk na stopniu d, w przewrocie odwr."""
    a = [st(d, ton, skala), st(d + 2, ton, skala), st(d + 4, ton, skala)]
    for _ in range(odwr):
        a = a[1:] + [a[0] + 12]
    return a


def melodia(p, glos, tk, fraza, ton, skala, sila, od=0.0, do=99.0, skok=1.0):
    """Fraza w takcie; nuty poza taktem albo poza [od, do] (sekundy bloku) wypadają."""
    for b, dl, d in fraza:
        t = tk.t + b * skok * tk.beat
        if b * skok < tk.n - 0.05 and od <= t < do:
            p.nuta(glos, t, min(dl * skok, tk.n - b * skok) * tk.beat, st(d, ton, skala), sila + (6 if b in (0, 1.5) else 0))


def rytm(p, glos, tk, wzor, nuty, sila, dl=0.1, od=0.0, do=99.0):
    """Szesnastki: znak we wzorze → nuta (cyfra = numer w liście nuty), wielka przerwa = kropka."""
    for i in range(int(tk.n * 4)):
        z = wzor[i % len(wzor)]
        t = tk.t + i * tk.beat / 4
        if z != "." and od <= t < do:
            p.nuta(glos, t, dl, nuty[int(z)], sila + (8 if i % 4 == 0 else 0))


# ---------- tematy ----------

def maszyna(b):
    """d-moll: szelest czcionek w perkusji, pizzicato, kontrabas, klarnet z motywem „numer”."""
    p, D = b.p, 62
    p.glos("pizz", 45, 96, 50); p.glos("bas", 32, 104, 62); p.glos("klar", 71, 88, 74); p.glos("cel", 8, 78, 84)
    p.glos("fp", 0, 88, 58); p.glos("smy", 48, 74, 64); p.glos("wlcz", 42, 86, 56); p.glos("trem", 44, 76, 70); p.glos("kot", 47, 104, 64)
    p.glos("perk", perkusja=True)
    stopnie = [1, 3, 4, 5]
    for tk in b.takty:
        k, d = tk.klucz, stopnie[tk.nr % 4]
        if k in ("d_tytul", "d_plan", "d_koniec", "d_ojciec05"):
            continue
        ak, bas = troj(d, 50), st(d, 38)
        if bas > 45:
            bas -= 12
        cienko = k == "d_pytanie"
        if k in ("d_sekret", "d_pojedynek"):                       # pojedynek cieni: tremolo i kotły w chwili zderzeń (niżej), bez melodii
            p.akord("trem", tk.t, dl_ := tk.n * tk.beat * .98, [ak[0] + 12, ak[1] + 12, ak[2] + 12], 60)
            p.nuta("wlcz", tk.t, dl_, bas + (12 if bas < 36 else 0), 74)
            for q in range(tk.n * 2):
                p.nuta("bas", tk.t + q * tk.beat / 2, tk.beat * .35, bas, 78 if q % 2 == 0 else 58)
            continue
        for q in range(tk.n):
            t = tk.t + q * tk.beat
            if q % 2 == 0:
                p.nuta("bas", t, tk.beat * .8, bas if q % 4 == 0 else st(d + 4, 38) - (12 if st(d + 4, 38) > 48 else 0), 82 if q == 0 else 70)
            p.akord("pizz", t + tk.beat / 2, tk.beat * .4, ak, 58 if cienko else 66)
        melodia(p, "klar", tk, MOTYW[tk.nr % 4], D, "moll", 60 if cienko else 74)
        if not cienko:
            melodia(p, "cel", tk, MOTYW[tk.nr % 4], D + 12, "moll", 50)
            if k not in ("d_calosc", "d_inny"):
                rytm(p, "perk", tk, "0.10.01.0.110.1.", (75, 33), 34)
        if k in ("d_cztery", "d_bilans"):
            p.akord("smy", tk.t, tk.n * tk.beat * .96, [ak[0] + 12, ak[2] + 12], 62)
    if "d_sekret" in b.start:
        c = b.c("d_sekret")
        for i, q in enumerate([*c["ciosy"], c["spycha"]]):
            p.nuta("kot", b.t("d_sekret", q), .5, (38, 41, 36, 43)[i % 4], 104 if q else 112)
        t0 = b.t("d_sekret", c["dlon"])                       # dłoń ojca: wszystko staje, zostaje jeden akord
        p.akord("fp", t0, 1.6, [38, 50, 57, 62], 74, .03)
    if "d_calosc" in b.start:
        for q in b.c("d_calosc")["macha"]:
            p.nuta("kot", b.t("d_calosc", q), .3, 45, 60)
    if "d_inny" in b.start:                                   # duch wyskakuje na sprężynie: czelesta w górę
        t0 = b.t("d_inny", b.c("d_inny")["duch"])
        for i, w in enumerate((62, 65, 69, 74, 77, 81)):
            p.nuta("cel", t0 + i * .055, .5, w, 78 - 3 * i)
    if "d_cztery" in b.start:
        c = b.c("d_cztery")
        p.nuta("kot", b.t("d_cztery", c["odrywa"]), .4, 45, 78)
        p.nuta("kot", b.t("d_cztery", c["four"]), .6, 38, 98)
    if "d_pytanie" in b.start:
        b.cisza(b.slowo("d_pytanie", "plan") + .30, b.kon("d_pytanie"))
    if "d_tytul" in b.start:
        t0, c = b.t("d_tytul"), b.c("d_tytul")
        p.nuta("wlcz", t0 + .1, c["ud"] + .2, 38, 60)
        p.akord("fp", t0 + c["ud"], 2.4, [26, 38, 45], 88)
        p.nuta("kot", t0 + c["ud"], 1.4, 38, 100)
        kon = b.kon("d_tytul")                                # werbel i smyczki podnoszą kurtynę przed pierwszym aktem
        p.akord("trem", kon - 1.5, 1.5, [57, 62, 65], 74)
        p.gest("trem", kon - 1.5, kon, 40, 118)
        for i in range(22):
            p.nuta("perk", kon - 1.32 + i * .06, .05, 38, 30 + i * 2.4)
    if "d_bilans" in b.start:                                 # klapki kalendarza: akcent, kiedy każda para liczb staje
        for i, q in enumerate(b.c("d_bilans")["laduje"]):
            p.nuta("kot", b.t("d_bilans", q), .6, 38 + (0, 3, 5, 7)[i % 4], 96)
    if "d_plan" in b.start:
        t0 = b.t("d_plan")
        kon = b.slowo("d_plan", "plan") + .35
        p.nuta("wlcz", t0 + .05, kon - t0, 45, 62)
        for i, w in enumerate((62, 62, 65, 64)):
            if t0 + .1 + i * .42 < kon:
                p.nuta("klar", t0 + .1 + i * .42, .4, w, 62)
        b.cisza(kon, b.kon("d_plan"))
    if "d_pojedynek" in b.start:                              # ten sam pojedynek co w pierwszej klatce filmu, pół tonu ciemniej w kotłach
        c = b.c("d_pojedynek")
        for i, q in enumerate([*c["ciosy"], c["puszcza"]]):
            p.nuta("kot", b.t("d_pojedynek", q), .5, (38, 41, 36, 43)[i % 4], 106)
        p.gest("trem", b.t("d_pojedynek", c["zwarcie"]), b.t("d_pojedynek", c["puszcza"]), 62, 116)
    if "d_ojciec05" in b.start:                               # cień: niski akord, motyw „numer” w wiolonczelach, na końcu zostaje kwinta
        t0, c = b.t("d_ojciec05"), b.c("d_ojciec05")
        p.nuta("kot", t0 + c["wytraca"], .8, 38, 112)
        q = t0 + c["cien"]
        kon = t0 + c["rozjazd"][0] + .5                       # muzyka gaśnie, kiedy połówki kadru odjeżdżają
        p.akord("trem", q, kon - q, [50, 57, 62], 58)
        p.nuta("wlcz", q, kon - q, 38, 78)
        p.nuta("kot", t0 + c["tnie"], 1.2, 38, 118)
        p.akord("fp", t0 + c["tnie"], 1.6, [26, 38, 45], 84)
        p.nuta("kot", q + .3, 1.6, 38, 92)
        for i, w in enumerate((50, 50, 53, 52, 50)):
            if c["kartka"] + .3 + i * .55 < c["tnie"] - .3:
                p.nuta("klar", t0 + c["kartka"] + .3 + i * .55, .5, w + 12, 56)
        p.akord("fp", t0 + c["luk"][1], .9, [38, 45, 50], 60, .04)
    if "d_koniec" in b.start:                                 # motyw wolno na fortepianie; ostatni dźwięk zostaje otwarty
        t0, dl = b.t("d_koniec"), b.sek["d_koniec"]
        cw = (dl - 2.6) / 8
        for i, (bas, ak) in enumerate((([38], [50, 57, 62, 65]), ([43], [50, 55, 59, 62]))):
            p.nuta("wlcz", t0 + .15 + i * 4 * cw, 4 * cw, bas[0], 58)
            p.akord("fp", t0 + .15 + i * 4 * cw, 4 * cw, ak, 50, .05)
        for i, w in ((0, 74), (1, 74), (2, 77), (3, 76), (4, 79), (5, 79), (6, 81)):
            p.nuta("fp", t0 + .15 + i * cw, cw * 1.3, w, 62)
            p.nuta("cel", t0 + .15 + i * cw, cw, w, 44)
        q = t0 + .15 + 8 * cw
        p.akord("fp", q, b.kon("d_koniec") - q, [38, 50, 57, 64], 54, .07)
        p.nuta("wlcz", q, b.kon("d_koniec") - q, 38, 52)
        p.nuta("fp", q + .5, 2.0, 76, 58)


S1 = [(0, .7, 3), (.75, .2, 4), (1, .9, 5), (2, .45, 6), (2.5, .45, 5), (3, .9, 3)]
S2 = [(0, .7, 2), (.75, .2, 3), (1, .9, 4), (2, .45, 5), (2.5, .45, 4), (3, .9, 2)]
S3 = [(0, .45, 1), (.5, .45, 3), (1, .45, 5), (1.5, .45, 6), (2, 1.4, 8), (3.5, .4, 7)]
S4 = [(0, .9, 6), (1, .45, 5), (1.5, .45, 4), (2, 1.9, 5)]
FANFARA = [(S1, 1), (S2, 5), (S3, 1), (S4, 4)]


def serial(b):
    """B-dur: fanfara sobotnich seriali. Pełna orkiestra tylko tam, gdzie mówi serial; reszta ujęć ma własny skład."""
    p, B, dur = b.p, 58, "dur"
    p.glos("trab", 56, 84, 74); p.glos("puz", 57, 80, 50); p.glos("tuba", 58, 96, 62); p.glos("rog", 60, 82, 44)
    p.glos("ksyl", 13, 66, 86); p.glos("pizz", 45, 98, 54); p.glos("klar", 71, 90, 72); p.glos("fag", 70, 98, 48)
    p.glos("smy", 48, 78, 64); p.glos("fp", 0, 84, 56); p.glos("wib", 11, 86, 78); p.glos("bas", 32, 104, 62); p.glos("flet", 73, 88, 74)
    p.glos("taiko", 116, 110, 64); p.glos("cich", 59, 92, 70)
    p.glos("perk", perkusja=True)

    def orkiestra(tk, sila=78, glos="trab", do=99.0, werbel=True):
        fraza, d = FANFARA[tk.nr % 4]
        melodia(p, glos, tk, fraza, B, dur, sila, do=do)
        if glos == "trab":
            melodia(p, "ksyl", tk, fraza, B + 12, dur, sila - 26, do=do)
        for q in range(tk.n):
            t = tk.t + q * tk.beat
            if t >= do:
                break
            if q % 2 == 0:
                w = st(d if q % 4 == 0 else d + 4, B - 24, dur)
                p.nuta("tuba", t, tk.beat * .7, w - (12 if w > 46 else 0), sila)
                p.nuta("perk", t, .1, 36, sila - 6)
            else:
                p.akord("rog", t, tk.beat * .4, troj(d, B - 12, dur, 1), sila - 18)
            if werbel:
                rytm_w = (0, .5, .75) if q % 2 else (0,)
                for x in rytm_w:
                    if t + x * tk.beat < do:
                        p.nuta("perk", t + x * tk.beat, .06, 38, sila - 34 + (10 if x == 0 else 0))

    def marsz(tk, bas, off, sila=70, skala="dur", ton=B, do=99.0):
        """Krok: bas na raz i trzy, odpowiedź na dwa i cztery."""
        d = (1, 5, 1, 4)[tk.nr % 4]
        for q in range(tk.n):
            t = tk.t + q * tk.beat
            if t < do:
                if q % 2 == 0:
                    w = st(d if q % 4 == 0 else d + 4, ton - 24, skala)
                    p.nuta(bas, t, tk.beat * .6, w + (12 if w < 34 else 0), sila)
                else:
                    p.akord(off, t, tk.beat * .35, troj(d, ton - 12, skala, 1), sila - 14)

    for tk in b.takty:
        k = tk.klucz
        if k == "flash_chce":
            orkiestra(tk)
            if tk.i == 0:
                p.nuta("perk", tk.t, 1.2, 49, 72)
        elif k == "serial_srodek":
            orkiestra(tk, 74, do=b.t(k, b.c(k)["tabl"]))
        elif k == "flash_odmowa":
            marsz(tk, "fag", "pizz", 72, "moll", 55, b.t(k, b.c(k)["trzask"]))
        elif k == "flash_wlasny":                              # kwartet w restauracji
            d = (1, 6, 2, 5)[tk.nr % 4]
            for q in range(tk.n):
                p.nuta("bas", tk.t + q * tk.beat, tk.beat * .9, st(d + (0, 2, 4, 2)[q % 4], 34, dur), 74)
                if q % 2:
                    p.nuta("perk", tk.t + q * tk.beat, .1, 42, 44)
                p.nuta("perk", tk.t + (q + .66) * tk.beat, .1, 51, 32)
            p.akord("fp", tk.t + tk.beat * .66, tk.beat * 1.1, troj(d, 46, dur, 1) + [st(d + 6, 46, dur) + 12], 52)
            melodia(p, "wib", tk, [(0, .6, d), (.66, .3, d + 2), (1, 1.2, d + 4), (2.66, 1.0, d + 1)], B, dur, 60)
        elif k == "d_agent":
            marsz(tk, "pizz", "pizz", 62, "moll", 55)
        elif k == "forteca":
            rowno = tk.t < b.t(k, b.c(k)["chlopi"]) - .1
            for q, s in ((0, 96), (1.5, 62), (2, 84), (3, 60), (3.5, 66)):
                if q < tk.n:
                    p.nuta("taiko", tk.t + (q + (0 if rowno else (.0, .22, -.17, .3, .1)[int(q)])) * tk.beat, .5, 43 if q in (0, 2) else 47, s)
            melodia(p, "flet", tk, [(0, 1.4, 1), (1.5, .45, 3), (2, 1.3, 2)] if tk.i % 2 == 0 else [(0, .9, 5), (1, .9, 4), (2, 1.4, 3)], 69, "japonska", 62)
        elif k == "studia_nie":
            marsz(tk, "tuba", "klar", 74)
            melodia(p, "flet", tk, [(0, .4, 3), (.5, .4, 4), (1, .4, 5), (2, .4, 5), (2.5, .4, 4), (3, .8, 3)], B + 12, dur, 58)
        elif k == "ladd_tak":
            d = (1, 6, 4, 5)[tk.nr % 4]
            do = b.t(k, b.c(k)["tak"]) - .35
            if tk.t < do:
                p.akord("smy", tk.t, min(tk.kon, do) - tk.t, troj(d, B, dur), 60)
                melodia(p, "rog", tk, [(0, 1.8, d + 4), (2, 1.8, d + 2)], B - 12, dur, 62, do=do)
        elif k == "prawa_zabawki":
            marsz(tk, "pizz", "pizz", 60, do=b.t(k, b.c(k)["zmiata"]))
        elif k == "montaz_troje":
            orkiestra(tk, 72, werbel=False)
            rytm(p, "perk", tk, "0.1.", (42, 44), 40)
        elif k in ("kurtz_pomysl", "kurtz_srodek"):            # skradanie
            d = (1, 4, 1, 5)[tk.nr % 4]
            for q in range(tk.n):
                p.nuta("pizz", tk.t + q * tk.beat, tk.beat * .4, st(d + (0, 2, 4, 2)[q % 4], 43, "moll"), 74 if q % 2 == 0 else 60)
                if k == "kurtz_pomysl" and q % 4 in (1, 3):
                    p.nuta("fag", tk.t + (q + .5) * tk.beat, tk.beat * .35, st(d + 4, 43, "moll"), 66)
        elif k == "kurtz_serial":
            orkiestra(tk, 60, "cich", do=b.t(k, b.c(k)["gasnie"] + .5), werbel=False)
        elif k == "fox_nie":
            do = b.t(k, b.c(k)["uderza"])
            if tk.t < do:
                p.akord("puz", tk.t, min(tk.n * tk.beat * .9, do - tk.t), (43, 50, 55), 74)
                p.nuta("tuba", tk.t, min(tk.n * tk.beat * .9, do - tk.t), 31, 80)
        elif k == "kina32":
            d, do = (1, 6, 2, 5)[tk.nr % 4], b.t(k, b.c(k)["gasnie"])
            for q in range(tk.n):
                if tk.t + q * tk.beat < do:
                    p.nuta("bas", tk.t + q * tk.beat, tk.beat * .9, st(d + (0, 2, 4, 6)[q % 4], 34, dur), 72)
                    p.nuta("perk", tk.t + (q + (0 if q % 2 else .66)) * tk.beat, .1, 42, 36)
            melodia(p, "wib", tk, [(0, 1.4, d + 4), (1.5, .45, d + 2), (2, 1.8, d + 3)], B, dur, 58, do=do)
        elif k == "premiera_kolejka":
            orkiestra(tk, 66 + 5 * tk.i)
    s = b.start
    if "serial_srodek" in s:                                   # z telewizora leci urwany odcinek
        c, t0 = b.c("serial_srodek"), b.t("serial_srodek")
        for i, w in enumerate((70, 74, 77)):
            p.nuta("cich", t0 + c["tabl"] + .12 + i * .2, .18, w, 70)
        b.cisza(t0 + c["tabl"] + .85, t0 + c["wraca"] + .2)
        p.nuta("klar", t0 + c["wraca"] + .35, .3, 70, 58); p.nuta("klar", t0 + c["wraca"] + .7, .5, 67, 54)
    if "flash_odmowa" in s:
        c, t0 = b.c("flash_odmowa"), b.t("flash_odmowa")
        b.cisza(t0 + c["trzask"] - .02, t0 + min(c["but"], b.sek["flash_odmowa"] - .9))
        for q, w, dl in ((.1, 58, .35), (.5, 54, .8)):
            p.nuta("puz", t0 + min(c["but"], b.sek["flash_odmowa"] - .9) + q, dl, w, 66)
    if "d_agent" in s:                                         # sceptyczne „hm” klarnetu przy każdym obrocie kartki
        c, t0 = b.c("d_agent"), b.t("d_agent")
        for i, q in enumerate((c["bok"], c["do_gory"], c["tyl"])):
            p.nuta("klar", t0 + q + .12, .22, (67, 70, 74)[i], 66); p.nuta("klar", t0 + q + .38, .45, (63, 67, 70)[i], 62)
    if "ladd_tak" in s:
        t0 = b.t("ladd_tak", b.c("ladd_tak")["tak"])
        p.akord("wib", t0 + .1, 1.6, [70, 74, 77], 58, .06)
    if "prawa_zabawki" in s:                                   # kartka spada jak piórko, na końcu kurtyna
        c, t0, kon = b.c("prawa_zabawki"), b.t("prawa_zabawki"), b.kon("prawa_zabawki")
        a, z = t0 + c["zmiata"], t0 + c["wpada"]
        for i, w in enumerate((89, 86, 82, 77, 74, 70)):
            p.nuta("wib", a + (z - a) * i / 6, .5, w, 56 - i * 2)
        p.akord("fag", kon - .62, .25, [46], 80); p.akord("pizz", kon - .62, .3, [46, 58, 65], 84); p.akord("pizz", kon - .3, .3, [41, 53, 62], 84)
    if "kurtz_pomysl" in s:
        q = b.t("kurtz_pomysl", b.c("kurtz_pomysl")["lokcie"])
        p.akord("pizz", q, .4, [43, 55, 58, 62], 96); b.cisza(q + .35, q + .95, -14)
    if "kurtz_srodek" in s:                                    # trzy cyfry zjeżdżają, każda o ton niżej
        for q, w in zip(b.c("kurtz_srodek")["zjazd"], (74, 72, 70)):
            p.nuta("klar", b.t("kurtz_srodek", q), .5, w, 72); p.nuta("wib", b.t("kurtz_srodek", q), .6, w, 60)
    if "fox_nie" in s:
        q, a = b.t("fox_nie", b.c("fox_nie")["uderza"]), b.t("fox_nie", b.c("fox_nie")["spada"])
        for i in range(int((q - a) / .055)):
            p.nuta("perk", a + i * .055, .05, 38, 28 + 40 * i * .055 / max(.1, q - a))
        p.akord("puz", q, .5, [41, 48, 53], 100); p.nuta("tuba", q, .5, 29, 104)
        b.cisza(q + .45, b.kon("fox_nie"))
    if "kina32" in s:
        c, t0 = b.c("kina32"), b.t("kina32")
        b.cisza(t0 + c["gasnie"], t0 + c["zapala"] - .02)
        for i, w in enumerate((70, 74, 81)):
            p.nuta("wib", t0 + c["zapala"] + .05 + i * .28, 1.2, w, 60)
    if "premiera_kolejka" in s:                                # za szybą baru orkiestra z ulicy gra jak przez ścianę
        q, kon = b.t("premiera_kolejka", b.c("premiera_kolejka")["odjazd"]), b.kon("premiera_kolejka")
        b.tlumiki.append((q + .15, kon - .62, 520))


def pisanie(b):
    """a-moll: ołówek i skrzypce. Każdy bohater dostaje inny instrument, bo to trzy różne historie."""
    p, A = b.p, 57
    p.glos("skrz", 40, 86, 72); p.glos("fp", 0, 88, 54); p.glos("wlcz", 42, 88, 58); p.glos("fag", 70, 92, 50); p.glos("flet", 73, 88, 74)
    p.glos("pizz", 45, 94, 56); p.glos("harfa", 46, 88, 44); p.glos("smy", 49, 72, 64); p.glos("tuba", 58, 92, 60)
    p.glos("perk", perkusja=True)
    for tk in b.takty:
        k, d = tk.klucz, (1, 6, 4, 5)[tk.nr % 4]
        dl = tk.n * tk.beat
        if k == "szkice_krew":                                 # skrzypce zaczynają zdanie i urywają je jak on
            p.nuta("wlcz", tk.t, dl * .9, st(d, 45) - (12 if st(d, 45) > 52 else 0), 58)
            p.akord("fp", tk.t + tk.beat, tk.beat * 1.6, troj(d, A), 46, .04)
            melodia(p, "skrz", tk, [(0, .9, d + 4), (1, .4, d + 5), (1.5, .7, d + 4)] if tk.i % 2 == 0 else [(0, 1.4, d + 2), (1.5, .4, d + 1)], A + 12, "moll", 64)
        elif k == "szkic_general":
            for q in range(tk.n):
                w = st((1, 5, 1, 4)[q % 4], 33)
                p.nuta("tuba", tk.t + q * tk.beat, tk.beat * .5, w, 86)
                p.nuta("fag", tk.t + q * tk.beat, tk.beat * .5, w + 12, 80)
                for x in (0, .5, .75):
                    p.nuta("perk", tk.t + (q + x) * tk.beat, .05, 38, 52 if x == 0 else 36)
        elif k == "szkic_syn":
            p.akord("harfa", tk.t, dl, troj(d, 45) + troj(d, A), 60, .09)
            p.nuta("wlcz", tk.t, dl * .95, st(d, 45) - (12 if st(d, 45) > 52 else 0), 54)
            melodia(p, "skrz", tk, [(0, 1.4, d + 4), (1.5, .4, d + 5), (2, .9, d + 6), (3, .9, d + 4)], A + 12, "moll", 68)
        elif k == "szkic_dziewczyna":                          # ta sama harmonia, ale z tercją dur i lżejszym krokiem
            d = (1, 4, 6, 5)[tk.nr % 4]
            for q in range(tk.n):
                p.nuta("pizz", tk.t + q * tk.beat, tk.beat * .4, st(d + (0, 4, 2, 4)[q % 4], 48, "dur"), 68)
            melodia(p, "flet", tk, [(0, .45, d + 4), (.5, .45, d + 5), (1, .9, d + 7), (2, .45, d + 6), (2.5, .45, d + 5), (3, .9, d + 4)], 60, "dur", 64)
        elif k in ("d_jeden", "d_dwa"):                        # dwie stare strony: sam ołówek harmonii, zanim wejdą trzej bohaterowie
            for q in range(tk.n):
                p.nuta("pizz", tk.t + q * tk.beat, tk.beat * .4, st(d + (0, 2, 4, 2)[q % 4], 45), 64)
            p.nuta("wlcz", tk.t, dl * .95, st(d, 45) - (12 if st(d, 45) > 52 else 0), 56)
            melodia(p, "fag", tk, [(0, .9, d + 2), (1, .4, d + 3), (1.5, .4, d + 4), (2, 1.6, d + 1)], A, "moll", 58)
        elif k in ("sub_liczba", "sub_prosba"):                # widownia: lekko i w dur
            d = (1, 6, 4, 5)[tk.nr % 4]
            for q in range(tk.n):
                p.nuta("pizz", tk.t + q * tk.beat, tk.beat * .4, st(d + (0, 4, 2, 4)[q % 4], 48, "dur"), 66)
                p.nuta("harfa", tk.t + (q + .5) * tk.beat, tk.beat * .5, st(d + (2, 4)[q % 2], 60, "dur"), 52)
            if k == "sub_prosba":
                melodia(p, "flet", tk, [(0, .9, d + 4), (1, .45, d + 5), (1.5, .45, d + 4), (2, 1.6, d + 2)], 60, "dur", 58)
        elif k == "d_trzy":
            do = b.t(k, b.c(k)["zderzenie"])
            for q in range(tk.n):
                t = tk.t + q * tk.beat
                if t < do - .1:
                    p.nuta(("fag", "skrz", "flet")[q % 3], t, tk.beat * .9, (45, 69, 76)[q % 3], 66)
                    p.nuta("pizz", t + tk.beat / 2, .2, (57, 64)[q % 2], 56)
    if "sub_liczba" in b.start:
        for i, w in enumerate((60, 64, 67, 72, 76)):
            p.nuta("harfa", b.t("sub_liczba", b.c("sub_liczba")["obrot"]) + i * .05, .8, w, 74)
    if "sub_prosba" in b.start:
        t0 = b.t("sub_prosba", b.c("sub_prosba")["kartki"])
        for i, w in enumerate((60, 64, 67, 72, 76, 79, 84)):
            p.nuta("harfa", t0 + i * .07, 1.2, w, 80)
        p.akord("smy", t0 + .3, max(.8, b.kon("sub_prosba") - t0 - .5), [60, 64, 67, 72], 62)
    if "d_trzy" in b.start:                                    # trzy tony, które nie składają się w akord
        q = b.t("d_trzy", b.c("d_trzy")["zderzenie"])
        p.nuta("fag", q, 1.3, 50, 82); p.nuta("skrz", q, 1.3, 68, 72); p.nuta("flet", q, 1.3, 78, 70)
        for i, w in enumerate((57, 60, 64)):
            p.nuta("pizz", b.kon("d_trzy") - .75 + i * .22, .25, w, 58)


def zlom(b):
    """e-moll, 1976: funk z klawinetem i basem, a zamiast bębnów rury, dzwonki krowie i puszki."""
    p = b.p
    p.glos("bas", 33, 108, 62); p.glos("klaw", 7, 70, 82); p.glos("ago", 113, 84, 40); p.glos("drw", 115, 78, 88); p.glos("git", 28, 74, 46)
    p.glos("deta", 61, 78, 70); p.glos("trem", 44, 78, 64); p.glos("glo", 9, 70, 80)
    p.glos("perk", perkusja=True)
    riff = {0: 0, 3: 0, 4: 3, 6: 5, 8: 0, 11: 7, 12: 5, 14: 3}
    for tk in b.takty:
        k, zm = tk.klucz, (0, 0, 5, 3)[tk.nr % 4]
        c, do, od, pelny = b.c(k), 99.0, 0.0, k in ("ilm_magazyn", "d_kokpit")
        if k == "fox_efekty":
            do = b.t(k, c["gasi"])
        elif k == "d_budzet":
            od, do = b.t(k, c["rozbija"]), b.t(k, c["siada"]) - .05
        elif k == "d_lampa":
            do = b.t(k, c["blysk"]) - .02
        for i in range(tk.n * 4):
            t, m = tk.t + i * tk.beat / 4, i % 16
            if not od <= t < do:
                continue
            if m in riff:
                p.nuta("bas", t, tk.beat * .34, 40 + zm + riff[m], 88 if m in (0, 8) else 74)
            if m in (2, 5, 7, 10, 13, 15) and k != "d_lampa":
                p.akord("klaw", t, tk.beat * .16, [64 + zm, 67 + zm, 71 + zm], 60 if m in (2, 10) else 46)
            if m in (4, 12):
                p.nuta("ago", t, .1, 67, 84 if pelny else 60)
            if m in (0, 3, 6, 10, 12):
                p.nuta("drw", t, .08, (60, 67, 72)[m % 3], 58)
            if pelny:
                if m in (0, 7, 10):
                    p.nuta("perk", t, .1, 36, 92)
                if m in (4, 12):
                    p.nuta("perk", t, .1, 38, 76)
                p.nuta("perk", t, .05, 42, 50 if m % 2 == 0 else 34)
                if m in (0, 6, 11):
                    p.nuta("perk", t, .08, 56, 46)
        if pelny and tk.i % 2 == 1:
            melodia(p, "deta", tk, [(0, .3, 5), (.75, .3, 5), (1.5, .8, 7), (3, .6, 8)], 52, "moll", 70, do=do)
    if "ilm_magazyn" in b.start:
        c = b.c("ilm_magazyn")
        b.cisza(b.t("ilm_magazyn", c["klinuje"]), b.t("ilm_magazyn", c["puszcza"]) - .02, -16)
    if "d_lampa" in b.start:                                   # flesz się ładuje, smyczki rosną, błysk urywa wszystko
        c, k = b.c("d_lampa"), "d_lampa"
        a, z = b.t(k, c["najazd"]), b.t(k, c["blysk"])
        p.akord("trem", a, z - a, [64, 67, 71, 76], 80); p.gest("trem", a, z, 25, 122)
        b.cisza(z, z + .5); p.nuta("glo", z + .55, 1.0, 88, 58); p.nuta("glo", z + .8, 1.0, 83, 50)
    if "d_budzet" in b.start:
        p.akord("deta", b.t("d_budzet", b.c("d_budzet")["rozbija"]), .5, [52, 59, 64], 92)
        q = b.t("d_budzet", b.c("d_budzet")["siada"])
        p.nuta("glo", q + .1, .8, 76, 50); p.nuta("drw", q + .75, .1, 60, 60); p.nuta("drw", q + 1.0, .1, 55, 60)
    if "d_kokpit" in b.start:
        b.cisza(b.t("d_kokpit", b.c("d_kokpit")["dzwoni"]) - .05, b.kon("d_kokpit"), -16)


def kryzys(b):
    """c-moll: ostinato niskich smyczków, tykanie i serce w kotłach."""
    p, C = b.p, 48
    p.glos("wlcz", 42, 104, 54); p.glos("kb", 43, 104, 66); p.glos("trem", 44, 80, 72); p.glos("kot", 47, 104, 62); p.glos("fp", 0, 90, 50)
    p.glos("pizz", 45, 96, 58); p.glos("fag", 70, 96, 46); p.glos("lod", 98, 62, 84); p.glos("smy", 48, 78, 66)
    p.glos("perk", perkusja=True)
    ost = (0, 0, 3, 0, 2, 0, 7, 0)
    for tk in b.takty:
        k, c, zm = tk.klucz, b.c(tk.klucz), (0, 0, -4, -2)[tk.nr % 4]
        od, do, gesto, sila = 0.0, 99.0, False, 76
        if k == "fox_stop":                                    # mróz: zostaje wysoki, nieruchomy akord
            if tk.i == 0:
                p.akord("trem", tk.t, b.sek[k], [72, 75, 79], 62); p.gest("trem", tk.t, b.kon(k), 60, 112)
            melodia(p, "lod", tk, [(0, .4, 5), (.5, .4, 3), (1, .4, 1), (2, .4, 5), (2.5, .4, 3), (3, .4, 1)], 72, "moll", 50)
            p.nuta("perk", tk.t, .1, 33, 46); p.nuta("perk", tk.t + 2 * tk.beat, .1, 33, 40)
            continue
        if k == "hala_smiech":                                 # ekipa się śmieje, więc śmieje się i fagot
            for q in range(tk.n):
                p.nuta("pizz", tk.t + q * tk.beat, tk.beat * .4, C + (0, 7, 3, 7)[q % 4], 76)
            melodia(p, "fag", tk, [(0, .25, 5), (.5, .25, 4), (1, .25, 3), (1.5, .25, 3), (2, .25, 5), (2.5, .25, 4), (3, .5, 1)], C, "moll", 72)
            continue
        if k == "pustynia_deszcz":
            gesto = tk.t >= b.t(k, c["leje"]) - .1
            sila = 84 if gesto else 62
        elif k == "ilm_garstka":
            do, gesto = b.t(k, c["podnosi"]), tk.i >= tk.ile / 2 - .5
        elif k == "montaz_kosz":
            do = b.t(k, c["laduje"])
        elif k == "finansuje":
            gesto = tk.t >= b.t(k, c["sejf"]) - .1
        for i in range(tk.n * 2):
            t = tk.t + i * tk.beat / 2
            if od <= t < do:
                w = C + zm + ost[i % 8]
                p.nuta("wlcz", t, tk.beat * .36, w, sila + (12 if i % 8 == 0 else 0))
                p.nuta("kb", t, tk.beat * .3, w - 12, sila - 8)
                if gesto:
                    p.nuta("pizz", t + tk.beat / 4, tk.beat * .2, w + 12, sila - 12)
                if i % 2:
                    p.nuta("perk", t, .06, 33, 38)
        for q, s in ((0, 88), (.42, 62)):
            if od <= tk.t + q * tk.beat < do:
                p.nuta("kot", tk.t + q * tk.beat, .4, 36 + max(0, zm), s)
        if gesto and tk.t < do:
            p.akord("trem", tk.t, min(do - tk.t, tk.n * tk.beat * .98), [C + 12 + zm, C + 15 + zm + (1 if zm else 0), C + 19 + zm], 70)
    if "fox_stop" in b.start:
        p.akord("fp", b.t("fox_stop", b.c("fox_stop")["lod"]), 1.6, [24 + 12, 48, 51], 92)
    if "ilm_garstka" in b.start:
        q = b.t("ilm_garstka", b.c("ilm_garstka")["podnosi"])
        b.cisza(q, q + .5); p.nuta("lod", q + .55, 1.2, 84, 58); p.nuta("lod", q + .95, 1.2, 79, 50)
    if "montaz_kosz" in b.start:
        c, k = b.c("montaz_kosz"), "montaz_kosz"
        a, z = b.t(k, c["spada"]), b.t(k, c["laduje"])
        for i in range(8):
            p.nuta("fp", a + (z - a) * i / 8, .25, (72, 70, 67, 65, 63, 60, 58, 55)[i], 70)
        p.akord("fp", z, 1.2, [36, 43, 48], 88)
    if "finansuje" in b.start:
        p.akord("fp", b.t("finansuje", b.c("finansuje")["sejf"]), 1.4, [36, 43, 48, 51], 92)


def numery(b):
    """g-moll: zegar numerów. Marimba liczy ósemki, bas idzie po schodach, a klarnet wraca z motywem „numer”."""
    p, G = b.p, 55
    p.glos("mar", 12, 98, 46); p.glos("wib", 11, 84, 80); p.glos("bas", 32, 100, 62); p.glos("klar", 71, 84, 72); p.glos("wlcz", 42, 92, 56)
    p.glos("pizz", 45, 92, 58); p.glos("harfa", 46, 86, 44); p.glos("szklo", 92, 72, 70); p.glos("smy", 49, 72, 64); p.glos("fag", 70, 90, 50)
    p.glos("fp", 0, 84, 56); p.glos("kot", 47, 100, 62); p.glos("drw", 115, 66, 84)
    p.glos("perk", perkusja=True)

    def zegar(tk, d, sila=66, bas=True, tyk=True, od=0.0, do=99.0, skala="moll", ton=G):
        ak = troj(d, ton, skala, 1)
        wz = (0, 1, 2, 1, 0, 2, 1, 2)
        for i in range(tk.n * 2):
            t = tk.t + i * tk.beat / 2
            if od <= t < do:
                p.nuta("mar", t, tk.beat * .4, ak[wz[i % 8]], sila + (8 if i % 4 == 0 else 0))
                if tyk:
                    p.nuta("drw", t, .06, 76 if i % 2 == 0 else 69, 44 if i % 2 == 0 else 32)
        if bas:
            for q in range(0, tk.n, 2):
                if od <= tk.t + q * tk.beat < do:
                    w = st(d if q % 4 == 0 else d + 4, 31, skala)
                    p.nuta("bas", tk.t + q * tk.beat, tk.beat * 1.5, w, sila + 8)

    for tk in b.takty:
        k, d, c = tk.klucz, (1, 6, 3, 7)[tk.nr % 4], b.c(tk.klucz)
        dl = tk.n * tk.beat
        if k == "fox_drugi":
            zegar(tk, d, od=b.t(k, c["kartka"]) + .15)
        elif k == "brackett_wejscie":
            zegar(tk, d, 62, tyk=False)
            rytm(p, "drw", tk, "0.120.12", (79, 72, 72), 44, .06)
            melodia(p, "wib", tk, MOTYW[tk.nr % 4], G + 12, "moll", 54)
        elif k == "brackett_duch":
            zegar(tk, d, 54, bas=False)
        elif k == "lucas_ojciec":
            do = b.t(k, c["sklada"])
            zegar(tk, d, 62 + 4 * tk.i, do=do)
            if tk.t < do:
                melodia(p, "wlcz", tk, [(0, 1.9, d + 4), (2, .9, d + 5), (3, .9, d + 4)], G - 12, "moll", 78, do=do)
        elif k == "d_skok":
            zegar(tk, 1, 58, bas=tk.t < b.t(k, c["two"]))
        elif k == "d_wniosek":
            p.akord("harfa", tk.t, dl, [x - 12 for x in troj(d, G)] + troj(d, G), 54, .07)
            if tk.i % 2 == 1:
                melodia(p, "klar", tk, M3, G + 12, "moll", 54)
        elif k == "liczenie":
            zegar(tk, d, 66)
            p.nuta("wib", tk.t, tk.beat, st(d + 4, G + 12), 52)
        elif k == "trzy_puste":
            zegar(tk, d, 52, bas=tk.t < b.t(k, c["rolety"][-1]), tyk=False, do=b.t(k, c["rolety"][-1]))
        elif k == "dopis":                                     # terkot staje i rusza jaśniejszym tonem
            zegar(tk, d, 62, do=b.t(k, c["stop"]))
            zegar(tk, (1, 5, 6, 4)[tk.nr % 4], 70, od=b.t(k, c["rusza"]), skala="dur", ton=58)
        elif k == "lucas_wersja":
            zegar(tk, d, 64)
            melodia(p, "klar", tk, MOTYW[tk.nr % 4], G + 12, "moll", 62)
        elif k == "kurtz_nieprawda":
            for q in range(tk.n):
                p.nuta("pizz", tk.t + q * tk.beat, tk.beat * .4, st(d + (0, 4)[q % 2], 43), 72)
            melodia(p, "fag", tk, MOTYW[(tk.nr + 1) % 4], G - 12, "moll", 68)
        elif k == "d_szostka":
            zegar(tk, d, 56, bas=False, do=b.t(k, c["pac"][0]) - .05)
        elif k == "uczciwie":
            p.akord("harfa", tk.t, dl, [x - 12 for x in troj(d, G)] + troj(d, G), 58, .09)
            p.nuta("wlcz", tk.t, dl * .95, st(d, 43) - (12 if st(d, 43) > 50 else 0), 56)
            melodia(p, "klar", tk, [(0, 1.9, d + 4), (2, 1.8, d + 2)], G + 12, "moll", 56)
        elif k == "d_notatki":
            p.akord("smy", tk.t, dl, troj(d, G), 56)
            if tk.i % 2 == 0:
                p.nuta("wib", tk.t, dl, st(d + 4, G + 12), 48)
    s = b.start
    if "brackett_duch" in s:
        c, t0 = b.c("brackett_duch"), b.t("brackett_duch")
        p.nuta("szklo", t0 + c["duch"], 1.8, 79, 70)
        if c["villain"]:
            p.nuta("wlcz", t0 + c["villain"][0], b.sek["brackett_duch"] - c["villain"][0], 31 + 12, 78)
    if "lucas_ojciec" in s:
        c, t0 = b.c("lucas_ojciec"), b.t("lucas_ojciec")
        b.cisza(t0 + c["sklada"] + .02, t0 + c["rowna"][0] - .03)
        for q in c["rowna"][:2]:
            p.akord("fp", t0 + q, 1.6, [31, 43, 55], 84); p.nuta("kot", t0 + q, .8, 43, 84)
    if "d_skok" in s:                                          # dwuton: TWO, a potem wyżej FIVE
        c, t0 = b.c("d_skok"), b.t("d_skok")
        p.akord("wib", t0 + c["two"], .9, [67, 74], 74)
        p.akord("wib", t0 + c["five"], 1.2, [72, 79], 86); p.nuta("kot", t0 + c["five"], .6, 36, 96)
        b.cisza(t0 + c["spada"] + .05, t0 + c["spada"] + .55, -14)
        p.nuta("pizz", t0 + c["spada"] + .58, .3, 50, 84); p.nuta("pizz", t0 + c["spada"] + .72, .3, 45, 84)
    if "liczenie" in s:
        for q, w in zip((b.c("liczenie")["staja"], b.c("liczenie")["klania"], b.c("liczenie")["siada"]), (74, 74, 79)):
            p.nuta("wib", b.t("liczenie", q), .7, w, 72)
    if "trzy_puste" in s:                                      # trzy rolety, trzy tony w górę; ostatni wisi
        for i, (q, w) in enumerate(zip(b.c("trzy_puste")["rolety"], (67, 70, 74))):
            t = b.t("trzy_puste", q)
            p.nuta("wib", t, b.kon("trzy_puste") - t, w, 74); p.nuta("smy", t, b.kon("trzy_puste") - t, w - 12, 50 + 6 * i)
    if "dopis" in s:
        b.cisza(b.t("dopis", b.c("dopis")["stop"]) + .1, b.t("dopis", b.c("dopis")["rusza"]) - .05)
    if "d_szostka" in s:
        c, t0 = b.c("d_szostka"), b.t("d_szostka")
        for q, w in zip(c["pac"], (62, 60, 58)):
            p.nuta("pizz", t0 + q, .25, w, 60)
        p.akord("pizz", t0 + c["stempel"], .4, [43, 55, 62], 88)
    if "d_notatki" in s:
        for q in (b.c("d_notatki")["strona2"], b.c("d_notatki")["strona3"]):
            p.nuta("szklo", b.t("d_notatki", q), 1.4, 74, 56)


def ranczo(b):
    """G-dur na trzy: huśtawka na wzgórzu. Gitara, smyczki i celesta; miasto i dinozaur mają własne wybuchy."""
    p, G, dur = b.p, 55, "dur"
    p.glos("git", 24, 98, 50); p.glos("stal", 25, 78, 80); p.glos("smy", 49, 74, 64); p.glos("cel", 8, 78, 78); p.glos("wlcz", 42, 86, 56)
    p.glos("flet", 73, 82, 72); p.glos("arp", 98, 70, 76); p.glos("bas", 33, 96, 62); p.glos("kot", 47, 104, 62); p.glos("rog", 60, 80, 48); p.glos("fp", 0, 82, 56)
    p.glos("perk", perkusja=True)
    mel = [[(0, 1.9, 3), (2, .9, 5)], [(0, .9, 6), (1, .9, 5), (2, .9, 3)], [(0, 1.9, 1), (2, .9, 2)], [(0, 2.8, 5)]]
    for tk in b.takty:
        k, d = tk.klucz, (1, 6, 4, 5)[tk.nr % 4]
        c, dl = b.c(k), tk.n * tk.beat
        if k == "dinozaury":
            do = b.t(k, c["wychodzi"])
            for i in range(tk.n * 4):
                t = tk.t + i * tk.beat / 4
                if t < do:
                    p.nuta("arp", t, tk.beat * .3, (st(1, 64), st(3, 64), st(5, 64), st(8, 64))[(i * 3) % 4], 58)
            if tk.t < do:
                p.nuta("bas", tk.t, min(dl, do - tk.t) * .95, 40, 72)
            continue
        if k == "wielkie":
            do = b.t(k, c["wybija"])
            for q in range(tk.n * 2):
                t = tk.t + q * tk.beat / 2
                if t < do:
                    p.nuta("perk", t, .08, 37, 40 + 30 * (t - b.t(k)) / max(.5, do - b.t(k)))
                    p.nuta("git", t, tk.beat * .4, st(d + (0, 2, 4, 2, 4, 7)[q % 6], 43, dur), 70)
            if tk.t < do:
                p.akord("rog", tk.t, min(dl, do - tk.t), troj(d, G - 12, dur), 62)
            continue
        cicho = k in ("d_telefon", "d_doradca")
        bas = st(d, 43, dur)
        for q in range(tk.n * 2):
            t = tk.t + q * tk.beat / 2
            if k == "jeden_1999" and t > b.t(k, c["otwarte"]) - .15:
                break
            w = bas if q == 0 else st(d + (0, 4, 7, 9, 7, 4)[q % 6], 43, dur)
            p.nuta("git", t, tk.beat * 1.4, w, (70 if q == 0 else 56) - 6 * cicho)
        if k == "jeden_1999" and tk.t > b.t(k, c["otwarte"]) - .15:
            continue
        if k == "jeden_1999":
            dl = min(dl, b.t(k, c["otwarte"]) - .1 - tk.t)
        p.akord("smy", tk.t, dl * .98, troj(d, G, dur, 1), 44 if cicho else 54)
        if not cicho:
            melodia(p, "cel" if k in ("czekanie_dzieci", "d_corka") else "flet", tk, mel[tk.nr % 4], G + 12, dur, 58)
            p.akord("stal", tk.t + tk.beat, min(tk.beat * .8, dl - tk.beat), troj(d, G, dur), 40, .02)
    s = b.start
    if "d_telefon" in s:                                       # siedem miesięcy odlatuje z kalendarza
        for i, q in enumerate(b.c("d_telefon")["kartki"][:7]):
            p.nuta("cel", b.t("d_telefon", max(0.0, q)), .4, st(8 - i, 79, dur), 54)
    if "wielkie" in s:
        c, k = b.c("wielkie"), "wielkie"
        q, z, l = b.t(k, c["wybija"]), b.t(k, c["sklada"]), b.t(k, c["lezy"])
        p.akord("rog", q, .6, [43, 50, 55, 59], 100); p.nuta("kot", q, .8, 43, 108); p.nuta("perk", q, 1.4, 49, 84)
        b.cisza(q + .5, z - .02, -18)
        for i in range(7):
            p.nuta("fp", z + (l - z) * i / 7, .3, st(12 - 2 * i, 55, dur), 64 - 4 * i)
    if "dinozaury" in s:
        c, k = b.c("dinozaury"), "dinozaury"
        a, q, g = b.t(k, c["enter"]), b.t(k, c["wychodzi"]), b.t(k, c["gryzie"])
        p.akord("smy", a, q - a, [52, 59, 64, 67], 72); p.gest("smy", a, q, 30, 122)
        p.akord("rog", q, .7, [40, 47, 52, 55], 104); p.nuta("kot", q, .9, 40, 110)
        b.cisza(q + .6, g + .1, -20)
        p.nuta("cel", g + .15, .6, 79, 54); p.nuta("cel", g + .4, .8, 83, 50)
    if "jeden_1999" in s:                                      # wspólny wdech, akord, a potem gasną latarki
        c, k = b.c("jeden_1999"), "jeden_1999"
        q = b.t(k, c["otwarte"])
        b.cisza(q - .3, q + .18, -16)
        p.akord("smy", q + .2, b.kon(k) - q - .8, [55, 62, 67, 71], 78); p.akord("rog", q + .2, b.kon(k) - q - .8, [43, 50, 59], 72)
        for i, g in enumerate(c["gasna"]):
            p.nuta("cel", b.t(k, g), .5, st(max(1, 10 - i), 67, dur), 58)
    if "d_corka" in s:
        p.akord("cel", b.t("d_corka", b.c("d_corka")["wiesza"]), 1.4, [79, 83, 86], 54, .08)
    if "d_doradca" in s:                                       # sznur bez gniazdka: muzyka milknie razem z głosem
        b.cisza(b.t("d_doradca", b.c("d_doradca")["wtyczka"]), b.kon("d_doradca"))
    if "d_trzy2026" in s:
        for q, w in zip(b.c("d_trzy2026")["okladki"], (79, 83, 86)):
            p.nuta("cel", b.t("d_trzy2026", q), .8, w, 64)


def kontrakt(b):
    """h-moll: szkło i chrom. Rhodes, szklane alikwoty i suchy rytm biura nad miastem."""
    p, H = b.p, 59
    p.glos("rho", 4, 90, 54); p.glos("szklo", 92, 58, 70); p.glos("kry", 98, 64, 82); p.glos("bas", 33, 104, 62); p.glos("pad", 89, 58, 64)
    p.glos("wib", 11, 82, 78); p.glos("pizz", 45, 92, 50); p.glos("wlcz", 42, 90, 56); p.glos("rog", 60, 82, 46); p.glos("kot", 47, 102, 62); p.glos("harfa", 46, 84, 44)
    p.glos("perk", perkusja=True)

    def biuro(tk, d, sila=66, rytmika=True, do=99.0):
        ak = troj(d, H - 12, "moll", 1)
        for i in range(tk.n * 4):
            t, m = tk.t + i * tk.beat / 4, i % 16
            if t >= do:
                break
            if m in (0, 6, 10):
                p.nuta("bas", t, tk.beat * .6, st(d, 35) - (12 if st(d, 35) > 42 else 0), sila + 14)
            if m in (0, 3, 8, 11):
                p.akord("rho", t, tk.beat * .45, ak, sila - 8)
            if m % 4 == 2:
                p.nuta("kry", t, tk.beat * .5, [x + 24 for x in ak][(i // 4) % 3], sila - 22)
            if rytmika:
                if m in (0, 10):
                    p.nuta("perk", t, .1, 36, sila + 6)
                if m in (4, 12):
                    p.nuta("perk", t, .08, 37, sila - 8)
                if m % 2 == 0:
                    p.nuta("perk", t, .04, 42, 34)

    for tk in b.takty:
        k, d = tk.klucz, (1, 6, 3, 7)[tk.nr % 4]
        c, dl = b.c(k), tk.n * tk.beat
        if k == "d_nie2008":
            biuro(tk, d, do=b.t(k, c["spada"]))
        elif k == "d_dwanascie":
            biuro(tk, d, 62)
            melodia(p, "wib", tk, MOTYW[3 - tk.nr % 4], H + 12, "moll", 56)
        elif k == "d_sniadanie":
            p.akord("rho", tk.t, dl * .95, troj(d, H - 12, "moll", 1), 52, .03)
            if tk.i % 2:
                p.nuta("wib", tk.t + tk.beat * 2, tk.beat * 1.8, st(d + 4, H + 12), 46)
        elif k == "d_sterowanie":
            biuro(tk, d, 68)
        elif k == "d_zmiana":
            for q in range(tk.n):
                p.nuta("pizz", tk.t + q * tk.beat, tk.beat * .4, st(d + (0, 2, 4, 2)[q % 4], 47), 66)
            if tk.i % 2 == 0:
                melodia(p, "wib", tk, M1, H, "moll", 52)
        elif k == "d_sprzedaz":
            biuro(tk, d, 70)
            p.akord("pad", tk.t, dl, troj(d, H - 12), 56)
        elif k == "d_prawa":
            do = b.t(k, c["dotyka"])
            if tk.t < do:
                p.akord("pad", tk.t, min(dl, do - tk.t), troj(d, H - 12), 60)
        elif k == "d_ochrona":
            p.akord("rog", tk.t, dl * .95, [42, 47, 54], 78)
            p.nuta("wlcz", tk.t, dl * .95, 35, 82)
            p.nuta("kot", tk.t, .8, 35, 86)
        elif k == "d_siodemka":
            biuro(tk, d, 66, do=b.t(k, c["naklejka"]) - .05)
    s = b.start
    if "d_nie2008" in s:
        c, t0 = b.c("d_nie2008"), b.t("d_nie2008")
        for q, w in zip(c["stemple"], (47, 45, 42)):
            p.nuta("kot", t0 + q, .5, w, 92)
        b.cisza(t0 + c["spada"] + .1, t0 + c["zamkniete"] + .05)
        p.nuta("wib", t0 + min(c["zamkniete"] + .25, b.sek["d_nie2008"] - .6), .6, 59, 58)
    if "d_sniadanie" in s:
        q = b.t("d_sniadanie", b.c("d_sniadanie")["zakrywa"][1])
        b.cisza(q - .05, q + .8, -20)
    if "d_sterowanie" in s:
        for q in b.c("d_sterowanie")["puszcza"]:
            b.cisza(b.t("d_sterowanie", q), b.t("d_sterowanie", q) + .55, -18)
    if "d_prawa" in s:                                         # kartka opada jak piórko i pęka szkło
        c, t0 = b.c("d_prawa"), b.t("d_prawa")
        a, z = t0 + c["wypada"], t0 + c["dotyka"]
        for i in range(6):
            p.nuta("harfa", a + (z - a) * i / 6, .8, st(12 - 2 * i, 59), 60)
        b.cisza(z, b.kon("d_prawa"))
    if "d_siodemka" in s:
        c, t0 = b.c("d_siodemka"), b.t("d_siodemka")
        p.nuta("kot", t0 + c["naklejka"], .9, 35, 110); p.akord("rog", t0 + c["naklejka"], 1.0, [47, 54, 59], 90)
        p.akord("pad", t0 + c["naklejka"], b.kon("d_siodemka") - t0 - c["naklejka"], [47, 54, 59, 62], 62)


def odmowa(b):
    """d-moll, wolno: motyw „numer” w zwolnieniu. Fortepian w dole, wiolonczela i klarnet."""
    p, D = b.p, 50
    p.glos("fp", 0, 96, 54); p.glos("wlcz", 42, 94, 60); p.glos("klar", 71, 84, 74); p.glos("smy", 49, 72, 64); p.glos("rho", 4, 80, 46)
    p.glos("skrz", 40, 74, 76); p.glos("harfa", 46, 82, 42); p.glos("pizz", 45, 86, 56)
    wolno = {1: [(0, .9, 1), (1, .9, 1), (2, .9, 3), (3, 1.0, 2)], 2: [(0, 1.8, 4), (2, 1.9, 3)], 3: [(0, .9, 5), (1, .9, 5), (2, .9, 7), (3, 1.0, 6)], 4: [(0, 1.8, 4), (2, 1.9, 5)]}
    for tk in b.takty:
        k, d = tk.klucz, (1, 6, 4, 5)[tk.nr % 4]
        dl = tk.n * tk.beat
        bas = st(d, 38) - (12 if st(d, 38) > 45 else 0)
        if k == "d_koperty":
            p.nuta("wlcz", tk.t, dl * .96, 38 if tk.i == 0 else bas, 58)
        elif k == "d_konspekty":
            p.akord("rho", tk.t, dl * .95, troj(d, D, "moll", 1), 56, .03)
            p.nuta("wlcz", tk.t, dl * .95, bas, 58)
            melodia(p, "klar", tk, wolno[tk.nr % 4 + 1], 62, "moll", 58)
        elif k == "d_akapity":
            p.akord("harfa", tk.t, dl, [x for x in troj(d, D)] + troj(d, D + 12), 52, .1)
            p.nuta("wlcz", tk.t, dl * .95, bas, 56)
        elif k == "d_spotkanie":
            p.akord("smy", tk.t, dl * .98, [st(d, D) + 12, st(d + 4, D) + 12], 56)
            melodia(p, "wlcz", tk, wolno[tk.nr % 4 + 1], D, "moll", 62)
        elif k == "d_zdrada" and tk.t < b.slowo(k, "betrayed"):
            p.akord("smy", tk.t, dl, [50, 57, 62], 50)
            p.nuta("fp", tk.t, dl, 38, 56)
    s = b.start
    if "d_koperty" in s:                                       # trzy koperty, trzy ciężkie dźwięki
        for q, w in zip(b.c("d_koperty")["kladzie"], (38, 41, 40)):
            p.akord("fp", b.t("d_koperty", q), 1.8, [w - 12, w], 74)
        for q, w in zip(b.c("d_koperty")["liczy"], (62, 62, 65)):
            p.nuta("pizz", b.t("d_koperty", q), .4, w, 56)
    if "d_obietnica" in s:                                     # jedna cienka struna; urywa się na końcu nitki
        t0, z = b.t("d_obietnica"), b.t("d_obietnica", b.c("d_obietnica")["koniec"])
        p.nuta("skrz", t0 + .1, z - t0 - .1, 81, 56); p.gest("skrz", t0, z, 60, 104)
        p.nuta("wlcz", t0 + .1, z - t0 - .1, 50, 46)
        b.cisza(z, b.kon("d_obietnica"))
    if "d_zdrada" in s:
        b.cisza(b.slowo("d_zdrada", "betrayed"), b.kon("d_zdrada"))


def cisza(b):
    """Sceny poważne: nic nie gra. Wyjątek z rozpiski: w ujęciu „lucas_sam” muzyka wraca jednym dźwiękiem."""
    if "lucas_sam" in b.start:
        b.p.glos("fp", 0, 90, 60)
        b.p.nuta("fp", b.slowo("lucas_sam", "hand"), 3.0, 55, 60)


TEMATY = {  # temat → (kompozytor, tempo, ćwierćnut w takcie)
    "maszyna": (maszyna, 112, 4), "serial": (serial, 132, 4), "pisanie": (pisanie, 92, 4), "zlom": (zlom, 100, 4), "kryzys": (kryzys, 138, 4),
    "numery": (numery, 120, 4), "ranczo": (ranczo, 96, 3), "kontrakt": (kontrakt, 108, 4), "odmowa": (odmowa, 72, 4), "cisza": (cisza, 60, 4),
}


def bloki():
    """Kolejne tematy filmu na osi: zmiana zawsze na cięciu. „d_zdrada” należy do odmowy, bo muzyka milknie dopiero na „betrayed”."""
    out = []
    for i, k in enumerate(render.KOL):
        temat = "odmowa" if k == "d_zdrada" else dane.temat_muzyki(k)
        a, b = render.SCENES[i][:2]
        if not out or out[-1][0] != temat:
            out.append([temat, a, b, []])
        out[-1][2] = b
        out[-1][3].append((k, a, b - a))
    gotowe = []
    for temat, a, b, uj in out:
        f, bpm, takt = TEMATY[temat]
        bl = Blok(temat, a, b, uj, bpm, takt)
        f(bl)
        gotowe.append(bl)
    return gotowe


# ---------- granie i miks ----------

def sf2():
    for p in (os.environ.get("DOCOS_SF2"), REPO / "pilot/assets/dzwiek_paczka/sf2/FluidR3_GM.sf2", REPO.parents[2] / "pilot/assets/dzwiek_paczka/sf2/FluidR3_GM.sf2"):
        if p and Path(p).exists():
            return Path(p)
    raise SystemExit("Brak banku FluidR3_GM.sf2 (MIT) w pilot/assets/dzwiek_paczka/sf2/.")


def _graj(arg):
    mid, wav, bank, dur = arg
    fs = shutil.which("fluidsynth") or "/opt/homebrew/bin/fluidsynth"
    r = subprocess.run([fs, "-ni", "-g", "0.6", "-R", "1", "-C", "1", "-r", str(SR), "-F", str(wav), str(bank), str(mid)],
                       capture_output=True, text=True)
    if r.returncode or not Path(wav).exists():
        raise RuntimeError(f"fluidsynth {mid}: {r.stderr[-400:]}")
    with wave.open(str(wav), "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32).reshape(-1, w.getnchannels()) / 32768.0
    n = int(round((dur + .5) * SR))
    x = x[:n] if len(x) >= n else np.pad(x, ((0, n - len(x)), (0, 0)))
    return x if x.shape[1] == 2 else np.repeat(x, 2, axis=1)


def dolno(x, hi):
    """Dźwięk zza ściany: odcięcie góry powyżej hi (Hz)."""
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * (1 / (1 + (f / hi) ** 4))[:, None], len(x), axis=0).astype(np.float32)


def obwiednia(n, przystanki, dol=.07, gora=.12):
    """Mnożnik głośności bloku: przystanek schodzi w `dol` s, wraca w `gora` s."""
    g = np.ones(n, np.float32)
    for od, do, db in przystanki:
        a, z = max(0, int(od * SR)), min(n, int(do * SR))
        if z <= a:
            continue
        lo, e = 10 ** (db / 20) if db > -59 else 0.0, np.ones(n, np.float32)
        d, u = min(int(dol * SR), z - a), min(int(gora * SR), n - z)
        e[a:z] = lo
        e[a:a + d] = np.linspace(1, lo, d)
        if u > 0:
            e[z:z + u] = np.linspace(lo, 1, u)
        g = np.minimum(g, e)
    return g


def wyrownaj(b, x):
    """Ręka na suwaku: ujęcie głośniejsze od tematu schodzi o 60 % różnicy (najwyżej 9 dB), cichsze wraca najwyżej o 3 dB."""
    g, cel = np.ones(len(x), np.float32), MUZYKA_DB + STYL[b.temat]
    for k in b.klucze:
        a, z = int(b.t(k) * SR), min(len(x), int(b.kon(k) * SR))
        e = np.mean(x[a:z] ** 2, axis=1)
        okna = np.add.reduceat(e, np.arange(0, len(e), SR // 10)) / (SR // 10)
        gra = okna[okna > 10 ** (-55 / 10)]
        if len(gra):
            g[a:] = 10 ** (np.clip(-.6 * (10 * np.log10(gra.mean()) - cel), -9, 3) / 20)
    r = int(.06 * SR)
    return np.convolve(np.pad(g, r, mode="edge"), np.ones(r, np.float32) / r, "same")[r:-r]


def zapisz_m4a(buf, plik):
    plik.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", "192k", str(plik)],
                   input=np.clip(buf, -1, 1).astype(np.float32).tobytes(), check=True)


def main():
    bl = bloki()
    bledy = [x for b in bl for x in b.p.sprawdz()]
    print(f"nuty: {sum(len(b.p.nuty) for b in bl)} w {len(bl)} blokach, błędów {len(bledy)}")
    for b in bl:
        print(f"  {b.a:6.1f} s  {b.temat:<9} {b.dur:5.1f} s  tempo {b.tempo:5.1f}  nut {len(b.p.nuty):4d}")
    for x in bledy[:40]:
        print("  BŁĄD", x)
    if bledy:
        return 1
    if "--nuty" in sys.argv:
        return 0
    tmp, n = Path(tempfile.mkdtemp(prefix="gw_muzyka_")), int(round(render.DUR * SR))
    try:
        zad, graja = [], [b for b in bl if b.p.nuty]
        for i, b in enumerate(graja):
            b.p.zapisz(tmp / f"{i:02d}.mid")
            zad.append((tmp / f"{i:02d}.mid", tmp / f"{i:02d}.wav", sf2(), b.dur))
        with ProcessPoolExecutor(max_workers=4) as ex:
            nagrane = list(ex.map(_graj, zad))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    buf = np.zeros((n, 2), np.float32)
    for b, x in zip(graja, nagrane):
        for od, do, hi in b.tlumiki:
            a, z, r = int(od * SR), int(do * SR), int(.25 * SR)
            m = np.zeros(len(x), np.float32)
            m[a:z] = 1
            m = np.convolve(m, np.ones(r, np.float32) / r, "same")[:, None]
            x = x * (1 - m) + dolno(x, hi) * m * 1.5
        x = x * obwiednia(len(x), b.przystanki)[:, None]
        e = np.mean(x ** 2, axis=1)
        okna = np.add.reduceat(e, np.arange(0, len(e), SR // 10)) / (SR // 10)
        gra = okna[okna > okna.max() * 1e-3]
        x *= 10 ** ((MUZYKA_DB + STYL[b.temat]) / 20) / max(1e-6, float(np.sqrt(gra.mean())))
        x *= wyrownaj(b, x)[:, None]
        kon, wy = int(b.dur * SR), int(.12 * SR)              # cięcie tematu na cięciu ujęcia, z krótkim wybrzmieniem
        x = x[:kon + wy].copy()
        x[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))[:, None]
        x[kon:] *= np.linspace(1, 0, len(x) - kon)[:, None] ** 2
        a = int(round(b.a * SR))
        ln = min(len(x), n - a)
        buf[a:a + ln] += x[:ln]
    buf *= sciszanie(okna_glosu(render.SCENES), n, SR, POD_LEKTOREM_DB, przerwa=1.6)[:, None]
    ko = int(.9 * SR)
    buf[-ko:] *= np.linspace(1, 0, ko)[:, None]
    zapisz_m4a(np.tanh(buf), OUT / "muzyka.m4a")
    print(f"muzyka: {OUT / 'muzyka.m4a'} ({render.DUR:.1f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
