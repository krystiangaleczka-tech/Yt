"""Miejsce: kawiarnia z laptopami, lipiec 2008 (PLAN_MIEJSC: kawiarnia08).

Paleta: kawowy brąz, kreda tablicy, miedź. Ściana w kremowe pasy nad brązową boazerią, czarna tablica z menu
kredą (ESPRESSO, LATTE, FREE WI-FI), okno na letnią ulicę, miedziane lampy nad stolikami, deski; z prawej lada
z ekspresem. Troje klientów przy okrągłych stolikach pisze na laptopach (chipy NVIDII z wadliwym lutem).
Ujęcie: bump_dym (Akt III).
"""
import math
import random

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "kawiarnia08"
KREM, KAWA, MIEDZ = (234, 220, 190), (110, 72, 46), (184, 115, 60)
OKNO = (430, 170, 760, 420)
TABLICA = (90, 170, 340, 400)
SIEDZISKO_Y = 636  # siedzisko krzesła (h 160): biodro siedzącego, nogi zwisają do podłogi
STOLIKI = {  # klucz lalki: (x lalki, flip, x stolika, fu laptopa)
    "klient1": (200, 1, 300, 0.55),
    "klientka": (760, -1, 660, 0.45),
    "klient2": (930, 1, 1030, 0.55),
}
STOLIK_H = 120
H_LAPTOP = 62
EKRAN = (100, 50, 118, 80)  # środek i rozmiar ekranu na arkuszu laptopa 200 × 140


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, KREM, wzor="pasy", wzor_kolor=KL.sh(KREM, 0.94), gzyms=(-6, KAWA),
                     boazeria=(440, KAWA, "plyciny"), cokol=(566, KL.sh(KAWA, 0.7)), otwory=[("okno", OKNO)], opaska=KAWA,
                     x0=W.SC_X0, y0=W.SC_Y0, seed=1701)


@KL.klocek
def ekran_pracy(seed=1703):
    """Ekran laptopa z dokumentem (arkusz 118 × 80): jasne okno z liniami tekstu."""
    w, h = 118, 80
    parts = [(KL.R(0, 0, w, h), (170, 200, 226), dict(kind="gladki")), (KL.R(0, 0, w, 10), (70, 110, 170)),
             (KL.R(8, 16, w - 8, h - 6), (246, 246, 240), dict(kind="gladki"))]
    for i in range(6):
        parts.append((KL.R(14, 22 + i * 8, 14 + (80 - 9 * (i % 3)), 25 + i * 8), (120, 124, 136)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def ekran_x(seed=1705):
    """Zgaszony ekran z czerwonym X (arkusz 118 × 80)."""
    w, h = 118, 80
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (18, 18, 22), dict(kind="gladki"))], seed)

    def rys(d):
        d.line([(34, 16), (84, 64)], fill=(220, 40, 36, 255), width=9)
        d.line([(84, 16), (34, 64)], fill=(220, 40, 36, 255), width=9)
    return KL.warstwa(im, rys)


@KL.klocek
def kubek(seed=1707):
    return KL.sklej(30, 30, [(KL.R(2, 4, 24, 30), (240, 238, 230), dict(edge=2)), (KL.E(26, 16, 5, 7), (240, 238, 230), dict(edge=1)),
                             (KL.R(4, 4, 22, 8), (90, 56, 34))], seed)


@KL.klocek
def dym(seed=1709):
    """Kłąb dymu (arkusz 120 × 100): nakładające się szare koła."""
    r = random.Random(seed)
    parts = []
    for _ in range(9):
        cx, cy, rr = r.uniform(30, 90), r.uniform(30, 70), r.uniform(18, 30)
        g = r.randint(150, 200)
        parts.append((KL.E(cx, cy, rr, rr * 0.85), (g, g, g + 4), dict(kind="gladki", edge=0, cien=0)))
    return KL.sklej(120, 100, parts, seed)


@KL.klocek
def ekspres(seed=1711):
    """Miedziany ekspres do kawy (arkusz 160 × 140)."""
    w, h = 160, 140
    parts = [(KL.R(10, 20, 150, 120), MIEDZ, dict(edge=2, shade=0.2)), (KL.R(0, 120, 160, 140), (60, 60, 64), dict(edge=1)),
             (KL.R(30, 60, 50, 96), (60, 60, 64)), (KL.R(110, 60, 130, 96), (60, 60, 64)), (KL.E(80, 52, 22, 22), (236, 230, 214), dict(edge=2))]
    return KL.sklej(w, h, parts, seed)


