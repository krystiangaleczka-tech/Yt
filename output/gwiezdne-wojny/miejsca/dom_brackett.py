"""Dom pisarki (`dom_brackett`): biurko na wprost z turkusową maszyną (`brackett_wejscie`), kartka w wałku (`brackett_duch`), ten sam kadr bez niej (`brackett_smierc`)."""
from wspolne import *  # noqa: F401,F403
from bank import walizka_b
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

TERAK, POPOL, TURK_M, BRAZ = (185, 96, 60), (243, 220, 169), (62, 140, 138), (107, 67, 44)
BLAT = 528
BX, MX = 502, 748  # Brackett i maszyna
OKB = (470, 128, 700, 372)


@KL.klocek
def _sciana_d(w=2300, h=1000, seed=1901, blado=False):
    """Terakotowa ściana: obrazy westernów bez napisów, regał z książkami, wycięte okno."""
    k = TERAK if not blado else (132, 104, 92)
    q = (lambda c: c) if not blado else (lambda c: KL.mix(c, (128, 122, 116), 0.62))
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), k, TLO), (KL.R(0, 792, w, h), KL.sh(k, 0.72), dict(TLO, edge=1)), (KL.R(0, 780, w, 798), q(BRAZ), GL2)], seed)
    par = []
    # dwa obrazy: jeździec na tle skał i kaktus o zachodzie
    for x, tl, z_ in ((640, (238, 176, 96), 0), (820, (120, 160, 170), 1)):
        par += [(KL.R(x, 430, x + 136, 606), q(BRAZ), GL2), (KL.R(x + 11, 441, x + 125, 595), q(tl), GL)]
        if z_ == 0:
            par += [(KL.P([(x + 11, 560), (x + 34, 512), (x + 60, 512), (x + 70, 548), (x + 96, 530), (x + 125, 552), (x + 125, 595), (x + 11, 595)]), q((170, 82, 52)), GL), (KL.E(x + 92, 480, 17, 17), q((250, 232, 186)), GL)]
        else:
            par += [(KL.R(x + 11, 566, x + 125, 595), q((206, 160, 104)), GL), (KL.L([(x + 66, 572), (x + 66, 486)], 15), q((70, 112, 74)), GL), (KL.L([(x + 66, 540), (x + 42, 536), (x + 42, 506)], 10), q((70, 112, 74)), GL), (KL.L([(x + 66, 524), (x + 90, 520), (x + 90, 494)], 10), q((70, 112, 74)), GL)]
    # regał z książkami po prawej
    par.append((KL.R(1400, 400, 1840, 800), KL.sh(q(BRAZ), 0.86), GL2))
    r = np.random.default_rng(seed)
    for y in (516, 636, 756):
        x = 1412
        while x < 1800:
            b, hh = int(r.uniform(15, 32)), int(r.uniform(66, 96))
            par.append((KL.R(x, y - hh, x + b, y), q([(206, 164, 92), (92, 124, 118), (156, 66, 54), (226, 210, 178), (112, 90, 118)][int(r.integers(0, 5))]), GL))
            x += b + 2
        par.append((KL.R(1400, y, 1840, y + 12), KL.sh(q(BRAZ), 1.25), GL2))
    x0, y0, x1, y1 = OKB
    par.append((KL.R(x0 + 510 - 18, y0 + 300 - 18, x1 + 510 + 18, y1 + 300 + 20), q((236, 222, 194)), GL2))
    KL._przyklej(im, KL.sklej(w, h, par, seed + 1), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, y1 + 300)])


@KL.klocek
def _za_oknem_d(w=300, h=300, seed=1903, blado=False):
    """Wzgórza za oknem: złote popołudnie albo blady ranek."""
    if blado:
        return KL.sklej(w, h, [(KL.R(0, 0, w, h), (214, 214, 206), TLO), (KL.P([(0, 200), (90, 164), (190, 190), (w, 158), (w, h), (0, h)]), (168, 170, 160), GL)], seed)
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (250, 214, 138), TLO), (KL.E(214, 88, 30, 30), (255, 242, 200), GL), (KL.P([(0, 196), (90, 160), (190, 190), (w, 154), (w, h), (0, h)]), (216, 146, 78), GL), (KL.P([(0, 244), (120, 218), (w, 236), (w, h), (0, h)]), (150, 118, 66), GL)], seed)


