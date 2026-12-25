"""Paczka dźwięków filmu o Brasie: prawdziwe nagrania i utwory CC0. Kod ich nie tworzy, tylko odtwarza (Podręcznik → Dźwięk).

Spis (plik, kategoria, strona, autor, licencja, suma kontrolna): docs/filmy/michelin/paczka_dzwiekow.json — tylko on jest
w repozytorium. Same pliki leżą w .docos-studio/dzwieki/michelin (poza gitem) albo w katalogu PACZKA_DZWIEKOW.

  python3 -I paczka.py pobierz   → pobiera brakujące pliki z archive.org i sprawdza sumy
  python3 -I paczka.py sprawdz   → czy wszystko jest na miejscu, zgodne ze spisem i z licencją CC0
"""
import hashlib
import json
import os
import random
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SPIS = json.loads((REPO / "docs/filmy/michelin/paczka_dzwiekow.json").read_text(encoding="utf-8"))
KATALOG = Path(os.environ.get("PACZKA_DZWIEKOW", REPO / ".docos-studio/dzwieki/michelin"))
SR = 44100
LICENCJE = {"CC0 1.0", "domena publiczna (zapis autora w pliku)", "własne", "kupione"}

KAT = {}
for _e in SPIS["efekty"]:
    for _k, _c in _e["kategorie"].items():
        KAT.setdefault(_k, []).append((_e, _c))


def _suma(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _wszystkie():
    return SPIS["efekty"] + SPIS["muzyka"]


def pobierz():
    KATALOG.mkdir(parents=True, exist_ok=True)

    def jeden(e):
        p = KATALOG / e["plik"]
        if p.exists() and _suma(p) == e["sha256"]:
            return None
        for _ in range(4):
            try:
                d = urllib.request.urlopen(e["url"], timeout=120).read()
                if hashlib.sha256(d).hexdigest() != e["sha256"]:
                    return f"{e['plik']}: inna zawartość niż w spisie"
                p.write_bytes(d)
                return None
            except OSError as err:
                blad = err
        return f"{e['plik']}: {blad}"
    with ThreadPoolExecutor(6) as ex:
        bledy = [b for b in ex.map(jeden, _wszystkie()) if b]
    return bledy


def sprawdz():
    bl = []
    for e in _wszystkie():
        if e.get("licencja") not in LICENCJE:
            bl.append(f"{e['plik']}: licencja „{e.get('licencja')}” spoza listy")
        if not e.get("autor") or not e.get("strona"):
            bl.append(f"{e['plik']}: brak autora albo strony")
        p = KATALOG / e["plik"]
        if not p.exists():
            bl.append(f"{e['plik']}: brak w {KATALOG}")
        elif _suma(p) != e["sha256"]:
            bl.append(f"{e['plik']}: inna zawartość niż w spisie")
    return bl


@lru_cache(maxsize=400)
def wczytaj(plik, kanaly=1):
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", str(KATALOG / plik), "-ac", str(kanaly), "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(o, np.float32)
    return x if kanaly == 1 else x.reshape(-1, kanaly)


def glosno(x):
    """RMS najgłośniejszych 100 ms (dB) — jednakowa miara dla uderzenia i dla szumu."""
    n = SR // 10
    if len(x) <= n:
        return 10 * np.log10(float((x ** 2).mean()) + 1e-12)
    c = np.concatenate([[0.0], np.cumsum(x.astype(np.float64) ** 2)])
    return 10 * np.log10(float((c[n:] - c[:-n]).max()) / n + 1e-12)


def _brzegi(x, a=0.003, b=0.05):
    x = x.copy()
    na, nb = min(len(x) // 2, int(a * SR)), min(len(x) // 2, int(b * SR))
    x[:na] *= np.linspace(0, 1, na, dtype=np.float32)
    x[len(x) - nb:] *= np.linspace(1, 0, nb, dtype=np.float32) ** 1.5
    return x


def podejscie(kat, ziarno, nr=None):
    """Jedno podejście z kategorii (−20 dB w szczycie) i czas od jego początku do uderzenia. Wariant losuje ziarno
    ujęcia, żeby ten sam krok nie brzmiał jak kopia; `nr` wybiera go wprost."""
    lista = [(e["plik"], a, b) for e, c in KAT[kat] for a, b in c["podejscia"]]
    plik, a, b = lista[nr % len(lista)] if nr is not None else random.Random(ziarno).choice(lista)
    x = _brzegi(wczytaj(plik)[int(a * SR):int(b * SR)])
    x = x * 10 ** ((-20 - glosno(x)) / 20)
    x = x * min(1.0, 0.45 / (float(np.abs(x).max()) + 1e-9))  # krótki pstryk nie wystaje ponad resztę
    h = SR // 200
    e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1) + 1e-12)
    pocz = e[:80]  # atak szukamy w pierwszych 0,4 s
    atak = float(np.argmax(pocz > 0.5 * pocz.max())) * h / SR
    return x, atak, plik


def tlo(kat, sek, ziarno, nr=0):
    """Ciągłe tło miejsca: fragment nagrania, zapętlony z przenikaniem 0,6 s, wyrównany do −30 dB RMS."""
    lista = [(e["plik"], *c["tlo"]) for e, c in KAT[kat] if c.get("tlo")]
    plik, a, b = lista[nr % len(lista)]
    x = wczytaj(plik)[int(a * SR):int(b * SR)]
    n, m = int(sek * SR) + 1, int(min(0.6 * SR, len(x) * 0.2))
    od = random.Random(ziarno).randrange(0, max(1, len(x) - n)) if len(x) > n else 0
    x = x[od:od + max(n, 1)].copy() if len(x) > n else x.copy()
    w = np.linspace(0, 1, m, dtype=np.float32)
    baza = x
    while len(x) < n:
        x = np.concatenate([x[:-m], x[-m:] * np.sqrt(1 - w) + baza[:m] * np.sqrt(w), baza[m:]])
    x = x[:n]
    return x * 10 ** ((-30 - 10 * np.log10(float((x ** 2).mean()) + 1e-12)) / 20), plik


if __name__ == "__main__":
    bl = pobierz() if sys.argv[1:] == ["pobierz"] else []
    bl = bl or sprawdz()
    print("\n".join(bl) or f"Paczka gotowa: {len(SPIS['efekty'])} nagrań i {len(SPIS['muzyka'])} utworów w {KATALOG}, wszystkie ze spisu i z licencją.")
    sys.exit(1 if bl else 0)
