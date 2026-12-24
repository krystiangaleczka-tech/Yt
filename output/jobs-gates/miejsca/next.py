"""Miejsce: hol firmy NeXT, 1986 (i 1993 po ciemku).

Biel, czerń, szklane schody na piętro, wielki zegar, mała ławka, roślina. Ujęcia: next_prosba, next_hol, next_koniec.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "next"
DRZWI_G = (1010, 120, 1120, 316)  # drzwi na piętrze
WEJ = (60, 268, 210, 598)
ZEG = (560, 176)
KUB = (824, 420)
X_COK, X_LAW = 640, 372


@KL.klocek
def schody(seed=2101):
    """Szklane schody w prawo do góry i pomost (arkusz 560 × 320)."""
    szk, cz = (196, 220, 226), (50, 50, 56)
    parts = [(KL.L([(24, 312), (322, 28)], 9), cz), (KL.R(306, 6, 560, 24), (236, 236, 234), dict(edge=2)), (KL.R(306, 22, 560, 32), cz)]
    for i in range(9):
        parts.append((KL.R(20 + i * 33, 284 - i * 31, 84 + i * 33, 295 - i * 31), szk, dict(kind="gladki", edge=1, cien=0.4)))
    return KL.sklej(560, 320, parts, seed)


@KL.klocek
def okrag_logo(seed=2103):
    im = KL.sklej(200, 70, [(KL.R(0, 0, 200, 70), (44, 44, 50), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (100, 36), "NeXT", 46, (250, 250, 246), waga=900))


@KL.klocek
def cma(seed=2105):
    s = (170, 158, 144)
    return KL.sklej(60, 44, [(KL.P([(28, 20), (4, 4), (2, 26), (20, 36)]), s, dict(edge=1)), (KL.P([(32, 20), (56, 4), (58, 26), (40, 36)]), s, dict(edge=1)), (KL.E(30, 24, 4, 14), (110, 98, 88), dict(edge=1))], seed)


@KL.klocek
def plandeka(w=220, h=170, seed=2107):
    k = (112, 116, 128)
    return KL.sklej(w, h, [(KL.P([(26, 6), (w - 26, 4), (w - 4, h - 8), (w * 0.7, h - 2), (w * 0.45, h - 12), (w * 0.2, h - 1), (3, h - 10)]), k, dict(edge=2, shade=0.25)), (KL.L([(60, 10), (44, h - 10)], 4), KL.sh(k, 0.8)), (KL.L([(w - 64, 10), (w - 50, h - 8)], 4), KL.sh(k, 0.8))], seed)


@KL.klocek
def donica(seed=2133):
    return KL.sklej(80, 74, [(KL.P([(8, 14), (72, 14), (62, 73), (18, 73)]), (60, 60, 66), dict(edge=2)), (KL.R(2, 0, 78, 18), (76, 76, 84), dict(edge=1))], seed)


@KL.klocek
def lisc(seed=2135):
    k = (70, 140, 86)
    return KL.sklej(90, 44, [(KL.P([(1, 30), (22, 8), (54, 2), (89, 14), (64, 34), (30, 42)]), k, dict(edge=1, shade=0.2)), (KL.L([(3, 30), (84, 15)], 2.4), KL.sh(k, 0.72), dict(kind="gladki", cien=0))], seed)


def roslina_rosnie(st, t, x, y, wys):
    """Roślina w donicy: łodyga i liście parami, tym więcej, im wyższa."""
    W.rzecz(st, t, "donica", donica(), x, y, 72, W.P_LALKI - 0.003)
    dno = y - 66
    H = max(20, wys - 66)
    pts = [(x + 9 * math.sin(i * 0.42 + t * 1.6) * i / 20, dno - H * i / 20) for i in range(21)]
    st.line(pts, W.P_LALKI - 0.0042, width=7, color=(58, 110, 66))
    n = int(H // 40) + 1
    for i in range(n):
        v = min(1.0, (i + 0.6) * 40 / H)
        px, py = pts[int(round(20 * v))]
        for s_ in (-1, 1):
            st.put(KL.spr("liść holu", lisc()), px, py, W.P_LALKI - 0.0041 + 0.00001 * i, h=30 * min(1.0, 0.5 + (H - i * 40) / 160), anchor=(0.03, 0.7), sx=s_, rot=-s_ * (18 + 8 * math.sin(t * 3 + i)), shadow=(2, 4, 4, 0.3))


def scena(st, w, t, gora=0.0, wejscie=0.0, godz=(10.2, 0.0), kubek=True, zegar=True, ciemno=False):
    kol = (238, 238, 236) if not ciemno else (150, 156, 176)
    W.drzwi(st, DRZWI_G, KL.drzwi(150, 270, (60, 60, 66), styl="szyba", seed=2109), KL.sciana(300, 380, (210, 212, 214), wzor="gladka", seed=2111), gora)
    W.drzwi(st, WEJ, KL.drzwi(150, 330, (60, 60, 66), styl="szyba", seed=2113), KL.widok(300, 380, "parking", "dzien" if not ciemno else "noc", seed=2115), wejscie)
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, kol, wzor="kafle", wzor_kolor=KL.sh(kol, 0.94), cokol=(576, (50, 50, 56)), otwory=[("drzwi", DRZWI_G), ("drzwi", WEJ)], opaska=(96, 98, 106), x0=W.SC_X0, y0=W.SC_Y0, seed=2117))
    W.deko(st, "NeXT", okrag_logo(), 330, 130, h=64, napisy=False)
    W.podloga(st, KL.podloga(2400, 170, "szachownica", (232, 232, 230) if not ciemno else (130, 134, 150), kolor2=(70, 70, 78), seed=2119))
    st.put(KL.spr("schody", schody()), 720, 604, W.P_SC + 0.012, w=560, anchor=(0.0, 1.0), shadow=(4, 6, 7, 0.3))
    if zegar:
        W.deko(st, "zegar holu", KL.zegar_tarcza(170, obudowa=(50, 50, 56), tarcza=(250, 250, 246), seed=2121), ZEG[0], ZEG[1] - 78, h=156, p=W.P_SC + 0.004, napisy=False)
        R.wskazowki(st, ZEG[0], ZEG[1], 64, W.P_SC + 0.006, *godz)
    if kubek:
        R.kubek_stoi(st, t, "kubek na ścianie", KUB[0], KUB[1] + 44, W.P_SC + 0.02, h=40)
        st.put(KL.spr("półeczka", KL.sklej(70, 12, [(KL.R(0, 0, 70, 12), (50, 50, 56), dict(edge=1))], 2123)), KUB[0], KUB[1] + 44, W.P_SC + 0.019, w=62, anchor=(0.5, 0.0), shadow=(2, 3, 4, 0.35))
        R.nitka_pts(st, [(KUB[0] + 6, KUB[1] + 26), (KUB[0] + 40, KUB[1] + 60), (KUB[0] + 60, KUB[1] - 60), (KUB[0] + 74, 280), (KUB[0] + 90, -60)], W.P_SC + 0.021)
    W.rampa(st)


def s_next_prosba(st, w, t, T):
    """PP: Jobs ustawia czarną kostkę na cokole; na „cube” odchodzi krok i przesuwa ją o milimetr; na „Gates” zerka na kubek; na
    „programs” otwiera klapkę: w środku pusto i wylatuje ćma."""
    t_c, t_g, t_p = sl("next_prosba", "cube"), sl("next_prosba", "Gates"), sl("next_prosba", "programs")
    A.kadr(st, t, T, "PP", na=(600, 384), do=(668, 420), typ_do="Z", ruch_="przejazd", od=t_c - 0.4, przez=1.0, seed=87, wejscie=(-90, 0, 1.0))
    scena(st, w, t, godz=(10.0, 0.0))
    W.mebel(st, t, "cokół", "nx_cokol", R.cokol(170, 150, (244, 244, 242), (214, 216, 218), seed=2125), X_COK, 150, rzad="lalki", glebia=0.5)
    ust = A.gladko(A.okno(t, -0.2, 0.55))
    mm = 5 * A.puls(t, t_c + 0.55, 0.12, 0.12, 0.12) * math.sin((t - t_c) * 26)
    kl = t >= t_p
    xk, yk = X_COK + mm, 560 - 26 * (1 - ust)
    W.rzecz(st, t, "kostka", R.kostka(klapka=kl), xk, yk, 112, W.P_LALKI + 0.004, rot=2 * (1 - ust) * math.sin(t * 9))
    st.put(W.J.glow(), X_COK, 500, W.P_LALKI + 0.001, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.16, shadow=None)
    ch = A.chod(t, (-0.3, 508), (0.7, 512), (t_c, 512), (t_c + 0.35, 470), (t_c + 0.55, 508), (t_c + 0.95, 508), krok=6, pochyl=2)
    if t < 0.7:
        prz, ty = (lambda s: (X_COK - 40, yk - 40)), (lambda s: (X_COK - 60, yk - 22))
    elif t_c + 0.4 < t < t_c + 1.0:
        prz, ty = (lambda s: (X_COK - 52 + mm, yk - 60)), 16
    elif t > t_p - 0.4:
        prz, ty = A.siega((X_COK - 44, yk - 84), t, t_p - 0.4, t_p, kat0=20), 14
    else:
        prz, ty = 20, 14
    zer = t_g - 0.1 < t < t_p - 0.3
    K.lalka(st, t, "jobs90", "jobs90", flip=1, przod=prz, tyl=ty, mina=[(0, "neutral"), (t_c + 1.0, "radosc"), (t_g, "zdziwienie"), (t_p + 0.15, "zdziwienie")], kiwa=-7 * zer, **ch)
    if t > t_g - 0.1:
        st.put(W.J.glow(), KUB[0], KUB[1] + 20, W.P_SC + 0.022, w=200, anchor=(0.5, 0.5), mode="add", alpha=0.45 * A.okno(t, t_g - 0.1, t_g + 0.1), shadow=None, tint=(1.0, 0.7, 0.6))
    if kl:
        d = t - t_p
        st.put(KL.spr("ćma", cma()), X_COK + 16 + 60 * d + 26 * math.sin(d * 7), yk - 60 - 92 * d + 14 * math.sin(d * 11), W.P_LALKI + 0.012, h=26, anchor=(0.5, 0.5), rot=20 * math.sin(d * 8), sx=0.35 + 0.65 * abs(math.sin(d * 24)), shadow=(2, 4, 4, 0.3))
        for i in range(3):
            st.put(W.J.glow(), X_COK - 10 + 20 * i, yk - 30 - 40 * d, W.P_LALKI + 0.011, w=30 + 20 * d, anchor=(0.5, 0.5), alpha=0.25 * max(0, 1 - d), shadow=None, tint=(0.7, 0.66, 0.6))
    W.zawieszka_czas(st, t, "NeXT, 1986", t0=0.1, trwanie=2.2, x=330, y=70)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.0))


def s_next_hol(st, w, t, T):
    """PO: Gates wchodzi do holu i siada na małej ławce; na „lobby” drzwi na górę się zamykają; od „hour” wskazówki biegną w kółko,
    Gates kołysze się coraz szybciej, a roślina obok niego rośnie do sufitu."""
    t_l, t_h = sl("next_hol", "lobby"), sl("next_hol", "hour")
    A.kadr(st, t, T, "PS", na=(430, 410), do=(600, 372), typ_do="PO", ruch_="odjazd", seed=89)
    bieg = max(0.0, t - (t_h - 0.35))
    gora = 1 - A.gladko(A.okno(t, t_l - 0.1, t_l + 0.2))
    scena(st, w, t, gora=0.85 * gora, wejscie=0.9 * (1 - A.gladko(A.okno(t, 0.5, 1.0))), godz=(10.0 + 0.25 * bieg ** 1.2 * 12 / 3, 60 * 1.1 * bieg ** 1.3))
    W.mebel(st, t, "cokół", "nx_cokol", R.cokol(170, 150, (244, 244, 242), (214, 216, 218), seed=2125), X_COK + 60, 150, rzad="przy_scianie")
    W.rzecz(st, t, "kostka", R.kostka(), X_COK + 60, 542, 100, W.P.wzgorza + 0.02)
    W.rzecz(st, t, "ławka", R.lawka(150, 70, (70, 70, 76)), X_LAW, 706, 70, W.P_LALKI - 0.003)
    # roślina rośnie
    ros = 150 + 430 * A.gladko(A.okno(t, t_h - 0.3, T - 0.1))
    roslina_rosnie(st, t, X_LAW + 104, 706, ros)
    t_s = 0.95
    if t < t_s:
        ch = A.chod(t, (-0.35, 150), (t_s, X_LAW), krok=8, pochyl=3)
        K.lalka(st, t, "gates81", "gates95", flip=1, przod=20, tyl=14, mina="radosc", **ch)
    else:
        sz = 2.4 + 2.6 * bieg
        am = 5 + 5 * min(1, bieg)
        ob = 0.5 - 0.5 * math.cos(bieg * 3)
        K.lalka(st, t, "gates81", "gates95", X_LAW, y=W.y_siedzi("gates95", 312, 640) - 26 * (1 - A.gladko(A.okno(t, t_s, t_s + 0.2))), siedzi=True, nogi=704, flip=1, przod=lambda s: s["punkt"](206, 392), tyl=lambda s: s["punkt"](180, 392), lean=am * math.sin(t * sz), kiwa=-6 * ob,
                mina=[(0, "radosc"), (t_l + 0.1, "zdziwienie"), (t_h + 0.2, "neutral"), (t_h + 0.9, "zlosc")])
    W.swiatlo(st, w, t, dim=1.0 - 0.07 * (0.5 - 0.5 * math.cos(bieg * 9)) * (bieg > 0))


def s_next_koniec(st, w, t, T):
    """PŚ: hol po ciemku, lampy gasną jedna po drugiej; na „company” robotnicy wynoszą cokół, a czarna kostka zostaje na podłodze pod
    plandeką; na „computers” Jobs siada na niej jak na stołku i podpiera głowę."""
    t_c, t_k = sl("next_koniec", "company"), sl("next_koniec", "computers")
    A.kadr(st, t, T, "PS", na=(640, 420), do=(620, 384), typ_do="PP", ruch_="odjazd", seed=91)
    scena(st, w, t, kubek=False, godz=(11.0, 8.0), ciemno=True)
    for i, x in enumerate((420, 640, 860)):
        on = t < 0.25 + 0.5 * i
        W.lampa(st, t, x, KL.lampa("kula", (250, 240, 214) if on else (110, 114, 130), seed=2129), h=120, y=-20, alpha=0.4 if on else 0.0, seed=2131 + i)
    XK = 600
    if t < t_k:
        W.rzecz(st, t, "kostka", R.kostka(), XK, 704, 104, W.P_LALKI + 0.001)
    q = A.gladko(A.okno(t, t_c + 0.25, t_c + 0.7))
    if q > 0:
        W.rzecz(st, t, "plandeka", plandeka(), XK, 708 - 90 * (1 - q), 116, W.P_LALKI + 0.002, alpha=min(1, q * 4), rot=5 * (1 - q))
    # robotnicy niosą cokół w prawo
    xr = 700 + 520 * A.gladko(A.okno(t, t_c - 0.55, t_c + 1.9))
    W.rzecz(st, t, "cokół niesiony", R.cokol(170, 150, (214, 218, 228), (190, 194, 204), seed=2125)[0], xr + 88, 612 - 4 * abs(math.sin(t * 7)), 140, W.P_LALKI + 0.004, rot=-4)
    for i, (key, dx, f) in enumerate((("robotnik", -20, 1), ("robotnik2", 196, 1))):
        K.lalka(st, t, key, key, xr + dx, flip=f if i == 0 else -1, przod=lambda s, i=i: (s["x"] + s["flip"] * 50, 573), tyl=lambda s: (s["x"] + s["flip"] * 48, 560), hop=6 * abs(math.sin(t * 7 + i)) if t_c - 0.55 < t < t_c + 1.9 else 0, lean=4 if i == 0 else -4, mina="neutral")
    # Jobs przychodzi z lewej i siada
    t_s = t_k + 0.25
    if t < t_s:
        ch = A.chod(t, (-0.2, 250), (t_s, XK - 2), krok=6, pochyl=3)
        K.lalka(st, t, "jobs90", "jobs90", flip=1, przod=12, tyl=10, mina="neutral", glebia=1.6, **ch)
    else:
        k = A.gladko(A.okno(t, t_s, t_s + 0.25))
        K.lalka(st, t, "jobs90", "jobs90", XK, y=W.y_siedzi("jobs90", 312, 598) - 24 * (1 - k), siedzi=True, nogi=706, flip=1, glebia=1.6, lean=7 * k, kiwa=9 * A.gladko(A.okno(t, t_s + 0.3, t_s + 0.8)), mina="neutral",
                przod=A.siega(lambda s: s["punkt"](186, 188), t, t_s + 0.25, t_s + 0.7, kat0=20), tyl=lambda s: s["punkt"](196, 392))
    st.put(KL.spr("snop z drzwi", KL.snop(300, 520, (200, 214, 255))), XK - 20, 60, W.P_LALKI + 0.01, h=660, anchor=(0.5, 0.0), mode="add", alpha=0.2 * A.okno(t, 1.2, 1.8), shadow=None)
    W.swiatlo(st, w, t, dim=0.96 - 0.09 * sum(t >= 0.25 + 0.5 * i for i in range(3)), extra=(0.92, 0.97, 1.1))
