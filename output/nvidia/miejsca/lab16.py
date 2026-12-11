"""Miejsce: laboratorium sprzętu NVIDII, Santa Clara 2016 (PLAN_MIEJSC: lab16).

Paleta: antracyt, złoto DGX, biel świateł. Antracytowe perforowane panele, po bokach szafy z serwerami, jasna
posadzka z żywicy, pośrodku metalowy stół montażowy pod hydrauliczną prasą. Na stole stos szarych serwerów z kartką
×250; prasa zgniata go w jedną czarno-złotą skrzynię DGX-1 (rekwizyt-bohater, wędruje do loftu OpenAI).
Ujęcie: dgx_budowa (D).
"""
import math

import wspolne as W
from wspolne import A, KL, sl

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
    """Belka prasy z siłownikiem (arkusz 320 × 70)."""
    w, h = 320, 70
    parts = [(KL.R(0, 0, w, 34), KL.sh(STAL, 0.8), dict(edge=2, shade=0.2)), (KL.R(w / 2 - 40, 30, w / 2 + 40, h), (200, 60, 50), dict(edge=2)),
             (KL.R(16, 10, 70, 24), (240, 200, 60), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (43, 17), "50 T", 11, (30, 30, 34), waga=900))


@KL.klocek
def plyta(seed=2113):
    """Płyta dociskowa prasy (arkusz 260 × 26)."""
    return KL.sklej(260, 26, [(KL.R(0, 0, 260, 26), KL.sh(STAL, 0.9), dict(edge=2, shade=0.3)), (KL.R(0, 20, 260, 26), (60, 62, 70))], seed)


def scena(st, w, t, plyta_y, stos=1.0, dgx=0.0, kartka=1.0, diody=0.0):
    """Laboratorium: ściana, szafy z serwerami, stół, prasa (plyta_y — dolna krawędź płyty), stos (1 — pełny,
    mniej — zgnieciony), dgx (0/1 — skrzynia zamiast stosu), kartka ×250, diody DGX-1."""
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
    for x in KOLUMNY:
        st.put(KL.spr("kolumna prasy", kolumna()), x, BLAT_Y, p_s, h=BLAT_Y - BELKA_Y, anchor=(0.5, 1.0), shadow=(2, 4, 4, 0.3))
    st.put(KL.spr("belka prasy", belka()), STOL_X, BELKA_Y - 20, p_s + 0.001, w=320, anchor=(0.5, 0.0), shadow=(2, 4, 4, 0.35))
    st.line([(STOL_X, BELKA_Y + 50), (STOL_X, plyta_y - 26)], p_s + 0.0005, width=22, color=(196, 200, 206))
    # stos albo DGX-1
    if dgx < 1.0:
        h = STOS_H * stos
        n = 9
        for i in range(n):
            y = BLAT_Y - i * h / n
            st.put(KL.spr("serwer", serwer()), STOL_X + (2 if i % 2 else -2), y, p_s + 0.002, w=210, h=max(2.0, h / n - 1), anchor=(0.5, 1.0),
                   shadow=None, alpha=1 - dgx)
        if kartka > 0:
            st.put(KL.spr("kartka ×250", kartka_250()), STOL_X - 150, BLAT_Y - h * 0.55, p_s + 0.003, h=46 * kartka, anchor=(0.5, 0.5), rot=-6,
                   shadow=(2, 3, 3, 0.35))
    if dgx > 0:
        W.rzecz(st, t, "DGX-1", dgx1(), STOL_X, BLAT_Y, DGX_H, p_s + 0.0025)
        if diody > 0:
            for k in range(4):
                st.put(W.J.glow(), STOL_X - 60 + 40 * k, BLAT_Y - 10, p_s + 0.003, w=26, anchor=(0.5, 0.5), mode="add", alpha=0.8 * diody,
                       shadow=None, tint=(0.4, 1.0, 0.5))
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
               W.U.RZEDY_WNETRZA["przy_scianie"] + 0.006, h=46, anchor=(0.5, 0.5), rot=-6 - 420 * q, shadow=(2, 5, 4, 0.3))
    if t_dgx <= t < t_dgx + 0.8:  # złoty błysk skrzyni
        k = 1 - A.okno(t, t_dgx, t_dgx + 0.8)
        st.put(W.J.glow(), STOL_X, BLAT_Y - DGX_H / 2, W.P_LALKI, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.7 * k, shadow=None,
               tint=(1.0, 0.85, 0.45))
    W.zawieszka_czas(st, t, "SANTA CLARA, 2016", t0=0.1, trwanie=1.6, x=930, y=330)
    W.swiatlo(st, w, t, dim=1.0, extra=(0.98, 1.0, 1.04))
