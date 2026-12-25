"""Bulwar w Teksasie o złotej godzinie: pięciu burmistrzów w kapeluszach i parkometr, który za worek monet drukuje menu."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, sl

PLENER = True


@KL.klocek
def kowbojski(kolor=(150, 100, 62), seed=3601):
    w, h = 150, 86
    return KL.sklej(w, h, [(KL.P([(42, 66), (46, 18), (62, 8), (75, 18), (88, 8), (104, 18), (108, 66)]), kolor, dict(edge=2, shade=0.14)), (KL.R(42, 50, 108, 62), KL.sh(kolor, 0.55), dict(edge=1)), (KL.P([(2, 44), (30, 62), (120, 62), (148, 44), (128, 78), (22, 78)]), KL.sh(kolor, 1.1), dict(edge=2))], seed)


@KL.klocek
def szarfa(kolor=(95, 176, 168), seed=3603):
    """Szarfa burmistrza: ukos od ramienia do biodra."""
    return KL.sklej(120, 130, [(KL.P([(6, 4), (36, 4), (114, 104), (114, 126), (92, 126)]), kolor, dict(edge=2, shade=0.1)), (KL.E(101, 114, 13, 13), (236, 200, 110), dict(edge=1))], seed)


@KL.klocek
def worek(seed=3605):
    w, h = 110, 120
    im = KL.sklej(w, h, [(KL.P([(40, 30), (70, 30), (104, 74), (98, 112), (55, 118), (12, 112), (6, 74)]), (206, 172, 118), dict(edge=2, shade=0.16)), (KL.P([(36, 6), (55, 14), (76, 4), (70, 30), (40, 30)]), (190, 154, 102), dict(edge=2)), (KL.R(36, 26, 74, 35), (122, 63, 47), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (55, 80), "$", 52, (122, 63, 47), waga=900))


@KL.klocek
def parkometr(seed=3607):
    """Parkometr wielkości człowieka: lej na monety, tarcza, szczelina na wydruk."""
    w, h = 220, 520
    k = (95, 176, 168)
    im = KL.sklej(w, h, [(KL.R(92, 300, 128, 506), KL.sh((122, 63, 47), 0.9), dict(edge=2, shade=0.2)), (KL.P([(60, 518), (74, 492), (146, 492), (160, 518)]), KL.sh((122, 63, 47), 0.8), dict(edge=2)), (KL.M(KL.R(30, 130, 190, 312), KL.E(110, 134, 80, 70)), k, dict(edge=3, shade=0.14)), (KL.P([(56, 6), (164, 6), (132, 72), (88, 72)]), (206, 176, 106), dict(edge=2, shade=0.12)), (KL.E(110, 8, 54, 7), (110, 84, 50), dict(edge=1)), (KL.E(110, 156, 56, 50), (250, 242, 220), dict(edge=2)), (KL.R(54, 262, 166, 282), (40, 58, 58), dict(edge=2))], seed)

    def rys(d):
        for i in range(9):
            a = math.pi * (1 + i / 8)
            d.line([(110 + 48 * math.cos(a), 170 + 48 * math.sin(a)), (110 + 40 * math.cos(a), 170 + 40 * math.sin(a))], fill=(122, 63, 47, 255), width=4)
        KL.napis(d, (110, 230), "PAY HERE", 21, (250, 242, 220), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def wydruk(seed=3609):
    """Menu z parkometru: długa taśma."""
    w, h = 116, 260
    im = KL.sklej(w, h, [(KL.R(3, 0, w - 3, h - 3), (250, 246, 232), dict(edge=2, kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h - 34), "MENU", 30, (178, 60, 44), waga=900)
        for i in range(8):
            d.rectangle([16, h - 76 - 22 * i, w - 16 - (i % 3) * 12, h - 71 - 22 * i], fill=(150, 138, 120, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def kaktus(seed=3611):
    w, h = 200, 330
    k = (104, 142, 98)
    parts = [(KL.M(KL.R(78, 50, 122, h), KL.E(100, 50, 22, 40)), k, dict(edge=2, shade=0.2)), (KL.L([(84, 210), (34, 206), (30, 130)], 28), k, dict(edge=2, shade=0.16)), (KL.L([(116, 170), (168, 166), (170, 96)], 26), k, dict(edge=2, shade=0.16))]
    parts += [(KL.R(x, 60, x + 3, h - 6), KL.sh(k, 0.78), dict(cien=0.0)) for x in (90, 100, 110)] + [(KL.E(100, 14, 11, 9), (222, 98, 110), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def sklep(i=0, seed=3613):
    """Parterowy pawilon przy bulwarze z szyldem."""
    w, h = 420, 270
    k = ((206, 120, 82), (226, 176, 118), (150, 176, 164), (190, 96, 78))[i]
    naz = ("DINER", "BOOTS", "BARBECUE", "HATS")[i]
    im = KL.fasada(w, h, k, wzor=("cegla", "gladka", "panele", "bloki")[i], okna=[(34, 140, 160, 234), (260, 140, 386, 234)], drzwi=(), dach="plaski", dach_kol=KL.sh(k, 0.7), opaska=(250, 236, 206), cokol=(246, KL.sh(k, 0.7)), seed=seed + i)
    im.alpha_composite(KL.sklej(w, h, [(KL.R(34, 140, 160, 234), (250, 214, 140), dict(edge=1, kind="gladki")), (KL.R(260, 140, 386, 234), (250, 214, 140), dict(edge=1, kind="gladki")), (KL.R(178, 144, 242, 268), KL.sh(k, 0.55), dict(edge=2)), (KL.R(90, 34, 330, 104), (122, 63, 47), dict(edge=3)), (KL.P([(24, 126), (396, 126), (410, 148), (10, 148)]), (244, 232, 206), dict(edge=2))], seed))
    return KL.warstwa(im, lambda d: KL.napis(d, (210, 69), naz, 42, (252, 236, 196), waga=900))


def bulwar(st, t):
    W.niebo_barwy(st, (222, 122, 72), (252, 214, 140), chmury=(250, 190, 140), t=t, seed=3615)
    st.put(W.J.glow(), 380, 420, P.gory, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.78, 0.42))
    W.pas(st, 470, P.miasto, (196, 112, 84), amp=60, faza=1.0, okresy=1.2, trawa=False, seed=3617)
    for i in range(5):
        W.rz(st, t, f"pawilon {i + 1}", sklep(i % 4), -160 + 392 * i, 604, w=384, p=P.wzgorza, rodzaj="dekoracja", crop=False)
    st.put(KL.spr("chodnik bulwaru", KL.podloga(3200, 220, "beton", (226, 168, 122), seed=3619)), 700, 598, P.drzewa, w=3200, anchor=(0.5, 0.0), shadow=None)
    W.rz(st, t, "kaktus", kaktus(), 60, 640, h=300, p=P.drzewa + 0.01, rodzaj="dekoracja")
    W.rz(st, t, "kaktus mały", kaktus(seed=3612), 1250, 650, h=220, p=P.drzewa + 0.012, rodzaj="dekoracja")
    # szyld warsztatu: opona na wysokim słupie
    W.rz(st, t, "słup szyldu", KL.sklej(60, 520, [(KL.R(22, 4, 38, 516), (122, 63, 47), dict(edge=2, shade=0.2))], 3621), 1086, 640, h=440, p=P.drzewa + 0.004, rodzaj="dekoracja")
    W.opona(st, t, "opona szyld", 1086, 196, 156, p=P.drzewa + 0.006, felga="stal", rot=3 * math.sin(t * 1.1))


def s_t_teksas(st, w, t, T):
    t5, t2, td = sl("t_teksas", "five"), sl("t_teksas", "two"), sl("t_teksas", "dollars")
    C = [t5, t2, t2 + 0.36, t2 + 0.72, t2 + 1.08]
    XP, YP = 944, 700
    H = 432  # wysokość parkometru
    lej = (XP, YP - H + 8)
    A.kadr(st, t, T, "PP", na=(560, 404), do=(690, 404), ruch_="przejazd", od=-0.3, przez=1.9, seed=66, wejscie=(-40, 0, 0.9), wstrzas=[(c + 0.5, 3.5) for c in C])
    bulwar(st, t)
    wst = sum(math.exp(-7 * (t - c - 0.48)) * math.sin((t - c - 0.48) * 38) for c in C if t > c + 0.48)
    dzw = A.okno(t, td - 0.05, td)
    rotp = 1.6 * wst + 2.2 * math.sin(t * 52) * dzw * (1 - A.okno(t, td + 0.45, td + 0.7))
    W.rz(st, t, "parkometr", parkometr(), XP, YP, h=H, p=W.P_LALKI - 0.004, rot=rotp, rodzaj="mebel", crop=False)
    k = H / 520
    n = sum(1 for c in C if t > c + 0.48)
    kat = -80 + 30 * n + 10 * wst + 12 * dzw
    a = math.radians(kat)
    ox, oy = XP + rotp * 5, YP - (520 - 170) * k
    W.nitka(st, t, "wskazówka parkometru", [(ox, oy), (ox + 36 * k * math.sin(a), oy - 36 * k * math.cos(a))], W.P_LALKI - 0.0035, width=5, color=(192, 57, 43), alpha=1.0)
    # menu wysuwa się ze szczeliny
    if t > td:
        L = 40 + 138 * W.clamp((t - td) / 0.8)
        im = wydruk().crop((0, int(260 - 260 * L / 212), 116, 260)) if L < 212 else wydruk()
        W.rz(st, t, "menu z parkometru", im, XP + rotp * 3, YP - (520 - 272) * k, w=94, p=W.P_LALKI - 0.003, anchor=(0.5, 0.0), rot=2.5 * math.sin(t * 6), crop=False)
        for i in range(3):
            q = ((t - td) * 2.2 + i / 3) % 1
            if t < td + 0.8:
                for s in (-1, 1):
                    r0, r1 = 84 + 20 * q, 100 + 34 * q
                    b = math.radians(-60 + 60 * i) * 0.5
                    W.nitka(st, t, "dzwoni", [(XP + s * r0 * math.cos(b), oy - 20 + r0 * math.sin(b)), (XP + s * r1 * math.cos(b), oy - 20 + r1 * math.sin(b))], W.P_LALKI - 0.0033, width=4, color=(250, 236, 190), alpha=1 - q)
    # pięciu burmistrzów w kapeluszach, każdy z workiem
    BUR = (("burmistrz", 762, (122, 63, 47), None), ("gosc_pani", 642, (240, 226, 190), (95, 176, 168)), ("gosc_broda", 526, (150, 100, 62), (232, 147, 74)), ("sasiadka", 412, (196, 88, 66), (95, 176, 168)), ("karczmarz", 296, (92, 78, 70), (222, 98, 90)))
    for i, (kto, x1, kh, ks) in enumerate(BUR):
        c = C[i]
        ch = A.chod(t, (-0.4, x1 - 330), (1.05 + 0.07 * i, x1), krok=8.0)
        zam = A.gladko(A.okno(t, c - 0.35, c - 0.12)) * (1 - A.gladko(A.okno(t, c + 0.25, c + 0.6)))
        rz_ = A.gladko(A.okno(t, c - 0.12, c + 0.04))
        ra = A.puls(t, td + 0.15 + 0.06 * i, 0.15, 0.5, 0.2)
        klucz = W.goly("burmistrz") if kto == "burmistrz" else kto
        szk = K.lalka(st, t, f"burmistrz {i + 1}", klucz, ch["x"], h=318 - 6 * (i % 2), hop=ch["hop"], lean=ch["lean"] + 5 * zam * rz_ - 5 * zam * (1 - rz_), glebia=0.3 - 0.15 * i, lift=10 * ra,
                      przod=(lambda s: ((s["bark_przod"][0] + 26) * (1 - zam) + (s["bark_przod"][0] - 20 + 78 * rz_) * zam, (s["bark_przod"][1] + 88) * (1 - zam) + (s["bark_przod"][1] - 60 - 14 * rz_) * zam)), tyl=10, mina=[(0.0, "neutral"), (c, "zlosc"), (c + 0.5, "neutral"), (td + 0.2, "radosc")])
        q0 = szk["punkt_g"](152, 104)
        W.rz(st, t, f"kapelusz {i + 1}", kowbojski(kh), q0[0], q0[1], w=104, p=szk["p"] + 0.0024, anchor=(0.5, 0.84), rot=szk["rot"] - 3, z=0.1)
        if ks:
            a_, b_ = szk["punkt"](118, 214), szk["punkt"](192, 330)
            W.rz(st, t, f"szarfa {i + 1}", szarfa(ks), a_[0], a_[1], h=(b_[1] - a_[1]) * 1.02, p=szk["p"] + 0.0006, anchor=(0.06, 0.02), rot=szk["rot"])
        hx, hy = szk["przod"]["dlon"]
        lot = (t - c) / 0.48
        if lot <= 0:
            W.rz(st, t, f"worek {i + 1}", worek(), hx, hy, h=66, p=szk["p"] + 0.0028, anchor=(0.5, 0.12), rot=6 * math.sin(t * 8 + i) * (1 - zam))
        elif lot < 1:
            x0, y0 = szk["bark_przod"][0] + 58, szk["bark_przod"][1] - 60
            wys = 60 + 34 * i
            x = x0 + (lej[0] - x0) * lot
            y = y0 + (lej[1] - 10 - y0) * lot - wys * 4 * lot * (1 - lot)
            W.rz(st, t, f"worek {i + 1}", worek(), x, y, h=66 - 14 * lot, p=W.P_LALKI - 0.0045 if lot > 0.8 else W.P_LALKI + 0.012, anchor=(0.5, 0.5), rot=330 * lot)
        for j in range(4):  # monety odpryskują z leja
            q = (t - c - 0.48 - 0.02 * j) / 0.6
            if 0 < q < 1:
                r = KL.random.Random(i * 10 + j)
                W.rz(st, t, "moneta", moneta(), lej[0] + r.uniform(-90, 90) * q, lej[1] - 130 * q + 330 * q * q, h=15, p=W.P_LALKI + 0.004, anchor=(0.5, 0.5), sx=abs(math.cos(q * 14 + j)) * 0.8 + 0.2)
    W.rampa_dluga(st, 640 + 700)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.06, 0.98, 0.9))


@KL.klocek
def moneta(seed=3631):
    return KL.sklej(40, 40, [(KL.E(20, 20, 18, 18), (232, 190, 90), dict(edge=2)), (KL.E(20, 20, 12, 12), (214, 168, 70), dict(edge=1))], seed)
