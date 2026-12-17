"""Miejsce: sala warsztatu ECCV we Florencji, październik 2012 (PLAN_MIEJSC: florencja12).

Paleta: ochra i terakota kamiennych ścian, jasny kamień posadzki, zieleń zwycięskiego słupka. Łukowe okno na dachy
miasta, pilastry, sztaluga z tablicą wyników ImageNet 2012 (top-5 błąd: AlexNet 15,3 %, ISI 26,2 %, Oxford 27,0 %,
XRCE 29,6 %). Ujęcia: hak_wykres (prolog) i alex_wygrana (Akt IV), oba detale tablicy.
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "florencja12"
OKNO = (860, 60, 1080, 400)
OCHRA = (200, 166, 118)
WYNIKI = (("ALEXNET", 15.3), ("ISI", 26.2), ("OXFORD", 27.0), ("XRCE", 29.6))
TW, TH, BAZA, MAKS = 420, 300, 262, 200  # tablica: arkusz, linia bazowa słupków, wysokość słupka 32 %
SX = (78, 168, 258, 348)  # środki słupków na arkuszu tablicy
X_SZT, H_SZT = 560, 520


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, OCHRA, wzor="kamien", wzor_kolor=(214, 182, 136), gzyms=(-6, (226, 206, 170)),
                     cokol=(566, (150, 112, 80)), otwory=[("luk", OKNO)], opaska=(226, 204, 166), x0=W.SC_X0, y0=W.SC_Y0, seed=16)


@KL.klocek
def tablica(seed=381):
    im = KL.sklej(TW, TH, [(KL.R(0, 0, TW, TH), (120, 86, 56), dict(edge=2)), (KL.R(10, 10, TW - 10, TH - 10), (242, 238, 226), dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (TW / 2, 30), "IMAGENET 2012", 24, (40, 40, 46), waga=900)
        KL.napis(d, (TW / 2, 56), "TOP-5 ERROR · LOWER WINS", 13, (110, 110, 116), waga=700)
        d.line([(30, BAZA), (TW - 30, BAZA)], fill=(40, 40, 46), width=3)
        for (nm, v), cx in zip(WYNIKI[1:], SX[1:]):
            KL.napis(d, (cx, BAZA - MAKS * v / 32 - 12), nm, 12, (90, 90, 96), waga=700)
    return KL.warstwa(im, rys)


@KL.klocek
def pilaster(seed):
    return KL.sklej(70, 700, [(KL.R(0, 0, 70, 700), (222, 196, 152), dict(kind="lisc", edge=2, shade=0.15)),
                              (KL.R(0, 0, 70, 40), (232, 210, 170), dict(edge=2))], seed=seed)


@KL.klocek
def slupek(w, h, kolor, seed=383):
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), kolor, dict(kind="gladki", edge=1, contrast=0.5))], seed)


@KL.klocek
def etykieta(txt, kolor=(250, 246, 232), tlo=(40, 110, 60), w=None, h=34, seed=389):
    w = w or int(h * 0.62 * len(txt) + 24)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), tlo, dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2 + 1), txt, h * 0.56, kolor, waga=900))


def scena(st, w, t):
    W.okno(st, OKNO, KL.okno(220, 340, (120, 86, 56), szpr=(2, 3), luk=True), KL.widok(360, 500, "dachy", "dzien", seed=12))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "kamien", (214, 200, 176), (196, 180, 156), seed=13))
    for x in (380, 760, 1200):
        W.deko(st, f"pilaster {x}", pilaster(x), x, -40, h=640, rim=2)
    W.mebel(st, t, "sztaluga", "flo_sztaluga", (KL.sztaluga(300, 560), {"polka": (30, 270, 560 * 0.62 + 32)}), X_SZT, H_SZT,
            rzad="lalki", glebia=-3.0)  # tablica i słupki (do +0.006) zostają za lalką
    for i, x in enumerate((100, 900, 1050, 1200)):
        W.mebel(st, t, f"krzesło {i}", f"flo_krzeslo_{i}", (KL.krzeslo(300, (150, 70, 52), styl="drewno", seed=53 + i), {}), x, 210,
                rzad="przod")
    W.rampa(st)
    u = K.uk(st, t)
    px, py = u.powierzchnia("sztaluga", "polka", 0.5)
    hk = 280
    p = u.obiekty["sztaluga"]["p"] + 0.002
    W.rzecz(st, t, "tablica wyników", tablica(), px, py + 4, hk, p, anchor=(0.5, 1.0))
    geo = W.U.Geo(px, py + 4, hk / TH, (TW / 2, TH), 0.0, 1.0, p)
    return geo


def _slupki(st, t, geo, opad=1.0, chwiej=0.0, rosna=None):
    """Słupki wyników; zielony (AlexNet) opada z góry (opad 0..1), rywale chwieją się po uderzeniu; rosna — chwila, od
    której słupki rywali wyrastają z podstawy jeden po drugim (tablica rysuje się na oczach widza)."""
    for i, ((nm, v), cx) in enumerate(zip(WYNIKI, SX)):
        hh = MAKS * v / 32
        if rosna is not None and i > 0:
            hh *= max(0.02, A.ruch(A.okno(t, rosna + 0.14 * (i - 1), rosna + 0.14 * (i - 1) + 0.5), 0.0, 0.1))
        kol = (64, 168, 84) if i == 0 else (150, 156, 170)
        x, y = geo(cx, BAZA)
        if i == 0:
            if opad <= 0:
                continue
            y -= (1 - A.ruch(opad, 0.0, 0.12)) * 260
        rot = 0 if i == 0 else chwiej * 3 * math.sin(t * 22 + i)
        st.put(KL.spr(f"słupek {nm}", slupek(54, int(hh), kol)), x, y, geo.p + 0.001 + 0.0005 * i, h=hh * geo.k, anchor=(0.5, 1.0),
               rot=rot, shadow=(2, 3, 3, 0.35))
        if i == 0 and opad > 0:
            kx, ky = x, y - hh * geo.k
            st.put(KL.spr("karta na słupku", W.karta_gpu(napis="GTX 580")), kx, ky + 2, geo.p + 0.003, h=20, anchor=(0.5, 1.0),
                   shadow=(2, 3, 3, 0.35))


def _etykieta(st, t, t0, txt, xy, p, h=30, tlo=(40, 110, 60), wyskok=True):
    """Etykieta na tablicy; wyskok — pojawia się z przestrzałem; bez wyskoku — przypięta z dłoni (tylko lekki docisk)."""
    k = A.ruch(A.okno(t, t0, t0 + 0.3), 0.0, 0.15) if wyskok else (1.0 + 0.05 * A.puls(t, t0, 0.05, 0.05, 0.2) if t >= t0 else 0.0)
    if k <= 0:
        return
    u = K.uk(st, t)
    u.put(f"etykieta {txt}", KL.spr(f"etykieta {txt}", etykieta(txt, tlo=tlo)), xy[0], xy[1], p, "rzecz", h=h * max(0.05, k),
          anchor=(0.5, 0.5), shadow=(3, 4, 4, 0.4))
    if k > 0.98:
        u.tekst(f"etykieta {txt}", p)


def s_hak_wykres(st, w, t, T):
    """D: słupki rywali wyrastają od pierwszej klatki; na „crushed” z góry spada zielony słupek z kartą GTX, o połowę niższy; rywale chwieją się."""
    t_cr = sl("hak_wykres", "crushed")
    A.kadr(st, t, T, "PB", na=(560, 400), do=(470, 430), typ_do="D", ruch_="przejazd", od=t_cr + 0.6, przez=T - t_cr - 0.6,
           pf=0.80, seed=15, wejscie=(0, 50, 0.8))
    geo = scena(st, w, t)
    opad = A.okno(t, t_cr - 0.2, t_cr + 0.35)
    _slupki(st, t, geo, opad=opad, chwiej=A.puls(t, t_cr + 0.3, 0.05, 0.2, 0.6), rosna=-0.05)
    W.swiatlo(st, w, t, extra=(1.04, 1.0, 0.94))


def s_alex_wygrana(st, w, t, T):
    """D: Alex przypina kartę ALEXNET nad zielonym słupkiem na „won”, zielony słupek błyska, rywale chwieją się, Alex
    podskakuje z radości z rękami w górze; na „fifteen” szybki najazd na 15%, na „twenty-six” kamera przeskakuje do 26%
    (ocena 16.12.2026: „wykres ImageNet wypada sucho” — wcześniej tylko przypięcie i panorama)."""
    t_won, t_15, t_26 = sl("alex_wygrana", "won"), sl("alex_wygrana", "fifteen"), sl("alex_wygrana", "twenty")
    A.kadr(st, t, T, "D", na=(450, 420), do=(560, 410), ruch_="panorama", od=t_26 - 1.0, przez=1.2, pf=0.80, seed=16,
           wstrzas=[(t_won + 0.05, 5)])
    geo = scena(st, w, t)
    _slupki(st, t, geo, chwiej=A.puls(t, t_won + 0.05, 0.05, 0.25, 0.7))
    x0, y0 = geo(SX[0], BAZA - MAKS * WYNIKI[0][1] / 64)
    blysk = A.puls(t, t_won, 0.05, 0.2, 0.6)
    if blysk > 0:
        st.put(W.J.glow(), x0, y0, geo.p + 0.004, w=220, anchor=(0.5, 0.5), mode="add", alpha=0.55 * blysk, shadow=None,
               tint=(0.6, 1.0, 0.5))
    top = geo(SX[0], BAZA - MAKS * WYNIKI[0][1] / 32 - 16)  # nad słupkiem, jak nazwy rywali
    reka = A.siega((top[0] - 0.35 * 26 * 171 / 34, top[1]), t, t_won - 0.5, t_won, t_won + 0.5, t_won + 1.0, kat0=8)
    radosc = A.puls(t, t_won + 0.55, 0.12, 0.5, 0.3)
    if t >= t_won + 0.5:  # obie ręce w górę i podskok
        reka = 150 * radosc + 8 * (1 - radosc)
    szk = K.lalka(st, t, "alex", "alex", 365, flip=1, przod=reka, tyl=8 + 140 * radosc, mina=[(0.0, "neutral"), (t_won, "radosc")],
                  lift=26 * A.puls(t, t_won + 0.6, 0.12, 0.1, 0.2) + 18 * A.puls(t, t_won + 1.0, 0.1, 0.08, 0.18))
    if t < t_won and szk is not None:
        W.w_dloni(st, t, "karta ALEXNET", etykieta("ALEXNET", tlo=(30, 30, 36)), szk, (0.15, 0.5), 26)
    elif t >= t_won:
        _etykieta(st, t, t_won, "ALEXNET", top, geo.p + 0.004, h=26, tlo=(30, 30, 36), wyskok=False)
    p15 = geo(SX[0], BAZA - MAKS * 15.3 / 64)
    p26 = geo(SX[1], BAZA - MAKS * 26.2 / 64)
    _etykieta(st, t, t_15, "15%", p15, geo.p + 0.004, h=30)
    _etykieta(st, t, t_26, "26%", p26, geo.p + 0.004, h=30, tlo=(110, 112, 124))
    W.najazd(st, t, t_15 - 0.1, p15, geo.p, m=3.0, dl=0.22, t1=t_26 - 0.25, dl1=0.25)
    W.najazd(st, t, t_26 - 0.25, p26, geo.p, m=3.0, dl=0.25, t1=T - 0.9, dl1=0.6)
    W.swiatlo(st, w, t, extra=(1.04, 1.0, 0.94))
