"""Pustynia w Tunezji (`pustynia76`): wydmy na trzech planach, kamera na saniach, jedyny parasol, jedna chmura (`pustynia_deszcz`, otwiera akt 3)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, RECE, STOPY, TLO, Image, ImageDraw, math, np

OCHRA, NIEBO, OLOW, KOSZULE = (223, 174, 91), (124, 192, 222), (89, 98, 110), (245, 237, 219)


def zbocze(x):
    """Wysokość grzbietu wydmy, po której idzie ekipa (wznosi się w prawo)."""
    return 694 - 0.115 * (x - 100)


@KL.klocek
def _niebo_p(w=2300, h=960, seed=1301):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), NIEBO, TLO), (KL.E(820, 420, 92, 92), (255, 240, 190), GL), (KL.E(820, 420, 68, 68), (255, 226, 130), GL)], seed)
    return im


@KL.klocek
def _wydma(i=0, w=2400, h=420, seed=1303):
    """Jeden plan wydm: grzbiet, strona w cieniu, zmarszczki piasku."""
    k = KL.mix(OCHRA, (236, 214, 176), 0.55 - 0.25 * i)
    r = np.random.default_rng(seed + i)
    f1, f2 = r.uniform(0, 6), r.uniform(0, 6)
    y = lambda x: 96 - 62 * math.sin(x / (210 + 40 * i) + f1) - 22 * math.sin(x / (118 + 30 * i) + f2)
    im = KL.sklej(w, h, [(KL.P([(x, y(x)) for x in range(0, w + 1, 16)] + [(w, h), (0, h)]), k, dict(kind="gladki", edge=2, contrast=0.8))], seed + i)
    cienie = []  # zawietrzna strona każdego grzbietu: miękki sierp w cieniu
    for x in range(40, w - 40, 8):
        if y(x) < y(x - 8) and y(x) <= y(x + 8):
            dol = x
            while dol < w - 8 and y(dol + 8) > y(dol):
                dol += 8
            gr = [(q, y(q) + 2) for q in range(x, dol + 1, 8)]
            hh = 190
            luk = [(dol + (x - dol) * q + 60 * math.sin(math.pi * q) * (1 - q), y(dol) + 8 + (hh - 40) * math.sin(math.pi * q * 0.9) * (1 - 0.35 * q) + (y(x) - y(dol)) * q ** 2.2) for q in np.linspace(0, 1, 18)]
            if len(gr) > 4:
                cienie.append((KL.P(gr + luk[1:-1]), KL.sh(k, 0.84), dict(kind="gladki", cien=0, contrast=0.6, edge=0)))
    if cienie:
        im2 = KL.sklej(w, h, cienie, seed + 9 + i)
        a, b = np.asarray(im).copy(), np.asarray(im2.crop((0, 0, w, h)))
        m = (b[..., 3:4] / 255.0) * (a[..., 3:4] / 255.0)
        a[..., :3] = (a[..., :3] * (1 - m) + b[..., :3] * m).astype(np.uint8)
        im = Image.fromarray(a, "RGBA")

    def rys(d):
        for _ in range(60):
            x, y = r.uniform(0, w - 160), r.uniform(190, h - 10)
            d.line([(x + q * 12, y + 3 * math.sin(q * 0.8)) for q in range(int(r.uniform(6, 14)))], fill=KL.sh(k, 0.8) + (150,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _wydma_przod(w=2400, h=560, seed=1311):
    """Wydma z przodu: grzbiet po przekątnej (ta sama linia co zbocze()); x = 0 arkusza to −500 sceny, y = 0 to 420."""
    k = OCHRA
    y = lambda x: zbocze(x - 500) - 420 - 6 + 4 * math.sin(x / 90)
    im = KL.sklej(w, h, [(KL.P([(x, y(x)) for x in range(0, w + 1, 40)] + [(w, h), (0, h)]), k, dict(kind="gladki", edge=3, contrast=1.0))], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(130):
            x = r.uniform(0, w - 200)
            yy = y(x) + r.uniform(24, 260)
            d.line([(x + q * 12, yy - 0.115 * q * 12 + 3 * math.sin(q * 0.9)) for q in range(int(r.uniform(5, 15)))], fill=KL.sh(k, 0.82) + (170,), width=2)
        for x in range(520, 1180, 34):  # ślady sań i butów
            d.line([(x, y(x) + 16), (x + 22, y(x + 22) + 16)], fill=KL.sh(k, 0.72) + (150,), width=4)
    return KL.warstwa(im, rys)


@KL.klocek
def _kamera(w=230, h=250, seed=1313):
    """Kamera filmowa z dwoma okrągłymi kasetami na drewnianym statywie, na saniach."""
    c = (72, 72, 80)
    dr = (150, 104, 62)
    parts = [(KL.L([(w * 0.5, 116), (w * 0.20, h - 22)], 11), dr, GL), (KL.L([(w * 0.5, 116), (w * 0.52, h - 20)], 11), KL.sh(dr, 0.8), GL), (KL.L([(w * 0.5, 116), (w * 0.82, h - 22)], 11), dr, GL),
             (KL.P([(4, h - 30), (w - 26, h - 24), (w - 4, h - 40), (w - 2, h - 26), (w - 22, h - 6), (12, h - 6)]), KL.sh(dr, 0.9), GL2),
             (KL.E(w * 0.36, 32, 30, 28), KL.sh(c, 0.85), GL2), (KL.E(w * 0.60, 32, 30, 28), KL.sh(c, 0.85), GL2), (KL.E(w * 0.36, 32, 9, 9), (190, 186, 176), GL), (KL.E(w * 0.60, 32, 9, 9), (190, 186, 176), GL),
             (KL.R(w * 0.24, 56, w * 0.72, 112), c, dict(edge=2, shade=0.2)), (KL.P([(w * 0.72, 66), (w * 0.90, 60), (w * 0.90, 104), (w * 0.72, 98)]), KL.sh(c, 1.35), GL2), (KL.R(w * 0.90, 56, w * 0.95, 108), KL.sh(c, 0.7), GL), (KL.R(w * 0.14, 74, w * 0.24, 88), (190, 186, 176), GL)]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def chmura(w=560, h=250, kol=OLOW, seed=1315):
    """Jedna ołowiana chmura z grubego papieru."""
    par = [(KL.M(KL.E(w * 0.22, h * 0.62, w * 0.19, h * 0.25), KL.E(w * 0.42, h * 0.42, w * 0.21, h * 0.36), KL.E(w * 0.64, h * 0.46, w * 0.19, h * 0.31), KL.E(w * 0.82, h * 0.64, w * 0.16, h * 0.22), KL.R(w * 0.2, h * 0.6, w * 0.84, h * 0.87)), kol, dict(edge=3, shade=0.25)),
           (KL.M(KL.E(w * 0.34, h * 0.70, w * 0.14, h * 0.15), KL.E(w * 0.55, h * 0.70, w * 0.16, h * 0.17), KL.E(w * 0.73, h * 0.74, w * 0.12, h * 0.12)), KL.sh(kol, 0.84), dict(edge=2, shade=0.2))]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _kropla(w=12, h=78, seed=1317):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(w / 2 + 2, 2), (w / 2 - 2, h - 6)], fill=(206, 224, 236, 255), width=4)
    d.ellipse([w / 2 - 5, h - 12, w / 2 + 3, h - 2], fill=(224, 238, 246, 255))
    return im


@KL.klocek
def _rozprysk(w=44, h=22):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for a, b in (((22, 20), (8, 6)), ((22, 20), (22, 2)), ((22, 20), (36, 7))):
        d.line([a, b], fill=(224, 238, 246, 235), width=3)
    return im


def cz_pustynia_deszcz():
    return dict(chmura=sl("pustynia_deszcz", "desert") - 0.05, staja=sl("pustynia_deszcz", "desert") + 0.35, leje=sl("pustynia_deszcz", "rain"), parasol=sl("pustynia_deszcz", "rain") + 0.42)


def s_pustynia_deszcz(st, w, t, T):
    """Ekipa ciągnie kamerę na saniach pod górę; wsuwa się jedna chmura i leje. Jedyny parasol idzie nad kamerę, ludzie mokną."""
    cz = cz_pustynia_deszcz()
    ch, sta, le, pa = cz["chmura"], cz["staja"], cz["leje"], cz["parasol"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 600), (sta, 660), (pa, 650), (T, 640)), 412 - 14 * A.gladko(A.okno(t, ch, ch + 1.2))), ruch_="stoi", pf=P_LALKI, seed=27, drift=0.5, mnoznik=1.05 + 0.13 * A.gladko(A.okno(t, 0.2, ch)) - 0.08 * A.gladko(A.okno(t, ch, ch + 1.2)), wejscie=(0, 0, 0.1))
    u = uk(st, t)
    mok = A.gladko(A.okno(t, le, le + 0.5))
    cie = A.gladko(A.okno(t, ch, ch + 1.7))
    tlo(st, _niebo_p(), p=0.36)
    klad(st, "wydmy dalekie", _wydma(0), CX, 640, 0.42, w=2600, h=None, rodzaj="dekoracja", blur=None, cien=None, haze=0.25)
    klad(st, "wydmy bliższe", _wydma(1), CX - 160, 720, 0.50, w=2500, rodzaj="dekoracja", blur=None, cien=(0, -4, 12, 0.25), sx=-1)
    with u.obiekt("wydma", "dekoracja", rzad="podloga", p=P.droga):
        st.put(KL.spr("wydma", _wydma_przod(), rim=0, crop=False, pad=0), -500, 420, P.droga, w=2400, anchor=(0.0, 0.0), shadow=(0, -5, 14, 0.3))
    # kamera na saniach; ekipa ciągnie za linę, potem staje i patrzy w górę
    SX = A.tor(t, (-0.4, 330), (sta, 640))
    ide = t < sta - 0.05
    SY = zbocze(SX) + 2 + 2.0 * abs(math.sin(t * 11)) * ide
    rk = -6.5 + 1.2 * math.sin(t * 11) * ide
    klad(st, "kamera na saniach", _kamera(), SX, SY + 8, P_LALKI - 0.002, w=196, rot=rk * 0.6, cien=(9, 7, 10, 0.45))
    lina = (SX + 88, SY - 26)

    def idzie(dx):
        r = A.chod(t, (-0.4, 330 + dx), (sta, 640 + dx))
        return r
    wdol = lambda q: math.sin(t * 6 + q)
    # Lucas na przedzie: kapelusz ze stemplem, scenariusz pod pachą
    r = idzie(392)
    gora = A.gladko(A.okno(t, ch + 0.5, ch + 0.9))
    x = r["x"]
    L = u.lalka("Lucas", "lucas75", x, 306, y=zbocze(x) + 4, flip=1.0 if t < ch + 0.35 else -1.0, hop=r["hop"], lean=5 * ide - 4 * gora,
                przod=blisko(lambda s: (s["punkt"](236, 300)[0] + (s["punkt"](272, 196)[0] - s["punkt"](236, 300)[0]) * mok, s["punkt"](236, 300)[1] + (s["punkt"](272, 196)[1] - s["punkt"](236, 300)[1]) * mok)), tyl=10 + 14 * math.sin(t * 9) * ide,
                mina=[(0, "neutral"), (ch + 0.4, "zdziwienie"), (le, "zmeczenie")], wejscie=False, kiwa=-9 * gora * (1 - mok) + 8 * mok)
    kapelusz_na(st, t, L, stempel_=True)
    # dwoje ciągnie linę
    for nz, key, dx, q in (("ekipa z przodu", "ekipa1", 268, 0.0), ("ekipa z liną", "ekipa3", 176, 1.3)):
        r = idzie(dx)
        x = r["x"]
        pusc = A.gladko(A.okno(t, sta, sta + 0.3))
        dl = lambda s, dy=0: (s["punkt"](126, 268 + dy)[0] + (s["punkt"](238, 316)[0] - s["punkt"](126, 268)[0]) * pusc, s["punkt"](126, 268 + dy)[1] + 20 * pusc)
        s = u.lalka(nz, key, x, 304 + 8 * (dx == 176), y=zbocze(x) + 6, flip=1.0, hop=r["hop"], lean=11 * ide - 5 * gora + 2 * mok * wdol(q), przod=blisko(lambda z: dl(z)), tyl=blisko(lambda z: dl(z, 14), "tyl"), mina=[(0, "zlosc"), (sta, "zmeczenie"), (ch + 0.5 + 0.15 * q, "zdziwienie"), (le + 0.08 * q, "strach")], wejscie=False, kiwa=4 * wdol(q) - 10 * gora * (1 - mok))
        if t < sta + 0.1:
            hx, hy = s["przod"]["dlon"]
            st.line([lina, ((lina[0] + hx) / 2, (lina[1] + hy) / 2 + 4), (hx, hy)], P_LALKI + 0.0008, width=3.2, color=(150, 118, 76), alpha=1.0, z=0.03)
            lina = (hx, hy)
    # z tyłu ktoś pcha sanie i trzyma nad sobą jedyny parasol; w ulewie parasol idzie nad kamerę
    r = idzie(-150)
    prz = A.gladko(A.okno(t, pa - 0.12, pa + 0.32))
    x = r["x"] + 66 * prz
    s = u.lalka("ekipa z parasolem", "ekipa2", x, 306, y=zbocze(x) + 6, flip=1.0, hop=r["hop"] + 5 * (0 < prz < 1), lean=8 * ide + 5 * prz, przod=blisko(lambda z: (z["punkt"](236, 236)[0] + 30 * prz, z["punkt"](236, 236)[1] - 34 * prz)), tyl=blisko(lambda z: (z["punkt"](250, 320)[0], z["punkt"](250, 320)[1]), "tyl") if ide else 12,
                mina=[(0, "radosc"), (ch + 0.7, "zdziwienie"), (le, "strach"), (pa + 0.4, "zmeczenie")], wejscie=False, kiwa=5 * wdol(2.0))
    hx, hy = s["przod"]["dlon"]
    klad(st, "parasol", parasol(), hx - 2, hy + 16, s["p"] + 0.0016, w=214, rot=(-12 + 2 * math.sin(t * 3)) * (1 - prz) + 17 * prz, z=0.05, cien=(8, 12, 12, 0.35))
    # chmura na nitkach i jej cień
    if t > ch - 0.05:
        e = A.gladko(A.okno(t, ch - 0.05, ch + 1.7))
        cx_ = 1560 + (690 - 1560) * e + 7 * math.sin(t * 1.4)
        cy_ = 158 + 5 * math.sin(t * 1.9)
        cien_na(st, cx_ + 30, 640, 900, P.droga + 0.001, sila=0.42 * cie, sy=0.20)
        for dx in (-150, 160):
            st.line([(cx_ + dx, -120), (cx_ + dx * 0.96, cy_ - 60)], P_LALKI - 0.0085, width=1.6, color=(60, 56, 60), alpha=0.75)
        klad(st, "chmura", chmura(), cx_, cy_, P_LALKI - 0.008, w=600, anchor=(0.5, 0.5), rot=1.2 * math.sin(t * 1.2), cien=(10, 18, 18, 0.35), blur=0)
        if t > le - 0.06:
            rg = np.random.default_rng(5)
            for i in range(96):
                x0, faza, v = rg.uniform(400, 1000), rg.random(), rg.uniform(1.9, 2.5)
                q = (t - le) * v - faza * 0.9
                if q < 0:
                    continue
                q %= 1.0
                if prz > 0.5 and abs(x0 - SX - 6) < 96:
                    continue
                y0, y1 = 236, zbocze(x0) + rg.uniform(-6, 40)
                # nad kamerą chroni parasol
                y = y0 + (y1 - y0) * q
                klad(st, f"kropla {i}", _kropla(), x0 - 16 * q, y, P_LALKI - 0.0055, h=58, rodzaj="dekoracja", anchor=(0.5, 1.0), rot=3, cien=None, alpha=0.9, blur=0)
                if q > 0.86:
                    klad(st, f"rozprysk {i}", _rozprysk(), x0 - 16, y1 + 2, P_LALKI + 0.0075, w=26, rodzaj="dekoracja", cien=None, alpha=0.8, blur=0)
    podpis(st, t, "TUNISIA, 1976", 880, 190, t0=0.55, trwanie=2.3)
    rampa(st)
    odslona(st, t, 3)
    k = 0.62 * cie + 0.38 * mok
    swiatlo(st, w, t, barwa=(1.07 - 0.20 * k, 1.0 - 0.06 * k, 0.88 + 0.16 * k), dim=1.08 - 0.12 * k)
