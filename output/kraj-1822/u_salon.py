"""Miejsce „salon”: kanapa, która składa się w mokry londyński bruk (budzisz; później kanapa i klamra)."""
import math

import rysunki_kraj as D
import rzeczy as RZ
from rysunki_kraj import ZLOTO, hat, kawalek, klej, nowy, pr_, px
from wspolne import (Image, ImageDraw, ImageFilter, Kamera, arkusz, back, bohater, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, szum, tor, wej, winieta, wyh, zrob)

RY = arkusz()
GR = 806  # tylna krawędź podłogi i bruku
NOC = (0.76, 0.92, 0.96)


@RY
def pokoj(z):
    """Pół salonu (ściana, listwa, podłoga); z = −1 lewa z oknem, 1 prawa z obrazem i lampą. Kotwica: dolny róg przy zewnętrznej krawędzi."""
    w, h = 940, 1080
    im = kawalek(w, h, pr_(-6, -6, w + 6, 860), (70, 88, 118), 11, edge=0, contrast=0.8)
    d = ImageDraw.Draw(im)
    for x in range(24, w, 58):  # tapeta w paski
        d.rectangle([px(x), 0, px(x + 20), px(846)], fill=(84, 104, 136, 150))
    im = klej(im, kawalek(w, h, pr_(-6, 826, w + 6, 862), (222, 206, 178), 12, edge=2))
    im = klej(im, kawalek(w, h, pr_(-6, 858, w + 6, h + 6), (146, 98, 66), 13, edge=0))
    for j, y in enumerate((900, 956, 1020)):
        kr = [((0, y), (w, y))] + [((x + 90 * (j % 2), y), (x + 90 * (j % 2) - 8, y + 56)) for x in range(40, w, 210)]
        RZ.kr(im, kr, (84, 50, 36), 0.8, 2.6)
    if z < 0:
        im = klej(im, kawalek(w, h, pr_(330, 250, 640, 640), (232, 218, 190), 14, edge=4))
        for a in (0, 1):
            im = klej(im, kawalek(w, h, pr_(350 + a * 138, 270, 480 + a * 138, 620), (34, 44, 78), 15 + a, "gladki", edge=2))
        dd = ImageDraw.Draw(im)
        for j in range(9):  # nowoczesne miasto za oknem
            x, hh = 354 + j * 29, (150, 220, 120, 190, 250, 140, 210, 170, 230)[j]
            dd.rectangle([px(x), px(620 - hh), px(x + 24), px(619)], fill=(52, 60, 96, 255))
            for q in range(3, int(hh / 22)):
                if (q * 7 + j * 3) % 3:
                    dd.rectangle([px(x + 5 + 8 * (q % 2)), px(620 - q * 21), px(x + 10 + 8 * (q % 2)), px(630 - q * 21)], fill=(250, 206, 112, 255))
        im = klej(im, kawalek(w, h, pr_(478, 262, 492, 630), (232, 218, 190), 17, edge=1))
        for a, s in ((300, 1), (670, -1)):
            m = kawalek(w, h, krzywa([(a - 40, 226), (a + 50, 226), (a + 50 + 16 * s, 420), (a + 30, 690), (a - 46, 690), (a - 30, 420)], 5), (192, 86, 74), 18 + s, "gnieciony", edge=4)
            im = klej(im, m)
            hat(im, a - 20, 260, 9, 8, 46, 4, 40, (110, 40, 40), 0.6, 2)
        im = klej(im, kawalek(w, h, pr_(230, 214, 740, 232), (150, 100, 62), 21, edge=2))
    else:
        im = klej(im, kawalek(w, h, pr_(250, 300, 560, 520), (120, 74, 44), 22, edge=4))
        im = klej(im, kawalek(w, h, pr_(268, 318, 542, 502), (246, 190, 120), 23, "gladki", edge=2))
        im = klej(im, kawalek(w, h, krzywa([(268, 450), (340, 436), (430, 446), (542, 432), (542, 502), (268, 502)], 5), (70, 150, 166), 24, "gladki", edge=2))
        im = klej(im, kawalek(w, h, [(D_ + 405, 380 + e) for D_, e in RZ.elipsa_(0, 0, 32, 32)], (240, 120, 74), 25, "gladki", edge=1))
        g = Image.new("L", im.size, 0)
        ImageDraw.Draw(g).ellipse([px(560), px(270), px(900), px(640)], fill=120)
        q = Image.new("RGBA", im.size, (255, 214, 130, 0))
        q.putalpha(g.filter(ImageFilter.GaussianBlur(px(44))))
        im.alpha_composite(q)
        im = klej(im, kawalek(w, h, pr_(724, 420, 736, 900), (52, 40, 46), 26, edge=1))
        im = klej(im, kawalek(w, h, krzywa([(684, 912), (730, 890), (776, 912)], 6), (52, 40, 46), 27, edge=1))
        im = klej(im, kawalek(w, h, [(690, 340), (770, 340), (812, 452), (648, 452)], (255, 224, 146), 28, "gladki", edge=3))
        hat(im, 770, 350, 8, 4, 12, 8, 12, (196, 146, 60), 0.6, 2)
    return zrob(im, (0 if z < 0 else w, h), 1.0, kontur=2.6)[0]


