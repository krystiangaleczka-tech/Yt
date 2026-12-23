"""Surowiec dźwięku filmu o Nintendo: bank nagranych instrumentów, paczka efektów CC0 i drobne narzędzia miksu.

Reżyser 22.12.2026: „Nie dźwięk i muzykę rób samemu” — nie czekamy na paczkę od reżysera. Muzyka jest skomponowana tutaj
(muzyka_proba.py) i zagrana na nagranych instrumentach, efekty (efekty_wg_rysunku.py) składają się z nagrań na wolnej licencji, a tła, których
w nich nie ma (wiatr, morze, silnik), liczy efekty_wg_rysunku.py. Licencje stoją przy źródłach poniżej (MIT i CC0).

Surowiec leży poza repozytorium (`build/dzwiek_zrodla`, w .gitignore). Pierwsze użycie go przygotuje:
  sudo apt-get install -y fluidsynth musescore-general-soundfont sonic-pi-samples flite ffmpeg
  python3 output/nintendo/brzmienia.py            — pobiera paczkę efektów CC0 z rejestru npm i sprawdza, czy wszystko jest
"""
import hashlib
import io
import json
import os
import subprocess
import tarfile
import urllib.request
import uuid
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 48000
ZRODLA = Path(os.environ.get("DZWIEK_ZRODLA", HERE / "build/dzwiek_zrodla"))
PACZKA = ("https://registry.npmjs.org/@fastmotion/sfx/latest", "sfx")  # SFX Kit by Wyzowl, CC0 1.0
BANK = Path(os.environ.get("BANK", "/usr/share/sounds/sf3/MuseScore_General.sf3"))  # MuseScore General, MIT
SONIC = Path("/usr/share/sonic-pi/samples")  # próbki Sonic Pi, CC0


# ---------- źródła ----------

def przygotuj():
    """Pobiera paczkę efektów (same nagrania i licencja, bez uruchamiania czegokolwiek z paczki)."""
    cel = ZRODLA / PACZKA[1]
    if not (cel / "sounds.json").exists():
        with urllib.request.urlopen(PACZKA[0], timeout=60) as r:
            wydanie = json.load(r)
        with urllib.request.urlopen(wydanie["dist"]["tarball"], timeout=300) as r:
            dane = r.read()
        if hashlib.sha1(dane).hexdigest() != wydanie["dist"]["shasum"]:
            raise SystemExit("paczka efektów ma inną sumę kontrolną niż w rejestrze")
        cel.mkdir(parents=True, exist_ok=True)
        with tarfile.open(fileobj=io.BytesIO(dane)) as t:
            for m in t.getmembers():
                nazwa = m.name.removeprefix("package/")
                if m.isfile() and ".." not in nazwa and (nazwa.startswith("sounds/") or nazwa in ("sounds.json", "LICENSE-SOUNDS")):
                    p = cel / nazwa
                    p.parent.mkdir(parents=True, exist_ok=True)
                    p.write_bytes(t.extractfile(m).read())
    brak = [str(p) for p in (cel / "sounds.json", BANK, sonic("perc_door")) if not p.exists()]
    brak += [x for x in ("fluidsynth", "flite", "ffmpeg") if subprocess.run(["which", x], capture_output=True).returncode]
    if brak:
        raise SystemExit("Brakuje surowca dźwięku: " + ", ".join(brak) + "\n" + __doc__)


def sonic(nazwa):
    for kat in (SONIC, Path("/usr/share/sonic-pi/etc/samples"), Path("/usr/lib/sonic-pi/etc/samples")):
        if (kat / f"{nazwa}.flac").exists():
            return kat / f"{nazwa}.flac"
    return SONIC / f"{nazwa}.flac"


