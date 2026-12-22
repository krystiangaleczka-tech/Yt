"""Stary sklep fotograficzny w Londynie (`sklep_foto`): półki z pudłami po sufit, witryna od tyłu, lada, statywy (`d_lampa`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

SEPIA, ZIELEN, MIEDZ, BLYSK = (138, 111, 77), (51, 68, 58), (184, 115, 58), (251, 247, 230)
WX = (-150, 120, 210, 470)  # witryna
PX, PY = 610, 560  # wielkie pudło: środek i dno (na regale z szufladami)


@KL.klocek
def _sciana_s(w=2300, h=1000, seed=1101):
    """Ciemnozielona ściana cała w półkach: pudełka po filmach, aparaty, albumy; kurz."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), ZIELEN, TLO)] + [(KL.R(-4, y, w + 4, y + 15), KL.sh(SEPIA, 0.86), GL2) for y in (232, 372, 512, 652, 792)], seed)
    r = np.random.default_rng(seed)
    czesci = []
    for y in (232, 372, 512, 652, 792):
        x = 740
        while x < w - 60:
            b, hh = int(r.uniform(36, 104)), int(r.uniform(46, 112))
            kol = [(150, 120, 84), (172, 138, 92), (112, 92, 72), (128, 74, 54), (92, 104, 92), (186, 160, 118)][int(r.integers(0, 6))]
            if r.random() < 0.16:  # aparat z obiektywem
                czesci += [(KL.R(x, y - 50, x + 74, y), (58, 54, 54), GL), (KL.E(x + 37, y - 25, 19, 19), (150, 146, 140), GL), (KL.E(x + 37, y - 25, 11, 11), (40, 44, 54), GL), (KL.R(x + 8, y - 60, x + 28, y - 48), (110, 104, 98), GL)]
                x += 86
                continue
            czesci.append((KL.R(x, y - hh, x + b, y), kol, GL))
            if r.random() < 0.5:
                czesci.append((KL.R(x + 8, y - hh * 0.62, x + b - 8, y - hh * 0.32), KL.sh((232, 220, 190), 0.9), dict(kind="gladki", cien=0)))
            x += b + int(r.uniform(3, 16))
    KL._przyklej(im, KL.sklej(w, h, czesci, seed + 1), 0, 0)
    x0, y0, x1, y1 = WX
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(x0 + 510 - 16, y0 + 300 - 16, x1 + 510 + 16, y1 + 300 + 20), KL.sh(SEPIA, 0.7), GL2)], seed + 2), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, y1 + 300)])


@KL.klocek
def _londyn(w=400, h=380, seed=1103):
    """Szary Londyn za witryną: dachy z kominami i deszczowa ulica."""
    k = (170, 176, 180)
    parts = [(KL.R(0, 0, w, h), k, TLO)]
    x = 0
    r = np.random.default_rng(seed)
    while x < w:
        b, g = int(r.uniform(52, 84)), int(r.uniform(90, 150))
        c = KL.sh((128, 116, 110), r.uniform(0.82, 1.1))
        parts += [(KL.R(x, g, x + b, h), c, GL), (KL.P([(x, g + 4), (x + b / 2, g - 30), (x + b, g + 4)]), KL.sh(c, 0.7), GL), (KL.R(x + b * 0.65, g - 44, x + b * 0.82, g - 6), KL.sh(c, 0.8), GL)]
        parts += [(KL.R(x + 12 + 26 * i, g + 26 + 44 * j, x + 26 + 26 * i, g + 48 + 44 * j), (214, 208, 178) if (i + j) % 3 == 0 else (92, 98, 106), dict(kind="gladki", cien=0)) for i in range((b - 14) // 26) for j in range(5)]
        x += b
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _regal_dol(w=520, h=250, seed=1105):
    """Niski regał z szufladami: na nim stoi pudło, za nim chowa się Christian."""
    k = (122, 84, 56)
    parts = [(KL.R(4, 18, w - 4, h), k, dict(edge=2)), (KL.R(0, 2, w, 24), KL.sh(k, 1.3), GL2)]
    for i in range(4):
        for j in range(2):
            x, y = 16 + i * 124, 36 + j * 82
            parts += [(KL.R(x, y, x + 114, y + 72), KL.sh(k, 1.16), GL2), (KL.R(x + 36, y + 14, x + 78, y + 32), (226, 214, 184), GL), (KL.E(x + 57, y + 50, 8, 6), MIEDZ, GL)]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _pudlo(w=330, h=190, seed=1107, przod=False):
    """Wielkie zakurzone pudło: tylna ścianka z klapami albo przód."""
    k = (178, 140, 94)
    if not przod:
        return KL.sklej(w, h, [(KL.P([(30, 60), (10, 6), (w * 0.46, 22), (w * 0.5, 60)]), KL.sh(k, 0.84), GL2), (KL.P([(w * 0.5, 60), (w * 0.56, 16), (w - 12, 2), (w - 28, 60)]), KL.sh(k, 0.78), GL2), (KL.R(20, 52, w - 20, h - 4), KL.sh(k, 0.5), GL)], seed)
    im = KL.sklej(w, h, [(KL.P([(8, 62), (w - 8, 62), (w - 12, h - 2), (12, h - 2)]), k, dict(edge=3, shade=0.12)), (KL.R(9, 62, w - 9, 80), KL.sh(k, 1.18), GL), (KL.P([(2, 66), (9, 60), (0, 120), (-6, 116)]), KL.sh(k, 0.9), GL), (KL.R(w * 0.40, 80, w * 0.60, h - 3), KL.sh(k, 1.08), GL)], seed)
    r = np.random.default_rng(seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x, y, x + 5, y + 3], fill=(236, 226, 204, 120)) for x, y in zip(r.uniform(14, w - 20, 90), r.uniform(64, 120, 90))])


