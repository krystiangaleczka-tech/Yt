"""Sala szpitalna nocą (`szpital`): łóżko, okno z firanką, szafka, zegar i dużo pustej ściany. Scena poważna: bez gagu (`szpital`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, krzywa, math, np

GRANAT_N, POSCIEL, SELEDYN, KSIEZYC = (24, 35, 59), (233, 237, 240), (157, 185, 173), (201, 214, 230)
OX = (300, 170, 500, 430)  # okno


@KL.klocek
def _sciana_s(w=2300, h=1000, seed=1501):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (92, 116, 128), TLO), (KL.R(0, 700, w, h), KL.sh((92, 116, 128), 0.80), dict(kind="gladki", contrast=0.6)), (KL.R(0, 694, w, 706), KL.sh(SELEDYN, 0.9), GL)], seed)
    x0, y0, x1, y1 = OX
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(x0 + 510 - 16, y0 + 300 - 16, x1 + 510 + 16, y1 + 300 + 14), (206, 214, 216), GL2), (KL.R(x0 + 510 - 26, y1 + 312, x1 + 510 + 26, y1 + 328), (222, 228, 228), GL2)], seed + 1), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, y1 + 300)])


@KL.klocek
def _noc(w=300, h=340, seed=1503):
    """Noc za oknem: księżyc i daleki dach z jednym światłem."""
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (34, 50, 84), TLO), (KL.E(w * 0.60, h * 0.30, 34, 34), (236, 240, 236), GL), (KL.E(w * 0.60 - 10, h * 0.28, 7, 6), (214, 220, 220), GL), (KL.P([(0, h * 0.78), (w * 0.4, h * 0.70), (w, h * 0.80), (w, h), (0, h)]), (22, 30, 50), GL), (KL.R(w * 0.24, h * 0.82, w * 0.29, h * 0.87), (246, 214, 132), GL)], seed)


@KL.klocek
def _firana(w=130, h=330, seed=1505):
    im = KL.sklej(w, h, [(KL.P([(4, 2), (w - 4, 2), (w - 14, h - 4), (w * 0.72, h - 12), (w * 0.5, h - 2), (w * 0.28, h - 12), (10, h - 3)]), (222, 230, 236), dict(kind="gladki", edge=1, contrast=0.6))], seed)
    return KL.warstwa(im, lambda d: [d.line([(x, 6), (x + (x - w / 2) * 0.05, h - 10)], fill=(170, 184, 200, 170), width=5) for x in range(18, w - 8, 22)])


@KL.klocek
def _lozko_sz(w=560, h=290, seed=1507):
    """Szpitalne łóżko z boku: metalowa rama, materac, koc seledynowy, poduszka z prawej, karta choroby pod ramą."""
    m = (196, 206, 212)
    par = [(KL.R(20, 92, 32, h - 14), m, GL), (KL.R(w - 34, 20, w - 20, h - 14), m, GL), (KL.E(26, h - 10, 11, 9), (70, 74, 82), GL), (KL.E(w - 27, h - 10, 11, 9), (70, 74, 82), GL), (KL.L([(26, 96), (26, 60), (60, 60)], 9), m, GL), (KL.R(w - 60, 20, w - 14, 32), m, GL), (KL.R(w - 60, 60, w - 20, 70), m, GL),
           (KL.R(18, 150, w - 18, 172), KL.sh(m, 0.8), GL2), (KL.P([(24, 104), (w - 34, 104), (w - 34, 154), (24, 154)]), POSCIEL, dict(edge=2, shade=0.12)), (KL.P([(20, 100), (w * 0.62, 98), (w * 0.60, 186), (w * 0.4, 178), (w * 0.2, 190), (18, 180)]), SELEDYN, dict(edge=2, shade=0.15)), (KL.P([(w * 0.62, 98), (w * 0.68, 98), (w * 0.66, 184), (w * 0.60, 186)]), POSCIEL, GL),
           (KL.M(KL.E(w - 112, 88, 66, 26)), (246, 248, 248), GL2)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _szafka_sz(w=150, h=210, seed=1509):
    k = (206, 214, 212)
    return KL.sklej(w, h, [(KL.R(8, 10, w - 8, h - 14), k, dict(edge=2)), (KL.R(0, 2, w, 18), KL.sh(k, 1.1), GL2), (KL.R(18, 30, w - 18, 74), KL.sh(k, 1.08), GL2), (KL.E(w / 2, 52, 7, 5), (120, 128, 134), GL), (KL.R(18, 86, w - 18, h - 26), KL.sh(k, 1.08), GL2), (KL.E(w - 34, 130, 5, 7), (120, 128, 134), GL), (KL.R(14, h - 14, 26, h - 2), (120, 128, 134), GL), (KL.R(w - 26, h - 14, w - 14, h - 2), (120, 128, 134), GL)], seed)


@KL.klocek
def _szklanka(w=40, h=58, seed=1511):
    im = KL.sklej(w, h, [(KL.P([(4, 3), (w - 4, 3), (w - 8, h - 3), (8, h - 3)]), (190, 210, 222), dict(kind="gladki", edge=1, shade=0.3)), (KL.P([(6, h * 0.42), (w - 6, h * 0.42), (w - 9, h - 5), (9, h - 5)]), (150, 182, 206), GL)], seed)
    return im


@KL.klocek
def _wozek_sz(w=640, h=390, seed=1521):
    """Łóżko na kółkach z boku: rama, materac, wysokie podniesione oparcie z poduszką z lewej, półka na aparat z prawej."""
    m = (196, 206, 212)
    par = [(KL.L([(60, 266), (60, 338)], 12), m, GL), (KL.L([(560, 266), (560, 338)], 12), m, GL), (KL.L([(60, 306), (560, 306)], 9), KL.sh(m, 0.86), GL), (KL.L([(120, 250), (60, 150)], 9), KL.sh(m, 0.8), GL),
           (KL.R(36, 248, 616, 270), KL.sh(m, 0.82), GL2), (KL.L([(606, 260), (606, 174)], 12), m, GL), (KL.R(486, 166, 632, 178), m, GL2),
           (KL.P([(140, 208), (600, 208), (604, 250), (136, 252)]), POSCIEL, dict(edge=2, shade=0.12)), (KL.L([(168, 226), (46, 44)], 46), POSCIEL, dict(edge=2, shade=0.12)),
           (KL.L([(92, 98), (52, 38)], 62), (250, 251, 251), GL2)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _kolko_sz(seed=1523):
    im = KL.sklej(46, 46, [(KL.E(23, 23, 21, 21), (58, 62, 72), dict(kind="gladki", edge=1)), (KL.E(23, 23, 9, 9), (190, 198, 204), GL)], seed)
    ImageDraw.Draw(im).line([(23, 6), (23, 40)], fill=(150, 158, 166, 255), width=3)
    return im


@KL.klocek
def _koc_sz(w=420, h=130, seed=1525):
    """Seledynowy koc na nogach: garb kolan, zwis z boku, biały brzeg prześcieradła."""
    im = KL.sklej(w, h, [(KL.P([(8, 34), (60, 14), (150, 6), (236, 20), (330, 34), (404, 40), (412, 118), (300, 126), (160, 122), (12, 126)]), SELEDYN, dict(edge=2, shade=0.16)),
                         (KL.P([(4, 36), (56, 14), (82, 14), (44, 126), (8, 126)]), (246, 248, 248), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.line(p, fill=KL.sh(SELEDYN, 0.84) + (255,), width=3) for p in ([(150, 26), (170, 110)], [(236, 40), (244, 112)], [(320, 48), (318, 108)])])


@KL.klocek
def _ekg(w=230, h=170, seed=1527):
    """Aparat z taśmą: blaszana skrzynka i okno na papier w kratkę."""
    im = KL.sklej(w, h, [(KL.P([(6, 10), (w - 8, 6), (w - 4, h - 6), (4, h - 4)]), (112, 134, 140), dict(edge=3, shade=0.14)), (KL.R(18, 20, w - 18, 122), (250, 240, 226), dict(kind="gladki", edge=1)),
                         (KL.E(36, 144, 9, 9), (190, 60, 54), GL), (KL.E(64, 144, 9, 9), (226, 232, 230), GL)], seed)
    return KL.warstwa(im, lambda d: [d.line([(x, 22), (x, 120)], fill=(236, 196, 186, 255), width=1) for x in range(28, w - 18, 11)] + [d.line([(20, y), (w - 20, y)], fill=(236, 196, 186, 255), width=1) for y in range(31, 120, 11)])


@KL.klocek
def _glowka_st(seed=1531):
    """Główka stetoskopu: metalowy krążek z jaśniejszą membraną."""
    return KL.sklej(60, 60, [(KL.E(30, 30, 27, 27), (120, 130, 142), dict(kind="gladki", edge=2, shade=0.2)), (KL.E(30, 30, 18, 18), (232, 238, 242), GL2), (KL.E(24, 24, 5, 4), (255, 255, 255), GL)], seed)


def _bicia(pi, ba, T):
    """Chwile uderzeń serca i ich siła: równo, po dotknięciu stetoskopem gęsto i wysoko, potem coraz spokojniej."""
    b, x = [], -2.4
    while x < pi - 0.35:
        b.append((x, 1.0))
        x += 0.74
    b += [(pi + 0.17 * i, (2.3, 1.8, 2.4, 1.9, 2.3, 1.8, 2.1, 1.7)[i % 8]) for i in range(int((ba + 0.25 - pi) / 0.17) + 1)]  # puls ponad cztery razy szybszy
    x = b[-1][0] + 0.45
    while x < T + 0.5:
        b.append((x, max(0.7, 1.2 - 0.25 * (x - ba))))
        x += 0.86
    return b


def cz_szpital():
    pi = sl("szpital", "chest") + 0.02
    return dict(staje=1.08, bierze=1.42, piers=pi, dlon=pi + 0.12, puszcza=koniec_kw("szpital") + 0.35)


def s_szpital(st, w, t, T):
    """Pielęgniarka wwozi Lucasa na łóżku, zdejmuje z szyi stetoskop i przykłada mu go do piersi. Zimny krążek: Lucasowi obie ręce wyskakują w górę, a pisak
    aparatu szaleje; potem ręce opadają i zapis się uspokaja (reżyser 25.12.2026: „niech ona go nie łapie, tylko bada stetoskopem”)."""
    cz = cz_szpital()
    sta, bi, pi, pu = cz["staje"], cz["bierze"], cz["piers"], cz["puszcza"]
    q = A.okno(t, -0.35, sta)
    dx = -640 * (1 - q) ** 2.0                            # łóżko wjeżdża z lewej i hamuje
    ham = math.exp(-5 * (t - sta)) * math.sin((t - sta) * 16) if t > sta else 0.0
    B = 650 + dx + 7 * ham
    e = A.gladko(A.okno(t, pu + 0.3, pu + 1.3))
    kadr(st, t, T, "PO", na=(640 + 0.30 * dx - 34 * A.gladko(A.okno(t, sta, pi)) + 74 * e, 444), ruch_="stoi", pf=P_LALKI, seed=30, drift=0.25,
         mnoznik=A.tor(t, (0, 1.24), (sta, 1.30), (pi - 0.1, 1.42), (pi + 0.4, 1.56), (pu + 0.3, 1.56), (T, 1.50)), wejscie=(0, 0, 0.1), wstrzas=[(sta, 3)])
    u = uk(st, t)
    x0, y0, x1, y1 = OX
    with u.obiekt("noc za oknem", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("noc za oknem", _noc(), rim=0, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, 0.47, w=290, anchor=(0.5, 0.5), shadow=None)
    tlo(st, _sciana_s())
    podloga(st, KL.podloga(2300, 200, "wykladzina", (96, 124, 122)), y=POD_Y)
    st.line([(x0 + 100, y0), (x0 + 100, y1)], P_SC + 0.002, width=7, color=(206, 214, 216), alpha=1.0)
    wiatr = A.puls(t, 0.1, 0.4, 0.3, 1.2)                  # firanki porusza przejeżdżające łóżko, potem ledwo oddychają
    klad(st, "firanka lewa", _firana(), x0 + 2, 142, P_SC + 0.006, h=320, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=2.5 - 7 * wiatr + 0.8 * math.sin(t * 1.1), blur=0)
    klad(st, "firanka prawa", _firana(seed=1506), x1 + 8, 142, P_SC + 0.006, h=320, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=-2 - 8 * wiatr + 0.8 * math.sin(t * 1.1 + 0.7), blur=0)
    st.line([(x0 - 50, 144), (x1 + 50, 144)], P_SC + 0.007, width=6, color=(170, 180, 188), alpha=1.0)
    ZX_, ZY_ = 930, 214
    klad(st, "zegar", KL.zegar_tarcza(110, (120, 130, 138), (226, 232, 230)), ZX_, ZY_, P_SC + 0.004, w=92, rodzaj="dekoracja", anchor=(0.5, 0.5), blur=0)
    sek = math.floor(t + 0.2) + A.ruch(min(1.0, ((t + 0.2) % 1.0) / 0.12), 0.0, 0.25)
    for a, d_, gr, kol in ((-60, 20, 5, (40, 44, 56)), (72, 31, 4, (40, 44, 56)), (sek * 6 - 90 + 200, 34, 2, (170, 60, 56))):
        k = math.radians(a)
        st.line([(ZX_, ZY_), (ZX_ + d_ * math.cos(k), ZY_ + d_ * math.sin(k))], P_SC + 0.005, width=gr, color=kol, alpha=1.0)
    # szafka z jedynym banknotem pod szklanką
    SZX, SZY = 1046, 700 - 152
    klad(st, "szafka", _szafka_sz(), SZX, 700, P_LALKI - 0.012, w=110, rodzaj="mebel", rzad="lalki")
    klad(st, "banknot", banknot(), SZX - 6, SZY + 6, P_LALKI - 0.0118, w=80, anchor=(0.5, 0.6), rot=-3, sy=0.34, cien=(3, 4, 4, 0.4))
    klad(st, "szklanka wody", _szklanka(), SZX + 14, SZY + 4, P_LALKI - 0.0116, h=44, cien=(3, 4, 4, 0.4))
    GORA = 712 - 182                                # wierzch materaca
    # Lucas: leży na podniesionym oparciu przez całe ujęcie; dotyk zimnego krążka wyrzuca mu obie ręce w górę
    lek = A.okno(t, pi, pi + 0.13) ** 0.7 * (1 - A.gladko(A.okno(t, pu, pu + 0.55)))
    drzy = math.sin((t - pi) * 46) * math.exp(-2.2 * max(0.0, t - pi)) * (t > pi)
    HX = B - 58
    lean = -34 + 5 * ham + 7 * lek + 1.2 * drzy + 0.9 * math.sin(t * 2.0) * (1 - lek)
    glowa = 8 + 7 * ham - 13 * lek + 2.5 * drzy

    def l_reka(reka, a0, a1):
        """Prawie prosta ręka obraca się w barku łukiem na zewnątrz, więc dłoń nie przechodzi przed twarzą."""
        def g(s_):
            b, r_, a = s_["bark_" + reka], 0.95 * sum(s_["L"]), math.radians(a0 + (a1 - a0) * lek + 3 * drzy)
            return b[0] + r_ * math.cos(a), b[1] + r_ * math.sin(a)
        return blisko(g, reka)
    L = u.lalka("Lucas", "lucas77p", HX, 372, y=y_siedzi("lucas77p", 372, GORA + 6), flip=1.0, siedzi=True, lean=lean, kiwa=glowa, rece=0.0034,
                przod=l_reka("przod", 42, -76), tyl=l_reka("tyl", 74, 232),
                mina=[(0, "zmeczenie"), (bi + 0.5, "neutral"), (pi, "strach"), (pu + 0.35, "zmeczenie")], wejscie=False)
    PX, PY = L["punkt"](168, 262)                           # miejsce na piersi, do którego trafia krążek
    # pielęgniarka: prowadzi łóżko, odwraca się, bierze krążek stetoskopu z szyi i przykłada go do piersi; ani razu nie chwyta Lucasa
    pod = A.gladko(A.okno(t, sta + 0.1, bi + 0.3))
    bada = A.gladko(A.okno(t, bi + 0.25, pi)) * (1 - A.gladko(A.okno(t, pu + 0.25, pu + 0.85)))
    bierz = A.gladko(A.okno(t, bi - 0.25, bi))
    odsk = A.puls(t, pi + 0.04, 0.08, 0.10, 0.35)
    NX = B + 62 + 4 * pod - 160 * bada + 10 * odsk
    ch = A.chod(t, (-0.4, 0), (sta, 640))
    fl = 1.0 - 2.0 * A.okno(t, sta + 0.04, sta + 0.20)      # idzie przodem w prawo, po zahamowaniu odwraca się do Lucasa
    fl = math.copysign(max(0.08, abs(fl)), fl)

    def n_przod(s_):
        a = (NX + (54 if t < sta else -46), GORA - 36)       # dłoń na poręczy
        g = s_["punkt"](262, 262)                            # krążek wisi na piersi pielęgniarki
        c = (PX + 13, PY - 5)
        x, y = a[0] + (g[0] - a[0]) * bierz, a[1] + (g[1] - a[1]) * bierz
        return x + (c[0] - x) * bada, y + (c[1] - y) * bada - 26 * math.sin(math.pi * bada) * (t < pi)
    N = u.lalka("pielęgniarka", "pielegniarka", NX, 420, y=STOPY - 26, flip=fl, hop=ch["hop"] if t < sta else 0.0, lean=6 * (1 - q) + 15 * bada - 4 * ham - 5 * odsk, rzad="za_meblem", rece=0.0172, przod=blisko(n_przod),
                tyl=blisko(lambda s_: (NX + (30 if t < sta else 62), GORA - 34), "tyl"), lokiec=("dol", "tyl"), mina=[(0, "neutral"), (pi + 0.06, "zdziwienie"), (pu + 0.4, "neutral")], wejscie=False, kiwa=9 * bada)
    # stetoskop: rurka od uszu przez kark do krążka; w spoczynku krążek wisi na jej piersi
    dn = N["przod"]["dlon"]
    wis = N["punkt"](186, 268)
    sx0, sy0 = wis[0] + (dn[0] - wis[0]) * bierz, wis[1] + (dn[1] - wis[1]) * bierz
    sx0, sy0 = sx0 + (PX - sx0) * bada ** 3, sy0 + (PY - sy0) * bada ** 3
    PN = N["p"] + 0.0178
    if abs(fl) > 0.5:
        u1, u2, k1, k2 = N["punkt_g"](120, 138), N["punkt_g"](132, 142), N["punkt"](124, 200), N["punkt"](172, 204)
        zl = N["punkt"](158, 240)
        for a_, b_ in ((u1, k1), (u2, k2)):
            st.line(krzywa(a_, ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2), b_, zl), PN, width=4.2, color=(46, 52, 66), alpha=1.0, z=0.10)
        luz = 1 - bada
        st.line(krzywa(zl, (zl[0] + (sx0 - zl[0]) * 0.3, zl[1] + 34 + 22 * bada), (zl[0] + (sx0 - zl[0]) * 0.75, sy0 + 26 + 10 * luz), (sx0, sy0)), PN, width=5.0, color=(46, 52, 66), alpha=1.0, z=0.11)
        klad(st, "stetoskop", _glowka_st(), sx0, sy0, PN, w=34, anchor=(0.5, 0.5), z=0.13, cien=(2, 3, 3, 0.4))
    klad(st, "łóżko na kółkach", _wozek_sz(), B, 712, P_LALKI - 0.004, w=640, rodzaj="mebel", rzad="lalki", cien=(6, 10, 14, 0.4))
    for i, kx in enumerate((-260, 240)):
        klad(st, f"kółko {i + 1}", _kolko_sz(), B + kx, 688, P_LALKI - 0.0036, w=44, anchor=(0.5, 0.5), rot=dx / 22 * 57.3, cien=(3, 4, 5, 0.4))
    klad(st, "koc", _koc_sz(), HX + 118, GORA + 72, L["p"] + 0.0024, w=350, rodzaj="rzecz", sy=1 + 0.04 * lek + 0.01 * drzy, cien=(3, 5, 6, 0.35))
    # aparat z taśmą na półce przy nogach: pisak rysuje prawdziwy zapis
    EX, EY = B + 262, GORA - 44 + 62
    klad(st, "aparat z taśmą", _ekg(), EX, EY - 60, L["p"] + 0.0030, w=206, rodzaj="rzecz", cien=(6, 8, 9, 0.4))
    sk = 206 / 230
    lx, rx, sy_ = EX - 95 * sk, EX + 82 * sk, EY - 60 - (170 - 74) * sk
    bic = _bicia(pi, pu, T)

    def ek(x):
        v = 0.0
        for c, a in bic:
            d = x - c
            if -0.06 < d < 0.40:
                v += a * (math.exp(-((d - 0.02) / 0.022) ** 2) * 20 - math.exp(-((d - 0.065) / 0.022) ** 2) * 8 + math.exp(-((d - 0.23) / 0.05) ** 2) * 4)
        return min(43.0, max(-22.0, v))
    pkt = [(lx + (rx - lx) * i / 70, sy_ + 12 - ek(t - 1.5 * (1 - i / 70)) * sk) for i in range(71)]
    st.line(pkt, L["p"] + 0.0034, width=3.0, color=(38, 44, 66), alpha=1.0, z=0.05)
    st.line([(rx + 8, sy_ + 58), pkt[-1]], L["p"] + 0.0035, width=4.0, color=(178, 46, 44), alpha=1.0, z=0.06)
    sx_, sy2 = L["punkt"](196, 262)
    st.line(krzywa((EX - 92, EY - 92), (EX - 150, GORA - 60), (HX + 96, GORA - 66), (sx_ + 6, sy2)), L["p"] + 0.0026, width=3.2, color=(64, 70, 84), alpha=1.0, z=0.03)
    swieci(st, EX, sy_, 330, L["p"] + 0.004, alpha=0.12 + 0.16 * lek, barwa=(1.0, 0.92, 0.78))
    swieci(st, HX, 520, 760, P_LALKI + 0.008, alpha=0.14, barwa=(0.72, 0.84, 1.0), sy=0.7)
    rampa(st)
    swiatlo(st, w, t, barwa=(0.90, 0.95, 1.06), dim=1.14, reflektor=(610, 450, P_LALKI, 520, 0.22 + 0.22 * lek))
