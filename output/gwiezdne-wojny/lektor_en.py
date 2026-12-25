r"""Lektor EN filmu „Star Wars Was Never Planned”: ten sam silnik co w NVIDII (klon głosu autora), nasze kwestie i wymowa.

  python -I output\gwiezdne-wojny\lektor_en.py [klucz …]      — uruchamiają go skrypty z pc\*.bat

Zmienne jak w output/nvidia/lektor_en.py (JEZYK, TEATR, ZIARNA, PROMPT, LEKTOR_OUT) oraz:
  EKSPRESJA=0.7   spokojniejsze czytanie: niższa „exaggeration” zwalnia sam głos, bez rozciągania nagrania w obróbce
Nagrania nie idą do repo (głos autora).
"""
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path[:0] = [str(REPO / "docs/filmy/gwiezdne-wojny/ujecia"), str(REPO / "docos")]
import dane  # noqa: E402,F401  (nasza rozpiska; silnik NVIDII bierze ją z sys.modules)

_s = importlib.util.spec_from_file_location("lektor_silnik", REPO / "output/nvidia/lektor_en.py")
L = importlib.util.module_from_spec(_s)
_s.loader.exec_module(L)

L.AKTORSKIE = {}
L.WYMOWA = [  # tekst mówiony; napisy na scenie zostają bez zmian. Do odsłuchania w próbie pięciu kwestii
    ("Iger", "Eiger"),  # „Eyegur” przed „writes” brzmiało jak „Igor” (recenzja 25.12.2026); „Eiger”, jak szczyt w Alpach, model zna
    ("Leigh", "Lee"),
    ("Hirsch", "Hersh"),
    ("Ladd", "Lad"),
]

if __name__ == "__main__":
    if os.environ.get("EKSPRESJA"):
        import lektor_studio
        lektor_studio.TEATR["exaggeration"] = float(os.environ["EKSPRESJA"])
    L.main(sys.argv[1:])
