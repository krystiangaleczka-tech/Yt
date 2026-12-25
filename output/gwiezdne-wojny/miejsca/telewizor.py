"""Pokój z lat 50. (`telewizor`): tapeta w gwiazdki, telewizor na nóżkach, pleciony dywan, drzwi na korytarz, kalendarz.

Warianty w jednym pliku: A — cały pokój w sobotni ranek (`flash_chce`), B — drzwi i kalendarz z bliska (`serial_srodek`),
C — widok od strony telewizora na trzy osoby w piżamach (`kurtz_serial`, akt 3).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_LALKI, POD_Y, STOPY, TLO, Image, math, np

MIETA, KREM, ORZECH, POSWIATA = (169, 207, 184), (240, 226, 192), (110, 70, 46), (207, 227, 234)
P_KOR, P_TV = 0.47, 0.785
TV_X, TV_H = 322, 300
DRZ = (962, 150, 1132, POD_Y + 4)  # otwór drzwi na korytarz
KAL_X, KAL_Y = 838, 168


@KL.klocek
def _sciana50(w=2300, h=1000, seed=501):
    """Tapeta w papierowe gwiazdki, listwa pod sufitem, jasna boazeria i cokół; wycięte drzwi i okno. x = 0 to −510 sceny."""
    parts = [(KL.R(0, 0, w, h), MIETA, TLO), (KL.R(0, 726, w, h), KREM, dict(TLO, edge=1)), (KL.R(-4, 714, w + 4, 732), KL.sh(KREM, 0.9), GL2), (KL.R(-4, 868, w + 4, 902), KL.sh(KREM, 0.84), GL2),
             (KL.R(-4, 330, w + 4, 344), KL.sh(KREM, 0.95), GL)]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for j, y in enumerate(range(20, 712, 62)):
            for x in range((j % 2) * 48 - 10, w, 96):
                pk = []
                for i in range(10):
                    r_, a = (11 if i % 2 == 0 else 4.6), math.radians(i * 36 - 90)
                    pk.append((x + r_ * math.cos(a), y + r_ * math.sin(a)))
                d.polygon(pk, fill=((247, 240, 214, 190), (214, 170, 92, 170))[(x // 96 + j) % 2])
        for x in range(0, w, 74):
            d.line([(x, 736), (x, 866)], fill=(196, 178, 136, 170), width=3)
    KL.warstwa(im, rys)
    x0, y0, x1, y1 = DRZ
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(x0 + 510 - 16, y0 + 300 - 16, x1 + 510 + 16, 900), KL.sh(KREM, 1.02), GL2), (KL.R(552 + 510, 144 + 300, 752 + 510, 340 + 300), KL.sh(KREM, 1.02), GL2)], seed + 3), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, 902), (566 + 510, 158 + 300, 738 + 510, 326 + 300)])


@KL.klocek
def _korytarz(w=560, h=640, seed=503):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (232, 196, 132), TLO), (KL.R(0, h - 118, w, h), (150, 104, 66), dict(TLO, edge=1)), (KL.R(0, h - 132, w, h - 112), (246, 228, 188), GL), (KL.R(210, 130, 330, 230), (196, 92, 66), GL2), (KL.R(222, 142, 318, 218), (244, 226, 184), GL)], seed)
    return im


@KL.klocek
def _okno50(w=172, h=168, seed=505):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (176, 214, 232), dict(TLO, shade=0.2)), (KL.E(40, h + 10, 90, 60), (116, 158, 96), GL), (KL.E(140, h + 14, 80, 74), (92, 138, 84), GL),
                         (KL.R(w / 2 - 5, 0, w / 2 + 5, h), KREM, GL), (KL.R(0, h * 0.46, w, h * 0.46 + 9), KREM, GL)], seed)
    return im


@KL.klocek
def _firanka(w=70, h=214, seed=507):
    return KL.sklej(w, h, [(KL.P([(2, 0), (w - 4, 0), (w - 12, h * 0.6), (w - 26, h - 4), (4, h - 2)]), (244, 214, 128), dict(kind="gladki", edge=2, contrast=1.2)), (KL.R(0, h * 0.6, w - 14, h * 0.64), (206, 104, 74), GL)], seed)


@KL.klocek
def _telewizor(w=330, h=330, seed=509):
    """Telewizor na czterech nóżkach: orzechowa skrzynka, wypukły ekran, dwie gałki, kratka głośnika, antenka. Ekran wycięty."""
    o = ORZECH
    im = KL.sklej(w, h, [(KL.L([(w * 0.44, 44), (w * 0.28, 4)], 4), (150, 150, 154), GL), (KL.L([(w * 0.5, 44), (w * 0.72, 2)], 4), (150, 150, 154), GL), (KL.E(w * 0.47, 46, 22, 9), (70, 50, 40), GL),
                         (KL.P([(38, 250), (54, 250), (40, h), (26, h)]), KL.sh(o, 0.7), GL), (KL.P([(w - 54, 250), (w - 38, 250), (w - 26, h), (w - 40, h)]), KL.sh(o, 0.7), GL),
                         (KL.R(10, 44, w - 10, 262), o, dict(kind="gladki", edge=3, contrast=1.2, shade=0.12)), (KL.R(26, 58, w - 92, 246), KL.sh(KREM, 0.95), GL2),
                         (KL.R(w - 82, 150, w - 24, 244), KL.sh(o, 0.66), GL)], seed)

    def rys(d):
        for y in range(160, 240, 10):
            d.line([(w - 76, y), (w - 30, y)], fill=(196, 160, 104, 230), width=3)
        for y in (82, 122):
            d.ellipse([w - 69, y - 16, w - 37, y + 16], fill=(214, 180, 116, 255), outline=(70, 44, 30, 255), width=3)
            d.line([(w - 53, y), (w - 45, y - 11)], fill=(70, 44, 30, 255), width=3)
    KL.warstwa(im, rys)
    m = Image.new("L", im.size, 0)
    KL.ImageDraw.Draw(m).rounded_rectangle([38, 70, w - 104, 234], radius=34, fill=255)
    al = np.asarray(im.getchannel("A")).copy()
    al[np.asarray(m) > 128] = 0
    im.putalpha(Image.fromarray(al))
    return im


@KL.klocek
def _snieg(n=0, w=200, h=172):
    """Śnieżący ekran: szum w chłodnej poświacie z jaśniejszym środkiem."""
    r = np.random.default_rng(520 + n)
    a = r.uniform(0.34, 1.0, (h // 4, w // 4)).astype(np.float32)
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w, h), Image.NEAREST), np.float32) / 255
    y = np.arange(h)[:, None]
    a *= 0.86 + 0.14 * np.sin(y * 0.5 + n)
    rgb = a[..., None] * np.array([196, 222, 232], np.float32)
    return Image.fromarray(np.dstack([rgb, np.full((h, w), 255)]).astype(np.uint8), "RGBA")


@KL.klocek
def _rozdzial(w=200, h=172, seed=521, wisi=0.0):
    """Tabliczka CHAPTER 8 na ekranie, a pod nią ktoś trzyma się krawędzi urwiska."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (62, 82, 96), dict(TLO, shade=0.3)), (KL.P([(0, 92), (84, 92), (92, 104), (76, 128), (82, h), (0, h)]), (28, 34, 40), GL), (KL.P([(150, h), (164, 132), (w, 120), (w, h)]), (34, 42, 50), GL)], seed)
    f = Image.new("RGBA", (64, 78), (0, 0, 0, 0))
    g0, c1, c2 = dict(kind="gladki", rough=0.4, cien=0), (232, 190, 120), (222, 200, 170)
    KL._przyklej(f, KL.sklej(64, 78, [(KL.L([(26, 4), (31, 28)], 6), c1, g0), (KL.L([(40, 4), (36, 28)], 6), c1, g0), (KL.P([(25, 30), (42, 30), (40, 54), (27, 54)]), c1, g0), (KL.E(33, 21, 8, 9), c2, g0),
                                      (KL.L([(30, 52), (22, 74)], 7), (150, 170, 184), g0), (KL.L([(37, 52), (47, 71)], 7), (150, 170, 184), g0)], seed + 5), 0, 0)
    f = f.rotate(10 * wisi, center=(33, 4), resample=Image.BICUBIC)
    im.alpha_composite(f, (60, 88))
    KL.warstwa(im, lambda d: (d.rectangle([12, 16, w - 13, 70], fill=(18, 24, 30, 255), outline=(214, 226, 230, 255), width=3), KL.napis(d, (w / 2, 43), "CHAPTER 8", 25, (244, 246, 240), waga=900)))
    return im


