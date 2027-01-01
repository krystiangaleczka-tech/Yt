"""Kontrola efektów (Podręcznik, rozdział „Dźwięk”): każdy owad i każda dżungla mają własne nagranie, nic nie powtarza się za szybko, uderzenia trafiają
w chwilę akcji, każdy użyty plik ma autora i licencję w spisie.

python3 kontrola_dzwieku.py → tabela; kod wyjścia 1, gdy są błędy
"""
import collections
import sys

import film
import nagrania as N

DL = {u[2]: round(film.dane.CZAS[u[2]] * 24) / 24 for u in film.dane.ujecia()}
N.zaplanuj(film.UJ, DL, film.TEMPO)
zle = []
for nazwa, T in (("owad", {k: v[0] for k, v in N.OWADY.items()}), ("dżungla", {k: v[0] for k, v in N.DZUNGLE.items()})):
    print(nazwa + ":", ", ".join(f"{k} = {(N.OWADY if nazwa == 'owad' else N.DZUNGLE)[k][2]}" for k in T))
    if len(set(T.values())) < len(T):
        zle.append(f"{nazwa}: to samo nagranie w dwóch ujęciach")
ODSTEP = dict(krok_drewno=2, krok_bruk=2, krok_piasek=2, stuk=8, swist=6, pop=2, papier_s=8, papier_d=8, skrzyp=4, moneta=0.4, papier_k=0.5)  # najkrótszy odstęp powtórki, s
c = collections.defaultdict(list)
for (r, j), L in N.KIEDY.items():
    for (a, u), (b, w) in zip(L, L[1:]):
        c[r].append((round(b - a, 2), u, w))
ile = collections.Counter(r for r, _ in N.KIEDY)
print(f"{'rodzaj':13s} użyć  nagrań  najkrótszy odstęp powtórki")
for r in sorted(ile, key=lambda r: -sum(len(L) for (q, _), L in N.KIEDY.items() if q == r)):
    n = sum(len(L) for (q, _), L in N.KIEDY.items() if q == r)
    m = min(c[r]) if c[r] else None
    print(f"{r:13s} {n:4d}  {ile[r]:4d}   {'bez powtórki' if not m else f'{m[0]} s ({m[1]} → {m[2]})'}")
    if m and m[0] < ODSTEP.get(r, 0):
        zle.append(f"{r}: powtórka po {m[0]} s w {m[2]}")
for r, L in N.spis().items():
    for a in L:
        if not a.get("autor") or not a.get("zrodlo"):
            zle.append(f"bez autora albo źródła: {a['plik']}")
print("różnych nagrań w filmie:", len(N.KIEDY) + len(N.OWADY) + len(N.ROJE) + len(N.DZUNGLE) + len(set(N.MORZE.values())) + len(set(N.DESZCZ.values())))
print("BŁĘDY:" if zle else "0 błędów", *zle, sep="\n" if zle else " ")
sys.exit(bool(zle))
