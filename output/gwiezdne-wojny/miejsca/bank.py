"""Bank (`bank`): marmurowa lada w poprzek, waga i sejf wielki jak kamienica (`finansuje`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

MARMUR_Z, MOSIADZ_B, STAL, KREM_B = (53, 87, 74), (181, 138, 58), (127, 138, 147), (239, 230, 207)
SEX, SEY, SER = 884, 330, 206  # sejf: środek i promień
LADA = 520  # wysokość blatu lady


@KL.klocek
def _sciana_b(w=2300, h=1000, seed=1801):
    """Kremowa hala z kolumnami z zielonego marmuru i mosiężną kratą."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), KL.sh(KREM_B, 0.9), TLO), (KL.R(0, 350, w, 392), KL.sh(KREM_B, 1.04), GL2), (KL.R(0, 640, w, h), KL.sh(MARMUR_Z, 0.8), dict(TLO, edge=1))]
                  + [(KL.R(x, 640, x + 8, h), KL.sh(MARMUR_Z, 0.95), GL) for x in range(60, w, 150)], seed)
    par = []
    for x in range(560, 1180, 26):
        par.append((KL.R(x, 420, x + 7, 640), MOSIADZ_B, GL))
    par += [(KL.R(548, 410, 1180, 424), MOSIADZ_B, GL2), (KL.R(548, 520, 1180, 530), MOSIADZ_B, GL2)]
    KL._przyklej(im, KL.sklej(w, h, par, seed + 1), 0, 0)
    return im


@KL.klocek
def _kolumna_b(w=130, h=760, seed=1803):
    return KL.sklej(w, h, [(KL.R(18, 0, w - 18, h - 40), MARMUR_Z, dict(edge=2, shade=0.25))] + [(KL.R(x, 0, x + 6, h - 40), KL.sh(MARMUR_Z, 1.2), GL) for x in (36, 60, 84)] + [(KL.R(4, h - 58, w - 4, h - 3), KL.sh(KREM_B, 0.92), GL2), (KL.R(4, 56, w - 4, 92), MOSIADZ_B, GL2)], seed)


@KL.klocek
def _sejf(r=SER, seed=1805):
    """Stalowa rama i okrągły otwór: w środku ciemno, puste półki."""
    s = 2 * r + 60
    c = s / 2
    d_ = (44, 48, 54)
    im = KL.sklej(s, s, [(KL.R(3, 3, s - 3, s - 3), KL.sh(STAL, 0.86), dict(edge=3, shade=0.15)), (KL.E(c, c, r + 12, r + 12), KL.sh(STAL, 1.18), GL2), (KL.E(c, c, r - 4, r - 4), d_, GL2)]
                  + [(KL.R(c - r * 0.8, y, c + r * 0.8, y + 10), KL.sh(STAL, 0.6), GL) for y in (c - 70, c + 20)], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=KL.sh(STAL, 0.55) + (255,)) for x in (26, s - 26) for y in (26, c, s - 26)])


@KL.klocek
def _drzwi_s(r=SER, seed=1807):
    """Drzwi sejfu: wielkie koło z rygielkami i pokrętłem (kręci się osobno)."""
    s = 2 * r + 16
    c = s / 2
    im = KL.sklej(s, s, [(KL.E(c, c, r + 4, r + 4), STAL, dict(edge=3, shade=0.2)), (KL.E(c, c, r * 0.82, r * 0.82), KL.sh(STAL, 1.12), GL2), (KL.E(c, c, r * 0.70, r * 0.70), KL.sh(STAL, 0.92), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([c + r * 0.91 * math.cos(a) - 8, c + r * 0.91 * math.sin(a) - 8, c + r * 0.91 * math.cos(a) + 8, c + r * 0.91 * math.sin(a) + 8], fill=MOSIADZ_B + (255,), outline=(96, 70, 30, 255), width=2) for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)])


