"""Tworzy z dane.py i miejsca.py dwa pliki do czytania: ROZPISKA.md i PLAN_MIEJSC.md.

  python3 docs/filmy/nintendo/ujecia/buduj.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import AKTY, CIAGLOSC_UJEC, POWAGA, chwile, kwestia  # noqa: E402
from miejsca import BAZY, MIEJSCA, bilans  # noqa: E402
from plan import KADR, RUCH, nazwa, wiersze  # noqa: E402


def mmss(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def liczba(x, miejsc=1):
    return f"{x:.{miejsc}f}".replace(".", ",")


def rozpiska(rows):
    razem = sum(r["sec"] for r in rows)
    out = ["# Rozpiska: The Repairman Who Saved Nintendo", "",
           f"{len(rows)} ujęć, {mmss(razem)}, średnio {liczba(razem / len(rows))} s na ujęcie. Zatwierdzona przez reżysera 21.12.2026 po pięciu korektach.", "",
           "Pod każdym ujęciem są wydarzenia z sekundą od początku ujęcia i słowami lektora, na których padają. Sekundy liczę z tempa lektora (2,64 słowa na sekundę), "
           "po nagraniu policzą się z prawdziwych czasów słów. Plik tworzy `ujecia/buduj.py`, poprawki wpisuj w `ujecia/dane.py`.", ""]
    for n, atitle, aopis, _ in AKTY:
        mine = [r for r in rows if r["akt"] == n]
        out += [f"## {nazwa(n)} · {atitle} ({mmss(mine[0]['t0'])}–{mmss(mine[-1]['t0'] + mine[-1]['sec'])})", "", aopis, ""]
        scena = None
        for r in mine:
            if r["scena"] != scena:
                scena = r["scena"]
                out += [f"### {scena}", ""]
            nr = rows.index(r) + 1
            out += [f"**{nr:02d} · {mmss(r['t0'])} · {liczba(r['sec'])} s · {r['tytul']}**",
                    f"`{r['klucz']}` · {KADR[r['kadr']]}, kamera: {RUCH[r['ruch']]} · {MIEJSCA[r['miejsce']][1]}" + (" · **scena poważna**" if r["klucz"] in POWAGA else ""), ""]
            if kwestia(r["snd"]):
                out += [f"> {kwestia(r['snd'])}", ""]
            for t, kot, tekst in chwile(r["klucz"]):
                out.append(f"- {liczba(t)} s{f' „{kot}”' if kot else ''}: {tekst.removeprefix('skrót: ').rstrip(';.')}")
            rodzaj, we, wy = CIAGLOSC_UJEC[r["klucz"]]
            out += [f"- *Przejście:* {'ta sama dekoracja, bez skoku' if rodzaj == 'ciąg' else rodzaj.removeprefix('skok: ')}. *Wejście:* {we}. *Wyjście:* {wy}.", ""]
    return "\n".join(out)


def plan_miejsc(rows):
    czas = {r["klucz"]: r["sec"] for r in rows}
    razem, tla = sum(czas.values()), bilans()
    pelne, ciasne = ([d for d in tla if BAZY[d][1] == rodzaj] for rodzaj in ("pełne", "ciasne"))
    raz = [d for d, uj in tla.items() if len(uj) == 1]
    raz_s = sum(czas[tla[d][0]] for d in raz)
    plenery = {m[0] for m in MIEJSCA.values() if m[2]}
    out = ["# Plan miejsc: The Repairman Who Saved Nintendo", "",
           f"**Tła do narysowania od zera: {len(tla)}**, w tym pełnych {len(pelne)} i ciasnych kadrów bez ścian {len(ciasne)}. Plenery: {len(plenery)}. "
           f"Tła użyte tylko w jednym ujęciu: {len(raz)}, razem {raz_s:.0f} s ({raz_s / razem:.0%} filmu): {', '.join(raz)}.", "",
           "Jedno ID to jedno narysowane tło. Warianty zmieniają tylko światło, paletę i to, co stoi luzem albo wisi na nitkach. W żadnym miejscu nie ma logo ani postaci z gier.", "",
           "Plik tworzy `ujecia/buduj.py`, poprawki wpisuj w `ujecia/miejsca.py`.", "",
           "## Tła", "", "| Tło (ID) | Ściany · podłoga · stałe meble | Warianty | Ujęć | Czas |", "|---|---|---|---|---|"]
    for d, uj in tla.items():
        dopisek = " (plener)" if d in plenery else " (ciasny kadr)" if d in ciasne else ""
        out.append(f"| **{d}**{dopisek} | {BAZY[d][0]} | {sum(m[0] == d for m in MIEJSCA.values())} | {len(uj)} | {sum(czas[k] for k in uj):.0f} s |")
    out += ["", "## Miejsca i ich warianty", "", "| Tło (ID) | Co widać | Paleta | Co zmienia wariant | Rekwizyt-bohater | Ujęcia | Czas |", "|---|---|---|---|---|---|---|"]
    for d in BAZY:
        for _d, opis, _plener, paleta, zmiana, bohater, uj in (m for m in MIEJSCA.values() if m[0] == d):
            out.append(f"| {d} | {opis} | {paleta} | {zmiana} | {bohater} | {', '.join(f'`{k}`' for k in uj)} | {sum(czas[k] for k in uj):.0f} s |")
    return "\n".join(out) + "\n"


def main():
    rows = wiersze()
    (HERE.parent / "ROZPISKA.md").write_text(rozpiska(rows), encoding="utf-8")
    (HERE.parent / "PLAN_MIEJSC.md").write_text(plan_miejsc(rows), encoding="utf-8")
    print(f"ROZPISKA.md ({len(rows)} ujęć) i PLAN_MIEJSC.md ({len(bilans())} teł)")


if __name__ == "__main__":
    main()
