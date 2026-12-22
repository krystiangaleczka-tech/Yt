r"""Próba tempa lektora: pięć kwestii w dwóch czytaniach, zanim nagramy całość (reżyser 22.12.2026).

  python -I output\gwiezdne-wojny\proba_tempa.py klucze            — klucze kwestii do nagrania
  python -I output\gwiezdne-wojny\proba_tempa.py [katalog …]       — mierzy nagrania i mówi, jak długi będzie film

Pięć kwestii to teza, liczby, zwrot, nazwisko i scena poważna; mają tyle liter na słowo co cały film (4,2), więc tempo da się przeliczyć.
Czytanie A: ustawienia teatru jak w „NVIDII”. Czytanie B: to samo, ale spokojniej (EKSPRESJA=0.7), czyli wolniejszy głos bez rozciągania.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/gwiezdne-wojny/ujecia"))
from dane import O, X  # noqa: E402

KWESTIE = ["d_maszyna", "kina32", "lucas_ojciec", "d_sniadanie", "d_zdrada"]
CZYTANIA = {"lektor_proba_a": "A · jak w „NVIDII”", "lektor_proba_b": "B · spokojniej"}


def pomiar(katalog):
    lit = sek = 0.0
    for k in KWESTIE:
        p = Path(katalog) / f"{k}.json"
        if not p.exists():
            raise SystemExit(f"{katalog}: nie ma nagrania {k} (najpierw 0_proba_tempa.bat)")
        m = json.loads(p.read_text(encoding="utf-8"))
        if m["text"] != X[k]["kw"]:
            raise SystemExit(f"{katalog}: {k} nagrane z innym tekstem, usuń katalog i nagraj próbę jeszcze raz")
        lit, sek = lit + sum(c.isalpha() for c in m["text"]), sek + float(m["duration"])
    v = lit / sek
    mowa = O.mowa_liter(v)
    p = O.zawory(mowa)
    dl = O.dlugosc(mowa, p)
    ocena = "DOBRZE: 8:20 albo więcej" if dl >= O.CEL[0] - 0.5 else "UWAGA: poniżej 8:20" if dl >= O.PROG else "ZA KRÓTKO: poniżej progu 8:00"
    return v, dl, f"{ocena}. Tempo głosu: {O.rada(mowa)}."


def main():
    if sys.argv[1:] == ["klucze"]:
        print(" ".join(KWESTIE))
        return
    t820, t800 = O.progi()
    print(f"Film ma 8:20 do {t820:.1f} litery/s, 8:00 do {t800:.1f} litery/s. Przerw między kwestiami nie wydłużamy.")
    for kat in sys.argv[1:] or [str(HERE / k) for k in CZYTANIA if (HERE / k).exists()]:
        v, dl, opis = pomiar(kat)
        print(f"  {CZYTANIA.get(Path(kat).name, Path(kat).name)}: {v:.1f} litery/s, film {O.B.mmss(dl)}. {opis}")


if __name__ == "__main__":
    main()
