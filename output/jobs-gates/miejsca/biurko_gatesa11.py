"""Miejsce: biurko Gatesa nocą, 2011. Poważnie, bez gagów.

Morska zieleń, jedna lampa, zdjęcie dwóch chłopaków z 1983. Ujęcie: k_list.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "biurko_gatesa11"
OKNO = (140, 120, 380, 380)
BLAT, XG = 566, 532


@KL.klocek
def zdjecie(seed=3601):
    """Fotografia w ramce: dwóch młodych ludzi obok siebie, 1983 (arkusz 170 × 140)."""
    sk = (240, 204, 168)
    parts = [(KL.R(0, 0, 170, 140), (176, 130, 80), dict(edge=2)), (KL.R(12, 12, 158, 128), (232, 214, 176), dict(kind="gladki", edge=1)), (KL.R(12, 96, 158, 128), (196, 170, 130), dict(kind="gladki", edge=0))]
    for cx, wl, st_ in ((58, (60, 44, 40), (246, 242, 232)), (112, (206, 154, 86), (70, 140, 96))):
        parts += [(KL.P([(cx - 24, 128), (cx - 20, 88), (cx + 20, 88), (cx + 24, 128)]), st_, dict(edge=1)), (KL.E(cx, 64, 15, 18), sk, dict(edge=1)), (KL.P([(cx - 17, 66), (cx - 16, 48), (cx, 40), (cx + 16, 48), (cx + 17, 62), (cx + 8, 52), (cx - 8, 53)]), wl, dict(edge=1)),
                  (KL.L([(cx - 6, 72), (cx, 75), (cx + 6, 72)], 2), (160, 80, 70), dict(kind="gladki", cien=0))]
    return KL.sklej(170, 140, parts, seed)


@KL.klocek
def list_papier(wiersze, zlozony=False, seed=3603):
    """List na blacie, w skrócie (arkusz 240 × 130); `wiersze` — ile linijek już zapisanych (0–7, co pół)."""
    if zlozony:
        return KL.sklej(240, 70, [(KL.P([(26, 4), (214, 4), (232, 66), (8, 66)]), (250, 244, 228), dict(edge=2)), (KL.L([(12, 40), (228, 38)], 2), (214, 204, 184), dict(kind="gladki", cien=0))], seed)
    im = KL.sklej(240, 130, [(KL.P([(26, 4), (214, 4), (238, 126), (2, 126)]), (250, 244, 228), dict(edge=2, kind="gladki"))], seed)

    def rys(d):
        for i in range(8):
            c = min(1.0, max(0.0, wiersze - i))
            if c <= 0:
                break
            y = 20 + 12.5 * i
            x0, x1 = 40 - 2.2 * i, 200 + 2.0 * i
            pts = [(x0 + (x1 - x0) * c * k / 24, y + 2.4 * math.sin(k * 2.1 + i)) for k in range(25)]
            d.line(pts, fill=(52, 60, 110, 255), width=3)
    return KL.warstwa(im, rys)


def s_k_list(st, w, t, T):
    """Z, poważnie: pióro idzie po papierze; na „proud” Gates przerywa i patrzy na zdjęcie dwóch chłopaków z 1983; na „kids” składa
    kartkę, wkłada do koperty i dociska dłonią."""
    import uklad as U
    import zarzad85 as Z
    t_p, t_k = sl("k_list", "proud"), sl("k_list", "kids")
    A.kadr(st, t, T, "PB", na=(640, 430), do=(630, 452), typ_do="Z", ruch_="dojazd", seed=181, wejscie=(-100, 0, 1.1))
    W.okno(st, OKNO, KL.okno(240, 260, (150, 190, 184), szpr=(2, 2), seed=3605), KL.widok(420, 380, "gory", "noc", seed=3607))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (54, 100, 98), wzor="panele", wzor_kolor=(46, 88, 86), cokol=(576, (34, 58, 60)), otwory=[("okno", OKNO)], opaska=(150, 190, 184), x0=W.SC_X0, y0=W.SC_Y0, seed=3609))
    W.deko(st, "regał nocą", KL.regal(220, 320, drewno=(52, 78, 78), polki=3, seed=3611)[0], 1010, 200, h=320, napisy=False)
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (92, 100, 92), seed=3613))
    W.mebel(st, t, "fotel", "bg_fotel", KL.fotel(200, 300, (70, 84, 90), nogi=(50, 46, 52), seed=3615), XG, 246, rzad="lalki", glebia=-1.5)
    W.mebel(st, t, "biurko", "bg_biurko", KL.biurko(620, 220, (128, 90, 62), seed=3617), 660, 148, rzad="przod")
    W.na_meblu(st, t, "lampa", KL.lampka(150, (70, 128, 118), seed=3619), "biurko", 0.86, 132)
    W.rzecz(st, t, "zdjęcie z 1983", zdjecie(), 800, BLAT + 1, 92, W.P_PRZOD + 0.004)
    lz = A.gladko(A.okno(t, t_p - 0.1, t_p + 0.4))
    for x, y, ww, a in ((870, 480, 560, 0.42), (800, 520, 240, 0.4 * lz)):
        st.put(W.J.glow(), x, y, W.P_PRZOD + 0.012, w=ww, anchor=(0.5, 0.5), mode="add", alpha=a, shadow=None, tint=(1.0, 0.86, 0.58))
    # pisanie: cztery sekundy, siedem linijek; ręka idzie za końcem pisma
    XL, YL = 628, BLAT + 26
    wier = 2.0 + 2.98 * min(1.0, t / max(0.1, t_p - 0.1))
    pisze = t < t_p - 0.05
    i, c = int(wier), wier % 1
    sk, HL = 170 / 240, 76
    px, py = XL + (40 - 2.2 * i + (160 + 4.2 * i) * c - 120) * sk, YL + (20 + 12.5 * i - 126) * HL / 130
    zl = A.okno(t, t_k - 0.35, t_k - 0.05)  # składanie
    wk = A.gladko(A.okno(t, t_k + 0.0, t_k + 0.4))  # do koperty
    doc = A.puls(t, t_k + 0.5, 0.15, 2.0, 0.3)
    if zl < 1:
        st.put(KL.spr(f"list {round(wier * 2) / 2 if pisze else 5}", list_papier(round(wier * 6) / 6 if pisze else 5.0)), XL, YL, W.P_PRZOD + 0.005, w=170, h=HL * (1 - 0.5 * zl), anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35))
    elif wk < 1:
        st.put(KL.spr("list złożony", list_papier(0, True)), XL + 38 * wk, YL - 30 * math.sin(math.pi * wk) + 4 * wk, W.P_PRZOD + 0.005, w=150, anchor=(0.5, 1.0), shadow=(2, 3, 3, 0.35))
    kop = A.gladko(A.okno(t, t_k - 0.3, t_k + 0.05))
    XK = XL + 38  # koperta bardziej w prawo: ręka leży z lewej, imię zostaje odsłonięte
    if kop > 0:
        st.put(KL.spr("koperta", R.koperta(napis="STEVE")), XK, YL + 6 - 3 * doc, W.P_PRZOD + 0.0056, w=176, h=78 - 5 * doc, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.4), alpha=kop)
    if pisze:
        prz = lambda s: (min(px + 10, XL + 52), py - 20)  # noqa: E731
    elif t < t_k - 0.4:
        prz = lambda s: (XL + 26, YL - 46)  # noqa: E731
    elif t < t_k + 0.45:
        prz = lambda s: (XL + 26 - 30 * zl, YL - 50 - 20 * math.sin(math.pi * wk))  # noqa: E731
    else:
        prz = lambda s: (XL - 14, YL - 46 + 12 * doc)  # noqa: E731
    def blisko(cel):  # cel nie bliżej barku, niż pozwala zgięty łokieć
        def f(szk):
            (bx, by), (x, y) = szk["bark_przod"], cel(szk)
            d, m = math.hypot(x - bx, y - by), abs(szk["L"][0] - szk["L"][1]) + 1.0
            return (x, y) if d >= m else (bx + (x - bx) * m / max(d, 1), by + (y - by) * m / max(d, 1))
        return f
    g = K.lalka(st, t, "gates07", "gates07", XG, y=W.y_siedzi("gates07", 312, 622), siedzi=True, nogi=706, flip=1, przod=blisko(prz), tyl=lambda s: (XL - 50, YL - 40), mina="neutral", lean=8 - 4 * lz, kiwa=14 - 15 * A.okno(t, t_p - 0.05, t_p + 0.35) + 11 * A.gladko(A.okno(t, t_k - 0.5, t_k - 0.1)))
    # przednia ręka leży na kartce i kopercie, więc drugi raz, nad nimi (lalka stoi za biurkiem)
    gora, dol = U.ramie("gates07")
    f = U.J.figura("gates07")
    for ark, (x, y), r, v, dz in ((gora, g["przod"]["bark"], g["przod"]["r1"], f.zawias[1], 0.0), (dol, g["przod"]["lokiec"], g["przod"]["r2"], U.LOKIEC_V, 0.0002)):
        st.put(ark, x, y, W.P_PRZOD + 0.0062 + dz, h=f.ah * g["sc"], anchor=(f.zawias[0] / f.aw, v / f.ah), rot=r, sx=g["flip"], shadow=(2, 4, 4, 0.35))
    if t < t_k - 0.4:
        a, b = (px, py) if pisze else (XL + 30, YL - 26)
        st.put(KL.spr("pióro", Z.pioro()), a, b + 2, W.P_PRZOD + 0.0075, h=56, anchor=(0.5, 0.98), rot=24 + (5 * math.sin(t * 22) if pisze else 0), shadow=(2, 3, 3, 0.35))
    else:
        W.rzecz(st, t, "pióro odłożone", Z.pioro(), 500, BLAT + 2, 50, W.P_PRZOD + 0.004, rot=84, anchor=(0.5, 0.5))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=0.86, extra=(0.98, 0.99, 1.04))
