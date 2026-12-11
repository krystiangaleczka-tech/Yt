"""Miejsce: aula uczelni, 2000s (PLAN_MIEJSC: rpi).

Paleta: czerwona cegła, kość słoniowa kamiennych opasek, ciemny dąb ławek i mównicy. Trzy okna z łukiem na zielone
dęby kampusu, dwie kule lamp; z lewej mównica, na przodzie oparcia pierwszych ławek. Curtis Priem przy wielkim
kartonowym pudle CHARITY wsypuje do niego akcje NVDA; z pudła wyrasta czek darowizny i staje na sztaludze (kwoty nie
ma — lektor mówi „hundreds of millions”, czek tak samo; D7, Fortune 2024).
Ujęcia: priem_odchodzi (koniec Aktu II).
"""
import math

import gielda as G
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "rpi"
CEGLA, KOSC, DAB = (148, 66, 50), (226, 214, 186), (78, 52, 36)
OKNA = ((150, 150, 270, 410), (620, 150, 740, 410), (1090, 150, 1210, 410))
MOWNICA_X, MOWNICA_H = 300, 230
X_PRIEM = 600
PUDLO_X, PUDLO_H = 750, 136  # karton CHARITY na podłodze, przód na planie przed lalkami; górna krawędź y 572
SZTALUGA_X, SZTALUGA_H = 1010, 420  # półka sztalugi na y 548
H_CZEK = 150
LAWKI = (110, 1190)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, CEGLA, wzor="cegla", wzor_kolor=KL.sh(CEGLA, 0.82), gzyms=(-6, KOSC), cokol=(566, KL.sh(KOSC, 0.8)),
                     otwory=[("luk", o) for o in OKNA], opaska=KOSC, x0=W.SC_X0, y0=W.SC_Y0, seed=1201)


