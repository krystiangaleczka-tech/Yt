"""Różnorodność scenografii Shortsa „USA vs Great Britain — When the White House Burned” (Wytyczne 1.33; reżyser 28.11.2026: co najmniej 4 dekoracje na 2 minuty,
to samo miejsce drugi raz pokazane inaczej). Wzór: output/szamil-diuna/kontrola_scenografii.py.

  python3 -I kontrola_scenografii.py [--okno 120] [--min 4]

Z kodu ujęć (ujecia.py) odczytuje dekorację każdego ujęcia: mapa (z kadrem kamery — Niagara, York, Chesapeake), pole pod
Bladensburgiem, salon i jadalnia Białego Domu (barwa ściany), Waszyngton nocą i w burzy, port z Fort McHenry, pokład statku. Okno krótsze niż Shorts liczy się na cały Shorts.
Kod wyjścia 1, gdy jakieś okno ma mniej niż --min dekoracji.
"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/bialy-dom/ujecia"))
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
            arg = ast.unparse(c.args[0]) if c.args else ""
            if nm == "kam":
                kam = ast.unparse(c.args[3:5]) if len(c.args) > 4 else ""
            if nm == "mapa":
                sety.append("mapa")
            elif nm == "_bladensburg":
                sety.append("Bladensburg/pole z mostem")
            elif nm == "salon":
                sety.append("Biały Dom/" + ("jadalnia" if any(k.arg == "kolor" for k in c.keywords) else "salon"))
            elif nm == "niebo_nocne":
                sety.append("Waszyngton/noc i pożar")
            elif nm == "niebo" and "burza" in arg:
                sety.append("Waszyngton/burza")
            elif nm == "fort_mchenry" and n.name == "s_mchenry":
                sety.append("Baltimore/port nocą")
            elif nm == "poklad" and n.name == "s_hymn":
                sety.append("Baltimore/pokład o poranku")
        if "mapa" in sety:
            sety = [f"mapa/kamera {n.name}"]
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
