"""Miejsce: gabinet Dona Valentine'a w Sequoia Capital, Menlo Park 1993, dzień (PLAN_MIEJSC: sequoia93).

Paleta: mahoń boazerii i biurka, butelkowa zieleń ściany i klosza lampki bankierskiej, mosiądz. Valentine siedzi
w wysokim fotelu za biurkiem (twarzą w lewo, do drzwi), telefon z kablem stoi po jego prawej ręce, lampka na końcu
blatu. Młody Jensen wchodzi z lewej i staje przy lewym rogu biurka. Ujęcia: valentine_tel, valentine_pitch,
valentine_grozba (Akt I).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "sequoia93"
OKNO = (300, 110, 620, 380)
ZIELEN, MAHON, MOSIADZ = (50, 98, 74), (122, 62, 40), (204, 170, 92)
BIURKO_X, BIURKO_H = 820, 150
SIEDZISKO_Y = 588  # siedzisko fotela Valentine'a (biodra schowane za biurkiem)
X_VAL, X_JEN = 890, 555
FU_TEL, FU_CZEK0, FU_CZEK1 = 0.74, 0.56, 0.1
H_TEL, H_CZEK = 40, 38
# kartki biznesplanu: gdzie lądują na podłodze (x, y, obrót) — za rampą, z lewej strony biurka
LADUJA = ((352, 648, -14), (418, 664, 9), (470, 640, -5), (520, 668, 16), (566, 652, -10), (392, 628, 22), (446, 672, -20),
          (502, 634, 4), (330, 670, 12))


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, ZIELEN, wzor="pasy", wzor_kolor=KL.sh(ZIELEN, 0.9), gzyms=(-6, MOSIADZ),
                     boazeria=(400, MAHON, "plyciny"), cokol=(566, (60, 30, 22)), otwory=[("okno", OKNO)],
                     opaska=KL.sh(MAHON, 0.85), x0=W.SC_X0, y0=W.SC_Y0, seed=193)


@KL.klocek
def tablica_firmy(w=300, h=120, seed=501):
    """Mosiężna tablica SEQUOIA CAPITAL z sylwetką sekwoi."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), MOSIADZ, dict(edge=2, shade=0.15)), (KL.R(8, 8, w - 8, h - 8), (30, 62, 46), dict(kind="gladki", edge=1)),
                         (KL.P([(48, 22), (24, 72), (40, 72), (20, 100), (76, 100), (56, 72), (72, 72)]), (120, 160, 100), dict(edge=1)),
                         (KL.R(44, 100, 52, 108), (120, 90, 60))], seed)

    def rys(d):
        KL.napis(d, (w * 0.6, h * 0.38), "SEQUOIA", 34, (232, 206, 130), waga=900)
        KL.napis(d, (w * 0.6, h * 0.7), "CAPITAL", 26, (232, 206, 130), waga=700)
    return KL.warstwa(im, rys)


@KL.klocek
def podkladka(w=200, h=14, seed=503):
    """Podkładka do pisania z zielonej skóry (płasko na blacie)."""
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (40, 84, 62), dict(edge=1)), (KL.R(0, 0, 18, h), MAHON), (KL.R(w - 18, 0, w, h), MAHON)], seed)


@KL.klocek
def kartka(tytul=False, seed=505):
    """Kartka biznesplanu: linijki tekstu, na pierwszej tytuł."""
    w, h = 64, 84
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (248, 246, 238), dict(kind="gladki", edge=1, contrast=0.4))], seed)

    def rys(d):
        y0 = 34 if tytul else 10
        if tytul:
            KL.napis(d, (w / 2, 13), "BUSINESS", 11, (40, 50, 90), waga=900)
            KL.napis(d, (w / 2, 25), "PLAN", 11, (40, 50, 90), waga=900)
        for i, y in enumerate(range(y0, h - 6, 7)):
            d.line([(8, y), (w - 8 - 10 * (i % 3 == 2), y)], fill=(130, 130, 140, 200), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def czek(seed=507):
    """Czek Sequoia Capital dla NVIDII (bez kwoty: kwot rundy nie podajemy, decyzja D5)."""
    w, h = 210, 92
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (214, 232, 210), dict(kind="gladki", edge=2, contrast=0.4)),
                         (KL.R(6, 6, w - 6, h - 6), (226, 240, 222), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 22), "SEQUOIA CAPITAL", 21, (30, 80, 52), waga=900)
        KL.napis(d, (14, 52), "PAY TO:", 13, (70, 80, 70), anchor="lm", waga=700)
        KL.napis(d, (76, 52), "NVIDIA", 20, (30, 40, 60), anchor="lm", waga=900)
        d.line([(74, 63), (w - 16, 63)], fill=(110, 120, 110, 220), width=2)
        pts = [(120 + i * 6, 78 + 5 * math.sin(i * 1.7)) for i in range(12)]  # podpis
        d.line(pts, fill=(40, 50, 120, 255), width=2)
    return KL.warstwa(im, rys)


