"""Pokój do pisania Lucasa (`pokoj`): okno z gołym drzewem, kartki przypięte do ściany, biurko z drzwi na kozłach, kulki papieru.

Warianty w jednym pliku: A — krzesło agenta z przodu, zima 1973 (`d_agent`), B — samo biurko i kulki po kolana, szary zmierzch
(`szkice_krew`), C — to samo okno w nocy, deszcz i jedna lampa, 1978 (`lucas_sam`, akt 4).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

POPIEL, LINIE, DZINS, PLASTER = (141, 144, 150), (236, 230, 201), (93, 118, 145), (224, 169, 130)
OKNO = (486, 118, 724, 398)


@KL.klocek
def _sciana_p(w=2300, h=1000, seed=701, noc=False, kartki=True):
    """Szara ściana z boazerią i cokołem, wycięte okno, przypięte kartki w linie (kartki=False — goła ściana). x = 0 arkusza to x = −510 sceny."""
    k = (62, 74, 98) if noc else (166, 168, 170)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), k, TLO), (KL.R(0, 760, w, h), KL.sh(k, 0.8), dict(TLO, edge=1)), (KL.R(-4, 748, w + 4, 768), KL.sh(k, 1.16), GL2), (KL.R(-4, 872, w + 4, 902), KL.sh(k, 0.62), GL2)], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for x, y, a, b in ((590, 470, 92, 118), (706, 430, 86, 108), (820, 500, 96, 120), (640, 610, 90, 112), (762, 640, 84, 96), (1290, 440, 96, 122), (1410, 480, 88, 108), (1330, 590, 92, 112), (1520, 430, 90, 116), (1640, 520, 92, 112), (440, 520, 88, 104), (1762, 440, 90, 112)) if kartki else ():
            q = LINIE if not noc else KL.sh(LINIE, 0.62)
            d.rectangle([x + 3, y + 4, x + a + 3, y + b + 4], fill=(40, 40, 46, 90))
            d.rectangle([x, y, x + a, y + b], fill=q + (255,), outline=KL.sh(q, 0.8) + (255,))
            for yy in range(y + 20, y + b - 8, 11):
                d.line([(x + 9, yy), (x + a - 9 - r.integers(0, 40), yy)], fill=(74, 84, 116, 170), width=2)
            d.ellipse([x + a / 2 - 4, y + 3, x + a / 2 + 4, y + 11], fill=(190, 70, 54, 255))
    KL.warstwa(im, rys)
    x0, y0, x1, y1 = OKNO
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(x0 + 510 - 18, y0 + 300 - 18, x1 + 510 + 18, y1 + 300 + 22), KL.sh((214, 210, 200), 0.5 if noc else 1.0), GL2)], seed + 3), 0, 0)
    return KL.wytnij(im, [(x0 + 510, y0 + 300, x1 + 510, y1 + 300)])


@KL.klocek
def _za_oknem(pora="zima", w=300, h=320, seed=703):
    kol = {"zima": (206, 210, 214), "zmierzch": (132, 140, 158), "noc": (30, 42, 62)}[pora]
    pien = {"zima": (92, 84, 82), "zmierzch": (58, 56, 64), "noc": (18, 24, 36)}[pora]
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), kol, dict(TLO, shade=0.12)), (KL.P([(0, 262), (90, 240), (190, 252), (w, 236), (w, h), (0, h)]), KL.sh(kol, 0.86), GL)], seed)

    def galaz(d, x, y, a, L, wd):
        if L < 9:
            return
        x1, y1 = x + L * math.cos(a), y + L * math.sin(a)
        d.line([(x, y), (x1, y1)], fill=pien + (255,), width=max(1, int(wd)))
        galaz(d, x1, y1, a - 0.45, L * 0.72, wd * 0.66)
        galaz(d, x1, y1, a + 0.38, L * 0.68, wd * 0.62)
    return KL.warstwa(im, lambda d: galaz(d, 176, 300, -1.62, 74, 13))


@KL.klocek
def _szprosy(w=250, h=292, seed=705, noc=False):
    k = KL.sh((224, 220, 208), 0.5 if noc else 1.0)
    return KL.sklej(w, h, [(KL.R(w / 2 - 5, 0, w / 2 + 5, h), k, GL), (KL.R(0, h * 0.34, w, h * 0.34 + 9), k, GL), (KL.R(0, h * 0.68, w, h * 0.68 + 9), k, GL)], seed)


@KL.klocek
def _biurko_k(w=640, h=250, seed=707):
    """Biurko z drzwi położonych na dwóch kozłach: widać klamkę i płyciny na krawędzi blatu."""
    d = (150, 116, 84)
    parts = []
    for x in (110, w - 110):
        parts += [(KL.L([(x - 6, 40), (x - 54, h)], 13), KL.sh(d, 0.62), GL), (KL.L([(x + 6, 40), (x + 54, h)], 13), KL.sh(d, 0.7), GL), (KL.R(x - 40, 148, x + 40, 160), KL.sh(d, 0.6), GL)]
    parts += [(KL.P([(26, 4), (w - 26, 4), (w - 3, 42), (3, 42)]), KL.sh(d, 1.12), GL2), (KL.R(3, 40, w - 3, 60), KL.sh(d, 0.86), GL2), (KL.E(w * 0.86, 24, 11, 6), (206, 168, 92), GL)]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def kulka(w=58, seed=711, kol=(238, 232, 210)):
    """Kulka zmiętego papieru z kreskami atramentu."""
    r = np.random.default_rng(seed)
    pk = [(w / 2 + (w / 2 - 3) * r.uniform(0.84, 1.0) * math.cos(a), w / 2 + (w / 2 - 3) * r.uniform(0.84, 1.0) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
    im = KL.sklej(w, w, [(KL.P(pk), kol, dict(kind="gladki", edge=1, shade=0.22))], seed)
    c = r.uniform(w * 0.3, w * 0.7, (3, 2))

    def rys(d):
        for q in c:
            for i in range(3):
                x, y = pk[int(r.integers(0, 12))]
                d.line([(q[0], q[1]), ((x + q[0]) / 2, (y + q[1]) / 2)], fill=(150, 142, 124, 200), width=2)
        for i in range(3):
            y = w * (0.32 + 0.16 * i)
            d.line([(w * 0.24, y), (w * (0.5 + 0.1 * i), y + 3)], fill=(74, 84, 116, 150), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def reczna(w=150, h=196, seed=713, tyl=False, kol=(246, 240, 216), nr=0):
    """Odręczna kartka: pętle i zawijasy, strzałki, skreślenia — nic do przeczytania; tyl — kreski prześwitują od spodu; nr — numer strony w rogu."""
    im = KL.sklej(w, h, [(KL.P([(3, 4), (w - 5, 2), (w - 2, h - 6), (5, h - 3)]), kol if not tyl else KL.sh(kol, 0.95), dict(kind="gladki", edge=1, contrast=0.6))], seed)
    r = np.random.default_rng(seed)
    a = 215 if not tyl else 62
    ink = (46, 58, 100, a)

    def rys(d):
        for y in range(24, h - 8, 15):
            d.line([(8, y), (w - 8, y)], fill=(140, 170, 196, 90 if not tyl else 40), width=1)
        y = 22
        n = 0
        while y < h - 18:
            x = 14 + (n % 3) * 5
            kon = w - 14 - r.integers(0, 44)
            pk = []
            f, amp = r.uniform(0.5, 0.95), r.uniform(4.5, 8.0)
            while x < kon:
                pk.append((x + 5 * math.sin(x * f), y + amp * math.cos(x * f * 1.1) - 0.04 * x))
                x += 1.6
            if len(pk) > 2:
                d.line(pk, fill=ink, width=2)
            if n in (2, 6):
                d.line([(16, y + 2), (kon - 6, y - 4)], fill=(190, 56, 48, a), width=3)
            y += 19
            n += 1
        d.arc([w * 0.55, h * 0.36, w * 0.94, h * 0.62], 200, 520, fill=(190, 56, 48, a), width=3)
        d.line([(w * 0.6, h * 0.62), (w * 0.3, h * 0.78), (w * 0.4, h * 0.79)], fill=(190, 56, 48, a), width=3)
        if nr:
            x, y = w * 0.80, h * 0.865
            d.ellipse([x - 21, y - 21, x + 21, y + 21], fill=kol + (255,), outline=(46, 58, 100, a), width=3)
            KL.napis(d, (x, y), str(nr), 32, (46, 58, 100, a), waga=800)
    KL.warstwa(im, rys)
    return im if not tyl else im.transpose(Image.FLIP_LEFT_RIGHT)


@KL.klocek
def lupa(w=74, seed=717):
    h = int(w * 1.75)
    im = KL.sklej(w, h, [(KL.R(w * 0.42, w * 0.9, w * 0.58, h - 4), (92, 58, 40), GL2), (KL.E(w / 2, w / 2, w * 0.47, w * 0.47), (186, 146, 70), GL2)], seed)
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse([w * 0.13, w * 0.13, w * 0.87, w * 0.87], fill=255)
    a = np.asarray(im).copy()
    q = np.asarray(m) > 128
    a[q] = (214, 232, 236, 120)
    im = Image.fromarray(a, "RGBA")
    return KL.warstwa(im, lambda d: d.arc([w * 0.22, w * 0.22, w * 0.78, w * 0.78], 200, 265, fill=(255, 255, 255, 220), width=4))


@KL.klocek
def _krzeslo_a(h=300, seed=719):
    return krzeslo_giete(h, (96, 62, 44), (84, 104, 88), seed)


def scena_p(st, t, pora="zima", biurko=(1010, 0.70, 560), kulki=14, podloga_=8, kartki=True):
    u = uk(st, t)
    noc = pora == "noc"
    x0, y0, x1, y1 = OKNO
    with u.obiekt("widok za oknem", "dekoracja", rzad="korytarz", p=0.47):
        st.put(KL.spr("za oknem " + pora, _za_oknem(pora), rim=0, crop=False, pad=0), (x0 + x1) / 2, (y0 + y1) / 2, 0.47, w=320, anchor=(0.5, 0.5), shadow=None)
    tlo(st, _sciana_p(noc=noc, kartki=kartki))
    klad(st, "szprosy", _szprosy(noc=noc), (x0 + x1) / 2, (y0 + y1) / 2, P_SC + 0.002, w=x1 - x0 + 8, rodzaj="dekoracja", anchor=(0.5, 0.5), blur=None)
    podloga(st, KL.podloga(2300, 200, "deski", (120, 96, 78) if not noc else (72, 60, 62)), y=POD_Y)
    if biurko:
        bx, bp, bw = biurko
        klad(st, "biurko z drzwi", _biurko_k(), bx, 664, bp, w=bw, rodzaj="mebel", rzad="przy_scianie", blur=None)
        r = np.random.default_rng(5)
        for i in range(kulki):
            klad(st, f"kulka tła {i}", kulka(58, 711 + i % 5), bx - bw * 0.42 + bw * 0.84 * r.random(), 664 - bw * 250 / 640 + 26 - 26 * (i % 3) * (r.random() > 0.3), bp + 0.001 + 0.0001 * i, w=34 + 12 * r.random(), rodzaj="dekoracja", blur=None, cien=(2, 3, 3, 0.35))
        for i in range(podloga_):
            klad(st, f"kulka podłogi {i}", kulka(58, 711 + i % 5), 760 + 560 * r.random(), 660 + 14 * r.random(), 0.72 + 0.01 * i, w=36 + 14 * r.random(), rodzaj="dekoracja", blur=None, cien=(3, 4, 4, 0.4))


def cz_d_agent():
    ha, ag = sl("d_agent", "handwritten"), sl("d_agent", "agent")
    return dict(laduja=0.30, bok=ha, do_gory=ha + 1.0, lupa=ag - 0.55, tyl=ag + 0.02, oddaje=ag + 0.72)


def s_d_agent(st, w, t, T):
    """Agent czyta odręczne kartki normalnie, bokiem, do góry nogami, wreszcie od tyłu przez lupę i oddaje je dwoma palcami."""
    cz = cz_d_agent()
    lad, bok, dog, lu, ty, od = cz["laduja"], cz["bok"], cz["do_gory"], cz["lupa"], cz["tyl"], cz["oddaje"]
    kadr(st, t, T, "PO", na=(560 + 74 * A.gladko(A.okno(t, 0.2, od)), 424), ruch_="stoi", pf=P_LALKI, seed=11, drift=0.5, mnoznik=1.36 + 0.06 * A.okno(t, 0, od), wejscie=(-90, 0, 0.45))
    scena_p(st, t, kulki=0, podloga_=0, kartki=False)  # cały dorobek to dwie kartki: bez stosów i bez notatek na ścianie (recenzja 25.12.2026)
    u = uk(st, t)
    AX, H_, SIEDZ = 404, 386, 590
    ys = y_siedzi("agent", H_, SIEDZ)
    klad(st, "krzesło agenta", _krzeslo_a(), AX - 26, 712, P_LALKI - 0.004, h=300, rodzaj="mebel", rzad="lalki")
    # kartka w dłoniach: środek, obrót, strona
    kx, ky = 566, 452
    obr = 90 * A.gladko(A.okno(t, bok - 0.04, bok + 0.26)) + 90 * A.gladko(A.okno(t, dog, dog + 0.3)) + 2.5 * math.sin(t * 5)
    odw = A.okno(t, ty - 0.16, ty + 0.16)  # przewraca kartkę na drugą stronę
    sx = abs(math.cos(math.pi * odw))
    q = A.gladko(A.okno(t, od, od + 0.42))
    prz = A.gladko(A.okno(t, od + 0.5, od + 0.9))  # u Lucasa
    LX = 838
    if t < lad:  # wlatują z lewej
        e = A.okno(t, -0.16, lad)
        kx, ky = 236 + (kx - 236) * e, 210 + (ky - 210) * e - 200 * math.sin(math.pi * e)
        obr = -46 * (1 - e)
    else:
        kx, ky = kx + 48 * q + 104 * prz, ky - 14 * math.sin(math.pi * q) + 34 * q + 6 * prz + 5 * math.exp(-8 * (t - lad)) * math.sin((t - lad) * 30)
        obr = obr - 180 * q
    # agent
    trzyma = t >= lad - 0.05
    lup = A.ruch(A.okno(t, lu, lu + 0.42), 0.05, 0.04) * (1 - A.gladko(A.okno(t, od - 0.05, od + 0.25)))

    def lewa(szk):  # dolny lewy róg kartki
        return kx - 60 * max(0.25, sx) * (1 - q) - 62 * q, ky + 38 - 74 * q

    def prawa(szk):
        a = (kx + 6, ky + 84 * (1 - 0.35 * abs(math.sin(math.radians(obr)))))
        kie = szk["korpus"](176, 330)
        cel = (kx + 4, ky + 60)
        if lup > 0 or t > lu:
            z1 = A.gladko(A.okno(t, lu - 0.3, lu))
            b = (a[0] + (kie[0] - a[0]) * z1, a[1] + (kie[1] - a[1]) * z1)
            return b[0] + (cel[0] - b[0]) * lup, b[1] + (cel[1] - b[1]) * lup
        if t > lu - 0.3:
            z1 = A.gladko(A.okno(t, lu - 0.3, lu))
            return a[0] + (kie[0] - a[0]) * z1, a[1] + (kie[1] - a[1]) * z1
        return a
    mina = [(0, "neutral"), (bok + 0.05, "zdziwienie"), (dog + 0.1, "zlosc"), (ty + 0.1, "zdziwienie"), (od + 0.1, "zmeczenie")]
    przech = 13 * A.gladko(A.okno(t, bok, bok + 0.3)) * (1 - A.okno(t, dog - 0.1, dog + 0.1)) - 15 * A.gladko(A.okno(t, dog, dog + 0.3)) * (1 - A.okno(t, lu, lu + 0.3))
    puszcza = A.gladko(A.okno(t, od + 0.72, od + 1.05))

    def przod(szk):
        return lewa(szk) if trzyma else (470 + 40 * A.okno(t, 0, lad), 474)
    if puszcza > 0:  # dłoń agenta nie jedzie za kartką do Lucasa
        gx, gy = 566 + 48 - 62, 452 + 34 + 38 - 74

        def przod(szk):
            r = A.dlon_z_kata(szk, 40)
            return gx + (r[0] - gx) * puszcza, gy + (r[1] - gy) * puszcza
    elif prz > 0:
        def przod(szk):
            return 566 + 48 - 62 + 14 * prz, 450
    szk = u.lalka("agent", "agent", AX, H_, y=ys, flip=1.0, siedzi=True, nogi=STOPY, lean=3 + 5 * lup - 4 * q, przod=blisko(przod), tyl=blisko(prawa, "tyl") if trzyma else (470, 500), lokiec=("dol", "dol"), mina=mina, wejscie=False, kiwa=przech + 9 * lup)
    # druga kartka leży na kolanach
    e = A.okno(t, -0.1, lad + 0.12)
    k2 = A.tor(t, (-0.1, (214, 470)), (0.12, (330, 440)), (lad + 0.12, (AX + 40, 582)))  # leci osobno, niżej: od pierwszej klatki widać dwie
    klad(st, "druga kartka", reczna(seed=714, nr=2), k2[0], k2[1], P_LALKI + 0.0006, w=112, anchor=(0.5, 0.5), rot=40 - 24 * e, sy=0.62 if e >= 1 else 1.0, z=0.06)
    klad(st, "kartka", reczna(tyl=odw > 0.5, nr=1), kx, ky, P_LALKI + (0.0008 if prz < 0.5 else 0.0010), w=152, anchor=(0.5, 0.5), rot=obr, sx=max(0.05, sx), z=0.04, cien=(6, 9, 9, 0.42))
    if lup > 0.02 or (t > lu and t < od + 0.2):
        hx, hy = szk["tyl"]["dlon"]
        klad(st, "lupa", lupa(), hx, hy + 8, P_LALKI + 0.0014, h=104, anchor=(0.5, 0.86), rot=14 - 30 * lup, z=0.1, alpha=1.0)
    # Lucas czeka po prawej: przestępuje z nogi na nogę, wyciąga rękę, bierze kartkę
    bierze = A.ruch(A.okno(t, od + 0.05, od + 0.5), 0.06, 0.04)

    def l_przod(szk):
        a = A.dlon_z_kata(szk, 22 + 6 * math.sin(t * 6))
        c = (kx + 66, ky + 30)
        return a[0] + (c[0] - a[0]) * bierze, a[1] + (c[1] - a[1]) * bierze
    u.lalka("Lucas", "lucas71", LX + 5 * math.sin(t * 2.4) - 34 * bierze, 390, y=STOPY, flip=-1.0, przod=blisko(l_przod), tyl=A.siega(lambda s: s["punkt"](168, 196), t, bok + 0.1, bok + 0.5, dog + 0.9, dog + 1.2, kat0=14, reka="tyl"),
            mina=[(0, "radosc"), (bok + 0.2, "zdziwienie"), (dog + 0.25, "strach"), (od + 0.7, "zmeczenie")], wejscie=False, kiwa=5 * math.sin(t * 3))
    podpis(st, t, "HIS AGENT, 1973", 404, 236, t0=0.2, trwanie=2.0)
    for x0_ in (bok, dog, ty):
        kreski(st, t, x0_ + 0.05, kx, ky, P_LALKI + 0.004, r=112, ile=9, trwa=0.18)
    rampa(st)
    klad(st, "światło z okna", KL.snop(300, 620), 610, 130, 0.72, w=520, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=-10, cien=None, mode="add", alpha=0.20)
    swiatlo(st, w, t, barwa=(0.98, 1.0, 1.04), dim=1.06)


# ---------- wariant B: samo biurko, zmierzch, plastry (szkice_krew) ----------

@KL.klocek
def plaster_(w=86, seed=731):
    """Zwykły plaster: zaokrąglony pasek z jaśniejszym środkiem i kropkami."""
    h = int(w * 0.36)
    im = KL.sklej(w, h, [(KL.M(KL.R(h / 2, 2, w - h / 2, h - 2), KL.E(h / 2, h / 2, h / 2 - 2, h / 2 - 2), KL.E(w - h / 2, h / 2, h / 2 - 2, h / 2 - 2)), PLASTER, dict(kind="gladki", edge=1)),
                         (KL.R(w * 0.34, 3, w * 0.66, h - 3), KL.sh(PLASTER, 1.12), dict(kind="gladki", cien=0))], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(150, 96, 66, 200)) for x in (w * 0.16, w * 0.24, w * 0.76, w * 0.84) for y in (h * 0.36, h * 0.64)])


@KL.klocek
def olowek_(w=190, seed=733, plastry=2):
    """Gruby żółty ołówek: grafit z prawej, gumka z lewej, na środku plastry."""
    h = int(w * 0.13)
    im = KL.sklej(w, h, [(KL.R(3, 3, w * 0.1, h - 3), (214, 128, 122), GL), (KL.R(w * 0.09, 2, w * 0.15, h - 2), (190, 188, 180), GL), (KL.R(w * 0.14, 2, w * 0.86, h - 2), (232, 178, 58), dict(kind="gladki", edge=1, shade=0.2)),
                         (KL.P([(w * 0.855, 2), (w * 0.97, h * 0.42), (w * 0.97, h * 0.58), (w * 0.855, h - 2)]), (232, 200, 156), GL), (KL.P([(w * 0.94, h * 0.33), (w - 2, h / 2), (w * 0.94, h * 0.67)]), (46, 44, 50), GL)], seed)
    for i in range(plastry):
        q = plaster_(int(h * 1.9)).rotate(78 + 14 * i, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(q.crop((0, 0, q.size[0], min(q.size[1], h))) if q.size[1] <= h else q.resize((int(q.size[0] * h / q.size[1]), h)), (int(w * (0.36 + 0.2 * i)), 0))
    return im


@KL.klocek
def _arkusz_b(w=420, h=300, seed=735):
    """Jedna żółtawa kartka w linie na pochyłym pulpicie; oprócz dopisywanych słów jest pusta."""
    im = KL.sklej(w, h, [(KL.P([(2, h - 12), (18, 6), (w - 18, 6), (w - 2, h - 12), (w - 3, h - 2), (3, h - 2)]), (118, 86, 58), dict(kind="gladki", edge=2, contrast=1.1)),
                         (KL.P([(24, h - 22), (37, 16), (w - 37, 14), (w - 24, h - 24)]), LINIE, dict(kind="gladki", edge=1, contrast=0.6))], seed)

    def rys(d):
        for i in range(8):
            y = 52 + i * 28
            a = 13 * (h - y) / h
            d.line([(30 + a, y), (w - 30 - a, y)], fill=(120, 156, 190, 150), width=2)
        d.line([(72, 18), (62, h - 24)], fill=(206, 110, 100, 170), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _slowo(txt="THE", w=150, seed=737):
    """Jedno słowo wypisane grubym ołówkiem drukowanymi literami."""
    im = Image.new("RGBA", (w, 74), (0, 0, 0, 0))
    KL.napis(ImageDraw.Draw(im), (w / 2, 37), txt, 58, (52, 50, 58, 245), waga=800)
    return tusz(im, 0.35, seed)


@KL.klocek
def _skreslenie(k=1.0, w=190, h=70, seed=739):
    """Dwie grube kreski ołówka przez słowo (słowo dalej widać); k — ile już narysowane."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    r = np.random.default_rng(seed)
    d = ImageDraw.Draw(im)
    for j, (y0, y1) in enumerate(((h * 0.58, h * 0.42), (h * 0.44, h * 0.62))):
        q = min(1.0, max(0.0, k * 2 - j))
        if q > 0:
            pk = [(5 + (w - 10) * i / 12, y0 + (y1 - y0) * i / 12 + r.uniform(-2, 2)) for i in range(13)][:max(2, int(round(13 * q)))]
            d.line(pk, fill=(42, 40, 48, 248), width=8, joint="curve")
    return im


