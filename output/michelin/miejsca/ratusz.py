"""Plac przed ratuszem w samo południe: orkiestra z oponą zamiast bębna, czek wielki jak drzwi i dwa okienka: CUSTOMERS i MENU."""
import math

import rzeczy as RZ
import wspolne as W
from gablota import poduszka, slupek
from okienko import okienko
from trakt import klab
from wspolne import A, K, KL, P, sl

PLENER = True
K.RZEDY["orkiestra"] = W.P_LALKI - 0.03
K.RZEDY["w_pudle"] = W.P_LALKI - 0.0012
K.RZEDY["okienka_ratusza"] = P.wzgorza + 0.009


@KL.klocek
def ratusz(seed=3501):
    """Fasada ratusza: kremowy kamień, kolumny, tympanon z zegarem, wysokie okna."""
    w, h = 1000, 520
    k = (238, 220, 176)
    im = KL.Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.alpha_composite(KL.fasada(w, h - 130, k, wzor="bloki", okna=[(50, 120, 130, 250), (170, 120, 250, 250), (750, 120, 830, 250), (870, 120, 950, 250)], drzwi=(), dach="plaski", dach_kol=(200, 107, 74), opaska=(250, 240, 214), cokol=(348, KL.sh(k, 0.82)), seed=seed), (0, 130))
    parts = [(KL.R(50, 250, 130, 380), (110, 142, 160), dict(edge=1)), (KL.R(170, 250, 250, 380), (110, 142, 160), dict(edge=1)), (KL.R(750, 250, 830, 380), (110, 142, 160), dict(edge=1)), (KL.R(870, 250, 950, 380), (110, 142, 160), dict(edge=1))]
    for x in (88, 208, 788, 908):
        parts += [(KL.R(x, 250, x + 5, 380), (250, 240, 214), dict(cien=0.1)), (KL.R(x - 38, 310, x + 42, 315), (250, 240, 214), dict(cien=0.1))]
    parts += [(KL.R(300, 200, 700, 480), KL.sh(k, 0.72), dict(edge=1)), (KL.R(440, 270, 560, 480), (124, 78, 56), dict(edge=2)), (KL.R(497, 270, 503, 480), (92, 58, 42), dict(cien=0.1))]
    for x in (306, 398, 566, 658):
        parts += [(KL.R(x, 200, x + 36, 474), KL.sh(k, 1.08), dict(edge=2, shade=0.2)), (KL.R(x - 6, 192, x + 42, 208), KL.sh(k, 1.12), dict(edge=1)), (KL.R(x - 6, 466, x + 42, 482), KL.sh(k, 1.0), dict(edge=1))]
    parts += [(KL.R(284, 168, 716, 196), KL.sh(k, 1.05), dict(edge=2)), (KL.P([(276, 170), (500, 60), (724, 170)]), (200, 107, 74), dict(edge=3)), (KL.P([(330, 162), (500, 80), (670, 162)]), KL.sh(k, 1.08), dict(edge=1)), (KL.E(500, 132, 26, 26), (250, 246, 232), dict(edge=2)), (KL.L([(500, 132), (500, 113)], 4), (60, 50, 46), dict(cien=0.0)), (KL.L([(500, 132), (500, 117)], 6), (60, 50, 46), dict(cien=0.0)), (KL.R(496, 2, 501, 62), (110, 90, 74), dict(edge=0)), (KL.P([(501, 4), (560, 14), (501, 30)]), (92, 143, 176), dict(edge=1))]
    im.alpha_composite(KL.sklej(w, h, parts, seed + 1))
    return im


@KL.klocek
def schody(w=640, seed=3503):
    h = 76
    k = (226, 210, 178)
    return KL.sklej(w, h, [(KL.R(60 - 20 * i, i * 18, w - 60 + 20 * i, i * 18 + 22), KL.sh(k, 1.05 - 0.06 * i), dict(edge=2)) for i in range(4)], seed)


@KL.klocek
def tuba(seed=3505):
    w, h = 170, 230
    z = (226, 182, 82)
    return KL.sklej(w, h, [(KL.E(70, 140, 52, 74), z, dict(edge=2, shade=0.16)), (KL.E(70, 140, 28, 48), KL.sh(z, 0.6), dict(edge=1)), (KL.P([(86, 90), (112, 88), (134, 40), (74, 40)]), z, dict(edge=2)), (KL.E(104, 32, 58, 24), z, dict(edge=2)), (KL.E(104, 32, 44, 16), KL.sh(z, 0.55), dict(edge=1)), (KL.L([(24, 120), (8, 96)], 9), z, dict(edge=1))], seed)