@KL.klocek
def _kolo_s(d_=150, seed=1809):
    c = d_ / 2
    return KL.sklej(d_, d_, [(KL.L([(c - c * 0.86 * math.cos(a), c - c * 0.86 * math.sin(a)), (c + c * 0.86 * math.cos(a), c + c * 0.86 * math.sin(a))], 10), MOSIADZ_B, GL) for a in (0.2, 1.25, 2.3)] + [(KL.E(c, c, 18, 18), KL.sh(MOSIADZ_B, 1.2), GL2)], seed)


@KL.klocek
def _lada_b(w=900, h=220, seed=1811):
    """Lada: jasny marmurowy blat, fronty z zielonego marmuru, mosiężna listwa u dołu."""
    return KL.sklej(w, h, [(KL.R(14, 26, w - 14, h - 2), MARMUR_Z, dict(TLO, edge=2))] + [(KL.R(x, 54, x + 178, h - 34), KL.sh(MARMUR_Z, 1.2), GL2) for x in range(38, w - 180, 212)] + [(KL.R(14, h - 26, w - 14, h - 14), MOSIADZ_B, GL), (KL.R(2, 2, w - 2, 32), KREM_B, dict(edge=3))], seed)


@KL.klocek
def _domek(w=150, h=140, seed=1813):
    """Papierowy dom Lucasa: biała elewacja, brązowy dach, światło w oknach."""
    par = [(KL.R(w - 44, 18, w - 28, 60), (150, 92, 70), GL), (KL.R(14, 62, w - 14, h - 3), (246, 238, 220), dict(edge=2)), (KL.P([(4, 66), (w / 2, 10), (w - 4, 66)]), (142, 84, 62), dict(edge=2)), (KL.R(w / 2 - 14, h - 50, w / 2 + 14, h - 3), (120, 76, 50), GL)]
    return KL.sklej(w, h, par + [(KL.R(x, 80, x + 24, 106), (250, 206, 110), GL) for x in (26, w - 50)], seed)


