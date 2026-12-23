"""Kontrola układu sceny (uklad.py) w klatkach ujęć filmu Nintendo (Wytyczne 1.32 i 3.3).

  python3 -I kontrola_ukladu.py [klucz,klucz,…] [--krok N]

Z listą ujęć podmienia w raporcie tylko ich części; reszta zostaje z poprzedniego przebiegu.
"""
import os
import re
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "pracownia"))

import render  # noqa: E402
import uklad as U  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/nintendo/kontrola_ukladu.md"


def _ujecie(arg):
    """Kontrola jednego ujęcia (proces potomny): (klucz, wiersz do konsoli, tekst raportu, błędy)."""
    i, krok = arg
    klucz = render.KOL[i]
    a, b = render.SCENES[i][:2]
    rap, n = {}, 0
    for f in range(0, max(1, int((b - a) * render.FPS)), krok):
        t = a + f / render.FPS
        st, _ = render.uloz(t)
        if getattr(st, "uklad", None) is None:
            break
        U.zlicz(rap, st, U.kontrola(st)[0], t - a)
        n += 1
    if not rap:
        return klucz, f"{render.ODN[i]} {klucz}: {n} klatek, brak kontroli", "", 0
    tekst, bledy = U.raport_md(rap, f"{render.ODN[i]} {klucz} — {n} klatek (co {krok}.)")
    return klucz, f"{render.ODN[i]} {klucz}: {n} klatek, {len(rap)} kontroli, błędów {bledy}", tekst, bledy


def kontroluj(klucze=None, krok=2, raport=RAPORT):
    lista = [(i, krok) for i, k in enumerate(render.KOL)
             if render.FNS[i] is not None and k not in render.WYCINEK and (not klucze or k in klucze)]
    wyniki, czesci = {}, {}
    if klucze and raport.exists():
        for cz in re.split(r"\n(?=# d\d\d_\d\d )", raport.read_text(encoding="utf-8"))[1:]:
            czesci[cz.split()[2]] = cz.strip("\n")
    with Pool(int(os.environ.get("PROCESY", "3"))) as pool:  # ujęcia nie zależą od siebie: każde w osobnym procesie
        for klucz, wiersz, tekst, bledy in pool.imap(_ujecie, lista, chunksize=1):
            print(wiersz, flush=True)
            wyniki[klucz] = bledy
            czesci.pop(klucz, None)
            if tekst:
                czesci[klucz] = tekst.strip("\n")
    razem = sum(wyniki.values())
    wszystkie = sum(int(m) for cz in czesci.values() for m in re.findall(r"\A# .*błędów: (\d+)", cz))
    raport.write_text("# Kontrola układu sceny (uklad.py) — film o firmie Nintendo\n\n" + f"Ujęć z kontrolami: {len(czesci)}, błędów razem: {wszystkie}.\n\n"
                      + "\n\n".join(czesci[k] for k in render.KOL if k in czesci) + "\n", encoding="utf-8")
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
