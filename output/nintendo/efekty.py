r"""Efekty dźwiękowe (SFX), tła 26 miejsc i akustyka wnętrz dla filmu „The Repairman Who Saved Nintendo”.

Zgodnie z Podręcznikiem pracowni (`docs/podrecznik/08_DZWIEK.md`) oraz `docs/filmy/nintendo/LICENCJE_DZWIEKU.md`:
  - Wszystkie efekty pochodzą z prawdziwych próbek CC0 (Kenney.nl: Impact, RPG, Interface, UI, Digital — 394 pliki)
    oraz prawdziwych efektów środowiskowych z banku `FluidR3_GM.sf2` (MIT: fale oceanu, ptaki, dzwonek telefonu,
    gwar/oklaski, dzwoneczki).
  - Zero kolizji plików roboczych: każda próbka ma stałą ścieżkę w `build/sfx_cache/`, dekodowana raz.
  - Każde z 85 ujęć ma zdarzenia trafiające dokładnie w słowa lektora (`lektor.sl`, prawdziwe `.slowa.json`) i w kod
    animacji (`dane.chwile`).
  - Charakterystyczny, wielowarstwowy dźwięk składanego ramienia Ultra Hand (drewniane listewki + nożycowy klik +
    zatrzask chwytu) wraca przez cały film aż do finału w muzeum.
  - Każda z 26 dekoracji dostaje własną akustykę pomieszczenia (wczesne odbicia / pogłos) i tło miejsca z wejściem
    J-cut (`-0,30 s`, zasada 11) — bez cyfrowej ciszy między kwestiami.
  - W scenach poważnych (`dane.POWAGA`: `plan_upadek`, `yo_odejscie`, `yo_droga`, `yo_stol`) ZERO efektów komicznych.

Użycie:
  python3 -I output/nintendo/efekty.py   → output/nintendo/dzwiek_en/efekty.m4a
"""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import math
import os
import random
import re
import shutil
import struct
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / "docs/filmy/nintendo/ujecia"))

import dane  # noqa: E402
import miejsca  # noqa: E402
import render  # noqa: E402
from lektor import okna_glosu, po_kw, sciszanie, sl  # noqa: E402

SR = 44100
OUT_DIR = HERE / "dzwiek_en"
CACHE_DIR = HERE / "build/sfx_cache"
POD_LEKTOREM_DB = -7.5   # ściszenie efektów pod głosem lektora (Podręcznik → Dźwięk, zasada 5)
EFEKTY_DB = 4.5          # wyraziste, rytmiczne foley i mechanika (miękki limiter trzyma szczyty)


def znajdz_paczke():
    kandydaci = [
        os.environ.get("DOCOS_DZWIEK_PACZKA"),
        REPO / "pilot/assets/dzwiek_paczka",
        REPO.parents[2] / "pilot/assets/dzwiek_paczka" if len(REPO.parents) >= 3 else None,
        Path("/Users/krystiangaleczka/Documents/YT/pilot/assets/dzwiek_paczka"),
    ]
    for p in kandydaci:
        if p and Path(p).exists():
            return Path(p)
    raise SystemExit("Brak lokalnej paczki CC0/MIT w pilot/assets/dzwiek_paczka/.")


# =====================================================================================================================
# BIBLIOTEKA PRÓBEK CC0 + EFEKTY ŚRODOWISKOWE MIT (DEKODOWANE RAZ DO PAMIĘCI)
# =====================================================================================================================

