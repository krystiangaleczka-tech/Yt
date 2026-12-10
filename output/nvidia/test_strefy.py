"""Dowód celowym błędem dla stref bezpiecznych (Wytyczne 1.36, skill 07): kontrola układu musi zgłosić tabliczkę na
twarzy, napis przy krawędzi kadru i rekwizyt z kwestii wystający za kadr — a w poprawnym ułożeniu nie zgłosić niczego.

  python3 -I output/nvidia/test_strefy.py   → kod 0, gdy kontrola łapie wszystkie trzy błędy i przepuszcza poprawny kadr
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402,F401  (ścieżki i silnik filmu)
import scena as SW  # noqa: E402
import uklad as U  # noqa: E402
import uklad_nv as K  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_nv as J  # noqa: E402
from papier import Stage  # noqa: E402

P = SW.P


def klatka(z_bledem):
    t = 1.0
    st = Stage(t, seed=1)
    st.T = 4.0
    u = K.uk(st, t)
    SW.kam(st, t, 1, 640, 360, 1.0, pf=P.lalki)
    szk = u.lalka("Jensen", "jensen", 520, 330, wejscie=False)
    tab = Z0.tag("NO", 40)
    rek = J.rek("pieczatka", tekst="DENIED")
    pr_ = P.rekwizyty
    if z_bledem:
        gx, gy = szk["punkt_g"](152, 120)
        with u.tekst("tabliczka na twarzy", pr_):
            st.put(tab, gx, gy, pr_, h=60, anchor=(0.5, 0.5), shadow=None)
        with u.tekst("napis przy krawędzi", pr_):
            st.put(tab, 40, 640, pr_, h=60, anchor=(0.5, 0.5), shadow=None)
        u.put("pieczątka", rek, 1262, 380, P.lalki + 0.02, "rzecz", h=140, anchor=(0.5, 0.5), shadow=None)
    else:
        with u.tekst("tabliczka", pr_):
            st.put(tab, 900, 160, pr_, h=60, anchor=(0.5, 0.5), shadow=None)
        u.put("pieczątka", rek, 900, 420, P.lalki + 0.02, "rzecz", h=140, anchor=(0.5, 0.5), shadow=None)
    u.w_kadrze("pieczątka")
    return {o: (ok, w) for o, ok, w in U.kontrola(st)[0]}


def main():
    zle = klatka(True)
    dobre = klatka(False)
    for nazwa, w in (("z błędem", zle), ("poprawny", dobre)):
        print(f"— kadr {nazwa}:")
        for o, (ok, v) in w.items():
            print(f"   {'OK ' if ok else 'BŁĄD'} {o}: {v}")
    oczekiwane = ["Jensen: twarz odsłonięta", "napis przy krawędzi: tekst w strefie", "pieczątka: rekwizyt z kwestii w kadrze"]
    zlapane = all(not zle[o][0] for o in oczekiwane if o in zle) and all(o in zle for o in oczekiwane)
    czysto = all(ok for ok, _ in dobre.values())
    print("kontrola łapie trzy celowe błędy:", "TAK" if zlapane else "NIE")
    print("poprawny kadr bez błędów:", "TAK" if czysto else "NIE")
    sys.exit(0 if zlapane and czysto else 1)


if __name__ == "__main__":
    main()