@KL.klocek
def _dywan(w=760, h=150, seed=523):
    kol = ((196, 86, 66), (240, 220, 176), (84, 134, 140), (240, 220, 176), (218, 160, 78), (196, 86, 66), (240, 220, 176), (84, 134, 140))
    return KL.sklej(w, h, [(KL.E(w / 2, h / 2, (w / 2 - 4) * (1 - i / 8.6), (h / 2 - 3) * (1 - i / 8.6)), k, dict(kind="gladki", edge=1, rough=2.0, cien=0.2)) for i, k in enumerate(kol)], seed)


@KL.klocek
def _poduszka(w=190, h=62, seed=525):
    im = KL.sklej(w, h, [(KL.P([(8, 20), (40, 6), (w - 40, 4), (w - 8, 20), (w - 4, h - 18), (w - 34, h - 5), (36, h - 3), (4, h - 16)]), (74, 92, 140), dict(kind="gladki", edge=2, shade=0.2))], seed)
    return KL.warstwa(im, lambda d: d.ellipse([w / 2 - 7, 14, w / 2 + 7, 24], fill=(244, 220, 160, 255)))


@KL.klocek
def miska(w=92, seed=527):
    """Miska płatków."""
    h = int(w * 0.62)
    r = np.random.default_rng(seed)
    pl = [(KL.E(r.uniform(w * 0.2, w * 0.8), r.uniform(h * 0.16, h * 0.32), w * 0.075, w * 0.055), ((232, 170, 78), (214, 142, 58), (244, 196, 108))[i % 3], GL) for i in range(13)]
    return KL.sklej(w, h, [(KL.E(w / 2, h * 0.32, w * 0.46, h * 0.16), (250, 246, 236), GL)] + pl + [(KL.P([(w * 0.03, h * 0.32), (w * 0.97, h * 0.32), (w * 0.76, h * 0.94), (w * 0.24, h * 0.94)]), (92, 146, 170), GL2), (KL.R(w * 0.07, h * 0.42, w * 0.93, h * 0.5), (246, 238, 216), GL)], seed)


