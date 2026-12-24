"""Miejsce: sala zespołu Maca w Apple, jesień 1983.

Krem i czerwień, orzechowa boazeria, nad stołem piracka flaga, tablica z planem, okno na palmy Cupertino, drzwi z prawej.
Pod ścianą stoją ludzie Apple i patrzą na awanturę. Ujęcia: hak_krzyk, hak_zdanie, wez_krzyk, sas_sam, sas_zdanie, sas_remis.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, SW, sl

MIEJSCE = "sala83"
KREM, CZER, ORZ = (232, 214, 178), (176, 62, 50), (122, 78, 50)
OKNO = (120, 150, 372, 392)
DRZWI = (1062, 268, 1218, 598)
LUDZIE = [("apple6", 30, 286), ("apple7", 92, 300), ("apple1", 152, 290), ("apple5", 214, 304), ("apple8", 274, 288),
          ("apple2", 862, 306), ("inzynier", 926, 300), ("apple3", 990, 304), ("apple4", 1052, 296), ("apple9", 1114, 300)]  # dziesięcioro
LEWI, PRAWI = LUDZIE[:5], LUDZIE[5:]
X_JOBS, X_GATES = 500, 742


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, KREM, wzor="pasy", wzor_kolor=(224, 200, 160), boazeria=(430, ORZ, "plyciny"), gzyms=(-20, ORZ),
                     cokol=(572, (84, 52, 36)), otwory=[("okno", OKNO), ("drzwi", DRZWI)], opaska=(246, 236, 212), x0=W.SC_X0, y0=W.SC_Y0, seed=601)


@KL.klocek
def szkic_maca(seed=611):
    """Tablica z rysunkiem Maca i strzałką (bez napisu: dymki i zbliżenia zasłaniałyby słowa — Wytyczne 1.36)."""
    def rys(d):
        d.rounded_rectangle([34, 24, 84, 92], 6, outline=(50, 60, 90, 255), width=4)
        d.rectangle([42, 33, 76, 62], outline=(50, 60, 90, 255), width=3)
        d.line([(58, 78), (76, 78)], fill=(50, 60, 90, 255), width=3)
        d.line([(30, 100), (88, 100)], fill=(50, 60, 90, 255), width=4)
        d.line([(102, 90), (122, 66), (134, 74), (158, 38)], fill=(176, 44, 40, 255), width=5, joint="curve")
        d.polygon([(148, 38), (164, 28), (164, 48)], fill=(176, 44, 40, 255))
    return KL.warstwa(KL.tablica(190, 130, rodzaj="biala", notatki=[], seed=seed), rys)


def scena(st, w, t, drzwi=0.0, stol=True, cieplo=0.0):
    W.okno(st, OKNO, KL.okno(252, 242, (246, 236, 212), szpr=(2, 2), seed=603), KL.widok(460, 330, "palmy", "dzien", seed=605))
    W.drzwi(st, DRZWI, KL.drzwi(156, 330, CZER, styl="szyba", seed=607), KL.sciana(300, 380, (206, 180, 140), wzor="gladka", boazeria=(230, ORZ, "gladka"), seed=609), drzwi)
    W.sciana(st, _sciana())
    W.deko(st, "piracka flaga", R.flaga_piracka(), 640, 96, h=176, rot=1.2 * math.sin(t * 1.3), napisy=False)
    W.deko(st, "tablica", szkic_maca(), 930, 170, h=130, napisy=False)
    W.deko(st, "zegar", KL.zegar_tarcza(76, obudowa=ORZ, seed=613), 430, 150, h=76)
    W.podloga(st, KL.podloga(2400, 170, "deski", (164, 116, 76), seed=615))
    for i, x in enumerate((470, 830)):
        W.lampa(st, t, x, KL.lampa("stozek", CZER, seed=617), h=110, y=-34, seed=618 + i, alpha=0.24)
    if stol:
        W.mebel(st, t, "stół", "s83_stol", KL.stol(520, 170, blat=(150, 98, 62), nogi=(96, 60, 42), seed=621), 640, 150, rzad="przod")
    W.rampa(st)


def widzowie(st, t, kul=None, patrz=None, kogo=LUDZIE):
    """Ludzie Apple pod ścianą; kul — chwila, od której kulą się i zakrywają brody rękami; patrz — x, na który patrzą."""
    miny = ("strach", "zdziwienie", "strach", "zdziwienie", "strach", "zdziwienie", "strach", "strach", "zdziwienie", "strach")
    for key, x0, h in kogo:
        i = [k for k, *_ in LUDZIE].index(key)
        t0 = -9.0 if kul is None else kul + 0.05 * (i % 5)
        q = 0.0 if kul is None else A.gladko(A.okno(t, t0, t0 + 0.22))
        f = 1 if x0 < (patrz if patrz is not None else 620) else -1
        K.lalka(st, t, f"widz {key}", key, x0 - 12 * f * q, h=h, rzad="przy_scianie", glebia=0.12 * (i % 5), flip=f, mina="neutral" if q < 0.4 else miny[i],
                y=W.STOPY - 26 - 6 * (i % 2), przod=8 if q == 0 else A.siega(lambda szk: szk["punkt"](200, 204), t, t0, t0 + 0.22, kat0=8),
                tyl=8 if q == 0 else A.siega(lambda szk: szk["punkt"](176, 226), t, t0, t0 + 0.22, kat0=8, reka="tyl"), lean=-5 * f * q, kiwa=8 * q + 3 * math.sin(t * 1.4 + i * 2))


def s_hak_krzyk(st, w, t, T):
    """PP: Jobs idzie na Gatesa; na „scream” krzyczy z wyciągniętym palcem, kamera drga, papiery lecą ze stołu; na „robbed” ludzie się kulą."""
    t_s, t_r = sl("hak_krzyk", "scream"), sl("hak_krzyk", "robbed")
    A.kadr(st, t, T, "PP", na=(640, 380), do=(622, 430), typ_do="PS", ruch_="przejazd", od=t_s - 0.15, przez=0.45, seed=11,
           wstrzas=[(t_s, 9.0), (t_s + 0.35, 6.0), (t_s + 0.7, 5.0)], wejscie=(-50, 0, 0.8))
    scena(st, w, t)
    widzowie(st, t, kul=t_r)
    for i in range(3):
        if t < t_s:
            W.na_meblu(st, t, f"papiery {i}", KL.papiery(120, 34, seed=623 + i), "stół", 0.3 + 0.2 * i, 24)
    ch = A.chod(t, (-0.4, 340), (t_s - 0.2, X_JOBS), krok=8, pochyl=4)
    k = A.okno(t, t_s - 0.18, t_s)
    jobs = K.lalka(st, t, "jobs83", "jobs83", flip=1, przod=A.wskazuje(t, t_s - 0.15, kat=88) if t > t_s - 0.15 else 24, tyl=14 + 34 * k, mina="zlosc",
                   mowi=(t_s, T), kiwa=-4 * k + 3 * math.sin(t * 13) * (t > t_s), **dict(ch, lean=ch["lean"] + 7 * k))
    K.lalka(st, t, "gates81", "gates81", X_GATES, flip=-1, przod=6, tyl=8, mina=[(0, "neutral"), (t_s, "zdziwienie"), (t_s + 0.7, "neutral")],
            lean=5 * math.sin(t * 2.4) + 5 * A.puls(t, t_s, 0.12, 0.2, 0.4))
    R.kartki_leca(st, t, t_s, (640, 560), 16, W.P_PRZOD + 0.006, seed=3)
    W.zawieszka_czas(st, t, "APPLE, 1983", t0=0.35, trwanie=2.2, x=250, y=70)
    W.swiatlo(st, w, t, extra=(1.05, 0.98, 0.9))
    return jobs


def s_hak_zdanie(st, w, t, T):
    """Z: Gates kołysze się spokojnie; na „shout” kartka opada mu na głowę i zsuwa się; na „calm” unosi palec i mówi, dymek jest pusty;
    na „quote” Jobs zastyga z otwartymi ustami."""
    t_sh, t_c, t_q = sl("hak_zdanie", "shout"), sl("hak_zdanie", "calm"), sl("hak_zdanie", "quote")
    A.kadr(st, t, T, "PS", na=(640, 410), do=(796, 388), typ_do="Z", ruch_="przejazd", od=0.0, przez=2.6, seed=13)
    scena(st, w, t)
    widzowie(st, t, kul=-1.0, kogo=LUDZIE[2:])
    zast = t >= t_q
    K.lalka(st, t, "jobs83", "jobs83", X_JOBS, flip=1, przod=88 - 40 * A.gladko(A.okno(t, 0.2, 1.4)), tyl=48, lean=7 - 5 * A.gladko(A.okno(t, 0.2, 1.4)),
            mina="zdziwienie" if zast else "zlosc", mowi=None if zast else (0, t_sh + 0.4), zywa=not zast)
    k = A.gladko(A.okno(t, t_c, t_c + 0.35))
    lean = 5 * math.sin(t * 2.4 + 3.9) * (1 - 0.6 * k)
    ga = K.lalka(st, t, "gates81", "gates81", X_GATES, flip=-1, przod=(lambda szk: A.siega(szk["punkt"](232, 196), t, t_c - 0.1, t_c + 0.3)(szk)), tyl=8, lean=lean,
                 mina=[(0, "neutral"), (t_sh, "zdziwienie"), (t_sh + 0.8, "neutral"), (t_c + 0.5, "radosc")], mowi=(t_c + 0.3, t_q + 0.2),
                 kiwa=5 * A.puls(t, t_sh, 0.05, 0.1, 0.3))
    R.kartki_leca(st, t + 2.6, 0.0, (640, 560), 16, W.P_PRZOD + 0.006, seed=3)
    # ostatnia kartka ląduje na głowie i zsuwa się
    gx, gy = ga["punkt"](150, 70)
    if t < t_sh:
        x, y, r = gx + 26 * math.sin((t - t_sh) * 4), gy - 150 * (t_sh - t), 20 * math.sin((t - t_sh) * 5)
    else:
        z = A.okno(t, t_sh + 0.55, t_sh + 1.4)
        x, y, r = gx + 70 * z, gy - 4 + 300 * z * z, 8 + 70 * z
    if y < 700:
        st.put(KL.spr("ostatnia kartka", R.kartka(110, 84, linie=4, seed=627)), x, y, ga["p"] + 0.003, h=34, anchor=(0.5, 0.8), rot=r, shadow=(2, 4, 4, 0.35), z=0.2)
    if t >= t_c + 0.2:
        q = A.ruch(A.okno(t, t_c + 0.2, t_c + 0.6), 0.0, 0.12)
        W.rzecz(st, t, "dymek", R.dymek(), 820, 356, 150 * max(0.05, q), W.P_LALKI + 0.006, anchor=(0.12, 1.0))
        if t > t_c + 0.6:
            for i in range(3):
                st.put(W.Z0.prop("kulka"), 880 + 34 * i, 286 - 5 * abs(math.sin(t * 5 + i)), W.P_LALKI + 0.008, h=13, tint=(0.35, 0.3, 0.32), shadow=None, anchor=(0.5, 0.5))
    W.swiatlo(st, w, t, extra=(1.05, 0.98, 0.9))


def s_wez_krzyk(st, w, t, T):
    """Z: Jobs ściska gazetę o Windows; na „exploded” zgniata ją i łapie kubek; na „down” krzyczy, nitka jak struna; na „immediately” drganie
    pędzi po nitce za kadr."""
    t_e, t_d, t_i = sl("wez_krzyk", "exploded"), sl("wez_krzyk", "down"), sl("wez_krzyk", "immediately")
    A.kadr(st, t, T, "PS", na=(560, 420), do=(540, 436), typ_do="Z", ruch_="przejazd", od=t_e, przez=t_d - t_e, seed=15, wstrzas=[(t_e, 7.0), (t_d, 7.0), (t_i, 9.0)],
           wejscie=(50, 0, 0.5))
    scena(st, w, t)
    widzowie(st, t, kul=t_e, kogo=PRAWI)
    t_k = t_e + 0.75  # kubek ze stołu
    kub0 = (640, 556)
    ma = t >= t_k
    if t < t_e + 0.1:
        przod = lambda szk: szk["punkt"](236, 236)  # noqa: E731
    elif t < t_k + 0.45:
        przod = A.siega(kub0, t, t_e + 0.35, t_k, t_k, t_k + 0.4, kat0=100)
    else:
        przod = R.cel_kubka("usta")
    if t_k <= t < t_k + 0.45:
        q = A.gladko(A.okno(t, t_k, t_k + 0.4))
        przod = lambda szk: tuple(a + (b - a) * q for a, b in zip(kub0, szk["punkt"](216, 160)))  # noqa: E731
    trz = 2.2 * math.sin(t * 47) * (t_e <= t < t_e + 0.5 or t >= t_d)
    jobs = K.lalka(st, t, "jobs83", "jobs83", 556, flip=1, przod=przod, tyl=lambda szk: szk["punkt"](226, 262) if t < t_e + 0.1 else szk["punkt"](60, 330),
                   mina=[(0, "zdziwienie"), (t_e - 0.05, "zlosc")], mowi=(t_d - 0.15, T - 0.9), lean=trz + 5 * A.okno(t, t_d - 0.1, t_d + 0.1),
                   hop=0, kiwa=-7 * A.puls(t, t_e, 0.08, 0.3, 0.4))
    if t < t_e + 0.1:
        W.w_dloni(st, t, "gazeta", R.gazeta(), jobs, (0.3, 0.55), 118, rot=-6)
    else:
        x, y, r = R.lot(t, t_e + 0.1, 0.55, jobs["punkt"](236, 236), (820, 672), 90, 560)
        st.put(KL.spr("kula gazety", R.kula_papieru()), x, y, W.P_PRZOD + 0.004, h=34, anchor=(0.5, 0.5), rot=r, shadow=(3, 4, 4, 0.35))
    if ma:
        b, p = R.kubek_w_dloni(st, t, "kubek", jobs, "usta" if t > t_k + 0.2 else "nisko")
    else:
        b, p = R.kubek_stoi(st, t, "kubek", *kub0, W.P_PRZOD + 0.003, rot=10), W.P_PRZOD + 0.003
    n = A.okno(t, t_d - 0.1, t_d + 0.05)
    f = A.okno(t, t_i, t_i + 0.75)
    R.nitka(st, b, (1420, 330), W.P_PRZOD + 0.003, zwis=70 * (1 - n), drg=3 * n + 16 * (0 < f < 1), fala=f if 0 < f < 1 else None, t=t, gr=4)
    W.swiatlo(st, w, t, extra=(1.08, 0.94, 0.88))


def s_sas_sam(st, w, t, T):
    """PO: drzwi się otwierają, Gates wchodzi sam; na „alone” ludzie robią szpaler; na „ten” odwracają głowy; na „destroyed” ktoś wyciąga popcorn."""
    t_a, t_10, t_d = sl("sas_sam", "alone"), sl("sas_sam", "ten"), sl("sas_sam", "destroyed")
    A.kadr(st, t, T, "PO", na=(700, 372), do=(596, 372), ruch_="panorama", seed=17, wejscie=(-110, 0, 1.0))
    scena(st, w, t, drzwi=A.gladko(A.okno(t, 0.0, 0.55)), stol=False)
    ch = A.chod(t, (0.3, 1138), (t_a, 1040), (T - 0.2, 560), krok=6, pochyl=2)
    gx = ch["x"]
    q = A.gladko(A.okno(t, t_a, t_a + 0.6))
    # szpaler wzdłuż drogi Gatesa: najpierw stoją w kupie, na „alone” robią miejsce; głowy odwracają się za nim
    pop = None
    for i, (key, _, h) in enumerate(LUDZIE):
        x0 = 356 + 66 * i
        t_o = t_10 + 0.05 * i
        f = (1 if gx > x0 else -1) if t > t_o else 1
        je = key == "apple3"
        szk = K.lalka(st, t, f"widz {key}", key, x0 + 22 * (1 - q) * (1 if i % 2 else -1), h=h, rzad="przy_scianie", y=W.STOPY - 8 - 24 * q - 6 * (i % 2), glebia=0.1 * i, flip=f,
                      przod=A.siega(lambda szk: szk["punkt"](214, 268), t, t_d - 0.25, t_d + 0.12) if je else 9, tyl=8,
                      mina=[(0, "neutral"), (t_o, "radosc" if je else ("zdziwienie", "neutral", "strach")[i % 3])], kiwa=4 * math.sin(t * 1.3 + i) + (6 * math.sin(t * 10) if je and t > t_d else 0))
        pop = szk if je else pop
    K.lalka(st, t, "gates81", "gates81", flip=-1, przod=8 + 10 * math.sin(t * 6), tyl=8 - 10 * math.sin(t * 6), rzad=("korytarz", "lalki", A.gladko(A.okno(t, 0.35, 0.9))), **ch)
    K.lalka(st, t, "jobs83", "jobs83", 238, flip=1, mina="zlosc", przod=lambda szk: szk["punkt"](196, 330), tyl=lambda szk: szk["punkt"](92, 330), lean=2 * math.sin(t * 6))
    if t >= t_d - 0.12:
        W.w_dloni(st, t, "popcorn", popcorn(), pop, (0.5, 0.62), 60)
        for i in range(6):
            dt = t - t_d - 0.12 * i
            if 0 < dt < 0.6:
                x, y = pop["przod"]["dlon"]
                st.put(W.Z0.prop("kulka"), x + (i - 2.5) * 48 * dt, y - 40 - 120 * dt + 260 * dt * dt, pop["p"] + 0.003, h=11, tint=(1.0, 0.95, 0.78), anchor=(0.5, 0.5), shadow=None)
    W.swiatlo(st, w, t, extra=(1.05, 0.98, 0.9))


@KL.klocek
def popcorn(h=96, seed=629):
    """Pudełko popcornu w paski."""
    w = 70
    parts = [(KL.P([(4, 26), (w - 4, 26), (w - 12, h), (12, h)]), R.KREM, dict(edge=1))]
    for i in range(3):
        a = 10 + i * 20
        parts.append((KL.P([(a, 26), (a + 10, 26), (a + 8, h), (a + 3, h)]), R.NITKA, dict(kind="gladki", cien=0.1)))
    for i, (x, y) in enumerate(((12, 20), (24, 13), (36, 18), (48, 12), (58, 20), (30, 7), (43, 5))):
        parts.append((KL.E(x, y, 9, 8), (250, 238, 200), dict(edge=1)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def willa_mini(swieci=False, seed=631):
    """Willa sąsiada Xeroksa w dymku (arkusz 200 × 120)."""
    k = (120, 132, 156)
    im = KL.sklej(200, 120, [(KL.R(20, 50, 140, 116), k, dict(edge=1)), (KL.P([(10, 54), (80, 22), (150, 54)]), (74, 80, 104), dict(edge=1)), (KL.R(134, 26, 180, 116), KL.sh(k, 0.9), dict(edge=1)),
                             (KL.P([(126, 30), (157, 2), (188, 30)]), (74, 80, 104), dict(edge=1)), (KL.R(34, 84, 56, 116), (90, 66, 52)), (KL.R(70, 84, 94, 104), (255, 226, 140)), (KL.R(148, 44, 166, 64), (255, 226, 140)),
                             (KL.R(24, 58, 130, 80), (176, 40, 38) if swieci else (84, 78, 88), dict(kind="gladki", edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (77, 69), "XEROX", 19, (255, 244, 220) if swieci else (120, 114, 122), waga=900))


def s_sas_zdanie(st, w, t, T):
    """Z: Gates i Jobs twarzą w twarz nad stołem z nitką; na „calm” Gates kładzie dłoń na stole; na „neighbor” dymek z haka wypełnia się
    obrazkiem willi; na „Xerox” zapala się na niej napis."""
    t_c, t_n, t_x = sl("sas_zdanie", "calm"), sl("sas_zdanie", "neighbor"), sl("sas_zdanie", "Xerox")
    A.kadr(st, t, T, "PS", na=(620, 420), do=(786, 384), typ_do="Z", ruch_="przejazd", od=t_c, przez=t_n - t_c, seed=19)
    scena(st, w, t)
    widzowie(st, t, patrz=640, kogo=LUDZIE[1:])
    K.lalka(st, t, "jobs83", "jobs83", 452, flip=1, przod=lambda szk: szk["punkt"](200, 330), tyl=lambda szk: szk["punkt"](96, 330), lean=5,
            mina=[(0, "zlosc"), (t_n + 0.3, "neutral"), (t_x, "zdziwienie")], kiwa=2 * math.sin(t * 5))
    K.lalka(st, t, "gates81", "gates81", 756, flip=-1, przod=A.siega((693, 565), t, t_c - 0.15, t_c + 0.3), tyl=8, lean=2 * math.sin(t * 2.4),
            mina=[(0, "neutral"), (t_x + 0.2, "radosc")], mowi=(t_c + 0.2, T - 0.3))
    a = R.kubek_stoi(st, t, "kubek lewy", 560, 556, W.P_PRZOD + 0.003, rot=84)
    b = R.kubek_stoi(st, t, "kubek prawy", 668 + 60, 556, W.P_PRZOD + 0.003, rot=-84)
    del a, b
    R.nitka(st, (575, 556), (713, 556), W.P_PRZOD + 0.004, zwis=8 + 2 * math.sin(t * 2), t=t, gr=3)
    q = A.ruch(A.okno(t, 0.1, 0.5), 0.0, 0.1)
    W.rzecz(st, t, "dymek", R.dymek(320, 200), 812, 352, 172 * max(0.05, q), W.P_LALKI + 0.006, anchor=(0.12, 1.0))
    if t < t_n:
        for i in range(3 * (t > 0.45)):
            st.put(W.Z0.prop("kulka"), 880 + 34 * i, 262 - 5 * abs(math.sin(t * 5 + i)), W.P_LALKI + 0.008, h=13, tint=(0.35, 0.3, 0.32), shadow=None, anchor=(0.5, 0.5))
    else:
        k = A.ruch(A.okno(t, t_n, t_n + 0.35), 0.0, 0.12)
        W.rzecz(st, t, "willa w dymku", willa_mini(t >= t_x), 915, 326, 122 * max(0.05, k), W.P_LALKI + 0.008, anchor=(0.5, 1.0))
        if t >= t_x:
            st.put(W.J.glow(), 900, 270, W.P_LALKI + 0.009, w=200, anchor=(0.5, 0.5), mode="add", alpha=0.3 + 0.3 * A.puls(t, t_x, 0.04, 0.1, 0.4), shadow=None, tint=(1.0, 0.4, 0.3))
    W.swiatlo(st, w, t, extra=(1.05, 0.98, 0.9))


def s_sas_remis(st, w, t, T):
    """PP: obaj ciągną tę samą nitkę; na „innocent” mają na czołach maski; na „Windows” Gates przytula okno; na „Mac” Jobs przytula komputer."""
    t_in, t_w, t_m = sl("sas_remis", "innocent"), sl("sas_remis", "Windows"), sl("sas_remis", "Mac")
    A.kadr(st, t, T, "PP", na=(640, 392), do=(640, 436), typ_do="PB", ruch_="przejazd", od=0.2, przez=t_in, seed=21, wstrzas=[(t_in, 4.0)])
    scena(st, w, t, stol=False)
    widzowie(st, t, patrz=640)
    cg = 13 * math.sin(t * 2.6)  # przeciąganie
    maski = t >= t_in
    kw = {}
    jobs = K.lalka(st, t, "jobs83", "jobs83_czolo" if maski else "jobs83", 492 + cg, flip=1, lean=-9 + 2 * math.sin(t * 9), mina=[(0, "zlosc"), (t_in, "zdziwienie"), (t_in + 0.6, "zlosc")],
                   przod=lambda szk: szk["punkt"](262, 262), tyl=(lambda szk: A.siega(szk["punkt"](150, 330), t, t_m - 0.3, t_m, kat0=60)(szk)), hop=0, **kw)
    gates = K.lalka(st, t, "gates81", "gates81_czolo" if maski else "gates81", 790 + cg, flip=-1, lean=9 + 2 * math.sin(t * 8 + 1), mina=[(0, "zlosc"), (t_in, "zdziwienie"), (t_in + 0.6, "zlosc"), (t_w, "radosc")],
                    przod=lambda szk: szk["punkt"](262, 262), tyl=(lambda szk: A.siega(szk["punkt"](150, 330), t, t_w - 0.3, t_w, kat0=60)(szk)))
    a, b = jobs["przod"]["dlon"], gates["przod"]["dlon"]
    R.nitka(st, a, b, W.P_LALKI + 0.005, zwis=0, drg=3 + 3 * abs(math.sin(t * 2.6)), t=t, gr=4)
    if t >= t_w - 0.1:
        k = A.ruch(A.okno(t, t_w - 0.1, t_w + 0.25), 0.0, 0.12)
        x, y = gates["punkt"](106, 336)
        W.rzecz(st, t, "okno Gatesa", R.okno_ui(200, 150), x, y + 40 * (1 - k), 86 * max(0.1, k), W.P_LALKI + 0.0045, anchor=(0.5, 0.5), rot=8)
    if t >= t_m - 0.1:
        k = A.ruch(A.okno(t, t_m - 0.1, t_m + 0.25), 0.0, 0.12)
        x, y = jobs["punkt"](106, 340)
        W.rzecz(st, t, "Mac Jobsa", R.mac("jasny"), x, y + 40 * (1 - k), 90 * max(0.1, k), W.P_LALKI + 0.0045, anchor=(0.5, 0.5), rot=-7)
    W.swiatlo(st, w, t, extra=(1.05, 0.98, 0.9))
