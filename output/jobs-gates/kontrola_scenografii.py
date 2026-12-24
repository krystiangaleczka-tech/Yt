"""Różnorodność scenografii i planów filmu o Jobsie i Gatesie (Wytyczne 1.33; Podręcznik 15, zasada różnorodności).

  python3 -I kontrola_scenografii.py [--okno 120] [--min 4] [--bez-palet]

1. Dekoracje: co najmniej 4 różne miejsca w każdym oknie 2 minut (co 10 s), najdłuższy ciąg jednego miejsca.
2. Różnorodność (12.2026: za mało plenerów, za dużo planów pełnych i średnich), progi z filmu o Buffetcie
   (76 ujęć: plenery ok. 22 %, PO 24 %, PP + PŚ 51 %, Z + D 24 %), liczone bez zapowiedzi:
   - plenery (miejsce z `PLENER = True` w miejsca/<miejsce>.py) — co najmniej 15 % ujęć i co najmniej jeden
     w każdym oknie 2 minut;
   - plany pełny i średni razem — najwyżej 55 %;
   - plan ogólny (PO) — co najmniej 10 %;
   - zbliżenie i detal razem — co najmniej 20 %.
3. Palety sąsiednich miejsc: na cięciu między dwoma różnymi miejscami średnia barwa środkowych klatek (Lab) różni się
   o ΔE ≥ PALETA_MIN (błąd), a poniżej PALETA_UWAGA — uwaga do obejrzenia (widz może nie poczuć zmiany miejsca).
   Kalibracja na filmie o Buffetcie: 32 cięcia między dekoracjami, ΔE najmniej 4,5, dziesiąte od dołu 10,8,
   mediana 14,8 — średnia barwa słabo rozróżnia miejsca, więc twardy próg jest niski. Pomiar z klatek szkicu,
   pamiętany w build/palety.json (liczony od nowa, gdy zmieni się plik miejsca albo opis ujęcia); --bez-palet
   pomija pomiar.

Kod wyjścia 1, gdy którakolwiek reguła nie jest spełniona.
"""
import ast
import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/jobs-gates/ujecia"))
from dane import ujecia  # noqa: E402

PLENER_MIN = 0.15
PP_PS_MAX = 0.55
PO_MIN = 0.10
Z_D_MIN = 0.20
PALETA_MIN = 4.0  # ΔE76 średnich barw na cięciu między miejscami: błąd (Buffett: najmniej 4,5)
PALETA_UWAGA = 8.0  # poniżej — uwaga do obejrzenia (Buffett: 4 z 32 cięć)


def miejsca():
    """Ujęcie → miejsce (plik miejsca/<miejsce>.py z funkcją s_<klucz>) i zbiór plenerów."""
    out, plenery = {}, set()
    for f in sorted((HERE / "miejsca").glob("*.py")):
        if f.stem == "wspolne":
            continue
        for n in ast.parse(f.read_text(encoding="utf-8")).body:
            if isinstance(n, ast.FunctionDef) and n.name.startswith("s_"):
                out[n.name[2:]] = f.stem
            if (isinstance(n, ast.Assign) and any(getattr(c, "id", "") == "PLENER" for c in n.targets)
                    and isinstance(n.value, ast.Constant) and n.value.value is True):
                plenery.add(f.stem)
    return out, plenery