@KL.klocek
def _biurko_d(w=860, h=220, seed=1905, blado=False):
    k = BRAZ if not blado else (98, 82, 74)
    return KL.sklej(w, h, [(KL.R(26, 26, w - 26, 76), KL.sh(k, 0.8), GL2), (KL.R(40, 70, 236, h - 3), KL.sh(k, 0.9), GL2), (KL.R(w - 236, 70, w - 40, h - 3), KL.sh(k, 0.9), GL2)] + [(KL.R(x, y, x + 164, y + 38), KL.sh(k, 1.12), GL2) for x in (56, w - 220) for y in (82, 128)]
                    + [(KL.E(x, y, 6, 6), (206, 164, 92), GL) for x in (138, w - 138) for y in (101, 147)] + [(KL.R(3, 3, w - 3, 32), KL.sh(k, 1.24), dict(edge=2))], seed)


@KL.klocek
def _krzeslo_d(w=170, h=330, seed=1907, blado=False):
    """Krzesło pisarki od przodu: drewniane oparcie ze szczebelkami."""
    k = (150, 100, 62) if not blado else (134, 114, 98)
    return KL.sklej(w, h, [(KL.R(10, 26, 26, h), k, GL2), (KL.R(w - 26, 26, w - 10, h), k, GL2)] + [(KL.R(x, 60, x + 11, h - 90), KL.sh(k, 0.9), GL) for x in (46, 79, 112)] + [(KL.P([(6, 34), (24, 10), (w - 24, 10), (w - 6, 34), (w - 8, 66), (8, 66)]), KL.sh(k, 1.08), dict(edge=2)), (KL.R(12, h - 98, w - 12, h - 78), KL.sh(k, 0.95), GL2)], seed)


@KL.klocek
def maszyna_t(w=220, h=132, seed=1909, wcisk=0):
    """Turkusowa maszyna do pisania od frontu: korpus, klawisze w trzech rzędach."""
    k = TURK_M
    par = [(KL.P([(26, 30), (w - 26, 30), (w - 14, 74), (w - 3, h - 4), (3, h - 4), (14, 74)]), k, dict(edge=3, shade=0.18)), (KL.P([(54, 36), (w - 54, 36), (w - 66, 58), (66, 58)]), KL.sh(k, 0.42), GL2)]
    for j in range(3):
        for i in range(9):
            x, y = 30 + 19.6 * i + 4 * (j % 2), 80 + 15 * j + (4 if wcisk and (i * 3 + j * 5) % 11 == wcisk % 11 else 0)
            par.append((KL.E(x, y, 7.2, 6), POPOL, GL))
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _wozek(w=236, h=34, seed=1911):
    """Wózek z wałkiem i dźwignią."""
    return KL.sklej(w, h, [(KL.R(16, 9, w - 16, 27), (54, 52, 58), GL2), (KL.R(3, 6, 20, 30), (196, 200, 202), GL2), (KL.R(w - 20, 6, w - 3, 30), (196, 200, 202), GL2), (KL.L([(8, 10), (3, 2)], 5), (196, 200, 202), GL)], seed)


@KL.klocek
def _kartka_n(txt="", w=228, h=150, seed=1913):
    """Kartka w wałku; imię i nazwisko wpisywane litera po literze."""
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 1), (250, 245, 230), dict(kind="gladki", edge=2, contrast=0.4))], seed)
    d = ImageDraw.Draw(im)
    a, b = txt[:5], txt[6:]
    x = w / 2 - 5 * 24 / 2
    for i, c in enumerate(a):
        d.text((x + 24 * i + 12, 50), c, font=czcionka(38), fill=INKAUST + (255,), anchor="mm")
    x = w / 2 - 8 * 24 / 2
    for i, c in enumerate(b):
        d.text((x + 24 * i + 12, 98), c, font=czcionka(38), fill=INKAUST + (255,), anchor="mm")
    return im


@KL.klocek
def _sterta(w=150, h=120, n=9, seed=1915):
    r = np.random.default_rng(seed)
    return KL.sklej(w, h, [(KL.P([(6 + dx, y), (w - 6 + dx, y - 1), (w - 6 + dx, y + 11), (6 + dx, y + 12)]), KL.sh((246, 240, 224), 0.86 + 0.02 * (i % 6)), GL) for i, (y, dx) in enumerate((h - 14 - i * 11, r.uniform(-5, 5)) for i in range(n))], seed)


