"""Miejsce: siedziba Apple tonie w trawniku jak statek, 1997.

Burzowe niebo, zieleń trawy, czerwone cyfry. Ujęcia: app_tonie, app_powrot.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "apple97_zewn"
PLENER = True
FW, FH = 620, 520
OKNA = [(50 + 140 * i, 60 + 150 * j, 150 + 140 * i, 160 + 150 * j) for j in range(3) for i in range(4)]
XF, Y_TRAWA = 640, 560


@KL.klocek
def trawnik(seed=2801):
    import random
    r = random.Random(seed)
    k = (96, 146, 76)
    pts = [(0, 40)] + [(x, 22 + 12 * math.sin(x * 0.011)) for x in range(0, 2801, 40)] + [(2800, 300), (0, 300)]
    parts = [(KL.P(pts), k, dict(edge=3, shade=0.2))]
    for _ in range(90):
        x, y = r.uniform(10, 2780), r.uniform(40, 260)
        parts.append((KL.P([(x, y), (x + 5, y - 18), (x + 10, y), (x + 18, y - 14), (x + 21, y + 2)]), KL.sh(k, r.uniform(0.82, 1.25)), dict(edge=1, cien=0.2)))
    return KL.sklej(2800, 300, parts, seed)


@KL.klocek
def cyfra(c, seed=2803):
    im = KL.sklej(56, 66, [(KL.R(2, 2, 54, 64), (250, 240, 226), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (28, 34), c, 54, (206, 40, 36), waga=900))


@KL.klocek
def wiadro(seed=2805):
    return KL.sklej(60, 60, [(KL.P([(4, 10), (56, 10), (48, 58), (12, 58)]), (130, 140, 152), dict(edge=1, shade=0.2)), (KL.E(30, 10, 26, 6), (90, 98, 110), dict(edge=1))], seed)


@KL.klocek
def banknot(seed=2807):
    im = KL.sklej(80, 40, [(KL.R(0, 0, 80, 40), (150, 190, 140), dict(edge=1)), (KL.R(6, 5, 74, 35), (190, 216, 174), dict(kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (40, 21), "$", 28, (60, 110, 70), waga=900))


@KL.klocek
def szyld_dach(seed=2809):
    im = KL.sklej(260, 90, [(KL.R(20, 60, 30, 90), (90, 90, 98)), (KL.R(230, 60, 240, 90), (90, 90, 98)), (KL.R(0, 0, 260, 66), (236, 234, 228), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (130, 34), "APPLE", 50, (70, 72, 80), waga=900))


def niebo(st, t, jasno=0.0):
    W.niebo(st, "deszcz", seed=2811)
    st.put(KL.spr("wzgórza burzowe", KL.sklej(1400, 160, [(KL.P([(0, 160), (0, 80), (260, 30), (560, 90), (860, 20), (1150, 76), (1400, 36), (1400, 160)]), (78, 96, 92), dict(edge=2))], 2813)), 640, 600, W.P_WIDOK - 0.05, w=2300, anchor=(0.5, 1.0), shadow=None)
    for i, (x, h) in enumerate(((90, 330), (1210, 360))):
        st.put(KL.spr("drzewo burzowe", KL.drzewo(420, "lisciaste", kolor=(74, 112, 72), seed=2815)), x, 604, W.P_WIDOK + 0.01, h=h, anchor=(0.5, 1.0), rot=3 * math.sin(t * 2.2 + i), shadow=None)
    if jasno:
        st.put(W.J.glow(), 640, 260, W.P_WIDOK + 0.02, w=1500, anchor=(0.5, 0.5), mode="add", alpha=0.3 * jasno, shadow=None, tint=(1.0, 0.9, 0.6))


def budynek(st, t, dol, rot, okna_lalki=(), xf=XF, skala=1.0):
    """dol — o ile px budynek jest pod trawą (dolna krawędź = Y_TRAWA + dol). Zwraca funkcję (u, v) fasady → kadr."""
    s = skala
    cx, cy = xf, Y_TRAWA + dol  # punkt obrotu: środek podstawy
    a = math.radians(rot)

    def pkt(u, v):
        dx, dy = (u - FW / 2) * s, (v - FH) * s
        return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
    for i, (x0, y0, x1, y1) in enumerate(OKNA):
        X, Y = pkt((x0 + x1) / 2, (y0 + y1) / 2)
        st.put(KL.spr("okno apple", KL.sklej(110, 110, [(KL.R(0, 0, 110, 110), (242, 206, 128), dict(kind="gladki")), (KL.R(0, 76, 110, 110), (206, 160, 96), dict(kind="gladki"))], 2817)), X, Y, W.P_ZA_FASADA - 0.004, w=112 * s, anchor=(0.5, 0.5), rot=rot, shadow=None)
    for f in okna_lalki:
        f(pkt)
    X, Y = pkt(FW / 2, 0)
    st.put(KL.spr("szyld na dachu", szyld_dach()), X, Y + 4, W.P_SC - 0.002, h=84 * s, anchor=(0.5, 1.0), rot=rot, shadow=(3, 5, 6, 0.35))
    st.put(KL.spr("siedziba Apple", KL.fasada(FW, FH, (216, 206, 188), wzor="panele", okna=OKNA, dach="plaski", dach_kol=(110, 112, 120), opaska=(246, 240, 226), seed=2819), rim=2, crop=False), cx, cy, W.P_SC, w=FW * s, anchor=(0.5, 1.0), rot=rot, shadow=(3, 6, 8, 0.4))
    return pkt


def babel(st, x, y, r, a):
    st.put(KL.spr("bąbel", KL.sklej(50, 50, [(KL.E(25, 25, 23, 23), (206, 226, 236), dict(edge=2, kind="gladki")), (KL.E(17, 17, 6, 6), (250, 252, 255), dict(edge=0, kind="gladki", cien=0))], 2821)), x, y, W.P_SC + 0.006, w=r, anchor=(0.5, 0.5), shadow=None, alpha=a)


def s_app_tonie(st, w, t, T):
    """PO: siedziba Apple zapada się w trawnik jak statek, okna puszczają bąble; pracownicy wylewają wiadrami czerwone cyfry; na „losing”
    budynek przechyla się i schodzi o piętro niżej; na „billion” z dachu bucha fontanna banknotów."""
    t_l, t_b = sl("app_tonie", "losing"), sl("app_tonie", "billion")
    A.kadr(st, t, T, "PO", na=(640, 372), do=(640, 380), ruch_="odjazd", seed=121, wstrzas=[(t_l + 0.2, 7.0), (t_b, 4.0)])
    niebo(st, t)
    zj = A.ruch(A.okno(t, t_l - 0.05, t_l + 0.5), 0.02, 0.08)
    dol = 70 + 6 * t + 140 * zj
    rot = 2.0 + 1.2 * math.sin(t * 1.6) + 5.0 * zj

    def prac(nr, key, u, f, faza):
        def r(pkt):
            X, Y = pkt(u, OKNA[nr][3])
            cy = (t * 1.5 + faza) % 1.0
            zam = A.puls(cy, 0.35, 0.2, 0.05, 0.25)
            s = K.lalka(st, t, f"w oknie {key}", key, X, h=166, y=Y + 58, rzad="korytarz", flip=f, przod=lambda q: (X + f * (31 + 13 * zam), Y - 38 + 18 * zam), tyl=30, mina="strach")
            hx, hy = s["przod"]["dlon"]
            st.put(KL.spr("wiadro", wiadro()), hx + 6 * f, hy + 4, W.P_SC + 0.004, h=32, anchor=(0.5, 0.3), rot=f * 110 * zam, shadow=(2, 3, 3, 0.35))
            # cyfry z wiadra
            for k in range(6):
                d = (((t * 1.5 + faza - 0.5) / 6.0 - k / 6.0) % 1.0) * 4.0
                if d > 1.5 or t * 1.5 + faza - 0.5 < k:
                    continue
                for m in range(2):
                    x = hx + f * (18 + (70 + 40 * m) * d)
                    y = hy - 30 * d + 210 * d * d
                    if y < Y_TRAWA + 26:
                        st.put(KL.spr(f"cyfra {(k * 2 + m) % 5}", cyfra("90173"[(k * 2 + m) % 5])), x, y, W.P_SC + 0.0045, h=30, anchor=(0.5, 0.5), rot=160 * d * f, shadow=(1, 3, 3, 0.3))
        return r
    pkt = budynek(st, t, dol, rot, [prac(0, "apple5", 92, -1, 0.0), prac(3, "apple2", 528, 1, 0.5), prac(1, "apple7", 240, -1, 0.25)])
    for i in range(9):
        cyk = (t * 0.7 + i * 0.37) % 1.0
        o = OKNA[4 + i % 8]
        X, Y = pkt((o[0] + o[2]) / 2 + 26 * math.sin(i * 2.1), (o[1] + o[3]) / 2)
        if Y - 100 * cyk < Y_TRAWA + 10:
            babel(st, X + 14 * math.sin(t * 4 + i), Y - 120 * cyk, 22 + 14 * (i % 3), min(1, cyk * 6) * (1 - cyk))
    if t > t_b - 0.05:
        X0, Y0 = pkt(FW * 0.5, 6)
        for i in range(44):
            d = t - (t_b + 0.045 * i)
            if d < 0 or d > 2.2:
                continue
            ang = math.radians(-90 + rot + ((i * 47) % 70) - 35)
            v = 520 + (i * 31) % 140
            x, y = X0 + v * d * math.cos(ang) * 0.8, Y0 + v * d * math.sin(ang) + 330 * d * d
            st.put(KL.spr("banknot", banknot()), x + 10 * math.sin(t * 6 + i), y, W.P_SC + 0.008, w=44, anchor=(0.5, 0.5), rot=140 * math.sin(t * 2.4 + i), sx=0.4 + 0.6 * abs(math.cos(t * 7 + i)), shadow=(1, 3, 3, 0.3))
    st.put(KL.spr("trawnik", trawnik()), 640, Y_TRAWA - 22, W.P_SC + 0.01, w=2800, anchor=(0.5, 0.0), shadow=(0, -4, 6, 0.3))
    # fala trawy przy budynku
    for i, s_ in enumerate((-1, 1)):
        st.put(KL.spr("fala trawy", KL.pierwszy_plan("krzaki", 260, 60, (84, 130, 68), seed=2823)), XF + s_ * 350, Y_TRAWA + 40 + 5 * math.sin(t * 3 + i), W.P_SC + 0.012, w=130, anchor=(0.5, 1.0), shadow=None)
    K.lalka(st, t, "portier", "robotnik2", 214, flip=1, przod=A.puls((t * 0.9) % 1, 0.2, 0.2, 0.2, 0.3) * 70 + 40, tyl=70 * abs(math.sin(t * 5)) + 20, mina="strach", hop=0, lift=8 * abs(math.sin(t * 5)))
    W.zawieszka_czas(st, t, "APPLE, 1997", t0=0.1, trwanie=2.2, x=300, y=86)
    W.deszcz(st, t, n=40, seed=7, alpha=0.14)
    W.swiatlo(st, w, t, dim=0.99, extra=(0.98, 1.0, 1.02))


@KL.klocek
def hak(seed=2825):
    return KL.sklej(60, 90, [(KL.R(20, 0, 40, 40), (236, 186, 70), dict(edge=1)), (KL.L([(30, 38), (30, 60), (42, 72), (32, 84), (18, 76)], 7), (90, 92, 100), dict(edge=1))], seed)


@KL.klocek
def klucz(seed=2827):
    m = (226, 186, 90)
    return KL.sklej(90, 40, [(KL.E(20, 20, 18, 18), m, dict(edge=1)), (KL.E(20, 20, 8, 8), (70, 60, 50), dict(kind="gladki")), (KL.R(36, 16, 88, 25), m, dict(edge=1)), (KL.R(68, 24, 75, 36), m), (KL.R(80, 24, 87, 34), m)], seed)


def s_app_powrot(st, w, t, T):
    """PP: na „NeXT” dźwig stawia na dachu tonącego budynku wielką czarną kostkę i budynek przestaje tonąć; na „home” z kostki wychodzi
    Jobs z tym samym kartonem co w 1985; na „Siberia” strzepuje śnieg z ramion, a portier wręcza mu klucz."""
    t_n, t_h, t_s = sl("app_powrot", "NeXT"), sl("app_powrot", "home"), sl("app_powrot", "Siberia")
    A.kadr(st, t, T, "PP", na=(600, 372), do=(616, 388), typ_do="PB", ruch_="przejazd", od=t_h - 0.3, przez=0.8, seed=123, wstrzas=[(t_n + 0.1, 7.0)])
    niebo(st, t, jasno=A.okno(t, t_h, t_s))
    ug = 16 * math.exp(-4 * max(0, t - t_n - 0.05)) * math.sin(max(0, t - t_n - 0.05) * 16)
    # wystaje tylko najwyższe piętro; dach jest podłogą tej sceny
    DACH = 576
    rot = 3.0 * (1 - A.ruch(A.okno(t, t_n + 0.05, t_n + 0.35), 0, 0.2))
    a = math.radians(rot)
    st.put(KL.spr("dach Apple", KL.sklej(1000, 150, [(KL.R(0, 18, 1000, 150), (216, 206, 188), dict(edge=2, shade=0.12)), (KL.R(0, 0, 1000, 26), (110, 112, 120), dict(edge=2))] + [(KL.R(40 + 160 * i, 50, 140 + 160 * i, 140), (242, 206, 128), dict(edge=2, kind="gladki")) for i in range(6)], 2829)), 640, DACH + ug, W.P.droga + 0.004, w=1000, anchor=(0.5, 0.0), rot=rot, shadow=(3, 6, 8, 0.4))
    dy = lambda x: ug + (x - 640) * math.tan(a)  # noqa: E731
    st.put(KL.spr("szyld na dachu", szyld_dach()), 900, DACH + dy(900) + 6, W.P_SC + 0.004, h=100, anchor=(0.5, 1.0), rot=rot, shadow=(3, 5, 6, 0.35))
    st.put(KL.spr("trawnik", trawnik()), 640, 662, W.P_PRZOD + 0.02, w=2800, anchor=(0.5, 0.0), shadow=(0, -4, 6, 0.3))
    # kostka na linie
    q = A.okno(t, -0.3, t_n + 0.05)
    XK, HK = 470, 250
    yk = DACH + 14 + dy(XK) - 300 * (1 - q) ** 1.4
    lin = 1 - A.okno(t, t_n + 0.4, t_n + 0.9)
    otw = A.gladko(A.okno(t, t_h - 0.15, t_h + 0.15))
    W.rzecz(st, t, "wielka kostka", R.kostka(klapka=otw > 0.4), XK, yk, HK, W.P_SC + 0.03, rot=3 * math.sin(t * 5) * (1 - q))
    if lin > 0:
        yh = yk - HK - 40 - 420 * (1 - lin)
        st.line([(XK, -200), (XK, yh - 40)], W.P_SC + 0.032, width=5, color=(60, 62, 70))
        st.put(KL.spr("hak dźwigu", hak()), XK, yh, W.P_SC + 0.033, h=80, anchor=(0.5, 0.5), shadow=(2, 4, 4, 0.35))
        if lin > 0.98:
            for s_ in (-1, 1):
                st.line([(XK, yh + 26), (XK + s_ * 100, yk - HK + 8)], W.P_SC + 0.0325, width=4, color=(60, 62, 70))
    if otw > 0.4:
        st.put(W.J.glow(), XK - 14, yk - 110, W.P_SC + 0.034, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.35, shadow=None, tint=(0.8, 0.9, 1.0))
    # Jobs
    if t > t_h - 0.05:
        ch = A.chod(t, (t_h - 0.05, XK - 4), (t_h + 0.85, 612), krok=7, pochyl=3)
        strz = A.okno(t, t_s - 0.05, t_s + 0.1) * (1 - A.okno(t, t_s + 0.75, t_s + 0.9))
        kl = A.okno(t, t_s + 0.55, t_s + 0.85)
        skala = 0.8 + 0.2 * A.gladko(A.okno(t, t_h - 0.05, t_h + 0.35))
        y = DACH + 40
        j = K.lalka(st, t, "jobs97", "jobs97", flip=1, y=y + dy(ch["x"]), h=312 * skala, rzad="lalki", glebia=-1.0, mina=[(0, "neutral"), (t_s, "neutral"), (t_s + 0.6, "radosc")], tyl=lambda s: (s["x"] + 46, s["yy"] - 158),
                    przod=(lambda s: (s["x"] + 66, s["yy"] - 172)) if strz <= 0 and kl <= 0 else ((lambda s: s["punkt"](110 + 40 * math.sin(t * 22), 214)) if kl < 0.5 else (lambda s: (s["x"] + 88, 436))), **ch)
        W.rzecz(st, t, "karton", KL.karton(160, 120, seed=1723), j["x"] + 58, j["yy"] - 146, 66, W.P_LALKI + 0.0005)
        # śnieg na ramionach, potem strzepnięty
        for i in range(12):
            u0 = 96 + 10 * i
            if strz > 0 or t > t_s:
                d = max(0, t - t_s - 0.03 * i)
                x, yy = j["punkt"](u0, 214)
                x, yy = x + (-60 + 11 * i) * d, yy + 260 * d * d - 20 * d
                if yy > y:
                    continue
            else:
                x, yy = j["punkt"](u0, 212 - 7 * abs(math.sin(i * 1.7)))
            st.put(KL.spr("śnieg", KL.sklej(24, 24, [(KL.E(12, 12, 10, 9), (250, 252, 255), dict(edge=0, kind="gladki"))], 2831)), x, yy, W.P_LALKI + 0.0012, w=13 + 9 * abs(math.sin(i * 2.3)), anchor=(0.5, 0.5), shadow=(1, 1, 1, 0.25))
    p = K.lalka(st, t, "portier", "robotnik2", 790, flip=-1, y=DACH + 40 + dy(790), h=304, rzad="lalki", glebia=-1.0, przod=A.siega(lambda s: (706, 436), t, t_s + 0.2, t_s + 0.6, kat0=20), tyl=14, mina=[(0, "strach"), (t_n + 0.3, "zdziwienie"), (t_h + 0.3, "radosc")], lean=-rot)
    if t > t_s - 0.05:
        hx, hy = p["przod"]["dlon"]
        st.put(KL.spr("klucz", klucz()), hx - 6, hy, W.P_LALKI + 0.004, w=52, anchor=(0.86, 0.5), rot=8 * math.sin(t * 6), shadow=(2, 3, 3, 0.35))
    W.deszcz(st, t, n=int(34 * (1 - A.okno(t, t_n, t_h + 0.4))), seed=7, alpha=0.14)
    W.swiatlo(st, w, t, dim=0.99, extra=(0.99, 1.0, 1.0))
