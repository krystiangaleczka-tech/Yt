"""Magazyn scenariuszy (`polka`): A — korytarz między regałami (`kurtz_nieprawda` → `d_szostka` → `uczciwie`, jeden regał, trzy wysokości);
B — czoło regału z segregatorami (`d_akapity`, akt 7)."""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

SLIWKA, KARTON_P, ZOLTY, SMUGA = (75, 59, 71), (176, 138, 92), (237, 212, 94), (243, 231, 197)
P_REG = 0.70  # regał za lalką


@KL.klocek
def _glab_p(w=2300, h=1400, seed=2201):
    """Tło magazynu: śliwkowy mrok, dalsze regały jako ciemne pasy."""
    r = np.random.default_rng(seed)
    par = [(KL.R(0, 0, w, h), KL.sh(SLIWKA, 0.62), TLO)]
    for y in range(60, h, 150):
        par.append((KL.R(0, y + 118, w, y + 130), KL.sh(SLIWKA, 0.95), GL))
        x = 0
        while x < w:
            b = int(r.uniform(50, 120))
            par.append((KL.R(x, y + 118 - r.uniform(46, 100), x + b, y + 118), KL.sh(SLIWKA, r.uniform(0.68, 0.9)), GL))
            x += b + 6
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _regal_p(w=1500, h=1300, seed=2203):
    """Regał po sam sufit: pudła na maszynopisy, segregatory, sterty; półki co 160 px."""
    r = np.random.default_rng(seed)
    dr = (96, 72, 70)
    par = [(KL.R(0, 0, w, h), KL.sh(SLIWKA, 0.74), TLO)]
    for y in range(150, h, 160):
        x = 34
        while x < w - 60:
            b = int(r.uniform(66, 132))
            if x + b > w - 34:
                break
            los = r.random()
            if los < 0.62:
                hh = r.uniform(74, 122)
                k = KL.sh(KARTON_P, r.uniform(0.74, 1.0))
                par += [(KL.R(x, y - hh, x + b, y), k, GL2), (KL.R(x, y - hh, x + b, y - hh + 20), KL.sh(k, 0.84), GL), (KL.R(x + b * 0.26, y - hh * 0.62, x + b * 0.74, y - hh * 0.34), (232, 222, 196), GL)]
            elif los < 0.84:
                n = int(r.uniform(4, 8))
                for j in range(n):
                    par.append((KL.R(x + r.uniform(0, 6), y - 11 * (j + 1), x + b - r.uniform(0, 6), y - 11 * j), KL.sh((238, 228, 202), r.uniform(0.72, 0.95)), GL))
            else:
                xx = x
                while xx < x + b - 18:
                    par.append((KL.R(xx, y - r.uniform(96, 120), xx + 22, y), KL.sh([(150, 92, 84), (96, 112, 118), (168, 140, 92)][int(r.integers(0, 3))], 0.85), GL))
                    xx += 25
            x += b + int(r.uniform(6, 18))
        par.append((KL.R(0, y, w, y + 16), dr, GL2))
    for x in (0, w / 2 - 13, w - 26):
        par.append((KL.R(x, 0, x + 26, h), KL.sh(dr, 1.12), GL2))
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _drabina_p(h=1180, w=150, seed=2205):
    k = (172, 126, 78)
    return KL.sklej(w, h, [(KL.R(12, 3, 28, h - 3), k, GL2), (KL.R(w - 28, 3, w - 12, h - 3), k, GL2)] + [(KL.R(20, y, w - 20, y + 12), KL.sh(k, 0.88), GL2) for y in range(40, h - 20, 74)], seed)


@KL.klocek
def _pudlo_p(czesc="przod", w=300, h=176, seed=2207):
    """Wielkie pudło po maszynopisie: tył z ciemnym wnętrzem, przód z pustą etykietą, pokrywa."""
    k = KARTON_P
    if czesc == "tyl":
        return KL.sklej(w, 60, [(KL.P([(4, 58), (26, 4), (w - 26, 4), (w - 4, 58)]), (58, 42, 38), dict(edge=2)), (KL.P([(4, 58), (26, 4), (34, 4), (16, 58)]), KL.sh(k, 0.7), GL), (KL.P([(w - 4, 58), (w - 26, 4), (w - 34, 4), (w - 16, 58)]), KL.sh(k, 0.7), GL)], seed)
    if czesc == "pokrywa":
        return KL.sklej(w + 16, 52, [(KL.R(3, 3, w + 13, 49), KL.sh(k, 1.06), dict(edge=3, shade=0.12))], seed + 1)
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), k, dict(edge=3, shade=0.12)), (KL.R(w * 0.28, 48, w * 0.72, 118), (238, 228, 202), GL2), (KL.R(w * 0.43, 132, w * 0.57, 148), KL.sh(k, 0.5), GL)] + [(KL.R(w * 0.33, y, w * 0.67, y + 5), (170, 154, 130), GL) for y in (68, 84, 100)], seed)


@KL.klocek
def _wozek_p(w=360, h=112, seed=2209):
    k = (112, 116, 124)
    return KL.sklej(w, h, [(KL.R(24, 14, 36, 84), k, GL), (KL.R(w - 36, 14, w - 24, 84), k, GL), (KL.R(14, 70, w - 14, 82), KL.sh(k, 0.8), GL2), (KL.R(3, 3, w - 3, 20), KL.sh(k, 1.15), dict(edge=2))] + [(KL.E(x, 95, 14, 14), (54, 50, 56), GL2) for x in (34, w - 34)], seed)


