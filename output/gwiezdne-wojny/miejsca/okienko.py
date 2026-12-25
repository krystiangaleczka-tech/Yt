"""Rząd okienek podawczych (`okienko`): drewniana ścianka z okienkami i roletami, lada, lastryko, barierki ze sznurem.

Warianty w jednym pliku: A — rząd okienek w poprzek sceny, ostre światło z góry (`d_cztery`). B — jedno okienko na wprost, 2008,
Lucas po stronie urzędnika (`d_nie2008`). C — to samo okienko nocą (`d_zmiana`). D — ta sama szyba od strony petenta: odbija się w niej twarz Lucasa (`d_zdrada`).
"""
from wspolne import *  # noqa: F401,F403
from narada import nitka_na_palcu
from wspolne import A, CX, CZERWIEN, KL, P_LALKI, POD_Y, STOPY, ZLOTO, Image, ImageDraw, math, np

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
    """Od 25.12.2026 (nowe otwarcie): ONE wierci się przy „moved”, puszcza przy „One”, FOUR ląduje na „Four”. Pieczątki zaczynają się dopiero na drzwiach z tytułem."""
    mv, one, four = sl("d_cztery", "moved"), sl("d_cztery", "One"), sl("d_cztery", "Four")
    return dict(wierci=mv, odrywa=one + 0.02, four=four)


def s_d_cztery(st, w, t, T):
    cz = cz_d_cztery()
    four, t_od, mv = cz["four"], cz["odrywa"], cz["wierci"]
    uderz, duza, alm = [], T + 9.0, T + 9.0  # deszcz pieczątek z pierwszej wersji ujęcia: wyłączony, bo lektor już o nim nie mówi
    sk = (four - t_od) / 1.90
    zg = lambda x: t_od + (x - 0.46) * sk  # noqa: E731  chwile lotu starej i nowej naklejki rozłożone między „One” a „Four”
    X, H_ = 520, 430
    # kamera: blisko okładki, przy „almost” szarpnięcie w tył do planu ogólnego
    k = 1.0 - (1.0 - A.okno(t, alm - 0.22, alm + 0.02)) ** 3
    m = 1.44 + 0.03 * A.okno(t, 0, T)
    kadr(st, t, T, "PO", na=(604 + 26 * k, 386 - 22 * k), ruch_="stoi", pf=P_LALKI, seed=5, drift=0.6, mnoznik=m, wejscie=(-60, 20, 0.5),
         wstrzas=[(x, 6 + 2 * i) for i, x in enumerate(uderz)] + [(duza, 22), (four, 3)])
    scena_a(st, t, zip((1, 3, 0, 4, 2), uderz + [duza]))
    u = uk(st, t)
    po_duzej = t >= duza + 0.03
    # okładka na ladzie: drga przy odrywaniu i przy każdym stemplu, duża pieczątka ją spłaszcza
    drga = 1.6 * math.sin(t * 42) * (A.puls(t, 0.0, 0.05, 0.35, 0.2) + 1.6 * A.puls(t, mv, 0.05, 0.35, 0.2) + A.puls(t, t_od - 0.5, 0.2, 0.25, 0.1)) + sum(2.4 * math.sin((t - x) * 46) * math.exp(-9 * (t - x)) for x in uderz if x <= t < x + 0.6)
    okr = -1.5 + drga
    spl = 1.0 - 0.93 * A.okno(t, duza - 0.055, duza + 0.03)
    LX, LY = OKL_X, LADA_Y + 4

    def na_okl(du, dv):
        c, s = math.cos(math.radians(okr)), math.sin(math.radians(okr))
        return LX + du * c - dv * s, LY + du * s + dv * c * spl
    wier = A.puls(t, mv, 0.05, 0.36, 0.22) if t < t_od else 0.0  # „the numbers moved”: ONE wierci się pod palcami
    nx, ny = 0.06 * OKL_W + 15 * wier * math.sin((t - mv) * 26), -0.462 * OKL_H - 9 * wier * abs(math.sin((t - mv) * 13))  # środek naklejki względem dolnej krawędzi okładki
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
            zd = A.okno(t, mv + 0.5, t_od) if nap == "ONE" else 0.0  # ONE odłazi od lewej: zwęża się ku prawej krawędzi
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
        zd = A.okno(t, mv + 0.5, t_od)
        przod = (L_nakl[0] + 35 * zd ** 1.4 - 4, L_nakl[1] - 10 * zd)
    elif t < zg(1.62):
        q = A.gladko(A.okno(t, t_od, zg(1.2)))

        def przod(szk, q=q, x0=L_nakl[0] + 31, y0=L_nakl[1] - 10):  # z okładki do kieszeni na piersi, dołem
            a = szk["korpus"](168, 330)
            return x0 + (a[0] - x0) * q, y0 + (a[1] - y0) * q + 26 * math.sin(math.pi * q)
    elif t < alm + 0.02:
        q = A.ruch(A.okno(t, zg(1.62), four), 0.05, 0.03)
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
    mina = [(0.0, "neutral"), (mv + 0.04, "zdziwienie"), (mv + 0.62, "zlosc"), (t_od + 0.05, "neutral"), (zg(1.66), "zdziwienie"), (four + 0.06, "radosc")]
    szk = u.lalka("Lucas", "lucas75", X - 6 * lek, H_, y=STOPY + 5 * ugiecie, flip=1.0, lean=-3.0 * A.okno(t, mv + 0.5, t_od) - 4.0 * wier * (1 - A.gladko(A.okno(t, t_od, t_od + 0.35))) - 4.0 * lek - 3.0 * ugiecie, przod=przod, tyl=tyl,
                  lokiec=("dol", "dol"), mina=mina, wejscie=False, kiwa=3 - 8 * lek + 9 * A.gladko(A.okno(t, duza + 0.45, duza + 0.75)))
    hx, hy = szk["przod"]["dlon"]
    # naklejka ONE odlatuje i spada, FOUR wyjeżdża z kieszeni w dłoni
    if t_od <= t < zg(1.75):
        q = A.okno(t, t_od, zg(1.7))
        a = OKL_X - 150 - 190 * (1 - (1 - q) ** 2) + 26 * math.sin(q * 9)
        b = 330 - 70 * math.sin(math.pi * min(1, q * 2.4)) * (q < 0.42) + 330 * max(0, q - 0.16) ** 1.5
        with u.obiekt("oderwana naklejka", "rzecz", p=P_LALKI - 0.004):
            st.put(KL.spr("naklejka ONE", naklejka("ONE", 300, 130, seed=24), crop=False, pad=0), a, b, P_LALKI - 0.004, w=144, anchor=(0.5, 0.5), rot=11 - 190 * q, sy=0.35 + 0.65 * abs(math.cos(q * 8)), z=0.5, blur=0)
    kreski(st, t, t_od, *L_nakl, P_LALKI + 0.003, r=54, ile=8, trwa=0.2)
    if zg(1.3) <= t < four:
        with u.obiekt("nowa naklejka", "rzecz", p=P_LALKI + (0.003 if t > zg(1.5) else -0.003)):
            st.put(KL.spr("naklejka FOUR", naklejka("FOUR", 300, 130, seed=25), crop=False, pad=0), hx + 34, hy - 14, P_LALKI + (0.003 if t > zg(1.5) else -0.003), w=152, anchor=(0.5, 0.5), rot=-8 - 26 * (1 - A.okno(t, zg(1.5), four)), z=0.04, blur=0)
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