@KL.klocek
def _kalendarz(w=150, h=210, seed=529, kartka=True, dzien="SATURDAY", nr="14"):
    """Ścienny kalendarz ze zrywanymi kartkami: czerwona głowica, dzień i data (kartka=False: goła podkładka)."""
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (206, 176, 128), GL2), (KL.R(3, 3, w - 3, 40), (190, 58, 50), GL)], seed)
    if kartka:
        im.alpha_composite(_kartka50(dzien, nr), (8, 38))
        KL.napis(KL.ImageDraw.Draw(Image.new("RGBA", im.size)), (w / 2, 62), dzien, 22, (190, 58, 50), waga=900)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 5, 14, x + 5, 24], fill=(236, 206, 140, 255)) for x in (34, w - 34)])


@KL.klocek
def _kartka50(dzien="SATURDAY", nr="14", w=134, h=164, seed=531):
    im = KL.sklej(w, h, [(KL.P([(2, 4), (w - 3, 2), (w - 2, h - 5), (4, h - 2)]), (250, 244, 226), dict(kind="gladki", edge=1, contrast=0.6))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (w / 2, 28), dzien, 19, (190, 58, 50), waga=900), KL.napis(d, (w / 2, 98), nr, 84, (60, 50, 50), waga=900)))


@KL.klocek
def _krawedz50(w=30, h=452, seed=533):
    """Skrzydło drzwi otwarte na oścież: widać jego krawędź i mosiężną klamkę."""
    return KL.sklej(w, h, [(KL.R(2, 0, w - 4, h), (226, 206, 160), GL2), (KL.R(4, h * 0.5, w - 12, h * 0.56), (206, 164, 84), GL)], seed)


@KL.klocek
def _platek(seed=3):
    return KL.sklej(18, 14, [(KL.E(9, 7, 7, 5), (232, 170, 78), GL)], seed)


@KL.klocek
def _spalona(w=44, seed=535):
    """Osmalony kosmyk grzywki."""
    return KL.sklej(w, 34, [(KL.P([(2, 30), (6, 12), (14, 20), (17, 4), (24, 18), (33, 6), (34, 20), (42, 14), (40, 31)]), (34, 28, 28), dict(edge=0, rough=2.0))], seed)


