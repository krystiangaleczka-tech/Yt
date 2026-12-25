"""Montażownia (`montaz`): girlandy taśmy na haczykach, stół w poprzek, kosze, szpule (`montaz_kosz`, `montaz_troje`, `kurtz_pomysl`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np
from zestaw_gw import figura  # noqa: F401

OLIWKA, BURSZTYN, OLOWEK_C, EKRANIK = (75, 74, 36), (201, 131, 49), (196, 58, 58), (236, 235, 220)
BLAT = 520


@KL.klocek
def _sciana_m(w=2300, h=1000, seed=1601):
    """Ciemna oliwka, listwa z haczykami, tablica korkowa z paskami, półka z puszkami filmowymi."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), KL.sh(OLIWKA, 1.12), TLO), (KL.R(0, 340, w, 362), (120, 88, 54), GL2), (KL.R(0, 760, w, h), KL.sh(OLIWKA, 0.8), GL)], seed)
    r = np.random.default_rng(seed)
    par = []
    for x0 in (300, 1420):
        for y in (540, 660):
            par.append((KL.R(x0, y, x0 + 420, y + 13), (120, 88, 54), GL2))
            x = x0 + 24
            while x < x0 + 360:
                n = int(r.integers(1, 5))
                for j in range(n):
                    par.append((KL.R(x, y - 15 * (j + 1), x + 74, y - 15 * j - 1), [(150, 154, 156), (176, 178, 176), (124, 130, 134)][int(r.integers(0, 3))], GL))
                x += 74 + int(r.uniform(8, 30))
    KL._przyklej(im, KL.sklej(w, h, par, seed + 1), 0, 0)
    return im


@KL.klocek
def _girlanda(i=0, w=74, h=250, seed=1605):
    """Dwa paski taśmy wiszące z haczyka."""
    r = np.random.default_rng(seed + i)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for dx, dl in ((8, r.uniform(0.7, 1.0)), (38, r.uniform(0.55, 0.95))):
        o = ogniwo(int(r.integers(0, 3))).rotate(90, expand=True).resize((26, 32), Image.LANCZOS)
        for y in range(0, int(h * dl) - 32, 31):
            im.paste(o, (int(dx + 5 * math.sin(y / 60 + i)), y))
    return im


