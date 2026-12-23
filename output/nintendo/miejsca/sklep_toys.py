"""Miejsce: ulica przed sklepem TOYS (PLAN_MIEJSC: sklep_toys, plener; grudzień 1966 i lato 1980).

Znak rozpoznawczy: licznik na pasiastym daszku. Palety: śnieg i złoto witryny; latem biel słońca i czerwień parasoli.
Ujęcia: reka_milion (PO: ramiona z dziećmi strzelają z drzwi, licznik staje na 1,000,000), d_miliony (PO: kartonik 100,000 i ulica pełna graczy).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "sklep_toys"
PLENER = True
FX0, FW, FH = 250, 780, 520  # fasada sklepu: lewa krawędź, szerokość, wysokość nad chodnikiem
Y_CH = 606  # próg sklepu
WIT, DRZ = (320, 392, 640, 566), (770, 372, 900, 606)  # witryna i drzwi w kadrze
Y_DASZ = 300
P_F = 0.62


@KL.klocek
def _fasada(lato=False, seed=6501):
    k = (236, 214, 176) if lato else (150, 92, 72)
    y = lambda v: v - (Y_CH - FH)  # noqa: E731
    im = KL.fasada(FW, FH, k, wzor="gladka" if lato else "cegla", okna=[(WIT[0] - FX0, y(WIT[1]), WIT[2] - FX0, y(WIT[3]))], drzwi=[(DRZ[0] - FX0, y(DRZ[1]), DRZ[2] - FX0, FH)], dach="plaski", dach_kol=(98, 70, 62), opaska=(250, 240, 214),
                     cokol=(FH - 26, (120, 90, 78)), snieg=None if lato else 1.0, seed=seed)
    return im


@KL.klocek
def szyld_toys(seed=6503):
    """Szyld TOYS (arkusz 360 × 110): cztery różnobarwne kwadraty z literami."""
    im = KL.sklej(360, 110, [(KL.R(4 + 89 * i, 6 + 4 * (i % 2), 86 + 89 * i, 100 + 4 * (i % 2)), k, dict(edge=3)) for i, k in enumerate(((206, 60, 50), (58, 116, 164), (232, 170, 50), (86, 146, 90)))], seed)
    return KL.warstwa(im, lambda d: [KL.napis(d, (45 + 89 * i, 54 + 4 * (i % 2)), z, 72, (255, 248, 230), waga=900) for i, z in enumerate("TOYS")])


@KL.klocek
def daszek(lato=False, seed=6505):
    """Pasiasty daszek nad witryną i drzwiami (arkusz 700 × 78)."""
    kol = ((206, 56, 48), (252, 244, 226))
    parts = []
    for i in range(20):
        x0, x1 = 20 + 33 * i, 20 + 33 * (i + 1)
        g = lambda x: 40 + (x - 350) * 0.94 + 310 * 0 + 310  # noqa: E731
        parts.append((KL.P([(g(x0) - 0, 0), (g(x1) - 0, 0), (x1 + 0, 58), (x0 - 0, 58)]), kol[i % 2], dict(edge=0, shade=0.2)))
        parts.append((KL.E((x0 + x1) / 2, 60, 17, 14), kol[i % 2], dict(edge=1)))
    return KL.sklej(700, 80, parts, seed)


@KL.klocek
def zaspa(w=680, h=34, seed=6507):
    """Czapa śniegu na daszku."""
    import random
    r = random.Random(seed)
    pts = [(2, h)] + [(2 + (w - 4) * i / 16, 6 + r.uniform(0, 9) + 12 * (i in (0, 16))) for i in range(17)] + [(w - 2, h)]
    return KL.sklej(w, h, [(KL.P(pts), (244, 248, 254), dict(edge=2, kind="gladki", cien=0.3))], seed)


@KL.klocek
def licznik_ram(seed=6509):
    return KL.sklej(400, 76, [(KL.R(0, 0, 400, 76), (56, 46, 48), dict(edge=3)), *[(KL.R(10 + 55 * i, 9, 58 + 55 * i, 67), (248, 240, 216), dict(edge=1, kind="gladki")) for i in range(7)]], seed)


@KL.klocek
def cyfra(z, seed=6511):
    im = KL.sklej(48, 58, [(KL.R(0, 0, 48, 58), (248, 240, 216), dict(edge=0, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (24, 29), z, 48, (196, 44, 38), waga=900))


@KL.klocek
def przecinek(seed=6512):
    im = KL.sklej(20, 30, [(KL.M(KL.E(10, 10, 8, 8), KL.P([(18, 10), (15, 22), (5, 29), (3, 26), (9, 18)])), (196, 44, 38), dict(edge=0, cien=0.0))], seed)
    return im


def licznik(st, t, n, x, y, w=300, p=None, pedzi=False, nazwa="licznik"):
    """Licznik z siedmioma okienkami: liczba n wyrównana do prawej; pędzący trzęsie cyframi."""
    p = p or P_F + 0.03
    u = K.uk(st, t)
    k = w / 400
    u.put(nazwa, KL.spr("licznik", licznik_ram(), rim=1), x, y, p, "dekoracja", w=w, anchor=(0.5, 0.5), shadow=(3, 5, 6, 0.4))
    s = str(int(n)).rjust(7)
    for i in (0, 3):  # przecinki tysięcy, jak na każdym liczniku w filmie
        if s[i] != " ":
            u.put(nazwa, KL.spr("przecinek", przecinek(), rim=0, crop=False, pad=0), x - w / 2 + (34 + 55 * i + 27.5) * k, y + 23 * k, p + 0.0012, "dekoracja", w=21 * k, anchor=(0.5, 0.5), shadow=None)
    for i, z in enumerate(s):
        if z != " ":
            u.put(nazwa, KL.spr(f"cyfra {z}", cyfra(z), rim=0, crop=False, pad=0), x - w / 2 + (34 + 55 * i) * k, y + (3 * math.sin(t * 70 + i * 2) if pedzi else 0), p + 0.001, "dekoracja", w=46 * k, anchor=(0.5, 0.5), shadow=None)


@KL.klocek
def witryna(lato=False, seed=6513):
    """Wnętrze witryny (340 × 190): półki; zimą pudełka ULTRA HAND i choinka, latem rzędy małych białych gier."""
    w, h = 340, 190
    parts = [(KL.R(0, 0, w, h), (250, 210, 128) if not lato else (236, 226, 200), dict(cien=0, kind="gladki"))]
    for y in (64, 126, 186):
        parts.append((KL.R(0, y, w, y + 6), (150, 98, 60), dict(edge=1)))
    if not lato:
        for y in (64, 126, 186):
            for i in range(5):
                x = 8 + 66 * i
                parts += [(KL.R(x, y - 42, x + 56, y), (244, 184, 56), dict(edge=2)), (KL.R(x + 4, y - 37, x + 52, y - 20), (196, 52, 42), dict(cien=0)), (KL.L([(x + 8, y - 14), (x + 18, y - 5), (x + 28, y - 14), (x + 38, y - 5), (x + 48, y - 14)], 3), (120, 78, 44))]
    else:
        for y in (64, 126, 186):
            for i in range(7):
                x = 10 + 47 * i
                parts += [(KL.R(x, y - 30, x + 38, y - 4), (244, 242, 236), dict(edge=2)), (KL.R(x + 10, y - 26, x + 28, y - 10), (150, 182, 150), dict(edge=1)), (KL.E(x + 5, y - 12, 3, 3), (206, 60, 50)), (KL.E(x + 33, y - 12, 3, 3), (206, 60, 50))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def skrzydlo_drzwi(lato=False, seed=6515):
    b = (64, 118, 96)
    return KL.sklej(130, 234, [(KL.M(KL.R(0, 0, 130, 234), wytnij=KL.R(18, 18, 112, 130)) if False else KL.R(0, 0, 130, 234), b, dict(edge=2)), (KL.R(18, 18, 112, 130), (252, 216, 140) if not lato else (214, 232, 232), dict(edge=1, kind="gladki")), (KL.R(18, 146, 112, 220), KL.sh(b, 0.8), dict(edge=1)), (KL.E(116, 138, 5, 5), (226, 186, 90))], seed)


def scena(st, w, t, lato=False, otw=1.0, snieg_daszek=True, czytaj=True):
    W.niebo(st, "dzien" if lato else "zmierzch", seed=6521, chmury=lato, tint=(0.92, 1.0, 1.06) if lato else (0.78, 0.84, 1.0))
    # domy obok sklepu
    for i, (x, b, h_, k) in enumerate(((-420, 360, 440, (116, 104, 116)), (-60, 330, 480, (138, 92, 74)), (1240, 400, 470, (104, 112, 120)), (1660, 400, 520, (132, 96, 80)))):
        okn = [(40 + 100 * c, 60 + 120 * r_, 100 + 100 * c, 140 + 120 * r_) for r_ in range(3) for c in range(int((b - 40) / 100))]
        st.put(KL.spr(f"światło domów {i}", W.arkusz(b, h_, [(KL.R(0, 40, b, h_), (240, 190, 104) if not lato else (150, 178, 190), dict(cien=0, kind="gladki"))], 6523), rim=0, crop=False, pad=0), x, Y_CH, 0.575, h=h_, anchor=(0.5, 1.0), shadow=None)
        W.deko(st, f"dom {i}", KL.fasada(b, h_, k if not lato else KL.mix(k, (240, 226, 200), 0.45), wzor="gladka", okna=okn, dach="plaski", dach_kol=(84, 70, 68), opaska=(220, 206, 186), snieg=None if lato else 1.0, seed=6525 + i), x, Y_CH, h=h_, p=0.58, anchor=(0.5, 1.0), napisy=False)
    x0, y0, x1, y1 = WIT
    st.put(KL.spr("witryna", witryna(lato), rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 2, P_F - 0.01, w=x1 - x0 + 12, anchor=(0.5, 1.0), shadow=None)
    x0, y0, x1, y1 = DRZ
    st.put(KL.spr("wnętrze sklepu", W.arkusz(180, 250, [(KL.R(0, 0, 180, 250), (252, 206, 120) if not lato else (120, 96, 80), dict(cien=0, kind="gladki")), (KL.R(20, 60, 160, 70), (150, 98, 60)), (KL.R(20, 130, 160, 140), (150, 98, 60))], 6529), rim=0, crop=False, pad=0), (x0 + x1) / 2, y1, P_F - 0.012, w=x1 - x0 + 10, anchor=(0.5, 1.0), shadow=None)
    W.deko(st, "fasada sklepu", _fasada(lato), FX0, Y_CH, w=FW, p=P_F, anchor=(0.0, 1.0), rim=1, napisy=False)
    st.put(KL.spr("drzwi sklepu", skrzydlo_drzwi(lato)), x1 + 2, y1, P_F + 0.004, h=y1 - y0, anchor=(1.0, 1.0), sx=1.0 - 0.72 * otw)
    W.deko(st, "szyld TOYS", szyld_toys(), 480, 118, w=290, p=P_F + 0.006, napisy=czytaj, oprocz=("dziecko 1", "dziecko 2", "ramię 1", "ramię 2"))
    W.deko(st, "daszek", daszek(lato), 612, Y_DASZ, w=640, p=P_F + 0.02, napisy=False)
    if snieg_daszek and not lato:
        st.put(KL.spr("śnieg na daszku", zaspa()), 612, Y_DASZ + 14, P_F + 0.022, w=600, anchor=(0.5, 1.0), shadow=(0, 3, 4, 0.3))
    if not lato:
        st.put(W.J.glow(), 480, 480, P_F + 0.004, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.42, shadow=None, tint=(1.0, 0.82, 0.45))
        st.put(W.J.glow(), 836, 500, P_F + 0.004, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.42, shadow=None, tint=(1.0, 0.82, 0.45))
    pl, kr = ((232, 236, 246), (214, 220, 234)) if not lato else ((222, 208, 184), (240, 232, 214))
    st.put(KL.spr("ulica sklepu", KL.ulica(2600, 260, 0.36, (206, 212, 226) if not lato else (176, 168, 160), pl, kr, None, snieg=not lato, seed=6531), rim=0, crop=False, pad=0), 640, Y_CH - 6, 0.68, w=2600, anchor=(0.5, 0.0), shadow=None)
    if lato:
        for x, s in ((108, 1.0), (1150, 1.08)):  # czerwone parasole ulicznych stolików
            st.put(KL.spr("noga parasola", W.arkusz(10, 260, [(KL.R(2, 0, 8, 260), (240, 236, 226), dict(edge=1))], 6533)), x, 652, 0.70, h=250 * s, anchor=(0.5, 1.0))
            st.put(KL.spr("parasol", parasol()), x, 652 - 250 * s, 0.701, w=270 * s, anchor=(0.5, 0.3), rot=1.5 * math.sin(t * 1.3 + x))
    else:
        W.latarnia(st, 1140, y=150, h=470, p=0.70, swieci=0.95, plama_y=646)
    W.rampa(st)


@KL.klocek
def parasol(seed=6535):
    parts = []
    for i in range(6):
        a0, a1 = math.pi * i / 6, math.pi * (i + 1) / 6
        parts.append((KL.P([(150, 6), (150 - 146 * math.cos(a0), 82 - 0 * a0), (150 - 146 * math.cos((a0 + a1) / 2), 94), (150 - 146 * math.cos(a1), 82)]), ((206, 56, 48), (250, 242, 224))[i % 2], dict(edge=1)))
    return KL.sklej(300, 98, parts, seed)


def snieg(st, t, n=90, seed=7, p=None):
    """Płatki śniegu przez cały kadr: dwie głębie, wolne wahadło."""
    r = W.SW._rnd
    for i in range(n):
        blisko = i % 5 == 0
        v = 70 + 60 * r(i + seed) + 70 * blisko
        y = (760 * r(i * 7 + seed) + v * t) % 780 - 40
        x = -120 + 1520 * r(i * 3 + seed + 1) + 22 * math.sin(t * 1.1 + i)
        st.put(KL.spr("płatek śniegu", W.arkusz(14, 14, [(KL.E(7, 7, 6, 6), (252, 253, 255), dict(cien=0))], 6537)), x, y, (W.P_PRZOD + 0.03) if blisko else 0.70, h=(8 if blisko else 5) * (0.7 + 0.6 * r(i * 5)), anchor=(0.5, 0.5), shadow=None, alpha=0.95)


KOLEJKA = (("tata", 306, 606), ("dziecko_1", 176, 516), ("mama", 296, 416), ("dziecko_4", 182, 330), ("dyrektor_3", 304, 232), ("dziecko_2", 170, 150), ("przechodzien", 300, 50), ("mama", 296, -60))
STRZALY = ((0.0, (1112, 530), "dziecko_3"), (1.2, (936, 186), "dziecko_2"), (2.2, (1086, 250), "dziecko_1"), (3.2, (1236, 316), "dziecko_4"))


def s_reka_milion(st, w, t, T):
    """PO, odjazd: śnieg, zawieszka DECEMBER 1966. Kolejka przed sklepem TOYS, z drzwi wystrzela ramię z dzieckiem na końcu, potem co sekundę
    następne; na „first million” licznik na daszku pędzi; na „seller” staje na 1,000,000, a śnieg z daszku spada sprzedawcy na głowę."""
    t_f, t_s = sl("reka_milion", "first"), sl("reka_milion", "seller")
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (800, 430)), (1.0, (740, 400)), (t_f, (700, 376)), (T, (690, 372))), ruch_="stoi", seed=670, wejscie=(-50, 0, 0.5), wstrzas=[(s[0] + 0.02, 6) for s in STRZALY] + [(t_s + 0.32, 8)])
    W.zbliz(st, A.tor(t, (0.0, 1.32), (1.1, 1.18), (t_f, 1.06), (T, 1.0)))
    spada = t_s + 0.05
    scena(st, w, t, snieg_daszek=t < spada, czytaj=t > 1.1)
    q = A.okno(t, 0.0, t_f)
    n = 31 + 11 * int(t * 2.2) if t < t_f else 1000000 * A.gladko(A.okno(t, t_f, t_s)) ** 1.6
    licznik(st, t, n, 700, Y_DASZ - 38, w=270, pedzi=t_f < t < t_s)
    if t > t_s:
        K.uk(st, t).napis("licznik", (0.02, 0.1, 0.98, 0.9), "1,000,000", oprocz=("ramię 1", "ramię 2", "dziecko 2"))
        W.SW.iskry(st, t, t_s, 700, Y_DASZ - 38, p=P_F + 0.04, seed=671, col=(1.0, 0.86, 0.4))
    # kolejka przesuwa się z każdym strzałem
    for i, (key, h, x) in enumerate(KOLEJKA[:7]):
        kr = sum(A.gladko(A.okno(t, s[0] + 0.25 + 0.07 * i, s[0] + 0.55 + 0.07 * i)) for s in STRZALY[1:]) * 22
        idz = any(s[0] + 0.25 + 0.07 * i < t < s[0] + 0.55 + 0.07 * i for s in STRZALY[1:])
        K.lalka(st, t, f"kolejka {i}", key, x + kr - 66, h=h, flip=1.0, wejscie=False, glebia=-0.004 * (i % 2), hop=5 if idz else 0, przod=20 + 60 * A.puls(t, 0.15 + 0.13 * i, 0.15, 0.25, 0.3) * (h < 200), tyl=6,
                mina=[(0.0, "radosc" if h < 200 or i % 3 == 0 else "neutral"), (0.3 + 0.1 * i, "zdziwienie"), (1.0 + 0.1 * i, "radosc")], kiwa=-5 + 3 * math.sin(t * 3 + i * 1.7))
    # sprzedawca przy drzwiach
    X_SP = 716
    z = A.okno(t, spada, spada + 0.3)
    ud = A.puls(t, spada + 0.28, 0.04, 0.1, 0.35)
    szk = K.lalka(st, t, "sprzedawca", "sprzedawca", X_SP, h=300, flip=1.0, wejscie=False, glebia=0.002, przod=A.tor(t, (0, 60), (0.4, 30), (1.0, 30), (1.2, 62), (1.6, 30), (2.0, 30), (2.2, 62), (2.6, 30), (3.0, 30), (3.2, 62), (3.6, 24)), tyl=10, sink=0.06 * ud, lean=-2 * ud,
                  mina=[(0.0, "radosc"), (t_f + 0.1, "zdziwienie"), (spada + 0.28, "strach"), (spada + 0.8, "radosc")], kiwa=A.tor(t, (0, 0), (t_f, -8), (t_s, -10), (spada + 0.3, 8)))
    if t > spada:
        gx, gy = szk["punkt"](150, 30)
        for i in range(9):  # śnieg z całego daszku: brył zsuwa się i spada
            x = 340 + 66 * i
            yk = 640 if abs(x - X_SP) > 50 else gy
            y = Y_DASZ + 44 + (yk - Y_DASZ - 44) * min(1.0, (z + 0.0) ** 2)
            st.put(KL.spr(f"bryła śniegu {i % 3}", bryla(i % 3)), x, y, W.P_LALKI + 0.004 if abs(x - X_SP) <= 50 else 0.70, w=112 if abs(x - X_SP) <= 50 else 84, anchor=(0.5, 0.8), rot=14 * math.sin(i * 3) * z, shadow=(1, 3, 4, 0.3))
        for i in range(12):
            q = (t - spada - 0.28) / 0.6
            if 0 < q < 1:
                a = math.pi + math.pi * i / 11
                st.put(KL.spr("obłok śniegu", W.obloczek(seed=51 + i % 4)), X_SP + 120 * q ** 0.6 * math.cos(a), gy - 6 + 60 * q ** 0.6 * math.sin(a) * 0.7 + 30 * q * q, W.P_LALKI + 0.006, h=26 + 30 * q, anchor=(0.5, 0.5), alpha=0.9 * (1 - q), shadow=None)
    # ramiona z dziećmi
    u = K.uk(st, t)
    for i, (t0, cel, key) in enumerate(STRZALY):
        if t < t0 - 0.02 and i:
            continue
        q = A.ruch(A.okno(t, t0 - (0.16 if i == 0 else 0.0), t0 + 0.34), 0.0, 0.10)
        kol = 9 * math.exp(-1.2 * max(0, t - t0 - 0.3)) * math.sin((t - t0) * 9) + 4 * math.sin(t * 2.2 + i)
        baza = (DRZ[0] + 66, 500 - 24 * i)
        c = (baza[0] + (cel[0] - baza[0]) * q, baza[1] + (cel[1] - baza[1]) * q + kol * q)
        d = math.hypot(cel[0] - baza[0], cel[1] - baza[1])
        pr_ = W.P_LALKI - 0.02 + 0.0016 * i
        if q > 0.04:
            W.ramie(st, t, f"ramię {i}", baza[0], baza[1], c, pr_, n=max(5, int(d / 46)), dl=54, chwyt=0.8)
        hk = 150
        u.rzedy["na ramionach"] = pr_ + 0.0012
        prawo = 1.0 if cel[0] > baza[0] else -1.0
        K.lalka(st, t, f"dziecko {i}", key, c[0] + 22 * prawo, h=hk, y=W.y_siedzi(key, hk, c[1] - 4), siedzi=True, nogi=c[1] + 62 + 8 * math.sin(t * 8 + i), rzad="na ramionach", flip=prawo, wejscie=False, przod=140 + 22 * math.sin(t * 11 + i), tyl=-120 + 20 * math.sin(t * 10 + i * 2),
                mina="radosc", kiwa=8 * math.sin(t * 7 + i), alpha=min(1.0, 4 * q) if q < 0.25 else 1.0)
    snieg(st, t)
    W.zawieszka_czas(st, t, "DECEMBER 1966", t0=-0.35, trwanie=1.5, x=330, y=92)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.98, 0.98, 1.06))


@KL.klocek
def bryla(i=0, seed=6541):
    import random
    r = random.Random(seed + i)
    return KL.sklej(110, 46, [(KL.M(*[KL.E(20 + 14 * j, 30 - 8 * r.random(), 18, 14) for j in range(6)]), (246, 249, 255), dict(edge=2, kind="gladki"))], seed + i)


def s_d_miliony(st, w, t, T):
    """PO, odjazd: ta sama ulica latem. Yokoi stawia przed sklepem TOYS jeden kartonik 100,000; na „hundred thousand” poprawia go, żeby stał równo;
    na „tens of millions” ulica zapełnia się po dachy ludźmi z nosami w dłoniach; na „millions” tłum unosi kartonik nad głowami, a on biegnie za nim."""
    t_h, t_t, t_m = sl("d_miliony", "hundred"), sl("d_miliony", "tens"), sl("d_miliony", "millions")
    odj = A.gladko(A.okno(t, t_t - 0.2, t_m + 0.3))
    A.kadr(st, t, T, "PO", na=A.tor(t, (0.0, (560, 500)), (t_t - 0.2, (590, 500)), (t_m + 0.3, (680, 372)), (T, (730, 372))), ruch_="stoi", seed=672, wejscie=(-60, 0, 0.7))
    W.zbliz(st, 1.5 - 0.46 * odj + 0.05 * A.gladko(A.okno(t, 0, t_t)) * (1 - odj))
    scena(st, w, t, lato=True, otw=0.0)
    XK = 654
    kn = A.tor(t, (0.0, -7), (0.5, -7), (t_h, -7), (t_h + 0.25, 3), (t_h + 0.55, -1.5), (t_h + 0.75, 0))
    st_ = A.gladko(A.okno(t, -0.1, 0.42))  # stawia
    un = A.ruch(A.okno(t, t_m - 0.05, t_m + 0.4), 0.05, 0.08)
    jed = max(0.0, t - t_m - 0.35)
    x_k = XK - 30 * (1 - st_) + 230 * jed ** 1.2
    y_k = 672 - 90 * (1 - st_) - 300 * un + 9 * math.sin(t * 9) * (un > 0.9)
    # Yokoi: stawia kartonik, kuca przy nim, poprawia, potem podnosi głowę i biegnie
    X0 = 520
    bieg = A.okno(t, t_m + 0.3, T)
    x = X0 + 130 * bieg ** 1.2
    kuca = A.gladko(A.okno(t, -0.2, 0.35)) * (1 - A.gladko(A.okno(t, t_t - 0.1, t_t + 0.2)))
    if t < 0.6:
        przod, tyl = W.dosieg((x_k - 56, y_k - 60)), W.dosieg((x_k - 60, y_k - 30), "tyl")
    elif t < t_h + 0.95:
        kl = 6 * math.sin(t * 6)
        przod, tyl = W.dosieg(A.siega((x_k - 58 - kl, y_k - 74), t, t_h - 0.35, t_h - 0.1, t_h + 0.8, t_h + 1.0, kat0=30)), 14
    else:
        kr = math.sin(t * 13)
        przod, tyl = (150 + 10 * kr, 120 - 10 * kr) if bieg > 0 else (A.tor(t, (t_h + 0.95, 30), (t_t, 14), (t_t + 0.3, 40)), 10)
    K.lalka(st, t, "yokoi", "yokoi_garnitur", x, h=312, flip=1.0, wejscie=False, sink=0.2 * kuca, hop=14 if bieg > 0 else 0, przod=przod, tyl=tyl, lean=A.tor(t, (0, 8), (0.6, 4), (t_h, 10), (t_h + 0.8, 2), (t_t, 0), (t_t + 0.2, -5), (t_m, -8), (t_m + 0.4, 9)),
            mina=[(0.0, "radosc"), (t_t + 0.05, "zdziwienie"), (t_m + 0.2, "strach")], kiwa=A.tor(t, (0, 14), (0.9, 6), (t_h, 16), (t_h + 0.8, 4), (t_t, -6), (t_m, -12), (T, -8)))
    u = K.uk(st, t)
    W.rzecz(st, t, "kartonik 100,000", kartonik(), x_k, y_k, 104, W.P_PRZOD + (0.002 if un < 0.05 else 0.010), rot=kn + 5 * math.sin(t * 8) * (un > 0.9))
    if t > 0.45 and un < 0.02:
        u.napis("kartonik 100,000", (0.06, 0.35, 0.94, 0.8), "100,000", oprocz=("yokoi",))
    # tłum: rośnie rzędami od przodu po dachy, każdy osobno, każdy patrzy w swoją grę
    if t > t_t - 0.35:
        r = W.SW._rnd
        BAR = ((206, 70, 58), (240, 182, 60), (70, 130, 160), (250, 240, 220), (92, 150, 100), (222, 120, 60), (120, 90, 140), (60, 70, 100))
        WL = ((40, 34, 34), (74, 54, 42), (150, 146, 142), (34, 30, 36))
        for rz, (y, h, p, n, dt) in enumerate(((Y_CH + 14, 176, 0.695, 17, 0.42), (Y_CH + 42, 196, 0.72, 15, 0.26), (W.STOPY + 24, 230, W.P_LALKI - 0.02, 14, 0.12), (W.STOPY + 96, 250, W.P_PRZOD + 0.006, 13, 0.0))):
            for i in range(n):
                x = -90 + 1460 * (i + 0.5 + 0.5 * (r(rz * 31 + i) - 0.5)) / n
                if rz == 3 and abs(x - 560) < 95 and t < t_m + 0.3:
                    x += 190 if x > 560 else -190
                q = A.ruch(A.okno(t, t_t - 0.3 + dt + 0.3 * r(i * 7 + rz), t_t + dt + 0.3 * r(i * 7 + rz)), 0.0, 0.1)
                if q <= 0.01:
                    continue
                hh = h * (0.9 + 0.2 * r(i * 5 + rz))
                img = W.grajacy(230, BAR[(i * 3 + rz * 5) % 8], WL[(i + rz) % 4], seed=6551 + (i * 3 + rz * 5) % 8)
                st.put(KL.spr(f"gracz {(i * 3 + rz * 5) % 8} {(i + rz) % 4}", img), x + 50 * jed * (rz == 3), y + (1 - q) * (hh + 60) - 4 * abs(math.sin(t * 6 + i * 1.3 + rz)), p + 0.0002 * i, h=hh, anchor=(0.5, 1.0), sx=1 if r(i * 11 + rz) > 0.35 else -1, shadow=(2, 3, 4, 0.3))
        for i in range(9):  # na dachach
            q = A.ruch(A.okno(t, t_t + 0.35 + 0.05 * i, t_t + 0.65 + 0.05 * i), 0.0, 0.12)
            if q > 0.01:
                x, y = ((300, 86), (380, 86), (860, 86), (950, 86), (-40, 126), (50, 126), (1120, 136), (1210, 136), (1300, 136))[i]
                img = W.grajacy(230, BAR[(i * 5) % 8], WL[i % 4], seed=6551 + (i * 5) % 8)
                st.put(KL.spr(f"gracz {(i * 5) % 8} {i % 4}", img), x, y + 8 + (1 - q) * 120, P_F - 0.02 if 250 < x < 1030 else 0.57, h=112, anchor=(0.5, 1.0), sx=1 if i % 2 else -1, shadow=None)
        for i, dx in enumerate((-46, -14, 24, 52)):  # ręce tłumu pod kartonikiem
            if un > 0.05:
                k = BAR[(i * 2 + 1) % 8]
                st.put(KL.spr(f"ręka tłumu {i}", W.arkusz(26, 190, [(KL.R(4, 22, 22, 190), k, dict(edge=1)), (KL.E(13, 14, 12, 13), (228, 186, 152), dict(edge=1))], 6561 + i)), x_k + 1.3 * dx, y_k - 26 + 3 * math.sin(t * 9 + i), W.P_PRZOD + 0.0115, h=240, anchor=(0.5, 0.0), rot=4 * math.sin(i * 2 + t * 5), shadow=(1, 2, 3, 0.3))
    W.swiatlo(st, w, t, dim=1.05, extra=(1.05, 1.02, 0.95))


@KL.klocek
def kartonik(seed=6571):
    """Kartonik z napisem 100,000 (arkusz 200 × 150)."""
    k = (206, 164, 110)
    im = KL.sklej(200, 150, [(KL.P([(0, 26), (18, 4), (188, 4), (200, 26)]), KL.sh(k, 1.15), dict(edge=2)), (KL.R(0, 24, 200, 150), k, dict(edge=2, shade=0.14)), (KL.R(88, 4, 112, 60), (238, 220, 180), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (100, 98), "100,000", 42, (110, 54, 38), waga=900))
