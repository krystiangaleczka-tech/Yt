"""Muzyka filmu o Jobsie i Gatesie: gotowe utwory CC0 z paczki dzwieki/, układane pod montaż (Podręcznik → Dźwięk).

  python3 -I muzyka.py    → dzwiek_en/muzyka.m4a (cały film; głośność w Studio 0,8)

Kod niczego nie gra sam: wycina fragment utworu, ustawia głośność, ściszenie pod lektorem i cięcia.
Temat ujęcia: dane.temat_muzyki. Zmiana tematu na cięciu (0,12 s wyjścia, nowy wchodzi od mocnego uderzenia utworu).
"""
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/jobs-gates/ujecia"))
from dane import KRYZYS, POWAGA, RETENCJA, temat_muzyki  # noqa: E402
from lektor import os_filmu, sciszanie, sl  # noqa: E402

PACZKA = Path(os.environ.get("DZWIEKI", HERE / "dzwieki"))
WYNIK = HERE / "dzwiek_en"
SR = 48000
MUZYKA_DB = -21.5  # głośność (RMS) każdego tematu
POD_LEKTOREM = -10.5
WYJSCIE, WEJSCIE = 0.12, 0.01
STYL = {"syberia": -1.5, "kuchnia": -1.5, "awantura": 0.5}  # mała, zamierzona różnica nastroju
# temat → (utwór ze spisu, sekunda mocnego wejścia); temat, który wraca, ma kolejne wejścia
TEMATY = {
    "zapowiedz": ("Komiku - Action Introduction", [76.97]),
    "hak": ("Komiku - Face to face tension", [22.76]),
    "zaloty": ("John Bartmann - Du Nord Station Bustle", [0.76]),
    "awantura": ("John Bartmann - Secret Agent Rock", [16.27, 27.10]),
    "wlamanie": ("Komiku - We have to do something", [68.32]),
    "upadek": ("Komiku - Tension", [39.50]),
    "syberia": ("John Bartmann - Tender Moment", [0.78]),
    "umowa": ("Komiku - The Evil Plan", [0.20]),
    "hol": ("Komiku - Shopping List", [21.00]),
    "telefon": ("John Bartmann - Earning Happiness", [7.52]),
    "ratunek": ("Komiku - End of the trip", [63.22]),
    "scena": ("John Bartmann - Nova Serenade", [0.45]),
    "kuchnia": ("John Bartmann - Serial Killer", [1.63]),
}
# puenta gagu: muzyka schodzi o 9 dB na 0,6 s, żeby dźwięk gagu wybrzmiał (klucz: słowo, przesunięcie)
PRZYSTANEK = {
    "bas_fix": ("decimals", 0.7), "sea_ludzie": ("Jobs", 0.4), "sas_telewizor": ("taken", 0.6), "syb_winny": ("throw", 0.1),
    "pod_grozba": ("stop", 0.6), "next_prosba": ("programs", 0.2), "next_zajety": ("busy", 0.45), "next_odmowa": ("show", 0.05), "sal_kanapa": ("couple", -0.05),
    "sma_powod": ("public", 0.8), "app_telefon": ("swallowed", 0.0), "bos_buczenie": ("saving", -0.1), "bos_zero": ("lose", 0.0), "rek_pc": ("clumsy", -0.15),
    "pie_butelka": ("just", 0.0), "k_ale": ("added", 0.4),
}
# cisza dramatyczna (Podręcznik → Retencja): muzyka gaśnie po słowie i wraca na cięciu
CISZA = {"hak_pytanie": ("talk", 0.15), "syb_telefon": ("depressed", 0.0), "k_odp": ("wrong", 0.35)}


def wczytaj(plik):
    if not plik.exists():
        raise SystemExit(f"brak {plik} — odtwórz paczkę: python3 -I pobierz_dzwieki.py")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(plik), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def bloki(os_):
    """Ciągłe odcinki jednego tematu: [(temat, od, do)]."""
    out = []
    for k, t, d in os_:
        tm = temat_muzyki(k)
        if out and out[-1][0] == tm:
            out[-1][2] = t + d
        else:
            out.append([tm, t, t + d])
    return out