@RY
def kanapa():
    """Kanapa z poduchami. Kotwica: środek dołu."""
    w, h, k = 760, 380, (206, 112, 66)
    im = nowy(w, h)
    for x in (70, 660):
        im = klej(im, kawalek(w, h, [(x, 340), (x + 30, 340), (x + 24, 378), (x + 8, 378)], (92, 58, 42), 31 + x, edge=2))
    im = klej(im, kawalek(w, h, krzywa([(64, 190), (70, 40), (130, 14), (380, 8), (630, 14), (690, 40), (696, 190), (690, 300), (70, 300)], 6), sh(k, 0.9), 33, edge=5))
    RZ.kr(im, [((380, 16), (380, 200))], sh(k, 0.45), 0.8, 3)
    for a in (230, 530):
        for y in (70, 130):
            im = klej(im, kawalek(w, h, RZ.elipsa_(a, y, 9, 8), sh(k, 0.7), a + y, "gladki", edge=1), 0.2)
            RZ.kr(im, [((a, y), (a + 40 * math.cos(q), y + 28 * math.sin(q))) for q in (0.4, 1.4, 2.6, 3.8, 5.2)], sh(k, 0.5), 0.5, 2)
    for a in (0, 1):
        im = klej(im, kawalek(w, h, krzywa([(86 + a * 296, 204), (230 + a * 296, 188), (376 + a * 296, 204), (374 + a * 296, 268), (88 + a * 296, 268)], 6), sh(k, 1.12), 34 + a, edge=5))
    im = klej(im, kawalek(w, h, pr_(60, 258, 700, 344), k, 36, edge=5))
    hat(im, 90, 274, 60, 10, 0, 6, 22, sh(k, 0.45), 0.5, 2)
    for z in (0, 1):
        q = [(20, 176), (52, 142), (96, 152), (110, 190), (106, 348), (24, 348)]
        im = klej(im, kawalek(w, h, krzywa([(x if not z else w - x, y) for x, y in q], 6), sh(k, 1.05), 38 + z, edge=5))
        hat(im, 34 if not z else w - 98, 200, 10, 0, 13, 20, -7, sh(k, 0.45), 0.6, 2)
    return zrob(im, (w / 2, 374), 1.0, kontur=3.0)[0]