@KL.klocek
def _mala_kartka(w=66, h=84, seed=2211):
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (252, 247, 230), dict(kind="gladki", edge=1))], seed)
    return KL.warstwa(im, lambda d: [d.line([(12, y), (w - 12 - (y % 3) * 8, y)], fill=(110, 104, 110, 190), width=3) for y in (20, 34, 48)])


def scena_a(st, t, dy=0.0):
    """Regał od posadzki po sufit; kamera przejeżdża go w pionie."""
    tlo(st, _glab_p(), x0=-510, y0=-560)
    klad(st, "regał", _regal_p(), 640, 652, P_REG, w=1500, rodzaj="mebel", rzad="podloga", blur=0, cien=(10, 8, 16, 0.4))
    podloga(st, KL.podloga(2300, 200, "beton", (122, 108, 114)), y=648, p=P_REG + 0.001) if False else klad(st, "posadzka", KL.podloga(2300, 160, "beton", (122, 108, 114)), 640, 800, P_REG + 0.002, w=2300, rodzaj="dekoracja", rzad="podloga", blur=0, cien=None)
    klad(st, "drabina", _drabina_p(), 1096, 676, P_REG + 0.004, h=1180, rodzaj="mebel", rzad="podloga", blur=0, cien=(16, 8, 12, 0.35))


def _smuga(st, x, y, rot=16, alpha=0.30, w=420):
    klad(st, "smuga światła", KL.snop(300, 620), x, y, P_REG + 0.010, w=w, rodzaj="dekoracja", anchor=(0.5, 0.0), rot=rot, cien=None, mode="add", alpha=alpha)


def cz_kurtz_nieprawda():
    ku, ma = sl("kurtz_nieprawda", "kurtz"), sl("kurtz_nieprawda", "material")
    return dict(kladzie=min(0.52, ku - 0.50), dmucha=min(0.66, ku - 0.32), pokrywa=ku + 0.02, zaglada=ku + 0.62, siega=ma - 0.42, wyjmuje=ma + 0.02, mol=ma + 0.16)


def s_kurtz_nieprawda(st, w, t, T):
    """Kurtz stawia wielkie pudło, zdmuchuje kurz, zdejmuje pokrywę i wyjmuje jedną małą kartkę; za nią wylatuje mól."""
    cz = cz_kurtz_nieprawda()
    kl, dm, po, zg, sg, wy, mo = (cz[k] for k in ("kladzie", "dmucha", "pokrywa", "zaglada", "siega", "wyjmuje", "mol"))
    kadr(st, t, T, "PO", na=(646, 424), ruch_="stoi", pf=P_LALKI, seed=52, drift=0.4, mnoznik=1.42, wejscie=(30, -20, 0.3), wstrzas=[(kl, 7)])
    najazd(st, t, zg + 0.34, (690, 420), P_LALKI, m=1.86, dl=0.28)
    u = uk(st, t)
    scena_a(st, t)
    _smuga(st, 420, 40, -14, 0.26)
    WX, WY = 742, 608  # wózek
    klad(st, "wózek", _wozek_p(), WX, 706, P_LALKI - 0.0030, w=340, rodzaj="mebel", rzad="lalki")
    q = A.okno(t, -0.55, kl) ** 1.5
    bx, by = WX + 0 * q, 372 + (WY - 372) * q
    odb = 5 * math.exp(-8 * (t - kl)) * abs(math.sin((t - kl) * 22)) if t > kl else 0
    by -= odb
    rot = 7 * (1 - q)
    PW, PH = 268, 157
    pk = A.ruch(A.okno(t, po, po + 0.42), 0.0, 0.04)
    if pk > 0:
        klad(st, "wnętrze pudła", _pudlo_p("tyl"), bx, by - PH + 5, P_BLAT + 0.0010, w=PW)
    # kartka wychodzi z pudła
    wyj = A.gladko(A.okno(t, wy - 0.06, wy + 0.34))
    K_X, KY0, KY1 = WX - 74, by - PH + 34, 396
    klad(st, "pudło", _pudlo_p("przod"), bx, by, P_BLAT + 0.0030, w=PW, rot=rot, cien=(9, 10, 12, 0.42))
    # pokrywa: na pudle, potem w lewej ręce Kurtza za pudłem, opiera się o wózek z prawej
    lx, ly, lr = bx + 176 * pk, by - PH + 38 - 104 * math.sin(math.pi * pk) + 128 * pk * pk, rot + 74 * pk
    klad(st, "pokrywa", _pudlo_p("pokrywa"), lx, ly - 22, P_BLAT + (0.0036 if pk < 0.3 else 0.0006), w=PW + 14, anchor=(0.5, 0.5), rot=lr, cien=(6, 8, 8, 0.4))
    KX = 508
    gl = A.gladko(A.okno(t, zg - 0.05, zg + 0.25)) * (1 - A.gladko(A.okno(t, wy + 0.02, wy + 0.3)))

    def przod(s):
        a = (bx - PW / 2 + 12, by - 74)
        b = (lx - (PW / 2 - 10) * math.cos(math.radians(lr)), ly - 20 - (PW / 2 - 10) * math.sin(math.radians(lr)))
        g = s["punkt"](232, 318)
        x, y = a
        k1 = A.gladko(A.okno(t, po - 0.26, po - 0.02))
        x, y = x + (b[0] - x) * k1, y + (b[1] - y) * k1
        k2 = A.gladko(A.okno(t, po + 0.2, po + 0.45))
        x, y = x + (g[0] - x) * k2, y + (g[1] - y) * k2
        k3 = A.gladko(A.okno(t, sg, wy - 0.06))
        c = (K_X - 6, KY0 + (KY1 - KY0) * wyj + 16)
        return x + (c[0] - x) * k3, y + (c[1] - y) * k3

    def tyl(s):
        if t < po - 0.1:
            return bx - PW / 2 + 26, by - 26
        g = (bx - PW / 2 + 14, by - PH + 14)
        return g
    dmu = A.puls(t, dm, 0.12, 0.22, 0.15)
    K = u.lalka("Gary Kurtz", "kurtz", KX - 10 * dmu, 398, y=STOPY, flip=1.0, lean=4 + 7 * dmu + 15 * gl + 3 * (1 - q), przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=0.0062, mina=[(0, "neutral"), (dm, "zlosc"), (dm + 0.4, "neutral"), (zg + 0.1, "zdziwienie"), (wy + 0.12, "zmeczenie"), (mo + 0.35, "zdziwienie")], mowi=[], wejscie=False, kiwa=5 * dmu + 15 * gl + 6 * wyj * (t < mo + 0.3) - 7 * A.okno(t, mo + 0.35, mo + 0.7))
    if t > sg:
        hx, hy = K["przod"]["dlon"]
        ky = KY0 + (KY1 - KY0) * wyj
        pz = P_BLAT + (0.0020 if wyj < 0.45 else 0.0092)
        if wyj > 0.01:
            klad(st, "mała kartka", _mala_kartka(), hx + 12, hy - 14, pz, w=62, anchor=(0.5, 0.62), rot=6 * math.sin(t * 5) * wyj, cien=(4, 6, 6, 0.4))
            if t > wy + 0.4:
                u.w_kadrze("mała kartka")
    mol_leci(st, t, mo, WX + 26, by - PH + 20, P_LALKI + 0.0100, dx=120, dy=-196, dl=1.5, w=64)
    for k in range(2):
        kurz(st, t, 0.03 + 0.14 * k, bx - 60 + 120 * k, by - PH, P_LALKI + 0.0060, sila=0.8, ile=7, seed=30 + k)
    kurz(st, t, kl, WX - 90, WY, P_LALKI + 0.0060, sila=1.0, ile=8, seed=32)
    kurz(st, t, dm + 0.08, WX - 20, by - PH + 6, P_LALKI + 0.0060, sila=1.9, ile=14, seed=33)
    kurz(st, t, mo, WX + 10, by - PH + 16, P_LALKI + 0.0060, sila=0.7, ile=6, seed=34)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 0.99, 0.90), dim=1.02)