def scena(st, w, t, dzwoni=0.0):
    """Gabinet: okno na dęby z lewej, tablica firmy nad fotelem, regał z prawej; biurko z telefonem i lampką."""
    W.okno(st, OKNO, KL.okno(320, 270, KL.sh(MAHON, 0.9), szpr=(2, 2)), KL.widok(560, 460, "deby", "dzien", seed=31))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (160, 112, 70), seed=33))
    W.deko(st, "tablica SEQUOIA CAPITAL", tablica_firmy(), X_VAL - 20, 232, h=84)  # nisko: cała w PB i w Z
    W.deko(st, "obraz", KL.rama(150, 110, MOSIADZ, motyw="pejzaz", seed=35), 160, 170, h=100)
    W.mebel(st, t, "regał", "sq_regal", KL.regal(300, 500, MAHON, polki=4, seed=37), 1230, 470, rzad="przy_scianie")
    W.lampa(st, t, 760, KL.lampa("klosz", MOSIADZ), h=110, y=-30, seed=790, alpha=0.18, w_swiatla=520)
    W.mebel(st, t, "fotel", "sq_fotel", KL.fotel(240, 320, (104, 34, 30), nogi=(50, 30, 24), seed=39), X_VAL, 340,
            rzad="przy_scianie", glebia=2.0)
    W.mebel(st, t, "biurko", "sq_biurko", KL.biurko(600, 200, MAHON, styl="szuflady", uchwyt=MOSIADZ, seed=41), BIURKO_X,
            BIURKO_H, rzad="przod")
    W.na_meblu(st, t, "podkładka", podkladka(), "biurko", 0.5, 8)
    rot = 1.5 * math.sin(t * 62) * dzwoni  # drży głównie w bok: dno zostaje na blacie
    fu_drg = 0.004 * math.sin(t * 55) * dzwoni
    W.na_meblu(st, t, "telefon", KL.telefon(150, 90, (36, 34, 32)), "biurko", FU_TEL + fu_drg, H_TEL, rot=rot)
    W.na_meblu(st, t, "lampka", KL.lampka(150, (40, 92, 64)), "biurko", 0.96, 86)
    x, y = K.uk(st, t).powierzchnia("biurko", "blat", 0.96)
    st.put(W.J.glow(), x + 14, y - 50, W.P_PRZOD + 0.01, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.32, shadow=None,
           tint=(1.0, 0.9, 0.55))
    W.rampa(st)


def widelki(st, t):
    """Punkt na widełkach telefonu, w którym leży słuchawka (środek jej dołu)."""
    x, y = K.uk(st, t).powierzchnia("biurko", "blat", FU_TEL)
    return x, y - H_TEL * 0.72


def sluchawka(st, t, szk, w_dloni, rot=-70):
    """Słuchawka na widełkach albo w dłoni tylnej ręki Valentine'a; kabel do aparatu."""
    img = KL.sluchawka(180, 50, (36, 34, 32))
    wx, wy = widelki(st, t)
    if w_dloni and szk is not None:
        W.w_dloni(st, t, "słuchawka", img, szk, (0.5, 0.5), 22, rot=rot, reka="tyl", napis=False)
        hx, hy = szk["tyl"]["dlon"]
        kon = (hx + 10, hy + 26)
    else:
        W.rzecz(st, t, "słuchawka", img, wx, wy, 22, W.P_PRZOD + 0.004)
        kon = (wx + 30, wy - 4)
    # kabel spiralny: od boku aparatu do dołu słuchawki
    a = (wx + 30, wy + 16)
    n = 18
    pts = []
    for i in range(n + 1):
        k = i / n
        x = a[0] + (kon[0] - a[0]) * k
        y = a[1] + (kon[1] - a[1]) * k + 26 * math.sin(math.pi * k) * (1 if not w_dloni else 0.6)
        pts.append((x + 3 * math.sin(i * 2.6), y + 3 * math.cos(i * 2.6)))
    st.line(pts, W.P_PRZOD + 0.003, width=2.2, color=(30, 28, 26), alpha=1.0)