@RY
def telefon(txt=""):
    """Telefon ekranem do widza, z poświatą. Kotwica: środek."""
    w, h = 220, 260
    im = nowy(w, h)
    g = Image.new("L", im.size, 0)
    ImageDraw.Draw(g).ellipse([px(30), px(30), px(190), px(230)], fill=130)
    q = Image.new("RGBA", im.size, (170, 220, 255, 0))
    q.putalpha(g.filter(ImageFilter.GaussianBlur(px(18))))
    im.alpha_composite(q)
    im = klej(im, kawalek(w, h, krzywa([(72, 62), (110, 60), (148, 62), (150, 130), (148, 198), (110, 200), (72, 198), (70, 130)], 5), (36, 34, 46), 41, "gladki", edge=2))
    im = klej(im, kawalek(w, h, pr_(80, 74, 140, 184), (178, 224, 244), 42, "gladki", edge=1), 0.1)
    for j in range(4):
        RZ.kr(im, [((88, 92 + j * 22), (132 - 12 * (j % 2), 92 + j * 22))], (74, 120, 160), 1, 7)
    return zrob(im, (110, 130), 1.0, kontur=2.4, cien_=False)[0]


@RY
def guzik():
    im = kawalek(60, 60, RZ.elipsa_(30, 30, 24, 24), (206, 150, 74), 51, "gladki", edge=3)
    ImageDraw.Draw(im).ellipse([px(13), px(13), px(47), px(47)], outline=(120, 76, 34, 255), width=px(2.6))
    for x, y in ((24, 24), (36, 24), (24, 36), (36, 36)):
        ImageDraw.Draw(im).ellipse([px(x - 3.4), px(y - 3.4), px(x + 3.4), px(y + 3.4)], fill=(70, 40, 24, 255))
    return zrob(im, (30, 30), 1.0, kontur=2.6)[0]


# ---------- budzisz ----------
SKLADA, KAN, SPADA, LAD, ROK, KIESZ, GUZ, MAPA_, OCZY, KOM = 0.42, 1.12, 1.30, 1.62, 2.30, 3.16, 3.96, 4.86, 5.72, 7.66
HX, HY0, HY1, S = 372, 762, 884, 0.62


def londyn(can, t, kam, t0, wsch=True):
    """Mokra ulica: katedra i domy wstają jak rozkładana książka od chwili t0."""
    up = lambda od: back(pr(t, t0 + od, 0.42), 1.5) if wsch else 1.0
    klad(can, RZ.odcien(D.katedra(), NOC), 60, 880, kam, 0.42, 0, 1.0, 1.0 * up(0.1))
    for i, (v, x, s) in enumerate(((1, -430, 0.8), (3, -230, 0.92), (0, 170, 0.80), (2, 390, 0.95), (3, 610, 0.86), (1, 830, 0.92), (0, 1060, 0.98), (2, 1270, 1.1))):
        klad(can, RZ.odcien(D.dom(v), NOC), x, 880, kam, 0.62, 0, s, s * up(0.14 + 0.05 * abs(i - 3)))
    klad(can, RZ.bruk(), 400, GR + 420 * (1 - ease(pr(t, t0 - 0.1, 0.3))) * wsch, kam, 1)
    for x, y, s in ((60, 930, 0.9), (830, 900, 1.1), (1130, 960, 0.8)):
        klad(can, RZ.kaluza(), x, y, kam, 1, 0, s * up(0.3), s)


