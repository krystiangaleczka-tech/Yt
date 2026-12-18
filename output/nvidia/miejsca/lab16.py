"""Miejsce: laboratorium sprzętu NVIDII, Santa Clara 2016 (PLAN_MIEJSC: lab16).

Paleta: antracyt, złoto DGX, biel świateł. Antracytowe perforowane panele, po bokach szafy z serwerami, jasna
posadzka z żywicy, pośrodku metalowy stół montażowy pod hydrauliczną prasą. Na stole stos szarych serwerów z kartką
×250; prasa zgniata go w jedną czarno-złotą skrzynię DGX-1 (rekwizyt-bohater, wędruje do loftu OpenAI).
Ujęcie: dgx_budowa (D).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "lab16"
ANTRACYT, ZLOTO, STAL = (46, 50, 58), (214, 176, 96), (150, 156, 166)
STOL_X, STOL_H = 640, 150  # blat y 558
BLAT_Y = W.STOPY - STOL_H
STOS_H = 140  # wysokość stosu serwerów przed prasą
DGX_W, DGX_H = 230, 64
KOLUMNY = (505, 775)
BELKA_Y = 286


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, ANTRACYT, wzor="akustyczne", wzor_kolor=KL.sh(ANTRACYT, 0.8), gzyms=(-6, KL.sh(ANTRACYT, 0.6)),
                     cokol=(566, (30, 32, 38)), x0=W.SC_X0, y0=W.SC_Y0, seed=2101)


@KL.klocek
def serwer(seed=2103):
    """Płaski serwer od frontu (arkusz 220 × 16): szara obudowa, kratka, rząd zielonych diod."""
    w, h = 220, 16
    parts = [(KL.R(0, 0, w, h), (150, 154, 162), dict(edge=1, shade=0.15)), (KL.R(8, 3, 120, 13), (110, 114, 122), dict(edge=0))]
    for i in range(5):
        parts.append((KL.E(150 + 12 * i, 8, 2.5, 2.5), (90, 230, 120)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def dgx1(seed=2105):
    """Skrzynia DGX-1 od frontu (arkusz 230 × 64): czarna obudowa, złota siatka frontu, napis DGX-1."""
    w, h = DGX_W, DGX_H
    parts = [(KL.R(0, 0, w, h), (24, 24, 28), dict(edge=2, shade=0.15)), (KL.R(10, 8, w - 10, h - 8), ZLOTO, dict(edge=1, kind="gladki"))]
    for x in range(18, w - 14, 9):
        parts.append((KL.R(x, 12, x + 4, h - 12), KL.sh(ZLOTO, 0.72)))
    parts.append((KL.R(w / 2 - 42, h / 2 - 11, w / 2 + 42, h / 2 + 11), (24, 24, 28), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2), "DGX-1", 16, ZLOTO, waga=900))


@KL.klocek
def kartka_250(seed=2107):
    """Kartka ×250 przyklejona taśmą (arkusz 90 × 52)."""
    w, h = 90, 52
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (250, 236, 120), dict(edge=1, kind="gladki")), (KL.R(30, -2, 60, 8), (230, 230, 220, 200))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2 + 3), "×250", 26, (40, 40, 44), waga=900))


@KL.klocek
def kolumna(seed=2109):
    return KL.sklej(28, BLAT_Y - BELKA_Y, [(KL.R(0, 0, 28, BLAT_Y - BELKA_Y), STAL, dict(edge=2, shade=0.25))], seed)


@KL.klocek
def belka(seed=2111):
    """Belka prasy z siłownikiem (arkusz 320 × 70). Bez tabliczki „50 T”: w detalu dgx_budowa belka wychodzi za górną
    krawędź kadru i tabliczka była uciętym, rozmazanym napisem (reżyser 18.12.2026: „rozmazane teksty”)."""
    w, h = 320, 70
    parts = [(KL.R(0, 0, w, 34), KL.sh(STAL, 0.8), dict(edge=2, shade=0.2)), (KL.R(w / 2 - 40, 30, w / 2 + 40, h), (200, 60, 50), dict(edge=2))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def plyta(seed=2113):
    """Płyta dociskowa prasy (arkusz 260 × 26)."""
    return KL.sklej(260, 26, [(KL.R(0, 0, 260, 26), KL.sh(STAL, 0.9), dict(edge=2, shade=0.3)), (KL.R(0, 20, 260, 26), (60, 62, 70))], seed)


def scena(st, w, t, plyta_y, stos=1.0, dgx=0.0, kartka=1.0, diody=0.0, pusty=False, przed_plyta=None, prasa=True):
    """Laboratorium: ściana, szafy z serwerami, stół, prasa (plyta_y — dolna krawędź płyty), stos (1 — pełny,
    mniej — zgnieciony), dgx (0/1 — skrzynia zamiast stosu), kartka ×250, diody DGX-1; pusty — bez stosu i DGX-1
    (2022: na stole leży płyta H100 — rysuje ją przed_plyta(p) między stołem a płytą prasy); prasa=False — stół bez
    prasy (badania_40: ocena 16.12.2026 „prasa produkująca H100 to niemal kalkowanie prasy od DGX-1”)."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "kafle", (176, 180, 186), (164, 168, 176), seed=2115))
    for x in (110, 300, 980, 1170):
        W.deko(st, f"szafa {x}", KL.szafa_serwer(170, 470, seed=2117 + x), x, W.STOPY - 470 - 120, h=470)
        for k in range(6):
            if math.sin(t * (3 + k) + x) > 0.2:
                st.put(W.J.glow(), x - 50 + 18 * k, W.STOPY - 570 + 46 * k, W.P_DEKO + 0.002, w=16, anchor=(0.5, 0.5), mode="add", alpha=0.7,
                       shadow=None, tint=(0.4, 1.0, 0.5))
    W.lampa(st, t, 640, KL.lampa("jarzeniowka", (220, 224, 230)), h=50, y=-16, seed=2119, swiatlo_=(0.94, 0.98, 1.0), alpha=0.24, w_swiatla=700)
    W.mebel(st, t, "stół montażowy", "l16_stol", KL.stol(440, 180, blat=(110, 114, 122), nogi=(70, 74, 82), styl="metal", seed=2121), STOL_X,
            STOL_H, rzad="przy_scianie")
    p_s = W.U.RZEDY_WNETRZA["przy_scianie"] + 0.004
    # prasa: kolumny, belka z siłownikiem, tłoczysko i płyta
    if prasa:
        for x in KOLUMNY:
            st.put(KL.spr("kolumna prasy", kolumna()), x, BLAT_Y, p_s, h=BLAT_Y - BELKA_Y, anchor=(0.5, 1.0), shadow=(2, 4, 4, 0.3))
        st.put(KL.spr("belka prasy", belka()), STOL_X, BELKA_Y - 20, p_s + 0.001, w=320, anchor=(0.5, 0.0), shadow=(2, 4, 4, 0.35))
        st.line([(STOL_X, BELKA_Y + 50), (STOL_X, plyta_y - 26)], p_s + 0.0005, width=22, color=(196, 200, 206))
    # stos albo DGX-1
    if pusty:
        if przed_plyta:
            przed_plyta(p_s + 0.002)
    elif dgx < 1.0:
        h = STOS_H * stos
        n = 9
        for i in range(n):
            y = BLAT_Y - i * h / n
            st.put(KL.spr("serwer", serwer()), STOL_X + (2 if i % 2 else -2), y, p_s + 0.002, w=210, h=max(2.0, h / n - 1), anchor=(0.5, 1.0),
                   shadow=None, alpha=1 - dgx)
        if kartka > 0:
            st.put(KL.spr("kartka ×250", kartka_250()), STOL_X - 150, BLAT_Y - h * 0.55, p_s + 0.003, h=46 * kartka, anchor=(0.5, 0.5), rot=-6,
                   shadow=(2, 3, 3, 0.35))
    if dgx > 0 and not pusty:
        W.rzecz(st, t, "DGX-1", dgx1(), STOL_X, BLAT_Y, DGX_H, p_s + 0.0025)
        if diody > 0:
            for k in range(4):
                st.put(W.J.glow(), STOL_X - 60 + 40 * k, BLAT_Y - 10, p_s + 0.003, w=26, anchor=(0.5, 0.5), mode="add", alpha=0.8 * diody,
                       shadow=None, tint=(0.4, 1.0, 0.5))
    if prasa:
        st.put(KL.spr("płyta prasy", plyta()), STOL_X, plyta_y, p_s + 0.004, w=260, anchor=(0.5, 1.0), shadow=(2, 5, 5, 0.4))
    W.rampa(st)


