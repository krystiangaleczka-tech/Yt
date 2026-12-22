"""Kabina projekcyjna (`kabina`): detal sklejarki z twarzą operatora, kwiecień 1981 (`dopis`)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

CZERN, STAL_K, LAKIER, ZAROWKA = (44, 40, 52), (111, 118, 128), (168, 50, 50), (241, 183, 59)
TY = 548  # wysokość taśmy na sklejarce


@KL.klocek
def _sciana_kab(w=2300, h=1000, seed=2101):
    """Ciemna blacha kabiny, metalowe drzwiczki i półka ze szpulami."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), CZERN, TLO)] + [(KL.R(x, 0, x + 4, h), KL.sh(CZERN, 1.35), GL) for x in range(70, w, 210)], seed)
    par = [(KL.R(1360, 330, 1560, 640), KL.sh(STAL_K, 0.62), dict(edge=2)), (KL.R(1378, 350, 1542, 620), KL.sh(STAL_K, 0.72), GL2), (KL.E(1524, 490, 9, 9), ZAROWKA, GL), (KL.R(960, 592, 1330, 606), KL.sh(STAL_K, 0.9), GL2)]
    for i, x in enumerate((1016, 1118, 1220)):
        par += [(KL.E(x, 540, 48, 48), KL.sh(STAL_K, 0.8 + 0.1 * i), GL2), (KL.E(x, 540, 13, 13), CZERN, GL)] + [(KL.E(x + 28 * math.cos(a), 540 + 28 * math.sin(a), 9, 9), CZERN, GL) for a in (0.3 + i, 2.4 + i, 4.5 + i)]
    KL._przyklej(im, KL.sklej(w, h, par, seed + 1), 0, 0)
    return im


@KL.klocek
def _szpula_k(d_=210, seed=2103):
    """Szpula projektora: stal, trzy otwory, bursztynowa taśma w środku."""
    c = d_ / 2
    im = KL.sklej(d_, d_, [(KL.E(c, c, c - 3, c - 3), KL.sh(STAL_K, 1.12), dict(edge=2)), (KL.E(c, c, c * 0.62, c * 0.62), (150, 92, 40), GL2), (KL.E(c, c, c * 0.24, c * 0.24), KL.sh(STAL_K, 1.3), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([c + c * 0.80 * math.cos(a) - 12, c + c * 0.80 * math.sin(a) - 12, c + c * 0.80 * math.cos(a) + 12, c + c * 0.80 * math.sin(a) + 12], fill=CZERN + (255,)) for a in (0.2, 1.25, 2.3, 3.34, 4.4, 5.43)])


@KL.klocek
def _projektor(w=330, h=330, seed=2105):
    """Projektor: czerwony korpus, obiektyw w lewo, stalowa noga."""
    im = KL.sklej(w, h, [(KL.R(120, 230, 210, h - 3), KL.sh(STAL_K, 0.8), GL2), (KL.P([(14, 116), (76, 98), (76, 164), (14, 146)]), KL.sh(STAL_K, 1.1), GL2), (KL.R(70, 60, 290, 240), LAKIER, dict(edge=3, shade=0.15)), (KL.R(96, 86, 176, 176), KL.sh(LAKIER, 0.6), GL2)] + [(KL.R(200, y, 268, y + 8), KL.sh(LAKIER, 0.66), GL) for y in (92, 110, 128, 146)], seed)
    return KL.warstwa(im, lambda d: d.ellipse([112, 104, 160, 152], fill=(255, 226, 140, 255), outline=(90, 60, 40, 255), width=4))


@KL.klocek
def _stol_kab(w=1500, h=240, seed=2107):
    return KL.sklej(w, h, [(KL.R(0, 24, w, h), KL.sh(STAL_K, 0.52), dict(TLO, edge=2)), (KL.R(0, 2, w, 44), KL.sh(STAL_K, 0.95), dict(edge=2))], seed)


@KL.klocek
def _sklejarka(w=430, h=120, seed=2109):
    """Sklejarka: stalowy blok z rowkiem na taśmę i kołkami."""
    k = (152, 160, 168)
    im = KL.sklej(w, h, [(KL.P([(16, 20), (w - 16, 20), (w - 3, h - 4), (3, h - 4)]), k, dict(edge=3, shade=0.18)), (KL.R(8, 84, w - 8, 92), KL.sh(k, 0.7), GL), (KL.R(24, 14, w - 24, 26), KL.sh(k, 1.18), GL2)], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 7, 99 - 7, x + 7, 99 + 7], fill=KL.sh(LAKIER, 1.1) + (255,)) for x in (40, w - 40)])


