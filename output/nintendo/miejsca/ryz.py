"""Miejsce: biała fabryka ryżu, lata 60. (PLAN_MIEJSC: ryz).

Znak rozpoznawczy: wielki garnek INSTANT RICE, który podskakuje na palniku. Paleta: biel kafli, para, czerwone kontrolki.
Ujęcia: plan_ryz (PP: Yamauchi kosztuje, komisja odsuwa miski, pokrywka strzela pod sufit); zapowiedź zap_1 to jego wycinek.
"""
import math
import random

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "ryz"
KAFLE, FUGA, STAL, CZERWIEN = (246, 249, 247), (196, 208, 210), (176, 186, 192), (206, 54, 46)
X_KUCHNIA, H_KUCHNIA = 356, 138  # palnik; blat na y = STOPY - H_KUCHNIA
X_GARNEK, H_GARNEK = 356, 150
Y_PALNIK = W.STOPY - H_KUCHNIA - 14  # dno garnka na ruszcie
X_STOL, H_STOL = 960, 150
LAD = (X_STOL + 26, 396)  # tu spada pokrywka: czubek melonika
MISKI = (0.17, 0.5, 0.83)  # położenia misek na blacie (ułamek szerokości)
KOMISJA = ("komisja_fedora", "komisja_melonik", "komisja_slomkowy")


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, KAFLE, wzor="kafle", wzor_kolor=FUGA, gzyms=(-10, (200, 60, 52)), cokol=(560, (96, 132, 138)), x0=W.SC_X0, y0=W.SC_Y0,
                     otwory=[("okno", (870, 120, 1130, 330))], opaska=(206, 212, 210), seed=5701)


