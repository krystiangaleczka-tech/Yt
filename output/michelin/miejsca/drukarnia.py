"""Drukarnia: prasa z kołem zamachowym z opony w 1900 roku, strona pełna krzyczących ogłoszeń i zimna hala z 2011.

Stałe: prasa (albo jej współczesna wnuczka), koło zamachowe z opony, taśma z książkami.
"""
import math

import rzeczy as RZ
import wspolne as W
from trakt import klab
from wspolne import A, K, KL, sl


@KL.klocek
def prasa(seed=2001):
    """Żeliwna prasa drukarska: rama, walce, korba, stół; koło zamachowe (oś (0,24; 0,5)) kładzie osobno opona."""
    w, h = 460, 380
    z = (70, 84, 98)
    parts = [(KL.R(60, 340, 420, 378), KL.sh(z, 0.7), dict(edge=2)), (KL.P([(84, 344), (104, 60), (150, 60), (160, 344)]), z, dict(edge=2, shade=0.2)), (KL.P([(316, 344), (326, 60), (372, 60), (394, 344)]), z, dict(edge=2, shade=0.2)), (KL.R(80, 40, 396, 78), KL.sh(z, 1.15), dict(edge=2)),
             (KL.E(238, 30, 60, 24), KL.sh(z, 0.9), dict(edge=2)), (KL.R(140, 110, 336, 158), (168, 170, 166), dict(edge=2, shade=0.25)), (KL.R(140, 168, 336, 214), (150, 152, 150), dict(edge=2, shade=0.25)), (KL.R(108, 232, 450, 256), (150, 108, 68), dict(edge=2)),
             (KL.E(110, 190, 26, 26), (196, 160, 96), dict(edge=2)), (KL.E(350, 134, 20, 20), (196, 160, 96), dict(edge=2)), (KL.E(350, 190, 20, 20), (196, 160, 96), dict(edge=2))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(206, 176, 110, 255)) for x in (96, 384) for y in (52, 66)])


@KL.klocek
def tasma(w=420, seed=2003):
    h = 110
    parts = [(KL.R(6, 10, w - 6, 30), (92, 70, 54), dict(edge=2))] + [(KL.R(x, 28, x + 12, h), (96, 104, 104), dict(edge=1)) for x in (40, w - 56)] + [(KL.E(x, 20, 13, 13), (176, 150, 96), dict(edge=1)) for x in (16, w - 16)]
    return KL.sklej(w, h, parts, seed)


def lezy(st, t, nazwa, x, y, p, rot=0.0, w=84, img=None):
    from garaz import gruby_grzbiet
    W.rz(st, t, nazwa, img or gruby_grzbiet(), x, y, w=w, p=p, rot=rot)


def hala_1900(st, seed=2005):
    W.wnetrze(st, (66, 80, 94), wzor="cegla", wzor_kolor=(58, 70, 82), gzyms=(-20, (92, 74, 60)), cokol=(560, (48, 58, 68)), okna=[((80, -30, 260, 150), (92, 74, 60), (3, 2), KL.widok(300, 300, "miasto", "dzien", seed=seed)), ((900, -30, 1080, 150), (92, 74, 60), (3, 2), KL.widok(300, 300, "miasto", "dzien", seed=seed + 1))], podl=("deski", (142, 112, 82)), seed=seed)


