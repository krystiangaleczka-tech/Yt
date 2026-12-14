"""Miejsce: sala maklerów — 22 stycznia 1999 (ipo_dzwon) i ta sama sala w 2024 (splity_480) (PLAN_MIEJSC: gielda).

Paleta: zieleń banknotów, mosiądz, czerń tablic i ekranów. Na ścianie wielka tablica notowań z bursztynowymi
cyframi i pasek z biegnącymi kursami, nad nią zegary świata (NEW YORK, LONDON, TOKYO); z prawej mosiężny dzwon
otwarcia sesji na wsporniku; na przodzie biurka maklerów z monitorami CRT. Makler w żółtej marynarce bije w dzwon.
W 2024 tablica notowań to płaski ekran LED (NVDA z wykresem, potem MARKET CAP $3 TRILLION), pasek kursów bez liczb,
pośrodku jedno biurko z płaskimi monitorami i oprawionym świadectwem 1 SHARE · $12 z IPO.
Ujęcia: ipo_dzwon (Akt II), splity_480 (Akt IV).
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


def scena(st, w, t, nvda=0.0, rok=1999, cap=0.0):
    """Sala: zegary świata, tablica notowań (nvda 0..1 zapala wiersz NVDA), pasek kursów, dzwon, biurka z CRT.
    rok=2024: ekran LED zamiast tablicy (cap 0..1 — MARKET CAP $3 TRILLION), jedno biurko z płaskimi monitorami."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (120, 82, 52), seed=979))
    zegary(st, t)
    if rok == 2024:
        return _scena_2024(st, t, cap)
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


# ---------- ta sama sala, 2024 (splity_480) ----------
LED_TLO, LED_ZIELEN = (12, 20, 38), (120, 230, 110)
BIURKO24_X, BIURKO24_H = 640, 160
BLAT24_Y = W.STOPY - BIURKO24_H
SWIADECTWO_H = 100
WACHLARZ = (640, BLAT24_Y - 30)  # oś wachlarza akcji za świadectwem
PODZIALY = (("2:1", "2000", 2), ("2:1", "2001", 4), ("2:1", "2006", 8), ("3:2", "2007", 12), ("4:1", "2021", 48), ("10:1", "2024", 480))


@KL.klocek
def ekran_led(seed=991):
    """Ekran LED w miejscu dawnej tablicy (arkusz 560 × 230): czarna ramka, granat, NVDA i stromy zielony wykres."""
    x0, y0, x1, y1 = TABLICA
    w, h = x1 - x0, y1 - y0
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (30, 30, 34), dict(edge=2)), (KL.R(10, 10, w - 10, h - 10), LED_TLO, dict(kind="gladki", contrast=0.2))], seed)

    def rys(d):
        KL.napis(d, (40, 46), "NVDA", 40, LED_ZIELEN, anchor="lm", waga=900)
        for i in range(1, 5):
            d.line([(30, 60 + i * 30), (w - 30, 60 + i * 30)], fill=(30, 44, 70, 255), width=1)
        pts = [(40 + i * (w - 80) / 24, h - 40 - (h - 110) * (i / 24) ** 3.2 - 6 * math.sin(i * 1.7)) for i in range(25)]
        d.line(pts, fill=LED_ZIELEN + (255,), width=4, joint="curve")
        d.polygon([(w - 52, 66), (w - 30, 66), (w - 41, 50)], fill=LED_ZIELEN + (255,))
    return KL.warstwa(im, rys)


@KL.klocek
def napis_cap(seed=993):
    """Plansza MARKET CAP $3 TRILLION na cały ekran LED (arkusz 540 × 210)."""
    w, h = 540, 210
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), LED_TLO, dict(kind="gladki", contrast=0.15))], seed)
    return KL.warstwa(im, lambda d: (KL.napis(d, (w / 2, 62), "MARKET CAP", 34, (230, 236, 246), waga=900),
                                     KL.napis(d, (w / 2, 132), "$3 TRILLION", 64, LED_ZIELEN, waga=900)))


@KL.klocek
def pasek_2024(off, seed=995):
    w, h = 540, 26
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (10, 12, 18), dict(kind="gladki"))], seed)
    tekst = "NVDA ▲   MSFT ▲   AAPL ▼   AMZN ▲   GOOGL ▲   META ▲   TSLA ▼   "

    def rys(d):
        KL.napis(d, (6 - off, h / 2), tekst * 3, 15, LED_ZIELEN, anchor="lm", waga=700)
    return KL.warstwa(im, rys)


