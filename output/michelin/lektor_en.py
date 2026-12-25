r"""Lektor filmu o Brasie („He Quit the Michelin Guide. It Put Him Back.”, EN): kwestie z rozpiski (dane.py) czytane klonem
głosu autora przepisem teatru papierowego. Nagrywa ten sam kod co w filmie o NVIDII (output/nvidia/lektor_en.py: jedno
podejście na kwestię, Whisper sprawdza, obróbka studyjna --teatr); tu są tylko rozpiska i wymowa tego filmu.
Na PC uruchamia go output/michelin/pc/1_nagraj_lektora.bat.

wynik: output/michelin/lektor_en/<klucz>.wav + <klucz>.json; podejścia w lektor_en/podejscia/ (poza repo: głos autora)
  python3 -I lektor_en.py --tekst   → sam tekst mówiony wszystkich kwestii (bez nagrywania)
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "docs/filmy/michelin/ujecia"))
import dane  # noqa: E402  (przed kodem NVIDII, więc nagrywa kwestie tego filmu do lektor_en tego filmu)

_spec = importlib.util.spec_from_file_location("lektor_wspolny", REPO / "output/nvidia/lektor_en.py")
W = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(W)

# Bras: w Aveyron z „s” na końcu, [bʁas] (fr.wikipedia); „Bras” po angielsku model przeczytałby jak „biustonosze”
# „Michelin”, „Sébastien” i „André” zostają w zwykłej pisowni (Podręcznik → Lektor: zapisy fonetyczne model czytał gorzej)
W.WYMOWA = [("Bras", "Brass")]
W.KWOTA_PRZYMIOTNIK = set()
W.SLOWNIE_POMIN = set()
W.AKTORSKIE = {}

if __name__ == "__main__":
    if sys.argv[1:] == ["--tekst"]:
        for u in dane.ujecia():
            if dane.kwestia(u[7]):
                print(f"{u[2]:16} {W.mowiony(dane.kwestia(u[7]))}")
        sys.exit()
    W.main(set(sys.argv[1:]))
