"""Widownia (`widownia`): sto głów od tyłu przed kurtyną. Miejsce dwóch próśb o polubienie, komentarz i subskrypcję.

Reżyser 25.12.2026: „warto coś mówić w filmie i pokazać, że tyle ludzi nie subskrybuje”, dwa razy: po 1:30 i pod koniec.
Sto głów = sto procent czasu oglądania filmu o Nintendo; dwanaście czerwonych kartek to widzowie z subskrypcją (12 %).
Warianty: A — kurtyna zamknięta (`sub_liczba`, `sub_prosba`); B — scena z dwoma pudełkami na głosy (`sub_final`).
"""
from okladka import P_DESKI, P_KURT as P_TYL, deski
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, KL, P_LALKI, Image, ImageDraw, math, np

RZEDY_W = ((20, 486, 46), (19, 520, 52), (18, 558, 59), (16, 602, 67), (14, 652, 77), (13, 708, 88))   # ile głów, y środka głowy, średnica
SUBY = (3, 11, 17, 26, 34, 45, 51, 60, 66, 77, 84, 94)       # dwunastu z kartką
P_WID = P_LALKI + 0.012
CZER = (206, 44, 40)
WLOSY = ((54, 38, 30), (92, 60, 38), (30, 26, 30), (168, 122, 66), (120, 62, 40), (150, 142, 136), (70, 48, 38), (196, 158, 96))
UBR = ((74, 96, 132), (150, 82, 60), (88, 116, 84), (132, 98, 142), (176, 140, 78), (96, 86, 92), (60, 112, 118), (166, 104, 96))


@KL.klocek
def _glowa(v=0, seed=2701):
    """Widz od tyłu: włosy, uszy, kark, ramiona. Osiem odmian (kok, czapka, łysina, długie włosy)."""
    w, h = 150, 200
    g = dict(kind="gladki", edge=2, contrast=0.9, cien=0.5)
    wl, ub, sk = WLOSY[v % 8], UBR[(v * 3) % 8], (218, 170, 132) if v % 3 else (150, 104, 76)
    cz = [(KL.P([(6, 200), (12, 158), (38, 138), (75, 130), (112, 138), (138, 158), (144, 200)]), ub, g), (KL.R(58, 108, 92, 142), sk, g),
          (KL.E(27, 74, 9, 13), sk, g), (KL.E(123, 74, 9, 13), sk, g), (KL.E(75, 68, 47, 52), wl, g)]
    if v == 1:
        cz.append((KL.E(75, 16, 19, 16), wl, g))
    elif v == 3:
        cz += [(KL.P([(30, 60), (120, 60), (130, 150), (108, 162), (75, 156), (42, 162), (20, 150)]), wl, g)]
    elif v == 4:
        cz += [(KL.P([(26, 58), (30, 26), (75, 8), (120, 26), (124, 58), (75, 66)]), (178, 60, 54), g), (KL.E(75, 10, 9, 8), (236, 222, 192), g)]
    elif v == 5:
        cz += [(KL.E(75, 48, 30, 26), sk, g)]
    elif v == 6:
        cz += [(KL.P([(20, 60), (130, 60), (112, 22), (38, 22)]), (92, 74, 56), g), (KL.P([(4, 62), (146, 62), (140, 74), (10, 74)]), (92, 74, 56), g)]
    return KL.sklej(w, h, cz, seed + v)


@KL.klocek
def _kartka(kol=CZER, seed=2721):
    """Czerwona kartka z ptaszkiem w podniesionej dłoni."""
    g = dict(kind="gladki", edge=2, contrast=0.8)
    im = KL.sklej(110, 190, [(KL.R(46, 92, 66, 188), (92, 86, 92), g), (KL.E(56, 96, 17, 16), (218, 170, 132), g), (KL.P([(8, 10), (102, 4), (106, 82), (12, 90)]), kol, g)], seed)
    d = ImageDraw.Draw(im)
    d.line([(34, 46), (50, 64), (82, 26)], fill=(250, 240, 220, 255), width=11, joint="curve")
    return im