# =====================================================================================================================
# WARIANT B — JEDNO OKIENKO NA WPROST, LUCAS PO STRONIE URZĘDNIKA, 2008 (d_nie2008); C — TO SAMO OKIENKO NOCĄ (d_zmiana)
# =====================================================================================================================
OB = (376, 168, 904, 496)  # otwór okienka
P_SCB, P_ROL, P_LADB = 0.8000, 0.7990, 0.8030
BY9 = 556  # środek okładki leżącej na ladzie
SR = 640


@KL.klocek
def _sciana_o(w=2300, h=1000, seed=331):
    """Ta sama drewniana ścianka z bliska: rama okienka, listwy, mosiężny numer; otwór wycięty."""
    x0, y0, x1, y1 = OB[0] + 510, OB[1] + 300, OB[2] + 510, OB[3] + 300
    d0 = DREWNO
    par = [(KL.R(0, 0, w, h), d0, dict(kind="gladki", contrast=1.2, rough=0, cien=0))] + [(KL.R(x, 0, x + 26, h), KL.sh(d0, 1.18), dict(kind="gladki", edge=2)) for x in (x0 - 210, x1 + 184, x0 - 560, x1 + 534)]
    par += [(KL.R(xx, y0 - 20, xx + 126, y1 - 40), KL.sh(d0, 0.86), dict(kind="gladki", edge=1, shade=0.2)) for xx in (x0 - 168, x1 + 42)]
    par += [(KL.R(x0 - 26, y0 - 26, x1 + 26, y1 + 8), KL.sh(d0, 0.62), dict(kind="gladki", edge=2)), (KL.R(x0 - 40, y0 - 44, x1 + 40, y0 - 20), KL.sh(d0, 1.35), dict(kind="gladki", edge=2))]
    im = KL.sklej(w, h, par, seed)
    r = np.random.default_rng(seed)
    im = KL.warstwa(im, lambda d: [d.line([(x, y), (x + r.uniform(-3, 3), y + r.uniform(40, 150))], fill=KL.sh(d0, 0.7) + (70,), width=2) for x, y in zip(r.uniform(0, w, 170), r.uniform(0, h, 170))])
    return KL.wytnij(im, [(x0, y0, x1, y1 + 40)])


@KL.klocek
def _biuro_o(w=640, h=420, seed=333, noc=False):
    """Biuro za okienkiem: szafa z segregatorami, wieszak z marynarką, zimna ściana."""
    k = (176, 190, 184) if not noc else (96, 88, 84)
    r = np.random.default_rng(seed)
    par = [(KL.R(0, 0, w, h), k, dict(TLO_O, contrast=0.5)), (KL.R(24, 96, 250, h), KL.sh(k, 0.72), dict(kind="gladki", edge=2))]
    for y in (190, 288, 386):
        par.append((KL.R(32, y, 242, y + 8), KL.sh(k, 0.55), dict(kind="gladki", edge=1)))
        x = 38
        while x < 226:
            b = int(r.uniform(12, 24))
            par.append((KL.R(x, y - int(r.uniform(56, 80)), x + b, y), [(142, 60, 52), (84, 104, 92), (176, 136, 78), (92, 88, 110)][int(r.integers(0, 4))], dict(kind="gladki", edge=1)))
            x += b + 2
    par += [(KL.R(496, 60, 504, h), (92, 70, 54), dict(kind="gladki", edge=1)), (KL.P([(462, 104), (538, 104), (550, 262), (450, 262)]), (62, 66, 78), dict(edge=2)), (KL.L([(470, 104), (500, 84), (530, 104)], 6), (92, 70, 54), dict(kind="gladki"))]
    return KL.sklej(w, h, par, seed)


TLO_O = dict(kind="gladki", rough=0, cien=0, edge=0)


@KL.klocek
def _swietlowka(w=360, h=34, seed=335):
    return KL.sklej(w, h, [(KL.R(2, 2, w - 2, 14), (150, 156, 158), dict(kind="gladki", edge=2)), (KL.R(16, 13, w - 16, h - 5), (244, 252, 255), dict(kind="gladki", edge=1))], seed)