def scena(st, t, ekran="snieg", kartka=True, wisi=0.0):
    u = uk(st, t)
    with u.obiekt("korytarz", "dekoracja", rzad="korytarz", p=P_KOR):
        st.put(KL.spr("korytarz50", _korytarz(), rim=0, crop=False, pad=0), 1046, 640, P_KOR, w=560, anchor=(0.5, 1.0), shadow=None)
        st.put(KL.spr("widok50", _okno50(), rim=0, crop=False, pad=0), 652, 242, P_KOR, w=214, anchor=(0.5, 0.5), shadow=None)
    tlo(st, _sciana50())
    for x, sx in ((566, 1), (740, -1)):
        klad(st, f"firanka {x}", _firanka(), x, 138, P_SC + 0.006, w=70, rodzaj="dekoracja", anchor=(0.1, 0.0), sx=sx, rot=1.2 * math.sin(t * 1.3 + x), blur=None)
    podloga(st, KL.podloga(2300, 200, "deski", (176, 126, 82)), y=POD_Y)
    x0, y0, x1, y1 = DRZ
    klad(st, "skrzydło drzwi", _krawedz50(), x1 - 2, y1 + 4, P_SC + 0.02, w=30, rodzaj="dekoracja", anchor=(0.0, 1.0), blur=None)
    klad(st, "kalendarz", _kalendarz(kartka=kartka), KAL_X, KAL_Y, P_SC + 0.008, w=150, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=0.6 * math.sin(t * 2), blur=None)
    klad(st, "dywan", _dywan(), 560, 612, P_SC + 0.17, w=800, rodzaj="dekoracja", anchor=(0.5, 0.0), cien=None, blur=None)
    # telewizor: obraz pod wyciętym ekranem, poświata przed nim
    k = TV_H / 330
    ex, ey = TV_X - 165 * k + 132 * k, 690 - 330 * k + 152 * k
    im = _snieg(int(t * 12) % 4) if ekran == "snieg" else _rozdzial(wisi=round(wisi * 2) / 2)
    with u.obiekt("ekran", "dekoracja", rzad="przy_scianie", p=P_TV - 0.001):
        st.put(KL.spr(f"ekran {id(im)}", im, rim=0, crop=False, pad=0), ex, ey, P_TV - 0.001, w=200 * k, anchor=(0.5, 0.5), shadow=None, blur=0)
    with u.obiekt("telewizor", "mebel", rzad="przy_scianie", p=P_TV):
        cien_na(st, TV_X, 690, 380, P_TV - 0.002, 0.5, sy=0.12)
        st.put(KL.spr("telewizor", _telewizor(), crop=False, pad=0), TV_X, 690, P_TV, w=330 * k, anchor=(0.5, 1.0), shadow=(7, 10, 10, 0.45), blur=0)
    if ekran != "snieg":
        u.napis("ekran", (0.10, 0.12, 0.90, 0.40), "CHAPTER 8", oprocz=("telewizor",))
    swieci(st, ex, ey, 520, P_TV + 0.001, alpha=0.20 + 0.03 * math.sin(t * 31), barwa=(0.8, 0.95, 1.0))
    return ex, ey


def cz_flash_chce():
    fl, rem = sl("flash_chce", "Flash"), sl("flash_chce", "remake")
    return dict(start=fl - 0.12, nad=fl + 0.42, lapie=rem + 0.02, skoki=[0.36 * i for i in range(1, 4) if 0.36 * i < fl + 0.1])


