r"""Oryginalna muzyka do filmu „The Repairman Who Saved Nintendo” (18 bloków z `dane.MUZYKA`).

Brzmienie: prawdziwe instrumenty z banku `FluidR3_GM.sf2` (licencja MIT, Frank Wen) odgrywane silnikiem FluidSynth —
zero syntetycznych sinusoid z numpy. Kompozycja opiera się na dwóch powracających lejtmotywach:
  - **Motyw Yokoia („składane ramię”)** — 6-nutowa pentatoniczna fraza w D-dur (czelesta, gitara nylonowa, koto,
    pizzicato, dzwonki), wracająca od warsztatu 1965 przez gwiazdkę 1966, podróż, pracownię i Game Boya aż po finał w muzeum.
  - **Motyw „Planu prezesa”** — pompatyczny, lekko ironiczny marsz staccato w c-moll (fagot, waltornia/dęte, werbel,
    kotły), słyszany przy wielkich planach Yamauchiego (fabryka, taksówki, ryż, laserowe strzelnice) i tonący w długu.

Zasady (Podręcznik → Dźwięk, rozdz. 8 i 16):
  - 18 bloków ściśle zgodnych z `dane.MUZYKA` i aktualnymi długościami ujęć (po nagraniu lektora EN).
  - Kontrola nut (`sprawdz_nuty`) przed renderem (zakres instrumentu, nakładanie nut, kolizje półtonowe).
  - Równoległy render bloków przez FluidSynth (4 procesy, osobne pliki robocze — zero kolizji).
  - Wyrównanie głośności między blokami (`STYLE`), cięcia tematów na cięciach ujęć (`0,12 s` / `0,04 s`),
    celowe cisze (`d_pytanie`, `plan_upadek`, `yo_droga`) i łagodne ściszenie pod lektorem (`-9 dB`).

Użycie:
  python3 -I output/nintendo/dzwiek_baza.py   → output/nintendo/dzwiek_en/muzyka.m4a
"""
from concurrent.futures import ProcessPoolExecutor
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "docs/filmy/nintendo/ujecia"))

import dane  # noqa: E402
import render  # noqa: E402
from lektor import okna_glosu, sciszanie, sl  # noqa: E402

SR = 44100
OUT_DIR = HERE / "dzwiek_en"
MUZYKA_DB = -21.5        # RMS muzyki przed ściszeniem pod lektorem (jak w gotowej NVIDII; docelowo lektor >= 17 dB nad tłem)
POD_LEKTOREM_DB = -8.5   # łagodne ściszenie pod mową lektora (Podręcznik → Dźwięk, zasada 5)

# Różnice głośności stylów względem MUZYKA_DB (dB) — Podręcznik → Dźwięk, zasada 6
STYLE_DB = {
    "zapowiedz": 1.8,
    "magazyn": -1.5,
    "fabryka": 0.0,
    "powaga": -4.0,
    "warsztat": -0.5,
    "gwiazdka": 0.5,
    "plan": 0.5,
    "dlug": -2.0,
    "podroz": 0.2,
    "kieszen": 0.4,
    "ocean": -1.0,
    "pracownia": -0.3,
    "przerobka": 0.5,
    "pobudka": 1.4,
    "muzeum": 0.6,
}

# Programy General MIDI w FluidR3_GM.sf2
GM = {
    "piano": 0,
    "rhodes": 4,
    "celesta": 8,
    "glock": 9,
    "musicbox": 10,
    "vibe": 11,
    "marimba": 12,
    "accordion": 21,
    "guitar": 24,
    "ac_bass": 32,
    "fg_bass": 33,
    "cello": 42,
    "cbass": 43,
    "pizz": 45,
    "harp": 46,
    "timpani": 47,
    "strings": 48,
    "warm_str": 49,
    "horn": 60,
    "brass": 61,
    "bassoon": 70,
    "clarinet": 71,
    "flute": 73,
    "koto": 107,
    "woodblock": 115,
    "taiko": 116,
}

# Dopuszczalne zakresy wysokości MIDI dla kontroli nut (bez skrajnego dudnienia ani pisku)
ZAKRES_PROG = {
    0: (28, 96), 4: (36, 92), 8: (55, 100), 9: (64, 104), 10: (60, 100), 11: (48, 92),
    12: (45, 92), 21: (45, 88), 24: (40, 84), 32: (28, 60), 33: (28, 60), 42: (36, 72),
    43: (28, 55), 45: (36, 84), 46: (36, 96), 47: (36, 60), 48: (40, 88), 49: (40, 88),
    60: (41, 77), 61: (45, 82), 70: (34, 72), 71: (50, 88), 73: (60, 96), 107: (45, 88),
    115: (48, 88), 116: (36, 64),
}


def znajdz_sf2():
    """Szuka banku FluidR3_GM.sf2 (MIT) w katalogu paczki poza repo."""
    kandydaci = [
        os.environ.get("DOCOS_SF2"),
        REPO / "pilot/assets/dzwiek_paczka/sf2/FluidR3_GM.sf2",
        REPO.parents[2] / "pilot/assets/dzwiek_paczka/sf2/FluidR3_GM.sf2" if len(REPO.parents) >= 3 else None,
        Path("/Users/krystiangaleczka/Documents/YT/pilot/assets/dzwiek_paczka/sf2/FluidR3_GM.sf2"),
    ]
    for p in kandydaci:
        if p and Path(p).exists():
            return Path(p)
    raise SystemExit("Brak banku FluidR3_GM.sf2 (MIT) w pilot/assets/dzwiek_paczka/sf2/.")


# =====================================================================================================================
# MINIMALNY ZAPIS STANDARDOWEGO MIDI (SMF TYPE 1) + KONTROLA NUT
# =====================================================================================================================

def _vlq(v):
    out = [v & 0x7F]
    v >>= 7
    while v:
        out.append((v & 0x7F) | 0x80)
        v >>= 7
    return bytes(reversed(out))


