"""Rząd okienek podawczych (`okienko`): drewniana ścianka z okienkami i roletami, lada, lastryko, barierki ze sznurem.

Warianty w jednym pliku: A — rząd okienek w poprzek sceny, ostre światło z góry (`d_cztery`). B (2008, Lucas za szybą),
C (okienko od środka, noc) i D (odbicie w szybie) dochodzą z aktem 6 w tym pliku.
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, CZERWIEN, KL, P_LALKI, POD_Y, STOPY, ZLOTO, Image, math, np

DREWNO, SZKLO, LASTRYKO, SWIATLO = (112, 78, 52), (93, 107, 95), (185, 180, 166), (246, 239, 207)
P_SC4, P_LADA, P_OKL = 0.60, P_LALKI - 0.022, P_LALKI - 0.010
OKNA = (92, 357, 622, 887, 1152)  # środki okienek
OK_Y0, OK_W, OK_H = 176, 196, 262  # góra otworu, wymiary otworu
LADA_Y = 500  # wierzch lady (stoi na niej okładka)


@KL.klocek
def _scianka(w=2300, h=1000, seed=301):
    """Drewniana ścianka urzędu: górny pas z listwą, słupki między okienkami, dolne płyciny. x = 0 arkusza to x = −510 sceny."""
    d0 = DREWNO
    parts = [(KL.R(0, 0, w, h), d0, dict(kind="gladki", contrast=1.2, rough=0, cien=0)),
             (KL.R(0, 0, w, 250), (150, 152, 134), dict(kind="gladki", contrast=1.0, rough=0, cien=0)),
             (KL.R(-4, 244, w + 4, 276), KL.sh(d0, 1.35), dict(kind="gladki", edge=2)), (KL.R(-4, 292, w + 4, 304), KL.sh(d0, 0.75), dict(kind="gladki", edge=1))]
    for x in OKNA + (OKNA[0] - 265, OKNA[-1] + 265):
        xx = x + 510
        parts += [(KL.R(xx - 147, 300, xx - 118, h), KL.sh(d0, 1.18), dict(kind="gladki", edge=2, contrast=1.1)),
                  (KL.R(xx - OK_W / 2 - 14, 300 + OK_Y0 - 164, xx + OK_W / 2 + 14, 300 + OK_Y0 + OK_H - 134), KL.sh(d0, 0.7), dict(kind="gladki", edge=2)),
                  (KL.R(xx - 104, 690, xx + 120, 790), KL.sh(d0, 0.86), dict(kind="gladki", edge=1, shade=0.2))]
    im = KL.sklej(w, h, parts, seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(150):  # słoje
            x, y = r.uniform(0, w), r.uniform(310, h)
            d.line([(x, y), (x + r.uniform(-3, 3), y + r.uniform(40, 150))], fill=KL.sh(d0, 0.7) + (70,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _okienko(w=196, h=262, seed=303, v=0):
    """Wnętrze okienka: butelkowa szyba, za nią ciepła lampa, półka z segregatorami, okrągły głośniczek i szpara na papiery."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (222, 196, 132), dict(kind="gladki", shade=0.35, contrast=0.8, rough=0)),
                         (KL.R(0, h * 0.60, w, h * 0.64), (120, 84, 56), dict(kind="gladki", edge=1)),
                         *[(KL.R(16 + i * 24, h * 0.60 - 62 + (i * 13 + v * 7) % 17, 36 + i * 24, h * 0.60), ((142, 60, 52), (84, 104, 92), (176, 136, 78), (92, 88, 110))[(i + v) % 4],
                            dict(kind="gladki", edge=1)) for i in range(5)],
                         (KL.R(0, h * 0.86, w, h), (134, 96, 62), dict(kind="gladki", edge=1))], seed + v)
    sz = Image.new("RGBA", (w, h), SZKLO + (66,))
    im.alpha_composite(sz)

    def rys(d):
        d.polygon([(18, 0), (62, 0), (10, h * 0.8), (0, h * 0.8), (0, 40)], fill=(236, 246, 232, 46))
        d.polygon([(92, 0), (108, 0), (44, h), (28, h)], fill=(236, 246, 232, 34))
        cx, cy = w / 2, h * 0.42
        d.ellipse([cx - 27, cy - 27, cx + 27, cy + 27], fill=(176, 140, 78, 255), outline=(104, 76, 40, 255), width=3)
        for a in range(0, 360, 45):
            d.ellipse([cx + 15 * math.cos(math.radians(a)) - 3, cy + 15 * math.sin(math.radians(a)) - 3, cx + 15 * math.cos(math.radians(a)) + 3, cy + 15 * math.sin(math.radians(a)) + 3], fill=(48, 34, 24, 255))
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(48, 34, 24, 255))
        d.rounded_rectangle([cx - 52, h - 30, cx + 52, h - 16], radius=6, fill=(44, 30, 24, 255))
        d.rectangle([0, 0, w - 1, h - 1], outline=(70, 46, 32, 255), width=6)
    return KL.warstwa(im, rys)


