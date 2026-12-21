"""Dopisuje częściowy raport kontroli układu (kilka ujęć) do raportu całego filmu.

  python3 scal_uklad.py <czesciowy.md> <docs/filmy/<film>/kontrola_ukladu.md>

Raport ma nagłówek, linię „Ujęć: N, błędów razem: M.” i sekcje „# dXX_YY klucz — … — błędów: E”. Sekcje z raportu
częściowego zastępują te same sekcje w pełnym (po kodzie dXX_YY) albo są dopisywane w kolejności kodów; linia z liczbami
jest przeliczana z sekcji. Częściowy raport robi:
  python3 -c "import kontrola_ukladu as U, pathlib; U.kontroluj(klucze={'post'}, raport=pathlib.Path('/scratch/u.md'))"
"""
import re
import sys
from pathlib import Path

NAGL = re.compile(r"^# (d\d+_\d+) ", re.M)
BLEDY = re.compile(r"— błędów: (\d+)\s*$", re.M)


def sekcje(tekst):
    """(nagłówek raportu, {kod: treść sekcji bez końcowych pustych linii}, odstęp między sekcjami)."""
    m = list(NAGL.finditer(tekst))
    if not m:
        return tekst, {}, "\n\n"
    glowa = tekst[:m[0].start()]
    sek = {}
    for i, x in enumerate(m):
        koniec = m[i + 1].start() if i + 1 < len(m) else len(tekst)
        sek[x.group(1)] = tekst[x.start():koniec].rstrip("\n")
    odstep = "\n" * (len(tekst[:m[1].start()]) - len(tekst[:m[1].start()].rstrip("\n"))) if len(m) > 1 else "\n\n"
    return glowa, sek, odstep


def klucz_kodu(kod):
    a, b = kod[1:].split("_")
    return int(a), int(b)


czesc, pelny = Path(sys.argv[1]), Path(sys.argv[2])
glowa, sek, odstep = sekcje(pelny.read_text(encoding="utf-8"))
_, nowe, _ = sekcje(czesc.read_text(encoding="utf-8"))
if not nowe:
    sys.exit(f"{czesc}: brak sekcji „# dXX_YY …”")
for kod, s in nowe.items():
    print(("podmieniam " if kod in sek else "dopisuję ") + s.splitlines()[0])
    sek[kod] = s
bledy = 0
for s in sek.values():
    m = BLEDY.search(s.splitlines()[0])
    bledy += int(m.group(1)) if m else 0
glowa = re.sub(r"Ujęć: \d+, błędów razem: \d+\.", f"Ujęć: {len(sek)}, błędów razem: {bledy}.", glowa)
pelny.write_text(glowa + odstep.join(sek[k] for k in sorted(sek, key=klucz_kodu)) + "\n", encoding="utf-8")
print(f"{pelny}: ujęć {len(sek)}, błędów razem {bledy}")