def budzisz(t):
    """Bohater śpi z telefonem · ściany składają się na boki, za nimi wstaje Londyn · kanapa znika spod niego, spada na bruk (chlap) ·
    na „1822” z góry zjeżdża tabliczka · na „no money” wyciąga dłoń z kieszeni: jest w niej guzik, spada i toczy się do kałuży ·
    na „map” rozwija mapę i patrzy przez dziurę na nas · na koniec z dziury wylatuje komar, on odprowadza go wzrokiem."""
    kam = Kamera(*tor(t, [(0, (380, 640, 1.16)), (0.5, (384, 640, 1.12)), (LAD, (390, 610, 1.0)), (KIESZ, (384, 620, 1.04)), (KIESZ + 0.7, (392, 660, 1.26)), (MAPA_ - 0.1, (392, 660, 1.26)), (OCZY + 0.3, (374, 566, 1.80)), (KOM, (374, 566, 1.88)), (9.2, (380, 572, 1.76))]),
                 8 * math.exp(-8 * (t - LAD)) * (t > LAD) * math.sin(t * 70), 10 * math.exp(-8 * (t - LAD)) * (t > LAD) * math.cos(t * 57))
    v = int(t * 8 + 1e-6) % 3
    can = plotno((74, 98, 122), 21)
    londyn(can, t, kam, SKLADA + 0.18)
    klad(can, RZ.odcien(D.latarnia(), (0.86, 0.95, 1)), 640, 870, kam, 0.9, 0, 0.9, 0.9 * back(pr(t, 1.0, 0.35)))
    k = pr(t, SKLADA, 0.62)
    if k < 1:  # ściany: drgnięcie, potem składają się na boki
        q = 1 - wej(k)
        dr = 1.2 * math.sin(t * 60) * (t > SKLADA - 0.2) * (k < 0.2)
        for z in (-1, 1):
            klad(can, RZ.odcien(pokoj(z), (lerp(0.5, 1, q),) * 3), 400 + z * 940 + dr, 1080 + GR - 858, kam, 1, 0, q, 1 + 0.05 * (1 - q))
    ks = 1 - wej(pr(t, KAN, 0.20))
    if ks > 0.02:
        klad(can, kanapa(), HX + 8, 974, kam, 1, 0, 1 + 0.10 * (1 - ks), ks)
    # bohater
    y = HY0 if t < SPADA else lerp(HY0, HY1, wej(pr(t, SPADA, LAD - SPADA))) + drga(t, LAD, -16, 3, 7)
    spi = t < KAN + 0.04
    odd = 0.012 * math.sin(t * (2.2 if spi else 3))
    sq = tor(t, [(0, 0), (KAN, 0), (SPADA, 0.07, wyh), (LAD, 0.05), (LAD + 0.07, -0.13), (LAD + 0.35, 0, back)]) if t < LAD + 0.4 else 0
    gz = tor(t, [(0, 15), (KAN - 0.02, 17), (KAN + 0.14, -4, wyh), (LAD, 3), (LAD + 0.1, 10), (2.0, -8), (2.6, -6), (2.9, 4), (KIESZ + 0.7, 7), (GUZ + 0.5, 8), (MAPA_, 0), (9.2, 0)]) + 1.0 * szum(t, 3, 1.2)
    mina = "zdziwienie" if KAN + 0.04 <= t < 2.1 or KOM + 0.05 < t < KOM + 0.7 else "neutral"
    wz = (0, 0) if spi else (-6, -2) if t < 2.24 else (3, -6) if t < KIESZ else (6, 5) if t < GUZ + 0.12 else (6, 7) if t < 4.6 else (0, 5) if t < OCZY else (0.01, 0) if t < KOM + 0.05 else (6, -3) if t < 8.3 else (0.01, 0)
    kr = 2.0 * szum(t, 5, 1.1)
    pd = tor(t, [(0, (HX + 74, 700)), (KAN, (HX + 74, 704)), (KAN + 0.14, (HX + 190, 560), wyh), (LAD, (HX + 170, 640)), (LAD + 0.12, (HX + 118, 902)), (KIESZ - 0.3, (HX + 118, 900)), (KIESZ, (HX + 44, 826)), (KIESZ + 0.14, (HX + 40, 836)), (KIESZ + 0.46, (HX + 176, 716), back),
                 (GUZ + 0.4, (HX + 176, 716)), (MAPA_ - 0.2, (HX + 26, 770)), (MAPA_, (HX + 30, 770)), (MAPA_ + 0.24, (HX + 178, 740), back), (OCZY - 0.3, (HX + 178, 740)), (OCZY, (HX + 188, 540), back), (9.2, (HX + 188, 540))])
    ld = tor(t, [(0, (HX - 40, 664)), (KAN, (HX - 40, 666)), (KAN + 0.14, (HX - 190, 560), wyh), (LAD, (HX - 170, 640)), (LAD + 0.12, (HX - 118, 902)), (MAPA_ - 0.5, (HX - 118, 902)), (MAPA_ - 0.2, (HX - 26, 770)), (MAPA_, (HX - 30, 770)), (MAPA_ + 0.24, (HX - 178, 740), back), (OCZY - 0.3, (HX - 178, 740)),
                 (OCZY, (HX - 188, 540), back), (9.2, (HX - 188, 540))])
    pd, ld = ((q[0] + kr, q[1] + 2 * math.sin(t * 2.3)) for q in (pd, ld))

    st = tor(t, [(0, -1), (KAN, -1), (KAN + 0.08, 1), (LAD, 1), (LAD + 0.08, -1), (KIESZ + 0.14, -1), (KIESZ + 0.30, 1), (MAPA_ - 0.36, 1), (MAPA_ - 0.24, -1), (MAPA_ + 0.04, -1), (MAPA_ + 0.16, 1)])  # łokcie: na zewnątrz albo w dół

    def rzeczy(can, info):
        if t < KAN + 0.10:
            klad(can, telefon(), ld[0] + 4, ld[1] - 26, kam, 1, -8 + 2 * math.sin(t * 2), 0.72, 0.72)
        if t > MAPA_ - 0.2:  # mapa między dłońmi
            roz = clamp((pd[0] - ld[0]) / 366, 0.05, 1.03)
            klad(can, RZ.mapa_reczna(), (pd[0] + ld[0]) / 2, (pd[1] + ld[1]) / 2 - 14, kam, 1, 0.8 * math.sin(t * 1.7) + drga(t, MAPA_ + 0.2, 3, 3, 4), 0.66 * roz, 0.66)

    bohater(can, t, v, kam, HX, y, dict(sq=sq + odd, grot=gz, mina=mina, wz=wz, mrug=spi or mrugniecie(t, 2.86, 5.1, 6.9, 8.66), s=S, P=(pd, st), L=(ld, -st if t < KIESZ or t > MAPA_ - 0.2 else 1), dP="otwarta" if KIESZ + 0.2 < t < MAPA_ - 0.4 else "piesc",
                                        nogi="siedzi" if t < SPADA + 0.12 else "ziemia", zza="LP" if t > MAPA_ - 0.2 else ""), rzeczy)
    if KIESZ + 0.2 < t:  # guzik: na dłoni, spada, dwa razy odbija się i toczy
        u = t - GUZ
        if u < 0:
            gx, gy, gr = pd[0] + 4, pd[1] - 40, 0
        else:
            gx = pd[0] + 4 + 180 * min(u, 1.0) if u < 1.0 else pd[0] + 184
            pod = 930
            y0 = 676
            tt = [math.sqrt(2 * (pod - y0) / 2600)]
            if u < tt[0]:
                gy = y0 + 1300 * u * u
            elif u < tt[0] + 0.34:
                w = (u - tt[0]) / 0.34
                gy = pod - 90 * 4 * w * (1 - w)
            elif u < tt[0] + 0.56:
                w = (u - tt[0] - 0.34) / 0.22
                gy = pod - 30 * 4 * w * (1 - w)
            else:
                gy = pod
            gx = HX + 180 + 150 * wyh(clamp(u / 1.1))
            gr = 520 * wyh(clamp(u / 1.1))
        klad(can, guzik(), gx, gy, kam, 1.02, gr, 0.82, 0.82)
    if LAD < t < LAD + 0.42:
        u = (t - LAD) / 0.42
        klad(can, RZ.chlap(int(u * 3) % 2), HX, 984, kam, 1.04, 0, 0.9 + 0.7 * u, 1.3 * math.sin(math.pi * min(1, u * 0.9 + 0.12)), 1 - u ** 3)
    if t < 1.05:  # Zzz
        for j in range(3):
            u = (t * 0.55 + j / 3 + 0.25) % 1
            klad(can, RZ.dymek("Z", 40), HX + 116 + 60 * u + 8 * math.sin(t * 3 + j), 410 - 110 * u, kam, 1.03, 14 * math.sin(t * 2 + j), 0.5 + 0.7 * u, 0.5 + 0.7 * u, math.sin(math.pi * u) * (1 - pr(t, 0.8, 0.25)))
    yt = tor(t, [(ROK, -120), (ROK + 0.26, 262, wej), (ROK + 0.6, 240, back), (KIESZ - 0.02, 240), (KIESZ + 0.34, -160, wej)]) + drga(t, ROK + 0.26, 12, 3, 5)
    if ROK < t < KIESZ + 0.4:  # LONDON 1822 na sznurkach
        from wspolne import sznur
        rt = 1.4 * math.sin(t * 1.9) + drga(t, ROK + 0.26, 5, 2, 2.6)
        for z in (-1, 1):
            sznur(can, kam, (180 + z * 130, 60), (180 + z * 130, yt + 14))
        klad(can, RZ.tabliczka("LONDON, 1822", 52), 180, yt, kam, 1.02, rt)
    if t > KOM:  # komar z dziury w mapie
        u = t - KOM
        kx, ky = HX + 60 + 330 * u + 16 * math.sin(u * 13), 600 - 90 * u - 60 * math.sin(u * 5)
        klad(can, D.komar(int(t * 24) % 2), kx, ky, kam, 1.05, 0, 0.6 * back(pr(u, 0, 0.12)), 0.6 * back(pr(u, 0, 0.12)))
    RZ.deszcz(can, t, 60, clamp((t - SKLADA) / 0.6))
    winieta(can, (10, 18, 34), 160)
    return koniec(can, kam)


