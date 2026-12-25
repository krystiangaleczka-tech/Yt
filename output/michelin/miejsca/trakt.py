"""Trakt: ta sama droga w 1900 roku i dziś. Wózek z książkami, auto, które kaszle, makieta na masce, drogowskaz HOME, korek po horyzont.

Stałe: wygasłe wulkany na horyzoncie, wózek na oponie, ślimak szybszy od wózka.
"""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, U, sl

PLENER = True
P_ZIEMIA = P.drzewa


@KL.klocek
def wozek(kolor=(134, 96, 62), seed=1801):
    """Ręczny wózek (jedzie w prawo, dyszel z uchwytem z lewej); koło kładzie osobno opona. Oś: (0,6; 0,98)."""
    w, h = 330, 150
    parts = [(KL.L([(6, 34), (96, 88), (300, 92)], 10), KL.sh(kolor, 0.8), dict(edge=1)), (KL.L([(2, 26), (18, 42)], 12), (70, 50, 38), dict(edge=1))]
    for i in range(3):
        parts.append((KL.P([(92 - i * 3, 40 + i * 18), (308 + i * 3, 40 + i * 18), (308 + i * 3, 56 + i * 18), (92 - i * 3, 56 + i * 18)]), KL.sh(kolor, 0.95 + 0.06 * (i % 2)), dict(edge=1)))
    parts += [(KL.R(100, 34, 112, 100), KL.sh(kolor, 0.75), dict(edge=1)), (KL.R(288, 34, 300, 100), KL.sh(kolor, 0.75), dict(edge=1)), (KL.L([(120, 98), (104, 146)], 8), KL.sh(kolor, 0.7), dict(edge=1)), (KL.R(190, 92, 206, 148), KL.sh(kolor, 0.7), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def stos_ksiazek(n=7, seed=1803):
    """Stos przewodników leżących grzbietami do widza, w dwóch słupkach."""
    w, h = 190, 20 * n + 14
    parts = []
    kol = ((60, 112, 84), (52, 98, 74), (68, 122, 90))
    for s in range(2):
        for i in range(n - s):
            y = h - 6 - 20 * (i + 1)
            x = 6 + s * 92 + 5 * math.sin(i * 2.3 + s)
            parts += [(KL.R(x, y, x + 82, y + 18), kol[(i + s) % 3], dict(edge=1)), (KL.R(x + 26, y + 5, x + 56, y + 13), (240, 230, 204), dict(cien=0.1))]
    return KL.sklej(w, h, parts, seed)


def wozek_pelny(st, t, x, y, droga, h=112, p=None, stos=7, rot=0.0):
    """Wózek z kołem z opony i stosem książek; (x, y) — punkt styku koła z ziemią. Zwraca uchwyt dyszla."""
    p = W.P_LALKI + 0.002 if p is None else p
    k = h / 150
    d = 0.74 * h
    ox, oy = x, y - d / 2  # oś
    g = lambda u, v: (ox + W.SW._off((u - 198) * k, (v - 146) * k, rot)[0], oy + W.SW._off((u - 198) * k, (v - 146) * k, rot)[1])  # noqa: E731
    sx, sy = g(200, 46)
    W.rz(st, t, "stos książek", stos_ksiazek(stos), sx, sy + 8, w=176 * k, p=p - 0.0008, rot=rot + 0.8 * math.sin(droga * 0.12))
    W.rz(st, t, "wózek", wozek(), ox, oy, h=h, p=p, anchor=(0.6, 146 / 150), rot=rot, crop=False)
    W.opona(st, t, "koło wózka", ox, oy, d, p=p + 0.001, droga=droga)
    return g(8, 34)


def pejzaz(st, t, gora, dol, wulk, srodek, blisko, chmury=None, seed=0, y=604, amp=26, dx=0.0, **kw):
    """Niebo, wulkany i trzy pasy ziemi; dx — przesunięcie świata przy jeździe (dalsze plany wolniej)."""
    W.niebo_barwy(st, gora, dol, chmury, t=t, seed=1810 + seed, **kw)
    W.rz(st, t, "wulkany", RZ.wulkany(3000, 340, wulk), 640 - 0.10 * dx, 560, w=2600, p=P.gory_dal, rodzaj="dekoracja")
    pas_dlugi(st, 640 - 0.2 * dx, 452, P.gory, KL.mix(srodek, wulk, 0.45), 60, 0.4 + seed, seed=1811 + seed)
    pas_dlugi(st, 640 - 0.45 * dx, 524, P.droga, srodek, 44, 2.0 + seed, seed=1812 + seed)
    pas_dlugi(st, 640 - dx, y, P_ZIEMIA, blisko, amp, 1.0, seed=1813 + seed)


def pas_dlugi(st, x, y, p, kolor, amp, faza, seed, w=4600, h=360):
    st.put(KL.spr(f"pas długi {kolor} {seed}", RZ.zbocze(w, h, tuple(kolor), amp=amp, faza=faza, okresy=2.6, seed=seed)), x, y, p, w=w, anchor=(0.5, 0.0), shadow=(0, -3, 6, 0.25))


@KL.klocek
def pasmo_drogi(w=3600, h=90, kolor=(236, 228, 204), seed=1815):
    """Biała droga z boku: pas z nierównym brzegiem i koleiną."""
    r = KL.random.Random(seed)
    g = [(w * i / 60, 8 + r.uniform(-4, 4)) for i in range(61)]
    parts = [(KL.P(g + [(w, h), (0, h)]), kolor, dict(edge=2, contrast=0.6))]
    for i in range(int(w / 60)):
        x = r.uniform(20, w - 20)
        parts.append((KL.E(x, r.uniform(24, h - 8), r.uniform(5, 11), r.uniform(3, 5)), KL.sh(kolor, r.choice((0.8, 0.88))), dict(cien=0.2)))
    parts.append((KL.P([(0, 40), (w, 36), (w, 44), (0, 48)]), KL.sh(kolor, 0.86), dict(cien=0.0)))
    return KL.sklej(w, h, parts, seed)


def droga_boczna(st, y=650, dx=0.0, kolor=(236, 228, 204), rot=0.0, x=640):
    st.put(KL.spr(f"droga z boku {kolor}", pasmo_drogi(kolor=kolor)), x - dx, y, P_ZIEMIA + 0.004, w=3600, anchor=(0.5, 0.0), rot=rot, shadow=(0, -1, 3, 0.2))


def slimak(st, t, x, y, h=30, p=None):
    k = 1 + 0.06 * math.sin(t * 7)
    W.rz(st, t, "ślimak", RZ.slimak(), x, y, w=92 * k, p=p or W.P_LALKI + 0.012)


def pyl(st, t, x, y, v, p, kolor=(222, 200, 156), n=9, skala=1.0, seed=1, sila=1.0):
    """Kłęby pyłu spod koła lecące do tyłu (v < 0 — w lewo); powstają przy (x, y)."""
    if sila <= 0.02:
        return
    for i in range(n):
        q = ((t * 1.15 + i / n) % 1.0)
        cykl = math.floor(t * 1.15 + i / n)
        r = KL.random.Random(seed * 97 + i * 13 + cykl)
        px = x + v * q + r.uniform(-10, 10)
        py = y - (14 + 70 * r.random()) * q ** 0.7 * skala
        st.put(KL.spr("kłąb pyłu", klab(kolor)), px, py, p + 0.0004 * (i % 3), w=(26 + 96 * q ** 0.6) * skala * sila, anchor=(0.5, 0.5), rot=40 * r.random() + 30 * q, alpha=0.85 * (1 - q) ** 0.7 * min(1.0, q * 8) * sila, shadow=(1, 2, 3, 0.18))


@KL.klocek
def klab(kolor=(222, 200, 156), seed=1817):
    w = 120
    return KL.sklej(w, w, [(KL.M(KL.E(42, 66, 34, 30), KL.E(76, 58, 34, 34), KL.E(60, 42, 28, 24), KL.E(58, 80, 34, 22)), kolor, dict(edge=2, contrast=0.6)), (KL.E(52, 54, 18, 13), KL.sh(kolor, 1.08), dict(cien=0.15))], seed)


# ---------- 9 ----------

def s_h1_droga(st, w, t, T):
    ty, ta = sl("h1_droga", "once"), sl("h1_droga", "anyone")
    A.kadr(st, t, T, "PO", na=(650, 388), ruch_="odjazd", seed=9, wejscie=(-40, 0, 1.0))
    pejzaz(st, t, (178, 206, 208), (238, 234, 214), (130, 154, 150), (128, 150, 112), (86, 114, 84), chmury=(250, 248, 238), seed=0, y=640)
    # droga w głąb i jej skarpa: wózek jedzie pod górę
    W.rz(st, t, "droga w głąb", RZ.droga(900, 250, u0=0.72, sz0=0.012, u1=0.86, sz1=0.16, wygiecie=0.07), 760, 690, w=860, p=P.droga + 0.004, crop=False, rodzaj="dekoracja")
    W.rz(st, t, "skarpa", skarpa(), 640, 760, w=1900, p=W.P_LALKI - 0.02, rodzaj="dekoracja")
    Y = lambda x: 690 - (x - 640) * 0.115  # noqa: E731
    W.rz(st, t, "drzewko", KL.drzewo(300, "lisciaste", (120, 146, 100), seed=1821), 176, Y(176) - 14, h=270, p=W.P_LALKI - 0.019, rodzaj="dekoracja")
    W.rz(st, t, "płot", RZ.plot(700, 90), 1130, Y(1130) - 26, w=420, p=W.P_LALKI - 0.019, rot=-6.5, rodzaj="dekoracja")
    x = 610 + 13 * t + 7 * math.sin(t * 5.0)
    kat = -6.5
    stop = A.gladko(A.okno(t, ta - 0.1, ta + 0.3))
    uch = wozek_pelny(st, t, x, Y(x), x, h=150, stos=8, rot=kat)
    pcha = 1 - stop
    for i, (key, dxl) in enumerate((("andre", -44), ("edouard", -128))):
        lx = uch[0] + dxl
        kw = dict(y=Y(lx) + 6, hop=6 * pcha, kiwa=14 * stop, mina=[(0.0, "zlosc"), (ta - 0.4, "zdziwienie")], glebia=-0.2 * i)
        if i == 0:  # André trzyma dyszel
            K.lalka(st, t, key, key, lx, h=280, lean=11 * pcha + 2 * math.sin(t * 5.0), przod=(uch[0] + 2, uch[1] + 2), tyl=(uch[0] - 8, uch[1] + 5), **kw)
        else:  # Édouard pcha brata w plecy
            K.lalka(st, t, key, key, lx, h=268, lean=9 * pcha + 2 * math.sin(t * 5.0 + 1), przod=(lambda s: (s["bark_przod"][0] + 66, s["bark_przod"][1] + 30)), tyl=26, **kw)
    # ślimak: dogania, mija i idzie dalej
    sx = A.tor(t, (0.0, 390), (ta - 0.2, 700), (ta + 0.9, 846), (T, 980))
    slimak(st, t, sx, Y(sx) + 12)
    W.zawieszka_czas(st, t, "FRANCE, 1900", t0=ty - 0.45, trwanie=T, x=330, y=110)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.02, 1.01, 0.96))


