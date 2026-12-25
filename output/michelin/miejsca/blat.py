"""Czarny blat z bliska: koperta do firmy oponiarskiej, sałatka z sześćdziesięciu składników, spokojny finał.

Bras stoi za blatem (dłonie mają właściciela w kadrze), wszystko dzieje się na blacie. H — większy Bras, bo kamera jest blisko.
"""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl

H = 440
Y = 560  # powierzchnia blatu


@KL.klocek
def _lada(w=980, h=150, blat=(34, 35, 38), front=(24, 25, 28), papier=None, seed=1201):
    parts = [(KL.R(0, 0, w, 26), blat, dict(edge=2)), (KL.R(8, 24, w - 8, h), front, dict(edge=2, shade=0.1))]
    if papier:  # papier pakowy rozłożony na blacie i zwisający z przodu
        parts += [(KL.P([(70, 2), (w - 210, 2), (w - 196, 74), (w - 300, 66), (w - 420, 78), (w * 0.4, 68), (200, 80), (84, 70)]), papier, dict(edge=2, shade=0.08)),
                  (KL.L([(90, 26), (w - 206, 26)], 2), KL.sh(papier, 0.8), dict(cien=0.0))]
    return KL.sklej(w, h, parts, seed)


def tlo(st, t, sciana, wzor_kol, blat, front, papier=None, lampa=None, okno_=None, seed=1203):
    W.wnetrze(st, sciana, wzor="kafle", wzor_kolor=wzor_kol, cokol=(570, KL.sh(sciana, 0.6)), okna=[(okno_[0], okno_[1], (2, 1), okno_[2])] if okno_ else (), podl=("kafle", KL.sh(sciana, 0.8), KL.sh(sciana, 0.65)), seed=seed)
    if lampa:
        W.lampa(st, t, lampa[0], KL.lampa("stozek", lampa[1]), h=130, y=lampa[2], seed=1205, alpha=0.4, w_swiatla=620, swiatlo_=lampa[3])
    W.mebel(st, t, "blat", f"mi_czarny_blat_{seed}", (_lada(blat=blat, front=front, papier=papier), {"blat": (0, 980, 3)}), 640, 150, rzad="przod")


def pokrywa(st, t, x=398):
    """Srebrna pokrywa, w której odbija się opona (stoi poza blatem, przy wejściu)."""
    W.rz(st, t, "srebrna pokrywa", RZ.pokrywa(260, 150), x, Y + 4, w=196, p=W.P_PRZOD + 0.002)


