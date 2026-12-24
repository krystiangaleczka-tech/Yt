"""Miejsce: kulisy konferencji, 2007.

Kotary, skrzynie, lustro z żarówkami, stolik z wiadrem lodu, lampka NEXT: B. GATES. Ujęcia: pie_rep, pie_butelka.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "kulisy07"
LUSTRO = (770, 190, 1010, 470)
XJ, XG, X_ST = 470, 752, 604


@KL.klocek
def rama_lustra(seed=3301):
    w, h = LUSTRO[2] - LUSTRO[0] + 60, LUSTRO[3] - LUSTRO[1] + 60
    im = KL.sklej(w, h, [(KL.R(0, 0, w, 32), (170, 116, 74), dict(edge=2)), (KL.R(0, h - 32, w, h), (170, 116, 74), dict(edge=2)), (KL.R(0, 0, 32, h), (170, 116, 74), dict(edge=2)), (KL.R(w - 32, 0, w, h), (170, 116, 74), dict(edge=2))], seed)

    def rys(d):
        for x, y in zarowki():
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 246, 206))
    return KL.warstwa(im, rys)


def zarowki():
    w, h = LUSTRO[2] - LUSTRO[0] + 60, LUSTRO[3] - LUSTRO[1] + 60
    return [(16 + (w - 32) * i / 5, y) for i in range(6) for y in (16, h - 16)] + [(x, 16 + (h - 32) * i / 6) for i in range(1, 6) for x in (16, w - 16)]


@KL.klocek
def skrzynia(w=170, h=110, seed=3303):
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (62, 62, 72), dict(edge=2, shade=0.2)), (KL.R(0, 0, w, 10), (170, 172, 180)), (KL.R(0, h - 10, w, h), (170, 172, 180)), (KL.R(0, 0, 10, h), (170, 172, 180)), (KL.R(w - 10, 0, w, h), (170, 172, 180)), (KL.R(w / 2 - 16, 34, w / 2 + 16, 54), (150, 152, 160), dict(edge=1))], seed)


@KL.klocek
def wiadro_lodu(seed=3305):
    return KL.sklej(120, 110, [(KL.P([(30, 30), (44, 8), (64, 16), (84, 6), (96, 30)]), (222, 238, 246), dict(edge=1, kind="gladki")), (KL.P([(6, 26), (114, 26), (100, 108), (20, 108)]), (176, 184, 196), dict(edge=2, shade=0.25)), (KL.R(2, 20, 118, 34), (206, 212, 222), dict(edge=1))], seed)


@KL.klocek
def lampka_next(on, seed=3307):
    im = KL.sklej(260, 70, [(KL.R(0, 0, 260, 70), (50, 44, 56), dict(edge=2)), (KL.R(8, 8, 252, 62), (250, 214, 130) if on else (110, 96, 100), dict(kind="gladki", edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (130, 36), "NEXT: B. GATES", 27, (120, 40, 40) if on else (70, 60, 66), waga=900))


def scena(st, w, t, next_=True, lampka=True):
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (88, 72, 92), wzor="cegla", wzor_kolor=(76, 60, 80), cokol=(576, (50, 40, 54)), otwory=[("otwor", LUSTRO)], opaska=(170, 116, 74), x0=W.SC_X0, y0=W.SC_Y0, seed=3309))
    W.podloga(st, KL.podloga(2400, 170, "deski", (104, 82, 78), seed=3311))
    for i, x in enumerate((60, 1236)):
        st.put(KL.spr("kotara kulis", KL.sklej(220, 420, [(KL.R(0, 0, 220, 420), (120, 34, 46), dict(edge=2, shade=0.2))] + [(KL.P([(10 + 42 * k, 0), (26 + 42 * k, 0), (30 + 42 * k, 420), (6 + 42 * k, 420)]), (150, 46, 56), dict(edge=0, cien=0.3)) for k in range(5)], 3313)), x, -110, W.P.wzgorza, w=300, h=770, anchor=(0.5, 0.0), rot=0.6 * math.sin(t * 1.1 + i), shadow=(5, 6, 9, 0.4))
    W.rzecz(st, t, "skrzynia 1", skrzynia(), 236, 640, 100, W.P.wzgorza + 0.005)
    W.rzecz(st, t, "skrzynia 2", skrzynia(130, 90, seed=3304), 250, 541, 76, W.P.wzgorza + 0.005)
    if lampka:  # w zbliżeniu wisi już ponad kadrem
        W.deko(st, "NEXT", lampka_next(next_), 470, 180, h=62)
    if next_:
        st.put(W.J.glow(), 470, 212, W.P_DEKO + 0.004, w=400, anchor=(0.5, 0.5), mode="add", alpha=0.36, shadow=None, tint=(1.0, 0.8, 0.5))
    W.mebel(st, t, "stolik", "ku_stolik", KL.stol(190, 140, blat=(150, 110, 80), nogi=(90, 64, 54), seed=3315), X_ST, 136, rzad="przod", glebia=-1.0)
    W.na_meblu(st, t, "wiadro z lodem", wiadro_lodu(), "stolik", 0.4, 72)


def lustro(st, t, rogi=0.0, odbicie=None):
    x0, y0, x1, y1 = LUSTRO
    st.put(KL.spr("tafla", KL.sklej(260, 300, [(KL.R(0, 0, 260, 300), (120, 116, 140), dict(kind="gladki")), (KL.P([(20, 300), (120, 0), (170, 0), (70, 300)]), (134, 130, 154), dict(kind="gladki", edge=0, cien=0))], 3317)), (x0 + x1) / 2, (y0 + y1) / 2, W.P_SC - 0.03, w=280, h=320, anchor=(0.5, 0.5), shadow=None)
    if odbicie:
        s = odbicie()
        if rogi > 0 and s:
            for s_ in (-1, 1):
                for i in range(6):
                    if i / 6 > rogi:
                        continue
                    u = i / 5
                    X, Y = s["punkt"](150 + s_ * (34 + 40 * math.sin(u * 2.4)), 74 - 74 * u)
                    st.put(KL.spr("żarówka rogu", KL.sklej(30, 30, [(KL.E(15, 15, 13, 13), (255, 120, 70), dict(edge=1, kind="gladki"))], 3319)), X, Y, W.P_KOR + 0.004, w=19 - 9 * u, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.3))
                    st.put(W.J.glow(), X, Y, W.P_KOR + 0.005, w=60, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.4, 0.2))
    st.put(KL.spr("rama lustra", rama_lustra()), (x0 + x1) / 2, (y0 + y1) / 2, W.P_SC + 0.006, w=x1 - x0 + 60, anchor=(0.5, 0.5), shadow=(3, 5, 6, 0.4))
    st.put(W.J.glow(), (x0 + x1) / 2, (y0 + y1) / 2, W.P_SC + 0.008, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.26, shadow=None, tint=(1.0, 0.88, 0.64))


TECH = [("technik", 1060, 300), ("techniczka", 1130, 290)]


def s_pie_rep(st, w, t, T):
    """PŚ: Gates wchodzi, Jobs stoi przy stoliku z wodą; na „due” zapala się lampka NEXT: B. GATES; na „representative” w lustrze
    Gatesowi wyrastają papierowe rogi z żarówek; technicy odsuwają się pod ścianę."""
    t_d, t_r = sl("pie_rep", "due"), sl("pie_rep", "representative")
    A.kadr(st, t, T, "PP", na=(660, 384), do=(736, 388), typ_do="PB", ruch_="przejazd", od=t_r - 0.7, przez=0.9, seed=149)
    scena(st, w, t, next_=t >= t_d)
    ch = A.chod(t, (-0.35, 1210), (1.5, XG), krok=8, pochyl=3)
    ro = A.okno(t, t_r, t_r + 0.55)

    def odb():
        return K.lalka(st, t, "odbicie Gatesa", "gates07", ch["x"] + 118 if ch["x"] > XG + 4 else XG + 128, h=290, y=664, rzad="korytarz", flip=-1, przod=12, tyl=12, mina=[(0, "neutral"), (t_r - 1.8, "radosc")])
    lustro(st, t, rogi=ro, odbicie=odb)
    for i, (key, x, h) in enumerate(TECH):
        k = A.gladko(A.okno(t, t_r + 0.15, t_r + 0.6))
        K.lalka(st, t, key, key, x - 10 + 24 * k, h=h, flip=-1, rzad="przy_scianie", y=W.STOPY - 34, lean=-7 * k, przod=16 + 60 * k, tyl=14 + 50 * k, mina=[(0, "neutral"), (t_r + 0.15, "strach")], hop=6 * (0 < k < 1), kiwa=3 * math.sin(t * 2 + i))
    K.lalka(st, t, "jobs07", "jobs07", XJ, flip=1, przod=lambda s: s["punkt"](204, 372), tyl=14, mina=[(0, "neutral"), (0.9, "zdziwienie"), (t_r + 0.3, "zdziwienie")], kiwa=4 * math.sin(t * 1.6))
    K.lalka(st, t, "gates07", "gates07", flip=-1, przod=18 + 40 * A.puls(t, t_r - 1.4, 0.3, 1.2, 0.4), tyl=14, mina=[(0, "neutral"), (t_r - 1.8, "radosc")], mowi=(t_r - 1.9, T - 0.4), kiwa=5 * math.sin(t * 3), **ch)
    W.swiatlo(st, w, t, dim=0.98, extra=(1.05, 0.98, 0.97))


@KL.klocek
def szron_butelki(seed=3321):
    import random
    r = random.Random(seed)
    return KL.sklej(60, 150, [(KL.E(r.uniform(8, 52), r.uniform(50, 145), r.uniform(1.5, 3.5), r.uniform(1.5, 3.5)), (250, 254, 255), dict(edge=0, cien=0, kind="gladki")) for _ in range(34)], seed)


def s_pie_butelka(st, w, t, T):
    """Z: technicy zakrywają oczy; na „just” Jobs sięga do wiadra z lodem; na „cold” wyjmuje oszronioną butelkę; na „water” wciska ją
    Gatesowi w dłoń; Gates patrzy na butelkę, na Jobsa i pierwszy raz obaj się śmieją."""
    t_j, t_c, t_w = sl("pie_butelka", "just"), sl("pie_butelka", "cold"), sl("pie_butelka", "water")
    A.kadr(st, t, T, "PB", na=(650, 420), do=(626, 430), typ_do="Z", ruch_="przejazd", od=t_c - 0.3, przez=0.7, seed=151, wejscie=(-90, 0, 0.9))
    scena(st, w, t, lampka=False)

    def odb():
        return K.lalka(st, t, "odbicie Gatesa", "gates07", XG + 128, h=290, y=664, rzad="korytarz", flip=-1, przod=12, tyl=12, mina=[(0, "neutral"), (t_w + 0.5, "radosc")])
    lustro(st, t, rogi=1.0 - A.okno(t, t_w + 0.35, t_w + 0.8), odbicie=odb)
    for i, (key, x, h) in enumerate(TECH):
        ucz = lambda s: s["punkt"](190, 132)  # noqa: E731
        K.lalka(st, t, key, key, x - 44, h=h, flip=-1, rzad="przy_scianie", y=W.STOPY - 34, lean=-6, przod=ucz, tyl=lambda s: s["punkt"](150, 128), mina="strach", oczy="zamkniete")
    X_W, Y_W = X_ST - 18, 512  # butelka w wiadrze
    MET = (640, 508)  # tu spotykają się dłonie
    ma = t >= t_c - 0.05
    przek = A.gladko(A.okno(t, t_c + 0.1, t_w + 0.05))
    if t < t_c - 0.05:
        prz = A.siega((X_W, Y_W), t, t_j - 0.1, t_j + 0.45, kat0=24)
    elif t < t_w + 0.5:
        prz = lambda s: (X_W + (MET[0] - X_W) * przek, Y_W - 46 * math.sin(math.pi * min(1, przek)) - 4 * przek)  # noqa: E731
    else:
        prz = A.siega(MET, t, t_w, t_w, t_w + 0.5, t_w + 0.9, kat0=20)
    sm = t >= t_w + 0.55
    tr = 5 * math.sin(t * 15) * sm
    j = K.lalka(st, t, "jobs07", "jobs07", XJ + 34, flip=1, przod=prz, tyl=14, mina=[(0, "neutral"), (t_w + 0.55, "radosc")], lean=5 - 4 * sm, kiwa=tr)
    g = K.lalka(st, t, "gates07", "gates07", XG - 10, flip=-1, przod=A.siega((MET[0] + 14, MET[1] + 14), t, t_w - 0.3, t_w + 0.02, kat0=20) if t < t_w + 0.6 else (lambda s: (MET[0] + 26, MET[1] + 4)), tyl=14, mina=[(0, "neutral"), (t_w, "zdziwienie"), (t_w + 0.55, "radosc")], kiwa=8 * A.puls(t, t_w + 0.05, 0.12, 0.3, 0.15) + tr, lean=2)
    if ma:
        hx, hy = j["przod"]["dlon"] if t < t_w + 0.05 else g["przod"]["dlon"]
        for nz, im in (("butelka", R.butelka()), ("szron butelki", szron_butelki())):
            st.put(KL.spr(nz, im, crop=False), hx + 2, hy + 6, W.P_LALKI + 0.009 + (0.0001 if nz != "butelka" else 0), h=104, anchor=(0.5, 0.5), rot=6 * (1 - przek), shadow=(2, 4, 5, 0.4) if nz == "butelka" else None)
        for i in range(5):
            u = (t * 0.7 + i * 0.2) % 1
            st.put(W.J.glow(), hx - 20 + 10 * i + 8 * math.sin(t * 3 + i), hy + 30 + 60 * u, W.P_LALKI + 0.0085, w=60, anchor=(0.5, 0.5), alpha=0.16 * (1 - u), shadow=None, tint=(0.86, 0.94, 1.0))
        if t < t_c + 0.5:
            for i in range(7):
                d = t - t_c + 0.05
                st.put(KL.spr("kostka lodu", KL.sklej(24, 24, [(KL.R(2, 2, 22, 22), (222, 238, 246), dict(edge=1, kind="gladki"))], 3323)), X_W + (i - 3) * 90 * d, Y_W + 20 - 240 * d + 620 * d * d, W.P_LALKI + 0.0095, w=15, anchor=(0.5, 0.5), rot=400 * d * (i - 3), shadow=(1, 2, 2, 0.3))
    else:
        st.put(KL.spr("butelka", R.butelka(), crop=False), X_W, Y_W + 8, W.P_PRZOD - 0.0045, h=104, anchor=(0.5, 0.5), rot=6, shadow=None)
    W.swiatlo(st, w, t, dim=0.98, extra=(1.05, 0.98, 0.97))
