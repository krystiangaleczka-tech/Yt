"""Miejsce „salon”: kanapa, która składa się w mokry londyński bruk (budzisz; później kanapa i klamra)."""
import math

import rysunki_kraj as D
import rzeczy as RZ
import ruch as M
from rysunki_kraj import ZLOTO, hat, kawalek, klej, nowy, pr_, px
from wspolne import (Image, ImageDraw, ImageFilter, Kamera, arkusz, back, bohater, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, np, plotno, pr, sh, sznur, szum, tor, wej, winieta, wyh, zrob)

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


@RY
def ksiezyc():
    """Księżyc nad Londynem. Kotwica: środek."""
    im = kawalek(260, 260, RZ.elipsa_(130, 130, 104, 104), (236, 226, 186), 61, "gladki", edge=5)
    for x, y, r in ((96, 100, 20), (150, 160, 28), (166, 92, 13)):
        im = klej(im, kawalek(260, 260, RZ.elipsa_(x, y, r, r * 0.9), (212, 198, 156), 62 + x, "gladki", edge=2), 0.12)
    return zrob(im, (130, 130), 1.0, kontur=2.6)[0]


@RY
def poduszka():
    im = kawalek(200, 150, krzywa([(16, 20), (100, 32), (184, 14), (174, 74), (188, 134), (100, 122), (14, 138), (28, 76)], 6), (232, 190, 92), 64, edge=5)
    RZ.kr(im, [((60, 48), (140, 104)), ((140, 48), (60, 104))], (150, 104, 40), 0.7, 3)
    return zrob(im, (100, 75), 1.0, kontur=2.8)[0]


# ---------- budzisz ----------
# słowa lektora na osi ujęcia: London 1,1 · 1822 1,9 · no money 3,1–3,8 · map 4,6 · country 5,8 · isn't there 6,5–7,3
KLAPA, ZAWIS, SPADA, LAD, WSTAJE, KIESZ, GUZ, MAPA_, ZDEJM, DZIURA_, KOM, PLASK, LEC = 0.42, 0.66, 0.98, 1.86, 2.44, 3.14, 3.62, 4.52, 4.98, 5.42, 6.62, 7.54, 7.92
S, ZIE, HX = 0.66, 944, 380
PAS = ZIE - (M.BIODRO - 4) * S  # wysokość pasa, gdy stoi
GORA = -1560  # o tyle wyżej wisi salon
wod = lambda x, y: (HX + x * S, PAS + y * S)  # punkt względem pasa stojącego bohatera


def wys(t):
    """Wysokość pasa w locie: zawisa, spada coraz szybciej, ląduje na siedzeniu."""
    return GORA + 772 if t < ZAWIS else GORA + 772 - 46 * wyh(pr(t, ZAWIS, 0.22)) if t < SPADA else lerp(GORA + 726, ZIE - 70, wej(pr(t, SPADA, LAD - SPADA)))


def kam_budzisz(t):
    if t < LAD:
        y = lerp(tor(t, [(0, GORA + 620), (KLAPA, GORA + 620), (ZAWIS, GORA + 584)]), 600, pr(t, SPADA + 0.04, LAD - SPADA - 0.04) ** 2.1)
        return Kamera(tor(t, [(0, 384), (LAD, 392)]), y, tor(t, [(0, 1.20), (KLAPA, 1.14), (ZAWIS + 0.1, 1.26, wyh), (SPADA, 1.28), (LAD, 1.0)]))
    x, y, z = M.kam_tor(t, [(LAD, (392, 600, 1.0)), (WSTAJE, (392, 604, 1.04)), (WSTAJE + 0.3, (392, 612, 1.06)), (KIESZ - 0.06, (392, 612, 1.06)), (KIESZ + 0.16, (392, 566, 1.56), wyh), (GUZ + 0.16, (394, 568, 1.60)), (GUZ + 0.46, (420, 606, 1.02)), (MAPA_ - 0.05, (410, 600, 1.0)),
                      (MAPA_ + 0.12, (372, 590, 1.10), wyh), (DZIURA_ - 0.12, (380, 590, 1.10)), (DZIURA_ + 0.22, (HX, 556, 2.02), wyh), (KOM - 0.2, (HX, 556, 2.10)), (PLASK - 0.1, (HX, 556, 2.12)), (PLASK + 0.18, (HX, 566, 1.46), wyh), (9, (HX, 566, 1.46))])
    d = 13 * math.exp(-8 * (t - LAD)) + 6 * math.exp(-10 * (t - MAPA_)) * (t > MAPA_) + 9 * math.exp(-10 * (t - PLASK)) * (t > PLASK)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 70), M.SPOKOJ * d * math.cos(t * 57))


