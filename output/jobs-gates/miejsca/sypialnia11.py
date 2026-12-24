"""Miejsce: sypialnia Jobsa w Palo Alto, noc, 2011. Scena poważna.

Granat nocy, jedna ciepła lampka na stoliku przy łóżku, obok niej czerwony kubek z nitką i kremowa koperta. Okno na jabłoń.
Ujęcia: hak_list (koperta się obraca), k_koniec (dłoń Jobsa na liście, ostatni kadr filmu).
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "sypialnia11"
SC = (74, 78, 112)
OKNO = (150, 150, 380, 410)
X_STOL, BLAT_Y = 744, 548


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, SC, wzor="gladka", boazeria=(470, (58, 56, 82), "plyciny"), cokol=(572, (44, 40, 60)), otwory=[("okno", OKNO)], opaska=(120, 112, 128),
                     x0=W.SC_X0, y0=W.SC_Y0, seed=801)


@KL.klocek
def koldra(w=560, h=150, seed=803):
    return KL.sklej(w, h, [(KL.P([(0, 26), (60, 8), (220, 0), (400, 14), (w - 6, 20), (w, h), (6, h)]), (196, 190, 178), dict(edge=3, shade=0.25)),
                           (KL.P([(0, 26), (60, 8), (220, 0), (400, 14), (w - 6, 20), (w - 6, 48), (400, 42), (220, 30), (70, 38), (4, 56)]), (232, 226, 212), dict(edge=2))], seed)


def scena(st, w, t, swiatlo_lampki=1.0):
    W.okno(st, OKNO, KL.okno(230, 260, (130, 120, 134), szpr=(2, 2), seed=805), KL.widok(420, 340, "deby", "noc", seed=807))
    W.sciana(st, _sciana())
    W.deko(st, "zasłona L", zaslona(), 132, 120, h=360, napisy=False)
    W.deko(st, "zasłona P", zaslona(seed=811), 398, 120, h=360, napisy=False)
    W.deko(st, "zdjęcie", KL.rama(120, 90, (120, 84, 60), motyw="zdjecie", seed=813), 900, 210, h=88, napisy=False)
    W.podloga(st, KL.podloga(2400, 170, "deski", (86, 72, 82), seed=815))
    W.mebel(st, t, "łóżko", "sy_lozko", KL.lozko(640, 270, rama_kol=(104, 74, 62), koc=(196, 190, 178), poduszka=(236, 232, 224), seed=817), 700, 250, rzad="przy_scianie")
    x, y = X_STOL, W.STOPY
    W.mebel(st, t, "stolik", "sy_stolik", R.cokol(210, 164, (112, 76, 54), (150, 104, 72)), x, y - BLAT_Y + 9, rzad="przod")
    W.na_meblu(st, t, "lampka", R.lampka_nocna(), "stolik", 0.82, 118)
    lx, ly = x + 68, BLAT_Y - 78
    st.put(W.J.glow(), lx, ly, W.P_PRZOD + 0.006, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.42 * swiatlo_lampki, shadow=None, tint=(1.0, 0.76, 0.44))
    st.put(W.J.glow(), lx, ly, W.P_PRZOD + 0.007, w=180, anchor=(0.5, 0.5), mode="add", alpha=0.5 * swiatlo_lampki, shadow=None, tint=(1.0, 0.86, 0.6))
    W.rampa(st)


@KL.klocek
def zaslona(w=90, h=360, seed=809):
    parts = [(KL.R(0, 0, w, h), (94, 74, 104), dict(edge=2, shade=0.2))]
    for i in range(4):
        parts.append((KL.P([(8 + i * 22, 0), (18 + i * 22, 0), (22 + i * 22, h), (6 + i * 22, h)]), (112, 90, 120), dict(edge=1, cien=0.3)))
    return KL.sklej(w, h, parts, seed)


def jobs_w_lozku(st, t, x=580, lean=-17, **kw):
    """Jobs półleży oparty o poduszki; kołdra przykrywa go od pasa."""
    h = 312
    szk = K.lalka(st, t, "jobs11", "jobs11", x, h=h, y=W.y_siedzi("jobs11", h, 588), rzad="lalki", siedzi=True, flip=1, lean=lean, mina="neutral", mrugaj=False, oczy="zamkniete", **kw)
    st.put(KL.spr("kołdra", koldra()), 508, 556, W.P_LALKI + 0.008, w=540, anchor=(0.0, 0.0), shadow=(2, 5, 7, 0.4))
    return szk


def kubek_i_nitka(st, t, zwoj=False):
    """Czerwony kubek na stoliku; nitka zwisa z blatu albo leży zwinięta."""
    kx, ky = X_STOL + (8 if zwoj else -84), BLAT_Y - 14
    R.kubek_stoi(st, t, "kubek", kx, ky, W.P_PRZOD + 0.004, h=30, rot=180)
    if zwoj:
        pts = [(kx - 2 + (9 + i * 0.25) * math.cos(i * 0.5) * 1.6 + 26, BLAT_Y - 3 + (2.4 + i * 0.05) * math.sin(i * 0.5)) for i in range(60)]
        R.nitka_pts(st, pts, W.P_PRZOD + 0.0045, gr=2.2)
    else:
        R.nitka_pts(st, [(kx, ky - 15), (kx - 10, ky - 22), (kx - 24, ky - 6), (kx - 30, ky + 20), (kx - 32 + 3 * math.sin(t * 1.4), ky + 70), (kx - 28 + 5 * math.sin(t * 1.4), ky + 130)], W.P_PRZOD + 0.0045, gr=2.6)


def s_hak_list(st, w, t, T):
    """Z, poważnie: kamera zjeżdża z okna na stolik; na „letter” światło lampki podnosi się na kopertę; na „Gates” koperta obraca się
    i widać FROM BILL."""
    t_l, t_g = sl("hak_list", "letter"), sl("hak_list", "Gates")
    A.kadr(st, t, T, "PS", na=(420, 330), do=(724, 486), typ_do="D", ruch_="przejazd", od=0.0, przez=t_g - 0.2, seed=25, wejscie=(-60, -70, 1.1))
    k = 0.25 + 0.75 * A.gladko(A.okno(t, t_l - 0.2, t_l + 0.7))
    scena(st, w, t, k)
    jobs_w_lozku(st, t, przod=20, tyl=10)
    kubek_i_nitka(st, t)
    q = A.gladko(A.okno(t, t_g - 0.35, t_g + 0.25))
    c = math.cos(math.pi * (1 - q))  # -1 → tył, 1 → przód
    x = X_STOL - 14
    img = R.koperta() if c > 0 else R.koperta(napis="")
    W.rzecz(st, t, "koperta", img, x, BLAT_Y + 1, 62, W.P_PRZOD + 0.005, anchor=(0.5, 1.0), rot=-3, sx=max(0.05, abs(c)))
    st.spot = (X_STOL + 10, 500, W.P_PRZOD, 330 + 120 * k, 0.5)
    W.swiatlo(st, w, t, dim=0.86, extra=(0.98, 0.96, 1.06))


def s_k_koniec(st, w, t, T):
    """Z, poważnie: ta sama sypialnia; kamera podjeżdża; na „bed” widać dłoń Jobsa na liście i jego spokojną twarz; na „argued” światło
    lampki cieplejsze; nitka leży zwinięta. Ostre cięcie do czerni."""
    t_b, t_a = sl("k_koniec", "bed"), sl("k_koniec", "argued")
    A.kadr(st, t, T, "PB", na=(690, 470), do=(668, 482), typ_do="D", ruch_="przejazd", od=0.0, przez=T, seed=27, wejscie=(-100, 0, 1.2))
    ciepl = A.gladko(A.okno(t, t_a - 0.2, t_a + 1.2))
    scena(st, w, t, 0.7 + 0.45 * ciepl)
    kop = (X_STOL - 84, BLAT_Y - 34)  # list stoi na brzegu stolika, dłoń leży na nim
    jobs_w_lozku(st, t, lean=-11, przod=A.siega((kop[0] - 18, kop[1]), t, 0.0, max(0.5, t_b)), tyl=16)
    W.rzecz(st, t, "koperta", R.koperta(), kop[0], BLAT_Y + 1, 46, W.P_LALKI - 0.001, anchor=(0.5, 1.0), rot=0)
    kubek_i_nitka(st, t, zwoj=True)
    st.spot = (X_STOL - 40, 480, W.P_PRZOD, 400 + 80 * ciepl, 0.4 - 0.1 * ciepl)
    W.swiatlo(st, w, t, dim=0.88 + 0.06 * ciepl, extra=(0.98 + 0.1 * ciepl, 0.96, 1.06 - 0.12 * ciepl))
