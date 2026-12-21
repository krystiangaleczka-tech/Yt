"""Miejsce: laboratorium na Stanfordzie, 2004 (PLAN_MIEJSC: stanford04).

Paleta: piaskowiec, czerwień kardynalska, beż. Beżowa ściana z kardynalskim pasem, z lewej drzwi na korytarz,
zielona tablica z kredą (F = m·a i gryzmoły wzorów), z prawej okno na łuki z piaskowca; stół roboczy z PC, monitorem
CRT i stosem czterech kart GeForce połączonych taśmami. Ian Buck (szary sweter, okulary), naukowczyni w białym
fartuchu (sceptyczka). Werbunek Bucka (buck_rekrutacja) gra na dziedzińcu pod arkadami: stanford_zewn04.
Ujęcia: stanford_buck, stanford_haki (Akt II).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "stanford04"
BEZ, KARDYNAL, PIASKOWIEC = (222, 206, 172), (150, 30, 40), (206, 176, 128)
DRZWI = (70, 300, 210, 598)
TABLICA = (290, 230, 720, 500)
WZOR = (470, 420)  # środek wzoru F = m·a na tablicy (na wysokości piersi: Buck sięga)
OKNO = (930, 150, 1190, 400)
STOL_X, STOL_H = 960, 150  # stół 735–1185, blat na y 560
FU_STOS, FU_PC, FU_MON = 0.1, 0.52, 0.84
X_BUCK, X_BUCK_TAB, X_NAUK, X_JEN = 690, 300, 880, 150


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, BEZ, wzor="panele", wzor_kolor=KL.sh(BEZ, 0.94), gzyms=(-6, PIASKOWIEC),
                     boazeria=(470, KARDYNAL, "listwy"), cokol=(566, KL.sh(PIASKOWIEC, 0.7)),
                     otwory=[("okno", OKNO), ("drzwi", DRZWI)], opaska=PIASKOWIEC, x0=W.SC_X0, y0=W.SC_Y0, seed=1301)


@KL.klocek
def stos_kart(seed=1303):
    """Stos czterech kart GeForce na dystansach (arkusz 150 × 120): zielone PCB z napisem GEFORCE na każdej karcie, czarne
    radiatory z prawej, szare taśmy z boku. Reżyser 18.12.2026: napis był jeden, 9 px na arkuszu (ok. 7 px w kadrze),
    rozmazany — „nie wiadomo, że to są” karty; teraz każda karta ma czytelny napis na gładkim polu."""
    w, h = 150, 120
    parts = []
    for i in range(4):
        y = 8 + i * 28
        parts += [(KL.R(0, y, w - 22, y + 20), (30, 120, 60), dict(edge=2, kind="gladki")),
                  (KL.R(90, y - 5, 124, y + 6), (36, 38, 42), dict(edge=1)),
                  (KL.R(w - 22, y + 3, w - 4, y + 15), (170, 172, 176), dict(edge=1))]
        parts += [(KL.R(10, y + 20, 16, y + 28), (150, 150, 156)), (KL.R(w - 40, y + 20, w - 34, y + 28), (150, 150, 156))]
    parts.append((KL.R(w - 8, 10, w, h - 4), (186, 188, 192), dict(edge=1)))  # pionowa taśma z boku
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(4):
            KL.napis(d, (45, 8 + i * 28 + 11), "GEFORCE", 15, (236, 255, 236), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def wtyk(seed=1305):
    return KL.sklej(20, 14, [(KL.R(0, 0, 20, 14), (60, 60, 66), dict(edge=1)), (KL.R(2, 3, 18, 6), (200, 200, 206))], seed)


@KL.klocek
def ekran_planety(faza, seed=1307):
    """Ekran CRT (arkusz 150 × 104): symulacja — słońce i trzy planety na orbitach (faza 0..71 → kąt)."""
    w, h = 150, 104
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (10, 16, 36), dict(kind="gladki"))], seed)

    def rys(d):
        cx, cy = w / 2, h / 2 + 4
        for r, kol, v in ((22, (120, 200, 255), 3.0), (36, (240, 150, 80), 1.8), (48, (150, 230, 140), 1.1)):
            d.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], outline=(70, 90, 130, 200), width=1)
            a = faza * 0.09 * v
            px, py = cx + r * math.cos(a), cy + r * 0.6 * math.sin(a)
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=kol + (255,))
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 220, 90, 255))
        KL.napis(d, (w / 2, 10), "PHYSICS", 10, (150, 220, 255), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def maska_pixels(seed=1309):
    """Papierowa maska z kolorowych pikseli (arkusz 180 × 96) z napisem PIXELS — przebranie dla wzoru."""
    w, h = 180, 96
    parts = [(KL.R(0, 0, w, h), (240, 236, 222), dict(kind="gladki", edge=2))]
    kol = ((220, 70, 70), (70, 170, 90), (70, 110, 210), (240, 200, 70), (200, 90, 180), (80, 200, 210))
    for i in range(9):
        for j in range(4):
            # gładkie kwadraty z ciemną fugą (siatka pikseli): z fakturą papieru wyglądały na rozmazane plamy (reżyser 18.12.2026)
            parts.append((KL.R(8 + i * 18.5, 8 + j * 16, 24 + i * 18.5, 22 + j * 16), kol[(i * 3 + j * 5) % 6], dict(kind="gladki", edge=1)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        d.rectangle([w / 2 - 50, h - 28, w / 2 + 50, h - 6], fill=(30, 30, 34, 255))
        KL.napis(d, (w / 2, h - 17), "PIXELS", 16, (250, 250, 250), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def szkic(seed=1311):
    """Szkic Jensena na dużej kartce (arkusz 220 × 140): karta graficzna → kolba, podpis GPU → SCIENCE."""
    w, h = 220, 140
    parts = [(KL.R(0, 0, w, h), (248, 246, 236), dict(kind="gladki", edge=2)),
             (KL.R(20, 34, 90, 70), (40, 130, 70), dict(edge=1)), (KL.R(40, 30, 64, 42), (40, 40, 44)),
             (KL.P([(160, 26), (176, 26), (176, 50), (196, 86), (140, 86), (160, 50)]), (200, 230, 250), dict(edge=2)),
             (KL.P([(147, 72), (189, 72), (196, 86), (140, 86)]), (110, 210, 140))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        d.line([(98, 54), (134, 54)], fill=(40, 40, 44, 255), width=4)
        d.polygon([(134, 46), (146, 54), (134, 62)], fill=(40, 40, 44, 255))
        KL.napis(d, (w / 2, 116), "GPU → SCIENCE", 20, (30, 30, 34), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, otwarcie=0.0, monitor=True):
    """Sala: drzwi (otwarcie 0..1), tablica z wzorami, okno na łuki, stół z PC, monitorem i stosem kart.
    monitor=False: ujęcie nie pokazuje prawego końca stołu — monitor stoi tam samo, bez kontroli „stoi na”."""
    W.okno(st, OKNO, KL.okno(OKNO[2] - OKNO[0], OKNO[3] - OKNO[1], PIASKOWIEC, szpr=(3, 2), seed=1313),
           KL.widok(OKNO[2] - OKNO[0] + 160, 300, "luki", "dzien", seed=1315))
    W.drzwi(st, DRZWI, KL.drzwi(DRZWI[2] - DRZWI[0], DRZWI[3] - DRZWI[1], (140, 104, 70), styl="szyba", seed=1317),
            KL.widok(320, 340, "luki", "dzien", seed=1319), otwarcie=otwarcie)
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "linoleum" if False else "kafle", (196, 188, 166), (182, 174, 152), seed=1321))
    x0, y0, x1, y1 = TABLICA
    notatki = (("PV = nRT", 0.2, 0.16, 22, (230, 236, 226)), ("dx/dt = v", 0.62, 0.14, 20, (230, 236, 226)),
               ("E = mc²", 0.84, 0.32, 20, (230, 236, 226)), ("F = m·a", (WZOR[0] - x0) / (x1 - x0), (WZOR[1] - y0) / (y1 - y0), 54, (246, 246, 236)))
    W.deko(st, "tablica", KL.tablica(x1 - x0, y1 - y0, "zielona", rama_kol=(150, 112, 70), notatki=notatki, seed=1323), (x0 + x1) / 2, y0,
           w=x1 - x0, oprocz=("maska PIXELS",))  # maska PIXELS zasłania wzór celowo (stanford_haki: „hiding physics”)
    W.deko(st, "proporczyk", KL.plakat(90, 150, KARDYNAL, "LAB", motyw="pasy", akcent=PIASKOWIEC, seed=1325), 830, 160, h=130, rot=-3)
    for x in (380, 900):
        W.lampa(st, t, x, KL.lampa("jarzeniowka", (214, 210, 200)), h=56, y=-10, seed=1327 + x, swiatlo_=(1.0, 0.97, 0.9), alpha=0.2, w_swiatla=640)
    W.mebel(st, t, "stół roboczy", "st_stol", KL.stol(540, 180, blat=(200, 186, 156), nogi=(120, 124, 130), styl="metal", seed=1329), STOL_X,
            STOL_H, rzad="przod")
    W.na_meblu(st, t, "stos kart", stos_kart(), "stół roboczy", FU_STOS, 92)
    W.na_meblu(st, t, "pc", KL.komputer(110, 230, seed=1331), "stół roboczy", FU_PC, 120)
    if monitor:
        mon = W.na_meblu(st, t, "monitor CRT", KL.monitor(200, 180, seed=1333), "stół roboczy", FU_MON, 120)
    else:
        u = K.uk(st, t)
        mx, my = u.powierzchnia("stół roboczy", "blat", FU_MON)
        a = W.ark("monitor CRT", KL.monitor(200, 180, seed=1333))
        mon = u.rzecz("monitor CRT", a, mx, my, u.obiekty["stół roboczy"]["p"] + 0.002, (a.srodek, a.dol), 120)
    W.rampa(st)
    return mon


def gniazdo_pc(st, t):
    """Gniazdo taśmy w boku PC (lewy bok, na wysokości 2/3)."""
    x, y = K.uk(st, t).powierzchnia("stół roboczy", "blat", FU_PC)
    return x - 30, y - 70


def wtyk_stosu(st, t):
    """Gniazdo w lewym boku stosu kart — od strony Bucka (w zasięgu ręki)."""
    x, y = K.uk(st, t).powierzchnia("stół roboczy", "blat", FU_STOS)
    return x - 34, y - 30


def tasma(st, t, a, b, p):
    """Szara taśma z PC do punktu b (zwisa lekkim łukiem)."""
    pts = [(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k + 26 * math.sin(math.pi * k)) for k in (0, 0.25, 0.5, 0.75, 1.0)]
    st.line(pts, p, width=5, color=(170, 172, 178))


def naukowczyni(st, t, ramiona=0.0, kreci=0.0, mina="neutral", **kw):
    """Naukowczyni przy stole (patrzy w lewo); ramiona 0..1 — krzyżuje ręce na piersi; kreci — kręci głową."""
    def rece(reka):
        def f(szk):
            bx, by = szk["bark_przod"]
            return bx - 6 + (4 if reka == "tyl" else -4), by + 38
        return f
    przod = A.siega(rece("przod"), t, -2, -1.9) if ramiona >= 1 else (8 if ramiona <= 0 else rece("przod"))
    tyl = rece("tyl") if ramiona > 0 else 8
    kiwa = 7 * math.sin(t * 13) * kreci
    return K.lalka(st, t, "naukowczyni", "naukowczyni", kw.pop("x", X_NAUK), flip=-1, przod=przod if ramiona > 0 else 8, tyl=tyl, mina=mina,
                   kiwa=kiwa, **kw)


def s_stanford_buck(st, w, t, T):
    """PP najazd: STANFORD, 2004; Buck przy stosie kart od pierwszej klatki sięga po wtyk taśmy (kamera schodzi za dłonią); na „Ian Buck” podpis; na „hacked” wpina ostatnią taśmę,
    diody kart zapalają się; na „science” na monitorze krążą planety, Buck unosi pięść."""
    t_ian, t_hack, t_sci = sl("stanford_buck", "Ian"), sl("stanford_buck", "hacked"), sl("stanford_buck", "science")
    A.kadr(st, t, T, "PP", na=(720, 420), ruch_="dojazd", seed=97, wejscie=(0, -50, 0.9))
    mon = scena(st, w, t)
    gn, ws = gniazdo_pc(st, t), wtyk_stosu(st, t)
    p_t = W.P_PRZOD + 0.004
    t_w0, t_w1 = t_hack - 0.9, t_hack  # Buck podnosi wtyk z blatu i wpina go w stos
    if t < t_w1:
        cel = lambda szk: (szk["przod"]["dlon"] if "przod" in szk else ws)  # noqa: E731
        lezy = (ws[0] + 10, ws[1] + 24)  # wtyk leży na blacie przed stosem
        przod = A.siega(lezy, t, -0.1, 0.35, kat0=10, luk=0)
        if t >= t_w0 - 0.4:
            q = A.gladko(A.okno(t, t_w0, t_w1))
            przod = (lezy[0] + (ws[0] - lezy[0]) * q, lezy[1] + (ws[1] - lezy[1]) * q)
        del cel
    else:
        przod = A.siega(ws, t, t_w1 - 1, t_w1 - 0.99, t_w1 + 0.1, t_w1 + 0.45, kat0=10, luk=0)
    piesc = A.ruch(A.okno(t, t_sci, t_sci + 0.3), 0.0, 0.1)
    if t >= t_sci:
        przod = 10 + 130 * piesc
    bk = K.lalka(st, t, "buck", "buck", X_BUCK, flip=1, przod=przod, tyl=8, mina=[(0.0, "neutral"), (t_sci, "radosc")],
                 kiwa=-5 * A.okno(t, t_hack - 0.2, t_hack + 0.2))
    if bk is not None and t < t_w1:
        if t >= t_w0 - 0.4:
            hx, hy = bk["przod"]["dlon"]
            tasma(st, t, gn, (hx, hy), p_t)
            W.w_dloni(st, t, "wtyk taśmy", wtyk(), bk, (0.1, 0.5), 12, napis=False)
        else:
            tasma(st, t, gn, (ws[0] + 10, ws[1] + 24), p_t)
            W.rzecz(st, t, "wtyk taśmy", wtyk(), ws[0] + 10, ws[1] + 30, 12, W.P_PRZOD + 0.004)
    elif t >= t_w1:
        tasma(st, t, gn, ws, p_t)
        W.rzecz(st, t, "wtyk taśmy", wtyk(), ws[0], ws[1] + 6, 12, W.P_PRZOD + 0.004, anchor=(1.0, 0.5))
    if t >= t_hack:  # diody kart
        x, y = K.uk(st, t).powierzchnia("stół roboczy", "blat", FU_STOS)
        for i in range(4):
            if t >= t_hack + 0.08 * i:
                st.put(W.J.glow(), x - 24, y - 84 + 28 * i, W.P_PRZOD + 0.006, w=60, anchor=(0.5, 0.5), mode="add", alpha=0.5, shadow=None,
                       tint=(0.4, 1.0, 0.5))
    # monitor: przed „science” szum, potem symulacja planet
    ex, ey = mon(100, 68)
    faza = int(t * 12) if t >= t_sci else 0
    if t >= t_sci:
        st.put(KL.spr(f"planety {faza}", ekran_planety(faza)), ex, ey, W.P_PRZOD + 0.02, h=106 * mon.k, anchor=(0.5, 0.5), shadow=None)
        st.put(W.J.glow(), ex, ey, W.P_PRZOD + 0.021, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.18 * A.okno(t, t_sci, t_sci + 0.3),
               shadow=None, tint=(0.6, 0.8, 1.0))
    naukowczyni(st, t, ramiona=1.0, mina="neutral")
    W.zawieszka_czas(st, t, "STANFORD, 2004", t0=0.15, trwanie=2.4, x=420, y=120)
    W.podpis(st, t, "IAN BUCK · PhD STUDENT", X_BUCK, 330, t0=t_ian, trwanie=1.8)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 1.0, 0.95))


MASKA = (WZOR[0] - 100, WZOR[1])  # lewy brzeg maski PIXELS przyłożonej do wzoru


def maska_na_tablicy(st, t):
    """Maska PIXELS przyłożona na wzór F = m·a (od „hiding” w stanford_haki do końca sceny)."""
    W.rzecz(st, t, "maska PIXELS", maska_pixels(), MASKA[0], MASKA[1], 112, W.P_DEKO + 0.006, anchor=(0.04, 0.5), rot=-2)


def s_stanford_haki(st, w, t, T):
    """Z na tablicy: Buck podchodzi do wzoru F = m·a i rozkłada maskę PIXELS; tuż po „physics” przykłada ją na wzór
    (dopiero gdy stoi przy tablicy); na „fake” naukowczyni marszczy brwi, krzyżuje ręce i kręci głową."""
    t_phy, t_fake = sl("stanford_haki", "physics"), sl("stanford_haki", "fake")
    A.kadr(st, t, T, "Z", na=(605, 400), ruch_="dojazd", seed=98)
    scena(st, w, t, monitor=False)
    ch = A.chod(t, (0.0, X_BUCK), (0.85, X_BUCK_TAB), krok=7, pochyl=2)
    t_m = t_phy + 0.25  # maska przyłożona (Buck stoi przy tablicy od 0,85 s)
    cel_m = MASKA  # lewy brzeg maski (chwyt) — maska w prawo od dłoni, z dala od twarzy
    if t < t_m:
        przod = A.siega(cel_m, t, t_m - 0.4, t_m, kat0=20, luk=0)
    else:
        przod = A.siega(cel_m, t, t_m - 1, t_m - 0.99, t_m + 0.35, t_m + 0.7, kat0=20, luk=0)
    bk = K.lalka(st, t, "buck", "buck", flip=1, przod=przod, tyl=8, mina=[(0.0, "neutral")], **ch)
    if t < t_m and bk is not None:
        # złożona karta w drodze, rozkłada ją, zanim przyłoży — nie zasłania stosu kart ani naukowczyni
        k = A.gladko(A.okno(t, t_m - 0.6, t_m - 0.25))
        W.w_dloni(st, t, "maska PIXELS", maska_pixels(), bk, (0.04, 0.5), 40 + 72 * k)
    elif t >= t_m:
        maska_na_tablicy(st, t)
    zl = A.okno(t, t_fake, t_fake + 0.4)
    naukowczyni(st, t, ramiona=zl, kreci=A.okno(t, t_fake + 0.2, t_fake + 0.4) * (1 - A.okno(t, t_fake + 1.2, t_fake + 1.5)),
                mina=[(0.0, "neutral"), (t_fake, "zlosc")])
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 1.0, 0.95))
