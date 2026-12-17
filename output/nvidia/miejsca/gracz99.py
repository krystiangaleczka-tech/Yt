"""Miejsce: pokój gracza, 1999, noc (PLAN_MIEJSC: gracz99).

Paleta: fiolet ścian, pomarańcz plakatów i lampki, błękit ekranu CRT. Na ścianie dwa plakaty gier, z lewej okno nocą;
na biurku otwarta obudowa PC (bok zdjęty: zielona płyta główna, procesor, gniazdo karty) i monitor CRT z grą 3D.
Gracz (ten sam co w sklepie, nv1_polki i riva_premiera) wkłada kartę GEFORCE 256 — widać tylko jego rękę.
Ujęcia: geforce_gpu (Akt II).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "gracz99"
FIOLET, POMARANCZ, BLEKIT = (88, 60, 120), (236, 140, 50), (90, 170, 230)
OKNO = (90, 150, 330, 400)
BIURKO_X, BIURKO_H = 660, 148  # blat na y 560
OBUDOWA = (470, 340, 690, 560)  # otwarta obudowa PC na biurku (kadr)
CPU = (535, 400)  # środek procesora
CPU_A = 50
SLOT = (590, 500)  # środek gniazda karty (górna krawędź listwy)
KARTA_W, KARTA_H = 180, 56
FU_MONITOR = 0.8  # monitor CRT z prawej strony biurka
TROJKATY = 4
REKAW = (184, 80, 62)
SKORA = (238, 206, 172)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, FIOLET, wzor="pasy", wzor_kolor=KL.sh(FIOLET, 0.9), cokol=(566, (60, 40, 80)),
                     otwory=[("okno", OKNO)], opaska=(200, 190, 210), x0=W.SC_X0, y0=W.SC_Y0, seed=299)


@KL.klocek
def obudowa(seed=1001):
    """Otwarta obudowa PC z boku (arkusz 220 × 220): beżowa rama, zielona płyta, radiator, listwy pamięci, gniazdo."""
    x0, y0, x1, y1 = OBUDOWA
    w, h = x1 - x0, y1 - y0
    u = lambda x: x - x0  # noqa: E731
    v = lambda y: y - y0  # noqa: E731
    parts = [(KL.R(0, 0, w, h), (214, 206, 186), dict(edge=3, shade=0.15)), (KL.R(10, 10, w - 10, h - 10), (40, 42, 44), dict(kind="gladki")),
             (KL.R(18, 18, w - 18, h - 18), (34, 110, 60), dict(kind="gladki", contrast=0.4)),
             (KL.R(u(CPU[0]) - 34, v(CPU[1]) - 34, u(CPU[0]) + 34, v(CPU[1]) + 34), (60, 66, 62), dict(edge=1)),
             (KL.R(u(SLOT[0]) - 80, v(SLOT[1]), u(SLOT[0]) + 80, v(SLOT[1]) + 10), (20, 20, 22), dict(edge=1)),
             (KL.R(150, 40, 158, 120), (30, 30, 34)), (KL.R(166, 40, 174, 120), (30, 30, 34)),
             (KL.R(w - 60, h - 46, w - 22, h - 22), (200, 170, 60), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for k in range(8):  # ścieżki na płycie
            y = 30 + k * 22
            d.line([(24, y), (w - 24, y + (k % 3) * 4)], fill=(120, 200, 140, 70), width=1)
    return KL.warstwa(im, rys)


@KL.klocek
def cpu(mina="pot", seed=1003):
    """Procesor z papierowymi oczami (arkusz 50 × 50): pot — zmęczony, ulga — uśmiech."""
    a = CPU_A
    im = KL.sklej(a, a, [(KL.R(0, 0, a, a), (170, 172, 178), dict(edge=2, shade=0.2)), (KL.R(8, 8, a - 8, a - 8), (120, 124, 132), dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (a / 2, a - 13), "CPU", 11, (240, 240, 240), waga=900)
        for ex in (17, 33):
            if mina == "pot":
                d.line([(ex - 5, 17), (ex + 5, 19 if ex < 25 else 15)], fill=(20, 20, 24, 255), width=2)  # zmęczone, zmrużone
            else:
                d.arc([ex - 5, 13, ex + 5, 21], 200, 340, fill=(20, 20, 24, 255), width=2)  # uśmiechnięte
        if mina != "pot":
            d.arc([16, 18, 34, 30], 20, 160, fill=(20, 20, 24, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def trojkat(kolor, seed=1005):
    """Papierowy trójkąt wielokąta 3D (arkusz 44 × 26)."""
    return KL.sklej(44, 26, [(KL.P([(0, 26), (44, 26), (22, 0)]), kolor, dict(edge=2, shade=0.2))], seed)


KOLORY_TR = ((236, 140, 50), (90, 170, 230), (210, 80, 90), (240, 210, 80))


@KL.klocek
def karta_geforce(seed=1007):
    """Karta GEFORCE 256 od frontu (arkusz 180 × 56): zielone PCB, chip z radiatorem, napis, złote styki u dołu."""
    w, h = KARTA_W, KARTA_H
    parts = [(KL.R(0, 0, w, h - 8), (30, 120, 60), dict(edge=2)), (KL.R(20, h - 8, w - 30, h), (220, 180, 70), dict(edge=1)),
             (KL.R(60, 8, 120, 40), (40, 44, 48), dict(edge=2, shade=0.2))]
    for x in range(64, 118, 7):
        parts.append((KL.R(x, 10, x + 3, 38), (90, 96, 104)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (32, 16), "GEFORCE", 10, (220, 255, 220), waga=900)
        KL.napis(d, (32, 30), "256", 13, (220, 255, 220), waga=900)
        KL.napis(d, (150, 24), "GPU", 18, (200, 255, 120), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def reka_gracza(seed=1009):
    """Ręka gracza wchodząca z prawej (arkusz 260 × 54): rękaw koszuli, dłoń trzymająca kartę za krawędź."""
    w, h = 260, 54
    parts = [(KL.R(56, 6, w, h - 6), REKAW, dict(edge=2, shade=0.2)), (KL.E(28, h / 2, 26, 18), SKORA, dict(edge=2))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def ekran_gry(klatka, gladko_=False, seed=1011):
    """Ekran CRT z grą 3D (arkusz 150 × 104): statek z trójkątów nad siatką; przed kartą tnie się (LAG)."""
    w, h = 150, 104
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (14, 26, 50), dict(kind="gladki"))], seed)

    def rys(d):
        for k in range(5):
            y = 70 + k * 7
            d.line([(0, y), (w, y)], fill=(80, 150, 220, 140), width=1)
        for k in range(-4, 5):
            d.line([(w / 2 + k * 8, 70), (w / 2 + k * 40, h)], fill=(80, 150, 220, 120), width=1)
        a = klatka * (0.35 if gladko_ else 1.6)
        cx, cy = w / 2 + (14 * math.sin(a) if gladko_ else 12 * ((klatka % 3) - 1)), 40
        pts = [(cx + 26 * math.cos(a), cy + 6 * math.sin(a)), (cx - 26 * math.cos(a), cy - 6 * math.sin(a)), (cx, cy - 22)]
        d.polygon(pts, fill=(236, 140, 50, 255) if gladko_ else (170, 120, 80, 255))
        d.polygon([pts[0], pts[1], (cx, cy + 12)], fill=(210, 80, 90, 255) if gladko_ else (150, 80, 80, 255))
        if not gladko_:
            KL.napis(d, (w - 22, 12), "LAG", 11, (240, 80, 70), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, ekran_k, gladko_):
    W.okno(st, OKNO, KL.okno(OKNO[2] - OKNO[0], OKNO[3] - OKNO[1], (200, 190, 210), szpr=(2, 2), seed=1013),
           KL.widok(380, 400, "miasto", "noc", seed=1015))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (70, 60, 90), (60, 50, 80), seed=1017))
    # plakaty na wolnej ścianie między obudową a monitorem i między oknem a obudową: napisy całe w zbliżeniu (Z i D)
    # i nie za stosem trójkątów nad procesorem; ciemne góry pod napisem DUNGEON (kremowy napis na żółtym ginął)
    W.deko(st, "plakat 1", KL.plakat(170, 230, (30, 30, 60), "SPACE\nRAIDERS", motyw="gwiazda", akcent=POMARANCZ, seed=1019), 785, 268, h=152, rot=-2)
    W.deko(st, "plakat 2", KL.plakat(150, 200, (150, 60, 30), "DUNGEON\n3D", motyw="gora", akcent=(74, 32, 26), seed=1021), 392, 288, h=122, rot=3)
    W.lampa(st, t, 980, KL.lampa("stozek", POMARANCZ), h=120, y=60, seed=1025, swiatlo_=(1.0, 0.7, 0.4), alpha=0.22, w_swiatla=420)
    W.mebel(st, t, "biurko", "g99_biurko", KL.biurko(1000, 230, (120, 90, 70), styl="metal", blat=(150, 116, 90), seed=1027), BIURKO_X, BIURKO_H, rzad="przod")
    x0, y0, x1, y1 = OBUDOWA
    p_pc = W.U.RZEDY_WNETRZA["przod"] + 0.006
    st.put(KL.spr("obudowa PC", obudowa()), (x0 + x1) / 2, y1, p_pc, w=x1 - x0, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.45))
    geo = W.na_meblu(st, t, "monitor CRT", KL.monitor(200, 180, seed=1029), "biurko", FU_MONITOR, 140)
    ex, ey = geo(100, 68)  # środek ekranu CRT (KL.ekran_monitora: 0.1–0.9 × 0.08–0.68 arkusza)
    st.put(KL.spr(f"ekran gry {ekran_k}{gladko_}", ekran_gry(ekran_k, gladko_)), ex, ey, W.U.RZEDY_WNETRZA["przod"] + 0.02, h=106 * geo.k,
           anchor=(0.5, 0.5), shadow=None)
    st.put(W.J.glow(), ex, ey, W.U.RZEDY_WNETRZA["przod"] + 0.021, w=320, anchor=(0.5, 0.5), mode="add", alpha=0.16, shadow=None, tint=(0.5, 0.75, 1.0))
    W.rampa(st)
    return p_pc


def s_geforce_gpu(st, w, t, T):
    """Z → D: otwarty PC gracza; CPU ugina się pod stosem trójkątów (pot); na „GeForce” ręka gracza wpina kartę
    GEFORCE 256 · GPU; na „first GPU” karta świeci; na „taking” trójkąty przeskakują na kartę; na „math” CPU
    prostuje się z ulgą, gra na monitorze rusza płynnie."""
    t_gf, t_first, t_take, t_math = sl("geforce_gpu", "GeForce"), sl("geforce_gpu", "first"), sl("geforce_gpu", "taking"), sl("geforce_gpu", "math")
    A.kadr(st, t, T, "Z", na=(660, 430), do=(665, 430), typ_do="D", ruch_="przejazd", od=0.0, przez=t_gf + 1.0, seed=92,
           wejscie=(110, 0, 0.9))  # ruch od 1. klatki: „Gee Pee You” w nowym lektorze później (16.12.2026)
    gladko_ = t >= t_math
    klatka = int(t * (24 if gladko_ else 5))
    p_pc = scena(st, w, t, klatka, gladko_)
    # karta: ręka wnosi ją z prawej, wpina w gniazdo i odchodzi
    t_in0, t_in1, t_out = t_gf - 0.3, t_gf + 0.7, t_gf + 1.3
    k_in = A.ruch(A.okno(t, t_in0, t_in1), 0.0, 0.03)
    kx = SLOT[0] + 520 * (1 - min(1.0, k_in))
    ky = SLOT[1] - KARTA_H / 2 + 8 - 60 * (1 - A.gladko(A.okno(t, t_in1 - 0.35, t_in1)))
    p_k = p_pc + 0.003
    if t >= t_in0:
        st.put(KL.spr("karta GEFORCE 256", karta_geforce()), kx, ky, p_k, w=KARTA_W, anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.4))
        swieci = A.gladko(A.okno(t, t_first, t_first + 0.3))
        if swieci > 0:
            st.put(W.J.glow(), kx, ky, p_k + 0.001, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.3 * swieci * (0.85 + 0.15 * math.sin(t * 6)),
                   shadow=None, tint=(0.45, 1.0, 0.5))
        k_out = A.gladko(A.okno(t, t_in1 + 0.05, t_out))
        if k_out < 1.0:
            hx, hy = kx + KARTA_W / 2 - 6 + 420 * k_out, ky
            st.put(KL.spr("ręka gracza", reka_gracza()), hx, hy, p_k + 0.002, h=40, anchor=(28 / 260, 0.5), shadow=(3, 4, 5, 0.4))
    # CPU: ugina się pod trójkątami, po przeniesieniu prostuje się
    t_tr = [t_take + 0.22 * i for i in range(TROJKATY)]
    zostalo = sum(1 for tt in t_tr if t < tt)
    ugiecie = 0.08 * zostalo / TROJKATY + 0.02 * zostalo / TROJKATY * math.sin(t * 30) * (zostalo > 0)
    sy = 1.0 - ugiecie + 0.06 * A.puls(t, t_tr[-1] + 0.1, 0.08, 0.05, 0.3)
    cx, cy_dol = CPU[0], CPU[1] + CPU_A / 2
    st.put(KL.spr("CPU", cpu("pot" if t < t_math else "ulga")), cx, cy_dol, p_pc + 0.002, h=CPU_A, sy=sy, anchor=(0.5, 1.0), shadow=None)
    gora_cpu = cy_dol - CPU_A * sy
    if zostalo > 0:  # krople potu
        for j in range(2):
            kk = ((t * 1.3 + j * 0.5) % 1.0)
            st.put(W.Z0.prop("kulka"), cx + (-20 if j else 20), gora_cpu + 8 + 30 * kk, p_pc + 0.0035, h=6, tint=(0.6, 0.85, 1.0),
                   alpha=1 - kk, shadow=None)
    # trójkąty: stos na CPU, potem łukiem na kartę
    karta_gora = (SLOT[1] - KARTA_H + 8) if t >= t_in1 else None
    for i in range(TROJKATY):
        h_tr = 26
        x_c, y_c = cx + (i % 2) * 6 - 3, gora_cpu - h_tr * i
        if t >= t_tr[i] and karta_gora is not None:
            k = A.gladko(A.okno(t, t_tr[i], t_tr[i] + 0.35))
            x_k, y_k = SLOT[0] + 30 + (i % 2) * 6 - 3, karta_gora - h_tr * i
            x = x_c + (x_k - x_c) * k
            y = y_c + (y_k - y_c) * k - 50 * math.sin(math.pi * k)
        else:
            x, y = x_c, y_c
        st.put(KL.spr(f"trójkąt {i}", trojkat(KOLORY_TR[i % 4], seed=1005 + i)), x, y, p_pc + 0.004 + 0.0002 * i, h=h_tr,
               anchor=(0.5, 1.0), rot=(4 * math.sin(t * 9 + i) if zostalo > 0 and t < t_tr[i] else 0.0), shadow=(1, 2, 2, 0.35))
    if t >= t_math:
        st.put(W.J.glow(), cx, CPU[1], p_pc + 0.0045, w=120, anchor=(0.5, 0.5), mode="add", alpha=0.25 * A.puls(t, t_math, 0.1, 0.2, 0.5),
               shadow=None, tint=(1.0, 1.0, 0.8))
    W.swiatlo(st, w, t, dim=0.9, extra=(0.96, 0.92, 1.05))