def s_flash_chce(st, w, t, T):
    """Chłopiec skacze na poduszce; rakieta wylatuje z ekranu na drucie, osmala mu grzywkę, zatacza koło i wpada w ramiona."""
    cz = cz_flash_chce()
    t0, nad, lap = cz["start"], cz["nad"], cz["lapie"]
    tl = min(1.0, (lap - nad) / 3.38)   # lot rakiety w tempie lektora: między grzywką a „remake”
    X, H_ = 800, 250
    kadr(st, t, T, "PO", na=(652, 420), ruch_="stoi", pf=P_LALKI, seed=2, drift=0.5, mnoznik=1.2 + 0.03 * A.okno(t, 0, lap), wejscie=(-70, 14, 0.5))
    najazd(st, t, lap - 0.05, (X + 6, 478), P_LALKI, m=1.62, dl=0.4)
    ex, ey = scena(st, t)
    u = uk(st, t)
    skacze = 1.0 - A.okno(t, t0 + 0.1, nad)
    f = (t + 0.09) / 0.36
    lift = 40 * abs(math.sin(math.pi * f)) * skacze + 16 * abs(math.sin(math.pi * (t - lap) / 0.3)) * (t > lap + 0.1) * (1 - A.okno(t, lap + 0.7, lap + 0.72))
    klad(st, "poduszka", _poduszka(), X, 690, P_LALKI - 0.003, w=196, sy=1.0 - 0.22 * (1 - min(1, lift / 14)) * (1 if skacze > 0 else 0.5), cien=(4, 6, 7, 0.4))
    # rakieta: z ekranu nad głową w prawo, koło na drucie i z powrotem w ramiona
    mina = [(0, "radosc"), (t0 + 0.12, "zdziwienie"), (nad - 0.04, "strach"), (nad + 0.75, "zdziwienie"), (lap - 0.12, "radosc")]
    glx, gly = X, 670 - H_ * 0.82
    rx = ry = None
    if t0 <= t:
        rx, ry = A.tor(t, (t0, (ex, ey)), (t0 + 0.24, (ex + 118, ey - 84)), (nad, (glx + 14, gly - 82)), (nad + 0.34 * tl, (1010, 296)), (nad + 0.95 * tl, (1120, 240)), (nad + 1.6 * tl, (950, 170)), (nad + 2.35 * tl, (560, 206)), (nad + 2.95 * tl, (446, 420)), (lap, (X + 8, 516)))
        a, b = A.tor(t - 0.05, (t0, (ex, ey)), (t0 + 0.24, (ex + 118, ey - 84)), (nad, (glx + 14, gly - 82)), (nad + 0.34 * tl, (1010, 296)), (nad + 0.95 * tl, (1120, 240)), (nad + 1.6 * tl, (950, 170)), (nad + 2.35 * tl, (560, 206)), (nad + 2.95 * tl, (446, 420)), (lap, (X + 8, 516)))
        prawo = 1.0 if t < nad + 1.0 * tl or t > nad + 2.62 * tl else -1.0
        sx = A.tor(t, (nad + 0.86 * tl, 1.0), (nad + 1.1 * tl, -1.0), (nad + 2.5 * tl, -1.0), (nad + 2.74 * tl, 1.0))
        rot = max(-34, min(34, math.degrees(math.atan2(ry - b, max(6.0, abs(rx - a)))))) * prawo * (1 - A.okno(t, lap - 0.15, lap)) - 4 * A.okno(t, lap - 0.15, lap)
        sk = 0.24 + 0.76 * A.gladko(A.okno(t, t0, t0 + 0.34))
        for i in range(5):  # ogon dymu
            q = t - 0.05 * (i + 1)
            if t0 + 0.1 < q < lap - 0.1:
                c, d = A.tor(q, (t0, (ex, ey)), (t0 + 0.24, (ex + 118, ey - 84)), (nad, (glx + 14, gly - 82)), (nad + 0.34 * tl, (1010, 296)), (nad + 0.95 * tl, (1120, 240)), (nad + 1.6 * tl, (950, 170)), (nad + 2.35 * tl, (560, 206)), (nad + 2.95 * tl, (446, 420)), (lap, (X + 8, 516)))
                st.put(SW._klebek(), c - 82 * sx * sk, d + 3 * i, P_LALKI + 0.004, h=(13 + 6 * i) * sk, anchor=(0.5, 0.5), alpha=0.75 - 0.14 * i, rot=40 * i, shadow=None, blur=0)
        if t < lap - 0.02:
            st.line([(rx - 30, ry - 230 - (ry - 100) * 0.7), (rx, ry - 20 * sk)], P_LALKI + 0.004, width=1.5, color=(70, 58, 48), alpha=0.8)
        klad(st, "rakieta", rakieta(), rx, ry, P_LALKI + (0.0035 if t < lap - 0.1 else 0.0008), w=196 * sk, anchor=(0.5, 0.5), rot=rot, sx=sx, z=0.03)
    # chłopiec: patrzy na ekran, potem wodzi wzrokiem za rakietą
    fl = A.tor(t, (nad - 0.02, -1.0), (nad + 0.2, 1.0), (nad + 1.75 * tl, 1.0), (nad + 1.97 * tl, -1.0), (lap - 0.02, -1.0))
    tuli = A.ruch(A.okno(t, lap - 0.42, lap + 0.04), 0.05, 0.03)
    kat = 118 + 22 * math.sin(t * 17) if skacze > 0.05 else 28 + 10 * math.sin(t * 4)

    def do_rakiety(dx, reka="przod"):
        def g(szk):
            a = A.dlon_z_kata(szk, kat, reka)
            return a[0] + (X + dx - a[0]) * tuli, a[1] + (524 - a[1]) * tuli
        return g
    szk = u.lalka("Lucas (chłopiec)", "lucas_dz", X, H_, y=664 - lift, flip=fl, lean=-5 * A.puls(t, nad - 0.1, 0.1, 0.12, 0.3) * (1 if fl > 0 else -1), przod=do_rakiety(-34) if tuli > 0 else kat, tyl=do_rakiety(30, "tyl") if tuli > 0 else kat * 0.9 + 6,
                  mina=mina, wejscie=False, kiwa=-9 * A.puls(t, nad + 0.1, 0.2, 2.2, 0.3) + 9 * A.okno(t, lap, lap + 0.3))
    if t >= nad and szk:
        gx, gy = szk["punkt_g"](182, 66)
        klad(st, "osmalona grzywka", _spalona(), gx, gy, P_LALKI + 0.0012, w=30, anchor=(0.5, 0.7), z=0.09, sx=szk["flip"], cien=None)
        for i in range(3):
            q = (t - nad) * 0.8 - 0.28 * i
            if 0 < q < 1.0:
                st.put(SW._klebek(), gx + 7 * math.sin(q * 9 + i), gy - 14 - 60 * q, P_LALKI + 0.002, h=10 + 20 * q, anchor=(0.5, 0.5), alpha=0.7 * (1 - q), tint=(0.5, 0.48, 0.48), shadow=None, blur=0)
    kreski(st, t, nad, glx + 10, gly - 6, P_LALKI + 0.006, r=52, ile=9, trwa=0.2)
    kreski(st, t, lap, X, 516, P_LALKI + 0.006, r=96, ile=12, trwa=0.22)
    podpis(st, t, "GEORGE LUCAS", X + 176, 566, t0=0.12, trwanie=2.9)
    if t0 - 0.02 <= t < t0 + 0.2:
        swieci(st, ex, ey, 420, P_TV + 0.003, alpha=0.7 * (1 - A.okno(t, t0, t0 + 0.2)), barwa=(1, 0.95, 0.8))
    rampa(st)
    swieci(st, 660, 330, 900, P_LALKI + 0.02, alpha=0.10, barwa=(1.0, 0.9, 0.66))
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.95), dim=1.05)
    odslona(st, t, 1)


