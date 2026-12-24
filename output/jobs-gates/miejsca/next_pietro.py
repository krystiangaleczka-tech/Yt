"""Miejsce: gabinet Jobsa na piętrze, nad holem NeXT, 1986.

Biel, szkło, czarna kostka na półce, czerwona nitka schodzi przez podłogę do holu. Ujęcie: next_zajety.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "next_pietro"
OKNO = (300, 130, 720, 400)
DRZWI = (960, 262, 1112, 598)


@KL.klocek
def klebek(seed=2201):
    parts = [(KL.E(30, 30, 28, 28), (206, 44, 40), dict(edge=1, shade=0.25))]
    for a in range(-20, 21, 10):
        parts.append((KL.L([(6 + abs(a) * 0.3, 30 + a), (30, 26 + a * 1.1), (54 - abs(a) * 0.3, 30 + a)], 2), (160, 28, 30), dict(kind="gladki", cien=0.2)))
    return KL.sklej(60, 60, parts, seed)


@KL.klocek
def nozyczki(otw=True, seed=2203):
    m, c = (190, 196, 204), (44, 44, 50)
    a = 12 if otw else 3
    return KL.sklej(60, 100, [(KL.P([(30 - 3, 50), (30 + a, 4), (30 + a + 6, 10), (33, 56)]), m, dict(edge=1)), (KL.P([(33, 50), (30 - a, 4), (24 - a, 10), (27, 56)]), m, dict(edge=1)),
                              (KL.E(18, 80, 14, 16), c, dict(edge=1)), (KL.E(42, 80, 14, 16), c, dict(edge=1)), (KL.E(18, 80, 6, 8), (230, 230, 228), dict(edge=0)), (KL.E(42, 80, 6, 8), (230, 230, 228), dict(edge=0)), (KL.E(30, 54, 4, 4), c)], seed)


def s_next_zajety(st, w, t, T):
    """Z: Jobs kręci się na krześle i podrzuca kłębek czerwonej nitki; na „engineer” zza drzwi zagląda inżynier i pokazuje w dół; na
    „busy” Jobs podnosi palec: jeszcze chwilę, bierze nożyczki i z uśmiechem przecina nitkę."""
    t_e, t_b = sl("next_zajety", "engineer"), sl("next_zajety", "busy")
    A.kadr(st, t, T, "PB", na=(700, 410), do=(600, 440), typ_do="Z", ruch_="przejazd", od=t_b - 0.4, przez=0.6, seed=93)
    W.okno(st, OKNO, KL.okno(420, 270, (90, 92, 100), szpr=(3, 1), seed=2205), KL.widok(620, 380, "deby", "dzien", seed=2207))
    W.drzwi(st, DRZWI, KL.drzwi(152, 336, (60, 60, 66), styl="szyba", seed=2209), KL.sciana(300, 380, (206, 208, 212), wzor="gladka", seed=2211), 0.75 * A.gladko(A.okno(t, t_e - 0.5, t_e - 0.1)))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (240, 240, 238), wzor="gladka", cokol=(576, (50, 50, 56)), otwory=[("okno", OKNO), ("drzwi", DRZWI)], opaska=(96, 98, 106), x0=W.SC_X0, y0=W.SC_Y0, seed=2213))
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (196, 160, 116), seed=2215))
    W.deko(st, "półka", KL.sklej(170, 14, [(KL.R(0, 0, 170, 14), (50, 50, 56), dict(edge=1))], 2217), 846, 330, h=14)
    W.rzecz(st, t, "kostka na półce", R.kostka(), 846, 331, 88, W.P_SC + 0.01)
    X = 540
    ob = math.sin(t * 2.6) if t < t_b - 0.35 else 1.0
    f = (1 if ob > 0 else -1) * max(0.35, min(1, abs(ob) * 2.2))
    W.mebel(st, t, "krzesło obrotowe", "np_krzeslo", (KL.krzeslo(200, (60, 60, 66), styl="stolek", seed=2219), {}), X, 118, rzad="lalki", glebia=-0.6)
    pod = abs(math.sin(t * 3.4)) if t < t_b - 0.3 else 0.0
    ciach = t_b + 0.95
    uci = t >= ciach
    if t < t_b - 0.3:
        prz, ty = (lambda s: (s["x"] + 74 * s["flip"], 500 - 10 * pod)), 24
    else:
        prz = (lambda s: A.siega(s["punkt"](238, 118), t, t_b - 0.3, t_b - 0.02, kat0=50)(s)) if t < t_b + 0.5 else A.siega((X + 92, 556), t, t_b + 0.5, t_b + 0.85, kat0=100)
        ty = lambda s: (s["x"] + 62, 508)  # noqa: E731
    j = K.lalka(st, t, "jobs90", "jobs90", X, y=W.y_siedzi("jobs90", 312, 604), siedzi=True, nogi=706, flip=f, przod=prz, tyl=ty, mina=[(0, "radosc"), (t_e + 0.5, "neutral"), (t_b, "neutral"), (t_b + 0.6, "radosc")], oczy=None)
    # kłębek i nitka przez podłogę
    hx, hy = j["przod"]["dlon"] if t < t_b - 0.3 else j["tyl"]["dlon"]
    bx, by = hx, hy - 16 - 92 * pod
    st.put(KL.spr("kłębek", klebek()), bx, by, W.P_LALKI + 0.012, h=44, anchor=(0.5, 0.5), rot=t * 220 % 360 if pod else 20, shadow=(2, 4, 4, 0.35))
    dz = (X + 130, 690)
    st.put(KL.spr("dziura w podłodze", KL.sklej(60, 16, [(KL.E(30, 8, 28, 7), (40, 34, 34), dict(kind="gladki", edge=1))], 2221)), dz[0], dz[1], W.P.wzgorza + 0.02, w=46, anchor=(0.5, 0.5), shadow=None)
    if not uci:
        R.nitka(st, (bx + 10, by + 8), dz, W.P_LALKI + 0.011, zwis=20 if t < t_b else 4, drg=1.0, t=t)
    else:
        d = t - ciach
        R.nitka_pts(st, [(bx + 10, by + 8), (bx + 24 + 6 * math.sin(d * 14), by + 30), (bx + 14 + 14 * math.sin(d * 14), by + 56)], W.P_LALKI + 0.011)
        if d < 0.35:
            k = d / 0.35
            R.nitka_pts(st, [(X + 96 + 20 * k, 556 + 130 * k), (X + 110, 600 + 80 * k), dz], W.P_LALKI + 0.011)
    if t > t_b + 0.4:
        W.w_dloni(st, t, "nożyczki", nozyczki(t < ciach), j, (0.5, 0.82), 76, rot=58)
    # inżynier w drzwiach
    k = A.gladko(A.okno(t, t_e - 0.25, t_e + 0.1))
    if k > 0:
        K.lalka(st, t, "inz_next", "inz_next", 1190 - 144 * k, h=306, flip=-1, rzad="przy_scianie", przod=lambda s: (s["x"] - 64, 560 + 10 * math.sin(t * 11)), tyl=12, lean=-8 * k, mina=[(0, "zdziwienie"), (t_b, "neutral"), (ciach, "strach")])
    W.swiatlo(st, w, t, extra=(1.02, 1.0, 0.97))
