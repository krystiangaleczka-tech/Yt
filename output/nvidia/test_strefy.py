"""Dowód celowym błędem dla stref bezpiecznych (Wytyczne 1.36, skill 07): kontrola układu musi zgłosić tabliczkę na
twarzy, napis przy krawędzi kadru i rekwizyt z kwestii wystający za kadr — a w poprawnym ułożeniu nie zgłosić niczego.
Druga część: napis na dekoracji (szyld, plakat) ucięty krawędzią kadru i zasłonięty postacią dłużej niż chwilę — dwa
błędy w ciągu klatek; ten sam szyld zasłonięty tylko na chwilę albo celowo (oprocz) i cały w kadrze — bez błędu.

  python3 -I output/nvidia/test_strefy.py   → kod 0, gdy kontrola łapie wszystkie celowe błędy i przepuszcza poprawne kadry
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


def szyld_klatka(t, z_bledem):
    """Klatka z dwoma szyldami na ścianie i postacią, która przed jednym z nich stoi (z błędem) albo przechodzi."""
    st = Stage(t, seed=1)
    st.T = 4.0
    u = K.uk(st, t)
    SW.kam(st, t, 1, 640, 360, 1.0, pf=P.lalki)
    szyld = Z0.tag("SALE", 60)
    sciana = P.lalki - 0.05
    if z_bledem:
        u.put("szyld przy krawędzi", szyld, 1268, 200, sciana, h=90, anchor=(0.5, 0.5), shadow=None)
        u.napis("szyld przy krawędzi", (0, 0, 1, 1), "SALE")
        u.put("szyld za postacią", szyld, 400, 560, sciana, h=90, anchor=(0.5, 0.5), shadow=None)
        u.napis("szyld za postacią", (0, 0, 1, 1), "SALE")
        u.lalka("Jensen", "jensen", 400, wejscie=False)  # stoi przed szyldem przez cały czas
    else:
        u.put("szyld w kadrze", szyld, 900, 200, sciana, h=90, anchor=(0.5, 0.5), shadow=None)
        u.napis("szyld w kadrze", (0, 0, 1, 1), "SALE")
        u.put("szyld mijany", szyld, 400, 560, sciana, h=90, anchor=(0.5, 0.5), shadow=None)
        u.napis("szyld mijany", (0, 0, 1, 1), "SALE")
        u.put("szyld pod dłonią", szyld, 760, 560, sciana, h=90, anchor=(0.5, 0.5), shadow=None)
        u.napis("szyld pod dłonią", (0, 0, 1, 1), "SALE", oprocz=("Dally",))  # zasłania celowo
        x = 400 if 1.4 <= t <= 1.8 else 1500 if t > 1.8 else -200  # przechodzi przed szyldem w 0,4 s
        u.lalka("Jensen", "jensen", x, wejscie=False)
        u.lalka("Dally", "jensen", 760, wejscie=False)
    wyn = U.kontrola(st)[0]
    return {o: (ok, w) for o, ok, w in wyn}, list(u.pominiete)


def szyldy(z_bledem):
    """Ciąg klatek co 0,2 s (1,0–3,0 s); wynik: opis → [klatek z błędem, sprawdzonych], pominięte."""
    U._NAPIS_STAN.clear()
    wynik, pom = {}, set()
    for i in range(11):
        w, p = szyld_klatka(1.0 + 0.2 * i, z_bledem)
        for o, (ok, _) in w.items():
            z = wynik.setdefault(o, [0, 0])
            z[1] += 1
            z[0] += not ok
        pom |= {o for o, _ in p}
    return wynik, pom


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
    sz_zle, _ = szyldy(True)
    sz_dobre, _ = szyldy(False)
    for nazwa, w in (("z błędem", sz_zle), ("poprawne", sz_dobre)):
        print(f"— szyldy {nazwa}:")
        for o, (b, n) in w.items():
            if "napis" in o:
                print(f"   {o}: błąd w {b} z {n} klatek")
    ocz = ["szyld przy krawędzi: napis „SALE” cały i odsłonięty", "szyld za postacią: napis „SALE” cały i odsłonięty"]
    sz_zlapane = all(o in sz_zle and sz_zle[o][0] > 0 for o in ocz)
    sz_czysto = all(b == 0 for o, (b, _) in sz_dobre.items() if "napis" in o) and all(
        o in sz_dobre and sz_dobre[o][1] > 0 for o in ("szyld w kadrze: napis „SALE” cały i odsłonięty",
                                                       "szyld mijany: napis „SALE” cały i odsłonięty",
                                                       "szyld pod dłonią: napis „SALE” cały i odsłonięty"))
    print("kontrola łapie napis ucięty i zasłonięty:", "TAK" if sz_zlapane else "NIE")
    print("szyld mijany na chwilę, zasłonięty celowo i cały — bez błędów:", "TAK" if sz_czysto else "NIE")
    sys.exit(0 if zlapane and czysto and sz_zlapane and sz_czysto else 1)


if __name__ == "__main__":
    main()