def cz_serial_srodek():
    ch, wa = sl("serial_srodek", "chapters"), sl("serial_srodek", "walked")
    return dict(zrywa=0.34, tabl=ch - 0.05, wraca=wa - 0.05, znika=wa + 0.62, zaglada=wa + 1.05)


def s_serial_srodek(st, w, t, T):
    """Chłopiec biegnie z miską, zrywa SATURDAY; na ekranie już CHAPTER 8; cofa się za drzwi i sprawdza, czy to ten pokój."""
    cz = cz_serial_srodek()
    zr, ch, wr, zn, zg = cz["zrywa"], cz["tabl"], cz["wraca"], cz["znika"], cz["zaglada"]
    kadr(st, t, T, "PO", na=(862, 400), ruch_="stoi", pf=P_LALKI, seed=3, drift=0.5, mnoznik=1.40 + 0.04 * A.okno(t, 0, T), wejscie=(110, 0, 0.45))
    k = najazd(st, t, ch - 0.22, (TV_X - 20, 512), P_TV, m=1.95, dl=0.3, t1=wr - 0.42, dl1=0.42)  # noqa: F841
    ekran = "rozdzial" if t > ch - 0.24 else "snieg"
    ex, ey = scena(st, t, ekran=ekran, kartka=t < zr, wisi=math.sin(t * 5))
    if t < zr - 0.02:
        uk(st, t).napis("kalendarz", (0.1, 0.22, 0.9, 0.34), "SATURDAY", oprocz=("Lucas (chłopiec)",))
    u = uk(st, t)
    # chłopiec: bieg od drzwi w lewo, potem tyłem przez próg na korytarz, chowa się za framugą i wygląda zza niej
    kor = t >= zn
    x = A.tor(t, (0.0, 868), (0.36, 836), (1.05, 640), (wr, 640), (zn, 1046)) if not kor else A.tor(t, (zn, 1046), (zn + 0.24, 1172), (zg - 0.06, 1172), (zg + 0.16, 1094), przestrzal=0.05)
    bieg = t < 1.05 or wr < t < zn + 0.24
    fl = -1.0
    H_ = 250 if not kor else 262

    def reka_kal(szk):  # po kartkę kalendarza
        a = A.dlon_z_kata(szk, 40, "tyl")
        q = A.puls(t, zr - 0.24, 0.22, 0.03, 0.25)
        dx, dy = KAL_X + 4 - szk["bark_tyl"][0], 330 - szk["bark_tyl"][1]
        d, L = math.hypot(dx, dy), sum(szk["L"]) - 2
        c = (szk["bark_tyl"][0] + dx * min(1, L / d), szk["bark_tyl"][1] + dy * min(1, L / d))
        return a[0] + (c[0] - a[0]) * q, a[1] + (c[1] - a[1]) * q
    mina = [(0, "radosc"), (ch - 0.1, "zdziwienie"), (wr, "strach"), (zg, "zdziwienie")]
    zerka = 14 * A.puls(t, zg + 0.3, 0.12, 0.25, 0.15) - 12 * A.puls(t, zg + 0.85, 0.12, 0.35, 0.2) if kor else 0.0
    szk = u.lalka("Lucas (chłopiec)", "lucas_dz", x, H_, rzad="korytarz" if kor else "lalki", y=694 if not kor else 648, flip=fl, przod=62, tyl=reka_kal, hop=9 if bieg else 0, lean=(4 if t < 1.05 else -3) * bieg - 5 * A.okno(t, zg, zg + 0.16),
                  mina=mina, wejscie=False, kiwa=zerka, twarz_zakryta=kor and t < zg + 0.2)
    pp = szk["p"]
    klad(st, "rakieta", rakieta(), szk["korpus"](110, 330)[0], szk["korpus"](110, 340)[1], pp - 0.001, w=180, anchor=(0.5, 0.5), rot=16, sx=-1.0, z=-0.08)
    w_dloni(st, t, "miska", miska(), szk, (0.5, 0.9), 42, rot=3 * math.sin(t * 19) if bieg else 0, napis=False)
    if bieg:
        for i in range(3):  # płatki wyskakują z miski
            q = (t * 2.2 + i * 0.33) % 1.0
            hx, hy = szk["przod"]["dlon"]
            st.put(KL.spr("płatek", _platek()), hx + 18 * i - 14 + 26 * q, hy - 40 - 60 * q * (1 - q) * 2 + 34 * q * q, pp + 0.002, w=11, rot=200 * q, blur=0)
    if t >= zr:  # zerwana SATURDAY leci
        a, b, r_, sy = lisc(t, zr, KAL_X - 10, 300, KAL_X + 90, 628, 1.15, 2)
        klad(st, "kartka SATURDAY", _kartka50(), a, b, P_LALKI - 0.02 if t > zr + 0.25 else P_LALKI + 0.004, w=112, anchor=(0.5, 0.5), rot=-14 + r_, sy=sy * (1 - 0.5 * A.okno(t, zr + 0.95, zr + 1.15)))
    kreski(st, t, zr, KAL_X, 240, P_LALKI + 0.005, r=70, ile=8, trwa=0.18)
    if t > ch - 0.24:
        kreski(st, t, ch, ex, ey, P_TV + 0.004, r=120, ile=12, trwa=0.2)
    rampa(st)
    swieci(st, 1046, 420, 560, P_SC + 0.03, alpha=0.16, barwa=(1.0, 0.84, 0.5))
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.95), dim=1.05)