def cz_szkice_krew():
    wh, bl = sl("szkice_krew", "whenever"), sl("szkice_krew", "bled")
    return dict(skresla=0.0, wzdycha=1.15, pisze=wh + 0.02, skresla2=wh + 0.85, plaster=bl + 0.05, dmucha=bl + 1.05)


def s_szkice_krew(st, w, t, T):
    """Lucas skreśla jedyne słowo na stronie, dopisuje następne, też je skreśla i zakleja kartkę plastrem. Żadnej krwi."""
    cz = cz_szkice_krew()
    wz, pi, s2, pl, dm = cz["wzdycha"], cz["pisze"], cz["skresla2"], cz["plaster"], cz["dmucha"]
    kadr(st, t, T, "PO", na=(672 + 26 * A.gladko(A.okno(t, 0.3, pl)), 446 + 16 * A.gladko(A.okno(t, 0.3, pl))), ruch_="stoi", pf=P_LALKI, seed=16, drift=0.5, mnoznik=1.60 + 0.24 * A.gladko(A.okno(t, 0.2, pl)), wejscie=(0, -40, 0.5))
    scena_p(st, t, pora="zmierzch", biurko=None)
    u = uk(st, t)
    lampa(st, t, 806, KL.lampa("klosz", (96, 116, 104)), h=70, y=128, alpha=0.42, w_swiatla=560, p=0.7)
    klad(st, "kapelusz", kapelusz(True), 322, 334, P_SC + 0.01, w=120, rodzaj="rzecz", rot=-6)
    H_, SIEDZ = 404, 580
    # biurko: szeroki blat przed Lucasem, na nim pulpit z kartką
    klad(st, "biurko z drzwi", _biurko_k(), 690, 846, P_BLAT, w=700, rodzaj="mebel", rzad="lalki")
    AX, AY = 786, 634  # środek dołu pulpitu
    klad(st, "kartka", _arkusz_b(), AX, AY, P_BLAT + 0.0002, w=286, cien=(8, 8, 10, 0.45))
    S1, S2 = (AX - 52, AY - 142), (AX - 56, AY - 86)
    klad(st, "słowo 1", _slowo("THE"), *S1, P_BLAT + 0.0003, w=92, anchor=(0.5, 0.5), rot=-2, cien=None)
    k1 = A.okno(t, -0.5, 0.62)
    if t >= 0.0:
        klad(st, "skreślenie 1", _skreslenie(max(1, round(k1 * 12)) / 12), *S1, P_BLAT + 0.0004, w=112, anchor=(0.5, 0.5), cien=None)
    kp = A.okno(t, pi, pi + 0.42)
    if kp > 0:
        klad(st, "słowo 2", _slowo("A"), S2[0], S2[1], P_BLAT + 0.0003, w=92, anchor=(0.5, 0.5), rot=3, cien=None, alpha=min(1, kp * 1.6))
    k2 = A.okno(t, s2, s2 + 0.6)
    if k2 > 0:
        klad(st, "skreślenie 2", _skreslenie(max(1, round(k2 * 12)) / 12, seed=740), S2[0], S2[1], P_BLAT + 0.0004, w=82, anchor=(0.5, 0.5), cien=None)
    # dłoń z ołówkiem: idzie po słowach
    def pisak():
        if t < 0.62:
            return S1[0] - 50 + 100 * ((k1 * 2) % 1.0 if k1 < 1 else 1.0), S1[1] + 6 * math.sin(k1 * 6)
        if t < pi:
            q = A.gladko(A.okno(t, 0.62, pi - 0.1))
            return S1[0] + 50 + (S2[0] - 16 - S1[0] - 50) * q, S1[1] + 10 + (S2[1] + 18 - S1[1] - 10) * q - 34 * math.sin(math.pi * q) + 3 * math.sin(t * 9)
        if t < s2:
            return S2[0] - 16 + 30 * kp, S2[1] + 18 * math.cos(kp * 14)
        if k2 < 1:
            return S2[0] - 36 + 72 * ((k2 * 2) % 1.0), S2[1] + 6 * math.sin(k2 * 6)
        q = A.gladko(A.okno(t, s2 + 0.6, s2 + 1.0))
        return S2[0] + 36 - 66 * q, S2[1] + 66 * q
    px, py = pisak()
    prz = A.gladko(A.okno(t, pl - 0.42, pl - 0.08)) * (1 - A.gladko(A.okno(t, pl + 0.28, pl + 0.7)))  # druga ręka przykleja plaster

    def tyl(s):
        a = (AX - 142, AY - 34)
        c = (S2[0] - 34, S2[1] - 6)
        return a[0] + (c[0] - a[0]) * prz, a[1] + (c[1] - a[1]) * prz - 26 * math.sin(math.pi * prz)
    dmu = A.puls(t, dm, 0.2, 0.35, 0.3)
    L = u.lalka("Lucas", "lucas71", 606, H_, y=y_siedzi("lucas71", H_, SIEDZ), flip=1.0, siedzi=True, rece=RECE, lean=2 + 3 * dmu + 2 * math.sin(math.pi * A.okno(t, wz, wz + 0.8)), przod=blisko((px - 44, py + 24)), tyl=blisko(tyl, "tyl"),
                mina=[(0, "zlosc"), (0.7, "zmeczenie"), (pi, "neutral"), (s2, "zlosc"), (pl + 0.05, "zmeczenie"), (dm + 0.1, "zdziwienie")], wejscie=False, kiwa=6 + 4 * math.sin(t * 2.2) + 4 * dmu)
    hx, hy = L["przod"]["dlon"]
    kat = -28 + 5 * math.sin(t * 26) * (k1 < 1 or 0 < k2 < 1)
    klad(st, "ołówek", olowek_(), hx, hy - 2, L["p"] + RECE + 0.0003, w=118, anchor=(0.42, 0.5), rot=kat, cien=(3, 4, 4, 0.4), z=0.05)
    for i, (r_, x, y, a) in enumerate((("przod", 5, 1, 64), ("przod", -7, 5, 40), ("tyl", 4, 3, 70), ("tyl", -8, 6, 48))):
        dx, dy = L[r_]["dlon"]
        klad(st, f"plaster na palcu {i}", plaster_(), dx + x, dy + y, L["p"] + RECE + 0.0004, w=23, anchor=(0.5, 0.5), rot=a, cien=None, z=0.08)
    # plaster na kartkę
    if t > pl - 0.42:
        if t < pl:
            tx, ty = L["tyl"]["dlon"]
            q = (tx + 12, ty + 6, -14 + 12 * math.sin(t * 22), 0.9)
        else:
            q = (S2[0] - 2, S2[1] - 2, -9, 1.0 + 0.12 * A.puls(t, pl, 0.03, 0.03, 0.12))
        klad(st, "plaster na kartce", plaster_(), q[0], q[1], L["p"] + RECE + 0.0005 if t < pl else P_BLAT + 0.0005, w=104 * q[3], anchor=(0.5, 0.5), rot=q[2], cien=(3, 4, 4, 0.45), z=0.09 if t < pl else 0)
    kreski(st, t, pl, S2[0], S2[1], P_LALKI + 0.004, r=62, ile=9, trwa=0.18)
    if 1.0 < t < s2 - 0.05:
        u.napis("słowo 1", (0.02, 0.06, 0.98, 0.94), "THE", ("skreślenie 1", "ołówek"))
    # kulki papieru po kolana: z przodu, jedna się stacza
    r = np.random.default_rng(9)
    for i in range(16):
        x = 250 + 54 * i + r.uniform(-14, 14)
        klad(st, f"kulka z przodu {i}", kulka(58, 711 + i % 5), x, 742 - 30 * (i % 2) - 14 * (i % 3) + 1.5 * math.sin(t * 2 + i), P_PRZOD + 0.0002 * i, w=74 + 22 * r.random(), rodzaj="dekoracja", rot=40 * i, cien=(4, 6, 6, 0.4))
    q = A.okno(t, s2 + 0.1, s2 + 0.9)
    if 0 < q < 1:
        klad(st, "tocząca się kulka", kulka(58, 713), 968 + 60 * q, 580 + 200 * q ** 2.2, P_PRZOD - 0.002, w=54, anchor=(0.5, 0.5), rot=420 * q)
    rampa(st)
    odslona(st, t, 2)
    swiatlo(st, w, t, barwa=(1.06, 0.99, 0.90), dim=0.98)