@KL.klocek
def kon(faza=0, w=170, seed=1917):
    """Papierowy koń w galopie, wycięty z brązowego kartonu (dwie fazy nóg)."""
    h = int(w * 0.72)
    k, c = (150, 90, 52), (76, 46, 34)
    n = [[(0.27, 0.56, 0.10, 0.80, 0.03, 0.70), (0.33, 0.58, 0.24, 0.84, 0.13, 0.95), (0.62, 0.56, 0.78, 0.74, 0.90, 0.66), (0.66, 0.54, 0.88, 0.62, 0.97, 0.52)],
         [(0.27, 0.56, 0.36, 0.78, 0.46, 0.90), (0.33, 0.58, 0.42, 0.80, 0.54, 0.84), (0.62, 0.56, 0.58, 0.80, 0.50, 0.94), (0.66, 0.54, 0.68, 0.78, 0.60, 0.90)]][faza]
    s = lambda *q: [(w * q[i], h * q[i + 1]) for i in range(0, len(q), 2)]  # noqa: E731
    par = [(KL.L(s(*q), w * 0.055), KL.sh(k, 0.82 if i % 2 else 0.95), GL2) for i, q in enumerate(n)]
    par += [(KL.P(s(0.24, 0.40, 0.10, 0.34, 0.01, 0.52, 0.10, 0.48, 0.20, 0.52)), c, GL), (KL.M(KL.E(w * 0.32, h * 0.48, w * 0.13, h * 0.16), KL.E(w * 0.60, h * 0.48, w * 0.12, h * 0.15), KL.R(w * 0.3, h * 0.34, w * 0.62, h * 0.60)), k, dict(edge=2)),
            (KL.P(s(0.56, 0.40, 0.72, 0.10, 0.80, 0.06, 0.96, 0.20, 0.94, 0.28, 0.80, 0.24, 0.72, 0.52)), k, dict(edge=2)), (KL.P(s(0.52, 0.36, 0.68, 0.06, 0.76, 0.02, 0.72, 0.16, 0.60, 0.42)), c, GL), (KL.P(s(0.73, 0.08, 0.755, 0.0, 0.79, 0.07)), k, GL),
            (KL.P(s(0.36, 0.32, 0.52, 0.32, 0.50, 0.46, 0.38, 0.46)), (196, 60, 52), GL)]
    im = KL.sklej(w, h, par, seed)
    ImageDraw.Draw(im).ellipse([w * 0.80, h * 0.13, w * 0.825, h * 0.17], fill=(30, 20, 18, 255))
    return im


@KL.klocek
def _kubek(w=56, h=60, seed=1919, blado=False):
    k = (206, 128, 84) if not blado else (150, 132, 118)
    return KL.sklej(w, h, [(KL.L([(40, 18), (53, 24), (52, 40), (40, 46)], 6), KL.sh(k, 0.85), GL), (KL.R(4, 6, 43, h - 3), k, GL2), (KL.E(23, 8, 18, 5), (70, 44, 34), GL)], seed)


@KL.klocek
def _okulary_b(w=76, h=30):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x in (4, 42):
        d.ellipse([x, 5, x + 28, 26], outline=(90, 60, 48, 255), width=4, fill=(226, 232, 230, 90))
    d.line([(32, 14), (42, 14)], fill=(90, 60, 48, 255), width=4)
    d.line([(70, 13), (75, 3)], fill=(90, 60, 48, 255), width=4)
    return im


@KL.klocek
def _pokrowiec(w=262, h=150, seed=1921):
    """Płócienny pokrowiec na maszynę: miękki, z lamówką i dwiema fałdami; brzeg kończy się nad klawiszami."""
    k = (196, 186, 168)
    im = KL.sklej(w, h, [(KL.P([(44, 26), (58, 10), (84, 4), (w - 84, 4), (w - 58, 10), (w - 44, 26), (w - 26, 84), (w - 8, h - 26), (w - 12, h - 6), (w * 0.7, h - 12), (w / 2, h - 5), (w * 0.3, h - 12), (12, h - 6), (8, h - 26), (26, 84)]), k, dict(kind="gladki", edge=2, contrast=0.5, shade=0.22))], seed)

    def rys(d):
        for x0, x1 in ((74, 44), (w - 74, w - 44)):
            d.line([(x0, 14), ((x0 + x1) / 2 - 4, 70), (x1, h - 16)], fill=KL.sh(k, 0.80) + (210,), width=4, joint="curve")
        d.line([(14, h - 24), (w * 0.3, h - 28), (w / 2, h - 22), (w * 0.7, h - 28), (w - 14, h - 24)], fill=(150, 100, 74, 235), width=4, joint="curve")
        for x in range(26, w - 20, 11):
            d.line([(x, h - 17), (x + 5, h - 17)], fill=KL.sh(k, 0.74) + (220,), width=2)
    return KL.warstwa(im, rys)


