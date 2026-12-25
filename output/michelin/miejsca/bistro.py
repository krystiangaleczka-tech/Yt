"""Bistro z kraciastymi obrusami, lata 20.: inspektor za gazetą z dziurami na oczy i kucharz, który kłóci się z ogłoszeniem."""
import math

import rzeczy as RZ
import wspolne as W
from drukarnia import glowa_ogl, ramka_ogl
from wspolne import A, K, KL, sl


@KL.klocek
def obrus_krata(w=460, h=190, kolor=(170, 62, 54), seed=2301):
    """Stolik z kraciastym obrusem do ziemi (góra — wąski pas blatu)."""
    im = KL.sklej(w, h, [(KL.P([(16, 20), (w - 16, 20), (w - 4, h), (4, h)]), (244, 236, 218), dict(edge=2, shade=0.16)), (KL.P([(24, 4), (w - 24, 4), (w - 12, 26), (12, 26)]), (250, 244, 230), dict(edge=2))], seed)

    def rys(d):
        for i in range(0, w, 44):
            d.polygon([(i + 14, 27), (i + 34, 27), (i + 32, h - 4), (i + 12, h - 4)], fill=kolor + (120,))
        for y in range(38, h - 10, 44):
            d.rectangle([14, y, w - 14, y + 20], fill=kolor + (120,))
        for i in range(24, w - 30, 44):
            d.rectangle([i, 8, i + 20, 22], fill=kolor + (110,))
    return KL.warstwa(im, rys)


@KL.klocek
def moneta(seed=2303):
    return KL.sklej(30, 30, [(KL.E(15, 15, 13, 13), (214, 176, 92), dict(edge=2)), (KL.E(15, 15, 8, 8), (234, 200, 120), dict(edge=0, cien=0.2))], seed)


@KL.klocek
def oko_papier(seed=2305):
    return KL.sklej(34, 30, [(KL.E(17, 15, 15, 12), (250, 246, 236), dict(edge=0, cien=0.0)), (KL.E(17, 15, 7, 7), (44, 34, 32), dict(cien=0.0)), (KL.E(14, 12, 2, 2), (250, 246, 236), dict(cien=0.0))], seed)


def oczy_za_gazeta(st, t, x, y, w, p, zmruz=1.0, dx=0.0):
    """Para oczu w dziurach gazety (x, y — środek dołu gazety szerokości w); mrugają."""
    k = w / 330
    mr = 0.12 if (t * 0.41) % 1 > 0.95 else 1.0
    for u in (0.415, 0.585):
        W.rz(st, t, f"oko za gazetą {u}", oko_papier(), x + (u - 0.5) * w + dx * 0.4, y - 236 * k * 0.61, w=44 * k, p=p, anchor=(0.5, 0.5), sy=max(0.12, zmruz * mr))


def sala(st, t, seed=2307, okno_x=880):
    ok = (okno_x - 130, 90, okno_x + 130, 400)
    W.wnetrze(st, (205, 184, 153), wzor="pasy", wzor_kolor=(195, 173, 141), gzyms=(-20, (124, 82, 58)), boaz=(470, (134, 88, 62), "plyciny"), cokol=(574, (98, 64, 48)), okna=[(ok, (124, 82, 58), (2, 2), KL.widok(300, 340, "ulica", "dzien", seed=seed))], podl=("szachownica", (214, 200, 174), (150, 104, 84)), seed=seed)
    return ok