def s_dgx_budowa(st, w, t, T):
    """D: stos szarych serwerów z kartką ×250 pod prasą; na „squeezed” płyta zjeżdża do stosu, na „two hundred fifty”
    kartka podskakuje, od „servers” do „one” prasa miażdży stos (kamera szarpie na „into”), na „DGX-1” płyta się
    unosi — na stole jedna czarno-złota skrzynia DGX-1, złoty błysk; na „box” zapalają się jej diody."""
    t_sq, t_250, t_se, t_in, t_dgx, t_box = (sl("dgx_budowa", s) for s in ("squeezed", "two", "servers", "into", "d", "box"))
    A.kadr(st, t, T, "D", na=(640, 452), ruch_="dojazd", seed=112, wstrzas=[(t_in, 8), (t_dgx - 0.1, 5)])
    gora = BLAT_Y - STOS_H - 30
    dotyk = BLAT_Y - STOS_H
    zgniot = A.gladko(A.okno(t, t_se, t_dgx - 0.15))
    stos = 1.0 - (1.0 - DGX_H / STOS_H) * zgniot
    if t < t_dgx:
        py = gora + (dotyk - gora) * A.gladko(A.okno(t, t_sq, t_250)) + (STOS_H - STOS_H * stos)
    else:
        py = BLAT_Y - DGX_H - 120 * A.gladko(A.okno(t, t_dgx, t_dgx + 0.6))
    dgx = 1.0 if t >= t_dgx - 0.05 else 0.0
    skok = 1 + 0.25 * A.puls(t, t_250, 0.08, 0.1, 0.15) + 0.25 * A.puls(t, t_250 + 0.5, 0.08, 0.1, 0.15)
    kartka = 0.0 if t >= t_in + 0.2 else skok
    scena(st, w, t, py, stos=stos, dgx=dgx, kartka=kartka, diody=A.gladko(A.okno(t, t_box - 0.1, t_box + 0.3)))
    if t_in + 0.2 <= t < t_in + 1.4:  # kartka ×250 zdmuchnięta ciśnieniem: odlatuje w lewo
        q = A.okno(t, t_in + 0.2, t_in + 1.4)
        st.put(KL.spr("kartka ×250", kartka_250()), STOL_X - 150 - 260 * q, BLAT_Y - 60 - 120 * q + 160 * q * q,
               W.U.RZEDY_WNETRZA["przy_scianie"] + 0.006, h=46, anchor=(0.5, 0.5), rot=-6 - 55 * q, shadow=(2, 5, 4, 0.3))
        # obrót do 61°, nie 426°: obrócona o ~180° kartka pokazywała „×250” do góry nogami, jak w lustrze (reżyser 18.12.2026)
    if t_dgx <= t < t_dgx + 0.8:  # złoty błysk skrzyni
        k = 1 - A.okno(t, t_dgx, t_dgx + 0.8)
        st.put(W.J.glow(), STOL_X, BLAT_Y - DGX_H / 2, W.P_LALKI, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.7 * k, shadow=None,
               tint=(1.0, 0.85, 0.45))
    W.zawieszka_czas(st, t, "SANTA CLARA, 2016", t0=0.1, trwanie=1.6, x=930, y=330)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.98, 1.0, 1.04))