def s_h1_ksiazki(st, w, t, T):
    tt, tw = sl("h1_ksiazki", "thousand"), sl("h1_ksiazki", "twelve")
    t12 = [tw + 0.10 * i for i in range(12)]
    ts = tw + 1.55  # auto siada
    A.kadr(st, t, T, "PS", na=(470, 430), do=(890, 430), ruch_="panorama", seed=13, od=tt + 0.3, przez=2.2, wejscie=(-40, 0, 0.8), wstrzas=[(ts + 0.12, 10)])
    hala_1900(st)
    rytm = 4 * abs(math.sin(t * 9))
    W.rz(st, t, "prasa", prasa(), 330, 690 + 0.4 * rytm, h=430, p=W.P_LALKI - 0.03, rodzaj="mebel")
    W.opona(st, t, "koło zamachowe", 206, 470, 220, p=W.P_LALKI - 0.026, droga=t * 760)
    arkusz_x = (t * 130) % 80
    for i in range(3):  # arkusze wychodzą spod walców
        W.rz(st, t, f"arkusz {i}", RZ.kartka(150, 120, pasy=4), 330 + arkusz_x, 534 - 3 * i, w=120, p=W.P_LALKI - 0.0294 + 0.0001 * i, sy=0.16)
    W.rz(st, t, "taśma", tasma(), 616, 684, w=360, p=W.P_LALKI - 0.02, rodzaj="mebel")
    yt = 684 - 86
    # książki jadą na taśmie, od „thousand” zlatują z niej łukiem na rosnący stos
    okr = 0.42
    vt = 160.0
    kon = 790
    P_STOS = [(864 + 74 * (j % 2) + 6 * math.sin(j * 1.7), 690 - 17 * (j // 2)) for j in range(16)]
    n0 = 6
    for j in range(n0):  # stos, który już leży
        lezy(st, t, f"książka w stosie {j + 1}", *P_STOS[j], p=W.P_LALKI - 0.012 + 0.0002 * j, rot=3 * math.sin(j * 2.1), w=78)
    for j in range(24):
        t0 = -1.6 + okr * j  # chwila wejścia na taśmę
        q = t - t0
        if q < 0:
            continue
        x = 462 + vt * q
        if x < kon:
            lezy(st, t, f"książka na taśmie {j + 1}", x, yt - 1.5 * abs(math.sin(q * 14)), p=W.P_LALKI - 0.0192, w=78)
        else:
            f = (x - kon) / vt / 0.5
            m = j - 4
            k = n0 + max(0, m) if m >= 0 else None
            if k is None or k >= len(P_STOS):
                k = len(P_STOS) - 1 if k else n0
            if f < 1:
                X, Y = P_STOS[min(k, 15)]
                lezy(st, t, f"książka na taśmie {j + 1}", kon + (X - kon) * f, yt + (Y - yt) * f * f - 90 * math.sin(math.pi * f), p=W.P_LALKI - 0.008, rot=360 * f, w=78)
            else:
                X, Y = P_STOS[min(k, 15)]
                lezy(st, t, f"książka na taśmie {j + 1}", X, Y, p=W.P_LALKI - 0.012 + 0.0002 * k, rot=3 * math.sin(k * 2.1), w=78)
    # auto z kierowcą: prosi o jedną, dostaje dwanaście, resory siadają
    siad = A.ruch(A.okno(t, ts, ts + 0.22), 0.0, 0.10)
    waga = sum(1 for c in t12 if t > c + 0.3)
    prosi = A.gladko(A.okno(t, tw - 0.75, tw - 0.35)) * (1 - A.gladko(A.okno(t, tw + 0.3, tw + 0.7)))
    xa = 1190
    opad = 0.7 * waga + 24 * siad
    au = W.auto(st, t, "auto", xa, 690, 216, kolor=(150, 62, 46), droga=0.0, sx=-1.0, skok=-opad, ludzie=[("kierowca", 0.40, dict(h=226, flip=-1, lean=-3, przod=(lambda s: (s["bark_przod"][0] - 42 - 34 * prosi, s["bark_przod"][1] + 40 - 66 * prosi)), tyl=20, kiwa=-10 * prosi + 12 * A.okno(t, ts, ts + 0.2), mina=[(0.0, "neutral"), (tw - 0.7, "radosc"), (tw + 0.35, "zdziwienie"), (ts, "strach")]))])
    kx = xa + 34
    ky = au["gora"] + 216 * 0.46
    for i, c in enumerate(t12):
        f = (t - c) / 0.3
        X, Y = kx - 76 + (5 if i % 2 else -4), ky + 8 + opad - 11.5 * i
        if 0 < f < 1:
            lezy(st, t, f"książka dla kierowcy {i + 1}", X - 130 * (1 - f), Y - 300 * (1 - f * f), p=W.P_LALKI + 0.003 + 0.0002 * i, rot=-70 * (1 - f), w=62)
        elif f >= 1:
            lezy(st, t, f"książka dla kierowcy {i + 1}", X, Y + 2 * math.exp(-8 * (t - c - 0.3)), p=W.P_LALKI + 0.003 + 0.0002 * i, rot=2.5 * math.sin(i * 1.9), w=62)
    if t > ts:
        for s, x in ((-1, au["tyl"]), (1, au["przod"])):
            q = A.okno(t, ts + 0.08, ts + 0.7)
            if 0 < q < 1:
                st.put(KL.spr("kłąb pyłu", klab((196, 186, 172))), x - 20 * s + 50 * s * q * -1, 690 - 18 * q, W.P_LALKI + 0.006, w=40 + 70 * q, anchor=(0.5, 0.5), alpha=0.8 * (1 - q), shadow=(1, 2, 3, 0.2))
    W.snop(st, 330, -40, 600, p=W.P_LALKI - 0.034, kolor=(255, 240, 208), alpha=0.3)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.06, extra=(1.02, 1.0, 0.96))


# ---------- strona ogłoszeń ----------

OGL = (("SOAP", (222, 160, 140), "melonik"), ("TONIC", (150, 176, 150), "cylinder"), ("CORSETS", (226, 196, 130), None), ("HATS", (160, 170, 190), "slomkowy"), ("WINE", (190, 120, 116), "beret"), ("PIANOS", (206, 184, 150), "cylinder"), ("BOOTS", (176, 150, 176), "melonik"), ("CIGARS", (190, 166, 120), "kapelusz"))


@KL.klocek
def ramka_ogl(i=0, w=190, h=236, seed=2011):
    """Ramka ogłoszenia z podpisem towaru (bez sprzedawcy)."""
    naz, tlo, _ = OGL[i % len(OGL)]
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (78, 74, 68), dict(edge=2)), (KL.R(11, 11, w - 11, h - 52), tlo, dict(edge=1, kind="gladki")), (KL.R(11, h - 46, w - 11, h - 11), (240, 230, 206), dict(edge=1))], seed + i)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h - 28), naz, min(29, 165 / len(naz) * 1.45), (52, 46, 42), waga=900))