@KL.klocek
def trabka(seed=3507):
    z = (232, 190, 90)
    return KL.sklej(190, 70, [(KL.R(10, 28, 140, 38), z, dict(edge=1)), (KL.M(KL.R(50, 24, 104, 58), KL.R(58, 34, 96, 50)), z, dict(edge=1)), (KL.P([(130, 26), (184, 6), (184, 62), (130, 42)]), z, dict(edge=2, shade=0.1)), (KL.E(9, 33, 6, 9), KL.sh(z, 0.8), dict(edge=1))] + [(KL.R(60 + 14 * i, 12, 68 + 14 * i, 30), KL.sh(z, 0.8), dict(edge=1)) for i in range(3)], seed)


@KL.klocek
def membrana(seed=3509):
    return KL.sklej(180, 180, [(KL.E(90, 90, 86, 86), (244, 236, 216), dict(edge=2, kind="gladki")), (KL.E(90, 90, 46, 46), (236, 224, 198), dict(edge=0, cien=0.1))], seed)


@KL.klocek
def palka(seed=3511):
    return KL.sklej(120, 34, [(KL.R(4, 13, 92, 20), (168, 128, 84), dict(edge=1)), (KL.E(100, 17, 15, 14), (240, 232, 214), dict(edge=1))], seed)


@KL.klocek
def taca(w=230, seed=3513):
    return KL.sklej(w, 40, [(KL.E(w / 2, 20, w / 2 - 4, 15), (190, 196, 200), dict(edge=2)), (KL.E(w / 2, 17, w / 2 - 22, 9), (222, 226, 228), dict(cien=0.1))], seed)


@KL.klocek
def choragiewki(w=900, seed=3515):
    """Sznur chorągiewek (lekko zwisający)."""
    h = 90
    n = int(w / 42)
    parts = []
    f = lambda x: 8 + 44 * 4 * (x / w) * (1 - x / w)  # noqa: E731
    for i in range(n):
        x = 6 + i * 42
        parts.append((KL.P([(x, f(x)), (x + 30, f(x + 30)), (x + 15, f(x + 15) + 34)]), ((200, 107, 74), (92, 143, 176), (244, 232, 200), (226, 182, 82))[i % 4], dict(edge=1)))
    parts.append((KL.L([(i * w / 24, f(i * w / 24)) for i in range(25)], 3), (110, 90, 74), dict(cien=0.1)))
    return KL.sklej(w, h, parts, seed)


def plac(st, t, xr=700, seed=3517):
    W.niebo_barwy(st, (112, 160, 190), (250, 236, 196), chmury=(255, 250, 236), t=t, seed=seed)
    for i in range(5):
        W.rz(st, t, f"kamienica w głębi {i + 1}", kamienica(i % 3), xr - 900 + 440 * i, 560, h=300 + 24 * (i % 2), p=P.miasto + 0.001 * i, rodzaj="dekoracja")
    W.rz(st, t, "ratusz", ratusz(), xr, 612, w=980, p=P.wzgorza, rodzaj="dekoracja", crop=False)
    st.put(KL.spr("bruk placu", KL.podloga(3200, 220, "kamien", (226, 206, 168), seed=seed + 1)), 700, 600, P.drzewa, w=3200, anchor=(0.5, 0.0), shadow=None)
    W.rz(st, t, "schody ratusza", schody(), xr, 648, w=640, p=P.drzewa + 0.002, rodzaj="dekoracja")
    W.rz(st, t, "chorągiewki", choragiewki(), xr, 150, w=1250, p=W.P_LALKI - 0.05, anchor=(0.5, 0.0), rot=0.8 * math.sin(t * 1.6), rodzaj="dekoracja")


@KL.klocek
def kamienica(i=0, seed=3519):
    w, h = 300, 360
    k = ((222, 170, 130), (206, 196, 160), (182, 196, 196))[i]
    return KL.sklej(w, h, [(KL.R(10, 60, w - 10, h), k, dict(edge=2, kind="gladki")), (KL.P([(0, 64), (w / 2, 6), (w, 64)]), KL.sh((200, 107, 74), 0.95 + 0.05 * i), dict(edge=2))] + [(KL.R(44 + 80 * a, 96 + 74 * b, 84 + 80 * a, 146 + 74 * b), KL.sh(k, 0.72), dict(edge=1)) for a in range(3) for b in range(3)], seed + i)