class Biblioteka:
    """Ładuje próbki CC0 (Kenney) i efekty MIT (FluidR3_GM) z lokalnej paczki; nigdy nie robi kolizji plików."""

    def __init__(self, paczka: Path):
        self.paczka = paczka
        self.cc0_root = paczka / "cc0"
        self.sf2 = paczka / "sf2/FluidR3_GM.sf2"
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        self.grupy = {}   # prefiks -> [Path, ...]
        for p in sorted(self.cc0_root.rglob("*")):
            if p.suffix.lower() in (".wav", ".ogg"):
                g = re.sub(r"[_-]?\d+\.(wav|ogg)$", "", p.name, flags=re.I)
                self.grupy.setdefault(g, []).append(p)
        self._pcm = {}    # Path -> float32 mono 44.1 kHz
        self._mit = {}    # nazwa -> float32 mono 44.1 kHz
        self._przygotuj_mit()

    def _dekoduj(self, path: Path):
        if path in self._pcm:
            return self._pcm[path]
        out = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
            capture_output=True, check=True,
        ).stdout
        arr = np.frombuffer(out, dtype=np.float32).copy()
        pk = float(np.max(np.abs(arr))) if len(arr) else 0.0
        if pk > 1e-6:
            arr /= pk
        self._pcm[path] = arr
        return arr

    def _render_mit_stem(self, nazwa, prog, pitch, dur, vel=100, ch=0):
        """Renderuje pojedynczy prawdziwy efekt środowiskowy z FluidR3_GM.sf2 (MIT) raz do cache."""
        wav_p = CACHE_DIR / f"mit_{nazwa}.wav"
        mid_p = CACHE_DIR / f"mit_{nazwa}.mid"
        if not wav_p.exists():
            # Prosty plik MIDI (1 nuta na wybranym programie GM)
            def vlq(v):
                o = [v & 0x7F]
                v >>= 7
                while v:
                    o.append((v & 0x7F) | 0x80)
                    v >>= 7
                return bytes(reversed(o))
            ev = [(0, b"\xFF\x51\x03" + (500000).to_bytes(3, "big"))]
            if ch != 9:
                ev.append((0, bytes([0xC0 | ch, prog])))
            ev.append((0, bytes([0xB0 | ch, 7, 120])))
            ev.append((0, bytes([0x90 | ch, pitch, vel])))
            ev.append((int(dur * 960), bytes([0x80 | ch, pitch, 0])))
            trk = bytearray()
            prev = 0
            for tk, data in ev:
                trk += vlq(tk - prev) + data
                prev = tk
            trk += b"\x00\xFF\x2F\x00"
            hdr = b"MThd" + struct.pack(">LHHH", 6, 0, 1, 480)
            mid_p.write_bytes(hdr + b"MTrk" + struct.pack(">L", len(trk)) + bytes(trk))
            fs = shutil.which("fluidsynth") or "/opt/homebrew/bin/fluidsynth"
            subprocess.run([fs, "-ni", "-g", "0.9", "-R", "1", "-r", str(SR), "-F", str(wav_p),
                            str(self.sf2), str(mid_p)], capture_output=True, check=True)
            mid_p.unlink(missing_ok=True)
        with wave.open(str(wav_p), "rb") as wf:
            c = wf.getnchannels()
            raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        sig = raw.reshape(-1, c).mean(axis=1) if c > 1 else raw
        pk = float(np.max(np.abs(sig))) if len(sig) else 0.0
        if pk > 1e-6:
            sig /= pk
        self._mit[nazwa] = sig

    def _przygotuj_mit(self):
        stemy = [
            ("ocean", 122, 60, 7.0, 105, 0),         # GM 122 Seashore (fale Pacyfiku)
            ("ptaki_a", 123, 64, 3.2, 95, 0),        # GM 123 Bird Tweet (poranek w Uji)
            ("ptaki_b", 123, 69, 2.8, 88, 0),
            ("telefon", 124, 60, 2.0, 105, 0),       # GM 124 Telephone Ring
            ("tlum", 126, 60, 5.5, 95, 0),           # GM 126 Applause / gwar sali
            ("dzwoneczki", 0, 83, 1.2, 95, 9),       # GM Drum 83 Jingle Bell (Grudzień 1966)
            ("dzwon_kasy", 14, 84, 1.5, 105, 0),     # GM 14 Tubular Bell (licznik 1M / 100M)
            ("kociol", 47, 45, 1.4, 115, 0),         # GM 47 Timpani (uderzenia zwiastuna / puenty)
            ("puzon_a", 57, 58, 0.35, 92, 0),        # GM 57 Trombone (delikatny akcent gagów)
            ("puzon_b", 57, 55, 0.55, 92, 0),
            ("snieg_wiatr", 122, 48, 6.0, 75, 0),    # niżej strojony szum powietrza/wiatru
        ]
        with ThreadPoolExecutor(max_workers=4) as ex:
            list(ex.map(lambda s: self._render_mit_stem(*s), stemy))

    def mit(self, nazwa, pitch=1.0, dur=None):
        sig = self._mit[nazwa]
        if abs(pitch - 1.0) > 1e-3:
            idx = np.arange(0, len(sig) - 1, pitch, dtype=np.float32)
            sig = np.interp(idx, np.arange(len(sig)), sig).astype(np.float32)
        if dur is not None:
            n = min(len(sig), int(dur * SR))
            sig = sig[:n].copy()
            fo = min(int(0.08 * SR), n // 4)
            if fo > 0:
                sig[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)
        return sig

    def wez(self, grupa, seed=0, pitch=1.0, dur=None, lp=None, hp=None):
        """Pobiera deterministyczny wariant próbki CC0 z lekką zmianą wysokości (żeby kopie nie brzmiały identycznie)."""
        pliki = self.grupy.get(grupa)
        if not pliki:
            # Szukaj po prefiksie częściowym
            for k, v in self.grupy.items():
                if k.startswith(grupa):
                    pliki = v
                    break
        if not pliki:
            raise KeyError(f"Brak grupy CC0: {grupa}")
        rng = random.Random(seed)
        p = pliki[rng.randrange(len(pliki))]
        sig = self._dekoduj(p)
        jitter = pitch * rng.uniform(0.96, 1.04)
        if abs(jitter - 1.0) > 1e-3 and len(sig) > 8:
            idx = np.arange(0, len(sig) - 1, jitter, dtype=np.float32)
            sig = np.interp(idx, np.arange(len(sig)), sig).astype(np.float32)
        else:
            sig = sig.copy()
        if lp or hp:
            sig = _filtr_pasmowy(sig, lo=hp or 20.0, hi=lp or 20000.0)
        if dur is not None and len(sig) > int(dur * SR):
            n = int(dur * SR)
            sig = sig[:n]
            fo = min(int(0.04 * SR), n // 4)
            if fo > 0:
                sig[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)
        return sig


def _filtr_pasmowy(x, lo=20.0, hi=20000.0):
    n = len(x)
    if n < 16:
        return x
    f = np.fft.rfftfreq(n, 1.0 / SR)
    X = np.fft.rfft(x)
    m = np.ones_like(f, dtype=np.float32)
    if lo > 25.0:
        m *= np.clip((f - lo * 0.7) / (lo * 0.35 + 1.0), 0.0, 1.0)
    if hi < 19000.0:
        m *= np.clip((hi * 1.3 - f) / (hi * 0.35 + 1.0), 0.0, 1.0)
    return np.fft.irfft(X * m, n).astype(np.float32)


# =====================================================================================================================
# AKUSTYKA 26 MIEJSC (WCZESNE ODBICIA I OGOŃ POMIESZCZENIA) + WARSTWY REKWIZYTU-BOHATERA (ULTRA HAND)
# =====================================================================================================================

# (czas odbicia ms, poziom odbicia, tłumienie góry Hz) — odróżnia blaszany magazyn od ciepłego warsztatu i pleneru
AKUSTYKA_MIEJSC = {
    "zapowiedz":     (45, 0.20, 4000),
    "magazyn":       (95, 0.32, 3200),   # zimna, głęboka hala z blachy i betonu
    "ulica_usa":     (22, 0.10, 2600),   # plener nocny (lekki pogłos od cegły)
    "pracownia81":   (32, 0.14, 5200),   # jasny pokój z deskami
    "korytarz":      (72, 0.28, 2800),   # długi korytarz z boazerią i dywanem
    "hala_kart":     (82, 0.28, 3600),   # wysoka hala fabryczna
    "gabinet":       (38, 0.18, 4200),   # drewniany gabinet prezesa
    "ksiega_z_gory": (24, 0.12, 4600),   # bliski detal nad blatem
    "usa56":         (16, 0.06, 6000),   # otwarty plener w słońcu
    "postoj":        (18, 0.08, 4500),   # ulica w Kioto
    "sklep_toys":    (20, 0.09, 4200),   # ulica przed witryną
    "podjazd":       (16, 0.06, 5500),   # plener na żwirze
    "limuzyna":      (14, 0.08, 2200),   # ciasne wytłumione wnętrze auta
    "ryz":           (58, 0.24, 6500),   # białe kafle (jasne, krótkie echo)
    "warsztat":      (22, 0.12, 4400),   # ciasny drewniany kąt narzędziowy
    "konstruktor":   (24, 0.12, 4800),   # pracownia elektroniczna
    "koldra":        (12, 0.06, 2600),   # cichy pokój nocą, miękkie tkaniny
    "strzelnica":    (78, 0.28, 3800),   # długa sala kręgielni
    "stacja":        (18, 0.07, 3600),   # pusta stacja o świcie
    "pociag":        (26, 0.14, 3000),   # metalowo-szklany przedział
    "spotkanie":     (42, 0.18, 3800),   # sala konferencyjna
    "statek":        (24, 0.08, 3400),   # otwarty pokład na oceanie
    "salon":         (48, 0.20, 4200),   # salon gier z dywanem
    "targi":         (88, 0.26, 3400),   # duża hala wystawowa
    "droga":         (18, 0.05, 2200),   # pusta droga we mgle (bardzo cicho)
    "muzeum_fasada": (22, 0.08, 5200),   # jasny dziedziniec porankiem
    "muzeum":        (64, 0.24, 5400),   # jasna, wysoka sala muzeum
}


def dodaj_akustyke(sig, dekoracja):
    """Dokłada dwa naturalne wczesne odbicia charakterystyczne dla danego miejsca (bez zamulania mowy)."""
    ms, lvl, hi = AKUSTYKA_MIEJSC.get(dekoracja, (30, 0.12, 4200))
    if lvl < 0.07 or len(sig) < 64:
        return sig
    d1 = int(ms * 0.001 * SR)
    d2 = int(ms * 1.73 * 0.001 * SR)
    out = np.zeros(len(sig) + d2 + 16, dtype=np.float32)
    out[:len(sig)] = sig
    tail = _filtr_pasmowy(sig, lo=160.0, hi=hi)
    out[d1:d1 + len(tail)] += tail * lvl
    out[d2:d2 + len(tail)] += tail * (lvl * 0.45)
    return out


def dodaj(buf, sig, t_sec, pan=0.0, gain=1.0, deko=None):
    if deko:
        sig = dodaj_akustyke(sig, deko)
    i0 = int(round(t_sec * SR))
    n = len(sig)
    if i0 >= len(buf) or i0 + n <= 0:
        return
    s0 = max(0, -i0)
    b0 = max(0, i0)
    ln = min(n - s0, len(buf) - b0)
    if ln <= 0:
        return
    ang = (max(-1.0, min(1.0, pan)) + 1.0) * (math.pi / 4.0)
    seg = sig[s0:s0 + ln]
    buf[b0:b0 + ln, 0] += seg * (math.cos(ang) * gain)
    buf[b0:b0 + ln, 1] += seg * (math.sin(ang) * gain)


def ramie_ultra_hand(bib: Biblioteka, buf, t_start, deko, tryb="rozklad", pan=0.0, gain=0.42, seed=1):
    """Znak rozpoznawczy filmu: wielowarstwowy mechanizm składanego ramienia Ultra Hand z prawdziwych próbek CC0.
    Łączy klikające przeguby nożycowe (`switch`/`toggle`), lekkie drewniane listewki (`impact_wood_light`)
    i sprężysty zatrzask szczęk (`metal_latch` + `impact_wood_medium`)."""
    if tryb == "rozklad":
        # Przyspieszający wachlarz 6 kliknięć drewniano-nożycowych (0.00 .. 0.36 s)
        czasy = (0.00, 0.06, 0.11, 0.16, 0.22, 0.29)
        for i, dt in enumerate(czasy):
            p = 0.88 + 0.06 * i
            dodaj(buf, bib.wez("switch", seed + i * 7, pitch=p, lp=5200), t_start + dt, pan=pan - 0.15 + 0.06 * i, gain=gain * 0.55, deko=deko)
            dodaj(buf, bib.wez("impact_wood_light", seed + i * 13, pitch=p * 1.12, dur=0.14), t_start + dt + 0.01, pan=pan - 0.15 + 0.06 * i, gain=gain * 0.65, deko=deko)
    elif tryb == "chwyt":
        # Zaciśnięcie szczęk na piłce / kanapce / krawacie
        dodaj(buf, bib.wez("metal_latch", seed + 3, pitch=1.18, lp=4800), t_start, pan=pan, gain=gain * 0.72, deko=deko)
        dodaj(buf, bib.wez("impact_wood_medium", seed + 5, pitch=1.12, dur=0.18), t_start + 0.015, pan=pan, gain=gain * 0.85, deko=deko)
        dodaj(buf, bib.wez("impact_soft_medium", seed + 9, pitch=1.05, dur=0.15), t_start + 0.025, pan=pan, gain=gain * 0.45, deko=deko)
    elif tryb == "sklad":
        # Złożenie harmonijki z powrotem (opadająca wysokość klików)
        czasy = (0.00, 0.055, 0.11, 0.17, 0.24)
        for i, dt in enumerate(czasy):
            p = 1.18 - 0.06 * i
            dodaj(buf, bib.wez("toggle", seed + i * 11, pitch=p, lp=4600), t_start + dt, pan=pan, gain=gain * 0.50, deko=deko)
            dodaj(buf, bib.wez("impact_wood_light", seed + i * 17, pitch=p, dur=0.12), t_start + dt, pan=pan, gain=gain * 0.55, deko=deko)
    elif tryb == "puk":
        # Puknięcie ramieniem w puste wgłębienie regału
        dodaj(buf, bib.wez("impact_plank_medium", seed + 2, pitch=1.15, dur=0.16), t_start, pan=pan, gain=gain * 0.75, deko=deko)
        dodaj(buf, bib.wez("click", seed + 4, pitch=0.95), t_start + 0.18, pan=pan, gain=gain * 0.45, deko=deko)
        dodaj(buf, bib.wez("impact_plank_medium", seed + 6, pitch=1.22, dur=0.16), t_start + 0.22, pan=pan, gain=gain * 0.70, deko=deko)


def kroki(bib: Biblioteka, buf, t0, ile, odstep, material, deko, pan0=0.0, pan1=0.0, gain=0.22, seed=1):
    grupa = {
        "dywan": "footstep_carpet",
        "beton": "footstep_concrete",
        "snieg": "footstep_snow",
        "drewno": "footstep_wood",
        "trawa": "footstep_grass",
    }.get(material, "footstep_wood")
    for i in range(ile):
        f = i / max(1, ile - 1)
        dodaj(buf, bib.wez(grupa, seed + i * 19, dur=0.22), t0 + i * odstep, pan=pan0 + (pan1 - pan0) * f, gain=gain, deko=deko)


def stempel(bib: Biblioteka, buf, t0, deko, pan=0.0, gain=0.52, seed=1):
    dodaj(buf, bib.wez("impact_punch_heavy", seed + 1, pitch=0.92, dur=0.25), t0, pan=pan, gain=gain * 0.85, deko=deko)
    dodaj(buf, bib.wez("impact_wood_heavy", seed + 2, pitch=1.08, dur=0.22), t0 + 0.01, pan=pan, gain=gain * 0.70, deko=deko)
    dodaj(buf, bib.wez("book_place", seed + 3, dur=0.20), t0 + 0.015, pan=pan, gain=gain * 0.45, deko=deko)


def kartki(bib: Biblioteka, buf, t0, ile, odstep, deko, pan=0.0, gain=0.28, seed=1):
    for i in range(ile):
        g = "book_flip" if i % 2 == 0 else "cloth"
        dodaj(buf, bib.wez(g, seed + i * 23, dur=0.26, hp=450), t0 + i * odstep, pan=pan + (i % 3 - 1) * 0.12, gain=gain, deko=deko)


def tlo_miejsca(bib: Biblioteka, buf, deko, a, b, seed=1, cisza=False, jcut=True):
    """Subtelne tło 26 miejsc z próbek CC0/MIT (wchodzi z wyprzedzeniem J-cut −0,30 s — Podręcznik, zasada 11)."""
    if deko == "zapowiedz" or cisza:
        return
    t0 = max(0.0, a - (0.30 if jcut else 0.0))
    dl = max(0.2, b - t0 + 0.12)
    # Delikatna poduszka powietrza z przefiltrowanej próbki MIT `snieg_wiatr` (nigdy cyfrowej ciszy, nigdy ostrego szumu)
    base = bib.mit("snieg_wiatr", pitch=0.85 if deko in ("magazyn", "korytarz", "droga") else 1.0)
    n = int(dl * SR)
    reps = (n // len(base)) + 2
    bed = np.tile(base, reps)[:n].copy()
    if deko in ("magazyn", "korytarz", "gabinet", "spotkanie", "warsztat", "konstruktor", "koldra", "ksiega_z_gory"):
        bed = _filtr_pasmowy(bed, lo=65, hi=520)
        lvl = 0.028 if deko != "koldra" else 0.018
    elif deko == "droga":
        bed = _filtr_pasmowy(bed, lo=120, hi=900)
        lvl = 0.040
    elif deko in ("ulica_usa", "postoj", "stacja", "sklep_toys", "usa56"):
        bed = _filtr_pasmowy(bed, lo=90, hi=1400)
        lvl = 0.038
    elif deko == "statek":
        oc = bib.mit("ocean")
        bed = np.tile(oc, (n // len(oc)) + 2)[:n].copy()
        bed = _filtr_pasmowy(bed, lo=70, hi=1800)
        lvl = 0.075
    elif deko in ("muzeum_fasada", "podjazd"):
        bed = _filtr_pasmowy(bed, lo=110, hi=1600)
        lvl = 0.032
        dodaj(buf, bib.mit("ptaki_a", dur=min(2.6, dl * 0.7)), t0 + 0.35, pan=-0.35, gain=0.065)
        if dl > 2.5:
            dodaj(buf, bib.mit("ptaki_b", dur=min(2.0, dl * 0.5)), t0 + 1.8, pan=0.40, gain=0.055)
    elif deko in ("muzeum", "targi", "salon"):
        tl = _filtr_pasmowy(bib.mit("tlum"), lo=140, hi=1600)
        bed = np.tile(tl, (n // len(tl)) + 2)[:n].copy()
        lvl = 0.042 if deko == "muzeum" else 0.032
    else:
        bed = _filtr_pasmowy(bed, lo=80, hi=950)
        lvl = 0.030

    # Miękkie wejście/wyjście tła (0,25 s)
    fi = min(int(0.25 * SR), n // 4)
    fo = min(int(0.22 * SR), n // 4)
    if fi > 0:
        bed[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)
    if fo > 0:
        bed[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)
    dodaj(buf, bed, t0, pan=0.0, gain=lvl)

    # Charakterystyczne rytmy tła konkretnych lokacji (wszystko z próbek CC0!)
    if deko == "hala_kart":
        # Miarowy stukot maszyn do kart co 0.55 s
        tt = a + 0.15
        j = 0
        while tt < b - 0.2:
            dodaj(buf, bib.wez("switch", seed + j * 5, pitch=0.82, lp=2200), tt, pan=-0.35 if j % 2 else 0.35, gain=0.08, deko=deko)
            if j % 2 == 0:
                dodaj(buf, bib.wez("cloth", seed + j * 7, dur=0.14, hp=600, lp=3600), tt + 0.12, pan=0.25, gain=0.06)
            tt += 0.55
            j += 1
    elif deko == "pociag":
        # Rytm stukotu kół pociągu (ta-dam ... ta-dam)
        tt = a + 0.1
        j = 0
        while tt < b - 0.25:
            dodaj(buf, bib.wez("impact_metal_light", seed + j * 3, pitch=0.65, lp=950, dur=0.14), tt, pan=-0.25, gain=0.11)
            dodaj(buf, bib.wez("impact_metal_light", seed + j * 3 + 1, pitch=0.70, lp=950, dur=0.14), tt + 0.19, pan=0.25, gain=0.09)
            tt += 0.88
            j += 1
    elif deko == "limuzyna":
        # Miękki rytm kół po asfalcie w kabinie
        tt = a + 0.15
        j = 0
        while tt < b - 0.2:
            dodaj(buf, bib.wez("impact_soft_medium", seed + j * 9, pitch=0.55, lp=420, dur=0.18), tt, pan=0.0, gain=0.09)
            tt += 0.62
            j += 1
    elif deko == "salon":
        # Delikatne dalekie dźwięki salonu gier w tle
        tt = a + 0.4
        j = 0
        while tt < b - 0.4:
            dodaj(buf, bib.wez("pep_sound", seed + j * 11, pitch=1.1, lp=2800, dur=0.18), tt, pan=-0.5 if j % 2 else 0.5, gain=0.07, deko=deko)
            tt += 1.35
            j += 1


# =====================================================================================================================
# CHOREOGRAFIA EFEKTÓW DLA WSZYSTKICH 85 UJĘĆ (TRAFIAJĄCA W SŁOWA I KOD ANIMACJI)
# =====================================================================================================================

def generuj():
    paczka = znajdz_paczke()
    bib = Biblioteka(paczka)
    uj = dane.ujecia()
    dur = float(render.DUR)
    total_n = int(round(dur * SR))
    buf = np.zeros((total_n, 2), dtype=np.float32)

    ile_zdarzen = 0
    for idx, (akt, nr, k, kadr, ruch, sec, opis, snd) in enumerate(uj):
        a, b = render.SCENES[idx][:2]
        deko = miejsca.dekoracja(k)
        s0 = idx * 101 + 17
        powaga = k in dane.POWAGA

        # 1. Tło miejsca (z J-cut −0,30 s, poza zapowiedzią i ciszą w d_pytanie)
        tlo_miejsca(bib, buf, deko, a, b, seed=s0, cisza=(k == "d_pytanie"), jcut=(idx > 4))

        # 2. Cichy szelest zmiany dekoracji na cięciu między różnymi miejscami (oprócz POWAGA i zapowiedzi)
        if idx > 4 and not powaga and miejsca.dekoracja(uj[idx - 1][2]) != deko:
            dodaj(buf, bib.wez("cloth", s0, dur=0.20, hp=500, lp=3200), a, pan=0.0, gain=0.10)

        # 3. Dokładne zdarzenia ujęcia (zsynchronizowane z `sl()` i `dane.chwile()`)
        def E(grupa, dt, pan=0.0, gain=0.35, pitch=1.0, dur_=None, lp=None, hp=None, offset_seed=0):
            nonlocal ile_zdarzen
            ile_zdarzen += 1
            dodaj(buf, bib.wez(grupa, s0 + offset_seed + ile_zdarzen, pitch=pitch, dur=dur_, lp=lp, hp=hp),
                  a + dt, pan=pan, gain=gain, deko=deko)

        # --- ZAPOWIEDŹ (4 skróty z uderzeniami) ---
        if k == "zap_3":
            E("switch", 0.35, -0.3, 0.35, 0.75)
            E("switch", 0.72, 0.2, 0.32, 0.68)
            dodaj(buf, bib.mit("kociol", dur=0.7), a + 1.10, gain=0.45)
            E("impact_metal_heavy", 1.10, 0.0, 0.42, 0.75)
        elif k == "zap_1":
            E("metal_pot", 0.12, 0.0, 0.40, 1.10)
            E("impact_tin_medium", 0.50, 0.0, 0.48, 1.20)
            dodaj(buf, bib.mit("kociol", dur=0.5), a + 0.50, gain=0.42)
        elif k == "zap_2":
            ramie_ultra_hand(bib, buf, a + 0.15, "warsztat", "rozklad", pan=-0.2, gain=0.48, seed=s0)
            ramie_ultra_hand(bib, buf, a + 0.90, "warsztat", "chwyt", pan=0.25, gain=0.52, seed=s0 + 3)
            dodaj(buf, bib.mit("kociol", dur=0.5), a + 0.90, gain=0.40)
        elif k == "zap_5":
            E("cloth", 0.15, 0.0, 0.22)
            E("metal_latch", 0.80, 0.1, 0.44, 0.82)
            dodaj(buf, bib.mit("kociol", dur=0.8), a + 0.80, gain=0.48)

        # --- PROLOG: MARTWY MAGAZYN, 1981 ---
        elif k == "b_magazyn":
            E("scroll", 0.05, 0.0, 0.22)  # zawieszka AMERICA, 1981
            E("metal_latch", 0.45, -0.2, 0.45, 0.80)  # dźwignia światła w dół
            t1 = sl(k, "nearly")
            for j in range(5):
                E("switch", t1 + j * 0.14, -0.4 + 0.2 * j, 0.26, 0.9 + 0.05 * j)
            E("metal_latch", sl(k, "brand"), -0.2, 0.40, 0.85)
            E("glitch", sl(k, "brand") + 0.18, 0.1, 0.22, 0.8, dur_=0.25)
            t_d = sl(k, "dead")
            for j in range(4):
                E("toggle", t_d + j * 0.11, 0.4 - 0.2 * j, 0.30, 0.85 - 0.06 * j)
            E("impact_metal_heavy", t_d + 0.45, 0.0, 0.34, 0.72, lp=1800)
        elif k == "b_rodzina":
            E("impact_wood_heavy", 0.15, -0.3, 0.32, 0.85)  # dopycha automat na chodnik
            kroki(bib, buf, a + sl(k, "them") - 0.2, 3, 0.24, "beton", deko, -0.5, 0.0, 0.24, s0)
            E("impact_wood_heavy", sl(k, "them") + 0.35, 0.2, 0.36, 0.80)
            E("impact_plank_medium", sl(k, "sink"), 0.0, 0.42, 0.75)  # płyta chodnika się ugina
            E("creak", sl(k, "American"), 0.0, 0.42, 1.05)  # szyld przekrzywia się na gwoździu
            E("impact_metal_light", sl(k, "American") + 0.35, 0.0, 0.28, 1.1)
        elif k == "usa_telefon":
            dodaj(buf, bib.mit("telefon", dur=0.75), a + 0.05, pan=0.25, gain=0.22, deko=deko)
            E("cloth", sl(k, "son"), -0.1, 0.20)  # pierwszy ukłon
            E("cloth", sl(k, "begs"), -0.1, 0.24)  # drugi ukłon
            E("impact_wood_light", sl(k, "new"), 0.1, 0.28, 0.9)  # znika pod dolną krawędzią
        elif k == "art_malarz":
            E("drop", 0.10, -0.4, 0.28, 1.35)  # słuchawka wlatuje na kablu
            E("impact_wood_medium", sl(k, "staff"), 0.1, 0.40, 1.05)  # spada na deskę
            E("click", sl(k, "staff") + 0.18, 0.1, 0.28, 1.15)  # łapie pędzlem w zębach
            kartki(bib, buf, a + sl(k, "whose"), 4, 0.14, deko, 0.35, 0.24, s0)
            E("impact_soft_heavy", sl(k, "turned"), 0.35, 0.38, 0.9)  # kosz pęka
            kartki(bib, buf, a + sl(k, "turned") + 0.08, 6, 0.09, deko, 0.3, 0.26, s0 + 5)
        elif k == "d_niesie":
            E("scroll", 0.05, 0.0, 0.18)  # zawieszka KYOTO, 1981
            kroki(bib, buf, a + 0.15, 7, 0.52, "dywan", deko, -0.1, 0.1, 0.24, s0)
            kartki(bib, buf, a + sl(k, "sketches"), 2, 0.15, deko, 0.0, 0.26, s0)
            t_oil = sl(k, "look")
            for j in range(4):
                E("drop", t_oil + j * 0.28, 0.1, 0.24, 1.15 + 0.05 * (j % 2))  # krople oliwy z oliwiarki
        elif k == "d_pytanie":
            kroki(bib, buf, a + 0.1, 2, 0.45, "dywan", deko, 0.0, 0.0, 0.18, s0)
            E("creak", sl(k, "fate"), 0.0, 0.22, 0.75, dur_=0.5)
            E("impact_soft_heavy", sl(k, "repairman's") + 0.55, 0.0, 0.30, 0.72)  # tytuł zjeżdża na nitkach

        # --- AKT 1: FABRYKA KART, 1965 & PLANY PREZESA ---
        elif k == "d_start":
            E("drop", 0.25, -0.3, 0.26, 1.1)  # oliwiarka nad dźwignią
            E("metal_click", 0.55, -0.3, 0.28)
            kartki(bib, buf, a + sl(k, "playing"), 5, 0.16, deko, 0.2, 0.26, s0)
            kroki(bib, buf, a + sl(k, "machines") - 0.15, 4, 0.18, "beton", deko, -0.3, 0.3, 0.24, s0)
            E("impact_wood_light", sl(k, "running"), 0.3, 0.34, 1.15)  # przykłada linijkę
        elif k == "d_klej":
            E("impact_tin_medium", 0.20, 0.0, 0.24, 0.78)  # kadź z klejem
            E("book_flip", sl(k, "unglued"), 0.0, 0.34, 0.9)  # karta się rozłazi
            E("scratch", sl(k, "drew"), 0.2, 0.30, 1.15)  # rysuje ołówkiem łopatkę
            E("impact_metal_medium", sl(k, "better"), 0.0, 0.34, 1.0)  # wkłada nową łopatkę
            E("cloth", sl(k, "better") + 0.75, 0.0, 0.32, 0.85)  # szarpie sklejona kartę
        elif k == "gang_bankrut":
            E("book_open", 0.15, 0.0, 0.38)
            kartki(bib, buf, a + sl(k, "unglued"), 4, 0.14, deko, 0.0, 0.30, s0)
            E("impact_glass_light", sl(k, "going"), 0.2, 0.36, 0.95)  # kałamarz się przewraca
            E("drop", sl(k, "going") + 0.25, 0.0, 0.30, 0.72)
        elif k == "d_mala":
            kroki(bib, buf, a + 0.15, 5, 0.36, "trawa", deko, -0.4, 0.1, 0.24, s0)
            E("click", sl(k, "biggest"), 0.0, 0.28, 1.1)  # przykłada lornetkę
            dodaj(buf, bib.mit("puzon_a", dur=0.28), a + sl(k, "small"), pan=0.0, gain=0.14)  # delikatny komiczny akcent
            dodaj(buf, bib.mit("puzon_b", dur=0.45), a + sl(k, "small") + 0.26, pan=0.0, gain=0.14)
        elif k == "plan_taxi":
            for j in range(3):
                E("impact_soft_medium", 0.2 + j * 0.28, -0.4 + 0.3 * j, 0.24, 0.75, lp=700)
            E("scratch", sl(k, "ended"), 0.0, 0.38, 1.35)  # pisk hamulców
            E("door_open", sl(k, "drivers"), -0.2, 0.32)
            E("impact_wood_medium", sl(k, "drivers") + 0.35, 0.2, 0.34)  # siadają na maskach z tabliczkami
        elif k == "plan_ryz":
            for j in range(4):
                E("metal_pot", 0.1 + j * 0.32, 0.0, 0.28, 1.05 + 0.05 * j)  # podskakujący garnek
            E("impact_plate_light", sl(k, "nobody"), 0.2, 0.32)  # odsuwają miski
            E("impact_tin_medium", sl(k, "seconds"), 0.0, 0.46, 1.15)  # pokrywka wystrzela!
            E("impact_soft_heavy", sl(k, "seconds") + 0.38, 0.0, 0.36, 0.85)  # ryż oblepia komisję
        elif k == "plan_upadek":
            # POWAGA: ZERO gagów! Tylko odłożona talia i cichy wyłącznik lampy
            E("book_place", 0.35, 0.0, 0.26, 0.90)
            E("switch", sl(k, "bankruptcy") + 0.35, 0.15, 0.34, 0.85)  # gasi lampę
        elif k == "plan_zasiew":
            E("switch", 0.30, 0.0, 0.24, 1.05)  # bursztynowa lampa piętro niżej
            E("impact_wood_light", sl(k, "time"), 0.0, 0.30, 1.05)
            ramie_ultra_hand(bib, buf, a + sl(k, "time") + 0.25, deko, "rozklad", pan=0.0, gain=0.32, seed=s0)

        # --- AKT 2: RATUNEK PIERWSZY — SKŁADANE RAMIĘ (ULTRA HAND) ---
        elif k == "reka_dyplom":
            kroki(bib, buf, a + sl(k, "hired") - 0.1, 4, 0.24, "beton", deko, -0.5, 0.0, 0.24, s0)
            E("book_open", sl(k, "new"), -0.1, 0.28)
            stempel(bib, buf, a + sl(k, "electrical"), deko, 0.0, 0.46, s0)  # pieczątka na czole!
            E("impact_plate_light", sl(k, "electrical") + 0.75, 0.2, 0.26)  # kubek na dyplomie
        elif k == "reka_warsztat":
            kroki(bib, buf, a + 0.15, 4, 0.30, "drewno", deko, -0.5, 0.0, 0.24, s0)
            E("impact_wood_light", sl(k, "built"), 0.0, 0.34, 1.1)
            ramie_ultra_hand(bib, buf, a + sl(k, "toy"), deko, "rozklad", pan=0.0, gain=0.46, seed=s0)
            ramie_ultra_hand(bib, buf, a + sl(k, "toy") + 0.45, deko, "sklad", pan=0.0, gain=0.38, seed=s0 + 2)
        elif k == "reka_chwyt":
            ramie_ultra_hand(bib, buf, a + 0.15, deko, "rozklad", pan=-0.35, gain=0.44, seed=s0)
            ramie_ultra_hand(bib, buf, a + sl(k, "snatched"), deko, "chwyt", pan=0.3, gain=0.48, seed=s0 + 1)
            ramie_ultra_hand(bib, buf, a + sl(k, "across"), deko, "sklad", pan=0.0, gain=0.40, seed=s0 + 2)
            E("impact_wood_light", sl(k, "room") + 0.15, 0.35, 0.28, 1.3)  # kłapnięcie zębami w powietrze
        elif k == "reka_wezwanie":
            ramie_ultra_hand(bib, buf, a + 0.10, deko, "rozklad", pan=-0.2, gain=0.42, seed=s0)
            ramie_ultra_hand(bib, buf, a + 0.45, deko, "chwyt", pan=0.2, gain=0.46, seed=s0 + 1)  # łapie krawat!
            E("cloth", sl(k, "saw"), 0.2, 0.28)
            ramie_ultra_hand(bib, buf, a + sl(k, "office"), deko, "sklad", pan=0.1, gain=0.36, seed=s0 + 2)
        elif k == "reka_drzwi":
            kroki(bib, buf, a + 0.1, 5, 0.40, "dywan", deko, -0.2, 0.0, 0.24, s0)
            E("creak", sl(k, "fully"), 0.0, 0.38, 0.72)  # rosnące drzwi jak szczęka
            E("door_open", sl(k, "chewed"), 0.0, 0.42, 0.75)
        elif k == "reka_rozkaz":
            E("impact_wood_light", 0.35, 0.0, 0.26, 0.95)
            ramie_ultra_hand(bib, buf, a + sl(k, "announced"), deko, "rozklad", pan=0.0, gain=0.46, seed=s0)
            ramie_ultra_hand(bib, buf, a + sl(k, "sell"), deko, "chwyt", pan=0.35, gain=0.48, seed=s0 + 1)  # zdejmuje RICE!
            E("book_flip", sl(k, "sell") + 0.12, 0.35, 0.30)
        elif k == "reka_zaklad":
            E("cloth", 0.25, 0.2, 0.28)  # wrzuca RICE do kosza
            ramie_ultra_hand(bib, buf, a + sl(k, "betting"), deko, "sklad", pan=0.0, gain=0.38, seed=s0)
            E("impact_wood_light", sl(k, "betting") + 0.3, 0.0, 0.32)  # wiesza na pinezce
            dodaj(buf, bib.mit("dzwoneczki", dur=0.9), a + sl(k, "Christmas"), pan=0.3, gain=0.18)
        elif k == "reka_nazwa":
            ramie_ultra_hand(bib, buf, a + 0.15, deko, "rozklad", pan=-0.25, gain=0.44, seed=s0)
            ramie_ultra_hand(bib, buf, a + sl(k, "balls"), deko, "chwyt", pan=0.1, gain=0.44, seed=s0 + 1)
            E("drop", sl(k, "balls") + 0.35, 0.3, 0.32, 1.1)  # piłka ucieka ze stołu
            ramie_ultra_hand(bib, buf, a + sl(k, "heroic"), deko, "rozklad", pan=0.15, gain=0.46, seed=s0 + 2)
            ramie_ultra_hand(bib, buf, a + sl(k, "Ultra"), deko, "chwyt", pan=0.35, gain=0.50, seed=s0 + 3)
            E("confirmation", sl(k, "Ultra") + 0.22, 0.0, 0.26, 1.0)  # pudełko ULTRA HAND!
        elif k == "reka_milion":
            dodaj(buf, bib.mit("dzwoneczki", dur=0.8), a + 0.1, pan=-0.3, gain=0.16)
            ramie_ultra_hand(bib, buf, a + 0.40, deko, "rozklad", pan=-0.2, gain=0.38, seed=s0)
            ramie_ultra_hand(bib, buf, a + sl(k, "yet"), deko, "rozklad", pan=0.2, gain=0.38, seed=s0 + 4)
            t_m = sl(k, "first")
            for j in range(8):
                E("tick", t_m + j * 0.09, 0.0, 0.22, 0.95 + 0.04 * j)  # pędzący licznik
            dodaj(buf, bib.mit("dzwon_kasy", dur=1.1), a + sl(k, "seller"), pan=0.0, gain=0.26)  # 1,000,000!
            E("impact_soft_heavy", sl(k, "seller") + 0.25, 0.25, 0.36, 0.78)  # śnieg spada sprzedawcy na głowę
        elif k == "reka_dzieci":
            ramie_ultra_hand(bib, buf, a + 0.25, deko, "rozklad", pan=-0.3, gain=0.36, seed=s0)
            E("impact_glass_light", 0.75, 0.2, 0.26, 1.15)  # zdejmuje okulary
            E("book_flip", sl(k, "playing"), 0.2, 0.30)  # zabiera gazetę
            E("impact_soft_medium", sl(k, "arming"), 0.2, 0.30)  # zabiera kapcia
            ramie_ultra_hand(bib, buf, a + sl(k, "children"), deko, "rozklad", pan=-0.25, gain=0.38, seed=s0 + 5)
        elif k == "reka_awans":
            E("cloth", 0.25, 0.0, 0.30)  # zdejmuje kombinezon
            E("impact_metal_light", sl(k, "machines"), -0.2, 0.28)
            kroki(bib, buf, a + sl(k, "new"), 3, 0.25, "beton", deko, 0.0, 0.5, 0.24, s0)
            ramie_ultra_hand(bib, buf, a + sl(k, "inventing"), deko, "rozklad", pan=0.35, gain=0.40, seed=s0)
            E("impact_tin_medium", sl(k, "inventing") + 0.35, 0.2, 0.30, 1.15)  # zabiera oliwiarkę na pamiątkę
        elif k == "reka_milosc":
            E("tick", 0.35, 0.0, 0.22, 1.2)
            for j in range(3):
                E("cloth", sl(k, "measured") + j * 0.22, -0.1, 0.24, 1.25, hp=800)  # dmucha 3x w druty
            E("impact_bell_heavy", sl(k, "their"), 0.0, 0.34, 1.25, dur_=0.6)  # wskazówka wali w koniec skali!
        elif k == "d_regal":
            E("impact_wood_medium", 0.35, -0.2, 0.32)  # stawia ramię na regale
            E("switch", sl(k, "one"), -0.2, 0.30, 1.15)  # zapala się 1. lampka
            ramie_ultra_hand(bib, buf, a + sl(k, "third"), deko, "puk", pan=0.25, gain=0.40, seed=s0)
        elif k == "reka_koniec":
            E("scroll", 0.15, 0.0, 0.36, 0.85)  # wielka tablica NEW PLAN
            E("metal_click", sl(k, "he"), 0.1, 0.30, 1.2)  # pinezki jak naboje
            stempel(bib, buf, a + sl(k, "plan"), deko, 0.0, 0.44, s0)  # wbija pierwszą pinezkę

        # --- AKT 3: DŁUG I CHORY SZOFER ---
        elif k == "dlug_laser":
            E("impact_wood_heavy", 0.20, -0.4, 0.34, 0.72)  # kula na torze
            E("impact_plank_medium", sl(k, "bowling"), 0.2, 0.36, 0.85)  # kręgle zjeżdżają pod podłogę
            t_r = sl(k, "ranges")
            for j in range(3):
                E("laser", t_r + j * 0.28, -0.3 + 0.3 * j, 0.34, 1.05 + 0.06 * j)
                E("impact_plate_medium", t_r + j * 0.28 + 0.07, -0.2 + 0.25 * j, 0.34, 1.1)  # rzutki pękają!
        elif k == "dlug_kredyt":
            E("impact_metal_light", 0.20, 0.0, 0.30)  # podaje strzelbę
            kartki(bib, buf, a + sl(k, "orders"), 5, 0.12, deko, 0.0, 0.26, s0)
            t_b = sl(k, "borrowed")
            for j in range(4):
                stempel(bib, buf, a + t_b + j * 0.28, deko, 0.2, 0.40, s0 + j * 5)  # LOAN, LOAN, LOAN!
        elif k == "dlug_ropa":
            E("impact_metal_light", 0.25, -0.2, 0.28)  # wiesza NO GAS
            E("drop", sl(k, "hit"), -0.2, 0.38, 0.90)  # jedna kropla z węża
            kartki(bib, buf, a + sl(k, "orders"), 6, 0.16, deko, 0.1, 0.28, s0)  # telegramy CANCELLED
        elif k == "dlug_suma":
            E("impact_punch_heavy", 0.18, 0.0, 0.56, 0.75)  # księga długów spada na blat!
            E("book_open", sl(k, "five"), 0.0, 0.40)
            E("chop", sl(k, "one"), 0.0, 0.52, 0.78)  # blat pęka!
            E("impact_wood_heavy", sl(k, "one") + 0.05, 0.0, 0.48, 0.70)
        elif k == "dlug_lata":
            kroki(bib, buf, a + 0.1, 4, 0.55, "drewno", deko, -0.3, 0.2, 0.24, s0)
            kartki(bib, buf, a + sl(k, "six"), 6, 0.22, deko, -0.2, 0.24, s0)  # kartki 1974–1980
            ramie_ultra_hand(bib, buf, a + sl(k, "or"), deko, "puk", pan=0.35, gain=0.36, seed=s0)
        elif k == "auto_grypa":
            E("impact_soft_heavy", sl(k, "the"), -0.1, 0.42, 1.35, hp=350)  # głośne kichnięcie szofera!
            E("impact_metal_light", sl(k, "the") + 0.22, 0.1, 0.32, 1.1)  # czapka na masce
            E("impact_soft_medium", sl(k, "chauffeur"), -0.1, 0.30, 0.85)  # osuwa się na zderzak
            E("tick", sl(k, "called"), 0.2, 0.26, 1.3)  # patrzy na zegarek
        elif k == "auto_yokoi":
            E("cloth", 0.15, -0.2, 0.28)  # czapka spada na oczy
            E("metal_latch", sl(k, "drive"), -0.2, 0.34, 0.9)  # rusza limuzyną
            E("impact_soft_heavy", sl(k, "the"), 0.25, 0.34, 0.8)  # Yamauchi wciska się w fotel
        elif k == "auto_pasazer":
            E("metal_latch", sl(k, "walk"), 0.25, 0.42, 1.05)  # zamek klamki klika
            E("metal_click", sl(k, "walk") + 0.22, 0.25, 0.36, 1.1)
            E("click", sl(k, "started") + 0.3, 0.25, 0.22, 0.85)  # puszcza klamkę
        elif k == "auto_pociag":
            E("book_flip", sl(k, "businessman"), 0.1, 0.28)  # opuszcza gazetę
            t_p = sl(k, "playing")
            for j in range(5):
                E("click", t_p + j * 0.14, 0.1, 0.26, 1.15 + 0.05 * (j % 3))  # klawisze kalkulatora
        elif k == "auto_pomysl":
            E("metal_click", 0.25, 0.0, 0.30, 1.1)  # śrubokręt podważa klawisz
            for j in range(4):
                E("impact_plate_light", sl(k, "a") + j * 0.10, -0.2 + 0.15 * j, 0.26, 1.25)  # klawisze odskakują
            E("power_up", sl(k, "his"), 0.0, 0.24, 1.15, dur_=0.45)  # światło z dłoni!
        elif k == "auto_sharp":
            E("scroll", 0.15, -0.2, 0.24)  # winietki na nitkach
            E("impact_wood_light", sl(k, "president"), -0.25, 0.30)
            E("impact_wood_light", sl(k, "head"), 0.25, 0.30)
            E("impact_plate_light", sl(k, "calculator"), 0.0, 0.34, 0.95)  # kalkulator na stole
        elif k == "d_zebranie":
            E("impact_wood_light", 0.20, -0.4, 0.26)  # pudełeczko sunie po blacie
            E("impact_wood_light", sl(k, "sales"), 0.0, 0.26)
            kartki(bib, buf, a + sl(k, "never"), 6, 0.08, deko, 0.0, 0.30, s0)  # las kartek NO!
            E("impact_soft_medium", sl(k, "sell"), 0.35, 0.34, 1.05)  # spada w dłonie Yokoia
        elif k == "d_natychmiast":
            stempel(bib, buf, a + sl(k, "right"), deko, 0.0, 0.54, s0)  # DO IT NOW!
            kroki(bib, buf, a + sl(k, "with"), 5, 0.14, "drewno", deko, 0.1, 0.6, 0.28, s0)  # dział odwraca się na pięcie
        elif k == "auto_gra":
            kartki(bib, buf, a + sl(k, "Game"), 4, 0.20, deko, 0.0, 0.26, s0)  # opadają gazety
            t_g = sl(k, "Game") + 0.3
            for j in range(4):
                E("pep_sound", t_g + j * 0.25, -0.3 + 0.2 * j, 0.20, 1.1 + 0.05 * j, dur_=0.16)  # Game & Watch
            E("metal_click", sl(k, "newspapers"), 0.3, 0.34, 1.25)  # konduktor kasuje bilet
        elif k == "d_miliony":
            E("impact_wood_medium", 0.20, -0.2, 0.32)  # stawia kartonik 100,000
            dodaj(buf, bib.mit("tlum", dur=2.2), a + sl(k, "tens"), pan=0.0, gain=0.14)  # tłum wypełnia ulicę
            dodaj(buf, bib.mit("dzwon_kasy", dur=1.0), a + sl(k, "millions"), pan=0.0, gain=0.22)
        elif k == "d_zaufanie":
            kroki(bib, buf, a + 0.15, 5, 0.42, "dywan", deko, -0.3, 0.0, 0.24, s0)
            E("door_open", sl(k, "door"), 0.0, 0.38, 0.95)  # drzwi uchylają się same!
            E("impact_metal_heavy", sl(k, "dark"), 0.0, 0.28, 0.72, lp=1600)
        elif k == "auto_splata":
            stempel(bib, buf, a + sl(k, "gone"), deko, 0.0, 0.52, s0)  # PAID!
            E("book_flip", sl(k, "about"), -0.2, 0.32)  # księga chudnie
            E("book_close", sl(k, "Yokoi"), 0.2, 0.30)
            E("confirmation", sl(k, "billions"), 0.0, 0.26, 1.05)  # paczki jenów
        elif k == "auto_dwa":
            E("impact_wood_light", 0.25, 0.0, 0.30)  # stawia Game & Watch na regale
            E("switch", sl(k, "two"), 0.0, 0.30, 1.2)  # druga lampka
            E("creak", sl(k, "plan"), 0.2, 0.22, 0.8)

        # --- AKT 4: RATUNEK TRZECI — MAGAZYN & DONKEY KONG ---
        elif k == "auto_morze":
            E("creak", 0.35, -0.2, 0.34, 0.85)  # statek na fali
            E("impact_wood_heavy", sl(k, "that"), 0.1, 0.40, 0.92)  # odskakuje deska skrzyni
            E("creak", sl(k, "already"), 0.2, 0.34, 0.80)
        elif k == "usa_test":
            E("pep_sound", sl(k, "Radar"), -0.2, 0.22, 1.0, dur_=0.2)
            t_h = sl(k, "hit")
            for j in range(5):
                E("handle_coins", t_h + j * 0.18, 0.1, 0.34, 1.05 + 0.04 * j, dur_=0.25)  # moneta za monetą!
            E("confirmation", sl(k, "Seattle"), 0.25, 0.24, 1.1)
        elif k == "usa_zaklad":
            E("scratch", 0.20, 0.0, 0.26)  # podpisuje ORDER
            E("handle_coins", sl(k, "bet"), 0.0, 0.40, 0.90)  # przesuwa skarbonkę
            t_3 = sl(k, "three")
            for j in range(4):
                E("tick", t_3 + j * 0.14, 0.1, 0.26, 1.0 + 0.08 * j)  # 3,000 dopisuje się samo
        elif k == "usa_rejs":
            kartki(bib, buf, a + sl(k, "four"), 4, 0.22, deko, 0.0, 0.28, s0)  # kartki MONTH 1, 2, 3, 4
            E("impact_plate_light", sl(k, "by"), 0.2, 0.28, 1.35)  # pękają jajka
            E("phaser_down", sl(k, "players"), 0.0, 0.22, 0.9, dur_=0.45)  # neon ARCADE gaśnie
        elif k == "d_magazyn":
            E("switch", 0.25, -0.2, 0.30, 1.05)  # latarka
            E("toggle", sl(k, "buyers"), 0.0, 0.34, 0.85)  # latarka mruga i gaśnie
        elif k == "d_wybor":
            E("cloth", 0.20, 0.0, 0.22)
            kartki(bib, buf, a + sl(k, "chance"), 3, 0.12, deko, 0.2, 0.26, s0)
            kartki(bib, buf, a + sl(k, "Shigeru"), 6, 0.09, deko, 0.1, 0.28, s0 + 4)  # stos spada na podłogę
        elif k == "d_moneta":
            E("click", 0.25, -0.2, 0.30, 0.95)  # szarpie drążkiem
            E("error", sl(k, "losing"), -0.2, 0.24, 0.9, dur_=0.3)  # przegrana
            E("cloth", sl(k, "always"), -0.1, 0.24)  # pusta kieszeń
            E("handle_coins", sl(k, "one"), 0.25, 0.42, 1.05)  # dłoń pełna monet!
        elif k == "art_szkice":
            E("scratch", 0.20, -0.1, 0.26)  # rysuje ołówkiem
            kartki(bib, buf, a + sl(k, "idea"), 3, 0.20, deko, 0.0, 0.26, s0)
            for j in range(5):
                E("impact_wood_light", sl(k, "walk") + j * 0.12, -0.1 + 0.1 * j, 0.20, 1.45)  # kartka drepcze!
            E("drop", sl(k, "themselves"), 0.3, 0.30, 0.9)  # spada ze stopnia
        elif k == "d_drzwi":
            kartki(bib, buf, a + 0.15, 2, 0.15, deko, -0.2, 0.26, s0)
            kroki(bib, buf, a + sl(k, "walked"), 4, 0.35, "dywan", deko, -0.2, 0.0, 0.24, s0)
            E("metal_latch", sl(k, "knew") + 0.15, 0.0, 0.38, 0.95)  # naciska klamkę bez pukania
            E("door_open", sl(k, "knew") + 0.28, 0.0, 0.36, 1.0)
        elif k == "art_rym":
            E("book_place", 0.25, 0.0, 0.32)  # kładzie kartki na biurku
            E("creak", sl(k, "once"), -0.2, 0.24, 0.78)  # cień rośnie na ścianie
        elif k == "art_popeye":
            stempel(bib, buf, a + sl(k, "approved"), deko, -0.1, 0.46, s0)  # APPROVED
            E("scroll", sl(k, "the"), 0.0, 0.28, 0.8)  # drugi stempel zjeżdża na nitce
            stempel(bib, buf, a + sl(k, "couldn't"), deko, 0.0, 0.56, s0 + 7)  # CAN'T USE!
        elif k == "art_goryl":
            E("scratch", 0.18, 0.0, 0.28)
            E("impact_wood_light", sl(k, "carpenter"), -0.1, 0.30, 1.1)  # młotek
            E("impact_punch_heavy", sl(k, "gorilla"), 0.0, 0.40, 0.85)  # bije się w pierś!
            E("impact_punch_heavy", sl(k, "gorilla") + 0.22, 0.0, 0.38, 0.90)
            E("impact_glass_medium", sl(k, "gorilla") + 0.45, 0.2, 0.36, 1.1)  # spada lusterko!
        elif k == "art_guzik":
            E("power_up", sl(k, "one"), 0.0, 0.24, 1.2, dur_=0.25)  # guzik zapala się na czerwono
            E("switch", sl(k, "turned"), 0.0, 0.40, 1.05)  # wciska guzik
            E("phase_jump", sl(k, "jump"), 0.0, 0.38, 1.05, dur_=0.38)  # SKOK!
            E("impact_wood_medium", sl(k, "jump") + 0.38, 0.0, 0.36, 0.92)  # stół ląduje
        elif k == "art_kod":
            E("impact_wood_light", sl(k, "parts"), 0.0, 0.34, 1.0)  # wieko podskakuje na fali
            E("impact_metal_light", sl(k, "parts") + 0.14, 0.0, 0.26, 1.2)
        elif k == "usa_srubki":
            E("impact_wood_light", 0.20, -0.3, 0.28, 0.9)  # deska na kółkach
            t_b = sl(k, "by")
            for j in range(6):
                E("impact_metal_light", t_b + j * 0.11, -0.2 + 0.1 * j, 0.26, 1.25 + 0.05 * (j % 3))  # śrubki!
            E("impact_metal_light", sl(k, "president's") + 0.4, 0.25, 0.30, 1.35)
        elif k == "d_licznik":
            E("cloth", 0.18, -0.1, 0.26)  # ściera trójkę rękawem
            E("scratch", sl(k, "two"), 0.0, 0.32, 1.25)  # pisze 4 kredą
            E("chop", sl(k, "to"), 0.0, 0.42, 1.55, hp=900)  # kreda łamie się w palcach!
            E("impact_soft_medium", sl(k, "play"), 0.0, 0.30, 0.85)  # przysiada z wrażenia
        elif k == "usa_mario":
            E("metal_click", 0.30, -0.2, 0.32, 1.15)  # odkręca tabliczkę
            E("impact_metal_light", sl(k, "little"), 0.0, 0.26, 1.1)
            E("impact_wood_medium", sl(k, "Mario"), 0.1, 0.36, 1.05)  # pasuje do ramki HERO!
            E("confirmation", sl(k, "Mario") + 0.22, 0.1, 0.26, 1.0)
        elif k == "usa_budzi":
            E("metal_latch", 0.22, -0.2, 0.46, 0.95)  # dźwignia w górę!
            t_d = sl(k, "dead")
            for j in range(6):
                E("power_up", t_d + j * 0.13, -0.5 + 0.2 * j, 0.22, 0.92 + 0.06 * j, dur_=0.25)  # fala kolorów!
            E("impact_metal_light", sl(k, "woke") + 0.3, 0.3, 0.30, 1.1)  # opuszczają wkrętaki
        elif k == "usa_kolejka":
            dodaj(buf, bib.mit("tlum", dur=2.5), a + sl(k, "tens"), pan=0.0, gain=0.14)
            E("creak", sl(k, "American"), 0.0, 0.34, 1.15)  # krzywy szyld prostuje się!
            E("impact_metal_medium", sl(k, "American") + 0.22, 0.0, 0.36, 1.05)
        elif k == "usa_bilans":
            E("metal_latch", 0.22, -0.2, 0.42, 0.88)  # dźwignia światła
            E("switch", sl(k, "filled"), 0.0, 0.32, 0.95)  # jedna lampa nad pustą halą
        elif k == "d_trzeci":
            E("book_place", 0.25, 0.2, 0.30)  # wsuwa plik kartek na regał
            E("switch", sl(k, "rescues"), 0.2, 0.30, 1.2)  # trzecia lampka!
            E("confirmation", sl(k, "rescues") + 0.15, 0.0, 0.26, 1.1)
            E("impact_wood_medium", sl(k, "none"), -0.2, 0.34, 0.90)  # zdejmuje tablicę PLANS ze ściany

        # --- AKT 5: KRZYŻAK, GAME BOY, ODEJŚCIE, MUZEUM ---
        elif k == "sl_slawa":
            for j in range(5):
                E("impact_glass_light", 0.15 + j * 0.42, -0.4 + 0.2 * j, 0.22, 1.45, hp=1200)  # flesze aparatów!
            dodaj(buf, bib.mit("tlum", dur=2.4), a + 0.2, pan=0.0, gain=0.14)
        elif k == "kz_kieszen":
            E("cloth", 0.25, 0.0, 0.30)  # wpycha drążek do kieszeni
            E("impact_wood_medium", sl(k, "fit"), 0.0, 0.36, 0.95)  # siada na taborecie
            E("phase_jump", sl(k, "pocket"), 0.0, 0.28, 1.2, dur_=0.25)  # podskakuje!
        elif k == "kz_krzyz":
            E("impact_punch_heavy", sl(k, "flattened"), 0.0, 0.46, 1.05)  # młotek spłaszcza drążek!
            E("impact_metal_medium", sl(k, "flattened") + 0.02, 0.0, 0.38, 1.15)
            t_s = sl(k, "still")
            for j in range(4):
                E("confirmation", t_s + j * 0.14, -0.45 + 0.3 * j, 0.22, 0.95 + 0.06 * j, dur_=0.22)
        elif k == "gb_czesci":
            E("creak", 0.18, 0.0, 0.34, 1.15, dur_=0.45)  # szuflada OLD PARTS
            E("impact_metal_light", sl(k, "cheap"), 0.0, 0.26, 1.2)
            E("cloth", sl(k, "overlooked"), 0.0, 0.28, 1.05)  # przeciera rękawem
        elif k == "gb_motto":
            for j in range(4):
                E("drop", 0.25 + j * 0.22, -0.1, 0.24, 1.1 + 0.08 * j)  # podlewa konewką!
            E("power_up", sl(k, "withered"), 0.0, 0.26, 1.15, dur_=0.38)  # wyrasta szary ekran!
        elif k == "gb_szary":
            E("scroll", 0.15, 0.0, 0.24)  # dwa urządzenia zjeżdżają na stojaki
            E("power_up", sl(k, "rival"), 0.35, 0.24, 1.25, dur_=0.32)  # tęczowy rywal
            kroki(bib, buf, a + sl(k, "colour"), 4, 0.18, "dywan", deko, -0.2, 0.45, 0.22, s0)
        elif k == "gb_sto":
            E("phaser_down", sl(k, "grey"), 0.4, 0.30, 0.85, dur_=0.45)  # tęczowemu rywalowi padają baterie!
            E("impact_wood_light", sl(k, "the"), 0.2, 0.26)  # odkłada go na ławkę
            t_h = sl(k, "hundred")
            for j in range(6):
                E("tick", t_h + j * 0.08, 0.0, 0.22, 1.0 + 0.05 * j)  # licznik 100,000,000!
            dodaj(buf, bib.mit("dzwon_kasy", dur=1.0), a + t_h + 0.45, pan=0.0, gain=0.24)
        elif k == "vb_klapa":
            E("error", sl(k, "red"), 0.0, 0.20, 0.72, lp=1800, dur_=0.35)
            kroki(bib, buf, a + sl(k, "red") + 0.3, 5, 0.32, "dywan", deko, 0.0, 0.55, 0.22, s0)
        elif k == "yo_odejscie":
            # POWAGA: tylko ciche kroki po dywanie i miękkie domknięcie drzwi
            kroki(bib, buf, a + 0.20, 5, 0.52, "dywan", deko, 0.0, 0.0, 0.20, s0)
            E("door_close", sl(k, "flop"), 0.0, 0.26, 0.85, lp=1800)
        elif k == "yo_droga":
            # POWAGA + CISZA: sam cichy powiew wiatru (w tle) i bezszelestny jesienny liść
            E("cloth", sl(k, "fifty"), 0.1, 0.10, 0.85, lp=1400, dur_=0.25)
        elif k == "yo_stol":
            # POWAGA: cichy klik przygasającej lampy warsztatu na samym końcu
            E("switch", sec - 0.85, 0.0, 0.20, 0.82, lp=2200)
        elif k == "mu_fabryka":
            E("creak", 0.20, 0.0, 0.30, 0.90, dur_=0.7)  # rozsuwana brama muzeum
            E("scroll", sl(k, "turned"), 0.0, 0.24)  # nowa tablica MUSEUM
            kroki(bib, buf, a + sl(k, "museum"), 6, 0.14, "beton", deko, -0.4, 0.5, 0.22, s0)
            dodaj(buf, bib.mit("tlum", dur=1.6), a + sl(k, "museum"), pan=0.1, gain=0.12)
        elif k == "mu_monety":
            t_c = sl(k, "coins")
            for j in range(3):
                E("handle_coins", t_c + j * 0.22, -0.3 + 0.3 * j, 0.32, 1.05 + 0.05 * j, dur_=0.24)  # żetony!
            ramie_ultra_hand(bib, buf, a + sl(k, "rolling"), deko, "rozklad", pan=-0.25, gain=0.40, seed=s0)
            ramie_ultra_hand(bib, buf, a + sl(k, "folding"), deko, "rozklad", pan=0.25, gain=0.42, seed=s0 + 3)
            ramie_ultra_hand(bib, buf, a + sl(k, "folding") + 0.45, deko, "chwyt", pan=0.3, gain=0.42, seed=s0 + 5)
        elif k == "mu_koniec":
            ramie_ultra_hand(bib, buf, a + 0.25, deko, "rozklad", pan=0.0, gain=0.42, seed=s0)  # dziewczynka wysuwa ramię
            E("scroll", sl(k, "long"), 0.0, 0.22)  # pusta tablica PLANS
            ramie_ultra_hand(bib, buf, a + sl(k, "nobody"), deko, "chwyt", pan=0.0, gain=0.38, seed=s0 + 2)
            # Lampki rampy gasną jedna po drugiej
            t_sr = sl(k, "still")
            for j in range(5):
                E("switch", t_sr + j * 0.22, -0.4 + 0.2 * j, 0.24, 0.92 - 0.04 * j, lp=2800)

    # Poziomowanie, miękki limiter i łagodne ściszenie pod lektorem
    buf *= 10.0 ** (EFEKTY_DB / 20.0)
    buf = np.tanh(buf / 0.85) * 0.85
    buf *= sciszanie(okna_glosu(render.SCENES), total_n, SR, POD_LEKTOREM_DB, przerwa=1.5)[:, None]

    # Czyste wejście i wygaszenie na końcach filmu
    fi = min(int(0.05 * SR), total_n // 16)
    fo = min(int(0.45 * SR), total_n // 8)
    buf[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
    buf[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp_wav = OUT_DIR / "_efekty_tmp.wav"
    out_m4a = OUT_DIR / "efekty.m4a"
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(tmp_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp_wav), "-c:a", "aac", "-b:a", "192k", str(out_m4a)], check=True)
    tmp_wav.unlink(missing_ok=True)
    print(f"OK efekty: {out_m4a} ({dur:.2f} s, {out_m4a.stat().st_size / 1e6:.2f} MB, {ile_zdarzen} zdarzeń z próbek CC0/MIT)")


if __name__ == "__main__":
    generuj()
