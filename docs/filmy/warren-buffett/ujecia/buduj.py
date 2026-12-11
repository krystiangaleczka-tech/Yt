"""Buduje ../ROZPISKA.md z dane.py (jedyne źródło rozpiski filmu o Warrenie Buffetcie).

  python3 docs/filmy/warren-buffett/ujecia/buduj.py            — zapisuje ROZPISKA.md
  python3 docs/filmy/warren-buffett/ujecia/buduj.py --krotko   — wypisuje skrót (kwestia + wydarzenia) do rozmowy z reżyserem
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dane  # noqa: E402

KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda", "szarp": "szarpnięcie"}
CZAS = re.compile(r"^\d+(?:,\d+)? s\b")


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def s(x):
    return f"{x:.1f}".replace(".", ",")


def rozbior(opis):
    """(znacznik, od 1. klatki, ciągłość, wiek, miejsce, wydarzenia, flagi) z opisu ujęcia."""
    zn = od = cg = wiek = miejsce = ""
    ev, flagi = [], []
    czesci = opis.split(" · ")
    i0 = next((i for i, p in enumerate(czesci) if p.startswith("od 1. klatki: ")), None)
    if i0 is None:  # zapowiedź i kurtyna: opis w całości
        return zn, od, cg, wiek, miejsce, [opis], flagi
    zn = " · ".join(czesci[:i0])
    for p in czesci[i0:]:
        if p.startswith("od 1. klatki: "):
            od = p[14:]
        elif p.startswith("ciągłość: "):
            cg = p[10:]
        elif re.match(r"^Buffett W\d$", p):
            wiek = p[8:]
        elif CZAS.match(p):
            ev.append(p)
        elif p == "AKCJA" or p.startswith(("POWAGA", "PUENTA")):
            flagi.append(p)
        elif not miejsce:
            miejsce = p
        else:
            ev.append(p)
    return zn, od, cg, wiek, miejsce, ev, flagi


def main():
    rows = dane.ujecia()
    total = sum(r[5] for r in rows)
    mowa = sum(dane.okno_kwestii(r[7])[1] for r in rows)
    slow = sum(len(dane.slowa_kwestii(dane.kwestia(r[7]))) for r in rows)
    uw = dane.kontrola_rytmu(rows)
    krotko = "--krotko" in sys.argv
    t0 = {}
    t = 0.0
    for r in rows:
        t0[r[2]] = t
        t += r[5]
    nr = {r[2]: i + 1 for i, r in enumerate(rows)}
    L = []
    if not krotko:
        L += ["# Rozpiska · Warren Buffett (teatr papierowy, lektor EN)", "",
              "Zbudowana z `ujecia/dane.py` (`python3 docs/filmy/warren-buffett/ujecia/buduj.py`). Źródło: szkic B „Dom” "
              "(wybór reżysera 7.12.2026). Reżyser 8.12.2026: „To przy takiej długości musi być co najmniej 80 ujęć” → "
              "„Krótszy tekst, ok. 7:30”: zdania szkicu rozcięte na osobne ujęcia na granicy zdań, poboczne szczegóły "
              "wycięte, każda kwestia pełnym zdaniem. Fakty i źródła: [KARTA.md](KARTA.md).", "",
              f"**{len(rows)} ujęć** (zapowiedź 10, kurtyna 1, ciało {len(rows) - 11}) · **{tc(total)}** · lektor "
              f"{mowa:.0f} s ({mowa / total:.0%}), {slow} słów · tempo rozpiski {str(dane.TEMPO_EN).replace(".", ",")} słowa/s (do pierwszego "
              f"nagrania) · kontrola rytmu: {len(uw)} uwag", ""]
        L += ["| Akt | Tytuł | Ujęć | Od | Długość |", "|---|---|---|---|---|"]
        for n, tyt, _o, _sc in dane.AKTY:
            a = [r for r in rows if r[0] == n]
            L.append(f"| {n} | {tyt} | {len(a)} | {tc(t0[a[0][2]])} | {s(sum(r[5] for r in a))} s |")
        L += ["", "## Cięcia tekstu (szkic B → rozpiska)", "",
              f"Szkic B: {sum(len(dane.slowa_kwestii(x[1])) for x in dane.ZMIANY_TEKSTU) + 20} słów lektora, rozpiska: {slow}. "
              "Wycięte tylko poboczne szczegóły; „→” to zdanie szkicu rozcięte na kilka ujęć.", "",
              "| Szkic | Było | Jest (ujęcia) | Wycięte | Słów mniej |", "|---|---|---|---|---|"]
        for k, bylo, jest, nowe, minus, plus, d in dane.ZMIANY_TEKSTU:
            if not minus and not plus and len(nowe) == 1:
                continue
            wyc = "; ".join(f"~~{m}~~" for m in minus) + ("" if not plus else (" · dopisane: " + "; ".join(plus)))
            L.append(f"| `{k}` | {bylo} | {jest} ({' → '.join(nowe)}) | {wyc or '— (tylko podział)'} | {d} |")
        bez = [x[0] for x in dane.ZMIANY_TEKSTU if not x[4] and not x[5] and len(x[3]) == 1]
        L += ["", f"Bez zmian: {', '.join(f'`{k}`' for k in bez)}.", ""]
    for n, tyt, opis_aktu, sceny in dane.AKTY:
        a = [r for r in rows if r[0] == n]
        L += [f"## Akt {n} · {tyt} · {tc(t0[a[0][2]])}–{tc(t0[a[-1][2]] + a[-1][5])}", ""]
        if not krotko:
            L += [opis_aktu, ""]
        for scena, miejsce_sceny, beaty in sceny:
            L += [f"### {scena}", ""] if krotko else [f"### {scena}", f"*{miejsce_sceny}*", ""]
            for beat, shots in beaty:
                if not krotko:
                    L += [f"#### {beat}", ""]
                for x in shots:
                    k = x[0]
                    r = rows[nr[k] - 1]
                    zn, od, cg, wiek, miejsce, ev, flagi = rozbior(x[4])
                    kw = dane.kwestia(x[5])
                    if krotko:
                        glowa = f"**{nr[k]} · {k}** · {tc(t0[k])} · {s(r[5])} s · {x[1]}" + (f" · {zn}" if zn else "")
                        L.append(glowa)
                        if kw:
                            L.append(f"> {kw}")
                        L.append(" · ".join(([f"od 1. klatki: {od}"] if od else []) + ev + flagi))
                        L.append("")
                        continue
                    L.append(f"**{nr[k]}. `{k}`** · {tc(t0[k])} · {s(r[5])} s · {KADR.get(x[1], x[1])}, {RUCH.get(x[2], x[2])}"
                             + (f" · **{zn}**" if zn else ""))
                    if kw:
                        L.append(f"> {kw}")
                    L.append("")
                    L.append(x[4])
                    L.append("")
    if krotko:
        print("\n".join(L))
        return
    if uw:
        L += ["## Uwagi kontroli rytmu", ""] + [f"- {u}" for u in uw] + [""]
    (HERE.parent / "ROZPISKA.md").write_text("\n".join(L), encoding="utf-8")
    print("zapisano", HERE.parent / "ROZPISKA.md", f"({len(rows)} ujęć, {tc(total)}, uwag rytmu: {len(uw)})")


if __name__ == "__main__":
    main()
