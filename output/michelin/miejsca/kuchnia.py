"""Kuchnia Brasa: siedem odsłon tej samej kuchni (serwis, styczeń, chłodnia, 1999, lodówka, lato, zawór).

Stałe: długi piec albo blat z przodu, wieszak z patelniami i opona na haku. Zmieniają się pora, barwy i to, co stoi.
"""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl

STAL, CIEMNA, MIEDZ = (120, 124, 130), (59, 59, 64), (176, 104, 56)
H = 336  # wzrost Brasa w kuchni


@KL.klocek
def _piec(w=560, h=150, kolor=(74, 74, 80), okucie=(176, 104, 56), seed=1001):
    """Długi piec: płyta z miedzianą krawędzią, drzwiczki, pokrętła i zadrapania od garnków."""
    parts = [(KL.R(0, 0, w, 20), KL.sh(kolor, 1.35), dict(edge=1)), (KL.R(4, 18, w - 4, h), kolor, dict(edge=2, shade=0.16)), (KL.R(0, 20, w, 27), okucie, dict(edge=1))]
    n = max(2, int(w / 190))
    for i in range(n):
        x0 = 14 + (w - 28) * i / n
        x1 = x0 + (w - 28) / n - 10
        parts += [(KL.R(x0, 60, x1, h - 12), KL.sh(kolor, 1.18), dict(edge=2)), (KL.R(x0 + 14, 70, x1 - 14, 77), okucie, dict(edge=1)), (KL.R(x0 + 22, 88, x1 - 22, h - 24), KL.sh(kolor, 0.55), dict(cien=0.1))]
        for k in range(3):
            parts.append((KL.E(x0 + 22 + k * 30, 43, 8, 8), okucie, dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(16):
            x = (i * 137) % (w - 40) + 10
            d.line([(x, 32 + (i * 7) % 20), (x + 16 + (i * 5) % 22, 36 + (i * 11) % 20)], fill=KL.sh(kolor, 1.7) + (120,), width=2)
    return KL.warstwa(im, rys)


def piec(w=560, h=150, **kw):
    return _piec(w, h, **kw), {"blat": (0, w, 3)}


@KL.klocek
def _blat(w=640, h=150, blat=(150, 156, 160), front=(98, 112, 122), seed=1003):
    """Blat roboczy: gruba płyta, szafki z uchwytami."""
    parts = [(KL.R(0, 0, w, 22), blat, dict(edge=2)), (KL.R(8, 20, w - 8, h), front, dict(edge=2, shade=0.14))]
    n = max(3, int(w / 150))
    for i in range(n):
        x0 = 16 + (w - 32) * i / n
        x1 = x0 + (w - 32) / n - 8
        parts += [(KL.R(x0, 34, x1, h - 10), KL.sh(front, 1.12), dict(edge=1)), (KL.R(x1 - 22, 48, x1 - 12, 82), KL.sh(blat, 1.2), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


def blat(w=640, h=150, **kw):
    return _blat(w, h, **kw), {"blat": (0, w, 3)}


@KL.klocek
def okap(w=560, h=150, kolor=(86, 86, 92), okucie=(176, 104, 56), seed=1005):
    return KL.sklej(w, h, [(KL.R(w * 0.36, 0, w * 0.64, h * 0.5), KL.sh(kolor, 0.85), dict(edge=2)), (KL.P([(w * 0.3, h * 0.36), (w * 0.7, h * 0.36), (w - 2, h * 0.84), (2, h * 0.84)]), kolor, dict(edge=2, shade=0.18)),
                           (KL.R(0, h * 0.82, w, h - 2), okucie, dict(edge=1))], seed)


@KL.klocek
def lodowka(w=200, h=420, kolor=(232, 222, 196), seed=1007):
    """Kremowa lodówka: dwoje drzwi, klamki, zaokrąglone rogi."""
    return KL.sklej(w, h, [(KL.R(10, h - 16, 40, h), (60, 56, 54)), (KL.R(w - 40, h - 16, w - 10, h), (60, 56, 54)), (KL.M(KL.R(4, 26, w - 4, h - 8), KL.R(26, 4, w - 26, 40), KL.E(30, 30, 26, 26), KL.E(w - 30, 30, 26, 26)), kolor, dict(edge=2, shade=0.14, kind="gladki")),
                           (KL.R(12, h * 0.3, w - 12, h * 0.3 + 5), KL.sh(kolor, 0.62), dict(cien=0.0)), (KL.R(18, h * 0.17, 28, h * 0.27), (150, 146, 140), dict(edge=1)), (KL.R(18, h * 0.34, 28, h * 0.5), (150, 146, 140), dict(edge=1))], seed)


@KL.klocek
def magnes(d=26, kolor=(196, 74, 46), seed=1009):
    return KL.sklej(d, d, [(KL.E(d / 2, d / 2, d / 2 - 2, d / 2 - 2), kolor, dict(edge=1)), (KL.E(d * 0.4, d * 0.38, d * 0.13, d * 0.13), KL.sh(kolor, 1.5), dict(cien=0.0))], seed)


@KL.klocek
def kran(w=90, h=120, kolor=(186, 192, 196), seed=1011):
    """Kran nad zlewem: wylewka w prawo, kurek w ułamku (0,3; 0,42)."""
    return KL.sklej(w, h, [(KL.L([(w * 0.3, h - 4), (w * 0.3, h * 0.34), (w * 0.44, h * 0.12), (w * 0.7, h * 0.12), (w * 0.82, h * 0.36)], 13), kolor, dict(edge=1)), (KL.R(w * 0.14, h * 0.86, w * 0.46, h - 1), KL.sh(kolor, 0.8), dict(edge=1)), (KL.L([(w * 0.1, h * 0.5), (w * 0.5, h * 0.42)], 11), (196, 74, 46), dict(edge=1))], seed)


@KL.klocek
def ziola(w=60, h=110, kolor=(104, 130, 84), seed=1013):
    """Wiązka ziół do góry nogami na sznurku."""
    parts = [(KL.R(w / 2 - 2, 0, w / 2 + 2, 26), (150, 120, 80))]
    for i in range(9):
        a = (i - 4) * 0.13
        parts.append((KL.P([(w / 2 - 3, 22), (w / 2 + 3, 22), (w / 2 + math.sin(a) * h * 0.72 + 8, h * (0.98 - abs(a) * 0.3)), (w / 2 + math.sin(a) * h * 0.72 - 8, h * (0.92 - abs(a) * 0.3))]), KL.sh(kolor, 0.84 + 0.07 * (i % 5)), dict(kind="lisc", edge=1, cien=0.3)))
    parts.append((KL.R(w / 2 - 8, 20, w / 2 + 8, 30), (196, 160, 104), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


def wieszak(st, t, x0, x1, y, rzeczy_, opona_x=None, opona_d=112, kolor=(150, 100, 62), gora=-60, blur=None):
    """Drążek z patelniami i garnkami na hakach; opona_x — opona wisi na haku między patelniami."""
    p = W.P_SC + 0.02
    for x in (x0 + 26, x1 - 26):
        W.nitka(st, t, "wieszak", [(x, gora), (x, y)], p, width=3, color=(70, 58, 50))
    W.rz(st, t, "wieszak", KL_drazek(int(x1 - x0), kolor), (x0 + x1) / 2, y, p=p, anchor=(0.5, 0.5), rodzaj="dekoracja")
    for i, (x, img, h) in enumerate(rzeczy_):
        r = 2.2 * math.sin(t * 1.3 + i * 1.7)
        W.rz(st, t, f"patelnia {i}", img, x, y + 4, h=h, p=p + 0.002, anchor=(0.5, 0.03), rot=r, rodzaj="dekoracja")
    if opona_x is not None:
        r = 2.0 * math.sin(t * 1.1)
        W.nitka(st, t, "opona na haku", [(opona_x, y), (opona_x, y + 22)], p + 0.002, width=3.4, color=(150, 156, 162))
        W.rz(st, t, "opona na haku", RZ.opona(240, "pusta"), opona_x, y + 16, h=opona_d, p=p + 0.003, anchor=(0.5, 0.0), rot=r, rodzaj="rzecz")


@KL.klocek
def KL_drazek(w=600, kolor=(150, 100, 62), seed=1015):
    return KL.sklej(w, 14, [(KL.R(0, 2, w, 12), kolor, dict(edge=1))], seed)


def kipi(st, t, x, y, p, n=5, kolor=(206, 120, 52), seed=3):
    """Sos kipi: krople wyskakują z garnka i wpadają z powrotem."""
    for i in range(n):
        f = (t * 1.5 + W.SW._rnd(seed + i * 5) + i / n) % 1.0
        a = W.SW._rnd(seed + i * 9) * 2 - 1
        st.put(KL.spr(f"kropla {kolor}", W.kropla(kolor)), x + a * (16 + 34 * f), y - 90 * f * (1 - f) * (0.7 + 0.5 * W.SW._rnd(i)), p, h=9 + 4 * (i % 3), anchor=(0.5, 0.5), shadow=(1, 1, 2, 0.3))


# ---------- odsłony ----------

def serwis(st, t):
    """Wieczór w pełni sezonu: ciemna stal, miedź, para."""
    W.wnetrze(st, (66, 64, 70), wzor="kafle", wzor_kolor=(52, 50, 56), gzyms=(-6, (90, 62, 44)), cokol=(570, (44, 42, 46)), podl=("szachownica", (96, 82, 72), (66, 56, 52)), seed=1021)
    W.deko(st, "okap", okap(620, 170, (92, 92, 98)), 880, 10, w=620, napisy=False)
    wieszak(st, t, 60, 560, 176, [(110, RZ.patelnia(120, 190, (150, 88, 50)), 150), (200, RZ.patelnia(120, 190), 170), (292, RZ.patelnia(120, 190, (164, 96, 54), seed=66), 132), (376, RZ.chochla(200, MIEDZ), 140), (440, RZ.patelnia(120, 190, (90, 90, 96), seed=67), 160), (524, RZ.chochla(180), 120)])
    W.lampa(st, t, 660, KL.lampa("stozek", MIEDZ), h=120, y=-10, seed=1023, alpha=0.32, w_swiatla=560)
    W.lampa(st, t, 1110, KL.lampa("stozek", MIEDZ), h=120, y=-10, seed=1024, alpha=0.3, w_swiatla=520)
    W.poswiata(st, 860, 500, 760, W.P_SC + 0.04, 0.24, (1.0, 0.66, 0.36))
    W.mebel(st, t, "piec", "mi_piec", piec(620, 150), 900, 150, rzad="przod")
    W.rampa(st)


def s_hak_gwiazdy(st, w, t, T):
    t3, ts = sl("hak_gwiazdy", "three"), sl("hak_gwiazdy", "restaurant")
    A.kadr(st, t, T, "PS", na=(486, 432), ruch_="dojazd", seed=1, wejscie=(-80, 0, 1.0), wstrzas=[(t3 + 0.06, 8), (ts + 0.3, 6)])
    serwis(st, t)
    W.rz(st, t, "opona taboret", RZ.opona_lezy(200, 104, siedzisko=(150, 60, 50)), 462, W.STOPY - 8, w=214, p=W.P_LALKI - 0.006)
    W.na_meblu(st, t, "garnek", RZ.garnek(170, 110), "piec", 0.1, 84)
    W.na_meblu(st, t, "rondel", RZ.rondel(230, 80), "piec", 0.42, 56)
    W.rz(st, t, "garnek duży", RZ.garnek(200, 150, (150, 156, 162), pokrywa=True, seed=62), 1061, 562, h=104, p=W.P_PRZOD + 0.002)
    for x, s in ((652, 1), (830, 4), (1060, 7)):
        W.SW.para(st, t, x, 470, p=W.P_PRZOD + 0.004, n=6, wys=190, szer=26, alpha=0.4, seed=s, h=40)
    kipi(st, t, 652, 476, W.P_PRZOD + 0.006)
    # Bras: ciągną go w lewo; od „restaurant” siedzi na oponie i miesza dalej
    k = A.gladko(A.okno(t, ts, ts + 0.35))
    cios = A.puls(t, t3 + 0.04, 0.08, 0.12, 0.6)
    lean = (-7 - 3 * math.sin(t * 2.4)) * (1 - 0.6 * k) - 5 * cios
    ugiecie = 0.05 * A.gladko(A.okno(t, t3, t3 + 0.18)) + 0.03 * cios
    x = 552 + (498 - 552) * k - 5 * math.sin(t * 2.4) * (1 - 0.6 * k)
    kw = W.siada("bras", t, ts, 604, H)
    szk = K.lalka(st, t, "Bras", "bras", x, h=H, przod=W.krag(t, 632 - 30 * k, 434 + 14 * k, 12 - 4 * k, 5, 6.0), tyl=lambda s: (s["bark_tyl"][0] - 58, s["bark_tyl"][1] + 40 + 5 * math.sin(t * 5)),
                  lean=lean, sink=ugiecie * (1 - k), mina=[(0.0, "strach"), (t3 + 0.9, "zlosc"), (ts + 0.3, "neutral")], kiwa=-4, **kw)
    W.w_dloni(st, t, "chochla", RZ.chochla(200), szk, (0.5, 0.1), 118, rot=-8 + 5 * math.sin(6 * t))
    # gwiazdy: dwie ciągną od początku, trzecia dolatuje i dopina się
    b = szk["bark_tyl"]
    for i, (gx, gy, d) in enumerate(((330, 470, 150), (205, 350, 150), (352, 262, 150))):
        sw = 16 * math.sin(t * 2.4 + 0.5 * i) + 10 * cios * math.sin(t * 40)
        gx, gy = gx - 10 - sw, gy + 7 * math.sin(t * 2.1 + i)
        if i == 2:
            kk = A.ruch(A.okno(t, 0.35, t3 + 0.05), 0.0, 0.05)
            gx, gy = -160 + (gx + 160) * kk, 120 + (gy - 120) * kk
        W.gwiazda(st, t, f"gwiazda {i + 1}", gx, gy, d, p=W.P_LALKI + 0.004, rot=-12 + 9 * math.sin(t * 2.4 + i), nitka_do=(gx - 20, -120), z=0.02 * i, seed=11 + i)
        if i < 2 or t >= t3 - 0.02:
            W.nitka(st, t, "nitki", [(gx + d * 0.3, gy), b], W.P_LALKI + 0.004, width=2.6, z=0.2)
    W.SW.iskry(st, t, t3, 372, 280, seed=5)
    W.krople(st, t, ts + 0.2, 560, 640, n=6, vx=100, vy=-160, kolor=(170, 150, 128), seed=9)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.08, 0.98, 0.88))


def s_kl_gotuje(st, w, t, T):
    tc, td = sl("kl_gotuje", "cooking"), sl("kl_gotuje", "door")
    A.kadr(st, t, T, "PS", na=(790, 436), ruch_="dojazd", seed=75, wejscie=(-110, 0, 1.2))
    serwis(st, t)
    W.rz(st, t, "opona przy piecu", RZ.opona_lezy(200, 104, siedzisko=(150, 60, 50)), 470, W.STOPY - 8, w=214, p=W.P_LALKI - 0.006)
    W.na_meblu(st, t, "garnek", RZ.garnek(190, 110), "piec", 0.3, 76)
    W.na_meblu(st, t, "garnek duży", RZ.garnek(200, 150, (150, 156, 162), pokrywa=True, seed=62), "piec", 0.84, 100)
    for x, s in ((776, 1), (1110, 7), (700, 12)):
        W.SW.para(st, t, x, 476, p=W.P_PRZOD + 0.004 if s != 12 else W.P_LALKI - 0.01, n=6, wys=210, szer=30, alpha=0.36, seed=s, h=44)
    kn = A.gladko(A.okno(t, tc, tc + 0.45)) * (1 - A.gladko(A.okno(t, tc + 0.95, tc + 1.3)))  # nakłada na talerz
    kp = A.ruch(A.okno(t, td - 0.45, td + 0.35), 0.05, 0.05)  # podaje do nas
    mx, my = W.krag(t, 776, 428, 18, 6, 6.5)
    px, py, pw = 905, 552, 120
    if kp > 0:
        px, py, pw = px + (812 - px) * kp, py + (560 - py) * kp, pw + 190 * kp
    lx, ly = mx + (892 - mx) * kn, my + (440 - my) * kn - 18 * math.sin(math.pi * kn)
    if kp > 0.02:
        przod, tyl = (px + pw * 0.27, py - 36 - 10 * (1 - kp)), (px - pw * 0.27, py - 36 - 10 * (1 - kp))
    else:
        przod, tyl = (lx, ly), W.krag(t, 748, 446, 14, 5, 6.5, 0.6) if kn < 0.05 else lambda s: (748, 450)
    szk = K.lalka(st, t, "Bras", "bras", 812, h=H + 14, przod=przod, tyl=tyl, lean=3 * math.sin(t * 3.2) * (1 - kp), mina=[(0.0, "neutral"), (tc + 0.4, "radosc")], kiwa=4 * (1 - kp))
    if kp <= 0.02:
        W.w_dloni(st, t, "chochla", RZ.chochla(200), szk, (0.5, 0.1), 118, rot=-6 + 30 * A.puls(t, tc + 0.4, 0.15, 0.2, 0.25))
        W.krople(st, t, tc + 0.5, 894, 500, n=6, vx=16, vy=40, g=500, kolor=(206, 138, 66), dl=0.4, seed=4, p=W.P_PRZOD + 0.01)
    danie = "zupa" if t > tc + 0.6 else "pusty"
    W.rz(st, t, "talerz", RZ.talerz(320, danie), px, py + pw * 0.09, w=pw, p=W.P_PRZOD + 0.008 + 0.012 * kp, anchor=(0.5, 0.8), z=0.1)
    W.SW.para(st, t, px, py - 20, p=W.P_PRZOD + 0.021, n=3, wys=80, szer=12, alpha=0.3 * (t > tc + 0.7), seed=21, h=22)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.08, 0.99, 0.9))


def styczen(st, t, strona=True, plamy=0.0):
    """Styczeń 2019: chłodny błękit, jedna lampa, garnki do góry dnem, kremowa lodówka z wyrwaną stroną."""
    okno_ = (140, 160, 330, 420)
    W.wnetrze(st, (70, 88, 106), wzor="kafle", wzor_kolor=(54, 70, 88), gzyms=(-6, (48, 60, 74)), cokol=(570, (40, 50, 62)),
              okna=[(okno_, (120, 132, 144), (2, 2), RZ.widok_lak(330, 320, "noc", seed=173))], podl=("kafle", (92, 104, 116), (72, 84, 96)), seed=1031)
    W.snieg(st, t, okno_, n=18, seed=7)
    wieszak(st, t, 392, 900, 214, [(430, RZ.patelnia(120, 190), 128), (600, RZ.patelnia(120, 190, (90, 90, 96), seed=67), 140), (800, RZ.patelnia(120, 190, (124, 84, 60), seed=66), 118), (866, RZ.chochla(180), 110)], opona_x=512, opona_d=118)
    W.lampa(st, t, 690, KL.lampa("klosz", (210, 160, 80)), h=110, y=-14, seed=1035, alpha=0.4, w_swiatla=620, swiatlo_=(1.0, 0.84, 0.52))
    W.deko(st, "lodówka", lodowka(), 1050, 262, h=420, p=K.RZEDY["przy_scianie"], napisy=False, rim=2)
    p = K.RZEDY["przy_scianie"] + 0.002
    W.deko(st, "lista zakupów", RZ.kartka(80, 100, (("SHOPPING", 0.14, 13, (60, 50, 44), 900),), pasy=5, kolor=(250, 236, 180)), 1104, 420, w=62, p=p, rot=4, napisy=False)
    W.deko(st, "strona Brasa", RZ.kartka(150, 200, (("BRAS", 0.18, 36, (50, 40, 34), 900),), pasy=6, rozdarta="lewa"), 1024, 408, w=88, p=p, rot=-4, napisy=False)
    for i, (x, y, k) in enumerate(((1024, 408, (196, 74, 46)), (1104, 420, (86, 130, 96)), (1090, 330, (222, 178, 74)))):
        W.deko(st, f"magnes {i}", magnes(26, k), x, y - 6, w=17, p=p + 0.001, napisy=False)
    W.mebel(st, t, "blat", "mi_blat_st", blat(640, 150, blat=(168, 176, 182), front=(84, 100, 116)), 650, 150, rzad="przod")
    W.rampa(st)


def s_hak_powrot(st, w, t, T):
    tb, t2, tw = sl("hak_powrot", "back"), sl("hak_powrot", "two"), sl("hak_powrot", "want")
    A.kadr(st, t, T, "PB", na=(648, 452), ruch_="dojazd", seed=5, wejscie=(0, -46, 0.9), wstrzas=[(tb, 15), (t2, 24)])
    styczen(st, t)
    # garnki do góry dnem podskakują przy uderzeniach
    for i, (fu, h, g) in enumerate(((0.06, 62, RZ.garnek(170, 110, (150, 120, 96), uszy=False)), (0.93, 70, RZ.garnek(180, 120, MIEDZ, uszy=False, seed=64)))):
        s = sum(a * max(0.0, math.sin(math.pi * W.clamp((t - t0) / 0.28))) for t0, a in ((tb, 14), (t2, 30)))
        x, y = K.uk(st, t).powierzchnia("blat", "blat", fu)
        W.rz(st, t, f"garnek dnem {i}", g, x, y - s - h, h=h, p=W.P_PRZOD + 0.002, anchor=(0.5, 1.0), rot=180 + (6 if i else -6) * s / 20)
    W.na_meblu(st, t, "garnek na ogniu", RZ.garnek(180, 110, (146, 152, 158), seed=65), "blat", 0.8, 74)
    W.SW.para(st, t, 842, 470, p=W.P_PRZOD + 0.004, n=5, wys=110, szer=14, alpha=0.4, seed=3, h=26)
    # dwie gwiazdy: wiszą chwilę na nitce, zrywają się i walą o blat
    for i, (x0, t0, d, ob) in enumerate(((470, tb, 132, -13), (606, t2, 150, 9))):
        yk = 558 - d * 0.4
        wisi = 330 if i == 0 else 300
        if t < t0 - 0.24:
            a = A.gladko(A.okno(t, -0.7 if i == 0 else t0 - 1.5, 0.75 if i == 0 else t0 - 0.6))
            y = -140 + (wisi + 140) * a if i else 200 + (wisi - 200) * A.gladko(A.okno(t, -0.3, 0.9))
            r = 9 * math.sin(t * 5 + i)
            W.gwiazda(st, t, f"gwiazda {i + 1}", x0 + 8 * math.sin(t * 4.2), y, d, p=W.P_PRZOD + 0.006, rot=r, nitka_do=(x0, -160), z=0.05 + i * 0.01)
        else:
            y = W.upadek(t, t0 - 0.24, wisi, yk, 0.24, 0.13, 0.26)
            r = ob * A.gladko(A.okno(t, t0, t0 + 0.3)) + 4 * math.sin(t * 36) * A.puls(t, t0, 0.02, 0.05, 0.4)
            W.gwiazda(st, t, f"gwiazda {i + 1}", x0, y, d, p=W.P_PRZOD + 0.006, rot=r, z=0.05 + i * 0.01)
            if t < t0 + 0.7:
                W.nitka(st, t, f"gwiazda {i + 1} nitka", [(x0 + 10 * math.sin(t * 20), 250 - 700 * (t - t0 + 0.24)), (x0, -200)], W.P_PRZOD + 0.006)
        W.krople(st, t, t0, x0, 548, n=9, vx=170, vy=-220, kolor=(214, 222, 228), seed=3 + i, dl=0.6)
    # Bras: podskakuje przy każdym uderzeniu, na końcu patrzy na pustą trzecią nitkę
    pod = 16 * A.puls(t, tb, 0.06, 0.03, 0.25) + 26 * A.puls(t, t2, 0.06, 0.03, 0.3)
    cof = 12 * A.gladko(A.okno(t, t2, t2 + 0.2))
    kr = W.krag(t, 836, 448, 10, 4, 5.0)
    szk = K.lalka(st, t, "Bras", "bras", 770 + cof, h=H, flip=-1, lift=pod, przod=(lambda s: (s["bark_przod"][0] - 66, s["bark_przod"][1] - 8)) if t2 + 0.05 < t < tw else 14, tyl=20 if t > tb else 8,
                  lean=4 * A.puls(t, tb, 0.06, 0.2, 0.4) + 7 * A.puls(t, t2, 0.06, 0.4, 0.6), mina=[(0.0, "neutral"), (tb - 0.1, "strach"), (tb + 0.9, "zdziwienie"), (t2 - 0.1, "strach"), (tw - 0.1, "zlosc")], kiwa=-3 + 6 * math.sin((t - tw) * 3) * (t > tw))
    k3 = A.gladko(A.okno(t, tw - 0.55, tw))
    if k3 > 0:
        nx, ny = 692 + 16 * math.sin((t - tw) * 7) * k3, -60 + 500 * k3
        W.nitka(st, t, "pusta nitka", [(700, -160), (698, ny * 0.6), (nx, ny), (nx + 9, ny + 13), (nx - 7, ny + 15), (nx, ny)], W.P_PRZOD + 0.01, width=3.2, z=0.3)
    st.spot = (650, 440, W.P_LALKI, 560, 0.42)
    W.swiatlo(st, w, t, dim=1.02, extra=(0.96, 0.99, 1.06))


def s_pow_dwie(st, w, t, T):
    tb, t2, tz = sl("pow_dwie", "back"), sl("pow_dwie", "two"), sl("pow_dwie", "surprised")
    A.kadr(st, t, T, "PS", na=(690, 440), ruch_="dojazd", seed=48, wejscie=(0, -40, 0.7), wstrzas=[(tb, 16), (t2, 12)])
    styczen(st, t)
    W.na_meblu(st, t, "kran", kran(), "blat", 0.075, 104)
    W.rz(st, t, "garnek dnem", RZ.garnek(180, 120, MIEDZ, uszy=False, seed=64), 905, 561 - 60 - 26 * A.puls(t, tb, 0.05, 0.02, 0.2), h=60, p=W.P_PRZOD + 0.002, anchor=(0.5, 1.0), rot=180)
    gx, gy = 700, 561
    W.rz(st, t, "garnek na ogniu", RZ.garnek(200, 120, (146, 152, 158), seed=65), gx, gy, h=96, p=W.P_PRZOD + 0.008, rot=5 * math.sin(t * 40) * A.puls(t, t2, 0.03, 0.05, 0.35), z=0.2)
    # gwiazdy: spadają razem, odbijają się od blatu i kolejno wpadają do garnka
    for i, (x0, tw_) in enumerate(((604, tb + 0.75), (830, t2))):
        d = 104
        yk = 560 - d * 0.42
        if t < tb:
            x, y = x0, -20 + (yk + 20) * W.clamp((t + 0.35) / (tb + 0.35)) ** 1.7
            r = 40 * t * (1 if i else -1)
        elif t < tw_:
            k = (t - tb) / (tw_ - tb)
            x, y = x0 + (gx + (18 if i else -18) - x0) * k, yk + (462 - yk) * k - (170 + 110 * i) * 4 * k * (1 - k)
            r = (380 if i else -300) * k
        else:
            x, y = gx + (18 if i else -18), 456 + 10 * i + 3 * math.sin(t * 7) * A.puls(t, tw_, 0.02, 0.2, 0.7)
            r = (380 if i else -300) + 0.0
        W.gwiazda(st, t, f"gwiazda {i + 1}", x, y, d, p=W.P_PRZOD + 0.006, rot=r, z=0.1 + 0.01 * i)
        if t < tb:
            W.nitka(st, t, f"gwiazda {i + 1} nitka", [(x, y - 40), (x0, -200)], W.P_PRZOD + 0.006, z=0.09)
    W.krople(st, t, tb + 0.75, gx, 470, n=8, vx=90, vy=-240, seed=2, kolor=(206, 120, 52), y_dol=556)
    # chlust na lodówkę: krople lecą łukiem i zostają jako plamy
    p_l = K.RZEDY["przy_scianie"] + 0.006
    for i in range(11):
        cx, cy = 985 + 130 * W.SW._rnd(i * 3 + 1), 330 + 210 * W.SW._rnd(i * 5 + 2)
        k = W.clamp((t - t2) / (0.32 + 0.02 * i))
        if k <= 0:
            continue
        s = 10 + 26 * W.SW._rnd(i * 13 + 40) ** 1.6
        x, y = gx + (cx - gx) * k, 470 + (cy - 470) * k - 150 * 4 * k * (1 - k) * (1 - 0.3 * W.SW._rnd(i))
        st.put(KL.spr("kropla (206, 120, 52)", W.kropla((206, 120, 52))), x, y + (6 * W.clamp((t - t2 - 0.5) / 2) if k >= 1 else 0), p_l if k >= 1 else W.P_PRZOD + 0.012, h=s * (1.25 if k >= 1 else 0.9), anchor=(0.5, 0.5), sx=1.1 if k >= 1 else 0.8, shadow=(1, 1, 1, 0.3))
    # Bras: podskok, zasłania się; na „surprised” odwraca się do kranu i zakręca go, choć nic nie leci
    f = A.zwrot(t, t2 + 0.9, 1.0, -1.0)
    xb = A.tor(t, (0.0, 500), (t2, 508), (t2 + 0.2, 480), (tz - 0.9, 482), (tz - 0.35, 498))
    kk = A.okno(t, tz - 0.35, tz)
    if f < 0:
        przod = A.siega((424, 499 + 4 * math.sin(t * 12) * (t > tz)), t, tz - 0.55, tz - 0.05, kat0=10)
    else:
        przod = A.tor(t, (0.0, 20), (tb, 110), (tb + 0.7, 50), (t2, 120), (t2 + 0.6, 40))
    K.lalka(st, t, "Bras", "bras", xb, h=H, flip=f, przod=przod, tyl=A.tor(t, (0.0, 12), (tb, 70), (tb + 0.7, 20), (t2, 90), (t2 + 0.7, 10)), lift=20 * A.puls(t, tb, 0.06, 0.03, 0.25) + 10 * A.puls(t, t2, 0.06, 0.03, 0.25),
            lean=-6 * A.puls(t, t2, 0.08, 0.3, 0.5), mina=[(0.0, "strach"), (tb + 0.6, "zdziwienie"), (t2, "strach"), (t2 + 0.7, "zdziwienie"), (tz, "neutral")], kiwa=8 * kk)
    W.zawieszka_czas(st, t, "JANUARY 2019", t0=0.05, trwanie=2.2, x=330, y=110)
    st.spot = (690, 440, W.P_LALKI, 640, 0.36)
    W.swiatlo(st, w, t, dim=1.02, extra=(0.96, 0.99, 1.06))


def s_f_ta_sama(st, w, t, T):
    """Noc: przewodnik wielkości drzwi wypycha się z chłodni, Bras zapiera się plecami."""
    tb, tc = sl("f_ta_sama", "book"), sl("f_ta_sama", "century")
    A.kadr(st, t, T, "PS", na=(640, 430), ruch_="dojazd", seed=17, wejscie=(-90, 0, 1.0), wstrzas=[(tb, 9), (tc, 10), (tc + 0.6, 7)])
    otw = (300, 178, 560, 604)
    W.wnetrze(st, (96, 118, 130), wzor="kafle", wzor_kolor=(78, 100, 112), gzyms=(-6, (70, 90, 102)), cokol=(570, (60, 76, 88)), drzwi_=[otw], opaska=(188, 204, 210), podl=("kafle", (110, 128, 138), (88, 106, 116)), seed=1041)
    st.put(KL.spr("wnętrze chłodni", chlodnia(), rim=0, crop=False, pad=0), 430, 610, W.P_KOR, w=430, anchor=(0.5, 1.0), shadow=None)
    W.rz(st, t, "drzwi chłodni", drzwi_chlodni(), 300, 606, h=430, p=W.P_SC + 0.012, anchor=(1.0, 1.0), rodzaj="dekoracja")
    # opona na haku przy drzwiach
    W.nitka(st, t, "opona na haku", [(806, 206), (806, 240)], W.P_SC + 0.02, width=4, color=(210, 214, 218))
    W.rz(st, t, "opona na haku", RZ.opona(240, "pusta"), 806, 226, h=136, p=W.P_SC + 0.022, anchor=(0.5, 0.0), rot=2.4 * math.sin(t * 1.4) + 6 * A.puls(t, tb, 0.05, 0.1, 0.8) * math.sin(t * 12))
    W.deko(st, "półka z garnkami", KL.regal(300, 260, (120, 134, 142), polki=2, ksiazki=None)[0], 1060, 250, w=280, napisy=False)
    for i, (x, y, g, h) in enumerate(((980, 368, RZ.garnek(170, 110), 72), (1080, 368, RZ.garnek(170, 130, (150, 156, 162), pokrywa=True), 86), (1150, 368, RZ.rondel(230, 80), 50), (1000, 486, RZ.garnek(200, 100, (150, 156, 162)), 70), (1120, 486, RZ.garnek(160, 120, pokrywa=True, seed=62), 82))):
        W.rz(st, t, f"garnek {i}", g, x, y, h=h, p=W.P_DEKO + 0.004, rodzaj="dekoracja")
    W.poswiata(st, 440, 400, 900, W.P_SC + 0.03, 0.42, (0.74, 0.9, 1.0))
    # książka napiera: kołysze się, na „century” przesuwa się o krok
    pch = A.tor(t, (0.0, 0), (0.7, 16), (tb, 14), (tb + 0.25, 40), (tc - 0.5, 48), (tc, 64), (tc + 1.2, 128))
    drg = 3 * math.sin(t * 9) + 4 * math.sin(t * 31) * A.puls(t, tb, 0.05, 0.3, 0.5)
    W.rz(st, t, "wielki przewodnik", RZ.ksiazka(300, 430, 46, rok="", tytul="GUIDE"), 470 + pch + drg, 700, h=430, p=W.P_LALKI - 0.008, rot=3 + 1.5 * math.sin(t * 4.5), napisy=True, oprocz=("Bras",))
    x = 716 + pch + drg
    kr = 9 * math.sin(t * 17) * (t > tc) + 3 * math.sin(t * 6)
    K.lalka(st, t, "Bras", "bras", x, h=H, flip=1, lean=-15 - 2 * math.sin(t * 5), przod=lambda s: (s["bark_przod"][0] - 30 + kr, s["bark_przod"][1] + 84), tyl=lambda s: (s["bark_tyl"][0] - 74, s["bark_tyl"][1] + 32),
            lokiec=("tyl", "dol"), hop=6 if t > tc else 0, mina=[(0.0, "zlosc"), (tc, "strach")], kiwa=-5 + 4 * math.sin(t * 6))
    # szron z kartek i para z chłodni
    for i in range(26):
        f = (t * 0.55 + W.SW._rnd(i * 7)) % 1.0
        st.put(W.Z0.prop("kulka"), 600 + pch - 60 + 150 * W.SW._rnd(i * 3) + 60 * f, 262 + 430 * f, W.P_LALKI + (0.006 if i % 2 else -0.004), h=5 + 5 * W.SW._rnd(i), anchor=(0.5, 0.5), tint=(0.94, 0.98, 1.0), alpha=(0.9 if t > tc or i % 3 == 0 else 0.4), shadow=None)
    W.SW.dym(st, t, 400, 640, p=W.P_LALKI - 0.02, skala=1.6, seed=5, ile=6)
    W.krople(st, t, tc + 0.1, x - 10, 690, n=8, vx=150, vy=-120, kolor=(226, 236, 240), seed=6)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.95, 1.0, 1.05))


