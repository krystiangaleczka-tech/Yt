"""Miejsce: parking pod niskim biurowcem Microsoftu, przedmieście Seattle, 1981, deszczowy zmierzch.

Mokry granit, świerki, ciepłe okna w chłodnej fasadzie. Ujęcie: sea_lot.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "seattle81"
PLENER = True
FX, FY, FW, FH = 560, 236, 760, 370
OKNA = {f"o{i}": (600 + 112 * i, 330, 684 + 112 * i, 408) for i in range(6)}
WEJ = (836, 456, 946, 604)


def scena(st, w, t):
    W.niebo(st, "deszcz", seed=901)
    for i, (x, h) in enumerate(((60, 460), (200, 380), (330, 430), (470, 360), (1330, 480), (1200, 400), (700, 330), (980, 340))):
        st.put(KL.spr(f"świerk {i % 4}", KL.drzewo(460, "iglaste", seed=903 + i % 4)), x, 616, W.P_WIDOK + 0.004 * i, h=h, anchor=(0.5, 1.0), shadow=None, tint=(0.66, 0.82, 0.84))
    jasno = {o: (1.0 if i in (1, 2, 4) else 0.0) for i, o in enumerate(OKNA)}
    ark = lambda p: (p[0] - FX, p[1] - FY, p[2] - FX, p[3] - FY)  # noqa: E731
    W.wnetrza_okien(st, OKNA, jasno, cieplo=(236, 210, 140), ciemno=(40, 56, 66), seed=907)
    st.put(KL.spr("wejście", KL.wnetrze_za_oknem(140, 170, (214, 206, 160), meble=False, seed=908)), (WEJ[0] + WEJ[2]) / 2, WEJ[1] - 8, W.P_ZA_FASADA, w=140, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("biurowiec", KL.fasada(FW, FH, (112, 130, 134), wzor="panele", okna=[ark(o) for o in OKNA.values()], drzwi=[ark(WEJ)], dach="plaski", dach_kol=(56, 70, 74), opaska=(180, 196, 192),
                                         cokol=(FH - 26, (70, 84, 88)), seed=909), rim=2), FX, FY, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    W.ramy_okien(st, OKNA, jasno, rama=(180, 196, 192), szpr=(2, 1), poswiata=0.4, seed=910)
    st.put(KL.spr("drzwi biurowca", KL.okno(110, 148, (170, 186, 184), szpr=(2, 1), seed=911)), (WEJ[0] + WEJ[2]) / 2, (WEJ[1] + WEJ[3]) / 2, W.P_SC + 0.002, w=110, anchor=(0.5, 0.5), shadow=None)
    W.deko(st, "szyld", KL.szyld(300, 46, "MICROSOFT", tlo=(44, 76, 68), kolor=(240, 236, 214), styl="tablica", ramka=(180, 196, 192), seed=912), 891, 272, h=42)
    W.podloga(st, KL.ulica(2800, 200, chodnik=0.22, asfalt=(48, 58, 66), plyty=(104, 116, 118), linie="parking", mokra=True, seed=913))
    st.put(KL.spr("auto", KL.auto(420, 170, (74, 104, 96), styl="kombi", seed=914)), 1150, 690, W.P.wzgorza, w=330, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.4))
    W.latarnia(st, 470, y=150, h=540, barwa=(1.0, 0.86, 0.6), seed=915)
    W.pierwszy_plan(st, "krzaki", 90, w=480, h=120, kolor=(28, 44, 42), seed=917)


def s_sea_lot(st, w, t, T):
    """PO: Jobs idzie w deszczu z torbą na ramieniu (kamera z nim); na „Macintosh” torba świeci od środka; na „lamp” wyjmuje komputer
    i świeci nim sobie pod nogi jak latarką."""
    t_m, t_l = sl("sea_lot", "Macintosh"), sl("sea_lot", "lamp")
    t_w = t_l - 0.45
    A.kadr(st, t, T, "PO", na=(560, 392), do=(700, 408), ruch_="panorama", pf=0.76, seed=33, wejscie=(-60, 0, 0.8))
    scena(st, w, t)
    ch = A.chod(t, (-0.4, 190), (t_l + 0.2, 640), (T + 0.4, 720), krok=7, pochyl=2)
    wyjal = t >= t_w
    swi = A.gladko(A.okno(t, t_m, t_m + 0.35)) * (0.85 + 0.15 * math.sin(t * 9))
    j = K.lalka(st, t, "jobs83_plaszcz", "jobs83_plaszcz", flip=1, tyl=lambda szk: szk["punkt"](112, 262), mina=[(0, "neutral"), (t_m + 0.2, "radosc"), (t_l, "neutral")],
                przod=(A.siega(lambda szk: szk["punkt"](262, 300), t, t_w - 0.1, t_w + 0.35, kat0=40) if t > t_w - 0.1 else 16 + 12 * math.sin(t * 7)), kiwa=6 * A.okno(t, t_w, t_w + 0.4), **ch)
    x, y = j["punkt"](96, 214)
    W.rzecz(st, t, "torba", R.torba(), x, y - 4, 132, W.P_LALKI + 0.004, anchor=(0.5, 0.03), rot=4 * math.sin(t * 7))
    if not wyjal and swi > 0:
        st.put(W.J.glow(), x, y + 84, W.P_LALKI + 0.006, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.75 * swi, shadow=None, tint=(1.0, 0.86, 0.55))
    if wyjal:
        hx, hy = W.w_dloni(st, t, "Mac", R.mac("swieci"), j, (0.5, 0.06), 84, rot=6 * math.sin(t * 3))
        k = A.okno(t, t_l - 0.1, t_l + 0.15)
        st.put(KL.spr("snop komputera", KL.snop(300, 520, (255, 236, 180))), hx + 6, hy + 34, W.P_LALKI + 0.007, h=178, anchor=(0.5, 0.0), mode="add", alpha=0.6 * k, shadow=None, rot=-14)
        st.put(KL.spr("plama komputera", KL.plama(460, 90, (255, 236, 180))), hx + 54, 700, W.P_LALKI + 0.002, w=250, anchor=(0.5, 0.5), mode="add", alpha=0.7 * k, shadow=None)
        st.put(W.J.glow(), hx, hy + 34, W.P_LALKI + 0.008, w=170, anchor=(0.5, 0.5), mode="add", alpha=0.5 * k, shadow=None, tint=(1.0, 0.9, 0.6))
    W.deszcz(st, t, n=90, seed=33)
    W.zawieszka_czas(st, t, "SEATTLE, 1981", t0=0.2, trwanie=2.4, x=300, y=80)
    W.swiatlo(st, w, t, dim=0.96, extra=(0.92, 1.0, 1.03))