@KL.klocek
def rury(w=560, h=330, seed=5703):
    """Rury i zegary nad palnikiem: okap z blachy, rura z zaworem, dwa manometry, trzy czerwone kontrolki."""
    b = STAL
    parts = [(KL.R(236, 0, 300, 120), KL.sh(b, 0.9), dict(edge=1, shade=0.15)), (KL.P([(190, 118), (346, 118), (430, 196), (106, 196)]), b, dict(edge=2, shade=0.2)), (KL.R(100, 192, 436, 212), KL.sh(b, 0.8), dict(edge=1))]
    parts += [(KL.R(0, 60, 240, 80), KL.sh(b, 0.96), dict(edge=1)), (KL.R(40, 76, 60, 330), KL.sh(b, 0.96), dict(edge=1)), (KL.R(30, 180, 70, 200), KL.sh(b, 0.7), dict(edge=1)), (KL.E(50, 190, 22, 8), CZERWIEN, dict(edge=1)),
              (KL.R(300, 40, w, 58), KL.sh(b, 0.96), dict(edge=1))]
    for x in (478, 530):
        parts += [(KL.R(x - 4, 56, x + 4, 92), KL.sh(b, 0.8)), (KL.E(x, 114, 24, 24), KL.sh(b, 0.62), dict(edge=1)), (KL.E(x, 114, 18, 18), (248, 246, 236), dict(kind="gladki"))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _kuchnia_img(seed=5705):
    w, h = 330, H_KUCHNIA
    parts = [(KL.R(6, 14, w - 6, h), (238, 240, 236), dict(edge=2, shade=0.14)), (KL.R(0, 0, w, 20), STAL, dict(edge=2)), (KL.R(26, 58, 214, h - 14), (222, 226, 222), dict(edge=1)),
             (KL.R(44, 72, 196, h - 30), (54, 58, 66), dict(edge=1)), (KL.R(40, 60, 200, 68), KL.sh(STAL, 0.7), dict(edge=1)), (KL.R(20, h - 8, w - 20, h), (90, 96, 102))]
    for i in range(3):
        parts.append((KL.E(246 + 26 * i, 46, 9, 9), KL.sh(STAL, 0.6), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _stol_img(w=600, h=H_STOL, seed=5727):
    """Stół komisji z obrusem do ziemi: fałdy i czerwona lamówka."""
    parts = [(KL.P([(0, 6), (w, 6), (w - 6, h), (6, h)]), (246, 244, 236), dict(edge=2, shade=0.12)), (KL.R(0, h - 26, w, h - 16), (206, 70, 60), dict(cien=0.15)), (KL.R(0, 0, w, 16), (252, 250, 244), dict(edge=2))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(1, 15):
            x = i * w / 15
            d.polygon([(x - 2, 20), (x + 3, 20), (x + 9, h - 4), (x - 5, h - 4)], fill=(170, 172, 170, 90))
    return KL.warstwa(im, rys)


def stol_komisji():
    return _stol_img(), {"blat": (0, 600, 2)}


def kuchnia():
    return _kuchnia_img(), {"blat": (0, 330, 1)}


@KL.klocek
def garnek(seed=5707):
    """Wielki garnek (arkusz 260 × 190): stal z czerwoną banderolą INSTANT RICE i dwoma uchami."""
    w, h = 260, 190
    b = (196, 204, 208)
    im = KL.sklej(w, h, [(KL.R(0, 44, 34, 62), KL.sh(b, 0.6), dict(edge=1)), (KL.R(w - 34, 44, w, 62), KL.sh(b, 0.6), dict(edge=1)), (KL.P([(22, 8), (w - 22, 8), (w - 30, h - 4), (30, h - 4)]), b, dict(edge=2, shade=0.25)),
                         (KL.R(14, 0, w - 14, 16), KL.sh(b, 1.12), dict(edge=2)), (KL.P([(25, 66), (w - 25, 66), (w - 28, 142), (28, 142)]), CZERWIEN, dict(edge=2, shade=0.12))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 88), "INSTANT", 36, (252, 246, 230), waga=900)
        KL.napis(d, (w / 2, 122), "RICE", 38, (252, 246, 230), waga=900)
        d.polygon([(40, 20), (54, 20), (56, 62), (44, 62)], fill=(255, 255, 255, 90))
    return KL.warstwa(im, rys)


@KL.klocek
def pokrywka(seed=5709):
    """Pokrywka garnka (arkusz 250 × 66) z czarną gałką."""
    b = (206, 214, 218)
    return KL.sklej(250, 66, [(KL.E(125, 12, 15, 11), (42, 42, 48), dict(edge=1)), (KL.P([(8, 52), (40, 28), (100, 18), (150, 18), (210, 28), (242, 52)]), b, dict(edge=2, shade=0.2)), (KL.R(2, 48, 248, 63), KL.sh(b, 0.86), dict(edge=2))], seed)


@KL.klocek
def miska(seed=5711):
    """Miska z ryżem (arkusz 96 × 70): niebieski pasek, kopczyk ryżu."""
    im = KL.sklej(96, 70, [(KL.E(48, 26, 36, 22), (252, 250, 242), dict(edge=2, kind="gnieciony")), (KL.P([(4, 26), (92, 26), (74, 62), (22, 62)]), (240, 238, 228), dict(edge=2, shade=0.15)), (KL.P([(8, 36), (88, 36), (84, 44), (12, 44)]), (64, 96, 150)),
                           (KL.R(28, 60, 68, 69), (226, 222, 210), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: _ziarna(d, (18, 6, 78, 24), 26, seed))


def _ziarna(d, pr, n, seed, kol=(214, 206, 184, 230)):
    r = random.Random(seed)
    for _ in range(n):
        x, y, a = r.uniform(pr[0], pr[2]), r.uniform(pr[1], pr[3]), r.uniform(-1.2, 1.2)
        d.line([(x, y), (x + 5 * math.cos(a), y + 5 * math.sin(a))], fill=kol, width=2)


@KL.klocek
def lyzka(seed=5713):
    """Chochla (arkusz 170 × 40, chwyt w (150, 14), czerpak z ryżem w (24, 24))."""
    im = KL.sklej(170, 40, [(KL.L([(36, 20), (164, 12)], 8), KL.sh(STAL, 0.8), dict(edge=1)), (KL.E(24, 16, 17, 11), (252, 250, 242), dict(edge=1, kind="gnieciony")), (KL.P([(4, 18), (44, 18), (36, 34), (14, 34)]), STAL, dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: _ziarna(d, (12, 8, 34, 16), 8, seed))


@KL.klocek
def gruda(w=60, h=44, seed=5715):
    """Gruda kleistego ryżu z widocznymi ziarnami."""
    r = random.Random(seed)
    parts = [(KL.M(*[KL.E(w * (0.24 + 0.52 * r.random()), h * (0.36 + 0.34 * r.random()), w * r.uniform(0.16, 0.24), h * r.uniform(0.2, 0.3)) for _ in range(8)]), (252, 250, 242), dict(edge=2, kind="gnieciony"))]
    im = KL.sklej(w, h, parts, seed)
    maska = im.getchannel("A")

    def rys(d):
        rr = random.Random(seed + 1)
        for _ in range(int(w * h / 90)):
            x, y = rr.uniform(4, w - 8), rr.uniform(4, h - 6)
            if maska.getpixel((int(x), int(y))) > 200 and maska.getpixel((min(w - 1, int(x + 5)), int(y))) > 200:
                a = rr.uniform(-1.2, 1.2)
                d.line([(x, y), (x + 5 * math.cos(a), y + 5 * math.sin(a))], fill=(206, 196, 172, 230), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def zaspa(w=560, h=120, seed=5717):
    """Zaspa ryżu na stole (arkusz w × h): pagórki, w które wpada komisja."""
    r = random.Random(seed)
    pts = [(6, h)]
    n = 22
    for i in range(n + 1):
        u = i / n
        pts.append((6 + (w - 12) * u, h - (h - 16) * (math.sin(math.pi * u) ** 0.5) * r.uniform(0.78, 1.0)))
    pts.append((w - 6, h))
    im = KL.sklej(w, h, [(KL.P(pts), (250, 248, 238), dict(edge=3, kind="gnieciony", shade=0.12))], seed)
    maska = im.getchannel("A")

    def rys(d):
        for _ in range(520):
            x, y = r.uniform(8, w - 14), r.uniform(4, h - 6)
            if maska.getpixel((int(x), int(y))) > 200:
                a = r.uniform(-1.3, 1.3)
                d.line([(x, y), (x + 6 * math.cos(a), y + 6 * math.sin(a))], fill=(208, 198, 174, 220), width=2)
    return KL.warstwa(im, rys)


def scena(st, w, t, ogien=1.0, kontrolki=1.0):
    """Kafelkowa kuchnia: okap i rury nad palnikiem, okno na dachy, kratka na podłodze, palnik i stół komisji."""
    W.okno(st, (870, 120, 1130, 330), KL.okno(260, 210, (206, 212, 210), szpr=(3, 2)), KL.widok(360, 300, "miasto", "dzien", seed=5719))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "szachownica", (212, 218, 216), (150, 172, 176), seed=5721))
    W.deko(st, "rury i okap", rury(), 326, 60, w=560, napisy=False)
    W.deko(st, "tablica kontrolek", KL.sklej(170, 62, [(KL.R(0, 0, 170, 62), KL.sh(STAL, 0.86), dict(edge=2, shade=0.1)), (KL.R(8, 8, 162, 54), (222, 226, 222), dict(edge=1))], 5729), 690, 206, h=62, napisy=False)
    for i in range(3):
        a = kontrolki * (0.45 + 0.55 * (math.sin(t * 9 + i * 2.1) > 0))
        st.put(W.J.glow(), 648 + 42 * i, 237, W.P_DEKO + 0.004, w=52, anchor=(0.5, 0.5), mode="add", alpha=0.7 * a, shadow=None, tint=(1.0, 0.25, 0.2))
        st.put(KL.spr("kontrolka", KL.sklej(24, 24, [(KL.E(12, 12, 10, 10), (226, 60, 48), dict(edge=1))], 5723)), 648 + 42 * i, 237, W.P_DEKO + 0.003, h=20, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.4))
    W.mebel(st, t, "palnik", "palnik_ryz", kuchnia(), X_KUCHNIA, H_KUCHNIA)
    # płomienie pod garnkiem
    if ogien > 0:
        for i in range(7):
            x = X_GARNEK - 72 + 24 * i
            hh = (20 + 7 * math.sin(t * 17 + i * 1.9) + 4 * math.sin(t * 29 + i)) * ogien
            st.put(KL.spr("płomyk", KL.sklej(26, 40, [(KL.P([(13, 0), (24, 24), (18, 39), (8, 39), (2, 24)]), (70, 130, 226), dict(edge=1, cien=0)), (KL.P([(13, 14), (19, 28), (13, 38), (7, 28)]), (250, 214, 110), dict(cien=0))], 5725)),
                   x, W.STOPY - H_KUCHNIA + 4, W.P_PRZOD + 0.001, h=max(6, hh), anchor=(0.5, 1.0), shadow=None)
        st.put(W.J.glow(), X_GARNEK, W.STOPY - H_KUCHNIA - 8, W.P_PRZOD + 0.0012, w=300, sy=0.3, anchor=(0.5, 0.5), mode="add", alpha=0.4 * ogien, shadow=None, tint=(0.55, 0.75, 1.0))
    W.rampa(st)


def s_plan_ryz(st, w, t, T):
    """PP, szarpnięcia: garnek INSTANT RICE podskakuje na palniku od pierwszej klatki, Yamauchi nabiera z niego chochlą; na
    „instant rice” kosztuje przed komisją w kapeluszach; na „nobody” przełyka z trudem, a komisja odsuwa miski; na „seconds”
    pokrywka wylatuje pod sufit, a ryż oblepia komisję po czubki kapeluszy."""
    t_i, t_n, t_s = sl("plan_ryz", "instant"), sl("plan_ryz", "nobody"), sl("plan_ryz", "seconds")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (596, 372)), (t_i, (668, 372)), (t_s + 0.1, (668, 372)), (t_s + 0.8, (730, 372))), ruch_="dojazd", seed=570,
           wstrzas=[(t_s + 0.01, 13), (t_s + 0.73, 7)], wejscie=(0, -34, 0.7))
    W.najazd(st, t, t_s - 0.52, (X_GARNEK + 40, 470), W.P_PRZOD, m=1.86, dl=0.26, t1=t_s - 0.03, dl1=0.3)
    scena(st, w, t, ogien=1.0 + 0.9 * A.okno(t, t_s - 0.8, t_s))
    u = K.uk(st, t)
    wybuch = t >= t_s
    # garnek: podskakuje coraz mocniej, przy wybuchu przysiada
    nap = A.okno(t, t_n, t_s)
    tempo = 7.5
    hop = (5 + 13 * nap * nap) * abs(math.sin(math.pi * tempo * t * 0.5)) if not wybuch else 9 * math.exp(-7 * (t - t_s)) * abs(math.sin(14 * (t - t_s)))
    prz = (1.6 + 3.4 * nap) * math.sin(tempo * t * 1.57 + 0.6) if not wybuch else 0.0
    zgn = 1.0 - 0.13 * math.exp(-9 * (t - t_s)) if wybuch else 1.0 + 0.02 * math.sin(t * 31) * (0.3 + nap)
    pg = W.P_PRZOD + 0.006
    W.rzecz(st, t, "garnek INSTANT RICE", garnek(), X_GARNEK, Y_PALNIK + 14 - hop, H_GARNEK, pg, rot=prz, sy=zgn)
    u.napis("garnek INSTANT RICE", (0.16, 0.36, 0.84, 0.74), "INSTANT RICE", oprocz=("chochla", "yamauchi"))
    rant = Y_PALNIK + 14 - hop - H_GARNEK
    # pokrywka: brzęczy na garnku, uchyla się przy nabieraniu, potem strzela pod sufit i spada na melonik
    if not wybuch:
        uch = A.tor(t, (0.0, 1.0), (0.5, 1.0), (0.85, 0.0))
        dy = 7 * abs(math.sin(t * 23)) * (0.3 + nap)
        W.rzecz(st, t, "pokrywka", pokrywka(), X_GARNEK - 40 * uch, rant + 9 - dy - 4 * uch, 48, pg + 0.001, rot=prz + 2.5 * math.sin(t * 27) * (0.4 + nap) - 11 * uch, anchor=(0.5 - 0.42 * uch, 1.0))
    else:
        dt = t - t_s  # w górę, odbicie od sufitu, spada na melonik i zostaje na nim krzywo
        if dt < 0.72:
            if dt < 0.34:
                q = 1 - (1 - dt / 0.34) ** 1.5
                xp, yp = X_GARNEK + 70 * q, rant - 24 + (34 - rant + 24) * q
            else:
                q = (dt - 0.34) / 0.38
                xp, yp = X_GARNEK + 70 + (LAD[0] - X_GARNEK - 70) * q, 34 + (LAD[1] - 34) * q * q - 40 * math.sin(math.pi * q)
            W.rzecz(st, t, "pokrywka", pokrywka(), xp, yp, 48, W.P_PRZOD + 0.02, rot=1090 * dt * (1 if dt < 0.72 else 0), anchor=(0.5, 0.5))
    # para z garnka: coraz gęstsza; po wybuchu grzyb pary
    W.para(st, t, X_GARNEK + 66, rant + 4, pg - 0.002, n=6, wys=150 + 90 * nap, szer=16 + 16 * nap, okres=1.5 - 0.6 * nap, h=36 + 20 * nap, seed=571)
    if nap > 0.3 and not wybuch:
        W.para(st, t, X_GARNEK - 84, rant + 8, pg - 0.002, n=4, wys=110, szer=20, okres=0.7, h=40, alpha=0.8 * nap, seed=574)
    if wybuch:
        gr = A.puls(t, t_s, 0.05, 0.45, 0.9)
        W.para(st, t, X_GARNEK, rant + 6, pg - 0.003, n=9, wys=240, szer=70, okres=0.9, h=84, alpha=0.9 * gr, seed=572) if gr > 0.02 else None
    # Yamauchi: nabiera (twarzą do garnka), obraca się do komisji, kosztuje, przełyka, chowa głowę w ramiona
    t_o = 0.78
    obr = A.gladko(A.okno(t, t_o, t_o + 0.24))
    fl = -1.0 + 2.0 * obr
    X_Y = A.tor(t, (0.0, 560), (t_o, 560), (t_i, 604), (t_s, 604), (t_s + 0.25, 582))
    usta = lambda szk: (lambda q: (q[0] + 84 * szk["flip"], q[1] + 22))(szk["punkt"](186, 160))  # noqa: E731
    nab = (X_GARNEK + 116, rant - 2)
    if t < t_o + 0.04:
        r_ = t * 5.2
        cel = (nab[0] + 12 * math.cos(r_), nab[1] + 9 * math.sin(r_) - 10 * A.okno(t, 0.45, 0.8))
        przod = cel
    elif t < t_s:
        przod = lambda szk: (lambda a, b, q: (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q))((szk["bark_przod"][0] + 66 * szk["flip"], szk["bark_przod"][1] - 6), usta(szk), A.gladko(A.okno(t, t_i - 0.12, t_i + 0.2)) * (1 - A.gladko(A.okno(t, t_i + 0.72, t_i + 1.0))))  # noqa: E731
    else:
        przod = A.tor(t, (t_s, 50), (t_s + 0.14, 128), (t_s + 0.9, 112), (T - 0.15, 34))
    przel = A.puls(t, t_n - 0.05, 0.12, 0.25, 0.2)
    y0 = K.lalka(st, t, "yamauchi", "yamauchi_mlody", X_Y, h=316, flip=fl, wejscie=False,
                 lean=A.tor(t, (0.0, -7), (0.7, -5), (t_i, 1), (t_n, -2), (t_n + 0.3, 5), (t_s, 0), (t_s + 0.12, 10), (t_s + 0.7, 5)),
                 sink=0.0, lift=-10 * przel - 16 * A.gladko(A.okno(t, t_s, t_s + 0.14)), przod=przod, tyl=A.tor(t, (0, 14), (t_s, 14), (t_s + 0.14, 120), (t_s + 0.9, 108)),
                 mina=[(0.0, "neutral"), (t_i + 0.25, "radosc"), (t_n - 0.1, "strach"), (t_s, "zdziwienie")], kiwa=A.tor(t, (t_i, 0), (t_i + 0.2, -8), (t_i + 0.8, 0), (t_n, 0), (t_n + 0.18, 13), (t_n + 0.4, -4), (t_s, 0)))
    if t < t_s:
        hx, hy = y0["przod"]["dlon"]
        # kierunek czerpaka od dłoni (0 — w prawo, 90 — w dół): w garnku w dół, potem górą do ust
        kat = A.tor(t, (0.0, 118), (0.4, 132), (t_o - 0.1, 200), (t_i - 0.14, 292), (t_i + 0.2, 197), (t_i + 0.72, 197), (t_i + 1.05, 312), (t_s, 306))
        W.rzecz(st, t, "chochla", lyzka(), hx, hy, 30, y0["p"] + 0.002, anchor=(0.88, 0.34), rot=kat - 180, z=0.09)
        u.dotyka("chochla", (hx, hy, y0["p"]), "chochla: w dłoni", 3.0)
    # komisja za stołem
    W.mebel(st, t, "stół komisji", "stol_komisji", stol_komisji(), X_STOL, H_STOL)
    glowy = {}
    ys = W.STOPY - H_STOL
    for i, key in enumerate(KOMISJA):
        x = X_STOL - 300 + 600 * MISKI[i] + 34
        ods = A.gladko(A.okno(t, t_n - 0.02 + 0.13 * i, t_n + 0.34 + 0.13 * i))  # odsuwa miskę
        xm = x - 62 - 46 * ods
        trz = wybuch and t > t_s + 0.32 + 0.07 * i
        cel = (xm + 26, ys - 22)
        rece = (lambda c: A.siega(c, t, -1, -0.9))(cel) if t < t_s else A.tor(t, (t_s, 70), (t_s + 0.16, 128), (t_s + 0.5, 120), (t_s + 0.8, 24))
        dys = 1.6 * math.sin(t * 3.1 + i * 2)
        glowy[i] = K.lalka(st, t, f"komisja {i + 1}", key, x, h=300 + 8 * (i == 1), y=W.y_siedzi(key, 300 + 8 * (i == 1), ys + 46), siedzi=True, rzad="za_meblem", flip=-1.0, wejscie=False,
                lean=A.tor(t, (t_n, -2), (t_n + 0.35 + 0.13 * i, 4), (t_s, 3), (t_s + 0.2, 11), (t_s + 0.8, 0)) + 0.4 * dys, przod=rece, tyl=20 if t < t_s else A.tor(t, (t_s, 20), (t_s + 0.16, 110), (t_s + 0.8, 18)),
                mina=[(0.0, "neutral"), (t_n + 0.05 * i, "zlosc"), (t_s, "zdziwienie"), (t_s + 0.9, "zlosc")], kiwa=dys + 9 * A.puls(t, t_n + 0.1 * i, 0.12, 0.1, 0.2),
                oczy="zamkniete" if trz and t < t_s + 0.8 else None, twarz_zakryta=wybuch and t < t_s + 0.78)
        if not (wybuch and t > t_s + 0.55):
            W.rzecz(st, t, f"miska {i + 1}", miska(), xm, ys + 2, 50, W.P_PRZOD + 0.004 + 0.0002 * i)
    # ryż: grudy lecą łukiem z garnka na komisję, zostają na kapeluszach, zaspa rośnie na stole
    if wybuch:
        dt = t - t_s
        r = random.Random(573)
        u_ = K.uk(st, t)
        for j in range(64):
            i = j % 3
            na_kap = j < 15 and j != 7  # na meloniku ląduje pokrywka, nie druga gruda przy oku
            if na_kap:  # denko i rondo kapelusza, oba barki: przyklejone, więc jadą razem z głową i korpusem
                u0, v0 = ((128, 58), (176, 58), (106, 88), (110, 240), (198, 240))[j // 3]
                cx, cy = (glowy[i]["punkt_g"] if j < 9 else glowy[i]["punkt"])(u0, v0)
            else:
                cx, cy = X_STOL + r.uniform(-280, 280), ys - r.uniform(0, 22)
            t0, lot = 0.03 + 0.34 * r.random(), r.uniform(0.3, 0.44)
            q = A.okno(dt, t0, t0 + lot)
            if q <= 0 or (q >= 1 and not na_kap):
                continue
            wys, ob = r.uniform(150, 330), r.uniform(-300, 300)
            x = X_GARNEK + (cx - X_GARNEK) * q
            y = rant + (cy - rant) * q - 4 * wys * q * (1 - q)
            pl = 1.0 + 0.35 * math.exp(-10 * max(0.0, dt - t0 - lot)) * (q >= 1)
            plan = W.P_PRZOD + 0.012 if not na_kap else u_.p("za_meblem") + 0.002
            st.put(KL.spr(f"gruda {j % 4}", gruda(60 + 8 * (j % 4), 44, seed=5715 + j % 4)), x, y, plan, h=30 + 9 * (j % 3), anchor=(0.5, 0.5), rot=ob * (1 - q) + (j * 37 % 40 - 20), sx=pl, sy=1 / pl, shadow=(2, 3, 4, 0.35), z=0.05)
        z = A.ruch(A.okno(dt, 0.34, 0.74), 0.0, 0.1)
        if z > 0.01:
            st.put(KL.spr("zaspa ryżu", zaspa()), X_STOL, ys + 6, W.P_PRZOD + 0.010, h=50 * z, anchor=(0.5, 1.0), sx=2.2, shadow=(2, -3, 5, 0.3))
        if dt >= 0.72:  # pokrywka siedzi na meloniku
            gx, gy = glowy[1]["punkt_g"](152, 24)
            W.rzecz(st, t, "pokrywka", pokrywka(), gx, gy, 48, W.P_PRZOD + 0.02, rot=glowy[1]["glowa"].rot - 5 + 12 * math.exp(-6 * (dt - 0.72)) * math.cos(26 * (dt - 0.72)), anchor=(0.5, 1.0))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.05, 1.06, 1.05))