@KL.klocek
def lawka(w=440, h=110, seed=1203):
    """Oparcie ławki z pierwszego rzędu (arkusz w × h): ciemny dąb, poziome listwy, toczone słupki."""
    parts = [(KL.R(0, 0, 18, h), DAB, dict(edge=2)), (KL.R(w - 18, 0, w, h), DAB, dict(edge=2))]
    for y in (10, 44, 78):
        parts.append((KL.R(10, y, w - 10, y + 24), KL.sh(DAB, 1.15), dict(edge=2, shade=0.18)))
    parts += [(KL.E(9, 6, 12, 10), KL.sh(DAB, 1.25), dict(edge=1)), (KL.E(w - 9, 6, 12, 10), KL.sh(DAB, 1.25), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def mikrofon(seed=1205):
    return KL.sklej(40, 70, [(KL.L([(6, 70), (30, 14)], 4), (60, 60, 64)), (KL.E(32, 10, 8, 10), (40, 40, 44), dict(edge=1))], seed)


@KL.klocek
def czek_darowizny(seed=1207):
    """Czek darowizny (arkusz 320 × 150): DONATION, PAY TO CHARITY, w rubryce kwoty — HUNDREDS OF MILLIONS."""
    w, h = 320, 150
    parts = [(KL.R(0, 0, w, h), (232, 240, 226), dict(kind="gladki", edge=2)), (KL.R(0, 0, w, 30), (60, 120, 80), dict(edge=1)),
             (KL.R(16, 70, w - 16, 104), (250, 252, 246), dict(kind="gladki", edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 15), "DONATION", 18, (240, 250, 240), waga=900)
        KL.napis(d, (22, 50), "PAY TO", 12, (80, 90, 80), anchor="lm", waga=800)
        KL.napis(d, (96, 50), "CHARITY", 20, (30, 60, 40), anchor="lm", waga=900)
        KL.napis(d, (w / 2, 87), "HUNDREDS OF MILLIONS", 18, (30, 90, 50), waga=900)
        d.line([(w - 130, 130), (w - 24, 130)], fill=(90, 90, 96, 220), width=2)
        pts = [(w - 124 + 8 * i, 124 - 8 * math.sin(i * 1.3)) for i in range(13)]
        d.line(pts, fill=(40, 50, 110, 230), width=2)  # podpis zawijasem (bez nazwiska)
    return KL.warstwa(im, rys)


def scena(st, w, t):
    """Aula: ceglana ściana z trzema oknami z łukiem na dęby, dwie kule lamp, mównica z mikrofonem, sztaluga,
    oparcia ławek na przodzie."""
    for o in OKNA:
        W.okno(st, o, KL.okno(o[2] - o[0], o[3] - o[1], KOSC, szpr=(2, 3), luk=True, seed=1209),
               KL.widok(o[2] - o[0] + 160, 300, "deby", "dzien", seed=1211))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (132, 92, 58), seed=1213))
    for o in OKNA:  # smuga dziennego światła z okna
        st.put(W.J.glow(), (o[0] + o[2]) / 2, (o[1] + o[3]) / 2 + 40, W.P_DEKO + 0.02, w=360, anchor=(0.5, 0.5), mode="add", alpha=0.14,
               shadow=None, tint=(1.0, 0.96, 0.82))
    for x in (440, 920):
        W.lampa(st, t, x, KL.lampa("kula", (246, 236, 206)), h=150, y=-40, seed=1215 + x, swiatlo_=(1.0, 0.9, 0.7), alpha=0.2, w_swiatla=380)
    W.mebel(st, t, "mównica", "rpi_mownica", KL.mownica(200, 300, DAB, KOSC, seed=1217), MOWNICA_X, MOWNICA_H, rzad="przy_scianie", glebia=1.0)
    W.na_meblu(st, t, "mikrofon", mikrofon(), "mównica", 0.62, 52, pow_="pulpit")
    W.U.rejestruj_mebel("rpi_sztaluga", KL.sztaluga(300, 560, (130, 92, 58), seed=1219), {"polka": (24, 276, 0.62 * 560)})
    K.mebel(st, t, "sztaluga", "rpi_sztaluga", SZTALUGA_X, h=SZTALUGA_H, rzad="przy_scianie", glebia=1.0)
    for i, x in enumerate(LAWKI):
        st.put(KL.spr(f"ławka {i}", lawka(seed=1203 + i)), x, 708, W.P_PRZOD + 0.02, w=440, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.45))
    W.rampa(st)