# ------------------------------------------------------------------------------------------------ żółty blok
B_W, B_H, B_WR = 392, 440, 62


@KL.klocek
def _zolty_blok(widac=440, w=B_W, h=B_H, seed=2221):
    """Żółty blok w linie zapisany ręcznie: EPISODE ONE … EPISODE SIX; widac — ile px już się rozwinęło."""
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), ZOLTY, dict(kind="gladki", edge=2, contrast=0.5)), (KL.R(3, 3, w - 3, 42), (150, 44, 46), dict(kind="gladki", edge=2))], seed)
    d = ImageDraw.Draw(im)
    for y in range(60, h - 10, B_WR // 2):
        d.line([(6, y + 20), (w - 6, y + 20)], fill=(120, 150, 170, 255), width=2)
    d.line([(52, 44), (52, h - 5)], fill=(206, 96, 84, 255), width=2)
    r = np.random.default_rng(seed)
    for i, nr in enumerate(("ONE", "TWO", "THREE", "FOUR", "FIVE", "SIX")):
        x = 64
        for c in f"EPISODE {nr}":
            sz = 31 * r.uniform(0.95, 1.06)
            if c != " ":
                li = Image.new("RGBA", (60, 60), (0, 0, 0, 0))
                KL.napis(ImageDraw.Draw(li), (30, 30), c, sz, (40, 44, 84, 255), waga=700)
                li = li.rotate(r.uniform(-6, 6), resample=Image.BICUBIC)
                im.alpha_composite(li, (int(x + 11 - 30), int(76 + i * B_WR - 30 + r.uniform(-2, 2))))
            x += 21 if c != " " else 14
    return im.crop((0, 0, w, max(8, int(widac))))


@KL.klocek
def _rulon_z(w=B_W + 8, h=30, seed=2223):
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), KL.sh(ZOLTY, 0.9), dict(kind="gladki", edge=2, shade=0.5))], seed)