@KL.klocek
def chlodnia(w=430, h=460, seed=1043):
    """Wnętrze chłodni: lodowe światło, półki ze szronem, skrzynki warzyw."""
    parts = [(KL.R(0, 0, w, h), (206, 228, 234), dict(kind="gladki", shade=0.1))]
    for y in (130, 260, 390):
        parts += [(KL.R(20, y, w - 20, y + 12), (150, 176, 186), dict(edge=1)), (KL.P([(20, y + 12), (w - 20, y + 12)] + [(w - 20 - i * 26, y + (30 if i % 2 else 16)) for i in range(int((w - 40) / 26))]), (240, 248, 250), dict(edge=1, kind="gladki"))]
        for i in range(4):
            x = 36 + i * 96
            parts += [(KL.R(x, y - 46, x + 78, y), (190, 150, 100), dict(edge=1))]
            for j in range(4):
                parts.append((KL.E(x + 14 + j * 17, y - 48, 11, 12), ((112, 150, 84), (206, 110, 60), (196, 70, 60), (228, 190, 90))[(i + j) % 4], dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def drzwi_chlodni(w=120, h=430, seed=1045):
    """Skrzydło chłodni otwarte na bok: grube, z uszczelką i dźwignią."""
    return KL.sklej(w, h, [(KL.P([(4, 26), (w - 4, 4), (w - 4, h - 4), (4, h - 30)]), (196, 208, 212), dict(edge=2, shade=0.14)), (KL.P([(16, 44), (w - 20, 26), (w - 20, h - 24), (16, h - 46)]), (222, 232, 234), dict(edge=1, kind="gladki")), (KL.R(24, h * 0.46, 38, h * 0.6), (110, 120, 126), dict(edge=1))], seed)


def s_list_ojciec(st, w, t, T):
    """Wiosna 1999, ranek: ojciec zdejmuje pęk gwiazd z haka i zakłada go synowi na szyję."""
    tf, tp = sl("list_ojciec", "father"), sl("list_ojciec", "pressure")
    A.kadr(st, t, T, "PS", na=(560, 432), do=(690, 440), ruch_="panorama", seed=34, wejscie=(-60, 0, 0.9), wstrzas=[(tp, 9)])
    okno_ = (780, 170, 990, 420)
    W.wnetrze(st, (226, 204, 160), wzor="panele", wzor_kolor=(208, 182, 136), gzyms=(-6, (140, 90, 58)), cokol=(566, (120, 78, 52)), boaz=(450, (156, 104, 68), "listwy"),
              okna=[(okno_, (140, 90, 58), (2, 2), RZ.widok_lak(360, 320, "lato"))], podl=("deski", (150, 104, 68)), opaska=(140, 90, 58), seed=1051)
    W.snop(st, 880, 200, 560, 420, p=W.P_SC + 0.05, kolor=(255, 232, 176), alpha=0.3, rot=18)
    W.deko(st, "kredens ojca", KL.regal(300, 420, (134, 86, 56), polki=3, ksiazki=None)[0], 210, 190, h=410, napisy=False)
    for i, (x, y) in enumerate(((130, 305), (210, 305), (290, 305), (150, 430), (250, 430))):
        W.rz(st, t, f"talerz na półce {i}", RZ.talerz_stoi(), x, y + 6, h=74, p=W.P_DEKO + 0.004, rodzaj="dekoracja")
    for i, x in enumerate((420, 1060, 1130)):
        W.rz(st, t, f"zioła {i}", ziola(seed=1013 + i), x, 12 + 8 * i, h=150, p=W.P_SC + 0.02, anchor=(0.5, 0.0), rot=2 * math.sin(t * 1.2 + i), rodzaj="dekoracja")
    # krzywy stół: pod krótszą nogą leży opona
    W.rz(st, t, "opona pod nogą", RZ.opona_lezy(200, 74), 900, 690, w=176, p=W.P_LALKI + 0.012)
    W.mebel(st, t, "krzywy stół", "mi_krzywy_stol", krzywy_stol(), 1050, 178, rzad="lalki", glebia=4.6)
    W.na_meblu(st, t, "rondel", RZ.rondel(230, 80), "krzywy stół", 0.66, 48)
    hak = (398, 372)
    W.rz(st, t, "hak", hak_scienny(), hak[0], hak[1] - 22, h=40, p=W.P_SC + 0.02, anchor=(0.5, 0.1), rodzaj="dekoracja")
    # ojciec: ręka na haku → obrót → zakłada synowi
    t_ob = 1.15
    f = A.zwrot(t, t_ob, -1.0, 1.0)
    xo = A.tor(t, (0.0, 474), (t_ob, 474), (tf - 0.35, 560))
    hs = 330
    zjazd = A.ruch(A.okno(t, tp, tp + 0.28), 0.0, 0.08)
    xs = 716
    szyja_s = (xs - 6, 708 - hs * 0.77 + zjazd * 62)
    if t < t_ob + 0.1:
        k = A.gladko(A.okno(t, 0.15, 0.75))
        cel = (hak[0] + 10 * k, hak[1] + 6 - 16 * math.sin(math.pi * k) + 26 * k)
    elif t < tf:
        k = A.gladko(A.okno(t, t_ob + 0.1, tf))
        cel = lambda s: (s["bark_przod"][0] + 44 + (szyja_s[0] - 26 - s["bark_przod"][0] - 44) * k, s["bark_przod"][1] - 20 - 50 * math.sin(math.pi * k) * 0.8 + 6 * k)  # noqa: E731
    elif t < tf + 0.35:
        cel = (szyja_s[0] - 26, szyja_s[1] - 6)
    else:
        k = A.gladko(A.okno(t, tf + 0.35, tf + 0.8))
        klep = 9 * math.sin((t - tp) * 16) * (tp + 0.35 < t < tp + 1.4)
        cel = lambda s: (s["bark_przod"][0] + 30 + 40 * (1 - k), s["bark_przod"][1] + 62 + klep)  # noqa: E731
    otrzep = (lambda s: (s["bark_przod"][0] + 22, s["bark_przod"][1] + 74 - 9 * math.sin((t - tp) * 16))) if t > tp + 0.35 else 8
    oj = K.lalka(st, t, "ojciec", "ojciec", xo, h=344, flip=f, przod=cel, tyl=otrzep, hop=5 if t_ob < t < tf - 0.35 else 0, lean=3 * A.puls(t, tf - 0.2, 0.2, 0.2, 0.3), mina=[(0.0, "neutral"), (tf + 0.3, "radosc")])
    syn = K.lalka(st, t, "Bras", "bras", xs, h=hs, flip=-1, sink=0.0, y=708 + 62 * zjazd, przod=12 + 40 * A.puls(t, tp, 0.1, 0.3, 0.4), tyl=10 + 30 * A.puls(t, tp, 0.1, 0.3, 0.4), kiwa=10 * A.gladko(A.okno(t, tf - 0.2, tf + 0.1)) - 4 * zjazd,
                  mina=[(0.0, "radosc"), (tf + 0.4, "zdziwienie"), (tp, "strach")])
    if t < tf:
        d = oj["przod"]["dlon"]
        W.pek(st, t, "pęk gwiazd", d[0], d[1], 78, kat=10 * math.sin(t * 3.4), z=0.12)
    else:  # medal na szyi syna: nitka w V i trzy gwiazdy na piersi
        a, b = syn["punkt"](128, 214), syn["punkt"](172, 214)
        c = syn["punkt"](152, 262)
        W.nitka(st, t, "pęk gwiazd", [a, c, b], W.P_LALKI, width=3, z=0.13, color=(196, 60, 48))
        W.pek(st, t, "pęk gwiazd", c[0], c[1], 78, kat=5 * math.sin(t * 3) * (1 - zjazd), z=0.14, dl=(18, 44, 26))
    W.krople(st, t, tp, xs, 684, n=10, vx=170, vy=-170, kolor=(176, 140, 100), seed=8)
    W.rampa(st)
    W.zawieszka_czas(st, t, "1999", t0=0.05, trwanie=2.0, x=640, y=70)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.05, 1.0, 0.92))


