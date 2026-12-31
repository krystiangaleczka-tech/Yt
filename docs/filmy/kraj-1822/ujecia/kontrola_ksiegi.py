"""Kontrola ciągłości tą samą funkcją co aplikacja (studio_core.continuity); układ planu bierze z filmu o NVIDII."""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dane, ksiega  # noqa: E401,E402,F401  — ładowane pierwsze, więc moduł niżej widzi rozpiskę tego filmu

s = importlib.util.spec_from_file_location("kk", HERE.parents[1] / "nvidia/ujecia/kontrola_ksiegi.py")
kk = importlib.util.module_from_spec(s)
s.loader.exec_module(kk)
if __name__ == "__main__":
    sys.exit(kk.main())
