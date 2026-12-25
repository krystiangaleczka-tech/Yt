"""Wozownia w 1900 roku: auto, które nie wyjeżdża, pająk między szprychami i kura na masce."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl


@KL.klocek
def kura(stan=0, seed=1901):
    """Kura (patrzy w lewo): 0 — siedzi, 1 — łeb niżej."""
    w, h = 130, 110
    d = 10 if stan else 0
    return KL.sklej(w, h, [(KL.P([(84, 58), (126, 22), (122, 52), (128, 66), (104, 84)]), (150, 88, 54), dict(edge=2)), (KL.M(KL.E(68, 72, 42, 31), KL.P([(30, 68), (22 + d, 30 + d), (44 + d, 24 + d), (62, 52)])), (196, 122, 74), dict(edge=2, shade=0.14)),
                           (KL.E(33 + d, 26 + d, 15, 14), (196, 122, 74), dict(edge=2)), (KL.P([(20 + d, 25 + d), (6 + d, 31 + d), (20 + d, 34 + d)]), (232, 176, 72), dict(edge=1)), (KL.M(KL.E(28 + d, 11 + d, 5, 6), KL.E(36 + d, 9 + d, 5, 6), KL.E(43 + d, 13 + d, 5, 5)), (190, 50, 44), dict(edge=1)),
                           (KL.E(24 + d, 40 + d, 4, 7), (190, 50, 44), dict(edge=1)), (KL.E(31 + d, 23 + d, 2.6, 2.6), (34, 26, 24), dict(cien=0.0)), (KL.P([(54, 62), (98, 58), (92, 84), (66, 88)]), (164, 98, 60), dict(edge=1))], seed)


@KL.klocek
def pajak(seed=1903):
    w, h = 64, 56
    parts = []
    for s in (-1, 1):
        for i, (a, b) in enumerate(((18, 6), (26, 18), (26, 34), (18, 50))):
            parts.append((KL.L([(32, 28), (32 + s * a * 0.6, b * 0.7 + 4), (32 + s * a, b)], 3), (44, 36, 36), dict(cien=0.2)))
    return KL.sklej(w, h, parts + [(KL.E(32, 32, 11, 13), (62, 50, 50), dict(edge=1)), (KL.E(32, 17, 7, 7), (62, 50, 50), dict(edge=1)), (KL.E(29, 15, 2, 2), (246, 240, 226), dict(cien=0.0)), (KL.E(35, 15, 2, 2), (246, 240, 226), dict(cien=0.0))], seed)


@KL.klocek
def koronka(seed=1905):
    """Koronkowy obrus: zwisa z auta, dolny brzeg w ząbki z dziurkami."""
    w, h = 520, 170
    zab = [KL.E(20 + i * 40, h - 30, 22, 24) for i in range(13)]
    im = KL.sklej(w, h, [(KL.M(KL.R(0, 2, w, h - 30), *zab), (244, 238, 222), dict(edge=2, kind="gladki"))], seed)

    def rys(d):
        for i in range(13):
            x = 20 + i * 40
            for dx, dy, r in ((0, -32, 6), (-10, -48, 3.5), (10, -48, 3.5), (0, -62, 3.5)):
                d.ellipse([x + dx - r, h + dy - r, x + dx + r, h + dy + r], fill=(150, 128, 104, 255))
        for x in range(10, w, 26):
            d.ellipse([x - 3, 80, x + 3, 86], fill=(196, 180, 154, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def siodlo(seed=1907):
    w, h = 200, 150
    return KL.sklej(w, h, [(KL.P([(14, 40), (40, 24), (100, 44), (156, 14), (188, 30), (176, 66), (120, 74), (50, 70)]), (128, 78, 48), dict(edge=2, shade=0.18)), (KL.P([(66, 66), (126, 66), (118, 120), (78, 120)]), (108, 64, 42), dict(edge=2)), (KL.L([(98, 116), (98, 134)], 6), (70, 48, 36), dict(cien=0.2)), (KL.L([(84, 146), (88, 132), (108, 132), (112, 146), (84, 146)], 4), (170, 168, 160), dict(edge=1))], seed)


def s_f_garaz(st, w, t, T):
    tl, tr = sl("f_garaz", "leaves"), sl("f_garaz", "replacing")
    A.kadr(st, t, T, "Z", na=(640, 418), ruch_="dojazd", seed=11, wejscie=(24, 0, 0.8), drift=0.6)
    W.wnetrze(st, (88, 70, 54), wzor="panele", wzor_kolor=(74, 58, 45), cokol=(560, (62, 48, 38)), podl=("deski", (118, 92, 66)), seed=1911)
    W.deko(st, "siodło", siodlo(), 336, 196, h=110, napisy=False)
    W.deko(st, "belka", KL.sklej(420, 26, [(KL.R(0, 0, 420, 26), (92, 68, 48), dict(edge=2))], 1913), 336, 296, w=300, napisy=False)
    # auto: przednie koło w środku kadru, maska nad nim
    H, xk, yk = 470, 606, 500
    dk = 0.46 * H
    xa = xk - (RZ.KOLA_1900[1][0] - 0.5) * 420 * H / 190
    gora = yk - RZ.KOLA_1900[1][1] * H
    W.rz(st, t, "auto", RZ.auto1900(1050, 475, (126, 56, 42)), xa, gora, h=H, p=W.P_LALKI - 0.02, anchor=(0.5, 0.0))
    for i, (u, v) in enumerate(RZ.KOLA_1900):
        W.opona(st, t, f"auto koło {i + 1}", xa + (u - 0.5) * 420 * H / 190, yk, dk, p=W.P_LALKI - 0.0194, rot=4)
    ym = gora + 0.352 * H
    W.rz(st, t, "koronkowy obrus", koronka(), xk - 226, ym + 40, w=330, p=W.P_LALKI - 0.017, anchor=(0.5, 0.0), rot=0.5 * math.sin(t * 1.1), rodzaj="dekoracja")
    # pajęczyna między szprychami: gotowa siatka, ostatnia nitka dociągana od pierwszej klatki
    drg = 7.5 * math.sin((t - tr) * 62) * math.exp(-2.6 * (t - tr)) if t > tr else 0.0
    nap = A.okno(t, tr - 0.5, tr)
    R = dk * 0.355
    p = W.P_LALKI - 0.017
    kat = [math.radians(-90 + 36 * i) for i in range(10)]
    pt = lambda i, r: (xk + r * math.cos(kat[i % 10]) + (drg * (r / R) * (1 if i % 2 else -0.6)), yk + r * math.sin(kat[i % 10]) + drg * (r / R) * 0.7)  # noqa: E731
    ugi = 1 - 0.10 * (1 - nap)
    for i in range(10):
        W.nitka(st, t, "pajęczyna", [(xk, yk), pt(i, R)], p, width=1.5, color=(246, 242, 230), alpha=0.95)
    for j, r in enumerate((0.3, 0.5, 0.7)):
        for i in range(10):
            a, b = pt(i, R * r), pt(i + 1, R * r)
            m = ((a[0] + b[0]) / 2 * ugi + xk * (1 - ugi), (a[1] + b[1]) / 2 * ugi + yk * (1 - ugi))
            W.nitka(st, t, "pajęczyna", [a, m, b], p, width=1.4, color=(246, 242, 230), alpha=0.95)
    k = A.gladko(A.okno(t, -0.6, 2.6))
    n = 10 * k
    kon = pt(0, R * 0.9)
    for i in range(10):
        u = W.clamp(n - i)
        if u <= 0:
            break
        a, b = pt(i, R * 0.9), pt(i + 1, R * 0.9)
        kon = (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
        W.nitka(st, t, "pajęczyna", [a, kon], p, width=1.7, color=(255, 250, 236), alpha=1.0)
    W.rz(st, t, "pająk", pajak(), kon[0], kon[1] - 2, w=58, p=p + 0.001, anchor=(0.5, 0.5), rot=36 * n + 90 + 6 * math.sin(t * 20) * (k < 1) + 2 * drg)
    # kura mości się na masce, potem spogląda na sieć
    mosc = A.okno(t, tl - 0.1, tl + 1.0)
    pod = 9 * abs(math.sin((t - tl) * 11)) * (0 < mosc < 1)
    W.rz(st, t, "kura", kura(1 if t > tr + 0.1 or 0.25 < mosc < 0.75 else 0), xk + 74 + 7 * math.sin((t - tl) * 11) * (0 < mosc < 1), ym + 40 - pod, h=100, p=W.P_LALKI - 0.0195, rot=5 * math.sin((t - tl) * 11) * (0 < mosc < 1) + 1.5 * math.sin(t * 2.4))
    W.krople(st, t, tl + 0.2, xk + 90, ym - 30, n=6, vx=70, vy=-120, g=160, kolor=(214, 146, 96), p=W.P_LALKI - 0.012, d=(6, 11), dl=1.6, seed=3, nazwa="pióra")
    # snopy słońca przez szpary i kurz
    for i, (x, a, r) in enumerate(((520, 0.30, 18), (700, 0.22, 20), (830, 0.26, 16))):
        W.snop(st, x, 120, 560, w=120, p=W.P_LALKI + 0.004, kolor=(255, 226, 160), alpha=a, rot=r)
    W.platki(st, t, n=46, p=W.P_LALKI + 0.006, seed=7, v=(6, 16), kolor=(1.0, 0.9, 0.66), wiatr=8.0, alpha=0.55)
    W.rampa(st)
    st.spot = (640, 430, W.P_LALKI, 330, 0.4)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.05, 0.99, 0.88))