@KL.klocek
def _filtr(i=0, d_=62, seed=1111):
    """Stary filtr fotograficzny: metalowy pierścień z kolorowym szkłem."""
    k = [(206, 92, 62), (226, 176, 70), (84, 130, 112), (98, 118, 160)][i % 4]
    im = KL.sklej(d_, d_, [(KL.E(d_ / 2, d_ / 2, d_ / 2 - 2, d_ / 2 - 2), (92, 88, 86), GL2), (KL.E(d_ / 2, d_ / 2, d_ / 2 - 9, d_ / 2 - 9), k, GL)], seed + i)
    return KL.warstwa(im, lambda d: d.arc([14, 14, d_ - 14, d_ - 14], 190, 260, fill=(255, 250, 236, 220), width=4))


@KL.klocek
def uchwyt(w=64, h=210, seed=1113):
    """Sam uchwyt starej lampy błyskowej: chromowana rurka na baterie, czarny pas, czerwony guzik, obejma. Bez lampy i bez ostrza."""
    ch = (198, 202, 206)
    parts = [(KL.R(w * 0.26, 26, w * 0.74, h - 8), ch, dict(kind="gladki", edge=2, shade=0.35)), (KL.R(w * 0.22, 8, w * 0.78, 34), KL.sh(ch, 0.82), GL2), (KL.R(w * 0.22, h - 26, w * 0.78, h - 3), KL.sh(ch, 0.74), GL2),
             (KL.R(w * 0.24, h * 0.58, w * 0.76, h * 0.84), (48, 46, 50), GL), (KL.R(w * 0.08, h * 0.26, w * 0.92, h * 0.35), (160, 162, 166), GL2), (KL.E(w * 0.5, h * 0.44, 9, 9), (204, 52, 46), GL)]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: (d.line([(w * 0.36, 40), (w * 0.36, h * 0.56)], fill=(255, 255, 255, 220), width=5), [d.line([(w * 0.25, h * y), (w * 0.75, h * y)], fill=(110, 108, 112, 255), width=3) for y in (0.62, 0.67, 0.72, 0.77)]))


@KL.klocek
def _metka(w=76, h=46, seed=1115):
    im = KL.sklej(w, h, [(KL.P([(14, 3), (w - 3, 4), (w - 4, h - 4), (15, h - 3), (3, h / 2)]), (246, 236, 206), GL2)], seed)
    d = ImageDraw.Draw(im)
    d.ellipse([11, h / 2 - 4, 19, h / 2 + 4], fill=(90, 74, 60, 255))
    KL.napis(d, (w * 0.58, h / 2), "USED", 19, (120, 44, 40), waga=800)
    return im


@KL.klocek
def _lada_s(w=1500, h=180, seed=1117):
    k = (98, 66, 46)
    return KL.sklej(w, h, [(KL.R(0, 30, w, h), KL.sh(k, 0.9), dict(kind="gladki", edge=2)), (KL.R(0, 2, w, 36), KL.sh(k, 1.5), dict(kind="gladki", edge=2, contrast=1.1))] + [(KL.R(x, 56, x + 214, h - 14), KL.sh(k, 1.12), GL2) for x in range(20, w, 240)], seed)


@KL.klocek
def _statyw(h=420, seed=1119):
    w = int(h * 0.5)
    k = (110, 78, 50)
    return KL.sklej(w, h, [(KL.L([(w / 2, 70), (14, h)], 10), k, GL), (KL.L([(w / 2, 70), (w / 2 + 6, h - 10)], 10), KL.sh(k, 0.8), GL), (KL.L([(w / 2, 70), (w - 14, h)], 10), k, GL), (KL.R(w / 2 - 46, 14, w / 2 + 46, 74), (74, 56, 46), GL2), (KL.E(w / 2, 44, 20, 20), (188, 150, 86), GL), (KL.E(w / 2, 44, 12, 12), (44, 46, 56), GL)], seed)