def s_h2_inspektor(st, w, t, T):
    ts, tp = sl("h2_inspektor", "secret"), sl("h2_inspektor", "pay")
    A.kadr(st, t, T, "Z", na=(640, 418), ruch_="dojazd", seed=24, wejscie=(-40, 0, 0.8))
    sala(st, t, okno_x=930)
    W.opona(st, t, "koło przed oknem", 890, 370, 150, p=W.P_WIDOK + 0.02, rot=8)
    # popołudniowe słońce kładzie na ścianie jasny prostokąt okna i okrągły cień koła
    st.put(W.J.glow(), 420, 250, W.P_SC + 0.02, w=520, h=None, anchor=(0.5, 0.5), mode="add", alpha=0.34, shadow=None, tint=(1.0, 0.84, 0.56))
    st.put(KL.spr("cień koła", RZ.opona(240, "szprychy")), 404, 250, W.P_SC + 0.021, w=190, anchor=(0.5, 0.5), rot=8 + 1.5 * math.sin(t * 0.8), alpha=0.42, tint=(0.24, 0.16, 0.14), shadow=None)
    W.deko(st, "menu na ścianie", KL.rama(110, 150, (124, 82, 58), "plakat", (244, 236, 214), "MENU", (158, 58, 52), seed=2309), 640, 110, h=140, napisy=False)
    # inspektor za rozłożoną gazetą
    gx = 640
    ytop = 556
    W.rz(st, t, "krzesło", KL.krzeslo(300, (112, 74, 50), "drewno", seed=2311), gx, 700, h=300, p=W.P_LALKI - 0.008)
    je = 1 - A.okno(t, tp - 0.7, tp - 0.45)
    f = t * 3.2
    gora = 0.5 + 0.5 * math.sin(f)
    odsun = A.gladko(A.okno(t, tp - 0.35, tp + 0.15))
    klad = A.gladko(A.okno(t, tp + 0.3, tp + 0.65))
    MON = [tp + 0.72 + 0.34 * i for i in range(3)]
    des0 = (762, ytop + 14)
    dx = 60 * odsun
    def cel(s):  # noqa: E306
        a = (gx + 120 - 14 * gora, ytop - 14 - 74 * gora)
        q = (des0[0] - 34 + dx, ytop - 8)
        a = (a[0] + (q[0] - a[0]) * (1 - je), a[1] + (q[1] - a[1]) * (1 - je))
        m = (gx + 108 + 8 * math.sin(t * 9), ytop - 26 - 8 * abs(math.sin(t * 9)))
        return a[0] + (m[0] - a[0]) * klad, a[1] + (m[1] - a[1]) * klad
    szk = K.lalka(st, t, "inspektor", "inspektor", gx, h=370, y=W.y_siedzi("inspektor", 370, 640), siedzi=True, przod=cel, tyl=(lambda s: (gx - 92, ytop - 86)), twarz_zakryta=True, kiwa=4 * math.sin(f) * je)
    oczy = A.okno(t, ts - 0.06, ts + 0.06)
    gaz_x, gaz_y = gx - 8, ytop - 26
    W.rz(st, t, "gazeta", RZ.gazeta(330, 236, dziury=oczy > 0.5), gaz_x, gaz_y, w=206, p=W.P_LALKI + 0.0035, rot=1.3 * math.sin(t * 2.1) - 1, napisy=False)
    W.rz(st, t, "obrus w kratę", obrus_krata(), gx + 30, 772, w=520, p=W.P_PRZOD, h=None, rodzaj="mebel")
    p = W.P_PRZOD + 0.003
    ry = 772 - 520 * 190 / 460 + 24
    if t < tp - 0.55:
        W.w_dloni(st, t, "widelec", RZ.sztuciec("widelec", 130), szk, (0.5, 0.86), 92, rot=-14 - 20 * gora, napis=False)
    if oczy > 0:
        oczy_za_gazeta(st, t, gaz_x, gaz_y, 206, W.P_LALKI + 0.0032, zmruz=oczy, dx=3 * math.sin(t * 1.7) + 4 * odsun)
    W.rz(st, t, "talerz", RZ.talerz(200, "mieso" if t < 1.9 else "pusty"), gx + 40, ry, w=122, p=p, anchor=(0.5, 0.8))
    if t >= tp - 0.55:
        W.rz(st, t, "widelec odłożony", RZ.sztuciec("widelec", 130), gx - 40, ry - 4, h=80, p=p + 0.0004, rot=82, anchor=(0.5, 0.5))
    W.rz(st, t, "deser", RZ.talerz(200, "deser"), des0[0] + dx - 0, ry, w=104, p=p, anchor=(0.5, 0.8))
    W.rz(st, t, "kieliszek", RZ.kieliszek(80), gx - 128, ry - 4, h=64, p=p)
    for i, c in enumerate(MON):
        if t > c:
            y = W.upadek(t, c, ry - 36, ry - 2 - 5 * i, dl=0.12, odb=0.3, dl_odb=0.14)
            W.rz(st, t, f"moneta {i + 1}", moneta(), gx + 112, y, w=26, p=p + 0.001 + 0.0002 * i, anchor=(0.5, 0.5), sy=0.45)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.05, 1.0, 0.92))