class Partytura:
    """Buduje czystą partyturę MIDI jednego bloku (sekundy -> tiki przy stałym 480 TPQ i 120 BPM = 960 tików/s)."""
    TPQ = 480
    TICKS_PER_SEC = 960.0  # 120 BPM = 2 ćwierćnuty/s × 480 TPQ

    def __init__(self, nazwa, dur):
        self.nazwa = nazwa
        self.dur = float(dur)
        self.kanaly = {}   # nazwa_glosu -> (ch, prog, vol, pan)
        self.nuty = []     # (ch, prog, t0, t1, pitch, vel, glos)
        self._nast_ch = 0

    def glos(self, nazwa, prog, vol=100, pan=64, perkusja=False):
        if nazwa in self.kanaly:
            return self.kanaly[nazwa][0]
        if perkusja:
            ch = 9
            self.kanaly[nazwa] = (ch, 0, vol, pan)
            return ch
        if self._nast_ch == 9:
            self._nast_ch = 10
        ch = self._nast_ch
        assert ch < 16, f"Za dużo głosów w bloku {self.nazwa}"
        self._nast_ch += 1
        self.kanaly[nazwa] = (ch, prog, vol, pan)
        return ch

    def nuta(self, nazwa, t0, dur, pitch, vel=80):
        ch, prog, _, _ = self.kanaly[nazwa]
        if t0 >= self.dur - 0.02 or dur <= 0.02:
            return
        t1 = min(self.dur + 0.35, t0 + dur)  # lekki ogon poza blok dla płynnego wybrzmienia
        vel = max(1, min(127, int(round(vel))))
        self.nuty.append((ch, prog, round(t0, 4), round(t1, 4), int(pitch), vel, nazwa))

    def akord(self, nazwa, t0, dur, pitches, vel=70, strum=0.0):
        for i, p in enumerate(pitches):
            self.nuta(nazwa, t0 + i * strum, max(0.05, dur - i * strum), p, vel)

    def sprawdz_nuty(self):
        """Kontrola partytury: zakresy, czasy, nakładanie tej samej nuty na kanale, kolizje półtonowe."""
        bledy = []
        by_ch_pitch = {}
        for ch, prog, t0, t1, p, v, g in sorted(self.nuty, key=lambda x: (x[0], x[4], x[2])):
            if t1 <= t0 or not (1 <= v <= 127):
                bledy.append(f"{self.nazwa}/{g}: zły czas lub głośność ({t0}..{t1}, v={v})")
            if ch != 9:
                lo, hi = ZAKRES_PROG.get(prog, (24, 108))
                if not (lo <= p <= hi):
                    bledy.append(f"{self.nazwa}/{g}: nuta {p} poza zakresem [{lo}..{hi}]")
                prev = by_ch_pitch.get((ch, p))
                if prev is not None and t0 < prev - 0.005:
                    bledy.append(f"{self.nazwa}/{g}: nakładanie nuty {p} w {t0:.2f}s (koniec poprz. {prev:.2f}s)")
                by_ch_pitch[(ch, p)] = t1
        # Kontrola kolizji półtonowych między głosami melodycznymi/harmonicznymi o tym samym początku (bez basu/perkusji/woodblock)
        mel = [(t0, p, g) for ch, prog, t0, t1, p, v, g in self.nuty if ch != 9 and prog != 115 and p >= 52]
        mel.sort()
        for i in range(len(mel)):
            t0, p0, g0 = mel[i]
            j = i + 1
            while j < len(mel) and mel[j][0] - t0 < 0.02:
                _, p1, g1 = mel[j]
                if g0 != g1 and abs(p0 - p1) == 1:
                    bledy.append(f"{self.nazwa}: kolizja półtonowa {p0} ({g0}) vs {p1} ({g1}) w {t0:.2f}s")
                j += 1
        return bledy

    def zapisz_midi(self, path):
        # Zdarzenia na wspólną ścieżkę (SMF format 0 — najprostsze i 100% pewne w FluidSynth)
        ev = []
        # Tempo 120 BPM (500000 us / ćwierćnutę)
        ev.append((0, 0, b"\xFF\x51\x03" + (500000).to_bytes(3, "big")))
        seen_ch = set()
        for nazwa, (ch, prog, vol, pan) in self.kanaly.items():
            if ch in seen_ch:
                continue
            seen_ch.add(ch)
            if ch != 9:
                ev.append((0, 1, bytes([0xC0 | ch, prog])))
            ev.append((0, 2, bytes([0xB0 | ch, 7, max(1, min(127, vol))])))
            ev.append((0, 3, bytes([0xB0 | ch, 10, max(0, min(127, pan))])))
            ev.append((0, 4, bytes([0xB0 | ch, 91, 42 if ch != 9 else 18])))  # lekki naturalny pogłos sali
        # Napraw ewentualne mikro-nakładania przycięciem t1 przed kolejnym t0 tej samej wysokości
        posort = sorted(self.nuty, key=lambda x: (x[0], x[4], x[2]))
        ocz = []
        for idx, item in enumerate(posort):
            ch, prog, t0, t1, p, v, g = item
            if idx + 1 < len(posort) and posort[idx + 1][0] == ch and posort[idx + 1][4] == p:
                t1 = min(t1, max(t0 + 0.02, posort[idx + 1][2] - 0.015))
            ocz.append((ch, t0, t1, p, v))
        for ch, t0, t1, p, v in ocz:
            k0 = max(0, int(round(t0 * self.TICKS_PER_SEC)))
            k1 = max(k0 + 10, int(round(t1 * self.TICKS_PER_SEC)))
            ev.append((k0, 6, bytes([0x90 | ch, p, v])))
            ev.append((k1, 5, bytes([0x80 | ch, p, 0])))
        ev.sort(key=lambda x: (x[0], x[1]))
        trk = bytearray()
        prev_t = 0
        for tk, _, data in ev:
            trk += _vlq(tk - prev_t) + data
            prev_t = tk
        trk += b"\x00\xFF\x2F\x00"
        hdr = b"MThd" + struct.pack(">LHHH", 6, 0, 1, self.TPQ)
        body = b"MTrk" + struct.pack(">L", len(trk)) + bytes(trk)
        Path(path).write_bytes(hdr + body)


# =====================================================================================================================
# LEJTMOTYWY I KOMPOZYTORY 15 TEMATÓW (18 BLOKÓW Z dane.MUZYKA)
# =====================================================================================================================

# Motyw Yokoia (interwały w półtonach od prymy tonacji durowej, z czasem w ćwierćnutach):
# Otwiera się w górę jak składane ramię i zamyka miękko w dół (D-E-F#-A-F#-E-D).
YOKOI_A = [(0.0, 0.45, 0), (0.5, 0.45, 2), (1.0, 0.45, 4), (1.5, 0.90, 7), (2.5, 0.45, 4), (3.0, 0.45, 2), (3.5, 0.45, 0)]
YOKOI_B = [(0.0, 0.45, -3), (0.5, 0.45, 0), (1.0, 0.45, 2), (1.5, 0.90, 4), (2.5, 0.45, 7), (3.0, 0.45, 9), (3.5, 0.45, 7)]
YOKOI_C = [(0.0, 0.45, 7), (0.5, 0.45, 9), (1.0, 0.45, 12), (1.5, 0.90, 9), (2.5, 0.45, 7), (3.0, 0.45, 4), (3.5, 0.90, 2)]
YOKOI_D = [(0.0, 0.45, 4), (0.5, 0.45, 2), (1.0, 0.45, 0), (1.5, 0.45, 2), (2.0, 0.90, 4), (3.0, 0.95, 0)]

# Motyw „Planu prezesa” (marsz w c-moll, staccato z akcentem): G-C-Eb-D-C-B-G
PREZES_A = [(0.0, 0.35, 7), (0.5, 0.40, 12), (1.0, 0.45, 15), (1.5, 0.35, 14), (2.0, 0.45, 12), (2.5, 0.35, 11), (3.0, 0.65, 7)]
PREZES_B = [(0.0, 0.35, 7), (0.5, 0.40, 12), (1.0, 0.45, 15), (1.5, 0.35, 17), (2.0, 0.45, 15), (2.5, 0.35, 14), (3.0, 0.70, 12)]


