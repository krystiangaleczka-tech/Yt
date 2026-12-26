"""Papierowy wulkan (`wulkan`): finałowy pojedynek Obi-Wana z Anakinem (`d_pojedynek`) i cień, który staje się złoczyńcą (`d_ojciec05`).

Reżyser 25.12.2026: „i na końcu jakaś scena walki Obi-Wana z Anakinem Skywalkerem”. Lalki, wulkan i miecze są własne: bez podobieństwa do aktorów i bez kadrów z filmu.
Lawa to pasy papieru przesuwane w przeciwne strony, jak morze w dawnym teatrze. Warianty: A — kładka nad lawą; B — czarny brzeg pod skalną ścianą.
"""
from wspolne import *  # noqa: F401,F403
from cienie import CZERWONE, NIEBIESKIE, _iskry, _miecz, zly
from obsada import _pismo
from wspolne import A, CX, KL, P_LALKI, P_SC, Image, ImageDraw, ImageFilter, clamp, krzywa, math, noise, np, odcisk

H_L = 326                       # wzrost lalek na kładce
KLY = 560                       # deski kładki
P_LT, P_LS, P_LP = P_LALKI - 0.030, P_LALKI - 0.010, P_LALKI + 0.012   # pasy lawy: tylny, środkowy, przed lalkami
ZAR = (1.0, 0.56, 0.22)