def dz_budzisz(S):
    from dzwieki import deszcz, komar, papier, plusk, pop, stuk, swist, szum, ton, dzwon, skrzyp
    S.dodaj(szum(0.9, 90, 420, lambda u: abs(math.pi * 0 + 1) * 0 + 0.6 * (u < 2)), 0, 0.05)
    S.dodaj(ton(110, 84, 0.42, 1.5, 0.12, ((1, 1), (2, 0.5), (3, 0.3))), 0.02, 0.14)  # chrapnięcie
    S.dodaj(papier(0.55), SKLADA, 0.42)
    S.dodaj(swist(0.6, 300, 1800), SKLADA, 0.34)
    for j in range(8):
        S.dodaj(pop(300 + 40 * j), SKLADA + 0.34 + 0.05 * j, 0.14, -300 + 200 * j)
    S.dodaj(papier(0.18), KAN, 0.4)
    S.dodaj(ton(900, 220, 0.32, 1.5, 0.02), SPADA, 0.16)
    S.dodaj(plusk(0.7), LAD, 0.6)
    S.dodaj(stuk(110, 0.22), LAD, 0.55)
    S.dodaj(deszcz(S.T - 0.8), 0.8, 0.05)
    S.dodaj(swist(0.24), ROK, 0.3, 180)
    S.dodaj(stuk(240, 0.12), ROK + 0.26, 0.4, 180)
    S.dodaj(dzwon(196, 2.6, 1.5), ROK + 0.28, 0.12, -100)
    S.dodaj(papier(0.12), KIESZ, 0.2)
    S.dodaj(pop(520), KIESZ + 0.4, 0.22)
    for u, g in ((0.44, 0.3), (0.78, 0.2), (1.0, 0.12)):
        S.dodaj(dzwon(2300, 0.3, 14), GUZ + u, g, 700)
    S.dodaj(papier(0.26), MAPA_, 0.4)
    S.dodaj(swist(0.24), OCZY - 0.26, 0.2)
    S.dodaj(komar(S.T - KOM), KOM, 0.10, 760)


UJECIA = {"budzisz": (budzisz, dz_budzisz)}
