"""Różnorodność scenografii Shortsa „Grunwald 1410” (Wytyczne 1.33; reżyser 28.11.2026: co najmniej 4 dekoracje na 2 minuty,
to samo miejsce drugi raz pokazane inaczej). Wzór: output/szamil-diuna/kontrola_scenografii.py.

  python3 -I kontrola_scenografii.py [--okno 120] [--min 4]

Z kodu ujęć (ujecia.py) odczytuje dekorację każdego ujęcia: mapa (z kadrem kamery — zbliżenie, Prusy, cała mapa), pole
(z porą: dzień, upał, wieczór; ze wzgórzem króla) i Kraków (Sukiennice). Okno krótsze niż Shorts liczy się na cały Shorts.
Kod wyjścia 1, gdy jakieś okno ma mniej niż --min dekoracji.
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/grunwald/ujecia"))
from dane import ujecia  # noqa: E402


def dekoracje_ujec():
    out = {}
    for n in ast.parse((HERE / "ujecia.py").read_text(encoding="utf-8")).body:
        if not (isinstance(n, ast.FunctionDef) and n.name.startswith("s_")):
            continue
        sety = []
        for c in ast.walk(n):
            if not isinstance(c, ast.Call):
                continue
            nm = c.func.id if isinstance(c.func, ast.Name) else getattr(c.func, "attr", "")
            if nm == "kam":
                kam = ast.unparse(c.args[5]) if len(c.args) > 5 else ""
            if nm == "mapa":
                sety.append("mapa")
            elif nm == "scena_pola":
                pora = ast.unparse(c.args[2]).strip("'\"") if len(c.args) > 2 else "dzien"
                wzg = any(k.arg == "wzgorze_srodek" for k in c.keywords)
                sety.append(f"pole/{pora}" + ("/wzgórze króla" if wzg else ""))
            elif nm == "sukiennice":
                sety.append("Kraków/Rynek")
        if "mapa" in sety:
            sety = [f"mapa/kamera {kam}"]
        out[n.name] = list(dict.fromkeys(sety))
    return out


def main():
    okno = float(sys.argv[sys.argv.index("--okno") + 1]) if "--okno" in sys.argv else 120.0
    minimum = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 4
    fn = dekoracje_ujec()
    rows, t = [], 0.0
    for u in ujecia():
        rows.append((t, u[2], fn.get("s_" + u[2], [])))
        t += u[5]
    for t0, k, d in rows:
        print(f"{t0:5.1f} s  {k:12s} {', '.join(d)}")
    zle = []
    a = 0.0
    while True:
        b = min(a + okno, t)
        rodzaje = {x for t0, _, d in rows if a <= t0 < b for x in d}
        if len(rodzaje) < minimum:
            zle.append((a, b, len(rodzaje)))
        if b >= t:
            break
        a += 10.0
    print(f"dekoracji w oknach {okno:.0f} s: najmniej "
          f"{min(len({x for t0, _, d in rows if a <= t0 < min(a + okno, t) for x in d}) for a in [0.0]) } — "
          + ("OK" if not zle else f"za mało w {len(zle)} oknach"))
    sys.exit(1 if zle else 0)


if __name__ == "__main__":
    main()
