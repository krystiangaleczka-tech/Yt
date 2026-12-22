"""Miejsce: sala muzeum z długą ladą i piłkami na torach, 2024 (PLAN_MIEJSC: muzeum, dwa ujęcia, finał filmu).

Znak rozpoznawczy: składane ramiona w rękach gości, czerwone i żółte piłki na jasnej ladzie. Na ścianie trzy gabloty z filmu: karty,
złożone ramię, szary klocek. Bez logo. Na dole rampa z lampkami, które w ostatnim ujęciu gasną.
Ujęcia: mu_monety (PP, przejazd wzdłuż lady, starszy pan goni piłkę), mu_koniec (Z, ramię ku nam, światła gasną).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "muzeum"
DREWNO = (222, 190, 142)
X_L0, X_L1 = -140, 956  # lada
Y_BL = 566  # blat
P_LADA = W.P_PRZOD
CZERW, ZOLTA = (214, 52, 44), (244, 190, 58)
# goście za ladą: (nazwa, lalka, x, wysokość, kierunek)
GOSCIE = (("mama", "mama", 62, 306, 1.0), ("dziecko 0", "dziecko_1", 246, 258, 1.0), ("tata", "tata", 440, 318, 1.0), ("dziewczynka", "dziewczynka", 640, 262, 1.0), ("dziecko 4", "dziecko_4", 836, 264, -1.0))
LAMPKI = tuple(130 + 170 * i for i in range(7))


@KL.klocek
def sciana(seed=8401):
    """Ciepła biała ściana z pionowych paneli, dołem drewno."""
    return KL.sciana(W.SC_W, W.SC_H, (246, 240, 228), wzor="gladka", boazeria=(452, DREWNO, "listwy"), gzyms=(70, KL.sh(DREWNO, 0.9)), x0=W.SC_X0, y0=W.SC_Y0, seed=seed)


@KL.klocek
def gablota(co="karty", seed=8403):
    """Gablota na ścianie (190 × 170): drewniana rama, ciemne tło, w środku karty z kwiatem | złożone ramię | szary klocek."""
    parts = [(KL.R(2, 2, 188, 168), KL.sh(DREWNO, 0.8), dict(edge=2, shade=0.12)), (KL.R(16, 16, 174, 154), (62, 66, 84), dict(edge=1, kind="gladki"))]
    if co == "karty":
        for i, (x, k) in enumerate(((42, CZERW), (76, (70, 110, 90)), (110, ZOLTA))):
            parts += [(KL.R(x, 44 + 6 * (i % 2), x + 30, 122 + 6 * (i % 2)), (30, 28, 34), dict(edge=1)), (KL.R(x + 3, 47 + 6 * (i % 2), x + 27, 119 + 6 * (i % 2)), (250, 240, 216), dict(cien=0)), (KL.E(x + 15, 74 + 6 * (i % 2), 9, 9), k, dict(edge=1)), (KL.L([(x + 15, 84), (x + 13, 114)], 3), (60, 90, 60), dict(cien=0))]
    elif co == "ramie":
        for i in range(5):
            x = 38 + 20 * i
            parts += [(KL.L([(x, 52), (x + 20, 118)], 8), (178, 130, 76), dict(edge=1)), (KL.L([(x, 118), (x + 20, 52)], 8), (206, 160, 100), dict(edge=1))]
        parts += [(KL.L([(138, 70), (160, 58)], 9), CZERW, dict(edge=1)), (KL.L([(138, 100), (160, 112)], 9), CZERW, dict(edge=1))]
    im = KL.sklej(190, 170, parts, seed)
    if co == "klocek":
        a = W.szary_klocek(112)
        im.alpha_composite(a, (95 - a.size[0] // 2, 29))
    return im


@KL.klocek
def lada(seed=8405):
    """Długa lada (1100 × 170): jasny blat z rowkami torów, biały front w drewnianej ramie, czerwona listwa."""
    parts = [(KL.R(8, 24, 1092, 168), (250, 246, 236), dict(edge=2, shade=0.06)), (KL.R(8, 40, 1092, 52), CZERW, dict(cien=0.1)), (KL.R(0, 2, 1100, 28), DREWNO, dict(edge=2)), (KL.R(4, 8, 1096, 12), KL.sh(DREWNO, 0.72), dict(cien=0)), (KL.R(4, 17, 1096, 21), KL.sh(DREWNO, 0.72), dict(cien=0))]
    parts += [(KL.R(30 + 212 * i, 66, 222 + 212 * i, 158), KL.sh((250, 246, 236), 0.93), dict(edge=1)) for i in range(5)]
    return KL.sklej(1100, 170, parts, seed)


@KL.klocek
def szczelina(seed=8407):
    """Mosiężny automat na żetony (46 × 54) ze szczeliną."""
    return KL.sklej(46, 54, [(KL.R(3, 8, 43, 54), (214, 170, 84), dict(edge=2, shade=0.16)), (KL.R(0, 2, 46, 12), (236, 196, 110), dict(edge=1)), (KL.R(20, 4, 26, 30), (44, 36, 34), dict(cien=0))], seed)


@KL.klocek
def zeton(seed=8409):
    return KL.sklej(26, 26, [(KL.E(13, 13, 12, 12), (246, 200, 80), dict(edge=2, shade=0.2)), (KL.E(13, 13, 6, 6), (214, 160, 50), dict(edge=0))], seed)


@KL.klocek
def lampka_rampy(swieci=True, seed=8411):
    """Lampka rampy (70 × 46) w blaszanej muszli, tyłem do widowni."""
    k = (96, 74, 60)
    return KL.sklej(70, 46, [(KL.E(35, 40, 33, 34), k, dict(edge=2, shade=0.2)), (KL.E(35, 14, 17, 8), (255, 236, 176) if swieci else (64, 54, 52), dict(edge=0, cien=0)), (KL.R(0, 38, 70, 46), KL.sh(k, 0.7), dict(edge=1))], seed + swieci)


def scena(st, w, t, lampki=(1.0,) * 7, pilki=True):
    W.sciana(st, sciana())
    for x, co in ((236, "karty"), (560, "ramie"), (884, "klocek")):
        W.deko(st, f"gablota {co}", gablota(co), x, 214, h=132, napisy=False)
        st.put(W.J.glow(), x, 280, W.P_DEKO + 0.002, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.22, shadow=None, tint=(1.0, 0.9, 0.7))
    W.podloga(st, KL.podloga(2200, 260, "kafle", (226, 214, 194), (214, 200, 178), seed=8413))
    for i, x in enumerate((398, 722, 1060)):
        W.lampa(st, t, x, KL.lampa("klosz", (236, 90, 66), seed=8415), h=92, y=-20, seed=8416 + i, alpha=0.2, w_swiatla=420)
    W.deko(st, "lada", lada(), (X_L0 + X_L1) / 2, W.STOPY + 14, h=W.STOPY + 14 - Y_BL + 4, p=P_LADA, anchor=(0.5, 1.0), sx=1.0, napisy=False)
    if pilki:  # piłki toczą się po tylnym torze bez końca
        for i in range(6):
            x = X_L0 + (i * 190 + 150 * t) % (X_L1 - X_L0 - 20)
            W.rzecz(st, t, f"piłka w torze {i}", W.pilka(16, (CZERW, ZOLTA)[i % 2], seed=66 + i % 2), x, Y_BL - 1, 27, P_LADA + 0.001, anchor=(0.5, 0.96), rot=(x * 4) % 360)
    for i, (n, key, x, h, f) in enumerate(GOSCIE):
        W.rzecz(st, t, f"automat na żetony {i}", szczelina(), x - 62 * f, Y_BL + 10, 40, P_LADA + 0.003)
    W.rampa(st)
    for x, k in zip(LAMPKI, lampki):
        st.put(KL.spr(f"lampka rampy {k > 0.5}", lampka_rampy(k > 0.5)), x, W.RAMPA + 16, P.rampa + 0.002, h=34, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.4))
        if k > 0:
            st.put(W.J.glow(), x, W.RAMPA - 20, P.rampa + 0.003, w=250, anchor=(0.5, 0.5), mode="add", alpha=0.34 * k, shadow=None, tint=(1.0, 0.84, 0.52))


def starszy(st, t, x, fl, cel, chwyt, **kw):
    """Elegancki starszy pan z własnym ramieniem, na podłodze za końcem lady."""
    uch = (x + 46 * fl, 540)
    r = W.ramie(st, t, "ramię starszego pana", uch[0], uch[1], cel, W.P_PRZOD + 0.008, n=8, dl=32, chwyt=chwyt, szcz=52)
    return K.lalka(st, t, "starszy pan", "starszy_pan", x, h=316, flip=fl, wejscie=False, przod=W.dosieg(r["gora"]), tyl=W.dosieg(r["dol"], "tyl"), **kw)


X_SP = 1118  # gdzie starszy pan staje na końcu


def s_mu_monety(st, w, t, T):
    """PP, panorama w prawo: piłki już się toczą, rząd dorosłych i dzieci ze składanymi ramionami; na „coins” żetony wpadają w szczeliny; na
    „rolling balls” ramiona strzelają jedno po drugim i łapią piłki; na „folding arm” elegancki starszy pan goni po sali piłkę, która mu ucieka."""
    t_c, t_r, t_f = sl("mu_monety", "coins"), sl("mu_monety", "rolling"), sl("mu_monety", "folding")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (330, 470)), (t_c, (380, 478)), (t_r, (500, 478)), (t_r + 0.9, (720, 474)), (t_f - 0.1, (930, 462)), (t_f + 0.3, (1010, 458)), (T, (990, 460)), przestrzal=0.0), ruch_="stoi", seed=597, wejscie=(-90, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.24), (t_c, 1.34), (t_r, 1.30), (t_f - 0.1, 1.22), (t_f + 0.3, 1.34), (T, 1.30)))
    scena(st, w, t)
    for i, (n, key, x, h, f) in enumerate(GOSCIE):
        tz, ta = t_c - 0.02 + 0.13 * i, t_r - 0.04 + 0.24 * i
        xs, ys = x - 62 * f, Y_BL - 28
        kid = h < 290
        uy = Y_BL - (22 if kid else 34)
        wy = A.ruch(A.okno(t, ta, ta + 0.16), 0.0, 0.05) * (1 - 0.62 * A.gladko(A.okno(t, ta + 0.42, ta + 0.8)))
        wy_ = A.okno(t, ta - 0.1, ta + 0.1)
        zl = A.okno(t, ta + 0.2, ta + 0.3)  # szczęki zamykają się na piłce
        pod = A.gladko(A.okno(t, ta + 0.4, ta + 0.8))
        L = 34 + (58 if kid else 18 if i == 0 else 42) * wy + 4 * math.sin(t * 6 + i) * (t < ta)
        ux = x + 46 * f
        cel = (ux + L * f, uy + 12 * wy - (30 if kid else 4) * pod)  # dorosły trzyma piłkę nisko, żeby nie zasłonić sąsiada
        r = W.ramie(st, t, f"ramię {i}", ux, uy, cel, P_LADA + 0.006 + 0.0006 * i, n=7, dl=27, chwyt=(0.25 + 0.75 * wy_) * (1 - 0.8 * zl), szcz=44)
        # żeton: z dłoni do szczeliny
        wrz = A.okno(t, tz - 0.3, tz)
        if t < tz + 0.02:
            dl = (xs + 4 * f, ys - 40 + 26 * wrz ** 2)
            W.rzecz(st, t, f"żeton {i}", zeton(), dl[0], dl[1] + 8, 20, P_LADA + 0.004, anchor=(0.5, 0.5))
            tyl = W.dosieg((dl[0], dl[1]), "tyl")
        else:
            tyl = W.dosieg(W.mix((xs, ys - 14), r["dol"], A.gladko(A.okno(t, tz + 0.05, tz + 0.3))), "tyl")
        if t > ta + 0.2:  # złapana piłka
            W.rzecz(st, t, f"złapana piłka {i}", W.pilka(16, (ZOLTA, CZERW)[i % 2], seed=66 + (i + 1) % 2), cel[0] + 24 * f, cel[1], 26, P_LADA + 0.0065, anchor=(0.5, 0.5), rot=20 * pod)
        elif t > ta - 0.6:  # jedzie prosto pod ramię
            q = (t - ta - 0.2) / 0.8
            W.rzecz(st, t, f"złapana piłka {i}", W.pilka(16, (ZOLTA, CZERW)[i % 2], seed=66 + (i + 1) % 2), ux + (58 + (34 if kid else -6 if i == 0 else 18) + 24) * f + 150 * q, Y_BL - 1 - 12, 26, P_LADA + 0.0045, anchor=(0.5, 0.5), rot=(q * 400) % 360)
        K.lalka(st, t, n, key, x, h=h, flip=f, wejscie=False, przod=W.dosieg(r["gora"]), tyl=tyl, hop=9 * abs(math.sin(t * 9 + i)) * A.okno(t, ta + 0.45, ta + 0.5) * (1 - A.okno(t, ta + 1.1, ta + 1.3)), lean=A.tor(t, (0, 2), (ta - 0.06, -4), (ta + 0.12, 7), (ta + 0.6, 0)), kiwa=A.tor(t, (0, 4), (tz - 0.2, 12), (tz + 0.3, 6), (ta, 8), (ta + 0.5, -4)) + 2 * math.sin(t * 3 + i),
                mina=[(0.0, "neutral"), (tz + 0.1, "radosc" if i % 2 else "neutral"), (ta, "zdziwienie"), (ta + 0.4, "radosc")])
    # starszy pan: piłka odbija się od ściany z prawej i wraca mu nad ramieniem
    t0 = t_f - 0.75
    xb = A.tor(t, (t0, 1020), (t_f - 0.1, 1290), (t_f + 0.45, 962), (T, 1004), przestrzal=0.0)
    yb = 640 - 118 * abs(math.sin((t - t0) * 6.2))
    if t > t0:
        W.rzecz(st, t, "uciekająca piłka", W.pilka(20, CZERW, seed=69), xb, yb, 38, W.P_PRZOD + 0.02, anchor=(0.5, 0.5), rot=(xb * 3) % 360)
    xp = A.tor(t, (t0 - 0.2, 1050), (t_f - 0.05, 1186), (t_f + 0.35, 1186), (T - 0.35, X_SP), przestrzal=0.02)
    fl = 1.0 if t < t_f - 0.02 else A.zwrot(t, t_f - 0.02, 1.0, -1.0, dl=0.14)
    f = 1.0 if fl > 0 else -1.0
    cel = (xp + 46 * f + f * (52 + 56 * abs(math.sin(t * 8))) * (1 if t > t0 else 0.6), 560 + 26 * math.sin(t * 8))
    starszy(st, t, xp, f, cel, 0.5 + 0.5 * math.sin(t * 16), hop=11 * abs(math.sin(t * 12)) * (t > t0 - 0.2), lean=A.tor(t, (0, 0), (t0, 8), (t_f, 4), (t_f + 0.3, 9), (T, 6)), kiwa=6 + 5 * math.sin(t * 10), mina=[(0.0, "neutral"), (t0, "radosc"), (t_f, "zdziwienie"), (t_f + 0.45, "radosc")])
    W.swiatlo(st, w, t, dim=1.02, extra=(1.03, 1.0, 0.96))


@KL.klocek
def ramie_ku_nam(k=24, otw=10, seed=8421):
    """Składane ramię w skrócie, prosto na widza (800 × 620): te same drewniane listewki i czerwone szczęki co w całym filmie (W.ramie),
    rosną od dłoni dziewczynki (400, 60) w dół, do chwytaka przy obiektywie. k = 0..24 — wysunięcie, otw = 0..10 — rozwarcie szczęk."""
    a, b, guma = W.RAMIE_BARWY["drewno"]
    k_, o_ = k / 24, otw / 10
    N = 6
    sk = lambda i: 0.22 + (0.10 + 0.62 * k_) * (i / N) ** 1.4  # noqa: E731
    pol = lambda i: (150 - 66 * k_) * sk(i)  # noqa: E731
    c = [(400 + 30 * k_ * (i / N) ** 1.5, 60 + (46 + 150 * k_) * (0.35 * (i / N) + 0.65 * (i / N) ** 1.7)) for i in range(N + 1)]
    l_, p_ = [(x - pol(i), y) for i, (x, y) in enumerate(c)], [(x + pol(i), y) for i, (x, y) in enumerate(c)]
    parts = []
    for i in range(N):
        gr = 30 * (sk(i) + sk(i + 1)) / 2
        parts += [(KL.L([p_[i], l_[i + 1]], gr), KL.sh(b, 0.94), dict(edge=2, shade=0.1)), (KL.L([l_[i], p_[i + 1]], gr), a, dict(edge=2, shade=0.1))]
        mx, my = (c[i][0] + c[i + 1][0]) / 2, (c[i][1] + c[i + 1][1]) / 2
        parts.append((KL.E(mx, my, gr * 0.2, gr * 0.2), (92, 84, 80), dict(edge=0)))
    # szczęki: kształt z W._szczeka (wygięta listewka, na końcu czerwona guma), powiększony, zawias na końcu nożyc
    S_ = 3.5 * sk(N)
    for zn, (px, py) in ((-1, l_[N]), (1, p_[N])):
        ka = math.radians(6 + 30 * o_)
        zaw = (px + (c[N][0] - px) * 0.45, py)

        def P_(pts):  # noqa: B023
            out = []
            for u_, v_ in pts:
                wz, bk = u_ - 6, 33 - v_  # wzdłuż ramienia, w bok
                wz, bk = wz * math.cos(ka) - bk * math.sin(ka) * 0.35, bk * math.cos(ka) + wz * math.sin(ka)
                out.append((zaw[0] + zn * bk * S_ * 1.12, zaw[1] + wz * S_ * 0.86))  # noqa: B023
            return KL.P(out)
        parts += [(P_([(2, 27), (12, 17), (24, 9), (38, 5), (52, 5), (61, 11), (54, 18), (40, 18), (28, 22), (18, 30), (10, 39), (3, 37)]), KL.sh(b, 1.04), dict(edge=3, shade=0.12)),
                  (P_([(50, 1), (62, 2), (71, 8), (74, 17), (72, 26), (62, 30), (52, 24), (46, 13)]), guma, dict(edge=3, shade=0.18)), (P_([(56, 7), (65, 9), (67, 18), (61, 23), (54, 16)]), KL.sh(guma, 1.22), dict(edge=0, cien=0))]
        nx, ny = zaw
        parts.append((KL.E(nx, ny, 13 * sk(N), 13 * sk(N)), (92, 84, 80), dict(edge=1)))
    return KL.sklej(800, 620, parts, seed)


@KL.klocek
def ciemnosc():
    from PIL import Image
    return Image.new("RGBA", (64, 40), (10, 8, 14, 255))


def s_mu_koniec(st, w, t, T):
    """Z, odjazd (ciąg): dziewczynka za ladą wysuwa ramię ku kamerze; na „plans” za nią zjeżdża na nitkach pusta tablica PLANS z jedną
    pinezką, zasłania gabloty, wisi przez całe „long gone” i dopiero na „the toy” odjeżdża w górę; na „nobody asked for” chwyt otwiera się tuż przed nami; na „still reaching” lampki rampy gasną jedna po
    drugiej; ostatnie gaśnie ramię, wciąż otwarte."""
    from gabinet import pinezka, tablica_plans
    t_p, t_l, t_b, t_n, t_s = sl("mu_koniec", "plans"), sl("mu_koniec", "long"), sl("mu_koniec", "but"), sl("mu_koniec", "nobody"), sl("mu_koniec", "still")
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (662, 470)), (t_p, (640, 412)), (t_b, (640, 410)), (t_n - 0.15, (672, 556)), (t_n + 0.05, (680, 566)), (t_n + 0.4, (684, 572)), (t_s, (682, 566)), (T, (680, 558))), ruch_="stoi", seed=599, wejscie=(70, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 0.98), (t_p, 0.80), (t_b, 0.84), (t_n, 0.98), (t_n + 0.4, 0.97), (t_s, 0.94), (T, 0.86)))
    gas = [t_s - 0.05 + 0.15 * i for i in (0, 6, 1, 5, 2, 4, 3)]
    kol = sorted(range(7), key=lambda j: (0, 6, 1, 5, 2, 4, 3).index(j))
    moc = [1.0] * 7
    for n_, j in enumerate(kol):  # od brzegów do środka
        moc[j] = 1.0 - A.okno(t, t_s - 0.05 + 0.15 * n_, t_s + 0.02 + 0.15 * n_)
    del gas
    jas = sum(moc) / 7
    scena(st, w, t, moc)
    # tablica PLANS: na nitkach zza górnej krawędzi i z powrotem
    zj = A.ruch(A.okno(t, t_p - 0.40, t_p + 0.02), 0.0, 0.06) * (1 - A.gladko(A.okno(t, t_b + 0.12, t_b + 0.62)) ** 2)
    if zj > 0.001:
        XT, YT = 640, -330 + 498 * zj
        rot = 2.4 * math.sin(t * 5) * math.exp(-0.8 * max(0.0, t - t_p))
        for s_ in (-110, 110):
            st.line([(XT + s_, -460), (XT + s_, YT + 6)], W.P_LALKI - 0.022, width=2, color=(120, 108, 92), alpha=0.9)
        W.deko(st, "tablica PLANS", tablica_plans(), XT, YT, h=236, p=W.P_LALKI - 0.021, rot=rot, napisy=t_p + 0.1 < t < t_b + 0.1, oprocz=("dziewczynka",))
        a_ = math.radians(rot)
        W.rzecz(st, t, "pinezka", pinezka(), XT + 84 - math.sin(a_) * 112, YT + 112 + math.sin(a_) * 84, 22, W.P_LALKI - 0.020, anchor=(0.5, 0.5))
    # goście w tle: zostali na swoich miejscach, patrzą na dziewczynkę
    wys = A.tor(t, (0.0, 0.16), (0.5, 0.46), (t_l, 0.52), (t_b + 0.35, 0.60), (t_n - 0.28, 0.60), (t_n - 0.02, 1.0), (T, 1.0), przestrzal=0.0)
    otw = A.tor(t, (0.0, 0.25), (t_n - 0.1, 0.15), (t_n + 0.14, 1.0), (T, 1.0), przestrzal=0.05)
    for i, (n, key, x, h, f) in enumerate(GOSCIE):
        if n == "dziewczynka":
            continue
        pn = {"mama": 4, "tata": 4, "dziecko 4": 12}.get(n, 30)
        dl_ = {"tata": 16, "dziecko 4": 8}.get(n, 22)
        uy = Y_BL - (22 if h < 290 else 34)
        ku = 1.0 if x < 640 else -1.0
        r = W.ramie(st, t, f"ramię {i}", x + 46 * f, uy, (x + (46 + 34 + dl_) * f, uy + 4 - pn), P_LADA + 0.006 + 0.0006 * i, n=7, dl=27, chwyt=0.2, szcz=44)
        W.rzecz(st, t, f"złapana piłka {i}", W.pilka(16, (ZOLTA, CZERW)[i % 2], seed=66 + (i + 1) % 2), x + (46 + 34 + dl_ + 24) * f, uy + 4 - pn, 26, P_LADA + 0.0065, anchor=(0.5, 0.5))
        K.lalka(st, t, n, key, x, h=h, flip=ku if ku == f else f, wejscie=False, przod=W.dosieg(r["gora"]), tyl=W.dosieg(r["dol"], "tyl"), lean=1.5 * math.sin(t * 1.4 + i), kiwa=5 * math.sin(t * 1.7 + i), mina="radosc", mrugaj=True, twarz_zakryta=n == "mama")  # mama stoi dalej przy ladzie, za lewą krawędzią kadru
    starszy(st, t, X_SP, -1.0, (X_SP - 46 - 52, 560), 0.4, lean=2, kiwa=4 + 2 * math.sin(t * 2), mina="radosc", hop=0)
    # dziewczynka: obie dłonie na rączkach, z wysiłkiem wysuwa ramię ku nam
    XR, YR = 688, Y_BL - 30
    pcha = A.puls(t, 0.1, 0.2, 0.2, 0.2) + A.puls(t, t_n - 0.28, 0.2, 0.3, 0.4)
    K.lalka(st, t, "dziewczynka", "dziewczynka", 640, h=262, flip=1.0, wejscie=False, przod=W.dosieg((XR + 2, YR - 18 + 6 * pcha)), tyl=W.dosieg((XR + 2, YR + 16 - 6 * pcha), "tyl"), lean=A.tor(t, (0, 2), (0.4, 7), (t_l, 3), (t_n - 0.3, 2), (t_n, 9), (t_n + 0.6, 5)), kiwa=A.tor(t, (0, 6), (0.5, 0), (t_b, -2), (t_n, 2), (t_n + 0.5, -6), (T, -6)),
            mina=[(0.0, "neutral"), (t_l + 0.2, "neutral"), (t_n + 0.05, "radosc")])
    # ciemność kładzie się na sali, ramię jest bliżej nas niż ona
    if jas < 1:
        st.put(KL.spr("ciemność", ciemnosc(), rim=0, crop=False, pad=0), 640, 380, 0.900, w=4200, anchor=(0.5, 0.5), alpha=min(0.985, 0.985 * (1 - jas) ** 0.8), shadow=None)
    drga = 1.2 * math.sin(t * 7) * (t > t_n)
    skala = 0.44
    W.rzecz(st, t, "ramię ku nam", ramie_ku_nam(int(round(24 * max(0.0, min(1.0, wys)))), int(round(10 * max(0.0, min(1.0, otw))))), XR, YR + drga, 620 * skala, 0.902, anchor=(0.5, 60 / 620))
    if jas < 1:
        st.put(W.J.glow(), XR + 10, YR + 110, 0.9025, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.12 * (1 - jas), shadow=None, tint=(1.0, 0.84, 0.56))
    kon = A.gladko(A.okno(t, T - 1.0, T - 0.45))
    W.swiatlo(st, w, t, dim=1.02 * (1 - kon), extra=(1.03, 1.0, 0.96))
