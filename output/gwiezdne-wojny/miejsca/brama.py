"""Aleja wytwórni (`brama`): bramy z okienkami portierów, każda następna większa; stiuk, palmy, ostre słońce.

Warianty w jednym pliku: A — bramy w szeregu, marsz w prawo, południe (`studia_nie`); B — jedna otwarta brama w głąb, późne
popołudnie (`lucas_wersja`, akt 6).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_LALKI, POD_Y, STOPY, TLO, Image, ImageDraw, math, np

NIEBO, STIUK, PALMA, SLONCE = (109, 180, 221), (232, 183, 156), (63, 125, 78), (255, 227, 154)
P_BR = 0.785  # plan bram: portier w okienku stoi za parapetem, Lucas idzie przed bramą


@KL.klocek
def _brama(w=520, h=640, napis_="", seed=901, kol=STIUK, okno=(286, 196, 178, 190), lewe=False):
    """Brama studia: dwa słupy, łuk z nazwą zwykłymi literami, w prawym słupie okienko portiera (wycięte). okno — x, y, w, h."""
    ox, oy, ow, oh = okno
    sl_x0, sl_x1 = ox - 34, ox + ow + 34
    parts = [(KL.R(8, 120, 84, h), kol, dict(kind="gladki", edge=2, shade=0.1)), (KL.R(sl_x0, 120, sl_x1, h), KL.sh(kol, 1.03), dict(kind="gladki", edge=2, shade=0.1)),
             (KL.R(0, 96, 92, 124), KL.sh(kol, 1.12), GL2), (KL.R(sl_x0 - 10, 96, sl_x1 + 10, 124), KL.sh(kol, 1.12), GL2), (KL.R(-2, h - 34, 92, h), KL.sh(kol, 0.7), GL), (KL.R(sl_x0 - 6, h - 34, sl_x1 + 6, h), KL.sh(kol, 0.7), GL),
             (KL.P([(0, 100), (0, 62), (w * 0.24, 20), (w * 0.5, 6), (w * 0.76, 20), (w, 62), (w, 100)]), KL.sh(kol, 0.94), dict(kind="gladki", edge=2)), (KL.R(ox - 14, oy - 14, ox + ow + 14, oy + oh + 14), KL.sh(kol, 0.62), GL2)]
    parts += [(KL.R(98 + i * (sl_x0 - 106) / 6, 210, 104 + i * (sl_x0 - 106) / 6, h - 8), (74, 78, 84), GL) for i in range(7)] + [(KL.R(92, 250, sl_x0, 260), (74, 78, 84), GL), (KL.R(92, h - 70, sl_x0, h - 60), (74, 78, 84), GL)]
    im = KL.sklej(w, h, parts, seed)
    if lewe:
        im, ox = im.transpose(Image.FLIP_LEFT_RIGHT), w - ox - ow
    if napis_:
        sz = 46
        while KL.font(sz, 800).getlength(napis_) > w * 0.8:
            sz -= 1
        KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 66), napis_, sz, (92, 46, 40), waga=800))
    return KL.wytnij(im, [(ox, oy, ox + ow, oy + oh)])


@KL.klocek
def _palma(h=620, seed=903):
    w = int(h * 0.62)
    r = np.random.default_rng(seed)
    cx, cy = w * 0.5, h * 0.24
    parts = [(KL.P([(cx - 7, cy), (cx + 7, cy), (cx + 16, h), (cx - 4, h)]), (150, 118, 88), GL2)]
    for i in range(11):
        a = math.pi * (1.02 + 0.96 * i / 10) + r.uniform(-0.1, 0.1)
        L = w * r.uniform(0.36, 0.47)
        ex, ey = cx + L * math.cos(a), cy + L * 0.62 * math.sin(a) + L * 0.36 * abs(math.cos(a))
        mx, my = (cx + ex) / 2, (cy + ey) / 2 - L * 0.24
        parts.append((KL.P([(cx, cy - 5), (mx, my - 12), (ex, ey), (mx, my + 13), (cx, cy + 5)]), KL.sh(PALMA, r.uniform(0.8, 1.2)), dict(kind="gladki", edge=1, rough=2.0)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: [d.line([(cx - 8, y), (cx + 12, y + 5)], fill=(116, 86, 62, 200), width=3) for y in range(int(cy + 24), h, 24)])


@KL.klocek
def _hale(w=2600, h=330, seed=905):
    """Hale zdjęciowe w głębi: beżowe pudła z półokrągłymi dachami i numerami."""
    r = np.random.default_rng(seed)
    parts, x, n = [], -20, []
    while x < w:
        b, a = r.uniform(220, 330), r.uniform(150, 230)
        k = KL.mix((236, 214, 184), NIEBO, r.uniform(0.18, 0.34))
        parts += [(KL.E(x + b / 2, h - a, b / 2, 46), KL.sh(k, 0.92), GL2), (KL.R(x, h - a, x + b, h), k, GL2), (KL.R(x + b * 0.3, h - 92, x + b * 0.7, h), KL.sh(k, 0.7), GL)]
        n.append((x + b / 2, h - a + 34))
        x += b + r.uniform(16, 60)
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: [KL.napis(d, q, str(i + 7), 40, (150, 122, 100), waga=800) for i, q in enumerate(n)])


@KL.klocek
def _asfalt(w=2600, h=190, seed=907):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (122, 122, 126), dict(TLO, contrast=1.0)), (KL.R(0, 0, w, 22), (222, 206, 180), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.polygon([(x, 92), (x + 120, 92), (x + 104, 106), (x - 18, 106)], fill=(244, 240, 226, 255)) for x in range(-40, w, 210)])


@KL.klocek
def _wnetrze_budki(w=260, h=260, seed=909):
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (88, 74, 66), TLO), (KL.R(20, 26, 90, 96), (214, 200, 160), GL), (KL.R(150, 40, 230, 60), (140, 60, 50), GL)], seed)


@KL.klocek
def _reczna_pieczec(w=74, seed=911, kol=(196, 40, 40)):
    """Mała pieczątka urzędnika (bokiem), guma na dole."""
    h = int(w * 1.15)
    return KL.sklej(w, h, [(KL.E(w / 2, h * 0.17, w * 0.2, h * 0.16), (112, 70, 44), GL), (KL.R(w * 0.42, h * 0.26, w * 0.58, h * 0.66), (112, 70, 44), GL), (KL.P([(w * 0.12, h * 0.64), (w * 0.88, h * 0.64), (w * 0.98, h * 0.88), (w * 0.02, h * 0.88)]), (134, 86, 54), GL2), (KL.R(w * 0.03, h * 0.88, w * 0.97, h - 1), kol, dict(kind="gladki"))], seed)


@KL.klocek
def _skrypt(ile=0, w=200, h=258, seed=913):
    """Maszynopis pod pachą: okładka bez czytelnej treści i kolejne odciski REJECTED."""
    im = maszynopis(w, h, "", 6, seed).copy()
    for i, (x, y, r_) in enumerate(((0.5, 0.33, -13), (0.52, 0.66, 9))[:ile]):
        o = odcisk(w=172, seed=7 + i, tlo=True).rotate(-r_, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(o, (int(w * x - o.size[0] / 2), int(h * y - o.size[1] / 2)))
    return im


BRAMY = ((400, 520, "UNITED ARTISTS"), (885, 580, "UNIVERSAL"), (1199, 700, ""))  # środek okienka, wysokość bramy, nazwa (trzecia ma okienko z lewej)
OKN = (286, 196, 178, 190)  # okienko na arkuszu bramy: x, y, w, h
RZ_URZ = ("przy_scianie", "za_meblem", 0.861)  # portier za ścianą bramy, przed wnętrzem budki


def aleja(st, t):
    """Niebo, hale, palmy, asfalt i trzy bramy, każda większa. Zwraca środki okienek i parapety."""
    tlo(st, KL.niebo(2600, 1100, "dzien", seed=915), x0=-700, y0=-420, p=0.30, w=2700)
    klad(st, "hale", _hale(), 760, 610, 0.50, w=2600, rodzaj="dekoracja", cien=None, blur=None)
    for i, (x, hh, pp) in enumerate(((210, 560, 0.62), (650, 640, 0.62), (1130, 600, 0.62), (1650, 660, 0.62))):
        klad(st, f"palma {i}", _palma(620, 903 + i), x, 626, pp, h=hh, rodzaj="dekoracja", rot=1.4 * math.sin(t * 1.1 + i), cien=(8, 10, 12, 0.25), blur=None)
    podloga(st, _asfalt(), y=POD_Y)
    wyn = []
    for i, (ox, hb, nz) in enumerate(BRAMY):
        w_, h_ = 520, 640
        okn = OKN
        k = hb / h_
        x0 = ox - ((okn[0] + okn[2] / 2) if i < 2 else (w_ - okn[0] - okn[2] / 2)) * k
        y0 = 668 - hb
        klad(st, f"budka {i}", _wnetrze_budki(), ox, y0 + (okn[1] + okn[3] / 2) * k, P_BR - 0.012, w=okn[3] * k + 30, rodzaj="dekoracja", rzad="przy_scianie", anchor=(0.5, 0.5), cien=None, blur=None)
        klad(st, f"brama {i + 1}", _brama(w_, h_, nz, 901 + i, lewe=i == 2), x0, 668, P_BR, w=w_ * k, rodzaj="dekoracja", rzad="przy_scianie", anchor=(0.0, 1.0), blur=0, cien=(12, 10, 14, 0.35))
        wyn.append((ox, y0 + (okn[1] + okn[3]) * k, k))
    return wyn


def cz_studia_nie():
    dn, un, kon = sl("studia_nie", "down"), sl("studia_nie", "Universal"), koniec_kw("studia_nie")
    return dict(stemple=[dn + 0.02, un + 0.12], kapelusz=max(kon + 0.12, un + 0.85))


def s_studia_nie(st, w, t, T):
    """Lucas idzie wzdłuż bram; z okienek wychylają się urzędnicy: REJECTED, REJECTED, a trzeci z rozpędu stempluje kapelusz."""
    cz = cz_studia_nie()
    s1, s2, s3 = *cz["stemple"], cz["kapelusz"]
    postoj = [BRAMY[0][0] - 150, BRAMY[1][0] - 152, BRAMY[2][0] - 104]
    x = A.tor(t, (-0.5, 20), (s1 - 0.12, postoj[0]), (s1 + 0.24, postoj[0] + 8), (s2 - 0.12, postoj[1]), (s2 + 0.24, postoj[1] + 8), (s3 - 0.10, postoj[2]))
    idzie = t < s1 - 0.12 or s1 + 0.2 < t < s2 - 0.12 or s2 + 0.2 < t < s3 - 0.1
    cam = A.tor(t, (0, 340), (s1, 366), (s2, 850), (s3, 1180), (T, 1192))
    kadr(st, t, T, "PO", na=(cam, 400 - 14 * A.okno(t, s2, s3)), ruch_="stoi", pf=P_LALKI, seed=13, drift=0.5, mnoznik=1.24 - 0.04 * A.gladko(A.okno(t, s2, s3)), wejscie=(-90, 0, 0.45), wstrzas=[(s1, 5), (s2, 6), (s3, 9)])
    okn = aleja(st, t)
    u = uk(st, t)
    if t > s1 + 0.3 and t < s1 + 0.5:
        u.napis("brama 1", (0.1, 0.05, 0.9, 0.15), "UNITED ARTISTS")
    if t > s2 + 0.25 and t < s2 + 0.45:
        u.napis("brama 2", (0.1, 0.05, 0.9, 0.15), "UNIVERSAL")
    H_ = 380
    ile = (t >= s1) + (t >= s2)
    hatst = t >= s3
    wgn = A.puls(t, s3, 0.05, 0.12, 0.35)
    # maszynopis niesiony przodem, okładką do widza
    szk = u.lalka("Lucas", "lucas71", x, H_, y=STOPY + 7 * wgn, flip=1.0, hop=8 if idzie else 0, lean=2.5 * idzie - 3 * sum(A.puls(t, s, 0.04, 0.04, 0.2) for s in (s1, s2)), przod=blisko(lambda s: s["korpus"](196, 428)), tyl=16 if idzie else 8,
                  mina=[(0, "radosc"), (s1 - 0.03, "strach"), (s1 + 0.45, "neutral"), (s2 - 0.03, "strach"), (s2 + 0.35, "zmeczenie"), (s3 - 0.02, "strach"), (s3 + 0.4, "zmeczenie")], wejscie=False, kiwa=10 * wgn)
    hx, hy = szk["przod"]["dlon"]
    sx_, sy_ = hx + 52, hy - 34
    klad(st, "maszynopis", _skrypt(ile), sx_, sy_, P_LALKI + 0.0006, w=122, anchor=(0.5, 0.5), rot=5 + 2 * math.sin(t * 9) * idzie, z=0.03)
    if s1 + 0.25 < t < s1 + 0.6 or t > s2 + 0.3:
        u.w_kadrze("maszynopis", "maszynopis ze stemplami w kadrze")
    kapelusz_na(st, t, szk, stempel_=hatst, dy=-9 * wgn)
    # urzędnicy: wychylają się z okienka, ręka ze stemplem
    for i, (sx0, key, (ox, par, k)) in enumerate(zip((s1, s2, s3), ("urzednik1", "urzednik2", "urzednik3"), okn)):
        if t < sx0 - 0.62:
            continue
        wych = A.ruch(A.okno(t, sx0 - 0.6, sx0 - 0.24), 0.0, 0.08)
        ch = A.okno(t, sx0 + 0.35, sx0 + 0.7)
        h_u = (282, 300, 330)[i]
        yb = y_siedzi(key, h_u, par + 44) + 236 * k * (1 - wych) + 236 * k * A.gladko(ch) * (i < 2)
        if i < 2 and ch >= 1:
            continue
        guma = (sx_ + (2 if i < 2 else 0), sy_ - 22 + 60 * (i == 1)) if i < 2 else (szk["punkt_g"](160, 56))

        gora = (ox - 50, par - 12) if i < 2 else (ox - 84, par - 122)
        if i == 2:  # po uderzeniu pieczątka cofa się wysoko, żeby odsłonić napis na kapeluszu
            od_ = A.gladko(A.okno(t, sx0 + 0.1, sx0 + 0.4))
            gora = (ox - 84 + 6 * od_, par - 122 - 44 * od_)
        wysuniete = wych > 0.55 and (ch < 0.35 or i == 2)  # ręce przed ścianą tylko, gdy tułów jest w okienku

        def reka(s, guma=guma, gora=gora, sx0=sx0):
            ud = A.okno(t, sx0 - 0.10, sx0) ** 1.4 * (1 - A.gladko(A.okno(t, sx0 + 0.1, sx0 + 0.34)))
            cel = (gora[0] + (guma[0] + 4 - gora[0]) * ud, gora[1] + (guma[1] - 52 - gora[1]) * ud)
            b = s["bark_przod"]
            d, L = math.hypot(cel[0] - b[0], cel[1] - b[1]), sum(s["L"]) - 2
            return b[0] + (cel[0] - b[0]) * min(1, L / d), b[1] + (cel[1] - b[1]) * min(1, L / d)
        s_ = u.lalka(f"urzędnik {i + 1}", key, ox + 44 + 16 * (i == 2) - 22 * wych, h_u, y=yb, flip=-1.0, siedzi=True, lean=-9 * wych * (1 - ch), przod=reka if wysuniete else 20, tyl=(lambda s, ox=ox, par=par: (ox + 58, par - 3)) if wysuniete and wych >= 0.98 and ch <= 0 else 12, rece=(P_LALKI + 0.0016 - (0.68 + 0.115 * 0.861)) if wysuniete else 0.0, rzad=RZ_URZ, mina=[(0, "neutral"), (sx0 - 0.1, "zlosc"), (sx0 + 0.3, "neutral")], wejscie=False, twarz_zakryta=t < sx0 - 0.2 or ch > 0 or i == 2 and t < sx0)
        if s_ and wysuniete:
            ax, ay = s_["przod"]["dlon"]
            klad(st, f"pieczęć {i + 1}", _reczna_pieczec(), ax - 4, ay + 52, P_LALKI + 0.0020, w=62, anchor=(0.5, 1.0), rot=0, z=0.06, cien=(4, 5, 5, 0.35))
        kreski(st, t, sx0, guma[0], guma[1], P_LALKI + 0.004, r=78, ile=10, trwa=0.18)
    podpis(st, t, "1973", -40, 236, t0=-0.3, trwanie=1.5)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 1.01, 0.92), dim=1.12)


# =====================================================================================================================
# WARIANT B — JEDNA OTWARTA BRAMA W GŁĄB, PÓŹNE POPOŁUDNIE (lucas_wersja)
# =====================================================================================================================
@KL.klocek
def _brama_b(w=640, h=520, seed=941):
    """Otwarta brama: dwa słupy z różowego stiuku i łuk bez nazwy, w środku pusto."""
    k = STIUK
    im = KL.sklej(w, h, [(KL.R(6, 96, 128, h - 3), k, dict(edge=3, shade=0.1)), (KL.R(w - 128, 96, w - 6, h - 3), k, dict(edge=3, shade=0.1)), (KL.P([(0, 100), (40, 40), (w / 2, 4), (w - 40, 40), (w, 100), (w, 150), (0, 150)]), KL.sh(k, 1.08), dict(edge=3)), (KL.R(20, 128, w - 20, 140), KL.sh(k, 0.78), GL)]
                  + [(KL.R(x, h - 40, x + 134, h - 3), KL.sh(k, 0.8), GL2) for x in (0, w - 134)], seed)
    return im


@KL.klocek
def _taczka(w=330, h=170, seed=943):
    """Zielona taczka z boku: koło z prawej, rączki z lewej."""
    k = (58, 116, 88)
    return KL.sklej(w, h, [(KL.L([(8, 44), (96, 70), (236, 118)], 9), (134, 92, 58), GL2), (KL.L([(112, 92), (98, h - 6)], 9), (96, 88, 90), GL2), (KL.E(262, 124, 40, 40), (54, 50, 56), dict(edge=2)), (KL.E(262, 124, 24, 24), (172, 162, 148), GL2), (KL.E(262, 124, 7, 7), (54, 50, 56), GL), (KL.P([(70, 34), (316, 34), (284, 100), (112, 100)]), k, dict(edge=3, shade=0.15)), (KL.R(62, 26, 322, 40), KL.sh(k, 1.2), GL2)], seed)


@KL.klocek
def _stos_m(w=276, h=430, seed=945):
    """Cały stos maszynopisu z boku: setki brzegów kartek jedna na drugiej."""
    r = np.random.default_rng(seed)
    k = (246, 238, 216)
    n = 44
    par = [(KL.R(3 + r.uniform(0, 7), 3 + (h - 8) * i / n, w - 3 - r.uniform(0, 7), 4 + (h - 8) * (i + 1) / n), KL.sh(k, r.uniform(0.84, 1.02)), dict(kind="gladki", edge=0, contrast=0.4)) for i in range(n)]
    im = KL.sklej(w, h, par, seed)
    return KL.warstwa(im, lambda d: [d.line([(6, i), (w - 6, i)], fill=(150, 136, 112, int(r.uniform(50, 130))), width=1) for i in range(0, h, 6)])


@KL.klocek
def _plaster_m(nr=0):
    """Plaster stosu: ta sama sterta, więc przed cięciem trzy plastry tworzą jedną całość."""
    im = _stos_m()
    return im.crop((92 * nr, 0, 92 * (nr + 1), im.size[1]))


@KL.klocek
def _pila(w=250, h=70, seed=947):
    """Piła ręczna: drewniana rączka z lewej, zęby u dołu."""
    im = KL.sklej(w, h, [(KL.P([(56, 10), (w - 4, 26), (w - 4, 44), (56, 60)]), (206, 214, 218), dict(edge=2, shade=0.15)), (KL.P([(4, 8), (60, 4), (66, 62), (14, 64)]), (164, 92, 50), dict(edge=2))], seed)

    def rys(d):
        d.ellipse([22, 22, 46, 48], fill=(70, 40, 28, 255))
        for x in range(64, w - 8, 9):
            y = 60 - (x - 56) * 16 / (w - 60)
            d.polygon([(x, y - 2), (x + 9, y - 3), (x + 4, y + 7)], fill=(150, 160, 166, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def _skrawek(i=0, w=16, seed=949):
    return KL.sklej(w, w, [(KL.P([(2, 3 + i), (w - 3, 2), (w - 2, w - 4 - i), (4, w - 2)]), (250, 244, 224), dict(kind="gladki", edge=0))], seed + i)


def cz_lucas_wersja():
    cu, mi = sl("lucas_wersja", "cut"), sl("lucas_wersja", "middle")
    return dict(staje=cu - 0.42, ciecie=(cu - 0.02, cu + 0.62), spada=cu + 1.22, rusza=mi - 0.10)


def s_lucas_wersja(st, w, t, T):
    """Lucas pcha taczkę z maszynopisem wyższym od palm, przecina stos piłą na trzy plastry i odjeżdża z samym środkowym."""
    cz = cz_lucas_wersja()
    sj, (c1, c2), sp, ru = cz["staje"], cz["ciecie"], cz["spada"], cz["rusza"]
    X0, X1 = 170, 470
    ch = A.chod(t, (-0.6, X0 - 190), (sj, X1), (c2 - 0.12, X1), (c2 + 0.06, X1 + 44), (sp + 0.1, X1 + 44), (ru - 0.05, X1), (T + 0.3, X1 + 560))
    x = ch["x"]
    odj = max(0.0, x - X1) if t > ru - 0.05 else 0.0
    # taczka jedzie z Lucasem, w czasie cięcia stoi
    if t < sj:
        tx = x + 238
    elif t > ru - 0.05:
        tx = X1 + 238 + odj
    else:
        tx = X1 + 238
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 470), (sj, 650), (ru, 676), (T, 806)), 404), ruch_="stoi", pf=P_LALKI, seed=51, drift=0.4, mnoznik=1.16 + 0.08 * A.gladko(A.okno(t, sj, c2)) - 0.06 * A.gladko(A.okno(t, ru, T)), wejscie=(-20, 0, 0.3), wstrzas=[(sp + 0.20, 6)])
    u = uk(st, t)
    tlo(st, KL.niebo(2600, 1100, "dzien", seed=955), x0=-700, y0=-420, p=0.30, w=2700)
    swieci(st, 1060, 250, 900, 0.32, alpha=0.14, barwa=(1.0, 0.80, 0.50))
    klad(st, "hale", _hale(), 760, 610, 0.50, w=2600, rodzaj="dekoracja", cien=None, blur=None)
    klad(st, "brama otwarta", _brama_b(), 760, 634, 0.63, w=760, rodzaj="dekoracja", rzad="podloga", cien=(16, 8, 14, 0.3), blur=None)
    for i, (px, hh, pp) in enumerate(((120, 330, 0.60), (420, 300, 0.58), (1060, 310, 0.58), (1330, 350, 0.62), (1640, 330, 0.60))):
        klad(st, f"palma {i}", _palma(620, 903 + i), px, 622, pp, h=hh, rodzaj="dekoracja", rot=1.4 * math.sin(t * 1.1 + i), cien=(8, 10, 12, 0.25), blur=None)
    podloga(st, _asfalt(), y=POD_Y)
    klad(st, "chodnik", KL.podloga(2300, 60, "kamien", (206, 178, 152)), 760, 660, 0.70, w=2300, rodzaj="dekoracja", rzad="podloga", blur=None, cien=None)
    # stos i cięcia
    DNO = 596
    jedzie = t < sj or t > ru
    trz = 2.0 * math.sin(t * 23) * jedzie
    q1, q2 = A.okno(t, c1, c1 + 0.46), A.okno(t, c2, c2 + 0.46)
    fala = 2.4 * math.sin(t * 7) * (t < sj) + 3.0 * math.exp(-4 * max(0, t - sj)) * math.sin((t - sj) * 14) * (t >= sj)
    PW = 92
    for nr in (0, 2, 1):
        xs = tx + 26 + (nr - 1) * PW
        yy, rot, p_ = DNO + trz, fala, P_LALKI - 0.0060
        if nr != 1 and t > (c1, 0, c2)[nr] + 0.46:
            t1 = (c1, 0, c2)[nr] + 0.46
            zn = -1 if nr == 0 else 1
            od_ = A.gladko(A.okno(t, t1, t1 + 0.2))
            xs += zn * 7 * od_
            f = A.okno(t, sp, sp + 0.2) ** 1.8
            xs = xs + zn * 46 * A.okno(t, sp, sp + 0.2)
            yy = DNO + (674 - DNO) * f - 7 * math.exp(-8 * max(0, t - sp - 0.2)) * abs(math.sin((t - sp - 0.2) * 16)) * (t > sp + 0.2)
            rot = zn * (1.4 * od_ + 2.6 * f + 1.4 * math.exp(-4 * max(0, t - sp - 0.2)) * math.sin((t - sp) * 15) * (t > sp + 0.2))
            if t > sp:
                p_ = P_LALKI - 0.0200
                xs = (X1 + 238 + 26 + zn * (PW + 7 + 46 * A.okno(t, sp, sp + 0.2)))
                yy = yy if t < sp + 0.2 else 674 - 7 * math.exp(-8 * (t - sp - 0.2)) * abs(math.sin((t - sp - 0.2) * 16))
        klad(st, f"plaster {nr}", _plaster_m(nr), xs, yy, p_, w=PW, rim=0, rot=rot if nr != 1 or t < c1 else fala + (1.6 * math.sin(t * 12) * (t > ru)), rodzaj="rzecz", blur=0, cien=(8, 8, 10, 0.35) if t > c1 + 0.46 or nr == 2 else None)
    for q, xg in ((q1, tx + 26 - PW / 2), (q2, tx + 26 + PW / 2)):
        if 0 < q and t < sp:
            st.line([(xg, DNO - 428 + trz), (xg, DNO - 428 + 428 * q + trz)], P_LALKI - 0.0056, width=5.0, color=(120, 100, 78), alpha=1.0)
    klad(st, "taczka", _taczka(), tx + 6, 706 + 0.4 * trz, P_LALKI - 0.0030, w=330, rodzaj="mebel", rzad="lalki", cien=(9, 9, 10, 0.4))
    if t < sj or t > ru:
        kurz(st, t, 0.05 if t < sj else ru + 0.1, tx + 60, 704, P_LALKI - 0.002, sila=0.7, ile=6, seed=51)
    # piła: schodzi po linii cięcia, dwa pociągnięcia
    tnie = c1 - 0.24 < t < c2 + 0.62
    if t < c2 - 0.08:
        gx, q = tx + 26 - PW / 2, q1
    else:
        gx, q = tx + 26 + PW / 2, q2
    gy = DNO - 300 + 230 * q
    ruch = 20 * math.sin(q * math.pi * 4)
    wyc = A.gladko(A.okno(t, c1 - 0.24, c1)) * (1 - A.gladko(A.okno(t, c2 + 0.46, c2 + 0.8)))

    def przod(s):
        a = (tx - 146, 706 - 118 + 0.4 * trz) if jedzie or t < sj + 0.1 else s["punkt"](232, 330)
        c = (gx - 104 + ruch, gy + 62)
        if t > ru - 0.35:
            k = A.gladko(A.okno(t, ru - 0.35, ru - 0.05))
            a = (a[0] + (tx - 146 - a[0]) * k, a[1] + (588 - a[1]) * k)
        return a[0] + (c[0] - a[0]) * wyc, a[1] + (c[1] - a[1]) * wyc

    def tyl(s):
        if jedzie:
            return tx - 140, 592 + 0.4 * trz
        if tnie:
            return gx - 78, gy + 118
        return tx - 140, 592
    L = u.lalka("Lucas", "lucas78", x, 392, y=STOPY, flip=1.0, hop=ch["hop"], lean=(9 if jedzie else 3) + 5 * math.sin(q * math.pi * 4) * (0 < q < 1) + 4 * wyc, przod=blisko(przod), tyl=blisko(tyl, "tyl"), mina=[(0, "zmeczenie"), (sj + 0.1, "zlosc"), (c2 + 0.5, "radosc")], wejscie=False, kiwa=-7 * A.okno(t, sj, sj + 0.2) * (1 - A.okno(t, c1, c1 + 0.2)) + 3 * math.sin(t * 5) * jedzie)
    if wyc > 0.05:
        hx, hy = L["przod"]["dlon"]
        klad(st, "piła", _pila(), hx - 8, hy + 4, L["p"] + 0.0030, w=214, anchor=(0.14, 0.5), rot=-34 - 60 * (1 - wyc), cien=(5, 8, 7, 0.4))
    r = np.random.default_rng(51)
    for i in range(26):  # skrawki papieru sypią się spod piły
        t0 = (c1, c2)[i % 2] + r.uniform(0.05, 0.44)
        dt = t - t0
        if 0 < dt < 0.7:
            g0 = tx + 26 + (-PW / 2 if i % 2 == 0 else PW / 2)
            y0_ = DNO - 380 + 330 * (t0 - (c1, c2)[i % 2]) / 0.46
            klad(st, f"skrawek {i}", _skrawek(i % 3), g0 + r.uniform(-130, 130) * dt, y0_ - 90 * dt + 520 * dt * dt, P_LALKI + 0.0050, w=9 + 5 * r.random(), anchor=(0.5, 0.5), rot=600 * dt + 50 * i, rodzaj="dekoracja", cien=None)
    for c in (c1, c2):
        kreski(st, t, c + 0.44, tx + 26 + (-PW / 2 if c == c1 else PW / 2), DNO - 10, P_LALKI + 0.006, r=70, ile=8, trwa=0.16)
    kurz(st, t, sp + 0.2, X1 + 130, 672, P_LALKI - 0.016, sila=1.0, ile=8, seed=52)
    kurz(st, t, sp + 0.2, X1 + 400, 672, P_LALKI - 0.016, sila=1.0, ile=8, seed=53)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.09, 1.0, 0.86), dim=1.10)
