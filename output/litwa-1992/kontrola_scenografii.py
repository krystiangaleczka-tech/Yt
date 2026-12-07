"""Różnorodność scenografii Shortsa „Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts” (Wytyczne 1.33; reżyser
28.11.2026: co najmniej 4 dekoracje na 2 minuty, to samo miejsce drugi raz pokazane inaczej). Wzór: output/szamil-diuna/
kontrola_scenografii.py, kopia z Shortsa o Włoszech z dekoracjami tego Shortsa.

  python3 -I kontrola_scenografii.py [--okno 120] [--min 4]

Z kodu ujęć (ujecia.py) odczytuje dekorację każdego ujęcia: hala z podium (Barcelona), czarna scena Sabonisa, mapa Europy
Wschodniej, stroma ulica San Francisco, garaż z zespołem, stragan w Barcelonie, parkiet z koszem (półfinał, wynik), hala
z boku boiska (mecz o brąz). Okno krótsze niż Shorts liczy się na cały Shorts.
Kod wyjścia 1, gdy jakieś okno ma mniej niż --min dekoracji.
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/litwa-1992/ujecia"))
from dane import ujecia  # noqa: E402

DEKORACJE = {"_hala": "hala Palau Sant Jordi z podium", "scena_ciemna": "czarna scena Sabonisa", "MapaKam": "mapa Europy Wschodniej",
             "_san_francisco": "stroma ulica San Francisco", "_garaz_srodek": "garaż z zespołem", "_barcelona": "stragan w Barcelonie",
             "_boisko": "parkiet z koszem", "hala_tlo": "hala z boku boiska (ławka)"}
MAPA = {}


def dekoracje_ujec():
    out = {}
    for n in ast.parse((HERE / "ujecia.py").read_text(encoding="utf-8")).body:
        if not (isinstance(n, ast.FunctionDef) and n.name.startswith("s_")):
            continue
        sety = []
        for c in ast.walk(n):
            if isinstance(c, ast.Call):
                nm = c.func.id if isinstance(c.func, ast.Name) else getattr(c.func, "attr", "")
                if nm == "mapa":
                    sety.append(MAPA.get(n.name, "mapa"))
                elif nm in DEKORACJE:
                    sety.append(DEKORACJE[nm])
        out[n.name[2:]] = sorted(set(sety))
    return out


def main(args):
    okno = float(args[args.index("--okno") + 1]) if "--okno" in args else 120.0
    minimum = int(args[args.index("--min") + 1]) if "--min" in args else 4
    dek = dekoracje_ujec()
    t, osie = 0.0, []
    for r in ujecia():
        osie.append((t, t + r[5], r[2], dek.get(r[2], [])))
        t += r[5]
    total = t
    okno = min(okno, total)
    zle = []
    a = 0.0
    while a + okno <= total + 1e-6:
        w = {d for t0, t1, _, ds in osie if t1 > a and t0 < a + okno for d in ds}
        if len(w) < minimum:
            zle.append((a, len(w)))
        a += 10.0
    for t0, t1, k, ds in osie:
        print(f"{t0:5.1f}–{t1:5.1f}  {k:12s} {', '.join(ds) or '—'}")
    rodzaje = {d for *_, ds in osie for d in ds}
    print(f"dekoracji w całym Shortsie: {len(rodzaje)} ({total:.1f} s); okna z mniej niż {minimum}: {len(zle)}")
    brak = [k for *_, k, ds in osie if not ds]
    if brak:
        print("ujęcia bez rozpoznanej dekoracji:", ", ".join(brak))
    return 1 if zle or brak else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