@KL.klocek
def _stol_m(w=1500, h=210, seed=1607):
    """Długi stół montażowy: jasny blat ze sklejki, matówka podświetlana, nogi."""
    k = (150, 106, 66)
    par = [(KL.R(x, 40, x + 22, h - 2), KL.sh(k, 0.7), GL2) for x in (70, w // 2 - 11, w - 92)] + [(KL.R(20, 34, w - 20, 84), KL.sh(k, 0.84), GL2), (KL.R(0, 2, w, 40), k, dict(edge=2, contrast=0.9))]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _szpula(d_=140, pelna=1.0, seed=1609):
    """Metalowa szpula z otworami; pelna — ile taśmy nawinięte (0..1)."""
    c = d_ / 2
    m = (176, 180, 184)
    par = [(KL.E(c, c, c - 2, c - 2), m, dict(edge=2, shade=0.2))]
    par += [(KL.E(c + c * 0.56 * math.cos(a), c + c * 0.56 * math.sin(a), c * 0.24, c * 0.24), OLIWKA if pelna < 0.05 else KL.sh(BURSZTYN, 0.8), GL) for a in np.linspace(0, 2 * math.pi, 5, endpoint=False)]
    im = KL.sklej(d_, d_, par + [(KL.E(c, c, c * 0.16, c * 0.16), (92, 96, 102), GL)], seed)
    if pelna > 0.05:
        im = KL.warstwa(im, lambda d: d.ellipse([c - c * (0.3 + 0.6 * pelna), c - c * (0.3 + 0.6 * pelna), c + c * (0.3 + 0.6 * pelna), c + c * (0.3 + 0.6 * pelna)], outline=(120, 74, 30, 255), width=5))
    return im


@KL.klocek
def _ekranik(w=210, h=190, seed=1611):
    """Przeglądarka montażowa: mały świecący ekranik bez obrazu, korbki."""
    k = (92, 104, 98)
    return KL.sklej(w, h, [(KL.R(w * 0.3, h - 40, w * 0.7, h - 2), KL.sh(k, 0.7), GL2), (KL.R(8, 6, w - 8, h - 34), k, dict(edge=2, shade=0.2)), (KL.R(26, 22, w - 26, h - 54), (40, 40, 38), GL2), (KL.R(34, 30, w - 34, h - 62), EKRANIK, GL), (KL.E(24, h - 40, 14, 14), (200, 196, 180), GL), (KL.E(w - 24, h - 40, 14, 14), (200, 196, 180), GL)], seed)


@KL.klocek
def _kosz_m(w=210, h=190, seed=1613, przod=False, kol=(196, 188, 160)):
    """Płócienny kosz na ścinki na drucianym stelażu; przód — sama ściana, żeby taśma leżała w środku."""
    if not przod:
        return KL.sklej(w, h, [(KL.R(10, 8, w - 10, h * 0.6), KL.sh(kol, 0.5), GL), (KL.R(2, 2, w - 2, 16), (120, 122, 126), GL2)], seed)
    im = KL.sklej(w, h, [(KL.P([(4, 26), (w - 4, 26), (w - 20, h - 4), (20, h - 4)]), kol, dict(edge=3, shade=0.18)), (KL.R(0, 14, w, 30), (120, 122, 126), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.line([(20 + i * (w - 40) / 6, 34), (32 + i * (w - 64) / 6, h - 8)], fill=KL.sh(kol, 0.8) + (200,), width=3) for i in range(7)])


@KL.klocek
def _klab(w=230, h=150, seed=1615):
    """Kłąb taśmy: pętle jedna na drugiej."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = np.random.default_rng(seed)
    for i in range(22):
        cx, cy, rx, ry = r.uniform(50, w - 50), r.uniform(h * 0.42, h - 34), r.uniform(26, 48), r.uniform(18, 34)
        a0 = r.uniform(0, 360)
        b = [cx - rx, cy - ry, cx + rx, cy + ry]
        d.arc(b, a0, a0 + 290, fill=(96, 58, 28, 255), width=13)
        d.arc([b[0] + 3, b[1] + 3, b[2] - 3, b[3] - 3], a0 + 3, a0 + 286, fill=((214, 146, 60), (196, 126, 46), (230, 168, 84))[i % 3] + (255,), width=7)
    return im


@KL.klocek
def _taboret(w=150, h=130, seed=1617):
    k = (132, 92, 58)
    return KL.sklej(w, h, [(KL.L([(30, 20), (14, h - 3)], 12), KL.sh(k, 0.8), GL), (KL.L([(w - 30, 20), (w - 14, h - 3)], 12), KL.sh(k, 0.9), GL), (KL.R(26, h * 0.6, w - 26, h * 0.6 + 9), KL.sh(k, 0.75), GL), (KL.R(4, 4, w - 4, 24), k, GL2)], seed)


@KL.klocek
def _ostrze(lewe=True, w=34, h=112, seed=1619):
    """Pół nożyczek: ucho i ostrze (składa się z drugą połówką w nitowanym środku)."""
    s = [(KL.P([(w * 0.42, 4), (w * 0.62, 8), (w * 0.72, h * 0.52), (w * 0.36, h * 0.56)]), (200, 206, 212), GL2), (KL.L([(w * 0.52, h * 0.5), (w * 0.50, h * 0.72)], 9), OLOWEK_C, GL), (KL.E(w * 0.5, h * 0.84, w * 0.42, h * 0.14), OLOWEK_C, GL), (KL.E(w * 0.5, h * 0.84, w * 0.22, h * 0.08), KL.sh(OLIWKA, 1.0), GL)]
    im = KL.sklej(w, h, s, seed)
    return im if lewe else im.transpose(Image.FLIP_LEFT_RIGHT)


def nozyczki(st, nazwa, x, y, p, kat, rozw, w=24):
    """Nożyczki: rozw — kąt rozwarcia ostrzy w stopniach; (x, y) — nit."""
    for lw in (True, False):
        klad(st, f"{nazwa} {'l' if lw else 'p'}", _ostrze(lw), x, y, p + (0.0001 if lw else 0), w=w, anchor=(0.5, 0.52), rot=kat + (rozw if lw else -rozw) / 2 + (0 if lw else 0), cien=(3, 4, 4, 0.4), z=0.04)


def scena(st, t, ekran_x=1020, stol=True):
    u = uk(st, t)
    tlo(st, _sciana_m())
    podloga(st, KL.podloga(2300, 200, "deski", (116, 84, 54)), y=POD_Y)
    for i, x in enumerate(range(-80, 1400, 118)):
        klad(st, f"girlanda {i}", _girlanda(i % 5), x + 14, 52, P_SC + 0.01 + 0.0005 * (i % 3), h=210 + 34 * (i % 3), rodzaj="dekoracja", anchor=(0.5, 0.0), rot=1.6 * math.sin(t * 1.4 + i), blur=0, cien=(6, 8, 8, 0.35))
    lampa(st, t, 640, KL.lampa("klosz", (150, 120, 60)), h=150, seed=9, w_swiatla=640, alpha=0.3)
    if stol:
        klad(st, "stół montażowy", _stol_m(), 700, 708, P_BLAT, w=1300, rodzaj="mebel", rzad="lalki")
    if ekran_x:
        klad(st, "ekranik", _ekranik(), ekran_x, BLAT + 8, P_BLAT + 0.0002, w=168, rodzaj="mebel", rzad="lalki")
        swieci(st, ekran_x, BLAT - 90, 330, P_BLAT + 0.0004, alpha=0.20 + 0.03 * math.sin(t * 27), barwa=(1.0, 0.98, 0.86))


def cz_montaz_kosz():
    th, sta = sl("montaz_kosz", "threw"), sl("montaz_kosz", "started")
    return dict(wjezdza=0.0, sklada=th + 0.02, spada=sta - 0.36, laduje=sta + 0.02, szpula=sta + 0.18)


def s_montaz_kosz(st, w, t, T):
    """Kilometr taśmy wjeżdża do kosza; kosz składa się jak harmonijka, spada w większy, a na stół wtacza się pusta szpula."""
    cz = cz_montaz_kosz()
    sk, sp, la, sz = cz["sklada"], cz["spada"], cz["laduje"], cz["szpula"]
    dol = A.gladko(A.okno(t, sp + 0.05, la)) * (1 - A.gladko(A.okno(t, la + 0.25, la + 0.7)))
    kadr(st, t, T, "PO", na=(640 - 50 * dol, 424 + 52 * dol), ruch_="stoi", pf=P_LALKI, seed=31, drift=0.5, mnoznik=1.26 + 0.14 * A.gladko(A.okno(t, 0.1, sk)) + 0.08 * dol, wejscie=(0, -20, 0.35), wstrzas=[(sk, 5), (la, 9)])
    u = uk(st, t)
    scena(st, t, ekran_x=None)
    KXm, TAB = 486, 590  # mały kosz stoi na taborecie
    # szpula się odwija i pustoszeje, potem ją zdejmują; na jej miejsce wtacza się pusta
    koniec = sk + 0.12
    peln = max(0.0, 1.0 - A.okno(t, -0.6, koniec))
    RX = 1030
    zdj = A.gladko(A.okno(t, sk + 0.5, sk + 0.95))
    if zdj < 1:
        klad(st, "szpula", _szpula(pelna=round(peln * 8) / 8), RX + 420 * zdj, BLAT - 62, P_BLAT + 0.0006, w=138, anchor=(0.5, 0.5), rot=-900 * min(t, koniec) + 330 * zdj * 3, cien=(6, 8, 8, 0.4))
    if t > sz - 0.1:
        q = A.ruch(A.okno(t, sz - 0.1, sz + 0.62), 0.0, 0.05)
        klad(st, "pusta szpula", _szpula(pelna=0.0, seed=1610), 1450 - 420 * q, BLAT - 62, P_BLAT + 0.0006, w=138, anchor=(0.5, 0.5), rot=-420 * q * 1.2, cien=(6, 8, 8, 0.4))
    # Lucas popycha taśmę do kosza
    pcha = t < sk
    m = math.sin(t * 13)

    def reka(dx, faza):
        def f(s):
            if pcha:
                return 672 + dx + 26 * math.sin(t * 13 + faza), BLAT - 46 + 6 * math.cos(t * 13 + faza)
            a = s["punkt"](236, 330)
            return a[0], min(a[1], BLAT - 8)
        return f
    L = u.lalka("Lucas", "lucas77", 800, 388, y=STOPY - 10, flip=-1.0, lean=(6 + 3 * m) if pcha else 10 * A.okno(t, la - 0.1, la + 0.2), przod=blisko(reka(0, 0.0)), tyl=blisko(reka(46, 1.6), "tyl"), rece=RECE + 0.0002, mina=[(0, "zlosc"), (sk, "zdziwienie"), (la + 0.05, "strach"), (sz + 0.5, "zmeczenie")], wejscie=False, kiwa=4 * m * pcha + 9 * A.okno(t, sk, sk + 0.25))
    kapelusz_na(st, t, L, stempel_=True)
    # taśma: ze szpuli przez ręce Lucasa łukiem do kosza
    hx = 672
    if t < koniec + 0.45:
        og = A.okno(t, koniec, koniec + 0.45)  # ogon taśmy ucieka ze szpuli do kosza
        pts = krzywa((RX - 20, BLAT - 118), (RX - 130, BLAT - 60), (852, BLAT - 34), (hx + 20, BLAT - 44 + 6 * m), (hx - 90, BLAT - 78 + 8 * math.sin(t * 9)), (KXm + 34, BLAT - 74), (KXm, TAB - 120), n=10)
        pts = pts[int(len(pts) * og):]
        if len(pts) > 2:
            wstega(st, t, "taśma", pts, lambda i: ogniwo(i % 3), P_BLAT + 0.0011, 30, przes=(t * 620) % 9000)
    # mały kosz: składa się w harmonijkę, zsuwa z taboretu i wpada w większy
    klad(st, "taboret", _taboret(), KXm, 706, P_LALKI + 0.0016, w=150, rodzaj="mebel", rzad="lalki")
    zl = A.ruch(A.okno(t, sk, sk + 0.16), 0.0, 0.18)
    drg = 0.05 * math.sin(max(0, t - sk) * 30) * math.exp(-6 * max(0, t - sk)) if t > sk else 0
    sciska = A.puls(t, sp - 0.02, 0.24, 0.02, 0.10)  # przed skokiem sprężyna jeszcze się ściska
    sy_ = 1.0 - 0.66 * zl + drg - 0.10 * sciska + 0.26 * A.puls(t, sp + 0.12, 0.10, 0.06, 0.16)
    KY = TAB
    kx, rot = KXm, 1.2 * m * pcha
    BXm, RANT = 322, 556  # większy kosz: środek i brzeg
    if t > sp:  # wyskakuje jak sprężyna i z góry wpada w większy
        q = A.okno(t, sp, la)
        kx, KY, rot = KXm + (BXm - KXm) * q, TAB + 8 * q - 150 * math.sin(math.pi * q), -16 * math.sin(math.pi * q)
        if t >= la:
            od = A.okno(t, la, la + 0.24)
            kx, KY, rot = BXm, TAB + 8 - 12 * math.sin(math.pi * od), -5 * math.sin(2 * math.pi * od)
    p_m = P_LALKI + 0.0022
    ros = 0.45 + 0.55 * A.okno(t, 0, sk)
    klad(st, "kosz (tył)", _kosz_m(), kx, KY, p_m, w=150, sy=sy_, rodzaj="rzecz", rot=rot)
    klad(st, "kłąb taśmy", _klab(), kx, KY - 118 * sy_ + 30, p_m + 0.0001, w=150 * (0.86 + 0.24 * zl), sy=ros + 0.18 * zl, rot=rot, cien=(3, 4, 4, 0.35))
    klad(st, "kosz", _kosz_m(przod=True), kx, KY, p_m + 0.0002, w=150, sy=sy_, rodzaj="rzecz", rot=rot)
    kurz(st, t, sk, KXm, TAB - 8, p_m + 0.0005, sila=1.0, ile=8, seed=3)
    kreski(st, t, sk, KXm, TAB - 60, P_LALKI + 0.006, r=100, ile=10, trwa=0.18)
    if t > sk + 0.25:
        q = A.ruch(A.okno(t, sk + 0.25, sk + 0.85), 0.0, 0.05)
        X = -160 + (BXm + 160) * q
        ug = 0.06 * math.exp(-7 * max(0, t - la)) * math.sin(max(0, t - la) * 26) if t > la else 0
        klad(st, "większy kosz (tył)", _kosz_m(260, 156, seed=1614, kol=(150, 172, 176)), X, 712, P_LALKI + 0.0018, w=262, sy=1 - ug, rodzaj="rzecz")
        klad(st, "większy kosz", _kosz_m(260, 156, seed=1614, przod=True, kol=(150, 172, 176)), X, 712, P_LALKI + 0.0030, w=262, sy=1 - ug, rodzaj="rzecz")
        kurz(st, t, la, BXm, 690, P_LALKI + 0.0034, sila=1.3, ile=9, seed=4)
        kreski(st, t, la, BXm, RANT - 30, P_LALKI + 0.006, r=130, ile=12, trwa=0.2)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 1.0, 0.90), dim=1.12)


MX, CXm, HX = 424, 660, 896  # Marcia Lucas, Richard Chew, Paul Hirsch


def cz_montaz_troje():
    return dict(tna=0.0, marcia=sl("montaz_troje", "Marcia") - 0.05, chew=sl("montaz_troje", "Richard") - 0.05, hirsch=sl("montaz_troje", "Paul") - 0.05, prosto=sl("montaz_troje", "Paul") + 0.35)


def s_montaz_troje(st, w, t, T):
    """Troje montażystów tnie w jednym rytmie, taśma idzie z rąk do rąk; na ostatni klej układa się w jedną prostą linię przez cały kadr."""
    cz = cz_montaz_troje()
    pr = cz["prosto"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 590), (pr, 660)), 404), ruch_="stoi", pf=P_LALKI, seed=32, drift=0.4, mnoznik=1.34 + 0.10 * A.gladko(A.okno(t, 0, pr)), wejscie=(-40, 0, 0.4), wstrzas=[(pr, 3)])
    u = uk(st, t)
    scena(st, t, ekran_x=None)
    TY_ = BLAT - 40
    rytm = 0.56
    f = (t / rytm) % 1.0
    tnie = abs(math.sin(math.pi * f)) * (t < pr - 0.1)
    # taśma: trzy zwisy, które kolejno się prostują
    nap = [A.ruch(A.okno(t, q0, q0 + 0.3), 0.0, 0.1) for q0 in (cz["marcia"] + 0.2, cz["chew"] + 0.2, cz["hirsch"] + 0.1, pr - 0.05)]
    wez = [(-240, 0.0), (MX + 62, nap[0]), (CXm + 62, nap[1]), (HX - 62, nap[2]), (1540, nap[3])]
    pts = []
    for i, ((xa, _), (xb, na)) in enumerate(zip(wez, wez[1:])):
        zw = (1 - na) * (34 + 14 * math.sin(t * 5.2 + i * 1.7) + 12 * tnie)
        for q in np.linspace(0, 1, 22, endpoint=i == 3):
            pts.append((xa + (xb - xa) * q, TY_ + zw * math.sin(math.pi * q) * (1 if i % 2 == 0 else -0.55)))
    wstega(st, t, "taśma", pts, lambda i: ogniwo(i % 3), P_BLAT + 0.0009, 32, przes=(130 * min(t, pr)) % 9000, h=None)
    # montażyści
    for nz, key, x, h_, fl, naz, q0 in (("Marcia Lucas", "marcia", MX, 378, 1.0, "MARCIA LUCAS", cz["marcia"]), ("Richard Chew", "chew", CXm, 384, 1.0, "RICHARD CHEW", cz["chew"]), ("Paul Hirsch", "hirsch", HX, 390, -1.0, "PAUL HIRSCH", cz["hirsch"])):
        duma = A.puls(t, q0, 0.12, 0.4, 0.3)
        s = u.lalka(nz, key, x, h_, y=STOPY - 14, flip=fl, lean=4 * tnie - 3 * duma, przod=blisko((x + 62 * fl, TY_ - 4)), tyl=blisko((x - 14 * fl, TY_ + 2 - 8 * tnie), "tyl"), rece=RECE + 0.0002, mina=[(0, "neutral"), (q0, "radosc"), (q0 + 0.9, "neutral"), (pr, "radosc")], wejscie=False, kiwa=7 * (1 - duma) * (0.6 + 0.4 * tnie) - 5 * duma)
        hx, hy = s["przod"]["dlon"]
        if t < pr:
            nozyczki(st, f"nożyczki: {nz}", hx + 10 * fl, hy - 26, s["p"] + RECE + 0.0006, 24 * fl, 8 + 40 * tnie)
        podpis(st, t, naz, x + (0 if key != "marcia" else -8), 236, t0=q0, trwanie=T - q0 + 0.5)
    for i, x in enumerate((MX + 62, CXm + 62, HX - 62)):  # klej na łączeniu
        q0 = (cz["marcia"], cz["chew"], cz["hirsch"])[i] + 0.2
        kreski(st, t, q0 + 0.1, x, TY_, P_LALKI + 0.006, r=52, ile=8, trwa=0.18)
    if t > pr:  # błysk biegnie po prostej taśmie
        q = A.okno(t, pr, pr + 0.7)
        swieci(st, 60 + 1200 * q, TY_, 300, P_LALKI + 0.004, alpha=0.5 * math.sin(math.pi * q), barwa=(1.0, 0.92, 0.7), sy=0.35)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.06, 1.0, 0.90), dim=1.12)


@KL.klocek
def _okladka_st(cyfra="", w=300, h=120, seed=1631):
    """Czerwona okładka na blacie w skrócie (dalszy brzeg węższy); cyfra — wycięta z papieru, leży na środku."""
    im = KL.sklej(w, h, [(KL.P([(40, 6), (w - 40, 6), (w - 4, h - 10), (4, h - 10)]), CZERWIEN_CIEN, GL2), (KL.P([(42, 2), (w - 42, 2), (w - 6, h - 16), (6, h - 16)]), CZERWIEN, dict(edge=2)), (KL.P([(w * 0.33, 14), (w * 0.67, 14), (w * 0.70, 36), (w * 0.30, 36)]), BIEL, GL)], seed)

    def rys(d):
        pisz(d, (w / 2, 25), "EPISODE", 19, INKAUST)
        d.line([(58, 8), (w - 58, 8), (w - 26, h - 24), (26, h - 24), (58, 8)], fill=ZLOTO + (255,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def cyfra_rz(txt="IV", w=110, h=86, seed=1633, kol=BIEL):
    """Rzymska cyfra na kartoniku wyciętym z papieru."""
    im = KL.sklej(w, h, [(KL.P([(4, 6), (w - 6, 3), (w - 3, h - 6), (6, h - 3)]), kol, GL2)], seed)
    d = ImageDraw.Draw(im)
    KL.napis(d, (w / 2, h / 2), txt, h * 0.66, (150, 34, 40), waga=900)
    return im


@KL.klocek
def _okulary_k(w=70, h=26, oprawki=(70, 50, 36)):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x in (2, 37):
        d.rounded_rectangle([x, 3, x + 28, 23], radius=9, fill=(236, 244, 246, 70), outline=oprawki + (255,), width=4)
    d.line([(29, 11), (38, 11)], fill=oprawki + (255,), width=4)
    return im


@KL.klocek
def _puszka(w=120, h=44, seed=1637):
    m = (176, 180, 182)
    return KL.sklej(w, h, [(KL.R(4, 12, w - 4, h - 3), KL.sh(m, 0.86), GL2), (KL.R(1, 3, w - 1, 18), m, GL2), (KL.R(w * 0.3, 20, w * 0.7, h - 8), (236, 226, 196), GL)], seed)


def cz_kurtz_pomysl():
    k, mi, ti = sl("kurtz_pomysl", "Kurtz"), sl("kurtz_pomysl", "mischievous"), sl("kurtz_pomysl", "title")
    return dict(lokcie=k + 0.02, zerka=mi, odchodzi=mi + 0.75, rozsuwa=ti + 0.02)


def s_kurtz_pomysl(st, w, t, T):
    """Lucas i Kurtz nad okładką; za plecami przechodzi montażystka, więc obaj naraz kładą na okładce łokcie; spod rękawa zostaje pół cyfry."""
    cz = cz_kurtz_pomysl()
    lo, ze, od, ro = cz["lokcie"], cz["zerka"], cz["odchodzi"], cz["rozsuwa"]
    kadr(st, t, T, "PO", na=(640, 412 + 14 * A.gladko(A.okno(t, od, ro))), ruch_="stoi", pf=P_LALKI, seed=33, drift=0.4, mnoznik=1.42 + 0.10 * A.gladko(A.okno(t, 0.1, od)), wejscie=(0, -24, 0.4), wstrzas=[(lo, 4)])
    najazd(st, t, ro - 0.04, (640, 484), P_LALKI, m=1.98, dl=0.32)
    u = uk(st, t)
    scena(st, t, ekran_x=None)
    OX_, OY_ = 640, BLAT + 26
    # sklejona taśma leży jeszcze z boku na szpuli
    klad(st, "pełna szpula", _szpula(pelna=1.0), 1010, BLAT - 50, P_BLAT + 0.0004, w=116, anchor=(0.5, 0.5), rot=14, cien=(6, 8, 8, 0.4))
    klad(st, "okładka na stole", _okladka_st(), OX_, OY_ + 6, P_BLAT + 0.0006, w=330, cien=(5, 7, 7, 0.4))
    klad(st, "wycięta cyfra", cyfra_rz("IV"), OX_ + 2, OY_ - 14, P_BLAT + 0.0008, w=104, sy=0.62, rot=-3, cien=(3, 4, 4, 0.4))
    # montażystka z puszką przechodzi za plecami
    x = A.chod(t, (lo - 0.95, 90), (ze - 0.25, 640), (od, 640), (od + 1.05, 1220))
    if lo - 0.98 < t < od + 1.1:
        M = u.lalka("montażystka", "marcia", x["x"], 384, y=STOPY - 58, flip=1.0 if not (ze - 0.1 < t < od) else 1.0, hop=x["hop"], lean=x["lean"] + 5 * A.puls(t, ze - 0.1, 0.2, 0.55, 0.25), glebia=-0.75, przod=blisko(lambda s: s["punkt"](232, 316)), tyl=blisko(lambda s: s["punkt"](220, 330), "tyl"), mina=[(0, "neutral"), (ze - 0.1, "zdziwienie"), (od + 0.1, "neutral")], wejscie=False, kiwa=14 * A.puls(t, ze - 0.1, 0.2, 0.6, 0.25))
        hx, hy = M["przod"]["dlon"]
        klad(st, "puszka z filmem", _puszka(), hx + 6, hy + 14, M["p"] + 0.002, w=104, z=0.05, cien=(4, 6, 6, 0.4))
    # obaj nad okładką: najpierw dłonie przy cyfrze, na „Kurtz” łokcie na okładkę, na „title” rozsuwają się
    kl = A.ruch(A.okno(t, lo - 0.10, lo + 0.06), 0.05, 0.04)
    rz = A.gladko(A.okno(t, ro, ro + 0.45))
    nies = A.okno(t, lo + 0.1, lo + 0.3) * (1 - A.okno(t, od + 0.2, od + 0.5))  # niewinne miny, patrzą w sufit
    for i, (nz, key, x0, fl) in enumerate((("Lucas", "lucas77", 484, 1.0), ("Gary Kurtz", "kurtz_bez", 768, -1.0))):
        gest = math.sin(t * 6 + i * 2) * (1 - kl)

        def przod(s, fl=fl, i=i):
            a = (OX_ - fl * (34 - 8 * gest), OY_ - 34 - 5 * gest)
            b = (OX_ + fl * (30 - (58 if i == 0 else 40) * rz), OY_ - 26 + 3 * (i == 0))
            return a[0] + (b[0] - a[0]) * kl, a[1] + (b[1] - a[1]) * kl - 40 * math.sin(math.pi * min(1, max(0, kl))) * (kl < 1)

        def tyl(s, fl=fl, i=i):
            if i == 0:  # lewa dłoń Lucasa leży na blacie obok okładki, żeby rękawy się nie krzyżowały (recenzja 25.12.2026)
                return OX_ - 214 - 4 * gest, OY_ - 2
            a = (OX_ - fl * 112, OY_ - 14)
            b = (OX_ - fl * (22 + 30 * rz), OY_ - 6)
            return a[0] + (b[0] - a[0]) * kl, a[1] + (b[1] - a[1]) * kl
        s = u.lalka(nz, key, x0, 396, y=STOPY + 8, flip=fl, lean=15 * (1 - 0.3 * nies) + 2 * gest, przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=RECE + 0.0004, mina=[(0, "radosc"), (lo, "neutral"), (ze + 0.05, "zdziwienie"), (od + 0.35, "radosc")], wejscie=False, kiwa=8 * (1 - nies) - 12 * nies + 2 * gest)
        if i == 0:
            kapelusz_na(st, t, s, stempel_=True)
        else:
            zj = A.gladko(A.okno(t, 0.35, 1.5)) * (1 - A.gladko(A.okno(t, od + 0.4, od + 0.75)))
            gx, gy = s["punkt_g"](166 + 9 * zj, 126 + 15 * zj)
            klad(st, "okulary Kurtza", _okulary_k(), gx, gy, s["p"] + 0.0010, w=33, anchor=(0.5, 0.5), rot=(s.get("rot_g", 0) or 0) - 8 * zj, sx=fl, cien=(1, 2, 2, 0.35), z=0.09)
    kreski(st, t, lo + 0.04, OX_, OY_ - 30, P_LALKI + 0.007, r=110, ile=10, trwa=0.2)
    podpis(st, t, "GARY KURTZ", 950, 262, t0=lo + 0.12, trwanie=od - lo - 0.1)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.06, 1.0, 0.90), dim=1.12)