# =====================================================================================================================
# WARIANT C — TEN SAM POKÓJ WE WSPOMNIENIU: KANAPA, TROJE W PIŻAMACH (kurtz_serial)
# =====================================================================================================================
@KL.klocek
def _kanapa(w=560, h=260, seed=541, przod=False):
    """Kanapa z lat 50.: oparcie z guzikami, siedzisko, podłokietniki; przod — sama listwa siedziska i nóżki."""
    k = (176, 92, 70)
    if przod:
        return KL.sklej(w, h, [(KL.R(46, 150, w - 46, 206), KL.sh(k, 0.92), dict(edge=2, shade=0.15)), (KL.R(40, 200, w - 40, 226), KL.sh(k, 0.7), GL2), (KL.P([(60, 224), (84, 224), (76, h - 2), (66, h - 2)]), (110, 74, 46), GL), (KL.P([(w - 84, 224), (w - 60, 224), (w - 66, h - 2), (w - 76, h - 2)]), (110, 74, 46), GL),
                               (KL.M(KL.R(4, 104, 56, 214), KL.E(30, 104, 27, 20)), KL.sh(k, 1.1), dict(edge=2, shade=0.2)), (KL.M(KL.R(w - 56, 104, w - 4, 214), KL.E(w - 30, 104, 27, 20)), KL.sh(k, 1.1), dict(edge=2, shade=0.2))], seed)
    im = KL.sklej(w, h, [(KL.M(KL.R(34, 26, w - 34, 190), KL.E(70, 32, 40, 26), KL.E(w - 70, 32, 40, 26)), KL.sh(k, 0.96), dict(edge=3, shade=0.12)), (KL.R(44, 134, w - 44, 176), KL.sh(k, 1.16), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=KL.sh(k, 0.62) + (255,)) for x in range(96, w - 60, 74) for y in (62, 100)])


def cz_kurtz_serial():
    sa, mi = sl("kurtz_serial", "saturday"), sl("kurtz_serial", "missed")
    return dict(siada=0.12, dosiada=sa + 0.05, chrup=[sa + 1.25, sa + 1.55, sa + 1.85], gasnie=mi + 0.02, glowy=mi + 0.16)