@KL.klocek
def glowa_ogl(i=0, usta=0, seed=2021):
    """Wąsaty sprzedawca z ryciny: popiersie; usta 0 — zamknięte, 1 — krzyczy."""
    w, h = 170, 190
    kap = OGL[i % len(OGL)][2]
    r = KL.random.Random(seed + i)
    sk = ((240, 208, 176), (226, 186, 150), (246, 218, 190))[i % 3]
    wl = ((60, 46, 40), (150, 92, 52), (96, 92, 90), (40, 36, 38))[i % 4]
    ub = ((70, 84, 98), (120, 62, 54), (86, 104, 82), (92, 76, 104))[(i + 1) % 4]
    parts = [(KL.P([(14, h - 2), (26, 140), (62, 122), (108, 122), (144, 140), (156, h - 2)]), ub, dict(edge=2)), (KL.P([(68, 122), (102, 122), (85, 160)]), (244, 238, 224), dict(edge=1)), (KL.P([(70, 128), (85, 136), (100, 128), (100, 146), (85, 138), (70, 146)]), (170, 60, 50), dict(edge=1)),
             (KL.E(85, 82, 34, 42), sk, dict(edge=2)), (KL.E(50, 84, 7, 10), sk, dict(edge=1)), (KL.E(120, 84, 7, 10), sk, dict(edge=1))]
    if usta:
        parts += [(KL.E(85, 106, 13, 14), (92, 34, 34), dict(cien=0.1)), (KL.E(85, 113, 8, 5), (206, 96, 90), dict(cien=0.0))]
    parts += [(KL.P([(85, 88), (110, 90), (124, 80), (114, 100), (92, 98), (85, 95), (78, 98), (56, 100), (46, 80), (60, 90)]), wl, dict(edge=1))]
    parts += [(KL.E(72, 74, 4, 5), (36, 30, 28), dict(cien=0.0)), (KL.E(98, 74, 4, 5), (36, 30, 28), dict(cien=0.0)), (KL.L([(63, 64 - 3 * usta), (78, 66 - 6 * usta)], 4), wl, dict(cien=0.0)), (KL.L([(92, 66 - 6 * usta), (107, 64 - 3 * usta)], 4), wl, dict(cien=0.0))]
    kk = ((58, 50, 52), (62, 58, 66), (222, 196, 132), (120, 46, 52))[(0 if kap in ("melonik", "kapelusz") else 1 if kap == "cylinder" else 2 if kap == "slomkowy" else 3)]
    if kap in ("melonik", "kapelusz"):
        parts += [(KL.E(85, 42, 34, 26), kk, dict(edge=2)), (KL.R(44, 44, 126, 54), kk, dict(edge=2))]
    elif kap == "cylinder":
        parts += [(KL.R(56, 2, 114, 46), kk, dict(edge=2)), (KL.R(40, 44, 130, 54), kk, dict(edge=2))]
    elif kap == "slomkowy":
        parts += [(KL.R(56, 22, 114, 46), kk, dict(edge=2)), (KL.R(56, 36, 114, 46), (150, 60, 50), dict(cien=0.1)), (KL.R(38, 44, 132, 53), kk, dict(edge=2))]
    elif kap == "beret":
        parts += [(KL.E(80, 42, 44, 17), kk, dict(edge=2))]
    else:
        parts += [(KL.P([(52, 66), (56, 40), (85, 32), (114, 40), (118, 66), (100, 50), (85, 54), (70, 50)]), wl, dict(edge=1))]
    return KL.sklej(w, h, parts, seed + i)