def s_hak_prosba(st, w, t, T):
    ta, tt, tb = sl("hak_prosba", "asking"), sl("hak_prosba", "tire"), sl("hak_prosba", "back")
    A.kadr(st, t, T, "D", na=(640, 414), ruch_="dojazd", seed=2, wejscie=(54, 0, 0.8), wstrzas=[(tb, 5)])
    tlo(st, t, (52, 50, 52), (42, 40, 42), (30, 30, 33), (22, 22, 25), papier=(211, 190, 146), lampa=(610, (190, 150, 90), 60, (1.0, 0.9, 0.7)))
    W.rz(st, t, "opona na blacie", RZ.opona(240, "stal"), 500, Y + 4, w=238, p=W.P_PRZOD + 0.001, anchor=(0.5, 0.99))
    # koperta: najpierw tyłem (otwarta kieszeń), na „tire” obraca się adresem do nas
    ex, ew = 588, 290
    kob = A.okno(t, tt - 0.18, tt + 0.22)
    sx = math.cos(math.pi * A.gladko(kob))
    p = W.P_PRZOD + 0.004
    przod_do_nas = sx < 0
    eh = ew * 210 / 330
    if not przod_do_nas:
        W.rz(st, t, "koperta", RZ.koperta_tyl(330, 210, otwarta=True), ex, Y + 6, w=ew, p=p, sx=sx, rot=-1.5)
        W.rz(st, t, "koperta kieszeń", RZ.przod_koperty(330, 210), ex, Y + 6, w=ew, p=p + 0.003, sx=sx, rot=-1.5)
    else:
        W.rz(st, t, "koperta", RZ.koperta(330, 210), ex, Y + 6 + 3 * A.puls(t, tb, 0.05, 0.05, 0.2), w=ew, p=p + 0.003, sx=-sx, rot=-1.5 + 1.2 * math.sin(t * 30) * A.puls(t, tb, 0.04, 0.05, 0.3), napisy=sx < -0.98, oprocz=("Bras",))
    # trzy nitki: gwiazdy wiszą nad kopertą, nóż przecina je po kolei
    for i, (nx, tc, y0) in enumerate(((668, 0.2, 330), (604, ta, 318), (546, ta + 0.2, 336))):
        dt = t - tc
        d = 84
        if dt < 0:
            n = 4 * math.sin(t * 5 + i)
            W.gwiazda(st, t, f"gwiazda {i + 1}", nx + n * 0.4, y0, d, p=p + 0.002, rot=n, nitka_do=(nx, 90), z=0.01 * i)
        else:
            cel = (ex + (i - 1) * -40, Y - 66)
            k = min(1.0, (dt / 0.34) ** 2) if dt < 0.34 else 1.0
            if kob <= 0.0:
                W.gwiazda(st, t, f"gwiazda {i + 1}", nx + (cel[0] - nx) * k, y0 + (cel[1] - y0) * k, d, p=p + 0.001 if k > 0.4 else p + 0.002, rot=30 * k * (1 if i % 2 else -1))
            if dt < 0.7:  # odcięta nitka odskakuje w górę
                yy = y0 - 40 - 420 * dt
                W.nitka(st, t, "nitki", [(nx, 60), (nx + 10 * math.sin(dt * 40), yy * 0.6 + 40), (nx + 16 * math.sin(dt * 34), yy)], p + 0.002)
            W.krople(st, t, tc, nx, y0 - 44, n=4, vx=40, vy=-60, kolor=(236, 226, 200), d=(4, 7), dl=0.35, seed=i)
    # róg gwiazdy wystaje znad koperty po dociśnięciu klapki
    kr = A.ruch(A.okno(t, tb, tb + 0.22), 0.1, 0.12)
    if przod_do_nas and t > tb - 0.02:
        W.gwiazda(st, t, "róg gwiazdy", ex + 86, Y - eh + 46 - 34 * kr, 96, p=p + 0.002, rot=12 + 3 * math.sin(t * 9))
    # Bras za blatem: nóż w dłoni, potem obraca kopertę i dociska klapkę
    xk = A.tor(t, (0.0, 742), (0.2, 716), (ta - 0.05, 706), (ta + 0.22, 648), (ta + 0.5, 690))
    if t < tt - 0.25:
        przod = (xk, 300 + 10 * math.sin(math.pi * W.clamp((t - ta + 0.1) / 0.3)))
        tyl = lambda s: (s["bark_tyl"][0] - 40, s["bark_tyl"][1] + 106)  # noqa: E731
    else:
        kn = A.gladko(A.okno(t, tt - 0.25, tt - 0.05))
        dociska = (720, Y - eh - 6 - 34 * (1 - A.gladko(A.okno(t, tb - 0.22, tb))) + 6 * A.puls(t, tb, 0.04, 0.4, 0.4))
        baza = (706 + (690 - 706) * kn, 300 + (Y - 88 - 300) * kn)
        kd = A.gladko(A.okno(t, tb - 0.6, tb - 0.2))
        przod = (baza[0] + (dociska[0] - baza[0]) * kd, baza[1] + (dociska[1] - baza[1]) * kd)
        tyl = lambda s: (s["bark_tyl"][0] - 70, s["bark_tyl"][1] + 112)  # noqa: E731
    szk = K.lalka(st, t, "Bras", "bras", 792, h=H, flip=-1, przod=przod, tyl=tyl, lokiec=("dol", "dol"), lean=2 * math.sin(t * 3), mina=[(0.0, "zlosc"), (ta + 0.5, "neutral"), (tb + 0.1, "radosc")], kiwa=4)
    if t < tt - 0.25:
        W.w_dloni(st, t, "nóż z Laguiole", RZ.sztuciec("noz_laguiole", 190), szk, (0.5, 0.82), 150, rot=78 - 16 * math.sin(math.pi * W.clamp((t - ta + 0.1) / 0.35)), napis=False)
    W.rz(st, t, "sznurek", sznurek(), 860, Y + 5, w=84, p=W.P_PRZOD + 0.002)
    st.spot = (620, 420, W.P_PRZOD, 430, 0.5)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.05, 1.0, 0.92))


