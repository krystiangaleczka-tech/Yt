"""Tworzy z dane.py i miejsca.py dwa pliki do czytania: ROZPISKA.md i PLAN_MIEJSC.md.

  python3 docs/filmy/nintendo/ujecia/buduj.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import AKTY, CIAGLOSC_UJEC, POWAGA, chwile, kwestia  # noqa: E402
from miejsca import MIEJSCA  # noqa: E402
from plan import KADR, RUCH, nazwa, wiersze  # noqa: E402


def mmss(t):
    return f"{int(t) // 60}:{int(t) % 60:02d}"


def liczba(x, miejsc=1):
    return f"{x:.{miejsc}f}".replace(".", ",")


def rozpiska(rows):
    razem = sum(r["sec"] for r in rows)
    out = ["# Rozpiska: The Repairman Who Saved Nintendo", "",
           f"{len(rows)} ujęć, {mmss(razem)}, średnio {liczba(razem / len(rows))} s na ujęcie. Do oceny reżysera; nic nie jest jeszcze narysowane ani nagrane.", "",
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
    czas, dekoracje = {}, {}
    for r in rows:
        czas[r["miejsce"]] = czas.get(r["miejsce"], 0) + r["sec"]
    for m, x in MIEJSCA.items():
        dekoracje.setdefault(x[0], []).append(m)
    plenery = [m for m, x in MIEJSCA.items() if x[2]]
    out = ["# Plan miejsc: The Repairman Who Saved Nintendo", "",
           f"Miejsca: {len(MIEJSCA) - 1}, dekoracje: {len(dekoracje) - 1}, plenery: {len(plenery)}. Reżyser zatwierdza ten plan raz, przed rysowaniem. Plik tworzy `ujecia/buduj.py`, "
           "poprawki wpisuj w `ujecia/miejsca.py`.", "",
           "Miejsca z tą samą dekoracją dzielą meble i ściany, ale mają inne światło i paletę. Nie ma w nich logo ani postaci z gier.", "",
           "| Dekoracja | Miejsce | Paleta | Ściana · podłoga · meble | Rekwizyt-bohater | Ujęcia | Czas |", "|---|---|---|---|---|---|---|"]
    for d, ms in dekoracje.items():
        for m in ms:
            _d, opis, plener, paleta, sciana, bohater, uj = MIEJSCA[m]
            out.append(f"| {d} | **{opis}**{' (plener)' if plener else ''} | {paleta} | {sciana} | {bohater} | {', '.join(f'`{k}`' for k in uj)} | {czas[m]:.0f} s |")
    return "\n".join(out) + "\n"


def main():
    rows = wiersze()
    (HERE.parent / "ROZPISKA.md").write_text(rozpiska(rows), encoding="utf-8")
    (HERE.parent / "PLAN_MIEJSC.md").write_text(plan_miejsc(rows), encoding="utf-8")
    print(f"ROZPISKA.md ({len(rows)} ujęć) i PLAN_MIEJSC.md ({len(MIEJSCA) - 1} miejsc)")


if __name__ == "__main__":
    main()