def s_m_sedzia(st, w, t, T):
    ta, tj = sl("m_sedzia", "ad"), sl("m_sedzia", "judge")
    A.kadr(st, t, T, "PS", na=(640, 424), ruch_="odjazd", seed=25, wejscie=(-40, 0, 0.8))
    sala(st, t, seed=2313, okno_x=660)
    W.rz(st, t, "lada", KL.lada(420, 200, (134, 88, 62), (222, 206, 176), (176, 150, 110), seed=2315)[0], 210, 690, w=400, p=W.P_LALKI - 0.03, rodzaj="mebel")
    # wąsaty szyld (jedno z dawnych ogłoszeń) na ścianie: krzyczy, potem zwija się w rulon
    zw = A.gladko(A.okno(t, ta + 0.05, ta + 0.75))
    sx_, sy_ = 236, 158
    wis = 3 * math.sin(t * 13) * (t < ta) + 5 * math.sin((t - ta) * 9) * math.exp(-2 * max(0, t - ta)) * (t > ta)
    W.rz(st, t, "drążek szyldu", KL.sklej(250, 18, [(KL.R(2, 3, 248, 15), (112, 78, 54), dict(edge=1)), (KL.E(8, 9, 8, 8), (196, 160, 96), dict(edge=1)), (KL.E(242, 9, 8, 8), (196, 160, 96), dict(edge=1))], 2317), sx_, sy_, w=230, p=W.P_SC + 0.016, anchor=(0.5, 0.5), rot=wis * 0.3, rodzaj="dekoracja")
    H = 262
    if zw < 1:
        W.rz(st, t, "wąsaty szyld", ramka_ogl(5), sx_, sy_ + 4, h=H, p=W.P_SC + 0.012, anchor=(0.5, 0.0), rot=wis * 0.3, sy=max(0.05, 1 - zw))
        if zw < 0.75:
            krz = t < ta and math.sin(t * 14) > -0.1
            W.rz(st, t, "sprzedawca z szyldu", glowa_ogl(5, int(krz)), sx_ + 3 * math.sin(t * 11), sy_ + 4 + (H - 62) * (1 - zw), w=154, p=W.P_SC + 0.013, anchor=(0.5, 1.0), rot=wis, sy=1 - zw, rodzaj="dekoracja")
    if zw > 0:
        W.rz(st, t, "rulon szyldu", rulon(), sx_, sy_ + 4 + H * (1 - zw), w=206, p=W.P_SC + 0.0135, anchor=(0.5, 0.35), sy=0.5 + 0.5 * zw)
    # inspektor za gazetą przy stoliku
    gx, top = 950, 0
    W.rz(st, t, "krzesło", KL.krzeslo(300, (112, 74, 50), "drewno", seed=2311), gx + 6, 700, h=282, p=W.P_LALKI - 0.008)
    W.opona(st, t, "opona na oparciu", gx + 100, 520, 128, p=W.P_LALKI - 0.007, rot=5)
    odl = A.gladko(A.okno(t, T - 1.65, T - 1.15))
    g = 0.5 + 0.5 * math.sin(t * 3.2)
    szk = K.lalka(st, t, "inspektor", "inspektor", gx, h=336, y=W.y_siedzi("inspektor", 336, 640), siedzi=True, flip=-1, przod=(lambda s: (gx - 92 + 12 * g * (1 - odl), 566 - 26 - 60 * g * (1 - odl))), tyl=(lambda s: (gx + 84, 478)), twarz_zakryta=True)
    W.rz(st, t, "gazeta", RZ.gazeta(330, 236, dziury=True), gx + 16, 536, w=172, p=W.P_LALKI + 0.0035, rot=1.2 * math.sin(t * 1.9))
    oczy_za_gazeta(st, t, gx + 16, 536, 172, W.P_LALKI + 0.0032, dx=-4)
    W.rz(st, t, "obrus w kratę", obrus_krata(seed=2319), gx - 30, 716, w=400, p=W.P_PRZOD, rodzaj="mebel")
    ry = 716 - 400 * 190 / 460 + 18
    W.rz(st, t, "talerz", RZ.talerz(200, "mieso" if t < 4 else "pusty"), gx - 60, ry, w=104, p=W.P_PRZOD + 0.003, anchor=(0.5, 0.8))
    if odl < 0.97:
        W.w_dloni(st, t, "widelec", RZ.sztuciec("widelec", 130), szk, (0.5, 0.86), 78, rot=-10 - 70 * odl, napis=False)
    else:
        W.rz(st, t, "widelec odłożony", RZ.sztuciec("widelec", 130), gx - 56, ry - 10 - 5 * math.exp(-9 * (t - T + 1.15)), h=78, p=W.P_PRZOD + 0.0035, anchor=(0.5, 0.5), rot=84)
    # kucharz: kłóci się z szyldem, potem odwraca się i zdejmuje czapkę
    ob = A.okno(t, tj - 0.12, tj)
    fl = -1 if ob < 0.5 else 1
    klo = t < ta + 0.1
    zd = A.gladko(A.okno(t, tj + 0.25, tj + 0.75))
    x = A.tor(t, (0.0, 452), (tj - 0.1, 466), (tj + 0.3, 520))
    mach = math.sin(t * 12) * klo
    trz = 1 - A.gladko(A.okno(t, ta + 0.3, ta + 0.8))
    if fl < 0:
        przod = lambda s: (s["bark_przod"][0] - 40 - 44 * trz, s["bark_przod"][1] + 66 - (84 + 18 * mach) * trz)  # noqa: E731
        tyl = lambda s: (s["bark_tyl"][0] + 40, s["bark_tyl"][1] + 50 - 20 * mach)  # noqa: E731
    else:
        gl = lambda s: (s["bark_przod"][0] + 6, s["bark_przod"][1] - 92)  # noqa: E731
        kn = lambda s: (s["bark_przod"][0] + 34, s["bark_przod"][1] + 62)  # noqa: E731
        si = A.gladko(A.okno(t, tj, tj + 0.25))
        przod = lambda s: (kn(s)[0] + (gl(s)[0] - kn(s)[0]) * si * (1 - zd), kn(s)[1] + (gl(s)[1] - kn(s)[1]) * si * (1 - zd))  # noqa: E731
        tyl = 16
    bez = t > tj + 0.25
    szc = K.lalka(st, t, "kucharz", W.goly("kucharz_bistro") if bez else "kucharz_bistro", x, h=346, flip=fl, przod=przod, tyl=tyl, lokiec=("gora", "dol") if fl > 0 else ("dol", "dol"), lean=(-5 + 3 * mach) * klo, kiwa=5 * mach + 14 * zd, mina=[(0.0, "zlosc"), (ta + 0.5, "radosc"), (tj, "zdziwienie"), (tj + 0.8, "neutral")], mowi=[(0.0, ta)])
    if bez:
        hx, hy = szc["przod"]["dlon"]
        W.rz(st, t, "czapka w dłoni", czapka_kucharska(), hx, hy - 4 + 22 * zd, w=74, p=szc["p"] + 0.003, anchor=(0.5, 0.7), rot=10 * zd + 3 * math.sin(t * 5) * zd)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.05, 1.0, 0.92))


@KL.klocek
def rulon(seed=2321):
    w, h = 220, 40
    return KL.sklej(w, h, [(KL.R(8, 4, w - 8, h - 4), (206, 184, 150), dict(edge=2, shade=0.3)), (KL.E(8, h / 2, 7, 16), (240, 230, 206), dict(edge=1)), (KL.E(w - 8, h / 2, 7, 16), (240, 230, 206), dict(edge=1)), (KL.L([(w / 2, 4), (w / 2, h - 4)], 5), (178, 70, 56), dict(cien=0.2))], seed)


@KL.klocek
def czapka_kucharska(seed=2323):
    return KL.sklej(100, 92, [(KL.M(KL.E(28, 34, 24, 24), KL.E(52, 24, 28, 23), KL.E(76, 36, 22, 22), KL.R(22, 34, 82, 66)), (248, 246, 240), dict(edge=2, shade=0.1)), (KL.R(22, 62, 82, 88), (238, 234, 224), dict(edge=2))], seed)