# ---------- 2022: badania_40 (akt 5, D12) — ta sama prasa; zamiast DGX-1 płyta H100 pod zieloną płachtą ----------
H100_W, H100_H = 230, 44


@KL.klocek
def tablica_rd(k=0, seed=2131):
    """Monitor R&D BUDGET nad prasą (arkusz 340 × 150): słupek FY22 $5.3B i słupek FY23 rosnący do $7.3B (k 0..8),
    przy pełnym zielone +39%."""
    w, h = 340, 150
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (30, 30, 34), dict(edge=2)), (KL.R(8, 8, w - 8, h - 8), (14, 22, 40), dict(kind="gladki", contrast=0.2))],
                  seed)

    def rys(d):
        KL.napis(d, (w / 2, 26), "R&D BUDGET", 20, (230, 236, 246), waga=900)
        base, skala = h - 22, 80 / 7.3
        d.rectangle([40, base - 5.3 * skala, 110, base], fill=(110, 130, 150, 255))
        v = 5.3 + 2.0 * k / 8
        d.rectangle([130, base - v * skala, 200, base], fill=(118, 220, 120, 255))
        KL.napis(d, (75, base - 14), "$5.3B", 14, (20, 26, 40), waga=900)
        KL.napis(d, (165, base - 14), f"${v:.1f}B", 14, (20, 40, 26), waga=900)
        if k >= 8:
            KL.napis(d, (270, 84), "+39%", 34, (118, 220, 120), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def plyta_h100(seed=2133):
    """Płyta H100 z boku-z góry (arkusz 230 × 44): zielony laminat, złote styki, czarny chip H100 ze złotym rantem."""
    w, h = H100_W, H100_H
    parts = [(KL.R(0, 6, w, h), (40, 110, 62), dict(edge=2, kind="gladki")), (KL.R(20, h - 8, w - 20, h - 2), ZLOTO),
             (KL.R(w / 2 - 50, 0, w / 2 + 50, h - 10), ZLOTO, dict(edge=1)), (KL.R(w / 2 - 44, 4, w / 2 + 44, h - 14), (22, 22, 26), dict(edge=1))]
    for x in (24, 46, w - 64, w - 42):
        parts.append((KL.R(x, 14, x + 16, 28), (30, 32, 36), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 17), "H100", 16, ZLOTO, waga=900))