@KL.klocek
def hak_scienny(seed=1055):
    return KL.sklej(30, 44, [(KL.R(8, 0, 22, 16), (96, 74, 58), dict(edge=1)), (KL.L([(15, 12), (15, 30), (22, 36), (27, 30)], 5), (120, 118, 116), dict(edge=1))], seed)


@KL.klocek
def _krzywy_stol(w=380, h=170, seed=1057):
    d = (150, 100, 64)
    return KL.sklej(w, h, [(KL.P([(26, 20), (46, 20), (42, h - 58), (30, h - 58)]), KL.sh(d, 0.8), dict(edge=1)), (KL.P([(w - 46, 20), (w - 26, 20), (w - 18, h), (w - 32, h)]), KL.sh(d, 0.8), dict(edge=1)), (KL.R(14, 18, w - 14, 42), KL.sh(d, 0.86), dict(edge=1)), (KL.R(0, 0, w, 22), d, dict(edge=2)),
                           (KL.P([(110, 0), (250, 0), (244, 50), (180, 58), (118, 48)]), (232, 224, 204), dict(edge=1, kind="gladki"))], seed)


def krzywy_stol():
    return _krzywy_stol(), {"blat": (0, 380, 3)}


def s_list_post(st, w, t, T):
    """Wrzesień 2017, po serwisie: wyrywa stronę z przewodnika i przypina ją na lodówce."""
    ta, tl = sl("list_post", "asked"), sl("list_post", "leave")
    A.kadr(st, t, T, "PS", na=(510, 432), do=(760, 430), ruch_="panorama", od=ta, przez=1.6, seed=39, wejscie=(-80, 0, 1.0), wstrzas=[(ta, 9)])
    W.wnetrze(st, (150, 130, 96), wzor="kafle", wzor_kolor=(130, 110, 80), gzyms=(-6, (104, 84, 60)), cokol=(570, (88, 72, 54)), podl=("deski", (128, 98, 68)), seed=1061)
    wieszak(st, t, 60, 640, 178, [(110, RZ.patelnia(120, 190), 140), (200, RZ.patelnia(120, 190, (150, 88, 50), seed=66), 150), (430, RZ.patelnia(120, 190, (90, 90, 96), seed=67), 130), (520, RZ.chochla(200, MIEDZ), 130), (596, RZ.patelnia(120, 190, (164, 96, 54), seed=68), 142)], opona_x=316, opona_d=132)
    W.lampa(st, t, 700, KL.lampa("klosz", (214, 160, 84)), h=120, y=-20, seed=1063, alpha=0.36, w_swiatla=640)
    W.deko(st, "lodówka", lodowka(220, 440), 930, 232, h=462, p=K.RZEDY["przy_scianie"], napisy=False)
    p = K.RZEDY["przy_scianie"] + 0.003
    W.deko(st, "lista zakupów", RZ.kartka(120, 150, (("SHOPPING", 0.13, 18, (60, 50, 44), 900), ("BUTTER", 0.36, 15, (90, 80, 70), 700), ("CREAM", 0.54, 15, (90, 80, 70), 700), ("LEEKS", 0.72, 15, (90, 80, 70), 700)), kolor=(250, 236, 180)), 984, 402, w=86, p=p, rot=3)
    W.deko(st, "magnes listy", magnes(26, (86, 130, 96)), 984, 388, w=18, p=p + 0.002, napisy=False)
    for i, (x, y, k) in enumerate(((870, 300, (222, 178, 74)), (900, 318, (120, 150, 170)))):
        W.deko(st, f"magnes {i}", magnes(26, k), x, y, w=19, p=p, napisy=False)
    W.mebel(st, t, "blat", "mi_blat_lod", blat(420, 150, blat=(176, 150, 110), front=(120, 100, 74)), 330, 150, rzad="przod")
    W.na_meblu(st, t, "przewodnik otwarty", RZ.ksiazka_otwarta(420, 150), "blat", 0.62, 74)
    W.na_meblu(st, t, "kubek", KL.kubek(60, (200, 90, 60)), "blat", 0.12, 44)
    kniga = (400, 522)
    # szarpie: dłoń trzyma róg strony, strona się napina, na „asked” odrywa się
    szarp = abs(math.sin(t * 5.2)) ** 2 * 14
    f = A.zwrot(t, ta + 0.35, -1.0, 1.0)
    x = A.tor(t, (0.0, 500), (ta, 512), (ta + 0.14, 560), (ta + 0.6, 560), (tl - 0.5, 730))
    celP = (856, 418)
    if t < ta:
        reka = (438 + szarp * 0.8, 442 - szarp)
        tyl = (452, 512)
        szk = K.lalka(st, t, "Bras", "bras", x, h=H, flip=-1, przod=reka, tyl=tyl, lean=3 + szarp * 0.5, lokiec=("gora", "dol"), mina=[(0.0, "zlosc")])
        dx, dy = reka[0] - kniga[0], reka[1] - kniga[1]
        L = math.hypot(dx, dy)
        W.rz(st, t, "strona Brasa", RZ.kartka(150, 200, (("BRAS", 0.18, 36, (50, 40, 34), 900),), pasy=6), kniga[0], kniga[1], h=max(100, L + 16), w=None, p=W.P_PRZOD + 0.004, anchor=(0.5, 1.0), rot=math.degrees(math.atan2(dx, -dy)) , sx=0.8, z=0.1)
    else:
        kr = A.gladko(A.okno(t, tl - 0.55, tl))
        cel = (lambda s: (s["bark_przod"][0] + s["flip"] * 58, s["bark_przod"][1] - 6)) if t < tl - 0.55 else (lambda s: (s["bark_przod"][0] + 58 + (celP[0] - s["bark_przod"][0] - 58) * kr, s["bark_przod"][1] - 6 + (celP[1] - s["bark_przod"][1] + 6) * kr))
        if t > tl + 0.5:
            k2 = A.gladko(A.okno(t, tl + 0.5, tl + 0.9))
            cel = lambda s: (celP[0] + (s["bark_przod"][0] + 24 - celP[0]) * k2, celP[1] + (s["bark_przod"][1] + 86 - celP[1]) * k2)  # noqa: E731
        szk = K.lalka(st, t, "Bras", "bras", x - 10 * A.gladko(A.okno(t, tl + 0.6, tl + 1.1)), h=H, flip=f, przod=cel, tyl=12, lean=10 * A.puls(t, ta, 0.06, 0.08, 0.4), hop=6 if ta + 0.6 < t < tl - 0.5 else 0, mina=[(0.0, "zlosc"), (ta, "zdziwienie"), (tl - 0.6, "neutral"), (tl + 0.4, "radosc")])
        img = RZ.kartka(150, 200, (("BRAS", 0.18, 36, (50, 40, 34), 900),), pasy=6, rozdarta="lewa")
        if t < tl:
            hx, hy = szk["przod"]["dlon"]
            W.rz(st, t, "strona Brasa", img, hx, hy, h=128, p=W.P_LALKI + 0.004, anchor=(0.5, 0.06), rot=14 * math.sin((t - ta) * 6) * math.exp(-1.2 * (t - ta)), z=0.1)
        else:
            W.rz(st, t, "strona Brasa", img, celP[0], celP[1] - 8, h=128, p=p + 0.001, anchor=(0.5, 0.06), rot=-3 + 5 * math.sin((t - tl) * 14) * math.exp(-3 * (t - tl)))
            W.rz(st, t, "magnes strony", magnes(26), celP[0], celP[1], w=24, p=p + 0.003, anchor=(0.5, 0.5))
    W.krople(st, t, ta, 420, 480, n=9, vx=110, vy=-160, kolor=(246, 240, 224), g=500, seed=5)
    W.rampa(st)
    W.zawieszka_czas(st, t, "SEPTEMBER 2017", t0=sl("list_post", "2017") - 0.45, trwanie=2.4, x=760, y=76)
    st.spot = (700, 420, W.P_LALKI, 640, 0.34)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.05, 0.98, 0.88))