@KL.klocek
def dlon_ogl(seed=2031):
    return KL.sklej(34, 34, [(KL.M(KL.E(17, 20, 11, 11), KL.R(8, 4, 13, 18), KL.R(14, 2, 19, 18), KL.R(20, 4, 25, 18)), (240, 208, 176), dict(edge=1))], seed)


def ogloszenie(st, t, i, x, y, h, p, rot=0.0, wych=0.0, krzyk=True, faza=0.0, nazwa=None):
    """Ogłoszenie na papierze: ramka, a z niej głośny sprzedawca (wych — jak daleko się wychyla). (x, y) — środek ramki."""
    k = h / 236
    nazwa = nazwa or f"ogłoszenie {i}"
    W.rz(st, t, nazwa, ramka_ogl(i), x, y, h=h, p=p, anchor=(0.5, 0.5), rot=rot)
    otw = krzyk and math.sin(t * 13 + faza * 2.3) > -0.2
    dx, dy = W.SW._off(0, (56 - 46 * wych) * k, rot)
    sk = 1.0 + 0.32 * wych
    W.rz(st, t, nazwa + " sprzedawca", glowa_ogl(i, int(otw)), x + dx, y + dy + 6 * k, w=142 * k * sk, p=p + 0.0008 + 0.004 * wych, anchor=(0.5, 1.0), rot=rot + (5 * math.sin(t * 9 + faza) if krzyk else 0), rodzaj="dekoracja")


@KL.klocek
def strona_gazety(seed=2041):
    """Ściana-strona: szpalty liter i linie od podłogi do sufitu."""
    w, h = 2600, 760
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (232, 222, 196), dict(edge=0, contrast=0.6))], seed)

    def rys(d):
        r = KL.random.Random(seed)
        for x in range(30, w, 220):
            d.line([(x - 12, 10), (x - 12, h - 10)], fill=(150, 142, 124, 255), width=3)
            for y in range(20, h, 15):
                d.line([(x, y), (x + r.uniform(120, 192), y)], fill=(172, 164, 144, 255), width=4)
    return KL.warstwa(im, rys)


