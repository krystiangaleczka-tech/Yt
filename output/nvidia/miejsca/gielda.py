"""Miejsce: sala maklerów — 22 stycznia 1999 (ipo_dzwon) (PLAN_MIEJSC: gielda).

Paleta: zieleń banknotów, mosiądz, czerń tablic i ekranów. Na ścianie wielka tablica notowań z bursztynowymi
cyframi i pasek z biegnącymi kursami, nad nią zegary świata (NEW YORK, LONDON, TOKYO); z prawej mosiężny dzwon
otwarcia sesji na wsporniku; na przodzie biurka maklerów z monitorami CRT. Makler w żółtej marynarce bije w dzwon.
Ujęcia: ipo_dzwon (Akt II).
"""
import math

import wspolne as W
from wspolne import A, K, KL, SW, sl

MIEJSCE = "gielda"
ZIELEN, MOSIADZ, BURSZTYN = (30, 70, 50), (200, 164, 84), (250, 190, 64)
TABLICA = (360, 150, 920, 380)
WIERSZE = (("INTC", "61.50", 1), ("MSFT", "87.25", 1), ("CSCO", "58.12", -1), ("DELL", "39.75", 1))
Y_WIERSZA0, DY_WIERSZA = 206, 34  # wiersze tablicy (kadr); NVDA zapala się w piątym
ZEGARY = ((470, "NEW YORK", 9.5), (640, "LONDON", 14.5), (810, "TOKYO", 23.5))
DZWON = (1080, 452)  # środek czaszy dzwonu (uderzenie na wysokości piersi maklera)
BIURKA = (300, 1010)
X_JEN, X_MAK = 640, 960


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, ZIELEN, wzor="panele", wzor_kolor=KL.sh(ZIELEN, 0.88), gzyms=(-6, MOSIADZ),
                     boazeria=(470, (88, 54, 36), "plyciny"), cokol=(566, (50, 32, 24)), x0=W.SC_X0, y0=W.SC_Y0, seed=199)


@KL.klocek
def tablica_notowan(seed=961):
    """Tablica notowań (arkusz 560 × 230): czarne pole, mosiężna rama, cztery wiersze kursów i pusty piąty."""
    x0, y0, x1, y1 = TABLICA
    w, h = x1 - x0, y1 - y0
    parts = [(KL.R(0, 0, w, h), MOSIADZ, dict(edge=2)), (KL.R(10, 10, w - 10, h - 10), (18, 20, 18), dict(kind="gladki", contrast=0.3)),
             (KL.R(10, 10, w - 10, 40), (40, 36, 30), dict(kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i, (tik, kurs, kier) in enumerate(WIERSZE):
            y = Y_WIERSZA0 - y0 + i * DY_WIERSZA
            KL.napis(d, (40, y), tik, 22, BURSZTYN, anchor="lm", waga=800)
            KL.napis(d, (w - 120, y), kurs, 22, BURSZTYN, anchor="rm", waga=800)
            c = (90, 210, 110) if kier > 0 else (220, 70, 60)
            tri = [(w - 80, y + 6), (w - 60, y + 6), (w - 70, y - 8)] if kier > 0 else [(w - 80, y - 6), (w - 60, y - 6), (w - 70, y + 8)]
            d.polygon(tri, fill=c + (255,))
        y = Y_WIERSZA0 - y0 + 4 * DY_WIERSZA
        d.line([(40, y), (w - 40, y)], fill=(60, 54, 40, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def wiersz_nvda(seed=963):
    """Zapalony wiersz NVDA · $12 (arkusz 520 × 34)."""
    w, h = 520, 34
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (28, 60, 30), dict(kind="gladki", contrast=0.2))], seed)

    def rys(d):
        KL.napis(d, (30, h / 2), "NVDA", 24, (150, 255, 150), anchor="lm", waga=900)
        KL.napis(d, (w / 2 + 40, h / 2), "IPO", 18, (150, 255, 150), waga=800)
        KL.napis(d, (w - 30, h / 2), "$12", 26, (190, 255, 170), anchor="rm", waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def pasek_kursow(off, seed=965):
    """Pasek z biegnącymi kursami (arkusz 540 × 26) przesunięty o off px (scena podaje off co 4 px)."""
    w, h = 540, 26
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (12, 12, 12), dict(kind="gladki"))], seed)
    tekst = "INTC +0.75   MSFT +1.12   CSCO -0.40   IBM +2.05   NVDA IPO TODAY $12   DELL +0.62   "

    def rys(d):
        KL.napis(d, (6 - off, h / 2), tekst * 3, 15, BURSZTYN, anchor="lm", waga=700)
    return KL.warstwa(im, rys)