@KL.klocek
def sznurek(seed=1207):
    return KL.sklej(90, 60, [(KL.E(45, 34, 34, 24), (196, 160, 104), dict(edge=2)), (KL.L([(16, 30), (74, 24)], 4), (160, 124, 76)), (KL.L([(14, 38), (76, 34)], 4), (160, 124, 76)), (KL.L([(18, 46), (72, 44)], 4), (160, 124, 76)), (KL.L([(72, 48), (86, 56)], 4), (196, 160, 104))], seed)


def _listki(st, t, x, y, p, t0, t1, n=60, t_zdm=None, seed=5, gotowe=False):
    """Sześćdziesiąt listków i płatków: spadają na talerz (t0–t1) i układają się w kopczyk; od t_zdm połowa odlatuje w lewo."""
    for i in range(n):
        a, q = 6.283 * W.SW._rnd(i * 7 + seed), W.SW._rnd(i * 13 + seed) ** 0.6
        cx, cy = x + math.cos(a) * 96 * q, y + math.sin(a) * 17 * q - (1 - q) * 34
        ti = t0 + (t1 - t0) * (i / n)
        s = 24 + 10 * W.SW._rnd(i)
        r = 360 * W.SW._rnd(i * 3)
        img = RZ.listek(34, i % 7)
        if t_zdm is not None and i % 2 == 0 and t > t_zdm + 0.004 * i:
            dt = t - t_zdm - 0.004 * i
            v = 420 + 380 * W.SW._rnd(i * 5)
            px, py = cx - v * dt * math.exp(-0.5 * dt), cy - (150 + 170 * W.SW._rnd(i * 11)) * dt + 260 * dt * dt
            if px < -100 or py > 720:
                continue
            W.rz(st, t, "listki", img, px, py, w=s, p=p + 0.004, anchor=(0.5, 0.5), rot=r + 700 * dt, z=0.001 * i)
            continue
        if gotowe or t >= ti:
            W.rz(st, t, "listki", img, cx, cy, w=s, p=p, anchor=(0.5, 0.5), rot=r, z=0.02 + 0.0004 * int((cy - y) * 10 + 600) * 0.1)
        elif t > ti - 0.6:
            k = (t - ti + 0.6) / 0.6
            W.rz(st, t, "listki", img, cx + 30 * math.sin(k * 6 + i) * (1 - k), cy - 330 * (1 - k), w=s, p=p + 0.003, anchor=(0.5, 0.5), rot=r + 300 * (1 - k), z=0.05)


def _peseta(st, t, szk, rot, co=None, rot_l=0.0):
    W.w_dloni(st, t, "pęseta", RZ.sztuciec("peseta", 150, (206, 210, 214)), szk, (0.38, 0.62), 116, rot=rot, napis=False)
    if co is not None:
        hx, hy = szk["przod"]["dlon"]
        fl = szk["flip"]
        dx, dy = W.SW._off(0, -116 * 0.6, rot * (1 if fl >= 0 else -1))
        W.rz(st, t, "listek w pęsecie", RZ.listek(34, co), hx + dx, hy + dy, w=34, p=szk["p"] + 0.004, anchor=(0.5, 0.5), rot=rot_l, z=0.3)
        return hx + dx, hy + dy