def scena(st, t, blado=False):
    u = uk(st, t)
    x0, y0, x1, y1 = OKB
    with u.obiekt("widok za oknem", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr(f"za oknem {blado}", _za_oknem_d(blado=blado), rim=0, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, 0.47, w=290, anchor=(0.5, 0.5), shadow=None)
    tlo(st, _sciana_d(blado=blado))
    st.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], P_SC + 0.002, width=8, color=(236, 222, 194) if not blado else (190, 184, 172), alpha=1.0)
    st.line([(x0, 236), (x1, 236)], P_SC + 0.002, width=8, color=(236, 222, 194) if not blado else (190, 184, 172), alpha=1.0)
    podloga(st, KL.podloga(2300, 200, "kafle", (170, 92, 62) if not blado else (122, 98, 88)), y=POD_Y)
    klad(st, "krzesło pisarki", _krzeslo_d(blado=blado), BX - 26, 706, P_LALKI - 0.022, h=340, rodzaj="mebel", rzad="za_meblem", blur=0)
    klad(st, "biurko", _biurko_d(blado=blado), 640, 712, P_BLAT, w=880, rodzaj="mebel", rzad="lalki", cien=(10, 12, 16, 0.4))
    klad(st, "sterta kartek", _sterta(), 296, BLAT + 2, P_BLAT + 0.0040, w=144)
    klad(st, "walizka", walizka_b(), 800, 684, P_BLAT - 0.0040, w=112, cien=(5, 6, 7, 0.4))


def cz_brackett_wejscie():
    le, we, sp = sl("brackett_wejscie", "leigh"), sl("brackett_wejscie", "westerns"), sl("brackett_wejscie", "space")
    return dict(litery=[le - 0.15 + 0.095 * i for i in range(14)], kon=we - 0.03, rakieta=sp - 0.12, przesuwa=sp + 0.32, mija=sp + 0.62)


