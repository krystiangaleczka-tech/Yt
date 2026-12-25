"""Rozstaje: jedna, dwie i trzy gwiazdy to trzy drogowskazy przy tej samej drodze. O zmierzchu ten trzeci wisi na szyi jak medal."""
import math

import rzeczy as RZ
import wspolne as W
from trakt import pasmo_drogi, pyl, slup
from wspolne import A, K, KL, P, U, sl

PLENER = True
LUDZIE = lambda **k: [("pasazerka", 0.17, dict(h=196, przod=k.get("pas", 24), tyl=20, kiwa=k.get("kiwa", 0), lean=k.get("lean", 0), lift=k.get("lift", 0), mina=k.get("mina", "neutral"))),  # noqa: E731
                      ("kierowca", 0.42, dict(h=200, przod=(lambda s: (s["bark_przod"][0] + 44, s["bark_przod"][1] + 18)), tyl=28, mina=k.get("mina_k", "neutral")))]


def kraj(st, t, seed=0, dx=0.0, y=612, gora=(142, 193, 220), dol=(236, 240, 224), dal=(176, 196, 176), srodek=(196, 200, 140), blisko=(158, 178, 108), chmury=(250, 250, 246)):
    W.niebo_barwy(st, gora, dol, chmury, t=t, seed=2501 + seed)
    W.pas(st, 430, P.gory_dal, KL.mix(dal, dol, 0.4), amp=60, faza=0.4 + seed, okresy=1.5, trawa=False, seed=2503 + seed)
    W.pas(st, 474, P.gory, dal, amp=50, faza=2.0 + seed, okresy=1.1, trawa=False, seed=2505 + seed)
    W.pas(st, 530, P.droga, srodek, amp=40, faza=3.4 + seed, okresy=0.9, seed=2507 + seed)
    W.pas(st, y, P.drzewa, blisko, amp=22, faza=1.0, okresy=1.2, seed=2509 + seed)


def znak(st, t, n, x, t0, h=250, w=212, y=700, p=None, kier=1):
    """Drogowskaz z n gwiazdami spada z góry i w chwili t0 wbija się przy drodze."""
    p = W.P_LALKI - 0.016 if p is None else p
    yy = W.upadek(t, t0 - 0.36, y - 640, y, dl=0.36, odb=0.03, dl_odb=0.12)
    drg = 7 * math.sin((t - t0) * 26) * math.exp(-4.5 * (t - t0)) if t > t0 else 0.0
    W.rz(st, t, f"słup {n}", slup(), x, yy, h=h + 40, p=p, rot=drg, rodzaj="dekoracja")
    dx, dy = W.SW._off(0, -h, drg)
    W.rz(st, t, f"drogowskaz {n}", RZ.drogowskaz(230, 90, "", n, kier), x + dx + 20 * kier, yy + dy, w=w, p=p + 0.001, anchor=(0.5, 0.5), rot=drg)
    W.krople(st, t, t0, x, y - 8, n=8, vx=120, vy=-170, kolor=(150, 130, 88), p=p + 0.002, d=(7, 13), dl=0.6, seed=n, nazwa="grudki")


def s_pay_jedna(st, w, t, T):
    t1, ts = max(0.34, sl("pay_jedna", "star")), sl("pay_jedna", "stop")
    A.kadr(st, t, T, "PP", na=(600, 408), do=(700, 408), ruch_="panorama", seed=29, wejscie=(-60, 0, 0.7), wstrzas=[(t1, 7)])
    kraj(st, t, seed=0)
    for i, x in enumerate((120, 1150)):
        W.rz(st, t, f"drzewo {i}", KL.drzewo(300, "lisciaste", (128, 160, 96), seed=2511 + i), x, 640, h=250 + 30 * i, p=P.wzgorza, rodzaj="dekoracja")
    st.put(KL.spr("droga z boku dzień", pasmo_drogi(kolor=(247, 243, 230))), 640, 652, P.drzewa + 0.004, w=3600, anchor=(0.5, 0.0), shadow=(0, -1, 3, 0.2))
    znak(st, t, 1, 930, t1)
    v = 210.0
    t0 = ts - 0.1
    x = 230 + v * min(t, t0) + (v * 0.9 * (1 - math.exp(-(t - t0) / 0.42)) * 0.42 / 0.9 if t > t0 else 0)
    jed = 1 - A.okno(t, t0, t0 + 0.8)
    au = W.auto(st, t, "auto", x, 692, 192, kolor=(150, 62, 46), skok=3 * abs(math.sin(t * 18)) * jed, przechyl=2.2 * A.puls(t, t0, 0.15, 0.25, 0.4), ludzie=LUDZIE(kiwa=-8 * A.okno(t, t1, t1 + 0.4), mina=[(0.0, "neutral"), (t1 + 0.1, "radosc")], mina_k=[(0.0, "neutral"), (ts, "radosc")]))
    pyl(st, t, au["tyl"] + 26, 694, -220, W.P_LALKI - 0.01, kolor=(247, 243, 230), n=9, skala=0.9, seed=4, sila=jed)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.0, 1.0, 0.99))


