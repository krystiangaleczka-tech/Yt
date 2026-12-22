"""Składa ROZPISKA.md z dane.py i uruchamia kontrolę rytmu. Kod wyjścia 1, gdy są uwagi."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import AKTY, CIAGLOSC_UJEC, MIEJSCA, ODDECH_OPIS, OPIS, RETENCJA, WARIANT, chwila, kontrola_rytmu, kwestia, temat_muzyki, ujecia  # noqa: E402

KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta tytułowa"}
MUZYKA = {"maszyna": "motyw maszyny", "serial": "fanfara sobotnich seriali", "pisanie": "ołówek i skrzypce", "zlom": "rytm z blachy", "kryzys": "napięcie",
          "cisza": "cisza", "numery": "zegar numerów", "ranczo": "ranczo", "kontrakt": "szkło i chrom", "odmowa": "wolny motyw odmowy"}


def pl(x, n=1):
    return f"{x:.{n}f}".replace(".", ",")


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}".replace(".", ",")


def main():
    rows, uw = ujecia(), kontrola_rytmu()
    T = sum(r[5] for r in rows)
    bliskie = sum(r[3] in ("Z", "D") for r in rows) / len(rows)
    out = ["# Rozpiska całego filmu", "",
           f"„Star Wars Was Never Planned. The Numbers Prove It.” · {len(rows)} ujęcia · **{tc(T)[:-2]}** · średnio {pl(T / len(rows), 2)} s · zbliżenia i detale {bliskie:.0%} · uwagi kontroli: {len(uw)}", "",
           "Plik składa się sam z zatwierdzonego szkicu, planu pierwszych 3 minut i `ujecia/dalsze.py`. Sekundy liczą się od początku ujęcia i stoją na słowach lektora; "
           "po nagraniu przesuną się na prawdziwe słowa.", ""]
    t, nr = 0.0, 0
    for n, tytul, opis, sceny in AKTY:
        mine = [r for r in rows if r[0] == n]
        out += [f"## {'Prolog' if n == 0 else f'Akt {n}'} · {tytul}", "", f"{tc(t)[:-2]}–{tc(t + sum(r[5] for r in mine))[:-2]}. {opis}", ""]
        for _a, k_nr, k, kadr, _ruch, sec, _opis, snd in mine:
            nr += 1
            m, w = WARIANT[k]
            u, zn = OPIS[k], []
            if k in RETENCJA["kurtyny"]:
                zn.append("kończy akt (kurtyna z naklejką)")
            zn.append(f"muzyka: {MUZYKA[temat_muzyki(k)]}")
            out += [f"**{nr} · {tc(t)} · {pl(sec)} s · {KADR[kadr]}** · {MIEJSCA[m][0]} {w} (`{k}`, d{n:02d}_{k_nr:02d})  ", f"> {kwestia(snd)}", ""]
            for a, tekst in u["zd"]:
                out.append(f"- {pl(chwila(k, a))} s{' „' + str(a).split(':')[0] + '”' if a else ''}: {tekst}")
            if k in ODDECH_OPIS:
                out.append(f"- oddech: {ODDECH_OPIS[k]}.")
            out.append(f"- *{CIAGLOSC_UJEC[k][0].split(':')[0].capitalize()}: {u['lacz'][1]}. {u['kam']} {u['dzw']} {'; '.join(zn).capitalize()}.*")
            if u["napis"] != "—":
                out.append(f"- Do przeczytania: {u['napis']}.")
            out.append("")
            t += sec
    (HERE.parent / "ROZPISKA.md").write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"ROZPISKA.md: {len(rows)} ujęć, {tc(T)}, uwag {len(uw)}")
    for x in uw:
        print("  UWAGA:", x)
    return 1 if uw else 0


if __name__ == "__main__":
    sys.exit(main())
