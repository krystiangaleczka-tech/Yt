"""Miejsce: hala czysta fabryki chipów, listopad 2006 (PLAN_MIEJSC: fab06).

Paleta: żółte światło litografii, biel paneli i kombinezonów, stal. Białe panele ściany w żółtym świetle, z lewej
śluza z okrągłym okienkiem, podłoga perforowana; pośrodku maszyna: biały korpus z żółtym pasem świetlnym, bramownica
z wózkiem i głowicą nad waflem krzemowym stojącym w uchwycie; na słupie bramownicy kolumna sygnalizacyjna.
Ujęcie: cuda_wafel (Akt III) — detal: głowica wstawia limonkowy rdzeń CUDA w każdą kostkę wafla.
"""
import math

import wspolne as W
from wspolne import A, KL, sl

MIEJSCE = "fab06"
BIEL, ZOLTY, STAL, LIMONKA = (238, 232, 200), (246, 206, 70), (176, 180, 188), (150, 208, 58)
SLUZA = (150, 300, 330, 598)
WAFEL = (640, 392)  # środek wafla
R_W = 112  # promień wafla w kadrze
BELKA_Y = 236  # spód belki bramownicy
P_M = W.P_LALKI  # plan maszyny (przed ścianą, jak meble na przodzie)
KOLUMNA = (WAFEL[0] + 236, 372)  # kolumna sygnalizacyjna przy prawym słupie (dół), w kadrze detalu

# kostki wafla na arkuszu 240 × 240 (środek 120, 120, promień 112 → 0,4667 px kadru na px arkusza = 1)
_SKOK, _BOK = 22, 18


def _kostki():
    """Środki kostek mieszczących się w kole, wierszami wężykiem (od góry): kolejność pracy głowicy."""
    rows = []
    for j in range(-5, 6):
        row = []
        for i in range(-5, 6):
            cx, cy = 120 + i * _SKOK, 120 + j * _SKOK
            if math.hypot(abs(cx - 120) + _BOK / 2, abs(cy - 120) + _BOK / 2) < 104:
                row.append((cx, cy))
        rows.append(row if j % 2 == 0 else row[::-1])
    return [k for r in rows for k in r]


KOSTKI = _kostki()
N = len(KOSTKI)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, BIEL, wzor="panele", wzor_kolor=KL.sh(BIEL, 0.92), gzyms=(-6, KL.sh(BIEL, 0.8)),
                     cokol=(566, STAL), otwory=[("drzwi", SLUZA)], opaska=STAL, x0=W.SC_X0, y0=W.SC_Y0, seed=1501)


@KL.klocek
def korpus(seed=1503):
    """Korpus maszyny (arkusz 460 × 150): biała obudowa, żółty pas świetlny, ciemny pulpit z przyciskami."""
    w, h = 460, 150
    parts = [(KL.R(0, 0, w, h), (240, 240, 236), dict(edge=2, shade=0.12)), (KL.R(0, 18, w, 30), ZOLTY, dict(kind="gladki", edge=1)),
             (KL.R(300, 48, 440, 120), (50, 54, 62), dict(edge=2)), (KL.R(20, 48, 270, 132), KL.sh((240, 240, 236), 0.9), dict(edge=1))]
    for i in range(4):
        parts.append((KL.E(322 + i * 32, 70, 8, 8), ((200, 60, 50), (240, 190, 60), (90, 180, 90), (90, 150, 220))[i], dict(edge=1)))
    for i in range(3):
        parts.append((KL.R(316 + i * 40, 92, 346 + i * 40, 108), (120, 126, 136), dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (145, 90), "LITHO · CUDA LINE", 14, (110, 114, 124), waga=800))


@KL.klocek
def slup(h=300, seed=1505):
    return KL.sklej(28, h, [(KL.R(0, 0, 28, h), STAL, dict(edge=2, shade=0.2)), (KL.R(6, 10, 22, h - 10), KL.sh(STAL, 0.85))], seed)


@KL.klocek
def belka(seed=1507):
    """Belka bramownicy (arkusz 580 × 30) z szyną."""
    return KL.sklej(580, 30, [(KL.R(0, 0, 580, 30), STAL, dict(edge=2, shade=0.15)), (KL.R(10, 22, 570, 26), (90, 94, 102))], seed)


@KL.klocek
def wozek(seed=1509):
    """Wózek głowicy (arkusz 60 × 40) z żółtą lampką."""
    return KL.sklej(60, 40, [(KL.R(0, 0, 60, 40), (224, 226, 230), dict(edge=2)), (KL.R(20, 6, 40, 14), ZOLTY, dict(edge=1))], seed)


