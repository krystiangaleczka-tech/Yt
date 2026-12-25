"""Sala konferencyjna: stół jak boisko z mapą Ameryki Północnej, trzynaście chorągiewek i trzynaście kopert."""
import math

import rzeczy as RZ
import wspolne as W
from mapa import stol_z_mapa
from wspolne import A, K, KL, sl


@KL.klocek
def ameryka(seed=2201):
    """Mapa Ameryki Północnej: uproszczony ląd z papieru, granice stanów cienką kreską, jeziora."""
    w, h = 1700, 760
    lad = [(170, 60), (420, 40), (760, 70), (960, 40), (1230, 60), (1420, 130), (1560, 120), (1600, 200), (1440, 280), (1400, 360), (1290, 420), (1270, 520), (1330, 640), (1270, 650), (1180, 540), (1020, 540), (960, 620), (1000, 730), (900, 740), (760, 600), (610, 560), (430, 540), (320, 430), (250, 280), (190, 180)]
    parts = [(KL.R(2, 2, w - 2, h - 2), (190, 214, 220), dict(edge=2, kind="gladki")), (KL.P(lad), (222, 226, 206), dict(edge=3)), (KL.P([(300, 270), (1400, 270), (1290, 420), (1270, 520), (1180, 540), (1020, 540), (960, 620), (760, 600), (610, 560), (430, 540), (320, 430)]), (158, 190, 170), dict(edge=2, contrast=0.6)),
             (KL.E(1010, 270, 54, 22), (150, 186, 200), dict(edge=1, cien=0.0)), (KL.E(1110, 300, 40, 18), (150, 186, 200), dict(edge=1, cien=0.0)), (KL.E(1190, 280, 34, 13), (150, 186, 200), dict(edge=1, cien=0.0))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for x in (420, 540, 660, 780, 900, 1020, 1140, 1250):
            d.line([(x, 276), (x + 8, 400), (x - 6, 536)], fill=(118, 150, 130, 220), width=3)
        for y in (350, 430, 500):
            d.line([(330 + (y - 350) * 0.6, y), (1330 - (y - 350) * 0.6, y - 6)], fill=(118, 150, 130, 220), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def choragiewka(kolor=(224, 123, 57), seed=2203):
    w, h = 90, 140
    return KL.sklej(w, h, [(KL.R(12, 6, 19, h - 2), (110, 100, 92), dict(edge=1)), (KL.P([(18, 8), (86, 26), (18, 52)]), kolor, dict(edge=2)), (KL.E(15, 7, 7, 7), (226, 200, 120), dict(edge=1))], seed)


@KL.klocek
def kanapka(gryz=0, seed=2205):
    w, h = 170, 110
    parts = [(KL.P([(8, 92), (160, 92), (150, 106), (20, 106)]), (222, 176, 112), dict(edge=2)), (KL.P([(4, 84), (30, 78), (60, 90), (92, 78), (126, 90), (166, 80), (160, 94), (10, 96)]), (126, 168, 92), dict(edge=1)), (KL.R(12, 70, 158, 82), (224, 120, 110), dict(edge=1)), (KL.P([(10, 66), (162, 62), (158, 74), (14, 76)]), (244, 208, 110), dict(edge=1)), (KL.M(KL.E(85, 52, 76, 26), KL.R(12, 50, 158, 66)), (214, 160, 96), dict(edge=2, shade=0.18))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def kubek_kawy(seed=2207):
    return KL.sklej(70, 74, [(KL.L([(48, 26), (64, 30), (62, 48), (48, 52)], 7), (244, 240, 230), dict(edge=1)), (KL.P([(8, 14), (52, 14), (48, 70), (12, 70)]), (244, 240, 230), dict(edge=2, shade=0.14)), (KL.E(30, 14, 22, 6), (110, 70, 46), dict(edge=1))], seed)


def s_t_trzynascie(st, w, t, T):
    ta, td, tt = sl("t_trzynascie", "America"), sl("t_trzynascie", "deal"), sl("t_trzynascie", "that")
    A.kadr(st, t, T, "PP", na=(560, 420), do=(730, 420), ruch_="panorama", seed=65, od=0.4, przez=5.2, wejscie=(-40, 0, 0.9), wstrzas=[(tt, 6)])
    W.wnetrze(st, (221, 230, 232), wzor="panele", wzor_kolor=(209, 220, 223), gzyms=(-20, (170, 190, 192)), cokol=(570, (143, 176, 160)), okna=[((120, 40, 420, 300), (170, 190, 192), (3, 1), KL.widok(360, 320, "miasto", "dzien", seed=2209)), ((860, 40, 1160, 300), (170, 190, 192), (3, 1), KL.widok(360, 320, "miasto", "dzien", seed=2210))], podl=("wykladzina", (150, 172, 168)), seed=2211)
    W.lampa(st, t, 640, KL.lampa("jarzeniowka", (236, 240, 236)), h=60, y=10, alpha=0.26, w_swiatla=760)
    # ludzie za stołem: urzędnik, burmistrz i ten z kanapką
    pat = A.gladko(A.okno(t, 0.4, 0.8))
    K.lalka(st, t, "urzędnik", "urzednik", 300, h=330, przod=(lambda s: (s["bark_przod"][0] + 60, s["bark_przod"][1] + 84)), tyl=20, kiwa=8 * math.sin(t * 2.6), mina=[(0.0, "neutral"), (ta, "radosc")])
    K.lalka(st, t, "burmistrz", "burmistrz", 640, h=346, przod=(lambda s: (s["bark_przod"][0] + 46, s["bark_przod"][1] + 60 - 34 * A.puls(t, td, 0.2, 0.7, 0.3))), tyl=24, kiwa=6 * math.sin(t * 2.2 + 1), mina=[(0.0, "neutral"), (td, "radosc")])
    y0, wys = 512, 120
    odsk = A.puls(t, tt + 0.02, 0.05, 0.3, 0.4)
    je = A.puls(t, tt - 1.2, 0.5, 0.42, 0.12)
    stol_x = 1000
    K.lalka(st, t, "dyrektor", "dyrektor_mlody", 1016, h=336, flip=-1, lean=5 * odsk, lift=12 * odsk, przod=(lambda s: (stol_x + 26 + (s["bark_przod"][0] - 40 - stol_x - 26) * odsk, y0 + 14 + (s["bark_przod"][1] + 10 - y0 - 14) * odsk)), tyl=(lambda s: (s["bark_tyl"][0] - 40, s["bark_tyl"][1] + 90)), kiwa=10 * (1 - odsk) - 8 * odsk, mina=[(0.0, "neutral"), (tt - 1.0, "radosc"), (tt, "strach")])
    stol_z_mapa(st, t, ameryka(), y=y0, wys=wys, w=1180, front=(170, 150, 126))
    p = W.P_PRZOD + 0.004
    g = lambda u, v: (640 + (u - 0.5) * 1180, y0 + wys * v)  # noqa: E731
    # opona pod kawą na rogu mapy
    W.rz(st, t, "opona pod kawą", RZ.opona_lezy(200, 80), 150, y0 + 100, w=112, p=p)
    W.rz(st, t, "kubek kawy", kubek_kawy(), 152, y0 + 72, h=62, p=p + 0.0004)
    W.SW.para(st, t, 148, y0 + 4, p=p + 0.001, n=3, wys=50, szer=8, alpha=0.35, seed=3, h=12)
    W.rz(st, t, "kubek drugi", kubek_kawy(seed=2208), 470, y0 + 34, h=46, p=W.P_PRZOD + 0.001)
    W.rz(st, t, "talerz kanapki", RZ.talerz(200, "pusty"), stol_x - 20, y0 + 92, w=170, p=p, anchor=(0.5, 0.8))
    W.rz(st, t, "kanapka", kanapka(), stol_x - 20, y0 + 86 + 5 * odsk, w=128, p=p + 0.0006, sy=1 - 0.10 * odsk)
    # dwanaście chorągiewek: cztery już lecą, od „America” sypie się reszta; potem koperty
    M = ((0.24, 0.55), (0.31, 0.78), (0.37, 0.50), (0.43, 0.72), (0.49, 0.56), (0.55, 0.80), (0.60, 0.50), (0.66, 0.66), (0.70, 0.52), (0.36, 0.30), (0.52, 0.28), (0.66, 0.26))
    chw = [-0.12, 0.22, 0.75, 1.3] + [ta - 0.05 + 0.17 * i for i in range(8)]
    kol = ((224, 123, 57), (143, 176, 160), (224, 178, 74), (98, 140, 150))
    for i, ((u, v), c) in enumerate(zip(M, chw)):
        if t < c - 0.02:
            continue
        x, y = g(u, v)
        f = W.clamp((t - c) / 0.2)
        drg = 9 * math.sin((t - c - 0.2) * 26) * math.exp(-6 * max(0, t - c - 0.2)) * (f >= 1)
        W.rz(st, t, f"chorągiewka {i + 1}", choragiewka(kol[i % 4]), x, y - 330 * (1 - f * f), h=84, p=p + 0.0008 + 0.004 * v, anchor=(0.17, 0.99), rot=drg)
        ce = td - 0.2 + 0.055 * i
        if t > ce:
            f = W.clamp((t - ce) / 0.24)
            W.rz(st, t, f"koperta {i + 1}", RZ.koperta(330, 210, adres=()), x + 20, y + 7 - 260 * (1 - f * f), w=46, p=p + 0.0012 + 0.004 * v, rot=(-10, 8, -4, 12)[i % 4] + 140 * (1 - f))
    # trzynasta: w kanapkę, i ona też dostaje kopertę
    if t > tt - 0.22:
        f = W.clamp((t - tt + 0.22) / 0.22)
        W.rz(st, t, "chorągiewka 13", choragiewka(kol[0]), stol_x - 22, y0 + 56 - 380 * (1 - f * f) + 5 * odsk, h=96, p=p + 0.006, anchor=(0.17, 0.99), rot=11 * math.sin((t - tt) * 22) * math.exp(-4 * max(0, t - tt)))
    if t > tt + 0.35:
        f = W.clamp((t - tt - 0.35) / 0.24)
        W.rz(st, t, "koperta 13", RZ.koperta(330, 210, adres=()), stol_x - 86, y0 + 100 - 260 * (1 - f * f), w=52, p=p + 0.0064, rot=-8 + 140 * (1 - f))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(0.99, 1.0, 1.02))
