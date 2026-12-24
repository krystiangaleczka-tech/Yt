"""Miejsce: biuro Jobsa w pustym budynku, 1985. Poważnie, bez gagów.

Wielka pusta szarość, jedno biurko w samym kącie, kubek na nitce ze ściany. Ujęcie: syb_telefon.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "syberia"
OKNO = (250, 150, 560, 400)
XB, BLAT = 1010, 566


def s_syb_telefon(st, w, t, T):
    """PŚ, poważnie: światło z okna przesuwa się po podłodze; na „calls” Jobs podnosi kubek, słucha i odkłada; na „home” wstaje i bierze
    płaszcz; na „depressed” gasi lampę i zostaje sam cień."""
    t_c, t_h, t_d = sl("syb_telefon", "calls"), sl("syb_telefon", "home"), sl("syb_telefon", "depressed")
    ciemno = A.okno(t, t_d + 0.05, t_d + 0.2)
    A.kadr(st, t, T, "PO", na=(640, 380), do=(800, 400), typ_do="PS", ruch_="dojazd", seed=75, wejscie=(-110, 0, 1.1))
    W.okno(st, OKNO, KL.okno(310, 250, (150, 156, 168), szpr=(3, 1), seed=1801), KL.widok(520, 340, "parking", "zmierzch", seed=1803))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (156, 170, 146), wzor="gladka", cokol=(574, (104, 116, 98)), gzyms=(-20, (130, 144, 122)), otwory=[("okno", OKNO)], opaska=(176, 180, 190), x0=W.SC_X0, y0=W.SC_Y0, seed=1805))
    W.podloga(st, KL.podloga(2400, 170, "beton", (128, 132, 142), seed=1807))
    # światło z okna na podłodze przesuwa się z lewej na prawo i gaśnie
    xs = 300 + 330 * t / T
    st.put(KL.spr("plama z okna", KL.sklej(300, 90, [(KL.P([(60, 2), (298, 2), (240, 88), (2, 88)]), (255, 236, 196), dict(kind="gladki", edge=0))], 1809), rim=0), xs, 690, W.P.wzgorza + 0.02, w=360, anchor=(0.5, 1.0), mode="add", alpha=0.34 * (1 - 0.7 * t / T), shadow=None)
    # biurko w kącie
    W.mebel(st, t, "krzesło", "sy_krzeslo", (KL.krzeslo(260, (96, 92, 98), seed=1811), {}), 1050, 190, rzad="lalki", glebia=-1.0)
    W.mebel(st, t, "biurko", "sy_biurko", KL.biurko(300, 220, (128, 118, 112), seed=1813), XB, 148, rzad="przod")
    W.na_meblu(st, t, "lampa", KL.lampka(150, (110, 116, 126), seed=1815), "biurko", 0.85, 104)
    if ciemno < 1:
        st.put(W.J.glow(), 1090, 500, W.P_PRZOD + 0.01, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.4 * (1 - ciemno), shadow=None, tint=(1.0, 0.86, 0.6))
    # kubek wisi na gwoździu na ścianie
    GW = (890, 372)
    st.put(KL.spr("gwóźdź", KL.sklej(12, 12, [(KL.E(6, 6, 5, 5), (90, 92, 100))], 1817)), GW[0], GW[1], W.P_SC + 0.004, w=9, anchor=(0.5, 0.5), shadow=None)
    trz = t_c + 0.1 < t < t_c + 1.75
    # Jobs: siedzi, słucha, wstaje, bierze płaszcz, gasi
    q = A.gladko(A.okno(t, t_h - 0.15, t_h + 0.3))
    sied = W.y_siedzi("jobs83", 312, 616)
    if t < t_h - 0.1:
        przod = A.siega((GW[0] + 16, GW[1] + 66), t, t_c - 0.45, t_c + 0.05, kat0=24) if not trz and t < t_c + 0.2 else (R.cel_kubka("ucho") if trz else 22)
        j = K.lalka(st, t, "jobs83", "jobs83", 1000, flip=-1, y=sied, siedzi=True, nogi=704, rzad="lalki", przod=22 if trz else przod, tyl=(lambda s: s["punkt"](104, 146)) if trz else 14, mina="neutral", lean=-3)
    else:
        klucz = "jobs83_plaszcz" if t > t_h + 0.75 else "jobs83"
        x = 1000 - 34 * q
        gasi = A.siega((1070, 502), t, t_d - 0.35, t_d + 0.02, kat0=18)
        j = K.lalka(st, t, "jobs83", klucz, x, flip=1 if t > t_h + 0.35 else -1, y=sied + (W.STOPY - sied) * q, rzad="lalki", przod=gasi if t > t_d - 0.35 else (A.siega(lambda s: s["punkt"](214, 236), t, t_h + 0.45, t_h + 0.75, kat0=30)), tyl=14, mina="neutral", kiwa=5 * A.okno(t, t_d - 0.6, t_d))
    if trz:
        a, _ = R.kubek_w_dloni(st, t, "kubek", j, "ucho", h=34, reka="tyl")
        R.nitka(st, a, GW, W.P_SC + 0.006, zwis=22, drg=0.8, t=t)
    else:
        kol = 5 * math.sin(t * 2.2) * math.exp(-0.4 * max(0, t - t_c - 1.75))
        k = R.kubek_stoi(st, t, "kubek", GW[0] + 2 * kol, GW[1] + 96, W.P_SC + 0.006, h=36, rot=kol)
        R.nitka_pts(st, [GW, (GW[0] + kol, GW[1] + 30), (k[0], k[1] - 22)], W.P_SC + 0.005)
    if t < t_h + 0.75:
        W.deko(st, "płaszcz na wieszaku", plaszcz(), 1186, 352, h=170, p=W.P_SC + 0.01, napisy=False)
    if ciemno > 0:
        st.put(KL.spr("cień człowieka", KL.sylwetka(240, (64, 68, 82), "stoi", seed=1819)), 760, 590, W.P_SC + 0.003, h=420, anchor=(0.5, 1.0), shadow=None, alpha=0.5 * ciemno)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=0.96 - 0.42 * ciemno - 0.08 * t / T, extra=(0.94 - 0.06 * ciemno, 0.98, 1.05 + 0.1 * ciemno))


@KL.klocek
def plaszcz(seed=1821):
    k = (72, 70, 80)
    return KL.sklej(110, 210, [(KL.R(50, 0, 60, 24), (120, 110, 100)), (KL.P([(30, 20), (80, 20), (104, 60), (100, 206), (10, 206), (6, 60)]), k, dict(edge=2, shade=0.25)), (KL.L([(55, 30), (55, 200)], 3), KL.sh(k, 0.7)), (KL.P([(38, 20), (72, 20), (55, 60)]), KL.sh(k, 1.2), dict(edge=1))], seed)
