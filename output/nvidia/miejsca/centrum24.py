"""Miejsce: hala centrum danych AI, 2024 (PLAN_MIEJSC: centrum24).

Paleta: grafit paneli, chłodny błękit jarzeniówek, szmaragd diod. Rzędy szaf serwerowych, korytki kablowe pod
sufitem, podłoga techniczna. Szafa-bohater ma drzwi, za którymi świecą karty. Między szafami tylnego rzędu wisi
oprawiona koperta z czerwonym NO z 2009 i zegar 30 DAYS. Ujęcia: kurtyna (otwarcie filmu) i klamra_koniec (finał).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "centrum24"
GRAFIT = (44, 48, 56)
SZMARAGD = (0.45, 1.0, 0.55)
TYL = (90, 300, 1000, 1210)  # szafy tylnego rzędu; nad nimi na ścianie koperta NO i zegar 30 DAYS
H_TYL = 400
X_BOH, H_BOH = 720, 500  # szafa-bohater (rząd lalek, tuż za lalką)
KOPERTA = (450, 130, 140)  # x, y, h oprawionej koperty
ZEGAR = (1000, 110, 178)  # x, y, h zegara 30 DAYS


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, GRAFIT, wzor="panele", wzor_kolor=(54, 60, 70), gzyms=(-6, (72, 78, 88)),
                     cokol=(566, (30, 32, 38)), x0=W.SC_X0, y0=W.SC_Y0, seed=20)


@KL.klocek
def korytko(w=2400, h=34, seed=421):
    parts = [(KL.R(0, 0, w, h), (120, 126, 136), dict(edge=1, shade=0.2))]
    for x in range(20, w, 60):
        parts.append((KL.R(x, 6, x + 8, h - 4), (80, 86, 96), dict(cien=0.2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def wnetrze_szafy(w=200, h=560, seed=423):
    """Wnętrze szafy-bohatera: ciemna rama i osiem półek z kartami (karty świecą — poświatę daje scena)."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (24, 26, 30), dict(edge=2))], seed).copy()
    k = W.karta_gpu(w=240, h=74, oslona=(34, 36, 40), pasek=(118, 185, 0), napis="", wentylatory=2)
    k = k.resize((w - 28, int((w - 28) * 74 / 240)))
    for i in range(8):
        im.alpha_composite(k, (14, 24 + i * 64))
    return im