def s_h2_reklamy(st, w, t, T):
    te, ta = sl("h2_reklamy", "editions"), sl("h2_reklamy", "advertisers")
    A.kadr(st, t, T, "PP", na=(380, 400), do=(900, 400), ruch_="panorama", seed=21, od=te - 0.3, przez=2.6, wejscie=(-30, 0, 0.7))
    st.put(KL.spr("strona ogłoszeń", strona_gazety()), 700, -80, W.P_SC, w=2600, anchor=(0.5, 0.0), shadow=None)
    W.podloga(st, KL.podloga(2600, 200, "deski", (150, 120, 88), seed=2043))
    p = W.P_SC + 0.01
    POZ = ((40, 150, 0), (260, 170, 1), (480, 140, 2), (700, 166, 3), (1180, 150, 4), (1400, 168, 6), (30, 430, 7), (250, 450, 4), (470, 420, 6), (690, 446, 1), (1190, 436, 0), (1410, 452, 2))
    for j, (x, y, i) in enumerate(POZ):
        ogloszenie(st, t, i, x, y, 236, p + 0.0001 * j, rot=(-2, 1.5, -1, 2)[j % 4] + 1.2 * math.sin(t * 7 + j), faza=j * 1.7, nazwa=f"ogłoszenie {j + 1}")
    # najgłośniejszy wychyla się do pasa
    wy = A.ruch(A.okno(t, ta - 0.25, ta + 0.3), 0.08, 0.10)
    ogloszenie(st, t, 5, 940, 380, 400, p + 0.004, rot=1.0 * math.sin(t * 8), wych=wy, faza=0.4, nazwa="najgłośniejszy")
    if wy > 0.1:
        for s in (-1, 1):
            W.rz(st, t, f"dłoń sprzedawcy {s}", dlon_ogl(), 940 + s * (150 + 10 * math.sin(t * 9 + s)), 452 - 96 * wy + 8 * math.sin(t * 11 + s), w=54, p=p + 0.012, anchor=(0.5, 0.5), rot=20 * s)
    # André idzie wzdłuż strony i zasłania uszy; w rogu prasa z kołem z opony
    W.opona(st, t, "koło zamachowe", 214, 596, 190, p=W.P_LALKI - 0.02, droga=-t * 420)
    W.rz(st, t, "stojak koła", KL.sklej(120, 130, [(KL.P([(50, 4), (70, 4), (112, 128), (8, 128)]), (70, 84, 98), dict(edge=2))], 2045), 214, 700, w=120, p=W.P_LALKI - 0.021)
    ch = A.chod(t, (-0.4, 356), (ta - 0.2, 690), (T, 700))
    odch = A.puls(t, ta, 0.12, 0.8, 0.4)
    K.lalka(st, t, "andre", "andre", ch["x"] - 34 * A.gladko(A.okno(t, ta, ta + 0.3)), h=310, hop=ch["hop"], lean=ch["lean"] - 9 * odch, przod=(lambda s: (s["bark_przod"][0] + 36, s["bark_przod"][1] - 34 + 3 * math.sin(t * 12))), tyl=(lambda s: (s["bark_tyl"][0] - 34, s["bark_tyl"][1] - 34)), lokiec=("gora", "gora"), kiwa=4 * math.sin(t * 9), mina=[(0.0, "strach"), (te + 0.4, "zlosc"), (ta, "zdziwienie")])
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.02, 1.0, 0.96))


