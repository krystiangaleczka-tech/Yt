"""Zsynchronizowane efekty dźwiękowe (SFX) do filmu NVIDIA — synteza w czystym numpy → dzwiek_en/efekty.m4a.

Zasady:
- Każdy efekt zsynchronizowany z czasem sceny i słowem lektora (dane.py).
- W scenach poważnych (dane.POWAGA: zwolnienia_96, tokio_*, krach_80, samotny_cuda) ZERO komicznych akcentów
  (żadnego puzonu, piszczałek ani gagów — wyłącznie subtelna atmosfera: ciche kroki, szelest papieru, ciche tykanie).

Użycie:
  python3 -I output/nvidia/efekty.py   → output/nvidia/dzwiek_en/efekty.m4a
"""
import math
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/nvidia/ujecia"))

import dane  # noqa: E402
import render  # noqa: E402
from lektor import okna_glosu, po_kw, sciszanie, sl  # noqa: E402


def W_koniec(klucz):
    """Koniec kwestii lektora w ujęciu (s od początku ujęcia)."""
    return po_kw(klucz, 0.0)

SR = 44100
OUT_DIR = HERE / "dzwiek_en"
POD_LEKTOREM_DB = -9.0  # efekty ciszej pod kwestią lektora (Podręcznik → Dźwięk, zasada 5); głębiej, bo całość +5 dB (16.12.2026)
# ocena 16.12.2026: „SFX są obecne, lecz zbyt ciche i zachowawcze, by budować rytm” — +5 dB i miękki ogranicznik zamiast
# normalizacji do najgłośniejszego efektu (jeden głośny huk nie ścisza już wszystkich pozostałych)
EFEKTY_DB = 5.0
NAJAZDY = {  # (klucz, słowo, przesunięcie s) — szybkie najazdy kamery z wspolne.najazd()
    "hak_email": [("hak_email", "asked", -0.35)],
    "valentine_grozba": [("valentine_grozba", "kill", -0.05)],
    "krach_80": [("krach_80", "80%", -0.1)],
    "wallstreet_bunt": [("wallstreet_bunt", "wanted", 0.2)],
    "samotny_cuda": [("samotny_cuda", "every", -0.15)],
    "alex_wygrana": [("alex_wygrana", "fifteen", -0.1), ("alex_wygrana", "twenty", -0.25)],
    "tatuaz_placz": [("tatuaz_placz", "cried", -0.05)],
    "badania_40": [("badania_40", "doubling", -0.15), ("badania_40", "h", 0.1)],
    "chatgpt_start": [("chatgpt_start", "launched", 0.9)],
    "kolejka_h100": [("kolejka_h100", "Elon", 0.55)],
    "dennys_tabliczka": [("dennys_tabliczka", "bolted", 0.45)],
    "klamra_koniec": [("klamra_koniec", "thirty", -0.1)],
}


def _add(buf, sig, t_sec, pan=0.0, gain=1.0):
    i0 = int(round(t_sec * SR))
    n = len(sig)
    if i0 >= len(buf) or i0 + n <= 0:
        return
    s0 = max(0, -i0)
    b0 = max(0, i0)
    ln = min(n - s0, len(buf) - b0)
    if ln <= 0:
        return
    ang = (pan + 1.0) * (math.pi / 4.0)
    buf[b0:b0 + ln, 0] += sig[s0:s0 + ln] * math.cos(ang) * gain
    buf[b0:b0 + ln, 1] += sig[s0:s0 + ln] * math.sin(ang) * gain


def _boom(dur=0.45, f0=115.0, f1=34.0):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = f1 + (f0 - f1) * np.exp(-t * 14.0)
    ph = np.cumsum(2 * math.pi * f / SR)
    rng = np.random.default_rng(11)
    hit = np.sin(ph) * np.exp(-t * 6.5) + 0.25 * rng.normal(0, 1, n).astype(np.float32) * np.exp(-t * 28.0)
    return hit


def _stamp(dur=0.28):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(21)
    thud = np.sin(2 * math.pi * (85.0 * np.exp(-t * 18) + 45.0) * t) * np.exp(-t * 18.0)
    clack = rng.normal(0, 1, n).astype(np.float32) * np.exp(-t * 45.0)
    return 0.75 * thud + 0.45 * clack


def _whoosh(dur=0.42, up=True):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(31)
    w = rng.normal(0, 1, n).astype(np.float32)
    # Proste wygładzenie
    w = np.convolve(w, np.ones(9, dtype=np.float32) / 9.0, mode="same")
    env = np.sin(np.pi * t / dur) ** 1.4
    mod = np.sin(2 * math.pi * (280 + (500 if up else -180) * t / dur) * t)
    return (0.65 * w + 0.25 * mod) * env


def _tick(dur=0.055, f=1450.0):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    return np.sin(2 * math.pi * f * t) * np.exp(-t * 85.0)


def _chime(freqs=(523.25, 659.25, 783.99, 1046.5), dur=0.85):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros(n, dtype=np.float32)
    for k, f in enumerate(freqs):
        t0 = k * 0.055
        m = np.maximum(0.0, t - t0)
        on = (t >= t0).astype(np.float32)
        out += on * (np.sin(2 * math.pi * f * m) + 0.3 * np.sin(4 * math.pi * f * m)) * np.exp(-m * 4.5)
    return out / max(1.0, len(freqs) * 0.5)


def _bell(dur=1.4, f=880.0):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = (np.sin(2 * math.pi * f * t) + 0.55 * np.sin(2 * math.pi * f * 2.01 * t) * np.exp(-t * 3.0)
         + 0.35 * np.sin(2 * math.pi * f * 2.98 * t) * np.exp(-t * 5.0))
    return w * np.exp(-t * 2.6)


def _spark(dur=0.35, seed=41):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(seed)
    w = rng.normal(0, 1, n).astype(np.float32)
    w = w - np.roll(w, 1)
    pulses = (rng.random(n) > 0.996).astype(np.float32)
    crack = np.convolve(pulses, np.exp(-np.arange(160) / 28.0), mode="same")
    return (0.25 * w + 0.8 * crack * w) * np.exp(-t * 6.0)


def _fan(dur=2.4, f0=118.0):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(51)
    air = np.convolve(rng.normal(0, 1, n).astype(np.float32), np.ones(15, dtype=np.float32) / 15.0, mode="same")
    hum = 0.25 * np.sin(2 * math.pi * f0 * t) + 0.14 * np.sin(2 * math.pi * f0 * 2.0 * t)
    env = np.minimum(1.0, t / 0.35) * np.minimum(1.0, (dur - t) / 0.35)
    return (0.55 * air + hum) * env


def _phone_ring(dur=0.9):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    mod = 0.5 + 0.5 * np.sin(2 * math.pi * 20.0 * t)
    ring = (np.sin(2 * math.pi * 440.0 * t) + np.sin(2 * math.pi * 480.0 * t)) * 0.5 * mod
    env = ((t < 0.38) | ((t > 0.48) & (t < 0.86))).astype(np.float32)
    return ring * env


def _buzz_tattoo(dur=1.2):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = 148.0 + 12.0 * np.sin(2 * math.pi * 6.0 * t)
    ph = np.cumsum(2 * math.pi * f / SR)
    w = np.sign(np.sin(ph)) * 0.3 + np.sin(ph) * 0.5 + 0.2 * np.sin(3 * ph)
    env = np.minimum(1.0, t / 0.15) * np.minimum(1.0, (dur - t) / 0.2)
    return w * env


