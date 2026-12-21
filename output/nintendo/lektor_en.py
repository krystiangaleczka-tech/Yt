r"""Lektor „The Repairman Who Saved Nintendo” (EN, Paper Theatre): kwestie z rozpiski Nintendo czytane klonem głosu autora.

Silnik, sprawdzanie Whisperem i obróbka są te same co w NVIDII (output/nvidia/lektor_en.py); tu jest tylko rozpiska, wymowa
i katalog tego filmu. Na PC uruchamia go output/nintendo/pc/1_nagraj_lektora.bat.

  python -I output/nintendo/lektor_en.py [klucz …]     — nagrywa brakujące kwestie (przerwane nagrywanie wznawia się)
  python -I output/nintendo/lektor_en.py --pokaz       — wypisuje tekst mówiony, bez nagrywania
  python -I output/nintendo/lektor_en.py --slowa       — po nagraniu: czasy słów do <klucz>.slowa.json (faster-whisper)

Nagrania (.wav) nie idą do repo. Pliki .json z długościami i czasami słów idą: z nich rozpiska liczy ujęcia.
"""
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "docs/filmy/nintendo/ujecia"))
import dane  # noqa: E402  (musi być pierwsze: skrypty NVIDII zrobią `from dane import …` i dostaną tę rozpiskę)

# Wymowa: jedno słowo zamiast sylab z łącznikami (w NVIDII łączniki czytały się z pauzą). Do odsłuchu przez reżysera.
WYMOWA = [
    ("Gunpei", "Goonpay"),
    ("Yokoi's", "Yokoy's"),
    ("Yokoi", "Yokoy"),
    ("Segale", "Segahlee"),
    ("Ikegami", "Ikegahmee"),
]


def modul(nazwa):
    spec = importlib.util.spec_from_file_location(f"nvidia_{nazwa}", REPO / f"output/nvidia/{nazwa}.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    if Path(sys.modules["dane"].__file__) != Path(dane.__file__) or Path(m.LEKTOR) != Path(dane.LEKTOR):
        sys.exit("Skrypt lektora wziął rozpiskę innego filmu. Przerywam, żeby nie nagrać złych kwestii.")
    return m


def main(argv):
    os.environ.setdefault("AKTORSKIE", str(HERE / "lektor_aktorskie.json"))
    if argv[:1] == ["--slowa"]:
        return modul("slowa_lektora").main(set(argv[1:]))
    lektor = modul("lektor_en")
    lektor.WYMOWA = WYMOWA
    if argv[:1] == ["--pokaz"]:
        for u in dane.ujecia():
            if dane.kwestia(u[7]):
                print(f"{u[2]:<14} {lektor.mowiony(dane.kwestia(u[7]))}")
        return 0
    return lektor.main(set(argv))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
