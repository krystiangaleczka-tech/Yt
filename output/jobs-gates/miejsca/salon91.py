"""Miejsce: prawie pusty salon Jobsa, Palo Alto 1991.

Jedna kanapa, lampa, reporter z notesem. Ujęcie: sal_kanapa.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "salon91"
OKNO = (180, 140, 420, 390)


@KL.klocek
def kanapa(czesc="tyl", seed=2401):
    """Kanapa (arkusz 560 × 200): oparcie z siedziskiem albo same boki z przodu."""
    k = (176, 96, 72)
    if czesc == "tyl":
        return KL.sklej(560, 200, [(KL.R(20, 0, 540, 130), k, dict(edge=2, shade=0.2)), (KL.L([(280, 8), (280, 110)], 4), KL.sh(k, 0.75)), (KL.R(24, 104, 536, 150), KL.sh(k, 1.14), dict(edge=2)), (KL.R(24, 146, 536, 184), KL.sh(k, 0.86), dict(edge=2)), (KL.R(44, 182, 60, 200), (70, 48, 38)), (KL.R(500, 182, 516, 200), (70, 48, 38))], seed)
    return KL.sklej(560, 200, [(KL.R(0, 60, 46, 188), KL.sh(k, 1.06), dict(edge=2, shade=0.2)), (KL.R(514, 60, 560, 188), KL.sh(k, 1.06), dict(edge=2, shade=0.2))], seed)


@KL.klocek
def poduszka(w=120, seed=2403):
    return KL.sklej(w, 84, [(KL.P([(3, 6), (w * 0.5, 14), (w - 3, 5), (w - 9, 42), (w - 3, 79), (w * 0.5, 72), (4, 79), (10, 42)]), (226, 186, 96), dict(edge=2, shade=0.2))], seed)


@KL.klocek
def piorko(seed=2405):
    return KL.sklej(40, 16, [(KL.P([(1, 9), (12, 2), (32, 3), (39, 8), (30, 13), (12, 14)]), (250, 248, 240), dict(edge=1)), (KL.L([(0, 9), (36, 8)], 1.4), (206, 200, 186), dict(kind="gladki", cien=0))], seed)


@KL.klocek
def notes(seed=2407):
    return KL.sklej(60, 80, [(KL.R(0, 6, 60, 80), (70, 128, 122), dict(edge=1)), (KL.R(6, 12, 54, 74), (250, 246, 232), dict(kind="gladki"))] + [(KL.R(12, 22 + i * 10, 48, 24 + i * 10), (130, 124, 116), dict(kind="gladki", cien=0, edge=0)) for i in range(5)], seed)


def s_sal_kanapa(st, w, t, T):
    """PŚ: obaj odsuwają się na dwa końce kanapy; na „bickered” mówią naraz i przeciągają poduszkę; na „couple” poduszka pęka i lecą
    pióra; obaj obrażeni patrzą w dwie strony."""
    t_b, t_c = sl("sal_kanapa", "bickered"), sl("sal_kanapa", "couple")
    A.kadr(st, t, T, "PP", na=(640, 380), do=(640, 432), typ_do="PB", ruch_="przejazd", od=t_b - 0.8, przez=0.8, seed=97, wstrzas=[(t_c + 0.05, 4.0)])
    W.okno(st, OKNO, KL.okno(240, 250, (240, 232, 214), szpr=(2, 2), seed=2409), KL.widok(420, 360, "deby", "dzien", seed=2411))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (222, 204, 176), wzor="gladka", cokol=(574, (246, 238, 222)), gzyms=(-20, (246, 238, 222)), otwory=[("okno", OKNO)], opaska=(246, 238, 222), x0=W.SC_X0, y0=W.SC_Y0, seed=2413))
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (170, 112, 70), seed=2415))
    # lampa stojąca — jedyny drugi mebel
    st.put(KL.spr("lampa stojąca", KL.sklej(130, 420, [(KL.R(61, 90, 69, 404), (60, 52, 50)), (KL.R(26, 404, 104, 420), (60, 52, 50), dict(edge=1)), (KL.P([(30, 0), (100, 0), (128, 96), (2, 96)]), (246, 224, 176), dict(edge=2))], 2417)), 1090, 640, W.P.wzgorza, h=430, anchor=(0.5, 1.0), shadow=(4, 6, 7, 0.35))
    st.put(W.J.glow(), 1090, 270, W.P.wzgorza + 0.004, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.3, shadow=None, tint=(1.0, 0.86, 0.6))
    XK, Y0 = 640, 706
    W.rzecz(st, t, "kanapa", kanapa(), XK, Y0, 200, W.P_LALKI - 0.006)
    W.rzecz(st, t, "boki kanapy", kanapa("przod"), XK, Y0 - 12, 130, W.P_LALKI + 0.02)
    # odsuwają się
    od = A.gladko(A.okno(t, 0.0, 0.9))
    cg = 10 * math.sin(t * 7) * A.okno(t, t_b, t_b + 0.2) * (t < t_c)
    pek = t >= t_c
    obr = t >= t_c + 0.5
    X = {"jobs": 580 - 118 * od, "gates": 700 + 118 * od}
    for nz, key, s_ in (("jobs", "jobs90", 1), ("gates", "gates95", -1)):
        trzyma = t_b - 0.35 < t < t_c
        x = X[nz] + (62 * s_ * A.gladko(A.okno(t, t_b - 0.5, t_b)) if t < t_c else 62 * s_ * (1 - A.gladko(A.okno(t, t_c, t_c + 0.35))))
        kon = (640 - s_ * 46 + cg, 566)
        prz = (lambda s, kon=kon: kon) if trzyma else (lambda s: s["punkt"](206, 330) if obr else s["punkt"](200, 392))
        ty = (lambda s, kon=kon: (kon[0] - s_ * 20, kon[1] - 14)) if trzyma else ((lambda s: s["punkt"](120, 316)) if obr else (lambda s: s["punkt"](180, 394)))
        fl = s_ if not obr else A.zwrot(t, t_c + 0.5, s_, -s_, 0.22)
        K.lalka(st, t, f"{nz} na kanapie", key, x, y=W.y_siedzi(key, 312, 618), siedzi=True, nogi=704, flip=fl, przod=prz, tyl=ty, mina=[(0, "neutral"), (t_b, "zlosc"), (t_c + 0.05, "zdziwienie"), (t_c + 0.5, "zlosc")], mowi=(t_b, t_c), hop=3 if t < 0.9 else 0,
                lean=(-7 * (0.5 + 0.5 * math.sin(t * 7 + (0 if s_ > 0 else math.pi)))) * s_ * 0 + (-6 if trzyma else 0))
    if not pek:
        W.rzecz(st, t, "poduszka", poduszka(150 if t > t_b - 0.3 else 120), 640 + cg, 594 if t > t_b - 0.3 else 614, 66, W.P_LALKI + 0.012, rot=cg * 0.5, sx=1.0 + 0.12 * abs(math.sin(t * 7)) * (t > t_b))
    else:
        for s_ in (-1, 1):
            st.put(KL.spr("pół poduszki", poduszka(80, seed=2404)), 640 + s_ * (40 + 60 * min(1, (t - t_c) * 4)), min(650, 570 + 90 * (t - t_c)), W.P_LALKI + 0.013, h=56, anchor=(0.5, 0.5), rot=s_ * 30 * min(1, (t - t_c) * 4), shadow=(2, 4, 4, 0.35))
        for i in range(34):
            d = t - t_c
            a = math.radians((i * 137) % 360)
            v = 90 + (i * 61) % 240
            q = 1 - math.exp(-3.2 * d)
            x = 640 + v * q * math.cos(a) + 14 * math.sin(t * 3 + i)
            y = 560 + v * 0.75 * q * math.sin(a) - 90 * q + 60 * d * d * 0.6 + 26 * d
            st.put(KL.spr("piórko", piorko()), x, min(y, 700), W.P_LALKI + 0.014 + 0.0002 * i, h=15, anchor=(0.5, 0.5), rot=60 * math.sin(t * 2.4 + i), shadow=(1, 3, 3, 0.3))
    # reporter z notesem
    r = K.lalka(st, t, "reporter", "reporter", 208, flip=1, przod=lambda s: s["punkt"](226, 290), tyl=lambda s: s["punkt"](206 + 14 * math.sin(t * 17), 288), mina=[(0, "neutral"), (t_b, "zdziwienie"), (t_c, "strach")], kiwa=6 * math.sin(t * 4) * (t_b < t < t_c), lean=-6 * A.okno(t, t_c, t_c + 0.3))
    W.w_dloni(st, t, "notes", notes(), r, (0.4, 0.75), 56, rot=-8)
    W.zawieszka_czas(st, t, "PALO ALTO, 1991", t0=0.1, trwanie=2.0, x=640, y=92)
    W.swiatlo(st, w, t, extra=(1.05, 0.99, 0.92))