def _paper(dur=0.35, seed=61):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(seed)
    w = rng.normal(0, 1, n).astype(np.float32)
    w = w - 0.7 * np.roll(w, 1)
    env = np.sin(np.pi * t / dur) ** 1.2
    return w * env


def _rain(dur=4.0, seed=71):
    """Deszcz za szybą: szum wygładzony (bębnienie) z rzadkimi kroplami, łagodne wejście i wyjście."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(seed)
    szum = np.convolve(rng.normal(0, 1, n).astype(np.float32), np.ones(5, dtype=np.float32) / 5.0, mode="same")
    krople = np.convolve((rng.random(n) > 0.9985).astype(np.float32) * rng.normal(0, 1, n).astype(np.float32),
                         np.exp(-np.arange(90) / 14.0), mode="same")
    env = np.minimum(1.0, t / 0.4) * np.minimum(1.0, (dur - t) / 0.4)
    return (0.5 * szum + 0.6 * krople) * env


def _thunder(dur=2.2, seed=81):
    """Grzmot w oddali: niski, długi pomruk szumu (bez akcentu muzycznego — do scen poważnych)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    rng = np.random.default_rng(seed)
    w = rng.normal(0, 1, n).astype(np.float32)
    for _ in range(3):
        w = np.convolve(w, np.ones(41, dtype=np.float32) / 41.0, mode="same")
    w /= max(1e-6, float(np.abs(w).max()))
    env = np.minimum(1.0, t / 0.08) * np.exp(-t * 1.6) * (1 + 0.4 * np.sin(2 * math.pi * 3.0 * t))
    return w * env


