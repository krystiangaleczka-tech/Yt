"""Plan filmu z oddechami w postaci czytanej przez scripts/kontrola_retencji.py (treść: ../szkice, oddechy: oddechy.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import oddechy as O  # noqa: E402

_os = O.os_planu()
O.B.plaska = lambda _kod: _os
globals().update(O.B.modul("d"))
