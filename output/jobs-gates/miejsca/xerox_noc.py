"""Miejsce: willa bogatego sąsiada Xeroksa nocą. To obraz z riposty Gatesa, nie prawdziwe miejsce.

Granat i srebro, księżyc, żywopłoty, wieżyczka, wielkie okno na salon z tapetą. Ujęcie: sas_telewizor.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "xerox_noc"
PLENER = True
FX, FY, FW, FH = 420, 190, 640, 414
OKNO = (560, 356, 840, 540)
SLAD = (742, 420)  # jasny prostokąt na tapecie, gdzie stał telewizor


@KL.klocek
def willa(seed=1301):
    return KL.fasada(FW, FH, (124, 134, 162), wzor="kamien", okna=[(140, 166, 420, 350), (470, 190, 560, 300)], drzwi=[(478, 320, 556, 414)], dach="spadzisty", dach_kol=(66, 72, 102),
                     opaska=(206, 212, 226), cokol=(396, (78, 84, 108)), seed=seed)


@KL.klocek
def tapeta(w=340, h=230, seed=1303):
    parts = [(KL.R(0, 0, w, h), (96, 78, 104), dict(kind="gladki"))]
    for x in range(0, w, 34):
        parts.append((KL.R(x, 0, x + 12, h), (112, 92, 118), dict(kind="gladki", cien=0.1)))
    for i in range(24):
        parts.append((KL.E(20 + (i * 67) % w, 18 + (i * 41) % h, 6, 8), (170, 140, 110), dict(kind="gladki", cien=0.1)))
    parts.append((KL.R(150, 40, 254, 116), (186, 166, 186), dict(kind="gladki", edge=1, cien=0.05)))
    parts.append((KL.R(196, 24, 204, 32), (60, 50, 60)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def lom(seed=1305):
    return KL.sklej(120, 26, [(KL.R(8, 10, 108, 17), (60, 64, 74), dict(edge=1)), (KL.P([(104, 10), (118, 2), (118, 9), (108, 17)]), (60, 64, 74), dict(edge=1)), (KL.P([(0, 8), (12, 10), (12, 17), (0, 22)]), (60, 64, 74), dict(edge=1))], seed)


@KL.klocek
def latarka(seed=1307):
    return KL.sklej(70, 26, [(KL.R(0, 8, 46, 19), (176, 60, 52), dict(edge=1)), (KL.P([(44, 6), (66, 0), (66, 26), (44, 21)]), (210, 212, 218), dict(edge=1))], seed)


def s_sas_telewizor(st, w, t, T):
    """PO: Gates w masce skrada się z łomem; na „broke” wskakuje do okna i zapala latarkę; na „TV” świeci na jasny prostokąt na tapecie;
    na „taken” zza rogu wychodzi na palcach Jobs w masce, z telewizorem na plecach; obaj zastygają."""
    t_b, t_tv, t_k = sl("sas_telewizor", "broke"), sl("sas_telewizor", "TV"), sl("sas_telewizor", "taken")
    t_sk = max(0.45, t_b - 0.1)
    A.kadr(st, t, T, "PO", na=(620, 380), do=(724, 396), ruch_="panorama", pf=0.76, seed=47)
    W.niebo(st, "noc", seed=1309, ksiezyc=(1180, 150))
    for i, (x, h) in enumerate(((60, 430), (250, 330), (1180, 400), (1320, 470))):
        st.put(KL.spr("drzewo nocne", KL.drzewo(420, "nagie", seed=1311 + i % 2)), x, 612, W.P_WIDOK + 0.003 * i, h=h, anchor=(0.5, 1.0), shadow=None, tint=(0.6, 0.66, 0.9))
    # salon za oknem
    st.put(KL.spr("tapeta", tapeta()), (OKNO[0] + OKNO[2]) / 2, OKNO[1] - 14, W.P_ZA_FASADA, w=340, anchor=(0.5, 0.0), shadow=None, tint=(0.62, 0.62, 0.8))
    swi = A.okno(t, t_sk + 0.5, t_sk + 0.56)
    celx = SLAD[0] - 100 * (1 - A.gladko(A.okno(t, t_sk + 0.55, max(t_sk + 0.9, t_tv))))
    # Gates: skrada się, skok, w środku z latarką
    wsk = A.okno(t, t_sk, t_sk + 0.4)
    if wsk < 1:
        x = 300 + 130 * A.okno(t, -0.3, t_sk) + 190 * wsk
        g = K.lalka(st, t, "gates81_maska", "gates81_maska", x, flip=1, rzad="lalki" if wsk < 0.6 else "korytarz", y=W.STOPY - 78 * math.sin(math.pi * wsk * 0.62) - 12 * wsk if wsk < 0.6 else W.STOPY - 12 - 14 * (1 - wsk) / 0.4, hop=8 if wsk < 0.6 else 0, lean=9 + 6 * wsk, przod=70 + 30 * wsk, tyl=40,
                    mina="neutral", h=300)
        W.w_dloni(st, t, "łom", lom(), g, (0.12, 0.5), 18, rot=-30)
    else:
        kon = t >= t_k + 0.35
        g = K.lalka(st, t, "gates81_maska", "gates81_maska", 622, h=300, y=W.STOPY - 12, rzad="korytarz", flip=1, przod=lambda s: s["punkt"](250, 236), tyl=20,
                    mina=[(0, "neutral"), (t_tv + 0.2, "zdziwienie"), (t_k + 0.4, "strach")], zywa=not kon)
        h = W.w_dloni(st, t, "latarka", latarka(), g, (0.3, 0.5), 18)
        if swi:
            st.put(W.J.glow(), celx, SLAD[1] + 4, W.P_ZA_FASADA + 0.004, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.85, shadow=None, tint=(1.0, 0.95, 0.75))
            st.put(KL.spr("snop latarki", KL.snop(200, 360, (255, 244, 200), gora=0.08)), h[0] + 14, h[1], W.P_ZA_FASADA + 0.003, h=max(30, celx - h[0] + 20), anchor=(0.5, 0.0), rot=-90, mode="add", alpha=0.45, shadow=None)
    # willa
    st.put(KL.spr("wnętrze boczne", KL.wnetrze_za_oknem(120, 140, (52, 54, 84), sufit=False, seed=1313)), FX + 515, FY + 180, W.P_ZA_FASADA, w=120, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("drzwi willi", KL.drzwi(168, 220, (70, 50, 58), styl="plyciny", seed=1314)), FX + 517, FY + 414, W.P_ZA_FASADA, w=84, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("wieżyczka", KL.fasada(150, 460, (112, 122, 152), wzor="kamien", okna=[(50, 90, 100, 160)], dach="spadzisty", dach_kol=(66, 72, 102), opaska=(206, 212, 226), seed=1315), rim=2), 1010, 146, W.P_SC - 0.004, w=150,
           anchor=(0.0, 0.0), shadow=None)
    st.put(W.J.glow(), 1085, 272, W.P_SC - 0.005, w=120, anchor=(0.5, 0.5), mode="add", alpha=0.8, shadow=None, tint=(1.0, 0.86, 0.5))
    st.put(KL.spr("willa", willa(), rim=2), FX, FY, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    W.deko(st, "szyld XEROX", KL.szyld(250, 50, "XEROX", tlo=(176, 44, 40), kolor=(255, 240, 214), ramka=(230, 220, 200), seed=1317), FX + 280, FY + 136 - 26, h=46)
    st.put(KL.spr("rama okna willi", KL.okno(OKNO[2] - OKNO[0], OKNO[3] - OKNO[1], (206, 212, 226), szpr=(1, 1), seed=1319)), (OKNO[0] + OKNO[2]) / 2, (OKNO[1] + OKNO[3]) / 2, W.P_SC + 0.002, w=OKNO[2] - OKNO[0], anchor=(0.5, 0.5), shadow=None)
    W.podloga(st, KL.ulica(2800, 200, chodnik=0.4, asfalt=(44, 48, 72), plyty=(96, 102, 130), linie=None, seed=1321))
    for x, sd in ((330, 1323), (930, 1325)):
        st.put(KL.spr(f"żywopłot {sd}", KL.pierwszy_plan("krzaki", 360, 80, (44, 66, 72), seed=sd)), x, 640 + KL.KRZAKI_ZAPAS * 0.5, W.P_SC + 0.01, w=250 if x < 500 else 170, anchor=(0.5, 1.0), shadow=None)
    # Jobs z telewizorem
    if t > t_k - 0.95:
        ch = A.chod(t, (t_k - 0.95, 1420), (t_k + 0.35, 1010), krok=12, pochyl=2)
        zast = t >= t_k + 0.35
        j = K.lalka(st, t, "jobs83_maska", "jobs83_maska", flip=-1, przod=60, tyl=lambda s: s["punkt"](70, 300), mina=[(0, "neutral"), (t_k + 0.3, "strach")], zywa=not zast, **dict(ch, lean=ch["lean"] + 10))
        x, y = j["punkt"](62, 270)
        W.rzecz(st, t, "telewizor", R.telewizor(), x + 26, y, 128, W.P_LALKI - 0.002, anchor=(0.5, 0.6), rot=9)
        if t > t_k + 0.4:
            for s_, kx in ((-1, g["punkt"](150, 60)), (1, j["punkt"](150, 60))):
                q = A.puls(t, t_k + 0.4, 0.08, 0.7, 0.2)
                for i in (-1, 0, 1):
                    st.line([(kx[0] + 16 * i, kx[1] - 10), (kx[0] + 26 * i, kx[1] - 10 - 24 * q)], W.P_LALKI + 0.01, width=4, color=(250, 214, 110), alpha=q)
    W.pierwszy_plan(st, "krzaki", 110, w=480, h=110, kolor=(24, 30, 48), seed=1327)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.92, 0.97, 1.1))
