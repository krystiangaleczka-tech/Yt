"""Miejsce: dwa stoły pod jedną lampą — obraz idei filmu.

Z lewej Jobs zamyka czarną kostkę, z prawej Gates rozdaje dyskietki różnym komputerom; między nimi czerwona nitka. Ujęcie: next_dwie.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "dwa_stoly"
XL, XR, BLAT = 330, 940, 572
KOMP = [(790, "crt", (222, 206, 176)), (872, "crt", (176, 60, 52)), (956, "crt", (70, 128, 122)), (1040, "crt", (206, 164, 84)), (1122, "crt", (120, 104, 140))]


@KL.klocek
def tasma(seed=2003):
    return KL.sklej(30, 200, [(KL.R(4, 0, 26, 200), (206, 44, 40), dict(edge=1))], seed)


def s_next_dwie(st, w, t, T):
    """PŚ: Jobs zamyka czarną kostkę i zawiązuje na niej wstążkę; na „whole” obejmuje ją rękami; na „Gates” Gates rozdaje dyskietki,
    które wskakują do rzędu różnych komputerów; na „everyone” cały rząd zapala się naraz."""
    t_w, t_g, t_e = sl("next_dwie", "whole"), sl("next_dwie", "Gates"), sl("next_dwie", "everyone")
    A.kadr(st, t, T, "PS", na=(420, 384), do=(760, 384), typ_do="PS", ruch_="panorama", od=t_g - 0.9, przez=0.9, seed=85, wstrzas=[(t_e, 3.0)], wejscie=(-100, 0, 1.0))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (70, 54, 74), wzor="gladka", cokol=(574, (44, 34, 48)), x0=W.SC_X0, y0=W.SC_Y0, seed=2005))
    for s_, k, x in ((-1, (150, 92, 72), -160), (1, (58, 110, 106), 640)):
        st.put(KL.spr(f"tło {s_}", KL.sklej(400, 330, [(KL.R(0, 0, 400, 330), k, dict(edge=2, shade=0.12))], 2007 + s_)), x, -240, W.P_SC + 0.002, w=800, h=838, anchor=(0.0, 0.0), shadow=None)
    W.podloga(st, KL.podloga(2400, 170, "deski", (120, 88, 72), seed=2009))
    W.lampa(st, t, 640, KL.lampa("stozek", (226, 186, 84), seed=2011), h=190, y=-6, alpha=0.44, w_swiatla=900, seed=2013)
    st.put(W.J.glow(), 640, 440, W.P_SC + 0.01, w=1200, anchor=(0.5, 0.5), mode="add", alpha=0.26, shadow=None, tint=(1.0, 0.86, 0.6))
    W.mebel(st, t, "stół Jobsa", "ds_stol1", KL.stol(420, 160, blat=(208, 150, 96), nogi=(140, 92, 58), seed=2015), XL, 138, rzad="przod")
    W.mebel(st, t, "stół Gatesa", "ds_stol2", KL.stol(520, 160, blat=(96, 142, 134), nogi=(56, 94, 90), seed=2017), XR, 138, rzad="przod")
    # nitka dzieli obraz
    R.nitka_pts(st, [(640 + 5 * math.sin(t * 1.4 + 0.02 * y) * math.sin(math.pi * (y + 40) / 800), y) for y in range(-40, 761, 20)], W.P_SC + 0.02, gr=4)
    # Jobs i kostka
    zamk = t >= 0.5
    zaw = A.okno(t, 0.6, t_w - 0.15)
    W.rzecz(st, t, "kostka", R.kostka(wstazka=zaw >= 1, klapka=not zamk), XL + 48, BLAT + 1, 126, W.P_PRZOD + 0.004, rot=0.6 * math.sin(t * 24) * (0.42 < t < 0.6))
    if 0 < zaw < 1:
        st.put(KL.spr("wstążka", tasma()), XL + 48, BLAT - 122, W.P_PRZOD + 0.005, h=126 * zaw, w=15, anchor=(0.5, 0.0), shadow=(1, 2, 2, 0.3))
    ob = A.gladko(A.okno(t, t_w - 0.1, t_w + 0.35))
    if t < t_w - 0.1:
        prz = (lambda s: (XL + 30, BLAT - 134 + 12 * math.sin(t * 14))) if zamk else (lambda s: (XL + 20, BLAT - 150 + 30 * t))
        ty = (lambda s: (XL + 6, BLAT - 110 + 10 * math.sin(t * 14 + 2)))
    else:
        prz, ty = (lambda s: (XL + 30 + 22 * ob, BLAT - 134 + 40 * ob)), (lambda s: (XL + 4 - 10 * ob, BLAT - 110 + 60 * ob))
    K.lalka(st, t, "jobs90", "jobs90", XL - 74 + 4 * ob, flip=1, rzad="lalki", glebia=0.0, przod=prz, tyl=ty, lean=4 - 1 * ob, mina=[(0, "neutral"), (t_w, "radosc"), (t_g + 0.4, "neutral"), (t_e, "zlosc")], oczy="zamkniete" if t_w + 0.3 < t < t_g else None)
    if ob > 0:  # ręka na wierzchu kostki
        st.put(KL.spr("dłoń na kostce", KL.sklej(40, 24, [(KL.E(20, 12, 18, 10), (238, 196, 158), dict(edge=1))], 2019)), XL + 78, BLAT - 88, W.P_PRZOD + 0.006, w=26 * ob, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.3))
    # Gates, komputery, dyskietki
    on = t >= t_e and not (t_e + 0.1 < t < t_e + 0.16)
    for i, (x, styl, kol) in enumerate(KOMP):
        t0 = t_g + 0.1 + 0.3 * i
        W.rzecz(st, t, f"komputer {i}", KL.monitor(200, 180, obudowa=kol, ekran=(150, 226, 200) if on else (40, 50, 52), styl=styl, seed=2021 + i), x, BLAT + 1, 78 + 10 * (i % 2), W.P_PRZOD + 0.004, rot=2.5 * math.exp(-max(0, t - t0 - 0.45) * 7) * math.sin(t * 40) * (t > t0 + 0.45))
        if on:
            st.put(W.J.glow(), x, BLAT - 44, W.P_PRZOD + 0.008, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.4, shadow=None, tint=(0.7, 1.0, 0.9))
        if t0 <= t < t0 + 0.45:
            xx, yy, rr = R.lot(t, t0, 0.45, (734, 480), (x, BLAT - 40), 120, 340)
            st.put(KL.spr("dyskietka", R.dyskietka(90)), xx, yy, W.P_PRZOD + 0.01, h=32, anchor=(0.5, 0.5), rot=rr, shadow=(2, 4, 4, 0.35))
    rzuca = sum(A.puls(t, t_g - 0.02 + 0.3 * i, 0.1, 0.02, 0.12) for i in range(5))
    g = K.lalka(st, t, "gates81", "gates95", 700, flip=1, rzad="lalki", glebia=0.0, przod=lambda s: s["punkt"](208 + 60 * min(1, rzuca), 300 - 70 * min(1, rzuca)), tyl=lambda s: s["punkt"](190, 330), mina=[(0, "neutral"), (t_g, "radosc")], kiwa=4 * math.sin(t * 4), lean=3)
    W.w_dloni(st, t, "plik dyskietek", R.dyskietka(90, (206, 60, 46)), g, (0.5, 0.6), 32, reka="tyl")
    W.rampa(st)
    W.swiatlo(st, w, t, extra=(1.05, 0.99, 0.92))
