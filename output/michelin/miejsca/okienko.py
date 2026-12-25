"""Urząd przewodnika: okienko z kolejką, stół za okienkiem i ta sama sala jako lokal wyborczy. Przycisk do papierów to opona wielkości biurka."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl


def urzad(st, t, sciana=(239, 235, 226), akcent=(79, 118, 128), ciemno=False, seed=2701):
    W.wnetrze(st, sciana, wzor="gladka", gzyms=(-20, akcent), cokol=(566, KL.sh(akcent, 0.8)), boaz=(478, KL.mix(sciana, akcent, 0.5), "plyciny"), podl=("wykladzina", KL.mix(akcent, (150, 150, 140), 0.55)), seed=seed)


@KL.klocek
def okienko(napis="CUSTOMERS", rama=(201, 138, 58), akcent=(79, 118, 128), seed=2703):
    """Okienko urzędu w ścianie: rama, łukowaty otwór (wycięty) i tabliczka nad nim."""
    w, h = 330, 330
    im = KL.sklej(w, h, [(KL.R(4, 4, w - 4, h - 4), rama, dict(edge=3)), (KL.R(20, 16, w - 20, 74), (246, 240, 224), dict(edge=1)), (KL.R(4, h - 34, w - 4, h - 4), KL.sh(rama, 0.8), dict(edge=2))], seed)
    a = KL.np.asarray(im.getchannel("A")).copy()
    a[92:h - 36, 30:w - 30] = 0
    im.putalpha(KL.Image.fromarray(a))
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 45), napis, 36, akcent, waga=900))


@KL.klocek
def segregatory(n=12, kolor=(79, 118, 128), seed=2705):
    w, h = 26 * n + 10, 110
    r = KL.random.Random(seed)
    parts = [(KL.R(0, h - 12, w, h), (176, 150, 110), dict(edge=1))]
    for i in range(n):
        parts += [(KL.R(6 + i * 26, 10 + r.uniform(0, 10), 29 + i * 26, h - 12), KL.sh(kolor, r.uniform(0.84, 1.16)), dict(edge=1)), (KL.R(11 + i * 26, 40, 24 + i * 26, 66), (244, 238, 222), dict(cien=0.1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def strona_brasa(wyciete=False, postep=0, seed=2707):
    """Strona Brasa w przewodniku: domek ze szkła i kamienia, linie tekstu; postep 0–12 — ile z obrysu domku już przecięto; wyciete — dziura po domku."""
    w, h = 300, 380
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (250, 246, 234), dict(edge=2, kind="gladki"))], seed)
    ob = obrys_domku()

    def rys(d):
        KL.napis(d, (w / 2, 42), "BRAS", 40, (52, 44, 40), waga=900)
        for i in range(3):
            d.polygon([(x, y) for x, y in RZ.pts_gwiazdy(w / 2 + (i - 1) * 44, 88, 17)], fill=(214, 164, 60, 255))
        for i in range(5):
            d.rectangle([40, 292 + i * 15, w - 40 - (i % 3) * 30, 297 + i * 15], fill=(176, 168, 152, 255))
        if not wyciete:
            for i, (a, b) in enumerate(zip(ob, ob[1:] + ob[:1])):
                n = 12
                for j in range(n):
                    if j % 2 == 0:
                        p0, p1 = (a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n), (a[0] + (b[0] - a[0]) * (j + 1) / n, a[1] + (b[1] - a[1]) * (j + 1) / n)
                        d.line([p0, p1], fill=(192, 57, 43, 255), width=3)
    im = KL.warstwa(im, rys)
    if wyciete:
        m = KL.Image.new("L", im.size, 0)
        KL.ImageDraw.Draw(m).polygon(ob, fill=255)
        a = KL.np.asarray(im.getchannel("A")).copy()
        a[KL.np.asarray(m) > 0] = 0
        im.putalpha(KL.Image.fromarray(a))
    else:
        im.alpha_composite(domek_wyciety(), (0, 0))
    return im


def obrys_domku():
    return [(60, 268), (60, 176), (44, 176), (150, 116), (256, 176), (240, 176), (240, 268)]


@KL.klocek
def domek_wyciety(seed=2709):
    """Wycięty z papieru domek (na arkuszu strony, żeby pasował do dziury)."""
    w, h = 300, 380
    return KL.sklej(w, h, [(KL.P(obrys_domku()), (232, 226, 206), dict(edge=2)), (KL.P([(44, 176), (150, 116), (256, 176)]), (120, 112, 104), dict(edge=1)), (KL.R(84, 196, 146, 240), (246, 206, 126), dict(edge=1)), (KL.R(158, 196, 218, 240), (246, 206, 126), dict(edge=1)), (KL.R(62, 246, 238, 266), (150, 142, 130), dict(edge=1))], seed)


def opona_przycisk(st, t, x, y, w, p, nazwa="opona przycisk"):
    W.rz(st, t, nazwa, RZ.opona_lezy(360, 150), x, y, w=w, p=p)


# ---------- 41 ----------

def s_list_klienci(st, w, t, T):
    tr, tc = sl("list_klienci", "restaurateurs"), sl("list_klienci", "customers")
    A.kadr(st, t, T, "PB", na=(650, 420), ruch_="dojazd", seed=41, wejscie=(40, 0, 0.8))
    urzad(st, t)
    for i, x in enumerate((180, 1010)):
        W.deko(st, f"segregatory {i + 1}", segregatory(seed=2705 + i), x, 150, h=100, napisy=False)
        W.deko(st, f"segregatory dolne {i + 1}", segregatory(seed=2711 + i, kolor=(201, 138, 58)), x + 12, 290, h=100, napisy=False)
    # okienko: za nim urzędnik, przed nim lada z oponą-przyciskiem
    ox, oy, ow = 850, 192, 330
    st.put(KL.spr("biuro za okienkiem", KL.wnetrze_za_oknem(280, 230, (226, 214, 184), seed=2713)), ox, oy + 84, W.P_SC + 0.002, w=290, anchor=(0.5, 0.0), shadow=None)
    K.RZEDY["w_okienku"] = W.P_SC + 0.005
    od = A.gladko(A.okno(t, tr - 0.1, tr + 0.5))
    wsk = A.gladko(A.okno(t, tc - 0.2, tc + 0.12))
    xb, hb = 600, 380
    pt = (734, 452)  # gdzie oddaje stronę
    kr = 9 * math.sin(t * 5.4) * (1 - A.okno(t, tr, tr + 0.4))
    szu = K.lalka(st, t, "urzędnik", "urzednik", ox + 8, h=330, y=oy + 300 + 118, flip=-1, rzad="w_okienku", lean=-7 - 3 * od, przod=(lambda s: ((s["bark_przod"][0] - 52) + (pt[0] + 36 - s["bark_przod"][0] + 52) * od * (1 - wsk) - 34 * wsk, (s["bark_przod"][1] + 52) + (pt[1] + 4 - s["bark_przod"][1] - 52) * od * (1 - wsk) - 64 * wsk)), tyl=24, kiwa=kr, mina=[(0.0, "zlosc"), (tr, "neutral"), (tc, "radosc")])
    W.rz(st, t, "płyta pod okienkiem", W.skl(330, 160, [(KL.R(3, 0, 327, 158), (178, 122, 54), dict(edge=2)), (KL.R(26, 26, 304, 134), (190, 132, 62), dict(edge=1))], 2717), ox, oy + 318, w=ow, p=W.P_SC + 0.007, anchor=(0.5, 0.0), rodzaj="dekoracja")
    W.rz(st, t, "okienko urzędu", okienko(), ox, oy, w=ow, p=W.P_SC + 0.008, anchor=(0.5, 0.0), rodzaj="dekoracja", napisy=True)
    W.rz(st, t, "lada", KL.lada(620, 190, (201, 138, 58), (239, 235, 226), (180, 150, 100), seed=2715)[0], 1000, 704, w=560, p=W.P_LALKI - 0.02, rodzaj="mebel")
    opona_przycisk(st, t, 1006, 540, 230, W.P_LALKI - 0.018)
    # Bras przy okienku, za nim kolejka w rękawiczkach
    we = A.gladko(A.okno(t, tr + 0.3, tr + 0.75))
    ob = t > tc + 0.12
    szb = K.lalka(st, t, "Bras", "bras", xb, h=hb, flip=1 if not ob else -1, przod=(lambda s: (s["bark_przod"][0] + 40 + (pt[0] - 40 - s["bark_przod"][0] - 40) * we, s["bark_przod"][1] + 88 + (pt[1] + 16 - s["bark_przod"][1] - 88) * we)) if not ob else (lambda s: (s["bark_przod"][0] - 50, s["bark_przod"][1] + 76)), tyl=16, kiwa=6 * math.sin(t * 2), mina=[(0.0, "zlosc"), (tr + 0.4, "zdziwienie")])
    # strona: najpierw u urzędnika w okienku, potem w dłoni Brasa
    hu, hbr = szu["przod"]["dlon"], szb["przod"]["dlon"]
    m = A.gladko(A.okno(t, tr + 0.55, tr + 0.75))
    sx_, sy_ = hu[0] - 10 + (hbr[0] + (14 if not ob else -14) - hu[0] + 10) * m, hu[1] + (hbr[1] - hu[1]) * m
    W.rz(st, t, "strona Brasa", strona_brasa(), sx_, sy_ + 4, h=122, p=(W.P_SC + 0.0085 + (W.P_LALKI + 0.004 - W.P_SC - 0.0085) * A.okno(t, tr, tr + 0.3)), anchor=(0.5, 0.62), rot=-5 + kr * 0.4)
    from garaz import rekawica
    ahem = A.puls(t, tc, 0.12, 1.0, 0.3)
    for i, (kto, x, h) in enumerate((("kierowca", 432, 372), ("gosc_mlody", 306, 360), ("gosc_pani", 186, 350))):
        mach = 24 * math.sin(t * 11 + i * 1.3) * ahem
        szk = K.lalka(st, t, f"kolejka {i + 1}", kto, x, h=h, przod=(lambda s: (s["bark_przod"][0] + 30 + mach * 0.8, s["bark_przod"][1] + 70 - 148 * ahem)), tyl=14, lean=2 * math.sin(t * 2.2 + i), glebia=-0.3 - 0.2 * i, mina=[(0.0, "neutral"), (tc, "radosc")])
        for r in ("przod", "tyl"):
            hx, hy = szk[r]["dlon"]
            W.rz(st, t, f"rękawica {i + 1} {r}", rekawica(), hx, hy + (3 if r == "tyl" or ahem < 0.5 else -3), h=36, p=szk["p"] + 0.0024, anchor=(0.5, 0.5), rot=(180 if r == "tyl" or ahem < 0.5 else 0) + mach * 0.5)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.0, 1.0, 0.99))


# ---------- 43 ----------

def s_wol_tak(st, w, t, T):
    tg, tl = sl("wol_tak", "gave"), sl("wol_tak", "left")
    A.kadr(st, t, T, "Z", na=(640, 418), ruch_="dojazd", seed=43, wejscie=(-30, 0, 0.7), wstrzas=[(tl + 1.1, 4)])
    W.wnetrze(st, (150, 116, 78), wzor="panele", wzor_kolor=(138, 106, 70), gzyms=(-20, (108, 82, 58)), boaz=(480, (120, 90, 62), "plyciny"), podl=("deski", (130, 98, 68)), seed=2721)
    W.deko(st, "segregatory", segregatory(14), 350, 140, h=110, napisy=False)
    W.deko(st, "tył okienka", KL.rama(210, 200, (201, 138, 58), "plakat", (176, 160, 130), "", seed=2723), 930, 120, h=210, napisy=False)
    W.lampa(st, t, 640, KL.lampa("klosz", (79, 118, 128)), h=100, y=-10, alpha=0.4, w_swiatla=600)
    yb = 580
    W.rz(st, t, "stół urzędnika", front(), 640, yb - 12, w=900, p=W.P_PRZOD, anchor=(0.5, 0.0), rodzaj="mebel", crop=False)
    p = W.P_LALKI - 0.006
    pb = W.P_PRZOD + 0.003
    opona_przycisk(st, t, 566, yb - 8, 270, p)
    # strona stoi oparta na oponie; nożyczki kończą obrys domku
    sx_, sy_ = 566, yb - 92
    H = 268
    k = H / 380
    wyc = t >= tg + 0.04
    drz = 2 * math.sin(t * 22) * (t < tg)
    W.rz(st, t, "strona", strona_brasa(wyciete=wyc), sx_, sy_, h=H, p=p + 0.001, anchor=(0.5, 1.0), rot=drz * 0.3, crop=False)
    g = lambda u, v: (sx_ + (u - 150) * k, sy_ + (v - 380) * k)  # noqa: E731
    ob = obrys_domku()
    ob = (ob[3:] + ob[:4])[::-1]
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(ob, ob[1:])]
    s_ = sum(L) * (0.42 + 0.58 * W.clamp(t / tg) ** 0.9)
    ciete = [ob[0]]
    for (a, b), l in zip(zip(ob, ob[1:]), L):
        if s_ <= 0:
            break
        f = min(1.0, s_ / l)
        ciete.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
        s_ -= l
    if not wyc:
        W.nitka(st, t, "nacięcie", [g(*q) for q in ciete], p + 0.0014, width=4.5, color=(70, 54, 44), alpha=1.0)
    ost = g(*ciete[-1])
    # urzędnik z prawej: tnie, potem unosi wycięty domek i upuszcza go na blat
    odj = A.gladko(A.okno(t, tg + 0.12, tg + 0.45))
    un = A.gladko(A.okno(t, tl - 0.55, tl + 0.1))
    spad = tl + 0.85
    ota = A.gladko(A.okno(t, spad - 0.02, spad + 0.12))
    xu = 772
    noz = (ost[0] + 66, ost[1] + 13)
    dom0 = g(150, 200)
    dom1 = (dom0[0] + 88, dom0[1] - 66)
    dk = (dom0[0] + (dom1[0] - dom0[0]) * un, dom0[1] + (dom1[1] - dom0[1]) * un)
    chw = A.gladko(A.okno(t, tl - 0.85, tl - 0.55))
    def reka(s):  # noqa: E306
        sp = (s["bark_przod"][0] - 34, s["bark_przod"][1] + 104)
        a = (noz[0] + (sp[0] - noz[0]) * odj, noz[1] + (sp[1] - noz[1]) * odj)
        q = (dk[0] + 62, dk[1] - 4)
        a = (a[0] + (q[0] - a[0]) * chw, a[1] + (q[1] - a[1]) * chw)
        z = A.gladko(A.okno(t, spad + 0.1, spad + 0.5))
        return a[0] + (sp[0] - a[0]) * z, a[1] + (sp[1] - 40 - a[1]) * z
    szk = K.lalka(st, t, "urzędnik", "urzednik", xu, h=420, y=W.STOPY + 24, flip=-1, przod=reka, tyl=(lambda s: (s["bark_tyl"][0] - 70, s["bark_tyl"][1] + 116)), lean=-5 * (1 - odj) - 2 * chw, kiwa=10 - 12 * un + 14 * ota, mina=[(0.0, "zlosc"), (tl - 0.3, "neutral"), (spad, "zdziwienie")])
    pr = szk["p"] + 0.002
    if t < tl - 0.75:
        roz = 0.5 + 0.5 * math.sin(t * 15) if t < tg - 0.12 else (0.9 * (1 - A.okno(t, tg - 0.08, tg)) if t < tg + 0.1 else 0.2)
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, "nożyczki", RZ.nozyczki(170, round(roz * 6) / 6), hx, hy, w=112, p=pr, anchor=(0.82, 0.5), rot=11 - 70 * odj)
    else:
        W.rz(st, t, "nożyczki", RZ.nozyczki(170, 0.2), 772, yb - 2, w=112, p=pb, anchor=(0.5, 0.5), rot=-6, sy=0.6)
    if wyc:
        y = dk[1]
        rot = -4 * un + 3 * math.sin(t * 6) * un
        if t > spad:
            y = W.upadek(t, spad, dk[1], yb - 46, dl=0.32, odb=0.10, dl_odb=0.18)
            rot = -4 + 14 * W.clamp((t - spad) / 0.32)
        W.rz(st, t, "wycięty domek", domek_wyciety(), dk[0] - (26 if t > spad else 0) * W.clamp((t - spad) / 0.32), y, h=H, p=p + 0.0016 if un < 0.02 else (pr + 0.001 if t < spad else pb + 0.001), anchor=(0.5, 200 / 380), rot=rot, crop=False)
    W.zawieszka_czas(st, t, "JANUARY 2018", t0=0.05, trwanie=2.0, x=860, y=236)
    W.rampa(st)
    st.spot = (620, 470, W.P_PRZOD, 460, 0.36)
    W.swiatlo(st, w, t, dim=1.08, extra=(1.05, 0.99, 0.9))


@KL.klocek
def front(kolor=(168, 126, 80), seed=2725):
    w, h = 1000, 200
    return KL.sklej(w, h, [(KL.R(20, 24, w - 20, h), KL.sh(kolor, 0.84), dict(edge=2, shade=0.14)), (KL.R(0, 0, w, 32), KL.sh(kolor, 1.14), dict(edge=2))], seed)


# ---------- 71 ----------

@KL.klocek
def urna(przod=True, seed=2731):
    """Urna wyborcza: drewniana skrzynia ze szparą i napisem VOTE."""
    w, h = 260, 270
    im = KL.sklej(w, h, [(KL.R(8, 34, w - 8, h - 4), (166, 118, 76), dict(edge=3, shade=0.14)), (KL.P([(24, 6), (w - 24, 6), (w - 2, 40), (2, 40)]), (190, 140, 92), dict(edge=2)), (KL.P([(84, 17), (176, 17), (180, 28), (80, 28)]), (44, 32, 28), dict(cien=0.0)), (KL.R(46, 104, w - 46, 186), (240, 232, 208), dict(edge=2)), (KL.E(w / 2, 226, 13, 13), (226, 185, 59), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 145), "VOTE", 52, (79, 110, 102), waga=900))


@KL.klocek
def bilet(seed=2733):
    im = KL.sklej(90, 130, [(KL.R(3, 3, 87, 127), (244, 238, 214), dict(edge=2)), (KL.R(3, 3, 87, 34), (226, 185, 59), dict(edge=1)), (KL.R(16, 84, 74, 89), (170, 160, 146), dict(cien=0.0)), (KL.R(16, 98, 60, 103), (170, 160, 146), dict(cien=0.0))], seed)

    def rys(d):
        KL.napis(d, (45, 19), "PARKING", 16, (60, 48, 42), waga=900)
        KL.napis(d, (45, 60), "P", 38, (60, 48, 42), waga=900)
    return KL.warstwa(im, rys)


def s_mia_glos(st, w, t, T):
    tb, tm, tv = sl("mia_glos", "bill"), sl("mia_glos", "merchandise"), sl("mia_glos", "vote")
    A.kadr(st, t, T, "Z", na=(640, 466), ruch_="dojazd", seed=71, wejscie=(-30, 0, 0.7), wstrzas=[(tm + 0.05, 5)])
    urzad(st, t, sciana=(126, 142, 134), akcent=(94, 110, 102), seed=2735)
    # kotary kabin
    for i, x in enumerate((330, 990)):
        W.rz(st, t, f"kabina {i + 1}", kotara_kabiny(), x, 110, h=470, p=W.P_SC + 0.03, anchor=(0.5, 0.0), rot=0.8 * math.sin(t * 1.3 + i), rodzaj="dekoracja")
    W.deko(st, "zamknięte okienko", KL.rama(200, 170, (150, 126, 80), "plakat", (207, 199, 176), "VOTE HERE", (94, 110, 102), seed=2737), 640, 110, h=136, napisy=False)
    ux, uy = 640, 706
    W.rz(st, t, "stołek urny", W.skl(220, 90, [(KL.R(4, 4, 216, 28), (150, 126, 96), dict(edge=2)), (KL.R(24, 26, 44, 88), (126, 104, 78), dict(edge=1)), (KL.R(176, 26, 196, 88), (126, 104, 78), dict(edge=1))], 2739), ux, uy, w=230, p=W.P_LALKI + 0.001, rodzaj="mebel")
    ug = uy - 88  # dół urny
    H = 232
    szp = (ux, ug - H + H * 22 / 270)
    p = W.P_LALKI + 0.004
    opona_przycisk(st, t, 920, 640, 190, W.P_LALKI - 0.03)
    W.rz(st, t, "stolik komisji", W.skl(260, 70, [(KL.R(2, 2, 258, 22), (150, 126, 96), dict(edge=2)), (KL.R(20, 20, 38, 70), (126, 104, 78), dict(edge=1)), (KL.R(222, 20, 240, 70), (126, 104, 78), dict(edge=1))], 2741), 920, 704, w=270, p=W.P_LALKI - 0.031, rodzaj="mebel")
    # czek i bilet wsuwają się w szparę: część w urnie znika za jej przednią ścianką
    def wsuw(nazwa, img, ww, k, dx=0.0):  # noqa: E306
        hh = ww * img.size[1] / img.size[0]
        wid = max(0.0, 1 - k)
        if wid <= 0.01:
            return None
        cz = W.przytnij(img, 0, 0, img.size[0], max(2, int(img.size[1] * wid)))
        W.rz(st, t, nazwa, cz, szp[0] + dx, szp[1] + 3, w=ww, p=p + 0.002, anchor=(0.5, 1.0), crop=False)
        return szp[0] + dx, szp[1] - hh * wid
    W.rz(st, t, "urna", urna(), ux, ug, h=H, p=p, rodzaj="mebel")
    kc = A.okno(t, -0.22, tb - 0.06)
    gc = wsuw("wielki czek", RZ.czek(420, 230, kwota="$270,000", dla="THE GUIDE"), 206, kc)
    kb = A.okno(t, tb + 0.32, tb + 0.72)
    # burmistrz z lewej wsuwa czek, potem bilet
    bil = tb - 0.02
    def rb(s):  # noqa: E306
        sp = (s["bark_przod"][0] + 36, s["bark_przod"][1] + 84)
        a = (szp[0] - 66, (gc[1] + 14) if gc else szp[1] - 10)
        q = (szp[0] - 26, szp[1] - 66 * (1 - kb) - 14)
        k2 = A.gladko(A.okno(t, bil - 0.05, bil + 0.25))
        a = (a[0] + (q[0] - a[0]) * k2, a[1] + (q[1] - a[1]) * k2)
        k3 = A.gladko(A.okno(t, tb + 0.8, tb + 1.15))
        return a[0] + (sp[0] - a[0]) * k3, a[1] + (sp[1] - a[1]) * k3
    K.lalka(st, t, "burmistrz", "burmistrz", 458, h=384, przod=rb, tyl=18, lean=4 * (1 - A.okno(t, tb + 0.8, tb + 1.2)), mina=[(0.0, "radosc"), (tm + 0.3, "neutral")])
    if t > bil:
        kk = A.gladko(A.okno(t, bil, bil + 0.3))
        if kb <= 0:
            W.rz(st, t, "bilet parkingowy", bilet(), szp[0] - 14 * (1 - kk), szp[1] + 3 - 6 * (1 - kk), w=54, p=p + 0.002, anchor=(0.5, 1.0), alpha=min(1.0, kk * 4), rot=8 * (1 - kk))
        else:
            wsuw("bilet parkingowy", bilet(), 54, kb)
    # Bras z chochlą: staje w szparze, potem bokiem, w końcu spada obok
    wj = A.gladko(A.okno(t, tm - 0.6, tm))
    bok = A.gladko(A.okno(t, tv - 0.35, tv - 0.02))
    spad = T - 1.15
    prob = 6 * abs(math.sin(t * 13)) * ((tm < t < tv - 0.4) + (tv < t < spad - 0.1))
    ch = (szp[0] + 14, szp[1] - 6 - 34 * (1 - wj) - prob)
    katc = 43 + 46 * bok
    uch = (ch[0] + 107 * math.sin(math.radians(katc)), ch[1] - 107 * math.cos(math.radians(katc)))
    pusc = t > spad
    od = A.gladko(A.okno(t, spad, spad + 0.4))
    szk = K.lalka(st, t, "Bras", "bras", 802, h=392, flip=-1, przod=(lambda s: (uch[0] + (s["bark_przod"][0] - 30 - uch[0]) * od, uch[1] + (s["bark_przod"][1] + 96 - uch[1]) * od)), tyl=16, kiwa=10 - 6 * bok + 8 * od, lean=-3 * wj, mina=[(0.0, "neutral"), (tm, "zdziwienie"), (tv, "zlosc"), (spad + 0.1, "zdziwienie")])
    if not pusc:
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, "chochla", RZ.chochla(200), hx, hy, h=134, p=szk["p"] + 0.004, anchor=(0.5, 0.2), rot=katc)
    else:
        q = W.clamp((t - spad) / 0.36)
        y = 500 + 166 * q * q
        W.rz(st, t, "chochla", RZ.chochla(200), 742 + 40 * q, y - 8 * math.sin(math.pi * W.clamp((t - spad - 0.36) / 0.2)), h=134, p=W.P_LALKI + 0.012, anchor=(0.5, 0.5), rot=72 + 20 * q)
    W.rampa(st)
    st.spot = (640, 500, W.P_LALKI, 460, 0.32)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.02, 1.0, 0.95))


@KL.klocek
def kotara_kabiny(kolor=(94, 110, 102), seed=2743):
    w, h = 260, 470
    im = KL.sklej(w, h, [(KL.R(0, 0, w, 22), (150, 126, 80), dict(edge=2)), (KL.P([(8, 20), (w - 8, 20), (w - 12, h - 4), (w * 0.75, h - 14), (w * 0.5, h - 4), (w * 0.25, h - 14), (12, h - 4)]), kolor, dict(edge=2, shade=0.1))], seed)
    return KL.warstwa(im, lambda d: [d.line([(w * k, 26), (w * k + 4, h - 20)], fill=KL.sh(kolor, 0.72) + (200,), width=7) for k in (0.18, 0.34, 0.5, 0.66, 0.82)])


K.RZEDY["w_okienku"] = W.P_SC + 0.005
