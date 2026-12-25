"""Teatr cieni (`cienie`): podświetlone płótno z gwiazdami, dwie kukiełki na patykach, Lucas przed płótnem.

Otwarcie filmu (reżyser 25.12.2026: „ZROB TO OTWARCIE”). Sylwetki, miecze i niebo są własne: bez hełmu, znaków, statków i kroju z filmu.
Warianty: A — samo płótno na cały kadr (`d_sekret`); B — cała scena, Lucas trzyma patyki (`d_calosc`, `d_inny`).
"""
from wspolne import *  # noqa: F401,F403
from okladka import P_DESKI, P_KURT as P_TYL, deski
from wspolne import A, CX, KL, P_LALKI, STOPY, Image, ImageDraw, ImageFilter, clamp, math, noise, np

CZERN, CZERWONE, NIEBIESKIE = (20, 19, 30), (232, 48, 40), (70, 150, 246)
EK_W, EK_H, EK_Y = 940, 500, 78     # płótno na scenie: szerokość, wysokość, górna krawędź
P_EK = P_LALKI - 0.030
P_KUK = P_EK + 0.008
SS = 3


@KL.klocek
def _plotno(w=1880, h=1000, seed=2601):
    """Płótno podświetlone od tyłu: światło ze środka, fałdki materiału, gwiazdy z dziurek i papierowy księżyc."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot((x - w * 0.47) / w, (y - h * 0.50) / h)
    k = np.clip(1.20 - 1.25 * d, 0.24, 1.0)
    fald = 1.0 + 0.030 * np.sin(x / 61.0 + 0.7 * np.sin(y / 190.0)) + 0.018 * np.sin(x / 23.0 + y / 130.0)
    r = np.random.default_rng(seed)
    a = np.zeros((h, w, 4), np.float32)
    a[..., :3] = np.array([80, 112, 172], np.float32) * (k * fald)[..., None] + r.normal(0, 3.2, (h, w, 1))
    a[..., 3] = 255
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    dr = ImageDraw.Draw(im)
    for _ in range(170):
        X, Y, q = r.uniform(20, w - 20), r.uniform(20, h * 0.92), r.choice([1.6, 2.2, 3.0, 4.6], p=[0.45, 0.30, 0.18, 0.07])
        dr.ellipse([X - q, Y - q, X + q, Y + q], fill=(255, 246, 220, 255))
    return im


@KL.klocek
def _ksiezyc(w=230, seed=2603):
    g = dict(kind="gladki", edge=1, contrast=0.8, cien=0)
    return KL.sklej(w, w, [(KL.E(w / 2, w / 2, w / 2 - 4, w / 2 - 4), (222, 228, 228), g), (KL.E(w * 0.36, w * 0.40, 24, 21), (188, 198, 206), g),
                           (KL.E(w * 0.64, w * 0.62, 30, 26), (192, 202, 210), g), (KL.E(w * 0.60, w * 0.26, 13, 12), (194, 204, 212), g)], seed)


def _sylwetka(w, h, ksztalty, kol=CZERN):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for t, p in ksztalty:
        q = [(a * SS, b * SS) for a, b in p]
        if t == "p":
            d.polygon(q, fill=kol + (255,))
        elif t == "e":
            d.ellipse([q[0], q[1]], fill=kol + (255,))
        else:
            d.line(q, fill=kol + (255,), width=int(t * SS), joint="curve")
            for a, b in (q[0], q[-1]):
                d.ellipse([a - t * SS / 2, b - t * SS / 2, a + t * SS / 2, b + t * SS / 2], fill=kol + (255,))
    return im.resize((w, h), Image.LANCZOS)


@KL.klocek
def _zly(w=280, h=520):
    """Wysoki, szpiczasty kaptur i postrzępiona peleryna: nasz własny złoczyńca."""
    return _sylwetka(w, h, [("p", [(110, 96), (80, 150), (40, 320), (6, 498), (46, 480), (70, 506), (112, 484), (148, 512), (186, 488), (226, 508), (238, 474), (206, 300), (186, 150), (164, 98)]),
                            ("p", [(140, 8), (120, 34), (106, 70), (98, 116), (140, 128), (184, 114), (178, 74), (160, 36)])])


@KL.klocek
def _oko():
    """Wycięte w kapturze oczy: dwie wąskie szpary, przez które świeci płótno."""
    im = Image.new("RGBA", (60, 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(4, 4), (24, 12), (22, 17), (6, 11)], fill=(255, 226, 196, 255))
    d.polygon([(56, 4), (38, 12), (40, 17), (54, 11)], fill=(255, 226, 196, 255))
    return im


@KL.klocek
def _bohater(w=200, h=300):
    """Mały: rozwiane włosy, tunika z paskiem (bez nóg i ręki)."""
    return _sylwetka(w, h, [("e", [(72, 34), (130, 98)]), ("p", [(70, 62), (78, 30), (108, 16), (140, 34), (160, 26), (142, 60), (150, 74), (128, 70)]),
                            ("p", [(74, 100), (128, 100), (136, 190), (150, 262), (54, 262), (66, 190)])])


@KL.klocek
def _noga(w=60, h=160):
    return _sylwetka(w, h, [(26, [(22, 16), (26, 84), (22, 136)]), (20, [(22, 138), (44, 142)])])


@KL.klocek
def _reka(w=150, h=44):
    return _sylwetka(w, h, [(24, [(16, 22), (76, 24), (126, 20)]), ("e", [(114, 6), (142, 36)])])


@KL.klocek
def _ostrze(kol=CZERWONE, L=290):
    """Świecący pasek bibuły na czarnej listewce. Rękojeść po lewej; oś obrotu w (26, 45)."""
    w, h = L + 90, 90
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([44, 33, 44 + L, 57], 12, fill=tuple(kol) + (235,))
    im = im.filter(ImageFilter.GaussianBlur(8))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([44, 37, 44 + L, 53], 8, fill=tuple(int(c + (255 - c) * 0.30) for c in kol) + (255,))
    d.rounded_rectangle([52, 42, 36 + L, 48], 3, fill=(255, 250, 240, 255))
    d.rounded_rectangle([4, 35, 50, 55], 5, fill=CZERN + (255,))
    for x in (14, 24, 34):
        d.line([(x, 36), (x, 54)], fill=(84, 84, 100, 255), width=3)
    return im


@KL.klocek
def _duch(w=210, h=330, seed=2611):
    """Ojciec z pierwszego scenariusza: blady papierowy duch, postrzępiony dół."""
    g = dict(kind="gladki", edge=1, contrast=0.6, cien=0.2)
    im = KL.sklej(w, h, [(KL.M(KL.E(105, 58, 44, 46), KL.P([(62, 60), (148, 60), (164, 130), (190, 300), (164, 282), (140, 312), (114, 286), (90, 314), (66, 284), (40, 304), (22, 290), (46, 130)])), (222, 236, 246), g)], seed)
    d = ImageDraw.Draw(im)
    for x in (88, 118):
        d.ellipse([x, 48, x + 10, 62], fill=(58, 74, 104, 255))
    d.arc([92, 66, 118, 84], 20, 160, fill=(58, 74, 104, 255), width=4)
    d.polygon([(66, 82), (144, 82), (128, 112), (105, 122), (82, 112)], fill=(196, 212, 226, 255))
    return im


@KL.klocek
def _sprezynka(w=70, h=240):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    n = 9
    pts = [(12 if i % 2 else w - 12, h - 6 - (h - 12) * i / n) for i in range(n + 1)]
    d.line(pts, fill=(120, 24, 26, 255), width=17, joint="curve")
    d.line(pts, fill=(206, 62, 52, 255), width=11, joint="curve")
    return im


@KL.klocek
def _patyk(h=300):
    return KL.sklej(14, h, [(KL.R(2, 0, 12, h), (164, 116, 70), dict(kind="gladki", edge=1, contrast=1.1, cien=0))], 2615)


@KL.klocek
def _rama(w=1010, seed=2617):
    """Drewniana listwa nad płótnem z kółkami."""
    im = KL.sklej(w, 40, [(KL.R(2, 8, w - 2, 34), (112, 74, 46), dict(kind="gladki", edge=2, contrast=1.2))], seed)
    d = ImageDraw.Draw(im)
    for x in range(40, w - 20, 78):
        d.ellipse([x, 14, x + 13, 27], outline=(226, 186, 104, 255), width=3)
    return im


def _pt(x, y, kat, d):
    return x + d * math.cos(math.radians(kat)), y + d * math.sin(math.radians(kat))


def _miecz(st, nazwa, kol, x, y, kat, p, sk, blask=1.0):
    mx, my = _pt(x, y, kat, 190 * sk)
    swieci(st, mx, my, 520 * sk, p - 0.0012, alpha=0.34 * blask, barwa=tuple(c / 255 for c in kol))
    klad(st, nazwa, _ostrze(kol), x, y, p + 0.0012, w=380 * sk, anchor=(26 / 380, 0.5), rot=kat, cien=None, rim=0)


def zly(st, x, y, p, sk=1.0, rot=0.0, reka=-30.0, miecz=-52.0, druga=None, blask=1.0, fala=0.0, oczy=True):
    """Złoczyńca: (x, y) to środek dołu peleryny; reka — kąt ręki z mieczem, druga — kąt wyciągniętej pustej dłoni."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def pk(u, v):   # punkt arkusza 280 × 520 → scena
        du, dv = (u - 124) * sk, (v - 508) * sk
        return x + du * c - dv * s, y + du * s + dv * c
    b = pk(168, 172)
    if druga is not None:
        klad(st, "zły: pusta dłoń", _reka(), *pk(150, 184), p - 0.0006, w=170 * sk, anchor=(16 / 150, 0.5), rot=druga, cien=None, rim=0)
    klad(st, "złoczyńca", _zly(), x, y, p, w=280 * sk, anchor=(124 / 280, 508 / 520), rot=rot + fala, cien=(7, 7, 10, 0.35), rim=0)
    if oczy:
        klad(st, "zły: oczy", _oko(), *pk(144, 84), p + 0.0004, w=50 * sk, anchor=(0.5, 0.5), rot=rot, cien=None, rim=0)
    if reka is not None:
        d = _pt(*b, reka, 112 * sk)
        if miecz is not None:
            _miecz(st, "czerwony miecz", CZERWONE, *d, miecz, p, sk, blask)
        klad(st, "zły: ręka", _reka(), *b, p + 0.0016, w=150 * sk, anchor=(16 / 150, 0.5), rot=reka, cien=None, rim=0)
    return b