def s_brackett_wejscie(st, w, t, T):
    """Leigh Brackett pisze bez przerwy: spod sterty wyskakuje papierowy koń, z prawej startuje rakieta, a ona jedną ręką odsuwa konia o krok."""
    cz = cz_brackett_wejscie()
    li, ko, ra, pz = cz["litery"], cz["kon"], cz["rakieta"], cz["przesuwa"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 668), (ko, 628)), 404), ruch_="stoi", pf=P_LALKI, seed=41, drift=0.4, mnoznik=1.26 + 0.16 * A.gladko(A.okno(t, 0, ko)) - 0.10 * A.gladko(A.okno(t, ko - 0.1, ko + 0.4)), wejscie=(30, 0, 0.35))
    u = uk(st, t)
    scena(st, t)
    rytm = t * 8.0
    st_ = abs(math.sin(math.pi * rytm))
    n = sum(t >= q for q in li)
    txt = "LEIGH BRACKETT"[:n]
    pod = 4 * (1 - st_) if t < T else 0
    # maszyna: wózek jedzie w lewo litera po literze i wraca z dzwonkiem
    okres = 1.25
    f = (t % okres) / okres
    woz = 26 - 60 * min(1, f / 0.86) + 60 * A.gladko(max(0, (f - 0.86) / 0.14))
    my = BLAT + 3 - pod
    KW = 210
    klad(st, "kartka w wałku", _kartka_n(txt), MX + woz * 0.4, my - 100 + 4, P_BLAT + 0.0042, w=KW, h=None, cien=(4, 5, 6, 0.35))
    if n >= 14:
        u.napis("kartka w wałku", (0.06, 0.16, 0.94, 0.82), "LEIGH BRACKETT", oprocz=("maszyna", "wózek"))
    klad(st, "wózek", _wozek(), MX + woz * 0.4, my - 84, P_BLAT + 0.0044, w=212)
    klad(st, "maszyna", maszyna_t(wcisk=1 + int(rytm) % 10), MX, my, P_BLAT + 0.0046, w=196, rot=0.8 * math.sin(rytm * math.pi))
    klad(st, "kubek", _kubek(), 990, BLAT + 4, P_BLAT + 0.0040, w=48)
    # koń: wyskakuje zza sterty, galopuje po blacie, dostaje kuksańca i cofa się o krok
    od = A.ruch(A.okno(t, pz, pz + 0.16), 0.0, 0.1)
    if t > ko - 0.05:
        q = A.okno(t, ko, ko + 0.5)
        kx = 290 + 112 * A.gladko(q) + 22 * A.okno(t, ko + 0.5, pz) - 56 * od
        sk = 82 * math.sin(math.pi * min(1, q * 1.05)) if q < 1 else 0
        gal = abs(math.sin(t * 15)) * 7
        KY = BLAT + 6 - 60 * (1 - A.gladko(min(1, q * 2))) * 0 - sk - gal
        klad(st, "koń", kon(int(t * 9) % 2), kx, KY, P_BLAT + 0.0060 if q > 0.25 else P_BLAT + 0.0030, w=136, rot=-14 * math.cos(math.pi * q) * (q < 1) + 5 * math.sin(t * 15) + 8 * A.puls(t, pz, 0.08, 0.05, 0.2), cien=(4, 7, 7, 0.4))
        kurz(st, t, ko + 0.48, kx - 40, BLAT + 2, P_BLAT + 0.0064, sila=0.5, ile=5, seed=12)
    # rakieta: startuje z prawej zza kubka i mija konia o włos
    if ra <= t < ra + 1.35:
        q = A.okno(t, ra, ra + 1.05) ** 1.15
        a_, b_, c_ = (1010, 500), (968, 96), (150, 190)
        rx, ry = ((1 - q) ** 2 * a_[k] + 2 * q * (1 - q) * b_[k] + q * q * c_[k] for k in (0, 1))
        dx, dy = (2 * (1 - q) * (b_[k] - a_[k]) + 2 * q * (c_[k] - b_[k]) for k in (0, 1))
        kat = math.degrees(math.atan2(dy, dx))
        klad(st, "rakieta", rakieta(), rx, ry, P_BLAT + 0.0070, w=156, anchor=(0.5, 0.5), rot=kat, cien=(5, 8, 8, 0.4))
        ca, sa = math.cos(math.radians(kat)), math.sin(math.radians(kat))
        for i in range(6):
            l_ = 88 + 16 * i + 6 * math.sin(t * 40 + i)
            st.put(KL.spr(f"iskra {i % 3}", _iskra(i % 3)), rx - ca * l_, ry - sa * l_ + 4 * math.sin(t * 31 + i), P_BLAT + 0.0069, w=26 - 3 * i, anchor=(0.5, 0.5), rot=t * 400 + 60 * i, shadow=None, blur=0)
    # Brackett: prawa ręka pisze cały czas, lewą na moment odsuwa konia
    odr = A.gladko(A.okno(t, pz - 0.24, pz)) * (1 - A.gladko(A.okno(t, pz + 0.2, pz + 0.48)))

    def tyl(s):
        a = (MX - 88, BLAT - 30 - 14 * abs(math.sin(math.pi * rytm + 1.4)))
        b = (BX - 46 - 42 * od, BLAT - 46)
        return a[0] + (b[0] - a[0]) * odr, a[1] + (b[1] - a[1]) * odr
    B = u.lalka("Leigh Brackett", "brackett", BX, 392, y=y_siedzi("brackett", 392, 566), flip=1.0, siedzi=True, rzad="za_meblem", rece=0.0235, lean=6 + 1.5 * st_, przod=blisko((MX - 58, BLAT - 34 - 14 * st_)), tyl=blisko(tyl, "tyl"), mina=[(0, "neutral"), (li[0], "radosc"), (li[-1] + 0.4, "neutral"), (pz - 0.1, "radosc")], wejscie=False, kiwa=7 + 2.5 * st_ - 4 * odr)
    kreski(st, t, pz + 0.02, BX - 76, BLAT - 46, P_LALKI + 0.008, r=46, ile=7, trwa=0.16)
    swieci(st, 585, 260, 700, P_SC + 0.03, alpha=0.26, barwa=(1.0, 0.86, 0.56))
    rampa(st)
    swiatlo(st, w, t, barwa=(1.07, 1.0, 0.89), dim=1.08)