@KL.klocek
def _noz(w=60, h=170, seed=2111):
    """Ramię gilotynki: czerwona rączka i ostrze."""
    return KL.sklej(w, h, [(KL.R(20, 4, 40, 66), LAKIER, dict(edge=2)), (KL.R(24, 60, 36, 96), KL.sh(STAL_K, 0.9), GL), (KL.P([(6, 92), (54, 92), (54, h - 22), (6, h - 3)]), (214, 220, 224), dict(edge=2))], seed)


@KL.klocek
def _pasek_iv(w=300, h=72, seed=2113):
    """Świeży pasek taśmy z napisem EPISODE IV, perforacja u góry i u dołu."""
    im = KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 2), (250, 222, 140), dict(kind="gladki", edge=1, contrast=0.4))], seed)

    def rys(d):
        for x in range(12, w - 10, 22):
            for y in (6, h - 15):
                d.rounded_rectangle([x, y, x + 11, y + 8], 2, fill=(70, 50, 34, 255))
    im = KL.warstwa(im, rys)
    KL.napis(ImageDraw.Draw(im), (w / 2, h / 2), "EPISODE IV", 38, (120, 24, 30), waga=900)
    return im


@KL.klocek
def _zawieszka(w=190, h=104, seed=2115):
    """Kartonowa zawieszka na sznurku: APRIL 1981."""
    im = KL.sklej(w, h, [(KL.P([(w / 2 - 34, 3), (w / 2 + 34, 3), (w - 4, 30), (w - 4, h - 4), (4, h - 4), (4, 30)]), (244, 232, 200), dict(edge=2))], seed)
    d = ImageDraw.Draw(im)
    d.ellipse([w / 2 - 7, 9, w / 2 + 7, 23], fill=(60, 48, 44, 255))
    KL.napis(d, (w / 2, 44), "APRIL", 30, (170, 40, 44), waga=900)
    KL.napis(d, (w / 2, 78), "1981", 34, (48, 40, 44), waga=900)
    return im


def cz_dopis():
    ro, fo, pa = sl("dopis", "1981"), sl("dopis", "four"), sl("dopis", "pasted")
    return dict(stop=ro, tnie=ro + 0.78, bierze=fo - 1.25, wkleja=fo + 0.02, kciuk=pa + 0.06, rusza=pa + 0.92)