@KL.klocek
def _roleta(w=196, h=262, seed=305):
    """Płócienna roleta: pionowe zagniecenia, listwa i pętelka u dołu."""
    im = KL.sklej(w, h, [(KL.R(3, 0, w - 3, h - 14), (206, 196, 164), dict(kind="gladki", contrast=1.2, edge=1, shade=0.25)),
                         (KL.R(0, h - 24, w, h - 8), KL.sh(DREWNO, 0.8), dict(kind="gladki", edge=2))], seed)
    return KL.warstwa(im, lambda d: ([d.line([(3, y), (w - 3, y)], fill=(156, 146, 116, 120), width=2) for y in range(24, h - 26, 34)],
                                     d.arc([w / 2 - 8, h - 14, w / 2 + 8, h - 1], 0, 180, fill=(230, 220, 190, 255), width=3)))


@KL.klocek
def _lada(w=2300, h=110, seed=307):
    """Lada przed okienkami: jasny blat z kamienia, pod nim drewniany pas i mosiężna rurka."""
    return KL.sklej(w, h, [(KL.R(0, 22, w, 76), KL.sh(DREWNO, 0.85), dict(kind="gladki", edge=1, shade=0.2)), (KL.R(-6, 0, w + 6, 26), (214, 206, 186), dict(kind="gladki", edge=2, contrast=1.1)),
                           (KL.R(0, 84, w, 94), (190, 148, 76), dict(kind="gladki", edge=1))], seed)


@KL.klocek
def _slupek(w=54, h=206, seed=309):
    return KL.sklej(w, h, [(KL.E(w / 2, h - 12, 25, 11), (150, 112, 56), dict(edge=2)), (KL.R(w / 2 - 7, 24, w / 2 + 7, h - 14), (196, 152, 76), dict(kind="gladki", edge=1, shade=0.2)),
                           (KL.E(w / 2, 20, 14, 14), (214, 172, 92), dict(kind="gladki", edge=2))], seed)


@KL.klocek
def _klosz(w=190, h=250, seed=311):
    """Urzędowa lampa sufitowa: emaliowany klosz na rurce. Dno arkusza = krawędź klosza."""
    return KL.sklej(w, h, [(KL.R(w / 2 - 4, 0, w / 2 + 4, h - 70), (60, 60, 58), dict(kind="gladki", edge=1)),
                           (KL.P([(w / 2 - 26, h - 74), (w / 2 + 26, h - 74), (w - 6, h - 16), (6, h - 16)]), (74, 96, 84), dict(edge=2, shade=-0.2)),
                           (KL.R(8, h - 18, w - 8, h - 6), (252, 246, 214), dict(kind="gladki", edge=1))], seed)


