r"""Lektor „You Wake Up in 1822 and Sell a Country That Doesn't Exist”: 28 kwestii klonem głosu autora, przepis teatru papierowego (Podręcznik → Lektor, zasady 2 i 8).

Nagrywanie (Chatterbox, Whisper, wznawianie) robi sprawdzony skrypt z filmu o NVIDII; tu są tylko kwestie i wymowa tego filmu. Kwestie idą w całości,
także te, które w obrazie dzielą się na kilka ujęć (dane.CZESCI): głos płynie przez cięcia, a układa go na osi glos.py.
Na PC uruchamia to output/kraj-1822/pc/1_nagraj_lektora.bat; `python lektor_en.py tekst` wypisuje tekst mówiony bez nagrywania.
Wynik: output/kraj-1822/lektor_en/<kwestia>.wav + .json. Nagrania nie idą do repo (głos autora).
"""
import importlib.util
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(REPO / "docs/filmy/kraj-1822/ujecia"))
import dane as _dane  # noqa: E402

KWESTIE = dict(_dane._T)
# tekst mówiony, gdy ma być inny niż w scenariuszu: liczby słowami, nazwy tak, jak się je wymawia (Lektor, zasada 10)
SLOWNIE = {"1822": "eighteen twenty two"}
WYMOWA = []  # po odsłuchu, np. ("Edinburgh", "Edinbruh"); potem usunąć podejscia/<kwestia>.* i nagrać tylko tę kwestię

rozpiska = types.ModuleType("dane")  # to, czego skrypt nagrywania potrzebuje z rozpiski
rozpiska.JEZYK, rozpiska.LEKTOR, rozpiska.SLOWNIE = "en", HERE / "lektor_en", SLOWNIE
rozpiska.kwestia = lambda d: d
rozpiska.ujecia = lambda: [(0, i, k, "", "", 0, "", t) for i, (k, t) in enumerate(KWESTIE.items(), 1)]
sys.modules["dane"] = rozpiska
_s = importlib.util.spec_from_file_location("lektor_nagrywanie", REPO / "output/nvidia/lektor_en.py")
L = importlib.util.module_from_spec(_s)
_s.loader.exec_module(L)
L.WYMOWA[:] = WYMOWA
L.AKTORSKIE.clear()

if __name__ == "__main__":
    arg = sys.argv[1:]
    if arg == ["tekst"]:
        for k, t in KWESTIE.items():
            print(f"{k:11s} {L.mowiony(t)}")
    else:
        zle = [k for k in arg if k not in KWESTIE]
        if zle:
            sys.exit(f"nie ma takiej kwestii: {', '.join(zle)}; są: {', '.join(KWESTIE)}")
        L.main(set(arg))
