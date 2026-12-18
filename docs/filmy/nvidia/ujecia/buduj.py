"""Buduje czytelny plik docs/filmy/nvidia/ROZPISKA.md z dane.py."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import AKTY, CIAGLOSC_UJEC, kwestia, ujecia  # noqa: E402


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def main():
    rows = ujecia()
    total = sum(r[5] for r in rows)
    out = [
        "# Rozpiska filmu: NVIDIA — How Refusing One Free GPU Built a $3 Trillion Empire\n",
        f"Ujęć: **{len(rows)}** · Długość: **{tc(total)}** · Średnio: **{total / len(rows):.2f} s/ujęcie** · "
        f"Z+D: **{sum(1 for r in rows if r[3] in ('Z', 'D')) / len(rows) * 100:.1f} %**\n",
        "| Nr | Ref | Klucz | Czas | Dł. | Kadr | Ruch | Ciągłość | Opis | Kwestia EN |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    t = 0.0
    for idx, (akt, nr, klucz, kadr, ruch, sec, opis, snd) in enumerate(rows, 1):
        zap = CIAGLOSC_UJEC.get(klucz, ("?", "", ""))
        rodzaj = zap[0]
        lacznik = f"{zap[1]} → {zap[2]}" if len(zap) >= 3 and zap[2] else (zap[1] if len(zap) >= 2 else "")
        out.append(f"| {idx} | d{akt:02d}_{nr:02d} | `{klucz}` | {tc(t)} | {sec:.1f}s | {kadr} | {ruch} | "
                   f"**{rodzaj}** ({lacznik}) | {opis} | {kwestia(snd)} |")
        t += sec
    (HERE.parent / "ROZPISKA.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Zapisano ROZPISKA.md ({len(rows)} ujęć, {tc(total)})")


if __name__ == "__main__":
    main()