@KL.klocek
def skarpa(kolor=(236, 228, 204), trawa=(92, 122, 84), seed=1823):
    """Droga pod górę z boku: biała nawierzchnia na zielonym nasypie, wznosi się w prawo."""
    w, h = 1900, 300
    r = KL.random.Random(seed)
    y0, y1 = 230, 12
    lin = lambda x, d=0: y0 + (y1 - y0) * x / w + d  # noqa: E731
    parts = [(KL.P([(0, lin(0, 2)), (w, lin(w, 2)), (w, h), (0, h)]), kolor, dict(edge=2, contrast=0.6)), (KL.P([(w * i / 30, lin(w * i / 30, 44 + r.uniform(-4, 4))) for i in range(31)] + [(w, h), (0, h)]), trawa, dict(edge=2, shade=0.1))]
    for i in range(26):
        x = r.uniform(20, w - 20)
        parts.append((KL.E(x, lin(x, r.uniform(16, 36)), r.uniform(5, 10), 4), KL.sh(kolor, 0.84), dict(cien=0.2)))
    return KL.sklej(w, h, parts, seed)


# ---------- 10 ----------

def s_h1_auta(st, w, t, T):
    tm, tc = sl("h1_auta", "Michelin"), sl("h1_auta", "cars")
    A.kadr(st, t, T, "PP", na=(640, 404), ruch_="dojazd", seed=10, wejscie=(60, 0, 0.8), wstrzas=[(tc + 0.36, 9)])
    v = 560.0
    th = tc + 0.25
    dx = v * min(t, tc - 0.25) + (0 if t < tc - 0.25 else v * 0.25 * (1 - (1 - A.okno(t, tc - 0.25, th)) ** 2))
    jedzie = 1 - A.okno(t, tc - 0.25, th)
    pejzaz(st, t, (208, 186, 140), (240, 224, 184), (150, 146, 122), (150, 148, 108), (122, 136, 98), chmury=(248, 238, 212), seed=3, dx=dx * 0.42)
    # świat ucieka: płot, słupki kilometrowe, drzewa
    for i in range(-1, 9):
        xs = i * 520 - dx + 260
        if -900 < xs < 2300:
            W.rz(st, t, f"płot {i}", RZ.plot(700, 90), xs, 646, w=540, p=P_ZIEMIA + 0.002, rodzaj="dekoracja")
        xk = i * 760 - dx + 120
        if -500 < xk < 1900:
            W.rz(st, t, f"słupek {i}", slupek(), xk, 676, h=74, p=P_ZIEMIA + 0.006, rodzaj="dekoracja")
        xd = i * 900 - dx * 0.7 + 420
        if -900 < xd < 2300:
            W.rz(st, t, f"drzewo {i}", KL.drzewo(320, "lisciaste", (140, 150, 96), seed=1825 + i % 2), xd, 600, h=300, p=P.wzgorza, rodzaj="dekoracja")
    droga_boczna(st, 652, dx % 60, kolor=(226, 206, 164))
    drg = 3 * abs(math.sin(t * 21)) * jedzie
    kasz = sum(A.puls(t, tc - 0.2 + 0.26 * i, 0.04, 0.03, 0.12) for i in range(3))
    xa = 936 + 14 * math.sin(t * 1.7) * jedzie - 22 * A.okno(t, tc, th)
    au = W.auto(st, t, "auto", xa, 692, 230, kolor=(150, 62, 46), droga=dx, skok=drg + 9 * kasz, ludzie=[("kierowca", 0.42, dict(przod=(lambda s: (s["bark_przod"][0] + 54, s["bark_przod"][1] + 22)), tyl=30, lean=-4 * jedzie + 9 * A.puls(t, th, 0.1, 0.2, 0.4), mina=[(0.0, "radosc"), (tc, "zdziwienie")]))])
    ty_ = au["tyl"]
    # bracia biegną; na końcu wpadają na zderzak
    wp = A.okno(t, tc + 0.05, tc + 0.36) ** 1.5
    odb = 16 * math.sin(math.pi * A.okno(t, tc + 0.36, tc + 0.7))
    for i, (key, x0) in enumerate((("andre", 500), ("edouard", 330))):
        faza = t * 11 + i * 1.4
        xb = x0 + 16 * math.sin(t * 1.3 + i) * jedzie
        cel = ty_ - 34 - 84 * i
        x = xb + (cel - xb) * wp - odb * (1 + 0.5 * i)
        bieg = 1 - A.okno(t, tc + 0.3, tc + 0.4)
        zd = A.okno(t, tc + 0.33, tc + 0.42)
        kw = dict(h=330, hop=13 * bieg, lean=12 * bieg + 5 * A.puls(t, tc + 0.36, 0.05, 0.05, 0.3), kiwa=18 * A.puls(t, tc + 0.36, 0.05, 0.05, 0.4), mina=[(0.0, "zlosc"), (tc + 0.3, "strach")], glebia=0.2 - 0.3 * i)
        if i == 0:
            szk = K.lalka(st, t, key, key, x, przod=(lambda s: (s["bark_przod"][0] + (54 + 22 * math.sin(faza)) * (1 - zd) + 66 * zd, s["bark_przod"][1] + (56 - 30 * math.cos(faza)) * (1 - zd) + 14 * zd)), tyl=(lambda s: (s["bark_tyl"][0] + 30 - 34 * math.sin(faza), s["bark_tyl"][1] + 62)), **kw)
        else:  # Édouard z oponą na ramieniu
            szk = K.lalka(st, t, key, key, x, przod=(lambda s: (s["bark_przod"][0] + 46 + 24 * math.sin(faza), s["bark_przod"][1] + 58 - 28 * math.cos(faza))), tyl=(lambda s: (s["bark_tyl"][0] + 34 * math.sin(faza), s["bark_tyl"][1] + 70)), **kw)
            bx, by_ = szk["punkt"](112, 268)
            W.opona(st, t, "opona na ramieniu", bx, by_, 128, p=szk["p"] + 0.0016, rot=8 * math.sin(faza))
        pyl(st, t, x - 30, 700, -170 * bieg - 20, W.P_LALKI + 0.006, n=5, skala=0.7, seed=5 + i, sila=bieg)
    pyl(st, t, ty_ + 40, 694, -360, W.P_LALKI - 0.012, kolor=(246, 230, 194), n=22, skala=2.5, seed=3, sila=jedzie)
    pyl(st, t, au["przod"] - 60, 696, -240, W.P_LALKI + 0.006, kolor=(246, 230, 194), n=8, skala=1.0, seed=9, sila=jedzie)
    for i in range(3):  # kaszel: trzy ciemne kłęby z rury
        q = A.okno(t, tc - 0.2 + 0.26 * i, tc + 0.6 + 0.26 * i)
        if 0 < q < 1:
            st.put(KL.spr("kłąb pyłu", klab((96, 88, 86))), ty_ - 6 - 60 * q, 640 - 46 * q, W.P_LALKI + 0.008, w=26 + 84 * q ** 0.6, anchor=(0.5, 0.5), rot=60 * q, alpha=0.95 * (1 - q) ** 0.6, shadow=(1, 2, 3, 0.2))
    W.podpis(st, t, "ANDRÉ", 560, 262, t0=tm - 0.1, trwanie=2.9)
    W.podpis(st, t, "ÉDOUARD", 356, 210, t0=tm + 0.25, trwanie=2.7)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.03, extra=(1.04, 1.0, 0.92))


