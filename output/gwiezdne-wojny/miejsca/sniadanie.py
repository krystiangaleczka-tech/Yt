"""Zamknięta sala o świcie (`sniadanie`): wielkie okna, krzesła na stołach, jasny parkiet i jeden nakryty stolik (`d_sniadanie`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_LALKI, POD_Y, STOPY, TLO, Image, ImageDraw, math, np

PERLA, SZALWIA, SERWETA, SOK = (201, 204, 214), (79, 102, 83), (247, 245, 239), (240, 145, 58)
SX, BLAT, SW = 640, 508, 470  # stolik: środek, wierzch, szerokość
P_ST = P_LALKI + 0.004


@KL.klocek
def _sala(w=2300, h=1000, seed=3301):
    """Ściana w szałwii z wielkimi oknami; za szybami perłowy świt i sylwety palm."""
    r = np.random.default_rng(seed)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), SZALWIA, dict(TLO, contrast=0.7)), (KL.R(0, 836, w, h), KL.sh(SZALWIA, 0.74), dict(TLO, edge=2))], seed)
    for i, x in enumerate(range(60, w - 200, 372)):
        ok = KL.sklej(300, 620, [(KL.R(0, 0, 300, 620), PERLA, dict(TLO, contrast=0.4)), (KL.R(0, 330, 300, 620), KL.mix(PERLA, (246, 208, 190), 0.55), dict(TLO, contrast=0.4)), (KL.R(0, 440, 300, 620), KL.mix(PERLA, (250, 214, 170), 0.8), dict(TLO, contrast=0.4)),
                                  (KL.P([(0, 540), (90, 510), (210, 528), (300, 500), (300, 620), (0, 620)]), (142, 152, 156), GL2)]
                      + ([(KL.L([(140 + 20 * (i % 3), 560), (150 + 14 * (i % 3), 360)], 9), (112, 118, 122), GL)] + [(KL.L([(150 + 14 * (i % 3), 362), (150 + 14 * (i % 3) + 62 * math.cos(a), 362 + 34 * math.sin(a) + 10)], 9), (112, 124, 120), GL) for a in (-2.8, -2.2, -1.5, -0.9, -0.3, 0.2, 3.0)] if i % 2 == 0 else []), seed + i)
        im.alpha_composite(ok, (x, 196))
        ra = KL.sklej(324, 644, [(KL.R(2, 2, 16, 642), (232, 230, 222), GL2), (KL.R(308, 2, 322, 642), (232, 230, 222), GL2), (KL.R(2, 2, 322, 16), (232, 230, 222), GL2), (KL.R(2, 626, 322, 642), (232, 230, 222), GL2), (KL.R(157, 2, 167, 642), (232, 230, 222), GL2), (KL.R(2, 210, 322, 220), (232, 230, 222), GL2)], seed + 20 + i)
        im.alpha_composite(ra, (x - 12, 184))
    del r
    return im


@KL.klocek
def _stol_z_krzeslami(w=300, h=330, seed=3303):
    """Zamknięty stolik: krzesła do góry nogami na blacie."""
    b, k = (150, 112, 78), (112, 80, 58)
    par = [(KL.R(142, 176, 158, h - 10), b, GL2), (KL.E(150, h - 10, 60, 8), b, GL2)]
    for x, o in ((80, 1), (216, -1)):
        par += [(KL.L([(x - 26, 146), (x - 34, 10)], 8), k, GL2), (KL.L([(x + 26, 146), (x + 34, 10)], 8), k, GL2), (KL.L([(x - 14, 146), (x - 18, 30)], 6), KL.sh(k, 0.8), GL), (KL.L([(x + 14, 146), (x + 18, 30)], 6), KL.sh(k, 0.8), GL), (KL.R(x - 34, 138, x + 34, 154), (156, 62, 58), GL2)]
    par += [(KL.E(150, 172, 146, 16), KL.sh(b, 1.12), dict(edge=2))]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _stolik(w=SW, h=236, seed=3305):
    """Nakryty stolik: okrągły blat w skrócie i obrus w fałdach."""
    dol = [(w - 14 - i * (w - 28) / 26, h - 22 + 11 * math.sin(i * 1.3)) for i in range(27)]
    im = KL.sklej(w, h, [(KL.P([(6, 52), (w - 6, 52)] + dol), KL.sh(SERWETA, 0.92), dict(kind="gladki", edge=2)), (KL.E(w / 2, 52, w / 2 - 4, 48), SERWETA, dict(kind="gladki", edge=2, contrast=0.4))], seed)
    a = np.asarray(im, np.float32).copy()
    x = np.arange(w, dtype=np.float32)
    maska = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    maska[((xx - w / 2) / (w / 2 - 4)) ** 2 + ((yy - 52) / 48.0) ** 2 > 1] = 1
    a[..., :3] *= (1 - maska * (0.13 - 0.13 * np.cos(x * 0.08 + 0.6 * np.sin(x * 0.021)))[None, :])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


@KL.klocek
def _omlet(w=230, seed=3307):
    """Omlet większy od talerza: żółty półksiężyc, przypieczone smugi, szczypiorek."""
    h = 84
    im = KL.sklej(w, h, [(KL.P([(4, 56), (20, 26), (66, 8), (130, 4), (188, 14), (222, 40), (w - 3, 62), (196, 76), (120, 80), (40, 76)]), (246, 200, 84), dict(edge=3, shade=0.18)), (KL.P([(20, 58), (70, 44), (150, 42), (212, 58), (150, 68), (60, 70)]), (252, 218, 120), GL)], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for x0, y0, x1, y1 in ((44, 28, 96, 18), (112, 16, 164, 20), (150, 32, 202, 40), (62, 40, 110, 34)):
            d.line([(x0, y0), (x1, y1)], fill=(206, 142, 54, 210), width=6)
        for _ in range(26):
            x, y = r.uniform(30, w - 34), r.uniform(20, 66)
            d.line([(x, y), (x + r.uniform(-7, 7), y + r.uniform(-4, 4))], fill=(92, 136, 66, 255), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def _talerz_s(w=150, seed=3309):
    h = 50
    return KL.sklej(w, h, [(KL.E(w / 2, h / 2, w / 2 - 3, h / 2 - 4), (224, 228, 234), GL2), (KL.E(w / 2, h / 2 - 1, w * 0.34, h * 0.28), (240, 242, 246), GL)], seed)


@KL.klocek
def _jogurt(w=50, seed=3311):
    """Mały jogurt: kubeczek z niebieskim paskiem i łyżeczką."""
    h = 66
    return KL.sklej(w, h, [(KL.L([(30, 20), (44, 2)], 4), (176, 184, 190), GL), (KL.P([(6, 16), (w - 6, 16), (w - 12, h - 3), (12, h - 3)]), (250, 250, 248), dict(kind="gladki", edge=2)), (KL.P([(8, 32), (w - 8, 32), (w - 10, 46), (10, 46)]), (92, 142, 196), GL), (KL.E(w / 2, 17, w / 2 - 6, 5), (255, 252, 246), GL)], seed)


@KL.klocek
def _szklanka(w=36, seed=3313):
    h = 64
    return KL.sklej(w, h, [(KL.P([(3, 4), (w - 3, 4), (w - 7, h - 3), (7, h - 3)]), (226, 234, 236), GL2), (KL.P([(5, 16), (w - 5, 16), (w - 8, h - 6), (8, h - 6)]), SOK, dict(kind="gladki"))], seed)


@KL.klocek
def _serwetka(w=130, h=44, seed=3315):
    return KL.sklej(w, h, [(KL.P([(16, 5), (w - 6, 3), (w - 16, h - 5), (4, h - 4)]), (170, 194, 178), dict(kind="gladki", edge=2)), (KL.L([(20, 12), (w - 18, 10)], 3), (232, 238, 230), GL)], seed)


@KL.klocek
def _rog_umowy(w=210, h=62, seed=3317):
    """Umowa wsunięta pod serwetkę: nagłówek CONTRACT i linijki, w skrócie."""
    im = KL.sklej(w, h, [(KL.P([(14, 4), (w - 4, 4), (w - 14, h - 4), (3, h - 4)]), (252, 250, 244), dict(kind="gladki", edge=2))], seed)

    def rys(d):
        pisz(d, (82, 21), "CONTRACT", 24, (40, 44, 70))
        for i in range(3):
            d.line([(16 - 2 * i, 34 + 8 * i), (w - 40 - 14 * i, 34 + 8 * i)], fill=(146, 150, 168, 255), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def _widelec(w=92, seed=3319):
    h = 18
    return KL.sklej(w, h, [(KL.R(30, 7, w - 2, 11), (176, 184, 190), GL), (KL.R(18, 3, 32, 15), (176, 184, 190), GL), *[(KL.R(1, 3 + 5 * i, 20, 5 + 5 * i), (176, 184, 190), dict(kind="gladki")) for i in range(3)]], seed)


def cz_d_sniadanie():
    ig, br, ev, sa, ye = (sl("d_sniadanie", x) for x in ("Iger", "breakfast", "ever", "said", "yet"))
    return dict(stawia=0.34, rok=0.45, iger=ig, wysuwa=(br - 0.05, ev + 0.35), zakrywa=(sa - 0.02, sa + 0.40), je=ye + 0.1)


def s_d_sniadanie(st, w, t, T):
    """Kelner stawia przed Lucasem ogromny omlet; Iger znad małego jogurtu wysuwa spod serwetki róg umowy; Lucas przykrywa go omletem i je dalej."""
    cz = cz_d_sniadanie()
    sta, ig, (w0, w1), (z0, z1), je = cz["stawia"], cz["iger"], cz["wysuwa"], cz["zakrywa"], cz["je"]
    e = A.okno(t, 0.0, w0)
    e = e * e * (3 - 2 * e)
    b = A.gladko(A.okno(t, w0, w1))
    kadr(st, t, T, "PO", na=(600 + 40 * e, 392 + 26 * e + 18 * b), ruch_="stoi", pf=P_LALKI, seed=63, drift=0.4, mnoznik=1.06 + 0.16 * e + 0.18 * b, wejscie=(-30, 0, 0.3))
    u = uk(st, t)
    tlo(st, _sala())
    podloga(st, KL.podloga(2300, 200, "parkiet", (206, 178, 140)), y=POD_Y - 8)
    for i, (x, pp, k) in enumerate(((110, 0.70, 0.72), (330, 0.66, 0.60), (965, 0.66, 0.60), (1180, 0.70, 0.72))):
        klad(st, f"stolik z krzesłami {i}", _stol_z_krzeslami(), x, 600 + (44 if pp > 0.68 else 14), pp, w=300 * k, rodzaj="mebel", rzad="przy_scianie", cien=(5, 8, 10, 0.35))
    # smugi świtu
    swieci(st, 640, 300, 900, 0.72, alpha=0.20, barwa=(1.0, 0.92, 0.84), sy=0.7)
    # kelner za stolikiem: stawia talerz, kłania się i odchodzi w lewo
    KX = 496
    odch = A.chod(t, (0, KX), (sta + 0.42, KX), (sta + 1.9, -160))
    pol = A.gladko(A.okno(t, 0.0, sta))
    wr = A.gladko(A.okno(t, sta + 0.08, sta + 0.40))
    OMX, OMY = 526, BLAT - 4
    if t < sta + 1.9:
        u.lalka("kelner", "kelner", odch["x"], 400, y=STOPY - 44, rzad="za_meblem", flip=1.0 if t < sta + 0.42 else -1.0, hop=odch["hop"], lean=odch["lean"] + 6 * pol * (1 - wr), przod=blisko(lambda s: ((OMX - 34) * (1 - wr) + (s["punkt"](210, 330)[0]) * wr, (OMY - 60 + 40 * pol) * (1 - wr) + s["punkt"](210, 330)[1] * wr)), tyl=-14 * math.sin(t * 9) * (odch["hop"] > 0.5), rece=0.0230 if t < sta + 0.3 else 0.0002, mina="radosc", wejscie=False, kiwa=7 * pol * (1 - wr))
    # dwoje przy stoliku
    H = 392
    LX, IX = 356, 926
    ys = 596
    klad(st, "krzesło Lucasa", krzeslo_giete(), LX - 14, 716, P_LALKI - 0.004, w=120, rodzaj="mebel", rzad="lalki")
    klad(st, "krzesło Igera", krzeslo_giete(), IX + 14, 716, P_LALKI - 0.004, w=120, rodzaj="mebel", rzad="lalki", sx=-1)
    # omlet: stoi na talerzu, potem ląduje na umowie i Lucas je dalej
    UMX = 716 - 44 * A.ruch(A.okno(t, w0, w1), 0.03, 0.02)
    prz = A.gladko(A.okno(t, z0, z1))
    omx = OMX + (UMX - 26 - OMX) * prz
    omy = OMY - 6 + 10 * prz - 62 * math.sin(math.pi * prz)
    kes = [je - 0.30, je + 0.28]
    gryz = max(A.puls(t, q, 0.20, 0.04, 0.22) for q in kes) if t > z1 else 0.0
    kroi = 4 * math.sin(t * 15) * A.okno(t, sta + 0.5, sta + 0.8) * (1 - A.okno(t, w1 - 0.1, w1 + 0.1))

    def l_przod(s):
        a = (OMX - 22 + kroi * 2, OMY - 34)
        c = (omx - 60, omy - 44)
        u0 = (s["bark_przod"][0] + 48, s["bark_przod"][1] - 44)
        g = A.okno(t, z0 - 0.25, z0)
        x, y = a[0] + (c[0] - a[0]) * g, a[1] + (c[1] - a[1]) * g
        return x + (u0[0] - x) * gryz, y + (u0[1] - y) * gryz
    patrzy = A.gladko(A.okno(t, w1 - 0.2, w1 + 0.1))
    L = u.lalka("Lucas", "lucas12", LX, H, y=y_siedzi("lucas12", H, ys), siedzi=True, nogi=STOPY, flip=1.0, lean=3 + 7 * prz * (1 - A.okno(t, z1, z1 + 0.3)), przod=blisko(l_przod), tyl=blisko(lambda s: (s["bark_przod"][0] + 96, BLAT + 2), "tyl"), rece=0.0200, mina=[(0, "radosc"), (w1 - 0.1, "zdziwienie"), (z0 - 0.3, "neutral"), (z1, "radosc")], mowi=[(z0 + 0.36, z0 + 1.05)], wejscie=False, kiwa=5 * math.sin(t * 11) * (sta + 0.5 < t < w0) + 9 * patrzy * (1 - prz) + 4 * math.sin(t * 13) * (t > je))
    pcha = A.gladko(A.okno(t, w0 - 0.35, w0)) * (1 - A.gladko(A.okno(t, z1 + 0.05, z1 + 0.4)))
    lyz = A.puls(t, 1.0, 0.25, 0.05, 0.25)

    def i_przod(s):
        a = (842, BLAT - 30)
        g = (s["bark_przod"][0] - 46, s["bark_przod"][1] - 46)
        c = (UMX + 92, BLAT - 4)
        x, y = a[0] + (g[0] - a[0]) * lyz, a[1] + (g[1] - a[1]) * lyz
        return x + (c[0] - x) * pcha, y + (c[1] - y) * pcha
    u.lalka("Iger", "iger", IX, H, y=y_siedzi("iger", H, ys), siedzi=True, nogi=STOPY, flip=-1.0, lean=-6 * pcha, przod=blisko(i_przod), tyl=blisko(lambda s: (s["bark_przod"][0] - 70, BLAT + 6), "tyl"), rece=0.0200, mina=[(0, "neutral"), (ig + 0.1, "radosc"), (z1 - 0.1, "zdziwienie"), (z1 + 0.7, "neutral")], mowi=[(sl("d_sniadanie", "asked"), w1 + 0.3)], wejscie=False, kiwa=4 * math.sin(t * 6) * (ig < t < z0))
    # stolik i co na nim stoi
    klad(st, "nakryty stolik", _stolik(), SX, BLAT + 190, P_ST, w=SW, rodzaj="mebel", rzad="przod", cien=(0, 10, 14, 0.35))
    klad(st, "sok 1", _szklanka(), 668, BLAT - 34, P_ST + 0.0010, w=34, cien=(4, 5, 5, 0.35))
    klad(st, "sok 2", _szklanka(), 742, BLAT - 24, P_ST + 0.0010, w=34, cien=(4, 5, 5, 0.35))
    klad(st, "jogurt", _jogurt(), 800, BLAT + 10, P_ST + 0.0016, w=44, cien=(4, 5, 5, 0.35))
    klad(st, "umowa pod serwetką", _rog_umowy(), UMX + 40, BLAT + 32, P_ST + 0.0011, w=196, cien=(4, 5, 5, 0.35), alpha=A.okno(t, w0 - 0.02, w0 + 0.02)) if t > w0 - 0.02 else None
    klad(st, "serwetka", _serwetka(), 764 + 10 * b, BLAT + 32 + 2 * b, P_ST + 0.0014, w=124, rot=3 * b, cien=(4, 5, 5, 0.35))
    sp = 34 * (1 - pol)
    klad(st, "talerz", _talerz_s(), OMX, OMY + 22 - sp, P_ST + 0.0012, w=136, cien=(4, 5 + sp * 0.3, 6, 0.35))
    drg = 5 * math.exp(-6 * (t - sta)) * math.sin(28 * (t - sta)) if t > sta else 0.0
    klad(st, "omlet", _omlet(), omx, omy + 10 - sp + (4 if prz > 0.98 else 0), P_ST + (0.0160 if 0 < prz < 1 else 0.0018), w=206 - 8 * A.okno(t, je, je + 0.6), rot=drg + 16 * math.sin(math.pi * prz), sy=(1 + 0.02 * drg) * (1 - 0.10 * A.puls(t, z1, 0.03, 0.02, 0.14)), cien=(5, 7 + 24 * math.sin(math.pi * prz), 7, 0.38))
    d_ = L["przod"]["dlon"]
    if t > sta + 0.45:
        klad(st, "widelec", _widelec(), d_[0] + 6, d_[1] + 4, L["p"] + 0.0212, w=76, anchor=(0.72, 0.5), rot=180 + 34 - 52 * gryz, cien=(3, 4, 4, 0.35))
    if w1 < t < z0 - 0.05:
        u.napis("umowa pod serwetką", (0.06, 0.08, 0.60, 0.55), "CONTRACT")
    kreski(st, t, sta, OMX, OMY - 8, P_LALKI + 0.022, r=130, ile=10, trwa=0.18, od=180, do=360)
    kreski(st, t, z1, UMX - 20, OMY - 8, P_LALKI + 0.022, r=140, ile=10, trwa=0.18, od=180, do=360)
    podpis(st, t, "MAY 2011", 214, 186, t0=cz["rok"], trwanie=2.6)
    podpis(st, t, "BOB IGER", 1020, 262, t0=ig - 0.02, trwanie=2.4)
    swiatlo(st, w, t, barwa=(1.02, 1.0, 0.98), dim=1.06)