@KL.klocek
def _nalesnik(w=260, h=250, seed=313):
    """Okładka zwinięta jak naleśnik: wiotki płat przewieszony przez przedramiona, falisty dół, FOUR i REJECTED na zwisie."""
    dol = [(w - 6 - i * (w - 12) / 24, h - 30 + 17 * math.sin(i * 1.05 + 0.6) - 10 * abs(i / 12 - 1)) for i in range(25)]
    pl = KL.P([(24, 14), (60, 4), (w - 64, 8), (w - 22, 20), (w - 12, 90)] + dol + [(12, 90)])
    im = KL.sklej(w, h, [(KL.P([(30, 26), (w - 26, 30), (w - 2, h - 22), (6, h - 12)]), KL.sh((222, 206, 172), 0.8), dict(kind="gladki", edge=2)), (pl, CZERWIEN, dict(kind="gladki", edge=3, contrast=1.1, shade=0.1))], seed)
    a = np.asarray(pogniec(im, seed, 0.9), np.float32).copy()  # miękkie fałdy zwisu
    x = np.arange(w, dtype=np.float32)
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    a[..., :3] *= (1 - 0.34 * y * (0.5 + 0.5 * np.cos(x * 0.105 + 0.7))[None, :])[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")

    def rys(d):
        d.line([(34, h - 66), (30, 60), (44, 22), (w - 50, 26), (w - 32, 60), (w - 30, h - 70)], fill=ZLOTO + (200,), width=3, joint="curve")
        for yy in (72, 116, 160):
            d.ellipse([15, yy - 6, 27, yy + 6], fill=(196, 152, 74, 255), outline=(110, 78, 34, 255), width=2)
    KL.warstwa(im, rys)
    for n, rot, cx, cy in ((naklejka("FOUR", 146, 64, seed=25), -13, w * 0.54, h * 0.42), (odcisk(w=170, seed=6, tlo=True), 7, w * 0.50, h * 0.68)):
        n = n.rotate(rot, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(n, (int(cx - n.size[0] / 2), int(cy - n.size[1] / 2)))
    return im


# ---------- wariant A ----------

def scena_a(st, t, zamyka=()):
    """zamyka — chwile, w których spadają rolety kolejnych okienek (indeks okienka → chwila)."""
    u = uk(st, t)
    zam = dict(zamyka)
    with u.obiekt("ścianka", "dekoracja", rzad="sciana", p=P_SC4):
        st.put(KL.spr("ścianka", _scianka(), rim=0, crop=False, pad=0), -510, -130, P_SC4, w=2300, anchor=(0.0, 0.0), shadow=None)
    for i, x in enumerate(OKNA):
        k = 0.13
        if i in zam and t > zam[i]:
            dt = A.okno(t, zam[i], zam[i] + 0.16)
            k = 0.13 + 0.87 * (dt ** 2) - 0.05 * math.sin(math.pi * A.okno(t, zam[i] + 0.16, zam[i] + 0.32))
        with u.obiekt(f"okienko {i + 1}", "dekoracja", rzad="sciana", p=P_SC4 + 0.004):
            st.put(KL.spr(f"okienko {i % 3}", _okienko(v=i % 3), rim=1, crop=False, pad=0), x, OK_Y0, P_SC4 + 0.004, w=OK_W, anchor=(0.5, 0.0), shadow=(3, 4, 4, 0.4), blur=0.5,
                   tint=None if k < 0.6 else (0.6, 0.6, 0.62))
            st.put(KL.spr("roleta", _roleta(), crop=False, pad=0), x, OK_Y0 - 2, P_SC4 + 0.008, w=OK_W, anchor=(0.5, 0.0), sy=k, shadow=(3, 5, 4, 0.45), blur=0.5)
    podloga(st, KL.podloga(2300, 200, "beton", LASTRYKO), y=POD_Y - 6)
    with u.obiekt("lada", "mebel", rzad="przy_scianie", p=P_LADA):
        st.put(KL.spr("lada", _lada(), crop=False, pad=0), CX, LADA_Y - 4, P_LADA, w=2300, anchor=(0.5, 0.0), shadow=(6, 16, 12, 0.5), blur=0)
    for i, x in enumerate((225, 1010)):
        with u.obiekt(f"lampa {i}", "dekoracja", rzad="przy_scianie", p=0.70):
            st.put(KL.spr("klosz", _klosz(), crop=False, pad=0), x, 112, 0.70, w=170, anchor=(0.5, 1.0), rot=0.8 * math.sin(t * 1.1 + i), shadow=None)
        swieci(st, x, 330, 560, 0.705, alpha=0.24, barwa=(1.0, 0.95, 0.74), sy=1.3)
    # barierki ze sznurem na pierwszym planie, po bokach
    for x0, x1 in ((-60, 150), (1105, 1330)):
        with u.obiekt(f"barierka {x0}", "mebel", rzad="przod", p=P_LALKI + 0.02):
            for x in (x0, x1):
                st.put(KL.spr("słupek", _slupek(), crop=False, pad=0), x, 700, P_LALKI + 0.02, w=52, anchor=(0.5, 1.0), blur=0.6)
            pts = [(x0 + (x1 - x0) * i / 12, 524 + 46 * math.sin(math.pi * i / 12)) for i in range(13)]
            st.line(pts, P_LALKI + 0.021, width=9, color=(134, 34, 38), alpha=1.0, z=0.1)
            st.line([(a, b - 2) for a, b in pts], P_LALKI + 0.021, width=2.4, color=(206, 92, 84), alpha=0.8, z=0.11)
    rampa(st)


OKL_X, OKL_W, OKL_H = 676, 250, 334  # okładka stojąca na ladzie: środek i wymiary
STEMPLE = ((4, -292, -5), (10, -82, 5), (-2, -34, -4), (14, -216, 9))  # środki odcisków względem dołu okładki i kąt: FOUR zostaje czytelne


def cz_d_cztery():
    four, alm, kon = sl("d_cztery", "Four"), sl("d_cztery", "almost"), koniec_kw("d_cztery")
    return dict(odrywa=0.46, four=four, odjazd=alm - 0.22, pieczatki=[alm + 0.05, alm + 0.42, alm + 0.76, alm + 1.08], duza=kon + 0.24)


def s_d_cztery(st, w, t, T):
    cz = cz_d_cztery()
    four, t_od, uderz, duza = cz["four"], cz["odrywa"], cz["pieczatki"], cz["duza"]
    alm = cz["odjazd"] + 0.22
    X, H_ = 520, 430
    # kamera: blisko okładki, przy „almost” szarpnięcie w tył do planu ogólnego
    k = 1.0 - (1.0 - A.okno(t, alm - 0.22, alm + 0.02)) ** 3
    m = 1.44 + 0.04 * A.okno(t, 0, alm) + (1.03 - 1.48) * k + 0.03 * A.okno(t, alm, T) * k
    kadr(st, t, T, "PO", na=(604 + 26 * k, 386 - 22 * k), ruch_="stoi", pf=P_LALKI, seed=5, drift=0.6, mnoznik=m, wejscie=(-60, 20, 0.5),
         wstrzas=[(x, 6 + 2 * i) for i, x in enumerate(uderz)] + [(duza, 22), (four, 3)])
    scena_a(st, t, zip((1, 3, 0, 4, 2), uderz + [duza]))
    u = uk(st, t)
    po_duzej = t >= duza + 0.03
    # okładka na ladzie: drga przy odrywaniu i przy każdym stemplu, duża pieczątka ją spłaszcza
    drga = 1.6 * math.sin(t * 42) * A.puls(t, 0.0, 0.05, t_od - 0.1, 0.12) + sum(2.4 * math.sin((t - x) * 46) * math.exp(-9 * (t - x)) for x in uderz if x <= t < x + 0.6)
    okr = -1.5 + drga
    spl = 1.0 - 0.93 * A.okno(t, duza - 0.055, duza + 0.03)
    LX, LY = OKL_X, LADA_Y + 4

    def na_okl(du, dv):
        c, s = math.cos(math.radians(okr)), math.sin(math.radians(okr))
        return LX + du * c - dv * s, LY + du * s + dv * c * spl
    nx, ny = 0.06 * OKL_W, -0.462 * OKL_H  # środek naklejki względem dolnej krawędzi okładki
    if not po_duzej:
        with u.obiekt("okładka", "rzecz", p=P_OKL):
            st.put(KL.spr("okładka", okladka(), crop=False, pad=0), LX, LY, P_OKL, w=OKL_W, anchor=(0.5, 1.0), rot=okr, sy=spl, shadow=(9, 10, 9, 0.45), blur=0)
            for i, (x0, (du, dv, rr)) in enumerate(zip(uderz, STEMPLE)):
                if t >= x0:
                    a, b = na_okl(du, dv)
                    st.put(KL.spr(f"odcisk {i}", odcisk(seed=5 + i, tlo=True), rim=0, crop=False, pad=0), a, b, P_OKL, w=176, anchor=(0.5, 0.5), rot=okr + rr, sy=spl, z=0.12, shadow=None, blur=0)
        nap = "FOUR" if t >= four else ("ONE" if t < t_od else "")
        if nap:
            a, b = na_okl(nx, ny)
            zd = A.okno(t, 0.0, t_od) if nap == "ONE" else 0.0  # ONE odłazi od lewej: zwęża się ku prawej krawędzi
            prz = 1.0 + 0.10 * math.exp(-10 * max(0, t - four)) * math.cos((t - four) * 30) if nap == "FOUR" else 1.0
            with u.obiekt("naklejka na okładce", "rzecz", p=P_OKL):
                st.put(KL.spr("naklejka " + nap, naklejka(nap, 300, 130, seed=24 if nap == "ONE" else 25), crop=False, pad=0), a + 72 * math.cos(math.radians(okr)), b, P_OKL, w=144 if nap == "ONE" else 152 * prz, anchor=(1.0, 0.5),
                       sx=1.0 - 0.42 * zd ** 1.4, sy=spl, rot=okr + (2 + 9 * zd if nap == "ONE" else -8), z=0.2, shadow=(3 + 8 * zd, 4 + 9 * zd, 4, 0.45), blur=0)
        if nap == "FOUR" and t < alm + 0.05:
            u.w_kadrze("okładka", "okładka z numerem w kadrze")
        if nap == "FOUR" and four + 0.75 < t < duza - 0.1:
            u.napis("naklejka na okładce", (0.08, 0.14, 0.92, 0.86), "FOUR")
    ugiecie_ = A.puls(t, duza - 0.02, 0.05, 0.05, 0.3)
    # ręce
    L_nakl = na_okl(nx - 70, ny + 8)
    trzyma = lambda szk: (LX - OKL_W / 2 + 12, LY - 58)  # noqa: E731  tylna ręka trzyma okładkę przy grzbiecie
    kiesz = lambda szk: szk["korpus"](168, 330)  # noqa: E731
    if t < t_od:
        zd = A.okno(t, 0.0, t_od)
        przod = (L_nakl[0] + 35 * zd ** 1.4 - 4, L_nakl[1] - 10 * zd)
    elif t < 1.62:
        q = A.gladko(A.okno(t, t_od, 1.2))

        def przod(szk, q=q, x0=L_nakl[0] + 31, y0=L_nakl[1] - 10):  # z okładki do kieszeni na piersi, dołem
            a = szk["korpus"](168, 330)
            return x0 + (a[0] - x0) * q, y0 + (a[1] - y0) * q + 26 * math.sin(math.pi * q)
    elif t < alm + 0.02:
        q = A.ruch(A.okno(t, 1.62, four), 0.05, 0.03)
        cel = na_okl(nx - 34, ny + 16)

        def przod(szk, q=q, cel=cel):
            a = szk["korpus"](168, 330)
            wr = A.gladko(A.okno(t, four + 0.34, four + 0.7))
            x_, y_ = a[0] + (cel[0] - a[0]) * q, a[1] + (cel[1] - a[1]) * q - 34 * math.sin(math.pi * min(1, max(0, q)))
            return x_ - 26 * wr, y_ + 74 * wr
    elif not po_duzej:
        przod = (LX - OKL_W / 2 + 22, LY - 96)
    else:
        przod = (X + 136, 446 + 6 * ugiecie_)
    ugiecie = ugiecie_
    tyl = trzyma if not po_duzej else (X + 98, 436 + 6 * ugiecie_)
    lek = max((A.puls(t, x, 0.04, 0.02, 0.16) for x in uderz), default=0.0)
    mina = [(0.0, "zlosc"), (t_od + 0.05, "neutral"), (1.66, "zdziwienie"), (four + 0.06, "radosc"), (uderz[0] + 0.03, "strach"), (duza + 0.42, "zmeczenie")]
    szk = u.lalka("Lucas", "lucas75", X - 6 * lek, H_, y=STOPY + 5 * ugiecie, flip=1.0, lean=-3.0 * A.okno(t, 0, t_od) * (1 - A.gladko(A.okno(t, t_od, t_od + 0.35))) - 4.0 * lek - 3.0 * ugiecie, przod=przod, tyl=tyl,
                  lokiec=("dol", "dol"), mina=mina, wejscie=False, kiwa=3 - 8 * lek + 9 * A.gladko(A.okno(t, duza + 0.45, duza + 0.75)))
    hx, hy = szk["przod"]["dlon"]
    # naklejka ONE odlatuje i spada, FOUR wyjeżdża z kieszeni w dłoni
    if t_od <= t < 1.75:
        q = A.okno(t, t_od, 1.7)
        a = OKL_X - 150 - 190 * (1 - (1 - q) ** 2) + 26 * math.sin(q * 9)
        b = 330 - 70 * math.sin(math.pi * min(1, q * 2.4)) * (q < 0.42) + 330 * max(0, q - 0.16) ** 1.5
        with u.obiekt("oderwana naklejka", "rzecz", p=P_LALKI - 0.004):
            st.put(KL.spr("naklejka ONE", naklejka("ONE", 300, 130, seed=24), crop=False, pad=0), a, b, P_LALKI - 0.004, w=144, anchor=(0.5, 0.5), rot=11 - 190 * q, sy=0.35 + 0.65 * abs(math.cos(q * 8)), z=0.5, blur=0)
    kreski(st, t, t_od, *L_nakl, P_LALKI + 0.003, r=54, ile=8, trwa=0.2)
    if 1.3 <= t < four:
        with u.obiekt("nowa naklejka", "rzecz", p=P_LALKI + (0.003 if t > 1.5 else -0.003)):
            st.put(KL.spr("naklejka FOUR", naklejka("FOUR", 300, 130, seed=25), crop=False, pad=0), hx + 34, hy - 14, P_LALKI + (0.003 if t > 1.5 else -0.003), w=152, anchor=(0.5, 0.5), rot=-8 - 26 * (1 - A.okno(t, 1.5, four)), z=0.04, blur=0)
    kreski(st, t, four, *na_okl(nx, ny), P_LALKI + 0.003, r=88, ile=10, trwa=0.18)
    # pieczątki: każda na okładkę, żadna na twarz
    for i, (x0, (du, dv)) in enumerate(zip(uderz, [q[:2] for q in STEMPLE])):
        stempluje(st, t, x0, f"pieczątka {i + 1}", LX + du, LY + dv + 26, P_LALKI + 0.012, w=168, rot=(-4, 3, 5, -3)[i], skad=640, seed=9, wraca=0.3)
        kreski(st, t, x0 + 0.01, LX + du, LY + dv, P_LALKI + 0.013, r=100, ile=10, trwa=0.18)
    if po_duzej:  # okładka zwinięta jak naleśnik na przedramionach
        dt = t - duza - 0.03
        opad = 1.0 - math.exp(-10 * dt) * math.cos(dt * 24)
        with u.obiekt("okładka jak naleśnik", "rzecz", p=P_LALKI - 0.001):
            st.put(KL.spr("naleśnik", _nalesnik(), crop=False, pad=0), X + 130, 424 + 6 * ugiecie, P_LALKI - 0.001, w=226, anchor=(0.5, 0.06), sy=max(0.12, opad), rot=2.0 * math.sin(dt * 8) * math.exp(-2.5 * dt), z=0.3, shadow=(8, 12, 9, 0.45), blur=0)
    stempluje(st, t, duza, "największa pieczątka", LX + 40, LADA_Y + 2, P_LALKI + 0.014, w=300, skad=760, seed=9, wraca=0.42)
    kreski(st, t, duza + 0.01, LX + 40, LADA_Y - 6, P_LALKI + 0.015, r=230, ile=16, trwa=0.24, gr=5, od=180, do=360)
    kurz(st, t, duza + 0.01, LX + 40, LADA_Y, P_LALKI + 0.013, sila=1.5, ile=9, seed=3)
    swiatlo(st, w, t, barwa=(1.0, 1.0, 0.95), dim=1.06, reflektor=(620, 330, P_LALKI, 900, 0.55))