def obwiednia(os_, n):
    """Przystanki na gagach, cisze i mała różnica w scenach poważnych — w 100 Hz, potem rozciągnięte na próbki."""
    k = int(math.ceil(n / SR * 100)) + 1
    g = np.zeros(k)
    pocz = {kl: (t, d) for kl, t, d in os_}

    def dolek(a, b, db, zej, wej):
        x = np.arange(k) / 100
        g[:] = np.minimum(g, np.interp(x, [a - zej, a, b, b + wej], [0, db, db, 0]))
    for kl, (slowo, dt) in PRZYSTANEK.items():
        a = pocz[kl][0] + sl(kl, slowo) + dt
        dolek(a, min(a + 0.6, pocz[kl][0] + pocz[kl][1]), -9.0, 0.08, 0.5)
    for kl, (slowo, dt) in CISZA.items():
        assert kl in RETENCJA["cisza"], kl
        a, konc = pocz[kl][0] + sl(kl, slowo) + dt, pocz[kl][0] + pocz[kl][1]
        dolek(max(a, konc - 2.4), konc, -60.0, 0.45, 0.01)
    for kl, (t, d) in pocz.items():
        st = -1.5 if kl in POWAGA else 0.5 if kl in KRYZYS else 0.0
        if st:
            dolek(t, t + d, st, 0.3, 0.3) if st < 0 else None
    return np.interp(np.arange(n) * (100 / SR), np.arange(k), 10 ** (g / 20)).astype(np.float32)


def main():
    spis = {m["utwor"]: m for m in json.loads((HERE / "dzwieki_spis.json").read_text(encoding="utf-8"))["muzyka"]}
    os_, dur, okna = os_filmu()
    n = round(dur * SR)
    mix, ile = np.zeros((n, 2), np.float32), {}
    for tm, a, b in bloki(os_):
        utwor, wej = TEMATY[tm]
        nr = ile.get(tm, 0)
        ile[tm] = nr + 1
        x = wczytaj(PACZKA / spis[utwor]["plik"])
        s0, dl = int(wej[min(nr, len(wej) - 1)] * SR), round(b * SR) - round(a * SR)
        y = x[s0:s0 + dl]
        if len(y) < dl:
            raise SystemExit(f"{tm}: utwór {utwor} za krótki o {(dl - len(y)) / SR:.1f} s")
        rms = 10 * math.log10(float((y[SR // 2:-SR // 2] ** 2).mean()) + 1e-12)
        y = y * 10 ** ((MUZYKA_DB + STYL.get(tm, 0.0) - rms) / 20)
        w, o = int(WEJSCIE * SR), int((WYJSCIE if b < dur - 0.1 else 1.6) * SR)
        y[:w] *= np.linspace(0, 1, w, dtype=np.float32)[:, None]
        y[-o:] *= (np.linspace(1, 0, o, dtype=np.float32) ** 1.5)[:, None]
        i = round(a * SR)
        mix[i:i + dl] += y[:n - i]
        print(f"{a:6.1f}–{b:6.1f}  {tm:<10} {utwor} (od {wej[min(nr, len(wej) - 1)]:.1f} s, {MUZYKA_DB - rms:+.1f} dB)")
    mix *= (sciszanie(okna, n, SR, POD_LEKTOREM) * obwiednia(os_, n))[:, None]
    szczyt = float(np.abs(mix).max())
    if szczyt > 0.95:
        mix = np.tanh(mix / 0.95) * 0.95
    WYNIK.mkdir(exist_ok=True)
    zapisz(mix, WYNIK / "muzyka.m4a")
    print(f"muzyka.m4a: {n / SR:.2f} s, szczyt {szczyt:.2f}")


def zapisz(mix, plik, kbps=192):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "aac", "-b:a", f"{kbps}k",
                    "-movflags", "+faststart", str(plik)], input=mix.astype(np.float32).tobytes(), check=True)


if __name__ == "__main__":
    main()
