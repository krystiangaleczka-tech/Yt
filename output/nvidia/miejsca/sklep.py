"""Miejsce: sklep komputerowy w Dolinie Krzemowej — 1995 (zwroty NV1) i sierpień 1997 (premiera RIVA 128), dzień
(PLAN_MIEJSC: sklep).

Paleta: morski błękit ścian, żółć cenówek, beż kafli. Z lewej witryna na ulicę i dwa regały z pudełkami (na drugim
karty graficzne: NV1 w 1995, RIVA 128 w 1997), z prawej lada z kasą; nad ladą licznik sprzedaży (1997).
Sprzedawca stoi za ladą; klientem jest ten sam gracz, który w 1999 dostanie GeForce 256 (gracz99).
Ujęcia: nv1_polki, riva_premiera (Akt I).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "sklep"
OKNO = (30, 150, 200, 430)
BLEKIT, BEZ, ZOLC = (46, 108, 128), (226, 214, 186), (240, 200, 60)
X_REG = (300, 570)
H_REG = 430
LADA_X, LADA_H = 1000, 150
FU_STOS, FU_KASA, FU_KARTA = 0.13, 0.45, 0.22
NV1 = ((40, 120, 64), "NV1")
RIVA = ((34, 36, 40), "RIVA\n128")
SOFT = [((176, 60, 52), "GAME"), ((60, 84, 150), "SOFT"), ((210, 170, 60), "CD-ROM"), ((120, 70, 130), "GAME"), ((70, 130, 140), "DOS")]


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, BLEKIT, wzor="panele", wzor_kolor=KL.sh(BLEKIT, 0.92), gzyms=(-6, BEZ),
                     boazeria=(470, KL.sh(BLEKIT, 0.78), "listwy"), cokol=(566, (90, 84, 76)), otwory=[("okno", OKNO)],
                     opaska=(210, 204, 190), x0=W.SC_X0, y0=W.SC_Y0, seed=97)


@KL.klocek
def pudelko(kolor, napis, akcent=(118, 190, 0), seed=621):
    """Pudełko z oprogramowaniem albo kartą (arkusz 60 × 76): front z pasem, napisem i obrazkiem."""
    w, h = 60, 76
    parts = [(KL.R(0, 0, w, h), kolor, dict(edge=2, shade=0.15)), (KL.R(0, 0, w, 14), KL.sh(kolor, 0.75), dict(edge=1)),
             (KL.R(8, 36, w - 8, 62), KL.mix(kolor, (240, 240, 240), 0.35), dict(kind="gladki", edge=1)),
             (KL.R(0, h - 8, w, h - 3), akcent)]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 25), napis, 11 if "\n" in napis else (13 if len(napis) > 4 else 16), (246, 244, 236), waga=900))


@KL.klocek
def cenowka(seed=623):
    im = KL.sklej(26, 14, [(KL.R(0, 0, 26, 14), ZOLC, dict(kind="gladki", edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (13, 7), "$", 10, (60, 40, 20), waga=900))


@KL.klocek
def kasa(seed=625):
    """Kasa sklepowa (arkusz 130 × 110): obudowa, klawisze, okienko z kwotą; szuflada osobno (szuflada())."""
    w, h = 130, 110
    parts = [(KL.P([(10, 30), (w - 10, 30), (w, h), (0, h)]), (190, 186, 176), dict(edge=2, shade=0.2)),
             (KL.R(30, 0, 100, 32), (170, 166, 158), dict(edge=2)), (KL.R(38, 6, 92, 24), (30, 40, 34), dict(kind="gladki"))]
    for i in range(4):
        for j in range(5):
            parts.append((KL.R(20 + j * 19, 44 + i * 13, 34 + j * 19, 54 + i * 13), (90, 90, 96) if (i + j) % 4 else (200, 70, 60), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (65, 15), "0.00", 14, (120, 240, 140), waga=700))


@KL.klocek
def szuflada(seed=627):
    """Szuflada kasy z przegródkami (pusta)."""
    w, h = 126, 26
    parts = [(KL.R(0, 0, w, h), (170, 166, 158), dict(edge=2)), (KL.R(6, 4, w - 6, h - 6), (60, 60, 64), dict(kind="gladki"))]
    for x in range(26, w - 10, 22):
        parts.append((KL.R(x, 4, x + 3, h - 6), (150, 146, 140)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def moneta(seed=629):
    return KL.sklej(20, 20, [(KL.E(10, 10, 9, 9), (214, 178, 80), dict(edge=1)), (KL.E(10, 10, 5, 5), (236, 204, 110))], seed)


@KL.klocek
def licznik(tekst, seed=631):
    """Tablica licznika sprzedaży nad ladą (arkusz 420 × 80)."""
    w, h = 420, 80
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (40, 40, 46), dict(edge=2)), (KL.R(8, 8, w - 8, h - 8), (22, 24, 28), dict(kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2), tekst, 40, (250, 214, 90), waga=900))


@KL.klocek
def karta_riva(seed=633):
    """RIVA 128 postawiona na ladzie (arkusz 200 × 90): zielona płytka z chipem i napisem."""
    w, h = 200, 90
    parts = [(KL.R(0, 0, w - 16, h - 14), (40, 120, 64), dict(kind="gladki", edge=2)), (KL.R(24, h - 14, 140, h), (214, 176, 72), dict(kind="gladki")),
             (KL.R(70, 16, 122, 62), (34, 34, 38), dict(edge=1)), (KL.R(w - 16, 0, w, h - 4), (184, 186, 192), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (96, 39), "RIVA\n128", 12, (230, 232, 236), waga=900))


def scena(st, w, t, rok=1995, licz=None):
    """Sklep: witryna, regały z pudełkami, lada z kasą (licznik nad ladą w 1997)."""
    W.okno(st, OKNO, KL.okno(170, 280, (210, 206, 196), szpr=(1, 2)), KL.widok(320, 420, "ulica", "dzien", seed=51))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "kafle", (232, 226, 208), (204, 198, 180), seed=53))
    W.deko(st, "szyld", KL.plakat(420, 70, ZOLC, "COMPUTERS · SOFTWARE · GAMES", kolor_txt=(40, 60, 80), motyw="brak", seed=55), 330, 100, h=60)
    W.deko(st, "plakat 3D", KL.plakat(150, 200, (180, 60, 50), "NEW!\n3D CARDS" if rok == 1997 else "NEW!\n3D GAMES", motyw="gwiazda",
                                     akcent=ZOLC, seed=57), 1180, 150, h=170)
    for x in (300, 900):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (214, 214, 210)), h=56, y=-10, seed=800 + x, swiatlo_=(0.96, 1.0, 1.0), alpha=0.2,
                w_swiatla=640)
    for k, x in enumerate(X_REG):
        W.mebel(st, t, f"regał {k + 1}", f"sk_regal{k}", KL.regal(300, 500, (196, 190, 176), polki=4, ksiazki=None, seed=59 + k), x, H_REG,
                rzad="przy_scianie")
    u = K.uk(st, t)
    for k in range(2):
        for i in range(4):
            x, y = u.powierzchnia(f"regał {k + 1}", f"polka{i + 1}", 0.5)
            W.rzecz(st, t, f"cenówka {k}.{i}", cenowka(), x - 70 + 40 * (i % 2), y + 9, 11, W.P.wzgorza + 0.004)
    W.mebel(st, t, "lada", "sk_lada", KL.lada(520, 150, front=(206, 186, 148), blat=(236, 230, 214), chrom=(196, 200, 206), seed=61), LADA_X,
            LADA_H, rzad="przy_scianie", glebia=3.0)
    W.na_meblu(st, t, "kasa", kasa(), "lada", FU_KASA, 80)
    if licz is not None:
        W.deko(st, "licznik", licznik(licz), 1000, 200, h=54, p=W.P_DEKO + 0.004)
        for dx in (-120, 120):
            st.line([(1000 + dx, -40), (1000 + dx, 202)], W.P_DEKO + 0.003, width=1.6, color=(60, 50, 40))
    W.rampa(st)


def polka_pudelek(st, t, k, i, rodzaj, ile=4, znika=None):
    """Pudełka na półce i regału k (od lewej); rodzaj — (barwa, napis) albo None (mieszane oprogramowanie);
    znika — [(chwila, ...)]: pudełko j znika w chwili znika[j] (kupione)."""
    u = K.uk(st, t)
    for j in range(ile):
        fu = 0.16 + 0.68 * j / max(1, ile - 1)
        if znika is not None and j < len(znika) and znika[j] is not None and t >= znika[j]:
            continue
        kol, napis = rodzaj if rodzaj else SOFT[(i * 3 + j + k) % len(SOFT)]
        x, y = u.powierzchnia(f"regał {k + 1}", f"polka{i + 1}", fu)
        nazwa = f"pudełko {k}.{i}.{j}"
        W.na_meblu(st, t, nazwa, pudelko(kol, napis, seed=621 + (i * 7 + j) % 5), f"regał {k + 1}", fu, 64, pow_=f"polka{i + 1}")


H_ZWR = 42
STOS = ((0, 0), (34, 0), (-34, 0), (-17, 1), (17, 1), (0, 2))  # (dx, rząd) pudełek w piramidzie zwrotów


def miejsce_zwrotu(sx, sy, n):
    dx, r = STOS[n]
    return sx + dx, sy - r * H_ZWR + 1


def gracz(st, t, x, **kw):
    a = dict(flip=1, przod=10, tyl=8)
    a.update(kw)
    return K.lalka(st, t, "gracz", "gracz", x, **a)


def sprzedawca(st, t, x, **kw):
    a = dict(flip=-1, przod=10, tyl=8, rzad="przy_scianie", glebia=-2.0)
    a.update(kw)
    return K.lalka(st, t, "sprzedawca", "sprzedawca", x, **a)


def s_nv1_polki(st, w, t, T):
    """PP, odjazd: od pierwszej klatki gracz idzie z lewej (kamera z nim) i oddaje pudełko NV1 na ladę („came back”), kolejne zwroty spadają na stos; na „cash” sprzedawca
    otwiera kasę — pusta, wytacza się jedna moneta."""
    t_back, t_cash = sl("nv1_polki", "back"), sl("nv1_polki", "cash")
    A.kadr(st, t, T, "PP", na=(840, 450), ruch_="odjazd", seed=61, wejscie=(-80, 0, 1.0))
    scena(st, w, t, 1995)
    for i in range(4):
        polka_pudelek(st, t, 0, i, None)
        polka_pudelek(st, t, 1, i, NV1 if i < 3 else None)
    u = K.uk(st, t)
    sx, sy = u.powierzchnia("lada", "blat", FU_STOS)
    p_l = u.obiekty["lada"]["p"] + 0.003
    # stos zwrotów (piramida 3-2-1): dwa leżą od początku, gracz dokłada trzecie, kolejne lecą z lewej (kolejka poza kadrem)
    t_kladzie = t_back - 0.05
    loty = (t_back + 0.45, t_back + 0.8, t_back + 1.15)
    lezy = 2 + (t >= t_kladzie) + sum(1 for tl in loty if t >= tl + 0.35)
    for n in range(lezy):
        x, y = miejsce_zwrotu(sx, sy, n)
        W.rzecz(st, t, f"zwrot {n}", pudelko(*NV1, seed=622), x, y, H_ZWR, p_l + 0.0002 * n, rot=(-1) ** n * 2, anchor=(0.5, 1.0))
    for k, tl in enumerate(loty):
        q = A.okno(t, tl, tl + 0.35)
        if 0 < q < 1:
            x1, y1 = miejsce_zwrotu(sx, sy, 3 + k)
            W.rzecz(st, t, f"zwrot leci {k}", pudelko(*NV1, seed=622), -60 + (x1 + 60) * q, 360 + (y1 - 360) * q - 120 * math.sin(math.pi * q),
                    H_ZWR, p_l + 0.002, rot=360 * q, anchor=(0.5, 1.0))
    # gracz wchodzi z pudełkiem, kładzie je na stos i wychodzi
    ch = A.chod(t, (-0.5, -120), (t_back - 0.6, 700), (t_back + 0.5, 700), (t_back + 2.0, -160), krok=8, pochyl=3)
    fl = A.zwrot(t, t_back + 0.45, 1, -1, 0.25)
    cel = miejsce_zwrotu(sx, sy, 2)
    cel = (cel[0], cel[1] - H_ZWR * 0.5)
    if t >= t_kladzie - 0.35:
        przod_g = A.siega(cel, t, t_kladzie - 0.35, t_kladzie, t_kladzie + 0.1, t_kladzie + 0.4, kat0=40)
    else:
        przod_g = lambda szk: A.niesie(szk, 0.56, "przod", 34)
    gr = gracz(st, t, flip=fl, przod=przod_g, tyl=8, mina=[(0.0, "zlosc")], **ch)
    if gr is not None and t < t_kladzie:
        W.w_dloni(st, t, "pudełko gracza", pudelko(*NV1, seed=622), gr, (0.5, 0.5), H_ZWR)
    # kasa: szuflada wyjeżdża na „cash” — pusta, wytacza się moneta
    kx, ky = u.powierzchnia("lada", "blat", FU_KASA)
    otw = A.ruch(A.okno(t, t_cash, t_cash + 0.25), 0.1, 0.05)
    W.rzecz(st, t, "szuflada", szuflada(), kx - 46 * otw, ky - 4, 22, p_l + 0.0005 if otw > 0.05 else p_l - 0.0005, anchor=(0.5, 1.0))
    sp = sprzedawca(st, t, 1080, przod=A.siega((kx + 40, ky - 40), t, t_cash - 0.35, t_cash, t_cash + 0.3, t_cash + 0.6, kat0=10),
                    mina=[(0.0, "neutral"), (t_back + 0.5, "zdziwienie"), (t_cash + 0.3, "zdziwienie")],
                    kiwa=8 * A.okno(t, t_cash + 0.4, t_cash + 0.8))
    tm = t_cash + 0.3
    if t >= tm:
        q = A.okno(t, tm, tm + 1.4)
        x0, x_kraw = kx - 80, u.powierzchnia("lada", "blat", 0.0)[0]
        x = x0 + (x_kraw - 20 - x0) * q
        y = ky - 9 + (0 if x > x_kraw else (x_kraw - x) ** 2 * 0.06)
        if q < 1:
            W.rzecz(st, t, "moneta", moneta(), x, y, 22, p_l + 0.004, anchor=(0.5, 0.5), sx=0.3 + 0.7 * abs(math.cos(t * 9)))
    W.swiatlo(st, w, t, extra=(1.0, 1.02, 1.02))


def s_riva_premiera(st, w, t, T):
    """PP, najazd: SIERPIEŃ 1997; od pierwszej klatki sprzedawca wyjmuje RIVA 128 spod lady (kamera idzie za nią
    w górę), a licznik nad ladą bije; potem stawia kartę na ladzie; na „shipped” gracz zabiera pudełka RIVA z regału,
    regał pustoszeje; na „million sold” licznik nad ladą przeskakuje na 1,000,000 SOLD."""
    t_aug, t_riva, t_ship, t_mln = (sl("riva_premiera", s) for s in ("august", "riva", "shipped", "million"))
    A.kadr(st, t, T, "PP", na=(720, 420), ruch_="dojazd", seed=62, wejscie=(0, 45, 0.9))
    if t < t_mln:
        n = int(998000 + 1999 * min(1.0, t / t_mln) ** 1.5)
        licz = f"{n:,} SOLD"
    else:
        licz = "1,000,000 SOLD"
    scena(st, w, t, 1997, licz)
    if t >= t_mln:
        st.put(W.J.glow(), 1000, 228, W.P_DEKO + 0.006, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.6 * A.puls(t, t_mln, 0.1, 0.5, 1.2) + 0.15,
               shadow=None, tint=(1.0, 0.85, 0.4))
    for i in range(4):
        polka_pudelek(st, t, 0, i, None)
    # regał 2: RIVA 128 — gracz bierze dwa z półki 2, reszta znika (wykupiona) po „million”
    biore = (t_ship + 0.1, t_ship + 0.55)
    znik = {0: [t_mln + 0.3 + 0.12 * j for j in range(4)], 1: [biore[0], biore[1], t_mln + 0.8, t_mln + 0.92],
            2: [t_mln + 1.1 + 0.12 * j for j in range(4)]}
    for i in range(3):
        polka_pudelek(st, t, 1, i, RIVA, znika=znik[i])
    polka_pudelek(st, t, 1, 3, None)
    u = K.uk(st, t)
    for i in range(3):  # puf w miejscu znikającego pudełka
        for j, tz in enumerate(znik[i]):
            if i == 1 and j < 2:
                continue
            if tz <= t < tz + 0.3:
                x, y = u.powierzchnia("regał 2", f"polka{i + 1}", 0.16 + 0.68 * j / 3)
                st.put(W.J.glow(), x, y - 30, W.P.wzgorza + 0.01, w=70, anchor=(0.5, 0.5), mode="add", alpha=0.7 * (1 - (t - tz) / 0.3),
                       shadow=None, tint=(0.5, 1.0, 0.5))
    # sprzedawca stawia kartę na ladzie
    kx, ky = u.powierzchnia("lada", "blat", FU_KARTA)
    t_staw = t_riva
    if t < t_staw + 0.15:  # trzyma kartę nad ladą od początku i opuszcza ją na „RIVA”
        q = A.gladko(A.okno(t, t_staw - 0.5, t_staw))
        wyj = 1 - A.ruch(A.okno(t, -0.15, 0.55), 0.0, 0.08)  # wyjmuje spod lady
        reka = lambda szk, q=q, wyj=wyj: (kx + 30 + 20 * wyj, ky - 30 - 26 * (1 - q) + 70 * wyj)
    else:
        reka = A.siega((kx + 30, ky - 30), t, t_staw - 1.0, t_staw - 0.99, t_staw + 0.15, t_staw + 0.5, kat0=10)
    sp = sprzedawca(st, t, 905, przod=reka,
                    mina=[(0.0, "neutral"), (t_mln, "radosc")], kiwa=6 * A.puls(t, t_mln + 0.2, 0.1, 0.1, 0.2))
    if t < t_staw and sp is not None:
        W.w_dloni(st, t, "RIVA 128", karta_riva(), sp, (0.85, 0.4), 46)
    else:
        W.na_meblu(st, t, "RIVA 128", karta_riva(), "lada", FU_KARTA, 46)
        st.put(W.J.glow(), kx, ky - 24, u.obiekty["lada"]["p"] + 0.004, w=120, anchor=(0.5, 0.5), mode="add",
               alpha=0.35 * A.puls(t, t_staw, 0.1, 0.3, 0.6), shadow=None, tint=(0.5, 1.0, 0.5))
    # gracz: wchodzi z lewej do regału, bierze dwa pudełka i niesie je przed sobą
    ch = A.chod(t, (t_riva - 0.2, -140), (t_ship - 0.3, 520), krok=8, pochyl=3)
    cele = [u.powierzchnia("regał 2", "polka2", 0.16 + 0.68 * j / 3) for j in range(2)]
    if t < biore[0] + 0.05:
        przod = A.siega((cele[0][0], cele[0][1] - 32), t, biore[0] - 0.35, biore[0], kat0=10)
    elif t < biore[1] + 0.05:
        q = A.gladko(A.okno(t, biore[0] + 0.05, biore[1]))
        a, b = (cele[0][0], cele[0][1] - 32), (cele[1][0], cele[1][1] - 32)
        przod = lambda szk, q=q: (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
    else:
        q = A.gladko(A.okno(t, biore[1] + 0.05, biore[1] + 0.4))
        b = (cele[1][0], cele[1][1] - 32)
        przod = lambda szk, q=q: (b[0] + (A.niesie(szk, 0.48, "przod", 30)[0] - b[0]) * q, b[1] + (A.niesie(szk, 0.48, "przod", 30)[1] - b[1]) * q)
    gr = gracz(st, t, przod=przod, tyl=8 + 50 * A.okno(t, biore[1], biore[1] + 0.3), mina=[(0.0, "neutral"), (t_ship, "radosc")], **ch)
    if gr is not None and t >= biore[0]:
        g = W.w_dloni(st, t, "RIVA w rękach", pudelko(*RIVA, seed=628), gr, (0.5, 0.75), 40)
        if t >= biore[1]:  # drugie pudełko leży na pierwszym
            W.rzecz(st, t, "RIVA w rękach 2", pudelko(*RIVA, seed=629), g[0] + 3, g[1] - 40 * 0.75, 40, gr["p"] + 0.0025, rot=-4)
    W.zawieszka_czas(st, t, "AUGUST 1997", t0=t_aug - 0.2, trwanie=2.6, x=680, y=150)
    W.swiatlo(st, w, t, extra=(1.04, 1.02, 0.98))
