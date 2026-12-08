"""Oryginalna muzyka do filmu NVIDIA „How Refusing One Free GPU Built a $3 Trillion Empire”.

Synteza w czystym numpy (44 100 Hz stereo → AAC .m4a 192 kbps przez ffmpeg).
6 własnych tematów Doliny Krzemowej (0 zapożyczeń z innych filmów):
  - zapowiedz : mocny elektroniczny puls 128 BPM na cięciach trailera,
  - hak       : chłodne arpeggio + subtelne tykanie zegara (motyw 30 DAYS),
  - diner90   : ciepłe elektryczne pianino / retro synth lat 90. (Denny's, Sequoia, Stanford),
  - kryzys    : oszczędny, głęboki niski dron + pojedyncze nuty bez perkusji (SCENY POWAŻNE — 0 gagów),
  - arena     : dynamiczny groove 1999–2006 (RIVA 128, IPO, GeForce, 3dfx, CUDA),
  - triumf_ai : narastający arpeggiator sieci neuronowej i świetlista koda DGX-1 / $3T.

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

SR = 44100
OUT_DIR = HERE / "dzwiek_en"


def _midi_hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def _env(n, a=0.01, d=0.12, sr=SR):
    t = np.arange(n, dtype=np.float32) / sr
    att = np.clip(t / max(1e-4, a), 0.0, 1.0)
    dec = np.exp(-t / max(1e-4, d))
    return att * dec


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
    w = (np.sin(ph) + bright * 0.45 * np.sin(2 * ph) + bright * 0.2 * np.sin(3 * ph))
    return w * _env(n, a=0.008, d=dur * 0.42)


def _synth_pad(freqs, dur):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = np.zeros(n, dtype=np.float32)
    for f in freqs:
        w += 0.5 * np.sin(2 * math.pi * f * t) + 0.25 * np.sin(2 * math.pi * (f * 1.003) * t + 0.7)
        w += 0.14 * np.sin(4 * math.pi * f * t)
    w /= max(1.0, len(freqs))
    fade = min(int(0.45 * SR), n // 3)
    env = np.ones(n, dtype=np.float32)
    if fade > 0:
        env[:fade] = np.linspace(0.0, 1.0, fade, dtype=np.float32)
        env[-fade:] = np.linspace(1.0, 0.0, fade, dtype=np.float32)
    return w * env


def _kick(dur=0.18):
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = 125.0 * np.exp(-t * 22.0) + 42.0
    ph = np.cumsum(2 * math.pi * f / SR)
    return np.sin(ph) * np.exp(-t * 16.0)


def _hat(dur=0.05, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n, dtype=np.float32) / SR
    w = rng.normal(0.0, 1.0, n).astype(np.float32)
    w = w - np.roll(w, 1)  # proste górnoprzepustowe brzmienie
    return w * np.exp(-t * 65.0)


def _temat(klucz):
    if klucz.startswith("zap_"):
        return "zapowiedz"
    if klucz in dane.POWAGA:
        return "kryzys"
    if klucz in ("kurtyna", "hak_email", "hak_dym", "hak_sypialnia", "hak_wykres", "hak_pytanie", "hak_most",
                 "powrot_2009", "hinton_cytat", "odmowa_powod", "hinton_studenci"):
        return "hak"
    if klucz in ("dennys_trojka", "dennys_nazwa", "dennys_wyjscie", "valentine_tel", "valentine_pitch",
                 "valentine_grozba", "priem_odchodzi", "stanford_buck", "stanford_haki", "buck_rekrutacja",
                 "tatuaz_100", "tatuaz_placz", "dennys_tabliczka"):
        return "diner90"
    if klucz in ("alex_zakup", "alex_prad", "alex_cuda", "alex_wygrana", "email_ai", "dally_cytat",
                 "dgx_budowa", "dgx_niesie", "dgx_ilya", "dgx_podpis", "splity_480", "klamra_koniec"):
        return "triumf_ai"
    return "arena"


# Progresje akordów (MIDI) dla każdego tematu
AKORDY = {
    "zapowiedz": [[45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 59], [40, 47, 52, 55]],  # Am - F - G - Em
    "hak":       [[45, 52, 60, 64], [43, 50, 59, 62], [41, 48, 57, 60], [40, 47, 55, 59]],  # Am7 - G - Fmaj7 - Em7
    "diner90":   [[48, 55, 60, 64], [45, 52, 60, 64], [41, 48, 57, 60], [43, 50, 59, 62]],  # C - Am - F - G (ciepły 90s)
    "kryzys":    [[38, 45, 53, 57], [34, 41, 50, 53], [36, 43, 52, 55], [33, 40, 48, 52]],  # Dm - Bb - C - Am (poważny)
    "arena":     [[40, 47, 55, 59], [48, 55, 60, 64], [43, 50, 59, 62], [45, 52, 60, 64]],  # Em - C - G - Am (pęd)
    "triumf_ai": [[48, 55, 60, 64], [43, 50, 59, 62], [45, 52, 60, 64], [41, 48, 57, 60]],  # C - G - Am - F (triumf)
}


def generuj():
    dur = float(render.DUR)
    total_n = int(round(dur * SR))
    buf = np.zeros((total_n, 2), dtype=np.float32)

    # Grupuj sąsiednie ujęcia tego samego tematu w spójne frazy muzyczne
    bloki = []
    for i, (a, b, *_) in enumerate(render.SCENES):
        tm = _temat(render.KOL[i])
        if bloki and bloki[-1][0] == tm:
            bloki[-1][2] = b
        else:
            bloki.append([tm, a, b])

    for bi, (tm, a, b) in enumerate(bloki):
        chords = AKORDY[tm]
        bpm = {"zapowiedz": 128, "hak": 96, "diner90": 102, "kryzys": 66, "arena": 116, "triumf_ai": 114}[tm]
        beat = 60.0 / bpm
        bar = beat * 4.0
        t = a
        step = 0
        # Lekki nakład na granicy bloków dla płynnego przejścia
        while t < b:
            ch = chords[(step // 4) % len(chords)]
            rem = min(bar, b - t + 0.35)
            # Pad harmoniczny raz na takt
            if step % 4 == 0 and rem > 0.4:
                pad_f = [_midi_hz(m) for m in ch]
                pad = _synth_pad(pad_f, rem)
                g_pad = 0.24 if tm == "kryzys" else (0.19 if tm == "triumf_ai" else 0.14)
                _add(buf, pad, int(t * SR), pan=0.0, gain=g_pad)
                # Głęboki bas na początku taktu
                bass = _synth_pluck(_midi_hz(ch[0] - 12), min(beat * 2.0, rem), bright=0.25)
                _add(buf, bass, int(t * SR), pan=-0.1, gain=0.22 if tm != "kryzys" else 0.18)

            # Rytm i arpeggio — ZERO perkusji w scenach poważnych (kryzys)!
            if tm == "kryzys":
                if step % 2 == 0:
                    note = ch[(step // 2) % len(ch)] + 12
                    _add(buf, _synth_pluck(_midi_hz(note), beat * 1.4, bright=0.18),
                         int(t * SR), pan=0.15 if step % 4 == 0 else -0.15, gain=0.12)
            elif tm == "zapowiedz":
                _add(buf, _kick(), int(t * SR), pan=0.0, gain=0.38)
                _add(buf, _hat(0.04, seed=step + bi * 100), int((t + beat * 0.5) * SR), pan=0.2, gain=0.10)
                for sub in range(2):
                    m = ch[(step * 2 + sub) % len(ch)] + 12
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.45, bright=0.65),
                         int((t + sub * beat * 0.5) * SR), pan=-0.35 if sub == 0 else 0.35, gain=0.18)
            elif tm == "hak":
                # Charakterystyczny puls arpeggio + subtelny tik zegara na 8-kach
                for sub in range(2):
                    m = ch[(step + sub) % len(ch)] + 12
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.55, bright=0.4),
                         int((t + sub * beat * 0.5) * SR), pan=-0.25 if sub == 0 else 0.25, gain=0.14)
                if step % 2 == 0:
                    _add(buf, _hat(0.025, seed=step + 7), int(t * SR), pan=0.15, gain=0.04)
            elif tm == "diner90":
                if step % 2 == 0:
                    _add(buf, _kick(0.14), int(t * SR), pan=0.0, gain=0.18)
                _add(buf, _hat(0.035, seed=step + 19), int((t + beat * 0.5) * SR), pan=-0.2, gain=0.05)
                m = ch[step % len(ch)] + 12
                _add(buf, _synth_pluck(_midi_hz(m), beat * 0.85, bright=0.35),
                     int(t * SR), pan=0.25 if step % 2 == 0 else -0.25, gain=0.15)
            elif tm == "arena":
                _add(buf, _kick(0.16), int(t * SR), pan=0.0, gain=0.26 if step % 2 == 0 else 0.14)
                _add(buf, _hat(0.04, seed=step + 31), int((t + beat * 0.5) * SR), pan=0.3, gain=0.07)
                for sub in range(2):
                    m = ch[(step + sub * 2) % len(ch)] + 12
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.45, bright=0.55),
                         int((t + sub * beat * 0.5) * SR), pan=-0.3 if sub == 0 else 0.3, gain=0.16)
            elif tm == "triumf_ai":
                # Inspirujący, narastający motyw sieci neuronowej i triumfu
                if step % 2 == 0:
                    _add(buf, _kick(0.17), int(t * SR), pan=0.0, gain=0.24)
                for sub in range(2):
                    m = ch[(step + sub) % len(ch)] + (24 if (step + sub) % 4 == 3 else 12)
                    _add(buf, _synth_pluck(_midi_hz(m), beat * 0.65, bright=0.6),
                         int((t + sub * beat * 0.5) * SR), pan=-0.35 if sub == 0 else 0.35, gain=0.17)
            t += beat
            step += 1

    # Delikatne wejście i wyciszenie końcowe (fade-in 0.25 s, fade-out 2.5 s)
    fi = min(int(0.25 * SR), total_n // 4)
    fo = min(int(2.5 * SR), total_n // 4)
    buf[:fi] *= np.linspace(0.0, 1.0, fi, dtype=np.float32)[:, None]
    buf[-fo:] *= np.linspace(1.0, 0.0, fo, dtype=np.float32)[:, None]

    # Normalizacja RMS na przyjemny, równy poziom pod lektora (~-19 dBFS, bez przesterów)
    rms = float(np.sqrt(np.mean(buf ** 2)) + 1e-9)
    target = 10.0 ** (-19.0 / 20.0)
    buf = np.tanh(buf * (target / rms) * 0.9) * 0.85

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