ULICA = [("bankier0", -760, 1, 0.0, "parasol"), ("matka", 1330, -1, 0.35, "parasol"), ("ojciec", -330, 1, 0.6, ""), ("bankier2", 1000, -1, 0.2, "parasol"), ("bankier1", 1880, -1, 0.75, ""), ("dziecko", -1140, 1, 0.5, "")]


def ulica(can, t, kam):
    """Przechodnie za bohaterem: każdy idzie swoją drogą i ma go w nosie."""
    for kto, x0, z, od, r in ULICA:
        s = 0.42 if kto != "dziecko" else 0.32
        x = x0 + z * M.V_CHODU(s, 1.05 + 0.2 * od) * t * 1.5
        M.idzie(can, t, kam, kto, x, 872 + 14 * (od > 0.4), s, z, 1.05 * 1.5 + 0.3 * od, od, 0.92, rece=r, ton=(0.62, 0.74, 0.84))


def salon(can, t, kam):
    """Ściany i podłoga rozjeżdżają się jak okładki książki, kanapa zamyka się w płaską kartkę."""
    k = pr(t, KLAPA, 0.40)
    if k < 1:
        q = 1 - wej(k)
        dr = 1.6 * math.sin(t * 60) * (t > KLAPA - 0.18) * (k < 0.2)
        for z in (-1, 1):
            klad(can, RZ.odcien(pokoj(z), (lerp(0.5, 1, q),) * 3), 400 + z * 940 + dr, GORA + 1080 + 806 - 858, kam, 1, z * 5 * (1 - q), q, 1 + 0.08 * (1 - q))
    ks = 1 - wej(pr(t, KLAPA + 0.06, 0.24))
    if ks > 0.02:
        klad(can, kanapa(), 388, GORA + 974, kam, 1, 0, 1 + 0.12 * (1 - ks), ks)