def _komponuj_zapowiedz(p, ujecia_bloku):
    """0:00–0:06 — ciemny, punktowy puls zwiastuna z akcentami na cięciach zap_3 / zap_1 / zap_2 / zap_5."""
    p.glos("pizz", GM["pizz"], 108, 56)
    p.glos("mar", GM["marimba"], 104, 72)
    p.glos("cello", GM["cello"], 98, 58)
    p.glos("timp", GM["timpani"], 112, 64)
    p.glos("drm", 0, 95, 64, perkusja=True)
    beat = 60.0 / 126.0
    wz = [62, 65, 69, 70, 69, 65, 64, 62]
    t, i = 0.0, 0
    while t < p.dur:
        p.nuta("pizz", t, beat * 0.45, wz[i % len(wz)], 84 + (i % 2) * 10)
        p.nuta("mar", t, beat * 0.38, wz[(i + 2) % len(wz)] + 12, 68)
        if i % 2 == 0:
            p.nuta("drm", t, 0.12, 36, 92)  # stopa
        else:
            p.nuta("drm", t, 0.08, 37, 68)  # rimshot
        if i % 4 == 0:
            p.nuta("cello", t, beat * 3.8, 38 if (i // 4) % 2 == 0 else 41, 86)
        t += beat * 0.5
        i += 1
    # Akcenty kotłów dokładnie w chwilach cięć zwiastuna
    t_acc = 0.0
    for kl, sec in ujecia_bloku:
        p.nuta("timp", t_acc, 0.45, 50 if kl != "zap_5" else 45, 108)
        t_acc += sec


def _komponuj_magazyn(p, ujecia_bloku):
    """Chłodna tajemnica ciemnego magazynu w Ameryce 1981 (d-moll, pizzicato + czelesta + wiolonczela)."""
    p.glos("cel", GM["celesta"], 86, 74)
    p.glos("pizz", GM["pizz"], 96, 54)
    p.glos("cello", GM["cello"], 84, 58)
    p.glos("wb", GM["woodblock"], 68, 76)
    beat = 60.0 / 96.0
    bar = beat * 4
    progr = [
        (38, [50, 57, 62, 65], [69, 65, 62, 65]),   # Dm
        (46, [46, 53, 58, 62], [65, 62, 58, 62]),   # Bb
        (43, [55, 58, 62, 67], [67, 65, 62, 58]),   # Gm
        (45, [52, 57, 61, 64], [64, 61, 57, 61]),   # A
    ]
    # W ostatnim ujęciu bloku (d_pytanie) muzyka gaśnie w ciszę
    koniec_grania = p.dur - (ujecia_bloku[-1][1] if ujecia_bloku[-1][0] == "d_pytanie" else 0.0) + 0.6
    t, bi = 0.0, 0
    while t < koniec_grania:
        bas, ak, mel = progr[bi % len(progr)]
        p.nuta("cello", t, bar * 0.92, bas, 74)
        for k in range(4):
            tk = t + k * beat
            if tk >= koniec_grania:
                break
            p.nuta("pizz", tk, beat * 0.55, ak[k], 76 if k == 0 else 62)
            if k in (0, 2):
                p.nuta("cel", tk + beat * 0.5, beat * 0.85, mel[k] + 12, 64)
            p.nuta("wb", tk + beat * 0.5, 0.08, 76 if k % 2 == 0 else 72, 42)
        t += bar
        bi += 1


def _komponuj_fabryka(p, ujecia_bloku):
    """Kioto 1965 (koto + marimba) przechodzące w ironiczny marsz „Planu prezesa” (fagot + waltornia)."""
    p.glos("koto", GM["koto"], 90, 74)
    p.glos("mar", GM["marimba"], 94, 54)
    p.glos("bassoon", GM["bassoon"], 98, 58)
    p.glos("horn", GM["horn"], 82, 72)
    p.glos("pizz", GM["pizz"], 92, 62)
    p.glos("drm", 0, 76, 64, perkusja=True)
    # Znajdź chwilę startu części prezesa (gang_bankrut / d_mala)
    t_prezes = 0.0
    for kl, sec in ujecia_bloku:
        if kl in ("gang_bankrut", "d_mala"):
            break
        t_prezes += sec
    beat = 60.0 / 118.0
    bar = beat * 4
    # Część 1: fabryka kart (G-dur pentatoniczna: G A B D E)
    t, bi = 0.0, 0
    fab_ch = [(43, [55, 59, 62]), (40, [52, 55, 59]), (48, [55, 60, 64]), (50, [57, 62, 64])]
    fab_mel = [[67, 69, 71, 74, 71, 69, 67, 64], [64, 67, 69, 71, 69, 67, 62, 64]]
    while t < t_prezes - 0.05:
        bas, ak = fab_ch[bi % 4]
        mel = fab_mel[bi % 2]
        for k in range(4):
            tk = t + k * beat
            if tk >= t_prezes - 0.05:
                break
            p.nuta("pizz", tk, beat * 0.45, bas if k % 2 == 0 else bas + 7, 74)
            p.akord("mar", tk + beat * 0.5, beat * 0.32, ak, 56)
            p.nuta("koto", tk, beat * 0.42, mel[k * 2], 74)
            p.nuta("koto", tk + beat * 0.5, beat * 0.38, mel[k * 2 + 1], 62)
            p.nuta("drm", tk, 0.06, 76 if k % 2 == 0 else 77, 50)
        t += bar
        bi += 1
    # Część 2: Motyw „Planu prezesa” (c-moll, staccato marsz — akordy dobrane pod frazy A i B bez zderzeń)
    t = t_prezes
    bi = 0
    pr_ch = [(36, [48, 55, 60]), (41, [48, 53, 60]), (43, [50, 55, 59]), (36, [48, 51, 55])]
    while t < p.dur:
        bas, ak = pr_ch[bi % 4]
        fraza = PREZES_A if bi % 2 == 0 else PREZES_B
        for k in range(4):
            tk = t + k * beat
            if tk >= p.dur:
                break
            p.nuta("pizz", tk, beat * 0.40, bas if k % 2 == 0 else bas + 7, 82)
            if k in (1, 3):
                p.akord("horn", tk, beat * 0.30, ak, 62)
            p.nuta("drm", tk, 0.08, 36 if k % 2 == 0 else 38, 66 if k % 2 == 0 else 56)
        for dt_b, dur_b, iv in fraza:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta("bassoon", tn, dur_b * beat, 48 + iv, 86)
                if bi % 2 == 1 and dt_b in (1.0, 3.0):
                    p.nuta("horn", tn, dur_b * beat, 60 + iv, 68)
        t += bar
        bi += 1


def _komponuj_powaga(p, ujecia_bloku):
    """Sceny poważne (ZERO perkusji!): ciepły fortepian + wiolonczela; w yo_droga cisza, w yo_stol echo motywu Yokoia."""
    p.glos("piano", GM["piano"], 84, 60)
    p.glos("cello", GM["cello"], 78, 68)
    p.glos("cel", GM["celesta"], 76, 72)
    klucze = [kl for kl, _ in ujecia_bloku]
    # Jeśli to blok 2 (vb_klapa .. yo_stol): graj delikatnie do końca yo_odejscie, CISZA w yo_droga, szept motywu w yo_stol
    if "yo_droga" in klucze:
        t_cur = 0.0
        for kl, sec in ujecia_bloku:
            if kl == "vb_klapa":
                p.nuta("cello", t_cur, sec * 0.95, 38, 64)  # D2
                p.akord("piano", t_cur + 0.1, 2.6, [50, 57, 62, 65], 54, strum=0.06)
                p.akord("piano", t_cur + 2.9, 2.5, [46, 53, 58, 62], 50, strum=0.06)
            elif kl == "yo_odejscie":
                p.nuta("cello", t_cur, sec * 0.90, 45, 58)  # A2
                p.akord("piano", t_cur + 0.1, 2.2, [45, 52, 57, 60], 48, strum=0.06)
                p.nuta("piano", t_cur + 2.4, 1.4, 62, 46)
            elif kl == "yo_droga":
                pass  # Celowa cisza w rozpisce: „Muzyka milknie.”
            elif kl == "yo_stol":
                # Samotne, czułe echo pierwszych 4 nut motywu Yokoia (D5-E5-F#5-A5) nad cichym akordem D
                p.nuta("cello", t_cur + 0.3, sec - 0.5, 38, 48)
                for off, pitch in ((0.4, 74), (1.15, 76), (1.9, 78), (2.7, 81)):
                    if off < sec - 0.3:
                        p.nuta("cel", t_cur + off, 1.1, pitch, 56)
                p.akord("piano", t_cur + 2.7, sec - 2.6, [50, 57, 62], 46, strum=0.08)
            t_cur += sec
        return
    # Blok 1: plan_upadek — pojedynczy zgaszony akord d-moll, gaśnie gdy Yamauchi gasi lampę
    p.nuta("cello", 0.05, min(4.2, p.dur - 1.2), 38, 62)
    p.akord("piano", 0.1, 2.4, [50, 57, 62, 65], 56, strum=0.07)
    if p.dur > 3.2:
        p.akord("piano", 2.6, 2.0, [45, 52, 57, 61], 48, strum=0.07)


def _komponuj_warsztat(p, ujecia_bloku):
    """MOTYW YOKOIA — ciepły, kameralny warsztat konstruktora (D-dur: czelesta, gitara nylonowa, pizzicato, tykanie)."""
    p.glos("cel", GM["celesta"], 92, 70)
    p.glos("gtr", GM["guitar"], 88, 54)
    p.glos("bass", GM["ac_bass"], 92, 62)
    p.glos("wb", GM["woodblock"], 64, 76)
    p.glos("koto", GM["koto"], 72, 48)
    beat = 60.0 / 108.0
    bar = beat * 4
    progr = [
        (38, [50, 57, 62, 66]),   # D
        (47, [47, 54, 59, 62]),   # Bm
        (43, [43, 50, 55, 59]),   # G
        (45, [45, 52, 57, 64]),   # A5 (czyste pod końcówkę motywu na D)
        (38, [50, 57, 62, 66]),   # D
        (42, [42, 49, 54, 57]),   # F#m
        (43, [43, 50, 55, 59]),   # G
        (45, [45, 52, 57, 64]),   # A7sus
    ]
    frazy = [YOKOI_A, YOKOI_B, YOKOI_C, YOKOI_D]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % len(progr)]
        fraza = frazy[bi % len(frazy)]
        # Bas + rozłożone akordy gitary nylonowej
        for k in range(4):
            tk = t + k * beat
            if tk >= p.dur:
                break
            if k in (0, 2):
                p.nuta("bass", tk, beat * 1.4, bas if k == 0 else bas + 7, 74)
            p.nuta("gtr", tk, beat * 0.75, ak[k], 62 if k == 0 else 52)
            p.nuta("gtr", tk + beat * 0.5, beat * 0.45, ak[(k + 2) % 4], 44)
            p.nuta("wb", tk + beat * 0.5, 0.06, 76 if k % 2 == 0 else 72, 36)
        # Melodia: Motyw Yokoia na czelestę (co 2. takty delikatne echo koto)
        for dt_b, dur_b, iv in fraza:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta("cel", tn, dur_b * beat, 74 + iv, 74 if dt_b in (0.0, 1.5) else 64)
                if bi % 2 == 1 and dt_b in (0.0, 1.5, 3.0):
                    p.nuta("koto", tn, dur_b * beat, 62 + iv, 56)
        t += bar
        bi += 1


def _komponuj_gwiazdka(p, ujecia_bloku):
    """Grudzień 1966 — świąteczny walczyk w 3/4 (F-dur): Motyw Yokoia na czelestę, dzwonki, harfę, smyczki i dzwoneczki."""
    p.glos("cel", GM["celesta"], 92, 68)
    p.glos("glock", GM["glock"], 78, 76)
    p.glos("harp", GM["harp"], 84, 52)
    p.glos("str", GM["warm_str"], 72, 64)
    p.glos("bass", GM["pizz"], 86, 60)
    p.glos("drm", 0, 62, 74, perkusja=True)
    beat = 60.0 / 120.0
    bar = beat * 3  # walc 3/4
    progr = [
        (41, [53, 57, 60, 65]),  # F
        (46, [50, 53, 58, 62]),  # Bb
        (48, [52, 55, 60, 64]),  # C
        (41, [53, 57, 60, 65]),  # F
        (38, [50, 53, 57, 62]),  # Dm
        (43, [50, 55, 58, 62]),  # Gm
        (48, [52, 55, 58, 60]),  # C7
        (41, [53, 57, 60, 65]),  # F
    ]
    mel_walc = [
        [(0.0, 0.9, 65), (1.0, 0.9, 67), (2.0, 0.9, 69)],
        [(0.0, 1.4, 72), (1.5, 0.45, 70), (2.0, 0.9, 69)],
        [(0.0, 0.9, 67), (1.0, 0.9, 64), (2.0, 0.9, 67)],
        [(0.0, 1.8, 65), (2.0, 0.9, 60)],
        [(0.0, 0.9, 69), (1.0, 0.9, 72), (2.0, 0.9, 74)],
        [(0.0, 1.4, 70), (1.5, 0.45, 69), (2.0, 0.9, 67)],
        [(0.0, 0.9, 64), (1.0, 0.9, 67), (2.0, 0.9, 70)],
        [(0.0, 2.4, 65)],
    ]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % 8]
        p.nuta("bass", t, beat * 0.8, bas, 78)
        p.akord("harp", t + beat, beat * 0.7, ak[:3], 60, strum=0.025)
        p.akord("harp", t + 2 * beat, beat * 0.7, ak[1:], 56, strum=0.025)
        if bi % 2 == 0:
            p.akord("str", t, bar * 1.9, ak[:3], 52)
        # Delikatne dzwoneczki świąteczne (GM 83 = Jingle Bell) w rytmie walca
        p.nuta("drm", t + beat, 0.18, 83, 44)
        for dt_b, dur_b, pitch in mel_walc[bi % 8]:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta("cel", tn, dur_b * beat, pitch + 12, 74)
                if dt_b == 0.0:
                    p.nuta("glock", tn, dur_b * beat * 0.8, pitch + 12, 54)
        t += bar
        bi += 1