def scena(st, w, t):
    """Kawiarnia: okno, tablica z menu, lampy, lada z ekspresem, trzy stoliki z laptopami i kubkami, krzesła.
    Zwraca {klucz lalki: geometria laptopa}."""
    W.okno(st, OKNO, KL.okno(OKNO[2] - OKNO[0], OKNO[3] - OKNO[1], KAWA, szpr=(3, 2), seed=1713),
           KL.widok(OKNO[2] - OKNO[0] + 160, 300, "ulica", "dzien", seed=1715))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", (150, 104, 66), seed=1717))
    x0, y0, x1, y1 = TABLICA
    kreda = (236, 234, 226)
    notatki = (("MENU", 0.5, 0.14, 26, kreda), ("ESPRESSO  2.50", 0.5, 0.36, 17, kreda), ("LATTE  3.75", 0.5, 0.52, 17, kreda),
               ("MOCHA  4.10", 0.5, 0.68, 17, kreda), ("FREE WI-FI", 0.5, 0.86, 18, (250, 220, 120)))
    W.deko(st, "tablica z menu", KL.tablica(x1 - x0, y1 - y0, "zielona", rama_kol=KAWA, notatki=notatki, seed=1719), (x0 + x1) / 2, y0,
           w=x1 - x0)
    W.deko(st, "plakat kawy", KL.plakat(110, 150, KAWA, "COFFEE", motyw="pasy", akcent=MIEDZ, seed=1721), 900, 200, h=140, rot=-2)
    for x in (300, 660, 1030):
        W.lampa(st, t, x, KL.lampa("klosz", MIEDZ), h=120, y=40, seed=1723 + x, swiatlo_=(1.0, 0.82, 0.55), alpha=0.22, w_swiatla=420)
    W.mebel(st, t, "lada", "kw_lada", KL.lada(520, 230, front=KAWA, blat=(220, 206, 180), chrom=MIEDZ, seed=1725), 1330, 200,
            rzad="przy_scianie")
    st.put(KL.spr("ekspres", ekspres()), 1240, W.STOPY - 200, W.U.RZEDY_WNETRZA["przy_scianie"] + 0.003, h=110, anchor=(0.5, 1.0),
           shadow=(2, 4, 4, 0.35))
    geo = {}
    for i, (key, (xl, fl, xs, fu)) in enumerate(STOLIKI.items()):
        W.rzecz(st, t, f"krzesło {i}", KL.krzeslo(250, KAWA, "drewno", bok=True, seed=1727 + i), xl - 10 * fl, W.STOPY, 160,
                W.P_LALKI - 0.006, anchor=(0.5, 1.0), sx=-fl)
        W.mebel(st, t, f"stolik {i}", f"kw_stolik_{i}", KL.stol(260, 180, blat=(206, 180, 140), nogi=(70, 66, 64), styl="kolumna",
                                                                seed=1731 + i), xs, STOLIK_H, rzad="przod")
        geo[key] = W.na_meblu(st, t, f"laptop {i}", KL.laptop(200, 140, (70, 72, 80), (150, 190, 210), seed=1735 + i), f"stolik {i}", fu,
                              H_LAPTOP)
        W.na_meblu(st, t, f"kubek {i}", kubek(), f"stolik {i}", 0.86 if fu < 0.5 else 0.14, 22)
    W.rampa(st)
    return geo


def iskry(st, t, x, y, t0, p, seed):
    """Snop iskier z zawiasu laptopa: odłamki lecą łukiem i gasną w 0,7 s, błysk."""
    dt = t - t0
    if dt < 0 or dt > 0.9:
        return
    r = random.Random(seed)
    st.put(W.J.glow(), x, y, p + 0.002, w=160, anchor=(0.5, 0.5), mode="add", alpha=0.7 * max(0.0, 1 - dt / 0.35), shadow=None,
           tint=(1.0, 0.8, 0.4))
    for _ in range(12):
        a = r.uniform(-math.pi * 0.95, -math.pi * 0.05)
        v = r.uniform(140, 300)
        d0 = r.uniform(0.0, 0.12)
        tt = dt - d0
        if tt <= 0 or tt > 0.7:
            continue
        px, py = x + v * math.cos(a) * tt, y + v * math.sin(a) * tt + 420 * tt * tt
        qx, qy = x + v * math.cos(a) * (tt - 0.04), y + v * math.sin(a) * (tt - 0.04) + 420 * (tt - 0.04) ** 2
        st.line([(qx, qy), (px, py)], p + 0.003, width=3, color=(255, 210, 90), alpha=1 - tt / 0.7)


def kleby(st, t, x, y, t0, p, seed, sila=1.0):
    """Dym z laptopa: kłęby rosną, wznoszą się i rzedną."""
    for j in range(5):
        dt = t - t0 - j * 0.35
        if dt < 0 or dt > 3.2:
            continue
        k = dt / 3.2
        st.put(KL.spr("dym", dym(seed=1709 + (seed + j) % 4)), x + 14 * math.sin(dt * 1.7 + j) + (j - 2) * 6, y - 30 - 150 * dt, p + 0.004 + 0.0002 * j,
               w=(50 + 120 * k) * sila, anchor=(0.5, 0.5), alpha=0.75 * (1 - k) ** 1.2 * min(1.0, dt / 0.15), shadow=None)