def beben(st, t, x, y, d, p, uderz=0.0, nazwa="opona bęben"):
    """Bęben orkiestry: opona z membraną na krzyżaku."""
    W.rz(st, t, "krzyżak bębna", KL.sklej(130, 70, [(KL.L([(12, 66), (108, 6)], 8), (110, 82, 60), dict(edge=1)), (KL.L([(118, 66), (22, 6)], 8), (110, 82, 60), dict(edge=1))], 3521), x, y + 4, w=d * 0.8, p=p - 0.0006)
    cy = y - 20 - d / 2
    W.rz(st, t, "membrana", membrana(), x, cy, w=d * 0.70 * (1 - 0.03 * uderz), p=p, anchor=(0.5, 0.5))
    W.opona(st, t, nazwa, x, cy, d, p=p + 0.0006, felga="pusta", rot=2 * uderz)
    return cy


def orkiestra(st, t, x, gra=1.0, zdziw=None, h=276, tylko=None):
    """Trębacz, tuba i bębniarz z oponą. x — środek zespołu."""
    b = math.sin(t * 2 * math.pi * 1.9)
    g = gra
    m = [(0.0, "radosc")] if zdziw is None else [(0.0, "neutral"), (zdziw, "zdziwienie")]
    if tylko is None:
        szk = K.lalka(st, t, "trębacz", "gosc_slomka", x - 190, h=h, rzad="orkiestra", lift=4 * abs(b) * g, przod=(lambda s: (s["bark_przod"][0] + 62, s["bark_przod"][1] - 22 - 4 * b * g)), tyl=(lambda s: (s["bark_tyl"][0] + 56, s["bark_tyl"][1] - 8 - 4 * b * g)), lean=-4 + 2 * b * g, mina=m, twarz_zakryta=True)
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, "trąbka", trabka(), hx + 14, hy - 8, w=100, p=szk["p"] + 0.0012, anchor=(0.5, 0.48), rot=-6 - 4 * b * g)
    szk = K.lalka(st, t, "tubista", "gosc_mlody", x - 84 if tylko is None else x - 60, h=h * 1.03, rzad="orkiestra", lift=3 * abs(b) * g, lean=2 * b * g, przod=(lambda s: (s["bark_przod"][0] + 46, s["bark_przod"][1] + 46)), tyl=(lambda s: (s["bark_tyl"][0] + 40, s["bark_tyl"][1] + 60)), mina=m, glebia=-0.1)
    hx, hy = szk["przod"]["dlon"]
    W.rz(st, t, "tuba", tuba(), hx - 2, hy + 44, h=146, p=szk["p"] + 0.0012, anchor=(0.5, 0.9), rot=8 + 4 * b * g + (0 if zdziw is None else 12 * A.gladko(A.okno(t, zdziw, zdziw + 0.3))))
    ud = max(0.0, b) ** 3 * g
    if tylko is None:
        szk = K.lalka(st, t, "bębniarz", "gosc_beret", x + 128, h=h * 0.98, flip=-1, rzad="orkiestra", lift=3 * abs(b) * g, przod=(lambda s: (s["bark_przod"][0] - 40 - 14 * ud, s["bark_przod"][1] + 34 - 26 * (1 - ud) * g)), tyl=(lambda s: (s["bark_tyl"][0] - 30, s["bark_tyl"][1] + 30 - 26 * ud * g)), mina=m)
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, "pałka", palka(), hx, hy, w=70, p=szk["p"] + 0.0028, anchor=(0.12, 0.5), rot=180 + 24 - 34 * ud)
    beben(st, t, x + 42 if tylko is None else x + 52, 700, 128, W.P_LALKI - 0.026, ud)


# ---------- 64 ----------

