"""Hala zdjęciowa pod Londynem (`hala_uk`): ceglana ściana, drabiny, wózek z herbatą, sznur z mokrymi kartkami (`hala_smiech`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

BLEKIT, BETON, HERBATA, ZAROWKA = (79, 107, 130), (154, 160, 163), (176, 106, 53), (244, 223, 168)
WX_, WY_ = 640, 520  # wózek z herbatą: środek i blat


@KL.klocek
def _sciana_h(w=2300, h=1000, seed=1401):
    """Zimnoniebieska cegła, wielkie stalowe wrota, rury; bez okien."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), BLEKIT, TLO)], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for j, y in enumerate(range(0, h, 26)):
            for x in range(-60 + 30 * (j % 2), w, 60):
                if r.random() < 0.5:
                    d.rounded_rectangle([x + 2, y + 2, x + 57, y + 23], radius=3, fill=KL.sh(BLEKIT, r.uniform(0.84, 1.16)) + (150,))
            d.line([(0, y), (w, y)], fill=KL.sh(BLEKIT, 0.78) + (150,), width=2)
    im = KL.warstwa(im, rys)
    k = (112, 122, 126)
    KL._przyklej(im, KL.sklej(w, h, [(KL.R(1290, 300, 1660, h), k, GL2), (KL.R(1300, 312, 1468, h), KL.sh(k, 1.12), GL2), (KL.R(1482, 312, 1650, h), KL.sh(k, 1.12), GL2)] + [(KL.R(x, 330 + 150 * i, x + 140, 344 + 150 * i), KL.sh(k, 0.8), GL) for x in (1314, 1496) for i in range(4)]
                                         + [(KL.L([(0, 372), (1180, 372), (1180, 240), (w, 240)], 20), (164, 116, 74), GL2), (KL.R(560, 356, 584, 390), (120, 84, 56), GL)], seed + 1), 0, 0)
    return im


@KL.klocek
def _drabina_a(h=470, seed=1405):
    """Rozstawna drabina z pędzlem na szczycie."""
    w = int(h * 0.52)
    k = (190, 160, 110)
    par = [(KL.L([(w * 0.5, 14), (w * 0.12, h - 4)], 12), KL.sh(k, 0.75), GL), (KL.L([(w * 0.56, 14), (w * 0.90, h - 4)], 13), k, GL), (KL.L([(w * 0.44, 14), (w * 0.62, h - 4)], 13), k, GL)]
    par += [(KL.L([(w * (0.46 + 0.14 * q), h * (0.1 + 0.86 * q)), (w * (0.58 + 0.30 * q), h * (0.1 + 0.86 * q))], 9), KL.sh(k, 0.9), GL) for q in np.linspace(0.12, 0.92, 7)]
    return KL.sklej(w, h, par + [(KL.R(w * 0.36, 4, w * 0.64, 22), KL.sh(k, 1.1), GL2)], seed)


@KL.klocek
def _wozek(w=380, h=200, seed=1407):
    """Wózek na kółkach: dwa blaty, biały obrus z zacieku herbaty, talerz z herbatnikami na dole."""
    m = (176, 182, 186)
    par = [(KL.R(16, 20, 28, h - 26), m, GL), (KL.R(w - 28, 20, w - 16, h - 26), m, GL), (KL.R(8, h - 66, w - 8, h - 52), KL.sh(m, 0.9), GL2), (KL.E(22, h - 14, 13, 13), (60, 60, 66), GL), (KL.E(w - 22, h - 14, 13, 13), (60, 60, 66), GL),
           (KL.E(w * 0.36, h - 72, 58, 11), (240, 236, 226), GL2)] + [(KL.E(w * 0.24 + i * 20, h - 82 - 7 * (i % 2), 14, 9), (206, 160, 96), GL) for i in range(5)]
    par += [(KL.P([(0, 8), (w, 8), (w - 4, 64), (w * 0.8, 54), (w * 0.62, 70), (w * 0.4, 56), (w * 0.2, 70), (4, 58)]), (240, 238, 230), GL2), (KL.R(0, 0, w, 14), (250, 248, 240), GL)]
    im = KL.sklej(w, h, par, seed)
    return KL.warstwa(im, lambda d: d.ellipse([w * 0.66, 26, w * 0.78, 48], fill=HERBATA + (90,)))


