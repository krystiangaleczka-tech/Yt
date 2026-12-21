"""Paczka na drugi komputer (reżyser 3.12.2026: „chcę lektora i film wyrenderować później po wszystkich poprawkach na innym PC
… zrób mi paczkę w zipie”): kod filmu, silnik, rozpiska, obróbka lektora, próbka głosu i skrypty .bat w ścieżkach jak w repo.

  python3 -I output/warren-buffett/paczka_pc.py [plik.zip]   — domyślnie output/warren-buffett/build/warren-buffett_pc.zip
"""
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
GLOWNY = Path("/Users/krystiangaleczka/Documents/YT")  # próbka głosu leży tylko w głównym katalogu (poza gitem)
PLIKI = (
    [p for p in HERE.glob("*.py") if p.name not in ("na_zywo.py", "studio_film.py", "paczka_pc.py")]
    + sorted((HERE / "pc").glob("*"))
    + [REPO / "output/pierwszy-cesarz/papier.py", REPO / "output/pierwszy-cesarz/zestaw.py"]
    + sorted((REPO / "output/imperium-papierowe/assets").glob("*.png"))
    + [REPO / "docs/filmy/warren-buffett/ujecia/dane.py", REPO / "docs/filmy/warren-buffett/ujecia/ksiega.py"]
    + [REPO / "docos/lektor_studio.py", REPO / "docos/uciecia_lektora.py", REPO / "requirements-enhance.txt"]
    + sorted((REPO / "pilot/fonts").glob("*"))
)
PROBKA = GLOWNY / "pilot/assets/ref_en_teatr_nizej_0.25pt.wav"


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "build/warren-buffett_pc.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in PLIKI:
            z.write(p.resolve(), p.relative_to(REPO).as_posix())
        z.write(PROBKA, "pilot/assets/" + PROBKA.name)
        z.write(HERE / "pc/CZYTAJ.txt", "CZYTAJ.txt")
    print(out, f"{out.stat().st_size / 1e6:.1f} MB, plików: {len(PLIKI) + 2}")


if __name__ == "__main__":
    main()
