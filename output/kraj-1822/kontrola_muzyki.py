"""Kontrola muzyki bez słuchania: zgrzyty, akcenty na cięciach, czytelność melodii. Najpierw muzyka.py (zapisuje build/muzyka_nuty.json)."""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import muzyka as M  # noqa: E402
from kameralna import SKLAD  # noqa: E402
from orkiestra import INSTR, SR, wczytaj  # noqa: E402

NZ = "C C# D Eb E F F# G Ab A Bb B".split()
nz = lambda m: f"{NZ[m % 12]}{m // 12 - 1}"
S = [n for n in json.loads((HERE / "build/muzyka_nuty.json").read_text())]


def zgrzyty():
    """Pary brzmiące razem ≥ 0,2 s w odległości półtonu (także przez oktawę), w tym samym odcinku; krótkie instrumenty liczą się tylko wtedy, gdy uderzają razem."""
    L = []
    for o in dict.fromkeys(n[0] for n in S):
        N = [n for n in S if n[0] == o and n[1] not in ("timp", "timr")]
        for i, a in enumerate(N):
            for b in N[i + 1:]:
                d = abs(a[3] - b[3]) % 12
                if d not in (1, 11) or abs(a[3] - b[3]) > 25:
                    continue
                dl = lambda n: n[4] if n[1] in SKLAD or INSTR[n[1]][4] < 5 else min(n[4], 0.16)
                w = min(a[2] + dl(a), b[2] + dl(b)) - max(a[2], b[2])
                razem = abs(a[2] - b[2]) < 0.03
                if w >= 0.2 or (razem and w > 0.05):
                    L.append((round(max(a[2], b[2]), 2), o[4:], f"{a[1]} {nz(a[3])} × {b[1]} {nz(b[3])}", round(w, 2)))
    L.sort()
    return L


def ciecia():
    """Czy na cięciu coś się zaczyna (skok energii w oknie ±80 ms)."""
    a, _ = wczytaj(HERE / "build/muzyka.wav")
    m = np.abs(a).mean(1)
    k = SR // 50
    e = np.sqrt((m[: len(m) // k * k].reshape(-1, k) ** 2).mean(1)) + 1e-5
    w = []
    for u, t in M.P0.items():
        i = int(t * 50)
        if i < 8:
            continue
        w.append((u, 20 * np.log10(e[i - 1:i + 6].max() / e[i - 8:i - 2].mean())))
    return w


if __name__ == "__main__":
    Z = zgrzyty()
    print(len(Z), "zgrzytów")
    for z in Z:
        print("  ", *z)
    print("skok głośności na cięciu (dB):", " ".join(f"{u} {d:+.0f}" for u, d in ciecia()))