@KL.klocek
def dzwon(seed=967):
    """Mosiężny dzwon otwarcia (arkusz 110 × 120): czasza i serce."""
    w, h = 110, 120
    parts = [(KL.R(w / 2 - 6, 0, w / 2 + 6, 16), (70, 60, 50), dict(edge=1)),
             (KL.P([(w / 2 - 24, 14), (w / 2 + 24, 14), (w / 2 + 40, 90), (w - 2, 104), (2, 104), (w / 2 - 40, 90)]), MOSIADZ, dict(edge=2, shade=0.25)),
             (KL.E(w / 2, 110, 10, 10), (150, 120, 60), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def wspornik(seed=969):
    return KL.sklej(170, 30, [(KL.R(0, 8, 170, 22), (80, 62, 40), dict(edge=2)), (KL.R(0, 0, 16, 30), MOSIADZ, dict(edge=1))], seed)


@KL.klocek
def mlotek(seed=971):
    """Drewniany młotek do dzwonu (arkusz 70 × 26): trzonek poziomo, obuch z prawej."""
    return KL.sklej(70, 26, [(KL.R(0, 10, 52, 16), (150, 106, 60), dict(edge=1)), (KL.R(48, 0, 70, 26), (110, 70, 40), dict(edge=2))], seed)


@KL.klocek
def akcja(seed=973):
    """Papierowa akcja NVDA (arkusz 60 × 40)."""
    w, h = 60, 40
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (236, 232, 206), dict(kind="gladki", edge=1)), (KL.R(4, 4, w - 4, h - 4), (216, 230, 200), dict(kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2), "NVDA", 13, (40, 110, 60), waga=900))


def zegary(st, t):
    for x, napis, godz in ZEGARY:
        d = 64
        W.deko(st, f"zegar {napis}", KL.zegar_tarcza(d, obudowa=MOSIADZ, seed=975), x, 40, h=d)
        cx, cy = x, 40 + d / 2
        g = godz + t / 3600
        for kat, dl, gr in ((g * 30, 15, 4), ((g % 1) * 360, 23, 2.5)):
            r = math.radians(kat)
            st.line([(cx, cy), (cx + dl * math.sin(r), cy - dl * math.cos(r))], W.P_DEKO + 0.003, width=gr, color=(30, 26, 22))
        st.put(KL.spr(f"podpis {napis}", _podpis_zegara(napis)), x, 40 + d + 4, W.P_DEKO + 0.002, h=16, anchor=(0.5, 0.0), shadow=None)