def _komponuj_plan(p, ujecia_bloku):
    """Powrót Motywu „Planu prezesa” — pewny siebie, dęty marsz 1973 (strzelnice laserowe, kredyty)."""
    p.glos("bassoon", GM["bassoon"], 98, 56)
    p.glos("brass", GM["brass"], 84, 70)
    p.glos("pizz", GM["pizz"], 94, 60)
    p.glos("timp", GM["timpani"], 94, 64)
    p.glos("drm", 0, 82, 64, perkusja=True)
    beat = 60.0 / 120.0
    bar = beat * 4
    progr = [(36, [48, 55, 60]), (39, [51, 55, 58]), (43, [50, 55, 62]), (41, [48, 53, 60])]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % 4]
        fraza = PREZES_A if bi % 2 == 0 else PREZES_B
        p.nuta("timp", t, beat * 0.7, bas, 84)
        for k in range(4):
            tk = t + k * beat
            if tk >= p.dur:
                break
            p.nuta("pizz", tk, beat * 0.42, bas if k % 2 == 0 else bas + 7, 82)
            p.nuta("drm", tk, 0.08, 36 if k % 2 == 0 else 38, 74 if k % 2 == 0 else 64)
            if k in (0, 2):
                p.akord("brass", tk, beat * 0.45, ak, 66)
        for dt_b, dur_b, iv in fraza:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta("bassoon", tn, dur_b * beat, 48 + iv, 88)
                p.nuta("brass", tn, dur_b * beat * 0.8, 60 + iv, 62)
        t += bar
        bi += 1


