"""Miejsce: postój taksówek w Kioto, lata 60. (PLAN_MIEJSC: postoj, plener, jedno ujęcie).

Znak rozpoznawczy: taksówki w szyku baletowym. Paleta: pomarańcz i turkus karoserii, drewniane domy, jasny asfalt.
Ujęcia: plan_taxi (PO: balet, hamowanie naraz, kierowcy na maskach z tabliczkami UNION).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "postoj"
PLENER = True
POMARANCZ, TURKUS = (232, 124, 44), (44, 156, 158)
DREWNO = (128, 84, 58)
Y_JEZDNIA = 664  # koła taksówek
P_TAXI = 0.752


@KL.klocek
def taksowka(k=POMARANCZ, kierowca=True, seed=6401):
    """Taksówka z lat 60. z boku (arkusz 420 × 190): dwa kolory, pas w kratkę, lampka TAXI na dachu, w oknie głowa kierowcy."""
    w, h = 420, 190
    kr = (250, 240, 216)
    parts = [(KL.R(186, 4, 252, 30), (255, 226, 130), dict(edge=2)),
             (KL.P([(92, 84), (128, 30), (292, 30), (336, 84)]), kr, dict(edge=2)), (KL.P([(108, 82), (136, 40), (206, 40), (206, 82)]), (176, 210, 222), dict(kind="gladki")), (KL.P([(218, 82), (218, 40), (284, 40), (316, 82)]), (176, 210, 222), dict(kind="gladki"))]
    if kierowca:
        parts += [(KL.E(256, 62, 13, 15), (226, 184, 150), dict(edge=1)), (KL.R(240, 74, 276, 84), (60, 66, 82), dict(edge=1)), (KL.P([(240, 52), (246, 42), (268, 42), (274, 52)]), (46, 52, 66), dict(edge=1))]
    parts += [(KL.P([(8, 92), (30, 82), (392, 80), (414, 96), (416, 150), (4, 150)]), k, dict(edge=2, shade=0.2)), (KL.R(10, 116, 412, 132), kr, dict(edge=1)),
              (KL.R(0, 142, 26, 156), (206, 208, 214), dict(edge=1)), (KL.R(396, 142, 420, 156), (206, 208, 214), dict(edge=1)), (KL.E(404, 106, 11, 12), (255, 244, 190), dict(edge=1)), (KL.R(4, 98, 14, 114), (200, 44, 40), dict(edge=1))]
    for x in (96, 326):
        parts += [(KL.E(x, 154, 36, 34), (38, 36, 40), dict(edge=1)), (KL.E(x, 154, 18, 17), (220, 222, 226), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(34):
            d.rectangle([14 + 12 * i, 116 + 8 * (i % 2), 26 + 12 * i, 124 + 8 * (i % 2)], fill=(50, 48, 56, 255))
        KL.napis(d, (219, 17), "TAXI", 18, (150, 40, 34), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def tabliczka(seed=6403):
    """Tabliczka UNION na kiju (arkusz 130 × 190)."""
    im = KL.sklej(130, 190, [(KL.R(60, 60, 70, 190), (176, 130, 80), dict(edge=1)), (KL.R(3, 3, 127, 72), (250, 242, 218), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (65, 38), "UNION", 37, (190, 44, 38), waga=900))


@KL.klocek
def dom(w=460, h=420, k=DREWNO, seed=6405):
    """Kiotoński dom kupiecki (machiya): ciemne drewno, kratownica, piętro z listew, noren w drzwiach, szary dach."""
    dach = (96, 102, 116)
    parts = [(KL.R(14, 60, w - 14, h), k, dict(edge=2, shade=0.08)), (KL.R(30, 92, w - 30, 168), KL.sh(k, 0.6), dict(edge=1)), (KL.P([(-6, 74), (20, 20), (w - 20, 20), (w + 6, 74)]), dach, dict(edge=2, shade=0.3)),
             (KL.P([(-4, 222), (18, 182), (w - 18, 182), (w + 4, 222)]), KL.sh(dach, 0.92), dict(edge=2, shade=0.3)), (KL.R(34, 240, w * 0.56, h - 14), KL.sh(k, 0.55), dict(edge=1)), (KL.R(w * 0.62, 240, w - 34, h), (72, 48, 40), dict(edge=1))]
    for i in range(int((w - 60) / 16)):
        parts.append((KL.R(32 + 16 * i, 92, 38 + 16 * i, 168), KL.sh(k, 1.2)))
    for i in range(int((w * 0.56 - 40) / 14)):
        parts.append((KL.R(38 + 14 * i, 240, 44 + 14 * i, h - 14), KL.sh(k, 1.3)))
    for i in range(3):
        b = (w - 34 - w * 0.62) / 3
        parts.append((KL.R(w * 0.62 + b * i + 2, 240, w * 0.62 + b * (i + 1) - 2, 300), (52, 78, 122), dict(edge=1)))
    parts.append((KL.E(w * 0.59, 262, 13, 20), (240, 90, 60), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for y0, y1 in ((22, 74), (184, 222)):
            for x in range(10, w, 22):
                d.line([(x, y0), (x, y1)], fill=KL.sh(dach, 0.7) + (150,), width=3)
    return KL.warstwa(im, rys)


def scena(st, w, t):
    W.niebo(st, "dzien", seed=6411, tint=(0.86, 1.0, 1.12))
    st.put(KL.spr("wzgórza", KL.widok(1400, 400, "gory", "dzien", seed=6413), rim=0, crop=False, pad=0), 640, 470, 0.40, w=2000, anchor=(0.5, 1.0), shadow=None)
    for i, (x, b, h_, k) in enumerate(((-230, 420, 400, (112, 76, 56)), (150, 380, 430, (138, 92, 62)), (520, 400, 396, (104, 72, 58)), (900, 390, 440, (132, 86, 58)), (1290, 420, 404, (116, 80, 60)), (1660, 400, 430, (138, 92, 62)))):
        W.deko(st, f"dom {i}", dom(b, h_, k, seed=6415 + i), x, W.POD_Y + 6, h=h_, p=0.60, anchor=(0.5, 1.0), napisy=False)
    st.put(KL.spr("ulica", KL.ulica(2600, 260, 0.2, (150, 146, 146), (206, 196, 178), (226, 220, 204), "pasy", seed=6421), rim=0, crop=False, pad=0), 640, W.POD_Y, 0.68, w=2600, anchor=(0.5, 0.0), shadow=None)
    W.deko(st, "słupek TAXI", KL.szyld(150, 64, "TAXI", (44, 82, 138), (250, 244, 226), ramka=(250, 244, 226), seed=6423), 960, 300, h=52, p=0.70, napisy=False)
    st.put(KL.spr("noga słupka", W.arkusz(12, 300, [(KL.R(2, 0, 10, 300), (200, 204, 210), dict(edge=1))], 6425)), 960, W.POD_Y + 18, 0.699, h=270, anchor=(0.5, 1.0))
    W.rampa(st)


KOLORY = (POMARANCZ, TURKUS, POMARANCZ, TURKUS, POMARANCZ)
STOJA = (-22, 322, 666, 1010, 1354)  # gdzie zatrzymują się taksówki


def s_plan_taxi(st, w, t, T):
    """PO, jazda: zawieszka KYOTO, 1960s. Yamauchi stoi na krawężniku z podniesioną ręką, rząd taksówek rusza równo jak w balecie: dygają,
    unoszą przednie koła, suną; na „ended up” wszystkie naraz hamują; na „drivers' union” kierowcy siadają na maskach z tabliczkami UNION,
    a on dalej stoi z podniesioną ręką."""
    t_e, t_d = sl("plan_taxi", "ended"), sl("plan_taxi", "drivers'")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (560, 380)), (t_e + 0.1, (650, 380)), (T, (640, 396))), ruch_="stoi", seed=662, wejscie=(-60, 0, 0.7), wstrzas=[(t_e + 0.02, 10)])
    W.zbliz(st, A.tor(t, (0.0, 1.02), (t_e, 1.02), (t_d - 0.1, 1.06), (T, 1.12)))
    scena(st, w, t)
    p = P_TAXI
    t_st = t_e + 0.06
    droga = 480 * (1 - A.okno(t, -0.3, t_st)) ** 1.25
    jedz = 1 - A.okno(t, t_st - 0.06, t_st)
    takt = t * 2.6  # dwa ukłony na sekundę
    nur = 7 * A.puls(t, t_e - 0.02, 0.08, 0.04, 0.3)  # wszystkie naraz przysiadają na przednie koła
    for i, (x0, k) in enumerate(zip(STOJA, KOLORY)):
        x = x0 - droga
        skok = 16 * abs(math.sin(math.pi * takt * 0.5)) * jedz
        rot = (-8 * max(0.0, math.sin(math.pi * takt * 0.5 + 0.4)) + 3 * math.sin(math.pi * takt * 0.25)) * jedz + nur
        zyje = 0.8 * math.sin(t * 23 + i) * (t > t_e) * math.exp(-3 * max(0, t - t_e))
        pusta = t > t_d - 0.14 + 0.09 * i
        W.rzecz(st, t, f"taksówka {i}", taksowka(k, not pusta), x, Y_JEZDNIA - skok + zyje, 150, p + 0.001 * i, rot=rot, anchor=(0.5, 1.0))
        for s in (-1, 1):  # dym spod opon
            q = (t - t_e) / 0.55
            if 0 < q < 1:
                st.put(KL.spr("dym opon", W.obloczek(seed=51 + i % 3)), x + s * 90 + 50 * q, Y_JEZDNIA - 12 - 26 * q, p + 0.006, h=26 + 44 * q, anchor=(0.5, 0.5), alpha=0.85 * (1 - q), shadow=None)
        # kierowca: wyskakuje zza wozu i siada na masce
        if i < 4:
            t0 = t_d - 0.16 + 0.09 * i
            q = A.okno(t, t0, t0 + 0.42)
            if q > 0:
                key = f"taxi_{i + 1}"
                hk = 214
                xm = x0 + 112
                ys = W.y_siedzi(key, hk, Y_JEZDNIA - 90)
                y = ys + 150 * (1 - A.gladko(min(1, q / 0.55))) if q < 0.55 else ys - 26 * math.sin(math.pi * (q - 0.55) / 0.45)
                u = K.uk(st, t)
                u.rzedy["kierowcy"] = p + (0.001 * i - 0.0005 if q < 0.55 else 0.001 * i + 0.0005)
                usiadl = t0 + 0.42
                kol = 7 * math.sin((t - usiadl) * 6 + i * 1.4) if t > usiadl else 0
                szk = K.lalka(st, t, f"kierowca {i}", key, xm - 60 * (1 - A.gladko(q)), h=hk, y=y, siedzi=True, nogi=Y_JEZDNIA - 24 + 4 * math.sin(t * 5 + i) if q > 0.6 else None, rzad="kierowcy", flip=1.0 if i % 2 else -1.0, wejscie=False,
                              przod=W.dosieg(lambda s, kol=kol: (s["x"] + 40 * s["flip"], s["punkt"](150, 240)[1] - 30 - 0.8 * kol)), tyl=10, mina="zlosc", kiwa=0.4 * kol)
                if szk:
                    hx, hy = szk["przod"]["dlon"]
                    n = f"tabliczka {i}"
                    W.rzecz(st, t, n, tabliczka(), hx, hy, 112, u.rzedy["kierowcy"] + 0.0003, anchor=(0.5, 0.86), rot=0.7 * kol, z=0.06)
                    if t > usiadl + 0.1:
                        u.napis(n, (0.08, 0.06, 0.92, 0.36), "UNION", oprocz=())
    # Yamauchi na krawężniku przed jezdnią: ręka w górze od pierwszej do ostatniej klatki
    mach = 7 * math.sin(t * 9) * (1 - A.okno(t, t_e, t_e + 0.2))
    K.lalka(st, t, "yamauchi", "yamauchi_mlody", 232, h=318, flip=1.0, wejscie=False, przod=158 + mach, tyl=10, lean=A.tor(t, (0, 2), (t_e, 2), (t_e + 0.12, -7), (t_e + 0.6, 0)), hop=0,
            mina=[(0.0, "radosc"), (t_e + 0.02, "zdziwienie"), (t_d + 0.35, "neutral")], kiwa=A.tor(t, (0, -4), (t_e, -4), (t_d, 0), (t_d + 0.4, 8)))
    W.zawieszka_czas(st, t, "KYOTO, 1960s", t0=-0.35, trwanie=1.7, x=330, y=92)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.05, 1.02, 0.95))