@KL.klocek
def _termos(w=112, h=150, seed=1409):
    """Wielki stalowy warnik do herbaty z kranikiem."""
    m = (198, 204, 208)
    return KL.sklej(w, h, [(KL.R(14, 34, w - 14, h - 8), m, dict(edge=2, shade=0.35)), (KL.P([(14, 36), (30, 14), (w - 30, 14), (w - 14, 36)]), KL.sh(m, 0.85), GL2), (KL.E(w / 2, 10, 10, 8), (60, 56, 60), GL), (KL.R(8, h - 14, w - 8, h - 2), KL.sh(m, 0.7), GL), (KL.R(w * 0.42, h * 0.66, w * 0.58, h * 0.78), (150, 110, 62), GL), (KL.R(4, 60, 16, 92), (60, 56, 60), GL), (KL.R(w - 16, 60, w - 4, 92), (60, 56, 60), GL)], seed)


@KL.klocek
def filizanka(w=54, seed=1411):
    h = int(w * 0.66)
    return KL.sklej(w, h, [(KL.E(w * 0.82, h * 0.42, w * 0.13, h * 0.2), (236, 232, 222), GL), (KL.P([(w * 0.1, 5), (w * 0.78, 5), (w * 0.68, h * 0.8), (w * 0.2, h * 0.8)]), (246, 243, 234), GL2), (KL.R(w * 0.12, 9, w * 0.76, 14), (92, 128, 150), GL), (KL.E(w * 0.44, h * 0.88, w * 0.40, h * 0.1), (232, 228, 216), GL)], seed)


@KL.klocek
def _kartka_h(plamy=0, w=104, h=138, seed=1413):
    """Kartka scenariusza; plamy — ile herbaty na niej wylądowało (0–2)."""
    im = KL.sklej(w, h, [(KL.P([(3, 3), (w - 4, 2), (w - 2, h - 5), (4, h - 2)]), (246, 240, 224), GL2)], seed)

    def rys(d):
        for i in range(9):
            y = 16 + i * 12
            d.line([(14, y), (w - 16 - (i * 23) % 34, y)], fill=(70, 62, 62, 220), width=3)
        r = np.random.default_rng(seed + plamy)
        for _ in range(9 * plamy):
            x, y, s = r.uniform(6, w - 26), r.uniform(6, h - 30), r.uniform(5, 15)
            d.ellipse([x, y, x + s * 1.4, y + s], fill=HERBATA + (190,))
        if plamy > 1:
            d.ellipse([20, 46, 78, 96], outline=HERBATA + (200,), width=6)
    return KL.warstwa(im, rys)


@KL.klocek
def _klamerka(w=12, h=34):
    return KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 2), (212, 172, 112), GL), (KL.R(1, 12, w - 1, 16), (130, 130, 136), GL)], 1415)


@KL.klocek
def _kropelka(w=16, seed=1417):
    im = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([2, 2, w - 3, w - 3], fill=HERBATA + (255,), outline=(120, 70, 34, 255))
    return im


@KL.klocek
def _skrzynka(w=170, h=120, seed=1419, kol=(150, 112, 74)):
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 2), kol, dict(edge=2)), (KL.R(8, 8, w - 8, 24), KL.sh(kol, 1.18), GL), (KL.R(8, h - 26, w - 8, h - 8), KL.sh(kol, 1.18), GL), (KL.R(8, 40, w - 8, 44), KL.sh(kol, 0.7), GL), (KL.R(8, 66, w - 8, 70), KL.sh(kol, 0.7), GL)], seed)


def scena(st, t):
    tlo(st, _sciana_h())
    podloga(st, KL.podloga(2300, 200, "wykladzina", BETON), y=POD_Y)
    lampa(st, t, 420, KL.lampa("klosz", (96, 104, 108)), h=190, seed=3, w_swiatla=520)
    lampa(st, t, 900, KL.lampa("klosz", (96, 104, 108)), h=170, seed=4, w_swiatla=520)
    klad(st, "drabina", _drabina_a(), 236, 652, P_SC + 0.08, h=420, rodzaj="mebel", rzad="przy_scianie", blur=0)
    klad(st, "drabina niższa", _drabina_a(seed=1406), 1096, 650, P_SC + 0.08, h=330, rodzaj="mebel", rzad="przy_scianie", sx=-1, blur=0)


