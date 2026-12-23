"""Kontrola ruchu filmu Nintendo: akcja od pierwszej klatki i brak spychania pod cięcie (Wytyczne 1.35).

  python3 -I kontrola_ruchu.py [klucz,klucz,…]   → docs/filmy/nintendo/kontrola_ruchu.md
"""
import json
import math
import os
import sys
from multiprocessing import Pool
from pathlib import Path

os.environ["SZKIC"] = "1"

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pracownia"))

import render as R  # noqa: E402

sys.path.append(str(HERE.parents[1] / "docs/filmy/nintendo/ujecia"))
from dane import POWAGA  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/nintendo/kontrola_ruchu.md"
PAMIEC = HERE / "kontrola_ruchu.json"
PROG_ZMIANY, PROG_CIECIA, START_MAX, CWIARTKA_MAX = 0.02, 0.25, 0.5, 2.0


def zmierz(i):
    a, b = R.SCENES[i][:2]
    n = math.ceil((b - a) * R.FPS - 1e-9)
    prev, d, zero, od0 = None, [], None, []
    for f in range(n):
        lt = min(f / R.FPS, b - a - 1e-3)
        arr = np.asarray(R.frame(a + lt).resize((160, 90), Image.BILINEAR)).astype(np.int16)
        if prev is not None:
            d.append(float((np.abs(arr - prev).max(axis=2) > 30).mean()))
            if f <= START_MAX * R.FPS:
                od0.append(float((np.abs(arr - zero).max(axis=2) > 30).mean()))
        else:
            zero = arr
        prev = arr
    return d, od0


def ocen(d, fps, od0=None):
    """Ruch w ćwiartkach i pierwsza zmiana. Scena poważna (dane.POWAGA) rusza powoli, więc zamiast skoku między sąsiednimi klatkami
    liczy się u niej zmiana od pierwszej klatki (od0), z tym samym progiem."""
    dd = [x if x < PROG_CIECIA else 0.0 for x in d]
    q = len(dd) / 4
    s = [sum(dd[int(j * q):int((j + 1) * q)]) for j in range(4)]
    pierwsza = next(((j + 1) / fps for j, x in enumerate(dd if od0 is None else od0) if x > PROG_ZMIANY), None)
    return s, pierwsza


def _zmierz(i):
    return R.KOL[i], zmierz(i)


def main(klucze=None):
    pam = json.loads(PAMIEC.read_text()) if PAMIEC.exists() else {}
    lista = [i for i, k in enumerate(R.KOL) if klucze is None or k in klucze]
    with Pool(int(os.environ.get("PROCESY", "3"))) as pool:
        for k, (d, od0) in pool.imap_unordered(_zmierz, lista):
            pam[k] = dict(d=d, fps=R.FPS, **({"od0": od0} if k in POWAGA else {}))
            print(f"{k} zmierzone", flush=True)
    PAMIEC.write_text(json.dumps(pam))
    lin, bledy, uwagi = [], 0, 0
    for i, k in enumerate(R.KOL):
        if k not in pam or k in R.WYCINEK:
            continue
        s, pierwsza = ocen(pam[k]["d"], pam[k]["fps"], pam[k].get("od0"))
        tot = sum(s) or 1.0
        z_kwestia = bool(R.SCENES[i][5])
        txt = []
        if pierwsza is None or pierwsza > START_MAX:
            bledy += 1
            txt.append(f"**błąd:** pierwsza zmiana w kadrze po {pierwsza if pierwsza is not None else '—'} s (najpóźniej {START_MAX} s)")
        if z_kwestia and s[3] > CWIARTKA_MAX * max(s[0], 1e-6):
            uwagi += 1
            txt.append(f"**uwaga:** ostatnia ćwiartka {s[3] / max(s[0], 1e-6):.1f}× pierwszej")
        start = f"{pierwsza:.2f}" if pierwsza is not None else "—"
        lin.append(f"| {i + 1} | {k} | " + " | ".join(f"{100 * x / tot:.0f}" for x in s) + f" | {start} | "
                   + ("; ".join(txt) if txt else "OK") + " |")
    RAPORT.write_text("# Kontrola ruchu — Nintendo\n\nWytyczne 1.35; skrypt `output/nintendo/kontrola_ruchu.py`. Ruch w ćwiartkach"
                      " ujęcia (% ruchu całego ujęcia, bez klatek cięć) i pierwsza zmiana w kadrze w sekundach. Sceny poważne (" + ", ".join(sorted(POWAGA)) + ") ruszają powoli: u nich liczy się zmiana od pierwszej klatki.\n\n"
                      f"Błędów: {bledy}. Uwag: {uwagi}.\n\n| # | ujęcie | 1. ćw. | 2. ćw. | 3. ćw. | 4. ćw. | pierwsza zmiana (s) | ocena |\n"
                      "|---|---|---|---|---|---|---|---|\n" + "\n".join(lin) + "\n", encoding="utf-8")
    print(f"błędów {bledy}, uwag {uwagi} → {RAPORT}")
    return bledy


if __name__ == "__main__":
    kl = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
    sys.exit(1 if main(kl) else 0)