def s_kurtz_serial(st, w, t, T):
    """Chłopiec z miską siada przed telewizorem; dosiadają się dorosły Lucas i Kurtz w takich samych piżamach; CHAPTER 8 gaśnie, troje przechyla głowy."""
    cz = cz_kurtz_serial()
    si, do, ga, gl = cz["siada"], cz["dosiada"], cz["gasnie"], cz["glowy"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 640), (do + 0.5, 700), (ga, 716)), 428), ruch_="stoi", pf=P_LALKI, seed=35, drift=0.4, mnoznik=1.20 + 0.08 * A.gladko(A.okno(t, do + 0.4, ga)), wejscie=(-40, 0, 0.4))
    najazd(st, t, gl + 0.02, (846, 402), P_LALKI, m=1.47, dl=0.42)
    u = uk(st, t)
    krzyw = 24 * A.ruch(A.okno(t, ga, ga + 0.4), 0.0, 0.25)
    ex, ey = scena(st, t, ekran="rozdzial", wisi=krzyw)
    ciemno = A.gladko(A.okno(t, ga + 0.55, ga + 0.85))
    if ciemno > 0:
        with u.obiekt("ekran gaśnie", "dekoracja", rzad="przy_scianie", p=P_TV - 0.0005):
            st.put(KL.spr("ekran gaśnie", _czern(), rim=0, crop=False, pad=0), ex, ey, P_TV - 0.0005, w=200 * TV_H / 330, anchor=(0.5, 0.5), alpha=0.9 * ciemno, shadow=None, blur=0)
    KX_, KY_ = 850, 704
    ug = sum(A.puls(t, q, 0.06, 0.03, 0.22) for q in (si + 0.18, do + 0.42, do + 0.60))
    klad(st, "kanapa", _kanapa(), KX_, KY_, P_LALKI - 0.004, w=560, sy=1 - 0.02 * ug, rodzaj="mebel", rzad="lalki")
    SIE = KY_ - 260 + 150 + 5 * ug
    przech = 21 * A.ruch(A.okno(t, gl, gl + 0.34), 0.0, 0.06)

    def je(q0, faza):  # ręka z łyżką: z miski do ust i z powrotem
        return max(A.puls(t, q0, 0.20, 0.10, 0.22), A.puls(t, q0 + 1.05 + faza, 0.20, 0.10, 0.22) * (t < gl))
    osoby = (("Lucas (chłopiec)", "lucas_dz", KX_, 250, si, cz["chrup"][1]), ("Lucas", "lucas77p", KX_ - 146, 366, do + 0.42, cz["chrup"][0]), ("Gary Kurtz", "kurtz_p", KX_ + 146, 372, do + 0.60, cz["chrup"][2]))
    for i, (nz, key, x, h_, siad, chr_) in enumerate(osoby):
        dorosly = i > 0
        if dorosly:  # wchodzą: Lucas z lewej zza telewizora, Kurtz z prawej z korytarza
            t0 = do - (1.0 if i == 1 else 0.55)
            if t < t0:
                continue
            r = A.chod(t, (t0, x + (-690 if i == 1 else 420)), (siad - 0.16, x))
            if t < siad - 0.16:
                xx, y, sd, ng, hop, ln = r["x"], STOPY - 6, False, None, r["hop"], r["lean"]
            else:
                q = A.okno(t, siad - 0.16, siad)
                ys = y_siedzi(key, h_, SIE + 26)
                xx, y, sd, ng, hop, ln = x, STOPY - 6 + (ys - STOPY + 6) * A.gladko(q), q > 0.5, STOPY - 4 if q > 0.5 else None, 0, 0
        else:
            q = A.okno(t, 0.0, siad)
            podsk = 24 * A.puls(t, do + 0.42, 0.10, 0.02, 0.16) + 30 * A.puls(t, do + 0.62, 0.10, 0.02, 0.18)
            ys = y_siedzi(key, h_, SIE + 14)
            xx, y, sd, ng, hop, ln = x - 30 * (1 - A.gladko(q)), ys - 46 * (1 - q) - podsk, True, KY_ - 14 - podsk * 0.9 - 40 * (1 - q), 0, 0
        idzie = dorosly and t < siad - 0.16
        fl = -1.0 if not (i == 1 and idzie) else 1.0
        j_ = je(chr_, 0.12 * i)

        def lyzka(s, j_=j_):
            a, b = s["punkt"](206, 300), s["punkt"](214, 170)
            return a[0] + (b[0] - a[0]) * j_, a[1] + (b[1] - a[1]) * j_
        s = u.lalka(nz, key, xx, h_, y=y, flip=fl, siedzi=sd, nogi=ng, hop=hop, lean=ln, przod=blisko(lyzka), tyl=blisko(lambda s: s["punkt"](212, 326), "tyl"), mina=[(0, "radosc"), (do + 0.3, "zdziwienie" if i == 0 else "radosc"), (do + 1.1, "radosc"), (ga, "zdziwienie")], wejscie=False, kiwa=przech - 6 * j_)
        mx, my = s["punkt"](214, 330)
        klad(st, f"miska: {nz}", miska(), mx, my + 16, s["p"] + 0.0026, w=50 if i == 0 else 62, z=0.05, cien=(3, 4, 5, 0.4))
        hx, hy = s["przod"]["dlon"]
        if j_ > 0.02:
            klad(st, f"łyżka: {nz}", _lyzka(), hx + 4 * fl, hy, s["p"] + 0.0030, w=40, anchor=(0.2, 0.5), sx=fl, rot=-26 * fl, z=0.06, cien=(2, 3, 3, 0.35))
    klad(st, "kanapa (przód)", _kanapa(przod=True), KX_, KY_, P_LALKI + 0.0004, w=560, sy=1 - 0.02 * ug, rodzaj="mebel", rzad="lalki", cien=(6, 8, 10, 0.35))
    swieci(st, ex + 60, ey, 760, P_LALKI + 0.012, alpha=0.16 * (1 - 0.8 * ciemno), barwa=(0.8, 0.94, 1.0), sy=0.8)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.02, 1.0, 0.97), dim=1.05 - 0.10 * ciemno)


@KL.klocek
def _czern(w=200, h=172):
    im = Image.new("RGBA", (w, h), (20, 24, 26, 255))
    ImageDraw.Draw(im).ellipse([w / 2 - 5, h / 2 - 3, w / 2 + 5, h / 2 + 3], fill=(220, 236, 240, 255))
    return im


@KL.klocek
def _lyzka(w=60, h=16):
    return KL.sklej(w, h, [(KL.R(2, 6, 42, 10), (186, 190, 194), GL), (KL.E(48, 8, 10, 6), (206, 210, 214), GL)], 543)

