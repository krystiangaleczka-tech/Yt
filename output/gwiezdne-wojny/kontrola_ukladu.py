"""Kontrola układu sceny (uklad.py) w klatkach ujęć filmu „Star Wars Was Never Planned” (Wytyczne 1.32 i 3.3).

  python3 -I kontrola_ukladu.py [klucz,klucz,…] [--krok N]
"""
import os
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402
import uklad as U  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/gwiezdne-wojny/kontrola_ukladu.md"


def _ujecie(arg):
    """Jedno ujęcie: (numer, raport, liczba klatek). Ujęcia liczą się równolegle — nie zależą od siebie."""
    i, krok = arg
    a, b = render.SCENES[i][:2]
    rap, n = {}, 0
    for f in range(0, max(1, int((b - a) * render.FPS)), krok):
        t = a + f / render.FPS
        st, _ = render.uloz(t)
        U.zlicz(rap, st, U.kontrola(st)[0], t - a)
        n += 1
    tekst, bledy = U.raport_md(rap, f"{render.ODN[i]} {render.KOL[i]} — {n} klatek (co {krok}.)")
    return i, tekst, bledy, n, len(rap)


def kontroluj(klucze=None, krok=2, raport=RAPORT):
    lista = [(i, krok) for i in render.NARYSOWANE if not klucze or render.KOL[i] in klucze]
    czesci, wyniki = [], {}
    with Pool(min(4, os.cpu_count() or 1, len(lista))) as pool:
        for i, tekst, bledy, n, ile in pool.imap(_ujecie, lista):
            czesci.append(tekst)
            wyniki[render.KOL[i]] = bledy
            print(f"{render.ODN[i]} {render.KOL[i]}: {n} klatek, {ile} kontroli, błędów {bledy}", flush=True)
    razem = sum(wyniki.values())
    raport.write_text("# Kontrola układu sceny (uklad.py) — „Star Wars Was Never Planned”\n\n" + f"Ujęć: {len(lista)}, błędów razem: {razem}.\n\n"
                      + "\n\n".join(czesci) + "\n", encoding="utf-8")
    return razem, wyniki


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    krok = int(sys.argv[sys.argv.index("--krok") + 1]) if "--krok" in sys.argv else 2
    if "--krok" in sys.argv:
        args = [x for x in args if x != str(krok)]
    klucze = set(args[0].split(",")) if args else None
    bl, _ = kontroluj(klucze, krok, RAPORT)
    print(f"raport: {RAPORT} | błędów: {bl}")
    sys.exit(1 if bl else 0)