@KL.klocek
def slupek(seed=1827):
    w, h = 50, 84
    return KL.sklej(w, h, [(KL.M(KL.R(6, 24, 44, h), KL.E(25, 24, 19, 20)), (240, 236, 222), dict(edge=2)), (KL.M(KL.R(8, 20, 42, 32), KL.E(25, 21, 17, 17)), (196, 84, 62), dict(edge=1)), (KL.R(14, 46, 36, 52), (110, 104, 96), dict(cien=0.1)), (KL.R(18, 58, 32, 63), (110, 104, 96), dict(cien=0.1))], seed)


# ---------- 14 ----------

@KL.klocek
def maska_auta(kolor=(158, 70, 50), seed=1831):
    """Maska auta z bliska jak blat: szeroka płaszczyzna, listwa, żaluzje."""
    w, h = 1200, 260
    parts = [(KL.P([(60, 6), (w - 60, 6), (w - 6, h), (6, h)]), kolor, dict(edge=3, shade=0.12)), (KL.P([(60, 6), (w - 60, 6), (w - 64, 18), (64, 18)]), KL.sh(kolor, 1.25), dict(cien=0.1)), (KL.P([(w * 0.5 - 7, 10), (w * 0.5 + 7, 10), (w * 0.5 + 14, h), (w * 0.5 - 14, h)]), (206, 170, 92), dict(edge=1))]
    for i in range(6):
        parts.append((KL.P([(120 + i * 30, 150), (138 + i * 30, 150), (128 + i * 30, 236), (110 + i * 30, 236)]), KL.sh(kolor, 0.62), dict(cien=0.1)))
        parts.append((KL.P([(w - 138 - i * 30, 150), (w - 120 - i * 30, 150), (w - 110 - i * 30, 236), (w - 128 - i * 30, 236)]), KL.sh(kolor, 0.62), dict(cien=0.1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def hotelik(seed=1833):
    """Papierowy hotelik-makieta: szyld HOTEL, wycięta ściana, w środku łóżko."""
    w, h = 170, 200
    k = (222, 186, 128)
    im = KL.sklej(w, h, [(KL.R(12, 52, w - 12, h), k, dict(edge=2)), (KL.P([(2, 56), (w / 2, 6), (w - 2, 56)]), (164, 82, 60), dict(edge=2)), (KL.R(26, 98, w - 26, h - 12), (96, 74, 84), dict(edge=1, cien=0.0)),
                         (KL.R(34, 150, w - 34, 166), (246, 240, 226), dict(edge=1)), (KL.R(34, 128, 42, h - 14), (120, 82, 54), dict(edge=1)), (KL.R(w - 42, 142, w - 34, h - 14), (120, 82, 54), dict(edge=1)), (KL.R(36, 164, w - 36, 176), (86, 130, 124), dict(edge=1)),
                         (KL.E(58, 146, 14, 8), (250, 248, 240), dict(edge=1)), (KL.R(30, 62, w - 30, 88), (52, 88, 70), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 75), "HOTEL", 21, (248, 240, 214), waga=900))


@KL.klocek
def blaszanka(seed=1835):
    w, h = 70, 84
    im = KL.sklej(w, h, [(KL.R(6, 20, 64, 82), (192, 80, 54), dict(edge=2)), (KL.L([(20, 20), (20, 8), (50, 8), (50, 20)], 6), (120, 56, 44), dict(edge=1)), (KL.R(10, 38, 60, 60), (246, 236, 208), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (35, 49), "GAS", 20, (60, 44, 38), waga=900))


@KL.klocek
def zakladka(w=70, h=22, seed=1837):
    return KL.sklej(w, h, [(KL.P([(6, 2), (w - 6, 2), (w - 1, h - 2), (1, h - 2)]), (244, 236, 214), dict(edge=1))], seed)


def s_h1_srodek(st, w, t, T):
    tt, tg, tb, td = sl("h1_srodek", "tire"), sl("h1_srodek", "gas"), sl("h1_srodek", "bed"), sl("h1_srodek", "dinner")
    A.kadr(st, t, T, "D", na=(640, 470), ruch_="dojazd", seed=14, wejscie=(-20, 24, 0.9), drift=0.6)
    pejzaz(st, t, (150, 178, 140), (214, 218, 178), (120, 140, 116), (110, 140, 92), (94, 122, 78), chmury=(236, 240, 220), seed=5, y=470)
    W.rz(st, t, "pień", pien(), 392, 700, h=640, p=P.wzgorza, rodzaj="dekoracja")
    W.rz(st, t, "gałęzie w cieniu", korona(), 640, 180, w=1500, p=P.wzgorza + 0.004, anchor=(0.5, 0.0), rot=0.6 * math.sin(t * 0.9), rodzaj="dekoracja")
    W.opona(st, t, "opona zapasowa", 868, 486, 150, p=W.P_LALKI - 0.03, rot=12)
    W.rz(st, t, "maska auta", maska_auta(), 640, 548, w=1040, p=W.P_LALKI - 0.02, anchor=(0.5, 0.0), rodzaj="mebel")
    # książka: okładka odchyla się, pod nią strony
    ot = A.gladko(A.okno(t, -0.35, 0.8))
    by = 606
    st.put(KL.spr("księga na masce", RZ.ksiazka_otwarta(460, 150, linie=True)), 640, by, W.P_LALKI, w=440, anchor=(0.5, 1.0), sx=1.0, shadow=(3, 6, 8, 0.5))
    W.opona(st, t, "rysunek opony", 492, by - 44, 40, p=W.P_LALKI + 0.0006, sx=1.0)
    if ot < 1:
        kat = math.pi * ot
        c = math.cos(kat)
        W.rz(st, t, "okładka", (RZ.ksiazka(120, 170, 6) if c > 0 else RZ.kartka(120, 170, kolor=(226, 214, 180))), 640, by - 6 - 34 * math.sin(kat), w=212, p=W.P_LALKI + 0.02, anchor=(0.0, 1.0), sx=c if abs(c) > 0.04 else 0.04, sy=0.42 + 0.5 * math.sin(kat))
    st_ = lambda t0: A.ruch(A.okno(t, t0 - 0.22, t0 + 0.16), 0.0, 0.14)  # noqa: E731
    P1 = W.P_LALKI + 0.004
    KRZ = ((tt, 448), (tg, 560), (tb, 672), (td, 780))
    for i, (t0, x) in enumerate(KRZ):  # zakładki z papieru u stóp makiet (są od początku, złożone)
        W.rz(st, t, f"zakładka {i + 1}", zakladka(), x, by - 22 + (6 if i in (0, 3) else 0), w=62, p=P1 - 0.0004)
    k = st_(tt)
    if k > 0.02:
        W.rz(st, t, "makieta mechanik", makieta("mechanik"), 444, by - 26, h=138, p=P1, sy=k, rot=-3 + 2 * math.sin(t * 5) * (t < tt + 0.6), crop=False)
        W.opona(st, t, "koło makiety", 482 + 3 * math.sin(t * 3), by - 26 - 24 * k, 50, p=P1 + 0.001, sx=max(0.05, k), droga=8 * math.sin(t * 3))
    k = st_(tg)
    if k > 0.02:
        W.rz(st, t, "makieta kupiec", makieta("karczmarz"), 548, by - 26, h=138, p=P1, sy=k, crop=False, rot=2 * math.sin(t * 4.4))
        W.rz(st, t, "makieta blaszanka", blaszanka(), 590, by - 26, h=44 * max(0.05, k), p=P1 + 0.001, rot=5 * math.sin(t * 6) * (t < tg + 0.8))
    k = st_(tb)
    if k > 0.02:
        W.rz(st, t, "makieta hotelik", hotelik(), 678, by - 24, h=126, p=P1 - 0.0002, sy=k)
    # droga wyjeżdża spod talerza za brzeg książki
    kd = A.gladko(A.okno(t, td + 0.12, td + 0.8))
    if kd > 0.02:
        pts = [(774 + 150 * u * kd, by - 28 + 26 * math.sin(u * 2.4 * kd) + 34 * (u * kd) ** 2) for u in [i / 14 for i in range(15)]]
        W.nitka(st, t, "droga z książki", pts, P1 + 0.0004, width=19, color=(224, 206, 160), alpha=1.0)
        W.nitka(st, t, "droga z książki", pts, P1 + 0.0005, width=2.4, color=(150, 128, 92), alpha=1.0)
    k = st_(td)
    if k > 0.02:
        W.rz(st, t, "makieta talerz", RZ.talerz(200, "mieso"), 780, by - 20 - 8 * k, w=92 * (0.4 + 0.6 * k), p=P1 + 0.0015, anchor=(0.5, 0.8), rot=3 * math.sin(t * 7) * (t < td + 0.6))
        W.SW.para(st, t, 780, by - 64, p=P1 + 0.002, n=3, wys=60, szer=10, alpha=0.4, seed=6, h=13)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.0, 1.02, 0.94))


def makieta(key):
    """Płaska papierowa figurka z lalki (stoi nieruchomo na zakładce)."""
    return W.J.figura(key)._body_img


@KL.klocek
def pien(seed=1841):
    w, h = 150, 640
    return KL.sklej(w, h, [(KL.P([(40, 0), (112, 0), (118, h * 0.7), (146, h), (4, h), (34, h * 0.7)]), (104, 82, 62), dict(edge=3, shade=0.2)), (KL.L([(60, 40), (64, h - 60)], 5), (78, 60, 46), dict(cien=0.0)), (KL.L([(92, 10), (88, h - 120)], 4), (128, 104, 80), dict(cien=0.0))], seed)


@KL.klocek
def korona(seed=1843):
    """Cień drzewa: zwisające gałęzie z liśćmi u góry kadru."""
    w, h = 1500, 240
    r = KL.random.Random(seed)
    parts = []
    for i in range(70):
        x = r.uniform(0, w)
        y = r.uniform(0, 90) + 80 * abs(math.sin(x * 0.006)) * r.random()
        parts.append((KL.E(x, y, r.uniform(30, 58), r.uniform(18, 32)), KL.sh((96, 128, 74), r.uniform(0.78, 1.18)), dict(edge=1, cien=0.3)))
    return KL.sklej(w, h, parts, seed)


# ---------- 15 ----------

def s_f_dom(st, w, t, T):
    te, tb = sl("f_dom", "except"), sl("f_dom", "back")
    A.kadr(st, t, T, "PO", na=(560, 390), do=(760, 390), ruch_="panorama", seed=15, wejscie=(-50, 0, 0.7), wstrzas=[(tb, 5)])
    pejzaz(st, t, (150, 188, 206), (232, 228, 200), (134, 158, 160), (164, 166, 118), (116, 146, 100), chmury=(250, 248, 240), seed=7, y=626)
    W.rz(st, t, "droga w głąb", RZ.droga(900, 250, u0=0.2, sz0=0.012, u1=0.1, sz1=0.2, wygiecie=-0.05, kolor=(232, 220, 184)), 720, 676, w=900, p=P.droga + 0.004, crop=False, rodzaj="dekoracja")
    for i, (x, h) in enumerate(((60, 250), (1190, 280))):
        W.rz(st, t, f"drzewo {i}", KL.drzewo(320, "lisciaste", (104, 138, 92), seed=1845 + i), x, 640, h=h, p=P.wzgorza, rot=2.0 * math.sin(t * 1.9 + i), rodzaj="dekoracja")
    droga_boczna(st, 654, kolor=(232, 220, 184))
    xz = 900
    yz = 385
    # auto pędzi na drogowskaz i mija go
    x = 90 + 800 * (t / tb) if t < tb else 890 + 250 * (t - tb)
    drg = 3 * abs(math.sin(t * 19))
    wych = A.ruch(A.okno(t, te - 0.1, te + 0.4), 0.05, 0.05) * (1 - A.gladko(A.okno(t, tb + 0.12, tb + 0.34)))
    obr = A.ruch(A.okno(t, tb - 0.02, tb + 0.34), 0.0, 0.10)
    kat = math.pi * obr
    siega = A.gladko(A.okno(t, tb - 0.4, tb - 0.04)) * (1 - A.gladko(A.okno(t, tb + 0.34, tb + 0.6)))
    cel = (xz - 64 * math.cos(kat) if obr > 0 else xz - 64, yz + 28)
    au = W.auto(st, t, "auto", x, 692, 206, kolor=(150, 62, 46), droga=x, skok=drg, swiatla=0.5,
                ludzie=[("pasazerka", 0.17, dict(h=228, lift=44 * wych, lean=6 * wych, kiwa=8 * wych * math.sin(t * 6), przod=(lambda s: (s["bark_przod"][0] + 40 + (cel[0] - s["bark_przod"][0] - 40) * siega, s["bark_przod"][1] + 40 - 34 * wych * (1 - siega) + (cel[1] - s["bark_przod"][1] - 40) * siega)), tyl=20, mina=[(0.0, "neutral"), (te, "zdziwienie"), (tb + 0.1, "radosc")])),
                        ("kierowca", 0.42, dict(h=214, przod=(lambda s: (s["bark_przod"][0] + 48, s["bark_przod"][1] + 20)), tyl=30, mina=[(0.0, "neutral"), (te, "strach"), (tb + 0.4, "radosc")]))])
    W.opona(st, t, "opona zapasowa z tyłu", au["tyl"] + 2, 692 - 100 - drg, 84, p=W.P_LALKI - 0.0006, rot=14)
    pyl(st, t, au["tyl"] + 20, 694, -230, W.P_LALKI - 0.01, kolor=(232, 220, 184), n=10, skala=1.0, seed=4)
    # drogowskaz HOME na pierwszym planie
    W.rz(st, t, "słup", slup(), xz, 704, h=390, p=W.P_LALKI - 0.012, rot=1.5 * math.sin((t - tb) * 22) * math.exp(-6 * max(0, t - tb)) * (t > tb), rodzaj="dekoracja")
    c = math.cos(kat)
    strona = 1 if obr > 0.5 else -1
    st_k = max(0.06, abs(c))
    W.rz(st, t, "drogowskaz HOME", RZ.drogowskaz(230, 90, "HOME", 0, strona), xz + strona * 26 * st_k, yz + 34, w=212, p=W.P_LALKI - 0.0115, sx=st_k, rot=1.2 * math.sin(t * 2.1), napisy=st_k > 0.98, oprocz=("pasazerka", "auto pasazerka"))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04, extra=(1.0, 1.0, 1.0))


@KL.klocek
def slup(seed=1847):
    w, h = 34, 330
    return KL.sklej(w, h, [(KL.P([(8, h), (10, 8), (17, 2), (24, 8), (27, h)]), (126, 92, 62), dict(edge=2, shade=0.2)), (KL.R(4, h - 16, 30, h), (96, 116, 78), dict(edge=1))], seed)


# ---------- 68 ----------

def s_t_1900(st, w, t, T):
    ta, tp, tg = sl("t_1900", "again"), sl("t_1900", "pays"), sl("t_1900", "go")
    v = 118.0
    xm = lambda c: 330 + v * c  # noqa: E731
    A.kadr(st, t, T, "PS", na=(500, 440), do=(500 + v * T * 0.94, 440), ruch_="panorama", seed=68, od=-0.6, przez=T + 0.9, wejscie=(-30, 0, 0.8), wstrzas=[(tg, 5)])
    pejzaz(st, t, (208, 122, 84), (244, 212, 150), (122, 116, 132), (176, 146, 102), (140, 128, 92), chmury=(244, 178, 122), seed=9, y=612)
    # korek w głębi po horyzont
    for i in range(11):
        W.auto(st, t, f"auto w głębi {i}", -200 + 190 * i, 636, 62, rodzaj="dzis", kolor=((150, 96, 84), (110, 120, 134), (190, 170, 130), (120, 104, 120))[i % 4], p=P.wzgorza + 0.002, droga=0, typ=("hatchback", "van", "kombi")[i % 3], swiatla=0.0)
    droga_boczna(st, 640, kolor=(168, 158, 150), x=1000)
    # korek z bliska: kierowcy, w które okna wpadają książki
    trab = lambda i: A.puls(t, tg + 0.05 * i, 0.05, 0.5, 0.2)  # noqa: E731
    AU = ((90, "hatchback", (90, 122, 128), "gosc_chudy"), (470, "kombi", (196, 86, 60), "turysta"), (860, "hatchback", (222, 184, 96), "gosc_dama"), (1250, "van", (104, 118, 140), "gosc_mlody"), (1640, "hatchback", (150, 70, 84), "gosc_broda"), (2030, "kombi", (110, 134, 104), "gosc_pani"))
    okna = {}
    rzuty = ((ta, 1), (tp, 2))
    for i, (x, typ, kol, kto) in enumerate(AU):
        lapie = [c for c, j in rzuty if j == i]
        zl = lapie and t > lapie[0]
        tr = trab(i)
        W.auto(st, t, f"auto {i}", x + 4 * math.sin(t * 0.9 + i), 676, 172, rodzaj="dzis", kolor=kol, typ=typ, droga=0, p=W.P_LALKI - 0.02, skok=4 * abs(math.sin(t * 26)) * tr, swiatla=0.35 + 0.4 * tr,
               ludzie=[(kto, dict(hatchback=0.52, kombi=0.46, van=0.47)[typ], dict(twarz_zakryta=True, h=112, glebia=-2.4, rzad="za_autem", przod=16 if not zl else 30, mina=[(0.0, "neutral")] + ([(lapie[0], "zdziwienie")] if lapie else []) + [(tg, "zlosc")]))])
        okna[i] = (x + 10, 676 - 112)
        if tr > 0.05:
            W.rz(st, t, f"klakson {i}", klakson(), x + 186, 676 - 96, h=96 * (0.7 + 0.3 * tr) * (1 + 0.08 * math.sin(t * 40)), p=W.P_LALKI - 0.016, anchor=(0.0, 0.5), alpha=min(1.0, tr * 2))
    # burmistrz pcha ten sam wózek
    x = xm(t)
    uch = wozek_pelny(st, t, x + 150, 704, x, h=128, stos=7)
    prz = [(c, j) for c, j in rzuty]
    zam = max(A.puls(t, c - 0.5, 0.25, 0.12, 0.3) for c, _ in prz)
    rzut = max(A.okno(t, c - 0.4, c - 0.12) if t < c + 0.25 else 0.0 for c, _ in prz)
    szk = K.lalka(st, t, "burmistrz", "burmistrz", x, h=332, hop=7, lean=6 - 4 * zam, tyl=(uch[0] + 4, uch[1] + 2), przod=(lambda s: (uch[0] + 6 + (s["bark_przod"][0] + 40 + 34 * rzut - uch[0] - 6) * zam, uch[1] + 1 + (s["bark_przod"][1] - 64 + 20 * rzut - uch[1] - 1) * zam)), kiwa=-6 * zam, mina=[(0.0, "neutral"), (ta - 0.5, "radosc")])
    for c, j in prz:
        a0, a1 = c - 0.14, c + 0.34
        if c - 0.42 < t <= a0:
            hx, hy = szk["przod"]["dlon"]
            W.rz(st, t, "książka rzucana", RZ.ksiazka(120, 170, 14), hx, hy - 4, h=66, p=szk["p"] + 0.003, anchor=(0.5, 0.75), rot=-14)
        elif a0 < t < a1:
            k = (t - a0) / (a1 - a0)
            xh = xm(a0) + 78
            cel = okna[j]
            W.rz(st, t, "książka rzucana", RZ.ksiazka(120, 170, 14), xh + (cel[0] - xh) * k, 420 + (cel[1] - 420) * k - 90 * math.sin(math.pi * k), h=66 - 16 * k, p=W.P_LALKI + 0.004 - 0.02 * k, anchor=(0.5, 0.5), rot=-14 + 330 * k)
        elif t >= a1:
            W.rz(st, t, f"książka w aucie {j}", RZ.ksiazka(120, 170, 14), okna[j][0] - 40, okna[j][1] + 8, h=40, p=W.P_LALKI - 0.0196, anchor=(0.5, 0.8), rot=8 + 6 * math.sin((t - a1) * 14) * math.exp(-4 * (t - a1)))
    # ślimak dalej wyprzedza wózek
    sx = A.tor(t, (0.0, 380), (T - 0.4, xm(T) + 330), (T, xm(T) + 372))
    slimak(st, t, sx, 712)
    W.rampa_dluga(st, 640 + 1500)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.05, 0.98, 0.92))


@KL.klocek
def klakson(seed=1849):
    """Trzy ząbkowane fale dźwięku klaksonu."""
    w, h = 90, 110
    parts = []
    for i in range(3):
        r = 26 + i * 24
        pts = [(4 + r * math.cos(a), 55 + r * math.sin(a) * 0.9) for a in [(-0.8 + 1.6 * j / 8) for j in range(9)]]
        pts = [(x + (5 if j % 2 else -3), y) for j, (x, y) in enumerate(pts)]
        parts.append((KL.L(pts, 8), (246, 214, 110) if i % 2 == 0 else (236, 120, 74), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


K.RZEDY["za_autem"] = W.P_LALKI - 0.0208