def valentine(st, t, **kw):
    a = dict(flip=-1, przod=10, tyl=8, y=W.y_siedzi("valentine", 312, SIEDZISKO_Y), siedzi=True)
    a.update(kw)
    return K.lalka(st, t, "valentine", "valentine", X_VAL, **a)


def dzwiek(st, t, x, y, t0, t1, p, kolor=(60, 50, 40)):
    """Kreski dzwonienia (po trzy z każdej strony), migają w rytm dzwonka."""
    if not (t0 <= t < t1) or int((t - t0) * 8) % 2:
        return
    for s in (-1, 1):
        for i in range(3):
            kat = math.radians(-30 + 30 * i)
            r0, r1 = 34, 48
            st.line([(x + s * r0 * math.cos(kat), y + r0 * math.sin(kat)), (x + s * r1 * math.cos(kat), y + r1 * math.sin(kat))],
                    p, width=3, color=kolor, alpha=0.9)


def kartki_na_podlodze(st, t, ile=len(LADUJA)):
    for i, (x, y, r) in enumerate(LADUJA[:ile]):
        W.rzecz(st, t, f"kartka {i} na podłodze", kartka(i == 0), x, y, 22, W.P_LALKI + 0.003, anchor=(0.5, 0.5), rot=r,
                sy=0.4)


def s_valentine_tel(st, w, t, T):
    """PŚ → PB: od pierwszej klatki telefon drga i dzwoni, a kamera jedzie do niego; na „called” Valentine podnosi słuchawkę (podpis DON VALENTINE); na „fund”
    odsuwa ją od ucha, a z niej wyskakuje GIVE HIM MONEY!"""
    t_call, t_don, t_fund = sl("valentine_tel", "called"), sl("valentine_tel", "Don"), sl("valentine_tel", "fund")
    A.kadr(st, t, T, "PS", na=(800, 455), do=(870, 445), typ_do="PB", ruch_="przejazd", od=0.3, przez=2.6, seed=41,
           wstrzas=[(t_fund, 4)], wejscie=(-90, 20, 1.0))
    dzwoni = 1.0 if t < t_call - 0.25 and (t % 0.7) < 0.5 else 0.0
    scena(st, w, t, dzwoni)
    t_bierze = t_call - 0.25
    wid = widelki(st, t)
    wid = (wid[0], wid[1] - 11)
    ucho = lambda szk: szk["punkt"](96, 150)
    daleko = lambda szk: (szk["x"] + 92, szk["yy"] - 312 * 0.86)
    miedzy = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    if t < t_bierze:
        tyl = A.siega(wid, t, t_bierze - 0.35, t_bierze, kat0=8, reka="tyl")
    elif t < t_fund:
        k = A.ruch(A.okno(t, t_bierze, t_bierze + 0.35), 0.06, 0.05)
        tyl = lambda szk: miedzy(wid, ucho(szk), k)
    else:
        k = A.ruch(A.okno(t, t_fund, t_fund + 0.18), 0.1, 0.05)
        tyl = lambda szk: miedzy(ucho(szk), daleko(szk), k)
    szk = valentine(st, t, tyl=tyl, kiwa=8 * (1 - A.gladko(A.okno(t, 0.25, 0.55))), lean=4 * A.okno(t, t_fund, t_fund + 0.15),
                    mina=[(0.0, "neutral"), (t_fund + 0.05, "zdziwienie")])
    sluchawka(st, t, szk, t >= t_bierze, rot=-70 if t < t_fund else -20)
    wx, wy = widelki(st, t)
    dzwiek(st, t, wx, wy + 6, 0.0, t_bierze, W.P_PRZOD + 0.01)
    if t >= t_fund and szk is not None:
        hx, hy = szk["tyl"]["dlon"]
        dzwiek(st, t, hx, hy - 6, t_fund, T, W.P_PRZOD + 0.01, kolor=(190, 40, 36))
    W.podpis(st, t, "DON VALENTINE", 690, 340, t0=t_don, trwanie=1.3)
    W.okrzyk(st, t, "GIVE HIM MONEY!", 1040, 300, t_fund + 0.05, trwanie=T - t_fund, styl="zielony")
    W.swiatlo(st, w, t, extra=(1.08, 1.04, 0.95))


