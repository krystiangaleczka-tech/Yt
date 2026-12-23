"""Miejsce: podjazd przed firmą, 1979 (PLAN_MIEJSC: podjazd, plener, jedno ujęcie).

Znak rozpoznawczy: czapka szofera na masce długiej czarnej limuzyny. Paleta: czerń lakieru, świeża zieleń, błękit.
Ujęcia: auto_grypa (PP: kichnięcie, czapka na masce, prezes z zegarkiem i Yokoi, na którego pada wzrok).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "podjazd"
PLENER = True
LAKIER, ZIELEN = (40, 42, 50), (96, 158, 84)
X_AUTO, W_AUTO, Y_KOLA = 560, 700, 672  # limuzyna: środek, długość, linia kół


@KL.klocek
def limuzyna(seed=6601):
    """Długa czarna limuzyna z boku, przodem w prawo (arkusz 980 × 260): chromy, czerwone siedzenia za szybami."""
    k, ch = LAKIER, (214, 216, 220)
    parts = [(KL.P([(150, 116), (214, 22), (640, 22), (724, 116)]), k, dict(edge=2, shade=0.1))]
    for a in ([(180, 112), (226, 36), (330, 36), (330, 112)], [(344, 112), (344, 36), (482, 36), (482, 112)], [(496, 112), (496, 36), (630, 36), (694, 112)]):
        parts.append((KL.P(a), (150, 196, 214), dict(edge=1, kind="gladki")))
    parts += [(KL.R(214, 82, 300, 114), (176, 48, 44), dict(cien=0.2)), (KL.R(372, 82, 450, 114), (176, 48, 44), dict(cien=0.2)),
              (KL.P([(8, 134), (30, 112), (740, 110), (940, 122), (970, 146), (972, 214), (8, 214)]), k, dict(edge=2, shade=0.22)), (KL.R(20, 168, 966, 178), ch, dict(edge=1)),
              (KL.R(0, 196, 40, 216), ch, dict(edge=1)), (KL.R(934, 196, 980, 216), ch, dict(edge=1)), (KL.E(950, 150, 17, 18), (255, 246, 204), dict(edge=1)), (KL.R(10, 140, 24, 166), (206, 48, 42), dict(edge=1)),
              (KL.L([(338, 118), (338, 210)], 3), KL.sh(k, 1.8)), (KL.L([(490, 118), (490, 210)], 3), KL.sh(k, 1.8)), (KL.R(300, 146, 330, 153), ch, dict(edge=1)), (KL.R(452, 146, 482, 153), ch, dict(edge=1)),
              (KL.P([(908, 118), (922, 96), (930, 118)]), ch, dict(edge=1))]
    for x in (176, 800):
        parts += [(KL.E(x, 212, 47, 45), (30, 30, 34), dict(edge=1)), (KL.E(x, 212, 26, 25), ch, dict(edge=1)), (KL.E(x, 212, 9, 9), (120, 122, 128))]
    return KL.sklej(980, 260, parts, seed)


@KL.klocek
def czapka_szofera(seed=6603):
    """Granatowa czapka szofera z boku, daszkiem w prawo (arkusz 150 × 72)."""
    k = (44, 48, 64)
    return KL.sklej(150, 72, [(KL.P([(12, 40), (4, 18), (30, 4), (100, 6), (126, 22), (120, 42)]), k, dict(edge=2, shade=0.12)), (KL.R(16, 38, 120, 56), KL.sh(k, 0.7), dict(edge=1)),
                              (KL.P([(104, 50), (146, 60), (142, 68), (100, 58)]), (24, 24, 30), dict(edge=1)), (KL.R(20, 42, 116, 46), (214, 176, 90), dict(cien=0.1)), (KL.E(98, 32, 8, 8), (224, 186, 96), dict(edge=1))], seed)


def czapka_na_glowie(st, t, szk, dv=0.0, rot=0.0, du=0.0, nazwa="czapka szofera"):
    """Kładzie czapkę na głowie lalki (dv — o ile jednostek zsunęła się na oczy)."""
    pt = szk.get("punkt_g") or szk["punkt"]
    x, y = pt(156 + du, 104 + dv)
    k = szk["h"] / 385.0
    W.rzecz(st, t, nazwa, czapka_szofera(), x, y, 62 * k, szk["p"], anchor=(0.46, 0.78), rot=rot + szk["rot"], sx=1.0 if szk["flip"] > 0 else -1.0, z=0.07)
    return x, y


@KL.klocek
def termometr(seed=6605):
    im = KL.sklej(92, 14, [(KL.R(2, 3, 78, 11), (250, 250, 248), dict(edge=1)), (KL.E(82, 7, 7, 6), (208, 44, 40), dict(edge=1)), (KL.R(26, 5, 78, 9), (208, 44, 40), dict(cien=0))], seed)
    return im


@KL.klocek
def zywoplot(w=900, h=90, seed=6607):
    import random
    r = random.Random(seed)
    parts = [(KL.R(0, 24, w, h), KL.sh(ZIELEN, 0.8), dict(edge=2, shade=0.1))]
    for i in range(int(w / 24)):
        parts.append((KL.E(12 + 24 * i, 24 + r.uniform(-5, 6), 20, 16), KL.sh(ZIELEN, r.uniform(0.85, 1.12)), dict(edge=1, cien=0.25)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def zwir(w=2600, h=260, seed=6609):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (222, 206, 176), dict(kind="gladki", cien=0, contrast=0.8))], seed)

    def rys(d):
        import random
        r = random.Random(seed)
        for _ in range(2600):
            x, y = r.uniform(0, w), r.uniform(4, h)
            s = 1 + 3 * y / h
            d.ellipse([x - s, y - s * 0.6, x + s, y + s * 0.6], fill=r.choice(((196, 178, 148, 200), (240, 228, 204, 220), (170, 156, 134, 170))))
    return KL.warstwa(im, rys)


def scena(st, w, t):
    W.niebo(st, "dzien", seed=6611, tint=(0.84, 1.0, 1.14))
    b, h_ = 1500, 470
    okn = [(50 + 118 * i, 60 + 150 * r, 130 + 118 * i, 160 + 150 * r) for i in range(12) for r in range(2) if not (r == 1 and i in (5, 6))]
    st.put(KL.spr("szyby biura", W.arkusz(b, h_, [(KL.R(0, 20, b, h_), (148, 190, 206), dict(kind="gladki", cien=0))], 6613), rim=0, crop=False, pad=0), 640, W.POD_Y + 4, 0.575, h=h_, anchor=(0.5, 1.0), shadow=None)
    W.deko(st, "fasada biura", KL.fasada(b, h_, (232, 226, 210), wzor="gladka", okna=okn, drzwi=[(650, 230, 850, h_)], dach="plaski", dach_kol=(150, 146, 140), opaska=(250, 246, 234), cokol=(h_ - 30, (170, 164, 152)), seed=6615), 640, W.POD_Y + 4, h=h_, p=0.58, anchor=(0.5, 1.0), napisy=False)
    for i, x in enumerate((-190, 1180, 1420)):
        st.put(KL.spr(f"drzewko {i % 2}", KL.drzewo(360, "lisciaste", (84 + 14 * (i % 2), 156, 82), seed=6617 + i % 2)), x, W.POD_Y + 14, 0.62, h=330 - 30 * (i % 2), anchor=(0.5, 1.0), rot=0.6 * math.sin(t * 1.4 + i))
    for x in (60, 1180):
        W.deko(st, f"żywopłot {x}", zywoplot(), x, W.POD_Y + 22, h=78, p=0.64, anchor=(0.5, 1.0), napisy=False)
    st.put(KL.spr("żwir", zwir(), rim=0, crop=False, pad=0), 640, W.POD_Y, 0.66, w=2600, anchor=(0.5, 0.0), shadow=None)
    W.rampa(st)


def s_auto_grypa(st, w, t, T):
    """PP, szarpnięcie: słoneczny podjazd, szofer przy masce limuzyny nabiera powietrza; na „the day” kicha tak, że czapka ląduje na masce;
    na „chauffeur” osuwa się na zderzak z termometrem w ustach; na „called in sick” kamera szarpie w lewo: Yamauchi z teczką patrzy
    na zegarek, a potem na stojącego obok Yokoia."""
    t_d, t_c, t_s = sl("auto_grypa", "day") - 0.1, sl("auto_grypa", "chauffeur"), sl("auto_grypa", "called")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (880, 448)), (t_c, (870, 452)), (t_s - 0.42, (870, 452)), (t_s - 0.02, (470, 420)), (T, (460, 420))), ruch_="stoi", seed=680, wejscie=(60, -20, 0.6), wstrzas=[(t_d, 12)])
    W.zbliz(st, A.tor(t, (0.0, 1.42), (t_d - 0.1, 1.52), (t_d + 0.1, 1.42), (t_s - 0.42, 1.42), (t_s - 0.02, 1.30), (T, 1.36)))
    scena(st, w, t)
    ugina = 5 * A.puls(t, t_d, 0.05, 0.05, 0.3) + 7 * A.puls(t, t_c + 0.3, 0.06, 0.1, 0.4)
    W.rzecz(st, t, "limuzyna", limuzyna(), X_AUTO, Y_KOLA + 0.3 * ugina, 186, W.P_LALKI - 0.03, anchor=(0.5, 1.0), rot=0.12 * ugina)
    # szofer: wdech, kichnięcie w stronę maski, osuwa się na zderzak
    X_SZ, X_ZD = 968, 934
    wd = A.gladko(A.okno(t, -0.4, t_d - 0.06)) * (t < t_d)
    k = A.ruch(A.okno(t, t_d - 0.05, t_d + 0.14), 0.0, 0.14) * (1 - A.gladko(A.okno(t, t_d + 0.35, t_d + 0.9)))
    os_ = A.gladko(A.okno(t, t_c - 0.1, t_c + 0.4))
    ys = W.y_siedzi("szofer", 312, 646)
    kw = dict(y=W.STOPY + (ys - W.STOPY) * os_, siedzi=os_ > 0.5, nogi=W.STOPY if os_ > 0.5 else None)
    szk = K.lalka(st, t, "szofer", "szofer", X_SZ + (X_ZD - X_SZ) * os_, h=312, flip=-1.0, wejscie=False, glebia=-0.004, lean=-13 * wd + 24 * k - 6 * os_, przod=A.tor(t, (0.0, 30), (t_d - 0.1, 116), (t_d, 60), (t_d + 0.5, 20), (t_c, 24), (t_c + 0.3, -16)), tyl=A.tor(t, (0, -10), (t_d, -60), (t_d + 0.4, -10)),
                  mina=[(0.0, "strach"), (t_d - 0.04, "placz")], oczy="zamkniete" if t_d - 0.2 < t < t_d + 0.3 else None, kiwa=A.tor(t, (0, -4), (t_d - 0.06, -20), (t_d + 0.05, 20), (t_d + 0.6, 8), (t_c + 0.4, 14), (T, 16)), sink=0.03 * k, **kw)
    if t < t_d:
        x0, y0 = czapka_na_glowie(st, t, szk, rot=-3 * math.sin(t * 20) * wd)
    else:  # leci łukiem i siada na masce
        q = A.okno(t, t_d, t_d + 0.42)
        a, b = (930, 432), (812, 570)
        x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q ** 2 - 120 * q * (1 - q)
        od = 9 * math.exp(-5 * max(0, t - t_d - 0.42)) * abs(math.sin((t - t_d - 0.42) * 12)) if q >= 1 else 0
        W.rzecz(st, t, "czapka szofera", czapka_szofera(), x, y - od, 50, W.P_LALKI - 0.026, anchor=(0.5, 0.96), rot=-360 * A.gladko(q) + 3, sx=-1.0)
        for i in range(12):  # chmura kichnięcia
            q = (t - t_d) / (0.5 + 0.1 * (i % 3))
            if 0 < q < 1:
                an = math.radians(172 + 34 * math.sin(i * 2.4))
                st.put(KL.spr("obłok kichnięcia", W.obloczek(seed=51 + i % 4)), 930 + (60 + 14 * i) * q ** 0.6 * math.cos(an), 474 + 70 * q ** 0.6 * math.sin(an), W.P_LALKI + 0.004, h=14 + 26 * q, anchor=(0.5, 0.5), alpha=0.95 * (1 - q), shadow=None)
    if t > t_c + 0.12:
        gx, gy = (szk.get("punkt_g") or szk["punkt"])(182, 172)
        W.rzecz(st, t, "termometr", termometr(), gx, gy, 9, szk["p"], anchor=(0.06, 0.5), rot=-8 + 5 * math.sin(t * 6), sx=-1.0, z=0.08)
        W.para(st, t, gx + 24, gy - 74, W.P_LALKI - 0.01, n=4, wys=60, szer=20, okres=1.2, h=18, alpha=0.6, seed=6621)
    # Yamauchi z teczką i Yokoi po lewej, przy tylnych drzwiach
    zeg = A.gladko(A.okno(t, t_s - 0.35, t_s)) * (1 - A.gladko(A.okno(t, t_s + 0.62, t_s + 0.9)))
    X_YA, X_YO = 420, 236
    obr = A.zwrot(t, t_s + 0.66, 1.0, -1.0)
    szy = K.lalka(st, t, "yamauchi", "yamauchi", X_YA, h=326, flip=obr, wejscie=False, przod=W.dosieg(lambda s: W.mix((s["x"] + 26 * s["flip"], s["punkt"](180, 380)[1]), s["punkt"](212, 250), zeg)) if zeg > 0.01 else 12, tyl=8,
                  mina=[(0.0, "neutral"), (t_s + 0.1, "zlosc"), (t_s + 0.8, "neutral")], kiwa=16 * zeg + A.tor(t, (t_s + 0.8, 0), (t_s + 1.1, 7)))
    if zeg > 0.3:
        dx, dy = szy["przod"]["dlon"]
        W.rzecz(st, t, "zegarek", W.arkusz(30, 30, [(KL.E(15, 15, 13, 13), (224, 186, 90), dict(edge=1)), (KL.E(15, 15, 9, 9), (252, 248, 236), dict(cien=0)), (KL.L([(15, 15), (15, 8)], 2), (40, 40, 44)), (KL.L([(15, 15), (20, 17)], 2), (40, 40, 44))], 6623), dx - 14 * obr, dy + 3, 20, szy["p"], anchor=(0.5, 0.5), z=0.07)
    tx, ty = szy["tyl"]["dlon"]
    W.rzecz(st, t, "teczka prezesa", W.teczka(kolor=(120, 66, 44)), tx, ty - 4, 60, szy["p"] - 0.002, anchor=(0.5, 0.06), rot=2 * math.sin(t * 2.2), z=-0.05)
    K.lalka(st, t, "yokoi", "yokoi_garnitur", X_YO, h=312, flip=1.0, wejscie=False, przod=W.dosieg(A.siega(lambda s: s["punkt"](178, 296), t, t_s + 1.0, t_s + 1.25, kat0=8)), tyl=6, lean=A.tor(t, (0, 0), (t_s + 0.9, 0), (t_s + 1.15, -5)),
            mina=[(0.0, "neutral"), (t_s + 0.95, "zdziwienie")], kiwa=A.tor(t, (0, 2), (t_s + 0.9, 2), (t_s + 1.1, -8)))
    W.swiatlo(st, w, t, dim=1.05, extra=(1.04, 1.03, 0.97))
