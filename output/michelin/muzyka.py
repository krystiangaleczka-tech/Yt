"""Muzyka filmu o Brasie: gotowe utwory CC0 z paczki (paczka.py), po jednym na temat → dzwiek_en/muzyka.wav.

Kod niczego nie komponuje. Wybiera utwór i miejsce, od którego gra (KAWALKI), zmienia temat na cięciu (dane.TEMATY),
ścisza go pod lektorem (−8 dB, łagodnie), robi przystanek na puentach gagów (PRZYSTANKI) i cichnie tam, gdzie rozpiska
prosi o ciszę (CISZE). Temat „cisza” (POWAGA) nie ma muzyki — zostają dźwięki miejsca z efekty.py.

  python3 -I muzyka.py
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/michelin/ujecia"))

import dane  # noqa: E402
import efekty as E  # noqa: E402
import lektor as L  # noqa: E402
import paczka as P  # noqa: E402

SR = P.SR
MUZYKA_DB = -25.0  # RMS każdego tematu, więc tematy nie skaczą głośnością
POD_LEKTOREM_DB = -8.0
WYJSCIE, WEJSCIE = 0.12, 0.02  # stary temat gaśnie na cięciu, nowy wchodzi na nim od razu
UTWOR = {e["temat"]: e for e in P.SPIS["muzyka"]}
STYL = {"wolnosc": -1.0, "duchy": -1.0, "payoff": 0.5}
# od której sekundy utworu gra kolejne wejście tematu (mocne wejście frazy); payoff II: szczyt utworu wypada na reflektorach
KAWALKI = {"hak": [4.0], "droga1900": [0.0, 0.0], "maszyna": [4.25], "kuchnia": [0.0, 50.0], "wolnosc": [0.0], "duchy": [0.45, 27.0],
           "miasta": [0.15, 53.25], "payoff": [6.5, 28.0]}
PRZYSTANKI = [  # (ujęcie, chwila) — muzyka cichnie o 9 dB na 0,6 s, żeby dźwięk gagu wybrzmiał
    ("hak_talerze", ("inspectors", 0)), ("h1_auta", ("cars", -0.4)), ("h1_guma", ("rubber", 0)), ("f_jak", ("chef", 0)),
    ("h1_warsztat", ("workbench", 0.35)), ("h1_szacunek", ("pay", 0.75)), ("m_sedzia", ("ad", 0)), ("pay_dwie", ("detour", 0)),
    ("p_ktos", ("journey", 0)), ("list_salatka", ("changes", 0)), ("list_talerz", ("po", -0.2)), ("str_winni", ("guilty", 0)),
    ("str_para", ("bite", 0)), ("list_klienci", ("customers", 0.1)), ("pow_dyrektor", ("changed", 0)), ("str_duchy", ("gone", -0.2)),
    ("z_kto_placi", ("po", 0.15)), ("kasa_strata", ("2011", 0)), ("t_teksas", ("dollars", 0)), ("t_1900", ("go", 0)),
]
CISZE = [  # (ujęcie, od, do, dB) — muzyka schodzi, zostaje sam dźwięk miejsca
    ("hak_pytanie", ("po", 0.0), ("koniec", 0.0), -10), ("m_sedzia", ("po", 0.0), ("koniec", 0.0), -14),
    ("wol_cykl", ("po", 0.0), ("koniec", 0.0), -60), ("b_pozwolenie", ("po", 0.0), ("koniec", 0.0), -14),
    ("pay_wskazowki", ("po", 0.0), ("koniec", 0.0), -12),
]


def bloki():
    """(temat, od, do) — kolejne wejścia tematów na osi filmu."""
    out = []
    for u in E.UJ:
        a, b = E.START[u[2]]
        t = dane.temat_muzyki(u[2])
        if out and out[-1][0] == t:
            out[-1][2] = b
        else:
            out.append([t, a, b])
    return out


def _rampa(m, od, do, db, wej=0.12, wyj=0.5):
    """Dokłada do obwiedni m (100 Hz) zejście o db między od a do."""
    k = np.arange(len(m)) / 100
    v = np.clip(np.minimum((k - od + wej) / wej, (do + wyj - k) / wyj), 0, 1)
    m += v * db


def miksuj():
    n = int(math.ceil(E.DLUGOSC * SR))
    buf, ile, uzyte = np.zeros((n, 2), np.float32), {}, []
    for temat, a, b in bloki():
        if temat == "cisza":
            continue
        e, j = UTWOR[temat], ile.get(temat, 0)
        ile[temat] = j + 1
        od = KAWALKI[temat][j]
        x = P.wczytaj(e["plik"], 2)
        ost = b >= E.DLUGOSC - 0.01
        d = b - a + (0 if ost else WYJSCIE)
        x = x[int(od * SR):int((od + d) * SR)].copy()
        if len(x) < int((b - a) * SR) - 1:
            raise SystemExit(f"utwór „{e['tytul']}” za krótki na {temat} od {od} s")
        x *= 10 ** ((MUZYKA_DB + STYL.get(temat, 0) - 10 * np.log10(float((x ** 2).mean()) + 1e-12)) / 20)
        wyj = 2.6 if ost else WYJSCIE
        for c in (0, 1):
            x[:, c] = E._obwiednia(x[:, c], WEJSCIE, wyj)
        i = int(round(a * SR))
        m = min(len(x), n - i)
        buf[i:i + m] += x[:m]
        uzyte.append((temat, round(a, 1), round(b, 1), e["tytul"], od))
    ob = np.zeros(int(E.DLUGOSC * 100) + 2)
    for klucz, t in PRZYSTANKI:
        s = E.START[klucz][0] + E.chwila(klucz, t)
        _rampa(ob, s, s + 0.6, -9.0)
    for klucz, od, do, db in CISZE:
        a = E.START[klucz][0]
        _rampa(ob, a + E.chwila(klucz, od), a + E.chwila(klucz, do) - 0.05, db, wyj=0.05)
    g = np.interp(np.arange(n) * (100 / SR), np.arange(len(ob)), 10 ** (ob / 20)).astype(np.float32)
    g *= L.sciszanie(E.okna(), n, SR, POD_LEKTOREM_DB)
    return buf * g[:, None], uzyte


if __name__ == "__main__":
    mix, uzyte = miksuj()
    E.zapisz(mix, E.OUT / "muzyka.wav")
    for temat, a, b, tyt, od in uzyte:
        print(f"{int(a // 60)}:{a % 60:04.1f}–{int(b // 60)}:{b % 60:04.1f}  {temat:10} „{tyt}” od {od} s")
    print(f"muzyka.wav: {len(mix) / SR:.1f} s, RMS {10 * np.log10(float((mix ** 2).mean()) + 1e-12):.1f} dB")
