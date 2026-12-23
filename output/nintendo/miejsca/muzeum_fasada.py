"""Miejsce: Uji, dawna fabryka kart, dziś muzeum, z zewnątrz (PLAN_MIEJSC: muzeum_fasada, plener, jedno ujęcie).

Znak rozpoznawczy: biały budynek z dachem w piłę, na ścianie wyblakły szyld PLAYING CARDS, pod nim nowa tablica MUSEUM.
Bez logo firmy. Paleta: jasny błękit, biel, zieleń żywopłotu.
Ujęcie: mu_fabryka (PO).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "muzeum_fasada"
PLENER = True
P_FAS, Y_Z = 0.60, W.POD_Y
P_BR = 0.70


@KL.klocek
def fasada(seed=8301):
    """Biała fabryka (1500 × 520): dach w piłę, pas okien z szarych szyb, szerokie wejście z ciepłym światłem, wyblakły napis na tynku."""
    b, okn = (244, 242, 234), (142, 178, 196)
    parts = [(KL.P([(150 * i, 96), (150 * i + 118, 12), (150 * i + 150, 96)]), (206, 212, 214), dict(edge=2, shade=0.12)) for i in range(10)]
    parts += [(KL.P([(150 * i + 100, 88), (150 * i + 119, 30), (150 * i + 138, 88)]), okn, dict(cien=0)) for i in range(10)]
    parts += [(KL.R(0, 90, 1500, 520), b, dict(edge=2, kind="gladki", shade=0.05)), (KL.R(0, 90, 1500, 104), KL.sh(b, 0.86), dict(edge=1)), (KL.R(0, 484, 1500, 520), (170, 172, 172), dict(edge=1))]
    for x in (40, 200, 360, 1010, 1170, 1330):
        parts += [(KL.R(x, 270, x + 124, 430), KL.sh(b, 0.84), dict(edge=1)), *[(KL.R(x + 8 + 38 * i, 278 + 50 * j, x + 40 + 38 * i, 322 + 50 * j), KL.sh(okn, 1.0 + 0.06 * ((i + j) % 2)), dict(cien=0)) for i in range(3) for j in range(3)]]
    parts += [(KL.R(560, 352, 940, 520), (200, 60, 52), dict(edge=2)), (KL.R(576, 366, 924, 520), (255, 232, 184), dict(cien=0)), (KL.R(744, 366, 756, 520), (200, 60, 52)), (KL.R(576, 366, 640, 520), (250, 214, 150), dict(edge=1)), (KL.R(860, 366, 924, 520), (250, 214, 150), dict(edge=1))]
    im = KL.sklej(1500, 520, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (750, 170), "PLAYING CARDS", 78, (186, 150, 140), waga=900))


@KL.klocek
def tablica_museum(seed=8303):
    im = KL.sklej(440, 104, [(KL.R(3, 3, 437, 101), (206, 48, 44), dict(edge=3, shade=0.08)), (KL.R(14, 14, 426, 90), (255, 250, 238), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (220, 53), "MUSEUM", 70, (196, 42, 40), waga=900))


@KL.klocek
def zywoplot(w=700, seed=8305):
    """Równo strzyżony żywopłot (w × 130)."""
    import random
    r = random.Random(seed)
    parts = [(KL.R(4, 22, w - 4, 130), (84, 142, 84), dict(edge=2, kind="lisc"))]
    for i in range(int(w / 26)):
        parts.append((KL.E(16 + 26 * i, 26 + r.uniform(-5, 5), 21, 17), KL.sh((92, 154, 88), r.uniform(0.92, 1.12)), dict(edge=1, kind="lisc", cien=0.2)))
        parts.append((KL.E(16 + 26 * i, 70 + r.uniform(-14, 30), 18, 14), KL.sh((78, 136, 80), r.uniform(0.9, 1.12)), dict(edge=0, kind="lisc", cien=0.15)))
    return KL.sklej(w, 130, parts, seed)


@KL.klocek
def brama(seed=8307):
    """Przesuwna brama ze stalowych prętów (520 × 190) na kółkach."""
    k = (118, 126, 136)
    return KL.sklej(520, 190, [(KL.R(4, 10, 516, 24), k, dict(edge=2)), (KL.R(4, 156, 516, 172), k, dict(edge=2)), *[(KL.R(8 + 31.4 * i, 14, 18 + 31.4 * i, 166), KL.sh(k, 1.08), dict(edge=1)) for i in range(17)], *[(KL.E(x, 178, 11, 11), (52, 54, 62), dict(edge=1)) for x in (50, 260, 470)]], seed)


def scena(st, w, t, mus=0.0, br=0.0, buja=0.0):
    """mus — tablica MUSEUM zjechała 0..1; br — położenie lewej krawędzi bramy (x)."""
    W.niebo(st, "dzien", seed=8311, tint=(0.88, 1.04, 1.16))
    st.put(KL.spr("wzgórza Uji", W.arkusz(1500, 260, [(KL.M(KL.E(240, 250, 380, 190), KL.E(1240, 250, 420, 210)), (120, 170, 142), dict(edge=2, kind="lisc")), (KL.M(KL.E(20, 260, 300, 120), KL.E(760, 270, 520, 130), KL.E(1500, 260, 260, 140)), (96, 150, 112), dict(edge=2, kind="lisc"))], 8313), rim=0), 640, Y_Z - 40, 0.42, w=1900, anchor=(0.5, 1.0), shadow=None)
    W.deko(st, "fasada", fasada(), 640, Y_Z + 2, h=500, p=P_FAS, anchor=(0.5, 1.0), napisy=False)
    if mus > 0:
        y = -230 + 550 * mus
        for s_ in (-150, 150):
            st.line([(640 + s_, -420), (640 + s_ + buja, y + 8)], P_FAS + 0.012, width=2.4, color=(120, 116, 110), alpha=0.9)
        W.deko(st, "tablica MUSEUM", tablica_museum(), 640 + buja, y, h=94, p=P_FAS + 0.013, rot=0.25 * buja, napisy=mus > 0.98, oprocz=("czapka strażnika",))
    st.put(KL.spr("ulica", KL.ulica(2600, 260, 0.34, (150, 148, 150), (226, 218, 202), (236, 230, 216), None, seed=8315), rim=0, crop=False, pad=0), 640, Y_Z, 0.68, w=2600, anchor=(0.5, 0.0), shadow=None)
    for x, s_ in ((10, 1), (1290, -1)):
        W.deko(st, f"żywopłot {x}", zywoplot(), x, Y_Z + 34, h=122, p=P_BR - 0.006, anchor=(0.5, 1.0), sx=s_, napisy=False)
    st.put(KL.spr("szyna bramy", W.arkusz(900, 8, [(KL.R(0, 1, 900, 7), (120, 122, 128))], 8317)), 850, Y_Z + 40, P_BR - 0.003, w=1100, anchor=(0.5, 0.5), shadow=None)
    W.deko(st, "brama", brama(), br, Y_Z + 44, h=172, p=P_BR, anchor=(0.0, 1.0), napisy=False)
    for x in (356, 924):
        W.deko(st, f"słup bramy {x}", W.arkusz(56, 230, [(KL.R(4, 26, 52, 230), (240, 236, 226), dict(edge=2, shade=0.1)), (KL.R(0, 6, 56, 30), (206, 60, 52), dict(edge=2))], 8319), x, Y_Z + 46, h=214, p=P_BR + 0.004, anchor=(0.5, 1.0), napisy=False)
    W.rampa(st)


DZIECI = (("dziecko_1", 246, 0.0), ("dziewczynka", 238, 0.16), ("dziecko_3", 252, 0.30), ("dziecko_2", 232, 0.47), ("dziecko_4", 256, 0.62))


def _biegnie(i, t):
    """Ręce biegnącego dziecka (przód, tył), stopnie: na zmianę w przód i w tył, każde trochę inaczej; jedno trzyma dłoń na piersi, jedno macha."""
    f = math.sin(t * 13 + i * 1.3)
    return ((34 + 46 * f, 30 - 46 * f), (20 + 58 * f, 26 - 40 * f), (W.dosieg(lambda s: s["punkt"](190, 300)), 34 - 48 * f), (28 + 40 * f, 62 - 22 * f), (44 + 38 * f, 24 - 52 * f))[i % 5]


def s_mu_fabryka(st, w, t, T):
    """PO, najazd: jasny poranek, zawieszka UJI, KYOTO, 2024; strażnik już rozsuwa bramę dawnej fabryki; na „card factories” najazd na wyblakły
    napis PLAYING CARDS; na „turned into” zjeżdża pod nim tablica MUSEUM; na „museum” dzieci wbiegają w prawo, a strażnik w ostatniej chwili
    łapie czapkę."""
    from podjazd import czapka_szofera
    t_c, t_t, t_m = sl("mu_fabryka", "card"), sl("mu_fabryka", "turned"), sl("mu_fabryka", "museum")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (640, 392)), (t_c - 0.15, (640, 380)), (t_c + 0.3, (640, 330)), (t_t + 0.5, (640, 338)), (t_m - 0.3, (680, 384)), (T, (700, 388))), ruch_="stoi", seed=591, wejscie=(-60, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.02), (t_c - 0.15, 1.06), (t_c + 0.3, 1.40), (t_t + 0.5, 1.34), (t_m - 0.3, 1.10), (T, 1.12)))
    # brama: strażnik pcha ją w prawo od pierwszej klatki
    xs = A.tor(t, (-0.4, 330), (1.9, 812), przestrzal=0.0)
    mus = A.ruch(A.okno(t, t_t - 0.12, t_t + 0.42), 0.0, 0.07)
    buja = 9 * math.exp(-1.8 * max(0.0, t - t_t - 0.4)) * math.sin(6 * (t - t_t))
    scena(st, w, t, mus, xs + 62, buja if mus > 0 else 0.0)
    # strażnik
    t_w = t_m + 0.12  # pęd powietrza podrywa czapkę
    lot = A.okno(t, t_w, t_w + 0.52)
    chwyt = t_w + 0.52
    pcha = t < 1.9
    XG = xs if pcha else A.tor(t, (1.95, 812), (2.5, 950), przestrzal=0.0)
    fl = 1.0 if t < t_t - 0.1 else A.zwrot(t, t_t - 0.1, 1.0, -1.0, dl=0.2) if t < t_w + 0.1 else A.zwrot(t, t_w + 0.12, -1.0, 1.0, dl=0.14)
    gx, gy = None, None
    if t >= t_w:  # łuk czapki: w górę i w prawo, potem w dłoń
        gx = XG - 4 + 86 * lot
        gy = 420 - 150 * math.sin(math.pi * min(1.0, lot * 0.86)) + 8 * lot
    if pcha:
        przod, tyl = W.dosieg((XG + 66, 540)), W.dosieg((XG + 62, 566), "tyl")
    elif t > t_w + 0.18:
        przod, tyl = W.dosieg((gx, gy + 14)), 30
    else:
        przod, tyl = A.tor(t, (1.9, 60), (2.3, 14), (t_t + 0.3, 14), (t_t + 0.6, 24), (t_m, 40), (t_w, 70)), 12
    krok = pcha or 1.95 < t < 2.5
    szk = K.lalka(st, t, "strażnik", "straznik", XG, h=318, flip=fl, wejscie=False, przod=przod, tyl=tyl, hop=(6 if krok else 0) + 22 * math.sin(math.pi * A.okno(t, chwyt - 0.24, chwyt + 0.12)), lean=11 if pcha else A.tor(t, (1.9, 8), (2.2, 0), (t_w, -4), (t_w + 0.3, 7), (chwyt + 0.2, 2)),
                  kiwa=A.tor(t, (0, 4), (t_t, 0), (t_t + 0.3, -14), (t_m - 0.2, -10), (t_w, 4), (t_w + 0.3, -16), (chwyt + 0.2, -8)), mina=[(0.0, "neutral"), (t_t + 0.35, "radosc"), (t_w + 0.02, "strach"), (chwyt + 0.08, "radosc")])
    if gx is None:
        pt = szk.get("punkt_g") or szk["punkt"]
        x, y = pt(156, 104)
        W.rzecz(st, t, "czapka strażnika", czapka_szofera(), x, y, 51, szk["p"], anchor=(0.46, 0.78), rot=szk["rot"], sx=1.0 if szk["flip"] > 0 else -1.0, z=0.07)
    elif t < chwyt:
        W.rzecz(st, t, "czapka strażnika", czapka_szofera(), gx, gy, 51, szk["p"] + 0.004, anchor=(0.46, 0.5), rot=420 * lot)
    else:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "czapka strażnika", czapka_szofera(), hx + 6, hy - 6, 51, szk["p"] + 0.004, anchor=(0.3, 0.6), rot=-12 + 10 * math.exp(-5 * (t - chwyt)) * math.sin(22 * (t - chwyt)))
    # dzieci: jedno za drugim, bliżej nas niż strażnik; pierwsze wchodzi tuż przed słowem
    for i, (key, h, op) in enumerate(DZIECI):
        t0 = t_m - 0.42 + op
        x = -90 + 1150 * (t - t0)
        if t < t0 or x > 1520:
            continue
        K.lalka(st, t, f"dziecko {i}", key, x, h=h, y=W.STOPY + 8, flip=1.0, wejscie=False, hop=17 * abs(math.sin(t * 13 + i * 1.3)), lean=-9 + 3 * math.sin(t * 13 + i), przod=_biegnie(i, t)[0], tyl=_biegnie(i, t)[1], kiwa=-6 + 5 * math.sin(t * 12 + i), mina="radosc", glebia=0.010 + 0.0008 * i, twarz_zakryta=True)
        st.put(KL.spr(f"obłoczek {i % 4}", W.obloczek(seed=51 + i % 4)), x - 70, W.STOPY - 40, W.P_PRZOD + 0.012, h=30 + 8 * math.sin(t * 20 + i), anchor=(0.5, 0.5), alpha=0.5, shadow=None)
    W.zawieszka_czas(st, t, "UJI, KYOTO, 2024", t0=-0.3, trwanie=1.55, x=330, y=92)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.02, 1.02, 1.0))