@KL.klocek
def _pytajnik_odc(w=96, h=112):
    """Odcisk datownika: zamiast daty znak zapytania w ramce."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 5, h - 5], 10, outline=STEMPEL + (255,), width=6)
    KL.napis(d, (w / 2, h / 2), "?", 84, STEMPEL, waga=900)
    return tusz(im, 0.25, 53)


def cz_d_szostka():
    ha, sa, si = sl("d_szostka", "handwritten"), sl("d_szostka", "same"), sl("d_szostka", "six")
    return dict(zsuwa=0.0, rozwija=0.30, koniec=sa - 0.45, pac=(sa + 0.02, sa + 0.40, sa + 0.78), six=si, stempel=si + 0.22)


def s_d_szostka(st, w, t, T):
    """Z półki zsuwa się żółty blok i rozwija listę od EPISODE ONE do EPISODE SIX; datownik na nitce szuka daty i stempluje „?”."""
    cz = cz_d_szostka()
    zs, ro, ko, pac, six, ste = cz["zsuwa"], cz["rozwija"], cz["koniec"], cz["pac"], cz["six"], cz["stempel"]
    P5 = P_LALKI - 0.01
    GY = 92  # góra bloku (krawędź półki)
    kadr(st, t, T, "PO", na=(640 + 10 * A.gladko(A.okno(t, ko, ste)), A.tor(t, (0, 236), (ko, 318), (ste, 336))), ruch_="stoi", pf=P5, seed=53, drift=0.4, mnoznik=A.tor(t, (0, 1.36), (ko, 1.30), (ste, 1.46)), wejscie=(0, -40, 0.3), wstrzas=[(ste, 6)])
    u = uk(st, t)
    scena_a(st, t)
    _smuga(st, 420, -160, -12, 0.26, w=460)
    X = 640
    # blok zsuwa się z półki i rozwija wiersz po wierszu
    y0 = GY - 74 * (1 - A.ruch(A.okno(t, zs - 0.3, ro), 0.0, 0.05))
    kr = [ro + (ko - ro) * i / 6 for i in range(7)]
    wid = 48 + sum(66 * A.ruch(A.okno(t, kr[i], kr[i] + (ko - ro) / 6 * 0.82), 0.0, 0.05) for i in range(6))
    wid = int(min(B_H, round(wid / 6) * 6))
    wah = 1.2 * math.sin(t * 3.1) * math.exp(-0.5 * t) + sum(1.6 * math.exp(-9 * (t - q)) * math.sin((t - q) * 30) for q in (*pac, ste) if t > q)
    im = _zolty_blok(wid)
    with u.obiekt("żółty blok", "rzecz", p=P5):
        st.put(KL.spr(f"żółty blok {wid}", im, rim=0, crop=False, pad=0), X, y0, P5, w=B_W, anchor=(0.5, 0.0), rot=wah, shadow=(9, 11, 12, 0.45), blur=0)
    if wid < B_H - 4:
        klad(st, "rulon", _rulon_z(), X - math.sin(math.radians(wah)) * wid, y0 + wid + 6, P5 + 0.0010, w=B_W + 6, h=None, rot=wah, cien=(6, 8, 8, 0.4))
    for dx in (-140, 140):
        klad(st, f"klamra {int(dx > 0)}", _klamra(), X + dx, y0 + 4, P5 + 0.0014, w=40, anchor=(0.5, 0.35), cien=(2, 3, 3, 0.4))
    if wid >= B_H - 4 and t < pac[0] - 0.1:
        u.napis("żółty blok", (0.14, 0.12, 0.8, 0.22), "EPISODE ONE")
    wiersz = lambda i: y0 + 76 + i * B_WR  # noqa: E731
    # EPISODE SIX dostaje zakreślenie w chwili, gdy lektor je mówi
    sq = A.gladko(A.okno(t, six - 0.12, six + 0.14))
    if sq > 0:
        klad(st, "zakreślenie", _zakresl(), X - 146, wiersz(5) + 2, P5 + 0.0006, w=250, anchor=(0.0, 0.5), sx=max(0.03, sq), rodzaj="dekoracja", cien=None, alpha=0.95)
        u.napis("żółty blok", (0.14, 0.83, 0.8, 0.94), "EPISODE SIX", oprocz=("zakreślenie", "datownik"))
    # datownik krąży na nitce: trzy niepewne pacnięcia, jedno pewne
    cele = [(X + 118, wiersz(1) + 6), (X - 40, wiersz(3) + 8), (X + 126, wiersz(3) - 4)]
    KON = (X + 152, wiersz(5) + 32)
    if t > pac[0] - 0.75:
        klucze = [(pac[0] - 0.75, (X + 330, -60)), (pac[0] - 0.22, (cele[0][0] + 8, cele[0][1] - 74))]
        for i, (q, c) in enumerate(zip(pac, cele)):
            klucze += [(q - 0.02, c), (q + 0.06, c)]
            n = cele[i + 1] if i < 2 else (KON[0] - 6, KON[1] - 30)
            klucze.append(((q + 0.10 + (pac[i + 1] if i < 2 else ste) - 0.02) / 2, ((c[0] + n[0]) / 2 + (30, -34, 26)[i], min(c[1], n[1]) - 58)))
        klucze += [(ste - 0.10, (KON[0], KON[1] - 96)), (ste, KON), (ste + 0.12, KON), (ste + 0.62, (KON[0] + 150, KON[1] - 250)), (T + 0.2, (KON[0] + 190, KON[1] - 300))]
        sx, sy = A.tor(t, *klucze)
        st.line([(sx + 10, -300), (sx, sy - 118)], P5 + 0.0050, width=2.6, color=(224, 206, 168), alpha=0.95)
        klad(st, "datownik", stempel(), sx, sy, P5 + 0.0054, w=104, anchor=(0.5, 0.995), rot=7 * math.sin(t * 6), cien=(8, 12, 9, 0.42))
    if t >= ste:
        klad(st, "znak zapytania", _pytajnik_odc(), KON[0], KON[1] - 34, P5 + 0.0008, w=74, anchor=(0.5, 0.5), rot=7, rodzaj="znak", cien=None)
        if t > ste + 0.45:
            u.napis("znak zapytania", (0.2, 0.15, 0.8, 0.85), "?")
    kreski(st, t, ste, KON[0], KON[1] - 34, P5 + 0.008, r=86, ile=10, trwa=0.2)
    for q, c in zip(pac, cele):
        kurz(st, t, q, c[0], c[1], P5 + 0.0045, sila=0.35, ile=4, seed=int(q * 10))
    kurz(st, t, 0.03, X - 120, GY + 10, P5 + 0.0045, sila=1.0, ile=9, seed=54)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 1.0, 0.90), dim=1.06)


@KL.klocek
def _klamra(w=52, h=56, seed=2225):
    return KL.sklej(w, h, [(KL.R(8, 20, w - 8, h - 3), (58, 56, 64), dict(edge=2)), (KL.L([(16, 22), (16, 5), (w - 16, 5), (w - 16, 22)], 5), (190, 196, 200), GL)], seed)


@KL.klocek
def _zakresl(w=300, h=58, seed=2227):
    """Czerwona obwódka kredką wokół wiersza."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = [(w / 2 + (w / 2 - 6) * math.cos(a) * (1 + 0.01 * math.sin(5 * a)), h / 2 + (h / 2 - 6) * math.sin(a) + 2 * math.sin(3 * a)) for a in np.linspace(-2.9, 3.7, 80)]
    d.line(pts, fill=(200, 48, 44, 240), width=5, joint="curve")
    return tusz(im, 0.3, seed)