def s_priem_odchodzi(st, w, t, T):
    """PŚ → PP odjazd: od pierwszej klatki Priem wchodzi z prawej z plikiem akcji NVDA (kamera z nim) i staje przy pudle CHARITY; na „sold” wsypuje akcje do pudła; na „giving”
    z pudła wyrasta czek darowizny i staje na sztaludze; na „away” Priem macha na pożegnanie i wychodzi w lewo."""
    t_sold, t_give, t_away = sl("priem_odchodzi", "sold"), sl("priem_odchodzi", "giving"), sl("priem_odchodzi", "away")
    A.kadr(st, t, T, "PS", na=(720, 450), do=(660, 430), typ_do="PP", ruch_="przejazd", od=t_give - 0.4, przez=3.0, seed=96,
           wejscie=(90, 0, 1.0))
    scena(st, w, t)
    # Priem: plik akcji w przedniej dłoni nad pudłem, na „sold” przechyla go — akcje sypią się do środka
    t_s0, t_s1 = t_sold + 0.05, t_sold + 1.0
    nad_pudlem = (PUDLO_X - 56, 536)
    if t < t_away:
        przod = A.siega(nad_pudlem, t, t_sold - 0.6, t_sold - 0.1, t_s1 + 0.2, t_s1 + 0.6, kat0=24, luk=0)
    else:
        przod = A.wskazuje(t, t_away + 0.35, None, kat=150, kat0=10) + 14 * math.sin((t - t_away) * 14) * A.okno(t, t_away + 0.6, t_away + 0.8)
    ch = A.chod(t, (-0.4, X_PRIEM + 330), (0.95, X_PRIEM), (t_away + 0.5, X_PRIEM), (t_away + 2.4, -170), krok=7, pochyl=2)
    flip = A.zwrot(t, 0.8, -1, 1, 0.25) if t < t_away else A.zwrot(t, t_away + 0.2, 1, -1, 0.25)
    pr = K.lalka(st, t, "priem", "priem", flip=flip, przod=przod, tyl=8, mina=[(0.0, "neutral"), (t_sold, "radosc")],
                 kiwa=6 * A.okno(t, t_sold, t_sold + 0.3) * (1 - A.okno(t, t_s1, t_s1 + 0.3)), **ch)
    ile = 10
    zostalo = ile - int(ile * A.okno(t, t_s0, t_s1))
    if pr is not None and zostalo > 0 and t < t_s1:
        przech = -50 * A.gladko(A.okno(t, t_s0 - 0.15, t_s0 + 0.1))
        W.w_dloni(st, t, "plik akcji NVDA", G.akcja(), pr, (0.5, 0.7), 22 + 2 * zostalo, rot=przech)
    for j in range(ile):  # akcje wylatują z pliku jedna po drugiej i znikają w pudle
        tj = t_s0 + (t_s1 - t_s0) * j / ile
        if tj <= t < tj + 0.5 and pr is not None:
            k = A.okno(t, tj, tj + 0.5)
            hx, hy = nad_pudlem
            x = hx + (PUDLO_X - 20 + 8 * (j % 5) - hx) * k + 10 * math.sin(k * 9 + j)
            y = hy + (590 - hy) * k * k
            W.rzecz(st, t, f"akcja {j}", G.akcja(seed=973 + j), x, y, 26, W.P_LALKI + 0.003, anchor=(0.5, 0.5), rot=30 * math.sin(k * 6 + j))
    # pudło CHARITY (przód przed lalką: akcje wpadają do środka)
    st.put(W.J.rek("karton_charity"), PUDLO_X, 708, W.P_LALKI + 0.004, h=PUDLO_H, anchor=(0.5, 1.0), shadow=(3, 4, 6, 0.45))
    if t >= t_sold + 0.3:  # z pudła wystaje stos akcji
        W.rzecz(st, t, "akcje w pudle", G.akcja(seed=990), PUDLO_X + 10, 580, 26, W.P_LALKI + 0.0035, rot=-8)
    # czek: wyrasta z pudła, leci łukiem na sztalugę i staje na półce
    if t >= t_give:
        k = A.ruch(A.okno(t, t_give, t_give + 0.7), 0.0, 0.06)
        x0, y0 = PUDLO_X, 590
        p_szt = K.uk(st, t).obiekty["sztaluga"]["p"] + 0.003
        x1, y1 = K.uk(st, t).powierzchnia("sztaluga", "polka", 0.5)
        kk = min(1.0, k)
        x = x0 + (x1 - x0) * kk
        y = y0 + (y1 - y0) * k - 90 * math.sin(math.pi * kk)
        sk = 0.25 + 0.75 * A.gladko(A.okno(t, t_give, t_give + 0.5))
        W.rzecz(st, t, "czek darowizny", czek_darowizny(), x, y, H_CZEK * sk, p_szt if kk >= 1 else W.P_LALKI + 0.005,
                rot=8 * (1 - kk) * math.sin(kk * 7))
        if kk >= 1:
            st.put(W.J.glow(), x1, y1 - H_CZEK / 2, W.P_DEKO + 0.03, w=520, anchor=(0.5, 0.5), mode="add",
                   alpha=0.22 * A.puls(t, t_give + 0.7, 0.05, 0.2, 0.8), shadow=None, tint=(0.8, 1.0, 0.8))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 0.98, 0.9))