def s_mia_placa(st, w, t, T):
    tp, tg = sl("mia_placa", "pay"), sl("mia_placa", "guide")
    A.kadr(st, t, T, "PO", na=(556, 398), do=(742, 398), ruch_="panorama", od=-0.4, przez=T + 0.5, seed=64, wejscie=(-30, 0, 0.8), wstrzas=[(tp + 0.12, 5)])
    plac(st, t, xr=720)
    orkiestra(st, t, 210)
    # burmistrz niesie czek; kelner z tacą; przewodnik na poduszce
    ch = A.chod(t, (-0.5, 384), (tp - 0.3, 602))
    kl = A.gladko(A.okno(t, tp - 0.32, tp + 0.1))
    sag = A.ruch(A.okno(t, tp + 0.08, tp + 0.34), 0.0, 0.22)
    drz = 2.2 * math.sin(t * 21) * (t > tp + 0.1)
    xk = 908
    ty = 566 + 34 * sag + drz * 0.6
    uklon_b = A.gladko(A.okno(t, tg + 0.45, tg + 0.85))
    szb = K.lalka(st, t, "burmistrz", W.goly("burmistrz"), ch["x"], h=322, hop=ch["hop"], lean=ch["lean"] + 5 * A.puls(t, tp - 0.3, 0.3, 0.1, 0.3) + 6 * uklon_b,
                  przod=(lambda s: (s["bark_przod"][0] + 62 * (1 - uklon_b) + 30 * uklon_b, s["bark_przod"][1] + (52 - 24 * kl) * (1 - uklon_b) - 88 * uklon_b)), tyl=(lambda s: (s["bark_tyl"][0] + 50 * (1 - A.okno(t, tp + 0.2, tp + 0.5)) + 6, s["bark_tyl"][1] + 76)), mina=[(0.0, "radosc"), (tg + 0.4, "neutral")])
    W.czapka(st, t, szb, "burmistrz", dy=34 * uklon_b, dx=8 * uklon_b, rot=14 * uklon_b)
    K.lalka(st, t, "kelner", "kelner", xk, h=312, y=708 + 26 * sag, flip=-1, lean=-5 * sag + drz * 0.3, przod=(xk - 60, ty + 8), tyl=(xk - 30, ty + 10), mina=[(0.0, "neutral"), (tp + 0.1, "strach")], kiwa=6 * sag)
    p = W.P_LALKI + 0.006
    W.rz(st, t, "taca", taca(), xk - 96, ty + 2, w=226, p=p, anchor=(0.5, 0.5), rot=-7 * sag + drz * 0.5)
    hx, hy = szb["przod"]["dlon"]
    cx, cy = hx + 74, hy + 10
    cx, cy = cx + (xk - 96 - cx) * kl, cy + (ty - 8 - cy) * kl
    W.rz(st, t, "czek", RZ.czek(), cx, cy, w=268, p=p + 0.001, anchor=(0.5, 0.5), rot=(-5 + 2.5 * math.sin(t * 7) * (1 - kl)) * (1 - kl) - 7 * sag * kl + drz * 0.5 * kl, sy=1 - 0.56 * A.gladko(A.okno(t, tp - 0.15, tp + 0.1)), napisy=0.5 < t < tp - 0.5)
    xg, yg = 1176, 584
    W.rz(st, t, "postument", KL.sklej(170, 130, [(KL.R(20, 18, 150, 118), (244, 232, 204), dict(edge=2, shade=0.12)), (KL.R(6, 2, 164, 22), (250, 242, 222), dict(edge=2)), (KL.R(6, 112, 164, 128), (226, 210, 178), dict(edge=2))], 3523), xg, 704, w=164, p=W.P_LALKI - 0.012, rodzaj="mebel")
    W.rz(st, t, "poduszka", poduszka((92, 110, 160)), xg, yg + 8, w=150, p=W.P_LALKI - 0.011)
    ukl = A.ruch(A.okno(t, tg - 0.15, tg + 0.35), 0.06, 0.06) - 0.75 * A.gladko(A.okno(t, tg + 1.0, tg + 1.4))
    W.ksiazka_postac(st, t, "przewodnik", xg + 8, yg - 26, 168, gr=16, flip=-1, ukl=34 * ukl, hop=0.0, rece=(20 + 46 * ukl, 20 + 8 * math.sin(t * 4)), patrzy=-1.0, p=W.P_LALKI - 0.0105, lean=1.5 * math.sin(t * 2.4))
    W.rampa_dluga(st, 640 + 700)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.03, 1.0, 0.95))


# ---------- 67 ----------

@KL.klocek
def pudlo_gwiazdy(tyl=False, seed=3531):
    """Wielkie pudło: przód z namalowaną gwiazdą i wstążką; tył — ciemne wnętrze."""
    w, h = 340, 210
    k = (92, 143, 176)
    if tyl:
        return KL.sklej(w, 60, [(KL.R(4, 4, w - 4, 58), KL.sh(k, 0.4), dict(edge=2))], seed)
    return KL.sklej(w, h, [(KL.R(4, 6, w - 4, h - 3), k, dict(edge=3, shade=0.14)), (KL.R(4, 6, w - 4, 22), KL.sh(k, 1.15), dict(edge=1)), (KL.R(48, 6, 74, h - 3), (200, 107, 74), dict(edge=1)), (KL.R(w - 74, 6, w - 48, h - 3), (200, 107, 74), dict(edge=1)), (KL.P(RZ.pts_gwiazdy(w / 2, 116, 62)), (232, 190, 90), dict(edge=2))], seed)