def generuj():
    dur = float(render.DUR)
    total_n = int(round(dur * SR))
    buf = np.zeros((total_n, 2), dtype=np.float32)

    for i, (a, b, *_) in enumerate(render.SCENES):
        k = render.KOL[i]
        T = b - a
        powaga = k in dane.POWAGA

        # 1. Cięcia zapowiedzi: mocne kinowe uderzenia + iskry/stemple
        if k.startswith("zap_"):
            _add(buf, _boom(0.35, 130, 38), a, gain=0.45)
            if k in ("zap_1", "zap_4"):
                _add(buf, _spark(0.35, seed=i + 10), a + 0.15, gain=0.25)
            continue

        # 2. Kurtyna otwarcia
        if k == "kurtyna":
            _add(buf, _whoosh(0.65, up=True), a + 0.1, gain=0.35)
            _add(buf, _chime((440, 554, 659), 0.7), a + 0.2, gain=0.2)

        # 3. Motyw tykającego zegara 30 DAYS w odpowiednich scenach
        if k in ("nv1_polki", "zwolnienia_96", "ikos_sejf", "riva_zegar", "samotny_cuda", "klamra_koniec"):
            step_t = 0.65 if powaga else 0.5
            tt = 0.2
            idx_t = 0
            koniec_tyk = (W_koniec("klamra_koniec") + 0.25 - 1.2) if k == "klamra_koniec" else T - 0.2
            while tt < koniec_tyk:
                _add(buf, _tick(0.045, 1300 if idx_t % 2 == 0 else 1020), a + tt, pan=0.35, gain=0.10 if powaga else 0.16)
                tt += step_t
                idx_t += 1

        # 4. Sceny poważne (ZERO komicznych akcentów!)
        if powaga:
            if k == "zwolnienia_96":  # biuro96_zewn: od „lay” gaśnie pięć okien (pstryk), po nich kartony w drzwiach (szelest)
                t_lay = sl("zwolnienia_96", "lay")
                for stp in range(5):
                    _add(buf, _tick(0.03, 880), a + t_lay + 0.5 + 0.62 * stp, pan=0.5 - 0.2 * stp, gain=0.07)
                    _add(buf, _paper(0.18, seed=100 + stp), a + t_lay + 1.35 + 0.62 * stp, pan=0.05 + 0.1 * stp, gain=0.12)
            elif k in ("tokio_wejscie", "tokio_spowiedz", "tokio_ratunek"):
                # kontrakt kładziony od pierwszej klatki w tokio_spowiedz ląduje ok. 0,85 s
                _add(buf, _paper(0.32, seed=120 + i), a + (0.85 if k == "tokio_spowiedz" else 1.2), pan=0.0, gain=0.18)
                if k == "tokio_wejscie":  # kroki Jensena od pierwszej klatki, z lewej
                    for s_i in range(5):
                        _add(buf, _tick(0.05, 250 + 20 * (s_i % 2)), a + 0.05 + 0.3 * s_i, pan=-0.7 + 0.1 * s_i, gain=0.1)
                if k == "tokio_ratunek":
                    _add(buf, _paper(0.25, seed=137), a + sl("tokio_ratunek", "five"), pan=0.15, gain=0.14)
                    _add(buf, _chime((392, 493.88, 587.33), 1.1), a + sl("tokio_ratunek", "lifeline"), gain=0.18)
            elif k == "krach_80":  # wallstreet08: głuchy cios na „crash hit”, niski pomruk spadku na „lost”, cios na „eighty”
                _add(buf, _boom(0.65, 88, 28), a + sl("krach_80", "crash"), gain=0.32)
                _add(buf, _whoosh(0.8, up=False), a + sl("krach_80", "lost"), pan=0.0, gain=0.16)
                _add(buf, _boom(0.8, 70, 24), a + sl("krach_80", "eighty"), gain=0.34)
            elif k == "samotny_cuda":  # zarzad08: deszcz, kroki analityków w lewo, kroki Jensena do tablicy, marker, grzmot na „rage”
                _add(buf, _rain(T - 0.1, seed=72), a + 0.05, pan=-0.5, gain=0.05)
                for stp in range(5):
                    _add(buf, _stamp(0.16), a + 0.4 + stp * 0.36, pan=-0.3 - 0.12 * stp, gain=0.10 - 0.015 * stp)
                for stp in range(2):
                    _add(buf, _stamp(0.16), a + sl("samotny_cuda", "refused") + 0.45 + stp * 0.3, pan=0.35, gain=0.1)
                for m_i in range(14):
                    _add(buf, _tick(0.03, 3000 + 150 * (m_i % 3)), a + sl("samotny_cuda", "every") + 0.07 * m_i + (0.25 if m_i >= 7 else 0.0),
                          pan=0.3, gain=0.05)
                _add(buf, _thunder(2.0), a + sl("samotny_cuda", "rage") + 0.15, pan=-0.6, gain=0.22)
            continue

        # 5. Konkretne zdarzenia w pozostałych ujęciach (zsynchronizowane z akcją i słowem lektora)
        if k in ("hak_email", "powrot_2009"):
            for kt in range(6):
                _add(buf, _tick(0.03, 1900 + (kt % 3) * 180), a + 0.3 + kt * 0.18, pan=-0.1, gain=0.12)
            t_e = sl("hak_email", "asked") if k == "hak_email" else sl(k, "email")
            _add(buf, _whoosh(0.45, up=True), a + t_e, pan=0.3, gain=0.32)
        elif k in ("hak_dym", "odmowa_powod"):
            _add(buf, _whoosh(0.35, up=False), a + 0.05, pan=-0.35, gain=0.25)
            t_no = sl(k, "no")
            _add(buf, _stamp(), a + t_no, pan=0.0, gain=0.45)
        elif k in ("hak_sypialnia", "alex_zakup", "alex_prad"):
            _add(buf, _fan(min(T - 0.3, 4.5), f0=126.0 if k == "alex_prad" else 112.0), a + 0.2, pan=0.1, gain=0.24)
            if k == "hak_sypialnia":  # kroki studenta z pudełkami od pierwszej klatki, z lewej
                for s_i in range(4):
                    _add(buf, _tick(0.05, 250 + 20 * (s_i % 2)), a + 0.05 + 0.3 * s_i, pan=-0.7 + 0.12 * s_i, gain=0.1)
            if k == "alex_zakup":  # karty siadają w gniazdach (wloz w miejsca/sypialnia12.py)
                _add(buf, _stamp(0.18), a + sl("alex_zakup", "bolted") + 0.6, gain=0.24)
                _add(buf, _stamp(0.18), a + sl("alex_zakup", "five") + 0.6, gain=0.26)
            if k == "alex_prad":
                _add(buf, _paper(0.45, seed=210), a + sl("alex_prad", "electric"), pan=0.45, gain=0.32)
        if k == "alex_wygrana":
            t_won = sl("alex_wygrana", "won")
            _add(buf, _boom(0.35, 130, 45), a + t_won + 0.05, gain=0.38)
            for r_i in range(8):
                _add(buf, _tick(0.03, 600 + 60 * (r_i % 3)), a + t_won + 0.1 + 0.07 * r_i, pan=0.3, gain=0.08)
            _add(buf, _chime((523.25, 659.25, 783.99), 0.9), a + t_won + 0.55, gain=0.2)
        if k in ("hak_wykres", "riva_przychod", "alex_wygrana"):
            _add(buf, _whoosh(0.5, up=True), a + 0.4, gain=0.22)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.1), a + T * 0.45, gain=0.30)
        elif k == "hak_pytanie":
            _add(buf, _stamp(0.24), a + 0.35, pan=0.2, gain=0.30)
        elif k == "dennys_tabliczka":  # tabliczka zjeżdża na nitkach, cztery śruby klikają, błysk mosiądzu, toast kubkiem
            t_bo, t_bt = sl("dennys_tabliczka", "bolted"), sl("dennys_tabliczka", "booth")
            _add(buf, _whoosh(0.5, up=False), a + 0.05, pan=-0.6, gain=0.16)  # tabliczka zjeżdża od pierwszej klatki
            _add(buf, _whoosh(0.4, up=False), a + t_bo - 0.5, pan=-0.6, gain=0.08)
            for i_s in range(4):
                _add(buf, _tick(0.04, 2200 + 140 * i_s), a + t_bo + 0.08 + 0.12 * i_s, pan=-0.6, gain=0.2)
                _add(buf, _stamp(0.12), a + t_bo + 0.08 + 0.12 * i_s, pan=-0.6, gain=0.08)
            _add(buf, _chime((783.99, 1046.5), 0.6), a + t_bo + 0.6, pan=-0.6, gain=0.14)
            _add(buf, _chime((523.25, 659.25, 783.99), 1.0), a + t_bt, pan=-0.2, gain=0.24)
        elif k in ("dennys_trojka", "hak_most"):
            _add(buf, _paper(0.3, seed=300 + i), a + 0.5, pan=0.0, gain=0.16)
        elif k == "valentine_pitch":
            for s_i in range(4):  # kroki Jensena od pierwszej klatki, z lewej
                _add(buf, _tick(0.05, 250 + 20 * (s_i % 2)), a + 0.05 + 0.32 * s_i, pan=-0.8 + 0.12 * s_i, gain=0.11)
            t_b = sl("valentine_pitch", "terrible")  # kartki rozsypują się na „terrible”
            _add(buf, _boom(0.32, 110, 40), a + t_b, gain=0.32)
            for p_i in range(4):
                _add(buf, _paper(0.25, seed=330 + p_i), a + t_b + 0.12 * p_i, pan=-0.2 + 0.15 * p_i, gain=0.22)
        elif k == "valentine_grozba":  # czek szeleści, pięść na „warned”; na „kill” uderzenie w ciszy i świst najazdu na Jensena
            _add(buf, _paper(0.3, seed=340), a + 0.4, gain=0.22)
            _add(buf, _stamp(0.22), a + sl("valentine_grozba", "warned"), gain=0.30)
            _add(buf, _boom(0.5, 120, 36), a + sl("valentine_grozba", "kill"), gain=0.5)
        elif k == "nv1_porty":
            _add(buf, _stamp(0.16), a + sl("nv1_porty", "Sega"), pan=0.3, gain=0.25)
            _add(buf, _stamp(0.16), a + sl("nv1_porty", "Sega") + 0.25, pan=0.3, gain=0.25)
        elif k == "nv1_kwadraty":
            for q in range(6):
                _add(buf, _tick(0.05, 880 + q * 95), a + 0.15 + q * 0.22, pan=-0.3 + q * 0.12, gain=0.16)
        elif k == "nv1_mlot":
            t_h = sl("nv1_mlot", "triangles")
            _add(buf, _whoosh(0.55, up=False), a + max(0.0, t_h - 0.5), gain=0.30)
            _add(buf, _boom(0.55, 145, 32), a + t_h, gain=0.52)
            _add(buf, _spark(0.45, seed=401), a + t_h + 0.05, gain=0.35)
        elif k == "nv1_polki":
            for s_i in range(5):  # kroki klienta od pierwszej klatki, z lewej
                _add(buf, _tick(0.05, 250 + 20 * (s_i % 2)), a + 0.05 + 0.3 * s_i, pan=-0.7 + 0.12 * s_i, gain=0.1)
            t_bk = sl("nv1_polki", "back")
            for p_i in range(4):  # pudełko na stos i trzy zwroty z kolejki
                _add(buf, _stamp(0.18), a + t_bk - 0.05 + (0.0, 0.8, 1.15, 1.5)[p_i], pan=0.1 - 0.15 * p_i, gain=0.22)
        elif k == "ikos_sejf":  # likwidacja96: kroki Jensena od 1. klatki, kartka SOLD klaska na szafę, główny wyłącznik
            t_em, t_sh = sl("ikos_sejf", "emulator"), sl("ikos_sejf", "shut")
            for s_i in range(4):
                _add(buf, _tick(0.05, 250 + 20 * (s_i % 2)), a + 0.05 + 0.3 * s_i, pan=-0.7 + 0.12 * s_i, gain=0.1)
            _add(buf, _paper(0.3, seed=63), a + t_em - 0.25, pan=0.2, gain=0.22)
            _add(buf, _stamp(0.22), a + t_em, pan=0.15, gain=0.34)
            _add(buf, _boom(0.35, 160, 60), a + t_sh, pan=0.45, gain=0.36)
            _add(buf, _spark(0.3, seed=96), a + t_sh + 0.02, pan=0.45, gain=0.22)
            for l_i, dt_ in enumerate((0.02, 0.17, 0.37)):
                _add(buf, _tick(0.05, 420 - 60 * l_i), a + t_sh + dt_, pan=0.4 - 0.35 * l_i, gain=0.2)
        elif k == "ikos_wyscig":
            for m_i in range(8):
                _add(buf, _tick(0.04, 1100 + m_i * 90), a + 0.25 + m_i * (T - 0.8) / 8.0, gain=0.15)
        elif k == "riva_premiera":
            _add(buf, _whoosh(0.45, up=True), a + 0.05, pan=-0.2, gain=0.28)
            _add(buf, _chime((440, 554, 659, 880), 0.9), a + sl("riva_premiera", "million"), gain=0.28)
        elif k == "ipo_dzwon":  # gielda: trzy uderzenia dzwonu, NVDA · $12 zapala się na „public”, akcje lecą na „twelve”
            for d_i, u in enumerate((0.25, 0.7, 1.15)):
                _add(buf, _bell(1.4 - 0.1 * d_i, 920.0), a + u, pan=0.45, gain=0.36 - 0.04 * d_i)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.0), a + sl("ipo_dzwon", "public"), gain=0.22)
            _add(buf, _paper(0.5, seed=199), a + sl("ipo_dzwon", "twelve") + 0.05, pan=0.3, gain=0.2)
        elif k == "sega_sprzedaz":  # pieczątka SOLD na „cashed”, wykres przebija ramę okna na „decades”
            _add(buf, _stamp(0.24), a + sl("sega_sprzedaz", "cashed"), pan=0.15, gain=0.3)
            _add(buf, _whoosh(0.6, up=True), a + sl("sega_sprzedaz", "decades"), pan=-0.1, gain=0.22)
            _add(buf, _boom(0.3, 150, 70), a + sl("sega_sprzedaz", "decades") + 0.75, pan=-0.1, gain=0.2)
        elif k == "geforce_gpu":  # gracz99: karta wjeżdża z prawej i klika w gnieździe, trójkąty przeskakują, CPU odetchnął
            t_gf = sl("geforce_gpu", "GeForce")
            _add(buf, _whoosh(0.45, up=False), a + t_gf - 0.3, pan=0.4, gain=0.24)
            _add(buf, _stamp(0.12), a + t_gf + 0.7, pan=0.05, gain=0.28)
            _add(buf, _chime((493.88, 659.25, 783.99), 0.8), a + sl("geforce_gpu", "first"), gain=0.22)
            for tr_i in range(4):
                _add(buf, _tick(0.05, 900 + 120 * tr_i), a + sl("geforce_gpu", "taking") + 0.22 * tr_i + 0.3, pan=0.1, gain=0.16)
            _add(buf, _chime((587.33, 739.99, 880.0), 0.7), a + sl("geforce_gpu", "math"), gain=0.16)
        elif k == "dfx_krol":  # targi99: fanfara króla na „royalty”, stoisko NVIDII wyrasta na „3dfx”, pudełko stuka o ladę
            _add(buf, _chime((392.0, 493.88, 587.33, 783.99), 1.1), a + sl("dfx_krol", "royalty"), pan=0.35, gain=0.22)
            _add(buf, _whoosh(0.4, up=True), a + sl("dfx_krol", "x") - 0.3, pan=-0.45, gain=0.22)
            _add(buf, _tick(0.06, 520), a + sl("dfx_krol", "Voodoo") + 0.1, pan=-0.3, gain=0.24)
        elif k == "dfx_wyscig":  # pudełko stuka o wieżę i kartka kalendarza się zrywa co ~1 s; podium trzeszczy, VOODOO pęka
            t_sh = sl("dfx_wyscig", "shipped")
            for bx in range(3):
                tt = t_sh + 0.25 + 1.3 * bx  # jak t_p w miejsca/targi99.py
                _add(buf, _tick(0.06, 520 + 60 * bx), a + tt, pan=-0.35, gain=0.24)
                _add(buf, _paper(0.3, seed=380 + bx), a + tt + 0.02, pan=0.0, gain=0.16)
            _add(buf, _boom(0.35, 90, 40), a + sl("dfx_wyscig", "stumbled"), pan=0.35, gain=0.3)
            t_cr = sl("dfx_wyscig", "cracked")
            _add(buf, _stamp(0.2), a + t_cr, pan=0.4, gain=0.34)
            _add(buf, _tick(0.05, 1300), a + t_cr + 0.4, pan=0.25, gain=0.2)
        elif k == "dfx_korona":  # kartka kalendarza spada od 1. klatki; korona spada na ramkę umowy na „bought”; zielony akord na „seventy”
            _add(buf, _paper(0.4, seed=388), a + 0.0, pan=-0.2, gain=0.18)
            t_b = sl("dfx_korona", "bought")
            _add(buf, _whoosh(0.4, up=False), a + t_b + 0.15, pan=0.2, gain=0.2)
            _add(buf, _bell(0.8, 1480.0), a + t_b + 0.65, pan=-0.1, gain=0.3)
            t_70 = sl("dfx_korona", "seventy")
            _add(buf, _boom(0.45, 130, 38), a + t_70, gain=0.4)
            _add(buf, _chime((493.88, 622.25, 739.99), 0.9), a + t_70 + 0.05, gain=0.2)
        elif k == "stanford_buck":  # stanford04: wtyk klika w stos na „hacked”, diody kart zapalają się po kolei, planety na „science”
            t_h = sl("stanford_buck", "hacked")
            _add(buf, _tick(0.06, 640), a + t_h, pan=0.15, gain=0.26)
            for d_i in range(4):
                _add(buf, _tick(0.035, 1500 + 110 * d_i), a + t_h + 0.08 * d_i + 0.05, pan=0.2, gain=0.1)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.0), a + sl("stanford_buck", "science"), pan=0.45, gain=0.2)
        elif k == "stanford_haki":  # kroki do tablicy, maska rozkładana szeleści i pac o tablicę na „hiding”
            for s_i in range(3):
                _add(buf, _tick(0.05, 260 + 20 * (s_i % 2)), a + 0.1 + 0.27 * s_i, pan=0.1 - 0.2 * s_i, gain=0.12)
            t_hid = sl("stanford_haki", "hiding")
            _add(buf, _paper(0.3, seed=505), a + t_hid - 0.5, pan=-0.35, gain=0.18)
            _add(buf, _tick(0.06, 380), a + t_hid + 0.1, pan=-0.3, gain=0.24)
        elif k == "buck_rekrutacja":  # kroki Jensena z kulisy, uścisk dłoni, szkic szeleści na „pitched”, okrzyk CRAZY!
            for s_i in range(4):
                _add(buf, _tick(0.05, 250 + 20 * (s_i % 2)), a + 0.1 + 0.32 * s_i, pan=-0.9 + 0.1 * s_i, gain=0.13)
            _add(buf, _stamp(0.08), a + 1.5, pan=-0.6, gain=0.18)
            _add(buf, _paper(0.35, seed=507), a + sl("buck_rekrutacja", "pitched") - 0.1, pan=-0.55, gain=0.2)
            _add(buf, _stamp(0.14), a + sl("buck_rekrutacja", "crazy"), pan=0.45, gain=0.24)
        elif k == "cuda_pomysl":  # hq06: koło zębate terkocze na „science”, silniczek klika w chip i chip dźwięczy na „inside”,
            # cenówka plaska o pudełko na „free”
            t_s, t_in, t_f = sl("cuda_pomysl", "science"), sl("cuda_pomysl", "inside"), sl("cuda_pomysl", "free")
            for z_i in range(6):
                _add(buf, _tick(0.03, 1900 + 80 * (z_i % 2)), a + t_s + 0.06 * z_i, pan=-0.3, gain=0.09)
            _add(buf, _tick(0.06, 560), a + t_in, pan=-0.15, gain=0.26)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 0.9), a + t_in + 0.05, pan=-0.15, gain=0.22)
            _add(buf, _paper(0.2, seed=511), a + t_f - 0.25, pan=0.3, gain=0.16)
            _add(buf, _stamp(0.12), a + t_f, pan=0.25, gain=0.26)
        elif k == "cuda_wafel":  # fab06: szum maszyny, głowica stuka w kostki coraz szybciej od „launched”, akord na „every”
            _add(buf, _fan(min(T - 0.2, 6.0), f0=120.0), a + 0.1, pan=0.0, gain=0.08)
            t_la, t_ev = sl("cuda_wafel", "launched"), sl("cuda_wafel", "every")
            n_k = 57  # kostek na waflu (miejsca/fab06.N)
            for n in range(n_k):
                _add(buf, _tick(0.025, 1500 + 7 * n), a + t_la + (t_ev - t_la - 0.15) * (n / n_k) ** 0.5, pan=-0.2 + 0.4 * (n % 7) / 6,
                     gain=0.1 if n < 8 else 0.06)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.3), a + t_ev, gain=0.26)
        elif k == "cuda_koszt":  # hq06: pudełko stuka o biurko, wskazówka MARGIN zjeżdża na „margins”, krople kapią na „bled”
            _add(buf, _tick(0.06, 420), a + sl("cuda_koszt", "never") + 1.2, pan=0.55, gain=0.2)
            _add(buf, _whoosh(0.45, up=False), a + sl("cuda_koszt", "margins"), pan=0.5, gain=0.22)
            t_b = sl("cuda_koszt", "bled")
            _add(buf, _boom(0.3, 120, 50), a + t_b, pan=0.5, gain=0.22)
            for d_i in range(4):
                _add(buf, _tick(0.04, 700 - 40 * d_i), a + t_b + 0.25 + 0.18 * d_i, pan=0.5, gain=0.12)
        elif k == "cuda_brak_klienta":  # autostrada: wiatr, lampki pasów pykają od lewej na „ten”, krzak szeleści, tyk zegarka
            _add(buf, _fan(min(T - 0.2, 5.5), f0=70.0), a + 0.1, pan=0.0, gain=0.12)
            t_ten = sl("cuda_brak_klienta", "ten")
            for l_i in range(10):
                _add(buf, _tick(0.04, 900 + 60 * l_i), a + t_ten + 0.11 * l_i, pan=-0.8 + 0.16 * l_i, gain=0.13)
            t_z = sl("cuda_brak_klienta", "zero")
            for b_i in range(5):
                _add(buf, _paper(0.16, seed=530 + b_i), a + t_z + 0.28 * b_i, pan=-0.9 + 0.4 * b_i, gain=0.12)
            t_tr = sl("cuda_brak_klienta", "traffic")
            for z_i in range(3):
                _add(buf, _tick(0.02, 2400), a + t_tr + 0.2 + 0.5 * z_i, pan=0.55, gain=0.08)
        elif k == "bump_dym":  # kawiarnia08: stukot klawiatur, brzęczenie od „solder”, iskry z trzech laptopów na „sparked”,
            # trzy wyłączenia na „failures” i szurnięcie krzesła klientki
            t_sol, t_sp, t_fa = sl("bump_dym", "solder"), sl("bump_dym", "sparked"), sl("bump_dym", "failures")
            for c_i in range(int((t_sp - 0.3) / 0.13)):
                _add(buf, _tick(0.02, 2300 + 300 * ((c_i * 7) % 3)), a + 0.3 + 0.13 * c_i, pan=-0.6 + 0.6 * (c_i % 3), gain=0.05)
            _add(buf, _fan(max(0.3, t_sp - t_sol), f0=180.0), a + t_sol, pan=0.0, gain=0.07)
            for sp_i, pan_ in enumerate((-0.55, 0.05, 0.6)):
                _add(buf, _spark(0.45, seed=600 + sp_i), a + t_sp + 0.1 * sp_i, pan=pan_, gain=0.3)
            _add(buf, _boom(0.3, 140, 60), a + t_sp, gain=0.24)
            for f_i, pan_ in enumerate((-0.55, 0.05, 0.6)):
                _add(buf, _whoosh(0.3, up=False), a + t_fa + 0.08 * f_i, pan=pan_, gain=0.12)
            _add(buf, _paper(0.3, seed=611), a + t_fa + 0.15, pan=0.05, gain=0.16)
        elif k == "bump_sec":  # wallstreet08: drukarka wysuwa 10-Q, stempel −$196 MILLION na „million”, marker skrzypi na „broken”
            _add(buf, _fan(2.0, f0=240.0), a + 0.2, pan=0.3, gain=0.07)
            t_m = sl("bump_sec", "million")
            _add(buf, _whoosh(0.3, up=False), a + t_m - 0.3, pan=0.2, gain=0.18)
            _add(buf, _stamp(0.35), a + t_m, gain=0.52)
            _add(buf, _boom(0.45, 95, 32), a + t_m, gain=0.38)
            t_b = sl("bump_sec", "broken")
            for m_i in range(6):
                _add(buf, _tick(0.03, 3100 + 200 * (m_i % 2)), a + t_b + 0.08 * m_i, pan=0.2, gain=0.06)
            for m_i in range(10):
                _add(buf, _tick(0.03, 3000 + 150 * (m_i % 3)), a + t_b + 1.4 + 0.08 * m_i, pan=0.2, gain=0.05)
        elif k == "wallstreet_bunt":  # zarzad08: deszcz, kroki analityków z lewej kulisy, wskazanie na „money pit”, tabliczki w górę na „wanted”
            _add(buf, _rain(T - 0.1, seed=71), a + 0.05, pan=-0.5, gain=0.06)
            for stp in range(6):
                _add(buf, _stamp(0.18), a + 0.15 + stp * 0.25, pan=-0.6 + stp * 0.1, gain=0.18)
            _add(buf, _whoosh(0.25, up=True), a + sl("wallstreet_bunt", "money") - 0.1, pan=0.0, gain=0.14)
            t_w = sl("wallstreet_bunt", "wanted")
            _add(buf, _whoosh(0.35, up=True), a + t_w - 0.05, pan=-0.2, gain=0.24)
            _add(buf, _boom(0.35, 120, 50), a + t_w + 0.15, gain=0.26)
            _add(buf, _paper(0.2, seed=160), a + sl("wallstreet_bunt", "gone") - 0.05, pan=-0.2, gain=0.14)
        elif k == "hinton_cytat":  # nips09: szmer sali, klik pilota i przejście slajdu na „buy”, cichy śmiech sali (szmer) na „free”
            _add(buf, _rain(T - 0.2, seed=91), a + 0.1, pan=0.0, gain=0.025)  # szmer sali
            t_b = sl("hinton_cytat", "buy")
            _add(buf, _tick(0.03, 2400), a + t_b - 0.02, pan=-0.3, gain=0.2)
            _add(buf, _whoosh(0.25, up=True), a + t_b, pan=0.2, gain=0.14)
            _add(buf, _chime((659.25, 783.99), 0.5), a + sl("hinton_cytat", "free") + 0.2, pan=-0.2, gain=0.12)
        elif k == "hinton_studenci":
            _add(buf, _whoosh(0.4, up=False), a + 0.0, pan=0.5, gain=0.16)  # koperta NO wlatuje z prawej w dłoń Hintona
            _add(buf, _paper(0.2, seed=649), a + 0.5, pan=-0.1, gain=0.2)
            _add(buf, _stamp(0.18), a + 0.35, pan=-0.2, gain=0.24)
            _add(buf, _paper(0.28, seed=650), a + 1.8, pan=0.35, gain=0.18)
        elif k == "alex_cuda":  # autostrada nocą: pojedyncze przejazdy od „engine”, gęsty szum ruchu od „CUDA”, podmuch na „analysts”
            t_en, t_cu, t_an = sl("alex_cuda", "engine"), sl("alex_cuda", "CUDA"), sl("alex_cuda", "analysts")
            for p_i in range(10):  # fala lampek pasów od pierwszej klatki
                _add(buf, _tick(0.03, 1800 + 60 * p_i), a + 0.04 * p_i, pan=-0.6 + 0.12 * p_i, gain=0.05)
            _add(buf, _whoosh(0.5, up=True), a + 0.0, pan=-0.3, gain=0.1)  # dwa pierwsze auta już w drodze
            for p_i in range(4):
                _add(buf, _whoosh(0.5, up=True), a + t_en + 0.2 * p_i + 0.4, pan=-0.2 + 0.15 * p_i, gain=0.14)
            _add(buf, _fan(max(0.5, T - t_cu - 0.1), f0=96.0), a + t_cu, pan=0.0, gain=0.12)
            for p_i in range(8):
                _add(buf, _whoosh(0.35, up=True), a + t_cu + 0.25 * p_i, pan=-0.6 + 0.17 * p_i, gain=0.09)
            _add(buf, _whoosh(0.7, up=True), a + t_an, pan=0.4, gain=0.26)
            _add(buf, _paper(0.4, seed=171), a + t_an + 0.1, pan=0.5, gain=0.18)
            _add(buf, _chime((587.33, 880.0), 0.4), a + t_cu, pan=0.3, gain=0.1)
        elif k in ("email_ai", "dally_cytat"):
            _add(buf, _whoosh(0.45, up=True), a + 0.8, gain=0.24)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.0), a + 1.4, gain=0.26)
        elif k == "dgx_budowa":  # lab16: szum szaf, silnik prasy od „squeezed”, zgniot od „servers”, łomot na „into”, złoty dzwonek na „DGX-1”
            _add(buf, _fan(T - 0.2, f0=150.0), a + 0.1, pan=-0.3, gain=0.05)
            t_sq, t_se, t_in, t_d = (sl("dgx_budowa", x) for x in ("squeezed", "servers", "into", "d"))
            _add(buf, _fan(max(0.4, t_d - t_sq), f0=62.0), a + t_sq, pan=0.0, gain=0.16)
            for z_i in range(5):
                _add(buf, _stamp(0.15), a + t_se + 0.2 * z_i, pan=0.1, gain=0.12 + 0.02 * z_i)
            _add(buf, _boom(0.55, 120, 34), a + t_in, gain=0.42)
            _add(buf, _paper(0.3, seed=181), a + t_in + 0.25, pan=-0.4, gain=0.14)
            _add(buf, _whoosh(0.5, up=True), a + t_d, gain=0.2)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.2), a + t_d + 0.08, gain=0.3)
            for d_i in range(4):
                _add(buf, _tick(0.03, 2200 + 120 * d_i), a + sl("dgx_budowa", "box") - 0.1 + 0.08 * d_i, pan=0.1, gain=0.08)
        elif k == "dgx_niesie":  # openai16: drzwi skrzypią, ciężkie kroki z DGX-1, łup skrzyni o stół na „DGX-1”, karteczka #1 na „first”
            t_je, t_dg = sl("dgx_niesie", "Jensen"), sl("dgx_niesie", "g")
            _add(buf, _whoosh(0.5, up=False), a + t_je - 0.9, pan=-0.7, gain=0.14)
            for stp in range(6):
                _add(buf, _stamp(0.2), a + t_je - 0.3 + stp * 0.4, pan=-0.6 + 0.12 * stp, gain=0.2)
            _add(buf, _paper(0.15, seed=702), a + sl("dgx_niesie", "first"), pan=0.0, gain=0.12)
            _add(buf, _boom(0.4, 110, 45), a + t_dg + 0.15, pan=0.0, gain=0.34)
            _add(buf, _stamp(0.3), a + t_dg + 0.15, pan=0.0, gain=0.3)
        elif k == "dgx_ilya":  # kroki Ilyi z prawej, uścisk dłoni na „Hinton's”, karta ALEXNET rozjaśnia się na „bedroom”
            for stp in range(4):
                _add(buf, _stamp(0.18), a + 0.3 + stp * 0.3, pan=0.6 - 0.1 * stp, gain=0.16)
            _add(buf, _paper(0.2, seed=711), a + sl("dgx_ilya", "Hinton's") - 0.1, pan=0.0, gain=0.14)
            _add(buf, _chime((523.25, 659.25, 783.99), 0.9), a + sl("dgx_ilya", "bedroom"), pan=0.4, gain=0.2)
        elif k == "dgx_podpis":  # marker skrzypi po pokrywie (dwie linijki), podpis, złoty dzwonek na „computing”
            t_si, t_co = sl("dgx_podpis", "signed"), sl("dgx_podpis", "computing")
            for m_i in range(int((t_co - t_si) / 0.09)):
                _add(buf, _tick(0.03, 2900 + 160 * (m_i % 3)), a + t_si + 0.09 * m_i, pan=-0.1, gain=0.05)
            _add(buf, _paper(0.3, seed=710), a + t_co + 0.25, gain=0.14)
            _add(buf, _chime((523.25, 783.99, 1046.5, 1318.5), 1.4), a + t_co + 0.4, gain=0.28)
        elif k == "tatuaz_100":  # licznik NVDA tyka w górę, dzwonek na $100, kartka ze wzorem, rękaw, kroki, próba maszynki
            t_st, t_hu, t_lo, t_ta = (sl("tatuaz_100", s_) for s_ in ("stock", "hundred", "logo", "tattooed"))
            for t_n in (0.04, 0.2, 0.34):  # neon TATTOO zapala się z mrugnięciami
                _add(buf, _tick(0.04, 180.0), a + t_n, pan=-0.1, gain=0.16)
            _add(buf, _fan(1.2, 120.0), a + 0.34, pan=-0.1, gain=0.05)
            n_t = int((t_hu - t_st + 0.2) / 0.08)
            for i_t in range(n_t):
                _add(buf, _tick(0.03, 1300 + 900 * i_t / max(1, n_t)), a + t_st - 0.2 + 0.08 * i_t, pan=0.4, gain=0.07)
            _add(buf, _chime((659.25, 783.99, 1046.5), 0.9), a + t_hu, pan=0.4, gain=0.26)
            _add(buf, _paper(0.3, seed=720), a + t_lo - 0.25, pan=-0.35, gain=0.16)
            _add(buf, _paper(0.25, seed=721), a + t_ta + 0.25, pan=0.4, gain=0.12)
            for stp in range(4):
                _add(buf, _stamp(0.18), a + t_ta + 0.95 + stp * 0.22, pan=0.35 - 0.1 * stp, gain=0.15)
            _add(buf, _paper(0.3, seed=722), a + t_ta + 1.95, pan=0.0, gain=0.12)
            _add(buf, _buzz_tattoo(0.5), a + t_ta + 2.1, pan=-0.3, gain=0.14)
        elif k == "tatuaz_placz":  # maszynka brzęczy, igła na „hit”, płacz: szarpnięcie i kapanie łez, kroki dzieci, okrzyk
            t_hi, t_cr, t_ki, t_co = (sl("tatuaz_placz", s_) for s_ in ("hit", "cried", "kids", "control"))
            _add(buf, _whoosh(0.35, up=True), a, pan=0.0, gain=0.12)  # szarpnięcie kamery do zbliżenia
            _add(buf, _buzz_tattoo(t_ki + 0.2), a, pan=-0.25, gain=0.16)
            _add(buf, _spark(0.2, seed=723), a + t_hi, pan=-0.1, gain=0.12)
            _add(buf, _boom(0.35, 120, 50), a + t_cr, pan=0.0, gain=0.24)
            _add(buf, _whoosh(0.4, up=True), a + t_cr, pan=0.0, gain=0.12)
            for dr in range(int((T - t_cr) / 0.16)):
                _add(buf, _tick(0.03, 900 + (dr % 4) * 170), a + t_cr + 0.1 + dr * 0.16, pan=-0.3 + 0.2 * (dr % 4), gain=0.05)
            for stp in range(6):
                _add(buf, _stamp(0.18), a + t_ki - 0.6 + stp * 0.24, pan=0.75 - 0.06 * stp, gain=0.15)
            _add(buf, _paper(0.3, seed=724), a + t_co, pan=0.45, gain=0.14)
        elif k == "krypto_wyprzedaz":  # kroki górników, pęknięcie monety i jej upadek za dach, dwie skrzynki i sypiące się karty, kartka na szybie
            t_cr, t_du, t_ct = (sl("krypto_wyprzedaz", s_) for s_ in ("crashed", "dumped", "crate"))
            for f_i in range(int((t_du - 0.9) / 0.36)):
                _add(buf, _tick(0.04, 520 + 60 * (f_i % 2)), a + 0.1 + 0.36 * f_i, pan=-0.5, gain=0.05)
            _add(buf, _stamp(0.2), a + t_cr, pan=0.45, gain=0.24)
            _add(buf, _spark(0.3, seed=801), a + t_cr + 0.02, pan=0.45, gain=0.12)
            _add(buf, _boom(0.4, 90, 32), a + t_cr + 0.6, pan=0.45, gain=0.24)
            for j_i in range(2):
                t_l = t_du + 0.12 * j_i + 0.45
                _add(buf, _boom(0.25, 150, 60), a + t_l, pan=-0.2, gain=0.24)
                _add(buf, _paper(0.3, seed=803 + j_i), a + t_l + 0.04, pan=-0.2, gain=0.16)
                for c_i in range(3):
                    _add(buf, _tick(0.03, 1800 + 240 * c_i), a + t_l + 0.15 + 0.11 * c_i, pan=-0.3 + 0.2 * c_i, gain=0.06)
            _add(buf, _paper(0.25, seed=807), a + t_ct - 0.1, pan=0.0, gain=0.16)
            _add(buf, _tick(0.05, 900), a + t_ct + 0.1, pan=0.0, gain=0.14)
        elif k == "krach_22":  # słupek GAMING zjeżdża (opadający świst, stempel −33%), trzy pudełka spadają na stos, linia NVDA nurkuje, alarm
            t_fe, t_th, t_pi, t_tw = (sl("krach_22", s_) for s_ in ("fell", "third", "piled", "two"))
            _add(buf, _whoosh(0.6, up=False), a + t_fe, pan=-0.4, gain=0.18)
            _add(buf, _stamp(0.2), a + t_th + 0.3, pan=-0.4, gain=0.18)
            for j_i in range(3):
                _add(buf, _boom(0.22, 160, 70), a + t_pi - 0.35 + 0.22 * j_i + 0.5, pan=0.35, gain=0.2)
            _add(buf, _whoosh(0.9, up=False), a + t_tw - 0.1, pan=-0.4, gain=0.26)
            for b_i in range(4):
                _add(buf, _tick(0.12, 520.0), a + t_tw + 0.8 + 0.25 * b_i, pan=-0.4, gain=0.12)
        elif k == "zakaz_chiny":  # ręka zjeżdża, pieczątka EXPORT BLOCKED z iskrami, diody gasną, krata grzechocze i uderza o ziemię
            t_bl, t_ch = sl("zakaz_chiny", "blocked"), sl("zakaz_chiny", "China")
            _add(buf, _whoosh(0.35, up=False), a + 0.0, pan=0.1, gain=0.16)
            _add(buf, _stamp(0.3), a + t_bl, pan=0.1, gain=0.42)
            _add(buf, _boom(0.3, 120, 40), a + t_bl, pan=0.1, gain=0.3)
            _add(buf, _spark(0.35, seed=811), a + t_bl + 0.02, pan=0.1, gain=0.18)
            for d_i in range(4):
                _add(buf, _tick(0.05, 900 - 110 * d_i), a + t_ch + 0.18 * d_i, pan=0.1, gain=0.1)
            for r_i in range(20):
                _add(buf, _tick(0.03, 300 + 40 * (r_i % 3)), a + t_ch - 0.2 + 0.06 * r_i, pan=0.3, gain=0.06)
            _add(buf, _boom(0.25, 90, 40), a + t_ch + 1.0, pan=0.3, gain=0.24)
        elif k == "badania_40":  # stos żetonów sunie i stuka na „raised”, słupek R&D rośnie, drugi stos na „doubling” (mocniej), karta szeleści i odwraca się na „H100”, złoty dzwonek
            t_ra, t_do, t_h = sl("badania_40", "raised"), sl("badania_40", "doubling"), sl("badania_40", "h")
            for c_i in range(7):
                _add(buf, _tick(0.03, 2600 + 140 * (c_i % 3)), a + t_ra + 0.38 + 0.025 * c_i, pan=-0.1, gain=0.12)
            for b_i in range(6):
                _add(buf, _tick(0.04, 900 + 150 * b_i), a + t_ra + 0.15 * b_i, pan=0.3, gain=0.07)
            _add(buf, _chime((659.25, 987.77), 0.5), a + t_ra + 0.9, pan=0.3, gain=0.12)
            for c_i in range(7):
                _add(buf, _tick(0.03, 2400 + 160 * (c_i % 3)), a + t_do + 0.38 + 0.025 * c_i, pan=0.0, gain=0.16)
            _add(buf, _boom(0.25, 140, 60), a + t_do + 0.42, pan=0.0, gain=0.3)
            _add(buf, _paper(0.25, seed=821), a + t_h - 0.15, pan=0.3, gain=0.24)
            _add(buf, _stamp(0.12), a + t_h + 0.25, pan=0.3, gain=0.2)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.2), a + t_h + 0.15, pan=0.0, gain=0.3)
        elif k == "chatgpt_start":  # kroki Ilyi, złoty dzwonek dedykacji DGX-1, klawisz i „ding” otwartego czatu
            t_dg, t_la = sl("chatgpt_start", "d"), sl("chatgpt_start", "launched")
            for f_i in range(3):
                _add(buf, _tick(0.04, 480 + 50 * (f_i % 2)), a + 0.1 + 0.33 * f_i, pan=0.5, gain=0.05)
            _add(buf, _chime((783.99, 1046.5), 0.8), a + t_dg, pan=-0.3, gain=0.15)
            _add(buf, _tick(0.04, 2200.0), a + t_la, pan=0.1, gain=0.2)
            _add(buf, _chime((659.25, 987.77), 0.5), a + t_la + 0.15, pan=0.1, gain=0.18)
        elif k == "chatgpt_100m":  # dymki wskakują, serwer A100 buczy, licznik kręci się do 100 mln, kartka kalendarza, dymki wybuchają
            t_nv, t_hu, t_fa = (sl("chatgpt_100m", s_) for s_ in ("Nvidia", "hundred", "fastest"))
            for d_i in range(1, 6):
                _add(buf, _tick(0.035, 1700 + 120 * d_i), a + 0.55 * d_i - 0.25, pan=0.0, gain=0.09)
            _add(buf, _fan(1.4, 110.0), a + t_nv - 0.1, pan=0.2, gain=0.12)
            for c_i in range(int(1.2 / 0.06)):
                _add(buf, _tick(0.025, 2400 + 80 * (c_i % 4)), a + t_hu - 0.4 + 0.06 * c_i, pan=0.0, gain=0.05)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.0), a + t_hu + 0.8, pan=0.0, gain=0.22)
            _add(buf, _paper(0.3, seed=831), a + t_hu + 0.4, pan=-0.4, gain=0.18)
            _add(buf, _whoosh(0.5, up=True), a + t_fa - 0.1, pan=0.0, gain=0.24)
            _add(buf, _boom(0.3, 110, 40), a + t_fa, pan=0.0, gain=0.22)
            for p_i in range(18):
                _add(buf, _tick(0.03, 1500 + 90 * (p_i % 7)), a + t_fa - 0.1 + 0.06 * p_i, pan=-0.6 + 0.07 * p_i, gain=0.05)
        elif k == "iphone_moment":  # kroki na scenie, błysk ekranu ze świstem i dzwonkiem, kartki H100 ORDER świszczą z obu stron i padają na kupki
            t_ip, t_ru = sl("iphone_moment", "iPhone"), sl("iphone_moment", "rushed")
            for f_i in range(3):
                _add(buf, _tick(0.04, 420 + 50 * (f_i % 2)), a + 0.05 + 0.3 * f_i, pan=0.1, gain=0.06)
            _add(buf, _whoosh(0.4, up=True), a + t_ip - 0.1, pan=0.0, gain=0.2)
            _add(buf, _chime((523.25, 783.99, 1046.5), 1.0), a + t_ip, pan=0.0, gain=0.22)
            for z_i in range(16):
                strona = -0.6 if z_i % 2 == 0 else 0.6
                t0 = t_ru - 0.05 + 0.08 * z_i
                if z_i < 4:
                    _add(buf, _whoosh(0.35, up=False), a + t0, pan=strona, gain=0.1)
                _add(buf, _paper(0.18, seed=841 + z_i % 5), a + t0 + 0.55, pan=strona * 0.5, gain=0.08)
        elif k == "kolejka_h100":  # kroki dochodzących i tyknięcia licznika, gazeta świszcze i plaska o szybę, klapka grzechocze, dzwonek zdobyczy, tupnięcie kolejki
            t_el, t_ha, t_dr = (sl("kolejka_h100", s_) for s_ in ("Elon", "harder", "drugs"))
            for j_i, t0 in enumerate((0.05, 0.6, 1.15)):
                for f_i in range(4):
                    _add(buf, _tick(0.035, 500 + 40 * (f_i % 2)), a + t0 + 0.3 * f_i, pan=-0.6, gain=0.04)
                _add(buf, _tick(0.05, 1300.0), a + t0 + 1.2, pan=0.4, gain=0.12)
            _add(buf, _whoosh(0.55, up=False), a + t_el - 0.15, pan=-0.4, gain=0.18)
            _add(buf, _stamp(0.15), a + t_el + 0.55, pan=-0.1, gain=0.2)
            _add(buf, _paper(0.2, seed=851), a + t_el + 0.57, pan=-0.1, gain=0.12)
            for r_i in range(5):
                _add(buf, _tick(0.03, 700 + 50 * (r_i % 2)), a + t_ha + 0.06 * r_i, pan=0.4, gain=0.08)
            _add(buf, _whoosh(0.3, up=True), a + t_ha + 0.3, pan=0.4, gain=0.08)
            _add(buf, _chime((659.25, 880.0, 1046.5), 0.8), a + t_ha + 1.0, pan=0.3, gain=0.2)
            _add(buf, _boom(0.2, 140, 60), a + t_dr + 0.2, pan=0.0, gain=0.16)
        elif k == "splity_480":  # błysk świadectwa na „IPO”, sześć podziałów (szelest + stempel), wybuch akcji, dzwonek kapitalizacji
            t_ip, t_sh, t_ei, t_wo = (sl("splity_480", s_) for s_ in ("IPO", "share", "eighty", "trillion"))
            _add(buf, _chime((783.99, 1046.5), 0.6), a + t_ip, pan=0.0, gain=0.12)
            for f_i in range(6):
                c = t_sh + f_i * (t_ei - 0.15 - t_sh) / 5
                _add(buf, _paper(0.22, seed=780 + f_i), a + c, pan=-0.3 + f_i * 0.12, gain=0.18)
                _add(buf, _stamp(0.2), a + c, pan=0.3, gain=0.12 + 0.03 * f_i)
            _add(buf, _whoosh(0.5, up=True), a + t_ei - 0.15, pan=0.0, gain=0.2)
            for f_i in range(8):
                _add(buf, _paper(0.3, seed=790 + f_i), a + t_ei + 0.4 + f_i * 0.18, pan=-0.5 + f_i * 0.14, gain=0.1)
            _add(buf, _chime((523.25, 659.25, 783.99, 1046.5), 1.4), a + t_wo, gain=0.28)
        elif k == "klamra_koniec":  # dzwonek na „refused”, fala diod szumi na „killed CUDA”; zegar milknie, w ciszy jedno głośne TYK i koniec
            _add(buf, _chime((392.0, 523.25, 659.25, 783.99, 1046.5), 2.2), a + 1.0, gain=0.32)
            t_ty = W_koniec("klamra_koniec") + 0.25
            _add(buf, _tick(0.09, 1150.0), a + t_ty, pan=0.0, gain=0.9)
            _add(buf, _boom(0.18, 220, 90), a + t_ty, pan=0.0, gain=0.35)
        elif k == "alex_wygrana":
            pass
        # świst szybkiego najazdu kamery (ocena 16.12.2026: najazdy na detale i twarze — każde zdarzenie ma dźwięk)
        for kn, slowo, d in NAJAZDY.get(k, ()):
            _add(buf, _whoosh(0.26, up=True), a + sl(kn, slowo) + d, pan=0.0, gain=0.2)

    # Normalizacja miękka (bez przesterów, szczyt ~ -3 dBFS), potem ściszenie pod lektorem
    buf *= 10.0 ** (EFEKTY_DB / 20.0)
    buf = np.tanh(buf / 0.8) * 0.8  # miękki ogranicznik: szczyt najwyżej −2 dBFS
    buf *= sciszanie(okna_glosu(render.SCENES), total_n, SR, POD_LEKTOREM_DB)[:, None]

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
    print(f"OK efekty: {out_m4a} ({dur:.1f} s, {out_m4a.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    generuj()