# ------------------------------------------------------------------------------------------------ cienka teczka na sznurku
@KL.klocek
def _teczka_n(w=250, h=180, seed=2231):
    """Cienka teczka z napisem NOTES."""
    k = (222, 184, 122)
    im = KL.sklej(w, h, [(KL.P([(4, 30), (20, 4), (104, 4), (118, 28), (w - 4, 28), (w - 4, h - 3), (4, h - 3)]), KL.sh(k, 0.86), dict(edge=2)), (KL.R(4, 40, w - 4, h - 3), k, dict(edge=2, shade=0.08))], seed)
    KL.napis(ImageDraw.Draw(im), (w / 2, h * 0.60), "NOTES", 58, (66, 38, 26), waga=900)
    return im


@KL.klocek
def _strona_n(i=0, w=108, h=146, seed=2233):
    im = KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 2), KL.sh((250, 245, 226), 0.94 + 0.02 * (i % 4)), dict(kind="gladki", edge=1))], seed + i % 4)

    def rys(d):
        for j, y in enumerate(range(18, h - 14, 15)):
            d.line([(12, y), (w - 14 - ((i * 7 + j * 13) % 34), y)], fill=(80, 86, 120, 150), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _metka(txt="15 PAGES", w=178, h=62, seed=2235):
    im = KL.sklej(w, h, [(KL.P([(4, h / 2), (26, 4), (w - 4, 4), (w - 4, h - 4), (26, h - 4)]), (250, 244, 224), dict(edge=2))], seed)
    KL.napis(ImageDraw.Draw(im), (w / 2 + 10, h / 2), txt, 30, (170, 40, 44), waga=900)
    return im


def cz_uczciwie():
    pa, fi = sl("uczciwie", "past"), sl("uczciwie", "fifteen")
    return dict(lapie=pa + 0.02, wachlarz=fi - 0.02, metka=fi + 0.50)


def s_uczciwie(st, w, t, T):
    """Z najwyższej półki zjeżdża na sznurku cienka teczka NOTES; Lucas łapie ją jak ciężar i rozkłada wachlarz piętnastu kartek."""
    cz = cz_uczciwie()
    la, wa, me = cz["lapie"], cz["wachlarz"], cz["metka"]
    LX, CEL = 588, (784, 520)
    zj = A.okno(t, -0.55, la) ** 1.12
    ty = -300 + (CEL[1] + 300) * zj
    kam = A.tor(t, (0, -150), (la * 0.5, 40), (la - 0.15, 400), (wa, 410), (T, 408))
    kadr(st, t, T, "PO", na=(690, kam), ruch_="stoi", pf=P_LALKI, seed=54, drift=0.4, mnoznik=1.34 + 0.24 * A.gladko(A.okno(t, wa - 0.1, me + 0.5)), wejscie=(0, -30, 0.3), wstrzas=[(la + 0.04, 5)])
    u = uk(st, t)
    scena_a(st, t)
    _smuga(st, 460, -560, -8, 0.24, w=520)
    _smuga(st, 460, 40, -12, 0.20, w=420)
    ugn = 34 * A.puls(t, la + 0.02, 0.10, 0.06, 0.5)
    tx = CEL[0] + 12 * math.sin(t * 2.4) * (1 - zj)
    y = ty + ugn if t >= la else ty
    if t < la + 0.12:
        st.line([(CEL[0], -900), (tx, y - 128)], P_LALKI + 0.0090, width=2.8, color=(226, 210, 176), alpha=0.95)
    else:  # sznurek puszcza i odjeżdża w górę
        od = A.okno(t, la + 0.12, la + 0.7)
        if od < 1:
            st.line([(CEL[0], -900), (CEL[0] + 10 * math.sin(t * 12), 340 - 700 * od)], P_LALKI + 0.0090, width=2.8, color=(226, 210, 176), alpha=0.95)
    o = A.gladko(A.okno(t, wa - 0.26, wa - 0.04))  # teczka schodzi niżej, z niej wysuwają się kartki
    wys = A.gladko(A.okno(t, wa - 0.16, wa + 0.02))
    FX, FY = CEL[0] + 26, y - 34  # środek wachlarza
    if t > wa - 0.16:
        for i in range(15):
            f = A.ruch(A.okno(t, wa + 0.045 * i * 0.9, wa + 0.045 * i * 0.9 + 0.2), 0.0, 0.08)
            kt = -46 + (i / 14) * 112 * f
            klad(st, f"strona {i + 1}", _strona_n(i), FX, FY + 30, P_LALKI + 0.0040 + 0.00012 * i, w=94, anchor=(0.5, 1.18), rot=kt * wys, cien=(3, 4, 4, 0.35), rodzaj="rzecz")
    kol = 3.4 * math.sin(t * 2.4 + 0.6) * (1 - zj) + 4 * math.exp(-5 * max(0, t - la)) * math.sin((t - la) * 16) * (t > la)
    klad(st, "teczka NOTES", _teczka_n(), tx + 26 * o, y + 38 * o, P_LALKI + 0.0066, w=220, anchor=(0.5, 0.72), rot=kol, cien=(8, 11, 10, 0.42))
    if 0.4 < t:
        u.napis("teczka NOTES", (0.16, 0.42, 0.84, 0.80), "NOTES", oprocz=("Lucas",))
    if t > me - 0.05:
        q = A.ruch(A.okno(t, me - 0.05, me + 0.2), 0.0, 0.12)
        r_ = 10 * math.exp(-3 * (t - me)) * math.sin((t - me) * 11)
        klad(st, "metka 15 PAGES", _metka(), tx + 120, y + 34, P_LALKI + 0.0074, w=170, anchor=(0.04, 0.5), sx=max(0.05, q), rot=-4 + r_, cien=(5, 7, 7, 0.4))
        if t > me + 0.3:
            u.napis("metka 15 PAGES", (0.18, 0.15, 0.96, 0.85), "15 PAGES")
    # Lucas patrzy w górę, łapie oburącz i ugina się
    czeka = 1 - A.gladko(A.okno(t, la - 0.1, la + 0.05))

    def przod(s):
        a = (CEL[0] - 52, CEL[1] + 46 - 30 * czeka + ugn)
        b = (FX + 40 - 80 * A.okno(t, wa, wa + 0.9) + 20, FY + 6)
        k = A.gladko(A.okno(t, wa - 0.1, wa + 0.1)) * (1 - A.gladko(A.okno(t, wa + 0.9, wa + 1.15)))
        return a[0] + 26 * o + (b[0] - a[0] - 26 * o) * k * 0, a[1] + 38 * o
    u.lalka("Lucas", "lucas78", LX, 392, y=STOPY + 0.5 * ugn, flip=1.0, lean=2 + 0.24 * ugn, przod=blisko(przod), tyl=blisko((CEL[0] - 92, CEL[1] + 40 - 26 * czeka + ugn + 38 * o), "tyl"), rece=0.0050, mina=[(0, "radosc"), (la + 0.02, "strach"), (la + 0.5, "zdziwienie"), (wa + 0.7, "zmeczenie")], wejscie=False, kiwa=-16 * czeka + 9 * o + 2 * math.sin(t * 7) * (wa < t < wa + 0.9))
    for k in range(5):
        t0 = 0.02 + 0.42 * k
        y_ = -300 + (CEL[1] + 300) * A.okno(t0, -0.55, la) ** 1.12
        kurz(st, t, t0, CEL[0] - 20 + 14 * (k % 3), y_ + 40, P_LALKI + 0.0060, sila=0.7, ile=7, seed=60 + k)
    kurz(st, t, la + 0.03, CEL[0], CEL[1] - 20, P_LALKI + 0.0095, sila=1.5, ile=12, seed=66)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 1.0, 0.90), dim=1.06)