def s_list_salatka(st, w, t, T):
    ts, tc = sl("list_salatka", "sixty"), sl("list_salatka", "changes")
    tk = tc + 0.55  # kichnięcie
    A.kadr(st, t, T, "D", na=(628, 440), ruch_="dojazd", seed=35, wejscie=(40, -20, 0.9), wstrzas=[(tk, 9)])
    tlo(st, t, (58, 68, 74), (48, 58, 64), (35, 40, 43), (26, 30, 33), lampa=(620, (176, 186, 190), 70, (0.86, 0.95, 1.0)), seed=1213)
    pokrywa(st, t, 420)
    px, py = 626, Y - 24
    W.rz(st, t, "talerz", RZ.talerz(330, "pusty"), px, Y + 10, w=310, p=W.P_PRZOD + 0.004, anchor=(0.5, 1.0))
    p = W.P_PRZOD + 0.006
    _listki(st, t, px, py - 6, p, ts - 0.1, tc - 0.25, t_zdm=tk)
    # pęseta: listek, drugi listek, na końcu kwiatek, który pyli
    faza = A.okno(t, 0.0, 1.0)
    kolejka = ((0.0, 0.95, 0), (1.05, 2.05, 7), (tc - 1.0, tc + 0.02, 5))
    co, cel = None, (700, 380)
    for a, b, l in kolejka:
        if a <= t < b:
            k = A.gladko((t - a) / (b - a))
            co, cel = l, (724 + (700 - 724) * k, 372 + (434 - 372) * k)
        elif b <= t < b + 0.35:
            k = A.gladko((t - b) / 0.35)
            cel = (700 + 24 * k, 434 - 62 * k)
    if ts < t < tc - 1.0:
        cel = (724, 366 + 5 * math.sin(t * 7))
    for a, b, l in kolejka[:2]:
        if t >= b and t < ts + 1.2:
            W.rz(st, t, f"listek położony {l}", RZ.listek(34, l), 630 + 18 * (l > 0), py - 8, w=32, p=p, anchor=(0.5, 0.5), rot=20 * l, z=0.01)
    if tc <= t < tk:  # kwiatek pyli
        W.rz(st, t, "kwiatek", RZ.listek(34, 5), 636, py - 44, w=36, p=p, anchor=(0.5, 0.5), z=0.09)
    for i in range(14):
        f = (t - tc) * 1.5 - i * 0.03
        if 0 < f < 1:
            st.put(KL.spr("pyłek", W.kropla((244, 208, 96))), 640 + 90 * f + 22 * math.sin(i * 2 + f * 5), py - 50 - 130 * f + 18 * math.sin(i), p + 0.01, h=5 + 3 * (i % 3), anchor=(0.5, 0.5), alpha=(1 - f) * 0.95, shadow=None)
    kich = A.puls(t, tk, 0.07, 0.25, 0.5)
    wdech = A.gladko(A.okno(t, tc + 0.12, tk - 0.02)) * (t < tk + 0.02)
    szk = K.lalka(st, t, "Bras", "bras", 776, h=H, flip=-1, przod=cel if t < tk else (lambda s: (s["bark_przod"][0] - 60, s["bark_przod"][1] + 74)), tyl=lambda s: (s["bark_tyl"][0] - 30, s["bark_tyl"][1] + 118), lean=6 * wdech - 13 * kich, kiwa=-12 * wdech + 14 * kich,
                  oczy="zamkniete" if tk - 0.18 < t < tk + 0.45 else None, mina=[(0.0, "neutral"), (tc + 0.1, "strach"), (tk + 0.5, "zdziwienie")])
    _peseta(st, t, szk, 58, co, rot_l=t * 30)
    for i in range(9):  # podmuch kichnięcia
        f = (t - tk) * 2.4 - i * 0.04
        if 0 < f < 1:
            st.put(W.Z0.prop("kulka"), 726 - 210 * f, 372 + 60 * f + 16 * math.sin(i * 2.4), p + 0.012, h=10 + 16 * f, anchor=(0.5, 0.5), alpha=0.5 * (1 - f), shadow=None)
    W.SW.para(st, t, 905, 520, p=W.P_LALKI - 0.02, n=6, wys=240, szer=26, alpha=0.32, seed=3, h=40)
    st.spot = (630, 440, W.P_PRZOD, 460, 0.42)
    W.swiatlo(st, w, t, dim=1.06, extra=(0.97, 1.0, 1.02))