@KL.klocek
def drzwi_szafy(w=200, h=560, seed=427):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (58, 62, 72), dict(edge=2, shade=0.15)),
                         (KL.R(w - 26, h * 0.45, w - 14, h * 0.55), (170, 172, 178), dict(edge=1))], seed)

    def rys(d):
        for y in range(20, h - 20, 9):
            for x in range(16 + (y // 9) % 2 * 4, w - 36, 9):
                d.ellipse([x, y, x + 4, y + 4], fill=(20, 22, 26, 255))
    return KL.warstwa(im, rys)


def _zegar_srodek():
    x, y, h = ZEGAR
    d = h * 150 / (150 * 1.42 + 4)
    return x, y + d / 2 + 2, d


def scena(st, w, t, drzwi=1.0, fala=None, tyk=None):
    """drzwi — otwarcie drzwi szafy-bohatera (0..1); fala — chwila przebiegu fali diod (None: diody mrugają);
    tyk — chwila ostatniego tyknięcia: sekundnik stoi i przeskakuje dopiero wtedy (koniec filmu)."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "krata", (128, 132, 140), (110, 114, 122), seed=19))
    st.put(KL.spr("korytko", korytko()), W.CX, 38, W.P_SC + 0.006, w=2400, anchor=(0.5, 0.0), shadow=(2, 5, 6, 0.4))
    for x in (380, 900):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (176, 180, 188)), h=60, y=-14, seed=770 + x, swiatlo_=(0.8, 0.92, 1.0),
                alpha=0.2, w_swiatla=560)
    kx, ky, kh = KOPERTA
    W.deko(st, "oprawiona koperta NO", W.ramka_koperty(), kx, ky, h=kh)
    W.deko(st, "zegar 30 DAYS", W.zegar30(), ZEGAR[0], ZEGAR[1], h=ZEGAR[2])
    zx, zy, zd = _zegar_srodek()
    W.zegar30_wskazowki(st, t, zx, zy, zd * 0.98, W.P_DEKO, tyk=tyk)
    szafy = []
    for i, x in enumerate(TYL):
        W.mebel(st, t, f"szafa {i}", f"c24_szafa_{i}", (KL.szafa_serwer(seed=79 + i), {}), x, H_TYL, rzad="przy_scianie")
        szafy.append((x, H_TYL, W.U.RZEDY_WNETRZA["przy_scianie"]))
    W.mebel(st, t, "szafa przód L", "c24_szafa_pl", (KL.szafa_serwer(seed=91), {}), 20, 640, rzad="przod")
    W.mebel(st, t, "szafa przód P", "c24_szafa_pp", (KL.szafa_serwer(seed=93), {}), 1270, 640, rzad="przod")
    szafy += [(20, 640, W.P_PRZOD), (1270, 640, W.P_PRZOD)]
    # szafa-bohater: wnętrze z kartami i drzwi na zawiasie z lewej (plan tuż przed szafą, ale za lalką)
    u = K.uk(st, t)
    p_b = u.p("lalki", -1.0)
    wb = H_BOH * 200 / 560
    W.mebel(st, t, "szafa z kartami", "c24_szafa_bohater", (wnetrze_szafy(), {}), X_BOH, H_BOH, rzad="lalki", glebia=-1.0)
    jar = A.gladko(drzwi)
    if jar > 0.02:
        for i in range(8):
            yy = W.STOPY - H_BOH + (24 + i * 64 + 20) * H_BOH / 560
            st.put(W.J.glow(), X_BOH, yy, p_b + 0.0005, w=190, anchor=(0.5, 0.5), mode="add", alpha=0.22 * jar, shadow=None,
                   tint=SZMARAGD)
        st.put(W.J.glow(), X_BOH, W.STOPY - H_BOH / 2, p_b + 0.0006, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.3 * jar,
               shadow=None, tint=SZMARAGD)
    sx = max(0.06, math.cos(math.radians(100 * A.ruch(drzwi, 0.0, 0.05))))
    st.put(KL.spr("drzwi szafy", drzwi_szafy()), X_BOH - wb / 2, W.STOPY, p_b + 0.0012, h=H_BOH, anchor=(0.0, 1.0), sx=sx,
           shadow=(3, 2, 5, 0.45))
    # diody: mrugają losowo; fala przebiega od lewej do prawej
    for j, (x, h, p) in enumerate(szafy):
        for r in range(4):
            y = W.STOPY - h + h * (0.12 + 0.2 * r)
            if fala is not None:
                a = 0.15 + 0.75 * A.puls(t, fala + (x + 100) / 1500 * 1.2, 0.12, 0.2, 0.5)
            else:
                a = 0.12 + 0.3 * (int(t * 3 + j * 7 + r * 3) % 5 == 0)
            st.put(W.J.glow(), x + h * 0.08, y, p + 0.003, w=70, anchor=(0.5, 0.5), mode="add", alpha=a, shadow=None, tint=SZMARAGD)
    W.rampa(st)


def s_kurtyna(st, w, t, T):
    """PO: kurtyna rozsuwa się na halę serwerów; kamera jedzie wzdłuż szaf; na „chips” drzwi szafy-bohatera uchylają się,
    za nimi świecą karty."""
    t_runs = sl("kurtyna", "runs")
    A.kadr(st, t, T, "PO", na=(600, 380), do=(680, 390), ruch_="przejazd", od=0.4, przez=T, pf=0.78, seed=21)
    scena(st, w, t, drzwi=A.okno(t, t_runs - 0.5, t_runs + 0.3))
    W.swiatlo(st, w, t, extra=(0.9, 0.98, 1.06))


def s_klamra_koniec(st, w, t, T):
    """PŚ: kamera od pierwszej klatki sunie wzdłuż szaf do Jensena; Jensen patrzy na oprawioną kopertę NO na „refused”;
    fala diod na „killed CUDA”; na „clock” szybki najazd na zegar 30 DAYS, który wypełnia kadr; 0,25 s po ostatnim
    słowie sekundnik przeskakuje z głośnym tyknięciem i film urywa się ostrym cięciem (ocena 16.12.2026: zamiast
    płaskiego wygaszenia na „Paper Theatre” — „mocnym cięciem na zegar 30 DAYS z dźwiękiem tyknięcia”)."""
    t_ref, t_card, t_cuda, t_clock = (sl("klamra_koniec", s) for s in ("refused", "card", "killed", "clock"))
    t_tyk = W.koniec_kw("klamra_koniec") + 0.25
    A.kadr(st, t, T, "PS", na=(600, 360), ruch_="dojazd", pf=0.8, seed=22, wejscie=(-130, -20, 1.2))
    zx, zy, zd = _zegar_srodek()
    W.najazd(st, t, sl("klamra_koniec", "thirty") - 0.1, (zx, zy + zd * 0.22), W.P_DEKO, m=3.4, dl=0.3)
    scena(st, w, t, drzwi=1.0, fala=t_cuda, tyk=t_tyk)
    # światło konturowe za Jensenem: czarna kurtka nie ginie na grafitowej ścianie
    st.put(W.J.glow(), 560, 470, W.P_SC + 0.01, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.22, shadow=None, tint=(0.75, 0.9, 1.0))
    patrzy = A.puls(t, t_ref - 0.1, 0.3, 1.8, 0.5)
    zegar = A.puls(t, t_clock - 0.3, 0.3, 1.2, 0.4)
    fl = A.zwrot(t, t_clock - 0.35, -1, 1)
    K.lalka(st, t, "jensen", "jensen", 560, flip=fl, kiwa=-8 * max(patrzy, zegar),
            przod=A.wskazuje(t, t_card - 0.25, t_card + 0.9, kat=128), tyl=8,
            mina=[(0.0, "neutral"), (t_cuda + 0.6, "radosc")])
    tyk = max(A.puls(t, t_clock - 0.1, 0.1, 0.5, 0.3), A.puls(t, t_tyk, 0.03, 0.15, 0.4))
    if tyk > 0:
        st.put(W.J.glow(), zx, zy, W.P_DEKO + 0.004, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.3 * tyk, shadow=None,
               tint=(1.0, 0.5, 0.4))
    W.swiatlo(st, w, t, dim=1.0, extra=(0.9, 0.98, 1.06))