# ---------------------------------------------------------------------------------------------------- B: czoło regału, wieczór
SEG_NR = ("SEVEN", "EIGHT", "NINE")
KX_B, KY_B = 748, 566  # wózek: środek i wierzch


@KL.klocek
def _regal_b(w=1500, h=760, seed=2241):
    """Czoło regału: równe grzbiety segregatorów z pustymi etykietami; w środkowym rzędzie szeroka luka po jednym."""
    r = np.random.default_rng(seed)
    dr = (92, 70, 78)
    par = [(KL.R(0, 0, w, h), KL.sh(SLIWKA, 0.70), TLO)]
    for j, y in enumerate((226, 452, 678)):
        x = 30
        while x < w - 60:
            b = int(r.uniform(44, 74))
            if j == 0 and 790 < x + b / 2 < 960:  # luka
                x += b + 4
                continue
            k = KL.sh([(122, 92, 104), (150, 118, 84), (98, 104, 118), (134, 82, 80)][int(r.integers(0, 4))], float(r.uniform(0.80, 1.05)))
            hh = int(r.uniform(150, 184))
            par += [(KL.R(x, y - hh, x + b, y), k, GL2), (KL.R(x + b * 0.2, y - hh + 26, x + b * 0.8, y - hh + 74), (228, 216, 190), GL), (KL.E(x + b / 2, y - 30, 8, 8), KL.sh(k, 0.5), GL)]
            x += b + 4
        par.append((KL.R(0, y, w, y + 20), dr, GL2))
    for x in (0, w - 26):
        par.append((KL.R(x, 0, x + 26, h), KL.sh(dr, 1.12), GL2))
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _segr_okl(w=300, h=236, seed=2243):
    """Gruby segregator zamknięty, leży wierzchem do widza: okładka z trzema numerami, pod nią bok pełen kart."""
    k = (92, 60, 92)
    par = [(KL.R(6, h - 62, w - 6, h - 6), (236, 226, 204), GL2)] + [(KL.R(8, h - 58 + 8 * i, w - 8, h - 53 + 8 * i), KL.sh((236, 226, 204), 0.86), GL) for i in range(6)]
    par += [(KL.R(2, h - 12, w - 2, h - 2), KL.sh(k, 0.8), dict(edge=2)), (KL.P([(16, 4), (w - 16, 4), (w - 3, h - 56), (3, h - 56)]), k, dict(edge=3))]
    par += [(KL.P([(46, 18), (w - 46, 18), (w - 38, h - 72), (38, h - 72)]), (242, 232, 208), dict(kind="gladki", edge=2))]
    im = KL.sklej(w, h, par, seed)
    d = ImageDraw.Draw(im)
    for i, n in enumerate(SEG_NR):
        KL.napis(d, (w / 2, 42 + 40 * i), n, 34, (70, 44, 70), waga=900)
    return im


