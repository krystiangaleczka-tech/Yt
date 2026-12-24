"""Miejsce: warsztat Apple, Kalifornia, 1977.

Deski, żarówka, narzędzia na ścianie, długi stół z beżowym komputerem i zielonym ekranem, drzwi z lewej.
Ujęcia: bas_fix (komputer nie umie ułamków), bas_kupno (paczka od starszej firmy).
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, SW, sl

MIEJSCE = "warsztat77"
DESKI = (172, 126, 82)
DRZWI = (84, 262, 240, 598)
OKNO = (900, 170, 1130, 350)
X_J, X_KOMP, BLAT = 566, 760, 560


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, DESKI, wzor="listwy", boazeria=(-300, DESKI, "listwy"), cokol=(576, (92, 64, 44)), otwory=[("drzwi", DRZWI), ("okno", OKNO)], opaska=(220, 200, 160),
                     x0=W.SC_X0, y0=W.SC_Y0, seed=821)


@KL.klocek
def komputer77(seed=823):
    """Beżowy komputer domowy: klin z klawiaturą, na nim monitor (arkusz 250 × 230; ekran 52–176 × 18–104)."""
    b = R.BEZ
    parts = [(KL.R(34, 0, 216, 128), KL.sh(b, 0.92), dict(edge=2, shade=0.18)), (KL.R(46, 12, 182, 112), (56, 52, 46), dict(kind="gladki", edge=1)),
             (KL.E(200, 34, 8, 8), (90, 80, 70)), (KL.E(200, 60, 8, 8), (90, 80, 70)), (KL.P([(20, 128), (230, 128), (250, 206), (250, 230), (0, 230), (0, 206)]), b, dict(edge=2, shade=0.12))]
    for r in range(4):
        for c in range(13):
            x = 26 + c * 15.4 - r * 3
            parts.append((KL.R(x, 142 + r * 15, x + 12, 153 + r * 15), (92, 70, 54), dict(kind="gladki", rough=0.5, cien=0.25)))
    return KL.sklej(250, 230, parts, seed)


@KL.klocek
def szpula(d=90, seed=825):
    """Taśma z programem: szpula z żółtym środkiem."""
    parts = [(KL.E(d / 2, d / 2, d / 2 - 1, d / 2 - 1), (62, 56, 60), dict(edge=1)), (KL.E(d / 2, d / 2, d * 0.3, d * 0.3), (222, 180, 84), dict(edge=1)), (KL.E(d / 2, d / 2, d * 0.09, d * 0.09), (62, 56, 60))]
    for i in range(3):
        a = i * 2.094
        parts.append((KL.E(d / 2 + math.cos(a) * d * 0.19, d / 2 + math.sin(a) * d * 0.19, d * 0.06, d * 0.06), (62, 56, 60)))
    return KL.sklej(d, d, parts, seed)


@KL.klocek
def paczka(otwarta=False, seed=827):
    """Paczka THE FIX (arkusz 190 × 130)."""
    im = KL.sklej(190, 130, ([(KL.R(8, 0, 182, 14), (120, 92, 62), dict(edge=1))] if otwarta else []) + [(KL.R(0, 10, 190, 130), (192, 150, 98), dict(edge=2, shade=0.14)), (KL.R(84, 10, 106, 130), (226, 204, 150), dict(kind="gladki", edge=1)),
                                                                                                           (KL.R(16, 36, 174, 112), R.KREM, dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (95, 60), "THE FIX", 32, (176, 44, 40), waga=900)
        KL.napis(d, (95, 92), "FROM: MICROSOFT", 16, R.TUSZ, waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, linie, drzwi=0.0, dzwonek=0.0):
    W.okno(st, OKNO, KL.okno(230, 180, (220, 200, 160), szpr=(3, 1), seed=829), KL.widok(420, 260, "deby", "dzien", seed=831))
    W.drzwi(st, DRZWI, KL.drzwi(156, 336, (92, 122, 110), styl="plyciny", seed=833), KL.widok(330, 380, "deby", "dzien", seed=835), drzwi)
    W.sciana(st, _sciana())
    W.deko(st, "narzędzia", narzedzia(), 480, 190, w=300, napisy=False)
    W.podloga(st, KL.podloga(2400, 170, "beton", (150, 138, 122), seed=837))
    W.lampa(st, t, 640, KL.lampa("kula", (252, 232, 170), seed=839), h=130, y=-20, alpha=0.36, w_swiatla=560)
    W.mebel(st, t, "karton 1", "w77_k1", (KL.karton(150, 110, seed=841), {}), 1080, 112, rzad="przy_scianie")
    W.mebel(st, t, "karton 2", "w77_k2", (KL.karton(120, 86, seed=842), {}), 1070, 84, rzad="przy_scianie", y=W.STOPY - 110)
    W.mebel(st, t, "stół", "w77_stol", KL.stol(700, 170, blat=(196, 152, 100), nogi=(120, 86, 58), seed=843), 640, 154, rzad="przod")
    x, y = X_KOMP, BLAT - 2 * abs(math.sin(t * 40)) * dzwonek
    u = W.K.uk(st, t)
    u.put("komputer", KL.spr("komputer 1977", komputer77()), x, y, W.P_PRZOD + 0.002, "rzecz", h=184, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.4))
    k = 184 / 230
    st.put(KL.spr("ekran " + "|".join(linie), W.ekran_crt(tuple(linie), 272, 200, kursor=int(t * 2.4) % 2 == 0, rozmiar=44), rim=0), x + (114 - 125) * k, y + (62 - 230) * k, W.P_PRZOD + 0.003,
           w=136 * k, anchor=(0.5, 0.5), shadow=None)
    st.put(W.J.glow(), x - 9, y - 134, W.P_PRZOD + 0.004, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.2, shadow=None, tint=(0.5, 1.0, 0.6))
    W.rampa(st)


@KL.klocek
def narzedzia(seed=845):
    """Deska z narzędziami (arkusz 300 × 130)."""
    s, d = (150, 154, 160), (176, 92, 60)
    return KL.sklej(300, 130, [(KL.R(0, 0, 300, 130), (140, 100, 66), dict(edge=2)), (KL.R(30, 20, 40, 70), s), (KL.R(24, 66, 46, 116), d, dict(edge=1)), (KL.L([(90, 26), (70, 110)], 10), s, dict(edge=1)),
                               (KL.L([(74, 26), (96, 110)], 10), d, dict(edge=1)), (KL.R(130, 18, 142, 112), d, dict(edge=1)), (KL.R(114, 18, 160, 38), s, dict(edge=1)), (KL.E(204, 40, 18, 18), s, dict(edge=1)),
                               (KL.E(204, 40, 8, 8), (140, 100, 66)), (KL.R(198, 54, 210, 114), s, dict(edge=1)), (KL.P([(240, 24), (284, 24), (284, 60), (240, 44)]), s, dict(edge=1)), (KL.R(252, 60, 266, 112), d, dict(edge=1))], seed)


def s_bas_fix(st, w, t, T):
    """PP: Jobs wstukuje działanie; na „basic” na ekranie 5 / 2 =; na „decimals” ekran odpowiada 2 i komputer dzwoni; Jobs wali czołem w blat."""
    t_b, t_d = sl("bas_fix", "basic"), sl("bas_fix", "decimals")
    A.kadr(st, t, T, "PP", na=(640, 392), do=(660, 456), typ_do="Z", ruch_="przejazd", od=0.4, przez=t_b - 0.3, seed=29, wstrzas=[(t_d + 0.75, 8.0)], wejscie=(-100, 0, 0.9))
    n = min(3, int(max(0.0, t - t_b) / 0.16))
    lin = ["5 / 2 ="[:(1, 3, 5, 7)[n]]] if t >= t_b else ["READY"]
    if t >= t_d:
        lin.append("2")
    scena(st, w, t, lin, dzwonek=A.puls(t, t_d, 0.03, 0.35, 0.2))
    t_o = t_d + 0.32
    pada = A.okno(t, t_o + 0.18, t_o + 0.43)
    stuk = A.puls(t, t_d + 0.75, 0.02, 0.02, 0.12)
    kl = 3 * abs(math.sin(t * 16)) * (t < t_d - 0.1)
    if t < t_o:
        rece = dict(przod=(660, 546 - kl), tyl=(636, 542 + kl), flip=1)
    else:
        rece = dict(przod=30, tyl=24, flip=A.zwrot(t, t_o, 1, -1, 0.2))
    if t >= t_o:
        W.najazd(st, t, t_o + 0.05, (520, 462), W.P_LALKI, m=1.5, dl=0.35)
    K.lalka(st, t, "jobs77", "jobs77", X_J, y=W.STOPY + 76 * pada * pada, lean=4 - 42 * pada * pada + 5 * stuk, mina=[(0, "radosc"), (t_d + 0.05, "zdziwienie"), (t_o + 0.2, "zlosc")], kiwa=-3 * math.sin(t * 3) * (t < t_d), twarz_zakryta=pada > 0.2, **rece)  # czoło uderza w blat: twarz ma zniknąć za stołem
    if t >= t_d:
        for i in range(3):
            q = A.okno(t, t_d + 0.1 * i, t_d + 0.1 * i + 0.5)
            if 0 < q < 1:
                st.put(KL.spr("nuta", nuta()), X_KOMP + 70 + 26 * i + 30 * q, 400 - 70 * q, W.P_PRZOD + 0.006, h=30, anchor=(0.5, 0.5), alpha=1 - q * q, rot=10 * i - 10, shadow=None)
    if t >= t_d + 0.75:
        SW.iskry(st, t, t_d + 0.75, 392, 540, p=W.P_PRZOD + 0.006, seed=5)
    W.zawieszka_czas(st, t, "CALIFORNIA, 1977", t0=0.1, trwanie=2.0, x=330, y=70)
    W.swiatlo(st, w, t, extra=(1.06, 0.99, 0.88))


@KL.klocek
def nuta(seed=847):
    return KL.sklej(34, 44, [(KL.E(10, 35, 9, 7), (250, 214, 110), dict(edge=1)), (KL.R(16, 4, 20, 36), (250, 214, 110)), (KL.P([(16, 4), (32, 10), (32, 18), (18, 12)]), (250, 214, 110), dict(edge=1))], seed)


def s_bas_kupno(st, w, t, T):
    """Z: drzwi się uchylają i po stole wjeżdża paczka THE FIX, FROM: MICROSOFT; na „Microsoft” Jobs otwiera ją i wyjmuje taśmę; na „older”
    zjeżdżają metki SINCE 1975 (większa) i SINCE 1976; na ekranie 2 zmienia się w 2.5."""
    t_m, t_o = sl("bas_kupno", "Microsoft"), sl("bas_kupno", "older")
    t_25 = min(T - 0.9, t_o + 1.0)
    A.kadr(st, t, T, "PB", na=(520, 470), do=(588, 452), typ_do="Z", ruch_="przejazd", od=0.2, przez=t_o, seed=31, wejscie=(-90, 0, 0.7))
    scena(st, w, t, ["5 / 2 =", "2.5" if t >= t_25 else "2"], drzwi=0.8 * A.gladko(A.okno(t, 0.0, 0.3)), dzwonek=0.5 * A.puls(t, t_25, 0.03, 0.3, 0.2))
    otw = t >= t_m
    px = 40 + 392 * (1 - (1 - A.okno(t, 0.0, 0.75)) ** 3)
    wst = A.gladko(A.okno(t, 0.35, 0.8))
    W.rzecz(st, t, "paczka", paczka(otw), px, BLAT + 1, 118, W.P_PRZOD + 0.005, anchor=(0.5, 1.0), rot=1.5 * A.puls(t, 0.7, 0.05, 0.05, 0.2))
    if otw:  # wieko odskakuje
        x, y, r = R.lot(t, t_m, 0.7, (px, BLAT - 118), (px - 190, 700), 90, -260)
        st.put(KL.spr("wieko", KL.sklej(180, 26, [(KL.R(0, 0, 180, 26), (178, 136, 88), dict(edge=2))], 849)), x, y, W.P_PRZOD + 0.006, w=150, anchor=(0.5, 0.5), rot=r, shadow=(3, 5, 5, 0.35))
    wyj = (px + 24, BLAT - 112)
    t_w = t_m + 0.55
    trzyma = t >= t_w
    q = A.gladko(A.okno(t, t_w, t_w + 0.45))
    if not trzyma:
        przod = A.siega(wyj, t, t_m - 0.35, t_w, kat0=26)
    else:
        przod = lambda szk: tuple(a + (b - a) * q for a, b in zip(wyj, szk["punkt"](250, 200)))  # noqa: E731
    jobs = K.lalka(st, t, "jobs77", "jobs77", X_J, flip=-1, y=W.STOPY + 34 * (1 - wst), lean=-20 * (1 - wst), twarz_zakryta=wst < 0.98, przod=przod, tyl=24, mina=[(0, "zlosc"), (0.5, "zdziwienie"), (t_w, "radosc")], kiwa=4 * math.sin(t * 3) * q)
    if trzyma:
        W.w_dloni(st, t, "taśma", szpula(), jobs, (0.5, 0.75), 52, rot=40 * t, napis=False)
    for i, (txt, x, y, h, dt) in enumerate((("SINCE 1975", px - 34, 404, 46, 0.0), ("SINCE 1976", X_KOMP - 8, 352, 32, 0.4))):
        k = SW.pr(t, t_o + dt, t_o + dt + 0.4)
        SW.zawies(st, KL.spr("metka " + txt, R.tabliczka(txt, h=70, kolor=(222, 236, 226) if i == 0 else (250, 226, 196))), x, y, W.P_TEKST, k, t, 71 + i, f"metka {txt}", drop=420, sway=1.2, h=h, shadow=(4, 6, 6, 0.4), blur=0)
    W.swiatlo(st, w, t, extra=(1.06, 0.99, 0.88))