@KL.klocek
def plachta(seed=2135):
    """Zielona płachta przykrywająca płytę (arkusz 270 × 70): fałdy i zwisające rogi."""
    parts = [(KL.P([(0, 70), (14, 10), (60, 0), (210, 0), (256, 10), (270, 70)]), (60, 140, 80), dict(edge=2, shade=0.2))]
    for x in (70, 135, 200):
        parts.append((KL.L([(x, 6), (x - 8, 66)], 3), (44, 110, 62)))
    return KL.sklej(270, 70, parts, seed)


@KL.klocek
def dzwignia(seed=2137):
    """Dźwignia przy kolumnie prasy (arkusz 34 × 150): stalowy drążek z czerwoną gałką u góry, oś na dole."""
    parts = [(KL.R(13, 20, 21, 150), (170, 174, 182), dict(edge=1)), (KL.E(17, 18, 16, 16), (200, 50, 44), dict(edge=2))]
    return KL.sklej(34, 150, parts, seed)


@KL.klocek
def sukno(seed=2139):
    """Zielone sukno do gry na stole montażowym (arkusz 400 × 26, widziane z boku): złoty lamowany brzeg, napis R&D."""
    w, h = 400, 26
    im = KL.sklej(w, h, [(KL.R(0, 4, w, h), (34, 112, 66), dict(edge=2, kind="gladki")), (KL.R(0, 0, w, 6), ZLOTO, dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w * 0.25, 16), "R & D", 12, (214, 196, 140), waga=800))


