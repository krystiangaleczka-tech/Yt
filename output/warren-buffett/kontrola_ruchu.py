"""Kontrola ruchu: czy akcja zaczyna się od pierwszej klatki i czy nie jest zepchnięta pod cięcie (Wytyczne 1.35).

Reżyser 4.12.2026 („Joulupukki”): „prawie w każdym ujęciu na początku się mało dzieje i im bliżej końca, tym bardziej
przyspiesza, aż na 0,5 s przed końcem dzieje się kilka akcji albo jedna bardzo szybko”. Pomiar: każda klatka ujęcia
(render.FPS) pomniejszona do 160×90, udział pikseli, które zmieniły się względem poprzedniej klatki o > 30 poziomów;
klatki cięć kamery (> 25 % pikseli naraz) się nie liczą — cięcie to nie akcja.

- **błąd**: pierwsza zmiana w kadrze (> 2 % pikseli) później niż 0,5 s od początku ujęcia;
- **uwaga**: w ujęciu z kwestią ostatnia ćwiartka ma ponad 2 razy więcej ruchu niż pierwsza (akcja spychana pod cięcie).

  python3 -I kontrola_ruchu.py [klucz,klucz,…]   → docs/filmy/warren-buffett/kontrola_ruchu.md, kod wyjścia 1 przy błędach
Wyniki ujęć trzyma `kontrola_ruchu.json` obok skryptu: bez kluczy liczy cały film, z kluczami tylko te ujęcia.
Zawsze szkic (SZKIC=1: 640 × 360, 12 kl./s): próg zmiany zależy od kroku między klatkami — pomiar przy 24 kl./s daje
o połowę mniejsze różnice i nie da się go porównać z innym. PROCESY=n (domyślnie 3) — ujęcia liczone równolegle.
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

import render as R  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/warren-buffett/kontrola_ruchu.md"
PAMIEC = HERE / "kontrola_ruchu.json"
PROG_ZMIANY, PROG_CIECIA, START_MAX, CWIARTKA_MAX = 0.02, 0.25, 0.5, 2.0


def zmierz(i):
    """Udział zmienionych pikseli między kolejnymi klatkami ujęcia i."""
    a, b = R.SCENES[i][:2]
    n = math.ceil((b - a) * R.FPS - 1e-9)
    prev, d = None, []
    for f in range(n):
        lt = min(f / R.FPS, b - a - 1e-3)
        arr = np.asarray(R.frame(a + lt).resize((160, 90), Image.BILINEAR)).astype(np.int16)
        if prev is not None:
            d.append(float((np.abs(arr - prev).max(axis=2) > 30).mean()))
        prev = arr
    return d


def ocen(d, fps):
    dd = [x if x < PROG_CIECIA else 0.0 for x in d]
    q = len(dd) / 4
    s = [sum(dd[int(j * q):int((j + 1) * q)]) for j in range(4)]
    pierwsza = next(((j + 1) / fps for j, x in enumerate(dd) if x > PROG_ZMIANY), None)
    return s, pierwsza


def _zmierz(i):
    return R.KOL[i], zmierz(i)


def main(klucze=None):
    pam = json.loads(PAMIEC.read_text()) if PAMIEC.exists() else {}
    lista = [i for i, k in enumerate(R.KOL) if klucze is None or k in klucze]
    with Pool(int(os.environ.get("PROCESY", "3"))) as pool:
        for k, d in pool.imap_unordered(_zmierz, lista):
            pam[k] = dict(d=d, fps=R.FPS)
            print(f"{k} zmierzone", flush=True)
    PAMIEC.write_text(json.dumps(pam))
    lin, bledy, uwagi = [], 0, 0
    for i, k in enumerate(R.KOL):
        if k not in pam or k in R.WYCINEK:
            continue
        s, pierwsza = ocen(pam[k]["d"], pam[k]["fps"])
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
    RAPORT.write_text("# Kontrola ruchu — Warren Buffett\n\nWytyczne 1.35; skrypt `output/warren-buffett/kontrola_ruchu.py`. Ruch w ćwiartkach"
                      " ujęcia (% ruchu całego ujęcia, bez klatek cięć) i pierwsza zmiana w kadrze w sekundach.\n\n"
                      f"Błędów: {bledy}. Uwag: {uwagi}.\n\n| # | ujęcie | 1. ćw. | 2. ćw. | 3. ćw. | 4. ćw. | pierwsza zmiana (s) | ocena |\n"
                      "|---|---|---|---|---|---|---|---|\n" + "\n".join(lin) + "\n", encoding="utf-8")
    print(f"błędów {bledy}, uwag {uwagi} → {RAPORT}")
    return bledy


if __name__ == "__main__":
    kl = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
    sys.exit(1 if main(kl) else 0)