@KL.klocek
def _warsztat(w=170, h=104, seed=1815):
    """Papierowy warsztat: blaszany magazyn z bramą."""
    k = (150, 160, 158)
    im = KL.sklej(w, h, [(KL.R(6, 34, w - 6, h - 3), k, dict(edge=2)), (KL.P([(2, 38), (w / 2, 8), (w - 2, 38)]), KL.sh(k, 0.78), GL2), (KL.R(w / 2 - 34, 50, w / 2 + 34, h - 3), (60, 64, 70), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.line([(x, 42), (x, h - 6)], fill=KL.sh(k, 0.8) + (200,), width=2) for x in list(range(14, int(w / 2 - 38), 9)) + list(range(int(w / 2 + 42), w - 10, 9))])


@KL.klocek
def _waga(w=230, h=110, seed=1817):
    """Waga na ladzie: skrzynka z tarczą; szalka i wskazówka osobno."""
    k = (150, 58, 52)
    im = KL.sklej(w, h, [(KL.P([(40, 18), (w - 40, 18), (w - 14, h - 3), (14, h - 3)]), k, dict(edge=2, shade=0.15)), (KL.E(w / 2, 64, 37, 37), KREM_B, GL2)], seed)
    return KL.warstwa(im, lambda d: [d.line([(w / 2 + 27 * math.cos(a), 64 + 27 * math.sin(a)), (w / 2 + 34 * math.cos(a), 64 + 34 * math.sin(a))], fill=(70, 60, 56, 255), width=3) for a in np.linspace(math.pi * 0.85, math.pi * 2.15, 9)])


@KL.klocek
def _szalka(w=330, h=26, seed=1819):
    return KL.sklej(w, h, [(KL.P([(3, 4), (w - 3, 4), (w - 24, h - 4), (24, h - 4)]), MOSIADZ_B, dict(edge=2, shade=0.15))], seed)


@KL.klocek
def walizka_b(w=128, h=92, seed=1821):
    k = (134, 74, 44)
    im = KL.sklej(w, h, [(KL.L([(w / 2 - 20, 20), (w / 2 - 18, 6), (w / 2 + 18, 6), (w / 2 + 20, 20)], 7), KL.sh(k, 0.66), GL), (KL.R(3, 18, w - 3, h - 3), k, dict(edge=2, shade=0.12)), (KL.R(3, 44, w - 3, 52), KL.sh(k, 0.7), GL)] + [(KL.R(x, 38, x + 14, 58), MOSIADZ_B, GL) for x in (22, w - 36)], seed)
    return im


def lancuch(st, a, b, p, zwis=20.0, kol=(196, 158, 78)):
    """Smycz z łańcuszka między dwoma punktami (zwis w px)."""
    n = 22
    pts = [(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q + zwis * math.sin(math.pi * q)) for q in np.linspace(0, 1, n)]
    st.line(pts, p, width=5.0, color=KL.sh(kol, 0.55), alpha=1.0)
    for i in range(0, n - 1, 2):
        st.line([pts[i], pts[i + 1]], p + 0.0001, width=3.2, color=kol, alpha=1.0)


def cz_finansuje():
    pa, fl, ru = sl("finansuje", "paid"), sl("finansuje", "flop"), sl("finansuje", "ruin")
    return dict(dom=0.42, warsztat=1.42, kapelusz=pa + 0.30, sejf=fl - 0.35, walizka=ru + 0.02)


def s_finansuje(st, w, t, T):
    """Lucas stawia na wadze dom, warsztat i kapelusz, a wskazówka ledwo drga; bankier wypuszcza z sejfu jedną walizkę na smyczy."""
    cz = cz_finansuje()
    do, wa, ka, se, wz = cz["dom"], cz["warsztat"], cz["kapelusz"], cz["sejf"], cz["walizka"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 600), (ka, 570), (se - 0.1, 570), (se + 0.32, 672)), 418), ruch_="stoi", pf=P_LALKI, seed=40, drift=0.4, mnoznik=1.24 + 0.24 * A.gladko(A.okno(t, 0.4, ka)) - 0.30 * A.gladko(A.okno(t, se - 0.1, se + 0.32)), wejscie=(-40, 0, 0.4))
    u = uk(st, t)
    tlo(st, _sciana_b())
    podloga(st, KL.podloga(2300, 200, "kafle", (170, 172, 156)), y=POD_Y)
    for i, x in enumerate((60, 330, 1240)):
        klad(st, f"kolumna {i}", _kolumna_b(), x, 612, P_SC + 0.03, h=640, rodzaj="dekoracja", blur=0, cien=(10, 8, 14, 0.35))
    swieci(st, 520, 120, 900, P_SC + 0.04, alpha=0.22, barwa=(1.0, 0.96, 0.8), sy=0.8)
    P_SEJ = P_LALKI - 0.030
    klad(st, "sejf", _sejf(), SEX, SEY, P_SEJ, w=2 * SER + 60, anchor=(0.5, 0.5), rodzaj="dekoracja", blur=0, cien=(12, 14, 18, 0.4))
    # bankier stoi w sejfie za drzwiami, potem wychodzi do lady i pcha walizkę na smyczy
    ot = A.gladko(A.okno(t, se + 0.12, se + 0.62))
    bx = A.tor(t, (0, 900), (se + 0.35, 900), (wz - 0.1, 842), (T, 836))
    puszcza = A.okno(t, wz, wz + 0.52)
    ciagnie = A.puls(t, wz + 0.68, 0.14, 0.05, 0.25)
    WX0, WX1 = bx - 74, 500
    q_ = A.ruch(puszcza, 0.0, 0.03)
    wx = WX0 + (WX1 - WX0) * q_ + 20 * ciagnie
    wy = LADA - 58 + 62 * min(1.0, puszcza * 3.2)

    def b_przod(s):
        a = (wx + 4, wy - 74) if puszcza <= 0 else None
        g = s["punkt"](238, 300)
        if a:
            return a
        k = A.gladko(A.okno(t, wz + 0.05, wz + 0.3))
        return (WX0 + 4) + (g[0] + 14 * ciagnie - WX0 - 4) * k, (LADA - 132) + (g[1] - LADA + 132) * k
    B = u.lalka("bankier", "bankier", bx, 392, y=STOPY - 34, flip=-1.0, rzad="za_meblem", hop=3 * abs(math.sin(t * 9)) * (se + 0.35 < t < wz - 0.1), lean=3 + 6 * A.puls(t, wz, 0.12, 0.2, 0.3) - 5 * ciagnie, przod=blisko(b_przod), tyl=12, mina=[(0, "neutral"), (wz, "radosc")], wejscie=False, kiwa=3 * math.sin(t * 3), twarz_zakryta=t < se + 0.6)
    # drzwi sejfu: koło się kręci, skrzydło odchodzi na zawiasie w prawo
    kr = 500 * A.gladko(A.okno(t, se - 0.28, se + 0.16))
    sx_ = 1.0 - 0.86 * ot
    klad(st, "drzwi sejfu", _drzwi_s(), SEX + SER + 4, SEY, P_LALKI - 0.0125, w=2 * SER + 16, anchor=(1.0, 0.5), sx=sx_, rodzaj="dekoracja", blur=0, cien=(12, 14, 16, 0.45))
    if ot < 0.6:
        klad(st, "koło sejfu", _kolo_s(), SEX + SER + 4 - (SER + 8) * sx_, SEY, P_LALKI - 0.0124, w=150, anchor=(0.5, 0.5), sx=sx_, rot=kr, rodzaj="dekoracja", blur=0)
    klad(st, "lada", _lada_b(), 700, 712, P_LALKI - 0.0040, w=860, rodzaj="mebel", rzad="lalki", cien=(10, 12, 16, 0.4))
    # waga, a na szalce dom, warsztat i kapelusz
    WG = 610
    ug = 3 * A.okno(t, do, do + 0.1) + 3 * A.okno(t, wa, wa + 0.1) + 2 * A.okno(t, ka, ka + 0.1)
    drg = sum(math.exp(-7 * (t - q)) * math.sin((t - q) * 30) for q in (do, wa, ka) if t > q)
    klad(st, "waga", _waga(), WG, LADA + 4, P_BLAT, w=190, rodzaj="rzecz")
    kat = math.radians(-142 + 3.0 * ug + 7 * drg)
    cy = LADA + 4 - 190 * 110 / 230 + 64 * 190 / 230
    st.line([(WG, cy), (WG + 25 * math.cos(kat), cy + 25 * math.sin(kat))], P_BLAT + 0.0003, width=4.0, color=(196, 40, 40), alpha=1.0)
    SY_ = LADA - 76 + ug + 2.0 * drg
    klad(st, "szalka", _szalka(), WG, SY_ + 20, P_BLAT + 0.0002, w=290)
    H_ = 392
    LX = 420

    def na_wage(t0, x1, y1, dl=0.42):
        """Droga rzeczy z rąk Lucasa na szalkę; None, zanim ją weźmie."""
        if t < t0 - dl:
            return None
        q = A.gladko(A.okno(t, t0 - dl, t0))
        x0, y0 = LX + 60, 560
        return x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 60 * math.sin(math.pi * q)
    poz_d = na_wage(do, WG - 66, SY_ + 4, 0.52) or (LX + 60, 560)
    poz_w = na_wage(wa, WG + 66, SY_ + 4)
    klad(st, "dom", _domek(), poz_d[0], poz_d[1] if t < do else SY_ + 4, P_BLAT + 0.0010, w=134, rot=-7 * (1 - A.okno(t, do - 0.3, do)))
    if poz_w:
        klad(st, "warsztat", _warsztat(), poz_w[0], poz_w[1] if t < wa else SY_ + 4, P_BLAT + 0.0012, w=140, rot=-6 * (1 - A.okno(t, wa - 0.3, wa)))
    zd = A.gladko(A.okno(t, ka - 0.62, ka - 0.36))  # sięga po kapelusz
    nies = A.okno(t, ka - 0.36, ka)
    KAX, KAY = WG - 62, SY_ - 112

    def przod(s):
        g = s["punkt"](236, 330)
        x, y = g
        for t0, poz in ((do, poz_d), (wa, poz_w)):
            if poz and t0 - 0.5 < t < t0 + 0.3:
                k = A.gladko(A.okno(t, t0 - 0.5, t0 - 0.36)) * (1 - A.gladko(A.okno(t, t0 + 0.03, t0 + 0.3))) if t0 != do else 1 - A.gladko(A.okno(t, t0 + 0.03, t0 + 0.3))
                x, y = g[0] + (poz[0] - 48 - g[0]) * k, g[1] + (poz[1] - 60 - g[1]) * k
        if t > ka - 0.62:
            h = s["punkt"](190, 62)
            c = (h[0] + (KAX - 20 - h[0]) * A.gladko(nies), h[1] + (KAY - 14 - h[1]) * A.gladko(nies) - 40 * math.sin(math.pi * nies))
            k = 1 - A.gladko(A.okno(t, ka + 0.06, ka + 0.4))
            x, y = g[0] + (c[0] - g[0]) * zd * k, g[1] + (c[1] - g[1]) * zd * k
        if t > wz + 0.2:  # bierze walizkę
            k = A.gladko(A.okno(t, wz + 0.3, wz + 0.6))
            x, y = x + (wx - 4 - x) * k, y + (wy - 78 - y) * k
        return x, y
    L = u.lalka("Lucas", "lucas77", LX, H_, y=STOPY + 4, flip=1.0, lean=3 + 6 * A.puls(t, do - 0.3, 0.2, 0.2, 0.2) + 6 * A.puls(t, wa - 0.3, 0.2, 0.2, 0.2) + 7 * math.sin(math.pi * nies) + 5 * ciagnie, przod=blisko(przod), tyl=blisko((LX + 62, LADA + 12), "tyl"), rece=RECE + 0.0030, mina=[(0, "radosc"), (ka + 0.12, "zmeczenie"), (se, "zdziwienie"), (wz + 0.7, "strach")], wejscie=False, kiwa=6 * A.okno(t, ka + 0.1, ka + 0.4) * (1 - A.okno(t, se, se + 0.3)) + 3 * math.sin(t * 2.6))
    if nies <= 0:
        kapelusz_na(st, t, L, stempel_=True)
    else:
        hx, hy = L["przod"]["dlon"]
        k = nies < 1
        hb, g = L["punkt_g"](152, 92), A.gladko(A.okno(nies, 0.25, 0.85))  # z głowy w dłoni: najpierw tam, gdzie siedział, potem opada na dach
        ox, oy = (hb[0] - hx) * (1 - g) + 18 * g, (hb[1] - hy) * (1 - g) + 34 * g
        klad(st, "kapelusz", kapelusz(True), hx + ox if k else KAX, hy + oy if k else KAY + 4, L["p"] + 0.0035, w=112, rot=-8 * (1 - nies), cien=(3, 5, 5, 0.4))
    if t > se + 0.3:
        klad(st, "walizka", walizka_b(), wx, wy, P_BLAT + 0.0030 if puszcza > 0 else B["p"] + 0.0030, w=112, rot=5 * math.sin(math.pi * puszcza) - 4 * ciagnie, cien=(5, 6, 7, 0.42))
        bhx, bhy = B["przod"]["dlon"]
        if puszcza > 0:
            lancuch(st, (wx + 2, wy - 76), (bhx - 4, bhy + 2), P_BLAT + 0.0032, zwis=34 * (1 - A.okno(t, wz + 0.4, wz + 0.68)) + 5)
    kreski(st, t, ka + 0.02, WG, SY_ - 60, P_LALKI + 0.007, r=110, ile=9, trwa=0.18)
    kurz(st, t, se + 0.14, SEX - SER + 20, SEY + 120, P_LALKI - 0.012, sila=1.2, ile=8, seed=9)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.95), dim=1.06)