# ---------- wariant C: noc, deszcz, porządne biurko (lucas_sam) ----------

@KL.klocek
def _biurko_c(w=620, h=210, seed=751):
    """Porządne biurko z ciemnego drewna: blat, dwie szuflady, toczone nogi."""
    k = (108, 74, 51)
    return KL.sklej(w, h, [(KL.R(20, 26, w - 20, 82), KL.sh(k, 0.86), GL2), (KL.R(34, 78, 58, h - 3), KL.sh(k, 0.92), GL2), (KL.R(w - 58, 78, w - 34, h - 3), KL.sh(k, 0.92), GL2)] + [(KL.R(x, 38, x + 180, 72), KL.sh(k, 1.08), GL2) for x in (w / 2 - 200, w / 2 + 20)]
                    + [(KL.E(x, 55, 6, 6), (226, 184, 90), GL) for x in (w / 2 - 110, w / 2 + 110)] + [(KL.R(3, 3, w - 3, 32), KL.sh(k, 1.22), dict(edge=2))], seed)


@KL.klocek
def _kartka_c(w=236, h=84, seed=753):
    """Czysta kartka na blacie, w skrócie."""
    return KL.sklej(w, h, [(KL.P([(26, 3), (w - 16, 3), (w - 3, h - 3), (3, h - 3)]), (250, 245, 228), dict(kind="gladki", edge=2, contrast=0.4))], seed)