def cz_d_lampa():
    ch, fl, le = sl("d_lampa", "christian"), sl("d_lampa", "flash"), sl("d_lampa", "legendary")
    return dict(trzesie=0.0, filtry=[0.02, 0.5, 0.95, 1.4], wynurza=ch - 0.1, najazd=fl - 0.12, blysk=le + 0.05)


def s_d_lampa(st, w, t, T):
    """Pudło na półce się trzęsie, lecą filtry; wynurza się Roger Christian z uchwytem lampy błyskowej, uchwyt błyska zwykłym fleszem, metka dalej wisi."""
    cz = cz_d_lampa()
    wy, naj, bl = cz["wynurza"], cz["najazd"], cz["blysk"]
    kadr(st, t, T, "PO", na=(640 + 24 * A.gladko(A.okno(t, wy, wy + 1.2)), 440 - 30 * A.gladko(A.okno(t, 0.6, wy + 0.5))), ruch_="stoi", pf=P_LALKI, seed=25, drift=0.5, mnoznik=1.44 - 0.10 * A.gladko(A.okno(t, 0.9, wy + 0.5)), wejscie=(0, 30, 0.45))
    najazd(st, t, naj, (706, 398), P_LALKI, m=1.94, dl=0.3, t1=bl - 0.5, dl1=0.45)
    u = uk(st, t)
    x0, y0, x1, y1 = WX
    with u.obiekt("Londyn", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("Londyn", _londyn(), rim=0, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, 0.47, w=430, anchor=(0.5, 0.5), shadow=None)
    tlo(st, _sciana_s())
    podloga(st, KL.podloga(2300, 200, "plytki", (128, 108, 84)), y=POD_Y)
    klad(st, "statyw", _statyw(), 250, 640, P_SC + 0.08, h=350, rodzaj="mebel", rzad="przy_scianie", blur=0)
    klad(st, "statyw wyższy", _statyw(seed=1120), 1130, 636, P_SC + 0.08, h=400, rodzaj="mebel", rzad="przy_scianie", blur=0)
    # pudło na regale: trzęsie się, aż ktoś z niego wyjdzie
    tr = (1 - A.okno(t, wy + 0.1, wy + 0.6))
    dx, rr = 5 * math.sin(t * 37) * tr, 1.8 * math.sin(t * 29) * tr
    klad(st, "pudło (tył)", _pudlo(), PX + dx, PY, P_LALKI - 0.004, w=340, rodzaj="rzecz", rot=rr)
    klad(st, "regał z szufladami", _regal_dol(), PX, PY + 246, P_LALKI + 0.0004, w=512, rodzaj="mebel", rzad="lalki")
    klad(st, "pudło", _pudlo(przod=True), PX + dx, PY, P_LALKI + 0.0005, w=340, rodzaj="rzecz", rot=rr, cien=(6, 6, 8, 0.4))
    # Christian wyrasta z pudła
    e = A.ruch(A.okno(t, wy, wy + 0.5), 0.0, 0.08)
    if t > wy - 0.02:
        po = A.puls(t, bl, 0.03, 0.10, 0.4)
        gora = A.gladko(A.okno(t, wy + 0.05, wy + 0.5))
        C = u.lalka("Roger Christian", "christian", PX - 18, 380, y=PY + 330 - 210 * e, flip=1.0, lean=2 + 2 * math.sin(t * 2), przod=blisko(lambda s: s["punkt"](272, 190 - 16 * math.sin(t * 2.2))), tyl=blisko(lambda s: (s["punkt"](126, 300)[0], s["punkt"](126, 300)[1] + (min(PY - 118, s["punkt"](126, 300)[1]) - s["punkt"](126, 300)[1]) * A.gladko(A.okno(t, wy + 0.4, wy + 0.8))), "tyl"),
                    mina=[(0, "neutral"), (wy + 0.2, "radosc"), (naj, "zdziwienie"), (bl - 0.3, "radosc"), (bl, "zdziwienie"), (bl + 0.45, "radosc")], wejscie=False, kiwa=6 * math.sin(t * 2.6), twarz_zakryta=e < 0.98)
        hx, hy = C["przod"]["dlon"]
        ry = 8 + 6 * math.sin(t * 2.2)
        klad(st, "uchwyt lampy", uchwyt(), hx, hy, C["p"] + 0.0002, h=132, anchor=(0.5, 0.70), rot=ry, z=0.05, cien=(5, 8, 8, 0.4))
        a = math.radians(ry)
        mx, my = hx + 20 * math.cos(a) + 30 * math.sin(a), hy - 42 * math.cos(a) + 20 * math.sin(a)
        st.line([(mx, my), (mx + 14, my + 22)], C["p"] + 0.0003, width=1.6, color=(90, 70, 54), alpha=0.95, z=0.06)
        klad(st, "metka", _metka(), mx + 12, my + 20, C["p"] + 0.0004, w=46, anchor=(0.12, 0.5), rot=62 + 16 * math.sin(t * 3.1), z=0.07, cien=(2, 3, 3, 0.4))
        gx, gy = hx + 88 * math.sin(a), hy - 90 * math.cos(a)
        ladu = A.okno(t, naj, bl)
        if ladu > 0 and t < bl:  # kondensator się ładuje: mały ciepły punkt
            swieci(st, gx, gy, 60 + 70 * ladu, C["p"] + 0.003, alpha=0.25 + 0.35 * ladu, barwa=(1.0, 0.92, 0.7))
        if bl <= t < bl + 0.5:
            q = A.okno(t, bl, bl + 0.5)
            swieci(st, gx, gy, 760 * (1 - 0.6 * q), C["p"] + 0.003, alpha=1.0 * (1 - q) ** 1.5, barwa=(1.0, 0.99, 0.94))
            kreski(st, t, bl, gx, gy, P_LALKI + 0.006, r=120, ile=14, trwa=0.24)
        for i in range(3):
            kurz(st, t, wy + 0.1 * i, PX - 80 + 80 * i, PY - 116, P_LALKI + 0.002, sila=1.0, ile=6, seed=20 + i)
    # filtry wypadają z pudła
    for i, t0 in enumerate(cz["filtry"]):
        t0 -= 0.12 * (i == 0)
        dt = t - t0
        if 0 <= dt < 1.5:
            vx = (-190, 210, -120, 160)[i]
            klad(st, f"filtr {i}", _filtr(i), PX + vx * 0.45 + vx * dt, PY - 122 - 330 * dt + 900 * dt * dt, P_LALKI + 0.0022, w=44, rot=500 * dt * (1 if vx > 0 else -1), anchor=(0.5, 0.5), cien=(4, 6, 6, 0.4))
    # sprzedawca za ladą po prawej mruży oczy
    mruz = A.gladko(A.okno(t, bl, bl + 0.08)) * (1 - A.gladko(A.okno(t, bl + 0.9, bl + 1.2)))
    klad(st, "lada", _lada_s(), 640, 798, P_PRZOD, w=1500, rodzaj="mebel", rzad="przod")
    zas = A.gladko(A.okno(t, bl + 0.02, bl + 0.16)) * (1 - A.gladko(A.okno(t, bl + 0.8, bl + 1.15)))
    u.lalka("sprzedawca", "sprzedawca", 968, 372, y=STOPY + 6, flip=-1.0, lean=-7 * mruz + 2 * math.sin(t * 1.6), przod=A.siega(lambda s: s["punkt"](236, 196), t, bl, bl + 0.14, bl + 0.8, bl + 1.15, kat0=34), tyl=20, mina=[(0, "neutral"), (0.4, "zdziwienie"), (wy + 0.3, "neutral"), (bl, "strach"), (bl + 1.0, "zlosc")], oczy=None if mruz < 0.5 else "zamkniete", wejscie=False, kiwa=5 * math.sin(t * 2.1))
    podpis(st, t, "ROGER CHRISTIAN", 390, 252, t0=wy + 0.3, trwanie=naj - wy - 0.42)
    if 0 <= t - bl < 0.085:  # dwie klatki białego błysku
        with u.obiekt("błysk", "dekoracja", p=P_PRZOD + 0.04):
            st.put(KL.spr("biel", _biel(), rim=0, crop=False, pad=0), CX, 360, P_PRZOD + 0.04, w=2600, anchor=(0.5, 0.5), mode="add", alpha=0.62, shadow=None, blur=0, z=3)
    for i in range(12):  # kurz w powietrzu
        q = (t * 0.07 + i * 0.083) % 1.0
        klad(st, f"pyłek {i}", _pylek(), 260 + 66 * i + 24 * math.sin(t * 0.8 + i), 200 + 380 * q, P_LALKI + 0.01, w=7, rodzaj="dekoracja", anchor=(0.5, 0.5), cien=None, alpha=0.5, mode="add")
    rampa(st)
    swiatlo(st, w, t, barwa=(1.04, 0.99, 0.90), dim=1.0)


@KL.klocek
def _biel(w=64, h=48):
    return Image.new("RGBA", (w, h), (255, 252, 240, 255))


@KL.klocek
def _pylek(w=14):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([3, 3, w - 3, w - 3], fill=(255, 236, 196, 200))
    return im