def bohater(st, x, y, p, sk=1.0, rot=0.0, reka=208.0, miecz=232.0, krok=0.0, blask=1.0):
    """Bohater: (x, y) to punkt między stopami; krok — rozstaw nóg w stopniach."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def pk(u, v):   # arkusz tułowia 200 × 300, biodra 126 jednostek nad ziemią
        du, dv = (u - 102) * sk, (v - 254 - 126) * sk
        return x + du * c - dv * s, y + du * s + dv * c
    for nz, k_, u in (("tylna", -12 - krok, 116), ("przednia", 14 + krok, 88)):
        klad(st, f"bohater: noga {nz}", _noga(), *pk(u, 250), p - 0.0004, w=56 * sk, anchor=(22 / 60, 0.09), rot=k_ + rot, sx=-1.0, cien=None, rim=0)
    klad(st, "bohater", _bohater(), *pk(102, 262), p, w=200 * sk, anchor=(0.51, 262 / 300), rot=rot, cien=(7, 7, 10, 0.35), rim=0)
    b = pk(92, 124)
    d = _pt(*b, reka, 104 * sk)
    if miecz is not None:
        _miecz(st, "niebieski miecz", NIEBIESKIE, *d, miecz, p, sk, blask)
    klad(st, "bohater: ręka", _reka(), *b, p + 0.0016, w=138 * sk, anchor=(16 / 150, 0.5), rot=reka, cien=None, rim=0)


def _iskry(st, t, t0, x, y, p, sk=1.0):
    dt = t - t0
    if not 0 <= dt < 0.34:
        return
    q = dt / 0.34
    swieci(st, x, y, (420 - 200 * q) * sk, p + 0.004, alpha=0.95 * (1 - q) ** 1.5, barwa=(1.0, 0.95, 0.86))
    kreski(st, t, t0, x, y, p + 0.005, r=92 * sk, ile=12, trwa=0.24, kolor=(255, 244, 214), gr=4.0 * sk)


def _gwiazdy(st, t, x0, y0, w, h, p, n=16):
    r = np.random.default_rng(77)
    for i in range(n):
        a = 0.25 + 0.75 * max(0.0, math.sin(t * r.uniform(1.6, 3.4) + r.uniform(0, 6.28)))
        swieci(st, x0 + w * r.uniform(0.03, 0.97), y0 + h * r.uniform(0.04, 0.82), 34 * w / 1880 * r.uniform(0.8, 1.6) + 10, p + 0.0002, alpha=0.6 * a, barwa=(1.0, 0.95, 0.82))


# ------------------------------------------------------------------------------------------------ A: samo płótno
def cz_d_sekret():
    v, f = sl("d_sekret", "villain"), sl("d_sekret", "father")
    n = max(2, round((v - 0.1) / 0.62))
    ciosy = [0.0] + [round(v * i / n, 3) for i in range(1, n)]    # zderzenia mieczy w równych odstępach aż do słowa „villain”
    return dict(ciosy=ciosy, spycha=v + 0.05, opuszcza=f - 0.30, dlon=f + 0.02)


def s_d_sekret(st, w, t, T):
    cz = cz_d_sekret()
    ci, sp, op, dl = cz["ciosy"], cz["spycha"], cz["opuszcza"], cz["dlon"]
    wstrz = [(x, 5 + 2 * (i % 2)) for i, x in enumerate(ci)] + [(sp, 16)]
    q_dl = A.gladko(A.okno(t, dl, dl + 0.5))
    kadr(st, t, T, "PO", na=(642 + 6 * q_dl, 352 - 10 * q_dl), ruch_="stoi", pf=P_LALKI, seed=5, drift=0.5, mnoznik=1.10 + 0.06 * A.okno(t, 0, sp) + 0.16 * A.gladko(A.okno(t, dl - 0.05, dl + 0.45)), wstrzas=wstrz)
    p = P_LALKI
    tlo(st, _plotno(), x0=-300, y0=-140, p=p - 0.02)
    klad(st, "księżyc", _ksiezyc(), 668 - 5 * t, 196, p - 0.016, w=230, anchor=(0.5, 0.5), cien=(6, 8, 14, 0.25), rim=0)
    _gwiazdy(st, t, -300, -140, 1880, 1000, p - 0.018)
    # zamach między zderzeniami: 1 w chwili uderzenia, 0 w połowie drogi
    chw = ci + [sp]
    nast = next((x for x in chw if x > t), None)
    pop = max((x for x in chw if x <= t), default=0.0)
    if nast is not None:
        u_ = (t - pop) / max(0.05, nast - pop)
        z = abs(math.cos(math.pi * u_)) ** 0.8      # blisko → zamach → blisko
        i = chw.index(pop)
    else:
        z, i = 1.0 - A.gladko(A.okno(t, sp + 0.06, sp + 0.42)), len(chw)
    zn = 1 if i % 2 == 0 else -1                      # raz górą, raz dołem
    opad = A.gladko(A.okno(t, op, op + 0.34))
    pch = A.okno(t, sp, sp + 0.30)
    pch = 1 - (1 - pch) ** 3
    xz = 330 + 10 * math.sin(t * 3.1) + 74 * pch
    xb = 905 + 8 * math.sin(t * 3.7 + 1) + 74 * pch + 16 * A.gladko(A.okno(t, dl, dl + 0.4))
    # ręce i ostrza
    zam = (1 - z) * zn * (1 - opad)
    zr = -30 - 22 * zam + 66 * opad
    zm = -40 - 52 * zam + 122 * opad
    br = 208 + 22 * zam - 60 * opad
    bm = 222 + 46 * zam - 118 * opad
    dl_k = A.gladko(A.okno(t, dl - 0.04, dl + 0.34))
    zly(st, xz, 664, p, 1.10, rot=4 + 5 * z * (1 - opad) - 3 * opad + 1.2 * math.sin(t * 2.2), reka=zr, miecz=zm, druga=(70 - 84 * dl_k) if dl_k > 0 else None, fala=1.6 * math.sin(t * 5.2),
        blask=1.0 - 0.45 * opad)
    bohater(st, xb, 668, p + 0.004, 1.02, rot=-4 - 4 * z * (1 - opad) + 9 * A.puls(t, sp, 0.05, 0.05, 0.4) + 6 * dl_k, reka=br, miecz=bm, krok=10 + 9 * pch * (1 - A.okno(t, sp + 0.3, sp + 0.6)), blask=1.0 - 0.5 * opad)
    for k_, x in enumerate(chw):
        _iskry(st, t, x, (xz + xb) / 2 + 4, 262 + (26 if k_ % 2 else -8), p + 0.006, 1.0 if x != sp else 1.5)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.0, 1.0, 1.03), dim=1.07, reflektor=(620, 340, p, 900, 0.35))


# ------------------------------------------------------------------------------------------------ B: cała scena
def _scena(st, t):
    with uk(st, t).obiekt("kurtyna", "dekoracja", rzad="sciana", p=P_TYL):
        st.put(KL.spr("kurtyna", kurtyna(), rim=0, crop=False, pad=0), CX, 250, P_TYL, w=2300, anchor=(0.5, 0.5), shadow=None)
    klad(st, "płótno", _plotno(), CX, EK_Y, P_EK, w=EK_W, rodzaj="dekoracja", rzad="przy_scianie", anchor=(0.5, 0.0), cien=(14, 18, 22, 0.55), rim=0)
    klad(st, "listwa", _rama(), CX, EK_Y + 12, P_EK + 0.002, w=EK_W + 60, rodzaj="dekoracja", rzad="przy_scianie", anchor=(0.5, 0.5), cien=(4, 6, 6, 0.4))
    klad(st, "księżyc", _ksiezyc(), CX - 262, EK_Y + 104, P_EK + 0.001, w=124, rodzaj="dekoracja", rzad="przy_scianie", anchor=(0.5, 0.5), cien=(3, 4, 7, 0.25), rim=0)
    _gwiazdy(st, t, CX - EK_W / 2, EK_Y, EK_W, EK_H, P_EK, n=12)
    swieci(st, CX, 330, 1500, P_EK - 0.002, alpha=0.20, barwa=(0.55, 0.70, 1.0))
    with uk(st, t).obiekt("deski", "dekoracja", rzad="podloga", p=P_DESKI):
        st.put(KL.spr("deski", deski(), rim=0, crop=False, pad=0), CX, 566, P_DESKI, w=2400, anchor=(0.5, 0.0), sy=1.4, shadow=None)


L_H, L_Y = 424, STOPY + 6
LX = CX


def _lucas(st, t, reka_l, reka_p, mina, flip=1.0, lean=0.0, kiwa=0.0, hop=0.0, mowi=None, dol=0.0):
    """Lucas przed płótnem; dłonie są w podanych punktach, a patyki wychodzą z nich do kukiełek."""
    return uk(st, t).lalka("Lucas", "lucas75", LX, L_H, y=L_Y + dol, flip=flip, lean=lean, kiwa=kiwa, hop=hop, wejscie=False, mina=mina, mowi=mowi,
                           przod=blisko(lambda s_: reka_p if flip > 0 else reka_l), tyl=blisko(lambda s_: reka_l if flip > 0 else reka_p, "tyl"), shadow=(26, 6, 14, 0.4))


def _kij(st, nazwa, dlon, cel):
    """Patyk od dłoni do spodu kukiełki."""
    dx, dy = cel[0] - dlon[0], cel[1] - dlon[1]
    L = math.hypot(dx, dy) + 46
    kat = math.degrees(math.atan2(dx, -dy))
    ux, uy = dx / max(1.0, L - 46), dy / max(1.0, L - 46)
    klad(st, nazwa, _patyk(), dlon[0] - 24 * ux, dlon[1] - 24 * uy, P_LALKI + 0.0022, h=L, w=None, anchor=(0.5, 1.0), rot=kat, cien=(3, 5, 5, 0.4))


def cz_d_calosc():
    c, s = sl("d_calosc", "whole"), sl("d_calosc", "start")
    n = 3
    return dict(odjazd=(0.0, 0.62), macha=[c - 0.05 + (s - 0.25 - c) * i / n for i in range(n)], klania=s + 0.02)


def s_d_calosc(st, w, t, T):
    cz = cz_d_calosc()
    ma, kl = cz["macha"], cz["klania"]
    od = 1.0 - (1.0 - A.okno(t, *cz["odjazd"])) ** 3
    kadr(st, t, T, "PO", na=(640, 236 + 144 * od), ruch_="stoi", pf=P_LALKI, seed=6, drift=0.5, mnoznik=2.10 - 0.98 * od + 0.05 * A.okno(t, 0.6, T), wstrzas=[(x + 0.05, 3) for x in ma])
    _scena(st, t)
    # machanie: kukiełki zderzają się przy każdym słowie
    zb = max((A.puls(t, x - 0.12, 0.14, 0.04, 0.26) for x in ma), default=0.0)
    n = sum(t > x + 0.1 for x in ma)
    zn = 1 if n % 2 == 0 else -1
    uk_ = A.gladko(A.okno(t, kl, kl + 0.30)) * (1 - 0.75 * A.gladko(A.okno(t, kl + 0.62, kl + 1.0)))
    bu = math.sin(t * 5.4)
    zx, zy_ = 470 + 58 * zb + 5 * bu, 432 - 16 * zb * zn + 20 * uk_
    bx, by = 812 - 58 * zb + 5 * math.sin(t * 5.4 + 1.3), 434 + 16 * zb * zn + 20 * uk_
    zly(st, zx, zy_, P_KUK, 0.56, rot=2 + 9 * zb + 4 * bu + 14 * uk_, reka=-30 - 20 * zb * zn + 40 * uk_, miecz=-39 - 20 * zb * zn + 60 * uk_)
    bohater(st, bx, by, P_KUK + 0.002, 0.54, rot=-3 - 9 * zb - 4 * bu - 14 * uk_, reka=208 + 20 * zb * zn - 40 * uk_, miecz=230 + 24 * zb * zn - 60 * uk_, krok=6 + 8 * zb)
    for x in ma:
        _iskry(st, t, x + 0.03, 640, 286, P_KUK + 0.006, 0.6)
    dy_ = 230 * (1 - A.ruch(A.okno(t, 0.08, 0.50), 0.0, 0.08))   # Lucas wyskakuje zza dolnej krawędzi kadru
    dl_l, dl_p = (524 + 26 * zb + 22 * uk_, 474 + dy_ - 8 * zb * zn + 14 * uk_), (758 - 26 * zb, 474 + dy_ + 8 * zb * zn + 14 * uk_)
    s = _lucas(st, t, dl_l, dl_p, [(0.0, "zlosc"), (0.55, "radosc")], lean=2.0 * bu * (1 - uk_) + 8 * uk_, kiwa=4 * bu * (1 - uk_) + 13 * uk_, dol=230 * (1 - A.ruch(A.okno(t, 0.08, 0.50), 0.0, 0.08)))
    _kij(st, "patyk złoczyńcy", s["tyl"]["dlon"], (zx, zy_ - 6))
    _kij(st, "patyk bohatera", s["przod"]["dlon"], (bx, by - 10))
    podpis(st, t, "GEORGE LUCAS", 876, 556, t0=0.55, trwanie=max(1.4, T - 1.3))
    rampa(st)
    swieci(st, LX, 470, 620, P_LALKI + 0.01, alpha=0.16, barwa=(1.0, 0.88, 0.64), sy=1.2)
    swiatlo(st, w, t, barwa=(1.02, 1.0, 0.98), dim=1.08)


def cz_d_inny():
    f, e = sl("d_inny", "father"), sl("d_inny", "somebody")
    return dict(tabliczka=0.10, schodzi=(0.05, 0.55), duch=f - 0.04, wzrusza=e + 0.05, patrzy=e + 0.62)


def s_d_inny(st, w, t, T):
    cz = cz_d_inny()
    du, wz, pa = cz["duch"], cz["wzrusza"], cz["patrzy"]
    q = A.gladko(A.okno(t, du - 0.08, du + 0.30))
    kadr(st, t, T, "PO", na=(640 + 44 * q, 380 - 14 * q), ruch_="stoi", pf=P_LALKI, seed=7, drift=0.5, mnoznik=1.12 + 0.03 * A.okno(t, 0, du) + 0.07 * q, wstrzas=[(0.42, 5), (du + 0.04, 9)])
    _scena(st, t)
    sch = A.okno(t, *cz["schodzi"]) ** 1.6
    bu = math.sin(t * 3.2)
    wzr = A.puls(t, wz, 0.16, 0.34, 0.30)
    ode = A.gladko(A.okno(t, 0.0, 0.55))
    zx, zy_ = 470 - 74 * ode + 3 * bu, 434 - 12 * wzr
    zly(st, zx, zy_, P_KUK, 0.56, rot=1.5 * bu - 5 * q + 5 * wzr, reka=-30 + 78 * A.gladko(A.okno(t, 0.02, 0.30)) - 74 * wzr, miecz=None, druga=(120 + 74 * wzr) if wzr > 0.02 else None)
    if sch < 1:
        bohater(st, 812, 434 + 330 * sch, P_KUK + 0.002, 0.54, rot=16 * sch, reka=170, miecz=140, krok=4, blask=1 - sch)
    if t < 0.62:   # złoczyńca wypuszcza miecz: scenariusz jest starszy niż ta scena
        q_ = A.okno(t, 0.10, 0.60)
        _miecz(st, "czerwony miecz", CZERWONE, zx + 78 + 60 * q_, 268 + 470 * q_ ** 1.8, -50 + 150 * q_, P_KUK, 0.56, 1 - 0.6 * q_)
    # tabliczka z rokiem spada na sznurkach
    k = A.okno(t, cz["tabliczka"], cz["tabliczka"] + 0.32)
    if k > 0:
        yy = -90 + (150 + 90) * (k ** 2) - 12 * math.sin(math.pi * A.okno(t, 0.42, 0.62))
        kol = 2.2 * math.sin(t * 6) * math.exp(-1.5 * max(0, t - 0.42))
        for dx in (-104, 104):
            st.line([(640 + dx, -200), (640 + dx, yy - 30)], P_EK + 0.010, width=3, color=(226, 214, 186), alpha=0.9)
        klad(st, "FIRST SCRIPT 1978", tabliczka("FIRST SCRIPT · 1978", 560, 100, maszyna=True, seed=2620), 640, yy, P_EK + 0.012, w=318, anchor=(0.5, 0.5), rot=kol, cien=(6, 8, 8, 0.45), napis="FIRST SCRIPT · 1978" if t > 0.5 else None)
    # duch na sprężynie
    dt = t - du
    if dt > 0:
        h_ = 1.0 - math.exp(-6.5 * dt) * math.cos(dt * 17)
        rot = 7 * math.sin(dt * 9) * math.exp(-2.2 * dt) + 2.0 * math.sin(t * 2.4)
        gx, gy = 884 + 10 * math.sin(dt * 8) * math.exp(-2 * dt), 560 - 150 * h_
        swieci(st, gx, gy - 90, 460, P_KUK - 0.002, alpha=0.38 * min(1, dt / 0.2), barwa=(0.74, 0.88, 1.0))
        klad(st, "sprężynka", _sprezynka(), 884, 574, P_KUK + 0.001, w=46, h=None, anchor=(0.5, 1.0), sy=max(0.08, 0.98 * h_), cien=(4, 5, 5, 0.35))
        klad(st, "duch", _duch(), gx, gy, P_KUK + 0.003, w=172, anchor=(0.5, 0.94), rot=rot, cien=(8, 9, 14, 0.32), alpha=0.95)
        klad(st, "FATHER", tabliczka("FATHER", 300, 96, maszyna=True, seed=2621), gx + 2, gy - 116, P_KUK + 0.005, w=204, anchor=(0.5, 0.5), rot=rot - 5, cien=(5, 7, 7, 0.45), napis="FATHER" if 0.3 < dt < wz - du + 0.4 or dt > 1.2 else None)
        kreski(st, t, du + 0.05, 884, 330, P_KUK + 0.006, r=170, ile=13, trwa=0.24)
    # Lucas: patrzy na tabliczkę, na ducha, na złoczyńcę i znowu na ducha
    na_zlego = A.okno(t, wz - 0.10, wz + 0.04) * (1 - A.okno(t, pa, pa + 0.14))
    fl = 1.0 - 2.0 * na_zlego
    fl = math.copysign(max(0.06, abs(fl)), fl)
    zas = A.puls(t, du + 0.05, 0.08, 0.10, 0.5)
    dl_l = (520 - 14 * ode, 474)
    wolna = (742 + 12 * zas, 486 - 40 * zas) if fl > 0 else (742, 500)
    s = _lucas(st, t, dl_l, wolna, [(0.0, "radosc"), (0.45, "zdziwienie"), (du + 0.06, "strach"), (wz, "zdziwienie")], flip=fl, lean=-8 * zas, kiwa=-9 * (1 - A.okno(t, 0.9, 1.3)) * A.okno(t, 0.2, 0.45) - 4 * zas)
    _kij(st, "patyk złoczyńcy", s["tyl" if fl > 0 else "przod"]["dlon"], (zx, zy_ - 6))
    rampa(st)
    swieci(st, LX, 470, 620, P_LALKI + 0.01, alpha=0.16, barwa=(1.0, 0.88, 0.64), sy=1.2)
    swiatlo(st, w, t, barwa=(1.02, 1.0, 0.98), dim=1.08)