def s_h2_cena(st, w, t, T):
    t7, th = sl("h2_cena", "seven"), sl("h2_cena", "threw")
    A.kadr(st, t, T, "PS", na=(620, 420), ruch_="dojazd", seed=22, wejscie=(-40, 0, 0.8), wstrzas=[(t7, 8)])
    OK_ = (846, 130, 1066, 470)
    W.wnetrze(st, (222, 210, 182), wzor="pasy", wzor_kolor=(214, 201, 172), gzyms=(-20, (120, 96, 76)), cokol=(560, (132, 108, 84)), okna=[], drzwi_=[OK_], opaska=(120, 96, 76), podl=("deski", (150, 120, 88)), seed=2051)
    st.put(KL.spr("ulica za oknem", KL.widok(300, 420, "ulica", "dzien", seed=2053)), 956, 104, W.P_WIDOK, w=290, anchor=(0.5, 0.0), shadow=None)
    W.rz(st, t, "parapet", KL.sklej(280, 30, [(KL.R(2, 4, 278, 27), (138, 110, 84), dict(edge=2))], 2055), 956, 484, w=268, p=W.P_SC + 0.03, rodzaj="dekoracja")
    # koło zamachowe prasy w rogu
    W.rz(st, t, "prasa", prasa(), 150, 700, h=360, p=W.P_LALKI - 0.04, rodzaj="mebel")
    W.opona(st, t, "koło zamachowe", 250, 560, 190, p=W.P_LALKI - 0.036, droga=t * 260)
    # tabliczka 7 FRANCS: Édouard przybija ją do ściany
    ud = [t7 - 1.32, t7 - 0.66, t7]
    ost = [c for c in ud if c <= t]
    nast = [c for c in ud if c > t]
    zam = (A.gladko(A.okno(t, ost[-1] + 0.05, ost[-1] + 0.35)) if ost else 1.0) * (A.gladko(A.okno(nast[0] - t, 0.0, 0.14)) if nast else 0.0)
    if not nast:
        zam = 0.0
    wis = 12 * (1 - A.okno(t, t7 - 0.02, t7 + 0.02)) + 5 * math.sin((t - t7) * 20) * math.exp(-5 * max(0, t - t7)) * (t > t7)
    W.rz(st, t, "tabliczka ceny", RZ.tabliczka(300, 130, "7 FRANCS", tlo=(246, 236, 208), kolor=(181, 64, 46), ramka=(78, 74, 68)), 520, 236, w=252, p=W.P_SC + 0.02, anchor=(0.5, 0.2), rot=wis, napisy=t > t7 + 0.5, oprocz=("edouard", "młotek"))
    if t > t7 - 1.4:
        W.rz(st, t, "gwóźdź", KL.sklej(20, 20, [(KL.E(10, 10, 8, 8), (110, 106, 104), dict(edge=1))], 2057), 520, 242, w=13, p=W.P_SC + 0.022, anchor=(0.5, 0.5))
    from garaz import mlotek
    opu = A.gladko(A.okno(t, t7 + 0.35, t7 + 0.8))
    cel = (470 - 46 * zam, 300 - 40 * zam)
    szk = K.lalka(st, t, "edouard", "edouard", 408, h=336, przod=(lambda s: (cel[0] + (s["bark_przod"][0] + 34 - cel[0]) * opu, max(cel[1], s["bark_przod"][1] - 92) + (s["bark_przod"][1] + 88 - max(cel[1], s["bark_przod"][1] - 92)) * opu)), tyl=14, lift=24 * (1 - opu), kiwa=-8 * (1 - opu) + 6 * A.okno(t, th, th + 0.3), flip=1, mina=[(0.0, "zlosc"), (t7 + 0.1, "radosc")])
    W.w_dloni(st, t, "młotek", mlotek(), szk, (0.5, 0.88), 96, rot=62 - 74 * zam + 70 * opu, napis=False)
    # André wyrzuca krzyczące ramki przez okno: łapie z kosza i rzuca
    rz_ = [th - 1.1, th - 0.45, th + 0.2, th + 0.8]
    xa = 756
    LOT = 0.62
    zamach = A.puls(t, min(rz_, key=lambda c: abs(t - c)) - 0.32, 0.22, 0.06, 0.25)
    wych = max(A.puls(t, c - 0.05, 0.1, 0.05, 0.25) for c in rz_)
    stos = [i for i, c in enumerate(rz_) if t < c - 0.30]
    for j, i in enumerate(stos):  # ramki czekają pod ścianą, wrzeszczą
        ogloszenie(st, t, (0, 3, 1, 6)[i], 640 + 26 * (j % 2), 640 - 12 * j, 116, W.P_LALKI - 0.012 - 0.0012 * j, rot=(-9, 7, -4, 10)[i] + 2 * math.sin(t * 11 + i), faza=i, nazwa=f"ramka {i + 1}")
    K.lalka(st, t, "andre", "andre", xa, h=336, przod=(lambda s: (s["bark_przod"][0] + 30 + 66 * wych - 40 * zamach * (1 - wych), s["bark_przod"][1] + 70 - 112 * wych - 40 * zamach * (1 - wych))), tyl=(lambda s: (s["bark_tyl"][0] + 26 + 60 * wych - 40 * zamach * (1 - wych), s["bark_tyl"][1] + 76 - 96 * wych - 40 * zamach * (1 - wych))), lean=9 * wych - 4 * zamach * (1 - wych), mina=[(0.0, "neutral"), (th - 1.2, "zlosc"), (th + 1.2, "radosc")])
    for i, c in enumerate(rz_):
        naz = f"ramka {i + 1}"
        id_ = (0, 3, 1, 6)[i]
        if c - 0.30 <= t < c:
            k = A.gladko((t - c + 0.30) / 0.30)
            ogloszenie(st, t, id_, 652 + 236 * k, 640 - 262 * k, 116, W.P_LALKI - 0.006, rot=-20 * (1 - k), faza=i, nazwa=naz)
        elif c <= t < c + LOT:
            k = (t - c) / LOT
            zas = k > 0.45
            ogloszenie(st, t, id_, 888 + 92 * k, 378 - 120 * math.sin(math.pi * min(1, k * 0.9)) + 210 * k * k, 116 * (1 - 0.42 * k), (W.P_WIDOK + 0.03) if zas else W.P_LALKI + 0.006, rot=300 * k, faza=i, nazwa=naz)
    # ostatni trzyma się framugi, a potem już nie
    tl = th + 0.95
    puszcza = T - 0.95
    if t >= tl:
        k = A.gladko(A.okno(t, tl, tl + 0.3))
        sp = max(0.0, t - puszcza)
        y = 400 + 5 * math.sin(t * 9) * (sp == 0) + 900 * sp ** 2
        ogloszenie(st, t, 5, 940 + 6 * math.sin(t * 7), y, 150 * (0.6 + 0.4 * k), W.P_WIDOK + 0.034, rot=6 * math.sin(t * 6) + 30 * sp, faza=2.0, nazwa="ostatni sprzedawca", wych=0.3)
        if sp == 0:
            for s in (-1, 1):
                W.rz(st, t, f"dłoń ostatniego {s}", dlon_ogl(), 940 + s * 58, 466, w=32, p=W.P_SC + 0.034, anchor=(0.5, 0.5), rot=12 * math.sin(t * 13 + s))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.02, 1.0, 0.95))


