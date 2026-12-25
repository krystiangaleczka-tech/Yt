"""Gabinet dyrektora przewodnika: drzwi z tabliczką DIRECTOR i wycieraczką z opony, w środku biurko, ściana zdjęć i koperta, która wraca."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl


@KL.klocek
def skrzydlo(kolor=(104, 78, 58), seed=2901):
    """Drzwi gabinetu bez klamki i tabliczki (te dokłada ujęcie)."""
    w, h = 230, 450
    k = kolor
    return KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 2), k, dict(edge=2, shade=0.1)), (KL.R(26, 150, w - 26, 262), KL.sh(k, 0.88), dict(edge=2)), (KL.R(36, 160, w - 36, 252), KL.sh(k, 1.08), dict(edge=1)), (KL.R(26, 290, w - 26, 420), KL.sh(k, 0.88), dict(edge=2)), (KL.R(36, 300, w - 36, 410), KL.sh(k, 1.08), dict(edge=1))], seed)


@KL.klocek
def tab_dyrektor(seed=2903):
    w, h = 210, 62
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (214, 176, 96), dict(edge=2, shade=0.1)), (KL.R(10, 10, w - 10, h - 10), (232, 200, 126), dict(edge=0, cien=0.15)), (KL.E(11, h / 2, 4, 4), (120, 92, 50), dict(cien=0.1)), (KL.E(w - 11, h / 2, 4, 4), (120, 92, 50), dict(cien=0.1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2 + 1), "DIRECTOR", 31, (62, 48, 40), waga=900))


@KL.klocek
def galka(seed=2905):
    return KL.sklej(96, 44, [(KL.E(18, 22, 16, 19), (176, 138, 74), dict(edge=2)), (KL.R(16, 15, 86, 29), (206, 168, 94), dict(edge=2)), (KL.E(84, 22, 9, 9), (206, 168, 94), dict(edge=1))], seed)


@KL.klocek
def wieszak(seed=2907):
    w, h = 120, 420
    k = (118, 86, 60)
    return KL.sklej(w, h, [(KL.R(54, 20, 66, 392), k, dict(edge=2, shade=0.2)), (KL.L([(60, 60), (22, 30)], 8), k, dict(edge=1)), (KL.L([(60, 60), (98, 30)], 8), k, dict(edge=1)), (KL.L([(60, 100), (30, 80)], 7), k, dict(edge=1)), (KL.E(60, 16, 10, 10), k, dict(edge=1)), (KL.P([(20, h - 2), (54, 380), (66, 380), (100, h - 2)]), k, dict(edge=2))], seed)


def s_pow_dyrektor(st, w, t, T):
    tn, tc = sl("pow_dyrektor", "new"), sl("pow_dyrektor", "changed")
    A.kadr(st, t, T, "PB", na=(650, 410), ruch_="dojazd", seed=47, wejscie=(40, 0, 0.8), wstrzas=[(tn + 0.3, 4)])
    DR = (560, 132, 800, 604)
    W.wnetrze(st, (201, 167, 122), wzor="pasy", wzor_kolor=(192, 158, 113), gzyms=(-20, (120, 90, 68)), boaz=(458, (120, 90, 68), "plyciny"), cokol=(570, (91, 68, 54)), drzwi_=[DR], opaska=(120, 90, 68), podl=("deski", (150, 116, 84)), seed=2909)
    W.deko(st, "obraz w korytarzu", KL.rama(150, 180, (150, 116, 74), "pejzaz", seed=2911), 960, 170, h=170, napisy=False)
    W.lampa(st, t, 420, KL.lampa("kula", (236, 224, 196)), h=110, y=-10, alpha=0.3, w_swiatla=420)
    W.rz(st, t, "skrzydło drzwi", skrzydlo(), 680, 604, w=240, p=W.P_SC + 0.01, rodzaj="dekoracja", crop=False)
    W.rz(st, t, "wieszak", wieszak(), 1000, 690, h=400, p=W.P_LALKI - 0.03, rodzaj="dekoracja")
    W.rz(st, t, "kapelusz na wieszaku", RZ.kapelusz("kapelusz", 110, (92, 80, 74)), 978, 318, w=88, p=W.P_LALKI - 0.029, rot=-10, rodzaj="dekoracja")
    W.rz(st, t, "opona wycieraczka", RZ.opona_lezy(300, 90), 680, 672, w=230, p=W.P.droga + 0.03)
    pt = W.P_SC + 0.016
    tx, ty = 680, 284
    # stara tabliczka: odkręcana, spada; nowa — identyczna — wskakuje
    sp = max(0.0, t - tn)
    luz = 9 * A.okno(t, tn - 0.9, tn) + 2 * math.sin(t * 15) * (t < tn)
    if t < tn:
        W.rz(st, t, "tabliczka DIRECTOR", tab_dyrektor(), tx, ty, w=190, p=pt, anchor=(0.5, 0.5), rot=luz, napisy=t > 0.4 and t < tn - 0.9, oprocz=("majster", "śrubokręt"))
    else:
        y = min(664, ty + 900 * sp ** 2)
        W.rz(st, t, "stara tabliczka", tab_dyrektor(), tx + 18 * W.clamp(sp / 0.6), y, w=190, p=pt + 0.002 if y < 560 else W.P.droga + 0.034, anchor=(0.5, 0.5), rot=9 + 60 * W.clamp(sp / 0.6) - 66 * W.clamp((sp - 0.6) / 0.12), sy=1 - 0.6 * W.clamp((sp - 0.6) / 0.12))
        k = A.ruch(A.okno(t, tn + 0.12, tn + 0.32), 0.0, 0.18)
        if t > tn + 0.12:
            W.rz(st, t, "nowa tabliczka", tab_dyrektor(), tx, ty, w=190 * max(0.1, k), p=pt + 0.001, anchor=(0.5, 0.5), rot=16 * (1 - W.clamp(k)), napisy=t > tn + 1.2, oprocz=("majster",))
    # klamka przeskakuje na drugą stronę drzwi
    kk = A.okno(t, tc - 0.05, tc + 0.22)
    kx = 780 - 200 * A.gladko(kk)
    ky = 424 - 90 * math.sin(math.pi * kk)
    W.rz(st, t, "klamka", galka(), kx, ky, w=72, p=pt + 0.004, anchor=(0.18, 0.5), sx=-1.0 if kk < 0.5 else 1.0, rot=360 * A.gladko(kk) + 14 * math.sin((t - tc - 0.25) * 20) * math.exp(-5 * max(0, t - tc - 0.25)) * (t > tc + 0.25))
    # majster z prawej: odkręca, patrzy na nową, sięga po klamkę i łapie powietrze
    odk = 1 - A.gladko(A.okno(t, tn - 0.05, tn + 0.3))
    sie = A.gladko(A.okno(t, tc - 0.75, tc - 0.2))
    lap = A.gladko(A.okno(t, tc + 0.35, tc + 0.6))
    puls = math.sin(t * 13)
    def reka(s):  # noqa: E306
        sp_ = (s["bark_przod"][0] - 36, s["bark_przod"][1] + 84)
        a = (tx + 88 + 3 * puls, ty + 14)
        a = (sp_[0] + (a[0] - sp_[0]) * odk, sp_[1] + (a[1] - sp_[1]) * odk)
        q = (786, 424)
        a = (a[0] + (q[0] - a[0]) * sie, a[1] + (q[1] - a[1]) * sie)
        if t > tc + 0.3:
            a = (a[0] - 10 * math.sin(t * 16) * (1 - A.okno(t, tc + 1.0, tc + 1.3)) - 12 * lap, a[1] + 8 * math.sin(t * 13) * lap)
        return a
    x = 868
    szk = K.lalka(st, t, "majster", "majster", x, h=396, flip=-1, lift=0, przod=reka, tyl=18, kiwa=-6 * odk + 9 * sie, lean=-3 * sie, mina=[(0.0, "neutral"), (tn + 0.2, "zdziwienie"), (tn + 1.0, "neutral"), (tc + 0.2, "strach")])
    if t < tn + 0.9:
        from garaz import srubokret
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, "śrubokręt", srubokret(), hx - 2, hy, w=70, p=szk["p"] + 0.003, anchor=(0.24, 0.5), rot=180 + 16 * (1 - odk) * -4, sy=1 - 0.4 * abs(puls) * odk)
    W.zawieszka_czas(st, t, "SEPTEMBER 2018", t0=0.05, trwanie=2.3, x=420, y=246)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.03, 1.0, 0.94))


# ---------- w środku ----------

@KL.klocek
def zdjecie_mlody(seed=2921):
    """Ramka ze zdjęciem: młody sprzedawca z wielką oponą pod pachą (sepia)."""
    w, h = 260, 320
    s = (236, 218, 180)
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (150, 108, 66), dict(edge=3)), (KL.R(20, 20, w - 20, h - 20), s, dict(edge=1, kind="gladki")), (KL.P([(20, 236), (w - 20, 224), (w - 20, h - 20), (20, h - 20)]), KL.sh(s, 0.82), dict(cien=0.1))], seed)
    lal = W.J.figura("dyrektor_mlody")._body_img.convert("RGBA")
    k = 240 / lal.size[1]
    lal = lal.resize((int(lal.size[0] * k), 240), KL.Image.LANCZOS)
    im.alpha_composite(lal, (int(w / 2 - lal.size[0] / 2 - 26), 48))
    op = RZ.opona(240, "stal").resize((130, 130), KL.Image.LANCZOS)
    im.alpha_composite(op, (122, 132))
    ram = KL.sklej(60, 26, [(KL.R(2, 4, 58, 22), (196, 188, 170), dict(edge=1)), (KL.E(54, 13, 8, 9), (222, 190, 150), dict(edge=1))], seed + 1).rotate(-28, expand=True, resample=KL.Image.BICUBIC)
    im.alpha_composite(ram, (104, 132))
    a = KL.np.asarray(im).astype("float32").copy()
    m = KL.np.zeros(a.shape[:2], bool)
    m[20:h - 20, 20:w - 20] = True
    g = a[..., 0] * 0.35 + a[..., 1] * 0.5 + a[..., 2] * 0.15
    for i, c in enumerate((1.06, 0.92, 0.70)):
        a[..., i][m] = KL.np.clip(0.25 * a[..., i] + 0.75 * g * c + 8, 0, 255)[m]
    return KL.Image.fromarray(a.astype("uint8"), "RGBA")


def gabinet(st, t, seed=2923, mlody=(860, 262, 0.0), swiatlo_drzwi=0.0):
    DR = (190, 172, 400, 604)
    W.wnetrze(st, (63, 92, 92), wzor="pasy", wzor_kolor=(57, 85, 85), gzyms=(-20, (130, 94, 62)), boaz=(470, (140, 102, 68), "plyciny"), cokol=(572, (110, 78, 52)), drzwi_=[DR], opaska=(140, 102, 68), podl=("parkiet", (169, 123, 79)), seed=seed)
    W.rz(st, t, "skrzydło drzwi", skrzydlo((140, 102, 68)), 295, 606, w=224, p=W.P_SC + 0.01, rodzaj="dekoracja", crop=False)
    W.rz(st, t, "klamka", galka(), 384, 430, w=62, p=W.P_SC + 0.014, anchor=(0.18, 0.5), sx=-1.0, rodzaj="dekoracja")
    W.rz(st, t, "opona wycieraczka", RZ.opona_lezy(300, 90), 300, 668, w=210, p=W.P.droga + 0.03)
    if swiatlo_drzwi:
        W.plama_swiatla(st, 300, 660, 380, 96, kolor=(255, 236, 190), alpha=0.6 * swiatlo_drzwi)
    for i, (x, y, m, h) in enumerate(((560, 110, "portret", 128), (700, 96, "zdjecie", 100), (1030, 104, "dyplom", 116), (1150, 130, "zdjecie", 130), (560, 268, "zdjecie", 96), (1040, 262, "portret", 130), (1168, 292, "mapa", 100))):
        W.deko(st, f"zdjęcie {i + 1}", KL.rama(int(h * 0.9 * 1.3), int(h * 1.3), ((150, 108, 66), (90, 70, 58), (190, 156, 100))[i % 3], m, seed=2925 + i), x, y, h=h, napisy=False)
    x, y, r = mlody
    W.rz(st, t, "ramka z młodym sprzedawcą", zdjecie_mlody(), x, y - 92, h=196, p=W.P_SC + 0.012, anchor=(0.5, 0.04), rot=r)


def s_pay_nalezy(st, w, t, T):
    td, tb, tq = sl("pay_nalezy", "director"), sl("pay_nalezy", "back"), sl("pay_nalezy", "belong")
    A.kadr(st, t, T, "PB", na=(620, 420), ruch_="dojazd", seed=72, wejscie=(-40, 0, 0.9))
    gabinet(st, t, mlody=(880, 236, 4), swiatlo_drzwi=1.0)
    # biurko, za nim dyrektor; przed biurkiem Bras
    KB = (742, 470)
    we = A.gladko(A.okno(t, -0.2, 0.55))
    od = A.gladko(A.okno(t, tb - 0.35, tb + 0.35))
    prz = A.okno(t, tb + 0.42, tb + 0.6)
    spd = A.gladko(A.okno(t, tb + 0.65, tb + 1.05))
    xd = 900
    cel_d = (816 - 84 * od, 500 - 40 * we - 34 * od)
    szd = K.lalka(st, t, "dyrektor", "dyrektor", xd, h=372, flip=-1, przod=(lambda s: (cel_d[0] + (s["bark_przod"][0] - 40 - cel_d[0]) * spd, cel_d[1] + (s["bark_przod"][1] + 92 - cel_d[1]) * spd)), tyl=16, lean=-5 * od * (1 - spd), kiwa=8 * A.puls(t, td, 0.2, 0.3, 0.3) + 6 * od, mina=[(0.0, "neutral"), (tb, "radosc")])
    W.rz(st, t, "biurko", KL.biurko(460, 230, (169, 123, 79), "szuflady", seed=2935)[0], 930, 716, w=430, p=W.P_PRZOD, rodzaj="mebel")
    W.rz(st, t, "lampka", KL.lampka(150, (63, 92, 92), seed=2937), 1060, 512, h=112, p=W.P_PRZOD + 0.002)
    hx, hy = szd["przod"]["dlon"]
    # Bras: bierze kopertę, próbuje wcisnąć róg gwiazdy
    xb = 560
    bier = A.gladko(A.okno(t, tb - 0.1, tb + 0.42))
    pch = sum(A.puls(t, c, 0.14, 0.05, 0.12) for c in (tq - 0.02, tq + 0.62, tq + 1.2))
    kx = hx - 44 + (640 - hx + 44) * prz
    ky = hy + 4 + (500 - hy - 4) * prz
    chd = A.chod(t, (-0.3, 470), (0.9, xb))
    szb = K.lalka(st, t, "Bras", "bras", chd["x"], h=384, hop=chd["hop"], lean=chd["lean"] + 3 * bier, przod=(lambda s: (s["bark_przod"][0] + 34 + (kx - 48 - s["bark_przod"][0] - 34) * bier, s["bark_przod"][1] + 90 + (ky + 10 - s["bark_przod"][1] - 90) * bier)), tyl=(lambda s: (s["bark_tyl"][0] + 40 + (kx - 10 - s["bark_tyl"][0] - 40) * A.okno(t, tq - 0.5, tq - 0.2), s["bark_tyl"][1] + 80 + (ky - 58 + 20 * pch - s["bark_tyl"][1] - 80) * A.okno(t, tq - 0.5, tq - 0.2)))
                  if t > tb else 12, kiwa=10 * A.okno(t, tb + 0.4, tb + 0.8), mina=[(0.0, "neutral"), (tb + 0.4, "zdziwienie"), (tq, "zlosc")])
    p = max(szb["p"], szd["p"]) + 0.004
    # koperta (od razu z rogiem gwiazdy, który nie chce się schować)
    wyst = 20 - 17 * pch
    rot = -3 + 3 * math.sin(t * 5) * (t > tb + 0.6)
    a, b = W.SW._off(26, -40 - wyst * 0.9, rot)
    W.rz(st, t, "gwiazda w kopercie", RZ.gwiazda(130), kx + a, ky + b, w=74, p=p - 0.0004, anchor=(0.5, 0.53), rot=10 + rot + 5 * math.sin(t * 26) * pch)
    W.rz(st, t, "koperta TIRE COMPANY", RZ.koperta(330, 210), kx, ky, w=150, p=p, anchor=(0.5, 0.5), rot=rot, napisy=t > 1.0 and t < tb - 0.4)
    W.podpis(st, t, "GWENDAL POULLENNEC", 890, 262, t0=td - 0.2, trwanie=2.9)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.02, 1.0, 0.96))


def s_pay_sprzedawca(st, w, t, T):
    ts, tr = sl("pay_sprzedawca", "started"), sl("pay_sprzedawca", "salesman")
    tk = tr + 0.62
    A.kadr(st, t, T, "PB", na=(720, 400), do=(846, 316), typ_do="Z", ruch_="przejazd", od=ts - 0.4, przez=1.3, pf=W.P_SC + 0.01, seed=73, wejscie=(-40, 0, 0.8), wstrzas=[(tk, 4)])
    krzywo = 9 * (1 - A.gladko(A.okno(t, tr - 0.1, tr + 0.5))) + 1.6 * math.sin((t - tk) * 24) * math.exp(-5 * max(0, t - tk)) * (t > tk)
    mx, my = 850, 296
    gabinet(st, t, seed=2923, mlody=(mx, my, krzywo))
    # dyrektor odwraca się od nas do ściany, podchodzi i prostuje ramkę
    ch = A.chod(t, (-0.2, 560), (ts + 0.2, 668), (T, 668))
    si = A.gladko(A.okno(t, tr - 0.5, tr - 0.1)) * (1 - A.gladko(A.okno(t, tk + 0.15, tk + 0.55)))
    kr = math.radians(krzywo)
    rog = (mx - 74 + 60 * math.sin(kr), my + 76)
    K.lalka(st, t, "dyrektor", "dyrektor", ch["x"], h=372, y=W.STOPY - 40, flip=1 if t > 0.12 else -1, rzad="przy_scianie", glebia=0.5, hop=ch["hop"], lean=ch["lean"] + 3 * si, przod=(lambda s: (s["bark_przod"][0] + 30 + (rog[0] - s["bark_przod"][0] - 30) * si, s["bark_przod"][1] + 90 + (rog[1] - s["bark_przod"][1] - 90) * si)), tyl=12, kiwa=-7 * A.okno(t, ts - 0.2, ts + 0.3), mina=[(0.0, "neutral"), (ts + 0.2, "radosc")])
    W.rampa(st)
    st.spot = (mx - 30, my + 40, W.P_SC, 420, 0.34)
    W.swiatlo(st, w, t, dim=1.08, extra=(1.02, 1.0, 0.96))