def s_wol_rok(st, w, t, T):
    """Lato 2018: otwarte okno, zieleń i biel; próbuje sosu, dosypuje ziół, nikt nie pilnuje drzwi."""
    ty, tw = sl("wol_rok", "year"), sl("wol_rok", "watching")
    A.kadr(st, t, T, "PS", na=(590, 436), do=(660, 436), ruch_="panorama", seed=45, wejscie=(-70, 0, 1.0))
    okno_, dr = (330, 150, 620, 430), (900, 190, 1070, 606)
    W.wnetrze(st, (226, 234, 208), wzor="kafle", wzor_kolor=(214, 224, 194), gzyms=(-6, (150, 178, 118)), cokol=(570, (132, 160, 102)), boaz=(470, (178, 200, 146), "listwy"), okna=[(okno_, (250, 248, 238), (2, 1), RZ.widok_lak(440, 340, "lato", seed=172))], drzwi_=[dr],
              opaska=(250, 248, 238), podl=("deski", (198, 170, 128)), seed=1071)
    W.drzwi(st, dr, KL.drzwi(170, 416, (150, 178, 118), "plyciny", seed=1075), RZ.widok_lak(260, 470, "lato", seed=174), otwarcie=0.93 + 0.03 * math.sin(t * 0.9))
    for s in (-1, 1):  # firanka oddycha na wietrze
        W.rz(st, t, f"firanka {s}", firanka(), 475 + s * 158, 140, h=300, p=W.P_SC + 0.02, anchor=(0.5, 0.0), sx=s * (0.8 + 0.12 * math.sin(t * 1.7 + s)), rot=s * (2 + 2.5 * math.sin(t * 1.4)), rodzaj="dekoracja")
    W.snop(st, 480, 180, 560, 460, p=W.P_SC + 0.05, kolor=(255, 246, 206), alpha=0.3, rot=-14)
    wieszak(st, t, 672, 868, 206, [(706, RZ.patelnia(120, 190), 120), (770, RZ.patelnia(120, 190, (150, 88, 50), seed=66), 130), (836, RZ.chochla(200, MIEDZ), 110)])
    # opona z miętą stoi przy blacie
    W.rz(st, t, "mięta", KL.roslina(170, (44, 42, 44), (104, 160, 92), "krzak", seed=1079), 250, 640, h=150, p=W.P_LALKI + 0.004)
    W.rz(st, t, "opona z miętą", RZ.opona_lezy(200, 92), 250, W.STOPY, w=170, p=W.P_LALKI + 0.008)
    W.mebel(st, t, "blat", "mi_blat_lato", blat(560, 150, blat=(246, 240, 224), front=(158, 184, 126)), 640, 150, rzad="przod")
    for i, fu in enumerate((0.08, 0.9)):
        W.na_meblu(st, t, f"zioła w doniczce {i}", KL.roslina(130, (200, 130, 86), (110, 152, 84), "krzak", seed=1081 + i), "blat", fu, 96)
    W.na_meblu(st, t, "garnek", RZ.garnek(190, 110), "blat", 0.44, 78)
    gx, gy = 606, 486
    W.SW.para(st, t, gx, 474, p=W.P_PRZOD + 0.004, n=5, wys=130, szer=16, alpha=0.35, seed=2, h=28)
    kd = A.gladko(A.okno(t, ty - 0.1, ty + 0.3)) * (1 - A.gladko(A.okno(t, ty + 0.75, ty + 1.1)))
    ks = A.okno(t, ty + 1.2, ty + 1.9)

    def przod(s):
        a = W.krag(t, 612, 432, 15, 5, 5.0)
        u = s["punkt"](196, 178)
        return a[0] + (u[0] + 14 - a[0]) * kd, a[1] + (u[1] + 34 - a[1]) * kd

    def tyl(s):
        a = A.dlon_z_kata(s, 14, "tyl")
        k = A.gladko(A.okno(t, ty + 0.9, ty + 1.2)) * (1 - A.gladko(A.okno(t, ty + 2.1, ty + 2.5)))
        return a[0] + (618 - a[0]) * k + 5 * math.sin(t * 22) * (0 < ks < 1), a[1] + (414 - a[1]) * k
    szk = K.lalka(st, t, "Bras", "bras", 690, h=H, flip=-1, przod=przod, tyl=tyl, lokiec=("dol", "dol"), kiwa=-6 * kd + 7 * A.gladko(A.okno(t, tw - 0.3, tw + 0.1)), mina=[(0.0, "neutral"), (ty + 0.35, "zdziwienie"), (ty + 0.9, "radosc")],
                  oczy="zamkniete" if ty + 0.3 < t < ty + 0.75 else None, lean=2 * math.sin(t * 2.2))
    W.w_dloni(st, t, "łyżka", RZ.sztuciec("lyzka", 130, (176, 128, 80)), szk, (0.5, 0.85), 92, rot=(180 + 10 * math.sin(5 * t)) * (1 - kd) + 60 * kd, napis=False)
    W.krople(st, t, ty + 1.25, 616, 422, n=9, vx=26, vy=20, g=420, kolor=(110, 152, 84), d=(5, 9), dl=0.6, seed=12, y_dol=486)
    for i in range(2):  # motyle za oknem
        mx = 360 + ((t * 40 + i * 130) % 250)
        W.rz(st, t, f"motyl {i}", W.RZ.ptak(90, int(t * 8 + i) % 2, (236, 168, 84)), mx, 250 + 50 * i + 14 * math.sin(t * 3 + i), w=22, p=W.P_WIDOK + 0.03, anchor=(0.5, 0.5), rodzaj="dekoracja")
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.02, 1.02, 0.96))


