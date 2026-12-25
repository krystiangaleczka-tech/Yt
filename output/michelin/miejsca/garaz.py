"""Warsztat z oponami: krzywy stół na trzech przewodnikach, cena dopisana ołówkiem i książka, która szuka, komu się ukłonić.

Stałe: stos opon pod ścianą, tablica z narzędziami, bursztynowa lampa (wieczór) albo okno na ulicę (dzień, front warsztatu).
"""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, U, sl


@KL.klocek
def tablica_narzedzi(seed=1951):
    """Deska z narzędziami na hakach: klucze, piła, obcęgi, łyżki do opon."""
    w, h = 420, 210
    s = (150, 156, 154)
    parts = [(KL.R(2, 2, w - 2, h - 2), (124, 92, 62), dict(edge=2))]
    for i, (x, d) in enumerate(((36, 120), (72, 100), (106, 84))):
        parts += [(KL.R(x - 5, 34, x + 5, 34 + d), s, dict(edge=1)), (KL.M(KL.E(x, 32, 13, 13)), s, dict(edge=1)), (KL.R(x - 5, 18, x + 5, 34), (124, 92, 62), dict(cien=0.0))]
    parts += [(KL.P([(150, 30), (272, 44), (270, 82), (152, 62)]), KL.sh(s, 1.1), dict(edge=1)), (KL.M(KL.E(284, 62, 20, 24)), (150, 78, 50), dict(edge=1)), (KL.E(286, 62, 9, 12), (124, 92, 62), dict(cien=0.0))]
    parts += [(KL.L([(170, 104), (188, 146), (180, 190)], 9), (92, 86, 84), dict(edge=1)), (KL.L([(196, 104), (180, 146), (192, 190)], 9), (92, 86, 84), dict(edge=1)), (KL.R(230, 110, 242, 192), (170, 116, 70), dict(edge=1)), (KL.R(214, 96, 258, 116), (92, 86, 84), dict(edge=1))]
    parts += [(KL.L([(330, 30), (330, 170), (342, 186)], 8), s, dict(edge=1)), (KL.L([(360, 30), (360, 156), (350, 172)], 8), s, dict(edge=1)), (KL.E(392, 60, 16, 16), (60, 54, 54), dict(edge=1)), (KL.E(392, 60, 7, 7), (124, 92, 62), dict(cien=0.0))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def blat(w=560, seed=1953):
    """Gruby blat warsztatowy z imadłem."""
    h = 96
    return KL.sklej(w, h, [(KL.R(4, 60, w - 4, 92), (150, 108, 68), dict(edge=2, shade=0.14)), (KL.R(4, 60, w - 4, 67), (184, 138, 90), dict(cien=0.0)), (KL.R(w - 96, 26, w - 78, 62), (96, 104, 104), dict(edge=1)), (KL.R(w - 60, 20, w - 42, 62), (96, 104, 104), dict(edge=1)), (KL.R(w - 100, 50, w - 36, 62), (78, 86, 88), dict(edge=1)), (KL.L([(w - 42, 38), (w - 10, 38)], 6), (150, 156, 154), dict(edge=1)), (KL.L([(w - 12, 24), (w - 12, 52)], 5), (150, 156, 154), dict(edge=1))], seed)


@KL.klocek
def noga_stolu(h=150, seed=1955):
    return KL.sklej(34, h, [(KL.R(4, 0, 30, h), (122, 86, 56), dict(edge=2, shade=0.2))], seed)


@KL.klocek
def mlotek(seed=1957):
    return KL.sklej(80, 150, [(KL.R(34, 24, 46, 148), (170, 116, 70), dict(edge=1)), (KL.P([(12, 8), (62, 8), (72, 16), (62, 34), (12, 34)]), (104, 110, 112), dict(edge=2))], seed)


@KL.klocek
def klucz_plaski(seed=1959):
    return KL.sklej(130, 34, [(KL.R(16, 11, 112, 23), (166, 172, 170), dict(edge=1)), (KL.M(KL.E(16, 17, 14, 14), KL.E(114, 17, 14, 14)), (166, 172, 170), dict(edge=1)), (KL.P([(0, 10), (14, 14), (14, 21), (0, 25)]), (92, 74, 58), dict(cien=0.0))], seed)


@KL.klocek
def srubokret(seed=1961):
    return KL.sklej(120, 24, [(KL.R(44, 9, 118, 15), (170, 174, 172), dict(edge=1)), (KL.M(KL.R(6, 3, 48, 21), KL.E(8, 12, 7, 9)), (190, 92, 52), dict(edge=1))], seed)


def warsztat(st, t, dzien=False, seed=1963, stos=226, oparta=354):
    if dzien:
        W.wnetrze(st, (143, 165, 154), wzor="panele", wzor_kolor=(130, 152, 142), gzyms=(-20, (108, 78, 54)), cokol=(560, (107, 74, 48)), okna=[((700, 120, 1080, 400), (107, 74, 48), (3, 2), KL.widok(440, 340, "ulica", "dzien", seed=seed))], podl=("kafle", (190, 180, 156), (160, 152, 132)), seed=seed)
    else:
        W.wnetrze(st, (92, 72, 54), wzor="panele", wzor_kolor=(78, 61, 46), gzyms=(-20, (66, 50, 38)), cokol=(560, (62, 48, 38)), podl=("beton", (116, 104, 92)), seed=seed)
        W.deko(st, "tablica narzędzi", tablica_narzedzi(), 730, 156, h=196, napisy=False)
    for i in range(5):  # stos opon pod ścianą
        W.rz(st, t, f"opona w stosie {i + 1}", RZ.opona_lezy(260, 96), stos + (6 if i % 2 else -4), 650 - i * 54, w=196, p=W.P_LALKI - 0.05 + 0.0004 * i, rodzaj="dekoracja")
    W.opona(st, t, "opona oparta", oparta, 588, 150, p=W.P_LALKI - 0.046, rot=-8)


NOGI = (440, 880)  # nogi stołu
BLAT_Y = 512
ZIEM = 674  # gdzie na podłodze stoją stół i książki (nad rampą, żeby było je widać)


def s_h1_warsztat(st, w, t, T):
    tg, tw = sl("h1_warsztat", "guides"), sl("h1_warsztat", "workbench")
    A.kadr(st, t, T, "PS", na=(610, 420), do=(560, 496), typ_do="PB", ruch_="przejazd", od=tg - 0.45, przez=1.0, seed=19, wejscie=(-40, 0, 0.9), wstrzas=[(tw + 0.55, 8)])
    warsztat(st, t, stos=130, oparta=1040)
    W.lampa(st, t, 640, KL.lampa("stozek", (201, 138, 58)), h=150, y=-20, alpha=0.4, w_swiatla=720)
    pada = A.okno(t, tw + 0.12, tw + 0.5) ** 1.6
    kat = -5.6 * pada + 1.0 * math.sin((t - tw - 0.5) * 24) * math.exp(-5 * max(0, t - tw - 0.5)) * (t > tw + 0.5)
    lx, px_ = NOGI  # lewa noga krótka stoi na książkach, prawa pełna: blat obraca się wokół prawej
    g = lambda x, dy=0.0: (px_ + W.SW._off(x - px_, dy, kat)[0], BLAT_Y + W.SW._off(x - px_, dy, kat)[1])  # noqa: E731
    p = W.P_LALKI + 0.003
    # mechanik stoi u szczytu stołu i od pierwszej klatki wali młotkiem w blat
    ud = [0.12 + 0.72 * i for i in range(12)]
    ost = [c for c in ud if c <= t]
    dt = t - ost[-1] if ost else 1.0
    nast = min((c - t for c in ud if c > t), default=1.0)
    zam = A.gladko(A.okno(nast, 0.0, 0.30)) * A.gladko(A.okno(dt, 0.02, 0.30)) if t < tw else 0.55 * A.okno(t, tw, tw + 0.2)
    drz = 5 * math.exp(-9 * dt) * abs(math.sin(dt * 40)) * (t < tw)
    au = A.puls(t, tw + 0.52, 0.06, 0.4, 0.5)
    cel = (404 - 26 * zam, g(404)[1] - 40 - 112 * zam)
    szm = K.lalka(st, t, "mechanik", "mechanik", 300, h=336, y=700, przod=cel, tyl=(lambda s: (s["bark_tyl"][0] + 50, s["bark_tyl"][1] + 86)), lean=5 - 5 * zam - 8 * au, lift=22 * au, kiwa=6 * (1 - zam) + 12 * au, mina=[(0.0, "zlosc"), (tw + 0.1, "zdziwienie"), (tw + 0.5, "strach")])
    W.w_dloni(st, t, "młotek", mlotek(), szm, (0.5, 0.88), 100, rot=76 - 84 * zam, napis=False)
    W.rz(st, t, "noga prawa", noga_stolu(150), px_, ZIEM, h=ZIEM - BLAT_Y - 14, p=p - 0.001)
    wyc = A.gladko(A.okno(t, tw - 0.28, tw + 0.14))
    G = 24  # grubość przewodnika
    for i in (0, 2):
        W.rz(st, t, f"przewodnik pod nogą {i + 1}", gruby_grzbiet(), lx + (4, 0, -5)[i], ZIEM - i * G + (G * pada if i == 2 else 0), w=108, p=p, rot=0)
    stopka = ZIEM - 3 * G + G * pada + 1
    W.rz(st, t, "noga krótka", noga_stolu(92, seed=1956), g(lx)[0], stopka, h=max(20, stopka - g(lx, 22)[1]), p=p - 0.001)
    W.rz(st, t, "blat", blat(560), *g(640, 40), w=600, p=p + 0.002, anchor=(0.5, 1.0), rot=kat, rodzaj="mebel", crop=False)
    # narzędzia drżą przy uderzeniach, potem zjeżdżają w lewo i spadają mechanikowi na stopę
    NARZ = ((klucz_plaski(), 92, 520), (srubokret(), 88, 612), (klucz_plaski(seed=1960), 78, 690), (blaszka_oleju(), 42, 566))
    zj = max(0.0, t - tw - 0.24)
    kraw = 352
    for i, (img, ww, x0) in enumerate(NARZ):
        q0 = max(0.0, zj - 0.05 * i)
        x = x0 - 1500 * q0 ** 2
        if x > kraw:
            X, Y = g(x)
            W.rz(st, t, f"narzędzie {i + 1}", img, X, Y - 1 - drz * (1 + i % 2), w=ww, p=p + 0.003, rot=kat + (2 * math.sin(dt * 50) * math.exp(-9 * dt) if t < tw else 0))
        else:
            q = q0 - math.sqrt((x0 - kraw) / 1500)
            X0, Y0 = g(kraw)
            sp = min(1.0, q / 0.22)
            W.rz(st, t, f"narzędzie {i + 1}", img, X0 - 16 - (10, 34, -8, 22)[i] * sp, Y0 + (690 - 5 * i - Y0) * sp ** 2, w=ww, p=p + 0.004 + 0.0004 * i, rot=-40 * (1 - sp) + (14, -8, 5, 0)[i])
    # André kuca pod blatem z prawej i wyciąga środkową książkę
    wj = A.gladko(A.okno(t, tg - 0.1, tw - 0.45))
    xa = 830 - 176 * wj
    kx = lx + 62 * wyc
    szk = K.lalka(st, t, "andre", "andre", xa, h=336, y=W.STOPY + 146, flip=-1, hop=5 * (0 < wj < 1), lean=-7 * wj, przod=(lambda s: (min(kx + 56, s["bark_przod"][0]), ZIEM - G - 12)) if t > tw - 0.5 else (lambda s: (s["bark_przod"][0] - 60, s["bark_przod"][1] + 50)), tyl=20, kiwa=10 * wj, mina=[(0.0, "neutral"), (tg + 0.2, "zlosc"), (tw + 0.4, "zdziwienie")], rzad="przod", glebia=0.4)
    W.rz(st, t, "przewodnik wyciągany", gruby_grzbiet(seed=1966), kx, ZIEM - G, w=108, p=W.P_PRZOD + 0.008 if wyc > 0.02 else p)
    W.rampa(st)
    st.spot = (600, 500, W.P_LALKI, 540, 0.34)
    W.swiatlo(st, w, t, dim=1.08, extra=(1.06, 0.98, 0.86))


@KL.klocek
def gruby_grzbiet(seed=1965):
    """Przewodnik leżący płasko, grzbietem do widza, z napisem GUIDE."""
    im = KL.sklej(180, 40, [(KL.R(2, 2, 178, 38), (60, 112, 84), dict(edge=2)), (KL.R(50, 8, 130, 32), (242, 232, 206), dict(cien=0.1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (90, 20), "GUIDE", 21, (44, 40, 38), waga=900))


@KL.klocek
def blaszka_oleju(seed=1967):
    return KL.sklej(60, 66, [(KL.R(8, 24, 52, 64), (176, 128, 60), dict(edge=2)), (KL.P([(24, 24), (30, 2), (36, 24)]), (150, 106, 50), dict(edge=1)), (KL.R(12, 38, 48, 50), (240, 228, 196), dict(cien=0.1))], seed)


@KL.klocek
def okladka_z_cena(zn=0, seed=1969):
    """Okładka przewodnika leżąca na blacie; zn — ile znaków ceny już dopisano ołówkiem (0–3: 7, F, R)."""
    w, h = 360, 220
    im = KL.sklej(w, h, [(KL.P([(6, 20), (w - 6, 6), (w - 2, h - 12), (10, h - 4)]), (60, 112, 84), dict(edge=3)), (KL.P([(84, 46), (w - 84, 38), (w - 82, 108), (86, 114)]), (242, 232, 206), dict(edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 77), "GUIDE", 48, (44, 40, 38), waga=900)
        if zn:
            KL.napis(d, (w / 2 - 52, 162), "7 FR"[: zn + (1 if zn > 1 else 0)], 56, (232, 226, 206), anchor="lm", waga=700)
    return KL.warstwa(im, rys)


@KL.klocek
def olowek(seed=1971):
    return KL.sklej(26, 150, [(KL.R(5, 14, 21, 122), (226, 172, 62), dict(edge=1)), (KL.P([(5, 122), (21, 122), (13, 146)]), (236, 210, 170), dict(edge=1)), (KL.P([(10, 137), (16, 137), (13, 147)]), (50, 46, 46), dict(cien=0.0)), (KL.R(5, 4, 21, 16), (196, 96, 84), dict(edge=1))], seed)


@KL.klocek
def guzik(seed=1973):
    return KL.sklej(60, 60, [(KL.E(30, 30, 27, 27), (120, 82, 54), dict(edge=2)), (KL.E(30, 30, 19, 19), (142, 98, 64), dict(edge=1))] + [(KL.E(30 + dx, 30 + dy, 4, 4), (46, 34, 28), dict(cien=0.0)) for dx in (-7, 7) for dy in (-7, 7)], seed)


@KL.klocek
def wior(i=0, seed=1975):
    return KL.sklej(40, 24, [(KL.L([(4, 14), (12, 6 + 3 * i), (22, 8), (28, 16), (36, 12)], 5), (232, 196, 140), dict(edge=1))], seed + i)


def s_h1_szacunek(st, w, t, T):
    tr, tp = sl("h1_szacunek", "respect"), sl("h1_szacunek", "pay")
    A.kadr(st, t, T, "PB", na=(620, 448), ruch_="dojazd", seed=20, wejscie=(-40, 0, 0.8))
    warsztat(st, t)
    W.lampa(st, t, 640, KL.lampa("stozek", (201, 138, 58)), h=140, y=-30, alpha=0.4, w_swiatla=640)
    p = W.P_PRZOD
    yb = 584
    # André: dmucha, potem pisze cenę
    dm = 1 - A.okno(t, 0.75, 1.0)
    pisze = A.gladko(A.okno(t, tr - 0.65, tr - 0.1))
    zn = 0 if t < tr else min(3, 1 + int((t - tr) / 0.28))
    kon = A.gladko(A.okno(t, tr + 1.0, tr + 1.4))
    ox, oy = 640, yb
    pis = (610 + 34 * W.clamp((t - tr) / 0.85) + 4 * math.sin(t * 26) * (tr < t < tr + 0.85), yb - 52 + 5 * math.cos(t * 26) * (tr < t < tr + 0.85))
    szk = K.lalka(st, t, "andre", "andre", 470, h=392, lean=8 * dm + 5 * pisze * (1 - kon), kiwa=12 * dm + 10 * pisze * (1 - kon) - 4 * kon,
                  przod=(lambda s: (s["bark_przod"][0] + 60 + (pis[0] - 8 - s["bark_przod"][0] - 60) * pisze * (1 - 0.35 * kon), s["bark_przod"][1] + 92 + (pis[1] - 40 - s["bark_przod"][1] - 92) * pisze * (1 - 0.2 * kon))), tyl=20, mina=[(0.0, "neutral"), (tp, "radosc")])
    W.w_dloni(st, t, "ołówek", olowek(), szk, (0.5, 0.62), 92, rot=-24 * pisze, napis=False)
    # wióry zdmuchiwane z okładki
    for i in range(12):
        r = KL.random.Random(40 + i)
        q = W.clamp((t + 0.10 - 0.03 * i) / 0.9)
        x0, y0 = 560 + r.uniform(0, 160), yb - r.uniform(24, 70)
        if q < 1:
            W.rz(st, t, f"wiór {i + 1}", wior(i % 3), x0 + (150 + 120 * r.random()) * q, y0 - 40 * math.sin(math.pi * q) + 60 * q * q, w=24, p=p + 0.006, anchor=(0.5, 0.5), rot=400 * q * r.random())
    W.rz(st, t, "stół", KL.stol(760, 190, (150, 108, 68), styl="proste", seed=1977)[0], 660, 799, w=860, p=p, rodzaj="mebel")
    W.rz(st, t, "okładka z ceną", okladka_z_cena(zn), ox, yb + 8, w=214, p=p + 0.003, anchor=(0.5, 1.0), sy=0.62, napisy=False)
    # mechanik szuka w kieszeni, wyciąga guzik i kładzie go na blacie
    szu = 1 - A.okno(t, tp - 0.25, tp)
    wy = A.gladko(A.okno(t, tp - 0.1, tp + 0.4))
    tz = tp + 0.62
    pusc = t > tz
    szm = K.lalka(st, t, "mechanik", "mechanik", 862, h=384, flip=-1, przod=(lambda s: (s["bark_przod"][0] - 14 + 6 * math.sin(t * 13) * szu + (786 - s["bark_przod"][0] + 14) * wy, s["bark_przod"][1] + 122 + 5 * math.cos(t * 13) * szu + (yb - 92 - s["bark_przod"][1] - 122) * wy)), tyl=16, kiwa=-8 * wy + 14 * A.okno(t, tz + 0.1, tz + 0.4), mina=[(0.0, "neutral"), (tr + 0.4, "zdziwienie"), (tz + 0.1, "radosc")])
    if wy > 0.02:
        hx, hy = szm["przod"]["dlon"]
        if not pusc:
            W.rz(st, t, "guzik", guzik(), hx - 6, hy + 4, w=36, p=szm["p"] + 0.003, anchor=(0.5, 0.5))
        else:
            q = t - tz
            yg = W.upadek(t, tz, yb - 88, yb - 8, dl=0.16, odb=0.34, dl_odb=0.22)
            lez = A.okno(t, tz + 0.38, tz + 0.7)
            W.rz(st, t, "guzik", guzik(), 784 - 6 * W.clamp(q / 0.5), yg - 12 * (1 - lez), w=36, p=p + 0.004, anchor=(0.5, 0.5), sy=1 - 0.6 * lez, rot=420 * W.clamp(q / 0.6))
    W.rampa(st)
    st.spot = (640, 480, W.P_LALKI, 480, 0.42)
    W.swiatlo(st, w, t, dim=1.08, extra=(1.06, 0.98, 0.86))


# ---------- lada od frontu ----------

@KL.klocek
def dzwonek(seed=1981):
    """Dzwonek na ladę: kopułka na podstawce z małej opony."""
    w, h = 110, 84
    return KL.sklej(w, h, [(KL.M(KL.E(55, 66, 50, 15)), (52, 48, 50), dict(edge=2))] + [(KL.R(10 + i * 11, 60, 15 + i * 11, 74), (30, 28, 30), dict(cien=0.0)) for i in range(9)] + [(KL.P([(20, 58), (26, 34), (42, 20), (68, 20), (84, 34), (90, 58)]), (214, 176, 90), dict(edge=2, shade=0.2)), (KL.R(51, 8, 59, 22), (150, 156, 154), dict(edge=1)), (KL.E(55, 8, 8, 6), (150, 156, 154), dict(edge=1))], seed)


@KL.klocek
def rekawica(seed=1983):
    """Skórzana rękawica do jazdy (wierzch dłoni)."""
    return KL.sklej(50, 60, [(KL.M(KL.E(25, 26, 18, 20), KL.R(10, 26, 40, 56), KL.E(8, 32, 7, 11)), (122, 78, 46), dict(edge=2)), (KL.R(9, 48, 41, 58), (92, 58, 36), dict(edge=1)), (KL.L([(18, 14), (18, 32)], 2), (90, 56, 36), dict(cien=0.0)), (KL.L([(25, 12), (25, 32)], 2), (90, 56, 36), dict(cien=0.0)), (KL.L([(32, 14), (32, 32)], 2), (90, 56, 36), dict(cien=0.0))], seed)


def s_m_jeden(st, w, t, T):
    tc, td = sl("m_jeden", "customer"), sl("m_jeden", "driver")
    A.kadr(st, t, T, "Z", na=(640, 440), ruch_="dojazd", seed=23, wejscie=(-30, 0, 0.8))
    warsztat(st, t, dzien=True, seed=1985)
    W.deko(st, "szyld opon", KL.rama(120, 150, (107, 74, 48), "plakat", (240, 230, 204), "TIRES", (181, 64, 46), seed=1987), 560, 160, h=150, napisy=False)
    p = W.P_PRZOD
    yb = 590
    W.rz(st, t, "lada", KL.lada(760, 230, (107, 74, 48), (214, 186, 142), (176, 150, 110), seed=1989)[0], 640, yb + 232, w=900, p=p, rodzaj="mebel")
    yb += 4
    W.rz(st, t, "dzwonek z opony", dzwonek(), 470, yb + 6, w=92, p=p + 0.004)
    # chuda książka: rozgląda się, kłania pustej ladzie, potem podnoszą ją dwie dłonie
    uk = A.puls(t, tc - 0.12, 0.3, 0.45, 0.35)
    podn = A.gladko(A.okno(t, td + 0.05, td + 0.6))
    roz = math.sin(t * 5.2) * (t < tc - 0.1) + math.sin((t - tc) * 4.0) * (tc + 0.9 < t < td - 0.2)
    kx, ky = 640, yb + 4 - 92 * podn
    fl = -1 if (tc - 0.2 < t < tc + 1.0) or roz < 0 else 1
    if t > td - 0.1:
        fl = 1
    kp = W.ksiazka_postac(st, t, "chuda książka", kx, ky, 176, gr=5, flip=fl, patrzy=roz if t < td - 0.3 else 0.9, ukl=22 * uk, lean=2 * math.sin(t * 2.6) * (1 - podn), rece=(24 + 40 * podn, 24 - 10 * podn), p=p + 0.005, mina=0.0 if t < td else -2.0)
    # kierowca wchodzi od prawej, ujmuje książkę w obie dłonie w rękawicach
    wx = A.gladko(A.okno(t, td - 1.0, td - 0.2))
    chw = A.gladko(A.okno(t, td - 0.4, td + 0.02))
    x = 1140 - 382 * wx
    pl, pp = (kx - 38, ky - 80), (kx + 40, ky - 86)
    szk = K.lalka(st, t, "kierowca", "kierowca", x, h=400, flip=-1, hop=4 * (0 < wx < 1), przod=(lambda s: (s["bark_przod"][0] - 40 + (pp[0] + 6 - s["bark_przod"][0] + 40) * chw, s["bark_przod"][1] + 84 + (pp[1] - s["bark_przod"][1] - 84) * chw)), tyl=(lambda s: (s["bark_tyl"][0] - 40 + (pp[0] + 2 - s["bark_tyl"][0] + 40) * chw, s["bark_tyl"][1] + 92 + (pp[1] + 22 - s["bark_tyl"][1] - 92) * chw)), kiwa=5 * chw, lean=-3.6 * chw, mina=[(0.0, "neutral"), (td + 0.3, "radosc")], rzad="przod", glebia=0.9)
    for r in ("przod", "tyl"):
        hx, hy = szk[r]["dlon"]
        W.rz(st, t, f"rękawica {r}", rekawica(), hx, hy + 4, h=42, p=p + 0.0095, anchor=(0.5, 0.55), rot=-78, z=0.1)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.02, 1.0, 0.96))