def s_pay_dwie(st, w, t, T):
    t2, td = 0.34, sl("pay_dwie", "detour")
    A.kadr(st, t, T, "PP", na=(640, 412), ruch_="dojazd", seed=30, wejscie=(-50, 0, 0.7), wstrzas=[(t2, 8)])
    kraj(st, t, seed=2, y=560)
    W.rz(st, t, "drzewo", KL.drzewo(300, "lisciaste", (120, 152, 92), seed=2515), 1140, 600, h=250, p=P.wzgorza, rodzaj="dekoracja")
    # droga wygina się jak makaron: fala o rosnącej amplitudzie, auto jedzie po grzbiecie
    q = t - td + 0.12
    amp = 0.0 if q < 0 else 62 * (1 - math.exp(-6 * q) * math.cos(15 * q))
    def yd(x):  # noqa: E306
        k = W.clamp((x - 430) / 160)
        return 668 - amp * (0.5 - 0.5 * math.cos((x - 430) / 190 * math.pi)) * k if x > 430 else 668
    pts = [(x, yd(x)) for x in range(-200, 1500, 20)]
    p = W.P_LALKI - 0.02
    W.nitka(st, t, "droga makaron", [(a, b + 26) for a, b in pts], p, width=66, color=(150, 164, 104), alpha=1.0)
    W.nitka(st, t, "droga makaron", [(a, b + 16) for a, b in pts], p + 0.0004, width=46, color=(247, 243, 230), alpha=1.0)
    for i in range(0, len(pts) - 3, 5):
        W.nitka(st, t, "droga makaron", [(a, b + 16) for a, b in pts[i:i + 3]], p + 0.0008, width=4, color=(200, 188, 156), alpha=0.9)
    x = 250 + 150 * t + (70 * max(0.0, t - td) if t > td else 0)
    znak(st, t, 2, 706, t2, y=yd(706) + 12, p=p - 0.002)
    a, b = yd(x - 70), yd(x + 70)
    rot = math.degrees(math.atan2(b - a, 140))
    yc = (a + b) / 2
    au = W.auto(st, t, "auto", x, yc + 18, 176, kolor=(150, 62, 46), skok=3 * abs(math.sin(t * 18)), przechyl=rot, ludzie=LUDZIE(lean=rot, kiwa=6 * math.sin(t * 12) * (t > td), mina=[(0.0, "neutral"), (t2, "zdziwienie"), (td + 0.1, "radosc")], mina_k=[(0.0, "neutral"), (t2, "strach"), (td, "zdziwienie")]))
    pyl(st, t, au["tyl"] + 26, yc + 18, -200, W.P_LALKI - 0.01, kolor=(247, 243, 230), n=9, skala=0.9, seed=5)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.0, 1.0, 0.99))


@KL.klocek
def rulon_drogi(seed=2521):
    return KL.sklej(130, 60, [(KL.R(6, 8, 124, 52), (247, 243, 230), dict(edge=2, shade=0.3)), (KL.E(8, 30, 7, 23), (214, 204, 176), dict(edge=1)), (KL.E(122, 30, 7, 23), (214, 204, 176), dict(edge=1))], seed)


@KL.klocek
def plan_kartka(i=0, seed=2523):
    txt = ("TO DO", "MONDAY", "DENTIST", "WORK", "AUNT", "BILLS")[i]
    im = KL.sklej(110, 80, [(KL.R(3, 3, 107, 77), ((246, 240, 224), (232, 238, 240), (246, 230, 206))[i % 3], dict(edge=2)), (KL.R(14, 50, 90, 54), (170, 160, 146), dict(cien=0.0)), (KL.R(14, 62, 74, 66), (170, 160, 146), dict(cien=0.0))], seed + i)
    return KL.warstwa(im, lambda d: KL.napis(d, (55, 28), txt, 21, (150, 60, 48), waga=900))


