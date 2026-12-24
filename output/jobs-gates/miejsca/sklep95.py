"""Miejsce: ulica przed sklepem z komputerami o północy, sierpień 1995.

Balony, reflektory na niebie, kolejka owinięta wokół budynku. Ujęcie: w95_kolejka.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "sklep95"
PLENER = True
FX, FY, FW, FH = 300, 176, 800, 430
OKNA = [(40, 170, 260, 340), (560, 170, 760, 340)]
XD = FX + 410
KOLEJKA = [("klient1", 40, 290), ("ms3", 108, 300), ("klient3", 176, 284), ("mlody", 244, 302), ("techniczka", 312, 292), ("klient2", 380, 296), ("ms4", 448, 304), ("inz_next", 514, 298), ("kawaler1", 580, 300)]


@KL.klocek
def balon(i, seed=2501):
    k = ((206, 60, 48), (236, 180, 70), (70, 140, 150), (150, 100, 160))[i]
    return KL.sklej(60, 84, [(KL.E(30, 34, 27, 32), k, dict(edge=1, shade=0.25)), (KL.P([(26, 64), (34, 64), (37, 74), (23, 74)]), KL.sh(k, 0.8)), (KL.E(20, 22, 6, 9), KL.sh(k, 1.35), dict(kind="gladki", edge=0, cien=0))], seed + i)


def win95(seed=2511):
    return R.pudelko("WINDOWS 95", 170, 130, (236, 232, 220), seed=seed)


def s_w95_kolejka(st, w, t, T):
    """PO: kolejka owija się wokół budynku i podskakuje; na „midnight” zegar bije dwunastą i drzwi się otwierają; na „Windows” ludzie
    wybiegają z pudełkami WINDOWS 95 nad głowami."""
    t_m, t_w = sl("w95_kolejka", "midnight"), sl("w95_kolejka", "Windows")
    A.kadr(st, t, T, "PP", na=(440, 410), do=(690, 376), typ_do="PO", ruch_="panorama", seed=101, wstrzas=[(t_m + 0.05, 3.0)])
    W.niebo(st, "noc", seed=2513)
    st.put(KL.spr("miasto 95", KL.widok(1500, 330, "dachy", "noc", seed=2515)), 640, 612, W.P_WIDOK, w=2300, anchor=(0.5, 1.0), shadow=None)
    for i, (x, f) in enumerate(((190, 1), (1160, -1))):
        st.put(KL.spr("reflektor na niebie", KL.snop(260, 700, (220, 232, 255), gora=0.1)), x, 330, W.P_WIDOK + 0.01, h=820, anchor=(0.5, 0.0), rot=180 + 24 * f + 16 * math.sin(t * 1.3 + i * 2), mode="add", alpha=0.4, shadow=None)
    # wnętrze sklepu
    for i, (x0, y0, x1, y1) in enumerate(OKNA):
        st.put(KL.spr(f"wystawa {i}", KL.wnetrze_za_oknem(230, 180, (250, 220, 150), sufit=False, seed=2517 + i)), FX + (x0 + x1) / 2, FY + (y0 + y1) / 2, W.P_ZA_FASADA - 0.004, w=230, anchor=(0.5, 0.5), shadow=None)
        for j in range(6):
            st.put(KL.spr("win95 mały", win95()), FX + x0 + 40 + 62 * (j % 3) + 14 * (j // 3), FY + y1 - 2 - 44 * (j // 3), W.P_ZA_FASADA, h=46, anchor=(0.5, 1.0), shadow=(1, 2, 2, 0.3))
    st.put(KL.spr("wnętrze drzwi", KL.sklej(140, 210, [(KL.R(0, 0, 140, 210), (252, 226, 160), dict(kind="gladki"))], 2519)), XD, FY + FH, W.P_ZA_FASADA - 0.002, w=136, anchor=(0.5, 1.0), shadow=None)
    otw = A.gladko(A.okno(t, t_m + 0.05, t_m + 0.35))
    st.put(KL.spr("sklep", KL.fasada(FW, FH, (150, 72, 60), wzor="cegla", okna=OKNA, drzwi=[(346, 220, 474, 430)], dach="plaski", dach_kol=(60, 48, 52), opaska=(236, 214, 170), cokol=(400, (90, 56, 50)), seed=2521), rim=2), FX, FY, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    for s_ in (-1, 1):
        st.put(KL.spr("skrzydło sklepu", KL.drzwi(130, 420, (90, 130, 140), styl="szyba", seed=2523)), XD + s_ * 64, FY + FH, W.P_SC + 0.003, w=64 * max(0.14, 1 - 0.86 * otw), h=208, anchor=(0.0 if s_ < 0 else 1.0, 1.0), shadow=None)
    st.put(W.J.glow(), XD, 520, W.P_SC + 0.005, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.2 + 0.34 * otw, shadow=None, tint=(1.0, 0.86, 0.55))
    W.deko(st, "szyld sklepu", KL.szyld(360, 66, "COMPUTERS", tlo=(44, 60, 96), kolor=(255, 236, 180), ramka=(236, 196, 100), seed=2525), XD, FY + 84, h=62)
    # zegar nad drzwiami bije dwunastą
    bij = t >= t_m
    dz = 5 * math.exp(-2.4 * (t - t_m)) * math.sin((t - t_m) * 34) if bij else 0
    W.deko(st, "zegar uliczny", KL.zegar_tarcza(110, obudowa=(236, 196, 100), seed=2527), XD, FY - 38, h=108, rot=dz, napisy=False)
    mn = 0 if bij else -4 + 3 * A.okno(t, 0, t_m)
    R.wskazowki(st, XD, FY + 16, 40, W.P_DEKO + 0.002, 11 + (60 + mn) / 60, mn)
    W.podloga(st, KL.ulica(2800, 200, chodnik=0.5, asfalt=(60, 56, 72), plyty=(140, 126, 130), linie="pasy", seed=2529))
    for i, x in enumerate((330, 420, 980, 1070)):
        pts = [(x + 6 * math.sin(t * 1.4 + i) * k / 10, 420 - 16 * k) for k in range(11)]
        st.line(pts, W.P_SC + 0.012, width=2, color=(230, 220, 200))
        st.put(KL.spr(f"balon {i}", balon(i)), pts[-1][0], pts[-1][1] + 6, W.P_SC + 0.013, h=70, anchor=(0.5, 1.0), rot=5 * math.sin(t * 1.4 + i), shadow=(2, 4, 4, 0.3))
    # kolejka podskakuje; po otwarciu ruszają do drzwi
    for i, (key, x, h) in enumerate(KOLEJKA):
        rusz = A.okno(t, t_m + 0.35 + 0.07 * (8 - i), T + 1.5) if i < 8 else A.okno(t, t_m + 0.1, t_m + 0.75)  # pierwszy z kolejki wbiega od razu
        x1 = x + 330 * rusz
        if x1 > XD + 150:
            continue
        sk = abs(math.sin(t * 6.4 + i * 1.3)) * 24
        K.lalka(st, t, key, key, x1, h=h, flip=1, **(W.w_drzwiach(0.003) if x1 > XD - 24 else dict(rzad="lalki", glebia=0.5 * (i % 3))), lift=sk, przod=24 + 66 * bij, tyl=18 + 70 * (bij and i % 2), mina="radosc" if i % 3 or bij else "zdziwienie", kiwa=4 * math.sin(t * 5 + i))
    # wybiegają z pudełkami
    for i, (key, h, kier) in enumerate((("klient1", 296, 1), ("kawaler2", 304, 1), ("reporterka", 288, 1), ("apple7", 300, 1), ("technik", 300, 1))):
        t0 = t_w - 0.55 + 0.36 * i
        if t < t0:
            continue
        d = t - t0
        x = XD - 150 + 330 * d  # biegną zza ściany przez otwarte drzwi
        wdrz = x < XD + 6
        if x > 1500:
            continue
        s = K.lalka(st, t, f"kupujący {i}", key, x, h=h, flip=1, **(W.w_drzwiach() if wdrz else dict(rzad="lalki", glebia=0.4 * (i % 2) + 1.6)), przod=lambda q: q["punkt"](212, 24), tyl=lambda q: q["punkt"](116, 24), hop=20, lean=7, mina="radosc", y=W.STOPY - 26 * (1 - min(1, d * 2.4)))
        X, Y = s["punkt"](164, 14)
        W.rzecz(st, t, f"win95 {i}", win95(), X, Y + 8, 66, W.P_ZA_FASADA + 0.0045 if wdrz else W.P_LALKI + 0.0076 + 0.0002 * i, rot=5 * math.sin(t * 9 + i))
    R.konfetti(st, t, t_m + 0.1, XD, 300, W.P_LALKI + 0.02, n=40, seed=7, sila=1.6, dl=3.4)
    W.zawieszka_czas(st, t, "MIDNIGHT, 1995", t0=0.1, trwanie=2.4, x=330, y=92)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.02, 0.98, 1.0))
