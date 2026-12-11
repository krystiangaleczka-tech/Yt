"""Miejsce: loża w barze Denny's przy Berryessa Road, East San Jose — noc 1993 (i dzień 2023) (PLAN_MIEJSC: dennys93).

Paleta: czerwony winyl loży, kremowe kafle z pasem chromu, bursztyn lamp i neonu za oknem. Loża od frontu pod wielkim
oknem na nocny parking, stolik z kawą przed trójką założycieli; po prawej lada z kelnerką. Ujęcia: dennys_trojka,
dennys_nazwa, dennys_wyjscie (Akt I), dennys_tabliczka (Akt IV, ta sama loża w dzień).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "dennys93"
OKNO = (300, 150, 1040, 380)
KREM, WINYL, CHROM = (230, 218, 190), (178, 44, 40), (200, 204, 212)
SIEDZISKO_Y = 604  # siedzisko loży (ława h 260 stoi na podłodze)
STOL_X = 670
H_SERW = 58
# kto gdzie siedzi: x, flip, głębia w rzędzie lalek
MIEJSCA = {"jensen_mlody": (560, 1, 0.0), "malachowsky": (790, -1, 0.0), "priem": (880, -1, -0.6)}


def _sciana(dzien=False):
    return KL.sciana(W.SC_W, W.SC_H, KREM, wzor="kafle", wzor_kolor=(214, 200, 170), gzyms=(-6, (176, 52, 44)),
                     boazeria=(420, (120, 80, 52), "listwy"), cokol=(566, (70, 46, 32)), otwory=[("okno", OKNO)],
                     x0=W.SC_X0, y0=W.SC_Y0, seed=93 + dzien)


@KL.klocek
def oparcie(w=640, h=210, seed=459):
    """Oparcie loży od frontu (za lalkami): winyl z pionowymi przeszyciami, chromowany rant."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), WINYL, dict(edge=2, shade=0.25)), (KL.R(0, 0, w, 12), CHROM, dict(kind="gladki", edge=1))], seed)

    def rys(d):
        for x in range(40, w - 20, 64):
            d.line([(x, 20), (x, h - 6)], fill=(120, 26, 24, 170), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def front_siedziska(w=640, h=112, seed=461):
    """Przód siedziska loży (przed biodrami siedzących): poduszka z winylu i chromowana listwa do podłogi."""
    return KL.sklej(w, h, [(KL.R(0, 0, w, 46), KL.sh(WINYL, 1.15), dict(edge=2, shade=0.2)), (KL.R(0, 46, w, 56), CHROM, dict(kind="gladki", edge=1)),
                           (KL.R(8, 56, w - 8, h), (96, 30, 28), dict(edge=1))], seed)


@KL.klocek
def neon_open(seed=463):
    im = KL.sklej(150, 64, [(KL.R(0, 0, 150, 64), (40, 20, 24), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (75, 33), "OPEN", 34, (255, 90, 80), waga=900))


@KL.klocek
def serwetka(linia1="NVISION", skresl1=False, linia2="", zielona=False, seed=451):
    """Papierowa serwetka postawiona na stoliku: pierwszy pomysł nazwy, pod nim nowa nazwa (zielona na końcu)."""
    w, h = 110, 84  # arkusz; w kadrze serwetka ma H_SERW px wysokości
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (246, 244, 236), dict(kind="gladki", edge=2, contrast=0.4))], seed).copy()

    def rys(d):
        for x in range(6, w - 4, 8):  # tłoczony brzeg serwetki
            d.line([(x, 4), (x + 4, 4)], fill=(210, 206, 196, 200), width=1)
        KL.napis(d, (w / 2, h * 0.32), linia1, 17, (40, 50, 110), waga=800)
        if skresl1:
            d.line([(14, h * 0.34), (w - 14, h * 0.3)], fill=(190, 40, 36, 255), width=3)
        if linia2:
            KL.napis(d, (w / 2, h * 0.68), linia2, 19, (40, 150, 70) if zielona else (40, 50, 110), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def zwitek(seed=453):
    """Zwitek banknotów z gumką."""
    return KL.sklej(46, 22, [(KL.R(0, 0, 46, 22), (120, 160, 100), dict(edge=1)), (KL.R(19, 0, 27, 22), (176, 120, 70), dict(cien=0.2))], seed)


@KL.klocek
def dlugopis(seed=455):
    return KL.sklej(8, 46, [(KL.R(1, 0, 7, 40), (40, 60, 140), dict(edge=1)), (KL.P([(1, 40), (7, 40), (4, 46)]), (220, 220, 210))], seed)


@KL.klocek
def rachunek(seed=457):
    im = KL.sklej(46, 60, [(KL.R(0, 0, 46, 60), (250, 246, 220), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        for y in range(10, 50, 8):
            d.line([(6, y), (40, y)], fill=(120, 120, 130, 200), width=1)
    return KL.warstwa(im, rys)


def scena(st, w, t, dzien=False, lada=False, kubki=("Jensena", "Chrisa")):
    """Loża pod oknem, stolik z kawą, lada z kelnerką po prawej (lada — rzeczy na ladzie: tylko gdy lada w kadrze);
    kubki — które kubki stoją na stoliku (w 2023 Jensen trzyma swój w dłoni)."""
    W.okno(st, OKNO, KL.okno(980, 290, CHROM, szpr=(4, 1)),
           KL.widok(1300, 250 if dzien else 420, "parking", "dzien" if dzien else "noc", seed=21, akcent=(250, 200, 110)))
    if dzien:  # słońce nad parkingiem
        st.put(W.J.glow(), 960, 170, W.P_WIDOK + 0.01, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.35, shadow=None, tint=(1.0, 0.92, 0.7))
    if not dzien:
        st.put(W.J.glow(), 900, 230, W.P_WIDOK + 0.01, w=520, anchor=(0.5, 0.5), mode="add",
               alpha=0.3 + 0.04 * math.sin(t * 11), shadow=None, tint=(1.0, 0.78, 0.3))
    W.sciana(st, _sciana(dzien))
    if not dzien:  # neon OPEN wisi w oknie od środka
        W.deko(st, "neon OPEN", neon_open(), 930, 190, h=56)
        st.put(W.J.glow(), 930, 218, W.P_DEKO + 0.002, w=220, anchor=(0.5, 0.5), mode="add", alpha=0.4 + 0.05 * math.sin(t * 17),
               shadow=None, tint=(1.0, 0.35, 0.3))
    W.podloga(st, KL.podloga(2400, 170, "szachownica", (226, 220, 206), (60, 58, 62), seed=17))
    W.deko(st, "szyld COFFEE", KL.plakat(220, 110, (176, 52, 44), "COFFEE\n24 HOURS", motyw="pasy", akcent=(240, 200, 90), seed=19),
           1420, 120, h=100)
    for x in (670, 1420):
        W.lampa(st, t, x, KL.lampa("stozek", (196, 140, 60)), h=110, y=-20, seed=780 + x, swiatlo_=(1.0, 0.8, 0.5),
                alpha=0.16 if dzien else 0.3, w_swiatla=520)
    W.mebel(st, t, "oparcie loży", "dn_oparcie", (oparcie(), {}), STOL_X, 210, rzad="przy_scianie", y=SIEDZISKO_Y)
    W.mebel(st, t, "siedzisko loży", "dn_front", (front_siedziska(), {}), STOL_X, 112, rzad="przod", glebia=-2.0)
    W.mebel(st, t, "stolik", "dn_stolik", KL.stol(330, 150, blat=(236, 230, 214), nogi=CHROM, styl="kolumna", seed=47), STOL_X, 150,
            rzad="przod")
    # lada pod ścianą po prawej: kelnerka za nią, goście przechodzą przed nią
    W.mebel(st, t, "lada", "dn_lada", KL.lada(560, 150, front=WINYL, blat=(236, 230, 214), chrom=CHROM), 1440, 150,
            rzad="przy_scianie", glebia=3.0)
    if lada:
        W.na_meblu(st, t, "dzbanek na ladzie", KL.dzbanek(80), "lada", 0.85, 66)
    if "Jensena" in kubki:
        W.na_meblu(st, t, "kubek Jensena", KL.kubek(40, para_=False), "stolik", 0.12, 40)
    if "Chrisa" in kubki:
        W.na_meblu(st, t, "kubek Chrisa", KL.kubek(40, para_=False, seed=117), "stolik", 0.92, 40)
    W.na_meblu(st, t, "dzbanek", KL.dzbanek(70), "stolik", 0.8, 56)
    if not dzien:
        u = K.uk(st, t)
        for fu, sd in ((0.12, 41), (0.92, 43)):  # para z kubków (dzbanek przed twarzą Chrisa bez pary)
            x, y = u.powierzchnia("stolik", "blat", fu)
            W.SW.para(st, t, x, y - (70 if fu == 0.8 else 42), W.P_PRZOD + 0.01, n=4, wys=70, szer=12, seed=sd, h=16)
    W.rampa(st)


def serwetka_na_stole(st, t, img):
    x, y = K.uk(st, t).powierzchnia("stolik", "blat", 0.44)
    W.rzecz(st, t, "serwetka", img, x, y, H_SERW, W.P_LALKI - 0.002)  # za dłonią lalki: pióro pisze po wierzchu
    return x, y


def trojka(st, t, **kw):
    """Trójka przy stoliku (siedzą); kw[klucz] — dodatkowe parametry lalki; zwraca szkielety."""
    out = {}
    for key, (x, fl, gl) in MIEJSCA.items():
        a = dict(x=x, flip=fl, glebia=gl, przod=8, tyl=8, y=W.y_siedzi(key, 312, SIEDZISKO_Y), siedzi=True)
        a.update(kw.get(key, {}))
        out[key] = K.lalka(st, t, key, key, **a)
    return out


STOS = (0.6, 0.66, 0.63)  # zwitki na stosie (ułamek blatu): Jensen, Chris, Curtis


def stos(st, t, n):
    """n zwitków banknotów na stosie po stronie Chrisa (rysowane po serwetce: leżą przed nią)."""
    u = K.uk(st, t)
    for i in range(n):
        x, y = u.powierzchnia("stolik", "blat", STOS[i])
        W.rzecz(st, t, f"zwitek {i}", zwitek(), x, y - 2 - 9 * (i == 2), 21, W.P_LALKI - 0.0015)


def s_dennys_trojka(st, w, t, T):
    """PŚ → Z: para z kawy, trzy podpisy na imiona — każdy wspólnik na swoje imię kiwa głową i unosi zwitek banknotów;
    na „pooled” Jensen i Curtis rzucają zwitki banknotów na stos,
    Chris kładzie swój; kamera najeżdża na stos $40,000."""
    tj, tc, tcu, tp, tf = (sl("dennys_trojka", s) for s in ("Jensen", "Chris", "Curtis", "pooled", "forty"))
    A.kadr(st, t, T, "PS", na=(690, 460), do=(690, 520), typ_do="Z", ruch_="przejazd", od=tp - 0.1, przez=min(1.4, T - tp), pf=0.81, seed=31)
    # (kto, chwila puszczenia/położenia, rzut?)
    ruchy = (("jensen_mlody", tp + 0.05, True), ("malachowsky", tp + 0.4, False), ("priem", tp + 0.55, True))
    lezy = sum(1 for _, t0, rz in ruchy if t >= t0 + (0.4 if rz else 0.0))
    scena(st, w, t)
    serwetka_na_stole(st, t, serwetka())
    stos(st, t, lezy)
    u = K.uk(st, t)
    cel_m = lambda szk: (u.powierzchnia("stolik", "blat", STOS[1])[0], u.powierzchnia("stolik", "blat", STOS[1])[1] - 16)
    zamach = lambda t0: 30 + 60 * A.puls(t, t0 - 0.25, 0.25, 0.05, 0.35)
    imie = lambda t0: A.puls(t, t0 - 0.05, 0.2, 0.35, 0.3)  # noqa: E731  reakcja na swoje imię: skinienie i zwitek w górę
    szk = trojka(st, t, **{
        "jensen_mlody": dict(przod=zamach(tp + 0.05) + 30 * imie(tj), kiwa=6 * imie(tj), lean=6 * A.puls(t, tp - 0.2, 0.25, 0.1, 0.4),
                             mina=[(0.0, "neutral"), (tf, "radosc")], mowi=[(0.1, 1.0)]),
        "malachowsky": dict(kiwa=6 * imie(tc), lean=-8 * A.puls(t, tp, 0.3, 0.3, 0.4), przod=A.siega(cel_m, t, tp, tp + 0.4, tp + 0.55, tp + 0.95, kat0=30),
                            mina=[(0.0, "neutral"), (tf + 0.1, "radosc")], mowi=[(1.1, 2.0)]),
        "priem": dict(przod=zamach(tp + 0.55) + 30 * imie(tcu), kiwa=6 * imie(tcu), mina=[(0.0, "neutral"), (tf + 0.2, "radosc")], mowi=[(2.2, 2.9)])})
    for key, (txt, t0, x, y) in {"jensen_mlody": ("JENSEN HUANG", tj, 440, 300), "malachowsky": ("CHRIS MALACHOWSKY", tc, 800, 250),
                                  "priem": ("CURTIS PRIEM", tcu, 960, 340)}.items():
        W.podpis(st, t, txt, x, y, t0=t0, trwanie=1.2)
    for i, (key, t0, rz) in enumerate(ruchy):
        if szk[key] is None:
            continue
        if t < t0:
            W.w_dloni(st, t, f"zwitek {key}", zwitek(), szk[key], (0.5, 0.5), 21)
        elif rz and t < t0 + 0.4:  # zwitek leci łukiem na stos
            x0, y0 = szk[key]["przod"]["dlon"]
            x1, y1 = u.powierzchnia("stolik", "blat", STOS[i])
            k = A.gladko(A.okno(t, t0, t0 + 0.4))
            W.rzecz(st, t, f"zwitek {key} w locie", zwitek(), x0 + (x1 - x0) * k,
                    y0 + (y1 - 2 - 9 * (i == 2) - y0) * k - (50 if i == 0 else 16) * math.sin(math.pi * k), 21, W.P_LALKI - 0.0015,
                    rot=szk[key]["flip"] * 300 * k)
    W.okrzyk(st, t, "$40,000", 672, 392, tf + 0.1, trwanie=T - tf, styl="zielony")
    W.swiatlo(st, w, t, extra=(1.04, 0.98, 0.9))


def s_dennys_nazwa(st, w, t, T):
    """D: od pierwszej klatki Jensen skreśla na serwetce NVISION (kamera idzie za piórem), na „invidia” dopisuje INVIDIA, skreśla pierwsze I (NVIDIA);
    na „green” litery zielenieją."""
    t_inv, t_turn, t_green = sl("dennys_nazwa", "invidia"), sl("dennys_nazwa", "turning"), sl("dennys_nazwa", "green")
    A.kadr(st, t, T, "D", na=(670, 500), ruch_="dojazd", pf=0.81, seed=32, wejscie=(-40, -12, 0.8))
    scena(st, w, t)
    t_s0, t_s1 = 0.0, 0.6  # skreślenie NVISION
    t_w0, t_w1 = t_inv - 0.1, t_inv + 0.35  # INVIDIA
    t_i0, t_i1 = t_turn - 0.05, t_turn + 0.2  # skreślenie I
    n_lit = int(7 * A.okno(t, t_w0, t_w1))
    if t < t_s1:
        img = serwetka()
    elif t < t_w0:
        img = serwetka(skresl1=True)
    elif t < t_i1:
        img = serwetka(skresl1=True, linia2="INVIDIA"[:max(1, n_lit)])
    else:
        img = serwetka(skresl1=True, linia2="NVIDIA", zielona=t >= t_green)
    sx, sy = serwetka_na_stole(st, t, img)
    stos(st, t, 3)
    top, hs, ws = sy - H_SERW, H_SERW, H_SERW * 110 / 84
    if t_i0 <= t < t_i1 + 0.4:  # skreślone I zostaje chwilę, zanim napis przeskoczy na NVIDIA
        k = A.okno(t, t_i0, t_i1)
        st.line([(sx - ws * 0.31, top + hs * 0.7), (sx - ws * 0.31 + ws * 0.11 * k, top + hs * 0.64)], W.P_LALKI - 0.0015, width=3, color=(190, 40, 36))
    if t >= t_green:
        st.put(W.J.glow(), sx, top + hs * 0.68, W.P_LALKI - 0.001, w=150, anchor=(0.5, 0.5), mode="add",
               alpha=0.5 * A.gladko(A.okno(t, t_green, t_green + 0.3)), shadow=None, tint=(0.45, 1.0, 0.55))
    # pióro: gdzie jest czubek w tej chwili
    if t < t_s1:
        k = A.gladko(A.okno(t, t_s0, t_s1))
        pen = (sx - ws * 0.36 + ws * 0.72 * k, top + hs * (0.34 - 0.04 * k))
    elif t < t_i1:
        k = A.okno(t, t_w0, t_w1)
        pen = (sx - ws * 0.33 + ws * 0.66 * k, top + hs * 0.68 + 2 * math.sin(t * 40)) if t >= t_w0 else (sx - ws * 0.33, top + hs * 0.68)
        if t >= t_i0:
            pen = (sx - ws * 0.31 + ws * 0.11 * A.okno(t, t_i0, t_i1), top + hs * 0.67)
    else:
        pen = (sx - ws * 0.2, top + hs * 0.9)
    reka = A.siega(pen, t, -0.3, -0.05, t_i1 + 0.05, t_i1 + 0.4, kat0=20)
    szk = trojka(st, t, jensen_mlody=dict(przod=reka, lean=10 * (1 - A.gladko(A.okno(t, t_i1, t_i1 + 0.4))), mina=[(0.0, "neutral"), (t_green, "radosc")], kiwa=6),
                 malachowsky=dict(kiwa=8 * A.puls(t, t_inv, 0.2, 0.4, 0.3)), priem=dict(mina=[(0.0, "neutral"), (t_green, "radosc")]))
    if szk["jensen_mlody"] is not None:
        W.w_dloni(st, t, "długopis", dlugopis(), szk["jensen_mlody"], (0.5, 0.95), 34, rot=-25, napis=False)
    W.swiatlo(st, w, t, extra=(1.04, 0.98, 0.9))


def s_dennys_wyjscie(st, w, t, T):
    """PŚ, kamera za trójką (wchodzi w ruchu w prawo, w stronę wyjścia), trójka od pierwszej klatki pochyla się nad
    stolikiem jak do skoku; na „quit” wstają i wybiegają w prawo (Jensen z serwetką); na „build” kelnerka odwraca się
    do pustego stolika — zdziwienie, rachunek, CHECK?!"""
    t_quit, t_build = sl("dennys_wyjscie", "quit"), sl("dennys_wyjscie", "build")
    A.kadr(st, t, T, "PS", na=(700, 460), do=(1300, 440), ruch_="panorama", od=t_quit + 0.2, przez=1.9, pf=0.81, seed=33,
           wejscie=(-110, 0, 1.0))
    scena(st, w, t, lada=True)
    if t < t_quit:
        serwetka_na_stole(st, t, serwetka(skresl1=True, linia2="NVIDIA", zielona=True))
    stos(st, t, 3)
    trasy = {"priem": (0.0, 2200), "malachowsky": (0.12, 2100), "jensen_mlody": (0.28, 2000)}
    szk = {}
    for key, (x, fl, gl) in MIEJSCA.items():
        opoz, x_kon = trasy[key]
        t0 = t_quit + opoz
        ch = A.chod(t, (t0 + 0.3, x), (t0 + 2.6, x_kon), krok=9, pochyl=4)
        ch["lean"] = ch.get("lean", 0) + 7 * A.ruch(A.okno(t, -0.1 + opoz, 0.45 + opoz), 0.0, 0.1) * (1 - A.okno(t, t0, t0 + 0.3))
        szk[key] = K.lalka(st, t, key, key, flip=fl if t < t0 + 0.25 else 1, glebia=gl, przod=20 + 30 * A.okno(t, t0, t0 + 0.4),
                           tyl=8, mina=[(0.0, "neutral"), (t0, "radosc")], **ch, **W.wstaje(key, t, t0, SIEDZISKO_Y))
    if t >= t_quit and szk["jensen_mlody"] is not None:
        W.w_dloni(st, t, "serwetka w dłoni", serwetka(skresl1=True, linia2="NVIDIA", zielona=True), szk["jensen_mlody"], (0.3, 0.6), 56,
                  reka="przod")
    zwrot = A.zwrot(t, t_build, 1, -1, 0.25)
    kel = K.lalka(st, t, "kelnerka", "kelnerka", 1430, rzad="przy_scianie", glebia=-2.0, flip=zwrot, przod=A.wskazuje(t, t_build + 0.2, None, kat=70, kat0=12, drgnie=False),
                  tyl=10, mina=[(0.0, "neutral"), (t_build + 0.15, "zdziwienie")])
    if kel is not None:
        W.w_dloni(st, t, "rachunek", rachunek(), kel, (0.5, 0.85), 44, reka="przod")
    W.okrzyk(st, t, "CHECK?!", 1430, 330, t_build + 0.35, trwanie=T - t_build - 0.3)
    W.swiatlo(st, w, t, extra=(1.04, 0.98, 0.9))


# ---------- ta sama loża w dzień, 2023 (dennys_tabliczka) ----------
TABLICZKA = (190, 236)  # środek mosiężnej tabliczki na ścianie nad lewym rogiem loży (kadr)
TABLICZKA_W = 230
SRUBY = ((-100, -54), (100, -54), (-100, 54), (100, 54))  # śruby w rogach (od środka, kadr)


@KL.klocek
def tabliczka_mosiezna(seed=465):
    """Mosiężna tabliczka (arkusz 230 × 140): ciemniejsza ramka, grawer THE BOOTH THAT LAUNCHED A $1 TRILLION
    COMPANY, otwory na śruby w rogach."""
    w, h = 230, 140
    mos, ciem = (206, 168, 88), (120, 92, 44)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), KL.sh(mos, 0.8), dict(edge=2)), (KL.R(6, 6, w - 6, h - 6), mos, dict(kind="gladki", contrast=0.3))], seed)

    def rys(d):
        for i, linia in enumerate(("THE BOOTH", "THAT LAUNCHED", "A $1 TRILLION", "COMPANY")):
            KL.napis(d, (w / 2, 30 + i * 27), linia, 21, ciem, waga=900)
        for sx, sy in ((14, 14), (w - 14, 14), (14, h - 14), (w - 14, h - 14)):
            d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=(90, 70, 36, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def sruba(seed=467):
    return KL.sklej(14, 14, [(KL.E(7, 7, 7, 7), (180, 184, 190), dict(edge=1)), (KL.R(2, 6, 12, 8), (90, 92, 96))], seed)


def s_dennys_tabliczka(st, w, t, T):
    """PP dojazd: ta sama loża w dzień, SAN JOSE, 2023; Jensen siedzi w swoim miejscu z 1993 z parującym kubkiem; od
    pierwszej klatki z góry na nitkach zjeżdża mosiężna tabliczka i kołysze się nad lewym rogiem loży; na „bolted” dosiada
    do ściany, cztery śruby wskakują z kliknięciem, nitki odjeżdżają; na „above” Jensen podnosi wzrok; na „booth” wznosi
    kubek w toaście i się uśmiecha."""
    t_bo, t_ab, t_bt = (sl("dennys_tabliczka", s_) for s_ in ("bolted", "above", "booth"))
    A.kadr(st, t, T, "PP", na=(520, 390), ruch_="dojazd", seed=119)
    scena(st, w, t, dzien=True, kubki=())
    # tabliczka: zjazd na nitkach, śruby, nitki odjeżdżają w górę
    tx, ty = TABLICZKA
    # zjeżdża szybko od pierwszej klatki, zawisa nad lożą, na „bolted” dosiada do ściany
    y = -120 + (ty - 60 + 120) * A.ruch(A.okno(t, 0.05, 0.5), 0.0, 0.06) + 60 * A.gladko(A.okno(t, t_bo - 0.5, t_bo))
    y += 4 * math.sin(t * 3.1) * (1 - A.okno(t, t_bo - 0.5, t_bo))  # kołysze się na nitkach
    p_t = W.P_DEKO + 0.004
    if t >= 0.05:
        st.put(KL.spr("tabliczka Denny's", tabliczka_mosiezna()), tx, y, p_t, w=TABLICZKA_W, anchor=(0.5, 0.5), shadow=(3, 5, 6, 0.45))
        odjazd = A.gladko(A.okno(t, t_bo + 0.7, t_bo + 1.1))
        if odjazd < 1:
            for dx in (-90, 90):
                y_kon = y - 70 - (y - 70 + 40) * odjazd
                st.line([(tx + dx, -40), (tx + dx, y_kon)], p_t + 0.001, width=2, color=(70, 60, 50), alpha=0.9)
        for i, (dx, dy) in enumerate(SRUBY):
            t_s = t_bo + 0.08 + 0.12 * i
            if t >= t_s:
                k = A.puls(t, t_s, 0.04, 0.02, 0.12)
                st.put(KL.spr("śruba", sruba()), tx + dx * TABLICZKA_W / 230, ty + dy, p_t + 0.002, h=10 + 4 * k, anchor=(0.5, 0.5),
                       rot=90 * A.okno(t, t_s, t_s + 0.1), shadow=(1, 1, 1, 0.4))
        st.put(W.J.glow(), tx, ty, p_t + 0.003, w=380, anchor=(0.5, 0.5), mode="add",
               alpha=0.45 * A.puls(t, t_bo + 0.6, 0.1, 0.2, 0.5) + 0.35 * A.puls(t, t_bt, 0.1, 0.3, 0.6), shadow=None, tint=(1.0, 0.85, 0.5))
    # Jensen w swoim miejscu z 1993, przodem do tabliczki; kubek w przedniej dłoni
    x_j = MIEJSCA["jensen_mlody"][0]
    toast = A.gladko(A.okno(t, t_bt - 0.25, t_bt + 0.1)) * (1 - A.gladko(A.okno(t, t_bt + 1.6, t_bt + 2.0)))
    przy_piersi = lambda s: (s["bark_przod"][0] + 40 * s["flip"], s["bark_przod"][1] + 40)  # noqa: E731
    w_gore = lambda s: (s["bark_przod"][0] + 70 * s["flip"], s["bark_przod"][1] - 62)  # noqa: E731

    def pj(s, q=toast):
        a, b = przy_piersi(s), w_gore(s)
        return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    patrzy = A.gladko(A.okno(t, t_ab - 0.2, t_ab + 0.15))
    jen = K.lalka(st, t, "jensen", "jensen", x_j, flip=-1, przod=pj, tyl=8, y=W.y_siedzi("jensen", 312, SIEDZISKO_Y), siedzi=True,
                  kiwa=-7 * patrzy + 3 * A.puls(t, t_bt, 0.1, 0.2, 0.3), mina=[(0.0, "neutral"), (t_ab + 0.2, "zdziwienie"), (t_bt, "radosc")])
    if jen is not None:
        hx, hy = W.w_dloni(st, t, "kubek Jensena", KL.kubek(40, para_=False), jen, (0.3, 0.55), 40, napis=False)
        if toast < 0.3:
            W.SW.para(st, t, hx - 4, hy - 30, jen["p"] + 0.003, n=4, wys=60, szer=10, seed=41, h=14)
    W.zawieszka_czas(st, t, "SAN JOSE, 2023", t0=0.15, trwanie=2.0, x=860, y=120)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.0, 0.94))
