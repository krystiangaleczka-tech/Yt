"""Punkty lalki w danej chwili ujęcia — do celowania rękami (usta, oczy, barki, dłonie, długości ramienia).

  FILM=output/<film> [SZKIC=/scratch/szkic.py] [LALKI=uklad_wb] python3 punkty.py <klucz> <t> [nazwa=Warren] [u,v ...]

u,v — dodatkowe punkty arkusza głowy/korpusu do wypisania (np. 186,160 — policzek). Stałe punkty: oczy (137,124),
(171,122), usta (170,164). LALKI — moduł z funkcją lalka (domyślnie pierwszy uklad_*.py w katalogu filmu).
"""
import importlib
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _film  # noqa: E402

klucz, t = sys.argv[1], float(sys.argv[2])
nazwa = sys.argv[3] if len(sys.argv) > 3 else "Warren"
extra = [tuple(int(v) for v in a.split(",")) for a in sys.argv[4:]]
render, _ = _film.zaladuj()
mod = os.environ.get("LALKI") or sorted(p.stem for p in _film.FILM.glob("uklad_*.py"))[0]
K = importlib.import_module(mod)
r = lambda q: [round(v) for v in q]  # noqa: E731
orig = K.lalka


def spy(*a, **kw):
    s = orig(*a, **kw)
    if a[2] == nazwa and s is not None:
        pts = {"oczy": [r(s["punkt"](137, 124)), r(s["punkt"](171, 122))], "usta": r(s["punkt"](170, 164))}
        pts.update({f"{u},{v}": r(s["punkt"](u, v)) for u, v in extra})
        print(f"{nazwa}: x {round(s['x'])} flip {s['flip']:+.0f} p {s['p']:.4f} sc {s['sc']:.3f}", pts,
              "bark przod/tyl", r(s["bark_przod"]), r(s["bark_tyl"]), "L", [round(v, 1) for v in s["L"]],
              "dłoń przod/tyl", r(s["przod"]["dlon"]), r(s["tyl"]["dlon"]))
    return s


K.lalka = spy
_, a, b = _film.okno(render, klucz)
render.frame(min(a + t, b - 0.01))
