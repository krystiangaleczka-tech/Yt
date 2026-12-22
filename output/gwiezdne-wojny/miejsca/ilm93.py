"""Pokój z monitorami (`ilm93`): wygłuszona czerń, monitory półkolem, z największego wychodzi papierowy pysk (`dinozaury`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

CZERN9, BEZ9, STAL9, ZIEL = (24, 33, 40), (207, 198, 172), (77, 90, 96), (84, 201, 138)
MX, MY, MW, MH = 884, 512, 430, 356  # duży monitor: środek, dół obudowy, rozmiar
EK = (0.10, 0.09, 0.90, 0.76)  # ekran w ułamkach obudowy


@KL.klocek
def _sciana_9(w=2300, h=1000, seed=3201):
    """Wygłuszona ściana z klinów, wiązki kabli, półka."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), CZERN9, TLO)] + [(KL.R(x + 6, y + 6, x + 104, y + 104), KL.sh(CZERN9, 1.35 if (x // 110 + y // 110) % 2 else 1.12), GL2) for x in range(0, w, 110) for y in range(0, 900, 110)], seed)

    def rys(d):
        for x in range(0, w, 110):
            for y in range(0, 900, 110):
                for i in range(4):
                    if (x // 110 + y // 110) % 2:
                        d.line([(x + 24 + 20 * i, y + 14), (x + 24 + 20 * i, y + 96)], fill=KL.sh(CZERN9, 0.7) + (255,), width=4)
                    else:
                        d.line([(x + 14, y + 24 + 20 * i), (x + 96, y + 24 + 20 * i)], fill=KL.sh(CZERN9, 0.66) + (255,), width=4)
        for j, k in enumerate(((196, 92, 60), (92, 130, 150), (206, 168, 80), (110, 116, 122))):
            pts = [(x, 366 + 12 * j + 34 * math.sin(x / 190.0 + 0.4 * j)) for x in range(0, w + 20, 20)]
            d.line(pts, fill=KL.sh(k, 0.7) + (255,), width=7)
    return KL.warstwa(im, rys)


@KL.klocek
def _obudowa(w=430, h=356, seed=3203):
    """Monitor kineskopowy bez ekranu (otwór wycięty), stopa, dwie gałki."""
    k = BEZ9
    im = KL.sklej(w, h, [(KL.R(w * 0.30, h * 0.86, w * 0.70, h - 2), KL.sh(k, 0.7), GL2), (KL.R(w * 0.20, h * 0.94, w * 0.80, h - 1), KL.sh(k, 0.82), GL2), (KL.R(3, 3, w - 3, h * 0.90), k, dict(kind="gladki", contrast=0.8, edge=3, shade=0.12)), (KL.R(w * 0.07, h * 0.055, w * 0.93, h * 0.795), KL.sh(k, 0.74), GL2),
                         (KL.E(w * 0.84, h * 0.845, 8, 8), KL.sh(k, 0.6), GL), (KL.E(w * 0.78, h * 0.845, 8, 8), KL.sh(k, 0.6), GL), (KL.R(w * 0.10, h * 0.83, w * 0.16, h * 0.86), ZIEL, GL)], seed)
    return KL.wytnij(im, [(int(w * EK[0]), int(h * EK[1]), int(w * EK[2]), int(h * EK[3]))])


@KL.klocek
def _ekran_9(w=344, h=240):
    """Ciemny ekran z bibuły, lekko wypukły."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (14, 44, 38), dict(kind="gladki", contrast=0.7, edge=0)), (KL.E(w / 2, h / 2, w * 0.46, h * 0.46), (20, 58, 48), dict(kind="gladki", contrast=0.6, edge=0, cien=0))], 3205)
    return im


@KL.klocek
def _kod(faza=0, w=344, h=240, gesto=1.0, seed=3207):
    """Zielone linie: rosnące kreski jak zapis programu; faza 0–11 przesuwa je w górę."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = np.random.default_rng(seed)
    wiersze = [(r.integers(0, 4) * 18, r.uniform(0.25, 0.85), r.uniform(0.3, 0.7)) for _ in range(12)]
    kr = 24.0
    for i in range(-1, 12):
        we, dl, cz_ = wiersze[(i + faza) % 12]
        y = 14 + kr * i
        if not 6 < y < h - 6:
            continue
        x0, x1 = 20 + we, 20 + we + (w - 60 - we) * dl
        d.line([(x0, y), (x0 + (x1 - x0) * cz_, y)], fill=ZIEL + (255,), width=5)
        d.line([(x0 + (x1 - x0) * cz_ + 12, y), (x1 + 12, y)], fill=(160, 232, 186, 255), width=5)
    return im


@KL.klocek
def _siatka_d(w=344, h=240):
    """Głowa dinozaura z zielonych linii na ekranie (profil w lewo)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    g = [(306, 214), (286, 120), (250, 62), (196, 42), (160, 58), (96, 74), (44, 98), (36, 126), (70, 142), (150, 146), (196, 156), (150, 168), (84, 170), (72, 186), (130, 204), (206, 204), (250, 226)]
    d.line(g, fill=ZIEL + (255,), width=4, joint="curve")
    for a, b in ((3, 9), (4, 10), (5, 9), (6, 8), (2, 10), (1, 10), (4, 8), (12, 14), (11, 15), (10, 15), (0, 10), (3, 10)):
        d.line([g[a], g[b]], fill=ZIEL + (170,), width=2)
    d.ellipse([194, 78, 212, 94], outline=(200, 246, 214, 255), width=4)
    return im


@KL.klocek
def _rozdarcie(w=360, h=260, seed=3209):
    """Rozdarty papier ekranu: czarna dziura i odgięte trójkąty na brzegach."""
    c, m = (w / 2, h / 2), 14
    r = np.random.default_rng(seed)
    a = np.linspace(0, 2 * math.pi, m, endpoint=False)
    wew = [(c[0] + 96 * math.cos(q) * (1 + r.uniform(-0.12, 0.12)), c[1] + 74 * math.sin(q) * (1 + r.uniform(-0.12, 0.12))) for q in a]
    par = [(KL.P(wew), (8, 14, 16), GL)]
    for i in range(m):
        p0, p1 = wew[i], wew[(i + 1) % m]
        q = a[i] + math.pi / m
        z = (c[0] + 158 * math.cos(q) * r.uniform(0.92, 1.1), c[1] + 114 * math.sin(q) * r.uniform(0.92, 1.1))
        par.append((KL.P([p0, z, p1]), (44, 106, 84) if i % 2 else (60, 130, 100), dict(edge=3)))
    return KL.sklej(w, h, par, seed)


SKORA_D = (126, 122, 78)


@KL.klocek
def _pysk(czesc="gora", w=560, h=330, seed=3211):
    """Papierowy pysk z profilu, w lewo: „gora” — czaszka, oko, zęby, szyja; „dol” — żuchwa (zawias w 392, 196)."""
    k = SKORA_D
    zab = lambda x, y, s: (KL.P([(x - 8, y), (x + 8, y), (x, y + 20 * s)]), (246, 238, 214), GL)
    if czesc == "dol":
        im = KL.sklej(w, h, [zab(x, 232 + (x - 60) * -0.02, -1) for x in range(66, 300, 30)] + [(KL.P([(44, 232), (60, 224), (300, 214), (392, 176), (440, 210), (410, 268), (300, 280), (110, 268), (56, 252)]), KL.sh(k, 0.88), dict(edge=3, shade=0.15))], seed)
    else:
        im = KL.sklej(w, h, [(KL.P([(330, 110), (470, 96), (w - 6, 60), (w - 2, 300), (470, 300), (372, 236)]), KL.sh(k, 0.92), dict(edge=3)), (KL.P([(330, 208), (396, 190), (420, 236), (372, 262)]), (120, 50, 46), GL)] + [zab(x, 200, 1) for x in range(48, 330, 28)]
                      + [(KL.P([(18, 150), (34, 118), (120, 92), (222, 80), (262, 40), (330, 34), (396, 62), (470, 86), (450, 214), (360, 222), (300, 206), (40, 206), (20, 186)]), k, dict(edge=3, shade=0.15)), (KL.P([(250, 60), (276, 26), (330, 24), (344, 48)]), KL.sh(k, 0.78), GL2), (KL.E(302, 88, 21, 20), (222, 160, 58), GL2), (KL.E(299, 89, 9, 10), (30, 26, 24), GL), (KL.P([(276, 78), (326, 66), (328, 76), (280, 88)]), KL.sh(k, 0.7), GL), (KL.E(50, 140, 8, 6), (56, 50, 36), GL)], seed)

        def rys(d):
            r = np.random.default_rng(seed)
            for _ in range(70):
                x, y = r.uniform(120, 540), r.uniform(70, 200)
                if im.getpixel((int(x), int(y)))[3] > 200 and (x - 302) ** 2 + (y - 88) ** 2 > 900:
                    d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=KL.sh(k, r.uniform(0.72, 1.2)) + (255,))
            d.ellipse([294, 82, 300, 88], fill=(255, 250, 230, 255))
        KL.warstwa(im, rys)
        a = np.asarray(im).copy()  # szyja wychodzi z ciemnej dziury: ostatnie piksele gasną
        a[..., 3] = (a[..., 3] * np.clip((w - 14 - np.arange(w)) / 96.0, 0, 1)[None, :]).astype(np.uint8)
        im = Image.fromarray(a, "RGBA")
    return im


@KL.klocek
def _kopula(w=344, h=240):
    """Papier ekranu wypchnięty od środka: zaokrąglony brzeg, światło z lewej u góry, cień na obrzeżu."""
    yy, xx = np.mgrid[0:h, 0:w]
    x, y = (xx - w / 2) / (w / 2 - 3), (yy - h / 2) / (h / 2 - 3)
    r = (np.abs(x) ** 3 + np.abs(y) ** 3) ** (1 / 3)
    sw = np.clip(1 - np.hypot(x + 0.34, y + 0.38) / 1.25, 0, 1)
    j = (0.42 + 1.15 * sw ** 1.4) * np.clip((1.02 - r) / 0.16, 0.35, 1)
    pap = np.asarray(KL.sklej(w, h, [(KL.R(0, 0, w, h), (34, 92, 74), dict(kind="gladki", contrast=1.0, edge=0))], 3206)).astype(np.float32)
    pap[..., :3] = np.clip(pap[..., :3] * j[..., None] * 1.25, 0, 255)
    pap[..., 3] = 255 * np.clip((1.0 - r) / 0.012, 0, 1)
    return Image.fromarray(pap.astype(np.uint8), "RGBA")


@KL.klocek
def _kanapka(kes=0, w=120, h=74, seed=3213):
    c = (222, 178, 112)
    im = KL.sklej(w, h, [(KL.P([(6, h - 22), (w - 6, h - 22), (w - 10, h - 4), (10, h - 4)]), c, dict(edge=2)), (KL.R(4, h - 30, w - 4, h - 20), (226, 96, 80), GL), (KL.P([(0, h - 32), (30, h - 40), (60, h - 32), (92, h - 40), (w, h - 32), (w - 4, h - 26), (4, h - 26)]), (120, 176, 84), GL2), (KL.P([(10, h - 38), (w / 2, 6), (w - 10, h - 38)]), KL.sh(c, 1.08), dict(edge=3, shade=0.12))], seed)
    if kes:
        m = Image.new("L", (w, h), 255)
        d = ImageDraw.Draw(m)
        d.rectangle([w * 0.42, 0, w, h], fill=0)
        for y in (18, 36, 54, 70):
            d.ellipse([w * 0.42 - 12, y - 10, w * 0.42 + 8, y + 10], fill=0)
        im.putalpha(Image.fromarray(np.minimum(np.asarray(im.getchannel("A")), np.asarray(m))))
    return im


@KL.klocek
def _talerz(w=170, h=22, seed=3215):
    return KL.sklej(w, h, [(KL.P([(2, 4), (w - 2, 4), (w - 34, h - 3), (34, h - 3)]), (232, 232, 226), dict(edge=2, shade=0.2))], seed)


@KL.klocek
def _klawiatura(w=190, h=30, seed=3217, wcis=0):
    im = KL.sklej(w, h, [(KL.P([(8, 6), (w - 8, 6), (w - 2, h - 3), (2, h - 3)]), KL.sh(BEZ9, 0.9), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.rectangle([14 + 13 * i, 8 + 7 * j + (2 if (i + j + wcis) % 5 == 0 else 0), 23 + 13 * i, 12 + 7 * j + (2 if (i + j + wcis) % 5 == 0 else 0)], fill=(248, 244, 230, 255) if i < 12 or j else ZIEL + (255,)) for i in range(13) for j in range(2)])


@KL.klocek
def _biurko_9(w=900, h=210, seed=3219):
    k = STAL9
    return KL.sklej(w, h, [(KL.R(30, 22, 54, h - 2), KL.sh(k, 0.75), GL2), (KL.R(w - 54, 22, w - 30, h - 2), KL.sh(k, 0.75), GL2), (KL.R(w - 330, 24, w - 70, h - 6), KL.sh(k, 0.86), dict(edge=2)), (KL.R(w - 316, 40, w - 84, 96), k, GL2), (KL.R(w - 316, 106, w - 84, 162), k, GL2), (KL.R(2, 2, w - 2, 26), KL.sh(k, 1.25), dict(edge=2, shade=0.15))], seed)


@KL.klocek
def _fotel_9(w=200, h=300, seed=3221):
    k = (188, 84, 62)
    s = (70, 74, 82)
    return KL.sklej(w, h, [(KL.R(92, 176, 108, h - 40), s, GL2), (KL.P([(40, h - 34), (100, h - 56), (160, h - 34), (160, h - 24), (100, h - 42), (40, h - 24)]), s, GL2), (KL.E(44, h - 14, 12, 12), KL.sh(s, 0.7), GL2), (KL.E(100, h - 14, 12, 12), KL.sh(s, 0.7), GL2), (KL.E(156, h - 14, 12, 12), KL.sh(s, 0.7), GL2),
                           (KL.R(20, 156, 172, 182), k, dict(edge=2, shade=0.2)), (KL.P([(14, 20), (44, 14), (52, 132), (24, 136)]), k, dict(edge=2, shade=0.2)), (KL.R(28, 128, 44, 164), s, GL)], seed)


def monitor_9(st, t, nazwa, x, y, w, p, kod=0.0, siatka=0.0, wyp=0.0, dziura=False):
    """Monitor: obudowa z otworem, ekran, zielone linie; wyp — jak mocno wybrzusza się papier, dziura — ekran rozdarty."""
    k = w / 430
    h = MH * k
    ex, ey = x, y - h + h * (EK[1] + EK[3]) / 2
    u = uk(st, t)
    with u.obiekt(nazwa, "mebel", rzad="za_meblem", p=p):
        sk = 1 + 0.24 * wyp
        for warst, im, al in (("ekran", _ekran_9(), 1.0), ("kod", _kod(int(t * 9 + x) % 12), kod), ("siatka", _siatka_d(), siatka)):
            if al > 0.01:
                st.put(KL.spr(f"{warst} {id(im)}", im, rim=0, crop=False, pad=0), ex, ey, p + (0.0 if warst == "ekran" else 0.00004), w=348 * k, anchor=(0.5, 0.5), shadow=None, blur=0, alpha=al)
        if wyp > 0.02 and not dziura:
            st.put(KL.spr("obudowa", _obudowa(), rim=0, crop=False, pad=0), x, y, p + 0.0002, w=w, anchor=(0.5, 1.0), shadow=(6, 8, 10, 0.4), blur=0)
            st.put(KL.spr("wybrzuszony ekran", _kopula(), rim=0, crop=False, pad=0), ex - 6 * wyp, ey, p + 0.0003, w=348 * k * (0.78 + 0.34 * wyp), anchor=(0.5, 0.5), shadow=(10 * wyp, 14 * wyp, 14, 0.5), blur=0)
            st.put(KL.spr("wybrzuszona siatka", _siatka_d(), rim=0, crop=False, pad=0), ex - 8 * wyp, ey, p + 0.00034, w=348 * k * (0.70 + 0.32 * wyp), anchor=(0.5, 0.5), shadow=None, blur=0, alpha=max(siatka, kod))
        else:
            st.put(KL.spr("obudowa", _obudowa(), rim=0, crop=False, pad=0), x, y, p + 0.0002, w=w, anchor=(0.5, 1.0), shadow=(6, 8, 10, 0.4), blur=0)
        if dziura:
            st.put(KL.spr("rozdarcie", _rozdarcie(), rim=0, crop=False, pad=0), ex, ey, p + 0.0003, w=384 * k, anchor=(0.5, 0.5), shadow=(6, 8, 8, 0.4), blur=0)
    return ex, ey


def cz_dinozaury():
    ef, br, di, co = (sl("dinozaury", x) for x in ("effects", "brought", "dinosaurs", "computers"))
    return dict(rok=0.10, enter=ef - 0.02, siatka=br - 0.10, wychodzi=di - 0.02, gryzie=co - 0.06)


def s_dinozaury(st, w, t, T):
    """Programistka pisze, wciska Enter, ekran wybrzusza się jak papier; wychodzi z niego pysk i delikatnie zjada jej kanapkę."""
    cz = cz_dinozaury()
    en, sia, wych, gr = cz["enter"], cz["siatka"], cz["wychodzi"], cz["gryzie"]
    o = A.ruch(A.okno(t, wych - 0.04, wych + 0.30), 0.0, 0.05)
    kadr(st, t, T, "PO", na=(642 + 18 * o, 398 + 8 * o), ruch_="stoi", pf=P_LALKI, seed=59, drift=0.5, mnoznik=1.36 + 0.07 * A.gladko(A.okno(t, en, wych)) - 0.23 * o, wejscie=(-26, 0, 0.35), wstrzas=[(en, 3), (wych + 0.06, 9)])
    u = uk(st, t)
    tlo(st, _sciana_9())
    podloga(st, KL.podloga(2300, 200, "wykladzina", (60, 72, 84)), y=POD_Y)
    q = A.okno(t, wych - 0.02, wych + 0.34)
    wsz = A.gladko(A.okno(t, sia, sia + 0.25))
    for i, (x, y, w_) in enumerate(((286, 306, 196), (520, 246, 206), (1196, 300, 214))):  # półkole małych monitorów na ścianie
        monitor_9(st, t, f"mały monitor {i + 1}", x, y, w_, P_SC + 0.06 + 0.002 * i, kod=1 - wsz, siatka=wsz)
        klad(st, f"półka {i + 1}", _polka_9(), x, y + 14, P_SC + 0.061 + 0.002 * i, w=w_ + 24, rodzaj="mebel", rzad="przy_scianie", blur=0)
    BLAT = 512
    klad(st, "biurko programistki", _biurko_9(), 780, 714, P_LALKI - 0.0080, w=880, rodzaj="mebel", rzad="lalki")
    wyp = A.gladko(A.okno(t, en + 0.06, en + 0.55)) * (0.75 + 0.25 * A.okno(t, sia, wych)) * (1 + 0.06 * math.sin(t * 17))
    ex, ey = monitor_9(st, t, "duży monitor", MX, MY, MW, P_LALKI - 0.0070, kod=1 - wsz, siatka=wsz, wyp=wyp if t > en else 0.0, dziura=t > wych)
    swieci(st, ex - 60, ey, 760, P_LALKI - 0.0062, alpha=0.22 + 0.10 * A.okno(t, en, wych) * (1 - 0.6 * q), barwa=(0.44, 1.0, 0.68), sy=0.8)
    kreski(st, t, wych, ex, ey, P_LALKI - 0.004, r=190, ile=12, trwa=0.22)
    # klawiatura, talerz, kanapka
    KLX, KAN = 458, 596
    pis = t < en - 0.32
    klad(st, "klawiatura", _klawiatura(wcis=int(t * 11) % 5 if pis else 0), KLX, BLAT + 3, P_LALKI + 0.0006, w=150, rodzaj="rzecz")
    klad(st, "talerz", _talerz(), KAN, BLAT + 2, P_LALKI + 0.0006, w=128)
    # programistka
    H, KEY, SIED = 392, "programistka", 604
    odj = A.ruch(A.okno(t, wych + 0.02, wych + 0.42), 0.0, 0.08)
    PX = 330 - 48 * odj
    klad(st, "fotel na kółkach", _fotel_9(), PX - 18, 714, P_LALKI - 0.0016, h=236, rodzaj="mebel", rzad="lalki", rot=-4 * A.puls(t, wych + 0.05, 0.12, 0.05, 0.3))
    ude = A.puls(t, en - 0.20, 0.16, 0.0, 0.04) if t < en else 0
    cof = A.gladko(A.okno(t, wych + 0.02, wych + 0.26))
    tykw = 9 * math.sin(t * 31) * pis

    def przod(s):
        a = (KLX + 26 + 0.8 * tykw, BLAT - 14 - max(0, tykw) - 74 * ude)
        b = s["punkt"](236, 236)
        return a[0] + (b[0] - a[0]) * cof, a[1] + (b[1] - a[1]) * cof

    def tyl(s):
        a = (KLX - 26 - 0.8 * tykw, BLAT - 14 + min(0, tykw))
        b = s["punkt"](222, 190)
        return a[0] + (b[0] - a[0]) * cof, a[1] + (b[1] - a[1]) * cof
    u.lalka("programistka", KEY, PX, H, y=y_siedzi(KEY, H, SIED), siedzi=True, nogi=STOPY, flip=1.0, lean=4 + 5 * A.puls(t, en - 0.1, 0.1, 0.1, 0.3) - 12 * odj, przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=RECE + 0.0004, mina=[(0, "neutral"), (en + 0.15, "zdziwienie"), (wych + 0.02, "strach"), (gr + 0.35, "zdziwienie")], wejscie=False, kiwa=3 * math.sin(t * 6) * pis + 9 * A.gladko(A.okno(t, gr + 0.35, gr + 0.7)))
    # pysk: wyrasta z dziury, wącha, bierze kęs, żuje
    if t > wych:
        sk = 0.16 + 0.84 * A.ruch(q, 0.0, 0.07)
        wa = A.gladko(A.okno(t, gr - 0.55, gr - 0.22))
        otw = 20 * A.gladko(A.okno(t, gr - 0.42, gr - 0.16)) * (1 - A.okno(t, gr - 0.03, gr + 0.05)) + 13 * (1 - q) * (t < wych + 0.36) + 5 * abs(math.sin((t - gr) * 11)) * A.okno(t, gr + 0.18, gr + 0.3) * (1 - A.okno(t, gr + 1.0, gr + 1.15))
        cof2 = A.gladko(A.okno(t, gr + 0.10, gr + 0.40))
        WP = 470
        kx = ex + 36 - 24 * wa + 34 * cof2 + 4 * math.sin(t * 5)
        ky = ey + 4 + 62 * wa - 34 * cof2 + 3 * math.sin(t * 7) * (1 - wa)
        rt = -7 * wa + 5 * cof2 + 4 * (1 - q)
        kk = WP * sk / 560
        # punkt zaczepienia: szyja (520, 180) arkusza; żuchwa obraca się wokół (392, 196)
        ax, ay = 520 / 560, 180 / 330
        a = math.radians(rt)
        zx, zy = (392 - 520) * kk, (196 - 180) * kk
        zx, zy = zx * math.cos(a) - zy * math.sin(a), zx * math.sin(a) + zy * math.cos(a)
        klad(st, "żuchwa dinozaura", _pysk("dol"), kx + zx, ky + zy, P_LALKI + 0.0040, w=WP * sk, anchor=(392 / 560, 196 / 330), rot=rt - otw, cien=(8, 12, 12, 0.45))
        klad(st, "pysk dinozaura", _pysk("gora"), kx, ky, P_LALKI + 0.0044, w=WP * sk, anchor=(ax, ay), rot=rt + 0.25 * otw, cien=(8, 12, 12, 0.45))
    kes = t > gr
    klad(st, "kanapka", _kanapka(1 if kes else 0), KAN + 3 * math.sin(t * 60) * A.puls(t, gr, 0.03, 0.04, 0.1), BLAT - 12, P_LALKI + 0.0008, w=92)
    for i in range(6):  # okruszki
        dt = t - gr - 0.02 * i
        if 0 < dt < 0.5:
            klad(st, f"okruszek {i}", _okruch(), KAN + 24 + (i - 2) * 46 * dt, BLAT - 40 - 120 * dt + 620 * dt * dt, P_LALKI + 0.005, w=9, anchor=(0.5, 0.5), cien=None)
    podpis(st, t, "1993", 716, 196, t0=cz["rok"], trwanie=wych - 0.75)
    rampa(st)
    swiatlo(st, w, t, barwa=(0.96, 1.04, 0.98), dim=1.0)


@KL.klocek
def _polka_9(w=240, h=22, seed=3223):
    return KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 4), KL.sh(STAL9, 0.9), GL2)], seed)


@KL.klocek
def _okruch(d_=14):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    ImageDraw.Draw(im).polygon([(1, 6), (6, 1), (12, 5), (10, 12), (3, 11)], fill=(222, 178, 112, 255))
    return im
