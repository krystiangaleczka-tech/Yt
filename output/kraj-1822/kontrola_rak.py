"""Kontrola rąk (reżyser 31.12.2026: „nigdy nie wygina ręki do środka”): każda klatka ujęć, na sucho, bez rysowania.

python3 kontrola_rak.py [ujęcia] [--dowod]  → błąd, gdy łokieć jest po wewnętrznej stronie ręki, gdy ręka stoi w pół zgięcia dłużej niż 0,35 s albo gdy dłoń nie sięga celu.
"""
import sys

import film
import ujecie_01 as U1
import wspolne as C

C.SUCHO, zle = [], 0
arg = [a for a in sys.argv[1:] if a != "--dowod"]
if "--dowod" in sys.argv:  # celowy błąd: wszystkie łokcie w złą stronę, kontrola ma go złapać
    dobry = C.lokiec
    C.lokiec = lambda b, d, lu, lf, strona: dobry(b, d, lu, lf, -strona)


def rysuj(k, t):
    if k != "zap_idea":
        return film.UJ[k][0](t * film.TEMPO(k))
    st = U1.stan(t)  # zatwierdzone ujęcie 1 ma własny kod; liczone są same ręce
    C.reka_ik("bohater", U1.na_kadr(*U1.BARK_P, st), U1.cel(t), U1.LU, U1.LF, 1)
    C.reka_ik("bohater", U1.na_kadr(*U1.BARK_L, st), U1.SPOCZYNEK_L, U1.LU, U1.LF, -1)


def z_wycinkow():
    """Pozy zapisane jako gotowe wycinki (przechodnie, lot): ręce liczone tak samo, tylko raz na pozę."""
    import ludzie as LD
    import ruch as M
    import tlum as TL
    n = bl = 0
    for f, zest in ((M.przechodzien, [(kto, fz, "neutral", r) for kto in LD.OSOBY for fz in range(-1, M.N_FAZ) for r in ("", "gora", "parasol", "walizka")]), (TL.osoba, [(kto, fz, "neutral", r) for kto in LD.OSOBY for fz in (-1, 0, 3, 6, 9) for r in TL.RECE]), (M.poza_b, [(p,) for p in M.POZY])):
        for a in zest:
            C.ZGIECIA.clear()
            f.__wrapped__(*a)
            n += 1
            for kto, r, zg, zew, zas in C.ZGIECIA:
                if not zew or zas > 1.04:
                    bl += 1
                    print("  ", a, kto, r, "łokieć do środka" if not zew else f"dłoń poza zasięgiem ×{zas:.2f}")
    print(f"gotowe pozy: {n}, błędów {bl}")
    return bl


zle += z_wycinkow()
for k in arg or ["zap_idea", *film.DL]:
    n, seria, bl = round(film.dane.CZAS[k] * C.FPS), {}, []
    for f in range(n):
        C.ZGIECIA.clear()
        rysuj(k, f / C.FPS)
        for i, (kto, r, zg, zew, zas) in enumerate(C.ZGIECIA):
            if not zew:
                bl.append(f"{f / C.FPS:.2f} s {kto} {r}: łokieć do środka")
            q = (kto, r)
            seria[q] = seria.get(q, 0) + 1 if zg < 0.9 and zas < 0.97 else 0
            if seria[q] == 9:
                bl.append(f"{f / C.FPS:.2f} s (rozpisane {f / C.FPS * (film.TEMPO(k) if k in film.DL else 1):.2f}) {kto} {r}: ręka stoi w pół zgięcia, {zg:.2f}, zasięg {zas:.2f} (przesuń dłoń)")
            if zas > 1.04 and f % 6 == 0:
                bl.append(f"{f / C.FPS:.2f} s {kto} {r}: dłoń poza zasięgiem ×{zas:.2f}")
    zle += len(bl)
    print(f"{k}: klatek {n}, błędów {len(bl)}", *bl[:14], sep="\n   ")
sys.exit(bool(zle))
