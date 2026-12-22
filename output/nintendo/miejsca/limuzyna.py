"""Miejsce: wnętrze limuzyny w ruchu, 1979 (PLAN_MIEJSC: limuzyna).

Znak rozpoznawczy: lusterko z oczami Yokoia. Paleta: czerwona skóra i chrom, za szybami jasne miasto ucieka w lewo.
Wóz przecięty jak domek dla lalek: z tyłu kanapa prezesa, z przodu fotel kierowcy, kierownica i lusterko.
Ujęcia: auto_yokoi (PŚ: czapka na oczach, start, prezes wciśnięty w fotel), auto_pasazer (Z: lusterko, klamka, Yokoi mówi).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl
from podjazd import czapka_na_glowie
from zestaw_nt import LALKI

MIEJSCE = "limuzyna"
SKORA, CHROM, SUFIT = (168, 44, 42), (212, 216, 222), (226, 206, 172)
X_YA, X_YO = 372, 792
Y_S = 612  # wysokość siedzisk
LUS = (956, 268)


@KL.klocek
def nadwozie(seed=6701):
    """Ściana wozu od środka (1500 × 720): sufit, trzy okna i szyba przednia jako dziury, czerwona tapicerka drzwi, chromowana listwa."""
    dziury = [KL.P([(150, 420), (210, 214), (430, 214), (430, 420)]), KL.R(466, 214, 742, 420), KL.R(778, 214, 1040, 420), KL.P([(1086, 420), (1076, 214), (1150, 214), (1270, 420)])]
    sc = KL.sklej(1500, 720, [(KL.R(0, 0, 1500, 720), KL.sh(SKORA, 0.62), dict(cien=0, shade=0.08)), (KL.R(0, 0, 1500, 190), SUFIT, dict(edge=1)), (KL.R(0, 182, 1500, 196), CHROM, dict(edge=1)),
                              *[(k, KL.sh(CHROM, 0.98), dict(edge=1)) for k in (KL.P([(138, 432), (200, 202), (442, 202), (442, 432)]), KL.R(454, 202, 754, 432), KL.R(766, 202, 1052, 432), KL.P([(1072, 432), (1062, 202), (1160, 202), (1290, 432)]))],
                              (KL.R(0, 470, 1500, 482), CHROM, dict(edge=1)), (KL.R(448, 432, 460, 720), KL.sh(SKORA, 0.42), dict(edge=1)), (KL.R(760, 432, 772, 720), KL.sh(SKORA, 0.42), dict(edge=1))], seed)

    def rys(d):
        for x in range(20, 1500, 62):
            for y in range(500, 720, 48):
                d.line([(x, y), (x + 31, y + 24)], fill=KL.sh(SKORA, 0.44) + (190,), width=2)
                d.line([(x + 31, y + 24), (x + 62, y)], fill=KL.sh(SKORA, 0.44) + (190,), width=2)
                d.ellipse([x + 28, y + 21, x + 34, y + 27], fill=(226, 186, 120, 255))
    sc = KL.warstwa(sc, rys)
    m = KL.sklej(1500, 720, [(k, (255, 255, 255), dict(edge=0, cien=0, kind="gladki")) for k in dziury], seed + 1).getchannel("A")
    from PIL import ImageChops
    sc.putalpha(ImageChops.subtract(sc.getchannel("A"), m))
    return sc


@KL.klocek
def dom_za_szyba(i=0, seed=6705):
    k = ((226, 188, 140), (182, 204, 196), (238, 220, 180), (204, 150, 120), (190, 190, 206))[i]
    h = (330, 270, 380, 300, 350)[i]
    okn = [(26 + 74 * c, 40 + 84 * r_, 70 + 74 * c, 90 + 84 * r_) for c in range(3) for r_ in range(int((h - 60) / 84))]
    im = KL.sklej(240, h, [(KL.R(0, 0, 240, h), k, dict(edge=2)), (KL.R(0, 0, 240, 14), KL.sh(k, 0.7), dict(edge=1)), *[(KL.R(*o), (110, 150, 170), dict(edge=1)) for o in okn]], seed + i)
    return im


@KL.klocek
def latarnia_za_szyba(seed=6711):
    return KL.sklej(70, 420, [(KL.R(30, 20, 40, 420), (70, 80, 84), dict(edge=1)), (KL.P([(20, 20), (50, 20), (58, 50), (12, 50)]), (250, 236, 180), dict(edge=1))], seed)


@KL.klocek
def oparcie(tyl=True, seed=6713):
    """Oparcie: tylna kanapa (szeroka, pikowana) albo fotel kierowcy (arkusz 170 × 330)."""
    k = KL.sh(SKORA, 1.12)
    im = KL.sklej(170, 330, [(KL.P([(20, 30), (40, 6), (92, 6), (110, 30), (128, 250), (30, 250)]), k, dict(edge=3, shade=0.12)), (KL.P([(26, 236), (164, 236), (168, 286), (24, 290)]), KL.sh(k, 1.08), dict(edge=3, shade=0.1)), (KL.R(30, 284, 160, 326), KL.sh(k, 0.6), dict(edge=1))], seed + tyl)

    def rys(d):
        for y in range(56, 230, 42):
            for x in (48, 80) if y % 84 < 42 else (64, 98):
                d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=KL.sh(k, 0.55) + (255,))
    return KL.warstwa(im, rys)


@KL.klocek
def kierownica(seed=6715):
    """Kierownica z boku: wąska elipsa na kolumnie (arkusz 110 × 190)."""
    return KL.sklej(110, 190, [(KL.L([(30, 90), (104, 170)], 14), (60, 56, 60), dict(edge=1)), (KL.M(KL.E(34, 90, 26, 82)), (36, 34, 40), dict(edge=2)), (KL.E(34, 90, 16, 68), KL.sh(SKORA, 0.92), dict(cien=0.2)), (KL.L([(34, 24), (34, 156)], 7), CHROM), (KL.E(34, 90, 9, 14), CHROM, dict(edge=1))], seed)


@KL.klocek
def deska_rozdz(seed=6717):
    """Deska rozdzielcza i nos wozu po prawej (arkusz 260 × 250)."""
    return KL.sklej(260, 250, [(KL.P([(30, 40), (60, 8), (258, 2), (258, 250), (60, 250)]), KL.sh(SKORA, 0.72), dict(edge=2, shade=0.1)), (KL.P([(26, 44), (58, 4), (258, 0), (258, 22), (66, 30)]), (56, 44, 46), dict(edge=2)), (KL.E(96, 84, 24, 24), CHROM, dict(edge=1)), (KL.E(96, 84, 18, 18), (250, 244, 224), dict(cien=0)), (KL.L([(96, 84), (108, 72)], 3), (200, 40, 36)), (KL.R(136, 70, 230, 100), CHROM, dict(edge=1))], seed)


@KL.klocek
def lusterko(oczy=0, seed=6721):
    """Lusterko (arkusz 320 × 120) z odbitym paskiem twarzy Yokoia: oczy 0 — na drogę, 1 — zerkają do tyłu, 2 — zmrużone w uśmiechu."""
    sk, wl = LALKI["yokoi_garnitur"]["skora"], (38, 34, 36)
    im = KL.sklej(320, 120, [(KL.M(KL.R(16, 4, 304, 116), KL.R(4, 16, 316, 104)), CHROM, dict(edge=2)), (KL.R(16, 14, 304, 106), (150, 176, 186), dict(cien=0.4, kind="gladki")), (KL.P([(58, 106), (54, 14), (266, 14), (262, 106)]), sk, dict(edge=1)),
                             (KL.P([(50, 14), (270, 14), (268, 26), (52, 26)]), (44, 48, 64), dict(edge=1)), (KL.P([(148, 60), (164, 100), (146, 104)]), KL.sh(sk, 0.86), dict(cien=0.2))], seed + oczy)

    def rys(d):
        dx = (0, -13, -4)[oczy]
        for s, x in ((-1, 108), (1, 208)):
            d.line([(x - 30, 40 + 4 * s * (oczy == 1)), (x + 26, 36 - 2 * s * (oczy == 1))], fill=wl + (255,), width=8)
            if oczy == 2:
                d.arc([x - 22, 56, x + 22, 92], 200, 340, fill=wl + (255,), width=7)
            else:
                d.line([(x - 26, 62), (x + 24, 60)], fill=(96, 62, 52, 255), width=4)
                d.ellipse([x + dx - 9, 60, x + dx + 9, 82], fill=(34, 30, 34, 255))
                d.ellipse([x + dx - 5, 64, x + dx, 69], fill=(240, 240, 240, 255))
        d.polygon([(30, 100), (74, 18), (92, 18), (48, 100)], fill=(255, 255, 255, 46))
    return KL.warstwa(im, rys)


@KL.klocek
def klamka(seed=6725):
    return KL.sklej(100, 40, [(KL.E(16, 18, 14, 14), CHROM, dict(edge=1)), (KL.P([(14, 10), (92, 12), (96, 22), (90, 28), (14, 26)]), KL.sh(CHROM, 1.08), dict(edge=2))], seed)


def scena(st, w, t, droga=0.0, oczy=0, lus_w=176, drga=0.0):
    """droga — ile px przejechały domy (świat za szybą ucieka w lewo)."""
    W.niebo(st, "dzien", seed=6731, tint=(0.9, 1.0, 1.08))
    L = 1500
    for i in range(6):
        x = (i * 250 + 90 - droga) % L - 60
        n = i % 5
        st.put(KL.spr(f"dom za szybą {n}", dom_za_szyba(n), rim=0), x, 470, 0.50, h=(330, 270, 380, 300, 350)[n], anchor=(0.5, 1.0), shadow=None)
    for i in range(3):
        x = (i * 540 + 300 - 1.9 * droga) % 1620 - 100
        st.put(KL.spr("latarnia za szybą", latarnia_za_szyba(), rim=0), x, 520, 0.54, h=380, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("nadwozie", nadwozie(), rim=0, crop=False, pad=0), 640, -10 + drga, 0.60, w=1500, anchor=(0.5, 0.0), shadow=(0, 0, 10, 0.4))
    st.put(KL.spr("dywanik", W.arkusz(1500, 90, [(KL.R(0, 0, 1500, 90), (84, 40, 44), dict(edge=2))], 6733), rim=0, crop=False, pad=0), 640, 652, 0.62, w=1500, anchor=(0.5, 0.0), shadow=None)
    u = K.uk(st, t)
    u.put("kanapa", KL.spr("oparcie tylne", oparcie(True)), X_YA - 34, 694 + drga, 0.70, "dekoracja", h=344, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.4))
    u.put("fotel kierowcy", KL.spr("oparcie przednie", oparcie(False)), X_YO - 34, 694 + drga, 0.70, "dekoracja", h=330, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.4))
    u.put("deska rozdzielcza", KL.spr("deska rozdzielcza", deska_rozdz()), 1090, 700 + drga, 0.735, "dekoracja", h=250, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.4))
    st.put(KL.spr("klamka drzwi", klamka()), 470, 520 + drga, 0.70, w=62, anchor=(0.5, 0.5))
    lx, ly = LUS
    st.put(KL.spr("nóżka lusterka", W.arkusz(14, 60, [(KL.R(3, 0, 11, 60), CHROM, dict(edge=1))], 6735)), lx, 176 + drga, 0.752, h=ly - 170, anchor=(0.5, 0.0))
    u.put("lusterko", KL.spr(f"lusterko {oczy}", lusterko(oczy)), lx, ly + drga * 1.6, 0.755, "rzecz", w=lus_w, anchor=(0.5, 0.5), rot=1.2 * math.sin(t * 7) * min(1, abs(drga)), shadow=(3, 5, 6, 0.4))
    W.rampa(st)


def droga_auta(t):
    """Droga świata za szybą od startu wozu (px): rusza na „drive”, od „across” jedzie równo; ta sama jazda w obu ujęciach."""
    t0 = sl("auto_yokoi", "drive") + 0.12
    d = max(0.0, t - t0)
    r = 1.1
    return 760 * (d * d / (2 * r) if d < r else d - r / 2)


def rece_na_kierownicy(x=866, y=560):
    return dict(przod=W.dosieg((x, y - 34)), tyl=W.dosieg((x - 6, y + 14), "tyl"))


def _kierowca(st, t, drga, **kw):
    ys = W.y_siedzi("yokoi_garnitur", 312, Y_S)
    return K.lalka(st, t, "yokoi", "yokoi_garnitur", X_YO, h=312, flip=1.0, y=ys + drga, siedzi=True, nogi=706, wejscie=False, **kw)


def s_auto_yokoi(st, w, t, T):
    """PŚ, najazd: czapka szofera spada na głowę Yokoia za kierownicą i zsuwa mu się na oczy; na „drive” podnosi daszek palcem i rusza;
    na „the boss” prezesa z tyłu wciska w fotel; na „across town” ulica i latarnie uciekają w lewo."""
    t_d, t_b, t_a = sl("auto_yokoi", "drive"), sl("auto_yokoi", "boss"), sl("auto_yokoi", "across")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (812, 424)), (t_d, (800, 420)), (t_b - 0.25, (640, 420)), (T, (620, 418))), ruch_="stoi", seed=682, wejscie=(50, 30, 0.5), wstrzas=[(t_d + 0.16, 9)])
    W.zbliz(st, A.tor(t, (0.0, 1.36), (t_d, 1.44), (t_b - 0.2, 1.06), (T, 1.12)))
    d = droga_auta(t)
    jed = A.okno(t, t_d + 0.12, t_a)
    drga = 2.2 * math.sin(t * 31) * jed + 5 * A.puls(t, t_d + 0.12, 0.08, 0.05, 0.3)
    scena(st, w, t, droga=d, oczy=0, drga=drga)
    szarp = A.puls(t, t_d + 0.12, 0.10, 0.35, 0.7)
    pod = A.siega(lambda s: (s["punkt_g"] if "punkt_g" in s else s["punkt"])(214, 116), t, t_d - 0.38, t_d - 0.12, t_d + 0.05, t_d + 0.2, kat0=70)
    kr = rece_na_kierownicy()
    szk = _kierowca(st, t, drga, przod=W.dosieg(pod) if t_d - 0.38 < t < t_d + 0.12 else kr["przod"], tyl=kr["tyl"], lean=-5 * szarp, twarz_zakryta=t < t_d,
                    mina=[(0.0, "zdziwienie"), (t_d + 0.05, "radosc"), (t_d + 0.3, "strach"), (t_a, "radosc")], kiwa=A.tor(t, (0, 0), (0.2, 8), (0.5, 2), (t_d - 0.1, 4), (t_d + 0.15, -7), (t_a, 0)))
    spad = A.okno(t, -0.12, 0.22)
    zsu = A.tor(t, (0.22, 6), (0.75, 36), (t_d - 0.12, 36), (t_d + 0.08, 0))
    if spad < 1:
        pt = szk.get("punkt_g") or szk["punkt"]
        x, y = pt(156, 104)
        from podjazd import czapka_szofera
        W.rzecz(st, t, "czapka szofera", czapka_szofera(), x, y - 190 * (1 - spad ** 2), 50, szk["p"], anchor=(0.46, 0.78), rot=26 * (1 - spad), z=0.07)
    else:
        czapka_na_glowie(st, t, szk, dv=zsu, rot=A.tor(t, (0.22, 0), (0.75, 9), (t_d - 0.1, 9), (t_d + 0.1, -5), (t_a, 0)))
    W.rzecz(st, t, "kierownica", kierownica(), 884, 640 + drga, 136, W.P_LALKI + 0.004, anchor=(0.4, 1.0), rot=3 * math.sin(t * 5) * jed)
    _prezes(st, t, drga, szarp, mina=[(0.0, "neutral"), (t_d + 0.2, "strach"), (t_a + 0.4, "zlosc")], kiwa=A.tor(t, (0, 0), (t_d + 0.1, 0), (t_d + 0.3, -13), (t_a, -9), (T, -3)))
    W.swiatlo(st, w, t, dim=1.02, extra=(1.04, 1.0, 0.96))


def _prezes(st, t, drga, szarp, przod=None, **kw):
    ys = W.y_siedzi("yamauchi", 326, Y_S)
    szk = K.lalka(st, t, "yamauchi", "yamauchi", X_YA - 16 * szarp, h=326, flip=1.0, y=ys + drga, siedzi=True, nogi=706, wejscie=False, lean=-9 * szarp, przod=przod or W.dosieg((X_YA + 52 - 10 * szarp, 598)), tyl=W.dosieg((X_YA + 30 - 10 * szarp, 604), "tyl"), **kw)
    W.rzecz(st, t, "teczka prezesa", W.teczka(kolor=(120, 66, 44)), X_YA + 48 - 14 * szarp, 634 + drga, 62, szk["p"], anchor=(0.5, 1.0), rot=-3 * szarp, z=0.03)
    return szk


def s_auto_pasazer(st, w, t, T):
    """Z, najazd: z lusterka zerkają do tyłu oczy Yokoia, w głębi Yamauchi trzyma teczkę na kolanach; na „walk out” ostrożnie próbuje klamki,
    ale kołek zamka zapada się z kliknięciem; na „started talking” Yokoi unosi palec i mówi, a prezes powoli puszcza klamkę."""
    t_w, t_s = sl("auto_pasazer", "walk"), sl("auto_pasazer", "started")
    dl = 4.2
    d = droga_auta(dl + t)
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (770, 366)), (t_w - 0.5, (752, 372)), (t_w - 0.05, (510, 440)), (t_s - 0.4, (506, 446)), (t_s + 0.05, (630, 420)), (T, (624, 424))), ruch_="stoi", seed=684, wejscie=(60, 20, 0.5), wstrzas=[(t_w + 0.36, 5)])
    W.zbliz(st, A.tor(t, (0.0, 1.32), (t_w - 0.5, 1.4), (t_w - 0.05, 1.62), (t_s - 0.4, 1.7), (t_s + 0.05, 1.24), (T, 1.34)))
    drga = 2.2 * math.sin((dl + t) * 31)
    scena(st, w, t, droga=d, oczy=1 if t < t_w + 0.5 else 0 if t < t_s - 0.1 else 2, lus_w=A.tor(t, (0.0, 236), (t_w - 0.4, 236), (t_w, 176)), drga=drga)
    kl = A.okno(t, t_w + 0.32, t_w + 0.40)  # kołek zamka
    W.rzecz(st, t, "kołek zamka", W.arkusz(14, 34, [(KL.R(4, 8, 10, 34), CHROM, dict(edge=1)), (KL.E(7, 7, 6, 6), CHROM, dict(edge=1))], 6741), 494, 436 + drga + 20 * kl, 28, 0.602, anchor=(0.5, 1.0))
    if t > t_w + 0.36:
        W.SW.iskry(st, t, t_w + 0.36, 494, 428, p=0.76, seed=685, col=(1.0, 0.95, 0.7))
    pu = A.gladko(A.okno(t, t_s + 0.1, T - 0.4))
    na = A.gladko(A.okno(t, t_w - 0.35, t_w - 0.02)) * (1 - pu)
    szk = _prezes(st, t, drga, 0.0, przod=W.dosieg(W.mix((X_YA + 52, 598), (452, 522 + drga + 4 * A.puls(t, t_w + 0.1, 0.08, 0.05, 0.12) + 3 * A.puls(t, t_w + 0.6, 0.08, 0.05, 0.12)), na)), mina=[(0.0, "neutral"), (t_w - 0.1, "strach"), (t_w + 0.4, "zdziwienie"), (t_s + 0.5, "neutral")],
                  kiwa=A.tor(t, (0, 0), (t_w - 0.1, 8), (t_w + 0.36, 8), (t_w + 0.5, -6), (t_s, -4), (t_s + 0.5, 0), (T, 5)))
    kr = rece_na_kierownicy()
    gada = t > t_s
    szy = _kierowca(st, t, drga, przod=A.siega(lambda s: (s["x"] + 58, s["punkt"](180, 140)[1] - 6 * math.sin(t * 9)), t, t_s - 0.12, t_s + 0.12, kat0=80) if t > t_s - 0.12 else kr["przod"], tyl=kr["tyl"], mina=[(0.0, "neutral"), (t_s - 0.2, "radosc")], mowi=[(t_s, T)], kiwa=A.tor(t, (0, -2), (t_s - 0.1, -2), (t_s + 0.1, -7)) + 3 * math.sin(t * 8) * gada)
    czapka_na_glowie(st, t, szy, rot=-4)
    if gada:
        hx, hy = szy["przod"]["dlon"]
        W.rzecz(st, t, "palec", W.arkusz(12, 34, [(KL.R(2, 2, 10, 34), LALKI["yokoi_garnitur"]["skora"], dict(edge=1))], 6743), hx + 2, hy - 4, 24, szy["p"], anchor=(0.5, 1.0), rot=4, z=0.075)
    W.rzecz(st, t, "kierownica", kierownica(), 884, 640 + drga, 136, W.P_LALKI + 0.004, anchor=(0.4, 1.0), rot=3 * math.sin(t * 5))
    W.swiatlo(st, w, t, dim=1.02, extra=(1.04, 1.0, 0.96))
