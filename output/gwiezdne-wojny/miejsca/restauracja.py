"""Restauracja w Nowym Jorku (`restauracja`): zielona boazeria, nad nią ściana cudzych rysunków, stoliki, świece.

Wariant A — jeden stolik z przodu, sala w głębi, wieczór 1971 (`flash_wlasny`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, RECE, POD_Y, STOPY, TLO, Image, math, np

ZIEL, OBRUS, BURG, SWIECA = (44, 82, 62), (244, 239, 228), (128, 40, 52), (240, 185, 90)
ST_X, ST_Y, ST_W, P_ST = 620, 506, 560, P_BLAT  # blat stolika: środek, górna krawędź, szerokość, plan


@KL.klocek
def _sciana_r(w=2300, h=1000, seed=601):
    """Boazeria, a nad nią kartki z rysunkami: twarze, koty, dachy, statki rzeczne, kwiaty — cudze kreski bez znanych postaci."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (212, 188, 146), TLO), (KL.R(0, 610, w, h), ZIEL, dict(TLO, edge=1)), (KL.R(-4, 596, w + 4, 620), KL.sh(ZIEL, 1.5), GL2)]
                  + [(KL.R(x, 650, x + 150, 880), KL.sh(ZIEL, 1.2), GL2) for x in range(-20, w, 178)], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        ink = (58, 46, 44, 235)
        n = 0
        for y0 in (206, 336, 466):
            x = -20 + int(r.integers(0, 40))
            while x < w:
                b, a = int(r.integers(78, 128)), int(r.integers(96, 118))
                kol = [(248, 242, 224), (240, 226, 196), (232, 236, 228), (246, 232, 214)][n % 4]
                d.rectangle([x + 3, y0 + 4, x + b + 3, y0 + a + 4], fill=(70, 50, 36, 90))
                d.rectangle([x, y0, x + b, y0 + a], fill=kol + (255,), outline=(196, 172, 134, 255))
                cx, cy, q = x + b / 2, y0 + a / 2, n % 7
                if q == 0:
                    d.ellipse([cx - 24, cy - 30, cx + 24, cy + 26], outline=ink, width=3)
                    d.arc([cx - 13, cy - 8, cx + 13, cy + 16], 20, 160, fill=ink, width=3)
                    d.ellipse([cx - 12, cy - 12, cx - 7, cy - 6], fill=ink)
                    d.ellipse([cx + 7, cy - 12, cx + 12, cy - 6], fill=ink)
                elif q == 1:
                    d.polygon([(cx - 26, cy + 26), (cx - 26, cy - 8), (cx, cy - 30), (cx + 26, cy - 8), (cx + 26, cy + 26)], outline=ink, width=3)
                    d.rectangle([cx - 7, cy + 4, cx + 7, cy + 26], outline=ink, width=3)
                elif q == 2:
                    d.arc([cx - 28, cy - 4, cx + 28, cy + 34], 0, 180, fill=ink, width=3)
                    d.line([(cx - 30, cy + 14), (cx + 30, cy + 14)], fill=ink, width=3)
                    d.polygon([(cx - 2, cy + 8), (cx - 2, cy - 32), (cx + 24, cy + 8)], outline=ink, width=3)
                elif q == 3:
                    for k in range(6):
                        t_ = math.radians(k * 60)
                        d.ellipse([cx + 15 * math.cos(t_) - 9, cy - 12 + 15 * math.sin(t_) - 9, cx + 15 * math.cos(t_) + 9, cy - 12 + 15 * math.sin(t_) + 9], outline=(176, 62, 54, 235), width=3)
                    d.line([(cx, cy + 4), (cx + 4, cy + 38)], fill=(74, 116, 72, 235), width=3)
                elif q == 4:
                    d.ellipse([cx - 17, cy - 26, cx + 17, cy + 4], outline=ink, width=3)
                    d.polygon([(cx - 17, cy - 16), (cx - 13, cy - 36), (cx - 4, cy - 25)], outline=ink, width=3)
                    d.polygon([(cx + 17, cy - 16), (cx + 13, cy - 36), (cx + 4, cy - 25)], outline=ink, width=3)
                    d.arc([cx - 24, cy, cx + 24, cy + 44], 180, 360, fill=ink, width=3)
                elif q == 5:
                    d.line([(cx - 34, cy + 20), (cx - 12, cy - 22), (cx + 4, cy + 8), (cx + 16, cy - 14), (cx + 36, cy + 20)], fill=(64, 92, 130, 235), width=3)
                    d.ellipse([cx + 12, cy - 38, cx + 28, cy - 22], outline=(196, 140, 50, 235), width=3)
                else:
                    for k in range(4):
                        d.arc([cx - 30 + 6 * k, cy - 26 + 5 * k, cx + 30 - 6 * k, cy + 26 - 5 * k], 30 * k, 300 + 20 * k, fill=(130, 66, 110, 235), width=3)
                d.ellipse([cx - 4, y0 + 3, cx + 4, y0 + 11], fill=(190, 58, 50, 255))
                x += b + int(r.integers(10, 26))
                n += 1
    return KL.warstwa(im, rys)