def _komponuj_dlug(p, ujecia_bloku):
    """Kryzys naftowy 1973 i 6 lat długu (7 mld jenów) — ciężkie ostinato wiolonczeli i kontrabasu + ciemny fortepian."""
    p.glos("cbass", GM["cbass"], 92, 60)
    p.glos("cello", GM["cello"], 90, 68)
    p.glos("piano", GM["piano"], 82, 56)
    p.glos("wb", GM["woodblock"], 60, 74)
    beat = 60.0 / 76.0
    bar = beat * 4
    progr = [
        (36, [48, 51, 55]),  # Cm
        (34, [46, 50, 53]),  # Bb
        (32, [44, 48, 51]),  # Ab
        (31, [43, 47, 50]),  # G
    ]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % 4]
        p.nuta("cbass", t, bar * 0.92, bas, 82)
        p.nuta("cello", t, beat * 1.8, bas + 12, 74)
        p.nuta("cello", t + beat * 2, beat * 1.8, bas + 15 if bi % 4 != 3 else bas + 11, 70)
        p.akord("piano", t, beat * 2.5, ak, 64, strum=0.04)
        p.nuta("piano", t + beat * 3, beat * 0.85, ak[2] + 12, 54)
        # Powolne tykanie mijających lat
        for k in range(4):
            p.nuta("wb", t + k * beat, 0.05, 72 if k % 2 == 0 else 68, 38)
        t += bar
        bi += 1


def _komponuj_podroz(p, ujecia_bloku):
    """Słoneczny podjazd, jazda limuzyną z szefem i pociąg o zachodzie (G-dur: Rhodes, klarnet, pizzicato, miotełki)."""
    p.glos("rhodes", GM["rhodes"], 92, 56)
    p.glos("clar", GM["clarinet"], 86, 70)
    p.glos("bass", GM["ac_bass"], 94, 62)
    p.glos("drm", 0, 74, 66, perkusja=True)
    beat = 60.0 / 122.0
    bar = beat * 4
    progr = [
        (43, [55, 59, 62, 66]),  # Gmaj7
        (40, [52, 55, 59, 62]),  # Em7
        (48, [52, 55, 60, 64]),  # Cmaj7
        (50, [54, 57, 60, 62]),  # D7
    ]
    frazy = [YOKOI_A, YOKOI_B, YOKOI_C, YOKOI_D]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % 4]
        p.akord("rhodes", t, beat * 1.7, ak, 68, strum=0.02)
        p.akord("rhodes", t + beat * 2.5, beat * 1.3, ak, 58)
        for k in range(4):
            tk = t + k * beat
            if tk >= p.dur:
                break
            p.nuta("bass", tk, beat * 0.65, bas + (0, 4, 7, 5)[k], 78)
            p.nuta("drm", tk, 0.08, 36 if k in (0, 2) else 42, 64 if k in (0, 2) else 46)
            p.nuta("drm", tk + beat * 0.5, 0.06, 42, 38)
        # Lekki cytat motywu Yokoia na klarnecie (G-dur)
        for dt_b, dur_b, iv in frazy[bi % 4]:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta("clar", tn, dur_b * beat, 67 + iv, 70)
        t += bar
        bi += 1


def _komponuj_kieszen(p, ujecia_bloku):
    """Game & Watch / Game Boy — krystaliczna energia kieszonkowej zabawki (A-dur: Rhodes, dzwonki, finger bass)."""
    p.glos("rhodes", GM["rhodes"], 92, 54)
    p.glos("glock", GM["glock"], 82, 74)
    p.glos("cel", GM["celesta"], 84, 68)
    p.glos("bass", GM["fg_bass"], 94, 62)
    p.glos("str", GM["warm_str"], 72, 64)
    p.glos("drm", 0, 78, 64, perkusja=True)
    beat = 60.0 / 124.0
    bar = beat * 4
    progr = [
        (45, [57, 61, 64, 69]),  # A
        (42, [54, 57, 61, 64]),  # F#m7
        (38, [54, 57, 62, 66]),  # D
        (40, [56, 59, 62, 64]),  # E7
    ]
    frazy = [YOKOI_A, YOKOI_B, YOKOI_C, YOKOI_D]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % 4]
        p.akord("rhodes", t, beat * 1.4, ak, 68)
        p.akord("rhodes", t + beat * 2.0, beat * 1.4, ak, 60)
        if bi >= 2:  # ciepłe smyczki podnoszą energię sukcesu
            p.akord("str", t, bar * 0.94, ak[:3], 54)
        for k in range(4):
            tk = t + k * beat
            if tk >= p.dur:
                break
            p.nuta("bass", tk, beat * 0.45, bas, 80)
            p.nuta("bass", tk + beat * 0.5, beat * 0.40, bas + 7, 64)
            p.nuta("drm", tk, 0.08, 36 if k % 2 == 0 else 38, 68 if k % 2 == 0 else 58)
            p.nuta("drm", tk + beat * 0.5, 0.05, 42, 44)
        for dt_b, dur_b, iv in frazy[bi % 4]:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta("cel", tn, dur_b * beat, 69 + iv, 72)
                if dt_b in (0.0, 1.5, 3.0):
                    p.nuta("glock", tn, dur_b * beat * 0.7, 81 + iv, 56)
        t += bar
        bi += 1