def s_pay_trzy(st, w, t, T):
    t3, ts, tj = 0.34, sl("pay_trzy", "special"), sl("pay_trzy", "journey")
    A.kadr(st, t, T, "PP", na=(640, 412), do=(650, 392), typ_do="PO", ruch_="przejazd", od=0.4, przez=T - 0.6, seed=31, wejscie=(-40, 0, 0.7), wstrzas=[(t3, 10)])
    kraj(st, t, seed=4, y=632, gora=(142, 193, 220), srodek=(206, 200, 138), blisko=(166, 180, 104))
    W.rz(st, t, "samotny dom", RZ.dom(560, 190), 986, 476, w=132, p=P.gory + 0.012, rodzaj="dekoracja")
    # droga strzela do przodu i rozwija się po horyzont
    kd = 0.34 * A.gladko(A.okno(t, t3 - 0.02, t3 + 0.3)) + 0.66 * A.gladko(A.okno(t, ts - 0.15, ts + 0.85))
    n = 60
    dr = lambda u: (700 + 250 * math.sin(u * 4.0) * (1 - u) * 0.7 + 286 * u, 668 - 194 * u ** 0.62, 150 * (1 - u) ** 1.5 + 5)  # noqa: E731
    p = P.drzewa + 0.02
    for i in range(int(n * kd)):
        a, b = dr(i / n), dr((i + 1) / n)
        W.nitka(st, t, "droga po horyzont", [(a[0], a[1]), (b[0], b[1])], p - 0.0001 * i, width=max(3.0, a[2] * 0.42), color=(247, 243, 230), alpha=1.0)
    if kd < 0.995:
        a = dr(kd)
        W.rz(st, t, "rulon drogi", rulon_drogi(), a[0], a[1], w=max(12, a[2] * 1.1), p=p + 0.001, anchor=(0.5, 0.6), rot=6 * math.sin(t * 30))
    st.put(KL.spr("droga z boku dzień", pasmo_drogi(kolor=(247, 243, 230))), 640, 660, P.drzewa + 0.024, w=3600, anchor=(0.5, 0.0), shadow=(0, -1, 3, 0.2))
    znak(st, t, 3, 610, t3, h=290, w=236)
    x = 210 + 60 * t
    rz_ = [tj - 0.05 + 0.13 * i for i in range(7)]
    mach = max(A.puls(t, c - 0.08, 0.06, 0.02, 0.08) for c in rz_)
    au = W.auto(st, t, "auto", x, 692, 192, kolor=(150, 62, 46), skok=3 * abs(math.sin(t * 18)), ludzie=LUDZIE(pas=lambda s: (s["bark_przod"][0] + 20 - 50 * mach, s["bark_przod"][1] + 30 - 80 * mach), lift=10 * A.okno(t, tj - 0.4, tj), mina=[(0.0, "neutral"), (t3, "zdziwienie"), (tj - 0.1, "radosc")], mina_k=[(0.0, "neutral"), (ts, "zdziwienie")]))
    for i, c in enumerate(rz_):
        q = t - c
        if q > 0:
            r = KL.random.Random(70 + i)
            x0 = 210 + 60 * c - 206
            W.rz(st, t, f"porzucony plan {i + 1}", plan_kartka(i % 6), x0 - (190 + 120 * r.random()) * q, 470 - (240 + 90 * r.random()) * q + 230 * q * q, w=66, p=W.P_LALKI + 0.004 + 0.0004 * i, anchor=(0.5, 0.5), rot=(r.uniform(-240, 240)) * q, sx=max(0.2, abs(math.cos(q * 6 + i))))
    pyl(st, t, au["tyl"] + 26, 694, -200, W.P_LALKI - 0.01, kolor=(247, 243, 230), n=9, skala=0.9, seed=6)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.0, 1.0, 0.99))


