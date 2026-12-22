"""Miejsce: pokój dziecka w noc po gwiazdce 1966 (PLAN_MIEJSC: koldra — ciasny kadr bez ścian, uczciwie ciemność).

Znak rozpoznawczy: ramię spod kołdry. Paleta: granat nocy i ciepły krąg lampki.
Ujęcia: reka_dzieci (PŚ: okulary, gazeta, kapeć śpiącego ojca).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "koldra"
X_OJ, Y_FOT = 884, 610


@KL.klocek
def lozko(seed=6801):
    """Łóżko dziecka z patchworkową kołdrą i górką pośrodku (arkusz 620 × 330)."""
    dr = (134, 92, 62)
    kol = ((208, 72, 62), (240, 188, 84), (84, 130, 168), (238, 226, 200), (110, 156, 112), (222, 132, 74))
    parts = [(KL.P([(6, 60), (30, 36), (70, 60), (70, 330), (6, 330)]), dr, dict(edge=2)), (KL.R(566, 150, 612, 330), dr, dict(edge=2)), (KL.R(60, 226, 580, 292), KL.sh(dr, 0.8), dict(edge=2)),
             (KL.P([(66, 176), (150, 160), (186, 190), (180, 226), (70, 228)]), (246, 242, 230), dict(edge=2)),
             (KL.P([(140, 280), (150, 180), (214, 104), (310, 78), (404, 96), (470, 150), (574, 172), (584, 284)]), kol[2], dict(edge=3, shade=0.1))]
    gor = lambda x: 180 + (104 - 180) * max(0, 1 - abs(x - 310) / 150) if x < 470 else 160  # noqa: E731
    for i in range(7):
        x0, x1 = 152 + 60 * i, 208 + 60 * i
        for j in range(3):
            y0 = max(gor(x0), gor(x1)) + 8 + 34 * j * (280 - max(gor(x0), gor(x1))) / 100
            y1 = y0 + 30 * (280 - max(gor(x0), gor(x1))) / 100
            if y1 < 284:
                parts.append((KL.P([(x0, y0), (x1, y0 - 3), (x1 + 2, y1 - 3), (x0 + 2, y1)]), kol[(i * 2 + j * 3) % 6], dict(edge=1, cien=0.25)))
    return KL.sklej(620, 334, parts, seed)


@KL.klocek
def fotel_ojca(seed=6803):
    """Uszak ojca z boku, przodem w lewo (arkusz 260 × 340)."""
    k = (112, 78, 92)
    return KL.sklej(260, 340, [(KL.P([(150, 20), (212, 4), (246, 40), (250, 300), (160, 300)]), k, dict(edge=3, shade=0.12)), (KL.R(30, 206, 236, 262), KL.sh(k, 1.16), dict(edge=2)), (KL.R(24, 254, 246, 314), k, dict(edge=2, shade=0.1)), (KL.R(40, 308, 60, 340), (90, 62, 44), dict(edge=1)), (KL.R(214, 308, 234, 340), (90, 62, 44), dict(edge=1))], seed)


@KL.klocek
def porecz(seed=6805):
    k = (112, 78, 92)
    return KL.sklej(170, 130, [(KL.M(KL.R(16, 6, 150, 44), KL.E(22, 26, 20, 20)), KL.sh(k, 1.28), dict(edge=2)), (KL.R(24, 40, 146, 128), KL.sh(k, 1.05), dict(edge=2))], seed)


@KL.klocek
def okulary(seed=6807):
    k = (40, 34, 34)
    im = KL.sklej(76, 30, [(KL.L([(2, 10), (74, 10)], 4), k), (KL.E(24, 15, 13, 13), k, dict(edge=1)), (KL.E(54, 15, 13, 13), k, dict(edge=1)), (KL.E(24, 15, 9, 9), (206, 224, 230), dict(cien=0)), (KL.E(54, 15, 9, 9), (206, 224, 230), dict(cien=0))], seed)
    return im


@KL.klocek
def gazeta(seed=6809):
    im = KL.sklej(150, 104, [(KL.P([(2, 10), (74, 2), (74, 96), (2, 102)]), (240, 234, 218), dict(edge=2)), (KL.P([(74, 2), (148, 10), (148, 102), (74, 96)]), (226, 218, 200), dict(edge=2))], seed)

    def rys(d):
        for x in (10, 84):
            d.rectangle([x, 16, x + 54, 26], fill=(70, 66, 66, 230))
            for i in range(7):
                d.line([(x, 36 + 8 * i), (x + 54, 36 + 8 * i)], fill=(120, 114, 108, 220), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def kapec(seed=6811):
    return KL.sklej(72, 34, [(KL.P([(4, 20), (12, 6), (34, 8), (68, 24), (68, 32), (4, 32)]), (204, 84, 60), dict(edge=2, shade=0.1)), (KL.R(2, 28, 70, 34), (240, 226, 196), dict(edge=1)), (KL.E(20, 10, 9, 8), (250, 240, 220), dict(edge=1))], seed)


def scena(st, w, t):
    st.put(KL.spr("noc w pokoju", W.arkusz(300, 160, [(KL.R(0, 0, 300, 160), (30, 34, 62), dict(cien=0, kind="gladki", shade=0.2))], 6821), rim=0, crop=False, pad=0), 640, 340, 0.3, w=2600, anchor=(0.5, 0.5), shadow=None, blur=0)
    st.put(KL.spr("podłoga nocna", W.arkusz(1500, 150, [(KL.R(0, 0, 1500, 150), (62, 48, 62), dict(cien=0, edge=2))], 6823), rim=0, crop=False, pad=0), 640, 636, 0.5, w=2600, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("dywanik nocny", W.arkusz(700, 60, [(KL.E(350, 30, 344, 27), (150, 70, 66), dict(edge=2)), (KL.E(350, 30, 290, 20), (222, 180, 110), dict(edge=1)), (KL.E(350, 30, 240, 14), (150, 70, 66), dict(edge=1))], 6825)), 780, 712, 0.68, w=620, anchor=(0.5, 0.5), shadow=None)
    # lampka na stoliku między łóżkiem a fotelem
    st.put(KL.spr("stolik nocny", W.arkusz(110, 140, [(KL.R(4, 0, 106, 16), (140, 96, 62), dict(edge=2)), (KL.R(14, 14, 96, 70), (120, 80, 54), dict(edge=2)), (KL.E(55, 42, 6, 6), (224, 186, 96), dict(edge=1)), (KL.R(16, 66, 28, 140), (104, 70, 48), dict(edge=1)), (KL.R(82, 66, 94, 140), (104, 70, 48), dict(edge=1))], 6827)), 706, 692, 0.69, h=132, anchor=(0.5, 1.0))
    st.put(KL.spr("lampka nocna", W.arkusz(110, 130, [(KL.R(48, 60, 62, 122), (214, 180, 110), dict(edge=1)), (KL.E(55, 120, 26, 9), (200, 160, 96), dict(edge=1)), (KL.P([(30, 8), (80, 8), (104, 70), (6, 70)]), (255, 222, 150), dict(edge=2, kind="gladki"))], 6829)), 706, 564, 0.695, h=116, anchor=(0.5, 1.0))
    mig = 0.97 + 0.03 * math.sin(t * 7)
    st.put(W.J.glow(), 706, 500, 0.45, w=1150, anchor=(0.5, 0.5), mode="add", alpha=0.62 * mig, shadow=None, tint=(1.0, 0.72, 0.38))
    st.put(W.J.glow(), 706, 498, 0.71, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.5 * mig, shadow=None, tint=(1.0, 0.82, 0.5))
    W.rampa(st)


def s_reka_dzieci(st, w, t, T):
    """PŚ, szarpnięcia: noc po gwiazdce, ciasny kadr. Spod kołdry wysuwa się ramię i zdejmuje śpiącemu ojcu okulary; na „playing-card factory”
    zabiera mu gazetę; na „arming” kapcia; na „children” ojciec maca stopą po podłodze, a spod kołdry wychyla się już drugie ramię."""
    t_p, t_a, t_c = sl("reka_dzieci", "playing"), sl("reka_dzieci", "arming"), sl("reka_dzieci", "children")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (760, 470)), (t_p + 0.3, (690, 500)), (t_a, (700, 540)), (T, (680, 530))), ruch_="stoi", seed=690, wejscie=(50, -20, 0.5), wstrzas=[(0.3, 4), (t_p + 0.32, 6), (t_a + 0.02, 7)])
    W.zbliz(st, A.tor(t, (0.0, 1.34), (t_p + 0.3, 1.14), (t_a, 1.14), (T, 1.08)))
    scena(st, w, t)
    u = K.uk(st, t)
    chrap = math.sin(t * 2.6)
    u.put("fotel", KL.spr("fotel ojca", fotel_ojca()), X_OJ + 26, 704, W.P_LALKI - 0.02, "dekoracja", h=330, anchor=(0.5, 1.0), shadow=(5, 8, 10, 0.4))
    X_L = 330
    gorka = 5 * math.sin(t * 9) + 10 * A.puls(t, 0.55, 0.08, 0.05, 0.3) + 10 * A.puls(t, t_p + 0.9, 0.08, 0.05, 0.3) + 10 * A.puls(t, t_a + 0.38, 0.08, 0.05, 0.3)
    W.rzecz(st, t, "łóżko", lozko(), X_L, 704 - 0.0 * gorka, 300 + 0.6 * gorka, W.P_LALKI + 0.004)
    # ojciec: chrapie, bez okularów, gazety i kapcia po kolei
    mac = A.okno(t, t_c, t_c + 0.2)
    ys = W.y_siedzi("ojciec", 330, Y_FOT)
    szk = K.lalka(st, t, "ojciec", "ojciec", X_OJ, h=330, flip=-1.0, y=ys, siedzi=True, nogi=704 - 12 * abs(math.sin((t - t_c) * 9)) * mac, wejscie=False, przod=W.dosieg((X_OJ - 66, 590 - 3 * chrap)), tyl=W.dosieg((X_OJ - 30, 598 - 3 * chrap), "tyl"), oczy="zamkniete", twarz_zakryta=t < 0.5,
                  mina=[(0.0, "neutral"), (t_c + 0.1, "zdziwienie")], lean=-3 + 1.0 * chrap, kiwa=10 + 3 * chrap)
    u.put("poręcz fotela", KL.spr("poręcz fotela", porecz()), X_OJ + 38, 704, W.P_LALKI + 0.003, "dekoracja", h=124, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.3))
    pt = szk.get("punkt_g") or szk["punkt"]
    ox, oy = pt(176, 138)
    baza = (X_L + 116, 560)
    stopa = (X_OJ - 26, 700)
    gaz = (X_OJ - 76, 566 - 3 * chrap)
    # tor ramienia: (chwila, punkt); pod kołdrą = baza
    TOR = [(0.0, (ox - 74, oy + 10)), (0.28, (ox - 14, oy)), (0.34, (ox - 14, oy)), (t_p - 0.12, (baza[0] + 30, baza[1] - 6)), (t_p - 0.02, (baza[0] + 30, baza[1] - 6)), (t_p + 0.32, (gaz[0] - 40, gaz[1])), (t_p + 0.40, (gaz[0] - 40, gaz[1])), (t_p + 0.92, (baza[0] + 30, baza[1] - 4)),
           (t_a - 0.42, (baza[0] + 30, baza[1] - 4)), (t_a, (stopa[0] - 34, stopa[1] - 16)), (t_a + 0.06, (stopa[0] - 34, stopa[1] - 16)), (t_a + 0.44, (baza[0] + 24, baza[1] + 4))]
    cel = A.tor(t, *TOR)
    pr_ = W.P_PRZOD + 0.004
    pod = W.P_LALKI + 0.0035  # pod kołdrą: za łóżkiem
    W.ramie(st, t, "ramię", baza[0] - 40, baza[1] + 6, cel, pr_, n=9, dl=62, chwyt=1.0 if t < 0.26 or t_p < t < t_p + 0.3 or t_a - 0.4 < t < t_a - 0.02 or t > t_a + 0.6 else 0.35)
    W.rzecz(st, t, "brzeg kołdry", W.arkusz(150, 90, [(KL.P([(4, 20), (60, 4), (146, 26), (148, 84), (10, 88)]), (238, 226, 200), dict(edge=3)), (KL.P([(14, 34), (64, 18), (136, 38), (136, 52), (16, 52)]), (208, 72, 62), dict(edge=1))], 6831), baza[0] - 34, baza[1] + 40, 82, pr_ + 0.004, rot=4 * math.sin(t * 9), z=0.05)
    def nies(t0, t1, nazwa, img, dom, h, anchor, rot=0.0, z=0.05):
        """Rzecz leży u ojca do t0, potem jedzie w chwytaku i o t1 znika pod kołdrą."""
        if t < t0:
            W.rzecz(st, t, nazwa, img, dom[0], dom[1], h, szk["p"], anchor=anchor, rot=rot, z=z)
        elif t < t1:
            W.rzecz(st, t, nazwa, img, cel[0] + 14, cel[1] + 2, h, pr_ + 0.002, anchor=(0.5, 0.5), rot=rot + 20 * math.sin((t - t0) * 9), z=z)
    nies(0.30, t_p - 0.14, "okulary", okulary(), (ox, oy), 22, (0.5, 0.5), rot=-(10 + 3 * chrap), z=0.075)
    nies(t_p + 0.36, t_p + 0.90, "gazeta", gazeta(), gaz, 84, (0.5, 0.5), rot=-6)
    nies(t_a + 0.03, t_a + 0.42, "kapeć", kapec(), (stopa[0], stopa[1] + 6), 26, (0.5, 1.0))
    W.rzecz(st, t, "drugi kapeć", kapec(), stopa[0] + 44, stopa[1] + 7, 26, W.P_LALKI - 0.003)
    if t > t_c + 0.02:  # drugie ramię
        q = A.ruch(A.okno(t, t_c + 0.05, t_c + 0.42), 0.0, 0.08)
        b2 = (X_L + 20, 470)
        W.ramie(st, t, "drugie ramię", b2[0] - 20, b2[1] + 34, (b2[0] + 30 + 130 * q, b2[1] + 10 - 120 * q + 6 * math.sin(t * 8)), pod + 0.002, n=6, dl=56, chwyt=0.5 + 0.5 * abs(math.sin(t * 7)))
    for i in range(3):  # chrapanie: litery Z z papieru
        q = (t * 0.55 + i / 3) % 1
        st.put(KL.spr("litera Z", W.arkusz(46, 46, [(KL.P([(4, 4), (42, 4), (42, 12), (18, 34), (42, 34), (42, 42), (4, 42), (4, 34), (28, 12), (4, 12)]), (246, 238, 214), dict(edge=1))], 6833)), X_OJ - 40 + 70 * q + 10 * math.sin(q * 8), 372 - 110 * q, W.P_LALKI + 0.002, h=16 + 20 * q, anchor=(0.5, 0.5), alpha=math.sin(math.pi * q) * 0.9, shadow=(1, 2, 3, 0.3), rot=-10)
    W.swiatlo(st, w, t, dim=0.94, extra=(0.98, 0.95, 1.02))
