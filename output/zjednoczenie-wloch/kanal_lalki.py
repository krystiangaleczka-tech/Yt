"""Lalki z trzech Shortsów kanału „Paper History” na przezroczystym tle — warstwy do banera (kanal_paper_history.py).

Każdy Shorts ma własny zestaw i własny papier.py (te same nazwy modułów), więc każdy film rysuje się w osobnym procesie:

  python3 -I kanal_lalki.py grunwald   → kanal/warstwy/grunwald_*.png  (rycerz polski i krzyżak na koniach)
  python3 -I kanal_lalki.py bialy-dom  → kanal/warstwy/bialy-dom_*.png (redcoat, żołnierz USA)
  python3 -I kanal_lalki.py zjednoczenie-wloch → kanal/warstwy/zjednoczenie-wloch_*.png (Garibaldi, król Wiktor Emanuel II)
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
FILM = sys.argv[1]
WORKTREE = HERE.parents[2] / FILM  # .claude/worktrees/<film>
KAT = WORKTREE / "output" / FILM
if FILM == "zjednoczenie-wloch":
    KAT = HERE
sys.path.insert(0, str(KAT))

import papier  # noqa: E402

papier.Q = 2.0  # 1440 × 2560 — lalki rysowane duże, baner je zmniejsza
from papier import Cam, Stage  # noqa: E402

MODULY = {"grunwald": ("scena_gr", "zestaw_gr"), "bialy-dom": ("scena_bd", "zestaw_bd"), "zjednoczenie-wloch": ("scena_it", "zestaw_it")}
S = __import__(MODULY[FILM][0])
J = __import__(MODULY[FILM][1])


def warstwa(rysuj):
    """Postać na przezroczystym płótnie (alfa wymnożona → zwykła), przycięta do papieru."""
    st = Stage(0.0, seed=5)
    st.cam = Cam(360, 640, 1.0, 0.8)
    st.dof = 0.0
    S.KWESTIA.update(klucz="kanal", start=0.0, dl=1.0, txt="x", slowa=None)
    rysuj(st)
    w, h = int(round(papier.W * papier.Q)), int(round(papier.H * papier.Q))
    st.ow, st.oh = w, h
    lay = np.zeros((h, w, 4), np.float32)
    for kind, p, z, g, it in st.ulozone():
        st._rysuj(lay, kind, p, g, it)
    lay = np.clip(lay, 0, 1)
    rgb = np.where(lay[..., 3:] > 1e-4, lay[..., :3] / np.maximum(lay[..., 3:], 1e-4), 0)
    im = Image.fromarray((np.dstack([rgb, lay[..., 3:]]) * 255 + 0.5).astype(np.uint8), "RGBA")
    return im.crop(im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())


def figury():
    if FILM == "grunwald":
        return {
            # rycerz polski na gniadym koniu z kopią, w prawo; krzyżak na siwym, w lewo
            "polak": lambda st: S.jezdziec(st, 0.0, "polak", 360, 1100, h=620, p=0.8, flip=1, masc="gniady",
                                           czaprak=(J.CZERWIEN, "orzel"), rece=(70, 25), trzyma=(J.rek("miecz"), 260, (0.5, 0.9), 0, True), shadow=None),
            "krzyzak": lambda st: S.jezdziec(st, 0.0, "krzyzak", 360, 1100, h=620, p=0.8, flip=-1, masc="siwy",
                                             czaprak=(J.BIEL, "krzyz"), rece=(70, 25), trzyma=(J.rek("miecz"), 260, (0.5, 0.9), 0, True), shadow=None),
        }
    if FILM == "bialy-dom":
        return {
            "redcoat": lambda st: S.lalka(st, 0.0, "redcoat", 360, 1150, h=900, p=0.8, flip=-1, rece=(10, 6),
                                          trzyma=(J.rek("muszkiet"), 600, (0.5, 0.62), 0, False), shadow=None),
            "jankes": lambda st: S.lalka(st, 0.0, "jankes", 360, 1150, h=900, p=0.8, flip=1, rece=(10, 6),
                                         trzyma=(J.rek("muszkiet"), 600, (0.5, 0.62), 0, False), shadow=None),
        }
    return {
        "garibaldi": lambda st: S.lalka(st, 0.0, "garibaldi", 360, 1150, h=900, p=0.8, flip=1, rece=(30, 10), shadow=None),
        "vittorio": lambda st: S.lalka(st, 0.0, "vittorio", 360, 1150, h=900, p=0.8, flip=-1, rece=(20, 8), shadow=None),
        "chlop_p": lambda st: S.lalka(st, 0.0, "chlop_p", 360, 1150, h=900, p=0.8, flip=1, rece=(20, 8), shadow=None),
    }


if __name__ == "__main__":
    out = HERE / "kanal" / "warstwy"
    out.mkdir(parents=True, exist_ok=True)
    for nazwa, rysuj in figury().items():
        im = warstwa(rysuj)
        im.save(out / f"{FILM}_{nazwa}.png")
        print(FILM, nazwa, im.size)
