"""Miejsce: pracownia konstruktora w Kioto (PLAN_MIEJSC: konstruktor; 1969, 1979, 1982, 1989).

Znak rozpoznawczy: zielone płytki na hakach i schematy na żółtej taśmie. Paleta: zieleń płytek, żółć taśmy, biel schematów;
1989 — szarości i jeden błysk metalu. Yokoi pracuje za stołem, twarzą do nas; na półce stoi jego stara oliwiarka.
Ujęcia: reka_milosc (D: miernik LOVE), auto_pomysl (D: kalkulator → dwa klawisze), kz_kieszen (PP: drążek w kieszeni),
kz_krzyz (D: płaski krzyżak i wianek padów), gb_czesci (D: szuflada OLD PARTS), gb_motto (Z: płytka w doniczce).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "konstruktor"
ZIEL, ZOLTA, BIEL, STOL = (62, 142, 96), (244, 200, 72), (240, 238, 226), (176, 148, 112)
Y_BLAT = 566
X_YO = 600


@KL.klocek
def sciana_(seed=6901):
    """Ściana pracowni (2000 × 700): kremowozielony tynk, listwa z hakami, płytki drukowane, schematy na żółtej taśmie."""
    im = KL.sklej(2000, 700, [(KL.R(0, 0, 2000, 700), (196, 208, 186), dict(cien=0, kind="gladki")), (KL.R(0, 560, 2000, 700), (128, 152, 134), dict(edge=2)), (KL.R(0, 552, 2000, 566), (96, 118, 104), dict(edge=1))], seed)
    return im


@KL.klocek
def schemat(i=0, w=180, h=130, seed=6903):
    """Schemat na białej kartce, przyklejony żółtą taśmą (linie i symbole, bez napisów)."""
    im = KL.sklej(w, h, [(KL.R(4, 8, w - 4, h - 2), BIEL, dict(edge=2, kind="gladki")), (KL.P([(w * 0.4, 0), (w * 0.62, 2), (w * 0.6, 18), (w * 0.38, 16)]), ZOLTA, dict(edge=1))], seed + i)

    def rys(d):
        import random
        r = random.Random(seed + i)
        k = ((58, 96, 140), (60, 120, 90), (150, 70, 60))[i % 3] + (230,)
        for j in range(4):
            y = 34 + (h - 54) * j / 3.2
            x0, x1 = 16, w - 16
            m = r.uniform(0.3, 0.7) * w
            d.line([(x0, y), (m - 12, y)], fill=k, width=3)
            d.line([(m + 12, y), (x1, y)], fill=k, width=3)
            if (i + j) % 3 == 0:
                d.rectangle([m - 12, y - 7, m + 12, y + 7], outline=k, width=3)
            elif (i + j) % 3 == 1:
                d.line([(m - 5, y - 9), (m - 5, y + 9)], fill=k, width=3)
                d.line([(m + 5, y - 9), (m + 5, y + 9)], fill=k, width=3)
            else:
                d.ellipse([m - 10, y - 10, m + 10, y + 10], outline=k, width=3)
            d.line([((x0, x1)[j % 2], y), ((x0, x1)[j % 2], min(h - 12, y + (h - 54) / 3.2))], fill=k, width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def plytka(i=0, w=120, h=84, seed=6911):
    """Zielona płytka drukowana ze ścieżkami i układami (bez napisów)."""
    k = KL.sh(ZIEL, (1.0, 0.86, 1.14)[i % 3])
    parts = [(KL.R(2, 2, w - 2, h - 2), k, dict(edge=2))]
    import random
    r = random.Random(seed + i)
    for j in range(3):
        x, y = r.uniform(12, w - 44), r.uniform(12, h - 28)
        parts.append((KL.R(x, y, x + 32, y + 14), (44, 46, 52), dict(edge=1)))
    for j in range(3):
        parts.append((KL.E(r.uniform(12, w - 12), r.uniform(12, h - 12), 5, 5), ((214, 90, 60), (240, 196, 80), (90, 130, 190))[j], dict(edge=1)))
    im = KL.sklej(w, h, parts, seed + i)

    def rys(d):
        for j in range(6):
            y = 10 + (h - 20) * j / 5
            m = r.uniform(0.3, 0.7) * w
            d.line([(8, y), (m, y), (m + 10, y + 8), (w - 8, y + 8)], fill=(214, 196, 110, 150), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def linoleum(seed=6915):
    im = KL.sklej(2000, 130, [(KL.R(0, 0, 2000, 130), (150, 140, 118), dict(edge=2, cien=0))], seed)
    return KL.warstwa(im, lambda d: [d.line([(x, 0), (1000 + (x - 1000) * 1.5, 130)], fill=(120, 110, 92, 160), width=3) for x in range(-400, 2400, 110)])


@KL.klocek
def stol(seed=6917):
    """Stół konstruktora od frontu (900 × 150): jasny blat, dwie szuflady z gałkami."""
    k = STOL
    return KL.sklej(900, 150, [(KL.R(40, 20, 860, 104), KL.sh(k, 0.82), dict(edge=2, shade=0.1)), (KL.R(60, 32, 400, 94), KL.sh(k, 0.95), dict(edge=2)), (KL.R(500, 32, 840, 94), KL.sh(k, 0.95), dict(edge=2)), (KL.E(230, 62, 9, 9), (206, 176, 96), dict(edge=1)), (KL.E(670, 62, 9, 9), (206, 176, 96), dict(edge=1)),
                               (KL.R(46, 100, 76, 150), KL.sh(k, 0.7), dict(edge=1)), (KL.R(824, 100, 854, 150), KL.sh(k, 0.7), dict(edge=1)), (KL.R(0, 0, 900, 24), KL.sh(k, 1.16), dict(edge=2))], seed)


@KL.klocek
def polka_(seed=6919):
    return KL.sklej(300, 26, [(KL.R(0, 0, 300, 16), (142, 104, 70), dict(edge=2)), (KL.P([(30, 14), (50, 14), (34, 26)]), (120, 86, 58), dict(edge=1)), (KL.P([(250, 14), (270, 14), (266, 26)]), (120, 86, 58), dict(edge=1))], seed)


def scena(st, w, t, rok=1979, stol_="przod"):
    """rok zmienia rzeczy na ścianie i światło; stol_: „przod” (Yokoi za stołem) albo „tyl” (Yokoi przed stołem)."""
    sz = rok >= 1989
    ton = (0.80, 0.84, 0.90) if sz else (1.0, 1.0, 1.0)
    st.put(KL.spr("ściana pracowni", sciana_(), rim=0, crop=False, pad=0), 640, W.POD_Y + 6, W.P_SC, w=2100, anchor=(0.5, 1.0), shadow=None, tint=(0.74, 0.78, 0.86) if sz else None)
    st.put(KL.spr("linoleum", linoleum(), rim=0, crop=False, pad=0), 640, W.POD_Y, W.P_SC + 0.004, w=2100, anchor=(0.5, 0.0), shadow=None, tint=ton)
    W.deko(st, "listwa z hakami", W.arkusz(620, 16, [(KL.R(0, 2, 620, 14), (142, 104, 70), dict(edge=2))] + [(KL.E(40 + 90 * i, 9, 4, 4), (220, 190, 100)) for i in range(7)], 6921), 330, 196, w=620, p=W.P_SC + 0.01, napisy=False)
    for i in range(5 if rok != 1969 else 2):  # płytki na hakach
        x = 86 + 108 * i
        W.deko(st, f"płytka na haku {i}", plytka(i, 92, 70 + 14 * (i % 2)), x + 8, 212, h=70 + 14 * (i % 2), p=W.P_SC + 0.012, napisy=False, rot=1.4 * math.sin(i * 2 + t * 0.8), tint=ton)
    if rok == 1969:
        for i, k in enumerate(((206, 70, 56), (240, 190, 70), (70, 110, 160))):
            W.deko(st, f"zwój drutu {i}", W.arkusz(70, 70, [(KL.E(35, 35, 32, 32), k, dict(edge=2)), (KL.E(35, 35, 22, 22), KL.sh(k, 1.25), dict(edge=1)), (KL.E(35, 35, 11, 11), (196, 208, 186), dict(edge=1))], 6923 + i), 330 + 90 * i, 212, h=62, p=W.P_SC + 0.012, napisy=False)
    for i, (x, y, h) in enumerate(((760, 120, 118), (930, 96, 134), (1096, 176, 110), (820, 262, 100), (250, 330, 104), (420, 318, 112))[: 4 if rok == 1969 else 6]):
        W.deko(st, f"schemat {i}", schemat(i), x, y, h=h, p=W.P_SC + 0.011, napisy=False, rot=(-3, 2, 4, -2, 3, -4)[i], tint=ton)
    # półka z oliwiarką
    W.deko(st, "półka", polka_(), 1130, 384, w=260, p=W.P_SC + 0.014, napisy=False, tint=ton)
    st.put(KL.spr("oliwiarka na półce", W.oliwiarka()), 1070, 386, W.P_SC + 0.016, h=48, anchor=(0.5, 1.0), tint=ton)
    st.put(KL.spr("pudełko na półce", W.arkusz(90, 60, [(KL.R(2, 8, 88, 58), (190, 90, 66), dict(edge=2)), (KL.R(0, 2, 90, 14), (214, 116, 84), dict(edge=1))], 6927)), 1160, 386, W.P_SC + 0.016, h=48, anchor=(0.5, 1.0), tint=ton)
    if stol_ in ("tyl", "bok"):  # „bok”: stół odsunięty w prawo, Yokoi stoi na wolnej podłodze
        W.rzecz(st, t, "stół", stol(), 640 if stol_ == "tyl" else 1230, 690, 150, W.P_LALKI - 0.03)
    else:
        K.uk(st, t).put("stół", KL.spr("stół", stol()), 640, Y_BLAT - 4, W.P_PRZOD, "rzecz", w=860, anchor=(0.5, 0.0), tint=ton if sz else None, shadow=(4, 6, 8, 0.4))
        st.put(KL.spr("lampka stołowa", KL.lampka(150, (236, 180, 60) if not sz else (120, 126, 134), seed=6929)), 984, Y_BLAT + 5, W.P_PRZOD + 0.002, h=128, anchor=(0.5, 1.0))
        st.put(W.J.glow(), 984, 500, W.P_PRZOD + 0.003, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.24, shadow=None, tint=(1.0, 0.86, 0.56) if not sz else (0.9, 0.96, 1.0))
    W.rampa(st)


def yo(st, t, x=X_YO, key="yokoi_koszula", **kw):
    return K.lalka(st, t, "yokoi", key, x, h=312, flip=kw.pop("flip", 1.0), wejscie=False, **kw)


# ---------- 1969: miernik LOVE ----------

@KL.klocek
def miernik(seed=6931):
    """Miernik LOVE (arkusz 300 × 180): różowe pudełko z tarczą; wskazówkę kładzie ujęcie."""
    im = KL.sklej(300, 180, [(KL.M(KL.R(14, 2, 286, 178), KL.R(2, 14, 298, 166)), (226, 108, 112), dict(edge=3, shade=0.12)), (KL.M(KL.R(34, 18, 266, 122), KL.R(26, 26, 274, 114)), (252, 246, 228), dict(edge=2, kind="gladki")), (KL.E(40, 150, 11, 11), (212, 216, 222), dict(edge=1)), (KL.E(260, 150, 11, 11), (212, 216, 222), dict(edge=1))], seed)

    def rys(d):
        for i in range(13):
            a = math.radians(-60 + 10 * i)
            r0, r1 = 66, 80 if i % 3 == 0 else 75
            d.line([(150 + r0 * math.sin(a), 118 - r0 * math.cos(a)), (150 + r1 * math.sin(a), 118 - r1 * math.cos(a))], fill=(206, 50, 50, 255) if i > 9 else (60, 60, 66, 255), width=4)
        KL.napis(d, (150, 148), "LOVE", 36, (255, 246, 230), waga=900)
        d.polygon([(214, 44), (222, 36), (230, 44), (238, 36), (246, 44), (230, 64)], fill=(214, 50, 56, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def wskazowka(seed=6933):
    return KL.sklej(12, 90, [(KL.P([(6, 0), (9, 84), (3, 84)]), (40, 40, 46), dict(edge=0)), (KL.E(6, 84, 6, 6), (40, 40, 46))], seed)


@KL.klocek
def rumieniec(seed=6935):
    """Rumieniec: miękka plamka bez krawędzi (wycięty krążek wyglądał jak czerwona kulka przyklejona do brody)."""
    from PIL import Image, ImageDraw, ImageFilter
    m = Image.new("L", (60, 40), 0)
    ImageDraw.Draw(m).ellipse([14, 11, 46, 29], fill=220)
    im = Image.new("RGBA", (60, 40), (232, 96, 84, 0))
    im.putalpha(m.filter(ImageFilter.GaussianBlur(4)))
    return im


def s_reka_milosc(st, w, t, T):
    """D, najazd, 1969: para (głowy i barki w kadrze) trzyma się za ręce i ściska dwie kulki miernika, wskazówka LOVE drży; na „meter” stoi
    w połowie; na „measured love” Yokoi za ich plecami dyskretnie dmucha w druty; na „their hands” wskazówka wali w koniec skali, a para
    czerwieni się równo."""
    t_m, t_l, t_h = sl("reka_milosc", "meter"), sl("reka_milosc", "measured"), sl("reka_milosc", "their")
    A.kadr(st, t, T, "PB", na=A.tor(t, (0.0, (640, 510)), (t_m, (640, 496)), (t_l, (640, 478)), (t_h + 0.1, (640, 490)), (T, (640, 486))), ruch_="stoi", seed=700, wejscie=(0, 40, 0.8), wstrzas=[(t_h + 0.1, 6)])
    W.zbliz(st, A.tor(t, (0.0, 1.42), (t_m, 1.56), (t_l, 1.42), (t_h, 1.54), (T, 1.66)))
    scena(st, w, t, 1969)
    XL, XR, M = 504, 784, (640, Y_BLAT + 6)
    PK = W.P_PRZOD + 0.006
    W.rzecz(st, t, "miernik", miernik(), M[0], M[1], 92, PK)
    u = K.uk(st, t)
    u.napis("miernik", (0.34, 0.70, 0.66, 0.94), "LOVE", oprocz=())
    kat = A.tor(t, (0.0, -52), (0.5, -30), (t_m, 0), (t_l + 0.15, 2), (t_h - 0.08, 14), (t_h + 0.08, 58), (T, 57)) + (3.5 * math.sin(t * 23) if t < t_h else 2.0 * math.sin(t * 40)) * (1 if t < t_h + 0.1 else 0.7) 
    k = 92 / 180
    st.put(KL.spr("wskazówka", wskazowka()), M[0], M[1] - 92 + 118 * k, PK + 0.001, h=86 * k, anchor=(0.5, 0.93), rot=min(60, kat), shadow=(1, 2, 2, 0.3))
    # Yokoi z tyłu, między głowami: podsłuchuje, potem schyla się do drutów na wierzchu miernika, przykłada dłoń do ust i dmucha
    u.rzedy["z tyłu"] = W.P_LALKI - 0.02
    sch = A.gladko(A.okno(t, t_l - 0.45, t_l - 0.05)) * (1 - A.gladko(A.okno(t, t_h + 0.1, t_h + 0.4)))
    dm = [A.puls(t, t_l + 0.02 + 0.5 * i, 0.08, 0.26, 0.1) for i in range(3)]  # trzy dmuchnięcia, do samego „hands”
    dmu = max(dm)
    ust = lambda s: (s.get("punkt_g") or s["punkt"])(196, 172)  # noqa: E731
    szy = K.lalka(st, t, "yokoi", "yokoi_koszula", 622 - 30 * sch, h=318, y=688 + 4 * sch, rzad="z tyłu", flip=1.0, wejscie=False, przod=(lambda s: W.dosieg(W.mix(s["punkt"](216, 330), (ust(s)[0] + 4, ust(s)[1] + 16), sch))(s)), tyl=6,
                  kiwa=A.tor(t, (0, 0), (t_m, 3), (t_l - 0.45, 3), (t_l, 17), (t_h, 17), (t_h + 0.3, -6)) - 6 * dmu, lean=9 * sch + 3 * dmu, mina=[(0.0, "neutral"), (t_l - 0.1, "zdziwienie"), (t_h + 0.1, "radosc")])
    ux, uy = ust(szy)
    for i, (dx, kol) in enumerate(((-26, (206, 60, 50)), (-6, (236, 186, 60)), (16, (64, 118, 180)))):  # druty sterczące z miernika kładą się od podmuchu
        w_ = 34 * dmu + 4 * math.sin(t * 34 + i) * (0.3 + dmu)
        pts = [(M[0] + 40 + dx + w_ * (q / 8) ** 2, M[1] - 88 - 62 * q / 8 + 14 * dmu * (q / 8) ** 2) for q in range(9)]
        st.line(pts, PK - 0.0004, width=3.2, color=kol, alpha=1.0)
        st.put(KL.spr("końcówka drutu", W.arkusz(14, 14, [(KL.E(7, 7, 6, 6), (214, 176, 96), dict(edge=1))], 6938)), pts[-1][0], pts[-1][1], PK - 0.0003, h=8, anchor=(0.5, 0.5), shadow=None)
    for b in range(3):
        for i in range(5):  # podmuch: obłoczki lecą od ust na druty
            q = (t - t_l - 0.04 - 0.5 * b - 0.05 * i) / 0.34
            if 0 < q < 1:
                st.put(KL.spr("obłok dmuchnięcia", W.obloczek(seed=51 + i % 3)), ux + 12 + 74 * q, uy + 2 + (2 + 13 * (i % 3)) * q, PK - 0.0002, h=12 + 20 * q, anchor=(0.5, 0.5), alpha=0.95 * (1 - q) ** 0.6, shadow=None)
    cz = A.gladko(A.okno(t, t_h + 0.12, t_h + 0.5))
    rece = (640, 494)  # splecione dłonie za miernikiem
    dr = 2.0 * math.sin(t * 13) * (1 + 1.5 * (t > t_h))
    for n, key, x, fl in (("chłopak", "chlopak", XL, 1.0), ("dziewczyna", "dziewczyna", XR, -1.0)):
        kulka = (x + 34 * fl, 556 + 0.3 * dr)
        szk = K.lalka(st, t, n, key, x, h=312, flip=fl, wejscie=False, przod=W.dosieg((rece[0] - 6 * fl, rece[1] + dr * 0.5)), tyl=W.dosieg(kulka, "tyl"), lean=A.tor(t, (0, 2), (t_h, 3), (t_h + 0.15, -3), (T, 2)), kiwa=A.tor(t, (0, 9), (t_l, 11), (t_h, 11), (t_h + 0.15, -4), (t_h + 0.7, 7), (T, 7)),
                      mina=[(0.0, "neutral"), (t_m, "radosc"), (t_h + 0.08, "zdziwienie"), (t_h + 0.6, "radosc")])
        kx, ky = szk["tyl"]["dlon"]
        W.rzecz(st, t, f"kulka {n}", W.arkusz(30, 30, [(KL.E(15, 15, 13, 13), (214, 218, 224), dict(edge=1, shade=0.3))], 6937), kx, ky, 20, PK + 0.002, anchor=(0.5, 0.5))
        W.kabel(st, [(kx, ky), (kx + 14 * fl, Y_BLAT - 2), (M[0] - 54 * fl, M[1] - 16)], PK + 0.001, width=2.4, color=(196, 60, 52), zwis=6)
        if cz > 0:
            pt = szk.get("punkt_g") or szk["punkt"]
            for ux_, w_ in ((143, 25), (181, 17)):  # policzki: pod oczami, nie przy brodzie
                gx, gy = pt(ux_, 147)
                st.put(KL.spr("rumieniec", rumieniec(), rim=0), gx, gy, szk["p"] + 0.0025, w=w_, rot=szk["rot"], anchor=(0.5, 0.5), alpha=0.62 * cz, shadow=None, z=0.09)
    if t > t_h + 0.06:
        W.SW.iskry(st, t, t_h + 0.08, M[0] + 40, M[1] - 78, p=PK + 0.004, seed=701, col=(1.0, 0.5, 0.45))
        for i in range(5):  # papierowe serduszka
            q = (t - t_h - 0.15 - 0.09 * i) / 1.3
            if 0 < q < 1:
                st.put(KL.spr("serduszko", W.arkusz(40, 36, [(KL.P([(20, 34), (3, 14), (5, 5), (13, 2), (20, 9), (27, 2), (35, 5), (37, 14)]), (220, 56, 62), dict(edge=1))], 6939)), M[0] + (-76, 70, 96, -64, 84)[i] + 8 * math.sin(q * 6 + i), 476 - 120 * q, PK + 0.003, h=17, anchor=(0.5, 0.5), rot=14 * math.sin(q * 7 + i), alpha=min(1, 3 * (1 - q)))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.0, 0.94))


# ---------- 1979: z kalkulatora zostają dwa klawisze ----------

@KL.klocek
def kalkulator(seed=6941):
    """Kalkulator bez klawiszy (arkusz 200 × 280): zielonkawy ekran, ciemne gniazda."""
    parts = [(KL.M(KL.R(12, 2, 188, 278), KL.R(2, 12, 198, 268)), (212, 208, 192), dict(edge=3, shade=0.12)), (KL.R(20, 20, 180, 78), (70, 74, 78), dict(edge=2)), (KL.R(28, 28, 172, 70), (164, 180, 150), dict(edge=1, kind="gladki"))]
    for i in range(12):
        x, y = _gniazdo(i)
        parts.append((KL.R(x - 20, y - 16, x + 20, y + 16), (92, 90, 88), dict(cien=0.3)))
    im = KL.sklej(200, 280, parts, seed)
    return KL.warstwa(im, lambda d: [d.rectangle([128 - 18 * i, 38, 138 - 18 * i, 60], fill=(56, 62, 54, 230)) for i in range(4)])


def _gniazdo(i):
    return 42 + 58 * (i % 3), 106 + 44 * (i // 3)


@KL.klocek
def klawisz(z, kolor=(246, 242, 228), seed=6943):
    im = KL.sklej(46, 38, [(KL.R(2, 2, 44, 36), kolor, dict(edge=2, shade=0.12))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (23, 19), z, 26, (50, 50, 56), waga=900)) if z else im


@KL.klocek
def srubokret(seed=6945):
    return KL.sklej(120, 24, [(KL.R(48, 9, 112, 15), (200, 204, 210), dict(edge=1)), (KL.P([(108, 7), (120, 10), (120, 14), (108, 17)]), (180, 184, 190), dict(edge=1)), (KL.M(KL.R(4, 4, 50, 20), KL.E(6, 12, 5, 8)), (214, 70, 54), dict(edge=2))], seed)


def s_auto_pomysl(st, w, t, T):
    """D, najazd: Yokoi za stołem (głowa i barki w kadrze) podważa śrubokrętem klawisz kalkulatora; na „a game” klawisze z cyframi odskakują,
    zostają dwa; na „hide” zamyka płytkę w dłoniach; na „his hands” spomiędzy palców bije światło."""
    t_g, t_h, t_r = sl("auto_pomysl", "a", 1) + 0.02, sl("auto_pomysl", "hide"), sl("auto_pomysl", "his")
    A.kadr(st, t, T, "D", na=A.tor(t, (0.0, (640, 512)), (t_g, (638, 500)), (t_h, (632, 496)), (T, (628, 488))), ruch_="stoi", seed=702, wejscie=(-30, 30, 0.7), wstrzas=[(t_g, 8)])
    W.zbliz(st, A.tor(t, (0.0, 1.2), (t_g - 0.1, 1.3), (t_g + 0.15, 1.08), (t_h, 1.2), (T, 1.36)))
    scena(st, w, t, 1979)
    zam = A.gladko(A.okno(t, t_h - 0.1, t_h + 0.32))
    sw = A.gladko(A.okno(t, t_r - 0.05, t_r + 0.25)) * (0.88 + 0.12 * math.sin(t * 11))
    C = (656, 543 - 14 * zam)
    H = 122 * (1 - 0.46 * zam)
    k = H / 280
    PK = W.P_PRZOD + 0.012
    rot = A.tor(t, (0.0, -4), (t_g, -4), (t_g + 0.1, 3), (t_g + 0.4, 0)) + 1.2 * math.sin(t * 17) * (t < t_g) - 90 * zam
    ra = math.radians(rot)
    if zam < 0.98:
        W.rzecz(st, t, "kalkulator", kalkulator(), C[0], C[1], H, PK, anchor=(0.5, 0.5), rot=rot)
    na = lambda x, y: (C[0] + ((x - 100) * math.cos(ra) + (y - 140) * math.sin(ra)) * k, C[1] + ((y - 140) * math.cos(ra) - (x - 100) * math.sin(ra)) * k)  # noqa: E731
    u = K.uk(st, t)
    for i in range(12):
        z = "7894561230+="[i]
        zost = i in (4, 10)  # środkowy z góry i środkowy z dołu: po obrocie płytki będą po lewej i po prawej
        gx, gy = na(*_gniazdo(i))
        img = klawisz("" if zost else z, (214, 72, 56) if zost else (246, 242, 228))
        if zost or t < t_g + 0.015 * i:
            podw = (i == 0) * (t < t_g) * (5 + 3 * math.sin(t * 15))
            if zam < 0.98:
                st.put(KL.spr(f"klawisz {z}", img, rim=0), gx, gy - podw, PK + 0.001, h=38 * k * (1 + 0.25 * A.puls(t, t_g + 0.35, 0.1, 0.1, 0.25) * zost), anchor=(0.5, 0.5), rot=rot + (12 if podw else 0), shadow=(1, 2, 3, 0.4))
        else:
            s = t - t_g - 0.015 * i
            vx = -210 + 420 * ((i * 5) % 12) / 11
            vy = -330 - 70 * (i % 4) if abs(vx) > 130 else -150  # nad kalkulatorem jest twarz: środkowe lecą nisko
            x, y = gx + vx * s, gy + vy * s + 620 * s * s
            if y < 760:
                u.put(f"klawisz {i}", KL.spr(f"klawisz {z}", img, rim=0), x, y, PK + 0.012, "rzecz", h=38 * k * (1 + 0.5 * s), anchor=(0.5, 0.5), rot=460 * s * (1 if i % 2 else -1), shadow=(2, 3, 4, 0.3))
    # dłonie: jedna trzyma, druga podważa; potem obie zamykają się na płytce
    if t < t_g + 0.35:
        ps = (C[0] - 34 + 4 * math.sin(t * 15), C[1] - 42 + 3 * math.sin(t * 15))
        przod, tyl = (ps[0] + 58, ps[1] + 34), (C[0] - 46, C[1] + 30)
    else:
        q = A.gladko(A.okno(t, t_g + 0.35, t_g + 0.8))
        przod = W.mix(W.mix((C[0] + 24, C[1] - 8), (C[0] + 48, C[1] + 20), q), (C[0] + 17, C[1] + 2), zam)
        tyl = W.mix((C[0] - 46, C[1] + 30), (C[0] - 17, C[1] + 4), zam)
    szk = yo(st, t, 612, przod=W.dosieg(przod), tyl=W.dosieg(tyl, "tyl"), lean=A.tor(t, (0, 6), (t_g, 7), (t_g + 0.12, -3), (t_h, 4), (T, 5)), kiwa=A.tor(t, (0, 14), (t_g - 0.1, 15), (t_g + 0.1, -8), (t_g + 0.6, 4), (t_h, 12), (T, 13)),
             mina=[(0.0, "neutral"), (t_g + 0.02, "zdziwienie"), (t_h - 0.2, "neutral"), (t_r, "radosc")])
    if t < t_g + 0.35:
        dx, dy = szk["przod"]["dlon"]
        W.rzecz(st, t, "śrubokręt", srubokret(), dx, dy, 13, PK + 0.004, anchor=(0.2, 0.5), rot=-150 if False else 28 + 180, sx=1.0, z=0.09)
    if zam > 0.4:  # stulone dłonie przed płytką: mniejsze, każda na końcu własnego rękawa
        a_ = A.gladko(A.okno(zam, 0.4, 0.8))
        for s, rk in ((1, "przod"), (-1, "tyl")):
            (dx, dy), (ex, ey) = szk[rk]["dlon"], szk[rk]["lokiec"]
            dx, dy = dx - 3 * s, dy + 2
            th = math.degrees(math.atan2(-(ex - dx), ey - dy))  # nadgarstek celuje w łokieć
            dl_ = math.hypot(ex - dx, ey - dy)
            rek = W.arkusz(40, 90, [(KL.P([(3, 0), (37, 0), (32, 90), (8, 90)]), (236, 232, 220), dict(edge=2, shade=0.14))], 6948)
            st.put(KL.spr("rękaw", rek, rim=1), ex, ey, PK + 0.0050 + 0.0002 * s, h=max(20, dl_ - 12), anchor=(0.5, 0.0), rot=th + 180, sx=0.9, alpha=a_, shadow=(1, 2, 3, 0.35))
            st.put(KL.spr("stulona dłoń", dlon(), rim=1), dx, dy, PK + 0.0053 + 0.0001 * s, h=38, anchor=(0.5, 0.42), sx=float(s), rot=th, alpha=a_, shadow=(1, 2, 3, 0.35))
    if sw > 0.01:
        for i in range(7):
            a = -150 + 50 * i + 5 * math.sin(t * 2 + i)
            st.put(KL.spr("promień", KL.snop(90, 340, (255, 232, 160), gora=0.05)), C[0], C[1], PK + 0.0055, w=54, anchor=(0.5, 0.0), rot=a, mode="add", alpha=0.62 * sw, shadow=None)
        st.put(W.J.glow(), C[0], C[1], PK + 0.0056, w=360, anchor=(0.5, 0.5), mode="add", alpha=0.7 * sw, shadow=None, tint=(1.0, 0.88, 0.56))
        gx, gy = (szk.get("punkt_g") or szk["punkt"])(166, 160)
        st.put(W.J.glow(), gx, gy, szk["p"] + 0.003, w=190, anchor=(0.5, 0.5), mode="add", alpha=0.42 * sw, shadow=None, tint=(1.0, 0.86, 0.5), z=0.09)
    W.swiatlo(st, w, t, dim=1.0 - 0.3 * sw, extra=(1.03, 1.0, 0.94))


@KL.klocek
def dlon(seed=6947):
    """Stulona dłoń z palcami i mankietem (arkusz 70 × 84)."""
    sk = (228, 186, 152)
    parts = [(KL.P([(22, 78), (8, 48), (14, 22), (44, 18), (60, 40), (52, 78)]), sk, dict(edge=2))]
    for i in range(4):
        parts.append((KL.M(KL.R(12 + 11 * i, 6 + 3 * abs(i - 1), 21 + 11 * i, 44), KL.E(16.5 + 11 * i, 7 + 3 * abs(i - 1), 4.5, 5)), KL.sh(sk, 1.0 - 0.03 * i), dict(edge=1, cien=0.35)))
    parts.append((KL.R(16, 68, 58, 84), (240, 236, 224), dict(edge=2)))
    return KL.sklej(70, 84, parts, seed)


# ---------- 1982: drążek nie mieści się w kieszeni ----------

@KL.klocek
def drazek(wys=1.0, seed=6951):
    """Drążek z czerwoną gałką (arkusz 60 × 130); wys 0..1 — ile wystaje z płytki."""
    h = 26 + 96 * wys
    g = 130 - h
    return KL.sklej(60, 130, [(KL.R(24, g + 14, 36, 128), (60, 62, 70), dict(edge=1)), (KL.E(30, 120, 24, 9), (44, 46, 54), dict(edge=1)), (KL.E(30, g + 16, 16, 15), (212, 52, 46), dict(edge=2, shade=0.2))], seed)


@KL.klocek
def krzyzak(jasny=False, seed=6953):
    """Płaski krzyżak (arkusz 80 × 80), bez znaków."""
    k = (255, 214, 96) if jasny else (52, 54, 62)
    return KL.sklej(80, 80, [(KL.M(KL.R(28, 4, 52, 76), KL.R(4, 28, 76, 52)), k, dict(edge=2, shade=0.1)), (KL.E(40, 40, 7, 7), KL.sh(k, 0.75), dict(cien=0.2))], seed)


def s_kz_kieszen(st, w, t, T):
    """PP, najazd, 1982: Yokoi na wolnej podłodze wpycha do kieszeni na biodrze płytkę; wielki drążek od razu sterczy w bok jak klamka;
    na „smaller problem” poklepuje kieszeń, a drążek się kiwa; na „joystick” cofa się i siada na taborecie, drążek dźga go w brzuch;
    na „pocket” wyskakuje w górę i trzyma płytkę przed nosem z pretensją w oczach."""
    from warsztat import taboret
    t_s, t_j, t_p = sl("kz_kieszen", "smaller"), sl("kz_kieszen", "joystick"), sl("kz_kieszen", "pocket")
    XT = 520  # taboret stoi obok, z lewej
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (664, 520)), (t_s, (668, 524)), (t_j - 0.2, (600, 500)), (t_p - 0.1, (590, 510)), (t_p + 0.2, (580, 440)), (T, (640, 440))), ruch_="stoi", seed=704, wejscie=(-60, 0, 0.7), wstrzas=[(t_j + 0.24, 5), (t_p + 0.03, 9)])
    W.zbliz(st, A.tor(t, (0.0, 1.5), (t_s, 1.72), (t_j - 0.25, 1.22), (t_p - 0.1, 1.42), (t_p + 0.2, 1.1), (T, 1.36)))
    scena(st, w, t, 1982, stol_="bok")
    W.rzecz(st, t, "taboret", taboret(), XT, W.STOPY + 2, 112, W.P_LALKI - 0.006)
    x = A.tor(t, (0.0, 634), (t_j - 0.45, 634), (t_j + 0.02, XT + 6), (t_p + 0.12, XT + 6), (t_p + 0.42, XT + 96))
    siada = A.gladko(A.okno(t, t_j - 0.02, t_j + 0.26)) * (1 - A.okno(t, t_p + 0.26, t_p + 0.4))  # podskakuje na siedząco, ląduje na nogach obok
    ys = W.y_siedzi("yokoi_koszula", 312, W.STOPY - 106)
    skok = 92 * math.sin(math.pi * A.okno(t, t_p, t_p + 0.46)) + 16 * math.sin(math.pi * A.okno(t, t_p + 0.5, t_p + 0.74))
    sie = siada > 0.5
    wyj = A.gladko(A.okno(t, t_p + 0.06, t_p + 0.36))
    pch = abs(math.sin(t * 7.0)) * (t < 1.25)  # wpycha
    U, V = 206, 424  # kieszeń na biodrze
    kies = lambda s: s["punkt"](U, V)  # noqa: E731
    klep = sum(A.puls(t, t_s + 0.32 * i, 0.08, 0.02, 0.12) for i in range(3))
    kiwa = 9 * klep * math.sin(t * 30) + 4 * pch
    przed = lambda s: (s["x"] + 84, s["punkt"](180, 186)[1])  # noqa: E731
    na_k = lambda s: (kies(s)[0] + (8 if t < 1.25 else 2) + 16 * (1 - klep) * (t > 1.25), kies(s)[1] - 20 + 10 * pch - 16 * (1 - klep) * (t > 1.25))  # noqa: E731
    przod = lambda s: W.mix(na_k(s), przed(s), wyj)  # noqa: E731
    szk = yo(st, t, x, key="yokoi_koszula", y=W.STOPY + (ys - W.STOPY) * siada, siedzi=sie, lift=skok, hop=5 if t_j - 0.45 < t < t_j else 0, przod=W.dosieg(przod), tyl=A.tor(t, (0, -14), (t_j, -10), (t_j + 0.3, -26), (t_p, -26), (t_p + 0.1, -120), (t_p + 0.6, -24)), lean=A.tor(t, (0, 5), (1.2, 5), (t_s, 0), (t_j - 0.3, -3), (t_j + 0.24, 3), (t_j + 0.4, -7), (t_p, -2), (t_p + 0.2, 0)) + 2 * pch,
             mina=[(0.0, "zlosc"), (1.3, "radosc"), (t_j + 0.24, "strach"), (t_j + 1.1, "neutral"), (t_p, "placz"), (t_p + 0.45, "zlosc")], kiwa=A.tor(t, (0, 16), (1.2, 16), (t_s, 6), (t_j + 0.2, 0), (t_j + 0.34, -12), (t_j + 1.0, 14), (t_p, -10), (t_p + 0.5, 6)))
    if sie:
        W.nogi_bokiem(st, t, "yokoi", szk, "yokoi_koszula", W.STOPY - skok, dl=84)
    kx, ky = szk["punkt"](U, V)
    if wyj < 0.02:
        px, py, r = kx + 4, ky + 4 - 12 * (1 - pch) * (t < 1.25), 14 + szk["rot"] - 22 * sie
        z = 0.03
    else:
        d = szk["przod"]["dlon"]
        px, py = d[0] + 8, d[1] + 8
        r, z = -8 + 4 * math.sin(t * 13), 0.09
    W.rzecz(st, t, "płytka z drążkiem", plytka(1, 120, 84), px, py, 58, szk["p"], anchor=(0.5, 0.5), rot=r, z=z)
    dr = (r + 30 if wyj < 0.02 else r + 8) + kiwa - 16 * sie
    W.rzecz(st, t, "drążek", drazek(1.0), px + 10, py - 12, 104, szk["p"], anchor=(0.5, 0.95), rot=dr, z=z + 0.002)
    if wyj < 0.02:  # brzeg kieszeni zasłania dół płytki
        W.rzecz(st, t, "kieszeń", W.arkusz(100, 80, [(KL.P([(4, 8), (96, 2), (92, 64), (72, 78), (22, 78), (8, 62)]), (66, 58, 52), dict(edge=2, shade=0.1)), (KL.P([(4, 8), (96, 2), (96, 12), (5, 18)]), (104, 94, 84), dict(edge=1))], 6955), kx, ky + 4, 44, szk["p"], anchor=(0.5, 0.2), rot=szk["rot"] + 4, z=z + 0.004)
    if t_j + 0.2 < t < t_j + 0.7:  # au: drążek trafił w brzuch
        W.SW.iskry(st, t, t_j + 0.26, kx + 26, ky - 60, p=W.P_LALKI + 0.012, seed=709, col=(1.0, 0.7, 0.4))
    if t > t_p + 0.02:
        W.SW.iskry(st, t, t_p + 0.04, XT + 6, 596, p=W.P_LALKI + 0.01, seed=705, col=(1.0, 0.8, 0.4))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.03, 1.0, 0.94))


@KL.klocek
def mlotek(seed=6957):
    return KL.sklej(130, 70, [(KL.R(4, 28, 96, 42), (176, 122, 70), dict(edge=2)), (KL.M(KL.R(88, 8, 116, 62), KL.R(84, 48, 120, 66)), (150, 156, 166), dict(edge=2, shade=0.15))], seed)


PADY = ((430, 344, 0), (506, 262, 1), (612, 226, 2), (726, 232, 3), (828, 280, 4), (886, 372, 5))


@KL.klocek
def pad(i=0, seed=6961):
    """Kontroler z wymyślonym kształtem, bez znaków firm i bez ich barw: obudowy w kolorach papieru, guziki wszystkie kremowe (cztery kolory
    na szarym albo beżowym padzie czytały się jak prawdziwy sprzęt). Arkusz 170 × 110; krzyżak zawsze po lewej w (46, 48)."""
    k = ((62, 148, 150), (150, 92, 134), (92, 82, 74), (222, 132, 62), (86, 130, 180), (226, 184, 84))[i]
    c = KL.sh(k, 0.6)
    if i == 0:
        parts = [(KL.M(KL.P([(22, 10), (148, 10), (166, 34), (160, 92), (10, 92), (4, 34)])), k, dict(edge=2, shade=0.1)), (KL.E(86, 40, 9, 9), c, dict(edge=1)), (KL.R(70, 64, 102, 72), c)]
    elif i == 1:
        parts = [(KL.M(KL.E(46, 52, 42, 44), KL.E(124, 52, 42, 44), KL.R(46, 16, 124, 84)), k, dict(edge=2, shade=0.1)), (KL.R(76, 40, 96, 48), c)]
    elif i == 2:
        parts = [(KL.M(KL.R(16, 12, 154, 70), KL.P([(4, 40), (50, 40), (34, 106), (8, 100)]), KL.P([(166, 40), (120, 40), (136, 106), (162, 100)])), k, dict(edge=2, shade=0.1)), (KL.E(76, 76, 11, 11), c, dict(edge=1)), (KL.E(98, 60, 0.1, 0.1), c)]
    elif i == 3:
        parts = [(KL.M(KL.R(4, 26, 166, 82), KL.E(20, 54, 16, 28), KL.E(150, 54, 16, 28)), k, dict(edge=2, shade=0.1)), (KL.R(66, 30, 106, 78), (150, 176, 150), dict(edge=1, kind="gladki"))]
    elif i == 4:
        parts = [(KL.M(KL.E(46, 50, 42, 40), KL.E(124, 50, 42, 40), KL.R(50, 14, 120, 66), KL.E(36, 82, 20, 26), KL.E(134, 82, 20, 26)), k, dict(edge=2, shade=0.1)), (KL.E(100, 74, 11, 11), c, dict(edge=1))]
    else:
        parts = [(KL.M(KL.R(14, 10, 156, 74), KL.E(28, 74, 24, 30), KL.E(142, 74, 24, 30)), k, dict(edge=2, shade=0.1)), (KL.R(74, 18, 98, 26), c), (KL.E(80, 76, 11, 11), c, dict(edge=1))]
    for dx, dy in ((0, -14), (14, 0), (0, 14), (-14, 0))[: (3, 4, 2, 2, 4, 3)[i]]:
        parts.append((KL.E(126 + dx, 48 + dy, 7, 7), (248, 238, 212), dict(edge=1)))
    parts.append((KL.M(KL.R(39, 27, 53, 69), KL.R(25, 41, 67, 55)), (44, 46, 54), dict(edge=1)))
    return KL.sklej(170, 110, parts, seed + i)


def s_kz_krzyz(st, w, t, T):
    """D, najazd, ciąg: Yokoi za stołem opuszcza młotek na drążek; na „flattened” drążek chowa się w płytce; na „little cross” zostaje płaski
    krzyżak; na „most controllers” dokoła zjeżdżają na nitkach coraz nowsze pady (bez znaków firm); na „still have one” na każdym zapala się
    taki sam krzyżak."""
    t_f, t_c, t_m, t_s = sl("kz_krzyz", "flattened"), sl("kz_krzyz", "little"), sl("kz_krzyz", "most"), sl("kz_krzyz", "still")
    A.kadr(st, t, T, "PB", na=A.tor(t, (0.0, (640, 480)), (t_f, (650, 500)), (t_c, (652, 520)), (t_m - 0.2, (652, 520)), (t_m + 0.4, (652, 416)), (T, (652, 412))), ruch_="stoi", seed=706, wejscie=(-40, -20, 0.5), wstrzas=[(t_f, 14)])
    W.zbliz(st, A.tor(t, (0.0, 1.3), (t_f, 1.38), (t_c - 0.1, 1.7), (t_m - 0.2, 1.8), (t_m + 0.4, 1.0), (T, 1.0)))
    scena(st, w, t, 1982)
    XP = 684
    PK = W.P_PRZOD + 0.006
    ug = 6 * A.puls(t, t_f, 0.03, 0.02, 0.15)
    W.rzecz(st, t, "płytka z drążkiem", plytka(1, 120, 84), XP, Y_BLAT + 18, 78 - ug, PK)
    cy = Y_BLAT + 18 - 40
    pl = A.okno(t, t_f - 0.01, t_f + 0.05)
    if t < t_f + 0.05:
        wy = round((1 - pl) * 6) / 6
        W.rzecz(st, t, "drążek", drazek(wy), XP, cy + 10, 84, PK + 0.002, anchor=(0.5, 0.95), rot=3 * math.sin(t * 12))
    else:
        ob = A.gladko(A.okno(t, t_f + 0.75, t_c))
        gal = 1 - A.okno(t, t_f + 0.6, t_c - 0.05)
        W.rzecz(st, t, "krzyżak", krzyzak(), XP, cy, 40 * (0.72 + 0.28 * ob) * (1 + 0.25 * A.puls(t, t_c, 0.08, 0.06, 0.2)), PK + 0.002, anchor=(0.5, 0.5))
        if gal > 0:  # spłaszczona gałka odpada w kawałkach
            for i in range(6):
                a = math.radians(60 * i + 20)
                q = 1 - gal
                st.put(KL.spr("okruch gałki", W.arkusz(26, 26, [(KL.P([(3, 6), (22, 3), (24, 20), (8, 24)]), (212, 52, 46), dict(edge=1))], 6965)), XP + (9 + 60 * q) * math.cos(a), cy + (8 + 26 * q) * math.sin(a) + 40 * q * q, PK + 0.003, h=15, anchor=(0.5, 0.5), rot=60 * i + 200 * q, alpha=min(1, 3 * gal), shadow=(1, 1, 2, 0.3))
        W.SW.iskry(st, t, t_f + 0.02, XP, cy, p=PK + 0.004, seed=707, col=(1.0, 0.86, 0.4))
        W.SW.iskry(st, t, t_c, XP, cy, p=PK + 0.004, seed=708, col=(0.8, 1.0, 0.8))
        st.put(W.J.glow(), XP, cy, PK + 0.0035, w=170, anchor=(0.5, 0.5), mode="add", alpha=0.35 * A.gladko(A.okno(t, t_c - 0.1, t_c + 0.2)), shadow=None, tint=(1.0, 0.9, 0.6))
    # młotek: zamach, uderzenie, odkłada
    gora = (X_YO + 74, 436)
    p_ = A.tor(t, (0.0, (gora[0], gora[1] + 26)), (t_f - 0.16, gora), (t_f, (XP - 32, cy - 24)), (t_f + 0.3, (XP - 36, cy - 26)), (t_f + 0.8, (XP - 30, Y_BLAT - 10)), (t_c + 0.1, (XP - 26, cy + 6)), (t_m - 0.2, (XP - 26, cy + 6)), (t_m + 0.3, (X_YO + 60, 520)))
    szk = yo(st, t, X_YO, przod=W.dosieg(p_), tyl=W.dosieg((XP - 48, Y_BLAT + 4), "tyl") if t < t_m else A.tor(t, (t_m, 30), (t_m + 0.4, 6)), lean=A.tor(t, (0, 2), (t_f - 0.15, -4), (t_f, 9), (t_f + 0.5, 5), (t_c, 8), (t_m, 6), (t_m + 0.4, -3), (T, -3)),
             kiwa=A.tor(t, (0, 4), (t_f, 12), (t_c, 16), (t_m - 0.1, 15), (t_m + 0.3, -13), (t_s, -13), (T, -9)), mina=[(0.0, "zlosc"), (t_f + 0.2, "neutral"), (t_c, "radosc"), (t_m + 0.1, "zdziwienie"), (t_s + 0.2, "radosc")])
    if t < t_f + 0.75:
        dx, dy = szk["przod"]["dlon"]
        W.rzecz(st, t, "młotek", mlotek(), dx, dy, 44, PK + 0.005, anchor=(0.12, 0.5), rot=A.tor(t, (0, 60), (t_f - 0.16, 74), (t_f, 2), (t_f + 0.3, 6), (t_f + 0.75, 20)), z=0.09)
    # pady na nitkach
    u = K.uk(st, t)
    for i, (x, y, k) in enumerate(PADY):
        q = A.ruch(A.okno(t, t_m - 0.15 + 0.07 * i, t_m + 0.3 + 0.07 * i), 0.0, 0.08)
        if q <= 0:
            continue
        yy = -60 + (y + 60) * q
        r = 3 * math.sin(t * 2.2 + i * 1.3)
        for dx in (-26, 26):
            st.line([(x + dx, -200), (x + dx, yy - 24)], W.P_PRZOD + 0.0145, width=1.3, color=(80, 74, 66), alpha=0.8)
        u.put(f"pad {i}", KL.spr(f"pad {i}", pad(k), crop=False, pad=0), x, yy, W.P_PRZOD + 0.015, "rzecz", h=74, anchor=(0.5, 0.5), rot=r, shadow=(3, 5, 6, 0.35))
        sw = A.gladko(A.okno(t, t_s - 0.05 + 0.08 * i, t_s + 0.08 + 0.08 * i))
        if sw > 0:
            ra, dx_, dy_ = math.radians(r), (46 - 85) * 74 / 110, (48 - 55) * 74 / 110  # środek narysowanego krzyżaka, razem z obrotem pada
            kx, ky = x + dx_ * math.cos(ra) - dy_ * math.sin(ra), yy + dx_ * math.sin(ra) + dy_ * math.cos(ra)
            st.put(KL.spr("krzyżak świeci", krzyzak(True), rim=0), kx, ky, W.P_PRZOD + 0.0155, h=30 * (1 + 0.4 * A.puls(t, t_s + 0.08 * i, 0.06, 0.05, 0.2)), anchor=(0.5, 0.5), rot=r, shadow=None, alpha=sw)
            st.put(W.J.glow(), kx, ky, W.P_PRZOD + 0.0156, w=120, anchor=(0.5, 0.5), mode="add", alpha=0.6 * sw, shadow=None, tint=(1.0, 0.86, 0.45))
    W.swiatlo(st, w, t, dim=1.0 - 0.1 * A.okno(t, t_s, t_s + 0.4), extra=(1.03, 1.0, 0.94))


# ---------- 1989: stare, tanie części ----------

@KL.klocek
def szuflada(seed=6971):
    """Wyjęta szuflada OLD PARTS (arkusz 340 × 130): z górą wystają stare części."""
    k = (150, 140, 128)
    parts = [(KL.P([(20, 22), (320, 22), (338, 48), (2, 48)]), (62, 58, 56), dict(edge=1))]
    for i, (x, h, kol) in enumerate(((40, 26, (120, 116, 108)), (84, 34, (96, 108, 100)), (128, 22, (150, 120, 84)), (168, 36, (110, 110, 118)), (214, 26, (128, 104, 90)), (262, 34, (100, 112, 116)), (296, 22, (140, 130, 110)))):
        parts.append((KL.R(x - 17, 48 - h, x + 17, 56), kol, dict(edge=1, shade=0.1)))
        parts += [(KL.R(x - 13 + 9 * j, 44 - h, x - 10 + 9 * j, 49 - h), (170, 168, 160)) for j in range(3)]
    parts += [(KL.R(0, 46, 340, 128), k, dict(edge=3, shade=0.12)), (KL.R(60, 58, 280, 106), (238, 232, 212), dict(edge=2)), (KL.E(170, 117, 9, 6), (190, 186, 176), dict(edge=1))]
    im = KL.sklej(340, 130, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (170, 82), "OLD PARTS", 36, (60, 60, 66), waga=900))


@KL.klocek
def uklad(stan="nowy", seed=6973):
    """Układ scalony (arkusz 150 × 100): nowy (złoty, błyszczy) | zakurzony | czysty (metalowa płytka, w której odbija się twarz)."""
    obud = {"nowy": (70, 84, 130), "zakurzony": (138, 134, 126), "czysty": (58, 60, 68)}[stan]
    noz = {"nowy": (244, 206, 96), "zakurzony": (150, 146, 138), "czysty": (206, 210, 216)}[stan]
    parts = [(KL.R(16 + 18 * i, y0, 24 + 18 * i, y0 + 20), noz, dict(edge=0)) for i in range(7) for y0 in (0, 80)]
    parts += [(KL.R(6, 14, 144, 86), obud, dict(edge=2, shade=0.1)), (KL.R(28, 24, 122, 76), {"nowy": (240, 196, 84), "zakurzony": (156, 152, 144), "czysty": (222, 226, 232)}[stan], dict(edge=1, kind="gladki", shade=0.25))]
    if stan == "czysty":
        sk = (212, 178, 152)
        parts += [(KL.P([(56, 74), (58, 62), (92, 62), (94, 74)]), (226, 224, 218), dict(cien=0)), (KL.E(75, 49, 15, 17), sk, dict(cien=0.1)), (KL.P([(59, 44), (62, 31), (76, 27), (90, 32), (91, 43), (84, 37), (70, 36)]), (52, 48, 52), dict(cien=0.1))]
    im = KL.sklej(150, 100, parts, seed)

    def rys(d):
        if stan == "zakurzony":
            import random
            r = random.Random(3)
            for _ in range(130):
                x, y = r.uniform(8, 142), r.uniform(16, 84)
                d.ellipse([x - 2, y - 1.5, x + 2, y + 1.5], fill=(196, 190, 176, 190))
        elif stan == "czysty":
            for x in (69, 81):
                d.ellipse([x - 2, 47, x + 2, 52], fill=(36, 32, 36, 255))
            d.arc([68, 52, 82, 61], 20, 160, fill=(120, 60, 50, 255), width=2)
            d.polygon([(100, 74), (116, 26), (121, 26), (107, 74)], fill=(255, 255, 255, 170))
        else:
            d.polygon([(44, 74), (64, 26), (74, 26), (54, 74)], fill=(255, 255, 255, 150))
    return KL.warstwa(im, rys)


def s_gb_czesci(st, w, t, T):
    """D, najazd, 1989, ten sam stół: Yokoi stawia na blacie szufladę OLD PARTS; na „cheap parts” mija dłonią błyszczące nowe układy i wybiera
    zakurzony; na „overlooked people” przeciera go rękawem, a w metalu odbija się jego własna twarz."""
    t_c, t_o = sl("gb_czesci", "cheap"), sl("gb_czesci", "overlooked")
    A.kadr(st, t, T, "D", na=A.tor(t, (0.0, (660, 520)), (t_c + 0.4, (668, 530)), (t_o - 0.5, (654, 496)), (T, (668, 498))), ruch_="stoi", seed=710, wejscie=(0, 40, 0.5), wstrzas=[(0.34, 5)])
    W.zbliz(st, A.tor(t, (0.0, 1.0), (t_c, 1.08), (t_o - 0.5, 1.24), (t_o + 0.5, 1.6), (T, 1.76)))
    scena(st, w, t, 1989)
    PK = W.P_PRZOD + 0.006
    q = A.gladko(A.okno(t, -0.1, 0.34))
    XS = 736
    if q < 1:
        W.rzecz(st, t, "szuflada", szuflada(), XS, Y_BLAT + 8 + 40 * (1 - q) - 30 * math.sin(math.pi * q), 74, PK if q > 0.5 else W.P_PRZOD - 0.002)
    else:
        W.rzecz(st, t, "szuflada", szuflada(), XS, Y_BLAT + 8, 74 - 4 * A.puls(t, 0.34, 0.04, 0.02, 0.12), PK)
    if t > 0.4:
        K.uk(st, t).napis("szuflada", (0.2, 0.46, 0.8, 0.80), "OLD PARTS", oprocz=())
    for i, x in enumerate((548, 606)):  # nowe układy na aksamitnych podstawkach
        W.rzecz(st, t, f"nowy układ {i}", uklad("nowy"), x, Y_BLAT + 6, 34, PK, rot=0)
        bl = A.puls(t, t_c - 0.1 + 0.14 * i, 0.08, 0.05, 0.2) + 0.35 * abs(math.sin(t * 3 + i))
        st.put(W.J.glow(), x, Y_BLAT - 12, PK + 0.001, w=74, anchor=(0.5, 0.5), mode="add", alpha=0.4 * bl, shadow=None, tint=(1.0, 0.86, 0.45))
    t_w = t_c + 0.62  # bierze zakurzony
    wz = A.gladko(A.okno(t, t_w + 0.06, t_o - 0.45))
    C = (662, 508)  # tu trzyma układ
    trz = 13 * math.sin(t * 15) * A.okno(t, t_o - 0.35, t_o - 0.25) * (1 - A.okno(t, t_o + 0.42, t_o + 0.55))
    if t < 0.42:
        przod, tyl = (XS - 60, Y_BLAT - 26 - 10 * (1 - q)), (XS - 90, Y_BLAT - 20)
    elif t < t_w + 0.06:
        przod = A.tor(t, (0.42, (XS - 60, Y_BLAT - 26)), (t_c - 0.15, (566, Y_BLAT - 44)), (t_c + 0.15, (612, Y_BLAT - 46)), (t_w - 0.05, (XS - 58, Y_BLAT - 52)), (t_w + 0.06, (XS - 58, Y_BLAT - 46)))
        tyl = 14
    else:
        przod = W.mix((XS - 58, Y_BLAT - 46), (C[0] + 14, C[1] + 16), wz)
        tyl = W.dosieg(A.siega((C[0] - 4 + trz, C[1] + 2), t, t_o - 0.55, t_o - 0.32, t_o + 0.45, t_o + 0.7, kat0=16, reka="tyl"), "tyl")
    szk = yo(st, t, X_YO + 14, przod=W.dosieg(przod), tyl=tyl if isinstance(tyl, int) or callable(tyl) else W.dosieg(tyl, "tyl"), lean=A.tor(t, (0, 6), (t_c, 3), (t_w, 9), (t_o - 0.4, 2), (T, 3)), kiwa=A.tor(t, (0, 10), (t_c - 0.1, 14), (t_w, 14), (t_o - 0.4, 12), (T, 15)),
             mina=[(0.0, "neutral"), (t_w, "zdziwienie"), (t_o - 0.4, "neutral"), (t_o + 0.45, "radosc")])
    if t > t_w:
        dx, dy = szk["przod"]["dlon"]
        czy = t > t_o + 0.1
        W.rzecz(st, t, "stary układ", uklad("czysty" if czy else "zakurzony"), dx - 14 * wz, dy - 14 * wz - 4, 30 + 16 * wz, PK + 0.004, anchor=(0.5, 0.5), rot=-4 + 0.3 * trz, z=0.05)
        if trz and t < t_o + 0.5:
            for i in range(4):
                qq = (t * 2.2 + i / 4) % 1
                st.put(KL.spr("kurz z układu", W.obloczek(seed=51 + i, kolor=(206, 200, 188))), dx - 14 + 40 * (i / 3 - 0.5) * (1 + qq), dy - 10 + 34 * qq, PK + 0.006, h=6 + 12 * qq, anchor=(0.5, 0.5), alpha=0.8 * (1 - qq), shadow=None)
        if t > t_o + 0.42:  # błysk metalu
            b = A.puls(t, t_o + 0.45, 0.1, 0.12, 0.4)
            st.put(W.J.glow(), dx - 12, dy - 18, PK + 0.0065, w=200, anchor=(0.5, 0.5), mode="add", alpha=0.75 * b, shadow=None, tint=(1.0, 1.0, 1.0))
    W.swiatlo(st, w, t, dim=0.96, extra=(0.94, 0.99, 1.06))


@KL.klocek
def doniczka(seed=6981):
    k = (176, 118, 92)
    return KL.sklej(110, 100, [(KL.E(55, 14, 44, 9), (74, 58, 50), dict(edge=1)), (KL.P([(12, 24), (98, 24), (84, 98), (26, 98)]), k, dict(edge=2, shade=0.18)), (KL.R(4, 12, 106, 32), KL.sh(k, 1.12), dict(edge=2))], seed)


@KL.klocek
def konewka(seed=6983):
    k = (126, 134, 144)
    return KL.sklej(170, 110, [(KL.L([(116, 60), (158, 22)], 11), k, dict(edge=1)), (KL.P([(148, 10), (168, 22), (156, 34)]), KL.sh(k, 1.15), dict(edge=1)), (KL.P([(34, 34), (112, 34), (122, 104), (24, 104)]), k, dict(edge=2, shade=0.2)), (KL.L([(38, 46), (8, 44), (6, 84), (28, 92)], 8), KL.sh(k, 0.8), dict(edge=1)), (KL.E(73, 35, 38, 7), KL.sh(k, 0.7), dict(edge=1))], seed)


@KL.klocek
def ekranik(seed=6985):
    """Mały szary ekran w ramce (arkusz 120 × 104)."""
    return KL.sklej(120, 104, [(KL.M(KL.R(8, 2, 112, 102), KL.R(2, 8, 118, 96)), (150, 152, 158), dict(edge=2, shade=0.1)), (KL.R(18, 16, 102, 84), (168, 180, 158), dict(edge=1, kind="gladki"))], seed)


def s_gb_motto(st, w, t, T):
    """Z, najazd, ciąg: Yokoi z namaszczeniem podlewa konewką zwiędłą płytkę drukowaną w doniczce; na „lateral thinking” przekrzywia głowę;
    na „withered” płytka prostuje się i wyrasta z niej mały szary ekran."""
    t_l, t_w = sl("gb_motto", "lateral"), sl("gb_motto", "withered")
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (690, 494)), (t_w, (696, 476)), (T, (696, 458))), ruch_="stoi", seed=712, wejscie=(-40, 30, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.34), (t_w, 1.4), (T, 1.32)))
    scena(st, w, t, 1989)
    PK = W.P_PRZOD + 0.006
    XD = 776
    pr = A.ruch(A.okno(t, t_w - 0.1, t_w + 0.42), 0.02, 0.12)
    ek = A.ruch(A.okno(t, t_w + 0.22, t_w + 0.6), 0.0, 0.16)
    W.rzecz(st, t, "doniczka", doniczka(), XD, Y_BLAT + 8, 76, PK)
    # łodyga: od zwiędłego łuku do prostej
    y0 = Y_BLAT - 60
    n = 12
    L = 108 + 14 * pr
    pts, a, x, y = [(XD, y0)], 0.0, XD, y0
    for i in range(n):
        a = math.radians((1 - pr) * 172 * ((i + 1) / n) ** 1.4 + 3 * math.sin(t * 3 + i * 0.4) * (i / n))
        x, y = x + L / n * math.sin(a), y - L / n * math.cos(a)
        pts.append((x, y))
    st.line(pts, PK - 0.001, width=11, color=(132, 190, 96), alpha=1.0)
    for i, (j, s) in enumerate(((4, -1), (7, 1))):  # listki z płytek
        lx, ly = pts[j]
        st.put(KL.spr(f"listek z płytki {i}", plytka(i, 90, 50, seed=6987)), lx, ly, PK - 0.0005 + 0.002 * (s > 0), h=26, anchor=(0.0 if s > 0 else 1.0, 0.5), rot=s * (54 * (1 - pr) - 18 * pr) + 3 * math.sin(t * 3 + i), shadow=(1, 2, 3, 0.35))
    ex, ey = pts[-1]
    kon = math.degrees(a)
    W.rzecz(st, t, "płytka na łodydze", plytka(2, 110, 70), ex, ey, 44 * (1 - 0.3 * ek), PK + 0.003, anchor=(0.5, 0.75), rot=-kon * 0.9 if False else kon * 0.9)
    if ek > 0.02:
        W.rzecz(st, t, "szary ekran", ekranik(), ex, ey - 6, 74 * ek, PK + 0.004, anchor=(0.5, 0.85), rot=4 * math.sin(t * 5) * (1 - A.okno(t, t_w + 0.6, T)))
        st.put(W.J.glow(), ex, ey - 40, PK + 0.0045, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.32 * ek, shadow=None, tint=(0.86, 1.0, 0.86))
    lej = 1 - A.okno(t, t_w - 0.2, t_w)
    dr = (X_YO + 14 + 84, 470 + 2 * math.sin(t * 2.4) - 8 * (1 - lej))
    szk = yo(st, t, X_YO + 14, przod=W.dosieg(dr), tyl=lambda s: s["punkt"](168, 320), lean=A.tor(t, (0, 5), (t_l, 5), (t_l + 0.3, 2), (t_w + 0.3, -2)), kiwa=A.tor(t, (0, 10), (t_l - 0.05, 10), (t_l + 0.25, 20), (t_w - 0.05, 19), (t_w + 0.25, -8), (T, -5)),
             mina=[(0.0, "neutral"), (t_w + 0.05, "zdziwienie"), (t_w + 0.45, "radosc")])
    hx, hy = szk["przod"]["dlon"]
    rk = A.tor(t, (0.0, 24), (t_w - 0.2, 26), (t_w + 0.1, -4))
    W.rzecz(st, t, "konewka", konewka(), hx, hy, 56, PK + 0.006, anchor=(0.08, 0.6), rot=rk, z=0.08)
    if lej > 0:
        rr = math.radians(rk)
        kx, ky = hx + 80 * math.cos(rr) + 0, hy - 24 + 34 * math.sin(rr) + 14
        for i in range(14):
            q = (t * 2.0 + i / 14) % 1
            st.put(KL.spr("kropla wody", W.arkusz(12, 18, [(KL.E(6, 10, 5, 7), (150, 196, 224), dict(cien=0))], 6991)), kx + 20 * q + 9 * math.sin(i * 2.3), ky + (Y_BLAT - 62 - ky) * q * q + 6, PK + 0.0055, h=8, anchor=(0.5, 0.5), alpha=0.95 * lej, shadow=None)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.94, 1.0, 1.05))