def _lab(im):
    import numpy as np
    a = np.asarray(im.convert("RGB").resize((160, 90)), np.float32) / 255.0
    a = np.where(a > 0.04045, ((a + 0.055) / 1.055) ** 2.4, a / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = a @ m.T / np.array([0.9505, 1.0, 1.089])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return [float((116 * f[..., 1] - 16).mean()), float((500 * (f[..., 0] - f[..., 1])).mean()),
            float((200 * (f[..., 1] - f[..., 2])).mean())]


def palety(rows):
    """Średnia barwa Lab środkowej klatki ujęć (pamięć w build/palety.json)."""
    plik = HERE / "build" / "palety.json"
    pam = json.loads(plik.read_text()) if plik.exists() else {}
    potrzebne = {}
    for a, b, k, m, opis in rows:
        if k.startswith("zap_") or m == "?":
            continue
        h = hashlib.sha1((HERE / "miejsca" / f"{m}.py").read_bytes() + opis.encode()).hexdigest()[:12]
        if pam.get(k, {}).get("h") != h:
            potrzebne[k] = h
    if potrzebne:
        os.environ["SZKIC"] = "1"
        sys.path.insert(0, str(HERE))
        import render
        for k, h in potrzebne.items():
            i = render.KOL.index(k)
            a, b = render.SCENES[i][:2]
            pam[k] = {"h": h, "lab": _lab(render.frame((a + b) / 2))}
        plik.parent.mkdir(exist_ok=True)
        plik.write_text(json.dumps(pam, indent=0))
    return {k: v["lab"] for k, v in pam.items()}


def main():
    okno = float(sys.argv[sys.argv.index("--okno") + 1]) if "--okno" in sys.argv else 120.0
    minimum = int(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 4
    gdzie, plenery = miejsca()
    rows, kadry, t = [], {}, 0.0
    for u in ujecia():
        k = u[2]
        m = gdzie.get(k, "(zapowiedź)" if k.startswith("zap_") else "?")
        rows.append((t, t + u[5], k, m, u[6]))
        if not k.startswith("zap_"):
            kadry[k] = u[3]
        t += u[5]
    film = [r for r in rows if not r[2].startswith("zap_")]
    for a, b, k, m, _ in rows:
        print(f"{int(a // 60)}:{a % 60:04.1f} {k:18s} {kadry.get(k, ''):3s} {m}{'  (plener)' if m in plenery else ''}")
    zle_wszystko = []

    # 1. dekoracje w oknach
    okna, okna_pl = [], []
    for start in range(0, int(t - okno) + 1, 10):
        w = [m for a, b, k, m, _ in film if b > start and a < start + okno]
        okna.append((len(set(w)), start))
        okna_pl.append((sum(m in plenery for m in w), start))
    best, prev, a0 = (0.0, ""), None, 0.0
    for a, b, k, m, _ in rows:
        if m != prev:
            a0, prev = a, m
        if b - a0 > best[0]:
            best = (round(b - a0, 1), f"{m} od {int(a0 // 60)}:{a0 % 60:04.1f}")
    zle = [f"{s // 60}:{s % 60:02d} ({n})" for n, s in okna if n < minimum]
    print(f"\nróżnych dekoracji w filmie: {len({r[3] for r in film})}; w oknie {okno:.0f} s najmniej {min(okna)[0]}, średnio "
          f"{sum(n for n, _ in okna) / len(okna):.1f}; najdłużej jedna dekoracja: {best[0]} s ({best[1]})")
    print("okna poniżej minimum dekoracji:", zle or "brak")
    zle_wszystko += zle

    # 2. różnorodność: plenery i plany
    n = len(film)
    ile = lambda *ks: sum(v in ks for v in kadry.values())  # noqa: E731
    udzialy = [("plenery", sum(r[3] in plenery for r in film) / n, ">=", PLENER_MIN),
               ("PP + PŚ", ile("PP", "PŚ") / n, "<=", PP_PS_MAX),
               ("PO", ile("PO") / n, ">=", PO_MIN),
               ("Z + D", ile("Z", "D") / n, ">=", Z_D_MIN)]
    print(f"\nróżnorodność ({n} ujęć bez zapowiedzi):")
    for nazwa, v, zn, prog in udzialy:
        ok = v >= prog if zn == ">=" else v <= prog
        print(f"  {'OK ' if ok else 'BŁĄD'} {nazwa}: {v:.0%} (wymóg {zn} {prog:.0%})")
        if not ok:
            zle_wszystko.append(nazwa)
    bez_pl = [f"{s // 60}:{s % 60:02d}" for c, s in okna_pl if c == 0]
    print(f"  {'OK ' if not bez_pl else 'BŁĄD'} plener w każdym oknie {okno:.0f} s: "
          f"{'tak' if not bez_pl else 'brak w oknach od ' + ', '.join(bez_pl)}")
    zle_wszystko += bez_pl

    # 3. palety na cięciach między miejscami
    if "--bez-palet" not in sys.argv:
        lab = palety(rows)
        ciecia = []
        for (_, _, k1, m1, _), (_, _, k2, m2, _) in zip(film, film[1:]):
            if m1 != m2 and k1 in lab and k2 in lab:
                de = sum((x - y) ** 2 for x, y in zip(lab[k1], lab[k2])) ** 0.5
                ciecia.append((de, k1, k2, m1, m2))
        zbyt = [c for c in ciecia if c[0] < PALETA_MIN]
        print(f"\npalety: {len(ciecia)} cięć między miejscami, ΔE najmniej {min(ciecia)[0]:.1f}, mediana "
              f"{sorted(c[0] for c in ciecia)[len(ciecia) // 2]:.1f} (błąd < {PALETA_MIN:.0f}, uwaga < {PALETA_UWAGA:.0f})")
        for de, k1, k2, m1, m2 in sorted(c for c in ciecia if c[0] < PALETA_UWAGA):
            print(f"  {'BŁĄD' if de < PALETA_MIN else 'uwaga'} {k1} ({m1}) → {k2} ({m2}): ΔE {de:.1f} — podobne barwy sąsiednich miejsc")
        zle_wszystko += [f"{k1}→{k2}" for _, k1, k2, _, _ in zbyt]
    print("\nwynik:", "OK" if not zle_wszystko else f"{len(zle_wszystko)} niespełnionych")
    sys.exit(1 if zle_wszystko else 0)


if __name__ == "__main__":
    main()