def _plik(t, t_wys, t_ter):
    """Stan stosu biznesplanu: (kartki w stosie, kartki wysuwające się 0..1)."""
    return (0 if t >= t_ter else 8), A.okno(t, t_wys, t_ter)


def s_valentine_pitch(st, w, t, T):
    """PP: od pierwszej klatki Jensen wchodzi z lewej ze stosem biznesplanu (kamera idzie z nim); na „pitch” kartki wysuwają mu się z rąk, na „terrible”
    rozsypują się i opadają zygzakiem; Valentine marszczy brwi, kamera szarpie."""
    t_pitch, t_ter = sl("valentine_pitch", "pitch"), sl("valentine_pitch", "terrible")
    A.kadr(st, t, T, "PP", na=(700, 420), do=(730, 430), ruch_="panorama", seed=42, wstrzas=[(t_ter, 8)], wejscie=(-90, 0, 1.0))
    scena(st, w, t)
    sluchawka(st, t, None, False)
    ch = A.chod(t, (-0.35, -140), (1.3, X_JEN), krok=8, pochyl=3)
    w_stosie, wysuw = _plik(t, t_pitch, t_ter)
    szarp = A.puls(t, t_ter - 0.05, 0.08, 0.05, 0.25)
    if t < t_ter:
        przod = lambda szk: A.niesie(szk, 0.55, "przod", 42 + 4 * math.sin(t * 30) * wysuw)
        tyl = lambda szk: A.niesie(szk, 0.56, "tyl", 4)
    else:
        przod = 40 + 38 * A.puls(t, t_ter, 0.1, 0.35, 0.45) + 8 * math.sin(t * 13) * A.puls(t, t_ter, 0.1, 0.5, 0.3)
        tyl = 30 + 44 * A.puls(t, t_ter + 0.08, 0.1, 0.35, 0.45)
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", lean=ch["lean"] - 5 * szarp + 6 * A.puls(t, t_ter, 0.15, 0.4, 0.5), hop=ch["hop"], x=ch["x"], przod=przod, tyl=tyl,
                  mina=[(0.0, "neutral"), (t_ter, "zdziwienie")], mowi=[(t_pitch, t_ter + 0.2)])
    valentine(st, t, kiwa=4 * A.puls(t, 1.0, 0.3, 2.0, 0.3) - 6 * A.okno(t, t_ter, t_ter + 0.3), lean=5 * A.okno(t, t_ter, t_ter + 0.25),
              mina=[(0.0, "neutral"), (t_ter, "zlosc")])
    if jen is not None and w_stosie:
        hx, hy = jen["przod"]["dlon"]
        W.w_dloni(st, t, "biznesplan", KL.papiery(110, 40, n=8), jen, (0.85, 0.55), 24)
        for i in range(3):  # kartki wysuwają się z przodu stosu
            k = A.gladko(A.okno(wysuw, i * 0.25, 0.6 + i * 0.2))
            if k > 0:
                W.rzecz(st, t, f"kartka wysuwa się {i}", kartka(), hx + 8 + 22 * k + 4 * i, hy - 4 + 10 * k, 24, jen["p"] + 0.003,
                        anchor=(0.5, 0.5), rot=-(30 + 25 * i) * k, sy=0.5)
    if t >= t_ter and jen is not None:
        x0, y0 = jen["x"] + 40, jen["yy"] - 312 * 0.56
        for i, (x1, y1, r) in enumerate(LADUJA):
            k = A.okno(t, t_ter + 0.03 * i, t_ter + 1.4 + 0.12 * i)
            if k >= 1:
                continue
            gora = y0 - 16 - 6 * (i % 3)
            if k < 0.18:
                y = y0 + (gora - y0) * A.gladko(k / 0.18)
            else:
                y = gora + (y1 - gora) * (k - 0.18) / 0.82
            x = x0 + (x1 - x0) * k + 26 * math.sin(k * math.pi * 3 + i) * (1 - k)
            W.rzecz(st, t, f"kartka {i} leci", kartka(i == 0), x, y, 34, W.P_LALKI + 0.004 + 0.0002 * i, anchor=(0.5, 0.5),
                    rot=r * k + 40 * math.sin(k * 9 + i) * (1 - k), sx=0.35 + 0.65 * abs(math.cos(k * 7 + i)), sy=1 - 0.6 * A.gladko(k))
        kartki_na_podlodze(st, t, sum(1 for i in range(len(LADUJA)) if t >= t_ter + 1.4 + 0.12 * i))
    W.swiatlo(st, w, t, extra=(1.08, 1.04, 0.95))