@KL.klocek
def wieko(seed=3533):
    w, h = 366, 60
    k = (92, 143, 176)
    return KL.sklej(w, h, [(KL.R(4, 22, w - 4, h - 4), KL.sh(k, 1.12), dict(edge=2, shade=0.1)), (KL.R(60, 22, 86, h - 4), (200, 107, 74), dict(edge=1)), (KL.R(w - 86, 22, w - 60, h - 4), (200, 107, 74), dict(edge=1)), (KL.E(w / 2 - 22, 16, 24, 12), (200, 107, 74), dict(edge=1)), (KL.E(w / 2 + 22, 16, 24, 12), (200, 107, 74), dict(edge=1)), (KL.E(w / 2, 18, 9, 9), KL.sh((200, 107, 74), 0.8), dict(edge=1))], seed)


@KL.klocek
def aparat(seed=3535):
    return KL.sklej(90, 66, [(KL.R(30, 2, 60, 16), (64, 60, 62), dict(edge=1)), (KL.R(4, 12, 86, 62), (76, 72, 74), dict(edge=2, shade=0.1)), (KL.E(45, 38, 19, 19), (150, 156, 160), dict(edge=1)), (KL.E(45, 38, 12, 12), (50, 66, 84), dict(edge=1)), (KL.R(66, 18, 80, 27), (246, 236, 190), dict(edge=1))], seed)


