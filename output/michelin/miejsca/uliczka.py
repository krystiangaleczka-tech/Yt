"""Uliczka restauracji o zmierzchu: pięć żaluzji zatrzaskuje się jak domino, w szóstym oknie on dalej miesza."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, sl

PLENER = True
P_F = P.wzgorza  # plan fasad
FAS = ((-120, "CHEZ LOUIS", (158, 92, 78), "cegla", (196, 84, 60), "plaski"), (230, "LA POULE", (186, 160, 118), "gladka", (92, 130, 120), "spadzisty"), (580, "AU LAPIN", (112, 110, 142), "panele", (222, 176, 86), "plaski"),
       (930, "LE PORT", (96, 128, 134), "bloki", (236, 226, 204), "spadzisty"), (1280, "BISTRO 12", (150, 104, 120), "gladka", (120, 54, 62), "plaski"))
X6 = 1690  # okno Brasa
OK_ = (54, 210, 254, 372)  # okno w fasadzie (piksele arkusza 340 × 500)


@KL.klocek
def fasada(nazwa, kolor, wzor, markiza, dach, seed=1501):
    w, h = 340, 500
    im = KL.fasada(w, h, kolor, wzor=wzor, okna=[OK_], drzwi=(), dach=dach, dach_kol=KL.sh(kolor, 0.55), opaska=KL.sh(kolor, 1.25), cokol=(430, KL.sh(kolor, 0.6)), seed=seed)
    parts = [(KL.R(266, 246, 326, 500), KL.sh(markiza, 0.62), dict(edge=2, shade=0.1)), (KL.R(276, 258, 316, 340), (240, 200, 128), dict(edge=1, kind="gladki")), (KL.E(318, 382, 4, 4), (220, 184, 100)),
             (KL.R(40, 128, 300, 170), KL.sh(kolor, 0.45), dict(edge=2))]
    for i in range(9):  # markiza w pasy
        x0, x1 = 38 + i * 25.5, 38 + (i + 1) * 25.5
        parts.append((KL.P([(x0 + 8, 176), (x1 + 6, 176), (x1, 214), (x0 + 12, 224), (x0, 214)]), markiza if i % 2 else (244, 236, 216), dict(edge=1, cien=0.25)))
    im.alpha_composite(KL.sklej(w, h, parts, seed + 5))
    return KL.warstwa(im, lambda d: KL.napis(d, (170, 149), nazwa, min(27, 380 / len(nazwa)), (246, 222, 160), waga=900))


@KL.klocek
def zaluzja(seed=1511):
    """Blaszana żaluzja: listewki, dolna belka z uchwytem."""
    w, h = 216, 178
    parts = [(KL.R(0, 0, w, h), (132, 138, 144), dict(edge=1))]
    for i in range(11):
        parts.append((KL.R(3, i * 15 + 2, w - 3, i * 15 + 13), KL.sh((160, 166, 170), 0.92 + 0.08 * (i % 2)), dict(edge=0, cien=0.35)))
    parts += [(KL.R(0, h - 12, w, h), (96, 102, 108), dict(edge=1)), (KL.R(w / 2 - 20, h - 10, w / 2 + 20, h - 4), (60, 62, 66))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def rower(kolor=(84, 130, 124), seed=1513):
    w, h = 210, 130
    k = kolor
    parts = []
    for cx in (44, 164):
        parts += [(KL.L([(cx + 40 * math.cos(a * 0.2618), 86 + 40 * math.sin(a * 0.2618)) for a in range(25)], 6), (52, 48, 50), dict(edge=1))]
        parts += [(KL.L([(cx, 86), (cx + 37 * math.cos(a * 0.785), 86 + 37 * math.sin(a * 0.785))], 2), (190, 186, 178), dict(cien=0.1)) for a in range(8)]
    parts += [(KL.L([(44, 86), (76, 40), (142, 38), (96, 88), (76, 40)], 7), k, dict(edge=1)), (KL.L([(44, 86), (96, 88)], 6), k, dict(edge=1)), (KL.L([(164, 86), (140, 26), (158, 18)], 6), k, dict(edge=1)), (KL.R(60, 28, 94, 36), (92, 60, 44), dict(edge=1)), (KL.E(96, 88, 9, 9), (150, 150, 150), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def sciana_brasa(seed=1515):
    """Ostatni dom: kamień i jedno wielkie okno kuchni."""
    w, h = 520, 520
    return KL.fasada(w, h, (138, 126, 114), wzor="kamien", okna=[(110, 150, 410, 380)], dach="plaski", dach_kol=(78, 70, 74), opaska=(92, 74, 62), seed=seed)


def s_hak_zaluzje(st, w, t, T):
    tc, tk = sl("hak_zaluzje", "closing"), sl("hak_zaluzje", "keep")
    A.kadr(st, t, T, "PO", na=(330, 400), do=(X6 - 60, 420), typ_do="PS", ruch_="przejazd", od=0.05, przez=tk - 0.1, pf=P_F, seed=6, drift=0.5, truck=0.45)
    W.niebo_barwy(st, (74, 62, 104), (222, 142, 104), chmury=(196, 128, 122), t=t, seed=187)
    for i in range(11):  # dachy w głębi
        x = -500 + i * 230
        W.rz(st, t, f"dach w głębi {i}", dach_tla(i % 4), x, 420, w=260, p=P.miasto + 0.001 * i, rodzaj="dekoracja")
    # pięć fasad: za oknem ciepłe wnętrze, od góry leci żaluzja, na niej ląduje CLOSED
    y0 = 604 - 500
    for i, (x, naz, kol, wz, mar, da) in enumerate(FAS):
        ox0, oy0, ox1, oy1 = OK_
        cx, cy0 = x + (ox0 + ox1) / 2 - 170, y0 + oy0
        st.put(KL.spr("wnętrze bistra", KL.wnetrze_za_oknem(230, 200, (240, 196, 118), seed=1521 + i)), cx, cy0 - 16, P_F - 0.006, w=230, anchor=(0.5, 0.0), shadow=None)
        t0 = 0.22 if i == 0 else tc + 0.24 * (i - 1)
        k = A.okno(t, t0 - 0.3, t0) ** 2
        odb = 0.05 * abs(math.sin((t - t0) * 24)) * math.exp(-9 * (t - t0)) if t > t0 else 0
        sy = max(0.05, k - odb)
        st.put(KL.spr("żaluzja", zaluzja()), cx, cy0 - 5, P_F - 0.002, w=214, anchor=(0.5, 0.0), sy=sy, shadow=(1, 3, 4, 0.4))
        W.rz(st, t, f"fasada {naz}", fasada(naz, kol, wz, mar, da, seed=1501 + i), x, 604, w=340, p=P_F, crop=False, rodzaj="dekoracja")
        jas = 1 - k
        if jas > 0.02:
            W.poswiata(st, cx, cy0 + 80, 420, P_F + 0.002, 0.36 * jas, (1.0, 0.8, 0.46))
        kc = A.okno(t, t0 + 0.05, t0 + 0.22)
        if kc > 0:
            W.rz(st, t, f"CLOSED {naz}", RZ.tabliczka(190, 74, "CLOSED"), cx, cy0 + 92 + 60 * (1 - kc) * -1, w=168 * (1.5 - 0.5 * A.gladko(kc)), p=P_F + 0.004, anchor=(0.5, 0.5), rot=(-6, 5, -3, 7, -5)[i] + 10 * math.sin((t - t0) * 18) * math.exp(-5 * max(0, t - t0)))
        W.krople(st, t, t0, cx, cy0 + 170, n=6, vx=120, vy=-60, kolor=(196, 186, 176), p=P_F + 0.005, d=(5, 10), dl=0.5, seed=i)
    # okno Brasa: kuchnia świeci, on miesza
    x0b = X6 - 260
    st.put(KL.spr("kuchnia za oknem", KL.wnetrze_za_oknem(340, 270, (246, 200, 116), seed=1531)), X6, 604 - 520 + 136, P_F - 0.012, w=340, anchor=(0.5, 0.0), shadow=None)
    K.RZEDY["okno_uliczka"] = P_F - 0.006
    pot = (X6 + 62, 464)
    szk = K.lalka(st, t, "Bras", "bras", X6 - 26, h=330, y=640, rzad="okno_uliczka", przod=W.krag(t, X6 + 50, 384, 14, 5, 6.0), tyl=16, lean=2 * math.sin(t * 3), mina=[(0.0, "neutral"), (tk + 0.5, "radosc")])
    W.w_dloni(st, t, "chochla", RZ.chochla(200), szk, (0.5, 0.1), 104, rot=-6 + 5 * math.sin(6 * t))
    W.rz(st, t, "garnek", RZ.garnek(170, 110), pot[0], pot[1] + 6, w=130, p=P_F - 0.003)
    W.rz(st, t, "ściana Brasa", sciana_brasa(), X6, 604, w=520, p=P_F, crop=False, rodzaj="dekoracja")
    W.SW.para(st, t, pot[0], 370, p=P_F + 0.003, n=5, wys=150, szer=18, alpha=0.4, seed=4, h=30)
    W.poswiata(st, X6, 350, 760, P_F + 0.002, 0.42, (1.0, 0.8, 0.46))
    # ulica i chodnik, opona jako stojak na rowery pod szyldem
    st.put(KL.spr("ulica", KL.ulica(3400, 300, 0.34, (84, 74, 92), (168, 150, 146), seed=1533)), 760, 596, P.drzewa, w=3400, anchor=(0.5, 0.0), shadow=None)
    W.rz(st, t, "rower", rower(), 176, 668, w=190, p=W.P_LALKI, rodzaj="rzecz")
    W.rz(st, t, "opona stojak na rowery", RZ.opona(240, "pusta"), 236, 672, w=104, p=W.P_LALKI + 0.004, rot=6)
    W.rz(st, t, "rower drugi", rower((196, 98, 70), seed=1514), 1010, 668, w=190, p=W.P_LALKI)
    W.rz(st, t, "opona stojak drugi", RZ.opona(240, "pusta", seed=22), 1070, 672, w=104, p=W.P_LALKI + 0.004, rot=-4)
    for x in (398, 1446):
        W.latarnia(st, x, y=96, h=560, p=P.drzewa + 0.006, plama_y=690, styl="kula" if False else "wysiegnik")
    W.rampa_dluga(st, 640 + 2150)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.03, 0.98, 1.0))


@KL.klocek
def dach_tla(i=0, seed=1541):
    w, h = 260, 200
    k = ((86, 70, 108), (102, 80, 112), (78, 66, 100), (94, 76, 104))[i]
    parts = [(KL.R(20, 80 + 14 * i, w - 20, h), k, dict(edge=2, kind="gladki")), (KL.P([(6, 84 + 14 * i), (w / 2 + 20 * (i - 1), 18 + 10 * i), (w - 6, 84 + 14 * i)]), KL.sh(k, 0.8), dict(edge=2)), (KL.R(60, 30, 80, 90), KL.sh(k, 0.7), dict(edge=1))]
    parts += [(KL.R(50 + 50 * j, 120 + 14 * i, 72 + 50 * j, 150 + 14 * i), (244, 200, 124) if (i + j) % 3 else KL.sh(k, 0.6), dict(cien=0.1)) for j in range(4)]
    return KL.sklej(w, h, parts, seed + i)


K.RZEDY["okno_uliczka"] = P_F - 0.006
