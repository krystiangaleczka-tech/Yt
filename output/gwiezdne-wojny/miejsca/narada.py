"""Stół na ranczu (`narada`): drewniane belki, okno na wzgórza, deski, długi stół, ławy i jedna miedziana lampa nad środkiem.

Warianty: A — stół w poprzek, wieczór, Lucas sam w kręgu lampy (`d_koperty`); B — stół w głąb, dzień, okładka SEVEN jak obrus,
ludzie po obu stronach (`d_spotkanie`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, POD_Y, STOPY, TLO, Image, ImageDraw, math, np

ZIELEN_N, MIEDZ_N, LAK_N, KRAG_N = (35, 56, 47), (180, 104, 60), (157, 34, 48), (246, 213, 142)
DREWNO_N, KOPERTA_N = (134, 88, 56), (238, 224, 190)


@KL.klocek
def _sciana_n(pora="wieczor", w=2300, h=1000, seed=4001):
    """Ciemnozielona ściana z desek, belki pod sufitem, wielkie okno na wzgórza z dębem, półka."""
    r = np.random.default_rng(seed)
    z = ZIELEN_N if pora == "wieczor" else (74, 104, 88)
    b = KL.sh(DREWNO_N, 0.62 if pora == "wieczor" else 0.92)
    par = [(KL.R(0, 0, w, h), z, dict(TLO, contrast=0.6))]
    par += [(KL.R(x, 0, x + 92, h), KL.sh(z, float(r.uniform(0.92, 1.10))), dict(TLO, contrast=0.5, edge=1)) for x in range(0, w, 94)]
    # okno: x 660–1150 arkusza → 150–640 sceny
    ox0, oy0, ox1, oy1 = 640, 330, 1130, 690
    if pora == "wieczor":
        nb, w1, w2, dab_ = ((78, 70, 116), (150, 96, 112), (226, 148, 98)), (66, 60, 84), (44, 46, 62), (30, 34, 40)
    else:
        nb, w1, w2, dab_ = ((226, 238, 238), (244, 246, 232), (252, 248, 226)), (206, 216, 186), (178, 196, 142), (128, 150, 104)
    par += [(KL.R(ox0 - 18, oy0 - 18, ox1 + 18, oy1 + 18), b, dict(edge=3))]
    par += [(KL.R(ox0, oy0 + i * (oy1 - oy0) / 3, ox1, oy1), nb[i], dict(kind="gladki", contrast=0.4)) for i in range(3)]
    par += [(KL.P([(ox0, oy1 - 96), (ox0 + 130, oy1 - 128), (ox0 + 280, oy1 - 98), (ox0 + 400, oy1 - 122), (ox1, oy1 - 92), (ox1, oy1), (ox0, oy1)]), w1, GL2),
            (KL.P([(ox0, oy1 - 40), (ox0 + 170, oy1 - 62), (ox0 + 360, oy1 - 40), (ox1, oy1 - 58), (ox1, oy1), (ox0, oy1)]), w2, GL2),
            (KL.R(ox0 + 104, oy1 - 124, ox0 + 116, oy1 - 50), dab_, GL), (KL.M(KL.E(ox0 + 110, oy1 - 140, 58, 34), KL.E(ox0 + 76, oy1 - 124, 34, 22), KL.E(ox0 + 146, oy1 - 122, 36, 24)), dab_, GL2)]
    par += [(KL.R(ox0 + k * (ox1 - ox0) / 3 - 6, oy0, ox0 + k * (ox1 - ox0) / 3 + 6, oy1), b, dict(edge=2)) for k in (1, 2)] + [(KL.R(ox0, oy0 + 168, ox1, oy0 + 178), b, dict(edge=2)), (KL.R(ox0 - 34, oy1 + 10, ox1 + 34, oy1 + 34), KL.sh(b, 1.15), dict(edge=2))]
    # półka z segregatorami po prawej
    px0, px1, py = 1530, 1760, 560
    x = px0 + 8
    while x < px1 - 26:
        s, wy = int(r.uniform(18, 32)), int(r.uniform(74, 108))
        par.append((KL.R(x, py - wy, x + s, py), KL.sh([(150, 72, 54), (190, 158, 104), (92, 116, 120), (128, 92, 70)][int(r.integers(0, 4))], 0.72 if pora == "wieczor" else 1.05), GL2))
        x += s + 2
    par += [(KL.R(px0 - 10, py, px1 + 10, py + 16), b, dict(edge=2))]
    # belki
    par += [(KL.R(0, 190, w, 236), KL.sh(b, 0.9), dict(edge=3))] + [(KL.R(x, 120, x + 54, 262), KL.sh(b, 1.08), dict(edge=3)) for x in range(90, w, 420)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _lampa_n(w=230, h=150, seed=4003):
    """Miedziany klosz jak kapelusz, od dołu jasny krąg. Góra arkusza = uchwyt kabla."""
    im = KL.sklej(w, h, [(KL.R(w / 2 - 12, 2, w / 2 + 12, 30), KL.sh(MIEDZ_N, 0.7), dict(edge=2)), (KL.P([(w / 2 - 34, 24), (w / 2 + 34, 24), (w - 8, h - 26), (8, h - 26)]), MIEDZ_N, dict(kind="gladki", edge=3, shade=0.2)),
                         (KL.E(w / 2, h - 26, w / 2 - 8, 15), (255, 236, 178), dict(kind="gladki", edge=2))], seed)
    return KL.warstwa(im, lambda d: d.polygon([(w / 2 - 20, 34), (w / 2 - 4, 34), (w * 0.28, h - 44), (w * 0.14, h - 44)], fill=(255, 214, 170, 90)))


@KL.klocek
def _stol_n(w0=980, w1=1180, gl=112, nogi=118, seed=4005):
    """Długi dębowy stół: blat w skrócie, listwa z przodu, dwie pary grubych nóg."""
    w, h = w1 + 20, gl + 46 + nogi
    c = w / 2
    k = DREWNO_N
    im = KL.sklej(w, h, [(KL.P([(c - w1 * 0.42, gl + 40), (c - w1 * 0.35, gl + 40), (c - w1 * 0.365, h - 3), (c - w1 * 0.405, h - 3)]), KL.sh(k, 0.82), dict(edge=3)), (KL.P([(c + w1 * 0.42, gl + 40), (c + w1 * 0.35, gl + 40), (c + w1 * 0.365, h - 3), (c + w1 * 0.405, h - 3)]), KL.sh(k, 0.82), dict(edge=3)),
                         (KL.R(c - w1 / 2 + 26, gl + 10, c + w1 / 2 - 26, gl + 46), KL.sh(k, 0.78), dict(edge=2)),
                         (KL.P([(c - w0 / 2, 4), (c + w0 / 2, 4), (c + w1 / 2, gl), (c - w1 / 2, gl)]), KL.sh(k, 1.18), dict(edge=2, shade=-0.1)),
                         (KL.R(c - w1 / 2, gl - 2, c + w1 / 2, gl + 18), KL.sh(k, 1.0), dict(edge=2))], seed)

    def rys(d):
        for q in (0.26, 0.52, 0.76):  # deski blatu
            y = 4 + (gl - 4) * q
            ww = w0 + (w1 - w0) * q
            d.line([(c - ww / 2 + 4, y), (c + ww / 2 - 4, y)], fill=KL.sh(k, 0.8) + (170,), width=3)
        r = np.random.default_rng(seed)
        for _ in range(60):
            q = r.uniform(0.04, 0.96)
            y = 4 + (gl - 4) * q
            ww = w0 + (w1 - w0) * q
            x = c + r.uniform(-0.48, 0.40) * ww
            d.line([(x, y), (x + r.uniform(30, 110), y + 1)], fill=KL.sh(k, r.uniform(0.92, 1.36)) + (120,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _krzeslo_n(w=120, h=300, seed=4007):
    """Ciężkie krzesło z wysokim oparciem ze szczebli, z przodu."""
    k = KL.sh(DREWNO_N, 0.72)
    return KL.sklej(w, h, [(KL.R(10, 4, 26, h - 3), k, dict(edge=2)), (KL.R(w - 26, 4, w - 10, h - 3), k, dict(edge=2)), *[(KL.R(20, y, w - 20, y + 20), KL.sh(k, 1.12), dict(edge=2)) for y in (14, 58, 102)], (KL.R(4, 168, w - 4, 192), KL.sh(k, 1.2), dict(edge=2))], seed)


@KL.klocek
def koperta(nr="VII", w=210, h=134, seed=4011):
    """Kremowa koperta zaklejona czerwonym lakiem; na laku odciśnięty numer."""
    im = KL.sklej(w, h, [(KL.P([(3, 4), (w - 4, 3), (w - 3, h - 4), (4, h - 3)]), KOPERTA_N, dict(kind="gladki", edge=3)), (KL.P([(6, 6), (w - 6, 6), (w / 2 + 12, h * 0.60), (w / 2 - 12, h * 0.60)]), KL.sh(KOPERTA_N, 0.94), dict(kind="gladki", edge=2))], seed + len(nr))
    r = np.random.default_rng(seed + ord(nr[-1]) + len(nr))
    cx, cy, R = w / 2, h * 0.56, 43
    kr = [(cx + (R + r.uniform(-4, 6)) * math.cos(a), cy + (R + r.uniform(-4, 6)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
    lak = KL.sklej(w, h, [(KL.P(kr), LAK_N, dict(kind="gladki", edge=2, shade=0.1)), (KL.E(cx, cy, 34, 34), KL.sh(LAK_N, 0.82), dict(kind="gladki", edge=1))], seed + 1)
    im.alpha_composite(lak)
    d = ImageDraw.Draw(im)
    KL.napis(d, (cx, cy + 1), nr, 30 if nr != "VIII" else 25, (252, 226, 210), waga=900)
    return im


@KL.klocek
def _snop_n(w=900, h=620, seed=4013):
    """Stożek światła spod klosza (miękki, do rysowania światłem)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    pol = 60 + (w / 2 - 70) * (y / h)
    a = np.clip(1 - np.abs(x - w / 2) / pol, 0, 1) ** 0.7 * (1 - 0.72 * y / h) * np.clip(y / 14, 0, 1)
    return Image.fromarray(np.dstack([np.full((h, w), 255), np.full((h, w), 226), np.full((h, w), 160), a * 255]).astype(np.uint8), "RGBA")


