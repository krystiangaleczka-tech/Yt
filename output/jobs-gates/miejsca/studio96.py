"""Miejsce: studio telewizyjne, 1996.

Czerń i bordo, jeden reflektor, kamera z czerwoną lampką, napis ON AIR, ekran za plecami. Ujęcie: sma_tv.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "studio96"


@KL.klocek
def kamera_tv(lampka, seed=2601):
    """Kamera studyjna na statywie, obiektyw w lewo (arkusz 220 × 330)."""
    c = (62, 62, 70)
    return KL.sklej(220, 330, [(KL.L([(120, 130), (70, 326)], 9), KL.sh(c, 0.8)), (KL.L([(120, 130), (172, 326)], 9), KL.sh(c, 0.8)), (KL.L([(120, 130), (122, 326)], 9), KL.sh(c, 0.9)), (KL.R(96, 112, 146, 140), KL.sh(c, 0.8), dict(edge=1)),
                               (KL.R(62, 26, 196, 116), c, dict(edge=2, shade=0.2)), (KL.P([(62, 44), (14, 34), (14, 108), (62, 98)]), KL.sh(c, 0.8), dict(edge=2)), (KL.R(4, 28, 16, 114), KL.sh(c, 1.3), dict(edge=1)), (KL.R(118, 8, 176, 28), KL.sh(c, 1.2), dict(edge=1)),
                               (KL.E(82, 16, 11, 11), (240, 54, 44) if lampka else (92, 36, 36), dict(edge=1, kind="gladki"))], seed)


@KL.klocek
def on_air(on, seed=2603):
    im = KL.sklej(230, 80, [(KL.R(0, 0, 230, 80), (60, 26, 30), dict(edge=2)), (KL.R(10, 10, 220, 70), (226, 52, 44) if on else (96, 40, 42), dict(kind="gladki", edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (115, 42), "ON AIR", 42, (255, 244, 224) if on else (150, 90, 88), waga=900))


@KL.klocek
def szary_pc(seed=2605):
    """Szary komputer w okularach i krzywym krawacie (arkusz 260 × 220)."""
    s = (164, 166, 170)
    return KL.sklej(260, 220, [(KL.R(50, 16, 210, 140), s, dict(edge=2, shade=0.15)), (KL.R(68, 32, 192, 122), (72, 92, 104), dict(kind="gladki", edge=1)), (KL.E(104, 72, 20, 18), (40, 36, 40)), (KL.E(156, 72, 20, 18), (40, 36, 40)), (KL.E(104, 72, 15, 13), (222, 232, 234), dict(kind="gladki", edge=0)),
                               (KL.E(156, 72, 15, 13), (222, 232, 234), dict(kind="gladki", edge=0)), (KL.R(122, 69, 138, 75), (40, 36, 40)), (KL.E(108, 74, 5, 5), (40, 36, 40)), (KL.E(160, 74, 5, 5), (40, 36, 40)), (KL.R(112, 102, 148, 107), (40, 36, 40)),
                               (KL.R(30, 140, 230, 176), KL.sh(s, 0.9), dict(edge=2)), (KL.P([(120, 138), (142, 140), (138, 152), (160, 200), (140, 214), (122, 196), (124, 152)]), (150, 96, 60), dict(edge=1)),
                               (KL.L([(128, 160), (150, 172)], 4), (226, 196, 110)), (KL.L([(128, 178), (154, 192)], 4), (226, 196, 110))], seed)


def s_sma_tv(st, w, t, T):
    """Z: Jobs w czarnej koszuli w świetle, przed nim kamera; na „television” zapala się ON AIR; na „problem” Jobs pochyla się do kamery;
    na „taste” za jego plecami na ekranie szary komputer w krzywym krawacie; reżyser za kamerą łapie się za głowę."""
    t_v, t_p, t_a = sl("sma_tv", "television"), sl("sma_tv", "problem"), sl("sma_tv", "taste")
    A.kadr(st, t, T, "PS", na=(620, 400), do=(552, 420), typ_do="Z", ruch_="przejazd", od=t_v - 0.2, przez=t_p - t_v, seed=103, wejscie=(-90, 0, 1.0))
    od = A.gladko(A.okno(t, t_a - 0.35, t_a + 0.1))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (84, 34, 42), wzor="akustyczne", wzor_kolor=(66, 26, 34), cokol=(576, (34, 24, 30)), x0=W.SC_X0, y0=W.SC_Y0, seed=2607))
    W.podloga(st, KL.podloga(2400, 170, "beton", (70, 62, 70), seed=2609))
    # ekran za plecami
    W.deko(st, "ekran studia", KL.sklej(350, 250, [(KL.R(0, 0, 350, 250), (40, 38, 46), dict(edge=2)), (KL.R(14, 14, 336, 236), (110, 140, 156) if t >= t_a - 0.1 else (56, 60, 74), dict(kind="gladki", edge=1))], 2611), 330, 210, h=250, napisy=False)
    if t >= t_a - 0.1:
        k = A.ruch(A.okno(t, t_a - 0.1, t_a + 0.2), 0, 0.1)
        st.put(KL.spr("szary komputer", szary_pc()), 330, 444, W.P_DEKO + 0.004, h=200 * k, anchor=(0.5, 1.0), rot=2.5 * math.sin(t * 4), shadow=(3, 5, 5, 0.35))
        st.put(W.J.glow(), 330, 330, W.P_DEKO + 0.006, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.24, shadow=None, tint=(0.7, 0.9, 1.0))
    on = t >= t_v
    W.deko(st, "ON AIR", on_air(on), 720, 214, h=66)
    if on:
        st.put(W.J.glow(), 720, 246, W.P_DEKO + 0.006, w=360, anchor=(0.5, 0.5), mode="add", alpha=0.42, shadow=None, tint=(1.0, 0.4, 0.34))
    st.put(KL.spr("snop studia", KL.snop(300, 540, (255, 244, 222))), 520, -40, W.P_LALKI + 0.012, h=780, anchor=(0.5, 0.0), mode="add", alpha=0.3, shadow=None)
    # Jobs
    k = A.gladko(A.okno(t, t_p - 0.15, t_p + 0.35))
    K.lalka(st, t, "jobs97", "jobs97", 490 + 26 * k, flip=1, przod=lambda s: s["punkt"](236 + 14 * math.sin(t * 5), 300 - 30 * k + 16 * math.sin(t * 6.4)), tyl=20 + 10 * math.sin(t * 3), lean=4 + 8 * k, mina=[(0, "neutral"), (t_p, "zlosc"), (t_a, "radosc")], mowi=[(t_p - 0.3, T)], kiwa=4 * math.sin(t * 4.4))
    # kamera i reżyser
    st.put(KL.spr("kamera studyjna", kamera_tv(on)), 752, 712, W.P_LALKI + 0.006, h=330, anchor=(0.5, 1.0), rot=0.6 * math.sin(t * 1.5), shadow=(4, 7, 8, 0.42))
    if on:
        st.put(W.J.glow(), 714, 398, W.P_LALKI + 0.008, w=110, anchor=(0.5, 0.5), mode="add", alpha=0.6, shadow=None, tint=(1.0, 0.36, 0.3))
    q = A.gladko(A.okno(t, t_a + 0.15, t_a + 0.45))
    K.lalka(st, t, "technik", "technik", 876 - 6 * od, flip=-1, h=306, przod=A.siega(lambda s: s["punkt"](186, 84), t, t_a + 0.15, t_a + 0.45, kat0=24), tyl=A.siega(lambda s: s["punkt"](108, 84), t, t_a + 0.15, t_a + 0.45, kat0=14, reka="tyl"), mina=[(0, "neutral"), (t_p, "zdziwienie"), (t_a + 0.1, "strach")], lean=-5 * q,
            kiwa=8 * q * math.sin(t * 9))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=0.99, extra=(1.04, 0.97, 0.95))
