"""Miejsce: pracownia inżyniera Apple nocą, 1983.

Fiolet nocy, zielona lampa, otwarty Mac, kubek na nitce, z którego wyskakują pytania Microsoftu. Ujęcie: pyt_pytania.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "pracownia83"
FIO = (108, 90, 130)
OKNO = (760, 130, 1080, 350)
BLAT = 556
KUB, KOMP = (790, 536), 640


@KL.klocek
def mac_otwarty(seed=1101):
    """Komputer bez pokrywy: w środku płytki i kineskop (arkusz 200 × 220)."""
    parts = [(KL.P([(14, 8), (186, 8), (196, 200), (4, 200)]), KL.sh(R.BEZ, 0.7), dict(edge=2)), (KL.R(26, 22, 174, 188), (58, 52, 54), dict(kind="gladki", edge=1)),
             (KL.P([(44, 34), (130, 34), (150, 60), (150, 92), (130, 116), (44, 116)]), (150, 160, 158), dict(edge=2)), (KL.R(38, 128, 164, 178), (66, 118, 86), dict(edge=1)),
             (KL.P([(8, 200), (192, 200), (186, 219), (14, 219)]), R.BEZ, dict(edge=1))]
    for i in range(7):
        parts.append((KL.R(46 + i * 16, 136 + 12 * (i % 3), 58 + i * 16, 146 + 12 * (i % 3)), (34, 32, 36), dict(kind="gladki", cien=0.2)))
    parts += [(KL.L([(150, 70), (166, 84), (160, 130)], 4), (206, 70, 60)), (KL.L([(140, 104), (156, 120), (150, 130)], 4), (226, 186, 90))]
    return KL.sklej(200, 220, parts, seed)


@KL.klocek
def peryskop(seed=1103):
    """Peryskop z wielkimi okularami Gatesa (arkusz 120 × 260)."""
    m, o = (112, 130, 134), (92, 64, 44)
    parts = [(KL.R(46, 40, 72, 260), m, dict(edge=2, shade=0.25)), (KL.R(38, 14, 100, 60), KL.sh(m, 1.12), dict(edge=2)), (KL.E(98, 37, 9, 18), (40, 50, 56), dict(edge=1)),
             (KL.R(4, 18, 56, 58), o, dict(edge=1)), (KL.R(62, 18, 114, 58), o, dict(edge=1)), (KL.R(11, 25, 49, 51), (206, 230, 232), dict(kind="gladki")), (KL.R(69, 25, 107, 51), (206, 230, 232), dict(kind="gladki")),
             (KL.R(54, 32, 64, 38), o)]
    im = KL.sklej(120, 260, parts, seed)

    def rys(d):
        for cx in (32, 90):
            d.ellipse([cx - 7, 32, cx + 7, 46], fill=(34, 30, 30, 255))
            d.line([(cx - 14, 24), (cx + 14, 22)], fill=(150, 112, 66, 255), width=5)
    return KL.warstwa(im, rys)


def s_pyt_pytania(st, w, t, T):
    """PŚ: z kubka wyskakują kartki ze znakiem zapytania; na „nervous” inżynier zatyka kubek dłonią; na „inside” z komputera wysuwa się
    peryskop z okularami Gatesa."""
    t_n, t_i = sl("pyt_pytania", "nervous"), sl("pyt_pytania", "inside")
    A.kadr(st, t, T, "PS", na=(700, 410), do=(742, 428), typ_do="Z", ruch_="przejazd", od=t_n, przez=t_i - t_n, seed=43)
    W.okno(st, OKNO, KL.okno(320, 220, (150, 138, 168), szpr=(3, 1), seed=1105), KL.widok(520, 300, "miasto", "noc", seed=1107))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, FIO, wzor="akustyczne", wzor_kolor=(94, 78, 116), cokol=(572, (56, 46, 72)), otwory=[("okno", OKNO)], opaska=(176, 164, 190), x0=W.SC_X0, y0=W.SC_Y0, seed=1109))
    W.deko(st, "schemat", KL.tablica(230, 150, rodzaj="biala", notatki=[("KEEP OUT", 0.5, 0.3, 28, (176, 44, 40)), ("of the Mac", 0.5, 0.62, 22, R.TUSZ)], seed=1111), 420, 216, h=150)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (74, 64, 96), seed=1113))
    W.mebel(st, t, "szafka", "pr_szafka", KL.szafka(150, 300, (92, 84, 112), 4, seed=1115), 1130, 270, rzad="przy_scianie")
    W.mebel(st, t, "stół", "pr_stol", KL.stol(640, 176, blat=(126, 96, 96), nogi=(78, 60, 72), seed=1117), 660, 160, rzad="przod")
    W.na_meblu(st, t, "lampka", KL.lampka(150, (78, 150, 104), seed=1119), "stół", 0.1, 150)
    st.put(W.J.glow(), 410, 470, W.P_PRZOD + 0.006, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.32, shadow=None, tint=(0.6, 1.0, 0.66))
    W.rzecz(st, t, "otwarty Mac", mac_otwarty(), KOMP, BLAT + 1, 150, W.P_PRZOD + 0.003, rot=0.8 * math.sin(t * 40) * A.puls(t, t_i - 0.15, 0.1, 0.2, 0.2))
    # peryskop wysuwa się z komputera i rozgląda
    k = A.ruch(A.okno(t, t_i - 0.05, t_i + 0.4), 0.0, 0.08)
    if t > t_i - 0.05:
        st.put(KL.spr("peryskop", peryskop()), KOMP + 6, BLAT - 128 + 150 * (1 - k), W.P_PRZOD + 0.0025, h=176, anchor=(0.5, 0.78), sx=0.72 + 0.28 * math.cos(max(0, t - t_i - 0.4) * 4), rot=3 * math.sin(t * 5), shadow=(3, 5, 5, 0.4))
    # kubek i pytania
    zat = t >= t_n + 0.12
    drz = 2.5 * math.sin(t * 50) * (zat and t < t_i)
    kx, ky = KUB[0] + drz * 0.5, KUB[1]
    R.kubek_stoi(st, t, "kubek", kx, ky, W.P_PRZOD + 0.004, h=42)
    R.nitka_pts(st, [(kx, ky + 20), (kx + 20, ky + 18), (kx + 60, ky + 21), (980, ky + 20), (1000, ky + 50), (1080, 640), (1400, 660)], W.P_PRZOD + 0.0035, gr=3)
    for i in range(12):
        t0 = 0.16 * i - 0.5
        if t0 > t_n - 0.1 or t < t0:
            continue
        dt = t - t0
        xk = kx + (((i * 0.618) % 1) - 0.42) * 330
        if dt < 0.5:
            q = 1 - (1 - dt / 0.5) ** 2
            x, y, r = kx + (xk - kx) * q * 0.7, ky - 20 - 190 * q, 90 * q * (1 if i % 2 else -1)
        else:
            x, y, r = R.opada(dt, 0.5, kx + (xk - kx) * 0.7 - 14 * math.sin(i * 1.7), ky - 210, 546 + (i % 3) * 3 if 370 < xk < 960 else 690, v=150, seed=i)
        st.put(KL.spr("pytanie", R.kartka(60, 70, txt="?", kolor=(250, 244, 226) if i % 2 else (214, 236, 228), rozmiar=54, tusz=(176, 44, 40), seed=1121 + i % 2)), x, y, W.P_PRZOD + 0.005 + 0.0002 * i, h=46, anchor=(0.5, 0.5), rot=r,
               shadow=(2, 4, 4, 0.3))
    # inżynier
    K.lalka(st, t, "inzynier", "inzynier", 872, flip=-1, rzad="lalki", przod=A.siega((kx + 2, ky - 24), t, t_n - 0.25, t_n + 0.12, kat0=30), tyl=A.siega(lambda s: s["punkt"](176, 176), t, t_i + 0.2, t_i + 0.5, kat0=20, reka="tyl"),
                  
                  mina=[(0, "zdziwienie"), (t_n, "strach"), (t_i + 0.15, "zdziwienie")], kiwa=4 * math.sin(t * 6), lean=drz * 0.3 + 3)
    W.swiatlo(st, w, t, dim=0.96, extra=(0.98, 0.98, 1.05))