def budzisz(t):
    """Bohater śpi z telefonem · salon rozkłada się jak okładki, on zawisa w powietrzu i patrzy na nas · spada koziołkując przez chmury i dachy, razem z poduszką i telefonem ·
    ląduje na siedzeniu w kałuży, na „1822” zjeżdża tabliczka, przechodnie idą dalej · zrywa się na nogi · na „no money” wywraca kieszenie, wypada jeden guzik i toczy się do kałuży ·
    na „map” wiatr przykleja mu mapę do twarzy · odkleja ją, podnosi i patrzy przez dziurę w lewo, w prawo, na nas · z dziury wylatuje komar · klaszcze mapą, komar umyka · mapa leci w kamerę, a przez dziurę widać już następną scenę."""
    kam = kam_budzisz(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((58, 80, 108) if t < LAD - 0.05 else (74, 98, 122), 21)
    # niebo nad Londynem: chmury, księżyc, dachy wyrastają od dołu
    klad(can, RZ.odcien(ksiezyc(), (0.95, 0.98, 1.0)), 980, GORA * 0.30 + 420, kam, 0.30, 0, 0.9, 0.9)
    for j, (x, y, s) in enumerate(((60, -1010, 1.1), (900, -800, 1.3), (-120, -560, 1.2), (760, -360, 1.0), (240, -150, 1.4))):
        klad(can, RZ.odcien(RZ.mgla(j % 2), (0.62, 0.72, 0.86)), x + 20 * math.sin(t + j), y, kam, 0.8, 0, s, s * 0.8)
    klad(can, RZ.odcien(D.katedra(), NOC), 60, 880, kam, 0.42)
    for i, (n, x, s) in enumerate(((1, -430, 0.8), (3, -230, 0.92), (0, 170, 0.80), (2, 390, 0.95), (3, 610, 0.86), (1, 830, 0.92), (0, 1060, 0.98), (2, 1270, 1.1))):
        klad(can, RZ.odcien(D.dom(n), NOC), x, 880, kam, 0.62, 0, s, s)
    klad(can, RZ.bruk(), 400, 806, kam, 1)
    for x, y, s in ((60, 930, 0.9), (770, 938, 1.25), (1130, 960, 0.8)):
        klad(can, RZ.kaluza(), x, y, kam, 1, 0, s, s)
    ulica(can, t, kam)
    klad(can, RZ.odcien(D.latarnia(), (0.86, 0.95, 1)), 690, 880, kam, 0.96, 0, 0.96, 0.96)
    if t < ZAWIS + 0.3:
        salon(can, t, kam)
    kr = 2.0 * szum(t, 5, 1.1)
    if t < KLAPA + 0.10:  # śpi na kanapie
        o = 0.014 * math.sin(t * 2.6)
        spi = t < KLAPA
        yk = GORA + 762
        ld = (HX - 34, yk - 98)
        bohater(can, t, v, kam, HX, yk, dict(s=0.62, sq=o, grot=15 + 2 * math.sin(t * 2.6), mrug=spi, mina="neutral" if spi else "zdziwienie", nogi="siedzi", L=(ld,), P=((HX + 118, yk + 20),)),
                lambda c, i: klad(c, telefon(), ld[0] + 4, ld[1] - 26, kam, 1, -8 + 3 * math.sin(t * 3), 0.72, 0.72))
        for j in range(3):
            u = (t * 1.1 + j / 3 + 0.25) % 1
            klad(can, RZ.dymek("Z", 40), HX + 116 + 60 * u + 8 * math.sin(t * 3 + j), GORA + 410 - 110 * u, kam, 1.03, 14 * math.sin(t * 2 + j), 0.5 + 0.7 * u, 0.5 + 0.7 * u, math.sin(math.pi * u) * (1 - pr(t, KLAPA - 0.1, 0.12)))
    elif t < LAD:  # zawisa, potem spada koziołkując
        u, y = pr(t, SPADA, LAD - SPADA), wys(t)
        if t < SPADA - 0.02:
            n = 0.5 + 0.5 * math.sin(t * 40)
            zie = y + (M.BIODRO - 4) * S
            M.cialo(can, t, v, kam, HX, zie, dict(s=S, mina="zdziwienie", wz=(0.01, 0) if t > ZAWIS + 0.12 else (0, 7), sq=0.05 * wyh(pr(t, KLAPA + 0.1, 0.2)), stopy=((-50 - 26 * n, 16 + 40 * n), (50 + 26 * (1 - n), 16 + 40 * (1 - n))),
                                                    wP=(196 + 20 * n, -300 - 90 * n), wL=(-196 - 20 * (1 - n), -300 - 90 * (1 - n)), dP="otwarta", dL="otwarta"))
        else:
            for x, y, s in ((-150, -250, 1), (170, -330, 0.8), (-60, -420, 1.1), (90, -300, 0.7)):  # smugi pędu
                X, Y = kam.pkt(HX + x, wys(t) + y)
                L = 190 * u * s * Q_()
                if L > 4:
                    ImageDraw.Draw(can).line([(X, Y - L), (X, Y)], fill=(222, 232, 238, 255), width=round(5 * Q_()))
            klad(can, M.poza_b("lot1" if int(t * 12) % 2 else "lot2"), HX + 26 * math.sin(u * 5), wys(t) - 90, kam, 1, 430 * u - 10, S, S)
        for f, x, r, s, op in ((poduszka, 190, 300, 0.9, 0.05), (telefon, -190, -420, 0.8, 0.10)):
            q = pr(t, SPADA - 0.10 + op, LAD - SPADA + 0.1)
            klad(can, f(), HX + x + 60 * q, lerp(GORA + 700, ZIE - 30, wej(q)), kam, 1.05, r * q, s, s)
    else:
        bohater_ulica(can, t, v, kam, kr)
    if LAD < t < LAD + 0.46:
        u = (t - LAD) / 0.46
        klad(can, RZ.chlap(int(u * 3) % 2), HX, 990, kam, 1.04, 0, 1.0 + 0.8 * u, 1.6 * math.sin(math.pi * min(1, u * 0.9 + 0.12)), 1 - u ** 3)
    yt = tor(t, [(LAD + 0.02, -120), (LAD + 0.20, 282, wej), (LAD + 0.44, 258, back), (KIESZ - 0.12, 258), (KIESZ + 0.16, -200, wej)]) + drga(t, LAD + 0.20, 14, 3, 5)
    if LAD < t < KIESZ + 0.2:  # LONDON 1822 na sznurkach
        rt = 1.4 * math.sin(t * 1.9) + drga(t, LAD + 0.20, 8, 2, 2.6)
        for z in (-1, 1):
            sznur(can, kam, (30 + z * 150, -60), (30 + z * 150, yt + 14))
        klad(can, RZ.tabliczka("LONDON, 1822", 62), 30, yt, kam, 1.02, rt)
    RZ.deszcz(can, t, 60, clamp((t - LAD + 0.3) / 0.4))
    winieta(can, (10, 18, 34), 160)
    im = koniec(can, kam)
    im = M.smuga(im, kam_budzisz(t - 1 / 24), kam)
    if t > LEC:  # mapa leci w kamerę, w dziurze jest już następna scena
        im = mapa_w_kamere(im, t, kam)
    return im


Q_ = lambda: __import__("wspolne").Q


def gdzie_mapa(t):
    """(x, y, obrót, szerokość, wysokość, na wierzchu) mapy od porywu wiatru do klaśnięcia."""
    if t < MAPA_:
        u = pr(t, MAPA_ - 0.34, 0.34)
        return lerp(HX - 900, HX - 10, u ** 1.4), PAS - 420 * S - 150 * math.sin(math.pi * u), 460 * (1 - u), 0.66, 0.66 * (0.35 + 0.65 * abs(math.cos(u * 9)))
    if t < ZDEJM:
        return HX - 10 + drga(t, MAPA_, 12, 7, 6), PAS - 420 * S, drga(t, MAPA_, 9, 6, 5) - 4 + 4 * math.sin(t * 23), 0.62, 0.66
    y = tor(t, [(ZDEJM, PAS - 420 * S), (ZDEJM + 0.14, PAS - 190 * S, wyh), (DZIURA_ - 0.14, PAS - 194 * S), (DZIURA_, PAS - 506 * S, back)])
    return HX, y + 2 * math.sin(t * 2.3), 0.8 * math.sin(t * 1.7) + drga(t, DZIURA_, 3, 3, 4), 0.66, 0.66


def zlozona(t):
    """1 = mapa rozłożona, 0 = klaśnięta."""
    return tor(t, [(PLASK - 0.10, 1), (PLASK, 0.06, wej), (PLASK + 0.10, 0.06), (PLASK + 0.24, 1.0, back)]) if t > PLASK - 0.10 else 1.0


def bohater_ulica(can, t, v, kam, kr):
    p = dict(s=S)
    # --- ciało
    if t < WSTAJE:  # siedzi w kałuży, oszołomiony
        y = ZIE - 62 + drga(t, LAD, -18, 3, 7)
        sq = tor(t, [(LAD, 0.05), (LAD + 0.06, -0.16), (LAD + 0.30, 0, back), (WSTAJE - 0.12, 0), (WSTAJE, -0.08)])
        bohater(can, t, v, kam, HX, y, dict(s=S, sq=sq, nogi="ziemia", grot=tor(t, [(LAD, 0), (LAD + 0.12, 12), (LAD + 0.30, -10), (LAD + 0.48, 4)]), mina="zdziwienie" if t < LAD + 0.36 else "neutral", wz=(6, 0) if t < LAD + 0.44 else (0.01, 0),
                                            mrug=mrugniecie(t, LAD + 0.36), P=((HX + 130 * S * 1.1, y + 30 * S),), L=((HX - 130 * S * 1.1, y + 30 * S),)))
        for j in range(5):  # krople z włosów
            u = (t * 2.2 + j * 0.23) % 1
            klad(can, RZ.dymek("'", 30, (176, 214, 230)), HX - 60 + j * 32, y - 420 * S + 230 * u * u, kam, 1.03, 0, 0.42, 0.42, 1 - u)
        return
    u = pr(t, WSTAJE, 0.34)
    p["skok"] = 74 * math.sin(math.pi * u) if u < 1 else 0
    p["kuc"] = tor(t, [(WSTAJE, 60), (WSTAJE + 0.08, 0), (WSTAJE + 0.32, 0), (WSTAJE + 0.40, 34), (WSTAJE + 0.56, 0, back)])
    p["sq"] = tor(t, [(WSTAJE, -0.06), (WSTAJE + 0.1, 0.08), (WSTAJE + 0.32, 0.03), (WSTAJE + 0.40, -0.08), (WSTAJE + 0.58, 0, back)]) + 0.008 * math.sin(t * 3)
    if t > MAPA_:
        p["sq"] += 0.05 * drga(t, MAPA_, 1, 3, 5)
    p["lean"] = tor(t, [(KIESZ, 0), (KIESZ + 0.1, 3), (MAPA_ - 0.02, 0), (MAPA_ + 0.10, 13, wyh), (ZDEJM - 0.1, 9), (ZDEJM + 0.12, 0, back)]) + (3 * math.sin(t * 21) if MAPA_ + 0.1 < t < ZDEJM else 0)
    if MAPA_ < t < ZDEJM:  # zatacza się pod wiatr
        p["stopy"] = ((-34 + 10 * math.sin(t * 21), 14 * max(0, math.sin(t * 21))), (74 - 10 * math.sin(t * 21), 14 * max(0, -math.sin(t * 21))))
    # --- twarz
    patrz = [(WSTAJE, (0, 0)), (KIESZ - 0.1, (0, 7)), (GUZ + 0.10, (6, 7)), (GUZ + 0.66, (0.01, 0)), (MAPA_ - 0.30, (-7, -2)), (ZDEJM + 0.16, (0, 7)), (DZIURA_ + 0.24, (-7, 0)), (DZIURA_ + 0.62, (7, 0)), (DZIURA_ + 0.98, (0.01, 0)), (KOM + 0.10, (6, -4)), (KOM + 0.42, (-6, -5)), (KOM + 0.66, (0, 6)), (PLASK + 0.2, (0.01, 0))]
    p["wz"] = [w for a, w in patrz if a <= t][-1]
    p["mina"] = "zdziwienie" if t < WSTAJE + 0.3 or MAPA_ - 0.18 < t < MAPA_ or KOM + 0.02 < t < KOM + 0.40 else "neutral"
    p["mrug"] = mrugniecie(t, KIESZ - 0.2, GUZ + 0.9, ZDEJM + 0.02, DZIURA_ + 0.5, DZIURA_ + 1.06, PLASK - 0.04)
    p["grot"] = tor(t, [(WSTAJE, 0), (KIESZ, 5), (GUZ, 7), (GUZ + 0.12, 10), (GUZ + 0.66, 0), (ZDEJM, 0), (ZDEJM + 0.16, 6), (DZIURA_, 0), (DZIURA_ + 0.24, -5, wyh), (DZIURA_ + 0.52, -5), (DZIURA_ + 0.62, 6, wyh), (DZIURA_ + 0.90, 6), (DZIURA_ + 0.98, 0, wyh), (KOM + 0.1, 5), (KOM + 0.5, -4), (PLASK, 0)]) + szum(t, 3, 1.2)
    # --- ręce
    mx, my, mr, mw, mh = gdzie_mapa(t)
    zl = zlozona(t)
    trz = (296 * 0.66 * zl, 14)
    if t < MAPA_ - 0.1:
        for kl, z in (("P", 1), ("L", -1)):
            p["w" + kl] = tor(t, [(WSTAJE, (z * 128, 30)), (WSTAJE + 0.14, (z * 214, -330), wyh), (WSTAJE + 0.36, (z * 150, -40)), (KIESZ - 0.14, (z * 112, -34)), (KIESZ, (z * 112, -26)), (KIESZ + 0.14, (z * 190, -96), wyh), (GUZ + 0.4, (z * 190, -92)), (GUZ + 0.62, (z * 126, 26)), (MAPA_ - 0.16, (z * 126, 26))])
        p["dP"] = p["dL"] = "otwarta" if t < WSTAJE + 0.36 else "piesc"
    else:
        for kl, z in (("P", 1), ("L", -1)):
            if t < ZDEJM - 0.12:  # macha na oślep
                p["w" + kl] = (z * (226 + 20 * math.sin(t * 24 + z)), -430 - 60 * math.sin(t * 24 + z * 1.4))
                p["d" + kl] = "otwarta"
            else:
                k = pr(t, ZDEJM - 0.12, 0.12)
                p[kl] = ((lerp(HX + z * 206 * S, mx + z * trz[0], k), my + trz[1]),)
        if t > ZDEJM - 0.12:
            p["zza"] = "LP"

    def rzeczy(can, info):
        q = back(pr(t, KIESZ + 0.04, 0.16), 2.6)
        if KIESZ + 0.04 < t:
            y0 = info["rece"]["P"]["bark"][1] + 300 * S
            for z in (-1, 1):
                klad(can, RZ.kieszen(), HX + z * 70 * S, y0 - 40 * S, kam, 1, -z * 30 + drga(t, KIESZ + 0.1, 24, 3, 3), 0.95 * q, 0.95 * q)
        if t > MAPA_ - 0.34 and t < LEC + 0.02:
            klad(can, RZ.mapa_reczna(), mx, my, kam, 1, mr, mw * zl, mh)

    M.cialo(can, t, v, kam, HX, ZIE, p, rzeczy)
    M.kurzy(can, t, WSTAJE + 0.34, HX, ZIE + 8, kam, 0.7, ton=(0.7, 0.86, 0.96))
    if KIESZ + 0.12 < t:  # guzik wypada z kieszeni, odbija się i toczy do kałuży
        a = KIESZ + 0.12
        u = t - a
        x0, y0, pod = HX + 78 * S, PAS - 6, ZIE - 4
        t1 = math.sqrt(2 * (pod - y0) / 1900)
        gx = x0 + 330 * wyh(clamp(u / 1.25))
        if u < t1:
            gy = y0 + 950 * u * u
        elif u < t1 + 0.34:
            w = (u - t1) / 0.34
            gy = pod - 120 * 4 * w * (1 - w)
        elif u < t1 + 0.58:
            w = (u - t1 - 0.34) / 0.24
            gy = pod - 40 * 4 * w * (1 - w)
        else:
            gy = pod
        w = pr(t, a + 1.12, 0.16)
        if w < 1:
            klad(can, guzik(), gx, gy + 16 * w, kam, 1.02, 700 * wyh(clamp(u / 1.25)), 0.86, 0.86 * (1 - w))
        w = pr(t, a + 1.14, 0.36)
        if 0 < w < 1:
            klad(can, RZ.chlap(int(w * 3) % 2), gx, pod + 8, kam, 1.03, 0, 0.34 + 0.2 * w, 0.62 * math.sin(math.pi * w), 1 - w ** 3)
    if t > KOM:  # komar: z dziury, przed nosem, umyka przed klaśnięciem
        x, y = tor(t, [(KOM, (HX + 18, my + 30)), (KOM + 0.16, (HX + 150, my - 90), wyh), (KOM + 0.44, (HX - 130, my - 120)), (KOM + 0.70, (HX + 6, my + 24)), (PLASK - 0.06, (HX + 10, my + 18)), (PLASK + 0.10, (HX + 170, my - 170), wyh), (PLASK + 0.5, (HX + 420, my - 420))])
        klad(can, D.komar(int(t * 24) % 2), x + 5 * math.sin(t * 31), y + 5 * math.cos(t * 27), kam, 1.05, 0, 0.62, 0.62)
    if PLASK < t < PLASK + 0.3:  # klaśnięcie: kreski uderzenia
        d = ImageDraw.Draw(can)
        u = pr(t, PLASK, 0.3)
        for j in range(10):
            a = math.radians((-52, -28, -6, 16, 38, 232, 208, 186, 164, 142)[j])
            X, Y = kam.pkt(HX, my)
            r0, r1 = (150 + 130 * u) * Q_(), (200 + 190 * u) * Q_()
            d.line([(X + r0 * math.cos(a), Y + r0 * math.sin(a)), (X + r1 * math.cos(a), Y + r1 * math.sin(a))], fill=(250, 240, 210, 255), width=round(6 * Q_() * (1 - u)) + 1)


def mapa_w_kamere(im, t, kam):
    """Mapa pędzi na widza; dziura rośnie na cały kadr i jest w niej pierwsza klatka następnego ujęcia."""
    import u_ksiazka
    import wspolne as C
    u = pr(t, LEC, 8.7 - LEC)
    mx, my, mr, mw, mh = gdzie_mapa(t)
    w = im.convert("RGBA")
    k = 0.66 * (1 + 0.10 * math.sin(math.pi * min(1, u * 5)) * (u < 0.2)) * math.exp(3.5 * wej(u) ** 0.8)
    X0, Y0 = kam.pkt(mx, my)
    X, Y = lerp(X0, C.OW / 2, ease(u)), lerp(Y0, C.OH / 2, ease(u))
    q = Kamera()
    x, y = 400 + (X / C.Q - 640) / C.Z0, 592 + (Y / C.Q - 360) / C.Z0
    kk = k * kam.zp(1) / C.Z0
    klad(w, RZ.mapa_reczna(), x, y, q, 1, mr * (1 - u), kk, kk)
    if C.SUCHO is not None:
        u_ksiazka.stawka(0.0)
        return im
    dol = pierwsza_stawka()
    s = kk * C.Z0 * C.Q * 1.40
    z = min(1.0, 1.06 * 2 * s * max(max(abs(a) for a, _ in D.DZIURA) / C.OW, max(abs(b + 14 / 1.4) for _, b in D.DZIURA) / C.OH))  # wnętrze zawsze zakrywa całą dziurę
    m = dol.resize((round(C.OW * z), round(C.OH * z)), Image.BILINEAR)
    d2 = Image.new("RGB", im.size, m.getpixel((m.size[0] // 2, m.size[1] - 2)))  # pod listwą sceny ten sam kolor, bez pustego pasa
    zjazd = -(1 - ease(pr(t, LEC, 0.14))) * 0.5 * C.OH
    d2.paste(m, (round(X - m.size[0] / 2), round(Y - m.size[1] / 2 + zjazd)))
    return M.otwor(d2, w.convert("RGB"), kam, (X, Y + 14 * kk * C.Z0 * C.Q), D.DZIURA, s)


_ps = []


def pierwsza_stawka():
    if not _ps:
        import u_ksiazka
        _ps.append(u_ksiazka.stawka(0.0))
    return _ps[0]


def dz_budzisz(S):
    from dzwieki import deszcz, dzwon, komar, papier, plusk, pop, stuk, swist, szum, ton
    S.dodaj(ton(110, 84, 0.36, 1.5, 0.12, ((1, 1), (2, 0.5), (3, 0.3))), 0.0, 0.14)  # chrapnięcie
    S.dodaj(papier(0.4), KLAPA, 0.45)
    S.dodaj(stuk(150, 0.16), KLAPA + 0.30, 0.45)
    S.dodaj(pop(620), ZAWIS + 0.06, 0.22)
    S.dodaj(ton(1100, 180, LAD - SPADA, 0.8, 0.03), SPADA, 0.15)
    S.dodaj(swist(LAD - SPADA, 300, 2600), SPADA, 0.42)
    S.dodaj(plusk(0.7), LAD, 0.7)
    S.dodaj(stuk(100, 0.24), LAD, 0.6)
    S.dodaj(deszcz(S.T - LAD), LAD, 0.05)
    S.dodaj(swist(0.2), LAD + 0.02, 0.24)
    S.dodaj(stuk(240, 0.12), LAD + 0.20, 0.4)
    S.dodaj(dzwon(196, 2.0, 1.8), LAD + 0.22, 0.10, 300)
    S.dodaj(swist(0.18, 400, 1800), WSTAJE, 0.28)
    S.dodaj(stuk(190, 0.12), WSTAJE + 0.34, 0.36)
    for j in range(9):  # kroki przechodniów
        S.dodaj(stuk(330 + 40 * (j % 3), 0.04), LAD + 0.3 + j * 0.31, 0.07, -100 + 130 * j)
    S.dodaj(papier(0.10), KIESZ + 0.04, 0.3)
    S.dodaj(pop(480), KIESZ + 0.08, 0.26)
    for u, g in ((0.45, 0.32), (0.79, 0.2), (1.03, 0.12)):
        S.dodaj(dzwon(2300, 0.3, 14), KIESZ + 0.12 + u, g, 560)
    S.dodaj(plusk(0.3), KIESZ + 1.26, 0.26, 700)
    S.dodaj(szum(0.6, 200, 1400, lambda u: np.sin(np.pi * u) ** 2), MAPA_ - 0.44, 0.34, -200)
    S.dodaj(papier(0.14), MAPA_, 0.6)
    S.dodaj(stuk(320, 0.08), MAPA_, 0.4)
    S.dodaj(papier(0.36), MAPA_ + 0.08, 0.26)
    S.dodaj(papier(0.12), ZDEJM, 0.34)
    S.dodaj(swist(0.22), DZIURA_ - 0.12, 0.26)
    S.dodaj(pop(700), DZIURA_ + 0.24, 0.12, 200)
    S.dodaj(pop(760), DZIURA_ + 0.62, 0.12, 600)
    S.dodaj(komar(LEC + 0.3 - KOM), KOM, 0.12, 460)
    S.dodaj(stuk(420, 0.10), PLASK, 0.6)
    S.dodaj(papier(0.14), PLASK, 0.5)
    S.dodaj(swist(S.T - LEC, 250, 2400), LEC, 0.45)


UJECIA = {"budzisz": (budzisz, dz_budzisz)}