def s_dopis(st, w, t, T):
    """Operator zatrzymuje starą taśmę, przecina ją gilotynką, wkleja świeży pasek EPISODE IV i dociska kciukiem; projektor rusza."""
    cz = cz_dopis()
    sp, tn, bi, wk, kc, ru = (cz[k] for k in ("stop", "tnie", "bierze", "wkleja", "kciuk", "rusza"))
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 700), (sp, 676), (wk, 664)), 436 + 10 * A.gladko(A.okno(t, sp, wk))), ruch_="stoi", pf=P_LALKI, seed=50, drift=0.5, mnoznik=1.30 + 0.26 * A.gladko(A.okno(t, 0.2, kc)), wejscie=(50, 0, 0.35), wstrzas=[(sp, 4), (tn, 5), (kc, 4)])
    u = uk(st, t)
    tlo(st, _sciana_kab())
    # droga taśmy: ile px przejechała (jedzie, staje na „1981”, rusza po sklejeniu)
    V1, V2 = 300.0, 74.0
    ph = V1 * min(t, sp) + 18 * A.gladko(A.okno(t, sp, sp + 0.15)) + V2 * max(0.0, t - ru)
    kreci = -(V1 * min(t, sp) + V2 * max(0.0, t - ru)) * 0.55
    wib = 1.6 * math.sin(t * 70) * (t < sp or t > ru)
    PX = 1010
    klad(st, "projektor", _projektor(), PX, 560 + wib, P_LALKI - 0.030, w=330, rodzaj="mebel", rzad="przy_scianie", blur=0)
    for i, (x, y, d_) in enumerate(((PX - 54, 212, 190), (PX + 116, 240, 170))):
        klad(st, f"szpula {i + 1}", _szpula_k(), x, y + wib, P_LALKI - 0.0296, w=d_, anchor=(0.5, 0.5), rot=kreci * (1 if i == 0 else 1.1), rodzaj="mebel", rzad="przy_scianie", blur=0)
    miga = 0.8 + 0.2 * math.sin(t * 60)
    if t < sp + 0.1 or t > ru:
        klad(st, "światło projektora", KL.snop(300, 620), PX - 150, 372, P_LALKI - 0.029, w=440, h=None, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=90, cien=None, mode="add", alpha=(0.42 if t < ru else 0.55) * miga)
    klad(st, "stół", _stol_kab(), 640, 742, P_LALKI - 0.0010, w=1500, rodzaj="mebel", rzad="lalki", cien=(6, -4, 12, 0.4))
    SX = 640
    klad(st, "sklejarka", _sklejarka(), SX, 640, P_BLAT + 0.0008, w=400, rodzaj="rzecz")
    # taśma: lewa i prawa część; po cięciu prawa odsuwa się i robi miejsce
    odj = A.ruch(A.okno(t, tn + 0.14, tn + 0.55), 0.0, 0.04)
    G0, G1 = SX - 122, SX + 122
    kon = 122 * odj
    lew = krzywa((250, 742), (300, 640), (380, TY + 4), (SX - kon, TY), n=10)[::-1]
    pra = krzywa((SX + kon, TY), (SX + 190 + 20 * odj, TY + 2), (900, TY - 50), (930, 430), n=10)
    im = lambda i: ogniwo(i % 2)  # noqa: E731
    # po ruszeniu wklejony pasek jedzie razem z taśmą w lewo
    dx = -V2 * max(0.0, t - ru)
    if t < tn:
        cala = krzywa((250, 742), (300, 640), (380, TY + 4), (SX, TY), (SX + 190, TY + 2), (900, TY - 50), (930, 430), n=12)[::-1]
        wstega(st, t, "taśma", cala, im, P_BLAT + 0.0014, 50, przes=ph)
    else:
        if dx:
            lew = krzywa((250, 742), (300, 640), (380, TY + 4), (SX - kon + dx, TY), n=10)[::-1]
            pra = krzywa((SX + kon + dx, TY), (SX + 210, TY + 2), (900, TY - 50), (930, 430), n=10)
        wstega(st, t, "taśma lewa", lew, im, P_BLAT + 0.0014, 50, przes=0)
        wstega(st, t, "taśma prawa", pra, im, P_BLAT + 0.0014, 50, przes=0)
    # gilotynka
    no = A.puls(t, tn, 0.12, 0.10, 0.4)
    klad(st, "gilotynka", _noz(), SX + 212 - 212 * A.gladko(A.okno(t, sp + 0.2, tn - 0.14)) * (1 - A.gladko(A.okno(t, tn + 0.3, tn + 0.8))), TY + 26 - 34 * (1 - no), P_BLAT + 0.0030, w=42, rot=6 * (1 - no), cien=(5, 7, 7, 0.4))
    kreski(st, t, tn, SX, TY, P_LALKI + 0.007, r=90, ile=10, trwa=0.18)
    # pasek EPISODE IV: od prawej krawędzi stołu w szczelinę
    ns = A.gladko(A.okno(t, bi, wk))
    lezy = t >= wk
    PXX, PYY = SX + dx, TY
    if t > bi - 0.3:
        px, py = 868 + (PXX - 868) * ns, 640 + (PYY - 640) * ns - 70 * math.sin(math.pi * ns)
        klad(st, "pasek EPISODE IV", _pasek_iv(), px, py, P_BLAT + (0.0022 if lezy else 0.0034), w=258, anchor=(0.5, 0.5), rot=9 * (1 - ns) - 6 * math.sin(math.pi * ns) + 0.8 * A.puls(t, kc, 0.05, 0.05, 0.2), cien=(3, 5, 5, 0.35) if lezy else (8, 14, 10, 0.4))
        if lezy:
            u.napis("pasek EPISODE IV", (0.1, 0.24, 0.9, 0.76), "EPISODE IV", oprocz=())
            swieci(st, PXX, PYY, 420, P_BLAT + 0.0040, alpha=0.16 + 0.20 * A.puls(t, kc, 0.05, 0.1, 0.5), barwa=(1.0, 0.86, 0.5), sy=0.5)
        kreski(st, t, kc, SX + 100, TY, P_LALKI + 0.007, r=80, ile=9, trwa=0.18)
    # zawieszka z datą spada na sznurku z góry
    if t > sp - 0.12:
        q = A.ruch(A.okno(t, sp - 0.12, sp + 0.2), 0.0, 0.06)
        zx, zy = 424, 132 + 118 * q
        wis = 12 * math.exp(-1.5 * max(0, t - sp - 0.2)) * math.sin((t - sp) * 6.5)
        r_ = math.radians(wis)
        st.line([(zx, -60), (zx - 2 * wis, zy - 1)], P_LALKI + 0.0030, width=2.4, color=(230, 214, 180), alpha=0.95)
        klad(st, "zawieszka", _zawieszka(), zx - 2 * wis, zy - 8, P_LALKI + 0.0034, w=168, anchor=(0.5, 0.12), rot=wis, cien=(7, 10, 10, 0.4))
        if t > sp + 0.3:
            u.napis("zawieszka", (0.1, 0.28, 0.9, 0.95), "APRIL 1981")
    # operator nad sklejarką
    OX = 614

    def przod(s):
        a = (SX + 96 + 4 * math.sin(t * 40) * (t < sp), TY - 16)
        nx, ny = SX + 212 - 212 * A.gladko(A.okno(t, sp + 0.2, tn - 0.14)), TY + 26 - 34 * (1 - no) - 100
        k1 = A.gladko(A.okno(t, sp + 0.02, sp + 0.24)) * (1 - A.gladko(A.okno(t, tn + 0.2, tn + 0.5)))
        x, y = a[0] + (nx - a[0]) * k1, a[1] + (ny - a[1]) * k1
        if t > bi - 0.45:  # bierze pasek za prawy brzeg, potem kciuk
            k2 = A.gladko(A.okno(t, bi - 0.45, bi - 0.05))
            px, py = 868 + (PXX - 868) * ns + 112, 640 + (PYY - 640) * ns - 70 * math.sin(math.pi * ns) - 12
            gora = 26 * A.puls(t, kc - 0.16, 0.12, 0.02, 0.05)
            od = A.gladko(A.okno(t, kc + 0.55, ru))
            x, y = x + (px - x) * k2 + 26 * od, y + (py - gora - 34 * od - y) * k2
        return x, y
    ps = A.puls(t, kc, 0.06, 0.12, 0.3)
    u.lalka("operator", "operator", OX, 430, y=STOPY + 26 + 7 * ps, flip=1.0, rzad="lalki", lean=9 + 3 * ps + 3 * A.gladko(A.okno(t, bi, wk)), przod=blisko(przod), tyl=blisko((SX - 116, TY - 14), "tyl"), rece=0.0062, mina=[(0, "neutral"), (tn, "zdziwienie"), (tn + 0.6, "neutral"), (kc, "zlosc"), (kc + 0.5, "radosc")], wejscie=False, kiwa=9 + 3 * ps + 2 * math.sin(t * 4) * (t < sp))
    for k in range(3):
        kurz(st, t, 0.02 + 0.26 * k, 360 + 220 * k, TY - 10, P_BLAT + 0.0050, sila=0.6, ile=6, seed=50 + k)
    swieci(st, 640, 470, 800, P_LALKI + 0.008, alpha=0.20, barwa=(1.0, 0.82, 0.45), sy=0.8)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 0.98, 0.88), dim=1.0)
