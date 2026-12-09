"""Generator 3 miniatur YouTube (Test & Compare: A, B, C) dla filmu NVIDIA w stylu teatru papierowego 2.5D (v2).

Zasady (Podręcznik → Publikacja i miniatury):
- maks. 3 mocne elementy na kadrze, czytelne w 320 × 180,
- maks. 3 słowa na miniaturze (różne od tytułu, bez powtarzania tytułu),
- zero płaskich ramek HUD — wyłącznie wycinane papierowe tabliczki i scenografia 2.5D z rampą,
- brak istotnych napisów w prawym dolnym rogu (tam YouTube kładzie czas trwania filmu).

Użycie:
  python3 -I output/nvidia/miniatura.py   → output/nvidia/publikacja/miniatura_{A,B,C}.png + miniatury_test_compare_320.png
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
from papier import CX, CY, Stage  # noqa: E402

OUT = HERE / "publikacja"


def _naglowek_pap(st, tekst, styl="czerwony", x=CX, y=92, h=88):
    """Wycinana z gniecionego kartonu tabliczka tytułowa w układzie Stage (z cieniem i fakturą papieru)."""
    SW.tabliczka_akcent(st, tekst, x, y, styl=styl, h=h, p=J.P.rekwizyty + 0.03, z=0.45)


def miniatura_a():
    """Wariant A: OpenAI 2016 vs odmowa 2009 — Jensen z DGX-1, podbita karta DENIED · THEY SAID NO?!"""
    st = Stage(1.0, seed=901)
    st.T = 6.0
    SW.sc_openai16(st, 3.0, drzwi_k=0.75)
    SW.rampa(st)
    SW.kam(st, 3.0, 901, CX, CY, 1.0, pf=J.P.lalki, drift=0.0)
    # Lewa strona: odrzucona karta z 2009 z czerwoną pieczątką DENIED
    st.put(J.glow(), 310, 440, J.P.rekwizyty - 0.02, w=420, mode="add", alpha=0.35, shadow=None,
           tint=(1.0, 0.28, 0.25))
    st.put(J.rek("karta_zielona", tekst="1 FREE GPU"), 310, 505, J.P.rekwizyty, h=190, rot=-7,
           shadow=(6, 8, 10, 0.4), z=0.2)
    SW.tabliczka_akcent(st, "DENIED", 315, 345, styl="czerwony", h=74, rot=-10, p=J.P.rekwizyty + 0.02, z=0.35)
    # Prawa strona: Jensen w skórzanej kurtce ze skrzynią DGX-1
    st.put(J.glow(), 920, 430, J.P.rekwizyty - 0.02, w=480, mode="add", alpha=0.38, shadow=None,
           tint=(0.42, 1.0, 0.56))
    K.lalka(st, 3.0, "jensen", "jensen", 740, h=460, y=736, flip=1, przod=48, tyl=18)
    st.put(J.rek("skrzynia_dgx", tekst="DGX-1 · $3T"), 1035, 480, J.P.rekwizyty + 0.02, h=188, rot=4,
           shadow=(6, 8, 10, 0.42), z=0.4)
    _naglowek_pap(st, "THEY SAID NO?!", styl="czerwony")
    SW.swiatlo(st, SW.stan(0), 3.0, dim=1.0)
    return st.render()


def miniatura_b():
    """Wariant B: 30 DAYS LEFT — młody Jensen przy sejfie $3M i czerwonym zegarze 30 DAYS."""
    st = Stage(1.0, seed=902)
    st.T = 6.0
    SW.sc_biuro08(st, 3.0, czerwien=0.72)
    SW.rampa(st)
    SW.kam(st, 3.0, 902, CX, CY, 1.0, pf=J.P.lalki, drift=0.0)
    K.lalka(st, 3.0, "jensen_mlody", "jensen_o", 355, h=460, y=736, flip=1, przod=65, tyl=-10)
    st.put(J.rek("sejf_nv", tekst="$3M LEFT"), 695, 695, J.P.rekwizyty, h=305, anchor=(0.5, 1.0),
           shadow=(6, 9, 11, 0.42), z=0.2)
    st.put(J.rek("zegar_30", tekst="30 DAYS"), 965, 420, J.P.rekwizyty + 0.02, h=230, rot=6,
           shadow=(6, 9, 11, 0.42), z=0.35)
    _naglowek_pap(st, "30 DAYS LEFT", styl="czerwony")
    SW.swiatlo(st, SW.stan(0), 3.0, dim=1.0)
    return st.render()


def miniatura_c():
    """Wariant C: TWO $500 CARDS — dwie karty GTX 580 w sypialni Toronto 2012 i szmaragdowy słupek $3T."""
    st = Stage(1.0, seed=903)
    st.T = 6.0
    SW.sc_sypialnia12(st, 3.0, topnieje=0.75)
    SW.rampa(st)
    SW.kam(st, 3.0, 903, CX, CY, 1.0, pf=J.P.lalki, drift=0.0)
    st.put(J.glow(), 410, 470, J.P.rekwizyty - 0.02, w=480, mode="add", alpha=0.38, shadow=None,
           tint=(0.45, 1.0, 0.58))
    K.lalka(st, 3.0, "alex", "alex", 250, h=450, y=736, flip=1, przod=42, tyl=-14)
    st.put(J.rek("karta_zielona", tekst="GTX 580"), 510, 395, J.P.rekwizyty + 0.01, h=172, rot=-7,
           shadow=(5, 7, 9, 0.4), z=0.25)
    st.put(J.rek("karta_zielona", tekst="GTX 580"), 540, 545, J.P.rekwizyty + 0.02, h=172, rot=5,
           shadow=(5, 7, 9, 0.4), z=0.3)
    st.put(SW.slupek_pap(240, 420, J.NEON_ZIEL, "$3T", "AI BOOM"), 960, 695, J.P.rekwizyty + 0.01, h=420,
           anchor=(0.5, 1.0), shadow=(6, 9, 11, 0.42), z=0.25)
    _naglowek_pap(st, "TWO $500 CARDS", styl="zielony")
    SW.swiatlo(st, SW.stan(0), 3.0, dim=1.0)
    return st.render()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    papier.Q = 1.0
    mA, mB, mC = miniatura_a(), miniatura_b(), miniatura_c()
    mA.save(OUT / "miniatura_A.png", optimize=True)
    mB.save(OUT / "miniatura_B.png", optimize=True)
    mC.save(OUT / "miniatura_C.png", optimize=True)
    grid = Image.new("RGB", (320 * 3 + 24, 180 + 40), (14, 16, 22))
    d = ImageDraw.Draw(grid)
    for idx, (lab, im) in enumerate([("A: THEY SAID NO?!", mA), ("B: 30 DAYS LEFT", mB), ("C: TWO $500 CARDS", mC)]):
        grid.paste(im.resize((320, 180), Image.LANCZOS), (idx * 332, 34))
        d.text((idx * 332 + 8, 8), lab, fill=(235, 242, 220))
    grid.save(OUT / "miniatury_test_compare_320.png", optimize=True)
    print("OK miniatury:", OUT / "miniatura_A.png", OUT / "miniatura_B.png", OUT / "miniatura_C.png")


if __name__ == "__main__":
    main()