@KL.klocek
def swiadectwo(seed=997):
    """Oprawione świadectwo akcji z IPO (arkusz 150 × 112): zielona gilosza, NVIDIA CORPORATION, 1 SHARE, $12 · 1999,
    pieczęć; na podpórce."""
    w, h = 150, 112
    parts = [(KL.R(0, 0, w, h - 8), (120, 84, 50), dict(edge=2)), (KL.R(8, 8, w - 8, h - 16), (238, 234, 212), dict(kind="gladki", edge=1)),
             (KL.R(14, 14, w - 14, h - 22), (226, 236, 214), dict(kind="gladki")), (KL.E(w - 32, h - 40, 12, 12), (200, 60, 50), dict(edge=1)),
             (KL.R(w / 2 - 30, h - 8, w / 2 + 30, h), (90, 62, 38), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(10):
            d.arc([18 + i * 12, 16, 30 + i * 12, 26], 0, 180, fill=(60, 130, 80, 255), width=1)
        KL.napis(d, (w / 2, 34), "NVIDIA CORPORATION", 11, (40, 90, 60), waga=900)
        KL.napis(d, (w / 2, 58), "1 SHARE", 22, (30, 60, 40), waga=900)
        KL.napis(d, (w / 2 - 12, 82), "$12 · 1999", 14, (40, 90, 60), waga=800)
    return KL.warstwa(im, rys)


def _scena_2024(st, t, cap):
    x0, y0, x1, y1 = TABLICA
    W.deko(st, "ekran LED", ekran_led(), (x0 + x1) / 2, y0, w=x1 - x0, oprocz=("plansza MARKET CAP",))  # plansza celowo zastępuje NVDA
    if cap > 0:
        with K.uk(st, t).obiekt("plansza MARKET CAP", "dekoracja", p=W.P_DEKO + 0.003):
            st.put(KL.spr("MARKET CAP", napis_cap()), (x0 + x1) / 2, (y0 + y1) / 2, W.P_DEKO + 0.003, w=540, anchor=(0.5, 0.5), shadow=None,
                   alpha=cap)
        st.put(W.J.glow(), (x0 + x1) / 2, (y0 + y1) / 2, W.P_DEKO + 0.004, w=760, anchor=(0.5, 0.5), mode="add", alpha=0.35 * cap, shadow=None,
               tint=(0.5, 1.0, 0.55))
    off = int(t * 60 / 4) * 4 % 480
    st.put(KL.spr(f"pasek 2024 {off}", pasek_2024(off)), (x0 + x1) / 2, y1 + 6, W.P_DEKO + 0.002, w=540, anchor=(0.5, 0), shadow=None)
    W.deko(st, "wspornik dzwonu", wspornik(), DZWON[0] + 40, DZWON[1] - 76, w=170)
    st.put(KL.spr("dzwon", dzwon()), DZWON[0], DZWON[1] - 62, W.P_DEKO + 0.004, h=120, anchor=(0.5, 0.0), shadow=(2, 4, 5, 0.4))
    W.mebel(st, t, "biurko", "gl24_biurko", KL.biurko(440, 230, (96, 60, 40), styl="szuflady", uchwyt=MOSIADZ, seed=981), BIURKO24_X,
            BIURKO24_H, rzad="przod")
    for i, fu in enumerate((0.1, 0.9)):
        W.na_meblu(st, t, f"monitor {i}", KL.monitor(200, 150, (36, 36, 40), (24, 40, 70), styl="lcd", seed=999 + i), "biurko", fu, 64)
        pm = K.uk(st, t).obiekty[f"monitor {i}"]["p"] + 0.001
        cx = BIURKO24_X - 153 + 306 * fu
        pts = [(cx - 32 + k * 8, BLAT24_Y - 26 - 20 * (k / 8) ** 2 + 3 * math.sin(k * 2.1 + i)) for k in range(9)]
        st.line(pts, pm, width=2, color=LED_ZIELEN)
    W.na_meblu(st, t, "świadectwo", swiadectwo(), "biurko", 0.5, SWIADECTWO_H)
    W.rampa(st)


def s_splity_480(st, w, t, T):
    """D na biurku, potem odjazd do PB: oprawione świadectwo 1 SHARE · $12 z 1999; na „share” za nim rozkłada się
    wachlarz papierowych akcji z IPO — przy każdym podziale tabliczka podziału i licznik akcji; na „eighty” wybuch akcji,
    licznik 480 SHARES; na „worth trillions” ekran LED: MARKET CAP $3 TRILLION."""
    t_ip, t_sh, t_ei, t_wo = (sl("splity_480", s_) for s_ in ("IPO", "share", "eighty", "trillion"))
    A.kadr(st, t, T, "D", na=(640, 500), do=(640, 410), typ_do="PB", ruch_="przejazd", od=t_wo - 0.9, przez=2.0, seed=118)
    scena(st, w, t, rok=2024, cap=A.gladko(A.okno(t, t_wo, t_wo + 0.4)))
    u = K.uk(st, t)
    p_sw = u.obiekty["świadectwo"]["p"]
    st.put(W.J.glow(), 640, BLAT24_Y - 50, p_sw + 0.002, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.5 * A.puls(t, t_ip, 0.1, 0.3, 0.4),
           shadow=None, tint=(1.0, 0.95, 0.7))
    # podziały: chwile od „share” do „eighty”
    chwile = [t_sh + i * (t_ei - 0.15 - t_sh) / 5 for i in range(6)]
    n_pod = sum(1 for c in chwile if t >= c)
    akcji = 1 if n_pod == 0 else PODZIALY[n_pod - 1][2]
    # wachlarz za świadectwem: do 12 kartek w pierwszym rzędzie, do 24 w drugim
    widac = min(akcji, 12) if akcji < 48 else 12 + 12
    for i in range(widac):
        rzad = 0 if i < 12 else 1
        j = i if rzad == 0 else i - 12
        n_r = min(akcji, 12) if rzad == 0 else 12
        kat = -78 + 156 * (j + 0.5) / n_r
        # chwila pojawienia się kartki: podział, który ją dodał
        c0 = next((c for c, (_, _, n) in zip(chwile, PODZIALY) if n > i and (rzad == 1 or n > j)), chwile[0])
        if i == 0:
            c0 = chwile[0]
        r = (100 if rzad == 0 else 128) * A.gladko(A.okno(t, c0, c0 + 0.2))
        a = math.radians(kat)
        st.put(KL.spr(f"akcja wachlarz {i % 9}", akcja(seed=973 + i % 9)), WACHLARZ[0] + r * math.sin(a), WACHLARZ[1] - r * math.cos(a) * 0.8,
               p_sw - 0.002 - 0.001 * rzad, h=36, anchor=(0.5, 0.5), rot=-kat, shadow=(2, 3, 3, 0.35))
    # na „eighty”: wybuch akcji, opadają na blat wokół świadectwa
    if t >= chwile[5]:
        for i in range(28):
            k_up = A.gladko(A.okno(t, chwile[5], chwile[5] + 0.5))
            k_dn = A.okno(t, chwile[5] + 0.5, chwile[5] + 2.2 + 0.2 * (i % 4))
            x_end = 500 + 280 * ((i * 37) % 28) / 27
            x = 640 + (x_end - 640) * k_up * 0.8 + (x_end - 640) * 0.2 * k_dn + 20 * math.sin(k_dn * 7 + i) * (1 - k_dn)
            y_top = 380 + 30 * (i % 4)
            y = WACHLARZ[1] + (y_top - WACHLARZ[1]) * k_up + (BLAT24_Y - 6 - (i % 3) * 5 - y_top) * k_dn
            rot = 50 * math.sin(k_dn * 6 + i * 1.1) * (1 - k_dn) + (i * 23 % 40 - 20) * k_dn
            W.rzecz(st, t, f"akcja {i}", akcja(seed=973 + i % 9), x, y, 28, p_sw + 0.004 + 0.0001 * i, anchor=(0.5, 0.5), rot=rot)
    # licznik akcji i tabliczka podziału
    licznik = "1 SHARE" if akcji == 1 else f"{akcji} SHARES"
    skok = A.puls(t, chwile[n_pod - 1], 0.05, 0.05, 0.2) if n_pod else 0.0
    SW.tabliczka_akcent(st, licznik, 810, 384, styl="zielony", h=40 + (8 if akcji == 480 else 0) + 6 * skok, p=W.P_TEKST)
    if 0 < n_pod:
        pod, rok_, _ = PODZIALY[n_pod - 1]
        SW.tabliczka_akcent(st, f"SPLIT {pod} · {rok_}", 470, 392, styl="neutral", h=34 + 5 * skok, p=W.P_TEKST, rot=-4)
    W.zawieszka_czas(st, t, "2024", t0=0.1, trwanie=2.2, x=470, y=380)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.02))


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
