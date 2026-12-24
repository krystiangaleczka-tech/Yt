"""Miejsce: gabinet Gatesa w Microsofcie, 1981.

Morska zieleń, żaluzje, stosy pudełek po pizzy, biurko zawalone wydrukami; z prawej rząd małych biurek, zza których wyskakują ludzie.
Ujęcia: sea_pokaz, sea_potrzeba, sea_ludzie.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "microsoft81"
MOR = (104, 158, 148)
OKNO = (330, 150, 610, 360)
DRZWI = (40, 268, 190, 598)
BLAT = 566
X_G, Y_SIED = 812, 604  # krzesło Gatesa; od „weird” odsunięte o ODS px
ODS = 46


@KL.klocek
def pizza(n=5, seed=921):
    """Stos pudełek po pizzy (arkusz 170 × 24n + 20)."""
    import random
    r = random.Random(seed)
    parts = []
    for i in range(n):
        x, y = r.uniform(0, 18), 20 + 24 * i
        parts.append((KL.R(x, y, x + 146, y + 23), KL.sh((206, 172, 122), r.uniform(0.86, 1.08)), dict(edge=2, shade=0.15)))
        parts.append((KL.R(x + 50, y + 7, x + 96, y + 16), (188, 60, 48), dict(kind="gladki", cien=0.2)))
    return KL.sklej(170, 24 * n + 22, parts, seed)


@KL.klocek
def fotel_g(seed=923):
    """Krzesło biurowe Gatesa z boku, oparcie z prawej (arkusz 150 × 230)."""
    k = (66, 92, 88)
    return KL.sklej(150, 230, [(KL.R(70, 130, 80, 200), (130, 134, 140), dict(edge=1)), (KL.P([(20, 206), (74, 190), (130, 206), (130, 216), (20, 216)]), (90, 94, 100), dict(edge=1)),
                               (KL.E(28, 220, 9, 9), (40, 40, 44)), (KL.E(122, 220, 9, 9), (40, 40, 44)), (KL.P([(108, 8), (136, 2), (146, 112), (122, 124)]), k, dict(edge=2, shade=0.2)),
                               (KL.R(18, 112, 134, 134), KL.sh(k, 1.1), dict(edge=2))], seed)


def scena(st, w, t, otw=0.0, x_g=X_G, ludzie=False):
    W.okno(st, OKNO, KL.okno(280, 210, (196, 212, 204), szpr=(1, 1), zaluzja=(222, 226, 210), seed=925), KL.widok(460, 300, "deby", "deszcz", seed=927))
    W.drzwi(st, DRZWI, KL.drzwi(150, 330, (74, 96, 92), styl="szyba", seed=929), KL.sciana(280, 380, (150, 178, 168), seed=930), otw)
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, MOR, wzor="panele", wzor_kolor=(92, 144, 136), cokol=(570, (52, 76, 72)), gzyms=(-20, (72, 112, 106)), otwory=[("okno", OKNO), ("drzwi", DRZWI)],
                           opaska=(206, 220, 210), x0=W.SC_X0, y0=W.SC_Y0, seed=931))
    W.deko(st, "wykres", KL.tablica(190, 130, rodzaj="biala", notatki=[("A COMPUTER", 0.5, 0.26, 20, (44, 76, 68)), ("ON EVERY", 0.5, 0.52, 20, (44, 76, 68)), ("DESK", 0.5, 0.78, 20, (44, 76, 68))], seed=933), 760, 150, h=136)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (92, 108, 100), seed=935))
    W.lampa(st, t, 640, KL.lampa("jarzeniowka", (190, 204, 198), seed=937), h=46, y=-10, alpha=0.2, swiatlo_=(0.86, 1.0, 0.95), w_swiatla=620)
    W.mebel(st, t, "pizza 1", "ms_p1", (pizza(7), {}), 268, 172, rzad="przy_scianie")
    W.mebel(st, t, "pizza 2", "ms_p2", (pizza(4, seed=922), {}), 640, 108, rzad="przy_scianie")
    if ludzie:
        for i, x in enumerate((968, 1090, 1212)):
            W.mebel(st, t, f"biurko {i}", f"ms_b{i}", R.cokol(118, 130, (84, 112, 108), (190, 200, 184), seed=939 + i), x, 124, rzad="lalki", glebia=-1.0, y=W.STOPY - 6)
    else:
        W.mebel(st, t, "pizza 3", "ms_p3", (pizza(9, seed=924), {}), 1120, 226, rzad="przy_scianie")
        W.deko(st, "półka", KL.regal(200, 300, drewno=(86, 96, 88), polki=3, seed=941)[0], 1010, 300, h=300, p=W.P.wzgorza - 0.004, napisy=False)
    W.mebel(st, t, "krzesło", "ms_krz", (fotel_g(), {}), x_g + 4, 210, rzad="lalki", glebia=-0.6)
    W.mebel(st, t, "biurko", "ms_biurko", KL.biurko(460, 180, drewno=(150, 118, 82), styl="szuflady", blat=(182, 146, 102), seed=943), 640, 150, rzad="przod")
    W.rampa(st)


def gates(st, t, x=X_G, **kw):
    kw.setdefault("tyl", 40)
    return K.lalka(st, t, "gates81", "gates81", x, y=W.y_siedzi("gates81", 312, Y_SIED), siedzi=True, nogi=W.STOPY, flip=-1, **kw)


@KL.klocek
def plachta(w=130, h=140, seed=945):
    return KL.sklej(w, h, [(KL.P([(26, 8), (w - 26, 6), (w - 14, 60), (w - 2, h - 4), (w * 0.72, h - 10), (w * 0.5, h - 2), (w * 0.28, h - 10), (2, h - 3), (14, 60)]), (176, 62, 50), dict(edge=2, shade=0.25)),
                           (KL.P([(44, 14), (54, 14), (46, h - 18), (36, h - 18)]), (198, 84, 66), dict(edge=1, cien=0.2)), (KL.P([(84, 14), (92, 14), (100, h - 18), (88, h - 18)]), (198, 84, 66), dict(edge=1, cien=0.2))], seed)


def s_sea_pokaz(st, w, t, T):
    """PP: Jobs wchodzi z komputerem pod płachtą; na „charm” ściąga płachtę jak magik i sypie się konfetti; na „weird” Gates odsuwa się
    z krzesłem o krok."""
    t_c, t_w = sl("sea_pokaz", "charm"), sl("sea_pokaz", "weird")
    x_g = X_G + ODS * A.ruch(A.okno(t, t_w, t_w + 0.45), 0.0, 0.08)
    A.kadr(st, t, T, "PP", na=(600, 392), do=(690, 432), typ_do="PB", ruch_="przejazd", od=t_c - 0.2, przez=1.6, seed=35, wejscie=(-70, 0, 0.7))
    scena(st, w, t, otw=1.0 - A.gladko(A.okno(t, 0.3, 0.9)), x_g=x_g)
    t_po = max(0.55, t_c - 0.35)
    mx, my = 566, BLAT + 1
    ch = A.chod(t, (-0.35, 300), (t_po, 474), (t_w + 0.3, 474), (max(t_w + 1.0, T - 0.6), 640), krok=7, pochyl=3)
    zd = A.okno(t, t_c, t_c + 0.4)
    szk = K.lalka(st, t, "jobs83", "jobs83", flip=1, mina=[(0, "neutral"), (t_c, "radosc")], tyl=30 + 90 * A.gladko(zd),
                  przod=(lambda s: (s["x"] + 92, s["yy"] - 172)) if t < t_c else A.siega(lambda s: s["punkt"](236, 90), t, t_c - 0.02, t_c + 0.32, t_w + 0.2, t_w + 0.7, kat0=80), kiwa=5 * math.sin(t * 6) * (t > t_c + 0.4), **ch)
    q = A.gladko(A.okno(t, t_po - 0.25, t_po))
    x = (ch["x"] + 92) * (1 - q) + mx * q
    y = (708 - 140) * (1 - q) + my * q
    W.rzecz(st, t, "Mac", R.mac("jasny"), x, y, 91, W.P_PRZOD + 0.004, anchor=(0.5, 1.0))
    if t < t_c:
        st.put(KL.spr("płachta", plachta()), x, y + 3, W.P_PRZOD + 0.005, h=110, anchor=(0.5, 1.0), shadow=(3, 5, 6, 0.4))
    else:
        hx, hy = szk["przod"]["dlon"]
        zrz = A.okno(t, t_w + 0.1, t_w + 0.7)  # rzuca płachtę za siebie
        if zrz > 0:
            hx, hy, _ = R.lot(t, t_w + 0.1, 0.6, (474 + 40, 420), (250, 800), 170)
        st.put(KL.spr("płachta", plachta()), hx, hy, W.P_PRZOD + 0.006, h=130, anchor=(0.5, 0.05), rot=-46 + 26 * math.sin(t * 7) * math.exp(-(t - t_c)), shadow=(3, 5, 6, 0.4), sy=0.9)
    gates(st, t, x_g, mina=[(0, "neutral"), (t_c, "zdziwienie"), (t_c + 0.9, "neutral"), (t_w, "strach")], lean=6 * math.sin(t * 2.5) * (t < t_w) + 7 * A.puls(t, t_w, 0.12, 0.8, 0.5), przod=44, kiwa=-6 * A.puls(t, t_w, 0.1, 1, 0.4))
    R.konfetti(st, t, t_c + 0.05, mx, my - 100, W.P_PRZOD + 0.01, n=34, seed=2)
    W.swiatlo(st, w, t, extra=(0.98, 1.02, 0.98))


def s_sea_potrzeba(st, w, t, T):
    """Z: na „pitch” Jobs podsuwa Gatesowi czerwony kubek; na „don't” zabiera mu go sprzed nosa; na „might” podsuwa znowu; Gates sięga
    i nie wie, czy wolno."""
    t_p, t_d, t_m = sl("sea_potrzeba", "pitch"), sl("sea_potrzeba", "don't"), sl("sea_potrzeba", "might")
    A.kadr(st, t, T, "PB", na=(690, 432), do=(752, 450), typ_do="Z", ruch_="przejazd", od=0.0, przez=t_d, seed=37, wejscie=(80, 0, 0.9))
    scena(st, w, t, x_g=X_G + ODS)
    W.rzecz(st, t, "Mac", R.mac("jasny"), 566, BLAT + 1, 98, W.P_PRZOD + 0.004, anchor=(0.5, 1.0))
    k = A.ruch(A.okno(t, t_p, t_p + 0.4), 0.05, 0.05) - A.ruch(A.okno(t, t_d, t_d + 0.22), 0.05, 0.05) + 0.92 * A.ruch(A.okno(t, t_m, t_m + 0.6), 0.05, 0.05)
    cel = lambda s: (s["x"] + 62 + 56 * k, 486 - 8 * k)  # noqa: E731
    j = K.lalka(st, t, "jobs83", "jobs83", 646, flip=1, lean=5 + 5 * k, przod=cel, tyl=lambda s: s["punkt"](186, 372), mina=[(0, "radosc"), (t_d, "neutral"), (t_m, "radosc")],
                mowi=[(t_d, t_m - 0.2), (t_m, T - 0.5)])
    p, pl = R.kubek_w_dloni(st, t, "kubek", j, "nisko", h=34)
    R.nitka_pts(st, [p, (p[0] + 4, p[1] + 26), (p[0] - 16, 553), (p[0] - 44, 561), (p[0] - 80, 563), (640, 566), (634, 600), (630, 700)], pl + 0.0005 + 0.03, gr=3)
    s1, s2, s3 = t_p + 0.45, t_d + 0.1, t_m + 0.75
    if t < s2:
        reka = A.siega((790, 486), t, s1, s1 + 0.5, s2 - 0.05, s2 + 0.35, kat0=40)
    else:
        reka = A.siega((790 + 9 * math.sin(t * 8), 492), t, s3, s3 + 0.5, kat0=40)
    gates(st, t, X_G + ODS, przod=reka, lean=5 * math.sin(t * 2.4) - 4 * (s1 < t < s2), mina=[(0, "neutral"), (s1, "radosc"), (s2, "zdziwienie"), (s3, "strach")], kiwa=-5 * k)
    W.swiatlo(st, w, t, extra=(0.98, 1.02, 0.98))


def s_sea_ludzie(st, w, t, T):
    """PŚ, odjazd: na „yes” Gates łapie kubek i nitka się napina; na „people” zza biurek wyskakują ludzie Microsoftu, każdy z komputerem;
    na „Jobs” Jobs się ogląda: za nim stoi jeden człowiek i macha."""
    t_y, t_p, t_j = sl("sea_ludzie", "yes"), sl("sea_ludzie", "people"), sl("sea_ludzie", "Jobs")
    A.kadr(st, t, T, "PB", na=(700, 446), do=(690, 384), typ_do="PP", ruch_="przejazd", od=t_y + 0.3, przez=t_p - t_y + 0.4, seed=39, wstrzas=[(t_y + 0.1, 3.0)], wejscie=(-90, 0, 0.9))
    scena(st, w, t, x_g=X_G + ODS, ludzie=True)
    W.rzecz(st, t, "Mac", R.mac("jasny"), 566, BLAT + 1, 98, W.P_PRZOD + 0.004, anchor=(0.5, 1.0))
    ma = t >= t_y + 0.1
    cofa = A.gladko(A.okno(t, t_y + 0.1, t_y + 0.6))
    j = K.lalka(st, t, "jobs83", "jobs83", 646 - 176 * A.gladko(A.okno(t, t_y + 0.2, t_y + 1.1)), flip=A.zwrot(t, t_j, 1, -1, 0.25), lean=8 * (1 - cofa),
                przod=(lambda s: (s["x"] + 116 - 40 * cofa, 480)) if t < t_j else (lambda s: s["punkt"](214, 330)), tyl=20, hop=5 if t_y + 0.2 < t < t_y + 1.1 else 0, mina=[(0, "radosc"), (t_p + 0.3, "zdziwienie"), (t_j + 0.25, "neutral")])
    kub = (770, 478)
    g = gates(st, t, X_G + ODS, przod=A.siega(kub if not ma else (lambda s: s["punkt"](216, 160)), t, 0.0 if not ma else t_y + 0.1, t_y + 0.1 if not ma else t_y + 0.5, kat0=50 if not ma else 78),
              mina=[(0, "neutral"), (t_y + 0.1, "radosc")], lean=5 * math.sin(t * 2.6))
    if not ma:
        p, pl = R.kubek_w_dloni(st, t, "kubek", j, "nisko", h=34)
    else:
        p, pl = R.kubek_w_dloni(st, t, "kubek", g, "usta" if t > t_y + 0.45 else "nisko", h=34)
    p2 = R.kubek_w_dloni(st, t, "kubek Jobsa", j, "nisko", h=34)[0] if ma else (640, 700)
    R.nitka(st, p, p2, W.P_LALKI + 0.012, zwis=60 * (1 - cofa) if ma else 20, drg=6 * A.puls(t, t_y + 0.4, 0.05, 0.1, 0.8), t=t, gr=3.4)
    for i, (key, x, h) in enumerate((("ms1", 962, 300), ("ms2", 1026, 288), ("ms4", 1090, 304), ("ms3", 1154, 308), ("klient3", 1218, 296), ("inz_next", 1282, 300))):
        q = A.ruch(A.okno(t, t_p + 0.16 * i, t_p + 0.16 * i + 0.3), 0.0, 0.08)
        if q <= 0.01:
            continue
        s = K.lalka(st, t, f"ms {key}", key, x, h=h, rzad="przy_scianie", glebia=0.2 * i, flip=-1, sink=1 - min(1, q), lift=max(0, q - 1) * 120, mina="radosc", twarz_zakryta=q < 0.97, przod=lambda s: s["punkt"](206, 320), tyl=30)
        W.w_dloni(st, t, f"Mac {i}", R.mac("jasny"), s, (0.5, 0.7), 62)
    K.lalka(st, t, "jeden z Apple", "apple4", h=300, rzad="przy_scianie", glebia=0.4, flip=1, **A.chod(t, (0.15, -60), (max(1.2, t_p - 0.1), 262), krok=6), mina=[(0, "neutral"), (t_j, "radosc")], przod=lambda s: s["punkt"](236 + 18 * math.sin(t * 9), 120) if t > t_j - 0.1 else s["punkt"](196, 380), tyl=8)
    W.swiatlo(st, w, t, extra=(0.98, 1.02, 0.98))