@KL.klocek
def _luzna(kol=CZER, seed=2723):
    im = KL.sklej(100, 90, [(KL.P([(4, 8), (94, 3), (97, 80), (7, 87)]), kol, dict(kind="gladki", edge=2, contrast=0.8))], seed)
    ImageDraw.Draw(im).line([(27, 44), (44, 62), (76, 24)], fill=(250, 240, 220, 255), width=11, joint="curve")
    return im


@KL.klocek
def _liczba(pusta=False, w=620, h=270, seed=2731):
    """Tablica z liczbą. Pod liczbą stoi dokładnie, czego dotyczy: czasu oglądania, nie osób."""
    im = KL.sklej(w, h, [(KL.P([(6, 10), (w * 0.5, 4), (w - 6, 9), (w - 4, h - 9), (w * 0.45, h - 4), (8, h - 7)]), (244, 234, 208), dict(kind="gladki", edge=3, contrast=0.9))], seed)
    lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lit)
    d.rounded_rectangle([18, 18, w - 18, h - 18], radius=8, outline=(150, 34, 38, 230), width=4)
    if pusta:
        pisz(d, (w / 2, h * 0.52), "No. ?", 130, (36, 28, 32))
    else:
        KL.napis(d, (w / 2, h * 0.42), "88%", 150, (176, 36, 38, 255), waga=900)
        pisz(d, (w / 2, h * 0.80), "OF WATCH TIME: NOT SUBSCRIBED", 32, (36, 28, 32))
    im.alpha_composite(tusz(lit, 0.18, seed))
    return im


@KL.klocek
def _sub(w=520, h=130, seed=2741):
    im = KL.sklej(w, h, [(KL.P([(8, 6), (w - 6, 3), (w - 3, h - 8), (5, h - 4)]), CZER, dict(kind="gladki", edge=3, contrast=0.9))], seed)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([13, 13, w - 13, h - 13], radius=9, outline=(250, 236, 212, 220), width=4)
    KL.napis(d, (w / 2, h / 2 + 2), "SUBSCRIBE", 74, (252, 242, 222, 255), waga=900)
    return im


