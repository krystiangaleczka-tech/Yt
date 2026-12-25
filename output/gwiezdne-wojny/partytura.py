"""Zapis nutowy jednego bloku muzyki → MIDI, kontrola nut i siatka taktów dopasowana do cięć.

Muzykę grają prawdziwe instrumenty z banku FluidR3_GM.sf2 (MIT) przez FluidSynth; tu nie powstaje żaden dźwięk.
Klasa Partytura pochodzi z filmu o Nintendo (dzwiek_baza.py), nowe są: siatka taktów, stopnie gamy, wybór banku i gesty dynamiki.
"""
import random
import struct
from collections import namedtuple
from pathlib import Path

ZAKRES = {  # program GM → najniższa i najwyższa nuta bez dudnienia i pisku
    0: (26, 100), 4: (36, 92), 6: (36, 84), 7: (36, 84), 8: (55, 103), 9: (64, 104), 10: (60, 100), 11: (48, 92), 12: (45, 92), 13: (60, 100),
    14: (55, 84), 22: (55, 88), 24: (40, 84), 25: (40, 86), 26: (40, 84), 28: (36, 76), 32: (26, 60), 33: (26, 60), 36: (26, 60), 40: (55, 96),
    42: (34, 74), 43: (26, 55), 44: (36, 88), 45: (34, 86), 46: (30, 98), 47: (33, 60), 48: (34, 90), 49: (34, 90), 56: (54, 84), 57: (38, 72),
    58: (26, 58), 59: (54, 84), 60: (38, 78), 61: (40, 84), 68: (58, 90), 70: (33, 72), 71: (48, 90), 72: (74, 104), 73: (59, 96), 77: (55, 88),
    88: (40, 88), 89: (36, 88), 92: (48, 90), 98: (55, 96), 107: (45, 88), 108: (48, 90), 113: (48, 96), 115: (48, 90), 116: (32, 64), 117: (36, 72),
}
SZARPANE = {"cel", "wib", "git", "harfa"}   # wybrzmiewają same: biegnik po gamie nad akordem to nie zderzenie
Takt = namedtuple("Takt", "nr t beat n klucz i ile kon")   # nr w bloku, początek (s), długość ćwierćnuty, ile ćwierćnut, ujęcie, nr w ujęciu, taktów w ujęciu, koniec


def siatka(ujecia, bpm, takt=4, luz=0.07):
    """Takty bloku: każde cięcie wypada na „raz”. Tempo bloku dobiera się w granicach ±luz, a w ujęciu odchyla najwyżej o kilka procent."""
    def koszt(b):
        beat, k = 60.0 / b, 0.0
        for _kl, sek in ujecia:
            n = max(1, round(sek / beat))
            k += (sek / (n * beat) - 1.0) ** 2 * 400 + (0.05 if n % takt else 0.0) + (0.12 if n % takt == 1 else 0.0)
        return k + (b / bpm - 1.0) ** 2 * 8
    tempo = min((bpm * (1 - luz + 2 * luz * i / 80) for i in range(81)), key=koszt)
    out, t0, nr = [], 0.0, 0
    for kl, sek in ujecia:
        n = max(1, round(sek * tempo / 60.0))
        beat, pelne, reszta = sek / n, n // takt, n % takt
        dl = [takt] * pelne
        if reszta and (reszta * 2 < takt and dl):
            dl[-1] += reszta          # jedna ćwierćnuta dołącza do ostatniego taktu
        elif reszta:
            dl.append(reszta)
        t = t0
        for i, ile in enumerate(dl):
            out.append(Takt(nr, t, beat, ile, kl, i, len(dl), t + ile * beat))
            t, nr = t + ile * beat, nr + 1
        t0 += sek
    return out, tempo


SKALE = {"moll": (0, 2, 3, 5, 7, 8, 10), "dur": (0, 2, 4, 5, 7, 9, 11), "dorycka": (0, 2, 3, 5, 7, 9, 10), "mikso": (0, 2, 4, 5, 7, 9, 10),
         "penta": (0, 2, 4, 7, 9), "japonska": (0, 1, 5, 7, 8)}


def st(stopien, tonika, skala="moll"):
    """Stopień gamy (1 = tonika, 8 = tonika oktawę wyżej, 0 i mniej = niżej) → numer nuty MIDI."""
    s = SKALE[skala]
    o, i = divmod(stopien - 1, len(s))
    return tonika + 12 * o + s[i]


def _vlq(v):
    out = [v & 0x7F]
    v >>= 7
    while v:
        out.append((v & 0x7F) | 0x80)
        v >>= 7
    return bytes(reversed(out))


