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
