"""Miejsce: magazyn NVIDII, Santa Clara 2022 (PLAN_MIEJSC: magazyn22; akt 5, decyzja D12).

Paleta: beton, stal regałów, zieleń pudełek GEFORCE, czerwień alarmu. Ściana z blachy falistej; z lewej ekran z
wykresami (słupek GAMING i linia NVDA), z prawej wysoki regał magazynowy przepełniony pudełkami, dalej w prawo rampa
z bramą i kratą rolowaną. Betonowa posadzka z żółtym pasem.
Ujęcia: krach_22 (PŚ: sprzedaż −33 %, stos niesprzedanych pudełek rośnie, kurs −66 %), zakaz_chiny (D: skrzynia
A100 → CHINA na palecie przy bramie, diody mrugają, pieczątka EXPORT BLOCKED — rym z NO z 2009, krata zjeżdża).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "magazyn22"
BLACHA, BETON = (122, 128, 132), (150, 148, 142)
ZIEL, ZLOTO, CZERW = (52, 132, 70), (206, 170, 70), (200, 44, 40)
EKRAN = (150, 150, 610, 384)  # ekran z wykresami na ścianie
REGAL_X, REGAL_W, REGAL_H = 1000, 300, 470  # regał przy ścianie (środek, szerokość, wysokość od podłogi)
BRAMA = (1250, 236, 1560, 598)  # otwór bramy załadunkowej w ścianie
STOS_X = 900  # stos niesprzedanych pudełek przed regałem
X_JEN = 720
SKRZ_X = 1290  # skrzynia A100 na palecie przed bramą


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, BLACHA, wzor="blacha", gzyms=(-6, (90, 94, 100)), cokol=(560, (70, 72, 76)),
                     otwory=[("drzwi", BRAMA)], x0=W.SC_X0, y0=W.SC_Y0, seed=5101)


@KL.klocek
def pudlo_geforce(seed=5103):
    """Pudełko z kartą GEFORCE (arkusz 70 × 52): zielony front, czarny pas, napis."""
    im = KL.sklej(70, 52, [(KL.R(0, 0, 70, 52), ZIEL, dict(edge=2, shade=0.15)), (KL.R(0, 34, 70, 44), (30, 32, 36)),
                           (KL.R(6, 6, 30, 28), KL.sh(ZIEL, 1.25), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (35, 39), "GEFORCE", 9, (236, 240, 232), waga=900))


@KL.klocek
def regal_magazyn(seed=5105):
    """Regał magazynowy (arkusz 300 × 470): niebieskie słupy, pomarańczowe belki trzech poziomów, pudełka GEFORCE
    upchnięte na każdej półce."""
    w, h = REGAL_W, REGAL_H
    parts = [(KL.R(0, 0, 14, h), (52, 92, 150), dict(edge=1)), (KL.R(w - 14, 0, w, h), (52, 92, 150), dict(edge=1))]
    for y in (120, 270, 420):
        parts.append((KL.R(0, y, w, y + 14), (220, 120, 40), dict(edge=1)))
    for y in (120, 270, 420):
        for i, x in enumerate(range(18, w - 70, 66)):
            for r in range(2):
                parts.append((KL.R(x, y - 52 * (r + 1) - 2, x + 64, y - 52 * r - 2), KL.sh(ZIEL, 1.0 - 0.08 * ((i + r) % 2)), dict(edge=1)))
                parts.append((KL.R(x, y - 52 * r - 20, x + 64, y - 52 * r - 12), (30, 32, 36)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def ekran_wykres(k_bar=0, k_lin=0, seed=5107):
    """Ekran (arkusz 460 × 234): z lewej słupki GAMING (rok wcześniej / teraz; k_bar 0..8 — ile spadł), z prawej linia
    NVDA (k_lin 0..12 — ile zanurkowała), czerwone −33% i −66%."""
    w, h = EKRAN[2] - EKRAN[0], EKRAN[3] - EKRAN[1]
    tlo = (14, 22, 40)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (30, 30, 34), dict(edge=2)), (KL.R(10, 10, w - 10, h - 10), tlo, dict(kind="gladki", contrast=0.2))], seed)

    def rys(d):
        zielen, czerw = (118, 220, 120, 255), (236, 70, 60, 255)
        KL.napis(d, (90, 30), "GAMING", 22, (230, 236, 246), waga=900)
        base = h - 34
        d.rectangle([34, base - 130, 82, base], fill=(90, 150, 110, 255))
        hb = 130 * (1 - k_bar / 8 / 3)
        d.rectangle([98, base - hb, 146, base], fill=czerw if k_bar else (90, 150, 110, 255))
        KL.napis(d, (58, base + 14), "2021", 13, (180, 190, 206), waga=700)
        KL.napis(d, (122, base + 14), "2022", 13, (180, 190, 206), waga=700)
        if k_bar >= 8:
            KL.napis(d, (122, base - hb - 18), "−33%", 20, czerw[:3], waga=900)
        d.line([(186, 18), (186, h - 18)], fill=(40, 52, 80, 255), width=2)
        KL.napis(d, (318, 30), "NVDA", 24, (230, 236, 246), waga=900)
        x0, x1, y_hi, y_lo = 206, w - 24, 64, h - 30
        n = 24
        pts = []
        for i in range(n + 1):
            u = i / n
            y = y_hi + 10 * math.sin(u * 9) + 4 * u * (y_lo - y_hi) * 0.2
            if u > 0.45:
                spad = min(1.0, (u - 0.45) / 0.55) * k_lin / 12
                y += spad * (y_lo - y_hi) * 0.86
            pts.append((x0 + u * (x1 - x0), y))
        d.line(pts, fill=czerw if k_lin else zielen, width=4, joint="curve")
        if k_lin >= 12:
            KL.napis(d, (x1 - 50, y_lo - 64), "−66%", 30, czerw[:3], waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def skrzynia_a100(stempel=False, diody=4, seed=5109):
    """Skrzynia transportowa z chipami A100 (arkusz 220 × 130): sklejka, etykieta A100 → CHINA, rząd 4 diod
    (diody — ile jeszcze świeci), stempel — czerwone EXPORT BLOCKED w ramce."""
    w, h = 220, 130
    parts = [(KL.R(0, 0, w, h), (184, 150, 102), dict(edge=2, shade=0.15)), (KL.R(0, 0, w, 10), KL.sh((184, 150, 102), 0.8)),
             (KL.R(18, 24, 150, 64), (246, 242, 230), dict(edge=1, kind="gladki"))]
    for i in range(4):
        parts.append((KL.E(176 + 12 * (i % 2), 30 + 22 * (i // 2) + 8, 6, 6), (90, 230, 120) if i < diody else (40, 46, 42), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (84, 44), "A100 → CHINA", 18, (30, 30, 36), waga=900)
        if stempel:
            d.rectangle([14, 78, 206, 116], outline=CZERW + (255,), width=4)
            KL.napis(d, (110, 97), "EXPORT BLOCKED", 16, CZERW, waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def paleta(seed=5111):
    """Paleta drewniana (arkusz 260 × 40): deska górna, trzy klocki, deska dolna."""
    parts = [(KL.R(0, 0, 260, 12), (196, 160, 104), dict(edge=1)), (KL.R(0, 30, 260, 40), (176, 140, 90), dict(edge=1))]
    for x in (0, 112, 224):
        parts.append((KL.R(x, 12, x + 36, 30), (160, 126, 80), dict(edge=1)))
    return KL.sklej(260, 40, parts, seed)


@KL.klocek
def krata(seed=5113):
    """Krata rolowana bramy (arkusz 310 × 362): poziome lamele."""
    w, h = BRAMA[2] - BRAMA[0], BRAMA[3] - BRAMA[1]
    parts = [(KL.R(0, 0, w, h), (150, 154, 160), dict(edge=2))]
    for y in range(0, h, 16):
        parts.append((KL.R(0, y, w, y + 3), (110, 114, 120)))
    parts.append((KL.R(0, h - 14, w, h), (220, 180, 40), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def reka_urzednika(seed=5115):
    """Ręka urzędnika z góry (arkusz 90 × 420): granatowy rękaw garnituru, biały mankiet, dłoń zaciśnięta na rączce."""
    parts = [(KL.R(14, 0, 76, 330), (40, 50, 86), dict(edge=2, shade=0.2)), (KL.R(10, 320, 80, 350), (240, 240, 236), dict(edge=1)),
             (KL.E(45, 372, 30, 28), (238, 206, 172), dict(edge=2))]
    return KL.sklej(90, 420, parts, seed)


def scena(st, w, t, k_bar=0, k_lin=0, alarm=0.0, spadlo=0, krata_q=0.0, stos=True):
    """Magazyn: brama z rampą (za nią szary plac), ściana z blachy, ekran z wykresami, regał przepełniony pudełkami
    (spadlo — ile pudełek już spadło z górnej półki na stos), betonowa posadzka z żółtym pasem."""
    x0, y0, x1, y1 = BRAMA
    st.put(KL.spr("plac za bramą", KL.widok(x1 - x0 + 40, y1 - y0 + 40, "parking", "szary", seed=5117)), (x0 + x1) / 2, y0 - 20,
           W.P_KOR, w=x1 - x0 + 40, anchor=(0.5, 0.0), shadow=None)
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "beton", BETON, KL.sh(BETON, 0.9), seed=5119))
    st.put(KL.spr("żółty pas", KL.sklej(2000, 10, [(KL.R(0, 0, 2000, 10), (226, 190, 40), dict(kind="gladki"))], 5121)), 640, 640,
           W.U.RZEDY_WNETRZA["podloga"] + 0.001, w=2000, anchor=(0.5, 0.5), shadow=None)
    e0, ey0, e1, ey1 = EKRAN
    W.deko(st, "ekran z wykresami", ekran_wykres(int(k_bar), int(k_lin)), (e0 + e1) / 2, ey0, w=e1 - e0)
    if alarm > 0:
        st.put(W.J.glow(), (e0 + e1) / 2, (ey0 + ey1) / 2, W.P_DEKO + 0.003, w=620, anchor=(0.5, 0.5), mode="add", alpha=0.45 * alarm,
               shadow=None, tint=(1.0, 0.3, 0.25))
    W.deko(st, "regał z pudełkami", regal_magazyn(), REGAL_X, W.STOPY - REGAL_H - 110, h=REGAL_H)
    W.deko(st, "szyld magazynu", KL.szyld(240, 44, "NVIDIA · BAY 7", tlo=(36, 40, 44), kolor=(140, 220, 120), seed=5123), 1000, 46, h=40)
    for x in (300, 900):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (220, 224, 230)), h=46, y=-16, seed=5125 + x, swiatlo_=(0.94, 0.98, 1.0), alpha=0.2,
                w_swiatla=560)
    # krata bramy: od góry zjeżdża w otworze (plan ściany, przed placem)
    if krata_q > 0:
        hk = (y1 - y0) * krata_q
        st.put(KL.spr("krata bramy", krata()), (x0 + x1) / 2, y0 + hk, W.P_SC - 0.004, w=x1 - x0, anchor=(0.5, 1.0), shadow=None)
    # stos niesprzedanych pudełek przed regałem: 5 leży od początku, spadlo — tyle doleciało z górnej półki
    p_s = W.P_DEKO + 0.002
    leza = [(-60, 0, -3), (6, 0, 2), (70, 0, -1), (-28, -50, 4), (40, -50, -5)]
    spad = [(4, -100, 8), (-60, -50, -10), (96, -50, 12)]
    if stos:
        for j, (dx, dy, r) in enumerate(leza + spad[:spadlo]):
            st.put(KL.spr(f"pudełko na stosie {j % 3}", pudlo_geforce(seed=5131 + j % 3)), STOS_X + dx, W.STOPY - 110 + dy, p_s + 0.0005 * j,
                   h=50, anchor=(0.5, 1.0), rot=r, shadow=(2, 4, 5, 0.35))
    W.rampa(st)
    return spad


def s_krach_22(st, w, t, T):
    """PŚ, najazd: Jensen w alejce magazynu patrzy na przepełniony regał; na „third” słupek GAMING na ekranie spada
    o jedną trzecią (−33%); na „piled” z górnej półki zsuwają się trzy pudełka i spadają na stos; na „two-thirds”
    linia NVDA nurkuje (−66%), ekran błyska na czerwono, Jensen odwraca się do ekranu."""
    t_fe, t_th, t_pi, t_tw = (sl("krach_22", s) for s in ("fell", "third", "piled", "two"))
    A.kadr(st, t, T, "PS", na=(700, 420), ruch_="dojazd", seed=151)
    k_bar = 8 * A.gladko(A.okno(t, t_fe - 0.1, t_th + 0.3))
    k_lin = 12 * A.gladko(A.okno(t, t_tw - 0.1, t_tw + 0.9))
    alarm = A.puls(t, t_tw + 0.8, 0.1, 0.4, 0.6) * (0.6 + 0.4 * math.sin(t * 14))
    spad_t = [t_pi - 0.35 + 0.22 * j for j in range(3)]
    spadlo = sum(t >= ts + 0.5 for ts in spad_t)
    spad = scena(st, w, t, k_bar, k_lin, alarm, spadlo)
    p_s = W.P_DEKO + 0.003
    gora_y = W.STOPY - REGAL_H - 110 + 120 - 106  # na wierzchu przepełnionej górnej półki
    for j, ts in enumerate(spad_t):  # leży na wierzchu, zsuwa się, obraca, spada na stos
        if t < ts:
            q = A.okno(t, ts - 0.3, ts)
            st.put(KL.spr(f"pudełko na wierzchu {j}", pudlo_geforce(seed=5131 + j)), REGAL_X - 110 + 60 * j + 6 * q, gora_y, p_s, h=50,
                   anchor=(0.5, 1.0), rot=(-4 if j % 2 else 3) + 8 * q, shadow=(2, 4, 5, 0.3))
        elif t < ts + 0.5:
            q = A.okno(t, ts, ts + 0.5)
            dx, dy, r = spad[j]
            xa, ya = REGAL_X - 110 + 60 * j, gora_y
            xb, yb = STOS_X + dx, W.STOPY - 110 + dy
            st.put(KL.spr(f"pudełko spada {j}", pudlo_geforce(seed=5131 + j)), xa + (xb - xa) * q, ya + (yb - ya) * q * q, p_s, h=50,
                   anchor=(0.5, 1.0), rot=r * q - 90 * math.sin(math.pi * q), shadow=(2, 5, 6, 0.3))
    fl = A.zwrot(t, t_tw + 0.4, 1, -1)
    K.lalka(st, t, "jensen", "jensen", X_JEN, flip=fl, przod=8, tyl=8,
            mina=[(0.0, "neutral"), (t_pi, "zdziwienie"), (t_tw + 0.6, "zlosc")],
            kiwa=-5 * A.gladko(A.okno(t, t_pi - 0.2, t_pi + 0.2)) * (1 - A.gladko(A.okno(t, t_tw, t_tw + 0.4))))
    W.zawieszka_czas(st, t, "SANTA CLARA, 2022", t0=0.1, trwanie=1.8, x=400, y=440)
    W.swiatlo(st, w, t, dim=0.92, extra=(0.96, 0.98, 1.04))


def s_zakaz_chiny(st, w, t, T):
    """D przy bramie: skrzynia A100 → CHINA na palecie gotowa do wysyłki, od pierwszej klatki jej diody mrugają; na
    „Washington” z góry zjeżdża ręka urzędnika z pieczątką; na „blocked” uderza: EXPORT BLOCKED, kamera drga, skrzynia
    się chybocze; na „China” diody gasną po kolei, krata bramy zjeżdża."""
    t_wa, t_bl, t_ch = (sl("zakaz_chiny", s) for s in ("Washington", "blocked", "China"))
    A.kadr(st, t, T, "D", na=(1250, 540), ruch_="dojazd", seed=152, wstrzas=[(t_bl, 9)],
           wejscie=(0, -70, 0.9))  # ruch od 1. klatki: „Worse,” z pauzą w nowym lektorze (16.12.2026)
    krata_q = A.gladko(A.okno(t, t_ch - 0.2, t_ch + 1.0))
    scena(st, w, t, 8, 12, 0.0, 3, krata_q)
    x = SKRZ_X
    chyb = 3 * math.sin((t - t_bl) * 22) * (1 - A.okno(t, t_bl, t_bl + 0.5)) if t >= t_bl else 0.0
    p = W.P_LALKI
    y_dna = W.STOPY - 8 - 40  # paleta stoi za deską rampy jak stopy lalek
    W.rzecz(st, t, "paleta", paleta(), x, W.STOPY - 8, 40, p - 0.002)
    gasnie = sum(t >= t_ch + 0.18 * i for i in range(4))
    mrug = 4 if t >= t_bl or int(t * 5) % 3 else 3  # diody mrugają, dopóki skrzynia czeka na wysyłkę
    W.rzecz(st, t, "skrzynia A100", skrzynia_a100(t >= t_bl, max(0, (4 if t >= t_bl else mrug) - gasnie)), x, y_dna, 130, p - 0.001, rot=chyb)
    # ręka z pieczątką z góry: zjeżdża nad skrzynię, na „blocked” uderza w etykietę, wraca
    cel_y = y_dna - 130 + 97  # środek pola stempla na skrzyni
    chwyt_cel = cel_y - 0.75 * 90 + 20
    if t >= t_wa - 0.4:
        zjazd = A.gladko(A.okno(t, t_wa - 0.4, t_wa + 0.3))
        uderz = A.gladko(A.okno(t, t_bl - 0.15, t_bl))
        wraca = A.gladko(A.okno(t, t_bl + 0.35, t_bl + 0.9))
        g_y = -420 + (chwyt_cel - 110 + 420) * zjazd + 110 * uderz - (chwyt_cel + 420) * wraca
        xr = x - 10
        st.put(KL.spr("ręka urzędnika", reka_urzednika()), xr, g_y - 372, W.P_LALKI + 0.004, h=420, anchor=(0.5, 0.0), shadow=(3, 6, 6, 0.4))
        st.put(KL.spr("pieczątka", W.pieczatka()), xr, g_y, W.P_LALKI + 0.003, h=90, anchor=(0.5, 0.25), shadow=(3, 6, 6, 0.4))
    # Jensen został w alejce, odwrócony do czerwonego ekranu (ciąg z krach_22) — poza kadrem zbliżenia
    K.lalka(st, t, "jensen", "jensen", X_JEN, flip=-1, przod=8, tyl=8, mina="zlosc", twarz_zakryta=True)  # twarz poza kadrem
    if t_bl <= t < t_bl + 0.6:
        W.SW.iskry(st, t, t_bl, x, cel_y + 40, p=W.P_LALKI + 0.005, seed=152, col=(1.0, 0.4, 0.35))
    W.swiatlo(st, w, t, dim=0.92, extra=(0.96, 0.98, 1.04))
