"""Serpentyna letnią nocą: ostatni zakręt, jedno świecące okno, ślad bieżnika pod same drzwi."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, sl

PLENER = True
P_D = P.wzgorza
K.RZEDY["za_szyba"] = P_D + 0.004
DX, DY, DW = 640, 352, 640  # dom: środek, podstawa, szerokość
KD = DW / 900


@KL.klocek
def dzwonek(seed=3801):
    return KL.sklej(60, 74, [(KL.R(27, 2, 33, 16), (110, 90, 60), dict(edge=1)), (KL.P([(20, 18), (40, 18), (48, 48), (54, 56), (6, 56), (12, 48)]), (232, 190, 90), dict(edge=2, shade=0.16)), (KL.E(30, 60, 7, 7), (168, 128, 60), dict(edge=1))], seed)


@KL.klocek
def bieznik_poziomy(seed=3803):
    return RZ.slad_opony(46, 620, (72, 64, 60), zwez=1.0, alfa=235).rotate(90, expand=True)


def s_koda_auto(st, w, t, T):
    A.kadr(st, t, T, "PO", na=(690, 392), do=(560, 330), typ_do="Z", ruch_="przejazd", od=1.5, przez=2.1, pf=P_D, seed=83, wejscie=(0, 30, 1.0))
    W.niebo_barwy(st, (24, 34, 58), (62, 78, 104), t=t, seed=3805, gwiazdy=60, ksiezyc=(0.62, 0.24, 34, (244, 236, 206)))
    W.pas(st, 300, P.gory_dal, (52, 66, 92), amp=50, faza=0.4, okresy=1.5, trawa=False, seed=3807)
    # zbocze: trzy odcinki szutru jeden nad drugim, dom na szczycie
    W.pas(st, 346, P_D - 0.006, (74, 88, 84), amp=10, faza=1.4, okresy=0.8, trawa=True, h=460, seed=3809)
    dol = [(1500, 648), (1100, 636), (700, 622), (400, 606), (300, 580), (296, 548), (380, 524)]
    sr = [(380, 524), (640, 506), (940, 484), (1090, 462), (1126, 432), (1084, 408), (1000, 396)]
    gora = [(1000, 396), (860, 390), (700, 386), (560, 382), (470, 376)]
    for i, (pts, gr) in enumerate(((dol, 44), (sr, 38), (gora, 32))):
        W.nitka(st, t, f"droga {i + 1}", [(x, y + 5) for x, y in pts], P_D + 0.012 - 0.0003 * i, width=gr + 6, color=(58, 60, 66), alpha=1.0)
        W.nitka(st, t, f"droga {i + 1}", pts, P_D + 0.0122 - 0.0003 * i, width=gr, color=(142, 132, 122), alpha=1.0)
    for i, (x, y, h) in enumerate(((160, 470, 60), (820, 452, 44), (560, 470, 40), (1230, 540, 74), (90, 640, 70), (560, 580, 50), (900, 580, 60))):
        W.rz(st, t, f"krzak {i + 1}", KL.drzewo(200, "lisciaste", (62, 80, 72), seed=3811 + i % 3), x, y, h=h, p=P_D + 0.013 + 0.0001 * i, rodzaj="dekoracja")
    for i, x in enumerate((420, 1010)):
        W.rz(st, t, f"murek {i + 1}", RZ.murek(300, 60, (104, 98, 100), seed=3815 + i), x - (150 if i == 0 else -40), 372, w=190, p=P_D + 0.0105, rodzaj="dekoracja")
    # dom: jedno okno świeci, w oknie Bras
    I = 1  # noqa: E741
    x0, y0, x1, y1 = (v * KD for v in RZ.okno_domu(I))
    lx, ty = DX - DW / 2, DY - 300 * KD
    ox, og, od_ = lx + (x0 + x1) / 2, ty + y0, ty + y1
    ts = 2.4
    si = A.gladko(A.okno(t, 3.95, 4.35))
    zd = A.gladko(A.okno(t, 4.4, 4.75))
    W.rz(st, t, "wnętrze w oknie", W.skl(90, 110, [(KL.R(0, 0, 90, 110), (246, 206, 126), dict(edge=0, kind="gladki")), (KL.R(0, 0, 90, 14), (214, 160, 84), dict(edge=0)), (KL.R(44, 40, 90, 46), (150, 100, 60), dict(edge=1))], 3817), ox, od_ + 2, h=y1 - y0 + 8, p=P_D + 0.001, rodzaj="dekoracja", crop=False)
    tx, tyy = ox + 17, og + 0.36 * (y1 - y0)
    hb = 118
    szk = K.lalka(st, t, "Bras w oknie", "bras", ox - 13 - 16 * (1 - A.gladko(A.okno(t, 2.7, 3.6))), h=hb, y=od_ + 0.60 * hb, rzad="za_szyba", przod=(lambda s: (s["bark_przod"][0] + 11 + (tx - 1 - s["bark_przod"][0] - 11) * si * (1 - zd) + 5 * zd, s["bark_przod"][1] + 30 + (tyy - 1 - s["bark_przod"][1] - 30) * si * (1 - zd) - 20 * zd)), tyl=10, kiwa=-7 * si * (1 - zd), mina=[(0.0, "neutral"), (4.8, "zdziwienie")])
    hx, hy = szk["przod"]["dlon"]
    pt = P_D + 0.0052
    if zd <= 0:
        W.rz(st, t, "talerz na półce", RZ.talerz_stoi(120), tx, tyy, w=20, p=pt, anchor=(0.5, 0.94))
    else:
        W.rz(st, t, "talerz na półce", RZ.talerz_stoi(120), hx + 2, hy, w=20, p=pt, anchor=(0.5, 0.94))
    W.rz(st, t, "talerz drugi", RZ.talerz_stoi(120), tx + 13, tyy, w=18, p=pt - 0.0004, anchor=(0.5, 0.94))
    W.rz(st, t, "dom na szczycie", RZ.dom_z_bliska(900, 300, kamien=(92, 88, 92), rama=(44, 44, 52), dach=(70, 68, 78), wyciete=(I,), jasne=(), drzwi=True), DX, DY, w=DW, p=P_D + 0.008, rodzaj="dekoracja", crop=False)
    W.poswiata(st, ox, (og + od_) / 2, 230, P_D + 0.009, 0.42, (1.0, 0.80, 0.46))
    W.plama_swiatla(st, ox, 384, 150, 24, p=P_D + 0.0126, alpha=0.5)
    # dzwonek przy drzwiach
    dxx, dyy = lx + 0.215 * DW, ty + 0.30 * 300 * KD
    td = 4.8
    kol = 24 * math.sin((t - td) * 24) * math.exp(-2.6 * (t - td)) if t > td else 0
    W.rz(st, t, "dzwonek", dzwonek(), dxx, dyy, h=25, p=P_D + 0.010, anchor=(0.5, 0.04), rot=kol)
    if td < t < td + 0.7:
        q = (t - td) / 0.7
        for a in (-50, 0, 50, 130, 180, 230):
            r = math.radians(a)
            W.nitka(st, t, "dzwoni", [(dxx + (17 + 7 * q) * math.cos(r), dyy + 13 + (17 + 7 * q) * math.sin(r)), (dxx + (22 + 11 * q) * math.cos(r), dyy + 13 + (22 + 11 * q) * math.sin(r))], P_D + 0.0102, width=2.4, color=(255, 232, 160), alpha=1 - q)
    # auto: ostatni zakręt, prosta pod dom, stop pod oknem
    TR = [(980, 487), (1080, 466), (1120, 440), (1090, 412), (1000, 399), (800, 392), (600, 388)]
    q = W.clamp((t + 0.55) / (ts + 0.55))
    q = 1 - (1 - q) ** 1.7
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(TR, TR[1:])]
    s_ = q * sum(L)
    dr = s_
    x, y = TR[-1]
    for a, b, l in zip(TR, TR[1:], L):
        if s_ <= l:
            x, y = a[0] + (b[0] - a[0]) * s_ / l, a[1] + (b[1] - a[1]) * s_ / l
            break
        s_ -= l
    # ślad bieżnika: za autem, a po zatrzymaniu widać go od zakrętu pod same drzwi
    if x < 1000:
        dl = 1010 - (x + 40)
        if dl > 14:
            im = bieznik_poziomy()
            for j, y_ in enumerate((-5, 6)):
                n = int(math.ceil(dl / 200))
                for m in range(n):
                    a0 = x + 40 + 200 * m
                    szer = min(200, 1010 - a0)
                    if szer > 12:
                        W.rz(st, t, "opona ślad bieżnika", W.przytnij(im, 0, 0, int(620 * szer / 200), 46), a0, 396 + y_ + (a0 - 600) * 0.012, w=szer, p=P_D + 0.0128, anchor=(0.0, 0.5), crop=False, shadow=None)
    obr = A.tor(t, (-0.28, 1.0), (0.02, -1.0))
    sx = obr if abs(obr) > 0.08 else 0.08
    H = 74
    drz = 0.6 * math.sin(t * 40) * (1 - A.okno(t, ts, ts + 0.5))
    ham = 2.2 * A.puls(t, ts - 0.1, 0.12, 0.05, 0.3)
    W.auto(st, t, "auto", x, y + 9, H, rodzaj="dzis", kolor=(120, 132, 140), droga=-dr, sx=sx, p=P_D + 0.016, skok=drz, przechyl=ham, swiatla=0.9)
    # za kierownicą sam kapelusz
    W.rz(st, t, "kapelusz za kierownicą", RZ.kapelusz("kapelusz", 110, (52, 46, 48), (120, 58, 50)), x + sx * 4, y + 9 - H + H * 0.355 - drz + 0.8 * math.sin(t * 9) * (t < ts), w=25 * abs(sx), p=P_D + 0.0172, rot=ham)
    W.rz(st, t, "kołnierz za kierownicą", W.skl(40, 24, [(KL.P([(6, 22), (10, 4), (30, 4), (34, 22)]), (70, 66, 70), dict(edge=1))], 3831), x + sx * 4, y + 9 - H + H * 0.43 - drz, w=20 * abs(sx), p=P_D + 0.0171, rot=ham)
    # światła omiatają zbocze
    kier = 1 if sx > 0 else -1
    fx, fy = x + sx * 66, y - 22
    W.snop(st, fx, fy, 330, w=150, p=P_D + 0.017, kolor=(255, 226, 154), alpha=0.42, rot=(-84 if kier > 0 else 84) + 16 * math.sin(t * 1.2) * (t < 0.6))
    for i in range(7):  # świetliki
        r = KL.random.Random(i + 5)
        a = 0.5 + 0.5 * math.sin(t * (2 + r.random()) + i * 1.7)
        W.poswiata(st, r.uniform(200, 1100) + 20 * math.sin(t * 0.7 + i), r.uniform(430, 640) + 12 * math.cos(t + i), 14, P_D + 0.018, 0.9 * a, (0.9, 1.0, 0.5))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.14, extra=(0.98, 1.0, 1.06))


K.RZEDY["w_aucie"] = P_D + 0.0155