def _komponuj_ocean(p, ujecia_bloku):
    """Kołyszący się frachtowiec na Pacyfiku (6/8, e-moll: akordeon, wiolonczela, marimba)."""
    p.glos("acc", GM["accordion"], 84, 56)
    p.glos("cello", GM["cello"], 88, 66)
    p.glos("mar", GM["marimba"], 82, 72)
    p.glos("bass", GM["ac_bass"], 86, 62)
    eighth = 60.0 / (92.0 * 3.0)  # kołyszące 6/8
    bar = eighth * 6
    progr = [
        (40, [52, 55, 59, 64]),  # Em
        (36, [48, 52, 55, 60]),  # C
        (45, [52, 57, 60, 64]),  # Am
        (47, [51, 54, 59, 63]),  # B7
    ]
    mel = [
        [(0, 3, 64), (3, 2, 67), (5, 1, 64)],
        [(0, 3, 64), (3, 3, 60)],
        [(0, 2, 64), (2, 1, 62), (3, 3, 60)],
        [(0, 3, 59), (3, 3, 59)],
    ]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % 4]
        p.nuta("bass", t, eighth * 2.8, bas, 76)
        p.nuta("bass", t + eighth * 3, eighth * 2.6, bas + 7, 66)
        p.nuta("cello", t, bar * 0.94, bas + 12, 68)
        for s in range(6):
            ts = t + s * eighth
            if ts >= p.dur:
                break
            p.nuta("mar", ts, eighth * 0.85, ak[s % 4] + (12 if s >= 4 else 0), 54 if s in (0, 3) else 42)
        for s0, ds, pitch in mel[bi % 4]:
            tn = t + s0 * eighth
            if tn < p.dur:
                p.nuta("acc", tn, ds * eighth * 0.9, pitch, 68)
        t += bar
        bi += 1


