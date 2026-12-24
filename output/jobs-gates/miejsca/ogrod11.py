"""Miejsce: ogród i dom Jobsa w Palo Alto, maj 2011. Poważnie, bez gagów.

Późne słońce, jabłonie, płot, tylna furtka, otwarte drzwi kuchni, w trawie stara czerwona nitka. Ujęcia: k_furtka, k_drzwi, k_odp.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "ogrod11"
PLENER = True
X_FUR = 560
FX, FY, FW, FH = 860, 76, 460, 530
OK_G, OK_D, DRZWI = (270, 182, 390, 276), (290, 340, 410, 440), (70, 330, 190, 530)
XD = FX + 130


@KL.klocek
def plot(noc=False, seed=3401):
    k = (196, 172, 134) if not noc else (72, 78, 96)
    parts = [(KL.R(0, 44, 700, 56), KL.sh(k, 0.85), dict(edge=1)), (KL.R(0, 108, 700, 120), KL.sh(k, 0.85), dict(edge=1))]
    for i in range(20):
        x = 6 + i * 35
        parts.append((KL.P([(x, 18), (x + 12, 4), (x + 24, 18), (x + 24, 150), (x, 150)]), KL.sh(k, 1.0 + 0.05 * (i % 3)), dict(edge=1, cien=0.3)))
    return KL.sklej(700, 150, parts, seed)


@KL.klocek
def furtka(noc=False, seed=3403):
    k = (214, 190, 150) if not noc else (78, 84, 102)
    parts = [(KL.R(0, 40, 110, 52), KL.sh(k, 0.85), dict(edge=1)), (KL.R(0, 120, 110, 132), KL.sh(k, 0.85), dict(edge=1)), (KL.L([(6, 128), (104, 44)], 9), KL.sh(k, 0.9), dict(edge=1))]
    for i in range(4):
        x = 2 + i * 28
        parts.append((KL.P([(x, 20 - 6 * math.sin(i)), (x + 11, 4), (x + 22, 20), (x + 22, 164), (x, 164)]), k, dict(edge=1, cien=0.3)))
    return KL.sklej(110, 166, parts, seed)


@KL.klocek
def slupek(noc=False, seed=3405):
    k = (176, 150, 112) if not noc else (64, 70, 88)
    return KL.sklej(26, 200, [(KL.R(2, 10, 24, 200), k, dict(edge=2, shade=0.2)), (KL.R(0, 0, 26, 14), KL.sh(k, 1.15), dict(edge=1))], seed)


@KL.klocek
def trawa(noc=False, seed=3407):
    import random
    r = random.Random(seed)
    k = (134, 158, 84) if not noc else (46, 66, 70)
    parts = [(KL.R(0, 8, 2800, 200), k, dict(edge=3, shade=0.15))]
    for _ in range(110):
        x, y = r.uniform(10, 2780), r.uniform(20, 190)
        parts.append((KL.P([(x, y), (x + 5, y - 16), (x + 10, y), (x + 17, y - 12), (x + 20, y + 2)]), KL.sh(k, r.uniform(0.82, 1.22)), dict(edge=1, cien=0.2)))
    return KL.sklej(2800, 200, parts, seed)


@KL.klocek
def sciezka(noc=False, seed=3409):
    k = (222, 200, 160) if not noc else (86, 92, 108)
    parts = []
    for i in range(9):
        x = 8 + i * 62
        parts.append((KL.P([(x, 8 + 4 * (i % 2)), (x + 44, 4), (x + 54, 22), (x + 40, 34), (x + 6, 32)]), KL.sh(k, 1 + 0.05 * (i % 3 - 1)), dict(edge=1, cien=0.3)))
    return KL.sklej(580, 40, parts, seed)


@KL.klocek
def firanka(seed=3411):
    return KL.sklej(80, 120, [(KL.P([(0, 0), (80, 0), (70, 60), (76, 120), (4, 120)]), (246, 240, 226), dict(edge=1, kind="gladki"))] + [(KL.L([(14 + 16 * i, 2), (12 + 15 * i, 118)], 2), (220, 212, 196), dict(kind="gladki", cien=0)) for i in range(4)], seed)


def dom(st, t, noc=False, drzwi=0.0, firana=0.0, kuchnia=1.0, sylwetki=False, dx=0.0):
    """Dom z ogrodu: okno na górze z firanką, okno kuchni, drzwi kuchni (drzwi 0…1 otwarte)."""
    fx = FX + dx
    cie = (246, 206, 130)
    for (x0, y0, x1, y1), jasno in ((OK_G, 0.55 if not noc else 0.0), (OK_D, kuchnia), (DRZWI, kuchnia)):
        kol = KL.mix((120, 130, 140) if not noc else (38, 44, 66), cie, jasno)
        st.put(KL.spr(f"wnętrze {x0} {round(jasno, 1)} {noc}", KL.sklej(140, 220, [(KL.R(0, 0, 140, 220), kol, dict(kind="gladki"))], 3413)), fx + (x0 + x1) / 2, FY + (y0 + y1) / 2, W.P_ZA_FASADA - 0.004, w=x1 - x0 + 16, h=y1 - y0 + 12, anchor=(0.5, 0.5), shadow=None)
    if sylwetki:  # dwie sylwetki przy stole, w świetle drzwi
        X0, Y0 = fx + (DRZWI[0] + DRZWI[2]) / 2, FY + DRZWI[3]
        for s_, key in ((-1, "jobs11"), (1, "gates07")):
            K.lalka(st, t, f"sylwetka {key}", key, X0 + s_ * 30, h=176, y=Y0 + 34, rzad="korytarz", flip=-s_, przod=36 + 8 * math.sin(t * 2 + s_), tyl=14, tint=(0.34, 0.26, 0.26), mina="neutral", kiwa=4 * math.sin(t * 1.8 + s_))
        st.put(KL.spr("stół w drzwiach", KL.sklej(90, 60, [(KL.R(0, 0, 90, 12), (92, 58, 42), dict(edge=1)), (KL.R(38, 10, 52, 60), (80, 50, 38))], 3415)), X0, Y0, W.P_KOR + 0.005, w=70, anchor=(0.5, 1.0), shadow=None)
    # firanka na górze
    x0, y0, x1, y1 = OK_G
    for s_ in (-1, 1):
        st.put(KL.spr("firanka", firanka()), fx + ((x0 - 4) if s_ < 0 else (x1 + 4)), FY + y0 - 6, W.P_ZA_FASADA, w=60 * (1 - (0.45 * firana if s_ > 0 else 0)), h=y1 - y0 + 14, anchor=(0.0 if s_ < 0 else 1.0, 0.0), rot=s_ * 4 * firana, shadow=None, tint=(1, 1, 1) if not noc else (0.36, 0.4, 0.55))
    st.put(KL.spr(f"dom z ogrodu {noc}", KL.fasada(FW, FH, (198, 128, 90) if not noc else (74, 66, 86), wzor="cegla", okna=[OK_G, OK_D], drzwi=[DRZWI], dach="spadzisty", dach_kol=(112, 70, 56) if not noc else (46, 44, 62), opaska=(246, 232, 204) if not noc else (110, 112, 134), cokol=(508, (120, 88, 68) if not noc else (52, 50, 66)), seed=3417), rim=2),
           fx, FY, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    st.put(KL.spr(f"skrzydło kuchni {noc}", KL.drzwi(150, 250, (70, 112, 104) if not noc else (40, 58, 66), styl="plyciny", seed=3419)), fx + DRZWI[0], FY + DRZWI[3], W.P_SC + 0.004, w=120 * max(0.16, 1 - 0.84 * drzwi), h=200, anchor=(0.0, 1.0), shadow=None)


def swiatlo_z_drzwi(st, k, dx=0.0, dl=430):
    """Ciepłe światło z otwartych drzwi: smuga na ścieżce w lewo, aż do butów."""
    if k <= 0:
        return
    x = XD + dx
    st.put(KL.spr("smuga światła", KL.sklej(480, 90, [(KL.P([(478, 4), (420, 4), (2, 60), (60, 88), (478, 40)]), (255, 214, 140), dict(kind="gladki", edge=0))], 3421), rim=0), x + 60, 606, W.P.droga + 0.02, w=dl * k, h=92, anchor=(1.0, 0.0), mode="add", alpha=0.4 * k, shadow=None)
    st.put(W.J.glow(), x, 510, W.P_SC + 0.006, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.44 * k, shadow=None, tint=(1.0, 0.8, 0.5))


def nitka_w_trawie(st, t, x0=-200, x1=XD - 10, p=None):
    pts = [(x, 654 + 11 * math.sin(x * 0.021) + 6 * math.sin(x * 0.053 + 1)) for x in range(int(x0), int(x1), 14)] + [(x1 + 6, 622), (x1 + 10, 606)]
    R.nitka_pts(st, pts, (W.P.droga + 0.03) if p is None else p, gr=3)


def ogrod(st, t, noc=False, furt=0.0, jablonie=((100, 330), (400, 300), (740, 360))):
    W.niebo(st, "zmierzch" if not noc else "noc", seed=3423, **({"ksiezyc": (200, 110)} if noc else {}))
    if not noc:
        st.put(KL.spr("ciepłe niebo", KL.sklej(400, 260, [(KL.R(0, 0, 400, 260), (250, 206, 140), dict(kind="gladki"))], 3425), rim=0), 640, -80, W.P_WIDOK - 0.1, w=2600, anchor=(0.5, 0.0), shadow=None, alpha=0.62)
        st.put(W.J.glow(), 260, 330, W.P_WIDOK - 0.08, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.8, 0.5))
    st.put(KL.spr(f"wzgórza ogrodu {noc}", KL.sklej(1400, 150, [(KL.P([(0, 150), (0, 70), (260, 24), (560, 80), (880, 20), (1150, 70), (1400, 30), (1400, 150)]), (150, 146, 100) if not noc else (42, 52, 76), dict(edge=2))], 3427)), 640, 604, W.P_WIDOK - 0.05, w=2300, anchor=(0.5, 1.0), shadow=None)
    for i, (x, h) in enumerate(jablonie):
        kr = KL.drzewo(420, "lisciaste", kolor=(96, 140, 72) if not noc else (40, 60, 66), seed=3429 + i % 2)
        st.put(KL.spr(f"jabłoń {i % 2} {noc}", kr), x, 616, W.P_WIDOK + 0.012 * (i + 1), h=h, anchor=(0.5, 1.0), rot=0.9 * math.sin(t * 0.9 + i), shadow=None)
        for j in range(6):
            st.put(KL.spr(f"jabłko {noc}", KL.sklej(20, 20, [(KL.E(10, 11, 8, 8), (206, 60, 50) if not noc else (86, 50, 66), dict(edge=1))], 3433)), x + (j - 2.5) * h * 0.11, 616 - h * (0.62 + 0.09 * ((j * 2) % 3)), W.P_WIDOK + 0.012 * (i + 1) + 0.001, w=13, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.3))
    st.put(KL.spr(f"trawa {noc}", trawa(noc)), 640, 590, W.P.droga, w=2800, anchor=(0.5, 0.0), shadow=(0, -3, 5, 0.25))
    st.put(KL.spr(f"ścieżka {noc}", sciezka(noc)), 760, 640, W.P.droga + 0.004, w=640, anchor=(0.5, 0.0), shadow=None)
    # płot z lewej, furtka
    st.put(KL.spr(f"płot {noc}", plot(noc)), X_FUR - 12, 640, W.P.droga + 0.012, w=800, anchor=(1.0, 1.0), shadow=(3, 5, 6, 0.35))
    for x in (X_FUR - 12, X_FUR + 118):
        st.put(KL.spr(f"słupek {noc}", slupek(noc)), x, 646, W.P.droga + 0.014, h=196, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.35))
    st.put(KL.spr(f"furtka {noc}", furtka(noc)), X_FUR, 642, W.P.droga + 0.013, w=110 * max(0.12, 1 - 0.88 * furt), h=166, anchor=(0.0, 1.0), shadow=(3, 5, 6, 0.35))


def s_k_furtka(st, w, t, T):
    """PO, poważnie: Gates idzie wzdłuż płotu; na „dying” w oknie na górze porusza się firanka; na „Gates” staje przy tylnej furtce; w
    trawie leży stara czerwona nitka i prowadzi do domu."""
    t_d, t_g = sl("k_furtka", "dying"), sl("k_furtka", "Gates")
    A.kadr(st, t, T, "PP", na=(520, 384), do=(690, 368), typ_do="PO", ruch_="panorama", seed=161)
    ogrod(st, t)
    dom(st, t, drzwi=0.0, kuchnia=0.5, firana=A.puls(t, t_d - 0.1, 0.4, 0.9, 0.7))
    nitka_w_trawie(st, t)
    ch = A.chod(t, (-0.4, 60), (t_g + 0.25, X_FUR - 70), krok=5, pochyl=2)
    K.lalka(st, t, "gates07", "gates07", flip=1, przod=12, tyl=10, mina="neutral", kiwa=-5 * A.okno(t, t_g + 0.4, t_g + 0.9), **ch)
    W.zawieszka_czas(st, t, "PALO ALTO, 2011", t0=0.2, trwanie=2.4, x=330, y=92)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.08, 0.99, 0.86))


def s_k_drzwi(st, w, t, T):
    """PP, poważnie: Gates popycha furtkę i idzie za nitką po trawie; na „lobby” przechodzi obok pustej ławki; na „gate” furtka domyka
    się za nim; na „open” drzwi kuchni stoją otworem i ciepłe światło pada na ścieżkę aż do jego butów."""
    t_l, t_g, t_o = sl("k_drzwi", "lobby"), sl("k_drzwi", "gate"), sl("k_drzwi", "open")
    A.kadr(st, t, T, "PP", na=(610, 392), do=(840, 392), typ_do="PP", ruch_="panorama", seed=163, wejscie=(-120, 0, 1.0))
    ogrod(st, t, furt=A.gladko(A.okno(t, -0.3, 0.35)) * (1 - A.gladko(A.okno(t, t_g - 0.2, t_g + 0.35))))
    otw = A.gladko(A.okno(t, t_o - 0.55, t_o + 0.1))
    dom(st, t, drzwi=0.25 + 0.75 * otw, kuchnia=0.6 + 0.4 * round(otw * 4) / 4)
    swiatlo_z_drzwi(st, otw)
    nitka_w_trawie(st, t)
    W.rzecz(st, t, "pusta ławka", R.lawka(150, 70), 700, 640, 74, W.P.droga + 0.02)
    ch = A.chod(t, (-0.4, X_FUR - 50), (t_g, 720), (t_o - 0.1, 822), (T, 846), krok=5, pochyl=2)
    K.lalka(st, t, "gates07", "gates07", flip=1, przod=A.siega((X_FUR + 60, 520), t, -0.4, -0.05, 0.35, 0.7, kat0=12), tyl=12, mina=[(0, "neutral"), (t_o + 0.3, "neutral")], kiwa=8 * A.puls(t, t_l, 0.4, 0.9, 0.4) - 4 * A.okno(t, t_o, t_o + 0.4), **ch)
    W.swiatlo(st, w, t, dim=0.99, extra=(1.08, 0.98, 0.86))


def s_k_odp(st, w, t, T):
    """PO: dom nocą z ogrodu, przez otwarte drzwi widać dwie sylwetki przy stole, kamera powoli odjeżdża; na „hard” luźna nitka leży w
    trawie; na „only” dwa domy z haka stają za ogrodem jak wspomnienie; na „wrong” światło w obu oknach gaśnie i zostaje jedno, w kuchni."""
    import domy as D
    t_h, t_o, t_w = sl("k_odp", "hard"), sl("k_odp", "only"), sl("k_odp", "wrong")
    A.kadr(st, t, T, "PS", na=(930, 420), do=(690, 366), typ_do="PO", ruch_="odjazd", seed=165, wejscie=(120, 0, 1.2))
    ogrod(st, t, noc=True, jablonie=((850, 330),))
    # wspomnienie: dwa domy na wzgórzach
    k = A.gladko(A.okno(t, t_o - 0.1, t_o + 0.6))
    if k > 0:
        gas = 1 - A.okno(t, t_w, t_w + 0.35)
        for i, (im, x, sk, (u, v), (aw, ah)) in enumerate(((D.dom_jobsa(), 436, 0.25, (510, 412), (720, 660)), (D.dom_gatesa(), 652, 0.255, (250, 282), (760, 560)))):
            y = 456 + 70 * (1 - k)
            p = W.P_WIDOK + 0.02 + 0.002 * i
            st.put(KL.spr(f"wzgórze {i}", KL.sklej(420, 150, [(KL.P([(0, 150), (40, 60), (140, 14), (280, 12), (380, 58), (420, 150)]), (52, 62, 84), dict(edge=2))], 3435)), x, y + 128, p - 0.001, w=430, anchor=(0.5, 1.0), shadow=None, alpha=0.94 * k)
            st.put(KL.spr(f"okno wspomnienia {i}", KL.sklej(120, 110, [(KL.R(0, 0, 120, 110), KL.mix((40, 46, 70), (250, 210, 130) if i == 0 else (180, 226, 220), round(gas * 4) / 4), dict(kind="gladki"))], 3437)), x + (u - aw / 2) * sk, y + (v - ah) * sk, p - 0.0004, w=270 * sk, h=230 * sk, anchor=(0.5, 0.5), shadow=None, alpha=k)
            st.put(KL.spr(f"dom wspomnienia {i}", im), x, y, p, w=aw * sk, anchor=(0.5, 1.0), shadow=None, alpha=k, tint=(0.62, 0.66, 0.86))
            if gas > 0:
                st.put(W.J.glow(), x + (u - aw / 2) * sk, y + (v - ah) * sk, p + 0.0005, w=250, anchor=(0.5, 0.5), mode="add", alpha=0.4 * k * gas, shadow=None, tint=(1.0, 0.8, 0.5) if i == 0 else (0.6, 0.95, 0.95))
    dom(st, t, noc=True, drzwi=1.0, kuchnia=1.0, sylwetki=True)
    swiatlo_z_drzwi(st, 1.0, dl=430)
    nitka_w_trawie(st, t)
    st.put(W.J.glow(), 760, 654, W.P.droga + 0.04, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.2 * A.puls(t, t_h - 0.1, 0.3, 1.0, 0.6), shadow=None, tint=(1.0, 0.5, 0.4))
    W.pierwszy_plan(st, "krzaki", 150, w=460, h=90, kolor=(22, 28, 44), seed=3439)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.96, 0.98, 1.06))
