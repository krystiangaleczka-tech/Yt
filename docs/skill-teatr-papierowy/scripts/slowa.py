"""Czasy słów kwestii ujęcia: długość T, po_kw i sekunda początku każdego słowa (tak, jak liczy je sl()).

  FILM=output/<film> [UJECIA=ujecia_a] python3 slowa.py <klucz>

Wynik wkleja się do notatki ujęcia: słowa-zaczepy wydarzeń z opisu rozpiski (»paying«, »decades«) dostają tu sekundy.
UJECIA — moduł z sl, po_kw i _slowa (w filmach teatru papierowego: ujecia_a).
"""
import importlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _film  # noqa: E402

klucz = sys.argv[1]
render, _ = _film.zaladuj()
A = importlib.import_module(os.environ.get("UJECIA", "ujecia_a"))
_, a, b = _film.okno(render, klucz)
ws = A._slowa(klucz)
print(f"T {b - a:.2f}  po_kw {A.po_kw(klucz):.2f}")
print(" ".join(f"{w}@{A.sl(klucz, w, ws[:j + 1].count(w)):.2f}" for j, w in enumerate(ws)))