@KL.klocek
def zetony(n=7, kolor=(196, 52, 46), seed=2141):
    """Stos żetonów do gry (arkusz 64 × (8n + 14)): n krążków z białymi paskami na rancie, widzianych lekko z góry."""
    w, hz = 64, 8
    h = hz * n + 14
    parts = []
    for i in range(n):
        y = h - 12 - i * hz
        parts.append((KL.E(w / 2, y, 30, 7), tuple(int(c * 0.72) for c in kolor), dict(edge=1)))
        parts.append((KL.R(2, y - hz, w - 2, y), kolor, dict(edge=1)))
        for x in (10, 30, 50):
            parts.append((KL.R(x - 3, y - hz + 1, x + 3, y - 1), (244, 240, 230)))
    parts.append((KL.E(w / 2, 13, 30, 7), tuple(min(255, int(c * 1.15)) for c in kolor), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def karta_rewers(seed=2143):
    """Karta do gry leżąca rewersem do góry, widziana z boku-z góry (arkusz 120 × 30): czerwony wzór w białej ramce."""
    w, h = 120, 30
    parts = [(KL.R(0, 0, w, h), (246, 242, 232), dict(edge=2)), (KL.R(5, 4, w - 5, h - 4), (176, 44, 42), dict(edge=1))]
    for x in range(14, w - 10, 14):
        parts.append((KL.L([(x, 6), (x + 7, h - 6)], 2), (224, 120, 110)))
    return KL.sklej(w, h, parts, seed)


def s_badania_40(st, w, t, T):
    """PO, najazdy: 2022, to samo laboratorium, ale stół bez prasy, nakryty zielonym suknem jak stół do gry; nad nim
    monitor R&D BUDGET $5.3B. Na „raised” Jensen wypycha na środek wysoki stos żetonów, słupek rośnie do $7.3B, zielone
    +39%; na „doubling” dosuwa drugi, równie wysoki stos (podwaja stawkę — „doubling down” dosłownie); na „H100” odwraca
    kartę leżącą rewersem: to płyta H100, złoty błysk i szybki najazd; na „built” Jensen kiwa głową z uśmiechem
    (ocena 16.12.2026: wcześniej prasa jak przy DGX-1 — „powtórzony gag wizualny”)."""
    t_ra, t_do, t_h, t_bu = (sl("badania_40", s) for s in ("raised", "doubling", "h", "built"))
    # kamera stoi (ruch dają najazdy), wchodzi krótkim ruchem od 1. klatki; przy dojeździe monitor R&D wychodził
    # górą kadru przez 0,2 s ucięty (kontrola układu 17.12.2026)
    A.kadr(st, t, T, "PO", na=(620, 372), ruch_="stoi", seed=153, wstrzas=[(t_do + 0.4, 4)], wejscie=(70, 0, 0.8))  # PO: cały monitor +39 % w kadrze
    p_s = W.U.RZEDY_WNETRZA["przy_scianie"] + 0.004
    # Układ od lewej: Jensen | stos 2 | stos 1 | karta. Dłoń sięga ok. 100 px od środka lalki, więc Jensen idzie wzdłuż
    # stołu za swoją ręką (kontrola układu 17.12.2026: stosy i karta były 160–330 px od niego)
    x1 = STOL_X - 170 + 90 * A.ruch(A.okno(t, t_ra - 0.05, t_ra + 0.45), 0.0, 0.05)   # stos 1: na „raised” 470 → 560
    x2 = STOL_X - 170 + 25 * A.ruch(A.okno(t, t_do - 0.05, t_do + 0.45), 0.0, 0.05)   # stos 2: zza dłoni obok, 470 → 495
    kx = STOL_X + 40
    obr = A.gladko(A.okno(t, t_h - 0.15, t_h + 0.25))  # karta odwraca się na „H100”

    def stol_gry(p):
        st.put(KL.spr("sukno", sukno()), STOL_X, BLAT_Y + 4, p, w=400, anchor=(0.5, 1.0), shadow=None)
        W.rzecz(st, t, "stos żetonów 1", zetony(7, (196, 52, 46)), x1, BLAT_Y - 2, 86, p + 0.001)
        if t >= t_do - 0.3:  # drugi stos podjeżdża zza krawędzi stołu (z ręki Jensena)
            W.rzecz(st, t, "stos żetonów 2", zetony(7, (40, 70, 160)), x2, BLAT_Y - 2, 86, p + 0.0012,
                    alpha=A.okno(t, t_do - 0.3, t_do - 0.1))
        unies = 26 * math.sin(math.pi * obr)
        if obr < 0.5:
            st.put(KL.spr("karta rewersem", karta_rewers()), kx, BLAT_Y - 2 - unies, p + 0.0015, w=120, anchor=(0.5, 1.0),
                   sy=max(0.05, 1 - 2 * obr), shadow=(2, 3, 3, 0.35))
        else:
            W.rzecz(st, t, "płyta H100", plyta_h100(), kx, BLAT_Y - 2 - unies, H100_H * max(0.05, 2 * obr - 1), p + 0.0015)
        if t >= t_h + 0.15:
            st.put(W.J.glow(), kx, BLAT_Y - 24, p + 0.002, w=380, anchor=(0.5, 0.5), mode="add",
                   alpha=0.25 + 0.5 * A.puls(t, t_h + 0.15, 0.1, 0.3, 0.6), shadow=None, tint=(1.0, 0.86, 0.45))
    scena(st, w, t, BLAT_Y, pusty=True, przed_plyta=stol_gry, diody=0.0, prasa=False)
    W.deko(st, "monitor R&D BUDGET", tablica_rd(int(8 * A.gladko(A.okno(t, t_ra, t_ra + 0.9)))), STOL_X, 112, w=300)
    # dłoń Jensena: pcha stos 1 na „raised”, potem stos 2 na „doubling”, na „H100” odwraca kartę

    def cel(s):
        if t < t_ra + 0.6:
            return (x1 - 30, BLAT_Y - 30)
        if t < t_do + 0.6:
            q = A.gladko(A.okno(t, t_ra + 0.6, t_do - 0.1))
            return ((x1 - 30) + ((x2 - 30) - (x1 - 30)) * q, BLAT_Y - 30)
        q = A.gladko(A.okno(t, t_do + 0.6, t_h - 0.15))
        return ((x2 - 30) + ((kx - 55) - (x2 - 30)) * q, BLAT_Y - 30 - 20 * obr)
    # Jensen: krok w prawo razem z pchnięciem stosu 1, potem do karty (przechodzi przed stosami)
    ch = A.chod(t, (t_ra - 0.05, 370), (t_ra + 0.45, 440), (t_do + 0.35, 440), (t_h - 0.2, 535), krok=6, pochyl=2)
    reka = A.siega(cel, t, t_ra - 0.55, t_ra - 0.1, t_h + 0.35, t_h + 0.8, kat0=8, luk=8)
    jen = K.lalka(st, t, "jensen", "jensen", ch["x"], flip=1, przod=reka, tyl=8, hop=ch["hop"],
                  mina=[(0.0, "neutral"), (t_do, "zlosc"), (t_h + 0.3, "radosc")],
                  kiwa=5 * A.puls(t, t_bu, 0.12, 0.25, 0.25), lean=ch["lean"] + 4 * A.puls(t, t_do - 0.1, 0.2, 0.4, 0.3))
    W.najazd(st, t, t_do - 0.15, (STOL_X - 110, BLAT_Y - 50), p_s + 0.001, m=2.0, dl=0.25, t1=t_h - 0.35, dl1=0.3)  # stosy żetonów
    W.najazd(st, t, t_h + 0.1, (kx, BLAT_Y - 20), p_s + 0.0015, m=2.4, dl=0.28)
    W.zawieszka_czas(st, t, "SANTA CLARA, 2022", t0=0.1, trwanie=1.6, x=930, y=330)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.98, 1.0, 1.04))