@KL.klocek
def _roleta_o(w=520, h=360, seed=337):
    """Duża roleta z napisem CLOSED (z obu stron, więc czyta się zawsze wprost)."""
    im = KL.sklej(w, h, [(KL.R(2, 0, w - 2, h - 14), (212, 202, 170), dict(kind="gladki", contrast=1.0, edge=1)), (KL.R(0, h - 26, w, h - 6), KL.sh(DREWNO, 0.85), dict(kind="gladki", edge=2))], seed)

    def rys(d):
        for y in range(28, h - 30, 40):
            d.line([(3, y), (w - 3, y)], fill=(160, 150, 120, 130), width=2)
        d.rounded_rectangle([w / 2 - 158, h - 198, w / 2 + 158, h - 92], 12, outline=(178, 40, 44, 255), width=7)
        KL.napis(d, (w / 2, h - 146), "CLOSED", 64, (178, 40, 44), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def _lada_o(w=2300, h=300, seed=339):
    """Lada z kamienia widziana lekko z góry: szeroki blat i drewniany przód."""
    return KL.sklej(w, h, [(KL.R(0, 126, w, h), KL.sh(DREWNO, 0.9), dict(kind="gladki", edge=2, contrast=1.1)), (KL.R(0, 170, w, 182), (190, 148, 76), dict(kind="gladki", edge=1)), (KL.R(-6, 2, w + 6, 120), (206, 200, 184), dict(kind="gladki", edge=2, contrast=1.0)), (KL.R(-6, 116, w + 6, 134), (170, 162, 146), dict(kind="gladki", edge=2))], seed)


@KL.klocek
def _lezy_o(nr="VII", stan=1.0, w=236, h=132, seed=341):
    """Okładka leżąca na ladzie, narysowana już w skrócie; stan — ile odcisku REJECTED zostało (1 cały, 0 zdrapany)."""
    im = KL.sklej(w, h, [(KL.P([(24, 14), (w - 14, 14), (w - 3, h - 4), (6, h - 4)]), (232, 222, 196), dict(kind="gladki", edge=1)), (KL.P([(20, 6), (w - 20, 6), (w - 6, h - 12), (3, h - 12)]), CZERWIEN, dict(kind="gladki", edge=3, contrast=0.9)), (KL.P([(20, 6), (38, 6), (24, h - 12), (3, h - 12)]), KL.sh(CZERWIEN, 0.8), dict(kind="gladki", edge=1))], seed)
    d = ImageDraw.Draw(im)
    tx = Image.new("RGBA", (300, 150), (0, 0, 0, 0))
    dt = ImageDraw.Draw(tx)
    pisz(dt, (150, 78), nr, 120, (252, 238, 206))
    tx = tx.resize((168, 62), Image.LANCZOS)
    im.alpha_composite(tx, (int(w / 2 - 72), 14))
    if stan > 0:
        o = odcisk(w=190, seed=5 + len(nr), tlo=True)
        o = o.resize((176, int(o.size[1] * 0.62)), Image.LANCZOS).rotate(5, resample=Image.BICUBIC, expand=True)
        if stan < 1:
            a = np.asarray(o).copy()
            r = np.random.default_rng(7)
            m = np.repeat(np.repeat(r.random((a.shape[0] // 6 + 1, a.shape[1] // 14 + 1)), 6, 0), 14, 1)[: a.shape[0], : a.shape[1]]
            x = np.linspace(0, 1, a.shape[1])[None, :]
            a[..., 3] = (a[..., 3] * ((x * 0.8 + m * 0.2) > 1 - stan)).astype(np.uint8)
            o = Image.fromarray(a, "RGBA")
        im.alpha_composite(o, (int(w / 2 - o.size[0] / 2 + 4), h - 22 - o.size[1]))
    return im


@KL.klocek
def _poduszka_o(w=150, h=52, seed=343):
    return KL.sklej(w, h, [(KL.P([(14, 4), (w - 14, 4), (w - 3, h - 4), (3, h - 4)]), (70, 72, 80), dict(kind="gladki", edge=2)), (KL.P([(26, 11), (w - 26, 11), (w - 18, h - 13), (18, h - 13)]), (170, 34, 40), dict(kind="gladki", edge=1))], seed)


@KL.klocek
def _kolko_o(d_=34, seed=345):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([4, 4, d_ - 5, d_ - 5], outline=(206, 160, 84, 255), width=6)
    return im


@KL.klocek
def _lampka_o(w=130, h=150, seed=347):
    """Lampka biurowa stojąca na ladzie."""
    return KL.sklej(w, h, [(KL.E(48, h - 10, 34, 9), (52, 84, 72), dict(kind="gladki", edge=2)), (KL.L([(48, h - 12), (40, 70), (72, 34)], 7), (186, 146, 78), dict(kind="gladki", edge=1)), (KL.P([(56, 20), (96, 14), (124, 62), (54, 70)]), (52, 104, 86), dict(kind="gladki", edge=2, shade=0.2))], seed)


def scena_o(st, t, rol=0.0, noc=False, sznurek=0.0):
    """Okienko na wprost. rol 0..1 — jak nisko jest roleta; sznurek — o ile piks. pociągnięty."""
    u = uk(st, t)
    x0, y0, x1, y1 = OB
    with u.obiekt("biuro za okienkiem", "dekoracja", rzad="korytarz", p=0.60):
        st.put(KL.spr(f"biuro {noc}", _biuro_o(noc=noc), rim=0, crop=False, pad=0), SR, y1 + 24, 0.60, w=700, anchor=(0.5, 1.0), shadow=None)
    if not noc:
        mig = 0.35 if t < 0.06 or 0.14 < t < 0.20 else 1.0
        klad(st, "świetlówka", _swietlowka(), SR, y0 + 34, 0.70, w=330, rodzaj="dekoracja", blur=0)
        swieci(st, SR, y0 + 70, 640, 0.701, alpha=0.40 * mig, barwa=(0.86, 0.98, 1.0), sy=0.6)
    with u.obiekt("roleta CLOSED", "dekoracja", rzad="za_meblem", p=P_ROL):
        st.put(KL.spr("roleta CLOSED", _roleta_o(), rim=0, crop=False, pad=0), SR, y0 + 6 + (y1 - y0) * rol, P_ROL, w=x1 - x0 - 6, anchor=(0.5, 1.0), shadow=(3, 10, 10, 0.45), blur=0)
    with u.obiekt("ścianka z okienkiem", "dekoracja", rzad="za_meblem", p=P_SCB):
        st.put(KL.spr("ścianka z okienkiem", _sciana_o(), rim=0, crop=False, pad=0), -510, -300, P_SCB, w=2300, anchor=(0.0, 0.0), shadow=(0, 6, 10, 0.5), blur=0)
    with u.obiekt("lada z bliska", "mebel", rzad="za_meblem", p=P_LADB):
        st.put(KL.spr("lada z bliska", _lada_o(), rim=0, crop=False, pad=0), CX, y1 - 4, P_LADB, w=2300, anchor=(0.5, 0.0), shadow=(0, -6, 10, 0.35), blur=0)
    if sznurek is not None:
        sx, sy = SZN_O[0], SZN_O[1] + sznurek
        with u.obiekt("sznurek rolety", "dekoracja", p=P_SCB + 0.0004):
            st.line([(sx, y0 - 24), (sx, sy - 14)], P_SCB + 0.0004, 4, (236, 224, 190), alpha=1.0)
        klad(st, "kółko sznurka", _kolko_o(), sx, sy, P_SCB + 0.0006, w=30, anchor=(0.5, 0.5), rodzaj="dekoracja", cien=(2, 3, 3, 0.4))


SZN_O = (822, 316)
KEY_O, H_O, Y_O = "lucas08", 430, 668


def cz_d_nie2008():
    sev, eig, nin, sto = (sl("d_nie2008", x) for x in ("Seven", "Eight", "Nine", "story"))
    kk = koniec_kw("d_nie2008")
    return dict(rok=0.30, stemple=[sev + 0.02, eig + 0.04, nin], sznurek=sto - 0.02, spada=kk + 0.06, rwie=[kk + 0.36, kk + 0.56], zamkniete=kk + 0.80)


def s_d_nie2008(st, w, t, T):
    """Lucas po stronie urzędnika: tuszuje pieczątkę, wbija REJECTED na VII, VIII i IX, a potem ciągnie za sznurek i zamyka własne okienko."""
    cz = cz_d_nie2008()
    ste, szn, spa, rw, zam = cz["stemple"], cz["sznurek"], cz["spada"], cz["rwie"], cz["zamkniete"]
    kadr(st, t, T, "PO", na=(SR - 36 * A.gladko(A.okno(t, szn - 0.4, szn + 0.4)), 372 - 8 * A.okno(t, spa, zam)), ruch_="stoi", pf=P_LALKI, seed=61, drift=0.4, mnoznik=A.tor(t, (0, 1.30), (ste[0] - 0.3, 1.46), (szn, 1.40), (spa, 1.33), (T, 1.36)), wejscie=(0, 20, 0.35), wstrzas=[(q, 6 + i) for i, q in enumerate(ste)] + [(zam, 8)])
    u = uk(st, t)
    # roleta: spada, zacina się nad brwiami, dwa szarpnięcia i leci do końca
    k1 = 0.30 * A.okno(t, spa, spa + 0.13) ** 1.5
    k1 += 0.018 * math.exp(-9 * max(0, t - spa - 0.13)) * abs(math.sin((t - spa - 0.13) * 26)) * (t > spa + 0.13)
    szar = sum(A.puls(t, q, 0.07, 0.02, 0.10) for q in rw)
    k = k1 + 0.02 * szar
    if t > zam - 0.12:
        k = 0.30 + 0.70 * A.okno(t, zam - 0.12, zam) ** 1.6 - 0.05 * A.puls(t, zam + 0.02, 0.06, 0.0, 0.10)
    ciag = A.gladko(A.okno(t, szn + 0.05, szn + 0.3))
    scena_o(st, t, rol=0.02 + 0.98 * k, sznurek=26 * A.puls(t, spa - 0.04, 0.08, 0.05, 0.12) + 34 * szar)
    # rząd okładek na ladzie: wjeżdża, po każdym stemplu przesuwa się o jedną
    prz = -3.4 + 3.4 * A.gladko(A.okno(t, 0.45, 2.2))
    prz += A.ruch(A.okno(t, ste[0] + 0.12, ste[1] - 0.10), 0.0, 0.02) + A.ruch(A.okno(t, ste[1] + 0.16, ste[2] - 0.22), 0.0, 0.04)
    for i, nr in enumerate(("VII", "VIII", "IX")):
        x = SR + 172 * i - 172 * prz
        if x > 1330:
            continue
        b = t >= ste[i]
        klad(st, f"okładka {nr}", _lezy_o(nr, 1.0 if b else 0.0), x, BY9 + 50, P_LADB + 0.0010 + 0.0002 * i, w=162, sy=1 - 0.10 * A.puls(t, ste[i], 0.02, 0.03, 0.12), cien=(4, 6, 6, 0.4))
        if t > ste[i] + 0.35 and t < T - 0.1:
            u.napis(f"okładka {nr}", (0.12, 0.10, 0.90, 0.90), f"{nr} · REJECTED")
        kreski(st, t, ste[i], SR, BY9 + 6, P_LALKI + 0.010, r=120, ile=10, trwa=0.18)
    klad(st, "poduszka z tuszem", _poduszka_o(), SR - 148, 588, P_LADB + 0.0008, w=136, cien=(4, 5, 5, 0.4), alpha=1 - A.okno(t, 2.75, 3.0)) if t < 3.0 else None
    # Lucas: najpierw poprawia pieczątkę na poduszce, potem stempluje, potem sznurek
    dob = [0.18, 0.80, 1.40, 2.0]
    lekko = max(A.puls(t, x, 0.12, 0.02, 0.16) for x in dob)
    mocno = 0.0
    for x in ste:
        if x - 0.20 <= t < x + 0.30:
            mocno = A.okno(t, x - 0.07, x) if t < x else 1 - A.gladko(A.okno(t, x + 0.04, x + 0.20))
    zam_ = max((A.gladko(A.okno(t, x - 0.24, x - 0.10)) * (t < x + 0.02) for x in ste), default=0)
    na_st = A.gladko(A.okno(t, 2.2, 2.6))
    odk = A.gladko(A.okno(t, ste[2] + 0.35, ste[2] + 0.75))  # odkłada pieczątkę na bok
    px, py = SR - 144 + 144 * na_st, 574 - 46 * (1 - lekko) * (1 - na_st) - na_st * (96 + 34 * zam_ - (106 + 34 * zam_) * mocno)
    px, py = px + (SR + 176 - px) * odk, py + (592 - py) * odk
    reka_st = t < ste[2] + 0.80
    ndoh = A.gladko(A.okno(t, szn - 0.22, szn + 0.05))
    pusc = A.gladko(A.okno(t, zam - 0.10, zam + 0.02))

    def przod(s):
        if reka_st:
            return px, py - 92
        a = s["punkt"](214, 318)
        a0 = (SR + 176, 500)
        w0 = A.gladko(A.okno(t, ste[2] + 0.80, ste[2] + 1.05))
        a = (a0[0] + (a[0] - a0[0]) * w0, a0[1] + (a[1] - a0[1]) * w0)
        b = (SZN_O[0], SZN_O[1] + 12 + 26 * A.puls(t, spa - 0.04, 0.08, 0.05, 0.12) + 34 * szar)
        return a[0] + (b[0] - a[0]) * ndoh * (1 - pusc), a[1] + (b[1] - a[1]) * ndoh * (1 - pusc)
    glowa = 7 * math.sin((t - 4.6) * 9) * A.okno(t, 4.55, 4.7) * (1 - A.okno(t, 5.2, 5.4))  # kręci głową na „there isn't any”
    L = u.lalka("Lucas", KEY_O, SR - 112 + 56 * (1 - na_st) + 118 * ndoh, H_O, y=Y_O + 5 * mocno, flip=1.0, rzad="za_meblem", lean=0.5 * na_st + 4 * mocno + 7 * ndoh * (1 - pusc), przod=blisko(przod), tyl=blisko(lambda s: (s["bark_przod"][0] - 52, 540), "tyl"), rece=0.0170 if t < zam - 0.14 else 0.0002,
                mina=[(0, "neutral"), (2.3, "zlosc"), (ste[2] + 0.5, "neutral"), (szn, "radosc"), (spa + 0.16, "zdziwienie"), (rw[1], "zlosc")], mowi=None, wejscie=False, kiwa=6 * lekko * (1 - na_st) + 8 * mocno + glowa - 8 * A.okno(t, spa + 0.15, spa + 0.3) * (1 - pusc), twarz_zakryta=t > spa)
    if t < szn + 1.5:
        klad(st, "pieczątka REJECTED", stempel(), px, py, L["p"] + 0.0152 if odk < 0.98 else P_LADB + 0.0012, w=124, rot=4 * math.sin(t * 7) * (1 - na_st) * (1 - lekko), cien=(5, 9 + 20 * (1 - mocno), 8, 0.4))
    else:
        klad(st, "pieczątka REJECTED", stempel(), px, py, P_LADB + 0.0012, w=124, cien=(5, 9, 8, 0.4))
    podpis(st, t, "2008", 300, 330, t0=cz["rok"], trwanie=3.0)
    kurz(st, t, zam, SR, OB[3] - 6, P_LADB + 0.002, sila=1.0, ile=7, seed=71, trwa=0.6)
    swiatlo(st, w, t, barwa=(0.95, 1.0, 1.02), dim=1.06)
    odslona(st, t, 6)


# ---------------------------------------------------------------------------------------------------- C: noc
@KL.klocek
def _garb(w=190, h=210, seed=349, kol=(112, 52, 56)):
    """Sweter naciągnięty na trzy okładki: kwadrat z ostrymi rogami i promienistymi fałdami."""
    im = KL.sklej(w, h, [(KL.P([(8, 14), (w - 6, 6), (w - 3, h - 10), (5, h - 4)]), KL.sh(kol, 1.12), dict(edge=3, shade=0.25))], seed)

    def rys(d):
        for (x, y), (a, b) in (((10, 16), (54, 52)), ((w - 8, 8), (w - 52, 50)), ((w - 6, h - 14), (w - 56, h - 54)), ((8, h - 8), (56, h - 54))):
            for i in range(3):
                d.line([(x, y), (a + 16 * (i - 1), b - 14 * (i - 1))], fill=KL.sh(kol, 0.66) + (200,), width=4)
        d.line([(w / 2, 14), (w / 2 + 3, h - 14)], fill=KL.sh(kol, 0.72) + (170,), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def _strup(i=0, seed=351):
    """Zdrapany kawałek odcisku: zwinięty czerwony ścinek."""
    return KL.sklej(44, 20, [(KL.P([(2, 8), (16, 2), (40, 7), (30, 17), (8, 16)]), [(206, 60, 58), (232, 206, 196), (178, 40, 44)][i], dict(kind="gladki", edge=2))], seed + i)


def cz_d_zmiana():
    st_, tr, ac = sl("d_zmiana", "started"), sl("d_zmiana", "trilogy"), sl("d_zmiana", "actors")
    d2 = min(tr - 0.02, ac - 1.40)   # przy szybszym lektorze drapanie zaczyna się wcześniej: każda okładka ma swoje 0,5 s, zanim schowa stosik
    d1 = min(st_ + 0.66, d2 - 0.46)
    d0 = min(st_ + 0.10, d1 - 0.52)
    zb = min(tr + 0.52, ac - 0.98)
    return dict(podnosi=0.0, zerka=[min(0.95, d0 - 1.00), min(1.65, d0 - 0.42)], drapie=[d0, d1, d2], zbiera=zb, chowa=max(zb + 0.40, ac - 0.62), klepie=ac + 0.06)


def s_d_zmiana(st, w, t, T):
    """Noc: Lucas unosi własną roletę do wysokości oczu, zerka na boki, zdrapuje REJECTED z trzech okładek i chowa je pod sweter."""
    cz = cz_d_zmiana()
    ze, dr, zb, ch, kl = cz["zerka"], cz["drapie"], cz["zbiera"], cz["chowa"], cz["klepie"]
    kadr(st, t, T, "PO", na=(SR + A.tor(t, (0, -40), (2.4, 0), (T, 8)), 378), ruch_="stoi", pf=P_LALKI, seed=66, drift=0.4, mnoznik=A.tor(t, (0, 1.34), (2.4, 1.52), (T, 1.60)), wejscie=(-40, 0, 0.4))
    u = uk(st, t)
    KEY = "lucas12"
    k = 0.92 - 0.655 * A.gladko(A.okno(t, -0.30, 0.85)) - 0.02 * A.puls(t, 0.42, 0.1, 0.05, 0.15)
    scena_o(st, t, rol=k, noc=True, sznurek=-92.0)
    dolr = OB[1] + 6 + (OB[3] - OB[1]) * k  # dolna listwa rolety
    # lampka na ladzie po prawej: jedyne światło
    klad(st, "lampka biurowa", _lampka_o(), 962, 560, P_LADB + 0.0006, w=140, sx=-1, rodzaj="mebel", cien=(6, 8, 8, 0.45))
    swieci(st, 850, 560, 620, P_LADB + 0.0007, alpha=0.36, barwa=(1.0, 0.84, 0.52), sy=0.55)
    swieci(st, 700, 420, 560, 0.7985, alpha=0.26, barwa=(1.0, 0.84, 0.52), sy=0.9)
    # Lucas za roletą
    zer = A.gladko(A.okno(t, ze[0] - 0.1, ze[0] + 0.12)) - 2 * A.gladko(A.okno(t, ze[1] - 0.12, ze[1] + 0.14)) + A.gladko(A.okno(t, dr[0] - 0.40, dr[0] - 0.12))
    spusc = A.gladko(A.okno(t, dr[0] - 0.34, dr[0] - 0.06))  # puszcza listwę, bierze się do okładek
    XO = (SR - 176, SR + 8, SR + 192)
    fl = -1.0 if ze[1] - 0.02 > t > ze[0] - 0.02 or (kl + 0.36 < t < kl + 0.74) else 1.0
    zebr = A.gladko(A.okno(t, zb, zb + 0.42))
    scho = A.gladko(A.okno(t, ch, ch + 0.34))
    # która okładka jest teraz drapana
    akt = next((i for i in range(3) if dr[i] - 0.14 <= t < dr[i] + 0.40), None)
    drap = 26 * math.sin(t * 40) if akt is not None and t > dr[akt] else 0.0
    ostatni = next((i for i in (2, 1, 0) if t >= dr[i] - 0.14), 0)

    def przod(s):
        a = (SR + 66 * fl, dolr + 5)
        cel = (XO[ostatni] + drap - 8, BY9 + 14)
        if t >= zb:
            tors = s["punkt"](186, 318)
            d_ = (SR + 40, BY9 + 10)
            cel = (d_[0] + (tors[0] + 20 - d_[0]) * scho, d_[1] + (tors[1] + 14 - d_[1]) * scho - 10 * A.puls(t, kl, 0.08, 0.02, 0.1) - 10 * A.puls(t, kl + 0.24, 0.08, 0.02, 0.1))
            bok = A.gladko(A.okno(t, kl + 0.34, kl + 0.62))
            bp = s["bark_przod"]
            cel = (cel[0] + (bp[0] + 40 * fl - cel[0]) * bok, cel[1] + (BY9 - 24 - cel[1]) * bok)
        elif ostatni and t < dr[ostatni]:
            f = A.gladko(A.okno(t, dr[ostatni] - 0.14, dr[ostatni]))
            cel = (XO[ostatni - 1] + (XO[ostatni] - XO[ostatni - 1]) * f - 8, BY9 + 14 - 26 * math.sin(math.pi * f))
        return a[0] + (cel[0] - a[0]) * spusc, a[1] + (cel[1] - a[1]) * spusc

    def tyl(s):
        a = (SR - 72 * fl, dolr + 5)
        tors = s["punkt"](150, 326)
        b = (SR - 70, BY9 + 10) if t < ch else (SR - 70 + (tors[0] - SR + 70) * scho, BY9 + 10 + (tors[1] + 30 - BY9 - 10) * scho)
        if t > kl + 0.3:
            bok = A.gladko(A.okno(t, kl + 0.34, kl + 0.62))
            bt = s["bark_tyl"] if "bark_tyl" in s else s["bark_przod"]
            b = (b[0] + (bt[0] - 60 * fl - b[0]) * bok, b[1] + (BY9 - 24 - b[1]) * bok)
        return a[0] + (b[0] - a[0]) * spusc, a[1] + (b[1] - a[1]) * spusc
    przes = XO[ostatni] - SR
    if ostatni and t < dr[ostatni] + 0.1:
        przes = XO[ostatni - 1] - SR + (XO[ostatni] - XO[ostatni - 1]) * A.gladko(A.okno(t, dr[ostatni] - 0.14, dr[ostatni] + 0.1))
    LX = SR - 10 + 10 * zer + (przes * 0.62 - 26) * spusc * (1 - zebr)
    L = u.lalka("Lucas", KEY, LX, H_O, y=Y_O + 10 + 40 * spusc * (1 - scho) - 12 * scho, flip=fl, rzad="za_meblem", lean=(9 * spusc * (1 - scho) if t < ch + 0.3 else 0) - 2 * scho, przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=0.0170 if spusc > 0.02 else 0.0002, mina=[(0, "neutral"), (ze[0], "strach"), (dr[0] - 0.2, "zlosc"), (zb + 0.1, "radosc")], wejscie=False, kiwa=5 * zer * (1 if fl > 0 else -1) + 3 * math.sin(t * 12) * (akt is not None), twarz_zakryta=t < 0.7)
    # okładki: zdrapywane, składane w stosik, chowane pod sweter
    for i, nr in enumerate(("VII", "VIII", "IX")):
        stan = 1 - A.okno(t, dr[i], dr[i] + 0.36)
        x = XO[i] + (SR + 20 + 8 * (i - 1) - XO[i]) * zebr
        y = BY9 + 50 - 6 * i * zebr
        if scho < 0.98:
            tx, ty = L["punkt"](152, 344)
            yy = y + (ty + 78 - y) * scho
            xx = x + (tx - x) * scho
            pp = L["p"] + 0.0160 - 0.0003 * i if t >= zb else P_LADB + 0.0010 + 0.0002 * i
            klad(st, f"okładka {nr}", _lezy_o(nr, round(stan * 6) / 6), xx, yy, pp, w=172 - 40 * scho, sy=1 + 0.35 * scho, alpha=1 - 0.0 * scho, cien=(4, 6, 6, 0.4), rot=0)
            if t < dr[0] - 0.4 and t > 0.5 or dr[i] + 0.6 < t < zb:
                u.napis(f"okładka {nr}", (0.12, 0.10, 0.90, 0.55), nr, oprocz=("Lucas",))
        for j in range(4):  # ścinki stempla
            dt = t - dr[i] - 0.08 * j
            if 0 < dt < 0.55:
                klad(st, f"ścinek {i}.{j}", _strup(j % 3), XO[i] + 30 - 24 * j + (j - 1.5) * 150 * dt, BY9 + 20 - 210 * dt + 620 * dt * dt, P_LALKI + 0.012, w=24, anchor=(0.5, 0.5), rot=700 * dt + 60 * j, cien=(3, 4, 4, 0.3))
    if scho > 0.55:
        gx, gy = L["punkt"](152, 250)
        w_ = 128 * (0.8 + 0.2 * A.okno(t, ch + 0.2, ch + 0.38)) * (1 + 0.05 * A.puls(t, kl, 0.05, 0.02, 0.12))
        klad(st, "okładki pod swetrem", _garb(), gx, gy, L["p"] + 0.0010, w=w_, anchor=(0.5, 0.04), rodzaj="rzecz", rot=1.5, alpha=A.okno(scho, 0.55, 0.8), cien=(6, 8, 8, 0.4))
    kreski(st, t, kl, L["punkt"](152, 330)[0], L["punkt"](152, 330)[1], P_LALKI + 0.013, r=96, ile=8, trwa=0.18)
    swiatlo(st, w, t, barwa=(0.90, 0.93, 1.06), dim=1.10, reflektor=(720, 440, P_LALKI, 700, 0.40))


# ---------------------------------------------------------------------------------------------------- D: zmierzch, szyba od strony petenta
@KL.klocek
def _szyba_o(w=528, h=328, seed=361):
    """Szyba w okienku: chłodna, z ukośnymi odblaskami i pasem zachodu odbitym u góry."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    a = np.zeros((h, w, 4), np.float32)
    y = np.linspace(0, 1, h)[:, None]
    a[..., 0], a[..., 1], a[..., 2] = 120 + 90 * (1 - y), 134 + 20 * (1 - y), 176 - 10 * (1 - y)
    a[..., 3] = 34 + 26 * (1 - y)
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    o = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    for x0, b in ((70, 46), (134, 14), (372, 70)):
        d.polygon([(x0 + 130, 0), (x0 + 130 + b, 0), (x0 + b - 40, h), (x0 - 40, h)], fill=(236, 240, 252, 44))
    return Image.alpha_composite(im, o)


@KL.klocek
def _podanie_o(stempel_=False, w=320, h=130, seed=363):
    """Kartka na ladzie w skrócie: maszynowe AUTHOR; po pieczątce pod spodem REJECTED."""
    im = KL.sklej(w, h, [(KL.P([(26, 4), (w - 26, 4), (w - 4, h - 4), (4, h - 4)]), (246, 238, 216), dict(kind="gladki", edge=2))], seed)
    d = ImageDraw.Draw(im)
    pisz(d, (w / 2, 32), "AUTHOR", 44, (52, 46, 54))
    if stempel_:
        o = odcisk(w=214, seed=11, tlo=True)
        o = o.resize((214, int(o.size[1] * 0.74)), Image.LANCZOS)
        im.alpha_composite(o, (int(w / 2 - 107), 58))
    return im


def cz_d_zdrada():
    be, re_ = sl("d_zdrada", "betrayed"), sl("d_zdrada", "rejection")
    ko = koniec_kw("d_zdrada")
    return dict(gasnie=be + 0.02, rusza=re_ + 0.02, nitka=ko + 0.14, opada=ko + 0.62, odslania=ko + 0.98)


def s_d_zdrada(st, w, t, T):
    """Lucas po stronie petenta: widać go tylko w szybie. Za szybą gaśnie światło, z góry powoli schodzi pieczątka, nitka zsuwa się z palca."""
    cz = cz_d_zdrada()
    ga, ru, ni, op, od = cz["gasnie"], cz["rusza"], cz["nitka"], cz["opada"], cz["odslania"]
    kadr(st, t, T, "PO", na=(640, 398), ruch_="stoi", pf=P_LALKI, seed=78, drift=0.2, mnoznik=1.50 + 0.05 * A.okno(t, 0, T), wejscie=(0, 26, 0.45))
    pod = A.gladko(A.okno(t, -0.06, 0.62))  # podchodzi do okienka i podsuwa podanie po ladzie
    u = uk(st, t)
    x0, y0, x1, y1 = OB
    g = A.gladko(A.okno(t, ga, ga + 0.42))
    for noc, al in ((True, 1.0), (False, 1.0 - g)):
        if al > 0.01:
            with u.obiekt("biuro za szybą", "dekoracja", rzad="korytarz", p=0.60 + 0.001 * (not noc)):
                st.put(KL.spr(f"biuro {noc}", _biuro_o(noc=noc), rim=0, crop=False, pad=0), SR, y1 + 24, 0.60 + 0.001 * (not noc), w=700, anchor=(0.5, 1.0), shadow=None, alpha=al, tint=(1.0, 0.94, 0.80) if not noc else (0.30, 0.32, 0.46))
    swieci(st, SR, y0 + 130, 700, 0.62, alpha=0.40 * (1 - g), barwa=(1.0, 0.92, 0.66), sy=0.8)
    # odbicie: twarz, sweter, dłoń z nitką na palcu
    odd = math.sin(t * 1.5)
    R = u.lalka("Lucas", "lucas12", 556 - 96 * (1 - pod), 520, y=790 + 1.5 * odd, flip=1.0, rzad="za_meblem", lean=1 + 0.5 * odd, przod=blisko(lambda s: (700 - 96 * (1 - pod), 452 + 2 * odd + 12 * A.gladko(A.okno(t, op, op + 0.6)))), tyl=blisko(lambda s: (516 - 96 * (1 - pod), 560), "tyl"), rece=0.0008, twarz_zakryta="twarz widać tylko w odbiciu, przez szybę", mina=[(0, "neutral"), (ga + 0.1, "zmeczenie")], wejscie=False, tint=(0.78 + 0.10 * g, 0.84 + 0.08 * g, 1.0), kiwa=7 * A.gladko(A.okno(t, op - 0.1, op + 0.6)))
    dx, dy = R["przod"]["dlon"]
    zs = A.okno(t, ni, ni + 0.50) ** 1.7
    if zs < 1:
        nitka_na_palcu(st, t, dx + 10, dy - 6 + 10 * zs, R["p"] + 0.0012, dl=52, zsuw=1.4 * zs)
    for noc, al in ((True, 0.34), (False, 0.30 * (1.0 - g))):  # przez odbicie prześwituje biuro
        if al > 0.01:
            with u.obiekt("biuro prześwituje przez odbicie", "dekoracja", rzad="za_meblem", p=R["p"] + 0.0016 + 0.0001 * (not noc)):
                st.put(KL.spr(f"biuro {noc}", _biuro_o(noc=noc), rim=0, crop=False, pad=0), SR, y1 + 24, R["p"] + 0.0016 + 0.0001 * (not noc), w=596, anchor=(0.5, 1.0), shadow=None, alpha=al, tint=(1.0, 0.94, 0.80) if not noc else (0.30, 0.32, 0.46), blur=0)
    with u.obiekt("szyba okienka", "dekoracja", rzad="za_meblem", p=P_ROL):
        st.put(KL.spr("szyba okienka", _szyba_o(), rim=0, crop=False, pad=0), SR, y1 + 2, P_ROL, w=x1 - x0 + 4, anchor=(0.5, 1.0), shadow=None, blur=0, alpha=1.0 - 0.25 * g)
    with u.obiekt("ścianka z okienkiem", "dekoracja", rzad="za_meblem", p=P_SCB):
        st.put(KL.spr("ścianka z okienkiem", _sciana_o(), rim=0, crop=False, pad=0), -510, -300, P_SCB, w=2300, anchor=(0.0, 0.0), shadow=(0, 6, 10, 0.5), blur=0)
    with u.obiekt("lada z bliska", "mebel", rzad="za_meblem", p=P_LADB):
        st.put(KL.spr("lada z bliska", _lada_o(), rim=0, crop=False, pad=0), CX, y1 - 4, P_LADB, w=2300, anchor=(0.5, 0.0), shadow=(0, -6, 10, 0.35), blur=0)
    # podanie i pieczątka
    SX, SY = 836, 604
    ude = t >= op
    klad(st, "podanie", _podanie_o(ude), SX - 90 * (1 - pod), SY + 150 * (1 - pod), P_LADB + 0.0008, w=236, cien=(4, 6, 6, 0.4))
    zj = A.okno(t, ru, op)
    zj = zj * zj * (3 - 2 * zj)
    wy = A.gladko(A.okno(t, od, od + 0.46))
    py = -40 + (SY - 8 + 40) * zj - 190 * wy
    if t > ru - 0.05:
        px = SX + 6 * math.sin(t * 0.9) * (1 - zj) * 0.5
        with u.obiekt("nitka pieczątki", "dekoracja", p=P_LALKI + 0.0100):
            st.line([(px, py - 190), (px, -160)], P_LALKI + 0.0100, 3, (226, 214, 190), alpha=1.0)
        klad(st, "pieczątka REJECTED", stempel(), px, py, P_LALKI + 0.0110, w=176, cien=(8, 10 + 40 * (1 - zj) + 30 * wy, 14, 0.42))
    if t > od + 0.42:
        u.napis("podanie", (0.18, 0.46, 0.82, 0.94), "REJECTED")
    if 0.62 < t < ru + 1.0:
        u.napis("podanie", (0.26, 0.08, 0.74, 0.42), "AUTHOR")
    swiatlo(st, w, t, barwa=(1.02 - 0.12 * g, 0.97 - 0.02 * g, 0.94 + 0.14 * g), dim=1.08 - 0.10 * g, reflektor=(640, 420, P_LALKI, 720, 0.30 + 0.20 * g))