@KL.klocek
def _segr_spod(w=300, h=190, seed=2245):
    """Okładka segregatora od środka: szara wyklejka i pusta kieszeń."""
    k = (92, 60, 92)
    return KL.sklej(w, h, [(KL.P([(16, 4), (w - 16, 4), (w - 3, h - 10), (3, h - 10)]), k, dict(edge=3)), (KL.P([(30, 14), (w - 30, 14), (w - 20, h - 22), (20, h - 22)]), (176, 164, 168), dict(kind="gladki", edge=2)), (KL.P([(26, h * 0.56), (w - 26, h * 0.56), (w - 20, h - 22), (20, h - 22)]), (158, 146, 152), dict(kind="gladki", edge=2))], seed)


@KL.klocek
def _segr_srodek(w=300, h=236, seed=2247):
    """Wnętrze: gruba ramka z kart udaje plik, w środku jedna biała kartka, a na niej dwa krótkie akapity."""
    par = [(KL.R(6, h - 62, w - 6, h - 6), (236, 226, 204), GL2)] + [(KL.R(8, h - 58 + 8 * i, w - 8, h - 53 + 8 * i), KL.sh((236, 226, 204), 0.86), GL) for i in range(6)]
    par += [(KL.R(2, h - 12, w - 2, h - 2), (74, 48, 74), dict(edge=2)), (KL.P([(16, 4), (w - 16, 4), (w - 3, h - 56), (3, h - 56)]), (252, 248, 236), dict(kind="gladki", edge=3))]
    im = KL.sklej(w, h, par, seed)

    def rys(d):
        for x in (22, 19, 15):  # kółka segregatora
            y = 40 if x == 22 else 92 if x == 19 else 146
            d.arc([w - x - 20, y - 9, w - x + 14, y + 9], 140, 360, fill=(150, 152, 160, 255), width=5)
        for y0, ile in ((40, 3), (102, 2)):
            for j in range(ile):
                y = y0 + 15 * j
                d.line([(48 - y * 0.05, y), ((w - 62) if j < ile - 1 else w * 0.58, y)], fill=(70, 60, 76, 255), width=6)
    return KL.warstwa(im, rys)


def cz_d_akapity():
    lu, re_, co, pa = sl("d_akapity", "Lucasfilm"), sl("d_akapity", "remembers"), sl("d_akapity", "couple"), sl("d_akapity", "paragraphs")
    return dict(podpis=0.12, kladzie=lu + 0.04, otwiera=[re_ + 0.10, re_ + 0.52], widac=co - 0.02, mol=pa - 0.10)