@KL.klocek
def _serce(w=190, h=174, seed=2743):
    pts = []
    for i in range(60):
        a = 2 * math.pi * i / 60
        pts.append((w / 2 + 5.3 * 16 * math.sin(a) ** 3, h * 0.44 - 5.1 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
    im = KL.sklej(w, h, [(KL.P(pts), (222, 66, 74), dict(kind="gladki", edge=3, contrast=0.9))], seed)
    ImageDraw.Draw(im).arc([38, 28, 88, 78], 180, 280, fill=(255, 206, 200, 235), width=8)
    return im


@KL.klocek
def _dymek(w=230, h=180, seed=2745):
    im = KL.sklej(w, h, [(KL.P([(14, 18), (w - 12, 10), (w - 8, 118), (104, 124), (62, 168), (66, 126), (10, 122)]), (246, 240, 222), dict(kind="gladki", edge=3, contrast=0.9))], seed)
    d = ImageDraw.Draw(im)
    for i, x in enumerate((66, 114, 162)):
        d.ellipse([x - 13, 56, x + 13, 82], fill=(60, 70, 98, 255))
    return im


@KL.klocek
def _pudelko(txt, kol=(182, 138, 86), w=330, h=230, seed=2751):
    """Karton na głosy: szpara na górze, nazwa na przodzie."""
    g = dict(kind="gladki", edge=2, contrast=1.0)
    ciem = tuple(int(c * 0.72) for c in kol)
    im = KL.sklej(w, h, [(KL.P([(26, 4), (w - 26, 4), (w - 4, 52), (4, 52)]), tuple(int(c * 1.12) for c in kol), g), (KL.R(4, 52, w - 4, h - 4), kol, g), (KL.R(84, 22, w - 84, 34), (50, 34, 28), dict(kind="gladki", edge=1, cien=0)),
                         (KL.R(22, 92, w - 22, 172), (246, 238, 216), g), (KL.R(4, h - 26, w - 4, h - 4), ciem, g)], seed)
    d = ImageDraw.Draw(im)
    sz = 60
    while czcionka(sz).getlength(txt) > w - 66:
        sz -= 1
    pisz(d, (w / 2, 134), txt, sz, (44, 34, 36))
    return im


@KL.klocek
def _lampka(seed=2755):
    return KL.sklej(60, 40, [(KL.P([(4, 38), (10, 14), (30, 4), (50, 14), (56, 38)]), (60, 46, 44), dict(kind="gladki", edge=1)), (KL.E(30, 12, 13, 9), (255, 226, 150), dict(kind="gladki", edge=1, cien=0))], seed)


def _tablica(st, t, nazwa, img, x, y, p, w, t0, rot=0.0, sx=1.0, rozstaw=0.36, napis=None, buja=2.0, sy=1.0, skad=-170):
    """Tablica na dwóch sznurkach: spada od t0, odbija się i kołysze. Zwraca (y, chwila uderzenia)."""
    if t < t0:
        return skad, t0
    yy, tu = spada(t, t0, skad, y, g=5200, odbicie=0.10)
    kol = rot + buja * math.sin((t - tu) * 7) * math.exp(-1.9 * max(0, t - tu)) * (t > tu) + 0.5 * math.sin(t * 1.7 + x)
    hh = img.size[1] * w / img.size[0]
    for s_ in (-1, 1):
        a = x + s_ * rozstaw * w
        st.line([(a, -260), (a, yy - hh * 0.42 + s_ * math.sin(math.radians(kol)) * rozstaw * w)], p - 0.001, width=3, color=(222, 206, 170), alpha=0.9)
    klad(st, nazwa, img, x, yy, p, w=w, anchor=(0.5, 0.5), rot=kol, sx=sx, sy=sy, cien=(9, 12, 12, 0.45), napis=napis if t > tu + 0.05 else None)
    return yy, tu


def _sala(st, t):
    with uk(st, t).obiekt("kurtyna", "dekoracja", rzad="sciana", p=P_TYL):
        st.put(KL.spr("kurtyna", kurtyna(kol=(126, 30, 36), seed=2761), rim=0, crop=False, pad=0), CX, 200, P_TYL, w=2300, anchor=(0.5, 0.5), shadow=None)
    with uk(st, t).obiekt("deski", "dekoracja", rzad="podloga", p=P_DESKI):
        st.put(KL.spr("deski", deski(), rim=0, crop=False, pad=0), CX, 404, P_DESKI, w=2400, anchor=(0.5, 0.0), sy=0.8, shadow=None)
    for i in range(9):
        x = 120 + 130 * i
        klad(st, f"lampka {i}", _lampka(), x, 470, P_LALKI - 0.004, w=48, rodzaj="dekoracja", cien=None)
        swieci(st, x, 440, 230, P_LALKI - 0.003, alpha=0.26, barwa=(1.0, 0.86, 0.54))
    swieci(st, CX, 230, 1500, P_LALKI - 0.02, alpha=0.24, barwa=(1.0, 0.88, 0.62))


def _glowy(st, t, karta, t0=None, zwrot=None, skok=None):
    """Sto głów w sześciu rzędach. karta(nr, rząd) → 0..1 podniesiona kartka; t0 — chwila, od której głowy wyskakują; zwrot — chwila, gdy sąsiedzi patrzą po sobie."""
    r = np.random.default_rng(2770)
    nr = 0
    for i, (n, y, d) in enumerate(RZEDY_W):
        p = P_WID + 0.004 * i
        for j in range(n):
            f1, f2, f3, f4 = r.uniform(0, 6.28), r.uniform(0, 1), r.uniform(-1, 1), r.uniform(0, 1)
            x = 640 + (j - (n - 1) / 2) * 1150 / n + 5 * f3
            wsk = 1.0
            if t0 is not None:
                a = t0 + 0.16 * f2
                wsk = A.ruch(A.okno(t, a, a + 0.24), 0.0, 0.14)
            yy = y + 5 * f3 + (1 - wsk) * d * 2.2 - 3 * abs(math.sin(t * (1.1 + 0.5 * f4) + f1))
            if skok is not None:
                yy -= d * 0.20 * A.puls(t, skok + 0.05 * i, 0.08, 0.03, 0.14)
            k = karta(nr, i)
            rot, sx = 3.5 * math.sin(t * 1.3 + f1), 1.0
            if zwrot is not None and k <= 0:
                q = A.gladko(A.okno(t, zwrot + 0.35 * f2, zwrot + 0.2 + 0.35 * f2))
                rot += (13 if f3 > 0 else -13) * q * (0.7 + 0.3 * math.sin((t - zwrot) * 5 + f1))
            sk = d / 100
            if k > 0:
                klad(st, f"kartka widza {nr + 1}", _kartka(), x + 0.44 * d, yy + 0.10 * d + (1 - k) * d * 1.2, p - 0.0004, h=1.62 * d, anchor=(0.5, 1.0), rot=7 * f3 + 6 * math.sin(t * 5 + f1) * k, cien=(2, 3, 4, 0.4), rim=1)
            klad(st, f"widz {nr + 1}", _glowa((nr * 5 + i * 3) % 8), x, yy, p, w=150 * sk, anchor=(0.5, 68 / 200), rot=rot, sx=sx, cien=(3, 5, 7, 0.4), rim=1)
            nr += 1


def cz_sub_liczba():
    n, l = sl("sub_liczba", "eighty"), sl("sub_liczba", "people")
    return dict(spada=0.0, obrot=n - 0.06, kartki=[l + 0.06 + 0.055 * i for i in range(len(SUBY))], zwrot=l + 1.0)


def s_sub_liczba(st, w, t, T):
    cz = cz_sub_liczba()
    ob, ka = cz["obrot"], cz["kartki"]
    kadr(st, t, T, "PO", na=(640, 380), ruch_="stoi", pf=P_LALKI, seed=31, drift=0.4, mnoznik=1.0 + 0.055 * A.okno(t, 0.0, T), wstrzas=[(0.30, 7), (ob + 0.13, 9)])
    _sala(st, t)
    q = A.okno(t, ob, ob + 0.26)
    sx = max(0.05, abs(math.cos(math.pi * q)))
    img = _liczba(pusta=q < 0.5)
    puls = 1 + 0.10 * A.puls(t, ob + 0.24, 0.05, 0.04, 0.2)
    _, tu = _tablica(st, t, "tablica z liczbą", img, 640, 204, P_LALKI - 0.008, 540 * puls, cz["spada"], sx=sx, napis=None if q < 1 else "88%")
    kreski(st, t, ob + 0.2, 640, 204, P_LALKI - 0.006, r=330, ile=18, trwa=0.26)
    gdzie = {s_: k for s_, k in zip(SUBY, ka)}

    def karta(nr, rz):
        return A.ruch(A.okno(t, gdzie[nr], gdzie[nr] + 0.24), 0.0, 0.16) if nr in gdzie and t > gdzie[nr] else 0.0
    _glowy(st, t, karta, t0=0.0, zwrot=cz["zwrot"])
    swiatlo(st, w, t, barwa=(1.03, 0.98, 0.93), dim=1.06, reflektor=(640, 230, P_LALKI, 900, 0.5))


def cz_sub_prosba():
    li, co, su, te = sl("sub_prosba", "like"), sl("sub_prosba", "comment"), sl("sub_prosba", "subscribe"), sl("sub_prosba", "theater")
    return dict(serce=0.0, dymek=0.12, bije=li + 0.02, gada=co + 0.02, sub=su - 0.24, tak=su + 0.62, kartki=te + 0.02)


def _odcisk_tak():
    return odcisk("YES", w=230, kol=(44, 128, 66), seed=2781, tlo=True)


def s_sub_prosba(st, w, t, T):
    cz = cz_sub_prosba()
    li, co, su, ta, ka = cz["bije"], cz["gada"], cz["sub"], cz["tak"], cz["kartki"]
    q = A.gladko(A.okno(t, su - 0.1, su + 0.5))
    odj = A.gladko(A.okno(t, ka - 0.25, ka + 0.35))
    kadr(st, t, T, "PO", na=(640, 380 - 74 * q * (1 - odj)), ruch_="stoi", pf=P_LALKI, seed=32, drift=0.4, mnoznik=1.06 + 0.02 * A.okno(t, 0, su) + 0.20 * q * (1 - odj), wstrzas=[(0.3, 5), (su + 0.28, 8), (ta, 14)])
    _sala(st, t)
    ps, pd = A.puls(t, li, 0.07, 0.05, 0.22) + 0.6 * A.puls(t, li + 0.34, 0.06, 0.04, 0.2), A.puls(t, co, 0.07, 0.05, 0.22)
    _tablica(st, t, "serce", _serce(), 330, 176, P_LALKI - 0.008, 168 * (1 + 0.32 * ps), cz["serce"], rozstaw=0.20, buja=5)
    _tablica(st, t, "dymek", _dymek(), 950, 176, P_LALKI - 0.008, 200 * (1 + 0.26 * pd), cz["dymek"], rot=-3 + 6 * pd, rozstaw=0.24, buja=5)
    kreski(st, t, li + 0.04, 330, 176, P_LALKI - 0.006, r=120, ile=12, trwa=0.24)
    kreski(st, t, co + 0.04, 950, 172, P_LALKI - 0.006, r=130, ile=12, trwa=0.24)
    ug = A.puls(t, ta, 0.03, 0.04, 0.2)
    yy, tu = _tablica(st, t, "tabliczka SUBSCRIBE", _sub(), 640, 206 + 10 * ug, P_LALKI - 0.006, 470, su, rozstaw=0.40, napis="SUBSCRIBE", buja=3 + 3 * ug)
    if t >= ta:
        klad(st, "odcisk YES", _odcisk_tak(), 800, yy + 62, P_LALKI - 0.005, w=168, anchor=(0.5, 0.5), rot=-9, cien=(4, 5, 5, 0.35), napis="YES" if t > ta + 0.4 else None)
    stempluje(st, t, ta, "pieczątka", 800, yy + 80, P_LALKI - 0.002, w=170, rot=-4, skad=560)
    kreski(st, t, ta + 0.01, 800, yy + 62, P_LALKI - 0.001, r=130, ile=14, trwa=0.24)
    gdzie = set(SUBY)

    def karta(nr, rz):
        if nr in gdzie:
            return 1.0
        a = ka + 0.13 * rz + 0.016 * ((nr * 7) % 12)
        return A.ruch(A.okno(t, a, a + 0.24), 0.0, 0.16) if t > a else 0.0
    _glowy(st, t, karta, skok=ka)
    swiatlo(st, w, t, barwa=(1.03, 0.98, 0.93), dim=1.06, reflektor=(640, 230, P_LALKI, 900, 0.5))


PUD = ((372, "PLAN"), (908, "IMPROVISATION"))
PUD_Y = 452


def cz_sub_final():
    li, su, pl, im = sl("sub_final", "like"), sl("sub_final", "subscribe"), sl("sub_final", "plan"), sl("sub_final", "improvisation")
    a = [pl + 0.02 + 0.09 * i for i in range(8)]
    b = [im - 0.10 + 0.05 * i for i in range(9)]
    return dict(wjazd=(0.0, 0.46), serce=li - 0.22, sub=su - 0.24, plan=a, impro=b)


def s_sub_final(st, w, t, T):
    cz = cz_sub_final()
    a, b, su, li = cz["plan"], cz["impro"], cz["sub"], cz["serce"]
    LOT = 0.42
    kadr(st, t, T, "PO", na=(640, 380 - 14 * A.gladko(A.okno(t, a[0] - 0.2, a[0] + 0.4))), ruch_="stoi", pf=P_LALKI, seed=33, drift=0.4, mnoznik=1.03 + 0.07 * A.okno(t, 0.0, T), wstrzas=[(0.46, 8), (su + 0.28, 8)])
    _sala(st, t)
    q = A.okno(t, *cz["wjazd"])
    q = 1 - (1 - q) ** 3
    # kartki, które już wpadły, wystają ze szpary
    for k_, ((x, txt), chw) in enumerate(zip(PUD, (a, b))):
        x0 = x + (-1 if k_ == 0 else 1) * 620 * (1 - q)
        ile = sum(t > c + LOT for c in chw)
        ud = max((A.puls(t, c + LOT, 0.03, 0.02, 0.10) for c in chw), default=0.0)
        for i in range(max(0, ile - 3)):
            klad(st, f"głos {txt} {i}", _luzna(), x0 - 58 + 30 * i, PUD_Y - 142 - 5 * (i % 2), P_LALKI - 0.012, w=52, anchor=(0.5, 0.5), rot=(-14, 9, -6, 12, -10, 5)[i % 6], cien=(2, 3, 3, 0.35))
        klad(st, f"pudełko {txt}", _pudelko(txt, kol=((150, 128, 104), (196, 142, 82))[k_]), x0, PUD_Y, P_LALKI - 0.011, w=236 * (1 + 0.02 * ud), rodzaj="mebel", rzad="podloga", rot=3.0 * math.sin(max(0, t - 0.46) * 16) * math.exp(-6 * max(0, t - 0.46)) * (t > 0.46), sy=1 - 0.07 * ud,
             cien=(12, 12, 14, 0.5), napis=txt if q >= 1 else None, obszar=(0.06, 0.38, 0.94, 0.76))
    ps = A.puls(t, li + 0.24, 0.07, 0.05, 0.24)
    _tablica(st, t, "serce", _serce(), 640, 330, P_LALKI - 0.009, 104 * (1 + 0.35 * ps), li, rozstaw=0.20, buja=5)
    _tablica(st, t, "tabliczka SUBSCRIBE", _sub(), 640, 168, P_LALKI - 0.006, 430, su, rozstaw=0.40, napis="SUBSCRIBE", buja=3)
    kreski(st, t, su + 0.3, 640, 168, P_LALKI - 0.004, r=260, ile=16, trwa=0.24)
    # głosy lecą łukiem z widowni do szpary
    r = np.random.default_rng(2790)
    for k_, ((x, txt), chw) in enumerate(zip(PUD, (a, b))):
        for i, c in enumerate(chw):
            xs, ys = r.uniform(180, 1100), r.uniform(560, 660)
            if c <= t < c + LOT:
                z = (t - c) / LOT
                X = xs + (x - xs) * z
                Y = ys + (PUD_Y - 160 - ys) * z - 210 * math.sin(math.pi * z)
                klad(st, f"lecący głos {txt} {i}", _luzna(), X, Y, P_WID + 0.03, w=78 - 26 * z, anchor=(0.5, 0.5), rot=520 * z * (1 if i % 2 else -1), sy=max(0.2, abs(math.cos(z * 7 + i))), cien=(4, 6, 6, 0.35))
    _glowy(st, t, lambda nr, rz: 1.0 if (nr * 7) % 4 == 0 and t < a[0] + 0.02 * (nr % 30) else 0.0, skok=a[0])
    swiatlo(st, w, t, barwa=(1.03, 0.98, 0.93), dim=1.06, reflektor=(640, 250, P_LALKI, 900, 0.5))