@KL.klocek
def _lampka_c(w=130, h=200, seed=755):
    """Lampka biurkowa z żółtym kloszem."""
    return KL.sklej(w, h, [(KL.E(w / 2, h - 12, 40, 10), (70, 58, 52), GL2), (KL.R(w / 2 - 4, 70, w / 2 + 4, h - 14), (150, 116, 62), GL), (KL.P([(38, 6), (w - 38, 6), (w - 4, 82), (4, 82)]), (240, 192, 92), dict(edge=2, shade=-0.1))], seed)


def cz_lucas_sam():
    return dict(odsuwa=0.0, siada=0.62, patrzy=sl("lucas_sam", "write"), pisze=sl("lucas_sam", "hand") + 0.02)


def _pismo_c(q):
    """Droga ołówka przez pierwsze słowo: pętelki pisma (ułamek 0–1)."""
    return 92 * q + 5 * math.sin(q * 34), 9 * math.cos(q * 34) - 9 - 16 * math.exp(-((q - 0.16) / 0.06) ** 2) - 13 * math.exp(-((q - 0.66) / 0.05) ** 2)


def s_lucas_sam(st, w, t, T):
    """Noc i deszcz: Lucas dosuwa się do porządnego biurka, długo patrzy na pustą kartkę i dopiero wtedy zaczyna pisać ręką."""
    cz = cz_lucas_sam()
    si, pa, pi = cz["siada"], cz["patrzy"], cz["pisze"]
    k = A.gladko(A.okno(t, 0.2, T - 0.5))
    kadr(st, t, T, "PO", na=(630 + 84 * k, 420 + 40 * k), ruch_="stoi", pf=P_LALKI, seed=44, drift=0.2, mnoznik=1.24 + 0.50 * k)
    scena_p(st, t, pora="noc", biurko=None)
    u = uk(st, t)
    x0, y0, x1, y1 = OKNO
    r = np.random.default_rng(44)
    for i in range(44):  # krople spływają po szybie
        x, v, f, dl = r.uniform(x0 + 8, x1 - 8), r.uniform(120, 420), r.uniform(0, 1), r.uniform(10, 34)
        y = y0 + ((f * 300 + v * t) % (y1 - y0 - 8)) + 4
        st.line([(x, max(y0, y - dl)), (x + 1.5 * math.sin(y * 0.05), y)], P_SC + 0.0012, width=2.2 if i % 3 else 3.4, color=(170, 196, 220), alpha=0.55)
    BL = 566
    klad(st, "biurko", _biurko_c(), 828, 716, P_BLAT, w=600, rodzaj="mebel", rzad="lalki", cien=(10, 12, 16, 0.45))
    klad(st, "lampka", _lampka_c(), 1040, BL - 38 + 8, P_BLAT + 0.0020, w=118)
    KX_, KY_ = 762, BL - 18
    klad(st, "pusta kartka", _kartka_c(), KX_, KY_ + 14, P_BLAT + 0.0022, w=214, cien=(3, 4, 4, 0.35))
    H_ = 400
    sd = A.gladko(A.okno(t, 0.34, 0.34 + 0.46))
    LX = 536 - 74 * (1 - A.gladko(A.okno(t, -0.12, 0.36))) + 22 * A.gladko(A.okno(t, 0.7, 1.1))
    kx = 548 - 34 * A.gladko(A.okno(t, 0.0, 0.32)) + 22 * A.gladko(A.okno(t, 0.7, 1.1))
    klad(st, "krzesło", _krzeslo_a(), kx - 14, 716, P_LALKI - 0.004, h=292, rodzaj="mebel", rzad="lalki")
    SIED = 584
    ys = y_siedzi("lucas78", H_, SIED)
    # ołówek: grot (ox, oy) — wisi nad kartką, potem pisze pętelkami
    op = A.gladko(A.okno(t, pi - 0.24, pi))
    q = A.okno(t, pi, T - 0.25)
    px, py = _pismo_c(q)
    ox = KX_ - 52 + 26 * (1 - op) + px * (q > 0) + 3 * math.sin(t * 2.2) * (1 - op)
    oy = KY_ - 6 - 40 * (1 - op) + py * 0.6 * (q > 0) + 4 * math.sin(t * 3.1) * (1 - op)
    bierze = A.gladko(A.okno(t, 0.75, 1.15))

    def przod(s):
        a = (kx + 30, 520) if t < 0.36 else s["punkt"](226, 330)
        return a[0] + (ox - 40 - a[0]) * bierze, a[1] + (oy - 38 - a[1]) * bierze
    sch = 9 * A.okno(t, pa, pa + 1.0) + 5 * op
    L = u.lalka("Lucas", "lucas78", LX - 20 * (1 - sd), H_, y=STOPY + (ys - STOPY) * sd, flip=1.0, hop=9 * abs(math.sin(math.pi * A.okno(t, -0.12, 0.36) * 2)) * (t < 0.36), siedzi=sd > 0.5, nogi=STOPY if sd > 0.5 else None, lean=2 + 5 * (1 - A.okno(t, 0.1, 0.4)) + 7 * bierze + 4 * op, przod=blisko(przod), tyl=blisko((KX_ - 104, KY_ + 4), "tyl") if t > 0.9 else 12, mina=[(0, "neutral"), (pa + 0.2, "zmeczenie"), (pi, "neutral")], wejscie=False, kiwa=sch + 1.5 * math.sin(t * 1.7))
    if bierze > 0.35:
        hx, hy = L["przod"]["dlon"]
        kat = math.degrees(math.atan2(oy - hy, ox - hx))
        klad(st, "ołówek", olowek_(plastry=0), hx + (ox - hx) * 1.0, hy + (oy - hy) * 1.0, L["p"] + 0.0030, w=104, anchor=(0.985, 0.5), rot=kat, cien=(3, 5, 5, 0.4))
    if q > 0:
        n = max(2, int(90 * q))
        pts = [(KX_ - 52 + _pismo_c(i / 90)[0], KY_ - 6 + _pismo_c(i / 90)[1] * 0.6) for i in range(n + 1)]
        st.line(pts, P_BLAT + 0.0024, width=2.6, color=(52, 50, 60), alpha=0.95)
    swieci(st, 980, 470, 900, P_BLAT + 0.012, alpha=0.24, barwa=(1.0, 0.80, 0.45), sy=0.8)
    swieci(st, 1040, 420, 260, P_BLAT + 0.012, alpha=0.30, barwa=(1.0, 0.86, 0.55))
    rampa(st)
    swiatlo(st, w, t, barwa=(0.98, 0.97, 1.02), dim=0.84)