@KL.klocek
def dysza(seed=1511):
    """Głowica (arkusz 36 × 44): korpus i stożkowa dysza w dół (czubek na dole pośrodku)."""
    return KL.sklej(36, 44, [(KL.R(4, 0, 32, 24), (210, 212, 218), dict(edge=2)), (KL.P([(6, 24), (30, 24), (20, 44), (16, 44)]), (120, 124, 134),
                                                                                         dict(edge=1))], seed)


@KL.klocek
def uchwyt(seed=1513):
    """Uchwyt wafla (arkusz 270 × 290): stalowy pierścień z nóżką na korpus."""
    return KL.sklej(270, 290, [(KL.R(120, 240, 150, 290), STAL, dict(edge=2)), (KL.E(135, 128, 132, 128), (120, 124, 132), dict(edge=2)),
                               (KL.E(135, 128, 122, 118), (70, 74, 82))], seed)


@KL.klocek
def wafel(ile, swieci=False, seed=1515):
    """Wafel krzemowy (arkusz 240 × 240): opalizujące koło, kostki; pierwsze `ile` z limonkowym rdzeniem CUDA."""
    w = h = 240
    parts = [(KL.E(120, 120, 118, 118), (150, 166, 190), dict(edge=2, kind="gladki")), (KL.E(120, 120, 110, 110), (110, 132, 168), dict(kind="gladki")),
             (KL.R(108, 232, 132, 240), (60, 64, 72))]  # wcięcie orientacyjne
    for n, (cx, cy) in enumerate(KOSTKI):
        parts.append((KL.R(cx - _BOK / 2, cy - _BOK / 2, cx + _BOK / 2, cy + _BOK / 2), (84, 104, 140), dict(edge=1)))
        if n < ile:
            parts.append((KL.R(cx - 5, cy - 5, cx + 5, cy + 5), (190, 250, 110) if swieci else LIMONKA))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):  # tęczowy połysk
        d.arc([16, 16, 224, 224], 200, 250, fill=(240, 200, 255, 90), width=6)
        d.arc([30, 30, 210, 210], 20, 60, fill=(200, 255, 230, 80), width=5)
    return KL.warstwa(im, rys)


@KL.klocek
def kolumna_sygn(seed=1517):
    """Kolumna sygnalizacyjna (arkusz 26 × 90): czerwony, żółty, zielony segment na stalowym trzonku."""
    parts = [(KL.R(10, 72, 16, 90), STAL)]
    for i, kol in enumerate(((150, 50, 46), (170, 140, 50), (60, 120, 60))):
        parts.append((KL.R(0, i * 24, 26, i * 24 + 22), kol, dict(edge=1)))
    return KL.sklej(26, 90, parts, seed)


def scena(st, w, t):
    W.drzwi(st, SLUZA, KL.drzwi(SLUZA[2] - SLUZA[0], SLUZA[3] - SLUZA[1], (214, 216, 220), styl="metal", seed=1519),
            KL.widok(320, 340, "hala", "dzien", seed=1521))
    W.sciana(st, _sciana())
    W.deko(st, "okienko śluzy", KL.sklej(70, 70, [(KL.E(35, 35, 34, 34), STAL, dict(edge=2)), (KL.E(35, 35, 26, 26), (150, 170, 180), dict(kind="gladki"))],
                                         1523), (SLUZA[0] + SLUZA[2]) / 2, 340, h=70)
    W.podloga(st, KL.podloga(2400, 170, "krata", (190, 192, 196), (150, 152, 158), seed=1525))
    for x in (420, 900):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (240, 220, 140)), h=56, y=-10, seed=1527 + x, swiatlo_=(1.0, 0.88, 0.45), alpha=0.26,
                w_swiatla=680)
    # maszyna: korpus, uchwyt z waflem, bramownica
    W.rzecz(st, t, "korpus maszyny", korpus(), WAFEL[0], W.STOPY, 150, P_M, anchor=(0.5, 1.0))
    W.rzecz(st, t, "uchwyt wafla", uchwyt(), WAFEL[0], W.STOPY - 150 + 4, 290 * (R_W * 2 + 12) / 244, P_M + 0.001, anchor=(0.5, 1.0))
    for x in (WAFEL[0] - 270, WAFEL[0] + 270):
        W.rzecz(st, t, "słup bramownicy", slup(), x, W.STOPY - 146, 340, P_M + 0.004, anchor=(0.5, 1.0))
    W.rzecz(st, t, "belka bramownicy", belka(), WAFEL[0], BELKA_Y, 30, P_M + 0.005, anchor=(0.5, 1.0))
    W.rzecz(st, t, "kolumna sygnalizacyjna", kolumna_sygn(), KOLUMNA[0], KOLUMNA[1], 72, P_M + 0.006, anchor=(0.5, 1.0))
    st.line([(KOLUMNA[0] - 4, KOLUMNA[1] + 2), (WAFEL[0] + 262, KOLUMNA[1] + 2)], P_M + 0.0055, width=7, color=STAL)  # wspornik na słupie
    W.rampa(st)