def cz_hala_smiech():
    tr, wh = sl("hala_smiech", "treated"), sl("hala_smiech", "whole")
    return dict(czyta=0.0, pryska=tr + 0.02, wiesza=[wh, wh + 0.34, wh + 0.68], smiech=0.0)


def s_hala_smiech(st, w, t, T):
    """Technik czyta scenariusz na głos, reszta się trzęsie; herbata tryska im nosem na kartki, a mokre kartki wiszą na sznurku jak pranie."""
    cz = cz_hala_smiech()
    pr, wi = cz["pryska"], cz["wiesza"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 590), (pr, 690), (wi[0] + 0.5, 640), (T, 640)), 430 - 34 * A.gladko(A.okno(t, wi[0] - 0.3, wi[0] + 0.3))), ruch_="stoi", pf=P_LALKI, seed=28, drift=0.5, mnoznik=1.44 - 0.16 * A.gladko(A.okno(t, wi[0] - 0.3, wi[0] + 0.4)), wejscie=(-40, 0, 0.4), wstrzas=[(pr, 5)])
    u = uk(st, t)
    scena(st, t)
    smi = lambda q: math.sin(t * 19 + q)
    tryska = A.puls(t, pr, 0.05, 0.22, 0.35)
    # wózek z warnikiem
    klad(st, "wózek z herbatą", _wozek(), WX_, 712, P_LALKI + 0.003, w=300, rodzaj="mebel", rzad="lalki")
    BL = 712 - 200 * 300 / 380 + 2
    klad(st, "warnik", _termos(), WX_ - 78, BL + 4, P_LALKI + 0.0032, h=112, cien=(5, 5, 7, 0.4))
    klad(st, "kubek na wózku", filizanka(), WX_ + 86, BL + 4 - 1.5 * abs(smi(0)), P_LALKI + 0.0034, w=46, cien=(3, 4, 4, 0.4))
    # technik z lewej czyta na głos
    zdejm = [A.gladko(A.okno(t, q - 0.16, q + 0.04)) for q in wi]
    zostalo = 3 - sum(1 for q in wi if t > q - 0.16)
    wiesz = max((A.puls(t, q - 0.16, 0.14, 0.04, 0.16) for q in wi), default=0)
    T1 = u.lalka("technik czyta", "technik1", 428, 372, y=STOPY, flip=1.0, lean=3 + 3 * smi(0) * (t > pr), przod=blisko(lambda s: (s["punkt"](272, 212)[0], s["punkt"](272, 212)[1] - 60 * wiesz + 3 * math.sin(t * 5))), tyl=blisko(lambda s: (s["punkt"](250, 232)[0], s["punkt"](250, 232)[1]), "tyl"),
                 mina=[(0, "radosc"), (pr + 0.02, "zdziwienie"), (pr + 0.55, "radosc")], mowi=[(0.0, pr)], wejscie=False, kiwa=5 * math.sin(t * 5) + 3 * smi(0) * (t > pr + 0.5))
    hx, hy = T1["przod"]["dlon"]
    if zostalo > 0:
        klad(st, "scenariusz", _kartka_h(0 if t < pr + 0.18 else 2 if t > pr + 0.4 else 1), hx + 14, hy + 26, T1["p"] + 0.0022, w=70, rot=8 + 3 * math.sin(t * 5) + 6 * tryska * smi(1), z=0.05, cien=(4, 6, 6, 0.4))
    # technik na skrzynce i technik stojący: trzęsą się nad filiżankami
    klad(st, "skrzynka", _skrzynka(), 818, 704, P_LALKI - 0.004, w=150, rodzaj="mebel", rzad="lalki")
    T2 = u.lalka("technik na skrzynce", "technik2", 820, 372, y=y_siedzi("technik2", 372, 704 - 104), flip=-1.0, siedzi=True, nogi=STOPY - 2, lean=5 + 5 * smi(1.0) - 10 * tryska, przod=blisko(lambda s: (s["punkt"](250, 214)[0], s["punkt"](250, 214)[1] + 3 * smi(1.0))), tyl=blisko(lambda s: (s["punkt"](214, 318)[0], s["punkt"](214, 318)[1]), "tyl"), mina=[(0, "radosc"), (pr - 0.12, "zdziwienie"), (pr + 0.4, "radosc")], wejscie=False, kiwa=8 * smi(1.0) * 0.6 - 14 * tryska)
    T3 = u.lalka("technik z filiżanką", "technik3", 976, 380, y=STOPY - 4, flip=-1.0, lean=4 + 6 * smi(2.2) * 0.7 - 9 * tryska, przod=blisko(lambda s: (s["punkt"](256, 210)[0], s["punkt"](256, 210)[1] + 3 * smi(2.2))), tyl=blisko(lambda s: (s["punkt"](190, 300)[0], s["punkt"](190, 300)[1]), "tyl"), mina=[(0, "radosc"), (pr - 0.04, "zdziwienie"), (pr + 0.5, "radosc")], wejscie=False, kiwa=7 * smi(2.2) * 0.6 - 12 * tryska)
    for i, S in enumerate((T2, T3)):
        gx, gy = S["przod"]["dlon"]
        klad(st, f"filiżanka {i}", filizanka(), gx - 10, gy + 16, S["p"] + 0.0024, w=46, rot=6 * smi(i), z=0.05, cien=(3, 4, 4, 0.4), sx=-1)
        # herbata nosem: łuk kropel do kartek
        nx, ny = S["punkt"](236, 104)
        cx_, cy_ = 540, 470
        for j in range(15):
            q = (t - pr - 0.035 * i - 0.014 * j) / 0.42
            if 0 < q < 1:
                bx, by = cx_ + 34 * math.sin(j * 2.1), cy_ + 40 * math.cos(j * 1.7)
                x, y = nx + (bx - nx) * q, ny + (by - ny) * q - (70 + 22 * math.sin(j * 1.3)) * math.sin(math.pi * q)
                klad(st, f"kropla {i}-{j}", _kropelka(), x, y, P_LALKI - 0.0052, w=8 + 5 * abs(math.sin(j)), anchor=(0.5, 0.5), cien=(2, 3, 3, 0.35))
    # sznur z mokrymi kartkami
    SZ = lambda x: 236 + 30 * (1 - ((x - 640) / 520) ** 2) + 2.5 * math.sin(t * 3 + x * 0.01)
    st.line([(x, SZ(x)) for x in range(120, 1161, 40)], P_LALKI + 0.0052, width=2.6, color=(226, 214, 186), alpha=1.0, z=0.0)
    for i, (q0, x1) in enumerate(zip(wi, (560, 676, 790))):
        q = A.okno(t, q0 - 0.16, q0 + 0.12)
        if q <= 0:
            continue
        e = A.gladko(q)
        x = hx + 10 + (x1 - hx - 10) * e
        y = hy - 20 + (SZ(x1) - 6 - hy + 20) * e - 30 * math.sin(math.pi * q)
        kol = math.exp(-2.2 * max(0, t - q0 - 0.12)) * 15 * math.sin(max(0, t - q0 - 0.12) * 11) if q >= 1 else -20 * (1 - e)
        klad(st, f"mokra kartka {i + 1}", _kartka_h(2, seed=1413 + 7 * i), x, y, P_LALKI + 0.0054 + 0.0001 * i, w=84, anchor=(0.5, 0.02), rot=kol, cien=(5, 8, 8, 0.4), blur=0)
        if q >= 1:
            for dx in (-22, 22):
                klad(st, f"klamerka {i} {dx}", _klamerka(), x + dx, SZ(x1 + dx) + 16, P_LALKI + 0.0062, h=34, anchor=(0.5, 0.6), cien=(2, 2, 3, 0.4), blur=0)
            for j in range(2):  # kapie
                f = ((t - q0) * 1.5 + 0.5 * j + 0.3 * i) % 1.0
                klad(st, f"kapie {i}-{j}", _kropelka(), x + (-20, 24)[j], y + 112 + 330 * f * f, P_LALKI + 0.0053, w=8, anchor=(0.5, 0.5), cien=None)
    rampa(st)
    swiatlo(st, w, t, barwa=(0.96, 1.0, 1.05), dim=1.05)
