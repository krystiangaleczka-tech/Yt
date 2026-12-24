"""Miejsce: sala pokazowa, listopad 1983 — zapowiedź Windows.

Czarna kotara, złote reflektory, fotoreporterzy z lampami. Ujęcie: win_pokaz.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "pokaz83"
OX, OY, OW, OH = 640, 168, 470, 330  # wielkie okno za kotarą


@KL.klocek
def kotara_czarna(w=640, h=520, seed=1201):
    parts = [(KL.R(0, 0, w, h), (44, 40, 50), dict(edge=2, shade=0.2))]
    for i in range(12):
        x = 10 + i * w / 12
        parts.append((KL.P([(x, 0), (x + 18, 0), (x + 24, h), (x - 4, h)]), (62, 56, 68), dict(edge=1, cien=0.35)))
    parts.append((KL.R(0, h - 16, w, h), (206, 164, 84), dict(edge=2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def okiennica(w=235, h=330, seed=1203):
    k = (70, 128, 122)
    parts = [(KL.R(0, 0, w, h), k, dict(edge=2, shade=0.15))]
    for i in range(9):
        y = 18 + i * (h - 36) / 9
        parts.append((KL.R(18, y, w - 18, y + 20), KL.sh(k, 1.16 if i % 2 else 1.06), dict(edge=1, cien=0.35)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def aparat(seed=1205):
    return KL.sklej(80, 84, [(KL.E(40, 16, 16, 15), (206, 208, 212), dict(edge=1)), (KL.R(34, 26, 46, 42), (70, 70, 76)), (KL.R(4, 38, 76, 82), (52, 50, 56), dict(edge=2)), (KL.E(40, 60, 17, 17), (110, 114, 122), dict(edge=1)), (KL.E(40, 60, 9, 9), (30, 40, 52))], seed)


def s_win_pokaz(st, w, t, T):
    """PP: Gates ciągnie linę; spada kartka kalendarza; na „unveiled” kotara opada i odsłania wielkie okno; na „Windows” okiennice
    otwierają się z trzaskiem i błyskają flesze."""
    t_m, t_u, t_w = sl("win_pokaz", "months"), sl("win_pokaz", "unveiled"), sl("win_pokaz", "Windows")
    A.kadr(st, t, T, "PP", na=(620, 384), do=(640, 372), typ_do="PS", ruch_="przejazd", od=t_u, przez=t_w - t_u, seed=45, wstrzas=[(t_u + 0.4, 5.0), (t_w + 0.12, 8.0)], wejscie=(110, 0, 1.0))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (74, 62, 70), wzor="listwy", wzor_kolor=(60, 50, 60), cokol=(572, (44, 36, 42)), x0=W.SC_X0, y0=W.SC_Y0, seed=1207))
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (150, 106, 72), seed=1209))
    for i, (x, r) in enumerate(((250, 16), (1030, -16))):
        k = 0.55 + 0.45 * A.okno(t, t_u, t_u + 0.3)
        st.put(KL.spr("snop pokazu", KL.snop(300, 520, (255, 220, 150))), x, -30, W.P.wzgorza, h=700, anchor=(0.5, 0.0), rot=-r - 3 * math.sin(t * 1.4 + i), mode="add", alpha=0.42 * k, shadow=None)
    # wielkie okno: w środku małe okna, na nim okiennice
    W.deko(st, "wielkie okno", R.okno_ui(OW, OH, kafle=(3, 2), seed=1211), OX, OY, h=OH, p=W.P_SC + 0.01, napisy=False)
    q = A.ruch(A.okno(t, t_w - 0.05, t_w + 0.2), 0.0, 0.06)
    for s_ in (-1, 1):
        st.put(KL.spr("okiennica", okiennica()), OX + s_ * OW / 2, OY, W.P_SC + 0.016, h=OH, anchor=(0.0, 0.0), sx=(-s_) * max(0.05, abs(1 - 1.62 * q)) * (1 if q < 0.617 else -1), shadow=(4, 6, 7, 0.4))
    if t >= t_w:
        st.put(W.J.glow(), OX, OY + OH / 2, W.P_SC + 0.02, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.3 + 0.3 * A.puls(t, t_w, 0.05, 0.1, 0.5), shadow=None, tint=(1.0, 0.9, 0.7))
        W.deko(st, "szyld Windows", KL.szyld(300, 62, "WINDOWS", tlo=(44, 76, 68), kolor=(250, 236, 200), ramka=(214, 176, 96), seed=1213), OX, OY - 66 + 90 * (1 - A.ruch(A.okno(t, t_w + 0.1, t_w + 0.45), 0, 0.1)), h=58, p=W.P_SC + 0.008)
    # kotara opada
    sp = A.okno(t, t_u - 0.05, t_u + 0.4)
    if sp < 1:
        st.put(KL.spr("kotara czarna", kotara_czarna()), OX, 96 + 620 * sp * sp, W.P_SC + 0.03, h=520, anchor=(0.5, 0.0), sy=1 - 0.25 * sp, shadow=(4, 8, 9, 0.45))
    else:
        st.put(KL.spr("kotara na podłodze", kotara_czarna(640, 90, seed=1202)), OX, 676, W.P_SC + 0.03, w=660, anchor=(0.5, 1.0), shadow=(4, 8, 9, 0.45))
    # lina i Gates
    ciag = 26 * (0.5 - 0.5 * math.cos(t * 7)) if t < t_u - 0.1 else 60 * A.gladko(A.okno(t, t_u - 0.1, t_u + 0.1))
    g = K.lalka(st, t, "gates81", "gates81", 1010, flip=-1, przod=lambda s: (s["x"] - 44, s["yy"] - 214 + ciag * 0.8), tyl=lambda s: (s["x"] - 40, s["yy"] - 196 + ciag * 0.45), lean=2 + ciag * 0.1,
                mina=[(0, "neutral"), (t_u, "radosc")], hop=0, kiwa=-6 * A.puls(t, t_w, 0.2, 1.4, 0.4))
    hx, hy = g["przod"]["dlon"]
    st.line([(OX + 300, 60), (960, 40), (hx, hy), (hx + 6, hy + 90), (hx + 16, 690)], W.P_LALKI + 0.004, width=4, color=(206, 170, 104), alpha=1.0)
    # kartka kalendarza spada
    for i, mc in enumerate(("NOV 1983", "DEC 1983", "JAN 1984")):
        x, y = 206, 170
        if i > 0 or t < t_m + 0.05:
            if i == 0 or (i == 1):
                W.deko(st, f"kalendarz {i}", R.kartka(110, 120, txt=mc.replace(" ", "\n"), kolor=(250, 244, 228), seed=1215 + i), x, y, h=122, p=W.P_SC + 0.008 - 0.002 * i, napisy=i == 0 or t > t_m + 0.8)
        else:
            x, y, r = R.opada(t, t_m + 0.05, x - 14 * math.sin(3.4), y + 60, 690, v=170, bujanie=60, seed=2)
            st.put(KL.spr("kartka NOV", R.kartka(110, 120, txt="NOV\n1983", kolor=(250, 244, 228), seed=1215)), x, y, W.P_LALKI, h=122, anchor=(0.5, 0.5), rot=r, shadow=(3, 5, 5, 0.35))
    # fotoreporterzy
    for i, (key, x, h) in enumerate((("reporter", 236, 310), ("reporterka", 340, 296), ("klient1", 446, 306))):
        s = K.lalka(st, t, f"foto {key}", key, x, h=h, rzad="lalki", glebia=0.4 * i, flip=1, przod=lambda s: s["punkt"](236, 214), tyl=lambda s: s["punkt"](214, 226), mina=[(0, "neutral"), (t_u + 0.2, "zdziwienie"), (t_w + 0.3, "radosc")], lean=3 * A.puls(t, t_u, 0.2, 0.4, 0.4))
        W.w_dloni(st, t, f"aparat {i}", aparat(), s, (0.5, 0.75), 50, napis=False)
        for j in range(7):
            tb = t_w + 0.12 + 0.27 * j + 0.09 * i
            b = A.puls(t, tb, 0.02, 0.03, 0.12)
            if b > 0:
                x_, y_ = s["punkt"](236, 170)
                st.put(W.J.glow(), x_, y_, W.P_PRZOD, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.85 * b, shadow=None, tint=(0.95, 0.97, 1.0))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=0.98, extra=(1.05, 0.99, 0.94))