@KL.klocek
def _iskra(i=0, w=30, seed=1923):
    k = [(255, 214, 120), (250, 160, 70), (236, 96, 60)][i]
    c = w / 2
    return KL.sklej(w, w, [(KL.P([(c + (c - 2 if j % 2 == 0 else c * 0.42) * math.cos(j * math.pi / 5), c + (c - 2 if j % 2 == 0 else c * 0.42) * math.sin(j * math.pi / 5)) for j in range(10)]), k, dict(kind="gladki", edge=1))], seed + i)


# ------------------------------------------------------------------------------------------------ kartka w wałku z bliska (brackett_duch)
@KL.klocek
def _tlo_m(w=2300, h=1000, seed=1931):
    """Wnętrze maszyny z bliska: turkusowa blacha, kosz z dźwigniami czcionek."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (196, 118, 76), TLO), (KL.E(w / 2, 420, 900, 420), (226, 168, 108), dict(TLO, edge=2))], seed)
    return im


@KL.klocek
def _przod_m(w=1500, h=300, seed=1933):
    """Dół kadru: listwa papieru, wałek, turkusowa obudowa z koszem czcionek."""
    k = TURK_M
    c = w / 2
    par = [(KL.R(60, 60, w - 60, 170), (34, 40, 42), GL), (KL.R(90, 20, w - 90, 92), (52, 50, 56), dict(edge=2, shade=0.4)), (KL.R(20, 10, 100, 102), (196, 200, 202), dict(edge=2, shade=0.25)), (KL.R(w - 100, 10, w - 20, 102), (196, 200, 202), dict(edge=2, shade=0.25)), (KL.R(150, 30, w - 150, 42), (206, 210, 212), GL2),
           (KL.P([(0, 130), (c - 330, 104), (c + 330, 104), (w, 130), (w, h), (0, h)]), k, dict(edge=3, shade=0.15)), (KL.P([(c - 250, 116), (c + 250, 116), (c + 170, h), (c - 170, h)]), KL.sh(k, 0.36), GL2)]
    par += [(KL.L([(c + 220 * math.sin(a), 128 + 30 * (1 - math.cos(a))), (c + 120 * math.sin(a), h)], 5), (160, 166, 168), GL) for a in np.linspace(-1.1, 1.1, 19)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _papier_m(w=700, h=900, seed=1935):
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (250, 245, 230), dict(kind="gladki", edge=2, contrast=0.5))], seed)


@KL.klocek
def _slowo_m(txt="LUKE", ile=99, sz=86, kol=INKAUST):
    """Słowo spod czcionek: stały odstęp, widać pierwsze `ile` liter."""
    sk = sz * 0.66
    im = Image.new("RGBA", (int(sk * len(txt) + 24), int(sz * 1.3)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, c in enumerate(txt[:ile]):
        d.text((12 + sk * (i + 0.5), sz * 0.66 + (1.5 if i % 3 == 1 else -1 if i % 3 == 2 else 0)), c, font=czcionka(sz), fill=kol + (255,), anchor="mm")
    return im


def cz_brackett_duch():
    lu, gh, vi = sl("brackett_duch", "luke"), sl("brackett_duch", "ghost"), sl("brackett_duch", "villain")
    a, b, c = 0.02, lu + 0.12, vi - 0.62
    return dict(luke=[a + 0.09 * i for i in range(4)], father=[b + 0.10 * i for i in range(6)], villain=[c + 0.095 * i for i in range(7)], wiersz=[lu - 0.22, c - 0.62, c - 0.32], duch=gh - 0.02, mocno=vi + 0.02)


def s_brackett_duch(st, w, t, T):
    """Z wałka wysuwa się spis ról; FATHER blednie i unosi się nad kartkę jak duch, a VILLAIN stoi dwa wiersze niżej i nie drgnie."""
    cz = cz_brackett_duch()
    du, mo, wi = cz["duch"], cz["mocno"], cz["wiersz"]
    kadr(st, t, T, "PO", na=(640, 392 + 14 * A.gladko(A.okno(t, wi[1], mo))), ruch_="stoi", pf=P_LALKI, seed=42, drift=0.4, mnoznik=1.20 + 0.10 * A.gladko(A.okno(t, 0, mo)), wejscie=(0, 26, 0.3), wstrzas=[(mo, 4)])
    u = uk(st, t)
    tlo(st, _tlo_m())
    swieci(st, 420, 200, 1000, P_SC + 0.02, alpha=0.22, barwa=(1.0, 0.86, 0.56))
    WY = 524  # wiersz przy wałku
    SK = 88
    skoki = (1.55, 1.0, 1.0)
    prz = SK * sum(m_ * A.ruch(A.okno(t, q, q + 0.13), 0.0, 0.12) for m_, q in zip(skoki, wi))
    kar = 1.4 * sum(A.puls(t, q, 0.03, 0.02, 0.09) for q in cz["luke"] + cz["father"] + cz["villain"])
    klad(st, "kartka", _papier_m(), 640 + 1.2 * kar, WY + 560 - prz, P_LALKI - 0.012, w=640, cien=(10, 12, 16, 0.4))
    wiersze = (("LUKE", cz["luke"], 0, 0), ("FATHER", cz["father"], 1, 1.55), ("VILLAIN", cz["villain"], 2, 3.55))
    fd = A.gladko(A.okno(t, du, du + 0.75))
    for txt, uderz, _, nr in wiersze:
        il = sum(t >= q for q in uderz)
        if not il:
            continue
        im = _slowo_m(txt, min(il, len(txt)))
        y = WY - prz + SK * nr
        x = 640 - 0
        ph, dy, rot, al = P_LALKI - 0.011, 0.0, 0.0, 1.0
        if txt == "FATHER" and fd > 0:
            dy, rot, al = -20 * fd - 8 * math.sin((t - du) * 2.6) * fd, 3.4 * math.sin((t - du) * 2.1) * fd, 1 - 0.45 * fd
            x += 16 * math.sin((t - du) * 1.7) * fd
            ph = P_LALKI - 0.011 + 0.010 * fd
            klad(st, "duch za słowem", _duch(), x, y + dy - 6, ph - 0.0003, w=470 + 14 * math.sin(t * 3), anchor=(0.5, 0.5), rodzaj="dekoracja", cien=None, alpha=0.75 * fd, rot=rot)
        ud = A.puls(t, uderz[min(il, len(uderz)) - 1], 0.02, 0.02, 0.07)
        klad(st, f"słowo {txt}", im, x, y + dy, ph, w=im.size[0] * (1 + 0.03 * ud), anchor=(0.5, 0.5), rodzaj="rzecz", rot=rot, alpha=al, cien=None if txt != "FATHER" or fd == 0 else (18 * fd, 30 * fd, 9, 0.34))
        if il >= len(txt) and t > uderz[-1] + 0.1:
            u.napis(f"słowo {txt}", (0.04, 0.1, 0.96, 0.95), txt)
    # czcionki uderzają od dołu, wałek i obudowa z przodu
    for q in cz["luke"] + cz["father"] + cz["villain"]:
        k = A.puls(t, q - 0.05, 0.05, 0.01, 0.06)
        if k > 0.02:
            grupa = next(g for g in (cz["luke"], cz["father"], cz["villain"]) if q in g)
            i = grupa.index(q)
            sk = 86 * 0.66
            gx = 640 + (i - len(grupa) / 2 + 0.5) * sk
            st.line([(640 + (gx - 640) * 0.3, 720), (gx, 720 + (WY + 24 - 720) * k)], P_LALKI + 0.0050, width=9.0, color=(176, 182, 184), alpha=1.0)
    klad(st, "wałek i obudowa", _przod_m(), 640, 800, P_LALKI + 0.0040, w=1300, rodzaj="mebel", rzad="lalki", cien=(6, -6, 12, 0.35))
    kreski(st, t, mo, 640, WY - prz + SK * 3.55, P_LALKI + 0.007, r=250, ile=12, trwa=0.18)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.06, 1.0, 0.90), dim=1.04)


@KL.klocek
def _duch(w=480, h=170):
    """Miękka jasna mgiełka za uniesionym słowem."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a = np.zeros((h, w, 4), np.uint8)
    a[..., :3] = (206, 236, 240)
    a[..., 3] = (np.clip(1 - r, 0, 1) ** 1.3 * 190).astype(np.uint8)
    return Image.fromarray(a, "RGBA") if im else im