@KL.klocek
def _podpis_zegara(napis, seed=977):
    w = 14 + 9 * len(napis)
    im = KL.sklej(w, 18, [(KL.R(0, 0, w, 18), (40, 30, 20), dict(kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 9), napis, 12, MOSIADZ, waga=800))


def scena(st, w, t, nvda=0.0):
    """Sala: zegary świata, tablica notowań (nvda 0..1 zapala wiersz NVDA), pasek kursów, dzwon, biurka z CRT."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (120, 82, 52), seed=979))
    zegary(st, t)
    x0, y0, x1, y1 = TABLICA
    W.deko(st, "tablica notowań", tablica_notowan(), (x0 + x1) / 2, y0, w=x1 - x0)
    if nvda > 0:
        y = Y_WIERSZA0 + 4 * DY_WIERSZA
        st.put(KL.spr("wiersz NVDA", wiersz_nvda()), (x0 + x1) / 2, y, W.P_DEKO + 0.003, w=520, anchor=(0.5, 0.5), shadow=None, alpha=nvda)
        st.put(W.J.glow(), (x0 + x1) / 2, y, W.P_DEKO + 0.004, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.35 * nvda, shadow=None,
               tint=(0.5, 1.0, 0.55))
    # pasek kursów pod tablicą przewija się w lewo
    off = int(t * 60 / 4) * 4 % 480
    st.put(KL.spr(f"pasek kursów {off}", pasek_kursow(off)), (x0 + x1) / 2, y1 + 6, W.P_DEKO + 0.002, w=540, anchor=(0.5, 0), shadow=None)
    W.deko(st, "wspornik dzwonu", wspornik(), DZWON[0] + 40, DZWON[1] - 76, w=170)
    for i, x in enumerate(BIURKA):
        W.mebel(st, t, f"biurko {i}", f"gl_biurko{i}", KL.biurko(440, 230, (96, 60, 40), styl="szuflady", uchwyt=MOSIADZ, seed=981 + i), x, 160, rzad="przod")
        if i == 0:  # na biurku maklera tylko papiery: monitor zasłaniałby mu twarz
            W.na_meblu(st, t, "monitor 0", KL.monitor(200, 180, seed=983), "biurko 0", 0.3, 80)
        else:
            W.na_meblu(st, t, "papiery", KL.papiery(160, 60, seed=987), "biurko 1", 0.82, 24)
    W.rampa(st)


def s_ipo_dzwon(st, w, t, T):
    """PO: JANUARY 22, 1999; makler bije w dzwon otwarcia, Jensen przy tablicy notowań; na „public” zapala się
    NVDA · $12; na „twelve” makler podrzuca plik akcji, Jensen klaszcze."""
    t_pub, t_12 = sl("ipo_dzwon", "public"), sl("ipo_dzwon", "twelve")
    A.kadr(st, t, T, "PO", na=(660, 400), ruch_="dojazd", seed=91)
    nvda = A.gladko(A.okno(t, t_pub, t_pub + 0.25))
    scena(st, w, t, nvda=nvda)
    if t >= t_pub:  # błysk przy zapaleniu
        st.put(W.J.glow(), 640, Y_WIERSZA0 + 4 * DY_WIERSZA, W.P_DEKO + 0.005, w=900, anchor=(0.5, 0.5), mode="add",
               alpha=0.4 * A.puls(t, t_pub, 0.05, 0.05, 0.4), shadow=None, tint=(0.7, 1.0, 0.7))
    # dzwon: trzy uderzenia na początku, czasza drga
    uderzenia = (0.25, 0.7, 1.15)
    drg = sum(A.puls(t, u, 0.02, 0.02, 0.5) for u in uderzenia)
    st.put(KL.spr("dzwon", dzwon()), DZWON[0], DZWON[1] - 62, W.P_DEKO + 0.004, h=120, anchor=(0.5, 0.0),
           rot=7 * drg * math.sin(t * 40), shadow=(2, 4, 5, 0.4))
    for u in uderzenia:
        if u <= t < u + 0.35:
            k = A.okno(t, u, u + 0.35)
            for s_ in (-1, 1):
                for j in range(2):
                    r0 = 64 + 20 * j + 26 * k
                    a = math.radians(s_ * (60 + 15 * j))
                    st.line([(DZWON[0] + r0 * math.sin(a), DZWON[1] - r0 * math.cos(a) * 0.5),
                             (DZWON[0] + (r0 + 14) * math.sin(a), DZWON[1] - (r0 + 14) * math.cos(a) * 0.5)],
                            W.P_DEKO + 0.006, width=3, color=(250, 230, 150), alpha=1 - k)
    # makler: młotek w przedniej ręce, uderza w dzwon; na „twelve” podrzuca akcje
    cel_dz = (DZWON[0] - 56, DZWON[1] + 10)
    przod_m = A.siega(lambda szk: (cel_dz[0] - 18 * (1 - drg), cel_dz[1]), t, 0.0, 0.15, 1.3, 1.7, kat0=20)
    t_rzut = t_12 + 0.05
    tyl_m = 10 + 100 * A.ruch(A.okno(t, t_rzut - 0.3, t_rzut + 0.1), 0.2, 0.05) * (1 - A.gladko(A.okno(t, t_rzut + 0.6, t_rzut + 1.0)))
    mak = K.lalka(st, t, "makler", "makler", X_MAK, flip=1, przod=przod_m, tyl=tyl_m, kiwa=4,
                  mina=[(0.0, "radosc")], mowi=None)
    if mak is not None:
        W.w_dloni(st, t, "młotek", mlotek(), mak, (0.15, 0.5), 22, napis=False)
        if t < t_rzut:
            W.w_dloni(st, t, "plik akcji", akcja(), mak, (0.5, 0.6), 30, reka="tyl")
    if t >= t_rzut:  # akcje lecą w górę i opadają wahadłowo
        x_r, y_r = X_MAK - 70, 470
        for i in range(9):  # za lalkami (nie zasłaniają twarzy), lądują na podłodze między biurkami
            k_up = A.gladko(A.okno(t, t_rzut, t_rzut + 0.55))  # wylatują w górę i w lewo
            k_dn = A.okno(t, t_rzut + 0.55, t_rzut + 2.4 + 0.25 * (i % 3))  # opadają wahadłowo na podłogę
            x_end = 560 + 26 * i
            x = x_r + (x_end - x_r) * k_up + 26 * math.sin(k_dn * 8 + i) * (1 - k_dn)
            y_top = 130 + 40 * (i % 3)
            y = y_r + (y_top - y_r) * k_up + (652 + 6 * (i % 4) - y_top) * k_dn
            rot = 40 * math.sin(k_dn * 7 + i * 1.3) * (1 - k_dn) + (i * 17 % 30 - 15) * k_dn
            W.rzecz(st, t, f"akcja {i}", akcja(seed=973 + i), x, y, 30, W.P_LALKI - 0.004, anchor=(0.5, 0.5), rot=rot)
    # Jensen: stoi przy tablicy, patrzy w górę; na „public” radość, na „twelve” klaszcze
    klask = A.okno(t, t_12, t_12 + 1.6) > 0
    if klask and t < t_12 + 1.6:
        g = 10 * abs(math.sin((t - t_12) * 11))
        przod_j = lambda szk, g=g: (szk["bark_przod"][0] + 34 + g, szk["bark_przod"][1] + 52)  # noqa: E731
        tyl_j = lambda szk, g=g: (szk["bark_przod"][0] + 26 - g, szk["bark_przod"][1] + 52)  # noqa: E731
    else:
        przod_j, tyl_j = 8, 8
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", X_JEN, flip=1, przod=przod_j, tyl=tyl_j,
            kiwa=-6 * A.gladko(A.okno(t, t_pub - 0.3, t_pub + 0.2)), mina=[(0.0, "neutral"), (t_pub + 0.1, "radosc")])
    W.zawieszka_czas(st, t, "JANUARY 22, 1999", t0=0.2, trwanie=2.6, x=210, y=110)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 0.98, 0.92))