def _kostka_xy(n):
    cx, cy = KOSTKI[min(max(n, 0), N - 1)]
    k = R_W / 112.0 * 0.9333  # 240 px arkusza → 2 × 112 kadru (h=224)
    return WAFEL[0] + (cx - 120) * k, WAFEL[1] + (cy - 120) * k


def s_cuda_wafel(st, w, t, T):
    """D najazd: NOVEMBER 2006; głowica nad waflem; od „launched” wstawia limonkowy rdzeń CUDA w kostkę po kostce,
    coraz szybciej; na „every gaming chip” wszystkie kostki świecą, kolumna sygnalizacyjna zapala zielone."""
    t_la, t_ev = sl("cuda_wafel", "launched"), sl("cuda_wafel", "every")
    A.kadr(st, t, T, "D", na=(640, 386), ruch_="dojazd", seed=103)
    scena(st, w, t)
    dl = t_ev - t_la - 0.15

    def chwila(n):  # chwila wstawienia n-tej kostki: coraz szybciej (pierwiastek)
        return t_la + dl * math.sqrt(n / N)
    if t < t_la:
        ile = 0
    else:
        ile = min(N, int(N * ((t - t_la) / dl) ** 2) + 1)
    swieci = t >= t_ev
    W.rzecz(st, t, "wafel", wafel(ile, swieci), WAFEL[0], WAFEL[1], R_W * 2 * 240 / 236, P_M + 0.002, anchor=(0.5, 0.5))
    p_g = P_M + 0.008
    # głowica: do t_la jedzie nad pierwszą kostkę, potem skacze od kostki do kostki, po t_ev odjeżdża w górę i na bok
    x0, y0 = _kostka_xy(0)
    if t < t_la:
        q = A.gladko(A.okno(t, t_la - 1.2, t_la - 0.2))
        hx, hy = WAFEL[0] + 150 + (x0 - WAFEL[0] - 150) * q, WAFEL[1] - 150 + (y0 - 16 - WAFEL[1] + 150) * q
        dip = 0.0
    elif not swieci:
        n = ile - 1
        hx, hy = _kostka_xy(n)
        hy -= 16
        faza = A.okno(t, chwila(n), chwila(n + 1)) if n + 1 < N else 1.0
        dip = 8 * math.sin(math.pi * faza)
    else:
        q = A.gladko(A.okno(t, t_ev, t_ev + 0.6))
        xn, yn = _kostka_xy(N - 1)
        hx, hy = xn + (WAFEL[0] + 170 - xn) * q, yn - 16 + (WAFEL[1] - 150 - yn + 16) * q
        dip = 0.0
    W.rzecz(st, t, "wózek głowicy", wozek(), hx, BELKA_Y + 2, 36, p_g, anchor=(0.5, 0.5))
    st.line([(hx, BELKA_Y + 14), (hx, hy + dip - 30)], p_g - 0.0005, width=6, color=(150, 154, 162))
    W.rzecz(st, t, "głowica", dysza(), hx, hy + dip, 40, p_g + 0.001, anchor=(0.5, 1.0))
    if t_la <= t < t_ev:  # błysk przy wstawianiu
        st.put(W.J.glow(), hx, hy + 18, p_g + 0.002, w=60, anchor=(0.5, 0.5), mode="add", alpha=0.5 * (0.5 + 0.5 * math.sin(t * 40)), shadow=None,
               tint=(0.6, 1.0, 0.3))
    if swieci:
        k = A.gladko(A.okno(t, t_ev, t_ev + 0.4))
        st.put(W.J.glow(), WAFEL[0], WAFEL[1], P_M + 0.003, w=R_W * 3.4, anchor=(0.5, 0.5), mode="add",
               alpha=(0.35 + 0.08 * math.sin(t * 6)) * k, shadow=None, tint=(0.6, 1.0, 0.3))
        st.put(W.J.glow(), KOLUMNA[0], KOLUMNA[1] - 72 + 59 * 0.8, P_M + 0.007, w=70, anchor=(0.5, 0.5), mode="add", alpha=0.9 * k,
               shadow=None, tint=(0.4, 1.0, 0.4))
    # światło litografii: żółty snop z głowicy na wafel, mocniejszy przy wstawianiu
    st.put(W.J.glow(), hx, (hy + WAFEL[1]) / 2, P_M + 0.0015, w=150, h=260, anchor=(0.5, 0.5), mode="add",
           alpha=0.18 + (0.12 if t_la <= t < t_ev else 0.0), shadow=None, tint=(1.0, 0.85, 0.35))
    W.zawieszka_czas(st, t, "NOVEMBER 2006", t0=0.15, trwanie=2.2, x=420, y=246)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.08, 1.02, 0.82))