# ------------------------------------------------------------------------------------------------ ten sam kadr bez niej (brackett_smierc)
def cz_brackett_smierc():
    return dict(smuga=sl("brackett_smierc", "died") - 0.55)


def s_brackett_smierc(st, w, t, T):
    """To samo biurko bez niej: płótno opada na maszynę, kubek i okulary; smuga światła przechodzi z maszyny na puste krzesło."""
    cz = cz_brackett_smierc()
    kadr(st, t, T, "PO", na=(640, 408), ruch_="stoi", pf=P_LALKI, seed=43, drift=0.0, mnoznik=1.34)
    scena(st, t, blado=True)
    klad(st, "maszyna", maszyna_t(), MX, BLAT + 3, P_BLAT + 0.0040, w=196)
    # płótno opada ostatnie centymetry, jakby ktoś właśnie przykrył maszynę i wyszedł; stąd kurz w smudze
    op = 1 - A.okno(t, -0.06, 0.30) ** 1.8
    klad(st, "maszyna pod pokrowcem", _pokrowiec(), MX + 10 * op, BLAT - 22 - 128 * op, P_BLAT + 0.0044, w=232, sy=1 + 0.10 * op - 0.05 * A.puls(t, 0.30, 0.06, 0.02, 0.35), rot=3 * op, cien=(5, 7 + 30 * op, 8 + 6 * op, 0.4))
    klad(st, "kubek", _kubek(blado=True), 986, BLAT + 4, P_BLAT + 0.0040, w=48)
    klad(st, "okulary", _okulary_b(), 926, BLAT + 5, P_BLAT + 0.0042, w=66, cien=(2, 3, 3, 0.4))
    q = 0.20 * A.gladko(A.okno(t, -0.3, cz["smuga"])) + 0.80 * A.gladko(A.okno(t, cz["smuga"], cz["smuga"] + 1.7))  # słońce sunie cały czas, na „died” wyraźnie
    sx = MX + 10 + (BX - 30 - MX - 10) * q
    wsch = 0.12 + 0.88 * A.gladko(A.okno(t, -0.12, 0.62))  # słońce wychodzi zza chmury zaraz po cięciu
    # snop z okna: górny koniec w oknie, dolny wędruje
    klad(st, "smuga dnia", _snop_d(), 585, 120, P_LALKI + 0.004, w=300, h=None, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=-math.degrees(math.atan2(sx - 585, 430)), cien=None, mode="add", alpha=0.62 * wsch)
    swieci(st, sx, BLAT - 70 - 60 * q, 330, P_LALKI + 0.0045, alpha=0.26 * wsch, barwa=(1.0, 0.97, 0.88), sy=0.9)
    r = np.random.default_rng(43)
    for i in range(46):  # kurz opada w smudze
        x, v, f = r.uniform(-90, 90), r.uniform(26, 58), r.uniform(0, 1)
        y = 200 + ((f * 340 + v * (t + 3)) % 340)
        k = (y - 120) / 430
        X = 585 + (sx - 585) * k + x * (0.4 + 0.6 * k) + 5 * math.sin(t * 0.9 + i)
        klad(st, f"kurz {i}", _pylek_d(), X, y, P_LALKI + 0.005, w=6.0 + 5.0 * r.random(), anchor=(0.5, 0.5), rodzaj="dekoracja", alpha=0.75 * math.sin(math.pi * min(1, max(0, (y - 200) / 340))), cien=None)
    rampa(st)
    swiatlo(st, w, t, barwa=(0.97, 0.99, 1.02), dim=0.84 + 0.08 * wsch)


@KL.klocek
def _pylek_d(d_=16):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([1, 1, d_ - 2, d_ - 2], fill=(255, 250, 232, 255))
    return im


@KL.klocek
def _snop_d(w=300, h=560):
    """Miękki snop światła: wąski u góry, szeroki u dołu."""
    yy, xx = np.mgrid[0:h, 0:w]
    k = yy / h
    pol = (0.20 + 0.26 * k) * w
    a = np.clip(1 - np.abs(xx - w / 2) / pol, 0, 1) ** 0.7 * np.clip(1.1 - 0.75 * k, 0, 1) * np.clip(k * 12, 0, 1)
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = (255, 246, 220)
    out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")
