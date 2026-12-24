"""Miejsce: laboratorium Xeroksa w Palo Alto, grudzień 1979.

Pomarańczowe pufy, brąz i musztarda, biały komputer z pionowym ekranem na stole. Ujęcia: par_bilet, par_mysz, par_pol.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "parc79"
MUSZ, BRAZ, POM = (206, 160, 92), (116, 78, 54), (222, 112, 50)
OKNO = (160, 140, 420, 340)
DRZWI = (40, 268, 40, 598)
EX, EY = 930, 552  # ekran: środek stopy na blacie


@KL.klocek
def alto(seed=1401):
    """Komputer z pionowym ekranem (arkusz 180 × 250; ekran 22–158 × 18–190)."""
    k = (232, 226, 210)
    return KL.sklej(180, 250, [(KL.R(0, 0, 180, 210), k, dict(edge=2, shade=0.14)), (KL.R(16, 12, 164, 196), (60, 58, 56), dict(kind="gladki", edge=1)), (KL.R(24, 20, 156, 188), (214, 222, 216), dict(kind="gladki", rough=0.6)),
                               (KL.R(60, 208, 120, 232), KL.sh(k, 0.8), dict(edge=1)), (KL.R(30, 230, 150, 250), KL.sh(k, 0.9), dict(edge=1))], seed)


@KL.klocek
def pufa(w=190, h=110, seed=1403):
    return KL.sklej(w, h, [(KL.P([(10, h - 2), (2, h * 0.62), (24, h * 0.24), (70, 4), (124, 8), (166, h * 0.3), (w - 2, h * 0.66), (w - 12, h - 2)]), POM, dict(edge=2, shade=0.3, contrast=1.2)),
                           (KL.P([(60, h * 0.3), (118, h * 0.26), (130, h * 0.44), (56, h * 0.48)]), KL.sh(POM, 0.82), dict(edge=1, cien=0.2))], seed)


@KL.klocek
def szlaban_ramie(seed=1405):
    parts = [(KL.R(0, 0, 330, 20), (244, 238, 222), dict(edge=1))]
    for i in range(6):
        parts.append((KL.P([(20 + i * 54, 0), (46 + i * 54, 0), (36 + i * 54, 20), (10 + i * 54, 20)]), (190, 50, 44), dict(kind="gladki", cien=0.1)))
    return KL.sklej(330, 20, parts, seed)


@KL.klocek
def mysz(seed=1407):
    """Mysz z drewna z trzema guzikami (arkusz 70 × 40)."""
    return KL.sklej(70, 40, [(KL.P([(2, 38), (4, 18), (18, 4), (54, 4), (67, 18), (68, 38)]), (232, 226, 210), dict(edge=1, shade=0.2)), (KL.R(20, 2, 30, 12), (60, 58, 56)), (KL.R(33, 1, 43, 11), (60, 58, 56)), (KL.R(46, 2, 56, 12), (60, 58, 56))], seed)


@KL.klocek
def strzalka_ekr(seed=1409):
    return KL.sklej(30, 40, [(KL.P([(2, 1), (28, 24), (17, 25), (23, 37), (16, 39), (10, 27), (2, 34)]), (40, 36, 40), dict(kind="gladki"))], seed)


@KL.klocek
def pokrowiec(seed=1411):
    return KL.sklej(210, 260, [(KL.P([(14, 4), (196, 4), (206, 256), (150, 250), (104, 258), (60, 250), (4, 256)]), (150, 128, 104), dict(edge=2, shade=0.25)), (KL.L([(70, 10), (58, 250)], 4), (130, 108, 86)), (KL.L([(146, 10), (156, 250)], 4), (130, 108, 86))], seed)


@KL.klocek
def akcje(seed=1413):
    im = KL.sklej(120, 80, [(KL.R(8, 8, 118, 78), (222, 212, 186), dict(edge=1)), (KL.R(4, 4, 114, 74), (232, 224, 198), dict(edge=1)), (KL.R(0, 0, 110, 70), (240, 234, 212), dict(edge=1, kind="gladki")), (KL.R(6, 6, 104, 64), (222, 232, 214), dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (55, 26), "APPLE", 24, (44, 90, 64), waga=900)
        KL.napis(d, (55, 48), "SHARES", 17, (44, 90, 64), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, szlaban=None, ekran=True):
    W.okno(st, OKNO, KL.okno(260, 200, (226, 206, 170), szpr=(3, 1), seed=1415), KL.widok(460, 300, "deby", "dzien", seed=1417))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, MUSZ, wzor="romby", wzor_kolor=(190, 140, 74), boazeria=(450, BRAZ, "listwy"), cokol=(574, (76, 52, 38)), gzyms=(-20, BRAZ), otwory=[("okno", OKNO)], opaska=(240, 224, 190),
                           x0=W.SC_X0, y0=W.SC_Y0, seed=1419))
    W.deko(st, "plansza", KL.plakat(170, 220, (232, 214, 176), tekst="FUTURE", kolor_txt=BRAZ, motyw="kolo", akcent=POM, seed=1421), 610, 120, h=210)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (150, 92, 58), seed=1423))
    W.lampa(st, t, 760, KL.lampa("kula", (250, 220, 160), seed=1425), h=130, y=-24, alpha=0.3)
    W.mebel(st, t, "pufa 1", "pa_pufa", (pufa(), {}), 300, 112, rzad="przy_scianie")
    W.mebel(st, t, "pufa 2", "pa_pufa2", (pufa(seed=1404), {}), 1190, 118, rzad="przy_scianie")
    W.mebel(st, t, "stół", "pa_stol", R.cokol(330, 164, (188, 150, 104), (226, 196, 150), seed=1427), 950, 156, rzad="przod")
    W.rampa(st)


def ekran_alto(st, t, x=EX, okna=1.0, ikony=1.0, strz=None):
    k = 210 / 250
    W.rzecz(st, t, "komputer Xeroksa", alto(), x, EY + 1, 210, W.P_PRZOD + 0.003)
    gx = lambda u, v: (x + (u - 90) * k, EY + 1 + (v - 250) * k)  # noqa: E731
    for i, (u, v, ww, hh) in enumerate(((66, 62, 70, 60), (104, 112, 84, 70), (62, 140, 64, 54))):
        q = A.ruch(min(1.0, max(0.0, okna * 3 - i)), 0.0, 0.14)
        if q > 0.02:
            X, Y = gx(u, v)
            st.put(KL.spr(f"okienko {i}", R.okno_ui(ww * 2, hh * 2, kafle=((1, 1), (2, 1), (1, 2))[i], kolor=((104, 150, 168), (70, 128, 122), (200, 110, 70))[i], seed=1429 + i)), X, Y, W.P_PRZOD + 0.0035 + 0.0002 * i, w=ww * k * q, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.3))
    for i, r in enumerate(("teczka", "dysk", "kartka", "kosz")):
        q = A.ruch(min(1.0, max(0.0, ikony * 4 - i)), 0.0, 0.2)
        if q > 0.02:
            X, Y = gx(36 + 36 * i, 174)
            st.put(KL.spr("ikona " + r, R.ikona(r)), X, Y - 40 * (1 - q), W.P_PRZOD + 0.0045, w=22 * k * q, anchor=(0.5, 0.5), shadow=(1, 1, 1, 0.3))
    if strz:
        X, Y = gx(*strz)
        st.put(KL.spr("strzałka ekranu", strzalka_ekr()), X, Y, W.P_PRZOD + 0.005, h=30 * k, anchor=(0.1, 0.1), shadow=(1, 1, 2, 0.3))
    st.put(W.J.glow(), *gx(90, 100), W.P_PRZOD + 0.006, w=330, anchor=(0.5, 0.5), mode="add", alpha=0.16, shadow=None, tint=(0.9, 1.0, 0.95))
    return gx


def s_par_bilet(st, w, t, T):
    """PŚ: Jobs biegnie do ekranu, na „opened” badacz unosi szlaban do połowy, na „shares” Jobs kładzie na wadze akcje APPLE i szlaban idzie w górę."""
    t_o, t_s = sl("par_bilet", "opened"), sl("par_bilet", "shares")
    A.kadr(st, t, T, "PS", na=(580, 420), do=(704, 420), ruch_="panorama", seed=49, wejscie=(-60, 0, 0.7))
    scena(st, w, t)
    ekran_alto(st, t, x=1036)
    kat = 24 * A.gladko(A.okno(t, t_o, t_o + 0.5)) + 52 * A.ruch(A.okno(t, t_s + 0.1, t_s + 0.55), 0.05, 0.06)
    W.rzecz(st, t, "słupek szlabanu", KL.sklej(40, 150, [(KL.R(4, 0, 36, 150), (92, 84, 88), dict(edge=2)), (KL.R(0, 20, 40, 44), (226, 186, 70), dict(edge=1))], 1431), 780, 700, 160, W.P_PRZOD + 0.001)
    st.put(KL.spr("ramię szlabanu", szlaban_ramie()), 780, 566, W.P_PRZOD + 0.002, w=270, anchor=(0.97, 0.5), rot=kat, shadow=(3, 5, 5, 0.4))
    # waga z szalką
    W.rzecz(st, t, "waga", waga(), 470, 700, 150, W.P_PRZOD + 0.001)
    ugn = 7 * A.ruch(A.okno(t, t_s, t_s + 0.2), 0, 0.3)
    st.put(KL.spr("szalka", KL.sklej(130, 20, [(KL.P([(0, 0), (130, 0), (112, 18), (18, 18)]), (206, 176, 96), dict(edge=1))], 1433)), 470, 552 + ugn, W.P_PRZOD + 0.002, w=124, anchor=(0.5, 0.0), shadow=(2, 3, 4, 0.4))
    t_d = max(0.6, t_o - 0.5)
    ch = A.chod(t, (-0.3, 170), (t_d, 372), (t_s + 0.7, 372), (T + 0.5, 560), krok=10, pochyl=5)
    mam = t < t_s
    j = K.lalka(st, t, "jobs83", "jobs83", flip=1, mina=[(0, "radosc"), (t_d, "zdziwienie"), (t_o + 0.3, "neutral"), (t_s, "radosc")], tyl=14,
                przod=(lambda s: s["punkt"](236, 270)) if t < t_s - 0.4 else A.siega((458, 540), t, t_s - 0.4, t_s, t_s + 0.1, t_s + 0.5, kat0=60), **ch)
    if mam:
        W.w_dloni(st, t, "akcje", akcje(), j, (0.2, 0.7), 46)
    else:
        W.rzecz(st, t, "akcje na wadze", akcje(), 470, 553 + ugn, 46, W.P_PRZOD + 0.0025)
    K.lalka(st, t, "badacz", "badacz", 868, flip=-1, przod=A.siega((800, 516), t, t_o - 0.3, t_o, kat0=20) if t < t_s + 0.7 else 20, tyl=12, mina=[(0, "neutral"), (t_s + 0.1, "radosc")], kiwa=5 * math.sin(t * 4))
    W.zawieszka_czas(st, t, "XEROX LAB, 1979", t0=0.15, trwanie=2.4, x=330, y=180)
    W.swiatlo(st, w, t, extra=(1.07, 0.99, 0.88))


@KL.klocek
def waga(seed=1435):
    im = KL.sklej(120, 150, [(KL.R(52, 0, 68, 60), (150, 154, 160), dict(edge=1)), (KL.P([(14, 56), (106, 56), (118, 150), (2, 150)]), (150, 66, 52), dict(edge=2, shade=0.2)), (KL.E(60, 96, 32, 32), (244, 238, 222), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        d.line([(60, 96), (78, 78)], fill=(176, 44, 40, 255), width=4)
        KL.napis(d, (60, 112), "PAID", 13, R.TUSZ, waga=900)
    return KL.warstwa(im, rys)


def s_par_mysz(st, w, t, T):
    """Z → D na ekran: na „windows” otwierają się okna, na „icons” wskakują obrazki, na „mouse” badacz przesuwa mysz i strzałka jedzie za
    nią, Jobs podskakuje; na „selling” badacz wzrusza ramionami i nakrywa komputer pokrowcem."""
    t_w, t_i, t_m, t_s = sl("par_mysz", "windows"), sl("par_mysz", "icons"), sl("par_mysz", "mouse"), sl("par_mysz", "selling")
    A.kadr(st, t, T, "Z", na=(860, 432), do=(880, 420), ruch_="panorama", seed=51)
    scena(st, w, t)
    W.najazd(st, t, 0.0, (EX, 430), W.P_PRZOD, m=2.2, dl=0.35, t1=t_m + 0.9, dl1=0.6)
    prz = 26 * math.sin((t - t_m) * 5.4) * A.okno(t, t_m, t_m + 0.2) * (1 - A.okno(t, t_s - 0.5, t_s - 0.2))
    ekran_alto(st, t, okna=A.okno(t, t_w - 0.1, t_w + 0.55), ikony=A.okno(t, t_i, t_i + 0.4), strz=(92 + prz * 1.5, 96 + prz * 0.7) if t > 0.05 else None)
    # mysz na blacie, badacz z prawej strony ekranu
    mx = 1048 + prz * 0.7
    W.rzecz(st, t, "mysz", mysz(), mx, EY + 1, 22, W.P_PRZOD + 0.004)
    st.line([(mx - 20, EY - 6), (1010, EY - 2), (1000, EY - 1)], W.P_PRZOD + 0.0038, width=2.4, color=(60, 56, 54))
    pok = A.okno(t, t_s + 0.1, t_s + 0.6)
    wz = A.puls(t, t_s - 0.45, 0.15, 0.2, 0.2)
    K.lalka(st, t, "badacz", "badacz", 1104, flip=-1, przod=(mx + 4, EY - 14) if t < t_s - 0.5 else (A.siega((EX + 100, 390), t, t_s, t_s + 0.45, kat0=70) if t > t_s else 64), tyl=30 + 34 * wz, lift=8 * wz, mina=[(0, "neutral"), (t_m, "radosc"), (t_s - 0.5, "neutral")],
            kiwa=8 * wz)
    if pok > 0:
        q = A.gladko(pok)
        st.put(KL.spr("pokrowiec", pokrowiec()), EX, EY + 4 - 230 * (1 - q), W.P_PRZOD + 0.007, h=222, anchor=(0.5, 1.0), rot=8 * (1 - q), shadow=(3, 5, 6, 0.4), alpha=min(1.0, pok * 6))
    skok = abs(math.sin((t - t_m) * 6)) * 34 * A.okno(t, t_m, t_m + 0.1) * (1 - A.okno(t, t_s, t_s + 0.3))
    K.lalka(st, t, "jobs83", "jobs83", 724, flip=1, lift=skok, przod=30 + 60 * (skok > 4), tyl=20 + 50 * (skok > 4), mina=[(0, "zdziwienie"), (t_m, "radosc"), (t_s + 0.4, "zdziwienie")], lean=4, kiwa=-4 + 4 * math.sin(t * 6))
    W.swiatlo(st, w, t, extra=(1.07, 0.99, 0.88))


@KL.klocek
def rysunek(polowa=0, seed=1437):
    """Rysunek okna (arkusz 160 × 130): 0 — cały, 1 — lewa połowa, 2 — prawa połowa (rozdarcie w ząbek)."""
    im = KL.sklej(160, 130, [(KL.R(0, 0, 160, 130), R.KREM, dict(kind="gladki", edge=1))], seed)

    def rys(d):
        d.rectangle([22, 20, 138, 110], outline=(60, 90, 120, 255), width=4)
        d.line([(22, 38), (138, 38)], fill=(60, 90, 120, 255), width=4)
        d.rectangle([34, 50, 76, 98], outline=(200, 100, 60, 255), width=3)
        d.rectangle([88, 50, 128, 76], outline=(70, 128, 112, 255), width=3)
    KL.warstwa(im, rys)
    if polowa:
        import numpy as np
        from PIL import Image
        a = np.asarray(im).copy()
        for y in range(a.shape[0]):
            x = 80 + int(6 * math.sin(y * 0.5) + 4 * math.sin(y * 1.3))
            if polowa == 1:
                a[y, x:, 3] = 0
            else:
                a[y, :x, 3] = 0
        im = Image.fromarray(a, "RGBA")
    return im


def s_par_pol(st, w, t, T):
    """PŚ: Jobs wychodzi z rysunkiem okna; na „half” rysunek rozdziera się na pół; na „ticket” Jobs pokazuje bilet PAID; na „rebuilt” zza
    niego wchodzą inżynierowie Apple i sklejają okno od nowa, równe i większe."""
    t_h, t_t, t_r = sl("par_pol", "half"), sl("par_pol", "ticket"), sl("par_pol", "rebuilt")
    A.kadr(st, t, T, "PB", na=(620, 440), do=(560, 408), typ_do="PS", ruch_="przejazd", od=t_t, przez=t_r - t_t, seed=53)
    scena(st, w, t)
    st.put(KL.spr("pokrowiec", pokrowiec()), EX, EY + 4, W.P_PRZOD + 0.007, h=222, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.4))
    ch = A.chod(t, (-0.2, 730), (max(0.5, t_h), 640), (t_r - 0.2, 640), (t_r + 0.8, 800), krok=6, pochyl=2)
    roz = A.gladko(A.okno(t, t_h, t_h + 0.35))
    zrzut = A.okno(t, t_t - 0.35, t_t - 0.1)
    j = K.lalka(st, t, "jobs83", "jobs83", flip=-1, przod=(lambda s: (s["x"] - 70 - 40 * roz, s["yy"] - 210)) if t < t_t - 0.3 else (lambda s: A.siega(s["punkt"](262, 292), t, t_t - 0.3, t_t, kat0=50)(s)),
                tyl=(lambda s: (s["x"] - 26 + 18 * roz, s["yy"] - 206)) if t < t_t - 0.3 else 12, mina=[(0, "radosc"), (t_h, "zdziwienie"), (t_t - 0.1, "radosc")], **ch)
    if zrzut < 1:
        xs, ys = ch["x"] - 52, W.STOPY - 214
        for i, s_ in ((1, -1), (2, 1)):
            x, y, r = xs + s_ * 38 * roz, ys + 6 * roz, s_ * 12 * roz
            st.put(KL.spr(f"rysunek {i if roz > 0 else 0}", rysunek(i)), x, y, W.P_LALKI + 0.004, h=100, anchor=(0.5, 0.5), rot=r, shadow=(2, 4, 4, 0.35), alpha=1 - zrzut)
    if t >= t_t - 0.15:
        W.w_dloni(st, t, "bilet", bilet(), j, (0.5, 0.85), 54, rot=5 * math.sin(t * 5))
    # inżynierowie Apple sklejają okno
    if t > t_r - 0.9:
        q = A.okno(t, t_r - 0.4, t_r + 0.5)
        for i, (key, x0, x1, fl) in enumerate((("apple5", -120, 262, 1), ("inzynier", -40, 566, -1))):
            chi = A.chod(t, (t_r - 0.9 + 0.1 * i, x0 if i == 0 else 1400), (t_r + 0.45, x1), krok=8, pochyl=3)
            K.lalka(st, t, f"inż {key}", key, flip=fl, h=304, mina="radosc", rzad="lalki", glebia=-0.5, przod=lambda s, i=i: (s["x"] + s["flip"] * (70 + 6 * math.sin(t * 13 + i)), s["yy"] - 200 - 20 * math.sin(t * 9 + i)), tyl=30, **chi)
        for i in range(4):
            qi = A.ruch(A.okno(t, t_r + 0.1 + 0.22 * i, t_r + 0.4 + 0.22 * i), 0, 0.12)
            if qi <= 0:
                continue
            dx, dy = ((-1, -1), (1, -1), (-1, 1), (1, 1))[i]
            st.put(KL.spr(f"ćwiartka {i}", R.okno_ui(150, 116, kafle=(1, 1) if i % 3 else (2, 1), kolor=(104, 150, 168), seed=1439 + i)), 414 + dx * (51 + 190 * (1 - qi)), 446 + dy * (40 + 150 * (1 - qi)), W.P_LALKI + 0.001 + 0.0002 * i, w=104, anchor=(0.5, 0.5),
                   rot=40 * (1 - qi) * dx, shadow=(2, 4, 5, 0.4))
        del q
    W.swiatlo(st, w, t, extra=(1.07, 0.99, 0.88))


@KL.klocek
def bilet(seed=1441):
    im = KL.sklej(130, 70, [(KL.M(KL.R(0, 0, 130, 70)), (236, 178, 84), dict(edge=2)), (KL.R(8, 8, 122, 62), (250, 214, 130), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (65, 24), "XEROX TOUR", 15, R.TUSZ, waga=900)
        KL.napis(d, (65, 47), "PAID", 26, (176, 44, 40), waga=900)
    return KL.warstwa(im, rys)