def s_kl_spokoj(st, w, t, T):
    tw, tg = sl("kl_spokoj", "worries"), sl("kl_spokoj", "guide's")
    A.kadr(st, t, T, "Z", na=(690, 470), ruch_="dojazd", seed=76, wejscie=(40, -20, 0.9))
    tlo(st, t, (150, 160, 164), (134, 146, 150), (86, 99, 106), (70, 82, 88), okno_=((300, 130, 620, 400), (236, 232, 220), RZ.widok_lak(480, 340, "szary", seed=1215)), seed=1217)
    W.snop(st, 480, 160, 560, 420, p=W.P_SC + 0.05, kolor=(255, 246, 220), alpha=0.26, rot=-16)
    pokrywa(st, t, 430)
    px, py = 626, Y - 24
    W.rz(st, t, "talerz", RZ.talerz(330, "pusty"), px, Y + 10, w=310, p=W.P_PRZOD + 0.004, anchor=(0.5, 1.0))
    p = W.P_PRZOD + 0.006
    _listki(st, t, px, py - 6, p, 0, 1, gotowe=True)
    # kosz przy blacie; listek w kształcie gwiazdy leci do niego łukiem
    W.rz(st, t, "kosz tył", kosz(tyl=True), 966, 706, h=128, p=W.P_PRZOD + 0.010)
    W.rz(st, t, "kosz", kosz(), 966, 706, h=128, p=W.P_PRZOD + 0.016)
    if t < tw:
        k = A.gladko(A.okno(t, -0.2, tw))
        co, cel = 5, (736 + (712 - 736) * k, 366 + (424 - 366) * k)
    elif t < tg - 1.0:
        k = A.gladko(A.okno(t, tw, tw + 0.5))
        co, cel = None, (712 + 26 * k, 424 - 40 * k)
    elif t < tg - 0.55:
        k = A.gladko(A.okno(t, tg - 1.0, tg - 0.55))
        co, cel = None, (738 - 24 * k, 384 + 44 * k)
    else:
        k = A.gladko(A.okno(t, tg - 0.55, tg - 0.12))
        co, cel = (7 if t < tg - 0.12 else None), (714 + 40 * k, 428 - 74 * k)
        k3 = A.gladko(A.okno(t, tg + 0.35, tg + 0.8))
        cel = (cel[0] - 40 * k3, cel[1] + 92 * k3)
    if t >= tw:
        W.rz(st, t, "kwiatek", RZ.listek(34, 5), 640, py - 46, w=38, p=p, anchor=(0.5, 0.5), z=0.09, rot=8 * math.sin((t - tw) * 9) * math.exp(-4 * (t - tw)))
    if t < tg - 0.55:
        W.rz(st, t, "listek gwiazda", RZ.listek(34, 7), 648, py - 22, w=36, p=p, anchor=(0.5, 0.5), rot=10, z=0.085)
    szk = K.lalka(st, t, "Bras", "bras", 790, h=H, flip=-1, przod=cel, tyl=lambda s: (s["bark_tyl"][0] + 26, s["bark_tyl"][1] + 118), kiwa=6 - 10 * A.puls(t, tw + 0.35, 0.2, 0.3, 0.3), oczy=None,
                  mina=[(0.0, "neutral"), (tw + 0.05, "strach"), (tw + 0.8, "radosc"), (tg - 0.5, "neutral"), (tg + 0.5, "radosc")])
    _peseta(st, t, szk, 58, co, rot_l=10 if co == 7 else t * 24)
    k = A.okno(t, tg - 0.12, tg + 0.35)
    if 0 < k:
        x0, y0 = 690, 300
        x, y = x0 + (966 - x0) * k, y0 + (640 - y0) * k * k - 150 * 4 * k * (1 - k) * 0.6
        if k < 1:
            W.rz(st, t, "listek gwiazda", RZ.listek(34, 7), x, y, w=36, p=W.P_PRZOD + 0.013, anchor=(0.5, 0.5), rot=500 * k)
        W.rz(st, t, "listek w koszu", RZ.listek(34, 7), 962, 576 + 6 * math.sin(math.pi * W.clamp((t - tg - 0.35) / 0.3)), w=34, p=W.P_PRZOD + 0.013, anchor=(0.5, 0.5), rot=24) if k >= 1 else None
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.02, 1.01, 0.97))


@KL.klocek
def kosz(w=120, h=140, tyl=False, seed=1219):
    if tyl:
        return KL.sklej(w, h, [(KL.E(w / 2, 14, w / 2 - 4, 12), (92, 74, 56), dict(edge=1)), (KL.P([(8, 14), (w - 8, 14), (w - 22, h - 4), (22, h - 4)]), (70, 56, 44), dict(edge=1))], seed)
    parts = [(KL.P([(4, 20), (w - 4, 20), (w - 20, h - 2), (20, h - 2)]), (176, 138, 92), dict(edge=2, shade=0.14))]
    for i in range(1, 6):
        y = 20 + i * 19
        parts.append((KL.R(8 + i * 2.4, y, w - 8 - i * 2.4, y + 4), (146, 110, 72), dict(cien=0.1)))
    parts.append((KL.R(2, 14, w - 2, 25), (198, 158, 108), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)