def s_pay_wskazowki(st, w, t, T):
    tc, td = sl("pay_wskazowki", "chef"), sl("pay_wskazowki", "driving")
    A.kadr(st, t, T, "Z", na=(640, 430), ruch_="dojazd", seed=80, wejscie=(0, -30, 0.9))
    kraj(st, t, seed=6, gora=(106, 74, 104), dol=(236, 172, 130), dal=(150, 104, 122), srodek=(134, 98, 104), blisko=(104, 84, 84), chmury=(240, 180, 150))
    st.put(W.J.glow(), 860, 440, P.gory + 0.01, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.66, 0.4))
    st.put(KL.spr("droga z boku zmierzch", pasmo_drogi(kolor=(214, 186, 168))), 640, 590, P.drzewa + 0.004, w=3600, anchor=(0.5, 0.0), shadow=(0, -1, 3, 0.2))
    W.auto(st, t, "auto", 900, 616, 138, rodzaj="dzis", kolor=(150, 92, 112), droga=0, p=P.drzewa + 0.012, swiatla=0.6)
    W.rz(st, t, "słup bez tablicy", slup(), 330, 694, h=330, p=W.P_LALKI - 0.024, rodzaj="dekoracja")
    # tablica z trzema gwiazdami: z szyi, przez głowę, przed oczy; na „driving” odwrót: strzałka i 600 KM
    x = 600
    zdj = A.gladko(A.okno(t, 0.0, 1.3))
    bl = A.gladko(A.okno(t, tc - 0.45, tc + 0.15))
    obr = A.ruch(A.okno(t, td - 0.1, td + 0.45), 0.0, 0.08)
    fin = A.gladko(A.okno(t, td + 0.3, td + 0.8))
    tx = x + 6 + 16 * zdj + 34 * bl + 14 * fin
    ty = 524 - 40 * math.sin(math.pi * min(1, zdj)) - 40 * bl * 1.0 + 14 * fin - 4 * zdj
    skr = 5 * math.sin((t - td - 0.4) * 13) * math.exp(-2.4 * max(0, t - td - 0.4)) * (t > td + 0.4)
    rot = -5 * bl * (1 - fin) + skr + 3 * math.sin(t * 7) * (1 - zdj)
    ww = 214 + 22 * fin
    c = math.cos(math.pi * obr)
    sxx = max(0.05, abs(c))
    d1 = W.SW._off(-ww * 0.30 * sxx, 8, rot)
    d2 = W.SW._off(ww * (0.24 - 0.12 * fin) * sxx, 8, rot)
    szk = K.lalka(st, t, "Bras", "bras", x, h=400, przod=(tx + d2[0], ty + d2[1] + 8), tyl=(tx + d1[0], ty + d1[1] + 8), kiwa=12 * bl - 4 * fin, lean=-2 * zdj, mina=[(0.0, "neutral"), (tc, "zdziwienie"), (td + 0.5, "neutral")])
    sz = szk["punkt"](152, 214)
    sp = szk["punkt"](186, 214)
    p = szk["p"] + 0.0022
    zw = zdj * 1.0
    for s, q, k in ((-1, d1, sz), (1, d2, sp)):  # wstążka medalu: z karku, potem luźna pętla
        a = (tx + q[0], ty + q[1] - 26)
        g = (k[0] + (tx + 24 * s - k[0]) * zw, k[1] - 8 + (ty - 64 - 60 * (1 - bl) * 0 - k[1] + 8) * zw)
        W.nitka(st, t, "wstążka", [g, a], p - 0.0004, width=9, color=(176, 58, 60), alpha=1.0)
    if zdj > 0.6:
        W.nitka(st, t, "wstążka", [(tx - 24, ty - 64), (tx, ty - 76), (tx + 24, ty - 64)], p - 0.0004, width=9, color=(176, 58, 60), alpha=1.0)
    przodem = obr < 0.5
    img = RZ.drogowskaz(230, 90, "", 3, 1) if przodem else RZ.drogowskaz(230, 90, "600 KM", 0, 1, strzalka=True)
    W.rz(st, t, "drogowskaz medal", img, tx, ty, w=ww, p=p, anchor=(0.5, 0.5), rot=rot, sx=sxx, napisy=(not przodem) and sxx > 0.98, oprocz=("Bras",))
    W.rampa(st)
    st.spot = (640, 500, W.P_LALKI, 440, 0.36)
    W.swiatlo(st, w, t, dim=1.08, extra=(1.04, 0.97, 0.98))