@KL.klocek
def _niebo(w=2300, h=1000, seed=2701):
    """Dymne niebo: od śliwkowej czerni po rudą łunę, na nim poszarpane pasy dymu."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    k = np.clip((y - 120) / 720, 0, 1)[..., None] ** 1.5
    r = np.random.default_rng(seed)
    a = np.zeros((h, w, 4), np.float32)
    a[..., :3] = np.array([40, 26, 38], np.float32) * (1 - k) + np.array([206, 78, 34], np.float32) * k + r.normal(0, 3.0, (h, w, 1))
    a[..., 3] = 255
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    par = []
    for i, (yy, kol) in enumerate(((250, (54, 34, 44)), (380, (84, 44, 44)), (500, (126, 56, 42)))):
        gora = [(xx, yy + 34 * math.sin(xx / 170 + i * 2) + r.uniform(-14, 14)) for xx in range(-20, w + 60, 60)]
        dol = [(xx, yy + 96 + 26 * math.sin(xx / 130 + i) + r.uniform(-12, 12)) for xx in range(w + 40, -60, -60)]
        par.append((KL.P(gora + dol), kol, dict(kind="gladki", edge=2, contrast=0.7)))
    im.alpha_composite(KL.sklej(w, h, par, seed + 1))
    return im


@KL.klocek
def _stozek(w=760, h=470, seed=2705, zyly=3):
    """Wulkan z czarnego papieru: krater, żyły lawy z dwóch warstw bibuły."""
    r = np.random.default_rng(seed)
    b = (50, 34, 42)
    par = [(KL.P([(0, h), (w * 0.16, h * 0.72), (w * 0.30, h * 0.36), (w * 0.40, 26), (w * 0.47, 44), (w * 0.55, 22), (w * 0.62, 40), (w * 0.74, h * 0.40), (w * 0.88, h * 0.74), (w, h)]), b, dict(edge=3, shade=0.2)),
           (KL.P([(w * 0.405, 30), (w * 0.47, 48), (w * 0.55, 26), (w * 0.61, 42), (w * 0.52, 66)]), (255, 176, 62), GL)]
    for i in range(zyly):
        x0 = w * (0.45 + 0.055 * i)
        pt = [(x0, 48)]
        for q in range(1, 7):
            pt.append((pt[-1][0] + (i - (zyly - 1) / 2) * 34 + r.uniform(-16, 16), 48 + q * (h - 70) / 6))
        par += [(KL.L(pt, 17), (206, 60, 26), GL), (KL.L(pt, 7), (255, 184, 72), GL)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _skala(w=420, h=620, seed=2711):
    """Czarna iglica po boku sceny."""
    r = np.random.default_rng(seed)
    L_ = [(w * 0.10 + r.uniform(-10, 24) + 40 * q / 7, h - q * h / 7.6) for q in range(8)]
    P_ = [(w * 0.92 - 46 * q / 7 + r.uniform(-24, 10), h - q * h / 7.6) for q in range(7, -1, -1)]
    return KL.sklej(w, h, [(KL.P(L_ + [(w * 0.52, 10)] + P_), (36, 28, 34), dict(edge=3, shade=0.2)),
                           (KL.P([(w * 0.52, 30), (w * 0.60, h * 0.4), (w * 0.52, h * 0.7), (w * 0.62, h), (w * 0.86, h), (w * 0.78, h * 0.5)]), (54, 42, 48), GL)], seed)


@KL.klocek
def _lawa(nr=0, w=2700, h=260):
    """Pas lawy: ciemny brzeg skorupy, pod nim pomarańcz i żółty grzbiet, na wierzchu czarne kry."""
    kol = [((150, 40, 24), (226, 84, 28), (255, 170, 60)), ((178, 48, 24), (240, 104, 32), (255, 192, 76)), ((120, 30, 24), (206, 66, 26), (250, 146, 48))][nr]
    r = np.random.default_rng(2720 + nr)
    par = []
    for j, (k, dy) in enumerate(zip(kol, (0, 22, 50))):
        fa = 150 + 30 * nr
        pt = [(x, 26 + dy + 13 * math.sin(2 * math.pi * x / fa + j * 1.1) + r.uniform(-3, 3)) for x in range(0, w + 20, 20)]
        par.append((KL.P(pt + [(w, h), (0, h)]), k, dict(kind="gladki", edge=2 if j == 0 else 1, contrast=0.8)))
    for _ in range(26):
        x, y, a = r.uniform(30, w - 30), r.uniform(96, h - 24), r.uniform(26, 74)
        par.append((KL.P([(x - a, y), (x - a * 0.4, y - 10), (x + a * 0.6, y - 8), (x + a, y + 3), (x + a * 0.3, y + 11), (x - a * 0.6, y + 9)]), (52, 28, 30), GL))
    return KL.sklej(w, h, par, 2730 + nr)


@KL.klocek
def _jezyk(w=120, h=230, seed=2741):
    """Wytrysk lawy: trzy płomienie bibuły jeden w drugim."""
    par = []
    for sk, k in ((1.0, (206, 58, 26)), (0.72, (246, 120, 36)), (0.42, (255, 210, 96))):
        par.append((KL.P([(w / 2 - 50 * sk, h - 2), (w / 2 - 40 * sk, h - 90 * sk), (w / 2 - 14 * sk, h - 150 * sk), (w / 2 - 4 * sk, h - 220 * sk), (w / 2 + 16 * sk, h - 140 * sk), (w / 2 + 30 * sk, h - 170 * sk), (w / 2 + 48 * sk, h - 70 * sk), (w / 2 + 52 * sk, h - 2)]), k, GL))
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _kladka(w=1240, h=70, seed=2751):
    """Kładka z desek: listwa, poprzeczki, dwa ucha na sznurki."""
    r = np.random.default_rng(seed)
    par = [(KL.R(4, 30, w - 4, 54), (70, 46, 40), dict(edge=2))]
    for x in range(8, w - 50, 62):
        par.append((KL.P([(x, 12 + r.uniform(-3, 3)), (x + 56, 12 + r.uniform(-3, 3)), (x + 55, 36), (x + 1, 36)]), KL.sh((132, 88, 60), r.uniform(0.84, 1.12)), GL))
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _sciana_w(w=2300, h=1000, seed=2761):
    """Skalna ściana pod łuną: płaska, dość jasna, żeby niosła cień."""
    r = np.random.default_rng(seed)
    par = [(KL.R(0, 0, w, h), (150, 84, 62), TLO)]
    for _ in range(26):
        x, y, a, b = r.uniform(0, w), r.uniform(40, h - 160), r.uniform(90, 260), r.uniform(40, 120)
        par.append((KL.P([(x - a, y + r.uniform(-20, 20)), (x - a * 0.3, y - b), (x + a * 0.7, y - b * 0.7), (x + a, y + b * 0.2), (x + a * 0.2, y + b), (x - a * 0.7, y + b * 0.6)]), KL.sh((150, 84, 62), r.uniform(0.88, 1.10)), dict(kind="gladki", edge=1, contrast=0.6, cien=0.5)))
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _brzeg(w=2400, h=300, seed=2771):
    """Czarny brzeg: żwir i popiół."""
    r = np.random.default_rng(seed)
    gora = [(x, 26 + 10 * math.sin(x / 90) + r.uniform(-6, 6)) for x in range(0, w + 30, 30)]
    par = [(KL.P(gora + [(w, h), (0, h)]), (44, 34, 40), dict(edge=3, shade=0.12))]
    for _ in range(70):
        x, y, a = r.uniform(20, w - 20), r.uniform(56, h - 20), r.uniform(8, 26)
        par.append((KL.E(x, y, a, a * 0.5), KL.sh((62, 48, 54), r.uniform(0.8, 1.2)), GL))
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _odreczna(w=430, h=470, seed=2781):
    """Kartka z notesu z 1978 r.: linie, dziurki, nieczytelne pętelki pisma między dwoma słowami."""
    im = KL.sklej(w, h, [(KL.P([(5, 6), (w - 6, 3), (w - 3, h - 7), (8, h - 3)]), (246, 238, 212), dict(edge=2, contrast=0.6))], seed)
    d = ImageDraw.Draw(im)
    for y in range(52, h - 20, 34):
        d.line([(16, y), (w - 16, y)], fill=(196, 206, 214, 255), width=2)
    for x in range(60, w - 40, 78):
        d.ellipse([x, 14, x + 15, 29], fill=(70, 46, 40, 255))
    r = np.random.default_rng(seed)
    for y in (206, 240, 274):
        x, pt = 44, []
        while x < w - 90 - r.uniform(0, 60):
            pt += [(x, y + 8), (x + 6, y - 9), (x + 11, y + 7)]
            x += 15
        d.line(pt, fill=(108, 108, 120, 255), width=3, joint="curve")
    return im


def _zar(st, t, n, y0, p, seed=5, x0=-60, x1=1340):
    """Iskry żaru: wolno unoszą się znad lawy i gasną."""
    r = np.random.default_rng(seed)
    for i in range(n):
        zy, fa, x, sz = r.uniform(1.6, 3.2), r.uniform(0, 3), r.uniform(x0, x1), r.uniform(10, 24)
        q = ((t + fa) % zy) / zy
        swieci(st, x + 26 * math.sin(3 * q + fa * 5), y0 - 420 * q, sz * (1 - 0.4 * q), p, alpha=0.95 * math.sin(math.pi * min(1, q * 1.1)) ** 0.7, barwa=(1.0, 0.62, 0.26))


def _wulkany(st, t):
    klad(st, "wulkan daleki", _stozek(seed=2707, zyly=2), 214, 640, P_SC + 0.004, w=560, rodzaj="dekoracja", cien=None)
    klad(st, "wulkan", _stozek(), 860, 652, P_SC + 0.010, w=880, rodzaj="dekoracja", cien=(8, 10, 14, 0.4))
    pul = 0.5 + 0.5 * math.sin(t * 2.3)
    swieci(st, 858, 176, 620, P_SC + 0.012, alpha=0.42 + 0.16 * pul, barwa=ZAR)
    swieci(st, 208, 330, 360, P_SC + 0.006, alpha=0.30 + 0.12 * (1 - pul), barwa=ZAR)


def _wytrysk(st, t, t0, x, y, p, sk=1.0, nr=0):
    q = A.okno(t, t0, t0 + 0.75)
    if 0 < q < 1:
        k = math.sin(math.pi * q) ** 0.6
        klad(st, f"wytrysk {nr}", _jezyk(), x, y + 40, p, w=112 * sk, anchor=(0.5, 1.0), sy=max(0.05, 1.25 * k), rot=5 * math.sin(t * 21 + nr), cien=None)
        swieci(st, x, y - 80 * k, 420 * sk, p + 0.0004, alpha=0.7 * k, barwa=ZAR)


def _pasy(st, t, ktore=("tył", "środek", "przód"), y=(604, 640, 676)):
    for i, (nz, p, yy, v) in enumerate(zip(("tył", "środek", "przód"), (P_LT, P_LS, P_LP), y, (-34, 46, -62))):
        if nz not in ktore:
            continue
        klad(st, f"lawa {nz}", _lawa(i), CX + v * (t - 3.5) + 14 * math.sin(t * 1.7 + i * 2), yy + 6 * math.sin(t * 2.6 + i * 2.1), p, w=2700, rodzaj="dekoracja", rzad="podloga", anchor=(0.5, 0.0), cien=(0, -5, 8, 0.4))
        swieci(st, CX, yy + 40, 1900, p + 0.0005, alpha=0.20 + 0.05 * math.sin(t * 3.1 + i), barwa=ZAR, sy=0.24)


# ------------------------------------------------------------------------------------------------ szermierze
# poza: (kąt ręki, zasięg dłoni 0..1, kąt ostrza) dla lalki patrzącej w prawo; 0 — w prawo, minus — w górę
GORA_, DOL_, SRO_, ZAM_ = (-14, 0.86, -56), (28, 0.84, -14), (4, 0.90, -40), (-78, 0.74, -128)


def _mix(a, b, k):
    return tuple(u + (v - u) * k for u, v in zip(a, b))


def _poza(t, ciosy, pozy, sila=1.0):
    """Poza szermierza w chwili t: w chwili zderzenia pozy[i], między zderzeniami zamach (sila — jak głęboki)."""
    i = sum(1 for c in ciosy if c <= t) - 1
    if i < 0:
        return _mix(pozy[0], ZAM_, sila * A.gladko(A.okno(ciosy[0] - t, 0, 0.35)))
    if i >= len(ciosy) - 1:
        return pozy[-1]
    u = (t - ciosy[i]) / max(0.05, ciosy[i + 1] - ciosy[i])
    w = _mix(_mix(pozy[i], pozy[i + 1], 0.5), ZAM_, sila)
    return _mix(pozy[i], w, 1 - (1 - min(1, u / 0.5)) ** 2) if u < 0.5 else _mix(w, pozy[i + 1], ((u - 0.5) / 0.5) ** 2.2)


def _szermierz(st, t, nazwa, key, x, y, fl, poza, h=H_L, lean=0.0, kiwa=0.0, mina="zlosc", rot=0.0, oburacz=0.0, miecz=True, blask=1.0, kol=NIEBIESKIE, rece=0.0, tyl=None, lokiec=("dol", "dol")):
    """Lalka z mieczem: dłoń na promieniu ręki pod kątem pozy, ostrze pod własnym kątem; rot — obrót salta wokół bioder."""
    a, z, b = poza
    f = 1 if fl > 0 else -1

    def dl(s_):
        q, r_, bk = math.radians(a), z * sum(s_["L"]), s_["bark_przod"]
        dx, dy = r_ * math.cos(q) * f, r_ * math.sin(q)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        return bk[0] + dx * c - dy * s, bk[1] + dx * s + dy * c

    def dt(s_):
        bk = s_["bark_tyl"]
        w = (bk[0] - f * 82, bk[1] + 50 + 6 * math.sin(t * 6)) if tyl is None else tyl(s_)   # wolna ręka w tyle, dla równowagi
        if oburacz > 0:
            d = dl(s_)
            w = (w[0] + (d[0] - 8 * f - w[0]) * oburacz, w[1] + (d[1] + 9 - w[1]) * oburacz)
        return w
    xx, yy = x, y
    if rot:
        d = 0.47 * h
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        xx, yy = x - d * s, y - d + d * c
    S_ = uk(st, t).lalka(nazwa, key, xx, h, y=yy, flip=fl, lean=lean + rot, kiwa=kiwa, mina=mina, wejscie=False, przod=blisko(dl), tyl=blisko(dt, "tyl"), lokiec=lokiec, rece=rece, twarz_zakryta=bool(rot))
    if S_ and miecz:
        d = S_["przod"]["dlon"]
        kat = (b if f > 0 else 180 - b) + rot
        _miecz(st, f"miecz: {nazwa}", kol, d[0], d[1], kat, S_["p"] + rece, 0.60, blask)
    return S_


# ------------------------------------------------------------------------------------------------ A: kładka
def cz_d_pojedynek():
    su, ro, ob, an = sl("d_pojedynek", "survived"), sl("d_pojedynek", "2005"), sl("d_pojedynek", "Obi"), sl("d_pojedynek", "Anakin")
    kon = koniec_kw("d_pojedynek")
    s0 = su + 0.10
    s1 = s0 + 0.66
    n = max(2, round(s0 / 0.52))
    przed = [round(s0 * i / n, 3) for i in range(n)]
    m = max(2, round((an - s1 - 0.25) / 0.52))
    po = [round(s1 + 0.25 + (an - s1 - 0.25) * i / m, 3) for i in range(m + 1)] + [round(an + 0.52, 3)]
    return dict(ciosy=przed + po, salto=(s0, s1), rok=ro - 0.06, obi=ob - 0.05, anakin=an, zwarcie=an + 0.52, puszcza=kon + 0.10)


def s_d_pojedynek(st, w, t, T):
    cz = cz_d_pojedynek()
    ci, (s0, s1), ro, zw, pu = cz["ciosy"], cz["salto"], cz["rok"], cz["zwarcie"], cz["puszcza"]
    sal = A.okno(t, s0, s1)
    odsk = 1 - (1 - A.okno(t, pu, pu + 0.32)) ** 3                 # na końcu odskakują od siebie
    cx = A.tor(t, (0, 700), (s0, 612), (s1, 640), (zw, 670), (zw + 0.55, 722), (zw + 0.75, 722), (pu - 0.1, 604), (T, 640))   # w zwarciu najpierw napiera Anakin, potem Obi-Wan
    wst = [(x, 6 + 2 * (i % 2)) for i, x in enumerate(ci)] + [(s1, 9), (pu, 11)]
    zoom = A.gladko(A.okno(t, zw + 0.05, zw + 0.55)) * (1 - A.gladko(A.okno(t, pu, pu + 0.4)))
    otw = 1 - (1 - A.okno(t, 0.0, 0.55)) ** 3
    kadr(st, t, T, "PO", na=(cx + (640 - cx) * 0.4, 330 + 54 * otw - 18 * zoom - 48 * math.sin(math.pi * sal)), ruch_="stoi", pf=P_LALKI, seed=91, drift=0.6, mnoznik=1.72 - 0.60 * otw + 0.44 * zoom - 0.20 * math.sin(math.pi * sal), wstrzas=wst)
    tlo(st, _niebo())
    _wulkany(st, t)
    for nz, x, fl, sd in (("iglica lewa", -20, 1.0, 2711), ("iglica prawa", 1300, -1.0, 2713)):
        klad(st, nz, _skala(seed=sd), x, 720, P_SC + 0.05, w=380, rodzaj="dekoracja", sx=fl, cien=(10, 10, 14, 0.5))
    _pasy(st, t, ("tył", "środek"))
    for i, (x, dt_) in enumerate(((236, 0.02), (1080, 0.30), (520, 1.0), (930, 1.55))):
        for j, c in enumerate(ci[i % 2::3]):
            _wytrysk(st, t, c + dt_ * 0.2, x + 60 * j - 40 * (i % 2), 650, P_LS - 0.002, 0.9 + 0.2 * (i % 2), 10 * i + j)
    # kładka: kołysze się od zderzeń i od lądowania
    kol = sum((1 if i % 2 else -1) * 1.1 * math.exp(-3.2 * (t - c)) * math.sin((t - c) * 13) for i, c in enumerate(ci + [s1, pu]) if t > c) + 0.5 * math.sin(t * 1.9)
    opad = 9 * A.puls(t, s1, 0.05, 0.04, 0.35)

    def ky(x):
        return KLY + opad + (x - CX) * math.tan(math.radians(kol))
    for x in (120, 1160):
        st.line([(x + (12 if x < CX else -12), -260), (x, ky(x) + 6)], P_LALKI - 0.006, width=6, color=(176, 138, 92), alpha=1.0)
    klad(st, "kładka", _kladka(), CX, KLY + opad - 14, P_LALKI - 0.004, w=1200, rodzaj="mebel", rzad="lalki", anchor=(0.5, 0.0), rot=kol, cien=(5, 12, 14, 0.5))
    # szermierze: Anakin zaczyna z prawej, saltem przelatuje nad Obi-Wanem i kończy z lewej
    R_ = 166 + 92 * odsk
    pozy = [(GORA_, DOL_, SRO_)[i % 3] for i in range(len(ci))]
    pozy[-1] = (-8, 0.80, -62)
    ob = _poza(t, ci, pozy, 0.55)
    an = _poza(t, ci, pozy, 1.0)
    nap = math.sin(t * 19) * 2.2 * (zw < t < pu)                     # napieranie w zwarciu
    zb = max((A.puls(t, c, 0.03, 0.04, 0.22) for c in ci), default=0.0)
    if t > pu:
        k = A.gladko(A.okno(t, pu, pu + 0.3))
        ob, an = _mix(ob, (10, 0.80, -66), k), _mix(an, (-70, 0.72, -112), k)
    xo = A.tor(t, (0, cx - R_), (s0, cx - R_), (s1, cx + R_ - 40), (s1 + 0.2, cx + R_), (T, cx + R_)) + nap * 0.6
    obrot = A.okno(t, s0 + 0.24, s0 + 0.42)
    fo = 1.0 - 2.0 * obrot
    fo = math.copysign(max(0.08, abs(fo)), fo)
    if 0 < sal < 1:                                                  # Obi-Wan schyla się i tnie w górę, w pustkę
        ob = _mix(ob, (-70, 0.9, -84), math.sin(math.pi * sal))
    _szermierz(st, t, "Obi-Wan", "obiwan", xo, ky(xo) + 4, fo, ob, lean=(6 * zb - 3) * (1 if fo > 0 else -1) + (27 * math.sin(math.pi * sal)) - 7 * odsk * (-1), mina=[(0, "zlosc"), (s0 + 0.05, "zdziwienie"), (s1, "zlosc")], oburacz=A.gladko(A.okno(t, zw - 0.2, zw)) * (1 - odsk))
    if sal <= 0:
        xa, ya, fa, ra = cx + R_, None, -1.0, 0.0
    elif sal < 1:
        xa = cx + R_ - (2 * R_) * sal
        ya, fa, ra = ky(xa) + 4 - 306 * math.sin(math.pi * sal) ** 0.85, (-1.0 if sal < 0.86 else 1.0), -360 * A.gladko(sal)
        an = (-40, 0.86, -30)
    else:
        xa, ya, fa, ra = cx - R_ - nap * 0.6, None, 1.0, 0.0
    ya = ky(xa) + 4 if ya is None else ya
    lad = A.puls(t, s1, 0.03, 0.05, 0.25)
    _szermierz(st, t, "Anakin", "anakin", xa, ya, fa, an, lean=(8 * zb - 2 + 12 * lad) * (1 if fa > 0 else -1) - 8 * odsk, rot=ra if 0 < sal < 1 else 0.0, mina="zlosc", oburacz=A.gladko(A.okno(t, zw - 0.2, zw)) * (1 - odsk))
    kurz(st, t, s1, xa, ky(xa), P_LALKI + 0.004, sila=0.9, ile=8, seed=4, barwa=(1.0, 0.8, 0.6))
    # iskry w miejscu skrzyżowania ostrzy
    for i, c in enumerate(ci):
        pz = pozy[i]
        _iskry(st, t, c, cx, KLY - (218 if pz is DOL_ else 262 if pz is SRO_ else 300), P_LALKI + 0.012, 0.86)
    if zw < t < pu:
        swieci(st, cx, KLY - 296, 260 + 60 * noise(t, 7, 18.0), P_LALKI + 0.010, alpha=0.75, barwa=(0.86, 0.93, 1.0))
        for j in range(int((pu - zw) / 0.16)):
            kreski(st, t, zw + 0.16 * j, cx + 5 * math.sin(j * 5), KLY - 296, P_LALKI + 0.014, r=62, ile=7, trwa=0.15, kolor=(255, 236, 190), gr=2.6)
    # napisy
    k = A.okno(t, ro, ro + 0.28)
    if k > 0:
        yy = -70 + 224 * k ** 2 - 10 * math.sin(math.pi * A.okno(t, ro + 0.28, ro + 0.46)) - 260 * A.gladko(A.okno(t, zw - 0.05, zw + 0.35))
        rr = 3 * math.sin((t - ro) * 7) * math.exp(-1.6 * max(0, t - ro - 0.28))
        for dx in (-62, 62):
            st.line([(286 + dx, -260), (286 + dx, yy - 30)], P_LALKI - 0.020, width=3, color=(226, 196, 150), alpha=0.9)
        klad(st, "2005", tabliczka("2005", 300, 120, maszyna=True, seed=2790), 286, yy, P_LALKI - 0.018, w=236, anchor=(0.5, 0.5), rot=rr, cien=(6, 8, 8, 0.5), napis="2005" if ro + 0.35 < t < zw - 0.05 else None)
    podpis(st, t, "OBI-WAN KENOBI", 962, 660, t0=cz["obi"], trwanie=T)   # zostaje do cięcia: odlatując, zasłaniałby twarze
    podpis(st, t, "ANAKIN SKYWALKER", 322, 660, t0=cz["anakin"], trwanie=T)
    _pasy(st, t, ("przód",), y=(0, 0, 704))
    _zar(st, t, 26, 690, P_LALKI + 0.016)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.08, 0.97, 0.90), dim=1.06, reflektor=(cx, 400, P_LALKI, 820, 0.30))


# ------------------------------------------------------------------------------------------------ B: brzeg i cień
def cz_d_ojciec05():
    v, tw, wr = sl("d_ojciec05", "villain"), sl("d_ojciec05", "twenty"), sl("d_ojciec05", "wrote")
    os_ = v + 0.62
    tnie = wr + 0.06                                              # 8:46: cięcie przez środek kadru na słowie „wrote”
    return dict(wytraca=0.26, wpada=1.16, kleka=0.80, cien=v - 0.10, oczy=v + 0.42, ostrze=os_, kartka=tw + 0.05, rece=os_ + 0.34, wypada=os_ + 0.44, tonie=os_ + 0.90,
                luk=(wr - 1.12, wr - 0.68), wychodzi=wr - 0.50, unosi=wr - 0.36, tnie=tnie, dotnie=tnie + 0.38, rozjazd=(tnie + 0.80, tnie + 2.06))


BEZ_MIECZA = False                                                 # prawa połówka przeciętego kadru rysuje się bez czerwonego ostrza


def _linia(y):
    """Linia cięcia na ekranie (kadr 1280 × 720): lekko ukośna, przez środek."""
    return 1280 * (0.535 - 0.07 * y / 720)


def _styk(t):
    """Miejsce, w którym ostrze wchodzi w szczelinę: schodzi równo z góry na dół."""
    cz = cz_d_ojciec05()
    y = -34 + 790 * A.okno(t, cz["tnie"], cz["dotnie"])
    return _linia(y), y


def _na_scenie(st, X, Y, p):
    """Punkt ekranu → punkt sceny na planie p."""
    (a, b), (c, d) = st.cam.screen(0, 0, p), st.cam.screen(100, 100, p)
    return (X - a) / (c - a) * 100, (Y - b) / (d - b) * 100


def s_d_ojciec05(st, w, t, T):
    cz = cz_d_ojciec05()
    wy, wp, kl, ce, oc, os_, ka, (l0, l1), un = (cz[k] for k in ("wytraca", "wpada", "kleka", "cien", "oczy", "ostrze", "kartka", "luk", "unosi"))
    rg, wyp, ton, wych, tn, dt_ = (cz[k] for k in ("rece", "wypada", "tonie", "wychodzi", "tnie", "dotnie"))
    q = A.gladko(A.okno(t, ce - 0.1, ce + 0.7))
    e = A.gladko(A.okno(t, ka, ka + 0.6))
    kadr(st, t, T, "PO", na=(690 - 60 * q + 40 * e, 440 - 66 * q), ruch_="stoi", pf=P_LALKI, seed=92, drift=0.5, mnoznik=1.40 - 0.33 * q + 0.07 * A.gladko(A.okno(t, ka + 0.5, T)), wstrzas=[(wy, 13), (kl, 7), (wp, 6), (ce + 0.45, 5), (tn + 0.08, 15)])
    tlo(st, _sciana_w())
    pul = 0.5 + 0.5 * math.sin(t * 2.7)
    swieci(st, 1180, 560, 1700, P_SC + 0.002, alpha=0.40 + 0.08 * pul, barwa=ZAR)          # łuna z prawej, od lawy
    # cień na skale: najpierw klęczący człowiek, potem kaptur, oczy i miecz
    ros = A.gladko(A.okno(t, ce, ce + 0.75))
    AX, AY = 452, 668
    p_c = P_SC + 0.012
    if t > kl:
        k0 = A.okno(t, kl, kl + 0.3) * (1 - ros)
        if k0 > 0.02:
            cien_na(st, AX - 70, AY - 60, 260, p_c, sila=0.5 * k0, sy=0.9)
    if ros > 0.01:
        ot = A.okno(t, oc, oc + 0.16)
        mi = A.gladko(A.okno(t, os_, os_ + 0.22))
        # cień wychodzi ze skały na przód sceny, bierze zamach i tnie z góry na dół
        prz = A.gladko(A.okno(t, wych, wych + 0.42))
        gora = A.gladko(A.okno(t, un, tn))
        tnie_ = A.okno(t, tn, dt_)
        cofa = A.gladko(A.okno(t, dt_ + 0.06, dt_ + 0.44))          # po cięciu wyciąga ostrze ze szczeliny na swoją stronę
        p_z = p_c + (P_LALKI + 0.010 - p_c) * prz
        kr_ = 1.4 * math.sin(t * 1.6) * (1 - prz)
        zx, zy, zs = 300 + 34 * prz + 20 * tnie_ - 26 * cofa - 6 * math.sin(t * 1.3) * (1 - prz), 706 + 62 * prz, 0.30 + 0.80 * ros + 0.26 * prz
        zr = kr_ - 6 * gora * (1 - tnie_) + 7 * tnie_ - 3 * cofa
        ra = 10 - 44 * mi - 34 * gora + 108 * tnie_ + 18 * cofa
        mk = -20 - 52 * mi - 42 * gora + 7 * math.sin(t * 2.1) * mi * (1 - gora)
        ude = A.okno(t, tn - 0.13, tn) ** 1.5
        if ude > 0:                                                   # ostrze celuje dokładnie w miejsce, w którym szczelina właśnie się wypala
            c_, s_ = math.cos(math.radians(zr)), math.sin(math.radians(zr))
            bx, by = zx + (44 * c_ + 336 * s_) * zs, zy + (44 * s_ - 336 * c_) * zs
            hx, hy = bx + 112 * zs * math.cos(math.radians(ra)), by + 112 * zs * math.sin(math.radians(ra))
            sx, sy_ = _na_scenie(st, *_styk(t), p_z)
            cel = math.degrees(math.atan2(sy_ - hy, sx - hx))
            mk = mk + (cel - mk) * ude
            mk = mk + (112 - mk) * cofa
        zly(st, zx, zy, p_z, zs, rot=zr, reka=ra if mi > 0.02 else None,
            miecz=mk if mi > 0.02 and not BEZ_MIECZA else None, fala=1.5 * math.sin(t * 4.3), blask=mi, oczy=ot > 0.5)
    klad(st, "iglica prawa", _skala(seed=2713), 1330, 730, P_SC + 0.05, w=360, rodzaj="dekoracja", sx=-1.0, cien=(10, 10, 14, 0.5))
    klad(st, "brzeg", _brzeg(), CX, 640, P_LALKI - 0.02, w=2400, rodzaj="dekoracja", rzad="podloga", anchor=(0.5, 0.0), cien=(0, -5, 9, 0.4))
    # odręczna kartka z 1978 r. zjeżdża na sznurkach
    kk = A.okno(t, ka, ka + 0.34)
    if kk > 0:
        KX_, KY_ = 752, -330 + 610 * kk ** 1.8 - 16 * math.sin(math.pi * A.okno(t, ka + 0.34, ka + 0.56))
        rr = 3.2 * math.sin((t - ka) * 5.6) * math.exp(-1.2 * max(0, t - ka - 0.34)) + 0.8 * math.sin(t * 1.7)
        c_, s_ = math.cos(math.radians(rr)), math.sin(math.radians(rr))
        SK = 330 / 430

        def pk(u_, v_):
            du, dv = (u_ - 215) * SK, (v_ - 20) * SK
            return KX_ + du * c_ - dv * s_, KY_ - 160 + du * s_ + dv * c_
        for dx in (-90, 90):
            st.line([(KX_ + dx, -300), pk(215 + dx / SK, 20)], P_LALKI - 0.019, width=3, color=(226, 196, 150), alpha=0.9)
        klad(st, "odręczna kartka", _odreczna(), *pk(215, 20), P_LALKI - 0.018, w=330, anchor=(0.5, 20 / 470), rot=rr, cien=(9, 12, 14, 0.5))
        for txt, v_ in (("FATHER", 112), ("VILLAIN", 350)):
            klad(st, f"słowo {txt}", _pismo(txt, 54), *pk(182, v_), P_LALKI - 0.0176, w=(54 * 0.82 * len(txt) + 30) * SK, anchor=(0.5, 0.5), rot=rr, cien=None, napis=txt if ka + 0.6 < t < wych else None)
        lq = A.okno(t, l0, l1)
        if lq > 0:
            P0, Pm, P1 = pk(366, 344), pk(446, 230), pk(338, 116)
            pts = [((1 - v) ** 2 * P0[0] + 2 * v * (1 - v) * Pm[0] + v * v * P1[0], (1 - v) ** 2 * P0[1] + 2 * v * (1 - v) * Pm[1] + v * v * P1[1]) for v in (lq * i / 24 for i in range(25))]
            st.line(pts, P_LALKI - 0.0172, width=6, color=(196, 44, 40), alpha=1.0)
        if t > l1:
            q_ = A.okno(t, l1 + 0.06, l1 + 0.12)
            if q_ > 0:
                klad(st, "APRIL 1978", odcisk("APRIL 1978", w=300, seed=2793), *pk(214, 428), P_LALKI - 0.0170, w=190 * (1.3 - 0.3 * q_), anchor=(0.5, 0.5), rot=rr - 3, cien=None)
    # Obi-Wan: cięcie w górę wytrąca miecz, potem opuszcza ostrze i głowę
    cie = A.okno(t, 0.0, wy)
    opu = A.gladko(A.okno(t, kl + 0.15, kl + 0.95))
    po_o = _mix(_mix((-6, 0.84, -60), (-52, 0.94, -98), cie ** 1.4), (62, 0.90, 58), opu)
    OX_ = 958 + 50 * A.gladko(A.okno(t, wy, wy + 0.5))
    H_B = 372
    gr = 1 - (1 - A.okno(t, rg, rg + 0.24)) ** 2                    # „ręce do góry!”: obie dłonie nad barki, łokcie na zewnątrz, miecz wypada (reżyser 25.12)
    drz = 2.0 * math.sin(t * 23) * gr * math.exp(-1.2 * max(0, t - rg))
    if gr > 0:
        po_o = _mix(po_o, (-66 + drz, 0.80, 58), gr)

    def o_tyl(s_):
        b, a_, z_ = s_["bark_tyl"], math.radians(72 - 138 * gr - drz), (0.88 - 0.08 * gr) * sum(s_["L"])
        w0 = (b[0] + 82 - 50 * opu, b[1] + 50 + 52 * opu)
        w1 = (b[0] + z_ * math.cos(a_), b[1] + z_ * math.sin(a_))
        k_ = min(1.0, gr * 4)
        return w0[0] + (w1[0] - w0[0]) * k_, w0[1] + (w1[1] - w0[1]) * k_
    O_ = _szermierz(st, t, "Obi-Wan", "obiwan", OX_, 684, -1.0, po_o, h=H_B, lean=-7 * (1 - opu) + 2 * opu + 5 * gr, kiwa=13 * opu * (1 - gr) - 7 * gr, mina=[(0, "zlosc"), (kl + 0.4, "zmeczenie"), (rg, "strach")], blask=1 - 0.35 * opu, rece=0.0002, tyl=o_tyl,
                    miecz=t < wyp, lokiec=("dol", "dol") if gr < 0.35 else ("przod", "tyl"))
    if wyp <= t < ton:                                               # wypuszczony miecz spada ostrzem w dół i tonie za brzegiem lawy
        u_ = (t - wyp) / (ton - wyp)
        b, r_ = O_["bark_przod"], 0.90 * sum(O_["L"])
        _miecz(st, "upuszczony miecz", NIEBIESKIE, b[0] - r_ * 0.62 - 26 * u_, b[1] + r_ * 0.55 + 300 * u_ ** 1.9, 122 - 34 * u_, P_LALKI + 0.008, 0.60, 0.8)
    _wytrysk(st, t, ton - 0.10, 880, 664, P_LP - 0.001, 0.72, 50)
    # Anakin: zostaje bez miecza, cofa się, pada na kolana i patrzy na własne dłonie
    kle = 1 - (1 - A.okno(t, kl - 0.16, kl + 0.10)) ** 2
    od = A.puls(t, wy, 0.05, 0.10, 0.5)
    xA = 690 - 200 * A.gladko(A.okno(t, wy, kl + 0.05)) - 38 * A.gladko(A.okno(t, kl, kl + 0.3))
    ds = A.gladko(A.okno(t, kl + 0.2, kl + 0.8))
    patrz = A.gladko(A.okno(t, ce + 0.3, ce + 0.65))                 # ogląda się na cień

    def a_przod(s_):                                                 # miecz → puste dłonie → dłoń uniesiona przed cieniem
        a, b, c = s_["punkt"](286, 214 - 70 * od), s_["punkt"](268, 318), s_["punkt"](286, 150)
        x, y = a[0] + (b[0] - a[0]) * ds, a[1] + (b[1] - a[1]) * ds
        return x + (c[0] - x) * patrz, y + (c[1] - y) * patrz

    def a_tyl(s_):
        a, b, c = s_["punkt"](30, 190), s_["punkt"](226, 352), s_["punkt"](40, 400)
        x, y = a[0] + (b[0] - a[0]) * ds, a[1] + (b[1] - a[1]) * ds
        return x + (c[0] - x) * patrz, y + (c[1] - y) * patrz
    fa = 1.0 - 2.0 * patrz
    fa = math.copysign(max(0.08, abs(fa)), fa)
    S_ = uk(st, t).lalka("Anakin", "anakin", xA, H_B, y=692 + 96 * kle, flip=fa, lean=-14 * od + 7 * kle * (1 - patrz) - 3 * patrz, kiwa=15 * ds * (1 - patrz) - 10 * patrz, mina=[(0, "zlosc"), (wy + 0.02, "zdziwienie"), (kl + 0.3, "zmeczenie"), (ce + 0.4, "strach")], wejscie=False, przod=blisko(a_przod), tyl=blisko(a_tyl, "tyl"), lokiec=("dol", "dol"), twarz_zakryta=t > wych)   # cień wychodzi na przód i celowo go zasłania
    if t < wy:
        _miecz(st, "miecz: Anakin", NIEBIESKIE, *S_["przod"]["dlon"], -62, S_["p"], 0.68, 1.0)
    kurz(st, t, kl + 0.02, xA, 690, P_LALKI + 0.006, sila=1.1, ile=9, seed=6, barwa=(1.0, 0.82, 0.66))
    # wytrącony miecz: wiruje łukiem i wpada do lawy z prawej
    if wy <= t < wp:
        u_ = (t - wy) / (wp - wy)
        mx, my = 772 + 48 * u_, 404 - 1250 * u_ + 1560 * u_ ** 2
        _miecz(st, "wytrącony miecz", NIEBIESKIE, mx, my, -62 - 28 * min(1.0, u_ / 0.16) + 900 * max(0.0, u_ - 0.16) / 0.84, P_LALKI + 0.010, 0.66, 1.0)
    _iskry(st, t, wy, 806, 400, P_LALKI + 0.014, 1.5)
    klad(st, "lawa przód", _lawa(1), CX + 120 - 40 * t, 634 + 5 * math.sin(t * 2.6), P_LP, w=2700, rodzaj="dekoracja", rzad="podloga", anchor=(0.5, 0.0), cien=(0, -5, 8, 0.4))
    swieci(st, 820, 672, 1700, P_LP + 0.0005, alpha=0.34 + 0.08 * pul, barwa=ZAR, sy=0.24)
    for j, (dx, sk) in enumerate(((0, 1.25), (-64, 0.8), (70, 0.9))):
        _wytrysk(st, t, wp - 0.02 + 0.05 * j, 822 + dx, 668, P_LP - 0.001, sk, 40 + j)
    kreski(st, t, wp, 822, 650, P_LP + 0.004, r=130, ile=12, trwa=0.24, kolor=(255, 214, 130), gr=4)
    _zar(st, t, 20, 690, P_LALKI + 0.016, seed=9)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.08, 0.96, 0.90), dim=1.06, reflektor=(560 + 40 * e, 400, P_LALKI, 900, 0.26))


def po_d_ojciec05(im, t, T, pod, jeszcze):
    """Cień przecina cały kadr: czerwona kreska biegnie z góry na dół, brzegi wypalają się jak papier, a dwie połówki rozjeżdżają się na boki
    i odsłaniają następne ujęcie (reżyser 25.12.2026: „chcę, aby przeciął środek kadru mieczem… a pod nim jest następne ujęcie”). Liczone na gotowej klatce.
    Ostrze kończy się w szczelinie: po prawej stronie cięcia nie ma go wcale, a jego światło wpada do dziury („on ma być do tej dziury, a nie za nią”)."""
    global BEZ_MIECZA
    cz = cz_d_ojciec05()
    tn, dt_, (r0, r1) = cz["tnie"], cz["dotnie"], cz["rozjazd"]
    if t < tn:
        return im
    w, h = im.size
    s = w / 1280
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    ky = np.arange(h, dtype=np.float32) / s                          # wysokość w pikselach wzorcowych: ten sam brzeg w każdej rozdzielczości
    r = np.random.default_rng(41)

    def zab(ziarno, sila):                                           # postrzępiony, nadpalony brzeg
        q_ = np.random.default_rng(ziarno)
        a = np.interp(ky, np.arange(0, 740, 26), q_.uniform(-1, 1, 29)) * 0.62 + np.interp(ky, np.arange(0, 730, 7), q_.uniform(-1, 1, 105)) * 0.38
        return a * sila * s
    os_x = _linia(ky) * s
    zar = 1 - A.okno(t, tn + 0.1, r1)                                # jak bardzo jeszcze się żarzy
    stx, sty = (q * s for q in _styk(t))
    front = float(sty)                            # dokąd doszło ostrze
    wypal = (5 + 10 * A.gladko(A.okno(t, tn + 0.02, r0))) * s
    prz = np.clip((front - y[:, 0]) / (90 * s), 0, 1)                 # im niżej, tym świeższe cięcie
    lewy, prawy = os_x - (wypal + zab(5, 7)) * prz, os_x + (wypal + zab(9, 7)) * prz
    ciete = y[:, 0] < front
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    BEZ_MIECZA = True
    try:
        a2 = np.asarray(jeszcze().convert("RGB")).astype(np.float32)   # ta sama klatka bez ostrza: prawa połówka
    finally:
        BEZ_MIECZA = False
    if t < dt_:                                                       # pod ostrzem obraz jest jeszcze cały: łuna miecza przechodzi przez linię bez szwu
        kol = np.clip(os_x - 4 * s, 0, w - 1).astype(int)
        rozn = np.clip(a[np.arange(h), kol] - a2[np.arange(h), kol], 0, 46)
        jadro = np.hanning(max(3, int(150 * s)))                       # wygładzone w pionie, żeby samo ostrze nie zostawiło poziomej smugi
        rozn = np.stack([np.convolve(rozn[:, i], jadro / jadro.sum(), "same") for i in range(3)], 1)
        a2 = a2 + rozn[:, None, :] * (np.exp(-np.maximum(0, x - os_x[:, None]) / (90 * s)) * ~ciete[:, None])[..., None]
    spod = np.asarray(pod(t - T).convert("RGB")).astype(np.float32) if front > 0 else a.copy()
    wsun = 1 - A.okno(t, dt_ + 0.06, dt_ + 0.40)                       # ostrze siedzi w szczelinie, dopóki cień go nie wyciągnie
    blisko_ = ((x - stx) ** 2 + (y - min(sty, h * 0.97)) ** 2) / s ** 2
    if wsun > 0:                                                      # czerwone światło miecza wpada do środka i oświetla to, co pod spodem
        spod = spod * (1 - 0.35 * wsun) + (np.exp(-blisko_ / 190 ** 2) * wsun)[..., None] * np.array([255, 58, 34], np.float32) * 1.1
        spod += (np.exp(-blisko_ / 34 ** 2) * wsun)[..., None] * np.array([255, 214, 190], np.float32)
    e = A.okno(t, r0, r1)
    e = e * e * (3 - 2 * e)
    ruch_ = e * 0.57 * w

    def polowa(strona):
        """Połówka kadru z wypalonym brzegiem: (kolor RGBA) przed przesunięciem."""
        d = (lewy[:, None] - x) if strona < 0 else (x - prawy[:, None])
        m = np.where(ciete[:, None], np.clip(d + 0.5, 0, 1), (x < os_x[:, None]) if strona < 0 else (x >= os_x[:, None])).astype(np.float32)
        gor = prz[:, None]
        wegiel = np.exp(-np.maximum(d, 0) / (9 * s)) * gor
        braz = np.exp(-np.maximum(d, 0) / (30 * s)) * gor
        c = (a if strona < 0 else a2) * (1 - 0.55 * braz)[..., None] * (1 - 0.92 * wegiel)[..., None]
        mig = 0.62 + 0.38 * np.sin(ky * 0.11 + t * 13 + strona) * np.sin(ky * 0.037 - t * 7)
        rab = np.exp(-(np.maximum(d, 0) / (3.4 * s)) ** 2) * gor * (0.35 + 0.65 * zar) * mig[:, None]
        c += rab[..., None] * np.array([255, 120, 34], np.float32) * 1.25
        return Image.fromarray(np.dstack([np.clip(c, 0, 255), m * 255]).astype(np.uint8), "RGBA")
    baza = Image.fromarray(np.clip(spod, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    if e >= 1:
        return baza.convert("RGB")
    for strona in (-1, 1):
        p = polowa(strona)
        if e > 0:                                                     # połówka odjeżdża na bok i lekko się przechyla
            kat = math.radians(-strona * 4.0 * e)
            px, py = (0 if strona < 0 else w), h * 1.1
            c_, s_ = math.cos(kat), math.sin(kat)
            dx = strona * ruch_
            # odwrotne przekształcenie: punkt obrazu → punkt połówki
            p = p.transform((w, h), Image.AFFINE, (c_, -s_, px - c_ * (px + dx) + s_ * py, s_, c_, py - s_ * (px + dx) - c_ * py), resample=Image.BICUBIC)
        al = p.getchannel("A")
        ci = al.filter(ImageFilter.GaussianBlur(11 * s)).point(lambda v: int(v * 0.62))
        cien = Image.new("RGBA", (w, h), (8, 4, 6, 0))
        cien.putalpha(ci)
        baza.alpha_composite(cien)
        baza.alpha_composite(p)
    b = np.asarray(baza.convert("RGB")).astype(np.float32)
    if e <= 0:
        b[~ciete] = np.where((x < os_x[:, None])[..., None], a, a2)[~ciete]                                        # poniżej ostrza obraz jest jeszcze cały
    # łuna wzdłuż cięcia: biała w chwili cięcia, potem pomarańczowa i coraz słabsza
    swiez = 1 - A.okno(t, dt_, dt_ + 0.45)
    g = np.where(ciete, 1.0, 0.0) * np.exp(-np.maximum(0, front - y[:, 0]) / (h * (0.25 + 1.2 * (1 - swiez)))) if swiez > 0 else np.zeros(h)
    dd = np.abs(x - os_x[:, None]) / s
    sila = (1 - e) ** 2
    b += (np.exp(-(dd / 5.0) ** 2) * (g * (0.4 + 0.6 * swiez))[:, None] * swiez)[..., None] * np.array([255, 236, 214], np.float32) * 1.3 * sila
    b += (np.exp(-(dd / 46.0) ** 2) * (np.clip((front - y[:, 0]) / (110 * s), 0, 1) * (0.22 + 0.5 * swiez) * zar)[:, None])[..., None] * np.array([255, 74, 30], np.float32) * sila
    if wsun > 0:                                                      # rozżarzony styk: ostrze dotyka brzegu dziury; na prawą połówkę ledwie sięga
        str_ = (0.25 + 0.75 * np.clip(1 - (x - (os_x + wypal)[:, None]) / (70 * s), 0, 1)) * wsun
        b += (np.exp(-blisko_ / 15 ** 2) * str_)[..., None] * np.array([255, 240, 226], np.float32) * 1.3
        b += (np.exp(-blisko_ / 58 ** 2) * str_)[..., None] * np.array([255, 70, 40], np.float32) * 0.8
    # iskry odrywające się od brzegu
    for i in range(34):
        t0 = tn + 0.38 * i / 34
        q = (t - t0) / r.uniform(0.45, 0.95)
        vx, vy, sz, y0 = r.uniform(-170, 170), r.uniform(-150, 40), r.uniform(1.6, 3.6), 720 * i / 34
        if 0 < q < 1:
            X, Y = (640 + 44 - 90 * y0 / 720 * 0.55 + vx * q) * s, (y0 + vy * q + 260 * q * q) * s
            R_ = max(1, int(5 * sz * s))
            xa, xb, ya, yb = int(max(0, X - R_)), int(min(w, X + R_)), int(max(0, Y - R_)), int(min(h, Y + R_))
            if xa < xb and ya < yb:
                k = np.exp(-(((x[ya:yb, xa:xb] - X) ** 2 + (y[ya:yb, xa:xb] - Y) ** 2) / (sz * s) ** 2)) * (1 - q)
                b[ya:yb, xa:xb] += k[..., None] * np.array([255, 178, 80], np.float32)
    return Image.fromarray(np.clip(b, 0, 255).astype(np.uint8), "RGB")
