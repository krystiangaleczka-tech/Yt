"""Generator 3 miniatur YouTube (Test & Compare: A, B, C) dla filmu NVIDIA w stylu teatru papierowego 1280 × 720.

Zasady (Podręcznik → Publikacja i miniatury):
- maks. 3 mocne elementy na kadrze, czytelne w 320 × 180,
- maks. 3 słowa na miniaturze (różne od tytułu, bez powtarzania tytułu),
- brak istotnych napisów w prawym dolnym rogu (tam YouTube kładzie czas trwania filmu).

Użycie:
  python3 -I output/nvidia/miniatura.py   → output/nvidia/publikacja/miniatura_{A,B,C}.png + podglad_320.png
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pierwszy-cesarz"))

import papier  # noqa: E402
import scena as SW  # noqa: E402
import uklad_nv as K  # noqa: E402
import zestaw_nv as J  # noqa: E402
from papier import CX, CY, H, W, Stage  # noqa: E402

OUT = HERE / "publikacja"


def _naglowek(im, tekst, col_fg=J.NEON_ZIEL, col_bg=(16, 22, 34), obrys=J.ZLOTO):
    """Wyrazisty pasek 2–3 słów u góry kadru, czytelny nawet w 320 × 180."""
    d = ImageDraw.Draw(im)
    box = [130, 26, W - 130, 152]
    d.rounded_rectangle(box, radius=18, fill=col_bg, outline=obrys, width=8)
    J._txt(im, CX, 88, tekst, sz=78, fill=col_fg, stroke=4, sfill=(10, 14, 22))


def miniatura_a():
    """Wariant A: Zderzenie 2009 vs 2016 — mała karta pod stemplem DENIED vs Jensen ze świecącym DGX-1 · THEY SAID NO?!"""
    st = Stage(1.0, seed=901)
    SW.sc_detal_cuda(st, 1.0)
    SW.kam(st, 1.0, 901, CX, CY, 1.0)
    # Lewa strona: mała karta GTX 580 pod stemplem DENIED (oba w pełni czytelne)
    st.put(J.glow(J.CZERWIEN, 360), 310, 440, J.P.rekwizyty - 0.02, h=380, alpha=0.38, z=0.05)
    st.put(J.rek("karta_zielona", tekst="1 FREE GPU"), 310, 520, J.P.rekwizyty, h=185, rot=-6, z=0.15)
    st.put(J.rek("pieczatka", tekst="DENIED"), 320, 345, J.P.rekwizyty + 0.02, h=140, rot=-11, z=0.35)
    # Prawa strona: Jensen w kurtce ze świecącą skrzynią DGX-1 ($3T)
    st.put(J.glow(J.NEON_ZIEL, 440), 910, 420, J.P.rekwizyty - 0.02, h=460, alpha=0.45, z=0.05)
    K.lalka(st, 1.0, "jensen", "jensen", 780, h=470, y=735, flip=1, przod=54, tyl=20)
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1 · $3T"), 1020, 465, J.P.rekwizyty + 0.02, h=195, rot=5, z=0.4)
    SW.swiatlo(st, SW.stan(0), 1.0, dim=1.0)
    im = st.render()
    _naglowek(im, "THEY SAID NO?!", col_fg=(255, 240, 210), col_bg=(168, 32, 30), obrys=J.ZLOTO)
    return im


def miniatura_b():
    """Wariant B: 30 DAYS LEFT — gigantyczny czerwony zegar 30 DAYS i młody Jensen przy sejfie $3M."""
    st = Stage(1.0, seed=902)
    SW.sc_biuro08(st, 1.0, czerwien=0.75)
    SW.kam(st, 1.0, 902, CX, CY, 1.0)
    K.lalka(st, 1.0, "jensen_mlody", "jensen_mlody", 360, h=460, y=735, flip=1, przod=65, tyl=-10)
    st.put(J.rek("sejf_nv", tekst="$3M LEFT"), 690, 690, J.P.rekwizyty, h=300, anchor=(0.5, 1.0), z=0.2)
    st.put(J.rek("zegar_30", tekst="30 DAYS"), 955, 425, J.P.rekwizyty + 0.02, h=225, rot=7, z=0.35)
    SW.swiatlo(st, SW.stan(0), 1.0, dim=1.0)
    im = st.render()
    _naglowek(im, "ALMOST DEAD?!", col_fg=(255, 92, 78), col_bg=(18, 22, 34), obrys=J.CZERWIEN)
    return im


def miniatura_c():
    """Wariant C: TWO $500 CARDS — dwie świecące karty GTX 580 w sypialni w Toronto obok gigantycznego słupka $3T."""
    st = Stage(1.0, seed=903)
    SW.sc_sypialnia12(st, 1.0, topnieje=0.8)
    SW.kam(st, 1.0, 903, CX, CY, 1.0)
    st.put(J.glow(J.NEON_ZIEL, 440), 400, 460, J.P.rekwizyty - 0.02, h=440, alpha=0.45, z=0.05)
    st.put(J.rek("karta_zielona", tekst="GTX 580"), 380, 415, J.P.rekwizyty + 0.01, h=180, rot=-7, z=0.25)
    st.put(J.rek("karta_zielona", tekst="GTX 580"), 430, 565, J.P.rekwizyty + 0.02, h=180, rot=4, z=0.3)
    st.put(SW._slupek(260, 430, J.NEON_ZIEL, "", ""), 930, 690, J.P.rekwizyty + 0.01, h=430, anchor=(0.5, 1.0), z=0.25)
    SW.swiatlo(st, SW.stan(0), 1.0, dim=1.0)
    im = st.render()
    J._txt(im, 930, 460, "$3T", sz=96, fill=J.GRANAT, stroke=3, sfill=(235, 255, 225))
    J._txt(im, 930, 550, "AI BOOM", sz=42, fill=J.GRANAT)
    _naglowek(im, "TWO $500 CARDS", col_fg=J.NEON_ZIEL, col_bg=(14, 24, 38), obrys=J.NEON_ZIEL)
    return im


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    papier.Q = 1.0
    mA, mB, mC = miniatura_a(), miniatura_b(), miniatura_c()
    mA.save(OUT / "miniatura_A.png", optimize=True)
    mB.save(OUT / "miniatura_B.png", optimize=True)
    mC.save(OUT / "miniatura_C.png", optimize=True)
    # Arkusz porównawczy w rzeczywistym rozmiarze kafelka YouTube (320 × 180)
    grid = Image.new("RGB", (320 * 3 + 24, 180 + 40), (14, 16, 22))
    d = ImageDraw.Draw(grid)
    for idx, (lab, im) in enumerate([("A: THEY SAID NO?!", mA), ("B: 30 DAYS LEFT", mB), ("C: TWO $500 CARDS", mC)]):
        grid.paste(im.resize((320, 180), Image.LANCZOS), (idx * 332, 34))
        d.text((idx * 332 + 8, 8), lab, fill=(235, 242, 220))
    grid.save(OUT / "miniatury_test_compare_320.png", optimize=True)
    print("OK miniatury:", OUT / "miniatura_A.png", OUT / "miniatura_B.png", OUT / "miniatura_C.png")


if __name__ == "__main__":
    main()
