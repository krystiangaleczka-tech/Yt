"""Papierowe góry z filmów Kurosawy (`forteca`): trzy grzbiety malowane tuszem, mgła między nimi, sosna, falująca trawa.

Wariant A — marsz grzbietem w prawo, wietrzne przedpołudnie (`forteca`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_LALKI, STOPY, TLO, Image, ImageDraw, math, np

MGLA, TUSZ, TRAWA, OCHRA = (220, 214, 198), (35, 38, 43), (140, 154, 85), (192, 138, 62)


def grzbiet_y(x):
    """Wysokość ścieżki na grzbiecie (stopy) w punkcie x."""
    return 604 + 9 * math.sin(x * 0.006) + 5 * math.sin(x * 0.017 + 1)


@KL.klocek
def _niebo(w=2600, h=1100, seed=801):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (232, 224, 204), dict(TLO, shade=-0.1)), (KL.E(w * 0.62, 470, 92, 92), (206, 84, 58), dict(kind="gladki", edge=2))], seed)
    return im


@KL.klocek
def _gory(w=2600, h=520, seed=803, ton=0.5, baza=200, amp=120):
    """Grzbiet malowany tuszem: ostry brzeg, rozwodniony dół, kreski suchego pędzla."""
    r = np.random.default_rng(seed)
    x = np.arange(0, w + 20, 20)
    y = baza - amp * (0.5 * np.sin(x * 0.0042 + seed) + 0.32 * np.sin(x * 0.011 + seed * 2) + 0.18 * np.sin(x * 0.027 + seed * 3)) + r.uniform(-7, 7, len(x))
    pts = [(float(a), float(b)) for a, b in zip(x, y)] + [(w, h), (0, h)]
    kol = tuple(int(a + (b - a) * ton) for a, b in zip(MGLA, TUSZ))
    im = KL.sklej(w, h, [(KL.P(pts), kol, dict(kind="gladki", edge=2, contrast=1.2))], seed)

    def rys(d):
        for _ in range(150):
            i = int(r.integers(1, len(x) - 2))
            a, b = float(x[i]), float(y[i])
            L = r.uniform(30, 120)
            s = r.uniform(-0.5, 0.5)
            d.line([(a, b + 8), (a + s * L, b + 8 + L)], fill=KL.sh(kol, 0.72) + (int(r.uniform(50, 130)),), width=int(r.integers(2, 6)))
    KL.warstwa(im, rys)
    a = np.asarray(im, np.float32).copy()
    g = np.clip((np.arange(h) - baza - amp * 0.4) / (h - baza - amp * 0.4), 0, 1)[:, None, None]
    a[..., :3] = a[..., :3] * (1 - 0.85 * g) + np.array(MGLA, np.float32) * 0.85 * g
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


@KL.klocek
def _grzbiet(w=2400, h=420, seed=811):
    """Bliski grzbiet ze ścieżką: ziemia w ochrze, trawiasty brzeg."""
    r = np.random.default_rng(seed)
    pts = [(x, grzbiet_y(x - 560) - 604 + 40) for x in range(0, w + 20, 20)]
    im = KL.sklej(w, h, [(KL.P(pts + [(w, h), (0, h)]), (142, 128, 82), dict(kind="gladki", edge=2, contrast=1.2, shade=0.1)), (KL.P(pts + [(x, y + 26 + 8 * math.sin(x * 0.05)) for x, y in reversed(pts)]), OCHRA, dict(kind="gladki", edge=1))], seed)

    def rys(d):
        for _ in range(420):
            x = r.uniform(0, w)
            y = grzbiet_y(x - 560) - 604 + 40 + r.uniform(34, 330)
            L = r.uniform(12, 30)
            d.line([(x, y), (x + r.uniform(3, 12), y - L)], fill=KL.sh(TRAWA, r.uniform(0.6, 1.05)) + (230,), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def _kepa(w=520, h=170, seed=813, ciem=1.0):
    """Pas wysokiej trawy (jedna szyna)."""
    r = np.random.default_rng(seed)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(190):
        x = r.uniform(4, w - 4)
        L = r.uniform(h * 0.45, h * 0.96)
        g = r.uniform(6, 26)
        k = KL.sh(TRAWA, r.uniform(0.62, 1.12) * ciem)
        d.polygon([(x - 4, h), (x + g * 0.5, h - L * 0.6), (x + g, h - L), (x + g * 0.5 + 3, h - L * 0.55), (x + 4, h)], fill=k + (255,))
    d.rectangle([0, h - 26, w, h], fill=KL.sh(TRAWA, 0.6 * ciem) + (255,))
    return im


@KL.klocek
def _sosna(w=420, h=520, seed=815):
    p, k = (70, 56, 48), (62, 84, 62)
    parts = [(KL.L([(210, h), (196, 380), (232, 270), (206, 170), (250, 90)], 24), p, GL2), (KL.L([(224, 290), (110, 236)], 12), p, GL), (KL.L([(214, 210), (330, 160)], 11), p, GL)]
    for x, y, a in ((96, 220, 92), (340, 146, 92), (250, 76, 104), (170, 150, 70), (300, 232, 62)):
        parts += [(KL.E(x, y, a, a * 0.34), k, dict(edge=2, rough=2.4)), (KL.E(x - a * 0.2, y - a * 0.18, a * 0.62, a * 0.24), KL.sh(k, 1.25), dict(edge=1, rough=2.0))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _mgla(w=1700, h=170, seed=817):
    a = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.random.default_rng(seed)
    for _ in range(26):
        cx, cy, rx, ry = r.uniform(0, w), r.uniform(h * 0.35, h * 0.65), r.uniform(150, 330), r.uniform(20, 46)
        a = np.maximum(a, np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2) * 1.6))
    ob = np.minimum(1, np.minimum(xx, w - 1 - xx) / 200.0)
    return Image.fromarray(np.dstack([np.full((h, w, 3), (238, 232, 216), np.uint8), (a * ob * 215).astype(np.uint8)]), "RGBA")


@KL.klocek
def worek(w=230, seed=819):
    """Płócienny worek ryżu z dwoma zawiązanymi rogami do ciągnięcia i łatą."""
    h = int(w * 0.62)
    p = (196, 166, 118)
    im = KL.sklej(w, h, [(KL.P([(2, h * 0.16), (w * 0.10, h * 0.10), (w * 0.17, h * 0.34), (w * 0.10, h * 0.42)]), KL.sh(p, 0.9), GL2), (KL.P([(w - 2, h * 0.16), (w * 0.90, h * 0.10), (w * 0.83, h * 0.34), (w * 0.90, h * 0.42)]), KL.sh(p, 0.9), GL2),
                         (KL.P([(w * 0.14, h * 0.34), (w * 0.26, h * 0.26), (w * 0.5, h * 0.22), (w * 0.74, h * 0.26), (w * 0.86, h * 0.34), (w * 0.93, h * 0.6), (w * 0.86, h * 0.9), (w * 0.66, h * 0.98), (w * 0.34, h * 0.98), (w * 0.14, h * 0.9), (w * 0.07, h * 0.6)]), p, dict(kind="gladki", edge=2, shade=0.26, contrast=1.3)),
                         (KL.P([(w * 0.56, h * 0.5), (w * 0.72, h * 0.47), (w * 0.74, h * 0.7), (w * 0.58, h * 0.73)]), (150, 96, 70), GL)], seed)

    def rys(d):
        for x in (0.155, 0.845):
            d.ellipse([w * x - 9, h * 0.31, w * x + 9, h * 0.41], fill=(112, 76, 44, 255))
        for x0, x1, y0 in ((0.2, 0.3, 0.42), (0.24, 0.4, 0.6), (0.44, 0.52, 0.36), (0.34, 0.5, 0.8)):
            d.line([(w * x0, h * y0), (w * x1, h * (y0 + 0.14))], fill=(140, 108, 70, 200), width=3)
        for i in range(5):
            d.line([(w * (0.555 + 0.036 * i), h * 0.46), (w * (0.56 + 0.036 * i), h * 0.51)], fill=(90, 58, 40, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _proporzec(w=70, h=330, seed=821):
    """Chorągiew generała: wąski ochrowy pas z kołem na drzewcu (bez prawdziwego herbu)."""
    im = KL.sklej(w, h, [(KL.R(6, 0, 12, h), (84, 60, 44), GL), (KL.P([(12, 8), (w - 6, 12), (w - 12, 150), (12, 158)]), (186, 60, 46), dict(kind="gladki", edge=2)), (KL.E(w * 0.52, 74, 15, 15), (240, 226, 190), GL)], seed)
    return im


def cz_forteca():
    pr, sq = sl("forteca", "princess"), sl("forteca", "squabbling")
    return dict(chlopi=pr - 0.02, puszcza=sq + 0.05, dol=sq + 0.72)


def s_forteca(st, w, t, T):
    """Generał i księżniczka idą dostojnie grzbietem; za nimi chłopi szarpią jeden worek, worek puszcza i obaj zjeżdżają ze zbocza."""
    cz = cz_forteca()
    ch, pu = cz["chlopi"], cz["puszcza"]
    V = 62.0
    camx = 520 + V * min(t, pu) * 0.9 - 170 * A.gladko(A.okno(t, ch - 0.35, ch + 0.35))
    kadr(st, t, T, "PO", na=(camx, 402), ruch_="stoi", pf=P_LALKI, seed=12, drift=0.5, mnoznik=1.16 + 0.10 * A.gladko(A.okno(t, 0, ch - 0.35)), wejscie=(-110, 0, 0.5))
    u = uk(st, t)
    tlo(st, _niebo(), x0=-640, y0=-320, p=0.30, w=2600)
    for i, (pp, y, ton, baza, amp, sd) in enumerate(((0.36, 210, 0.24, 180, 130, 803), (0.46, 290, 0.44, 180, 120, 805), (0.58, 372, 0.66, 160, 96, 807))):
        klad(st, f"góry {i}", _gory(seed=sd, ton=ton, baza=baza, amp=amp), CX, y, pp, w=2600, rodzaj="dekoracja", anchor=(0.5, 0.25), cien=None, blur=None)
        klad(st, f"mgła {i}", _mgla(seed=817 + i), CX - 200 + (18 + 9 * i) * t * (1 if i % 2 else -1), y + 118, pp + 0.02, w=1900, rodzaj="dekoracja", anchor=(0.5, 0.5), cien=None, blur=None, alpha=0.9)
    klad(st, "sosna", _sosna(), 1060, 636, 0.74, w=430, rodzaj="dekoracja", rot=0.8 * math.sin(t * 1.4), blur=None)
    klad(st, "grzbiet", _grzbiet(), -560, 564, P_LALKI - 0.012, w=2400, rodzaj="dekoracja", rzad="lalki", anchor=(0.0, 0.0), cien=(0, -6, 12, 0.3), blur=0)
    # orszak
    gx = 610 + V * t
    kr = lambda x: grzbiet_y(x)  # noqa: E731
    stoi = 610 + V * min(t, pu + 0.12)
    szk = u.lalka("generał", "general", gx, 366, y=kr(gx), flip=1.0, hop=5, przod=lambda s: s["korpus"](236, 392), tyl=14, mina="neutral", wejscie=False)
    hx, hy = szk["przod"]["dlon"]
    klad(st, "proporzec", _proporzec(), hx, hy + 150, P_LALKI + 0.0005, h=336, anchor=(0.13, 1.0), rot=2.2 * math.sin(t * 2.6), sx=1.0, z=0.04, cien=(4, 6, 6, 0.35))
    kx = stoi - 146
    u.lalka("księżniczka", "ksiezniczka", kx, 334, y=kr(kx), flip=A.tor(t, (pu + 0.36, 1.0), (pu + 0.56, -1.0)), hop=4 if t < pu + 0.12 else 0, przod=24, tyl=12, mina=[(0, "neutral"), (pu + 0.42, "zdziwienie")], wejscie=False)
    # chłopi z workiem: wpadają z lewej, każdy ciągnie w swoją stronę
    if t > ch - 0.5:
        sr = A.tor(t, (ch - 0.5, 30), (ch + 0.12, 366), (pu, 392), przestrzal=0.03)
        sz = 15 * math.sin(t * 13) * (1 - A.okno(t, pu - 0.05, pu))
        # obaj ciągną, potem puszcza: każdy siada i zjeżdża po zboczu w dół
        for str_, key, naz in ((-1, "chlop1", "pierwszy chłop"), (1, "chlop2", "drugi chłop")):
            q = A.okno(t, pu, pu + 0.22)
            z_ = A.okno(t, pu + 0.12, pu + 0.80) ** 1.5
            x = sr + str_ * 112 + sz * 0.7 + str_ * 34 * q + str_ * 26 * z_
            y = kr(x) - 14 * math.sin(math.pi * q) + 330 * z_
            zn = z_ >= 0.999
            if not zn:
                u.lalka(naz, key, x, 298, y=y, flip=-str_, lean=str_ * (7 + 5 * math.sin(t * 13 + str_)) * (1 - q) * 1.0 + str_ * 34 * q, hop=6 if t < pu else 0,
                        przod=blisko((sr + sz + str_ * 74, kr(sr) - 146)) if t < pu else 120 + 24 * math.sin(t * 24), tyl=blisko((sr + sz + str_ * 70, kr(sr) - 138), "tyl") if t < pu else 100 - 24 * math.sin(t * 24),
                        mina=[(0, "zlosc"), (pu + 0.02, "strach")], wejscie=False, twarz_zakryta=t > pu + 0.3)
        # worek: rozciągany, potem podskakuje i siada na ścieżce
        rz = 1.0 + 0.09 * math.sin(t * 13) * (t < pu)
        by, _ = spada(t, pu + 0.18, kr(sr) - 176, kr(sr) + 4) if t > pu + 0.18 else (kr(sr) - 62 - 114 * A.okno(t, pu, pu + 0.18), 0)
        klad(st, "worek", worek(), sr + sz * (t < pu), by, P_LALKI + 0.0006, w=172 * rz, rot=8 * math.sin(t * 13) * (t < pu) + 14 * math.sin(math.pi * A.okno(t, pu, pu + 0.5)), z=0.1)
        kreski(st, t, pu, sr, kr(sr) - 110, P_LALKI + 0.004, r=80, ile=10, trwa=0.2)
        for i, str_ in enumerate((-1, 1)):
            kurz(st, t, pu + 0.62, sr + str_ * 150, 640, 0.846, sila=1.2, ile=6, seed=4 + i)
    # trawa na trzech szynach, faluje w przeciwnych fazach
    for i, (pp, y, sk, c) in enumerate(((0.835, 690, 0.8, 1.0), (0.85, 730, 1.0, 0.86), (0.90, 790, 1.35, 0.6))):
        for j in range(-1, 5):
            klad(st, f"trawa {i} {j}", _kepa(seed=813 + (j + i) % 3, ciem=c), -120 + j * 330 + 14 * math.sin(t * 2.4 + i * 1.7 + j * 0.5), y + 3 * math.sin(t * 1.9 + j), pp + 0.0001 * j, w=520 * sk, rodzaj="dekoracja", rzad="rampa", rot=1.6 * math.sin(t * 2.4 + i + j * 0.6), cien=(0, -4, 6, 0.25), blur=None)
    podpis(st, t, "THE HIDDEN FORTRESS, 1958", 640, 150, t0=0.15, trwanie=2.3)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.94), dim=1.04)
