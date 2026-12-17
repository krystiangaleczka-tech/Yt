"""Oryginalna muzyka 3-stanowa do filmu NVIDIA „How Refusing One Free GPU Built a $3 Trillion Empire”.

Synteza w czystym numpy (44 100 Hz stereo → AAC .m4a 192 kbps przez ffmpeg).
3 wyraźnie rozdzielone stany emocjonalne + twarde przerwy ciszy przed wstrząsami:
  1. Lekki start / 90s / napływ (`zapowiedz`, `hak`, `diner90`, `arena`):
     - `zapowiedz`: elektroniczny puls 128 BPM pod zwiastun,
     - `hak`: zegarowe napięcie 96 BPM bez jednostajnej marimby,
     - `diner90`: ciepłe elektryczne pianino (tremolo Rhodes) lat 90. i lekki groove,
     - `arena`: dynamiczny bas synthwave 116 BPM + werbel (RIVA 128, IPO, GeForce, 3dfx, CUDA).
  2. Mroczny kryzys (`kryzys` — POWAGA oraz wszystkie porażki i kryzysy):
     - ciężki sub-basowy dron 42–65 Hz + ciemne filtrowane smyczki w Dm,
     - w scenach `POWAGA` ZERO perkusji; w pozostałych kryzysach powolne bicie serca (66 BPM) + wyciszenia przed ciosami.
  3. Mocniejszy finał (`triumf_ai` — od `alex_zakup` / AlexNet do DGX-1 i $3T):
     - narastający arpeggiator sieci neuronowej, pełne pady dęto-syntezatorowe, stopa + werbel i akord finałowy.

Użycie:
  python3 -I output/nvidia/dzwiek_baza.py   → output/nvidia/dzwiek_en/muzyka.m4a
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
from lektor import okna_glosu, sciszanie, sl  # noqa: E402

SR = 44100
OUT_DIR = HERE / "dzwiek_en"
MUZYKA_DB = -21.5       # RMS całej muzyki przed ściszeniem pod lektorem (dBFS); było −18,5 — lektor tylko 15,2 dB nad tłem (16.12.2026)
POD_LEKTOREM_DB = -8.0  # muzyka ciszej pod kwestią lektora (Podręcznik → Dźwięk, zasada 5)

KRYZYS_KLUCZE = dane.POWAGA | dane.KRYZYS


def _midi_hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def _env(n, a=0.01, d=0.12, sr=SR):
    t = np.arange(n, dtype=np.float32) / sr
    att = np.clip(t / max(1e-4, a), 0.0, 1.0)
    dec = np.exp(-t / max(1e-4, d))
    return att * dec


def _lowpass(sig, win=24):
    if win <= 1:
        return sig
    k = np.ones(win, dtype=np.float32) / float(win)
    return np.convolve(sig, k, mode="same")


def _add(buf, sig, i0, pan=0.0, gain=1.0):
    n = len(sig)
    if i0 >= len(buf) or i0 + n <= 0:
        return
    s0 = max(0, -i0)
    b0 = max(0, i0)
    ln = min(n - s0, len(buf) - b0)
    if ln <= 0:
        return
    ang = (pan + 1.0) * (math.pi / 4.0)
    gl, gr = math.cos(ang) * gain, math.sin(ang) * gain
    seg = sig[s0:s0 + ln]
    buf[b0:b0 + ln, 0] += seg * gl
    buf[b0:b0 + ln, 1] += seg * gr


def _synth_pluck(freq, dur, bright=0.45):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    ph = 2.0 * math.pi * freq * t
    w = np.sin(ph) + bright * 0.45 * np.sin(2 * ph) + bright * 0.18 * np.sin(3 * ph)
    return w * _env(n, a=0.008, d=dur * 0.42)


def _rhodes_chord(freqs, dur):
    """Ciepłe elektryczne pianino lat 90. z miękkim tremolo."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = np.zeros(n, dtype=np.float32)
    for f in freqs:
        bell = np.exp(-t * 8.0) * 0.28 * np.sin(2 * math.pi * f * 4.0 * t)
        body = (0.75 * np.sin(2 * math.pi * f * t) + 0.18 * np.sin(2 * math.pi * f * 2.0 * t)) * np.exp(-t * 1.4)
        w += body + bell
    w /= max(1.0, len(freqs))
    trem = 0.85 + 0.15 * np.sin(2 * math.pi * 4.2 * t)
    att = np.clip(t / 0.015, 0.0, 1.0)
    fade = min(int(0.25 * SR), n // 4)
    if fade > 0:
        att[-fade:] *= np.linspace(1.0, 0.0, fade, dtype=np.float32)
    return w * trem * att


def _saw_pad(freqs, dur, lp_win=36, warm=0.3):
    """Filtrowany pad smyczkowo-syntezatorowy (ciemny w kryzysie, jasny w finale AI)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = np.zeros(n, dtype=np.float32)
    for f in freqs:
        # Dwie lekko rozstrojone fale piłokształtne
        s1 = 2.0 * ((f * t) % 1.0) - 1.0
        s2 = 2.0 * (((f * 1.004) * t + 0.37) % 1.0) - 1.0
        w += 0.5 * (s1 + s2) + warm * np.sin(2 * math.pi * f * t)
    w = _lowpass(w / max(1.0, len(freqs)), win=lp_win)
    fade = min(int(0.55 * SR), n // 3)
    env = np.ones(n, dtype=np.float32)
    if fade > 0:
        env[:fade] = np.linspace(0.0, 1.0, fade, dtype=np.float32)
        env[-fade:] = np.linspace(1.0, 0.0, fade, dtype=np.float32)
    return w * env


def _sub_drone(freq, dur):
    """Głęboki kinowy sub-bas dla scen kryzysu (42–65 Hz z wolnym pulsem)."""
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = 0.78 * np.sin(2 * math.pi * freq * t) + 0.25 * np.sin(2 * math.pi * (freq * 2.0) * t)
    pulse = 0.80 + 0.20 * np.sin(2 * math.pi * 1.1 * t)
    fade = min(int(0.45 * SR), n // 3)
    env = np.ones(n, dtype=np.float32)
    if fade > 0:
        env[:fade] = np.linspace(0.0, 1.0, fade, dtype=np.float32)
        env[-fade:] = np.linspace(1.0, 0.0, fade, dtype=np.float32)
    return w * pulse * env


def _saw_bass(freq, dur):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    s = 2.0 * ((freq * t) % 1.0) - 1.0
    w = 0.6 * _lowpass(s, win=14) + 0.55 * np.sin(2 * math.pi * freq * t)
    return w * _env(n, a=0.008, d=dur * 0.55)


def _kick(dur=0.18, f_end=42.0):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = 128.0 * np.exp(-t * 22.0) + f_end
    ph = np.cumsum(2 * math.pi * f / SR)
    return np.sin(ph) * np.exp(-t * 16.0)


def _snare(dur=0.14, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    body = np.sin(2 * math.pi * (185.0 * np.exp(-t * 14) + 120.0) * t) * np.exp(-t * 26.0)
    noise = _lowpass(rng.normal(0.0, 1.0, n).astype(np.float32), win=4) * np.exp(-t * 28.0)
    return 0.45 * body + 0.55 * noise


def _hat(dur=0.05, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = rng.normal(0.0, 1.0, n).astype(np.float32)
    w = w - np.roll(w, 1)
    return w * np.exp(-t * 68.0)


def _temat(klucz):
    """Temat muzyki ujęcia — plan w rozpisce (dane.temat_muzyki, kontrola_retencji: reset co ~45–90 s)."""
    return dane.temat_muzyki(klucz)


AKORDY = {
    "zapowiedz": [[45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 59], [40, 47, 52, 55]],  # Am - F - G - Em
    "hak":       [[45, 52, 60, 64], [43, 50, 59, 62], [41, 48, 57, 60], [40, 47, 55, 59]],  # Am7 - G - Fmaj7 - Em7
    "diner90":   [[48, 55, 60, 64], [45, 52, 60, 64], [41, 48, 57, 60], [43, 50, 59, 62]],  # C - Am - F - G
    "kryzys":    [[38, 45, 53, 56], [34, 41, 50, 53], [31, 38, 46, 50], [33, 40, 49, 52]],  # Dm - Bb - Gm - A
    "arena":     [[40, 47, 55, 59], [48, 55, 60, 64], [43, 50, 59, 62], [45, 52, 60, 64]],  # Em - C - G - Am
    "triumf_ai": [[48, 55, 60, 64], [43, 50, 59, 62], [45, 52, 60, 64], [41, 48, 57, 60]],  # C - G - Am - F
}


def _duck_drop(buf, t_center, dur=0.48):
    """Twarda przerwa / wyciszenie do zera tuż przed dramatycznym ciosem."""
    i0 = max(0, int((t_center - dur) * SR))
    i1 = min(len(buf), int(t_center * SR))
    if i1 <= i0 + 64:
        return
    fade = min(int(0.06 * SR), (i1 - i0) // 3)
    env = np.zeros(i1 - i0, dtype=np.float32)
    env[:fade] = np.linspace(1.0, 0.0, fade, dtype=np.float32)
    env[-fade:] = np.linspace(0.0, 1.0, fade, dtype=np.float32) * 0.25
    buf[i0:i1] *= env[:, None]


def _cisza(buf, t0, t1, wyjscie=0.08, wejscie=0.35):
    """Cała muzyka milknie od t0 do t1 (krótkie zejście przed t0, łagodny powrót po t1) — cisza przed puentą
    (ocena 16.12.2026: „brakuje chwil całkowitej ciszy przed kluczowymi puentami”)."""
    n = len(buf)
    a0, a1 = max(0, int((t0 - wyjscie) * SR)), max(0, int(t0 * SR))
    b0, b1 = min(n, int(t1 * SR)), min(n, int((t1 + wejscie) * SR))
    if a1 > a0:
        buf[a0:a1] *= np.linspace(1.0, 0.0, a1 - a0, dtype=np.float32)[:, None]
    buf[a1:b0] = 0.0
    if b1 > b0:
        buf[b0:b1] *= np.linspace(0.0, 1.0, b1 - b0, dtype=np.float32)[:, None] ** 2


def _szum(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n).astype(np.float32)


def generuj():
    dur = float(render.DUR)
    total_n = int(round(dur * SR))
    buf = np.zeros((total_n, 2), dtype=np.float32)

    # Grupuj sąsiednie ujęcia z tym samym tematem oraz flagą POWAGA
    bloki = []
    powaga_okna = []
    for i, (a, b, *_) in enumerate(render.SCENES):
        kl = render.KOL[i]
        tm = _temat(kl)
        is_pow = kl in dane.POWAGA
        if is_pow:
            powaga_okna.append((a, b))
        if bloki and bloki[-1][0] == tm and bloki[-1][3] == is_pow:
            bloki[-1][2] = b
        else:
            bloki.append([tm, a, b, is_pow])

    akt4_start = next((a for i, (a, *_) in enumerate(render.SCENES) if render.KOL[i] == "alex_zakup"), dur * 0.72)
    # ocena 16.12.2026: „gdy wybucha ChatGPT i wycena dobija do 3 bilionów $, muzyka w ogóle nie eskaluje… od 0:31 podkręć
    # energię podkładu do samego finału” — od chatgpt_100m do słowa „clock” w klamrze rośnie gęstość, jasność i poziom
    idx_map = {kl: idx for idx, kl in enumerate(render.KOL)}
    bud0 = render.SCENES[idx_map["chatgpt_100m"]][0]
    ik = idx_map["klamra_koniec"]
    stop = render.SCENES[ik][0] + sl("klamra_koniec", "clock") + 0.35  # muzyka urywa się po „clock”: zostaje tyknięcie

    def narastanie(t):
        return max(0.0, min(1.0, (t - bud0) / max(1.0, stop - bud0)))

    for bi, (tm, a, b, is_pow) in enumerate(bloki):
        chords = AKORDY[tm]
        bpm = {"zapowiedz": 128, "hak": 96, "diner90": 102, "kryzys": 66, "arena": 116, "triumf_ai": 118}[tm]
        beat = 60.0 / bpm
        bar = beat * 4.0
        t = a
        step = 0
        while t < b:
            ch = chords[(step // 4) % len(chords)]
            rem = min(bar, b - t + 0.30)

            if tm == "kryzys":
                if step % 4 == 0 and rem > 0.35:
                    pad_f = [_midi_hz(m) for m in ch]
                    _add(buf, _saw_pad(pad_f, rem, lp_win=48, warm=0.35), int(t * SR), pan=0.0, gain=0.09 if is_pow else 0.11)
                    _add(buf, _sub_drone(_midi_hz(ch[0] - 12), rem), int(t * SR), pan=0.0, gain=0.09 if is_pow else 0.11)
                # W POWAGA ZERO perkusji — wyłącznie nieliczne wysokie nuty fortepianu/dron
                if is_pow:
                    if step % 4 == 2:
                        _add(buf, _synth_pluck(_midi_hz(ch[2] + 12), beat * 1.6, bright=0.14),
                             int(t * SR), pan=-0.18, gain=0.06)
                else:
                    # Powolne napięte bicie serca w scenach kryzysów (bez marimby i bez hi-hatów!)
                    if step % 2 == 0:
                        _add(buf, _kick(0.22, f_end=34.0), int(t * SR), pan=0.0, gain=0.22)
                        _add(buf, _kick(0.16, f_end=34.0), int((t + beat * 0.42) * SR), pan=0.0, gain=0.13)
                        _add(buf, _saw_bass(_midi_hz(ch[0] - 12), beat * 1.2), int(t * SR), pan=0.0, gain=0.10)

            elif tm == "zapowiedz":
                _add(buf, _kick(), int(t * SR), pan=0.0, gain=0.45)
                if step % 2 == 1:
                    _add(buf, _snare(seed=step + bi), int(t * SR), pan=0.0, gain=0.26)
                _add(buf, _hat(0.04, seed=step + bi * 100), int((t + beat * 0.5) * SR), pan=0.22, gain=0.12)
                _add(buf, _saw_bass(_midi_hz(ch[0] - 12), beat * 0.75), int(t * SR), pan=-0.05, gain=0.28)
                for sub in range(2):
                    m = ch[(step * 2 + sub) % len(ch)] + 12
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.42, bright=0.72),
                         int((t + sub * beat * 0.5) * SR), pan=-0.35 if sub == 0 else 0.35, gain=0.20)

            elif tm == "hak":
                if step % 4 == 0 and rem > 0.35:
                    _add(buf, _saw_pad([_midi_hz(m) for m in ch], rem, lp_win=34, warm=0.4), int(t * SR), pan=0.0, gain=0.20)
                    _add(buf, _saw_bass(_midi_hz(ch[0] - 12), beat * 1.5), int(t * SR), pan=-0.1, gain=0.26)
                # Oszczędny zegarowy puls zamiast ciężkiego arpeggia
                _add(buf, _hat(0.024, seed=step + 7), int(t * SR), pan=0.2, gain=0.08)
                if step % 2 == 0:
                    m = ch[step % len(ch)] + 12
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.75, bright=0.38),
                         int(t * SR), pan=-0.22 if step % 4 == 0 else 0.22, gain=0.20)

            elif tm == "diner90":
                if step % 4 == 0 and rem > 0.35:
                    _add(buf, _rhodes_chord([_midi_hz(m) for m in ch], rem), int(t * SR), pan=0.0, gain=0.58)
                if step % 2 == 0:
                    _add(buf, _kick(0.15), int(t * SR), pan=0.0, gain=0.30)
                    _add(buf, _saw_bass(_midi_hz(ch[0] - 12), beat * 1.2), int(t * SR), pan=-0.08, gain=0.26)
                else:
                    _add(buf, _snare(0.10, seed=step + 19), int(t * SR), pan=0.08, gain=0.14)
                _add(buf, _hat(0.035, seed=step + 19), int((t + beat * 0.5) * SR), pan=-0.2, gain=0.08)

            elif tm == "arena":
                if step % 4 == 0 and rem > 0.35:
                    _add(buf, _saw_pad([_midi_hz(m) for m in ch], rem, lp_win=26, warm=0.35), int(t * SR), pan=0.0, gain=0.23)
                _add(buf, _kick(0.16), int(t * SR), pan=0.0, gain=0.35 if step % 2 == 0 else 0.18)
                if step % 2 == 1:
                    _add(buf, _snare(0.13, seed=step + 31), int(t * SR), pan=0.05, gain=0.22)
                _add(buf, _hat(0.04, seed=step + 31), int((t + beat * 0.5) * SR), pan=0.3, gain=0.09)
                for sub in range(2):
                    _add(buf, _saw_bass(_midi_hz(ch[0] - 12), beat * 0.45),
                         int((t + sub * beat * 0.5) * SR), pan=0.0, gain=0.26)
                    m = ch[(step + sub * 2) % len(ch)] + 12
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.42, bright=0.58),
                         int((t + sub * beat * 0.5) * SR), pan=-0.3 if sub == 0 else 0.3, gain=0.18)

            elif tm == "triumf_ai":
                # Narastająca intensywność od sypialni AlexNet aż po DGX-1 i $3T
                prog = max(0.0, min(1.0, (t - akt4_start) / max(10.0, dur - akt4_start)))
                nar = narastanie(t)
                drive = 0.85 + 0.35 * prog + 0.45 * nar
                if nar > 0:  # szesnastki hi-hatu i wysoki arpeggiator dochodzą w narastaniu
                    for q in range(4):
                        _add(buf, _hat(0.03, seed=step * 4 + q), int((t + q * beat * 0.25) * SR), pan=0.25 if q % 2 else -0.25,
                             gain=0.05 + 0.08 * nar)
                    m = ch[(step * 3) % len(ch)] + 24
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.3, bright=0.8), int((t + beat * 0.75) * SR), pan=0.4,
                         gain=0.12 * nar)
                if step % 4 == 0 and rem > 0.35:
                    _add(buf, _saw_pad([_midi_hz(m) for m in ch], rem, lp_win=18, warm=0.28),
                         int(t * SR), pan=0.0, gain=0.36 * drive)
                    _add(buf, _rhodes_chord([_midi_hz(m + 12) for m in ch], rem), int(t * SR), pan=0.0, gain=0.34 * drive)
                _add(buf, _kick(0.17), int(t * SR), pan=0.0, gain=0.38 * drive if step % 2 == 0 else 0.20 * drive)
                if step % 2 == 1:
                    _add(buf, _snare(0.14, seed=step + 71), int(t * SR), pan=0.0, gain=0.26 * drive)
                for sub in range(2):
                    _add(buf, _saw_bass(_midi_hz(ch[0] - 12), beat * 0.46),
                         int((t + sub * beat * 0.5) * SR), pan=-0.05, gain=0.28 * drive)
                    m = ch[(step + sub) % len(ch)] + (24 if (step + sub) % 4 == 3 else 12)
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.55, bright=0.68),
                         int((t + sub * beat * 0.5) * SR), pan=-0.35 if sub == 0 else 0.35, gain=0.20 * drive)

            t += beat
            step += 1

    # riser przed „trillion” (szum filtrowany w górę) — szczyt narastania
    isp = idx_map["splity_480"]
    t_tr = render.SCENES[isp][0] + sl("splity_480", "trillion")
    n_r = int(2.0 * SR)
    i_r = int((t_tr - 2.5) * SR)
    if i_r > 0:
        r = _szum(n_r, 5)
        env = np.linspace(0.0, 1.0, n_r, dtype=np.float32) ** 2
        r = np.diff(np.concatenate([[0.0], r])).astype(np.float32) * env  # górnoprzepustowo: jaśniej ku końcowi
        _add(buf, r, i_r, pan=0.0, gain=0.10)
    # cisze przed puentami (ocena 16.12.2026: „wytnij muzykę na 1 sekundę przed I'll kill you, przed pieczątką NO
    # i przed premierą ChatGPT”), krótsze oddechy przed „It hit” i „trillion”
    def chwila(kl, slowo, d=0.0):
        return render.SCENES[idx_map[kl]][0] + sl(kl, slowo) + d
    _cisza(buf, chwila("valentine_grozba", "I'll", -1.0), chwila("valentine_grozba", "you", 0.45))
    _cisza(buf, chwila("odmowa_powod", "no", -1.0), chwila("odmowa_powod", "no", 0.5))
    _cisza(buf, chwila("chatgpt_start", "launched", -1.0), chwila("chatgpt_start", "launched", 0.55), wejscie=0.6)
    _cisza(buf, chwila("tatuaz_placz", "It", -0.6), chwila("tatuaz_placz", "hit", 0.15), wejscie=0.2)
    _cisza(buf, t_tr - 0.5, t_tr, wejscie=0.02)
    # Twarde przerwy ciszy przed/na kluczowych wstrząsach (żeby mózg widza się ocknął!)
    for kl, word in (("hak_dym", "no"), ("nv1_mlot", "triangles"), ("bump_sec", "196"), ("krach_80", "80%")):
        if kl in idx_map:
            a_sc = render.SCENES[idx_map[kl]][0]
            _duck_drop(buf, a_sc + sl(kl, word), dur=0.48)
    if "zwolnienia_96" in idx_map:
        _duck_drop(buf, render.SCENES[idx_map["zwolnienia_96"]][0] + 0.55, dur=0.55)

    # Kontrolowana głośność z zachowaniem naturalnej dynamiki między stanami (kryzysy cichsze!), potem ściszenie pod
    # lektorem (Podręcznik → Dźwięk, zasada 5). Reżyser 16.12.2026: w filmie o Buffecie lektor był za cicho do muzyki
    # (pomiar docos/lektor_nad_muzyka.py: głos tylko 11,7 dB nad tłem, w najgorszych kwestiach 3–5 dB).
    rms = float(np.sqrt(np.mean(buf ** 2)) + 1e-9)
    target = 10.0 ** (MUZYKA_DB / 20.0)
    buf *= target / rms
    # narastanie poziomu w finale: do +5 dB przy „trillion” i w klamrze (pod lektorem i tak ściszone — zasada 5)
    tt = np.arange(total_n, dtype=np.float32) / SR
    nar = np.clip((tt - bud0) / max(1.0, stop - bud0), 0.0, 1.0)
    buf *= (10.0 ** (5.0 * nar / 20.0))[:, None]
    # ściszanie pod lektorem głębsze o tyle, o ile finał urósł: pod głosem poziom jak wcześniej, narastanie słychać w przerwach
    g = sciszanie(okna_glosu(render.SCENES), total_n, SR, POD_LEKTOREM_DB)
    f = (1.0 - g) / (1.0 - 10.0 ** (POD_LEKTOREM_DB / 20.0))
    buf *= (10.0 ** ((POD_LEKTOREM_DB - 5.0 * nar) * f / 20.0))[:, None]

    # wejście 0,25 s; koniec: ostre urwanie po „clock” (40 ms), potem cisza pod ostatnie tyknięcie zegara
    fi = min(int(0.25 * SR), total_n // 4)
    buf[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
    i_s = min(total_n, int(stop * SR))
    n_s = int(0.04 * SR)
    buf[i_s:i_s + n_s] *= np.linspace(1.0, 0.0, len(buf[i_s:i_s + n_s]), dtype=np.float32)[:, None]
    buf[i_s + n_s:] = 0.0
    buf = np.tanh(buf * 0.95) * 0.88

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
    print(f"OK muzyka: {out_m4a} ({dur:.1f} s, {out_m4a.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    generuj()
