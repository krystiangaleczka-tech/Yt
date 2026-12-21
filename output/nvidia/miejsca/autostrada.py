"""Miejsce: dziesięciopasmowa autostrada CUDA (PLAN_MIEJSC: autostrada) — pusta o różowym zmierzchu (2006–2008),
pełna świetlnych impulsów nocą (2012).

Paleta: róż zmierzchu, asfalt, zieleń drogowskazu, bursztyn tablicy. Droga z dziesięcioma pasami zbiega do
horyzontu; w poprzek bramownica z wielkim zielonym drogowskazem CUDA i lampkami nad każdym pasem; z lewej na
poboczu tablica świetlna, z prawej budka poboru „CUDA TOLL · $0” z podniesionym szlabanem, przy niej Jensen.
Ujęcia: cuda_brak_klienta (Akt III), alex_cuda (Akt IV, noc).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "autostrada"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
HORYZONT = 352  # górna krawędź arkusza drogi (y kadru)
DROGA_H = 408
Y_BRAMKI = 482  # głębokość bramownicy (y kadru na asfalcie)
ZIELEN, BURSZTYN, ASFALT = (34, 120, 70), (250, 180, 60), (64, 64, 72)
X_JEN, X_BUDKA = 1000, 1150
P_DROGA = W.P.droga
P_BRAMKA = W.P.droga + 0.012


def _granica(i, y):
    """x kadru granicy pasa i (0..10) na wysokości y kadru (droga zbiega do horyzontu)."""
    f = (y - HORYZONT) / DROGA_H
    return W.CX + (i - 5) * (22 + 238 * f)


def _x_pasa(i, y):
    return (_granica(i, y) + _granica(i + 1, y)) / 2


@KL.klocek
def droga(noc=False, seed=1601):
    """Asfalt (arkusz 2800 × 408): dziesięć pasów zbiega do horyzontu, białe przerywane linie, żółte krawędzie."""
    w, h = 2800, DROGA_H
    tlo = (38, 40, 50) if noc else ASFALT
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (96, 84, 80) if not noc else (30, 30, 40), dict(kind="gladki")),
                         (KL.P([(1400 - 110, 0), (1400 + 110, 0), (2800, h), (0, h)]), tlo, dict(kind="gladki", contrast=0.5))], seed)

    def rys(d):
        for i in range(11):
            x0, x1 = 1400 + (i - 5) * 22, 1400 + (i - 5) * 260
            if i in (0, 10):
                d.line([(x0, 0), (x1, h)], fill=(236, 196, 70, 255), width=6)
                continue
            for k in range(14):  # przerywana: odcinki gęstnieją ku horyzontowi
                a, b = (k / 14) ** 1.6, ((k + 0.5) / 14) ** 1.6
                d.line([(x0 + (x1 - x0) * a, h * a), (x0 + (x1 - x0) * b, h * b)], fill=(236, 236, 228, 230), width=max(2, int(2 + 6 * a)))
    return KL.warstwa(im, rys)


@KL.klocek
def drogowskaz(seed=1603):
    """Zielony drogowskaz (arkusz 420 × 130): CUDA wielkimi literami, strzałki, biała ramka."""
    w, h = 420, 130
    parts = [(KL.R(0, 0, w, h), ZIELEN, dict(edge=2)), (KL.R(8, 8, w - 8, h - 8), ZIELEN, dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        d.rectangle([8, 8, w - 8, h - 8], outline=(240, 244, 240, 255), width=3)
        KL.napis(d, (w / 2, 54), "CUDA", 62, (246, 248, 244), waga=900)
        KL.napis(d, (w / 2, 106), "10 LANES · ALL OPEN", 18, (226, 236, 226), waga=800)
    return KL.warstwa(im, rys)


@KL.klocek
def slup(h=320, seed=1605):
    return KL.sklej(26, h, [(KL.R(0, 0, 26, h), (150, 154, 162), dict(edge=2, shade=0.2))], seed)


@KL.klocek
def belka(w=1000, seed=1607):
    """Kratownica bramownicy (arkusz w × 44)."""
    parts = [(KL.R(0, 0, w, 8), (150, 154, 162), dict(edge=1)), (KL.R(0, 36, w, 44), (150, 154, 162), dict(edge=1))]
    for x in range(0, w, 40):
        parts.append((KL.L([(x, 8), (x + 20, 36)], 4), (130, 134, 142)))
        parts.append((KL.L([(x + 20, 36), (x + 40, 8)], 4), (130, 134, 142)))
    return KL.sklej(w, 44, parts, seed)


@KL.klocek
def lampka(seed=1609):
    """Lampka pasa (arkusz 34 × 34): czarna obudowa, szkło."""
    return KL.sklej(34, 34, [(KL.R(0, 0, 34, 34), (30, 32, 36), dict(edge=2)), (KL.E(17, 17, 11, 11), (60, 70, 66))], seed)


@KL.klocek
def tablica_led(seed=1611):
    """Tablica świetlna na przyczepce (arkusz 200 × 190): czarny ekran z bursztynowym napisem."""
    w, h = 200, 190
    parts = [(KL.R(0, 0, w, 100), (30, 30, 34), dict(edge=2)), (KL.R(96, 100, 104, 160), (90, 92, 100)),
             (KL.R(30, 150, 170, 170), (220, 120, 40), dict(edge=1)), (KL.E(50, 176, 14, 14), (40, 40, 44)), (KL.E(150, 176, 14, 14), (40, 40, 44))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 34), "CUDA ROUTE", 24, BURSZTYN, waga=900)
        KL.napis(d, (w / 2, 70), "NO WAIT", 24, BURSZTYN, waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def budka(seed=1613):
    """Budka poboru (arkusz 190 × 300): biała kabina z oknem, daszek, tabliczka CUDA TOLL · $0, podniesiony szlaban."""
    w, h = 190, 300
    parts = [(KL.R(40, 20, 76, 30), (200, 40, 40)), (KL.R(26, 60, 34, 290), (200, 40, 40), dict(edge=1))]
    for y in range(60, 290, 40):  # pasy szlabanu
        parts.append((KL.R(26, y, 34, y + 20), (240, 240, 236)))
    parts += [(KL.R(40, 70, 186, 300), (226, 228, 232), dict(edge=2, shade=0.12)), (KL.R(54, 100, 172, 180), (120, 160, 190), dict(edge=2)),
              (KL.R(30, 40, 190, 72), ZIELEN, dict(edge=2)), (KL.R(70, 200, 156, 240), (250, 226, 90), dict(edge=1)),
              (KL.R(18, 280, 42, 300), (90, 92, 100), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (110, 56), "CUDA TOLL", 20, (244, 248, 244), waga=900)
        KL.napis(d, (113, 220), "$0", 26, (196, 30, 30), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def krzak(seed=1615):
    """Suchy krzak (arkusz 100 × 100): splątane brązowe gałązki w kulę."""
    import random
    r = random.Random(seed)
    parts = []
    for _ in range(26):
        a0 = r.uniform(0, 2 * math.pi)
        pts = []
        rr = r.uniform(18, 46)
        for k in range(6):
            a = a0 + k * r.uniform(0.3, 0.6)
            pts.append((50 + rr * math.cos(a), 50 + rr * math.sin(a)))
        parts.append((KL.L(pts, r.choice((2, 3))), r.choice(((150, 110, 66), (120, 86, 52), (176, 136, 86)))))
    return KL.sklej(100, 100, parts, seed)


@KL.klocek
def zegarek_kl(seed=1623):
    return KL.sklej(16, 16, [(KL.E(8, 8, 8, 8), (200, 170, 80), dict(edge=1)), (KL.E(8, 8, 5, 5), (246, 244, 236))], seed)


@KL.klocek
def latarnia(seed=1617):
    """Latarnia drogowa (arkusz 120 × 400): słup i wysięgnik w lewo, oprawa."""
    return KL.sklej(120, 400, [(KL.R(96, 30, 106, 400), (110, 114, 122), dict(edge=1)), (KL.L([(100, 34), (60, 12), (14, 12)], 7), (110, 114, 122)),
                               (KL.P([(0, 6), (40, 6), (34, 20), (6, 20)]), (90, 94, 102), dict(edge=1))], seed)


@KL.klocek
def pas_swiatla(i, seed=1619):
    """Poświata pasa i od bramownicy do dołu kadru (arkusz w ramce pasa): trapez, gęstszy przy dole."""
    y0, y1 = Y_BRAMKI, 740
    xl0, xr0, xl1, xr1 = _granica(i, y0), _granica(i + 1, y0), _granica(i, y1), _granica(i + 1, y1)
    bx0, bx1 = min(xl0, xl1), max(xr0, xr1)
    w, h = int(bx1 - bx0) + 4, int(y1 - y0)
    pts = [(xl0 - bx0 + 4, 0), (xr0 - bx0 - 4, 0), (xr1 - bx0 - 10, h), (xl1 - bx0 + 10, h)]
    return KL.sklej(w, h, [(KL.P(pts), (120, 255, 150), dict(kind="gladki", edge=0, cien=0))], seed)


def _pas_geo(i):
    y0, y1 = Y_BRAMKI, 740
    bx0 = min(_granica(i, y0), _granica(i, y1))
    return bx0, y0


def scena(st, w, t, noc=False, pasy=None):
    """Autostrada: niebo, droga, bramownica z drogowskazem i lampkami, tablica LED, budka, latarnie.
    pasy — lista 0..1 jasności lampek pasów (None: zgaszone)."""
    pora = "noc" if noc else "zmierzch"
    st.put(KL.spr(f"niebo autostrady {pora}", KL.widok(2800, 520, "pustynia", pora, seed=1621, akcent=(250, 200, 150))), W.CX, -40,
           W.P_WIDOK - 0.1, w=2800, anchor=(0.5, 0.0), shadow=None)
    if not noc:  # różowe słońce nad horyzontem
        st.put(W.J.glow(), 900, HORYZONT - 30, W.P.slonce + 0.01, w=700, anchor=(0.5, 0.5), mode="add", alpha=0.35, shadow=None,
               tint=(1.0, 0.55, 0.6))
    st.put(KL.spr(f"droga {noc}", droga(noc)), W.CX, HORYZONT, P_DROGA, w=2800, anchor=(0.5, 0.0), shadow=None)
    # latarnie wzdłuż poboczy (mniejsze w głębi)
    for y, h in ((420, 120), (482, 220), (600, 400)):
        for strona in (-1, 1):
            x = _granica(0 if strona < 0 else 10, y) + strona * (10 + h * 0.08)
            st.put(KL.spr("latarnia", latarnia()), x, y, P_DROGA + 0.004, h=h, anchor=(0.88 if strona < 0 else 0.12, 1.0), sx=-strona,
                   shadow=None)
            if noc:
                st.put(W.J.glow(), x - strona * h * 0.25, y - h * 0.96, P_DROGA + 0.005, w=h * 0.9, anchor=(0.5, 0.5), mode="add", alpha=0.35,
                       shadow=None, tint=(1.0, 0.85, 0.5))
    # bramownica
    xl, xr = _granica(0, Y_BRAMKI) - 20, _granica(10, Y_BRAMKI) + 20
    for x in (xl, xr):
        st.put(KL.spr("słup bramownicy", slup()), x, Y_BRAMKI, P_BRAMKA, h=320, anchor=(0.5, 1.0), shadow=(2, 4, 4, 0.3))
    st.put(KL.spr("belka bramownicy", belka()), W.CX, 162, P_BRAMKA + 0.001, w=xr - xl + 26, anchor=(0.5, 0.0), shadow=(2, 4, 4, 0.3))
    st.put(KL.spr("drogowskaz CUDA", drogowskaz()), W.CX, 120, P_BRAMKA + 0.002, w=360, anchor=(0.5, 0.0), shadow=(3, 5, 5, 0.4))
    for i in range(10):
        x = _x_pasa(i, Y_BRAMKI)
        st.put(KL.spr("lampka pasa", lampka()), x, 240, P_BRAMKA + 0.002, h=26, anchor=(0.5, 0.0), shadow=None)
        jas = 0.0 if pasy is None else pasy[i]
        if jas > 0:
            st.put(W.J.glow(), x, 253, P_BRAMKA + 0.003, w=70, anchor=(0.5, 0.5), mode="add", alpha=0.9 * jas, shadow=None, tint=(0.4, 1.0, 0.5))
            bx, by = _pas_geo(i)
            st.put(KL.spr(f"poświata pasa {i}", pas_swiatla(i)), bx - 2, by, P_DROGA + 0.002, w=pas_swiatla(i).width, anchor=(0.0, 0.0),
                   mode="add", alpha=0.1 * jas, shadow=None)
            # światła w osi pasa zapalają się od bramownicy ku widzowi
            for j, y in enumerate((492, 528, 572, 626, 690)):
                kj = A.gladko(A.okno(jas, j * 0.15, j * 0.15 + 0.3))
                if kj > 0:
                    f = (y - HORYZONT) / DROGA_H
                    st.put(W.J.glow(), _x_pasa(i, y), y, P_DROGA + 0.003, w=24 + 70 * f, anchor=(0.5, 0.5), mode="add", alpha=0.85 * kj,
                           shadow=None, tint=(0.45, 1.0, 0.55))
    # tablica świetlna na lewym poboczu i budka poboru z prawej
    st.put(KL.spr("tablica LED", tablica_led()), 150, W.STOPY - 40, W.P.drzewa, h=190, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.4))
    st.put(W.J.glow(), 150, W.STOPY - 40 - 150, W.P.drzewa + 0.002, w=240, anchor=(0.5, 0.5), mode="add", alpha=0.22 + 0.04 * math.sin(t * 5),
           shadow=None, tint=(1.0, 0.7, 0.3))
    st.put(KL.spr("budka poboru", budka()), X_BUDKA, W.STOPY - 4, W.P_LALKI - 0.012, h=300, anchor=(0.5, 1.0), shadow=(3, 6, 7, 0.42))
    W.rampa(st)


def s_cuda_brak_klienta(st, w, t, T):
    """PO panorama od bramownicy do budki (kamera wchodzi w ruchu, zjeżdża z bramownicy): pusta autostrada o zmierzchu; na „ten lane” lampki i poświaty pasów
    zapalają się od lewej; na „zero traffic” przez wszystkie pasy przetacza się suchy krzak, Jensen zerka na zegarek."""
    t_ten, t_zero, t_tr = sl("cuda_brak_klienta", "ten"), sl("cuda_brak_klienta", "zero"), sl("cuda_brak_klienta", "traffic")
    A.kadr(st, t, T, "PO", na=(590, 380), do=(700, 392), ruch_="panorama", seed=104, wejscie=(-110, -50, 1.1))
    pasy = [A.okno(t, t_ten + 0.11 * i, t_ten + 0.11 * i + 0.6) for i in range(10)]
    scena(st, w, t, noc=False, pasy=pasy)
    # krzak: toczy się z lewej w prawo przez wszystkie pasy, podskakuje
    t_k0, t_k1 = t_zero - 0.1, t_zero + 1.4
    if t_k0 <= t <= t_k1:
        q = (t - t_k0) / (t_k1 - t_k0)
        x = -120 + 1560 * q
        y = 650 - 26 * abs(math.sin(q * math.pi * 5))
        st.put(KL.spr("suchy krzak", krzak()), x, y, W.P.drzewa + 0.004, h=80, anchor=(0.5, 0.5), rot=-q * 720, shadow=(2, 8, 5, 0.35))
    # Jensen przy budce: dumny, gdy pasy się zapalają; na „traffic” podnosi nadgarstek i patrzy na zegarek
    zegarek = lambda s: (s["bark_przod"][0] + 36 * s["flip"], s["bark_przod"][1] + 52)  # noqa: E731
    if t < t_tr - 0.3:
        pj = 8
    else:
        pj = A.siega(zegarek, t, t_tr - 0.3, t_tr, kat0=8, luk=0)
    jen = K.lalka(st, t, "jensen", "jensen", X_JEN, flip=-1, przod=pj, tyl=8,
                  mina=[(0.0, "neutral"), (t_ten + 0.3, "radosc"), (t_zero + 0.2, "neutral")],
                  kiwa=10 * A.gladko(A.okno(t, t_tr, t_tr + 0.25)))
    if jen is not None:  # zegarek na nadgarstku
        hx, hy = jen["przod"]["dlon"]
        st.put(KL.spr("zegarek", zegarek_kl()), hx + 6, hy - 6, jen["p"] + 0.003, h=14, anchor=(0.5, 0.5), shadow=None)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.06, 0.94, 0.98))


@KL.klocek
def auto_swiatlo(seed=1625):
    """Świetlne auto od frontu (arkusz 120 × 84): ciemna karoseria, szyba, reflektory, na dachu limonkowy kogut ALEXNET."""
    w, h = 120, 84
    parts = [(KL.R(30, 0, 90, 18), (150, 208, 58), dict(edge=1)), (KL.R(24, 18, 96, 44), (40, 44, 56), dict(edge=2)),
             (KL.R(32, 22, 88, 40), (90, 130, 170), dict(edge=1)), (KL.R(6, 40, 114, 74), (36, 40, 52), dict(edge=2, shade=0.2)),
             (KL.E(24, 56, 11, 9), (250, 246, 210), dict(edge=1)), (KL.E(96, 56, 11, 9), (250, 246, 210), dict(edge=1)),
             (KL.R(12, 74, 30, 84), (20, 20, 24)), (KL.R(90, 74, 108, 84), (20, 20, 24))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (60, 9), "ALEXNET", 11, (24, 40, 20), waga=900))


def _auta(t, t0_ruch):
    """Rozkład aut: (chwila wjazdu, pas) — najpierw pojedyncze, od „CUDA” gęsty ruch."""
    out = [(t0_ruch + 0.2 * k, pas) for k, pas in enumerate((6, 5, 7, 6))]
    out += [(t0_ruch + 0.75 + 0.05 * k, (5, 7, 2, 6, 9, 4, 8, 1, 5, 3, 7, 0, 6)[k % 13]) for k in range(66)]
    return out


def auto_na_pasie(st, t, t_wj, pas, dl=0.85):
    """Auto jedzie od horyzontu ku widzowi pasem `pas` (przyspiesza), za nim smuga światła."""
    q = (t - t_wj) / dl
    if not 0.0 <= q <= 1.0:
        return
    y = HORYZONT + 40 + 400 * q ** 1.7
    f = (y - HORYZONT) / DROGA_H
    x, sz = _x_pasa(pas, y), 10 + 200 * f
    yt = HORYZONT + 40 + 400 * max(0.0, q - 0.18) ** 1.7
    st.line([(_x_pasa(pas, yt), yt), (x, y)], P_DROGA + 0.003, width=2 + 10 * f, color=(150, 255, 120), alpha=0.35)
    st.put(KL.spr("auto ALEXNET", auto_swiatlo()), x, y, P_DROGA + 0.004 + 0.001 * f, w=sz, anchor=(0.5, 1.0), shadow=None)
    for dx in (-0.3, 0.3):
        st.put(W.J.glow(), x + dx * sz, y - sz * 0.33, P_DROGA + 0.005, w=sz * 0.9, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None,
               tint=(1.0, 0.98, 0.8))


def s_alex_cuda(st, w, t, T):
    """D nocą przy budce: na „engine” od horyzontu nadjeżdżają pierwsze świetlne auta ALEXNET, na „CUDA” ruch gęstnieje,
    napis CUDA TOLL rozbłyska; na „analysts hated” podmuch aut porywa wbitą w ziemię tabliczkę KILL CUDA! z kadru."""
    t_en, t_cu, t_ha = sl("alex_cuda", "engine"), sl("alex_cuda", "CUDA"), sl("alex_cuda", "analysts")
    A.kadr(st, t, T, "D", na=(950, 560), ruch_="dojazd", seed=111, wstrzas=[(t_ha + 0.1, 5)])
    scena(st, w, t, noc=True, pasy=[A.gladko(A.okno(t, 0.04 * i, 0.04 * i + 0.12)) for i in range(10)])  # fala lampek od 1. klatki
    for t_wj, pas in [(-0.35, 4), (0.05, 6)] + _auta(t, t_en):
        auto_na_pasie(st, t, t_wj, pas)
    jar = A.gladko(A.okno(t, t_cu, t_cu + 0.3))
    if jar > 0:
        st.put(W.J.glow(), X_BUDKA + 15, W.STOPY - 4 - 300 + 56, W.P_LALKI - 0.011, w=260, anchor=(0.5, 0.5), mode="add",
               alpha=0.75 * jar * (0.85 + 0.15 * math.sin(t * 9)), shadow=None, tint=(0.8, 1.0, 0.7))
    # tabliczka KILL CUDA! wbita przy budce (porzucona przez analityków): drży w podmuchach, na „hated” odlatuje
    zw = sys_zarzad().tabliczka_kill()
    x0, y0 = 1000, W.STOPY - 2
    if t < t_ha:
        drz = A.okno(t, t_cu, t_cu + 0.4)
        st.put(KL.spr("tabliczka KILL CUDA! przy budce", zw), x0, y0, W.P_LALKI - 0.01, h=128, anchor=(0.5, 1.0),
               rot=-8 + 5 * drz * math.sin(t * 23), shadow=(3, 5, 5, 0.4))
    else:
        # koziołkuje w podmuchu; kiedy napis szedłby do góry nogami, widać tył planszy (bez napisu) — przegląd 18.12.2026:
        # w 2,0 s „¡ADUC LLIK” odwrócone (Wytyczne 1.34: napis w locie nigdy nie stoi na głowie)
        q = A.okno(t, t_ha, t_ha + 0.9)
        rot = -8 + 600 * q
        tyl = 90 < rot % 360 < 270
        zw_l = sys_zarzad().tabliczka_kill(tyl=True) if tyl else zw
        st.put(KL.spr("tabliczka KILL CUDA! przy budce" + (" (tył)" if tyl else ""), zw_l), x0 + 520 * q,
               y0 - 60 - 380 * q + 120 * q * q, W.P_LALKI - 0.01, h=128, anchor=(0.5, 0.5), rot=rot, shadow=(3, 8, 6, 0.3))
    W.swiatlo(st, w, t, dim=0.92, extra=(0.92, 1.0, 1.06))


def sys_zarzad():
    """Klocki sali zarządu 2008 (tabliczka KILL CUDA! z wallstreet_bunt)."""
    import importlib
    return importlib.import_module("zarzad08")
