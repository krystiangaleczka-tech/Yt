"""Wspólne dla skryptów skilla: katalog filmu (FILM), brudnopis (SZKIC) i render z podmienionymi funkcjami ujęć.

  FILM  — katalog kodu filmu (np. output/warren-buffett); domyślnie bieżący katalog.
  SZKIC — opcjonalnie: plik brudnopisu z funkcjami s_<klucz>; podmieniają render.FNS (próba bez ruszania plików filmu).
Uwaga: render czyta pliki względnie, więc skrypt robi chdir do FILM — ścieżki wyjścia licz przed importem (bezwzględne).
"""
import importlib
import os
import sys
from pathlib import Path

FILM = Path(os.environ.get("FILM", ".")).resolve()
SZKIC = Path(os.environ["SZKIC"]).resolve() if os.environ.get("SZKIC") else None


def zaladuj():
    """Zwraca (render, szkic albo None) z FNS podmienionymi przez funkcje brudnopisu."""
    sys.path.insert(0, str(FILM))
    if SZKIC:
        sys.path.insert(1, str(SZKIC.parent))
    os.chdir(FILM)
    render = importlib.import_module("render")
    szkic = None
    if SZKIC:
        szkic = importlib.import_module(SZKIC.stem)
        for i, k in enumerate(render.KOL):
            f = getattr(szkic, "s_" + k, None)
            if f is not None:
                render.FNS[i] = f
    return render, szkic


def okno(render, klucz):
    """(a, b) — początek i koniec ujęcia w sekundach filmu."""
    i = render.KOL.index(klucz)
    a, b = render.SCENES[i][:2]
    return i, a, b
