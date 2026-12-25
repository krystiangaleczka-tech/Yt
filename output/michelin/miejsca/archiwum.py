"""Archiwum przewodnika: regał z rocznikami i drabina na oponie. Raz pod lampą, która gaśnie, raz w kręgu latarki."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl

LATA = [str(y) for y in range(2003, 2018)]


@KL.klocek
def rocznik(rok="1935", seed=2801):
    """Gruby rocznik na półce: zielony grzbiet, kremowa etykieta z rokiem."""
    r = KL.random.Random(int(rok) * 7 + seed)
    w, h = 66, 250
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 2), KL.sh((60, 112, 84), r.uniform(0.8, 1.15)), dict(edge=2, shade=0.2)), (KL.R(8, 46, w - 8, 112), (240, 230, 204), dict(edge=1)), (KL.R(3, 20, w - 3, 26), (206, 172, 96), dict(cien=0.1)), (KL.R(3, h - 40, w - 3, h - 34), (206, 172, 96), dict(cien=0.1))], seed + int(rok))
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 79), rok, 20, (52, 44, 38), waga=900))


@KL.klocek
def regal_dlugi(kolor=(122, 86, 54), seed=2803):
    """Długi regał: trzy półki (deski na y = 130, 440, 750 arkusza), słupki."""
    w, h = 1900, 900
    parts = [(KL.R(0, 0, w, h), KL.sh(kolor, 0.42), dict(edge=0, cien=0.0))]
    for y in (130, 440, 750):
        parts.append((KL.R(0, y, w, y + 30), kolor, dict(edge=2, shade=0.1)))
    for x in (0, 620, 1240, w - 30):
        parts.append((KL.R(x, 0, x + 30, h), KL.sh(kolor, 0.9), dict(edge=2, shade=0.1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def teczki(n=20, seed=2805):
    w, h = n * 30, 210
    r = KL.random.Random(seed)
    parts = []
    for i in range(n):
        k = r.choice(((150, 112, 74), (128, 84, 60), (104, 96, 80), (170, 140, 92), (88, 104, 92)))
        g = r.uniform(6, 60)
        parts += [(KL.R(i * 30 + 1, g, i * 30 + 28, h), k, dict(edge=1, shade=0.12)), (KL.R(i * 30 + 6, g + 26, i * 30 + 23, g + 50), (226, 212, 180), dict(cien=0.1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def drabina_szyna(seed=2807):
    w, h = 150, 640
    k = (168, 124, 80)
    parts = [(KL.P([(20, h), (34, 4), (48, 4), (36, h)]), k, dict(edge=2)), (KL.P([(w - 20, h), (w - 34, 4), (w - 48, 4), (w - 36, h)]), k, dict(edge=2))]
    parts += [(KL.R(30, 50 + i * 72, w - 30, 64 + i * 72), KL.sh(k, 1.12), dict(edge=1)) for i in range(8)]
    return KL.sklej(w, h, parts, seed)


def drabina(st, t, x, p, y=700):
    W.rz(st, t, "drabina", drabina_szyna(), x, y - 46, h=660, p=p, rodzaj="dekoracja")
    W.opona(st, t, "opona koło drabiny", x, y - 34, 76, p=p + 0.0008, rot=10)


def regal(st, t, p, y0=-206):
    """Regał wypełnia ścianę: środkowa półka (deska na y0 + 440) należy do roczników."""
    st.put(KL.spr("regał", regal_dlugi(), rim=0), 640, y0, p, w=1900, anchor=(0.5, 0.0), shadow=None)
    for i in range(4):
        W.rz(st, t, f"teczki górne {i + 1}", teczki(20, seed=2811 + i), -60 + 470 * i, y0 + 132, w=460, p=p + 0.002, rodzaj="dekoracja")
        W.rz(st, t, f"teczki dolne {i + 1}", teczki(20, seed=2821 + i), -60 + 470 * i, y0 + 752, w=460, p=p + 0.002, rodzaj="dekoracja")
    return y0 + 441


def s_wol_cykl(st, w, t, T):
    tg, te = sl("wol_cykl", "guide"), sl("wol_cykl", "every")
    tk = te + 0.95  # pstryk
    A.kadr(st, t, T, "Z", na=(700, 322), do=(660, 352), typ_do="PS", ruch_="przejazd", od=-0.6, przez=T + 0.6, wejscie=(80, 0, 0.9), seed=46, drift=0.6)
    yp = regal(st, t, W.P_SC, y0=-66)
    p = W.P_SC + 0.006
    # roczniki stoją w rzędzie; ostatni dosuwa się sam, obok otwiera się miejsce na następny
    WK = 60
    x0 = 210
    n = 8
    for i in range(n):
        W.rz(st, t, f"rocznik {2010 + i}", rocznik(str(2010 + i)), x0 + WK * i, yp, w=WK, p=p + 0.0002 * (i % 2), rot=0)
    kw = A.ruch(A.okno(t, tg - 0.55, tg), 0.05, 0.03)
    xk = x0 + WK * n
    dt = 2.5 * math.sin((t - tg) * 30) * math.exp(-7 * max(0, t - tg)) * (t > tg)
    W.rz(st, t, "rocznik 2018", rocznik("2018"), xk + 170 * (1 - kw), yp, w=WK, p=p + 0.0006, rot=5 * math.sin(math.pi * W.clamp(kw)) + dt)
    kr = A.ruch(A.okno(t, te - 0.12, te + 0.42), 0.04, 0.05)
    # reszta półki odsuwa się jak drzwi: powstaje puste miejsce
    xt = xk + 240 - 168 * kw + 100 * kr
    for i in range(3):
        W.rz(st, t, f"teczki obok {i + 1}", teczki(12, seed=2831 + i), xt + 352 * i, yp, w=350, p=p, anchor=(0.0, 1.0), rodzaj="dekoracja")
    jas = 1.0 if t < tk else 0.0
    if te < t < tk:
        W.poswiata(st, xk + WK * 1.5 + 10, yp - 110, 260, p + 0.003, 0.26 * W.clamp((t - te) * 3), (1.0, 0.86, 0.55))
    drabina(st, t, 330, W.P_LALKI - 0.03, y=720)
    # bujająca się lampa
    a = 13 * math.sin(t * 2.3 + 0.8) * math.exp(-0.05 * t)
    lx, ly = 720 + 330 * math.sin(math.radians(a)), -160 + 330 * math.cos(math.radians(a))
    W.nitka(st, t, "kabel lampy", [(720, -160), (lx, ly)], W.P_LALKI - 0.01, width=4, color=(50, 40, 34), alpha=1.0)
    W.rz(st, t, "lampa archiwum", klosz(jas > 0.5), lx, ly - 6, w=170, p=W.P_LALKI - 0.0096, anchor=(0.5, 0.0), rot=-a, rodzaj="dekoracja")
    if jas > 0.5:
        W.poswiata(st, lx - 6, ly + 150, 900, W.P_LALKI - 0.009, 0.46, (1.0, 0.86, 0.56))
        W.snop(st, lx, ly + 40, 560, w=520, p=W.P_LALKI - 0.0092, kolor=(255, 226, 160), alpha=0.22, rot=-a * 0.6)
    W.rampa(st)
    st.spot = (lx, 420, W.P_SC, 420 if jas > 0.5 else 300, 0.5 if jas > 0.5 else 0.55)
    W.swiatlo(st, w, t, dim=1.12 if jas > 0.5 else 0.62, extra=(1.06, 0.98, 0.84) if jas > 0.5 else (0.86, 0.94, 1.12))


@KL.klocek
def klosz(swieci=True, seed=2841):
    w, h = 200, 110
    return KL.sklej(w, h, [(KL.E(w / 2, 92, 17, 15), (255, 238, 180) if swieci else (120, 112, 98), dict(edge=1, cien=0.1)), (KL.P([(82, 6), (118, 6), (192, 84), (8, 84)]), (96, 122, 104), dict(edge=2, shade=0.2)), (KL.R(88, 0, 112, 12), (70, 58, 48), dict(edge=1))], seed)


# ---------- 79 ----------

@KL.klocek
def stara_strona(seed=2851):
    """Otwarta stara książka z bliska: dwie pożółkłe karty; lewa z drobnym drukiem, prawa z miejscem na trzy linijki."""
    w, h = 1000, 460
    im = KL.sklej(w, h, [(KL.P([(6, 30), (w / 2, 14), (w - 6, 30), (w - 2, h - 8), (w / 2, h - 2), (2, h - 8)]), (74, 104, 84), dict(edge=3)), (KL.P([(26, 26), (w / 2 - 6, 16), (w / 2 - 6, h - 24), (22, h - 26)]), (228, 206, 158), dict(edge=2, contrast=0.6)), (KL.P([(w / 2 + 6, 16), (w - 26, 26), (w - 22, h - 26), (w / 2 + 6, h - 24)]), (232, 212, 166), dict(edge=2, contrast=0.6))], seed)

    def rys(d):
        r = KL.random.Random(seed)
        for i in range(17):
            y = 60 + i * 21
            d.line([(62, y), (62 + r.uniform(300, 380), y)], fill=(150, 126, 90, 255), width=5)
        for i, y in enumerate((112, 212, 312)):
            for j in range(i + 1):
                d.polygon([(x, yy) for x, yy in RZ.pts_gwiazdy(552 + 34 * j, y + 4, 13)], fill=(120, 92, 60, 255))
        d.line([(w / 2, 20), (w / 2, h - 22)], fill=(120, 96, 66, 200), width=6)
    return KL.warstwa(im, rys)


@KL.klocek
def linijka(txt, seed=2853):
    n = len(txt)
    w, h = int(20 + n * 17.5), 46
    im = KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 2), (240, 222, 178), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2 + 1), txt, 24, (64, 46, 34), waga=900))


def s_pay_linijki(st, w, t, T):
    ts, td, tj = sl("pay_linijki", "stop"), sl("pay_linijki", "detour"), sl("pay_linijki", "journey")
    A.kadr(st, t, T, "PB", na=(650, 410), ruch_="dojazd", seed=79, wejscie=(-60, 0, 0.9), drift=0.6)
    W.podloga(st, KL.podloga(2400, 200, "deski", (96, 70, 48), seed=2857), y=580)
    yp = regal(st, t, W.P_SC, y0=-300)
    for i in range(16):
        W.rz(st, t, f"stary rocznik {i + 1}", rocznik(str(1921 + i)), 150 + 66 * i, yp, w=64, p=W.P_SC + 0.006)
    drabina(st, t, 1010, W.P_LALKI - 0.03, y=690)
    # pulpit ze starą książką
    W.rz(st, t, "pulpit", KL.sklej(900, 80, [(KL.R(2, 2, 898, 78), (122, 86, 54), dict(edge=2, shade=0.12))], 2855), 600, 640, w=940, p=W.P_LALKI - 0.004, anchor=(0.5, 0.0), rodzaj="mebel")
    bx, by, bw = 600, 662, 860
    k = bw / 1000
    p = W.P_LALKI
    W.rz(st, t, "stara księga", stara_strona(), bx, by, w=bw, p=p, rodzaj="rzecz", crop=False)
    g = lambda u, v: (bx + (u - 500) * k, by + (v - 460) * k)  # noqa: E731
    # trzy linijki odklejają się i odjeżdżają na kołach
    LIN = (("WORTH A STOP", 112, ts, 0), ("WORTH A DETOUR", 212, td, 1), ("WORTH A SPECIAL JOURNEY", 312, tj, 2))
    for i, (txt, v, c, r) in enumerate(LIN):
        img = linijka(txt)
        ww = img.size[0] * k * 0.94
        x0, y0 = g(538 + 34 * (i + 1) + 6, v + 4)
        un = A.gladko(A.okno(t, c - 0.12, c + 0.22))
        q = max(0.0, t - c - 0.2)
        s = 330 * q ** 2 + 60 * q
        if i == 0:
            x, y = x0 + s, y0
        elif i == 1:  # skręca za nią: łuk w górę strony
            z = W.clamp(s / 190)
            x, y = x0 + s, y0 - 88 * k * A.gladko(z)
        else:  # rusza ostatnia, najdłuższą drogą
            x, y = x0 + s * 1.5, y0 + 5 * math.sin(s * 0.05)
        y -= 17 * un
        drg = 1.5 * math.sin(t * 34) * (un > 0.1) * (t < T)
        W.rz(st, t, f"linijka {i + 1}", img, x, y + drg * 0.5, w=ww, p=p + 0.003 + 0.0005 * i, anchor=(0.0, 0.5), rot=-7 * math.sin(math.pi * W.clamp(s / 190)) * (i == 1) + 2.0 * un * math.sin(t * 12) * (q < 0.3), napisy=t < c - 0.2)
        if un > 0.05:
            for j in range(2 if i < 2 else 3):
                ux = x + ww * ((0.14, 0.86) if i < 2 else (0.10, 0.5, 0.90))[j]
                W.opona(st, t, f"koło linijki {i + 1}.{j + 1}", ux, y + 23 * un, 25 * un + 3, p=p + 0.0034 + 0.0005 * i, droga=s)
    # krąg latarki: sunie po stronie, potem prowadzi odjeżdżające linijki
    lx, ly = A.tor(t, (-0.2, (330.0, 400.0)), (1.5, (560.0, 520.0)), (ts - 0.3, (800.0, 380.0)), (tj, (840.0, 470.0)), (T, (930.0, 470.0)))
    st.put(W.J.glow(), lx, ly, p + 0.02, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None, tint=(1.0, 0.94, 0.76))
    for i in range(12):
        r = KL.random.Random(i)
        W.poswiata(st, lx + 160 * math.sin(t * 0.7 + i * 1.9), ly + 110 * math.cos(t * 0.6 + i * 2.7), 8 + 6 * r.random(), p + 0.021, 0.6, (1.0, 0.95, 0.8))
    st.spot = (lx, ly, W.P_LALKI, 290, 0.86)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.2, extra=(1.04, 0.99, 0.9))
