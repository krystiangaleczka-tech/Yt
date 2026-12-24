"""Miejsce: pokój Jobsa i pokój Gatesa naraz, w jednym kadrze.

Z lewej morela Jobsa, z prawej morska zieleń Gatesa, pośrodku pas nocy (albo dnia), przez który idzie czerwona nitka.
Ujęcia: sma_telefon, sma_powod, sma_numer, app_umowa, k_ale.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, SW, sl

MIEJSCE = "dwa_pokoje"
MOR, ZIE = (222, 158, 112), (88, 146, 136)
XL, XP = 596, 684  # brzegi pokojów; między nimi szczelina
X_J, X_G = 340, 930
KOM = (478, 560)  # komoda Jobsa: środek i blat
SUP = (640, 476)


@KL.klocek
def komoda(seed=2701):
    """Komoda (arkusz 190 × 160): pierwsza szuflada to ciemny otwór, front szuflady rysuje się osobno."""
    k = (134, 84, 56)
    return KL.sklej(190, 160, [(KL.R(6, 10, 184, 154), k, dict(edge=2, shade=0.2)), (KL.R(0, 0, 190, 16), KL.sh(k, 1.24), dict(edge=2)), (KL.R(18, 24, 172, 68), (44, 28, 24), dict(kind="gladki")), (KL.R(18, 78, 172, 142), KL.sh(k, 1.1), dict(edge=2)), (KL.E(95, 110, 7, 6), (226, 190, 110), dict(edge=1)),
                               (KL.R(12, 152, 28, 160), (70, 44, 34)), (KL.R(162, 152, 178, 160), (70, 44, 34))], seed)


@KL.klocek
def front(seed=2703):
    k = (134, 84, 56)
    return KL.sklej(160, 50, [(KL.R(0, 0, 160, 50), KL.sh(k, 1.16), dict(edge=2)), (KL.E(80, 25, 7, 6), (226, 190, 110), dict(edge=1))], seed)


@KL.klocek
def supel(seed=2705):
    n = R.NITKA
    return KL.sklej(60, 50, [(KL.L([(6, 6), (28, 24)], 5), n, dict(edge=1)), (KL.L([(8, 44), (28, 26)], 5), n, dict(edge=1)), (KL.E(32, 25, 15, 13), n, dict(edge=1, shade=0.2)), (KL.L([(24, 18), (42, 32)], 3), KL.sh(n, 0.7), dict(kind="gladki", cien=0)), (KL.L([(24, 32), (42, 19)], 3), KL.sh(n, 0.7), dict(kind="gladki", cien=0))], seed)


@KL.klocek
def krawat(seed=2707):
    return KL.sklej(40, 130, [(KL.P([(10, 2), (30, 2), (27, 20), (13, 20)]), (156, 60, 60), dict(edge=1)), (KL.P([(13, 20), (27, 20), (38, 104), (20, 128), (2, 104)]), (176, 72, 66), dict(edge=1)), (KL.L([(8, 60), (32, 48)], 5), (236, 200, 120), dict(cien=0.1)), (KL.L([(5, 90), (35, 76)], 5), (236, 200, 120), dict(cien=0.1))], seed)


@KL.klocek
def dyktafon(seed=2709):
    return KL.sklej(80, 50, [(KL.R(0, 6, 80, 50), (56, 56, 64), dict(edge=2)), (KL.R(8, 14, 52, 42), (196, 206, 200), dict(kind="gladki", edge=1)), (KL.E(20, 28, 7, 7), (56, 56, 64)), (KL.E(40, 28, 7, 7), (56, 56, 64)), (KL.E(66, 22, 6, 6), (226, 52, 44), dict(kind="gladki")), (KL.R(4, 0, 20, 8), (120, 120, 128))], seed)


def scena(st, w, t, dzien=False, komoda_=True, telewizor=False, biurko=True, tv_jobs=False):
    if dzien:
        W.niebo(st, "dzien", seed=2711)
    else:
        W.niebo(st, "noc", seed=2711)
    st.put(KL.spr("dach w szczelinie", KL.widok(300, 200, "dachy", "dzien" if dzien else "noc", seed=2713)), 640, 620, W.P_WIDOK, w=360, anchor=(0.5, 1.0), shadow=None)
    ol, op = (70, 150, 230, 330), (1000, 140, 1200, 330)
    W.okno(st, ol, KL.okno(160, 180, (246, 230, 200), szpr=(2, 2), seed=2715), KL.widok(300, 280, "deby", "dzien" if dzien else "noc", seed=2717))
    W.okno(st, op, KL.okno(200, 190, (196, 214, 210), szpr=(2, 1), seed=2719), KL.widok(340, 280, "luki", "dzien" if dzien else "noc", seed=2721))
    kl = 1.0 if dzien else 0.84
    st.put(KL.spr("ściana Jobsa", KL.sciana(996, W.SC_H, KL.sh(MOR, kl), wzor="pasy", wzor_kolor=KL.sh(MOR, kl * 0.93), cokol=(574, (124, 78, 54)), otwory=[("okno", ol)], opaska=(246, 230, 200), x0=-400, y0=W.SC_Y0, seed=2723), rim=2, crop=False, pad=0), -400, W.SC_Y0, W.P_SC, w=996, anchor=(0, 0), shadow=(4, 4, 8, 0.4))
    st.put(KL.spr("ściana Gatesa", KL.sciana(996, W.SC_H, KL.sh(ZIE, kl), wzor="panele", wzor_kolor=KL.sh(ZIE, kl * 0.9), cokol=(574, (46, 78, 76)), otwory=[("okno", op)], opaska=(196, 214, 210), x0=XP, y0=W.SC_Y0, seed=2725), rim=2, crop=False, pad=0), XP, W.SC_Y0, W.P_SC, w=996, anchor=(0, 0), shadow=(-4, 4, 8, 0.4))
    W.deko(st, "obraz Jobsa", KL.rama(110, 90, (124, 78, 54), motyw="pejzaz", seed=2727), 400, 190, h=90)
    W.deko(st, "półka Gatesa", KL.regal(120, 190, drewno=(60, 92, 90), polki=2, seed=2729)[0], 790, 170, h=180)
    W.podloga(st, KL.podloga(2400, 170, "deski", KL.sh((150, 104, 74), kl), seed=2731))
    st.put(KL.spr("podłoga Gatesa", KL.podloga(1000, 170, "parkiet", KL.sh((110, 120, 112), kl), seed=2733), rim=0, crop=False, pad=0), 640, 598, W.P.droga + 0.002, w=1000, anchor=(0.0, 0.0), shadow=None)
    if komoda_:
        W.rzecz(st, t, "komoda", komoda(), KOM[0], 708, 148, W.P_PRZOD)
    if biurko:
        W.mebel(st, t, "biurko Gatesa", "dp_biurko", KL.biurko(300, 210, (74, 104, 100), seed=2737), 830, 146, rzad="przod")
    if telewizor:
        W.mebel(st, t, "stolik TV", "dp_tv", R.cokol(150, 90, (60, 92, 90), (90, 124, 120), seed=2739), 1150, 88, rzad="przod")
        W.rzecz(st, t, "telewizor", R.telewizor(), 1150, 621, 118, W.P_PRZOD + 0.002)
        st.put(W.J.glow(), 1110, 560, W.P_PRZOD + 0.006, w=380, anchor=(0.5, 0.5), mode="add", alpha=0.3 + 0.05 * math.sin(t * 17), shadow=None, tint=(0.7, 0.9, 1.0))
    W.rampa(st)


def szuflada(st, t, otw):
    """Front pierwszej szuflady; otw 0…1 wysuwa go do widza (w dół i trochę większy)."""
    W.rzecz(st, t, "front szuflady", front(), KOM[0], KOM[1] + 66 + 34 * otw, 46 * (1 + 0.1 * otw), W.P_PRZOD + 0.006)


def supelek(st, x, y, h=30, rot=0.0):
    st.put(KL.spr("supeł", supel()), x, y, W.P_LALKI + 0.0145, h=h, anchor=(0.5, 0.5), rot=rot, shadow=(2, 3, 3, 0.35))


def s_sma_telefon(st, w, t, T):
    """PP: Jobs wyciąga z szuflady dwa końce przeciętej nitki; na „called” wiąże na nich gruby supeł i nitka się napina; na „apologize”
    kubek Gatesa podskakuje i Gates odbiera zdziwiony."""
    t_c, t_a = sl("sma_telefon", "called"), sl("sma_telefon", "apologize")
    A.kadr(st, t, T, "PB", na=(470, 420), do=(640, 392), typ_do="PP", ruch_="przejazd", od=t_c - 0.3, przez=0.7, seed=105, wejscie=(-100, 0, 1.0))
    scena(st, w, t, telewizor=True)
    szuflada(st, t, 1.0)
    wyc = A.gladko(A.okno(t, -0.35, 0.6))
    zw = t >= t_c
    odb = t >= t_a + 0.35
    if not zw:
        cel1 = (lambda s: (KOM[0] - 34 + 22 * wyc, KOM[1] + 28 - 104 * wyc))
        cel2 = (lambda s: (KOM[0] - 50 - 10 * wyc, KOM[1] + 30 - 92 * wyc))
        if t > t_c - 0.5:
            m = 7 * math.sin(t * 24)
            cel1, cel2 = (lambda s: (KOM[0] - 26 + m, KOM[1] - 78)), (lambda s: (KOM[0] - 44 - m, KOM[1] - 72))
    else:
        cel1, cel2 = R.cel_kubka("usta"), 18
    j = K.lalka(st, t, "jobs97", "jobs97", X_J + 10, flip=1, przod=cel1, tyl=cel2, lean=6 - 3 * zw + 16 * (1 - wyc), mina=[(0, "neutral"), (t_c, "neutral"), (t_a, "zdziwienie")], mowi=(t_a, T) if zw else None, kiwa=6 * (1 - wyc))
    # nitki
    na_bl = (858, 562 - 22)
    if not zw:
        a, b = j["przod"]["dlon"], j["tyl"]["dlon"]
        R.nitka_pts(st, [b, (b[0] - 6, b[1] + 40), (b[0] + 10, KOM[1] + 34)], W.P_LALKI + 0.012)
        R.nitka_pts(st, [(a[0], a[1]), (a[0] + 26, a[1] + 44), (560, 590), (610, 640), (660, 640), (720, 596), (770, 563), (na_bl[0], na_bl[1] + 18)], W.P_LALKI + 0.012)
    pod = abs(math.sin((t - t_a) * 16)) * 20 * (t_a - 0.05 < t < t_a + 0.35)
    if odb:
        g = K.lalka(st, t, "gates95", "gates95_krzywy", X_G, flip=-1, przod=A.siega(R.cel_kubka("usta"), t, t_a + 0.3, t_a + 0.65, kat0=60), tyl=14, mina=[(0, "neutral"), (t_a, "zdziwienie")], lean=-2)
        kg, _ = R.kubek_w_dloni(st, t, "kubek Gatesa", g, "usta", h=38)
    else:
        K.lalka(st, t, "gates95", "gates95_krzywy", X_G, flip=1 if t < t_a else -1, przod=A.siega((872, 540), t, t_a + 0.02, t_a + 0.33, kat0=20) if t > t_a else 20, tyl=14, mina=[(0, "neutral"), (t_a, "zdziwienie")], kiwa=3 * math.sin(t * 2))
        kg = R.kubek_stoi(st, t, "kubek Gatesa", na_bl[0], na_bl[1] - pod, W.P_PRZOD + 0.004, h=42, rot=pod * 0.8)
    if zw:
        kj, _ = R.kubek_w_dloni(st, t, "kubek Jobsa", j, "usta", h=38)
        nap = A.okno(t, t_c, t_c + 0.3)
        mx, my = (kj[0] + kg[0]) / 2, (kj[1] + kg[1]) / 2 + 60 * (1 - nap) + 2 * math.sin(t * 40) * math.exp(-3 * (t - t_c))
        R.nitka(st, kj, (mx, my), W.P_LALKI + 0.0135, zwis=4 + 20 * (1 - nap))
        R.nitka(st, (mx, my), kg, W.P_LALKI + 0.0135, zwis=4 + 20 * (1 - nap))
        supelek(st, mx, my, 34 * A.ruch(A.okno(t, t_c, t_c + 0.18), 0, 0.2), 6 * math.sin(t * 30) * math.exp(-3 * (t - t_c)))
    W.swiatlo(st, w, t, dim=0.98, extra=(0.99, 0.98, 1.03))


def s_sma_powod(st, w, t, T):
    """Z: Gates z kubkiem przy uchu uśmiecha się wzruszony; na „saying” uśmiech mu gaśnie; na „public” Jobs po swojej stronie wzrusza
    ramionami; Gates patrzy na swój krzywy krawat i prostuje go, a krawat przekrzywia się znowu."""
    t_s, t_p = sl("sma_powod", "saying"), sl("sma_powod", "public")
    A.kadr(st, t, T, "Z", na=(930, 420), do=(690, 400), typ_do="PB", ruch_="przejazd", od=t_p - 0.45, przez=0.45, seed=107, wejscie=(100, 0, 1.0))
    scena(st, w, t, telewizor=True, biurko=False)
    szuflada(st, t, 1.0)
    pr = A.okno(t, t_p + 0.35, t_p + 0.6)
    zn = A.ruch(A.okno(t, t_p + 0.95, t_p + 1.15), 0, 0.2)
    g = K.lalka(st, t, "gates95", "gates95_krzywy", X_G, flip=-1, tyl=R.cel_kubka("ucho"), przod=A.siega(lambda s: s["punkt"](170, 262), t, t_p + 0.15, t_p + 0.4, t_p + 0.75, t_p + 1.0, kat0=16), mina=[(0, "radosc"), (t_s, "neutral"), (t_p + 0.2, "zdziwienie")], kiwa=-4 + 9 * A.puls(t, t_p, 0.2, 0.7, 0.3),
                lean=2 * math.sin(t * 2.2))
    X, Y = g["punkt"](152, 206)
    st.put(KL.spr("krawat", krawat()), X, Y, W.P_LALKI + 0.0022, h=64, anchor=(0.5, 0.04), rot=26 * (1 - pr) + 32 * zn, shadow=(2, 3, 3, 0.35))
    kg, _ = R.kubek_w_dloni(st, t, "kubek Gatesa", g, "ucho", h=40)
    wz = A.puls(t, t_p, 0.18, 0.6, 0.3)
    j = K.lalka(st, t, "jobs97", "jobs97", X_J + 40, flip=1, tyl=R.cel_kubka("ucho"), przod=18 + 58 * wz, lift=9 * wz, mina=[(0, "neutral"), (t_p, "zdziwienie")], kiwa=8 * wz, mowi=(0.2, t_p))
    kj, _ = R.kubek_w_dloni(st, t, "kubek Jobsa", j, "ucho", h=40)
    # nitka za plecami: od uszu do środka, nad głowami się nie wspina
    m = (640, 520 + 2 * math.sin(t * 6))
    R.nitka(st, kj, m, W.P_LALKI - 0.004, zwis=16)
    R.nitka(st, m, kg, W.P_LALKI - 0.004, zwis=16)
    st.put(KL.spr("supeł", supel()), m[0], m[1], W.P_LALKI - 0.003, h=32, anchor=(0.5, 0.5), shadow=(2, 3, 3, 0.35))
    W.swiatlo(st, w, t, dim=0.98, extra=(0.99, 0.98, 1.03))


def s_sma_numer(st, w, t, T):
    """D: nitka z supłem między pokojami; na „kept” Jobs odkłada kubek do szuflady, a nie do kosza; na „number” szuflada się domyka i
    wystaje z niej kawałek czerwonej nitki."""
    t_k, t_n = sl("sma_numer", "kept"), sl("sma_numer", "number")
    A.kadr(st, t, T, "Z", na=(590, 500), do=(452, 520), typ_do="D", ruch_="przejazd", od=0.05, przez=max(0.35, t_k), seed=109)
    scena(st, w, t, telewizor=True, biurko=True)
    wl = A.gladko(A.okno(t, t_k - 0.1, t_k + 0.35))
    zam = A.gladko(A.okno(t, t_n + 0.15, t_n + 0.4))
    W.rzecz(st, t, "kosz", kosz(), 226, 706, 100, W.P_PRZOD + 0.002)
    kx, ky = KOM[0] - 24, KOM[1] - 78 + 128 * wl
    widac = zam < 0.9
    if widac:
        R.kubek_stoi(st, t, "kubek Jobsa", kx, min(ky, KOM[1] + 46), W.P_PRZOD + 0.004, h=44)
    szuflada(st, t, 1.0 - zam)
    pus = t > t_k + 0.4
    cel = (lambda s: (kx - 10, min(ky - 14, KOM[1] - 26))) if not pus else A.siega((KOM[0] - 64, KOM[1] + 22), t, t_k + 0.4, t_n + 0.12, t_n + 0.5, t_n + 0.9, kat0=60)
    K.lalka(st, t, "jobs97", "jobs97", X_J + 20, flip=1, przod=cel, tyl=14, lean=7 + 9 * A.gladko(A.okno(t, t_k + 0.3, t_k + 0.7)), mina=[(0, "neutral"), (t_n + 0.4, "radosc")], kiwa=8)
    # nitka: z szuflady przez szczelinę do Gatesa, z supłem pośrodku
    wy = KOM[1] + 60
    p0 = (kx + 14, min(ky, KOM[1] + 46) + 8) if not zam > 0.5 else (KOM[0] + 40, wy)
    m = (640, 520)
    if t < t_k + 0.2:
        R.nitka(st, p0, m, W.P_PRZOD + 0.0075, zwis=24)
        R.nitka(st, m, (860, 560), W.P_PRZOD + 0.0075, zwis=24)
        st.put(KL.spr("supeł", supel()), m[0], m[1] + 2, W.P_PRZOD + 0.008, h=38, anchor=(0.5, 0.5), rot=4 * math.sin(t * 5), shadow=(2, 3, 3, 0.35))
    else:
        op = A.gladko(A.okno(t, t_k + 0.2, t_k + 0.6))
        x2 = KOM[0] + 56
        R.nitka_pts(st, [(x2 - 6, wy - 14 + 6 * zam), (x2 + 2 + 3 * math.sin(t * 5), wy + 20), (x2 - 8 + 5 * math.sin(t * 5 + 1), wy + 52), (x2 + 6 + 6 * math.sin(t * 5 + 2), wy + 78)], W.P_PRZOD + 0.0085, gr=4)
        if op < 1:
            R.nitka_pts(st, [(x2 + 6, wy + 78), (590, 640), (640, 520 + 150 * op), (720, 640), (860, 560 + 60 * op)], W.P_PRZOD + 0.0075)
            st.put(KL.spr("supeł", supel()), 640, 522 + 150 * op, W.P_PRZOD + 0.008, h=38, anchor=(0.5, 0.5), rot=60 * op, shadow=(2, 3, 3, 0.35))
    W.swiatlo(st, w, t, dim=0.98, extra=(1.0, 0.98, 1.02))


@KL.klocek
def kosz(seed=2741):
    k = (130, 136, 144)
    return KL.sklej(90, 110, [(KL.P([(4, 6), (86, 6), (76, 108), (14, 108)]), k, dict(edge=2, shade=0.2))] + [(KL.L([(20 + i * 17, 14), (24 + i * 14, 104)], 3), KL.sh(k, 0.78), dict(kind="gladki", cien=0)) for i in range(4)] + [(KL.R(0, 0, 90, 12), KL.sh(k, 1.2), dict(edge=1))], seed)


@KL.klocek
def wor(seed=2743):
    k = (206, 172, 116)
    im = KL.sklej(200, 220, [(KL.P([(78, 40), (122, 40), (168, 84), (196, 160), (176, 212), (100, 219), (24, 212), (4, 160), (32, 84)]), k, dict(edge=2, shade=0.25)), (KL.P([(74, 4), (100, 14), (126, 2), (118, 44), (82, 44)]), KL.sh(k, 1.1), dict(edge=1)), (KL.R(74, 38, 126, 50), (150, 96, 60), dict(edge=1)),
                             (KL.R(18, 118, 182, 166), (250, 244, 224), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (100, 143), "$150,000,000", 20, (44, 90, 64), waga=900))


@KL.klocek
def office(seed=2745):
    im = KL.sklej(170, 130, [(KL.R(0, 0, 170, 130), (206, 96, 60), dict(edge=2, shade=0.15)), (KL.R(12, 26, 158, 104), (250, 244, 228), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (85, 52), "OFFICE", 34, (176, 72, 44), waga=900), KL.napis(d, (85, 84), "FOR THE MAC", 17, R.TUSZ, waga=900)))


def s_app_umowa(st, w, t, T):
    """PP, dzień: Gates przypina do nitki wór $150,000,000; na „million” wór zjeżdża po nitce jak kolejka linowa do Jobsa; na „promised”
    za nim zjeżdża pudełko OFFICE FOR THE MAC; na „making” Jobs łapie oba i siada pod ich ciężarem."""
    t_m, t_p, t_k = sl("app_umowa", "million"), sl("app_umowa", "promised"), sl("app_umowa", "making")
    A.kadr(st, t, T, "PP", na=(760, 390), do=(560, 400), typ_do="PP", ruch_="panorama", od=t_m - 0.1, przez=1.0, seed=111, wstrzas=[(t_k + 0.35, 4.0)], wejscie=(120, 0, 1.0))
    scena(st, w, t, dzien=True, biurko=False, komoda_=False)
    a, b = (860, 380), (300, 452)  # nitka: haczyk u Gatesa → haczyk u Jobsa
    zj1 = 0.857 * A.okno(t, t_m, t_m + 1.05) ** 1.4  # koniec zjazdu: ręce Jobsa
    zj2 = 0.83 * A.okno(t, t_p + 0.1, t_p + 1.0) ** 1.4

    def na_nitce(u):
        return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 40 * math.sin(math.pi * u)
    cie = [(u, 1) for u in (zj1, zj2) if 0 < u < 0.83]
    pts = []
    for i in range(41):
        u = i / 40
        x, y = na_nitce(u)
        pts.append((x, y + sum(16 * math.exp(-((u - c) / 0.12) ** 2) for c, _ in cie)))
    st.line(pts, W.P_LALKI + 0.012, width=3, color=R.NITKA)
    for x, y in (a, b):
        st.put(KL.spr("haczyk", KL.sklej(16, 16, [(KL.E(8, 8, 7, 7), (206, 166, 88), dict(edge=1))], 2747)), x, y, W.P_SC + 0.01, w=13, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.4))
    sied = A.gladko(A.okno(t, t_k + 0.15, t_k + 0.5))
    zl1, zl2 = t >= t_m + 1.05, t >= t_p + 1.0
    XJ = 330
    j = K.lalka(st, t, "jobs97", "jobs97", XJ, flip=1, y=W.STOPY + (W.y_siedzi("jobs97", 312, 690) - W.STOPY) * sied, siedzi=sied > 0.6, nogi=706 if sied > 0.6 else None,
                przod=A.siega(lambda s: (s["x"] + 74, s["yy"] - 210), t, t_m + 0.4, t_m + 0.95, kat0=20), tyl=A.siega(lambda s: (s["x"] + 40, s["yy"] - 190), t, t_m + 0.4, t_m + 0.95, kat0=14, reka="tyl"), lean=-5 * zl1 - 4 * sied,
                mina=[(0, "zdziwienie"), (t_m + 1.05, "radosc"), (t_k + 0.1, "strach"), (t_k + 1.0, "radosc")], hop=0)
    # wór
    if not zl1:
        x, y = na_nitce(zj1)
        kol = 14 * math.sin(t * 7) * (0 < zj1 < 1) * (1 - zj1)
        W.rzecz(st, t, "wór", wor(), x, y + 6 + 14 * (0 < zj1 < 1), 128, W.P_LALKI + 0.014, anchor=(0.5, 0.06), rot=kol)
    else:
        W.rzecz(st, t, "wór", wor(), j["x"] + 50, j["yy"] - 128 + 40 * sied, 128, W.P_LALKI + 0.014, rot=-4)
    if t > t_p - 0.3:
        if not zl2:
            x, y = na_nitce(zj2)
            W.rzecz(st, t, "office", office(), x - 14 * (1 - zj2), y + 10, 74 + 18 * zj2, W.P_LALKI + 0.0142, anchor=(0.5, 0.0), rot=10 * math.sin(t * 8) * (zj2 > 0))
            st.line([(x - 14, y), (x - 30, y + 14)], W.P_LALKI + 0.0143, width=2, color=(90, 70, 60))
            st.line([(x + 14, y), (x + 30, y + 14)], W.P_LALKI + 0.0143, width=2, color=(90, 70, 60))
        else:
            W.rzecz(st, t, "office", office(), j["x"] + 66, j["yy"] - 128 - 100 + 40 * sied, 92, W.P_LALKI + 0.0138, rot=5)
    trz = t < t_m
    K.lalka(st, t, "gates95", "gates95", 948, flip=-1, przod=(lambda s: (a[0] + 14, a[1] + 26)) if trz or t_p - 0.3 < t < t_p + 0.15 else 60 - 40 * A.okno(t, t_p + 0.5, t_p + 1.0), tyl=16, mina="radosc", kiwa=5 * math.sin(t * 3), lean=4 * trz)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.03, 1.0, 0.96))


def s_k_ale(st, w, t, T):
    """PŚ: dwa pokoje naraz, każdy z biografem i dyktafonem; na „later” obaj oglądają się przez ramię; na „quietly” pochylają się do
    dyktafonu; na „added” nad każdym zjeżdża tabliczka BUT…; tabliczki zderzają się na środku."""
    t_l, t_q, t_a = sl("k_ale", "later"), sl("k_ale", "quietly"), sl("k_ale", "added")
    A.kadr(st, t, T, "PP", na=(640, 400), do=(640, 384), typ_do="PP", ruch_="dojazd", seed=113, wstrzas=[(t_a + 0.75, 5.0)], wejscie=(-100, 0, 1.0))
    scena(st, w, t, komoda_=False, biurko=False)
    for nz, key, x, s_, bk, bx in (("jobs", "jobs11", 400, -1, "biograf", 196), ("gates", "gates07", 880, 1, "reporterka", 1090)):
        W.mebel(st, t, f"stolik {nz}", "dp_stolik", KL.stol(200, 130, blat=(168, 118, 76) if s_ < 0 else (120, 156, 148), nogi=(110, 74, 50) if s_ < 0 else (70, 100, 96), seed=2749), (x + bx) / 2, 126, rzad="przod")
        ob = t_l - 0.05 < t < t_q + 0.05
        f = s_ if not ob else -s_
        k = A.gladko(A.okno(t, t_q, t_q + 0.3))
        dx = (x + bx) / 2
        K.lalka(st, t, nz, key, x + 12 * s_ * k, flip=f, lean=s_ * 11 * k, przod=16 if t < t_q else A.siega(lambda q, s_=s_: q["punkt"](214, 176), t, t_q, t_q + 0.3, kat0=16), tyl=14, mina=[(0, "neutral"), (t_l, "zdziwienie"), (t_q, "neutral")], mowi=(t_q + 0.25, T), kiwa=6 * k)
        b = K.lalka(st, t, bk, bk, bx, flip=-s_, przod=(lambda q, dx=dx, s_=s_: (dx + s_ * 24, 540)), tyl=18, mina=[(0, "neutral"), (t_a, "zdziwienie")], kiwa=5 * math.sin(t * 5) - 4, h=302)
        hx, hy = b["przod"]["dlon"]
        W.rzecz(st, t, f"dyktafon {nz}", dyktafon(), hx - s_ * 12, hy + 12, 38, W.P_PRZOD + 0.004, rot=0)
        st.put(W.J.glow(), hx - s_ * 12 + 18, hy - 8, W.P_PRZOD + 0.006, w=60, anchor=(0.5, 0.5), mode="add", alpha=0.6 * (0.6 + 0.4 * math.sin(t * 8)), shadow=None, tint=(1.0, 0.4, 0.3))
        # tabliczka BUT… zjeżdża i jedzie na środek
        z = A.ruch(A.okno(t, t_a - 0.05, t_a + 0.25), 0, 0.1)
        if z > 0:
            u = A.okno(t, t_a + 0.4, t_a + 0.75) ** 2
            odb = 26 * math.exp(-5 * max(0, t - t_a - 0.75)) * abs(math.cos((t - t_a - 0.75) * 12)) * (t > t_a + 0.75)
            tx = x + ((640 + s_ * 74) - x) * u + s_ * odb
            ty = -70 + 300 * z
            st.line([(tx - 40, ty), (x * 0.4 + tx * 0.6 - 40, -80)], W.P_LALKI + 0.012, width=2, color=(170, 130, 90))
            st.line([(tx + 40, ty), (x * 0.4 + tx * 0.6 + 40, -80)], W.P_LALKI + 0.012, width=2, color=(170, 130, 90))
            st.put(KL.spr("tabliczka BUT", R.tabliczka("BUT…", 150, 66, kolor=(250, 240, 214), tusz=(176, 44, 40), seed=2751)), tx, ty, W.P_LALKI + 0.014, h=60, anchor=(0.5, 0.0), rot=-s_ * 9 * u + s_ * odb * 0.5, shadow=(3, 6, 6, 0.4))
    W.SW.iskry(st, t, t_a + 0.75, 640, 262, p=W.P_LALKI + 0.02, seed=9)
    W.swiatlo(st, w, t, dim=0.99, extra=(1.0, 0.98, 1.02))