@KL.klocek
def firanka(w=120, h=300, seed=1083):
    im = KL.sklej(w, h, [(KL.P([(0, 0), (w, 0), (w * 0.72, h * 0.5), (w * 0.86, h - 6), (w * 0.6, h - 1), (w * 0.4, h - 8), (w * 0.2, h - 1), (0, h - 6)]), (252, 250, 240), dict(edge=2, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: [d.line([(w * k, 6), (w * k * 0.86, h - 14)], fill=(214, 214, 200, 150), width=3) for k in (0.2, 0.4, 0.6, 0.8)])


def s_pow_presja(st, w, t, T):
    """Styczeń 2019, noc: sam szybkowar na palniku; zawór drży coraz mocniej, bez gagu."""
    tc, tp = sl("pow_presja", "choice"), sl("pow_presja", "pressure")
    A.kadr(st, t, T, "PB", na=(620, 380), ruch_="dojazd", seed=52, drift=0.6, wejscie=(0, 44, 1.1))
    W.wnetrze(st, (38, 40, 46), wzor="kafle", wzor_kolor=(30, 32, 38), cokol=(570, (22, 23, 26)), podl=("kafle", (34, 35, 40), (26, 27, 31)), seed=1091)
    wieszak(st, t, 120, 1160, 190, [(190, RZ.patelnia(120, 190, (70, 72, 78)), 150), (420, RZ.patelnia(120, 190, (84, 70, 60), seed=66), 140), (900, RZ.patelnia(120, 190, (76, 78, 84), seed=67), 150), (1010, RZ.chochla(200), 130), (1090, RZ.patelnia(120, 190, (70, 72, 78), seed=68), 130)], opona_x=300, opona_d=150)
    W.mebel(st, t, "piec", "mi_piec_noc", piec(1000, 150, kolor=(44, 45, 50), okucie=(96, 80, 68)), 640, 150, rzad="przod")
    s1 = A.gladko(A.okno(t, tc - 0.2, tc + 1.2))
    s2 = A.gladko(A.okno(t, tp - 0.1, tp + 0.8))
    drz = 1.2 * s1 + 3.2 * s2
    dy = drz * abs(math.sin(t * 47)) + 5 * s2
    x, y = 640, 561
    p = W.P_PRZOD + 0.004
    W.poswiata(st, x, y - 4, 460, p - 0.001, 0.5 + 0.06 * math.sin(t * 11), (1.0, 0.36, 0.16))
    W.rz(st, t, "palnik", palnik(), x, y + 6, w=250, p=p)
    W.rz(st, t, "szybkowar", szybkowar(), x + 0.4 * drz * math.sin(t * 61), y - 6, w=330, p=p + 0.001)
    W.rz(st, t, "pokrywa szybkowaru", pokrywa_szybkowaru(), x + 0.5 * drz * math.sin(t * 58), y - 6 - 196 - dy * 0.8, w=330, p=p + 0.002, anchor=(0.5, 1.0), rot=0.25 * drz * math.sin(t * 43))
    W.rz(st, t, "zawór", zawor(), x + 0.8 * drz * math.sin(t * 66), y - 6 - 252 - dy * 1.5, w=62, p=p + 0.003, anchor=(0.5, 1.0), rot=1.6 * drz * math.sin(t * 52))
    W.rz(st, t, "zatrzask", zatrzask(), x, y - 6 - 150, w=352, p=p + 0.004, anchor=(0.5, 1.0))
    # para: jedna nitka od pierwszej klatki, potem dwie i gęściej
    zy = y - 320 - dy
    for j in range(3):
        sila = (1.0, s1, s2)[j]
        if sila <= 0:
            continue
        W.SW.para(st, t, x + (0, -24, 24)[j], zy, p=p + 0.005, n=14, wys=200 + 60 * s2, szer=8 + 20 * s2, okres=1.7 - 0.5 * s2, alpha=0.5 * sila, seed=3 + j * 5, h=24 + 14 * s1, tint=(0.86, 0.9, 0.94))
    W.rampa(st)
    st.spot = (640, 420, W.P_PRZOD, 430, 0.62)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.0, 0.98, 0.98))
    st.focus = W.P_PRZOD + 0.004


@KL.klocek
def palnik(seed=1093):
    w, h = 250, 40
    parts = [(KL.R(10, 22, w - 10, 38), (52, 52, 58), dict(edge=1))]
    for i in range(12):
        x = 34 + i * (w - 68) / 11
        parts.append((KL.P([(x - 8, 24), (x, 3 + 5 * (i % 2)), (x + 8, 24)]), (226, 96, 48) if i % 2 else (246, 160, 76), dict(cien=0.0)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def szybkowar(seed=1095):
    w, h = 330, 210
    k = (150, 156, 162)
    im = KL.sklej(w, h, [(KL.R(0, 58, 42, 84), (40, 40, 44), dict(edge=2)), (KL.R(w - 42, 58, w, 84), (40, 40, 44), dict(edge=2)), (KL.M(KL.R(34, 8, w - 34, h - 26), KL.R(48, h - 60, w - 48, h - 4)), k, dict(edge=2, shade=0.22, kind="gladki")), (KL.R(34, h - 48, w - 34, h - 40), KL.sh(k, 0.7), dict(cien=0.1))], seed)
    return KL.warstwa(im, lambda d: (d.rectangle([64, 26, 80, h - 58], fill=(236, 240, 244, 150)), d.rectangle([w - 74, 26, w - 66, h - 58], fill=(236, 130, 80, 110))))


@KL.klocek
def pokrywa_szybkowaru(seed=1097):
    w, h = 330, 66
    k = (166, 172, 178)
    return KL.sklej(w, h, [(KL.P([(30, h - 14), (46, 34), (110, 14), (w - 110, 14), (w - 46, 34), (w - 30, h - 14)]), k, dict(edge=2, shade=0.18, kind="gladki")), (KL.R(24, h - 18, w - 24, h - 2), KL.sh(k, 0.72), dict(edge=2))], seed)


@KL.klocek
def zawor(seed=1099):
    return KL.sklej(62, 76, [(KL.R(24, 40, 38, 76), (120, 126, 132), dict(edge=1)), (KL.R(8, 22, 54, 48), (179, 58, 34), dict(edge=2)), (KL.R(20, 4, 42, 24), (60, 60, 66), dict(edge=1))], seed)


@KL.klocek
def zatrzask(seed=1101):
    w, h = 352, 120
    k = (92, 98, 104)
    return KL.sklej(w, h, [(KL.P([(2, 40), (22, 32), (52, 6), (62, 16), (34, 48), (26, h - 4), (6, h - 4)]), k, dict(edge=2)), (KL.P([(w - 2, 40), (w - 22, 32), (w - 52, 6), (w - 62, 16), (w - 34, 48), (w - 26, h - 4), (w - 6, h - 4)]), k, dict(edge=2))], seed)
