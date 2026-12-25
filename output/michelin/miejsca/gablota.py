"""Sala muzeum: białe światło, sznury i przewodnik pod szklanym kloszem, który nie chce być eksponatem."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl


@KL.klocek
def klosz_szklany(seed=3401):
    """Szklany klosz: prawie przezroczysty walec z kopułą, gałka, mosiężna obręcz u dołu."""
    w, h = 240, 330
    k = (226, 238, 242)
    szklo = KL.sklej(w, h, [(KL.M(KL.R(14, 116, w - 14, h - 8), KL.E(w / 2, 118, w / 2 - 14, 102)), k, dict(edge=2, kind="gladki"))], seed)
    a = KL.np.asarray(szklo.getchannel("A")).astype("float32")
    kr = KL.np.asarray(szklo.resize((w - 14, h - 14)).getchannel("A")).astype("float32")
    sr = KL.np.zeros_like(a)
    sr[7:h - 7, 7:w - 7] = kr
    a = a * KL.np.where(sr > 200, 0.17, 0.85)
    szklo.putalpha(KL.Image.fromarray(a.astype("uint8")))
    im = KL.Image.alpha_composite(KL.Image.new("RGBA", (w, h), (0, 0, 0, 0)), szklo)

    def blik(d):
        d.line([(40, 130), (40, 270)], fill=(255, 255, 255, 170), width=9)
        d.line([(58, 118), (58, 180)], fill=(255, 255, 255, 110), width=5)
        d.arc([34, 34, w - 34, 210], 200, 250, fill=(255, 255, 255, 170), width=8)
    im = KL.warstwa(im, blik)
    im.alpha_composite(KL.sklej(w, h, [(KL.E(w / 2, 12, 12, 11), (206, 176, 106), dict(edge=1)), (KL.R(6, h - 18, w - 6, h - 3), (206, 176, 106), dict(edge=2))], seed + 1))
    return im


@KL.klocek
def cokol_muzealny(tabl=(140, 59, 46), seed=3405):
    w, h = 260, 260
    return KL.sklej(w, h, [(KL.R(22, 22, w - 22, h), (240, 242, 242), dict(edge=2, shade=0.1)), (KL.R(6, 4, w - 6, 26), (250, 250, 248), dict(edge=2)), (KL.R(8, h - 22, w - 8, h), (206, 212, 214), dict(edge=2)), (KL.R(78, 74, w - 78, 126), tabl, dict(edge=1)), (KL.R(90, 88, w - 90, 93), (240, 226, 206), dict(cien=0.0)), (KL.R(90, 101, w - 104, 106), (240, 226, 206), dict(cien=0.0))], seed)


@KL.klocek
def poduszka(kolor=(140, 59, 46), seed=3407):
    return KL.sklej(190, 54, [(KL.P([(8, 14), (60, 6), (130, 6), (182, 14), (176, 30), (182, 46), (120, 50), (66, 50), (8, 46), (14, 30)]), kolor, dict(edge=2, shade=0.16)), (KL.E(9, 14, 7, 7), (222, 186, 104), dict(edge=1)), (KL.E(181, 14, 7, 7), (222, 186, 104), dict(edge=1)), (KL.E(9, 46, 7, 7), (222, 186, 104), dict(edge=1)), (KL.E(181, 46, 7, 7), (222, 186, 104), dict(edge=1))], seed)


@KL.klocek
def slupek(seed=3409):
    w, h = 70, 220
    k = (206, 176, 106)
    return KL.sklej(w, h, [(KL.R(30, 26, 40, 204), k, dict(edge=2, shade=0.2)), (KL.E(35, 16, 13, 13), k, dict(edge=2)), (KL.R(24, 32, 46, 42), KL.sh(k, 0.85), dict(edge=1)), (KL.E(35, 206, 32, 12), KL.sh(k, 0.9), dict(edge=2))], seed)


@KL.klocek
def szafa_szklana(seed=3411):
    """Sąsiednia gablota: szklane pudło na białej skrzyni."""
    w, h = 250, 420
    im = KL.sklej(w, h, [(KL.R(8, 250, w - 8, h), (240, 242, 242), dict(edge=2, shade=0.1)), (KL.R(2, 240, w - 2, 258), (142, 155, 163), dict(edge=2)), (KL.R(2, 4, w - 2, 20), (142, 155, 163), dict(edge=2)), (KL.R(4, 16, 14, 244), (142, 155, 163), dict(edge=1)), (KL.R(w - 14, 16, w - 4, 244), (142, 155, 163), dict(edge=1)), (KL.R(84, 300, w - 84, 336), (140, 59, 46), dict(edge=1)), (KL.R(94, 314, w - 94, 319), (240, 226, 206), dict(cien=0.0))], seed)

    def blik(d):
        d.polygon([(14, 20), (w - 14, 20), (w - 14, 240), (14, 240)], fill=(226, 238, 242, 34))
        d.line([(60, 210), (150, 50)], fill=(255, 255, 255, 120), width=9)
        d.line([(86, 216), (166, 76)], fill=(255, 255, 255, 90), width=5)
    return KL.warstwa(im, blik)


def s_kasa_relikt(st, w, t, T):
    tc, tr = sl("kasa_relikt", "company"), sl("kasa_relikt", "relic")
    puk = [tr - 0.24, tr + 0.04, tr + 0.32]
    A.kadr(st, t, T, "PS", na=(640, 430), ruch_="odjazd", seed=61, wstrzas=[(puk[2], 4)])
    W.wnetrze(st, (221, 227, 230), wzor="gladka", gzyms=(-20, (142, 155, 163)), cokol=(570, (142, 155, 163)), podl=("kafle", (206, 212, 214)), seed=3413)
    for i, (x, m, h) in enumerate(((170, "pejzaz", 170), (366, "portret", 150), (1196, "zdjecie", 130))):
        W.deko(st, f"obraz w muzeum {i + 1}", KL.rama(int(h * 1.25), int(h * 1.1), ((150, 116, 74), (110, 90, 70), (142, 155, 163))[i], m, seed=3415 + i), x, 120, h=h, napisy=False)
    for x in (300, 640, 980):
        W.snop(st, x, -60, 620, w=300, p=W.P_SC + 0.02, kolor=(255, 255, 246), alpha=0.16)
    # sąsiednia gablota z pierwszą oponą
    W.opona(st, t, "opona eksponat", 1010, 436, 146, p=W.P_LALKI - 0.034, rot=12)
    W.rz(st, t, "stojak eksponatu", KL.sklej(120, 24, [(KL.P([(6, 22), (24, 4), (96, 4), (114, 22)]), (110, 112, 114), dict(edge=1))], 3419), 1010, 515, w=96, p=W.P_LALKI - 0.0335)
    W.rz(st, t, "druga gablota", szafa_szklana(), 1010, 690, h=416, p=W.P_LALKI - 0.03, rodzaj="mebel", crop=False)
    # cokół, poduszka, przewodnik i klosz
    X = 640
    W.rz(st, t, "cokół", cokol_muzealny(), X, 700, w=250, p=W.P_LALKI - 0.012, rodzaj="mebel", crop=False)
    yc = 700 - 250 + 10
    W.rz(st, t, "poduszka", poduszka(), X, yc + 8, w=176, p=W.P_LALKI - 0.011)
    uk_ = sum(A.puls(t, c - 0.05, 0.07, 0.02, 0.14) for c in puk)
    lad = 0.62  # klosz siada
    zyw = A.gladko(A.okno(t, puk[0] - 0.5, puk[0] - 0.15))
    W.ksiazka_postac(st, t, "przewodnik", X - 16 * zyw, yc - 30, 176, gr=16, flip=1, lean=-4 * math.sin(t * 9) * A.okno(t, lad, lad + 0.1) * (1 - A.okno(t, lad + 0.2, lad + 0.7)), hop=0, nogi=False, rece=(20 + 60 * zyw, 24 + 74 * zyw + 24 * uk_), patrzy=(1.0 if t < tc + 1.6 else 0.2) - 1.0 * (t > tc + 2.2) * (t < puk[0] - 0.5), mina=0.0, p=W.P_LALKI - 0.0105)
    yk = A.tor(t, (-0.35, 250.0), (lad, float(yc - 14)), przestrzal=0.0)
    if t < lad + 0.9:  # klosz zjeżdża na nitce, potem nitka ucieka w górę
        gn = yk - 290 * 1.0 - 320 * A.gladko(A.okno(t, lad + 0.15, lad + 0.9))
        W.nitka(st, t, "nitka klosza", [(X, gn), (X, -260)], W.P_LALKI - 0.0096, width=3, color=(206, 176, 106), alpha=1.0)
    drz = sum(6 * math.sin((t - c) * 60) * math.exp(-12 * (t - c)) for c in puk if t >= c)
    pod = sum(9 * A.puls(t, c, 0.04, 0.02, 0.12) for c in puk)
    W.rz(st, t, "klosz", klosz_szklany(), X + drz, yk - pod, h=290, p=W.P_LALKI - 0.0095, rot=drz * 0.35, crop=False, shadow=None)
    if t > puk[0]:
        for c in puk:
            q = (t - c) / 0.35
            if 0 <= q < 1:
                for a in (-28, 0, 28):
                    r0, r1 = 122 + 26 * q, 140 + 40 * q
                    kx, ky = X + 0, yc - 150
                    W.nitka(st, t, "puknięcie", [(kx + r0 * math.cos(math.radians(a)), ky + r0 * math.sin(math.radians(a))), (kx + r1 * math.cos(math.radians(a)), ky + r1 * math.sin(math.radians(a)))], W.P_LALKI - 0.009, width=4, color=(140, 59, 46), alpha=1 - q)
    # dwoje konsultantów: opuszczają klosz, potem stawiają słupki ze sznurem
    ust = A.gladko(A.okno(t, tc + 0.35, tc + 1.15))
    sie = A.gladko(A.okno(t, lad + 0.05, tc + 0.35))
    sl_ = []
    for i, (kto, x0, f) in enumerate((("gosc_chudy", 456, 1), ("gosc_ruda", 824, -1))):
        s_ = -1 if i == 0 else 1
        xs = X + s_ * (118 + 44 * ust)
        ys = 742 - 30 * math.sin(math.pi * ust) - 40 * (1 - ust)
        brz = (X + s_ * 128, max(yk - 40, 346))
        gl = (xs, ys - 176)
        skok_ = A.puls(t, puk[0], 0.06, 0.1, 0.2)
        x = x0 - s_ * 8 * ust + s_ * 14 * A.okno(t, puk[0], puk[0] + 0.12)
        pusc = A.gladko(A.okno(t, tc + 1.2, tc + 1.6))
        szk = K.lalka(st, t, f"konsultant {i + 1}", kto, x, h=356, flip=f, lift=12 * skok_, lean=4 * sie * (1 - pusc) - 5 * skok_,
                      przod=(lambda s: ((brz[0] + (gl[0] - brz[0]) * sie) * (1 - pusc) + (s["bark_przod"][0] + s["flip"] * 14) * pusc, (brz[1] + (gl[1] - brz[1]) * sie) * (1 - pusc) + (s["bark_przod"][1] + 96) * pusc)), tyl=(lambda s: (s["bark_tyl"][0] + s["flip"] * 30, s["bark_tyl"][1] + 84)), kiwa=6 * A.puls(t, tc + 1.8, 0.2, 0.5, 0.3), mina=[(0.0, "neutral"), (tc + 1.3, "radosc"), (puk[0] + 0.05, "strach")])
        sl_.append((xs, ys))
    wid = A.gladko(A.okno(t, lad + 0.05, tc + 0.45))
    if wid > 0:
        for i, (xs, ys) in enumerate(sl_):
            W.rz(st, t, f"słupek {i + 1}", slupek(), xs, ys + 200 * (1 - wid), h=212, p=W.P_PRZOD + 0.002)
        a, b = sl_[0], sl_[1]
        zw = 34 + 10 * math.sin(t * 5) * math.exp(-1.6 * max(0, t - tc - 1.1))
        pts = [(a[0] + (b[0] - a[0]) * i / 14, a[1] + 200 * (1 - wid) - 168 + zw * 4 * (i / 14) * (1 - i / 14)) for i in range(15)]
        W.nitka(st, t, "sznur", pts, W.P_PRZOD + 0.0015, width=11, color=(140, 59, 46), alpha=1.0)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.0, 1.01, 1.02))