# ---------- 2011 ----------

@KL.klocek
def maszyna_dzis(seed=2061):
    """Współczesna linia drukarska: długie szare moduły z pulpitami i szybą, tor taśmy pod spodem."""
    w, h = 1500, 330
    parts = [(KL.R(0, 250, w, 280), (70, 82, 86), dict(edge=2))]
    for i in range(5):
        x = 10 + i * 298
        k = (196, 204, 204) if i % 2 else (180, 190, 190)
        parts += [(KL.R(x, 34 + 22 * (i % 2), x + 280, 252), k, dict(edge=2, shade=0.12)), (KL.R(x + 24, 66 + 22 * (i % 2), x + 176, 150), (92, 108, 112), dict(edge=1)), (KL.R(x + 200, 74 + 22 * (i % 2), x + 256, 116), (60, 72, 76), dict(edge=1))]
        parts += [(KL.E(x + 212 + 16 * j, 138 + 22 * (i % 2), 5, 5), ((90, 170, 110), (226, 185, 59), (190, 70, 60))[j], dict(cien=0.1)) for j in range(3)]
        parts.append((KL.R(x + 20, 278, x + 40, h), (70, 82, 86), dict(edge=1)))
        parts.append((KL.R(x + 24, 196, x + 256, 206), (226, 185, 59), dict(cien=0.1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def dzwignia_stop(seed=2063):
    """Drążek dźwigni z czerwoną gałką (obrót u dołu)."""
    return KL.sklej(50, 150, [(KL.R(20, 30, 30, 148), (160, 168, 170), dict(edge=1)), (KL.E(25, 24, 21, 21), (196, 62, 50), dict(edge=2, shade=0.2))], seed)


@KL.klocek
def pulpit_stop(seed=2065):
    w, h = 190, 250
    im = KL.sklej(w, h, [(KL.P([(14, 60), (w - 14, 60), (w - 4, h), (4, h)]), (120, 134, 138), dict(edge=2, shade=0.14)), (KL.R(8, 44, w - 8, 66), (92, 104, 108), dict(edge=2)), (KL.R(38, 92, w - 38, 142), (226, 185, 59), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 117), "STOP", 38, (60, 44, 40), waga=900))


def s_kasa_zostaje(st, w, t, T):
    te, tc, tp = sl("kasa_zostaje", "easy"), sl("kasa_zostaje", "company"), sl("kasa_zostaje", "printing")
    A.kadr(st, t, T, "PB", na=(470, 440), do=(700, 420), typ_do="PP", ruch_="przejazd", od=tp - 0.75, przez=1.1, seed=62, wejscie=(-30, 0, 0.9))
    W.wnetrze(st, (174, 184, 186), wzor="blacha", wzor_kolor=(162, 173, 175), gzyms=(-20, (93, 107, 110)), cokol=(570, (93, 107, 110)), podl=("beton", (150, 158, 160)), seed=2067)
    for i, x in enumerate((240, 700, 1160)):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (226, 236, 238)), h=70, y=30, swiatlo_=(0.86, 0.95, 1.0), alpha=0.3, w_swiatla=520)
    rusza = A.okno(t, tp + 0.02, tp + 0.5)
    drz = 1.6 * math.sin(t * 60) * (tp < t < tp + 0.35)
    W.rz(st, t, "maszyna", maszyna_dzis(), 1010 + drz, 676, w=1240, p=W.P_LALKI - 0.04, rodzaj="mebel", crop=False)
    dr = 520 * max(0.0, t - tp - 0.02) * (0.3 + 0.7 * rusza)
    W.opona(st, t, "koło zamachowe", 836, 562, 156, p=W.P_LALKI - 0.036, felga="stal", droga=dr)
    # książki na taśmie: przed rozruchem stoją, potem jadą
    for i in range(12):
        x = 470 + (i * 104 + dr * 0.55) % 1180
        W.rz(st, t, f"książka na taśmie {i + 1}", RZ.ksiazka(120, 170, 16), x, 612, h=62, p=W.P_LALKI - 0.0352, rot=1.5 * math.sin(t * 20 + i) * rusza)
    for i, x in enumerate((1180, 60)):
        for j in range(3):
            W.rz(st, t, f"paleta {i} {j}", KL.karton(170, 84, napis_="GUIDE", seed=2069 + j), x, 700 - 78 * j, w=160, p=W.P_LALKI - 0.012 + 0.0004 * j, rodzaj="dekoracja")
    # pulpit z dźwignią STOP i kierownik
    W.rz(st, t, "pulpit", pulpit_stop(), 520, 706, h=236, p=W.P_LALKI + 0.004, rodzaj="mebel")
    dy = 706 - 236 + 52
    W.rz(st, t, "dźwignia STOP", dzwignia_stop(), 520, dy, h=112, p=W.P_LALKI + 0.0036, anchor=(0.5, 0.98), rot=-8 + 1.5 * math.sin(t * 16) * (tc - 0.2 < t < tp - 0.4))
    gx, gy = 520 - 14, dy - 94
    cof = A.gladko(A.okno(t, te - 0.15, te + 0.35)) * (1 - A.gladko(A.okno(t, tc - 0.45, tc - 0.05)))
    pol = tc - 0.05 < t < tp - 0.35
    wis = 7 * math.sin(t * 6.5) * (t < te)
    konc = A.gladko(A.okno(t, tp - 0.3, tp + 0.05))
    zaw = A.gladko(A.okno(t, tc - 0.3, tc - 0.05))
    def cel(s):  # noqa: E306
        bx, by = s["bark_przod"]
        a = (gx + 6, gy - 34 + wis + 30 * zaw)
        if pol:
            a = (gx + 4 + 11 * math.sin(t * 17), gy - 4 + 5 * math.cos(t * 17))
        a = (a[0] + (bx + 34 - a[0]) * cof, a[1] + (by + 44 - a[1]) * cof)
        return a[0] + (bx + 40 - a[0]) * konc, a[1] + (by + 78 - a[1]) * konc
    K.lalka(st, t, "kierownik", "kierownik", 412, h=360, przod=cel, tyl=12, lean=3 - 5 * cof, kiwa=8 - 14 * cof - 8 * konc, mina=[(0.0, "zlosc"), (te, "zdziwienie"), (tc, "neutral"), (tp + 0.1, "radosc")])
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.03, extra=(0.97, 1.0, 1.03))
