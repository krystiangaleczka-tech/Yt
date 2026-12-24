"""Miejsce: białe studio reklamy, 2006.

Biel bez końca, młody w bluzie i pan w za ciasnym garniturze. Ujęcie: rek_pc.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "reklama06"


@KL.klocek
def segregator(i, seed=3101):
    k = ((70, 90, 130), (150, 60, 54), (96, 110, 90), (176, 150, 96))[i]
    im = KL.sklej(60, 150, [(KL.R(0, 0, 60, 150), k, dict(edge=2, shade=0.2)), (KL.R(10, 22, 50, 70), (246, 240, 226), dict(edge=1, kind="gladki")), (KL.E(30, 116, 10, 10), (220, 222, 226), dict(edge=1)), (KL.E(30, 116, 5, 5), KL.sh(k, 0.5))], seed + i)
    return KL.warstwa(im, lambda d: KL.napis(d, (30, 46), "TAX", 18, R.TUSZ, waga=900))


@KL.klocek
def okulary(seed=3107):
    c = (50, 44, 44)
    return KL.sklej(100, 40, [(KL.R(2, 4, 42, 36), c, dict(edge=1)), (KL.R(58, 4, 98, 36), c, dict(edge=1)), (KL.R(9, 11, 35, 29), (220, 232, 236), dict(kind="gladki")), (KL.R(65, 11, 91, 29), (220, 232, 236), dict(kind="gladki")), (KL.R(40, 15, 60, 21), c)], seed)


@KL.klocek
def guzik(seed=3109):
    return KL.sklej(30, 30, [(KL.E(15, 15, 13, 13), (110, 84, 60), dict(edge=1)), (KL.E(11, 15, 2, 2), (50, 40, 34)), (KL.E(19, 15, 2, 2), (50, 40, 34))], seed)


def s_rek_pc(st, w, t, T):
    """PP: pan w garniturze potyka się o kabel; na „strong” młody nawet nie wyjmuje rąk z kieszeni; na „clumsy” pan kicha i odpada mu
    guzik; na „suit” rozpada się na stos segregatorów i okularów."""
    t_s, t_c, t_g = sl("rek_pc", "strong"), sl("rek_pc", "clumsy"), sl("rek_pc", "suit")
    A.kadr(st, t, T, "PP", na=(640, 400), do=(700, 424), typ_do="PB", ruch_="przejazd", od=t_c - 0.8, przez=1.0, seed=141, wstrzas=[(t_c + 0.1, 3.0), (t_g + 0.25, 6.0)])
    st.put(KL.spr("biel", KL.sklej(520, 260, [(KL.R(0, 0, 520, 260), (242, 242, 240), dict(kind="gladki"))], 3111), rim=0), 640, -300, W.P_SC, w=2080, h=1020, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("biała podłoga", KL.sklej(600, 60, [(KL.P([(0, 6), (150, 0), (450, 1), (600, 6), (600, 60), (0, 60)]), (226, 227, 228), dict(kind="gladki", edge=1))], 3113), rim=0), 640, 590, W.P.droga, w=2400, h=190, anchor=(0.5, 0.0), shadow=None)
    st.put(W.J.glow(), 640, 420, W.P_SC + 0.01, w=1300, anchor=(0.5, 0.5), mode="add", alpha=0.12, shadow=None)
    XP = 830
    t_p = 0.75  # potknięcie
    # kabel po podłodze
    nap = A.puls(t, t_p - 0.25, 0.2, 0.15, 0.3)
    st.line([(1400, 690), (1140, 694), (1010, 686 - 26 * nap), (XP + 40, 690), (760, 700), (690, 694)], W.P_LALKI - 0.01, width=5, color=(60, 60, 66))
    W.rzecz(st, t, "wtyczka", KL.sklej(40, 26, [(KL.R(0, 4, 28, 22), (60, 60, 66), dict(edge=1)), (KL.R(26, 7, 38, 11), (180, 180, 186)), (KL.R(26, 15, 38, 19), (180, 180, 186))], 3115), 684, 702, 20, W.P_LALKI - 0.009, sx=-1.0)
    # młody: bluza, ręce w kieszeniach
    K.lalka(st, t, "mlody", "mlody", 470, flip=1, przod=lambda s: s["punkt"](196, 372), tyl=lambda s: s["punkt"](112, 372), mina=[(0, "neutral"), (t_p, "zdziwienie"), (t_p + 0.6, "neutral"), (t_c + 0.1, "zdziwienie"), (t_g + 0.3, "zdziwienie")], kiwa=4 * math.sin(t * 2), lean=2 * math.sin(t * 1.3))
    rozp = t >= t_g + 0.08
    if not rozp:
        ch = A.chod(t, (-0.45, 1080), (t_p, XP + 40), (t_p + 0.5, XP), krok=9, pochyl=3)
        potk = A.puls(t, t_p - 0.05, 0.16, 0.12, 0.4)
        nab = A.puls(t, t_c - 0.55, 0.45, 0.02, 0.05)  # nabiera powietrza
        kich = A.puls(t, t_c, 0.06, 0.12, 0.35)
        drg = 2.4 * math.sin(t * 60) * A.okno(t, t_g - 0.3, t_g)
        s = K.lalka(st, t, "pan_pc", "pan_pc", **dict(ch, x=ch["x"] + drg, lean=ch["lean"] - 26 * potk + 10 * nab - 20 * kich), flip=-1, przod=16 + 90 * potk if kich <= 0 else (lambda q: q["punkt"](206, 170)), tyl=14 + 100 * potk,
                    mina=[(0, "neutral"), (t_p - 0.05, "strach"), (t_p + 0.6, "neutral"), (t_c - 0.5, "zdziwienie"), (t_c, "placz"), (t_c + 0.6, "zdziwienie")])
        if t >= t_c:
            x0, y0 = s["punkt"](172, 356)
            d = t - t_c - 0.04
            if 0 < d < 0.9:
                x, y = x0 - 330 * d, y0 - 200 * d + 700 * d * d
                st.put(KL.spr("guzik", guzik()), x, min(y, 700), W.P_LALKI + 0.01, w=24, anchor=(0.5, 0.5), rot=900 * d, shadow=(2, 4, 4, 0.35))
            elif d >= 0.9:
                st.put(KL.spr("guzik", guzik()), x0 - 300, 702, W.P_LALKI + 0.01, w=24, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.35))
            for i in range(7):
                d2 = t - t_c
                if d2 < 0.45:
                    hx, hy = s["punkt"](196, 160)
                    st.put(KL.spr("kropla", KL.sklej(16, 16, [(KL.E(8, 8, 6, 6), (170, 206, 226), dict(edge=0))], 3117)), hx - (60 + 220 * d2) * (0.6 + 0.08 * i), hy + (i - 3) * (10 + 90 * d2), W.P_LALKI + 0.011, w=10, anchor=(0.5, 0.5), shadow=None, alpha=1 - d2 / 0.45)
    else:
        d = t - (t_g + 0.08)
        # stos segregatorów w miejscu pana: kolumna rozsypuje się w dół
        for i in range(16):
            kol, rz = i % 4, i // 4
            x0, y0 = XP - 40 + 27 * kol, 690 - 66 * rz
            q = min(1.0, max(0, d - 0.02 * (3 - rz)) / 0.42)
            x1, y1 = XP - 130 + ((i * 7) % 16) * 17, 704 - 20 * ((i * 5) % 4)
            e = q * q
            W.rzecz(st, t, f"segregator {i % 4}", segregator(i % 4), x0 + (x1 - x0) * q, y0 + (y1 - y0) * e - 40 * math.sin(math.pi * q), 96, W.P_LALKI + 0.0004 * i, rot=((i * 53) % 180 - 90) * q, anchor=(0.5, 0.7))
        yo = min(612, 430 + 900 * d * d)
        st.put(KL.spr("okulary", okulary()), XP - 6, yo - 14 * math.exp(-6 * max(0, d - 0.45)) * abs(math.sin(d * 14)), W.P_LALKI + 0.012, w=70, anchor=(0.5, 0.5), rot=8 * (d > 0.45), shadow=(2, 4, 4, 0.35))
        for i in range(8):
            x, y, r = R.opada(t, t_g + 0.12 + 0.02 * i, XP - 90 + 26 * i, 470 - 20 * (i % 3), 700, v=230, seed=i)
            st.put(KL.spr("kartka pc", R.kartka(80, 100, seed=3119)), x, y, W.P_LALKI + 0.013, h=40, anchor=(0.5, 0.5), rot=r, shadow=(2, 4, 4, 0.3))
        for i in range(4):
            st.put(W.J.glow(), XP - 90 + 60 * i, 670 - 50 * d, W.P_LALKI + 0.014, w=130 + 120 * d, anchor=(0.5, 0.5), alpha=0.3 * max(0, 1 - 1.4 * d), shadow=None, tint=(0.8, 0.78, 0.74))
    W.swiatlo(st, w, t, dim=0.98, extra=(1.0, 1.0, 1.0))
