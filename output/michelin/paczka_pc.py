"""Paczka na PC reżysera dla filmu o Brasie: kod filmu, silnik, rozpiska, spis nagrań, lektor i skrypty .bat.

  python3 -I output/michelin/paczka_pc.py [plik.zip]   — domyślnie output/michelin/build/bras_pc.zip
"""
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
GLOWNY = Path("/Users/krystiangaleczka/Documents/YT")
PLIKI = (
    [p for p in HERE.glob("*.py") if p.name not in ("na_zywo.py", "studio_film.py", "paczka_pc.py", "miniatura.py") and not p.name.startswith("kontrola_")]
    + sorted((HERE / "miejsca").glob("*.py")) + sorted((HERE / "pc").glob("*"))
    + sorted((REPO / "output/pracownia").glob("*.py")) + [REPO / "output/nvidia/lektor_en.py"]
    + [REPO / "output/pierwszy-cesarz/papier.py", REPO / "output/pierwszy-cesarz/zestaw.py"]
    + [REPO / "docs/filmy/michelin/ujecia/dane.py", REPO / "docs/filmy/michelin/plan.py", REPO / "docs/filmy/michelin/paczka_dzwiekow.json"]
    + [REPO / "docos/lektor_studio.py", REPO / "docos/uciecia_lektora.py", REPO / "docos/pauzy_lektora.py", REPO / "requirements-enhance.txt"]
)
ASSETS_DIR = REPO / "output/imperium-papierowe/assets"
if not ASSETS_DIR.exists():
    ASSETS_DIR = GLOWNY / "output/imperium-papierowe/assets"
FONTS_DIR = REPO / "pilot/fonts"
if not FONTS_DIR.exists():
    FONTS_DIR = GLOWNY / "pilot/fonts"
PROBKA = GLOWNY / "pilot/assets/ref_en_teatr_nizej_0.25pt.wav"


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "build/bras_pc.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    ile = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in PLIKI:
            if p.exists():
                z.write(p.resolve(), p.relative_to(REPO).as_posix())
                ile += 1
        for p in sorted(ASSETS_DIR.glob("*.png")):
            z.write(p.resolve(), "output/imperium-papierowe/assets/" + p.name)
            ile += 1
        for p in sorted(FONTS_DIR.glob("*")):
            z.write(p.resolve(), "pilot/fonts/" + p.name)
            ile += 1
        if PROBKA.exists():
            z.write(PROBKA, "pilot/assets/" + PROBKA.name)
            ile += 1
        z.write(HERE / "pc/CZYTAJ.txt", "CZYTAJ.txt")
        ile += 1
    print(out, f"{out.stat().st_size / 1e6:.1f} MB, plików: {ile}")


if __name__ == "__main__":
    main()