class Partytura:
    TIKI = 960.0   # tików na sekundę: 480 na ćwierćnutę przy zapisanym tempie 120; prawdziwe tempo siedzi w sekundach nut

    def __init__(self, nazwa, dur, seed=1):
        self.nazwa, self.dur = nazwa, float(dur)
        self.kanaly, self.nuty, self.cc = {}, [], []
        self.rng = random.Random(f"{nazwa}{seed}")
        self._ch = 0

    def glos(self, nazwa, prog=0, vol=100, pan=64, bank=0, perkusja=False, poglos=42):
        if nazwa in self.kanaly:
            return
        if perkusja:
            ch = 9
        else:
            self._ch += self._ch == 9
            ch, self._ch = self._ch, self._ch + 1
            assert ch < 16, f"za dużo głosów w bloku {self.nazwa}"
        self.kanaly[nazwa] = (ch, prog, vol, pan, bank, poglos)

    def nuta(self, nazwa, t0, dl, wys, sila=80, rowno=False):
        ch, prog = self.kanaly[nazwa][:2]
        if not rowno:                                   # żywy muzyk: kilka milisekund i kilka stopni siły różnicy
            t0 = max(0.0, t0 + self.rng.uniform(-0.006, 0.006))
            sila += self.rng.uniform(-4, 4)
        if t0 >= self.dur - 0.02 or dl <= 0.02:
            return
        self.nuty.append((ch, prog, round(t0, 4), round(min(self.dur + 0.6, t0 + dl), 4), int(wys), max(1, min(127, round(sila))), nazwa))

    def akord(self, nazwa, t0, dl, nuty, sila=70, rozloz=0.0):
        for i, w in enumerate(nuty):
            self.nuta(nazwa, t0 + i * rozloz, max(0.05, dl - i * rozloz), w, sila)

    def gest(self, nazwa, t0, t1, od, do, kroki=24):
        """Płynna zmiana głośności głosu (ekspresja, CC11)."""
        for i in range(kroki + 1):
            self.cc.append((t0 + (t1 - t0) * i / kroki, self.kanaly[nazwa][0], 11, max(1, min(127, round(od + (do - od) * i / kroki)))))

    def _czyste(self):
        """Nuty bez nakładania tej samej wysokości na kanale: wcześniejsza kończy się tuż przed następną."""
        por, out = sorted(self.nuty, key=lambda x: (x[0], x[4], x[2])), []
        for i, (ch, prog, a, b, w, v, g) in enumerate(por):
            if i + 1 < len(por) and por[i + 1][0] == ch and por[i + 1][4] == w:
                b = min(b, max(a + 0.02, por[i + 1][2] - 0.012))
            out.append((ch, prog, a, b, w, v, g))
        return out

    def sprawdz(self):
        """Zakresy instrumentów i zderzenia o pół tonu między głosami, które brzmią razem dłużej niż 0,3 s."""
        bledy, mel = [], []
        for ch, prog, a, b, w, _v, g in self._czyste():
            if ch == 9:
                continue
            lo, hi = ZAKRES.get(prog, (24, 108))
            if not lo <= w <= hi:
                bledy.append(f"{self.nazwa}/{g}: nuta {w} poza zakresem [{lo}..{hi}] w {a:.2f} s")
            if prog not in (115, 113, 116, 117, 47):     # bez perkusyjnych
                mel.append((a, b, w, g))
        mel.sort()
        for i, (a0, b0, w0, g0) in enumerate(mel):
            for a1, b1, w1, g1 in mel[i + 1:]:
                if a1 >= b0:
                    break
                if abs(w0 - w1) == 1 and min(b0, b1) - a1 > (0.7 if {g0, g1} & SZARPANE else 0.3) and min(w0, w1) >= 48 and not (g0 == g1 and g0 in SZARPANE):
                    bledy.append(f"{self.nazwa}: {w0} ({g0}) i {w1} ({g1}) razem {min(b0, b1) - a1:.2f} s od {a1:.2f} s")
        return bledy

    def zapisz(self, plik):
        ev = [(0, 0, b"\xFF\x51\x03" + (500000).to_bytes(3, "big"))]
        for ch, prog, vol, pan, bank, poglos in self.kanaly.values():
            ev.append((0, 1, bytes([0xB0 | ch, 0, bank])))
            ev.append((0, 2, bytes([0xC0 | ch, prog])))
            for nr, w in ((7, vol), (10, pan), (91, poglos), (11, 110)):
                ev.append((0, 3, bytes([0xB0 | ch, nr, max(0, min(127, w))])))
        for t, ch, nr, w in self.cc:
            ev.append((max(1, round(t * self.TIKI)), 4, bytes([0xB0 | ch, nr, w])))
        for ch, _p, a, b, w, v, _g in self._czyste():
            k0 = max(2, round(a * self.TIKI))
            ev += [(k0, 6, bytes([0x90 | ch, w, v])), (max(k0 + 10, round(b * self.TIKI)), 5, bytes([0x80 | ch, w, 0]))]
        ev.sort(key=lambda x: (x[0], x[1]))
        trk, prev = bytearray(), 0
        for tk, _o, d in ev:
            trk += _vlq(tk - prev) + d
            prev = tk
        trk += b"\x00\xFF\x2F\x00"
        Path(plik).write_bytes(b"MThd" + struct.pack(">LHHH", 6, 0, 1, 480) + b"MTrk" + struct.pack(">L", len(trk)) + bytes(trk))