def scena_n(st, t, pora, lampa_x=640, swiec=1.0):
    u = uk(st, t)
    tlo(st, _sciana_n(pora), p=0.50)
    podloga(st, KL.podloga(2300, 220, "deski", (84, 58, 44) if pora == "wieczor" else (168, 124, 88)), y=POD_Y - 6)
    # zegar po prawej
    zx, zy = 1010, 150
    with u.obiekt("zegar", "dekoracja", rzad="sciana", p=0.505):
        st.put(KL.spr("zegar rancza", KL.zegar_tarcza(96, (110, 70, 46), (236, 226, 200) if pora == "wieczor" else (246, 240, 222)), rim=0, crop=False, pad=0), zx, zy, 0.505, w=92, anchor=(0.5, 0.5), shadow=(4, 6, 6, 0.4))
        for a, dl, g in ((210 if pora == "wieczor" else 300, 22, 5), (48 if pora == "wieczor" else 180, 32, 4), ((t * 6 + 60) // 6 * 6, 34, 1.6)):
            r_ = math.radians(a - 90)
            st.line([(zx, zy), (zx + dl * math.cos(r_), zy + dl * math.sin(r_))], 0.506, g, (52, 44, 42), alpha=1.0)
    # lampa na kablu
    kol = 0.8 * math.sin(t * 1.3)
    lx = lampa_x + 220 * math.sin(math.radians(kol))
    with u.obiekt("kabel lampy", "dekoracja", rzad="za_meblem", p=0.800):
        st.line([(lampa_x, -160), (lx, 66)], 0.800, 5, (44, 34, 32), alpha=1.0)
    klad(st, "miedziana lampa", _lampa_n(), lx, 60, 0.801, w=204, anchor=(0.5, 0.0), rot=-kol, rodzaj="dekoracja", cien=(6, 10, 10, 0.35))
    if swiec > 0:
        st.put(KL.spr("snop lampy", _snop_n(), rim=0, crop=False, pad=0), lx, 168, 0.802, w=900, anchor=(0.5, 0.0), sy=0.72, mode="add", alpha=0.30 * swiec, shadow=None, tint=(1.0, 0.86, 0.56))
        swieci(st, lx, 176, 300, 0.8015, alpha=0.6 * swiec, barwa=(1.0, 0.88, 0.56), sy=0.5)


def stol_n(st, t, x, y0, w0, w1, gl, nogi):
    im = _stol_n(w0, w1, gl, nogi)
    klad(st, "stół", im, x, y0 - 4 + im.size[1], P_BLAT, w=im.size[0], rodzaj="mebel", rzad="przod", cien=(0, 10, 16, 0.4))


# ---------------------------------------------------------------------------------------------------- A: wieczór
EX, EY = (536, 700, 864), 562  # środki kopert, dół leżącej koperty
AY0, AGL = 470, 112


def cz_d_koperty():
    th, ex, t2, co = sl("d_koperty", "three"), sl("d_koperty", "exactly"), sl("d_koperty", "three", 2), sl("d_koperty", "copies")
    return dict(kladzie=[0.42, th + 0.02, th + 0.44], liczy=[ex + 0.04, t2 + 0.04, co + 0.04], poprawia=co + 0.72)


def s_d_koperty(st, w, t, T):
    """Lucas sam przy długim stole kładzie w kręgu lampy trzy koperty z lakiem, liczy je palcem i poprawia ostatnią o milimetr."""
    cz = cz_d_koperty()
    ks, li, po = cz["kladzie"], cz["liczy"], cz["poprawia"]
    e = A.gladko(A.okno(t, 0.1, ks[2] + 0.1))
    kadr(st, t, T, "PO", na=(640 + 44 * e, 366 + 54 * e), ruch_="stoi", pf=P_LALKI, seed=73, drift=0.4, mnoznik=1.04 + 0.36 * e + 0.06 * A.gladko(A.okno(t, ks[2], T)), wejscie=(-30, 0, 0.35))
    u = uk(st, t)
    scena_n(st, t, "wieczor", lampa_x=700)
    for i, x in enumerate((262, 420, 992, 1140)):  # puste krzesła po obu stronach
        klad(st, f"puste krzesło {i + 1}", _krzeslo_n(), x, 640, 0.700, w=112, rodzaj="mebel", rzad="przy_scianie", cien=(6, 8, 10, 0.35))
    # Lucas: idzie wzdłuż stołu i kładzie; potem wraca, licząc od ostatniej
    ch = A.chod(t, (0, 430), (ks[0] + 0.5, 438), (ks[1] - 0.12, 596), (ks[1] + 0.02, 600), (ks[2] - 0.04, 756), (ks[2] + 0.12, 766), (li[0] - 0.08, 944), (li[1] - 0.06, 786), (li[2] - 0.06, 628), (T, 624))
    X = ch["x"]
    wl = t > ks[2] + 0.26  # od tej chwili patrzy w lewo
    fl = -1.0 if wl else 1.0
    ile = sum(t >= q for q in ks)
    ost = 0

    def przod(s):
        if t < ks[2] + 0.02:  # kładzie
            i = next(j for j in range(3) if t < ks[j] + 0.14 or j == 2)
            f = A.gladko(A.okno(t, ks[i] - 0.36, ks[i]))
            od_ = A.gladko(A.okno(t, ks[i] + 0.02, ks[i] + 0.34)) if i == 2 else 0
            g = s["punkt"](210, 316)
            c = (EX[i] - 34, EY - 46)
            return g[0] + (c[0] - g[0]) * f * (1 - od_), g[1] + (c[1] - g[1]) * f * (1 - od_) - 26 * math.sin(math.pi * f)
        g = s["punkt"](212, 330)
        x, y = g
        for j, q in enumerate(li):  # liczy: stuka palcem w lak
            c = (EX[2 - j] + 12, EY - 58)
            f = A.puls(t, q, 0.13, 0.05, 0.14)
            x, y = x + (c[0] - x) * f, y + (c[1] - y) * f - 6 * (1 - f) * (f > 0)
        f = A.gladko(A.okno(t, po - 0.30, po)) * (1 - A.gladko(A.okno(t, po + 0.42, po + 0.74)))
        c = (EX[0] + 74 - 5 * A.gladko(A.okno(t, po, po + 0.26)), EY - 34)
        return x + (c[0] - x) * f, y + (c[1] - y) * f

    def tyl(s):
        if t < ks[2] - 0.1:  # pod ręką trzyma koperty, które czekają
            return s["punkt"](196, 330)
        b = s["bark_przod"]
        q = A.gladko(A.okno(t, ks[2], ks[2] + 0.4))
        a = s["punkt"](196, 330)
        c = (b[0] + 62 * fl, AY0 + 34)
        return a[0] + (c[0] - a[0]) * q, a[1] + (c[1] - a[1]) * q
    kiw = 0.0
    for q in li:
        kiw += 7 * A.puls(t, q + 0.05, 0.08, 0.02, 0.14)
    L = u.lalka("Lucas", "lucas12", X, 446, y=STOPY + 4, flip=fl, hop=ch["hop"], rzad="za_meblem", lean=(6 * max(A.puls(t, q, 0.3, 0.05, 0.25) for q in ks) + ch["lean"] * 0.5) if not wl else -5 * max(A.puls(t, q, 0.13, 0.05, 0.16) for q in li + [po + 0.1]) + ch["lean"] * 0.4,
                przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=0.0190, kiwa=kiw, mina=[(0, "neutral"), (ks[1], "radosc"), (li[0] - 0.2, "neutral"), (li[2] + 0.1, "radosc"), (po - 0.1, "neutral")], wejscie=False)
    stol_n(st, t, 640, AY0, 1010, 1190, AGL, 104)
    swieci(st, 700, 524, 760, P_BLAT + 0.0004, alpha=0.44, barwa=(1.0, 0.86, 0.54), sy=0.24)
    # koperty: czekające w tylnej ręce, w drodze, na stole
    for i, nr in enumerate(("VII", "VIII", "IX")):
        im = koperta(nr)
        if t >= ks[i]:
            x = EX[i] - (4 * (1 - A.gladko(A.okno(t, po, po + 0.26))) - 4 if i == 0 else 0)
            x = EX[i] + (6 * (1 - A.gladko(A.okno(t, po, po + 0.26))) if i == 0 else 0)
            rot = (2.4 * (1 - A.gladko(A.okno(t, po, po + 0.26)))) if i == 0 else 0
            klad(st, f"koperta {nr}", im, x, EY + 8, P_BLAT + 0.0010 + 0.0001 * i, w=148, sy=0.80, rot=rot, cien=(5, 6, 6, 0.42))
            if t > ks[i] + 0.4 and not any(q - 0.16 < t < q + 0.24 for q in li) and not po - 0.4 < t:
                u.napis(f"koperta {nr}", (0.32, 0.32, 0.68, 0.82), nr, oprocz=("Lucas",))
        else:
            f = A.gladko(A.okno(t, ks[i] - 0.36, ks[i]))
            a = L["tyl"]["dlon"]
            pos = (a[0] + 24 + 7 * i, a[1] + 16 - 5 * i)
            if f > 0:
                d_ = L["przod"]["dlon"]
                q = A.okno(f, 0, 0.3)
                pos = (pos[0] + (d_[0] + 34 * f - pos[0]) * q, pos[1] + (d_[1] + 52 * f + 20 * (1 - f) - pos[1]) * q)
            klad(st, f"koperta {nr}", im, pos[0], pos[1], L["p"] + (0.0186 if f > 0 else 0.0182 - 0.0002 * i), w=(112 + 36 * f), sy=1 - 0.2 * f, anchor=(0.5, 0.5 + 0.5 * f), rot=-10 * (1 - f) + 4 * i * (1 - f), cien=(5, 7, 7, 0.4))
    for i, q in enumerate(ks):
        kreski(st, t, q, EX[i], EY - 40, P_LALKI + 0.016, r=112, ile=10, trwa=0.18)
    for i, q in enumerate(li):
        kreski(st, t, q, EX[2 - i], EY - 60, P_LALKI + 0.020, r=62, ile=7, trwa=0.16)
    swiatlo(st, w, t, barwa=(1.06, 0.99, 0.88), dim=1.06, reflektor=(700, 430, P_LALKI, 860, 0.42))
    odslona(st, t, 7)


# ---------------------------------------------------------------------------------------------------- B: dzień
BX_, BY0, BGL, BW0, BW1 = 716, 442, 156, 560, 800


@KL.klocek
def _obrus(rog=0, fala=0, w=940, h=330, seed=4021):
    """Okładka SEVEN rozłożona jak obrus (blat w skrócie + zwis z przodu). rog 0..12 — jak wysoko podniesiony lewy przedni róg,
    fala 0..8 — jak bardzo jeszcze faluje w powietrzu. Punkt (w/2, 80) arkusza = środek tylnej krawędzi stołu."""
    c, y0, y1 = w / 2, 80, 80 + BGL
    a0, a1, zw = BW0 / 2 + 8, BW1 / 2 + 10, 34
    f = fala / 8.0

    def pt(x, y):  # x −1..1, y 0..1 na blacie → arkusz
        b = 74 * f * math.sin(math.pi * (x + 1) / 2) * (0.6 + 0.4 * math.cos(y * 5 + 1)) + 14 * f * math.sin(x * 7 + 2 * y)
        a = a0 + (a1 - a0) * y
        return c + a * x, y0 + (y1 - y0) * y - b
    L = rog / 12.0
    n = 15
    xs = np.linspace(-1, 1, n)
    tyl_ = [pt(x, 0) for x in xs]
    # linia zgięcia: P na przedniej krawędzi, Q na lewej
    px, qy = -1 + 0.92 * L, 1 - 0.94 * L
    przod_x = [x for x in np.linspace(1, -1, 2 * n) if x > px] + [px]
    zwis = [(pt(x, 1)[0], pt(x, 1)[1] + zw + 5 * math.sin(x * 16)) for x in przod_x]
    wierzch = tyl_ + [pt(1, y) for y in (0.33, 0.66)] + [pt(x, 1) for x in przod_x] + [pt(-1, qy)] + [pt(-1, y) for y in np.linspace(qy, 0, 4)[1:-1]]
    par = [(KL.P(wierzch), CZERWIEN, dict(kind="gladki", edge=2, contrast=0.9)),
           (KL.P([pt(x, 1) for x in przod_x] + zwis[::-1]), KL.sh(CZERWIEN, 0.84), dict(kind="gladki", edge=2))]
    im = KL.sklej(w, h, par, seed)
    d = ImageDraw.Draw(im)
    if L < 0.03:
        d.line([pt(x, 0.10) for x in np.linspace(-0.92, 0.92, 24)] + [pt(0.92, 0.90)] + [pt(x, 0.90) for x in np.linspace(0.92, -0.92, 24)] + [pt(-0.92, 0.10)], fill=(208, 162, 76, 255), width=3)
    else:
        d.line([pt(max(-0.92, -0.9), max(0.10, qy - 0.12))] + [pt(-0.92, 0.10)] + [pt(x, 0.10) for x in np.linspace(-0.92, 0.92, 24)] + [pt(0.92, 0.90)] + [pt(x, 0.90) for x in np.linspace(0.92, min(0.9, px + 0.12), 20)], fill=(208, 162, 76, 255), width=3)
    # napis na wierzchu, w skrócie blatu
    nap = Image.new("RGBA", (520, 170), (0, 0, 0, 0))
    KL.napis(ImageDraw.Draw(nap), (260, 85), "SEVEN", 150, (246, 232, 200), waga=900)
    q0, q1, q2, q3 = pt(-0.02, 0.18), pt(0.78, 0.18), pt(0.80, 0.84), pt(-0.04, 0.84)
    im.alpha_composite(_na_czworokat(nap, (q0, q1, q2, q3), im.size))
    if L > 0.02:  # odwinięty róg: spód okładki, kremowa wyklejka
        P_, Q_ = pt(px, 1), pt(-1, qy)
        C_ = pt(-1, 1)
        K_ = (C_[0] + 70 * L + 20, C_[1] - 146 * L)
        m1 = ((P_[0] + K_[0]) / 2 + 26 * L, (P_[1] + K_[1]) / 2 + 16 * L)
        rog_ = KL.sklej(w, h, [(KL.P([Q_, K_, m1, P_]), (222, 206, 172), dict(kind="gladki", edge=3, shade=0.1)), (KL.P([K_, (K_[0] + 12, K_[1] + 10), (m1[0] + 8, m1[1] - 2), (P_[0] + 4, P_[1] - 4), P_, m1]), CZERWIEN_CIEN, GL)], seed + 1)
        im.alpha_composite(rog_)
    return im


def rog_obrusa(L):
    """Miejsce chwytu (podniesiony róg) w scenie dla L 0..1."""
    x = BX_ - (BW1 / 2 + 10) + 70 * L + 20 * (L > 0.02)
    return x, BY0 + BGL - 146 * L


def _na_czworokat(img, q, rozmiar):
    """Obraz rozpięty na czworokącie (perspektywa): lewy górny, prawy górny, prawy dolny, lewy dolny."""
    w, h = img.size
    zr = [(0, 0), (w, 0), (w, h), (0, h)]
    m = []
    for (x, y), (X, Y) in zip(q, zr):
        m.append([x, y, 1, 0, 0, 0, -X * x, -X * y])
        m.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    k = np.linalg.solve(np.array(m, float), np.array([v for p_ in zr for v in p_], float))
    return img.transform(rozmiar, Image.PERSPECTIVE, tuple(k), Image.BICUBIC)


def nitka_na_palcu(st, t, x, y, p, dl=46, zsuw=0.0):
    """Nitka z umowy zawiązana na palcu (76 → 77 → 78): pętelka i luźny koniec."""
    with uk(st, t).obiekt("nitka na palcu", "rzecz", p=p):
        yy = y + 90 * zsuw
        st.line([(x - 9, yy - 3), (x, yy + 2), (x + 9, yy - 3), (x, yy - 7), (x - 9, yy - 3)], p, 3.4, (244, 238, 224), alpha=1.0)
        st.line([(x + 2 * math.sin(t * 2 + i * 0.6) * i / 3 + 1.2 * i, yy + 2 + dl * i / 6) for i in range(7)], p, 3.0, (244, 238, 224), alpha=1.0)


def cz_d_spotkanie():
    se, st_, wa, hi = sl("d_spotkanie", "Seven"), sl("d_spotkanie", "story"), sl("d_spotkanie", "wasn't"), sl("d_spotkanie", "his")
    return dict(opada=0.62, podnosi=se - 0.12, zaglada=se + 0.42, widzi=st_ - 0.35, opuszcza=wa - 0.04, gladzi=hi + 0.02)


def s_d_spotkanie(st, w, t, T):
    """Dwoje ludzi rozkłada na stole okładkę SEVEN jak obrus; Lucas podnosi róg, szuka pod spodem swoich kopert, znajduje sam blat i wygładza go."""
    cz = cz_d_spotkanie()
    op, pod, zag, wi, opu, gl = cz["opada"], cz["podnosi"], cz["zaglada"], cz["widzi"], cz["opuszcza"], cz["gladzi"]
    e = A.gladko(A.okno(t, zag, T - 0.3))
    kadr(st, t, T, "PO", na=(610 + 40 * e, 424 - 34 * e), ruch_="stoi", pf=P_LALKI, seed=77, drift=0.4, mnoznik=1.27 - 0.13 * e, wejscie=(30, 0, 0.35))
    u = uk(st, t)
    scena_n(st, t, "dzien", lampa_x=716, swiec=0.0)
    swieci(st, 400, 230, 1000, 0.52, alpha=0.36, barwa=(1.0, 0.98, 0.86))
    # za stołem: dwoje z ekipy filmu
    f = 1 - A.gladko(A.okno(t, -0.25, op)) if t < op else 0.0
    f = max(0.0, f) if t < op else 0.10 * math.exp(-6 * (t - op)) * abs(math.cos((t - op) * 14))
    unies = 60 * f
    kraw = 24 * (1 - A.gladko(A.okno(t, op + 0.05, op + 0.35)))
    roz = [(op + 0.35, pod - 0.05), (gl + 0.35, T - 0.35)]
    u.lalka("osoba z ekipy", "narada2", 604, 372, y=STOPY - 34, flip=1.0 if t < zag + 0.1 or t > opu + 0.3 else -1.0, rzad="za_meblem", lean=3 * f, przod=blisko(lambda s: (680 if s["flip"] > 0 else 528, BY0 + 34 - unies - kraw)), tyl=blisko(lambda s: (528 if s["flip"] > 0 else 680, BY0 + 40 - unies - kraw), "tyl"), lokiec=("przod", "tyl"), rece=0.0185, mowi=roz,
            mina=[(0, "radosc"), (zag + 0.1, "zdziwienie"), (opu, "neutral"), (gl + 0.3, "radosc")], wejscie=False)
    u.lalka("druga osoba z ekipy", "narada1", 1046, 388, y=STOPY - 26, flip=-1.0, rzad="za_meblem", lean=-3 * f, przod=blisko(lambda s: (980, BY0 + 16 - unies - kraw)), tyl=blisko(lambda s: (1116, BY0 + 40 - 0.2 * unies - kraw), "tyl"), lokiec=("przod", "tyl"), rece=0.0185, mowi=[(op + 0.9, pod + 0.3)],
            mina=[(0, "radosc"), (zag + 0.25, "zdziwienie"), (opu + 0.1, "neutral")], wejscie=False)
    stol_n(st, t, BX_, BY0, BW0, BW1, BGL, 84)
    # okładka jak obrus
    L = A.ruch(A.okno(t, pod, zag), 0.0, 0.05) if t < opu else 1 - A.gladko(A.okno(t, opu, gl))
    L = max(0.0, min(1.0, L + 0.03 * math.sin(t * 3.0) * (zag < t < opu)))
    im = _obrus(int(round(L * 12)), int(round(f * 8)))
    klad(st, "okładka SEVEN", im, BX_, BY0 - 80 + im.size[1], P_BLAT + 0.0008, w=im.size[0], cien=(0, 8, 10, 0.4))
    if t > op + 0.3:
        u.napis("okładka SEVEN", (0.48, 0.34, 0.83, 0.66), "SEVEN", oprocz=("Lucas",))
    # Lucas z lewej, przy samym rogu
    rx, ry = rog_obrusa(round(L * 12) / 12)
    sch = A.gladko(A.okno(t, pod - 0.1, zag + 0.2)) * (1 - A.gladko(A.okno(t, opu, gl)))
    wyg = A.gladko(A.okno(t, gl - 0.05, gl + 0.22))

    def przod(s):
        a = (rx - 2, ry + 6) if t > pod - 0.2 else (rx + 8, BY0 + BGL - 6)
        q = A.gladko(A.okno(t, pod - 0.4, pod - 0.05))
        b = s["punkt"](208, 340)
        a = (b[0] + (a[0] - b[0]) * q, b[1] + (a[1] - b[1]) * q)
        g = (366 + 46 * math.sin((t - gl) * 5.2), BY0 + BGL - 18)
        return a[0] + (g[0] - a[0]) * wyg, a[1] + (g[1] - a[1]) * wyg
    szuka = 1.0 if zag < t < wi else 0.0
    S = u.lalka("Lucas", "lucas12", 262, 412, y=STOPY, flip=1.0, rzad="lalki", lean=11 * sch + 5 * wyg, przod=blisko(przod), tyl=blisko(lambda s: s["punkt"](186, 356), "tyl"), rece=0.0200, kiwa=5 * math.sin((t - zag) * 7) * szuka + 9 * sch * (t < opu),
                mina=[(0, "neutral"), (pod, "radosc"), (wi, "zdziwienie"), (opu, "zmeczenie")], wejscie=False)
    d_ = S["przod"]["dlon"]
    nitka_na_palcu(st, t, d_[0] - 4, d_[1] + 6, S["p"] + 0.0212)
    kurz(st, t, op, 716, BY0 + 60, P_LALKI + 0.012, sila=0.6, ile=7, seed=4, trwa=0.5)
    swiatlo(st, w, t, barwa=(1.03, 1.02, 0.95), dim=1.10)