def s_bump_dym(st, w, t, T):
    """PP: JULY 2008; kamera od pierwszej klatki sunie wzdłuż stolików, troje klientów pisze na laptopach, kubki parują; na „solder” spody laptopów czerwienieją; na
    „sparked” z laptopów sypią się iskry i bucha dym, klienci odskakują (kamera szarpie); na „failures” ekrany gasną
    z czerwonym X, klientka wstaje, student odgania dym."""
    t_sol, t_sp, t_fa = sl("bump_dym", "solder"), sl("bump_dym", "sparked"), sl("bump_dym", "failures")
    A.kadr(st, t, T, "PP", na=(620, 430), ruch_="dojazd", seed=105, wstrzas=[(t_sp, 12), (t_sp + 0.2, 6)], wejscie=(-90, 0, 1.0))
    geo = scena(st, w, t)
    p_e = W.P_PRZOD + 0.005
    for i, (key, (xl, fl, xs, fu)) in enumerate(STOLIKI.items()):
        g = geo[key]
        t_i = t_sp + 0.1 * i
        # ekran: dokument → miga → czerwony X
        if t < t_fa + 0.08 * i:
            img, nz = ekran_pracy(), "ekran pracy"
            if t_i <= t < t_fa and int(t * 18 + i) % 3 == 0:
                img, nz = ekran_x(), "ekran X"
        else:
            img, nz = ekran_x(), "ekran X"
        cx, cy = g(EKRAN[0], EKRAN[1])
        st.put(KL.spr(nz, img), cx, cy, p_e, w=EKRAN[2] * g.k, anchor=(0.5, 0.5), shadow=None)
        # spód laptopa czerwienieje od „solder”
        bx, by = g(100, 130)
        grz = A.gladko(A.okno(t, t_sol, t_sol + 1.0))
        if grz > 0:
            st.put(W.J.glow(), bx, by, p_e + 0.001, w=130, anchor=(0.5, 0.5), mode="add", alpha=0.35 * grz * (0.8 + 0.2 * math.sin(t * 9 + i)),
                   shadow=None, tint=(1.0, 0.3, 0.15))
        hx, hy = g(100, 100)
        iskry(st, t, hx, hy, t_i, p_e, seed=1750 + i)
        kleby(st, t, hx, hy - 20, t_i + 0.05, p_e, seed=i)
        # para z kubka (do iskier)
        if t < t_sp:
            mx, my = K.uk(st, t).powierzchnia(f"stolik {i}", "blat", 0.86 if fu < 0.5 else 0.14)
            st.put(KL.spr("para", dym(seed=1712)), mx + 4 * math.sin(t * 2 + i), my - 40 - 8 * ((t * 0.7 + i * 0.3) % 1), p_e,
                   w=26, anchor=(0.5, 0.5), alpha=0.25, shadow=None)
        # klient: pisze (dłonie stukają w klawiaturę), na iskrach odskakuje z rękami w górę
        kl = (g(100, 118)[0] - 8 * fl, g(100, 118)[1])
        stuk = 3 * math.sin(t * 22 + i * 2)
        odsk = A.ruch(A.okno(t, t_i, t_i + 0.25), 0.0, 0.15)
        if t < t_i:
            przod = (kl[0], kl[1] + stuk)
            tyl = (kl[0] - 36 * fl, kl[1] + 2 - stuk)  # tylna dłoń bliżej ciała (tylny bark dalej od klawiatury)
        else:
            przod = 20 + 92 * odsk  # przednia ręka w przód i w górę (dłoń z dala od twarzy), tylna wysoko za głową
            tyl = 30 + 120 * odsk
        kw = dict(x=xl - 10 * fl * odsk, flip=fl, przod=przod, tyl=tyl, lean=-6 * fl * odsk,
                  mina=[(0.0, "neutral"), (t_i + 0.05, "zdziwienie")])
        if key == "klientka":  # wstaje na „failures”
            kw.update(W.wstaje(key, t, t_fa + 0.15, SIEDZISKO_Y, nogi=True))
            if t >= t_fa + 0.3:
                kw["przod"] = 8 + 12 * odsk
                kw["tyl"] = 8
        else:
            kw.update(y=W.y_siedzi(key, 312, SIEDZISKO_Y), siedzi=True, nogi=W.STOPY)
        if key == "klient1" and t >= t_fa + 0.4:  # odgania dym
            kw["przod"] = 60 + 25 * math.sin((t - t_fa) * 12)
        K.lalka(st, t, key, key, **kw)
    W.zawieszka_czas(st, t, "JULY 2008", t0=0.15, trwanie=2.4, x=1060, y=130)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.05, 1.0, 0.92))