def _komponuj_pracownia(p, ujecia_bloku):
    """Pracownia Miyamoto 1981 (C-dur: gitara, marimba, flet, czelesta z cytatem Yokoia)."""
    p.glos("gtr", GM["guitar"], 88, 54)
    p.glos("mar", GM["marimba"], 88, 70)
    p.glos("flute", GM["flute"], 80, 68)
    p.glos("cel", GM["celesta"], 84, 74)
    p.glos("bass", GM["pizz"], 88, 60)
    p.glos("drm", 0, 64, 66, perkusja=True)
    beat = 60.0 / 114.0
    bar = beat * 4
    progr = [
        (36, [48, 52, 55, 60]),  # C
        (45, [48, 52, 57, 60]),  # Am
        (41, [48, 53, 57, 60]),  # F
        (43, [47, 50, 55, 59]),  # G
    ]
    frazy = [YOKOI_A, YOKOI_B, YOKOI_C, YOKOI_D]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % 4]
        for k in range(4):
            tk = t + k * beat
            if tk >= p.dur:
                break
            p.nuta("bass", tk, beat * 0.55, bas if k % 2 == 0 else bas + 7, 74)
            p.nuta("gtr", tk, beat * 0.65, ak[k], 60)
            p.nuta("mar", tk + beat * 0.5, beat * 0.35, ak[(k + 1) % 4] + 12, 54)
            p.nuta("drm", tk + beat * 0.5, 0.05, 70, 40)  # marakas / lekki puls szkicowania
        # Na przemian flet (Miyamoto) i czelesta (Yokoi niosący jego szkice)
        instr = "flute" if (bi // 4) % 2 == 0 else "cel"
        for dt_b, dur_b, iv in frazy[bi % 4]:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta(instr, tn, dur_b * beat, 72 + iv, 70)
        t += bar
        bi += 1


def _komponuj_przerobka(p, ujecia_bloku):
    """Nocna praca w magazynie — śrubokręty, 2000 automatów i rosnące napięcie przed pobudką (d-moll)."""
    p.glos("mar", GM["marimba"], 94, 54)
    p.glos("pizz", GM["pizz"], 96, 70)
    p.glos("bass", GM["fg_bass"], 94, 62)
    p.glos("cello", GM["cello"], 82, 58)
    p.glos("drm", 0, 82, 64, perkusja=True)
    beat = 60.0 / 124.0
    bar = beat * 4
    progr = [
        (38, [50, 53, 57, 62]),  # Dm
        (36, [48, 52, 55, 60]),  # C
        (34, [46, 50, 53, 58]),  # Bb
        (33, [45, 49, 52, 57]),  # A
    ]
    t, bi = 0.0, 0
    while t < p.dur:
        prog_nar = min(1.0, t / max(1.0, p.dur))
        bas, ak = progr[bi % 4]
        p.nuta("cello", t, bar * 0.90, bas + 12, int(60 + 20 * prog_nar))
        for k in range(8):
            tk = t + k * beat * 0.5
            if tk >= p.dur:
                break
            p.nuta("mar", tk, beat * 0.35, ak[k % 4] + 12, int(60 + 18 * prog_nar))
            if k % 2 == 0:
                p.nuta("bass", tk, beat * 0.42, bas, int(74 + 14 * prog_nar))
                p.nuta("pizz", tk, beat * 0.38, ak[(k // 2) % 4], int(68 + 14 * prog_nar))
                p.nuta("drm", tk, 0.08, 36 if (k // 2) % 2 == 0 else 37, int(64 + 16 * prog_nar))
            else:
                p.nuta("drm", tk, 0.05, 42, int(44 + 14 * prog_nar))
        t += bar
        bi += 1


def _komponuj_pobudka(p, ujecia_bloku):
    """DONKEY KONG BUDZI AUTOMATY! Triumfalny wybuch radości w D-dur (fortepian, smyczki, dęte, dzwonki, pełny groove)."""
    p.glos("piano", GM["piano"], 96, 56)
    p.glos("str", GM["strings"], 88, 64)
    p.glos("glock", GM["glock"], 88, 76)
    p.glos("brass", GM["brass"], 82, 52)
    p.glos("bass", GM["fg_bass"], 96, 62)
    p.glos("drm", 0, 88, 64, perkusja=True)
    beat = 60.0 / 126.0
    bar = beat * 4
    progr = [
        (38, [50, 54, 57, 62]),  # D
        (35, [47, 54, 59, 62]),  # Bm
        (43, [50, 55, 59, 62]),  # G
        (45, [52, 57, 64, 69]),  # A5 (czyste pod końcówkę frazy D)
    ]
    frazy = [YOKOI_A, YOKOI_C, YOKOI_B, YOKOI_D]
    t, bi = 0.0, 0
    while t < p.dur:
        bas, ak = progr[bi % len(progr)]
        p.akord("str", t, bar * 0.94, [m + 12 for m in ak[:3]], 74)
        p.akord("piano", t, beat * 1.6, ak, 78)
        p.akord("piano", t + beat * 2.0, beat * 1.6, ak, 72)
        if bi % 2 == 0:
            p.akord("brass", t, beat * 0.85, ak[:3], 72)
        for k in range(4):
            tk = t + k * beat
            if tk >= p.dur:
                break
            p.nuta("bass", tk, beat * 0.45, bas, 86)
            p.nuta("bass", tk + beat * 0.5, beat * 0.38, bas + 7, 70)
            p.nuta("drm", tk, 0.10, 36 if k % 2 == 0 else 38, 82 if k % 2 == 0 else 74)
            p.nuta("drm", tk + beat * 0.5, 0.06, 42, 54)
        for dt_b, dur_b, iv in frazy[bi % 4]:
            tn = t + dt_b * beat
            if tn < p.dur:
                p.nuta("glock", tn, dur_b * beat, 74 + iv, 76)
                p.nuta("piano", tn, dur_b * beat, 74 + iv, 72)
        t += bar
        bi += 1


def _komponuj_muzeum(p, ujecia_bloku):
    """Finał — Uji, Kioto 2024: pełny, ciepły powrót Motywu Yokoia (czelesta, fortepian, koto, harfa, ciepłe smyczki)."""
    p.glos("cel", GM["celesta"], 92, 68)
    p.glos("piano", GM["piano"], 92, 56)
    p.glos("koto", GM["koto"], 80, 76)
    p.glos("harp", GM["harp"], 84, 50)
    p.glos("str", GM["warm_str"], 84, 64)
    p.glos("cello", GM["cello"], 84, 60)
    beat = 60.0 / 104.0
    bar = beat * 4
    progr = [
        (38, [50, 54, 57, 62]),  # D
        (43, [50, 55, 59, 62]),  # G
        (47, [47, 54, 59, 62]),  # Bm
        (45, [52, 57, 64, 69]),  # A5
        (38, [50, 54, 57, 64]),  # Dadd9 (ciepłe zakończenie)
    ]
    frazy = [YOKOI_A, YOKOI_B, YOKOI_C, YOKOI_D]
    # Ostatnie ~2.6 s to czuły, wygasający akord finałowy Dmaj9 (ramię wciąż otwarte w ciemności)
    koniec_rytmu = max(2.0, p.dur - 2.6)
    t, bi = 0.0, 0
    while t < koniec_rytmu:
        bas, ak = progr[bi % 4]
        p.nuta("cello", t, bar * 0.94, bas, 74)
        p.akord("str", t, bar * 0.94, [m + 12 for m in ak[:3]], 66)
        p.akord("harp", t, beat * 2.2, ak, 66, strum=0.05)
        p.akord("piano", t, beat * 1.9, ak, 66)
        p.akord("piano", t + beat * 2.0, beat * 1.8, ak, 60)
        for dt_b, dur_b, iv in frazy[bi % 4]:
            tn = t + dt_b * beat
            if tn < koniec_rytmu:
                p.nuta("cel", tn, dur_b * beat, 74 + iv, 78)
                if dt_b in (0.0, 1.5, 3.0):
                    p.nuta("koto", tn, dur_b * beat * 0.85, 62 + iv, 66)
        t += bar
        bi += 1
    # Akord finałowy Dmaj9 (ciepły, otwarty, powoli gaśnie)
    tf = min(t, p.dur - 2.2)
    rem = p.dur - tf
    p.nuta("cello", tf, rem, 38, 66)
    p.akord("str", tf, rem, [62, 66, 69, 76], 62)
    p.akord("harp", tf, rem, [50, 57, 62, 66, 74, 76], 70, strum=0.07)
    p.nuta("cel", tf + 0.35, rem - 0.3, 74, 72)
    p.nuta("cel", tf + 0.75, rem - 0.7, 78, 68)
    p.nuta("cel", tf + 1.15, rem - 1.1, 81, 64)


KOMPOZYTOR = {
    "zapowiedz": _komponuj_zapowiedz,
    "magazyn": _komponuj_magazyn,
    "fabryka": _komponuj_fabryka,
    "powaga": _komponuj_powaga,
    "warsztat": _komponuj_warsztat,
    "gwiazdka": _komponuj_gwiazdka,
    "plan": _komponuj_plan,
    "dlug": _komponuj_dlug,
    "podroz": _komponuj_podroz,
    "kieszen": _komponuj_kieszen,
    "ocean": _komponuj_ocean,
    "pracownia": _komponuj_pracownia,
    "przerobka": _komponuj_przerobka,
    "pobudka": _komponuj_pobudka,
    "muzeum": _komponuj_muzeum,
}


def _render_bloku(arg):
    """Renderuje jeden blok muzyki w osobnym procesie z unikalnymi plikami roboczymi (zero kolizji)."""
    bi, temat, mid_path, wav_path, sf2_path, dur = arg
    fs = shutil.which("fluidsynth") or "/opt/homebrew/bin/fluidsynth"
    cmd = [fs, "-ni", "-g", "0.85", "-R", "1", "-C", "1", "-r", str(SR), "-F", str(wav_path), str(sf2_path), str(mid_path)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"fluidsynth blok {bi} ({temat}): {r.stderr[-400:]}")
    with wave.open(str(wav_path), "rb") as wf:
        ch = wf.getnchannels()
        n = wf.getnframes()
        raw = np.frombuffer(wf.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    sig = raw.reshape(-1, ch) if ch == 2 else np.repeat(raw[:, None], 2, axis=1)
    # Przytnij dokładnie do długości bloku + mały zapas wygaszania (0.12 s)
    cel_n = int(round((dur + 0.14) * SR))
    if len(sig) < cel_n:
        sig = np.pad(sig, ((0, cel_n - len(sig)), (0, 0)))
    else:
        sig = sig[:cel_n]
    return bi, temat, sig


def _cisza(buf, t0, t1, wyjscie=0.35, wejscie=0.45):
    i0, i1 = max(0, int(t0 * SR)), min(len(buf), int(t1 * SR))
    if i1 <= i0:
        return
    n0 = min(int(wyjscie * SR), i1 - i0)
    n1 = min(int(wejscie * SR), len(buf) - i1)
    if n0 > 0:
        buf[i0:i0 + n0] *= np.linspace(1.0, 0.0, n0, dtype=np.float32)[:, None]
    buf[i0 + n0:i1] = 0.0
    if n1 > 0:
        buf[i1:i1 + n1] *= np.linspace(0.0, 1.0, n1, dtype=np.float32)[:, None]


def _przystanek(buf, t_hit, dur=0.55, db=-9.0):
    """Krótki przystanek muzyki przed puentą (Podręcznik → Dźwięk, zasada 9)."""
    i0 = max(0, int((t_hit - 0.12) * SR))
    i1 = min(len(buf), int((t_hit + dur) * SR))
    if i1 <= i0 + 64:
        return
    lo = 10.0 ** (db / 20.0)
    n = i1 - i0
    dn = min(int(0.10 * SR), n // 3)
    up = min(int(0.28 * SR), n // 2)
    env = np.full(n, lo, dtype=np.float32)
    env[:dn] = np.linspace(1.0, lo, dn, dtype=np.float32)
    env[-up:] = np.linspace(lo, 1.0, up, dtype=np.float32)
    buf[i0:i1] *= env[:, None]


def generuj():
    sf2 = znajdz_sf2()
    uj = dane.ujecia()
    dur = float(render.DUR)
    idx_map = {u[2]: i for i, u in enumerate(uj)}

    # Zbuduj 18 bloków z dane.MUZYKA (początek i koniec dokładnie na cięciach ujęć)
    starty = [idx_map[kl] for kl, _ in dane.MUZYKA]
    bloki = []
    for bi, (kl_start, temat) in enumerate(dane.MUZYKA):
        i0 = starty[bi]
        i1 = starty[bi + 1] if bi + 1 < len(starty) else len(uj)
        a = render.SCENES[i0][0]
        b = render.SCENES[i1 - 1][1]
        uj_bloku = [(uj[k][2], uj[k][5]) for k in range(i0, i1)]
        bloki.append((bi, temat, a, b, uj_bloku))

    tmp_dir = Path(tempfile.mkdtemp(prefix="nt_muzyka_"))
    try:
        zadania = []
        suma_nut = 0
        wszystkie_bledy = []
        for bi, temat, a, b, uj_bloku in bloki:
            part = Partytura(f"{bi:02d}_{temat}", b - a)
            KOMPOZYTOR[temat](part, uj_bloku)
            bledy = part.sprawdz_nuty()
            wszystkie_bledy.extend(bledy)
            suma_nut += len(part.nuty)
            mid_p = tmp_dir / f"b{bi:02d}_{temat}.mid"
            wav_p = tmp_dir / f"b{bi:02d}_{temat}.wav"
            part.zapisz_midi(mid_p)
            zadania.append((bi, temat, mid_p, wav_p, sf2, b - a))

        if wszystkie_bledy:
            print(f"BŁĘDY NUT ({len(wszystkie_bledy)} z {suma_nut}):", file=sys.stderr)
            for e in wszystkie_bledy[:20]:
                print(" ", e, file=sys.stderr)
            raise SystemExit(1)
        print(f"Kontrola nut: {suma_nut} nut w {len(bloki)} blokach, 0 błędów.", flush=True)

        # Render równoległy (4 procesy, osobne pliki robocze)
        with ProcessPoolExecutor(max_workers=4) as ex:
            wyniki = list(ex.map(_render_bloku, zadania))

        total_n = int(round(dur * SR))
        buf = np.zeros((total_n, 2), dtype=np.float32)

        # Złożenie bloków na oś z wyrównaniem głośności stylów i cięciem na granicy ujęć (0,12 s / 0,04 s)
        target_rms = 10.0 ** (MUZYKA_DB / 20.0)
        for (bi, temat, sig), (_, _, a, b, _) in zip(wyniki, bloki):
            n_bl = int(round((b - a) * SR))
            sig = sig[:min(len(sig), n_bl + int(0.12 * SR))].copy()
            # Pomiar RMS aktywnej części bloku (powyżej -55 dB)
            energia = np.mean(sig ** 2, axis=1)
            aktywne = energia[energia > 10 ** (-55 / 10)]
            if len(aktywne) > 100:
                rms = float(np.sqrt(np.mean(aktywne)))
                wzm = target_rms * (10.0 ** (STYLE_DB.get(temat, 0.0) / 20.0)) / max(rms, 1e-7)
                sig *= min(wzm, 6.0)
            # Cięcie tematu na cięciu ujęcia: 0,04 s wejście, 0,12 s wyjście (Podręcznik → Dźwięk, zasada 8)
            fi = min(int(0.04 * SR), len(sig) // 4)
            fo = min(int(0.12 * SR), len(sig) // 4)
            if fi > 0:
                sig[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
            if fo > 0:
                sig[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]
            i0 = int(round(a * SR))
            ln = min(len(sig), total_n - i0)
            if ln > 0:
                buf[i0:i0 + ln] += sig[:ln]

        # Celowe cisze z RETENCJA["cisza"] (pytanie haka, zgaszenie lampy, droga 1997)
        def chwila(kl, slowo, d=0.0):
            return render.SCENES[idx_map[kl]][0] + sl(kl, slowo) + d

        _cisza(buf, chwila("d_pytanie", "repairman's", -0.15), render.SCENES[idx_map["d_pytanie"]][1], wyjscie=0.35, wejscie=0.05)
        _cisza(buf, chwila("plan_upadek", "bankruptcy", 0.0), render.SCENES[idx_map["plan_upadek"]][1], wyjscie=0.5, wejscie=0.08)
        _cisza(buf, render.SCENES[idx_map["yo_droga"]][0] + 0.15, render.SCENES[idx_map["yo_droga"]][1] - 0.1, wyjscie=0.45, wejscie=0.4)

        # Krótkie przystanki muzyki przed kluczowymi puentami (zasada 9)
        for kl, word in (
            ("reka_rozkaz", "sell"),
            ("d_natychmiast", "right"),
            ("art_popeye", "couldn't"),
            ("usa_budzi", "Donkey"),
            ("gb_sto", "hundred"),
        ):
            _przystanek(buf, chwila(kl, word), dur=0.55, db=-8.0)

        # Łagodne ściszenie pod kwestiami lektora (Podręcznik → Dźwięk, zasada 5)
        buf *= sciszanie(okna_glosu(render.SCENES), total_n, SR, POD_LEKTOREM_DB, przerwa=1.8)[:, None]

        # Miękkie wygaszenie samego końca filmu (ostatnie 0,6 s z otwartym ramieniem)
        fo_end = min(int(0.60 * SR), total_n // 8)
        buf[-fo_end:] *= np.linspace(1.0, 0.0, fo_end, dtype=np.float32)[:, None]
        buf = np.tanh(buf * 0.96) * 0.90

        OUT_DIR.mkdir(parents=True, exist_ok=True)
        tmp_wav = OUT_DIR / "_muzyka_tmp.wav"
        out_m4a = OUT_DIR / "muzyka.m4a"
        pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
        with wave.open(str(tmp_wav), "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes(pcm.tobytes())
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp_wav), "-c:a", "aac", "-b:a", "192k", str(out_m4a)], check=True)
        tmp_wav.unlink(missing_ok=True)
        print(f"OK muzyka: {out_m4a} ({dur:.2f} s, {out_m4a.stat().st_size / 1e6:.2f} MB, 18 bloków, {suma_nut} nut)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    generuj()
