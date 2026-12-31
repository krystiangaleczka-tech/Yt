"""Podgląd póz ręki w ujęciu, na sucho: python3 poza.py ujęcie lalka ręka czas [czas…] (czas rozpisany)."""
import sys

import film
import wspolne as C

C.SUCHO = []
orig = C.reka_ik


def ik(kto, bark, cel, lu, lf, znak):
    w = orig(kto, bark, cel, lu, lf, znak)
    if kto == sys.argv[2] and (znak > 0) == (sys.argv[3] == "P"):
        print(f"{t:.2f} bark {bark[0]:.0f},{bark[1]:.0f} dłoń {cel[0]:.0f},{cel[1]:.0f} łokieć {w[0][0]:.0f},{w[0][1]:.0f} zasięg {lu + lf:.0f} k={C.ZGIECIA[-1][2]:.2f} zew={C.ZGIECIA[-1][3]}")
    return w


C.reka_ik = ik
import ludzie
ludzie.reka_ik = ik
for a in sys.argv[4:]:
    t = float(a)
    film.UJ[sys.argv[1]][0](t)