def s_t_kupuja(st, w, t, T):
    ts, ti, tt = sl("t_kupuja", "stars"), sl("t_kupuja", "inspectors"), sl("t_kupuja", "tourists")
    A.kadr(st, t, T, "Z", na=(662, 430), ruch_="dojazd", seed=67, wejscie=(-30, 0, 0.7), wstrzas=[(ti, 4)])
    plac(st, t, xr=690)
    orkiestra(st, t, 330, gra=0.0, zdziw=ts + 0.1, tylko="tuba")
    X, yb = 640, 672
    YG = yb - 214  # górna krawędź pudła
    p = W.P_LALKI
    W.rz(st, t, "wnętrze pudła", pudlo_gwiazdy(True), X, YG + 34, w=338, p=p - 0.003, anchor=(0.5, 0.5))
    # wieko: burmistrz zdejmuje je i odstawia za siebie
    zd = A.gladko(A.okno(t, -0.3, 0.55))
    zagl = A.gladko(A.okno(t, ts - 0.25, ts + 0.05)) * (1 - A.gladko(A.okno(t, ti - 0.1, ti + 0.25)))
    xm = 446
    wx, wy = X - 60 * zd - 90 * zagl, YG + 18 - 78 * math.sin(math.pi * 0.5 * zd) + 120 * zagl
    odl = A.gladko(A.okno(t, ts - 0.35, ts + 0.1))
    szb = K.lalka(st, t, "burmistrz", "burmistrz", xm, h=366, glebia=-0.6, lean=10 * zagl - 3 * A.okno(t, ti, ti + 0.2), kiwa=14 * zagl, lift=8 * A.puls(t, ti, 0.06, 0.1, 0.2),
                  przod=(lambda s: ((X - 118 - 40 * zd) * (1 - odl) + (X - 150) * odl, (YG + 8 - 70 * zd) * (1 - odl) + (YG - 2) * odl)), tyl=(lambda s: (s["bark_tyl"][0] + 26 - 40 * odl, s["bark_tyl"][1] + 90)), mina=[(0.0, "radosc"), (ts, "zdziwienie"), (ti + 1.0, "neutral"), (tt + 0.3, "radosc")])
    if odl < 1:
        W.rz(st, t, "wieko", wieko(), X - 30 * zd - 200 * odl, YG + 20 - 84 * zd + 60 * odl, w=356, p=p + 0.004 if odl < 0.2 else p - 0.008, anchor=(0.5, 0.9), rot=-13 * zd - 62 * odl)
    else:
        W.rz(st, t, "wieko", wieko(), X - 230, YG - 4, w=356, p=p - 0.008, anchor=(0.5, 0.9), rot=-75)
    for i in range(5):  # tylko kurz
        r = KL.random.Random(60 + i)
        q = (t - ts - 0.02 * i) / 0.9
        if 0 < q < 1:
            st.put(KL.spr("kłąb pyłu", klab((232, 222, 196))), X + r.uniform(-90, 90), YG - 10 - 90 * q ** 0.6, p + 0.005, w=30 + 60 * q, anchor=(0.5, 0.5), rot=40 * i, alpha=0.8 * (1 - q), shadow=None)
    # z pudła wstaje kapelusz z płaszczem
    k = A.ruch(A.okno(t, ti - 0.12, ti + 0.4), 0.04, 0.08)
    if k > 0:
        K.lalka(st, t, "inspektor", "inspektor", X + 6, h=352, y=708 + 260 - 318 * k, rzad="w_pudle", glebia=0, przod=12, tyl=8, kiwa=10 * math.sin((t - ti - 0.6) * 2.4) * A.okno(t, ti + 0.5, ti + 0.9) * (1 - A.okno(t, tt, tt + 0.3)), twarz_zakryta=True)
    W.rz(st, t, "pudło z gwiazdą", pudlo_gwiazdy(), X, yb, w=340, p=p + 0.002, rodzaj="mebel", crop=False)
    W.rz(st, t, "podest pudła", KL.sklej(420, 60, [(KL.R(3, 3, 417, 57), (200, 107, 74), dict(edge=2, shade=0.1)), (KL.R(3, 3, 417, 14), (226, 150, 110), dict(edge=1))], 3537), X, yb - 4, w=430, p=p + 0.0022, anchor=(0.5, 0.0), rodzaj="mebel")
    # wycieczka z aparatami ustawia się za kapeluszem
    TUR = (("turysta", 856, 0.0), ("turystka", 942, 0.26), ("gosc_slomka", 1020, 0.5), ("gosc_pani", 1096, 0.72))
    for i, (kto, x, d) in enumerate(TUR):
        c = tt - 0.45 + d
        if t < c - 0.05:
            continue
        cc = A.chod(t, (c, x + 330), (c + 0.7, x))
        ap = A.gladko(A.okno(t, c + 0.7, c + 0.95))
        szk = K.lalka(st, t, f"turysta {i + 1}", kto, cc["x"], h=346 - 8 * (i % 2), flip=-1, hop=cc["hop"], lean=cc["lean"], glebia=0.4 - 0.25 * i, przod=(lambda s: (s["bark_przod"][0] - 30, s["bark_przod"][1] + 70 - 36 * ap)), tyl=(lambda s: (s["bark_tyl"][0] - 26, s["bark_tyl"][1] + 74 - 36 * ap)), mina=[(0.0, "radosc")])
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, f"aparat {i + 1}", aparat(), hx - 4, hy - 4, w=54, p=szk["p"] + 0.0026, anchor=(0.5, 0.5), rot=4 * math.sin(i))
        for j in range(3):
            tb = c + 0.98 + j * 0.52 + 0.11 * i
            q = (t - tb) / 0.16
            if 0 <= q < 1 and tb < T - 0.35:
                W.poswiata(st, hx - 4, hy - 14, 210, szk["p"] + 0.004, 0.75 * (1 - q), (1.0, 1.0, 0.94))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.03, 1.0, 0.95))


# ---------- 69 ----------

@KL.klocek
def sciana_okienek(seed=3541):
    """Parter ratusza z bliska: kamienne bloki i gzyms (okienka dokładane osobno)."""
    w, h = 1700, 560
    k = (238, 220, 176)
    im = KL.fasada(w, h, k, wzor="bloki", okna=(), drzwi=(), dach="plaski", dach_kol=(200, 107, 74), opaska=(250, 240, 214), cokol=(500, KL.sh(k, 0.82)), seed=seed)
    parts = [(KL.R(x, 60, x + 44, 500), KL.sh(k, 1.08), dict(edge=2, shade=0.2)) for x in (240, 830, 1420)] + [(KL.R(x - 8, 46, x + 52, 66), KL.sh(k, 1.12), dict(edge=1)) for x in (240, 830, 1420)]
    im.alpha_composite(KL.sklej(w, h, parts, seed + 1))
    return im


@KL.klocek
def kuchenka(seed=3543):
    w, h = 290, 220
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (214, 150, 110), dict(edge=0)), (KL.R(0, 60, w, 72), (150, 108, 74), dict(edge=1))] + [(KL.R(20 + 62 * i, 26, 56 + 62 * i, 62), ((206, 130, 78), (188, 116, 70), (240, 232, 214))[i % 3], dict(edge=1)) for i in range(4)] + [(KL.R(0, 170, w, h), (104, 108, 112), dict(edge=1))], seed)