def s_valentine_grozba(st, w, t, T):
    """Z: od pierwszej klatki Valentine sięga po czek (kamera idzie za czekiem w stronę Jensena), na „backed” przesuwa
    go po blacie do Jensena; Jensen sięga po niego, na „warned” palec w górę —
    ręka Jensena cofa się; LOSE MY MONEY… / …I'LL KILL YOU; Jensen przełyka ślinę."""
    t_back, t_warn, t_lose, t_kill = (sl("valentine_grozba", s) for s in ("backed", "warned", "lose", "kill"))
    A.kadr(st, t, T, "Z", na=(740, 452), ruch_="dojazd", seed=43, wstrzas=[(t_kill + 0.05, 5)], wejscie=(45, 0, 0.9))
    scena(st, w, t)
    sluchawka(st, t, None, False)
    kartki_na_podlodze(st, t)
    u = K.uk(st, t)
    x0, by = u.powierzchnia("biurko", "blat", FU_CZEK0)
    x_pchn = x0 - 86
    x1, _ = u.powierzchnia("biurko", "blat", FU_CZEK1)
    t_dot, t_pusc, t_stop = t_back + 0.3, t_back + 0.8, t_back + 1.35
    if t < t_dot:
        cx = x0
    elif t < t_pusc:
        cx = x0 + (x_pchn - x0) * A.gladko(A.okno(t, t_dot, t_pusc))
    else:
        cx = x_pchn + (x1 - x_pchn) * (1 - (1 - A.okno(t, t_pusc, t_stop)) ** 2)
    W.rzecz(st, t, "czek", czek(), cx, by, H_CZEK, W.P_PRZOD + 0.004)
    u.na_powierzchni("czek", (cx, by, W.P_PRZOD + 0.004), "czek leży na biurku")
    cel_v = lambda szk: (cx + 18, by - H_CZEK * 0.6)
    if t < t_warn - 0.15:
        przod_v = A.siega(cel_v, t, -0.1, t_dot, t_pusc, t_pusc + 0.35, kat0=10)
    else:
        przod_v = A.wskazuje(t, t_warn - 0.15, None, kat=112, kat0=10, drgnie=True)
    valentine(st, t, przod=przod_v, lean=-6 * A.puls(t, t_back, 0.3, 0.5, 0.3) - 7 * A.okno(t, t_warn, t_warn + 0.3),
              kiwa=-4 * A.okno(t, t_warn, t_warn + 0.3),
              mina=[(0.0, "zlosc"), (0.35, "neutral"), (t_warn, "zlosc")], mowi=[(t_lose, T - 0.2)])
    cel_j = lambda szk: (cx - 22, by - H_CZEK * 0.55)
    gulp = A.puls(t, t_kill + 0.25, 0.1, 0.15, 0.25)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", X_JEN, przod=A.siega(cel_j, t, t_stop - 0.1, t_stop + 0.35, t_warn, t_warn + 0.25, kat0=12),
            lean=4 * A.puls(t, t_stop - 0.1, 0.4, t_warn - t_stop - 0.2, 0.25), kiwa=7 * gulp, sink=0.012 * gulp,
            mina=[(0.0, "zdziwienie"), (0.5, "neutral"), (t_stop, "radosc"), (t_warn + 0.1, "zdziwienie")])
    W.okrzyk(st, t, "LOSE MY MONEY…", 640, 300, t_lose, trwanie=t_kill - t_lose - 0.15, styl="papier")
    W.okrzyk(st, t, "…I'LL KILL YOU", 800, 320, t_kill, trwanie=T - t_kill)
    W.swiatlo(st, w, t, extra=(1.08, 1.04, 0.95))
