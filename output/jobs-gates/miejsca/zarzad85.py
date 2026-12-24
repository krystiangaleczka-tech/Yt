"""Miejsce: sala zarządu Apple, 1985.

Burgund, orzech, mosiądz; długi stół, portret, wysokie okno, drzwi z prawej. Ujęcia: syb_winny, syb_glosowanie, pod_grozba, pod_podpis.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, SW, sl

MIEJSCE = "zarzad85"
BURG, ORZ, MOS = (132, 46, 56), (116, 74, 48), (206, 166, 88)
OKNO = (90, 120, 270, 400)
DRZWI = (1080, 262, 1232, 598)
X_STOL, BLAT = 640, 560
CZL = [("czlonek", 390, 300), ("czlonkini", 500, 292), ("prezes", 610, 300)]  # zarząd za stołem
X_SC = 850


def scena(st, w, t, drzwi=0.0, jesien=False, zarzad=False):
    W.okno(st, OKNO, KL.okno(180, 280, (214, 180, 120), szpr=(2, 3), luk=True, seed=1601), KL.widok(420, 420, "deby" if not jesien else "miasto", "dzien" if not jesien else "zmierzch", seed=1603))
    W.drzwi(st, DRZWI, KL.drzwi(152, 336, ORZ, styl="plyciny", klamka=MOS, seed=1605), KL.sciana(300, 380, (190, 160, 120), wzor="gladka", boazeria=(230, ORZ, "gladka"), seed=1607), drzwi)
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, BURG, wzor="damaszek", wzor_kolor=(116, 38, 48), boazeria=(420, ORZ, "plyciny"), gzyms=(-20, ORZ), cokol=(574, (72, 44, 30)), otwory=[("okno", OKNO), ("drzwi", DRZWI)],
                           opaska=(214, 180, 120), x0=W.SC_X0, y0=W.SC_Y0, seed=1609))
    W.deko(st, "portret", KL.rama(190, 150, MOS, motyw="pejzaz", tlo=(150, 170, 160), seed=1611), 470, 150, h=150)
    W.deko(st, "wykres zarządu", KL.tablica(200, 140, rodzaj="biala", notatki=[("SALES", 0.5, 0.24, 24, (50, 60, 90)), ("DOWN", 0.5, 0.62, 40, (176, 44, 40))], seed=1613), 850, 150, h=140)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (110, 48, 52), seed=1615))
    for x in (520, 800):
        W.lampa(st, t, x, KL.lampa("zyrandol", MOS, seed=1617), h=120, y=-40, alpha=0.26, seed=1618)
    W.mebel(st, t, "stół", "za_stol", KL.stol(760, 176, blat=(150, 92, 58), nogi=(92, 56, 38), seed=1619), X_STOL, 150, rzad="przod")
    W.rampa(st)


def fotel(st, t, nz, x, h=230, rzad="lalki", glebia=-1.5, kolor=(94, 46, 44), dx=0.0):
    W.mebel(st, t, nz, "za_fotel" + str(kolor[0]), KL.fotel(200, 300, kolor, nogi=(60, 44, 34), seed=1621), x + dx, h, rzad=rzad, glebia=glebia)


def zarzad(st, t, przod=20, mina="neutral", patrz=None):
    for i, (key, x, h) in enumerate(CZL):
        fotel(st, t, f"fotel {key}", x, 236)
        K.lalka(st, t, key, key, x, h=h, y=W.STOPY - 12, flip=1 if (patrz if patrz is not None else 900) > x else -1, przod=przod[i] if isinstance(przod, list) else przod, tyl=18, mina=mina, kiwa=3 * math.sin(t * 1.7 + i * 2))


def s_syb_winny(st, w, t, T):
    """PP: Jobs krąży za plecami siedzących; na „Sculley” podpis; na „hired” klepie go po ramieniu; na „throw” chwyta jego fotel i pcha go ku
    drzwiom, a fotel ani drgnie."""
    t_s, t_h, t_t = sl("syb_winny", "Sculley"), sl("syb_winny", "hired"), sl("syb_winny", "throw")
    A.kadr(st, t, T, "PP", na=(600, 380), do=(850, 420), typ_do="PB", ruch_="przejazd", od=t_t - 0.5, przez=0.9, seed=63, wejscie=(-100, 0, 1.0))
    scena(st, w, t, drzwi=A.gladko(A.okno(t, t_t - 0.4, t_t)))
    zarzad(st, t, patrz=1000 if t > t_h else 700)
    pcha = A.okno(t, t_t - 0.1, t_t + 0.15)
    drg = 2.2 * math.sin(t * 38) * pcha
    fotel(st, t, "fotel Sculleya", X_SC, 246, dx=drg)
    kl = A.puls(t, t_h, 0.12, 0.25, 0.25)
    K.lalka(st, t, "sculley", "sculley", X_SC + drg, y=W.STOPY - 12, flip=-1 if t < t_t else -1, przod=20, tyl=14, mina=[(0, "neutral"), (t_h, "radosc"), (t_t, "zdziwienie"), (t_t + 0.7, "neutral")], lean=-4 * kl, kiwa=5 * kl)
    # Jobs za fotelami: z lewej na prawą, staje za Sculleyem
    ch = A.chod(t, (-0.2, 300), (t_h - 0.25, 738), (t_t - 0.45, 738), (t_t - 0.1, 702), krok=9, pochyl=4)
    if t < t_t - 0.45:
        reka = A.siega((X_SC - 22, 486), t, t_h - 0.25, t_h, t_h + 0.45, t_h + 0.75, kat0=26)
        l = dict(ch)
        r, gl = "lalki", -2.6
    else:
        reka = lambda q: (X_SC - 66, 498)  # noqa: E731
        l = dict(ch, lean=11 * pcha + 2 * math.sin(t * 19) * pcha)
        r, gl = "lalki", 0.6
    K.lalka(st, t, "jobs83", "jobs83", flip=1, rzad=r, glebia=gl, przod=reka, tyl=18 if t < t_t - 0.45 else (lambda q: (X_SC - 70, 536)), mina=[(0, "zlosc"), (t_h - 0.1, "radosc"), (t_h + 0.7, "zlosc")], **l)
    W.zawieszka_czas(st, t, "APPLE, 1985", t0=0.1, trwanie=2.0, x=330, y=88)
    if t > t_s - 0.05:
        W.podpis(st, t, "JOHN SCULLEY", 930, 96, t0=t_s, trwanie=2.3)
    W.swiatlo(st, w, t, extra=(1.05, 0.96, 0.9))


def s_syb_glosowanie(st, w, t, T):
    """Z: członkowie zarządu podnoszą kartki SCULLEY; na „chose” cały rząd kartek przechyla się ku Sculleyowi; na „took” Mac zjeżdża po
    stole od Jobsa do Sculleya, a Jobs wyciąga za nim rękę i zostaje z niczym."""
    t_c, t_t = sl("syb_glosowanie", "chose"), sl("syb_glosowanie", "took")
    A.kadr(st, t, T, "PB", na=(520, 420), do=(640, 438), typ_do="PS", ruch_="przejazd", od=t_t - 0.4, przez=0.5, seed=65, wstrzas=[(t_c + 0.2, 4.0)])
    scena(st, w, t, drzwi=1.0 - A.okno(t, 0, 0.5))
    ku = 13 * A.ruch(A.okno(t, t_c + 0.35, t_c + 0.65), 0, 0.12)
    for i, (key, x, h) in enumerate(CZL):
        t0 = -0.45 + 0.2 * i
        fotel(st, t, f"fotel {key}", x, 236)
        l = K.lalka(st, t, key, key, x, h=h, y=W.STOPY - 12, flip=1, przod=A.siega(lambda q: q["punkt"](232, 26), t, t0, t0 + 0.26, kat0=20), tyl=16, mina="neutral")
        W.w_dloni(st, t, f"kartka {key}", R.tabliczka("SCULLEY", 250, 80, kolor=(250, 244, 228), tusz=(132, 46, 56), seed=1623), l, (0.5, 0.98), 38, rot=ku + 2 * math.sin(t * 6 + i))
    fotel(st, t, "fotel Sculleya", X_SC, 246)
    q = A.gladko(A.okno(t, t_t - 0.05, t_t + 0.75))
    xm = 330 + 430 * q
    K.lalka(st, t, "sculley", "sculley", X_SC, y=W.STOPY - 12, flip=-1, przod=A.siega((800, 520), t, t_t + 0.35, t_t + 0.75, kat0=20), tyl=14, mina=[(0, "neutral"), (t_c + 0.3, "radosc"), (t_t + 0.6, "neutral")])
    W.rzecz(st, t, "Mac", R.mac("jasny"), xm, BLAT + 1, 88, W.P_PRZOD + 0.004, rot=-4 * math.sin(math.pi * q))
    # Jobs przed stołem z lewej strony
    K.lalka(st, t, "jobs83", "jobs83", 226 + 22 * q, flip=1, rzad="lalki", glebia=0.5, lean=3 + 13 * A.gladko(A.okno(t, t_t, t_t + 0.7)), przod=(lambda s: (min(xm - 46, s["x"] + 104), 500)) if t < T - 0.7 else (lambda s: (s["x"] + 100, 508 + 22 * A.gladko(A.okno(t, T - 0.7, T - 0.2)))),
            tyl=20, mina=[(0, "zdziwienie"), (t_c + 0.3, "strach"), (t_t + 0.5, "zdziwienie")])
    W.swiatlo(st, w, t, extra=(1.05, 0.96, 0.9))


@KL.klocek
def pozew(seed=1625):
    im = R.kartka(110, 140, txt="LAWSUIT", kolor=(246, 238, 220), rozmiar=22, tusz=(176, 44, 40), seed=seed)
    return im


def s_pod_grozba(st, w, t, T):
    """Z: kubek na stole podskakuje i Sculley podnosi go do ucha; na „threat” z kubka wysuwa się mała głowa Gatesa; na „sue” Sculley
    pokazuje pozew; na „stop” Gates chowa za plecy pudełko z programami do Maca; Sculley blednie."""
    t_g, t_s, t_x = sl("pod_grozba", "threat"), sl("pod_grozba", "sue"), sl("pod_grozba", "stop")
    A.kadr(st, t, T, "PB", na=(660, 430), do=(668, 420), typ_do="Z", ruch_="dojazd", seed=67)
    scena(st, w, t, jesien=True)
    fotel(st, t, "pusty fotel Jobsa", 420, 246, kolor=(60, 50, 54))
    W.deko(st, "tabliczka fotela", R.tabliczka("S. JOBS", 130, 44, kolor=MOS, seed=1627), 420, 486, h=26, p=W.P_LALKI - 0.002, napisy=False)
    fotel(st, t, "fotel Sculleya", X_SC, 246)
    ma = t >= 0.62
    bl = A.okno(t, t_x + 0.3, t_x + 0.9)
    s = K.lalka(st, t, "sculley", "sculley", 838, y=W.STOPY - 12, flip=-1, przod=A.siega(lambda q: (752, 530), t, 0.1, 0.62, kat0=20) if not ma else A.siega(lambda q: q["punkt"](232, 190), t, 0.6, 0.95, kat0=60),
                tyl=A.siega(lambda q: q["punkt"](262, 250), t, t_s - 0.25, t_s + 0.05, t_x + 0.3, t_x + 0.8, kat0=16, reka="tyl"), mina=[(0, "zdziwienie"), (t_g + 0.1, "zdziwienie"), (t_s, "zlosc"), (t_x + 0.25, "strach")], lean=3 - 9 * bl)
    if ma:
        a, p_ = R.kubek_w_dloni(st, t, "kubek", s, "usta", h=44, rot=-62)
        R.nitka(st, a, (300, 566), W.P_LALKI + 0.004, zwis=26, drg=1.5 if t < t_x + 0.5 else 0.3, t=t)
    else:
        sk = abs(math.sin(t * 17)) * 16
        a = R.kubek_stoi(st, t, "kubek", 752 + 3 * math.sin(t * 40), BLAT - sk, W.P_PRZOD + 0.004, h=44, rot=9 * math.sin(t * 33))
        R.nitka_pts(st, [(a[0], a[1] + 8), (722, 562), (560, 565), (300, 566)], W.P_PRZOD + 0.003)
    if t > t_s - 0.3 and t < t_x + 1.0:
        W.w_dloni(st, t, "pozew", pozew(), s, (0.5, 0.8), 74, reka="tyl", rot=6)
    # mała głowa Gatesa z kubka: papierowe popiersie na wysuwanym pasku
    k = A.ruch(A.okno(t, t_g - 0.05, t_g + 0.3), 0, 0.1) * (1 - A.gladko(A.okno(t, T - 0.42, T - 0.12)))  # na koniec chowa się w kubku
    if k > 0 and ma:
        hx, hy = s["przod"]["dlon"]
        gx, gy = hx - 96 * k, hy - 18
        st.line([(hx - 16, hy - 6), (gx + 10, gy + 20)], W.P_LALKI + 0.0085, width=16, color=(232, 222, 198))
        g = K.lalka(st, t, "mały Gates", "gates81", gx - 20, h=150 * max(0.2, k), y=gy + 98 * k, flip=1, rzad="lalki", glebia=2.95, mina=[(0, "neutral"), (t_g, "zlosc"), (t_x + 0.4, "radosc")], mowi=(t_g, T - 0.4),
                    przod=60 + 20 * math.sin(t * 7) if t < t_x else 10, tyl=14 if t < t_x else 24, kiwa=5 * math.sin(t * 9))
        ch = A.gladko(A.okno(t, t_x, t_x + 0.3))
        if t > t_g + 0.3 and k > 0.6:
            W.rzecz(st, t, "programy do Maca", R.pudelko("FOR MAC", 150, 120, (222, 206, 176), seed=1629), gx - 20 + 52 * (1 - ch) - 34 * ch, g["punkt"](180, 420)[1], 46, W.P_LALKI + (0.0092 if ch < 0.5 else 0.0086))
    W.zawieszka_czas(st, t, "NOVEMBER 1985", t0=0.1, trwanie=2.0, x=560, y=196)
    W.swiatlo(st, w, t, dim=1.0 - 0.06 * bl, extra=(1.03, 0.97, 0.92))


@KL.klocek
def umowa(seed=1631):
    """Papier z rysunkiem okna i linią na podpis, leży na stole w skrócie (arkusz 320 × 190)."""
    im = KL.sklej(320, 190, [(KL.P([(36, 2), (284, 2), (318, 188), (2, 188)]), (248, 242, 226), dict(edge=2, kind="gladki"))], seed)

    def rys(d):
        d.polygon([(96, 22), (224, 22), (232, 92), (88, 92)], outline=(70, 100, 130, 255), width=4)
        d.line([(95, 36), (226, 36)], fill=(70, 100, 130, 255), width=4)
        d.rectangle([112, 48, 150, 80], outline=(200, 100, 60, 255), width=3)
        d.rectangle([166, 48, 212, 70], outline=(70, 128, 112, 255), width=3)
        for i in range(2):
            d.line([(76 - 5 * i, 108 + 13 * i), (244 + 5 * i, 108 + 13 * i)], fill=(150, 142, 130, 255), width=3)
        d.line([(120, 166), (270, 166)], fill=(60, 52, 48, 255), width=3)
        KL.napis(d, (92, 158), "x", 24, (60, 52, 48))
    return KL.warstwa(im, rys)


@KL.klocek
def pioro(seed=1633):
    return KL.sklej(40, 150, [(KL.P([(12, 8), (30, 8), (28, 106), (14, 106)]), (40, 38, 46), dict(edge=1)), (KL.R(12, 40, 30, 48), MOS), (KL.P([(14, 106), (28, 106), (21, 146)]), MOS, dict(edge=1))], seed)


@KL.klocek
def pudlo_otwarte(zamk=False, seed=1635):
    """Pudełko WINDOWS z klapami (arkusz 240 × 190)."""
    k = (70, 128, 122)
    parts = [] if zamk else [(KL.P([(20, 62), (4, 14), (70, 6), (84, 62)]), KL.sh(k, 0.8), dict(edge=2)), (KL.P([(156, 62), (172, 6), (236, 14), (220, 62)]), KL.sh(k, 0.8), dict(edge=2)), (KL.R(24, 52, 216, 74), (36, 60, 60))]
    parts += [(KL.R(14, 60, 226, 188), k, dict(edge=2, shade=0.18)), (KL.R(26, 96, 214, 146), (246, 238, 220), dict(edge=1))]
    if zamk:
        parts.append((KL.R(104, 56, 136, 188), (222, 206, 160), dict(edge=1, cien=0.2)))
        parts.append((KL.R(26, 96, 214, 146), (246, 238, 220), dict(edge=1)))
    im = KL.sklej(240, 190, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (120, 121), "WINDOWS", 31, (44, 76, 72), waga=900))


def s_pod_podpis(st, w, t, T):
    """D: na stół zjeżdża papier; na „signed” Sculley podpisuje; na „pieces” z ekranu Maca odklejają się okienka i ikony i wskakują do
    pudełka WINDOWS; na „week” pudełko zamyka się i odjeżdża taśmą za drzwi."""
    t_s, t_p, t_w = sl("pod_podpis", "signed"), sl("pod_podpis", "pieces"), sl("pod_podpis", "week")
    A.kadr(st, t, T, "PB", na=(700, 446), do=(790, 440), typ_do="PS", ruch_="przejazd", od=t_w - 0.1, przez=0.8, seed=69)
    scena(st, w, t, drzwi=A.gladko(A.okno(t, t_w - 0.1, t_w + 0.35)), jesien=True)
    fotel(st, t, "fotel Sculleya", 620, 246)
    W.najazd(st, t, -0.3, (690, 520), W.P_PRZOD, m=2.3, dl=0.3, t1=t_p - 0.55, dl1=0.45)
    # umowa zjeżdża od góry i ląduje na blacie
    q = A.okno(t, -0.25, 0.16)
    st.put(KL.spr("umowa", umowa()), 690, BLAT + 24 - 170 * (1 - q) ** 2, W.P_PRZOD + 0.006, w=170, anchor=(0.5, 1.0), rot=-5 * (1 - q), shadow=(2, 3, 4, 0.35))
    kp = min(1.0, A.okno(t, t_s, t_s + 1.05))
    px, py = 660 + 70 * kp, BLAT + 10 - 7 * math.sin(kp * 26) * (0 < kp < 1)
    pts = [(660 + 70 * kp * i / 40, BLAT + 10 - 7 * math.sin(kp * i / 40 * 26)) for i in range(41)]
    if kp > 0.02:
        st.line(pts, W.P_PRZOD + 0.0065, width=2.6, color=(40, 50, 110))
    pisze = t < t_p - 0.4
    s = K.lalka(st, t, "sculley", "sculley", 612, y=W.STOPY - 12, flip=1, lean=13 if pisze else 13 - 12 * A.gladko(A.okno(t, t_p - 0.4, t_p)), przod=(lambda l: (px + 8, py - 46)) if pisze else 26, tyl=14, mina=[(0, "strach"), (t_p, "zdziwienie")], rzad="lalki", glebia=0)
    if pisze:
        st.put(KL.spr("pióro", pioro()), px, py + 2, W.P_PRZOD + 0.0075, h=62, anchor=(0.5, 0.98), rot=24 + 6 * math.sin(t * 24) * (0 < kp < 1), shadow=(2, 3, 3, 0.35))
    del s
    # Mac z ikonami i pudełko
    XM, XP = 470, 850
    zost = t < t_p
    W.rzecz(st, t, "Mac", R.mac("okna" if zost else "jasny"), XM, BLAT + 1, 128, W.P_PRZOD + 0.004)
    odj = max(0.0, t - (t_w + 0.35))
    xp = XP + 520 * odj ** 1.3
    zamk = t >= t_w + 0.05
    # taśma do drzwi
    W.mebel(st, t, "taśma", "za_tasma", KL.stol(420, 170, blat=(64, 60, 66), nogi=(110, 108, 112), seed=1637), 1080, 144, rzad="przod", glebia=0.4)
    for i in range(9):
        x = 890 + ((i * 48 + 260 * odj + 40 * t) % 400)
        st.line([(x, 566), (x + 14, 566)], W.P_PRZOD + 0.002, width=5, color=(130, 126, 130))
    wsk = sum(A.puls(t, t_p + 0.5 + 0.22 * i, 0.04, 0.02, 0.12) for i in range(8))
    W.rzecz(st, t, "pudełko WINDOWS", pudlo_otwarte(zamk), xp, BLAT + 1, 122 - 5 * min(1, wsk), W.P_PRZOD + 0.009, rot=1.4 * math.sin(t * 30) * (zamk and t < t_w + 0.35))
    rodz = ("okno", "kosz", "okno", "teczka", "dysk", "okno", "kartka", "okno")
    for i, r in enumerate(rodz):
        t0 = t_p + 0.02 + 0.22 * i
        if t < t0 or t > t0 + 0.5:
            continue
        x, y, rot = R.lot(t, t0, 0.5, (XM - 20 + 14 * (i % 3), 470 + 12 * (i % 2)), (XP, 506), 150, 200)
        im = R.okno_ui(120, 90, kafle=(2, 1), kolor=((104, 150, 168), (222, 112, 60), (70, 128, 122))[i % 3], seed=1639 + i % 3) if r == "okno" else R.ikona(r)
        st.put(KL.spr(f"lecą {r} {i % 3}", im), x, y, W.P_PRZOD + 0.0095, h=40 if r == "okno" else 34, anchor=(0.5, 0.5), rot=rot, shadow=(2, 4, 4, 0.35))
    W.swiatlo(st, w, t, extra=(1.03, 0.97, 0.92))
