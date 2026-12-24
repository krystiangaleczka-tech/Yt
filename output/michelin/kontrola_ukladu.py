"""Kontrola układu sceny (uklad.py) w klatkach ujęć filmu o Brasie (Wytyczne 1.32 i 3.3).

  python3 -I kontrola_ukladu.py [klucz,klucz,…] [--krok N]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402
import uklad as U  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/michelin/kontrola_ukladu.md"


def kontroluj(klucze=None, krok=2, raport=RAPORT):
    wyniki, czesci, bledy_razem, ujec = {}, [], 0, 0
    for i, klucz in enumerate(render.KOL):
        if render.FNS[i] is None or klucz in render.WYCINEK or (klucze and klucz not in klucze):
            continue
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
            continue
        ujec += 1
        tekst, bledy = U.raport_md(rap, f"{render.ODN[i]} {klucz} — {n} klatek (co {krok}.)")
        bledy_razem += bledy
        czesci.append(tekst)
        wyniki[klucz] = bledy
        print(f"{render.ODN[i]} {klucz}: {n} klatek, {len(rap)} kontroli, błędów {bledy}", flush=True)
    raport.write_text("# Kontrola układu sceny (uklad.py) — film o Brasie i przewodniku Michelin\n\n" + f"Ujęć: {ujec}, błędów razem: {bledy_razem}.\n\n"
                      + "\n\n".join(czesci) + "\n", encoding="utf-8")
    return bledy_razem, wyniki


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    krok = int(sys.argv[sys.argv.index("--krok") + 1]) if "--krok" in sys.argv else 2
    if "--krok" in sys.argv:
        args = [x for x in args if x != str(krok)]
    klucze = set(args[0].split(",")) if args else None
    bl, _ = kontroluj(klucze, krok, RAPORT)
    print(f"raport: {RAPORT} | błędów: {bl}")
    sys.exit(1 if bl else 0)
