"""Szkic A w postaci czytanej przez scripts/kontrola_retencji.py (treść: ../warianty.py i ../pula.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from buduj_szkice import modul  # noqa: E402

globals().update(modul("a"))
