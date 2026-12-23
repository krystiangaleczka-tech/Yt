"""Wszystkie kontrole rozpiski jednym poleceniem (przed rysowaniem i po każdej zmianie kwestii, opisu albo kolejności).

  python3 docs/filmy/nintendo/ujecia/kontrola_rozpiski.py

Rytm i wydarzenia (dane.py) · plany, plenery i miejsca (Rytm 7, Wytyczne 1.33) · łączniki, stroje i właściciel dłoni (1.8, 1.41) · fakty ·
retencja i powtórzenia (scripts/) · księga świata (ta sama funkcja co przycisk w Studio). Kod wyjścia 1 przy jakimkolwiek błędzie.
Zero błędów znaczy, że rozpiska trzyma zasady pracowni. Czy jest dobra, ocenia reżyser.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(HERE), str(HERE.parent), str(ROOT)]
import dane  # noqa: E402
import plan  # noqa: E402
from fakty import FAKTY  # noqa: E402
from miejsca import BAZY, MIEJSCA, bilans, dekoracja, plener  # noqa: E402
from studio_core import continuity  # noqa: E402

OKNO, DEKORACJI_W_OKNIE, JEDNA_DEKORACJA_MAX = 120, 4, 30.0


def kontrola_scenografii(rows):
    """Plany, plenery i miejsca: (lista błędów, opis liczb)."""
    bledy, os_, t = [], [], 0.0
    for r in rows:
        os_.append((t, t + r[5], r[2], r[3]))
        t += r[5]
    film = [o for o in os_ if not o[2].startswith("zap_")]

    def udzial(warunek):
        return sum(1 for o in film if warunek(o)) / len(film)

    zd, po = udzial(lambda o: o[3] in "ZD"), udzial(lambda o: o[3] == "PO")
    srodek, pl = udzial(lambda o: o[3] in ("PP", "PŚ")), udzial(lambda o: plener(o[2]))
    for zle, tekst in ((zd < 0.20, f"zbliżenia i detale {zd:.0%} < 20 %"), (po < 0.10, f"plany ogólne {po:.0%} < 10 %"),
                       (srodek > 0.55, f"plany pełne i średnie {srodek:.0%} > 55 %"), (pl < 0.15, f"plenery {pl:.0%} < 15 % ujęć")):
        if zle:
            bledy.append(tekst)
    najmniej = 99
    for start in range(0, int(t) - OKNO + 1, 10):
        okno = [o for o in film if o[1] > start and o[0] < start + OKNO]
        najmniej = min(najmniej, len({dekoracja(o[2]) for o in okno}))
        if not any(plener(o[2]) for o in okno):
            bledy.append(f"{plan.tc(start)}–{plan.tc(start + OKNO)} bez pleneru")
    if najmniej < DEKORACJI_W_OKNIE:
        bledy.append(f"tylko {najmniej} dekoracje w którymś oknie 2 minut")
    ciag, naj = 0.0, (0.0, "")
    for i, (a, b, k, _kadr) in enumerate(film):
        ciag = (ciag if i and dekoracja(film[i - 1][2]) == dekoracja(k) else 0.0) + b - a
        naj = max(naj, (ciag, k))
    if naj[0] > JEDNA_DEKORACJA_MAX:
        bledy.append(f"ta sama dekoracja {naj[0]:.0f} s z rzędu (do {naj[1]})")
    ost, przerwa = 0.0, (0.0, "")
    for a, b, k, _kadr in film:
        if k in dane.GAG or k in dane.POWAGA:
            przerwa, ost = max(przerwa, (a - ost, k)), b
    if przerwa[0] > 27:
        bledy.append(f"{przerwa[0]:.0f} s bez gagu poza powagą (przed {przerwa[1]})")
    return bledy, (f"zbliżenia i detale {zd:.0%}, plany ogólne {po:.0%}, pełne i średnie {srodek:.0%}, plenery {pl:.0%}, dekoracji w 2 minutach co najmniej "
                   f"{najmniej}, najdłużej w jednej dekoracji {naj[0]:.0f} s, najdłużej bez gagu {przerwa[0]:.0f} s, "
                   f"teł do narysowania {len(bilans())}, w tym {sum(len(k) == 1 for k in bilans().values())} jednorazowych")


def kontrola_powiazan(rows):
    """Łączniki, stroje, dłonie i spis miejsc."""
    bledy, klucze = [], [r[2] for r in rows]
    for a, b in zip(klucze, klucze[1:]):
        rodzaj = dane.CIAGLOSC_UJEC[b][0]
        if rodzaj == "ciąg" and dekoracja(a) != dekoracja(b) and b != "plan_zasiew":  # kamera zjeżdża przez strop w jednym ruchu
            bledy.append(f"{b}: „ciąg”, a dekoracja się zmienia ({dekoracja(a)} → {dekoracja(b)})")
        if rodzaj != "ciąg" and not rodzaj.startswith("skok: "):
            bledy.append(f"{b}: łącznik musi być „ciąg” albo „skok: co łączy”")
    spis = [k for m in MIEJSCA.values() for k in m[6]]
    if sorted(spis) != sorted(klucze):
        bledy.append(f"spis miejsc i rozpiska się różnią: {sorted(set(spis) ^ set(klucze))}")
    if {m[0] for m in MIEJSCA.values()} != set(BAZY):
        bledy.append(f"BAZY i MIEJSCA się różnią: {sorted({m[0] for m in MIEJSCA.values()} ^ set(BAZY))}")
    for r in rows:
        if r[3] in "ZD" and re.search(r"\b(dło[nń]|palc)", r[6]) and not re.search(r"głow[ay]|zbliżenie|scena poważna", r[6]):
            bledy.append(f"{r[2]}: dłoń w kadrze bez głowy i barku właściciela (Wytyczne 1.41)")
        if r[2] in dane.POWAGA and "scena poważna" not in r[6]:
            bledy.append(f"{r[2]}: POWAGA, a opis nie mówi, że scena jest poważna")
    for nazwa, zbior in {"POWAGA": dane.POWAGA, "GAG": dane.GAG, "AKCJA": dane.AKCJA, "HAK": dane.HAK, "PRZEMIANY": dane.PRZEMIANY, "WEJSCIA_W_UJECIU": dane.WEJSCIA_W_UJECIU,
                         "WEJSCIA_NA_CIECIU": dane.WEJSCIA_NA_CIECIU, "STROJE": [k for s in dane.STROJE.values() for k, _ in s], "MUZYKA": dict(dane.MUZYKA)}.items():
        obce = set(zbior) - set(klucze)
        if obce:
            bledy.append(f"{nazwa}: nie ma takich ujęć {sorted(obce)}")
    if dane.GAG & dane.POWAGA:
        bledy.append(f"gag w scenie poważnej: {sorted(dane.GAG & dane.POWAGA)}")
    return bledy


def kontrola_faktow(rows):
    """Fakt niepewny albo legenda nie może mieć ujęcia w filmie."""
    klucze, bledy, pokryte = {r[2] for r in rows}, [], set()
    for fid, uj, _tw, _zr, status, _uw in FAKTY:
        spis = re.findall(r"[a-z]+_(?:[a-z0-9]+|\*)", uj.split("(nie ma")[0])
        trafione = {k for w in spis for k in klucze if (k.startswith(w[:-1]) if w.endswith("*") else k == w)}
        if status != "VERIFIED" and trafione:
            bledy.append(f"fakt „{fid}” ma status {status}, a jest w filmie: {sorted(trafione)}")
        if status == "VERIFIED":
            pokryte |= trafione
    return bledy, sorted(k for k in klucze - pokryte if not k.startswith("zap_"))


def skrypt(*argv):
    r = subprocess.run([sys.executable, *argv], cwd=ROOT, capture_output=True, text=True)
    wiersze = (r.stdout + r.stderr).strip().splitlines()
    return ([w for w in wiersze if w.startswith("BŁĄD") or w.startswith("UWAGA")] or wiersze[-3:]) if r.returncode else [], wiersze[-1] if wiersze else ""


def main():
    rows, suma = dane.ujecia(), 0
    razem = sum(r[5] for r in rows)
    print(f"{len(rows)} ujęć, {plan.tc(razem)}, średnio {razem / len(rows):.2f} s (bez zapowiedzi {sum(r[5] for r in rows[4:]) / (len(rows) - 4):.2f} s)")
    sc_b, sc_o = kontrola_scenografii(rows)
    fakty_b, bez_faktu = kontrola_faktow(rows)
    ret_b, ret_o = skrypt("scripts/kontrola_retencji.py", str(HERE), "--raport", str(HERE.parent / "kontrola_retencji.md"))
    pow_b, pow_o = skrypt("-I", "scripts/powtorzenia_kwestii.py", "nintendo")
    rep = continuity.check(plan.plan())
    ks_b = [f"[{i['severity']}] {i['ref'] or i['unit']} {i['rule']}: {i['message']}" for i in rep["issues"] if i["severity"] >= 2]
    for nazwa, bledy, opis in (("rytm i wydarzenia", dane.kontrola_rytmu(rows), "wszystkie ujęcia"), ("scenografia i plany", sc_b, sc_o),
                               ("łączniki, stroje, dłonie", kontrola_powiazan(rows), "wszystkie ujęcia"),
                               ("fakty", fakty_b, f"bez własnego wpisu w FAKTY.md: {', '.join(bez_faktu) or 'żadne'}"), ("retencja", ret_b, ret_o), ("powtórzenia kwestii", pow_b, pow_o),
                               ("księga świata", ks_b, f"waga 3 / 2 / 1: {rep['totals']['3']} / {rep['totals']['2']} / {rep['totals']['1']}")):
        suma += len(bledy)
        print(f"{'BŁĄD' if bledy else 'ok  '} {nazwa}: {len(bledy) or opis}")
        for b in bledy:
            print("      ", b)
    return 1 if suma else 0


if __name__ == "__main__":
    sys.exit(main())