@lru_cache(None)
def wczytaj(sciezka):
    """Plik audio → stereo 48 kHz float32 (n, 2)."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(sciezka), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).reshape(-1, 2)


@lru_cache(None)
def _spis():
    d = json.loads((ZRODLA / PACZKA[1] / "sounds.json").read_text(encoding="utf-8"))
    return {s["id"]: s for s in d["sounds"]}


def nagranie(nazwa):
    """Efekt z paczki CC0 (nazwa bez katalogu) albo z próbek Sonic Pi („sp:perc_door”)."""
    if nazwa.startswith("sp:"):
        return wczytaj(sonic(nazwa[3:]))
    return wczytaj(ZRODLA / PACZKA[1] / _spis()[nazwa]["file"])


# ---------- instrumenty ----------

def midi(sciezka, sciezki, bpm):
    """Zapisuje plik MIDI. sciezki: lista (kanał, program, głośność, panorama, pogłos, nuty), nuty: (uderzenie, długość, wysokość, siła)."""
    def vlq(n):
        b = [n & 127]
        while n := n >> 7:
            b.append((n & 127) | 128)
        return bytes(reversed(b))

    def slad(zd):
        out, t0 = b"", 0
        for t, dane in sorted(zd, key=lambda z: (z[0], z[1][0] & 0xF0 != 0x80)):
            out += vlq(t - t0) + dane
            t0 = t
        out += b"\x00\xff\x2f\x00"
        return b"MTrk" + len(out).to_bytes(4, "big") + out

    PPQ = 960
    slady = [slad([(0, b"\xff\x51\x03" + round(60_000_000 / bpm).to_bytes(3, "big"))])]
    for kan, prog, gl, pan, pogl, nuty in sciezki:
        bank = 0
        if isinstance(prog, tuple):
            bank, prog = prog
        zd = [(0, bytes([0xB0 | kan, 0, bank])), (0, bytes([0xC0 | kan, prog])), (0, bytes([0xB0 | kan, 7, gl])),
              (0, bytes([0xB0 | kan, 10, int(64 + 63 * pan)])), (0, bytes([0xB0 | kan, 91, pogl]))]
        for u, dl, wys, sila in nuty:
            a = max(0, round(u * PPQ))
            b = max(a + 20, round((u + dl) * PPQ))
            zd += [(a, bytes([0x90 | kan, int(wys), int(np.clip(sila, 1, 127))])), (b, bytes([0x80 | kan, int(wys), 0]))]
        slady.append(slad(zd))
    Path(sciezka).write_bytes(b"MThd" + (6).to_bytes(4, "big") + (1).to_bytes(2, "big") + len(slady).to_bytes(2, "big") + PPQ.to_bytes(2, "big") + b"".join(slady))


def zagraj(sciezki, bpm, sek, sala=0.55, poglos=0.45):
    """Gra ścieżki na banku nagranych instrumentów: stereo (n, 2) o długości `sek`."""
    klucz = hashlib.sha1(repr((sciezki, round(bpm, 6), round(sek, 4), sala, poglos, BANK.name)).encode()).hexdigest()[:16]
    kat = HERE / "build/dzwiek_nuty"
    kat.mkdir(parents=True, exist_ok=True)
    wav = kat / f"{klucz}.wav"
    if not wav.exists():
        mid = kat / f"{klucz}.{uuid.uuid4().hex[:8]}.mid"
        midi(mid, sciezki, bpm)
        tmp = kat / f"{klucz}.{uuid.uuid4().hex[:8]}.part.wav"  # kilka procesów może grać to samo naraz
        subprocess.run(["fluidsynth", "-ni", "-q", "-F", str(tmp), "-T", "wav", "-O", "s24", "-r", str(SR), "-g", "0.6", "-C", "0", "-R", "1",
                        "-o", "synth.polyphony=512", "-o", f"synth.reverb.room-size={sala}", "-o", f"synth.reverb.level={poglos}",
                        "-o", "synth.reverb.damp=0.35", "-o", "synth.reverb.width=0.8", str(BANK), str(mid)], check=True, capture_output=True)
        os.replace(tmp, wav)
        mid.unlink()
    x = wczytaj(wav)
    n = int(round(sek * SR))
    return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n].copy()


# ---------- miks ----------

def db(x):
    return 10 ** (x / 20)


def filtr(x, lo=None, hi=None, zbocze=2):
    """Pasmo lo–hi (Hz), łagodne zbocza; liczone w całości w dziedzinie częstotliwości."""
    n = len(x)
    N = 1 << int(np.ceil(np.log2(max(2, n + 2048))))
    X = np.fft.rfft(x, N, axis=0)
    f = np.fft.rfftfreq(N, 1 / SR)
    g = np.ones_like(f)
    if lo:
        g *= 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * zbocze))
    if hi:
        g *= 1 / np.sqrt(1 + (f / hi) ** (2 * zbocze))
    return np.fft.irfft(X * (g[:, None] if x.ndim == 2 else g), N, axis=0)[:n].astype(np.float32)


def wazone(x):
    """Sygnał po ważeniu podobnym do K (jak w docos/lektor_nad_muzyka.py): bez dołu pod 80 Hz, +4 dB nad 1,5 kHz."""
    return filtr(x, 80, None) + 0.58 * filtr(x, 1500, None)


def rms_db(x):
    """Średnia głośność sygnału (ważona, dBFS), bez chwil ciszy."""
    m = wazone(x).mean(axis=1) if x.ndim == 2 else wazone(x)
    k = SR // 10
    p = np.square(m[: len(m) // k * k]).reshape(-1, k).mean(axis=1)
    if not len(p) or p.max() <= 0:
        return -120.0
    return float(10 * np.log10(p[p > p.max() * 1e-3].mean() + 1e-20))


def dodaj(buf, x, sek, glosnosc=0.0, pan=0.0):
    """Dodaje dźwięk (mono albo stereo) od sekundy `sek`; panorama −1…1, głośność w dB."""
    i = int(round(sek * SR))
    a, b = max(0, i), min(len(buf), i + len(x))
    if b <= a:
        return
    x = x[a - i:b - i]
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    kat = (pan + 1) * np.pi / 4
    buf[a:b] += x * np.array([np.cos(kat), np.sin(kat)], np.float32) * np.float32(np.sqrt(2) * db(glosnosc))


def zanik(x, wej=0.004, wyj=0.05):
    """Miękkie brzegi, żeby nic nie trzaskało."""
    x = np.array(x, np.float32)
    for n, s in ((int(wej * SR), 1), (int(wyj * SR), -1)):
        n = min(n, len(x) // 2)
        if n > 1:
            g = np.sin(np.linspace(0, np.pi / 2, n, dtype=np.float32)) ** 2
            g = g[:, None] if x.ndim == 2 else g
            if s > 0:
                x[:n] *= g
            else:
                x[-n:] *= g[::-1]
    return x


def predkosc(x, k):
    """Odtworzenie k razy szybciej (i tyle razy wyżej)."""
    if abs(k - 1) < 1e-4:
        return x
    n = max(2, int(len(x) / k))
    poz = np.arange(n) * k
    if x.ndim == 1:
        return np.interp(poz, np.arange(len(x)), x).astype(np.float32)
    return np.stack([np.interp(poz, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1).astype(np.float32)


@lru_cache(None)
def _sala(sek, jasnosc, seed):
    r = np.random.default_rng(seed)
    n = int(sek * SR)
    t = np.arange(n) / SR
    x = r.standard_normal((n, 2)) * np.exp(-6.9 * t / sek)[:, None]
    x[: int(0.012 * SR)] *= 0.2
    x = filtr(x.astype(np.float32), 180, jasnosc, 1)
    return x / np.sqrt(np.square(x).sum(axis=0)).max()


def poglos(x, sek=0.6, ile=-12.0, jasnosc=4500, seed=1):
    """Pogłos pomieszczenia: ogon `sek` sekund, głośność mokrego sygnału `ile` dB."""
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    ir = _sala(sek, jasnosc, seed)
    n = len(x) + len(ir)
    N = 1 << int(np.ceil(np.log2(n)))
    y = np.fft.irfft(np.fft.rfft(x, N, axis=0) * np.fft.rfft(ir, N, axis=0), N, axis=0)[:n].astype(np.float32)
    y *= db(ile)
    y[: len(x)] += x
    return y


def ogranicz(x, prog=0.89):
    """Łagodny ogranicznik szczytów: wyprzedza szczyt o 5 ms, wraca w 80 ms."""
    k = SR // 1000
    n = (len(x) + k - 1) // k
    szcz = np.abs(np.pad(x, ((0, n * k - len(x)), (0, 0)))).reshape(n, k, 2).max(axis=(1, 2))
    g = np.minimum(1, prog / np.maximum(szcz, 1e-9))
    g = np.minimum.reduce([np.roll(g, -i) for i in range(6)] + [np.roll(g, 1)])
    v, out, a = 1.0, np.empty(n), 1 - np.exp(-1 / 80)
    for i in range(n):
        v = g[i] if g[i] < v else v + (g[i] - v) * a
        out[i] = v
    return x * np.interp(np.arange(len(x)) / k, np.arange(n) + 0.5, out).astype(np.float32)[:, None]


def zapisz(nazwa, x):
    """dzwiek_proba/<nazwa>.m4a (i .wav obok w build, do szybkich podglądów)."""
    kat = HERE / "dzwiek_proba"
    kat.mkdir(exist_ok=True)
    wav = HERE / "build" / f"{nazwa}.wav"
    p = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", str(wav)],
                       input=x.astype("<f4").tobytes(), check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-c:a", "aac", "-b:a", "256k", str(kat / f"{nazwa}.m4a")], check=True)
    return p.returncode


if __name__ == "__main__":
    przygotuj()
    print(f"Surowiec dźwięku jest: {len(_spis())} efektów CC0, bank {BANK.name}, próbki Sonic Pi, flite.")