@KL.klocek
def _obrus(w=ST_W, h=230, seed=603):
    """Obrus na stole: płaszczyzna blatu z góry i zwis w fałdach."""
    dol = [(w - 10 - i * (w - 20) / 26, h - 16 + 9 * math.sin(i * 1.4)) for i in range(27)]
    im = KL.sklej(w, h, [(KL.P([(6, 84), (w - 6, 84)] + dol), KL.sh(OBRUS, 0.93), dict(kind="gladki", edge=2)), (KL.P([(58, 4), (w - 58, 4), (w - 4, 92), (4, 92)]), OBRUS, dict(kind="gladki", edge=2, contrast=0.5))], seed)
    a = np.asarray(im, np.float32).copy()
    x = np.arange(w, dtype=np.float32)
    fal = 0.90 + 0.10 * np.cos(x * 0.075 + 0.5 * np.sin(x * 0.02))
    a[94:, :, :3] *= fal[None, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


@KL.klocek
def _rysunek(ile=1.0, w=ST_W, h=92, seed=605):
    """Galaktyka z ołówka na obrusie: planety z pierścieniem, gwiazdy, spirala; ile — jaka część jest już narysowana."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = KL.ImageDraw.Draw(im)
    n, k1, k2, k3 = (52, 60, 92, 245), (44, 90, 140, 250), (186, 70, 52, 250), (206, 146, 44, 250)

    def el(cx, cy, r, kol, wd=3, od=0, do=360):
        d.arc([cx - r, cy - r * 0.52, cx + r, cy + r * 0.52], od, od + (do - od), fill=kol, width=wd)
    kroki = [lambda q: el(150, 46, 30, k1, 4, 0, 360 * q), lambda q: el(150, 47, 52, k1, 3, 0, 360 * q), lambda q: el(420, 34, 22, k2, 4, 0, 360 * q),
             lambda q: [el(290, 50, 8 + 9 * i, n, 3, 40 * i, 40 * i + 250 * q) for i in range(5)], lambda q: el(438, 66, 15, k3, 4, 0, 360 * q),
             lambda q: [d.line([(x - 6, y), (x + 6, y)], fill=k3, width=3) or d.line([(x, y - 5), (x, y + 5)], fill=k3, width=3) for x, y in ((80, 28), (222, 22), (360, 74), (490, 36), (232, 78), (350, 18))[: int(6 * q + 0.5)]]]
    z = ile * len(kroki)
    for i, f in enumerate(kroki):
        if z > i:
            f(min(1.0, z - i))
    return im


@KL.klocek
def _kieliszek(w=44, seed=607, wino=True):
    h = int(w * 1.9)
    im = KL.sklej(w, h, [(KL.R(w * 0.45, h * 0.46, w * 0.55, h * 0.92), (214, 226, 226), GL), (KL.E(w / 2, h * 0.94, w * 0.36, h * 0.045), (214, 226, 226), GL), (KL.P([(w * 0.12, h * 0.04), (w * 0.88, h * 0.04), (w * 0.82, h * 0.34), (w * 0.5, h * 0.5), (w * 0.18, h * 0.34)]), (224, 234, 232), GL),
                         *([(KL.P([(w * 0.18, h * 0.18), (w * 0.82, h * 0.18), (w * 0.76, h * 0.34), (w * 0.5, h * 0.46), (w * 0.24, h * 0.34)]), (138, 34, 48), dict(kind="gladki"))] if wino else [])], seed)
    return im


@KL.klocek
def _talerz(w=128, seed=609):
    """Talerz makaronu z sosem (z boku)."""
    h = int(w * 0.42)
    im = KL.sklej(w, h, [(KL.E(w / 2, h * 0.70, w * 0.48, h * 0.24), (248, 246, 240), GL2), (KL.E(w / 2, h * 0.64, w * 0.36, h * 0.16), (226, 222, 212), GL), (KL.E(w / 2, h * 0.46, w * 0.27, h * 0.27), (236, 196, 112), GL), (KL.E(w / 2, h * 0.3, w * 0.15, h * 0.14), (178, 52, 40), GL)], seed)
    return KL.warstwa(im, lambda d: [d.arc([w * (0.26 + 0.05 * i), h * 0.24, w * (0.5 + 0.06 * i), h * 0.72], 190 + 10 * i, 350, fill=(196, 146, 66, 220), width=2) for i in range(5)])


@KL.klocek
def _swieczka(w=34, seed=611):
    h = 96
    return KL.sklej(w, h, [(KL.E(w / 2, h - 8, 15, 6), (176, 132, 62), GL), (KL.R(w / 2 - 7, 34, w / 2 + 7, h - 8), (246, 236, 208), GL)], seed)


@KL.klocek
def _plomien(seed=613):
    return KL.sklej(22, 40, [(KL.P([(11, 2), (19, 22), (15, 36), (7, 36), (3, 22)]), (252, 190, 74), dict(kind="gladki")), (KL.P([(11, 14), (15, 26), (11, 35), (7, 26)]), (255, 240, 180), dict(kind="gladki"))], seed)


@KL.klocek
def _stol_goly(w=ST_W, h=230, seed=615):
    """Blat bez obrusa: ciemne okrągłe drewno i noga."""
    return KL.sklej(w, h, [(KL.R(w / 2 - 22, 80, w / 2 + 22, h), KL.sh((110, 66, 42), 0.7), GL2), (KL.P([(58, 6), (w - 58, 6), (w - 8, 88), (w - 14, 104), (14, 104), (8, 88)]), (122, 74, 46), dict(kind="gladki", edge=2, contrast=1.0))], seed)


@KL.klocek
def _stolik_tla(w=230, h=170, seed=617):
    return KL.sklej(w, h, [(KL.P([(14, 24), (w - 14, 24), (w - 4, 118), (4, 118)]), KL.sh(OBRUS, 0.86), GL2), (KL.E(w / 2, 24, w * 0.46, 15), KL.sh(OBRUS, 0.96), GL), (KL.R(w / 2 - 7, 118, w / 2 + 7, h), (70, 46, 34), GL)], seed)


@KL.klocek
def _klosz_r(w=190, seed=619):
    h = 230
    return KL.sklej(w, h, [(KL.R(w / 2 - 2, 0, w / 2 + 2, h - 90), (40, 32, 30), GL), (KL.P([(w * 0.36, h - 92), (w * 0.64, h - 92), (w - 4, h - 14), (4, h - 14)]), BURG, dict(kind="gladki", edge=2, shade=-0.2)), (KL.R(8, h - 18, w - 8, h - 8), (250, 226, 160), GL)], seed)


def cz_flash_wlasny():
    c, si = sl("flash_wlasny", "Coppola"), sl("flash_wlasny", "simply")
    return dict(talerz=c - 0.18, szarp=si + 0.02, puste=si + 0.42, reka=si + 1.15)


def s_flash_wlasny(st, w, t, T):
    """Lucas rysuje galaktykę na obrusie, Coppola unosi talerz, kelner ściąga obrus razem z galaktyką."""
    cz = cz_flash_wlasny()
    tal, sz, pu = cz["talerz"], cz["szarp"], cz["puste"]
    kadr(st, t, T, "PO", na=(628 + 76 * A.gladko(A.okno(t, sz - 1.15, sz - 0.3)), 420), ruch_="stoi", pf=P_LALKI, seed=6, drift=0.5, mnoznik=1.24 + 0.12 * A.gladko(A.okno(t, 0, sz - 0.2)) - 0.12 * A.gladko(A.okno(t, sz - 0.15, sz + 0.3)), wejscie=(-60, 0, 0.5), wstrzas=[(sz, 7)])
    u = uk(st, t)
    tlo(st, _sciana_r())
    podloga(st, KL.podloga(2300, 200, "szachownica", (196, 180, 150), (70, 62, 60)), y=POD_Y)
    for i, (x, pp) in enumerate(((168, 0.70), (1112, 0.70), (1290, 0.72))):
        klad(st, f"stolik w głębi {i}", _stolik_tla(), x, 656, pp, w=210, rodzaj="mebel", rzad="przy_scianie", blur=None)
        klad(st, f"świeca w głębi {i}", _swieczka(), x, 520, pp + 0.001, w=22, rodzaj="dekoracja", blur=None)
        swieci(st, x, 440, 260, pp + 0.002, alpha=0.30 + 0.03 * math.sin(t * 11 + i), barwa=(1.0, 0.72, 0.36))
    for i, x in enumerate((236, 640, 1044)):
        klad(st, f"klosz {i}", _klosz_r(), x, 210, 0.72, w=150, rodzaj="dekoracja", rot=0.8 * math.sin(t + i), blur=None)
        swieci(st, x, 250, 420, 0.721, alpha=0.22, barwa=(1.0, 0.8, 0.46))
    # rakieta bez dzioba oparta o krzesło Lucasa
    siad = y_siedzi("lucas71", 372, 590)
    klad(st, "krzesło Lucasa", krzeslo_giete(), 330, 712, P_LALKI - 0.006, h=292, rodzaj="mebel", rzad="lalki")
    klad(st, "krzesło Coppoli", krzeslo_giete(), 930, 712, P_LALKI - 0.006, h=292, rodzaj="mebel", rzad="lalki", sx=-1.0)
    klad(st, "ucięta rakieta", rakieta(False), 214, 604, P_LALKI + 0.012, w=250, anchor=(0.5, 0.5), rot=-68, z=0.1)
    pion = -9 * A.puls(t, sz + 0.05, 0.08, 0.1, 0.3)
    # stół: obrus z rysunkiem albo goły blat
    sc = A.okno(t, sz, pu)
    p = P_ST
    with u.obiekt("stół", "mebel", rzad="przod", p=p):
        st.put(KL.spr("goły stół", _stol_goly(), crop=False, pad=0), ST_X, ST_Y - 4, p, w=ST_W, anchor=(0.5, 0.0), shadow=(8, 14, 12, 0.5), blur=0)
    ile = min(1.0, 0.24 + 0.76 * A.okno(t, 0.0, sz - 0.35))
    if sc < 1:
        e = sc ** 2.2
        ox, oy, oro, osy = ST_X + 760 * e, ST_Y - 8 - 30 * math.sin(math.pi * min(1, sc)), -5 * math.sin(math.pi * sc), 1.0 + 0.16 * math.sin(sc * 22) * sc
        pp = p + (0.0002 if sc == 0 else 0.0024)
        with u.obiekt("obrus", "rzecz", p=pp):
            st.put(KL.spr("obrus", _obrus(), crop=False, pad=0), ox, oy, pp, w=ST_W, anchor=(0.5, 0.0), rot=oro, sy=osy, shadow=(6, 10, 9, 0.4), blur=0)
            st.put(KL.spr(f"galaktyka {int(ile * 24)}", _rysunek(round(ile * 24) / 24), rim=0, crop=False, pad=0), ox, oy, pp, w=ST_W, anchor=(0.5, 0.0), rot=oro, sy=osy, shadow=None, z=0.02, blur=0)
    # rzeczy na stole stoją jak stały
    drg = 3.4 * math.sin((t - sz) * 34) * math.exp(-6 * (t - sz)) if t > sz else 0.0
    for i, (x, y) in enumerate(((470, 548), (742, 552))):
        klad(st, f"kieliszek {i + 1}", _kieliszek(), x, y, p + 0.0016, w=42, rot=drg * (1 if i else -1), z=0.1, cien=(4, 4, 4, 0.35))
    klad(st, "świeczka", _swieczka(), 606, 540, p + 0.0014, w=30, rot=drg * 0.5, cien=(4, 4, 4, 0.35))
    st.put(KL.spr("płomień", _plomien()), 606, 480, p + 0.0018, w=16, sy=1.0 + 0.10 * math.sin(t * 13), rot=4 * math.sin(t * 9) + (16 * A.puls(t, sz, 0.06, 0.2, 0.3)), shadow=None, blur=0)
    swieci(st, 606, 470, 480, p + 0.0019, alpha=0.30 + 0.03 * math.sin(t * 13), barwa=(1.0, 0.76, 0.4))
    # Lucas z lewej, rysuje; po szarpnięciu ołówek pisze po gołym drewnie
    gx = ST_X - 150 + 60 * math.sin(t * 5.2) + 30 * math.sin(t * 8.7)
    gy = ST_Y + 40 + 14 * math.sin(t * 7.3)
    if t > sz + 0.1:
        gx, gy = A.tor(t, (sz + 0.1, (gx, gy)), (sz + 0.5, (ST_X - 118, ST_Y + 46)))
        gy += 6 * abs(math.sin((t - sz) * 9)) * A.okno(t, cz["reka"], cz["reka"] + 0.2)
    mina = [(0, "radosc"), (sz + 0.06, "strach"), (sz + 0.6, "zdziwienie")]
    lu = u.lalka("Lucas", "lucas71", 376, 372, y=siad, flip=1.0, siedzi=True, lean=5 + pion * 0.4, rece=RECE, przod=blisko((gx - 26, gy - 2)), tyl=blisko((ST_X - 214, ST_Y + 52), "tyl"), lokiec=("dol", "dol"), mina=mina, wejscie=False, kiwa=8 - 10 * A.okno(t, sz, sz + 0.2))
    gx, gy = lu["przod"]["dlon"][0] + 26, lu["przod"]["dlon"][1] + 2  # ołówek zawsze w dłoni
    st.line([(gx - 28, gy - 4), (gx + 6, gy + 14)], p + 0.0012, width=6, color=(214, 150, 50), alpha=1.0, z=0.2)
    st.line([(gx + 6, gy + 14), (gx + 11, gy + 17)], p + 0.0012, width=4, color=(40, 34, 34), alpha=1.0, z=0.21)
    # Coppola z prawej unosi talerz
    un = A.ruch(A.okno(t, tal - 0.05, tal + 0.4), 0.05, 0.05)
    tx, ty = 830 - 6 * un, 556 - 116 * un + 3 * math.sin(t * 6) * un
    w_ustach = A.puls(t, tal + 1.0, 0.2, 0.6, 0.3)
    u.lalka("Coppola", "coppola", 904, 388, y=y_siedzi("coppola", 388, 590), flip=-1.0, siedzi=True, rece=RECE, lean=-pion * 0.3, przod=(tx + 34, ty - 14), tyl=A.siega((tx - 30, ty - 12), t, tal - 0.1, tal + 0.35, kat0=20, reka="tyl") if un <= 0 else blisko((tx - 20, ty - 8), "tyl"), mina=[(0, "neutral"), (tal, "radosc"), (sz + 0.08, "zdziwienie")],
                mowi=[(tal + 0.6, tal + 1.5)], wejscie=False, kiwa=6 * w_ustach)
    klad(st, "talerz makaronu", _talerz(), tx, ty, p + 0.0020, w=122, rot=4 * math.sin(t * 5) * un, z=0.1, cien=(4, 6 + 20 * un, 6 + 8 * un, 0.4))
    podpis(st, t, "FRANCIS FORD COPPOLA", 1010, 268, t0=tal - 0.2, trwanie=2.2)
    # kelner wchodzi z prawej tyłem do nas, łapie róg i szarpie
    kx = A.tor(t, (sz - 0.95, 1420), (sz - 0.18, 1096), (sz, 1090), (sz + 0.16, 1190), (sz + 0.7, 1262))
    if t > sz - 0.95:
        rog = (ST_X + ST_W / 2 - 4 + 760 * sc ** 2.2, ST_Y + 74 - 26 * math.sin(math.pi * sc))
        def chw(szk, dy=0):
            bx, by = szk["bark_przod"]
            dx, dy_ = rog[0] - bx, rog[1] + dy - by
            d, Lr = math.hypot(dx, dy_), sum(szk["L"]) - 2
            return bx + dx * min(1, Lr / d), by + dy_ * min(1, Lr / d)
        trz = t > sz - 0.24
        u.lalka("kelner", "kelner", kx, 402, flip=-1.0, y=STOPY, hop=7 if t < sz - 0.18 or t > sz + 0.2 else 0, lean=7 * A.puls(t, sz - 0.05, 0.08, 0.16, 0.3), przod=chw if trz else 40, tyl=24, mina=[(0, "neutral"), (sz + 0.2, "radosc")], wejscie=False, glebia=0.5)
    kreski(st, t, sz, 860, 540, p + 0.012, r=110, ile=10, trwa=0.2)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 0.97, 0.86), dim=1.02)