def s_mia_uslugi(st, w, t, T):
    tu, ti = sl("mia_uslugi", "user"), sl("mia_uslugi", "industry")
    A.kadr(st, t, T, "PS", na=(610, 424), do=(690, 424), ruch_="przejazd", od=tu - 0.4, przez=1.8, seed=69, wejscie=(-40, 0, 0.9))
    W.niebo_barwy(st, (112, 160, 190), (250, 236, 196), chmury=(255, 250, 236), t=t, seed=3517)
    pf = P.wzgorza
    W.rz(st, t, "ściana ratusza", sciana_okienek(), 660, 606, w=1700, p=pf, rodzaj="dekoracja", crop=False)
    xc, xm, oy, ow = 440, 918, 196, 290
    for x, img in ((xc, KL.wnetrze_za_oknem(280, 230, (206, 222, 226), seed=3545)), (xm, kuchenka())):
        st.put(KL.spr(f"za okienkiem {x}", img), x, oy + 74, pf + 0.006, w=250, anchor=(0.5, 0.0), shadow=None)
    W.rz(st, t, "garnek w okienku", RZ.garnek(170, 110), xm + 40, oy + 236, w=92, p=pf + 0.007)
    for i in range(3):
        q = (t * 0.6 + i / 3) % 1
        st.put(KL.spr("kłąb pyłu", klab((250, 246, 236))), xm + 40 + 8 * math.sin(q * 5 + i), oy + 176 - 60 * q, pf + 0.0072, w=22 + 30 * q, anchor=(0.5, 0.5), alpha=0.6 * (1 - q), shadow=None)
    K.lalka(st, t, "urzędnik", "urzednik", xc + 34, h=300, y=oy + 262 + 118, flip=-1, rzad="okienka_ratusza", przod=(lambda s: (s["bark_przod"][0] - 40, s["bark_przod"][1] + 44 - 8 * math.sin(t * 4.5))), tyl=14, kiwa=8 * math.sin(t * 5.2) * (1 - A.okno(t, tu + 0.5, tu + 1.0)), mina=[(0.0, "neutral"), (tu + 0.6, "radosc")])
    for i, x in enumerate((xc, xm)):
        W.rz(st, t, f"lada okienka {i + 1}", KL.sklej(280, 140, [(KL.R(10, 0, 270, 138), (214, 190, 146), dict(edge=2, shade=0.12)), (KL.R(34, 26, 246, 116), (226, 204, 162), dict(edge=1)), (KL.R(0, 0, 280, 16), (200, 107, 74), dict(edge=2))], 3547), x, oy + 282, w=300, p=pf + 0.012, anchor=(0.5, 0.0), rodzaj="dekoracja")
    for nazwa, x, nap in (("okienko CUSTOMERS", xc, "CUSTOMERS"), ("okienko MENU", xm, "MENU")):
        W.rz(st, t, nazwa, okienko(nap, (200, 107, 74), (60, 96, 120)), x, oy, w=ow, p=pf + 0.011, anchor=(0.5, 0.0), rodzaj="dekoracja", napisy=t < tu, oprocz=("chorągiewki",))
    st.put(KL.spr("bruk placu", KL.podloga(3200, 220, "kamien", (226, 206, 168), seed=3518)), 700, 598, P.drzewa, w=3200, anchor=(0.5, 0.0), shadow=None)
    W.rz(st, t, "chorągiewki", choragiewki(), 660, 120, w=1300, p=W.P_LALKI - 0.05, anchor=(0.5, 0.0), rot=0.6 * math.sin(t * 1.6), rodzaj="dekoracja")
    # kolejka: Bras pierwszy, za nim klienci; strażnik przestawia go do MENU
    prz = (tu + 0.05, tu + 1.25)
    chb = A.chod(t, (prz[0], 356), (prz[1], 716), krok=9.0)
    chs = A.chod(t, (0.4, 1210), (2.3, 640), (tu - 0.7, 640), (tu - 0.2, 470), (prz[0], 470), (prz[1], 836), krok=9.0)
    fs = -1 if t < prz[0] else 1
    trz = A.gladko(A.okno(t, tu - 0.22, tu + 0.02)) * (1 - A.gladko(A.okno(t, prz[1], prz[1] + 0.25)))
    puka = 7 * math.sin(t * 13) * (1 - A.okno(t, 1.2, 1.5))
    pok = A.puls(t, 1.7, 0.25, 1.2, 0.4)
    da = A.gladko(A.okno(t, ti - 0.35, ti + 0.05))
    bh = (716 + 58, 560)  # gdzie chochla przechodzi z ręki do ręki
    bierze = A.gladko(A.okno(t, ti - 0.15, ti + 0.1))
    szb = K.lalka(st, t, "Bras", "bras", chb["x"], h=352, hop=chb["hop"], lean=chb["lean"] + 3 * trz, przod=(lambda s: ((s["bark_przod"][0] + 54 + puka * 0.5) * (1 - trz) * (1 - bierze) + (s["bark_przod"][0] + 60) * trz * (1 - bierze) + bh[0] * bierze, (s["bark_przod"][1] + 20 + puka - 10 * pok + 40 * A.okno(t, 1.3, 1.6) * (1 - pok)) * (1 - trz) * (1 - bierze) + (s["bark_przod"][1] + 52) * trz * (1 - bierze) + bh[1] * bierze)), tyl=12, kiwa=-6 * pok, mina=[(0.0, "neutral"), (tu, "zdziwienie"), (ti + 0.1, "zlosc")])
    hb = szb["przod"]["dlon"]
    szs = K.lalka(st, t, "strażnik", "straznik", chs["x"], h=360, flip=fs, hop=chs["hop"], lean=chs["lean"] * 1.0, glebia=0.35,
                  tyl=(lambda s: (hb[0] - 22, hb[1] - 4)) if trz > 0.02 and fs > 0 else (lambda s: (s["bark_tyl"][0] + s["flip"] * 14, s["bark_tyl"][1] + 92)),
                  przod=(lambda s: (s["bark_przod"][0] - 36 + (hb[0] + 6 - s["bark_przod"][0] + 36) * trz, s["bark_przod"][1] + 78 + (hb[1] - s["bark_przod"][1] - 78) * trz)) if fs < 0 else (lambda s: (s["bark_przod"][0] + 26, s["bark_przod"][1] + 88)), mina=[(0.0, "neutral"), (ti, "radosc")]) if t < ti - 0.45 else \
        K.lalka(st, t, "strażnik", "straznik", chs["x"] + 14, h=360, flip=-1, glebia=0.35, przod=(lambda s: ((s["bark_przod"][0] - 26) * (1 - da) + (bh[0] + 16) * da, (s["bark_przod"][1] + 92) * (1 - da) + (bh[1] + 2) * da)), tyl=10, mina=[(0.0, "radosc")])
    if t > ti - 0.45:  # chochla: z dłoni strażnika do dłoni Brasa
        hs = szs["przod"]["dlon"]
        m = A.gladko(A.okno(t, ti - 0.02, ti + 0.16))
        x, y = hs[0] + (hb[0] - hs[0]) * m, hs[1] + (hb[1] - hs[1]) * m
        W.rz(st, t, "chochla", RZ.chochla(200), x, y, h=132, p=W.P_PRZOD + 0.002, anchor=(0.5, 0.3), rot=-14 * (1 - m) + 10 * m)
    for i, (kto, x0, x1, h) in enumerate((("gosc_dama", 226, 336, 330), ("gosc_mlody", 112, 220, 344))):
        cc = A.chod(t, (tu + 0.7 + 0.15 * i, x0), (tu + 1.3 + 0.15 * i, x1))
        K.lalka(st, t, f"kolejka {i + 1}", kto, cc["x"], h=h, hop=cc["hop"], lean=cc["lean"], glebia=-0.3 - 0.2 * i, przod=14, tyl=8, kiwa=3 * math.sin(t * 2 + i), mina=[(0.0, "neutral"), (tu + 0.4, "zdziwienie")])
    # słupki kolejkowe na oponach
    for i, x in enumerate((150, 292, 580)):
        W.rz(st, t, f"opona podstawa słupka {i + 1}", RZ.opona_lezy(300, 100), x, 716, w=112, p=W.P_PRZOD + 0.001)
        W.rz(st, t, f"słupek {i + 1}", slupek(), x, 706, h=176, p=W.P_PRZOD + 0.0012)
    W.nitka(st, t, "sznur kolejki", [(150 + 142 * i / 10, 566 + 24 * 4 * (i / 10) * (1 - i / 10)) for i in range(11)], W.P_PRZOD + 0.0011, width=8, color=(200, 107, 74), alpha=1.0)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.03, 1.0, 0.95))