def s_d_akapity(st, w, t, T):
    """Kathleen Kennedy zdejmuje z półki gruby segregator SEVEN, EIGHT, NINE; w środku są dwa krótkie akapity i ten sam mól, już z walizką."""
    cz = cz_d_akapity()
    kl, (o0, o1), co, mo = cz["kladzie"], cz["otwiera"], cz["widac"], cz["mol"]
    kadr(st, t, T, "PO", na=(640, 420), ruch_="stoi", pf=P_LALKI, seed=75, drift=0.4, mnoznik=1.40 + 0.04 * A.okno(t, 0, co), wejscie=(0, -20, 0.35), wstrzas=[(kl, 4)])
    najazd(st, t, co - 0.14, (716, 424), P_LALKI, m=1.86, dl=0.32)
    u = uk(st, t)
    tlo(st, _glab_p(), x0=-510, y0=-560)
    klad(st, "regał z segregatorami", _regal_b(), 640, 640, P_REG, w=1500, rodzaj="mebel", rzad="podloga", blur=0, cien=(10, 8, 16, 0.4))
    klad(st, "posadzka", KL.podloga(2300, 160, "beton", (122, 108, 114)), 640, 800, P_REG + 0.002, w=2300, rodzaj="dekoracja", rzad="podloga", blur=0, cien=None)
    mig = 1.0 - 0.10 * (math.sin(t * 57) > 0.93)
    klad(st, "jarzeniówka", KL.lampa("jarzeniowka", (206, 210, 206)), 700, 116, 0.70, w=330, rodzaj="dekoracja", cien=None)
    swieci(st, 700, 150, 900, 0.701, alpha=0.32 * mig, barwa=(0.94, 0.96, 1.0), sy=0.7)
    # segregator: z półki (luka w górnym rzędzie) na wózek
    f = A.gladko(A.okno(t, -0.25, kl - 0.16))
    s_ = A.okno(t, kl - 0.16, kl) ** 1.8
    bx = 832 + (KX_B - 832) * f
    by = 330 + (KY_B - 70 - 330) * f + 70 * s_ + 3 * math.sin(t * 13) * f * (t < kl)
    SW = 246
    ot = A.ruch(A.okno(t, o0, o1), 0.0, 0.04)
    bx -= 58 * A.gladko(A.okno(t, o0 - 0.3, o0 + 0.1))  # robi miejsce na otwartą okładkę
    c = math.cos(math.pi * ot)
    P_S = P_LALKI + 0.0060
    klad(st, "wózek na segregatory", _wozek_p(), KX_B + 26, 730, P_LALKI + 0.0030, w=600, rodzaj="mebel", rzad="lalki", cien=(8, 10, 12, 0.42))
    L_x, P_y = bx - SW / 2, by
    klad(st, "segregator", _segr_srodek() if ot > 0 else _segr_okl(), bx, P_y, P_S, w=SW, rot=-3 * (1 - f) + 1.5 * math.sin(t * 9) * (t < kl), cien=(8, 12, 12, 0.45))
    if ot <= 0 and t > 0.25:
        for i, n in enumerate(SEG_NR):
            u.napis("segregator", (0.22, 0.10 + 0.17 * i, 0.78, 0.25 + 0.17 * i), n, oprocz=("Kathleen Kennedy",))
    HX = bx + SW / 2 - 4
    if ot > 0:  # okładka obraca się wokół grzbietu z prawej
        gora = P_y - SW * 236 / 300
        if c > 0:
            klad(st, "okładka segregatora", _segr_okl().crop((0, 0, 300, 184)), HX, gora - 26 * math.sin(math.pi * ot), P_S + 0.0010, w=SW, anchor=(1.0, 0.0), sx=max(0.03, c), cien=(8, 12, 12, 0.4))
        else:
            klad(st, "okładka segregatora", _segr_spod(), HX - 2, gora - 26 * math.sin(math.pi * ot), P_S + 0.0010, w=SW, anchor=(0.0, 0.0), sx=max(0.03, -c), cien=(8, 12, 12, 0.4))
    # Kathleen Kennedy za wózkiem
    X, H = 517, 452
    gr = P_y - SW * 236 / 300

    def przod(s):
        a = (bx - 76, P_y - 6) if t < kl else (L_x + 40, gr + 60)
        if t > kl:
            q = A.gladko(A.okno(t, kl + 0.05, o0))
            a = (bx - 76 + (L_x + 8 - bx + 76) * q, P_y - 6 + (gr + 126 - P_y + 6) * q)
        if t > o0:
            x = HX - SW * c
            a = (min(x + 8, L_x + 70), gr + 126 - 50 * math.sin(math.pi * ot))
            z = A.gladko(A.okno(t, o1, o1 + 0.3))
            a = (a[0] + (L_x + 16 - a[0]) * z, a[1] + (P_y - 8 - a[1]) * z)
        return a

    def tyl(s):
        q = A.gladko(A.okno(t, kl + 0.05, kl + 0.4))
        a = (L_x + 10, P_y - 60)
        b = (s["bark_przod"][0] + 14, KY_B - 2)
        return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    K = u.lalka("Kathleen Kennedy", "kennedy", X, H, y=STOPY + 12, flip=1.0, rzad="lalki", lean=7 * (1 - f) + 1 * A.gladko(A.okno(t, o0, co)), przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=0.0085, mina=[(0, "neutral"), (kl, "radosc"), (co + 0.05, "zdziwienie")], wejscie=False, kiwa=3 * A.gladko(A.okno(t, o1, co)) - 4 * A.gladko(A.okno(t, mo, mo + 0.3)))
    # mól: siedzi na kartce, potem odlatuje z walizką
    if ot > 0.5:
        mx, my = bx + 44, gr + 126
        g = A.okno(t, mo, mo + 0.75)
        sk = (0.35, 0.7, 1.0, 0.7)[int(t * 16) % 4] if t > mo - 0.12 else 0.55 + 0.1 * math.sin(t * 5)
        klad(st, "mól z walizką", mol(sk, True), mx + 40 * g + 10 * math.sin(g * 11), my - 176 * A.gladko(g) + 6 * math.sin(t * 15) * (g > 0), P_S + 0.0040, w=70, anchor=(0.5, 0.5), rot=8 * math.sin(t * 9) * (g > 0) - 8, cien=(4, 6 + 16 * g, 6, 0.35))
        if t > co + 0.2:
            u.w_kadrze("mól z walizką")
    kurz(st, t, kl, bx, KY_B - 4, P_LALKI + 0.0110, sila=1.0, ile=9, seed=11, trwa=0.55)
    kurz(st, t, 0.0, 832, 330, P_LALKI + 0.0050, sila=0.8, ile=7, seed=12, trwa=0.5)
    podpis(st, t, "KATHLEEN KENNEDY", 330, 204, t0=cz["podpis"], trwanie=2.7)
    swiatlo(st, w, t, barwa=(0.99, 0.97, 1.04), dim=1.08, reflektor=(690, 430, P_LALKI, 760, 0.32))

