"""Miejsce: gabinet prezesa w Kioto (PLAN_MIEJSC: gabinet), jeden pokój w trzech wariantach.

Stały układ od lewej: okno, kalendarz, tablica PLANS, regał z trzema wgłębieniami i lampkami, drzwi z mleczną szybą; przed nimi biurko.
Warianty: dzien (1966: mahoń, złoto), noc (jedna lampa), 81 (miód drewna, krem). Stan pokoju niesie scena(): plany (kartki na tablicy),
nisze (co stoi na regale), lampki, tablica_wisi.
Ujęcia: plan_upadek, reka_rozkaz, reka_zaklad, d_regal, reka_koniec, dlug_lata, d_natychmiast, auto_dwa, art_rym, art_popeye, d_trzeci.
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "gabinet"
OKNO, DRZWI = (24, 96, 196, 410), (1112, 226, 1272, W.POD_Y + 6)
KAL = (253, 296)  # kalendarz: środek górnej krawędzi
TAB = (446, 236, 276, 226)  # tablica PLANS: środek góry x, y, szerokość, wysokość
KARTKI = {"TAXIS": (384, 330), "RICE": (510, 404)}  # pinezki
REGAL_X, REGAL_Y, REGAL_W = 800, 242, 312  # wgłębienia kończą się nad głową stojącego prezesa (386): szczęki ramienia nie wyrastają mu z włosów
NISZE = ((705, 378), (800, 378), (895, 378))  # środek podstawy każdego wgłębienia
X_B, H_B = 900, 150
Y_BLAT = W.STOPY - H_B
SIEDZISKO = 612
H_PREZES = 322
BARWY = {"dzien": dict(b=(122, 60, 42), s=(206, 176, 120), p=(134, 84, 50)), "noc": dict(b=(122, 60, 42), s=(206, 176, 120), p=(134, 84, 50)), "81": dict(b=(176, 116, 64), s=(230, 216, 178), p=(168, 118, 70))}


def _sciana(war):
    c = BARWY[war]
    return KL.sciana(W.SC_W, W.SC_H, c["s"], wzor="pasy", wzor_kolor=KL.sh(c["s"], 0.92), boazeria=(470, c["b"], "plyciny"), gzyms=(38, KL.sh(c["b"], 1.1)), otwory=[("okno", OKNO), ("drzwi", DRZWI)],
                     opaska=KL.sh(c["b"], 0.85), x0=W.SC_X0, y0=W.SC_Y0, seed=6101)


@KL.klocek
def tablica_plans(b=(122, 60, 42), seed=6103):
    """Korkowa tablica w ramie z nagłówkiem PLANS (arkusz TAB)."""
    w, h = TAB[2], TAB[3]
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), b, dict(edge=2, shade=0.1)), (KL.R(12, 12, w - 12, h - 12), (196, 152, 102), dict(kind="lisc", contrast=0.45)), (KL.R(70, 6, w - 70, 48), (246, 238, 214), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 28), "PLANS", 34, (52, 40, 36), waga=900))


@KL.klocek
def kartka_planu(tekst, skreslona=True, seed=6105):
    """Kartka planu (116 × 76) z napisem, czerwonym krzyżem i dziurką po pinezce u góry."""
    im = KL.sklej(116, 76, [(KL.R(1, 1, 115, 75), (250, 244, 226), dict(edge=1, kind="gladki"))], seed + len(tekst))

    def rys(d):
        KL.napis(d, (58, 42), tekst, 30, (54, 60, 84), waga=900)
        if skreslona:
            for a, b in (((10, 18), (106, 64)), ((104, 14), (14, 66))):
                d.line([a, b], fill=(198, 40, 36, 235), width=6)
    return KL.warstwa(im, rys)


@KL.klocek
def pinezka(seed=6107):
    return KL.sklej(18, 18, [(KL.E(9, 9, 8, 8), (206, 52, 44), dict(edge=1, shade=0.3)), (KL.E(6.5, 6, 2.2, 2.2), (255, 226, 214), dict(cien=0))], seed)


@KL.klocek
def kalendarz(tekst="", b=(150, 44, 40), seed=6109):
    """Kalendarz ścienny (92 × 116): czerwony grzbiet, kartka z miesiącem albo rokiem, kratki dni."""
    im = KL.sklej(92, 116, [(KL.R(1, 1, 91, 115), (250, 246, 232), dict(edge=1, kind="gladki")), (KL.R(1, 1, 91, 20), b, dict(edge=1))], seed)

    def rys(d):
        rok = tekst.isdigit()
        if tekst:
            KL.napis(d, (46, 58 if rok else 36), tekst, 34 if rok else 15, (54, 44, 42), waga=900)
        for i in range(5 if rok else 15):
            x, y = 14 + 15 * (i % 5), (88 if rok else 56) + 17 * (i // 5)
            d.rectangle([x, y, x + 9, y + 9], fill=(150, 140, 128, 150))
    return KL.warstwa(im, rys)


@KL.klocek
def regal(b=(122, 60, 42), seed=6111):
    """Regał na trzy ratunki (arkusz 312 × 364): zwieńczenie z trzema kinkiecikami, trzy wgłębienia, niżej zamknięte drzwiczki."""
    w, h, y0 = REGAL_W, 364, REGAL_Y
    parts = [(KL.R(0, 14, w, h), b, dict(edge=2, shade=0.1)), (KL.R(-4, 6, w + 4, 20), KL.sh(b, 1.15), dict(edge=1)), (KL.R(4, NISZE[0][1] - y0, w - 4, NISZE[0][1] - y0 + 12), KL.sh(b, 1.2), dict(edge=1))]
    for x, y in NISZE:
        u = x - (REGAL_X - w / 2)
        parts += [(KL.R(u - 43, 46, u + 43, y - y0), KL.sh(b, 0.42), dict(cien=0.8)), (KL.R(u - 43, 46, u + 43, 58), KL.sh(b, 0.3)), (KL.R(u - 40, 162, u + 40, h - 12), KL.sh(b, 0.9), dict(edge=1)), (KL.E(u + 28, 258, 4, 4), (214, 178, 96), dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def lampeczka(pali=False, seed=6113):
    """Kinkiecik nad wgłębieniem (40 × 26): mosiężny kloszyk, zielone szkło; pali — jasne."""
    return KL.sklej(40, 26, [(KL.R(17, 0, 23, 10), (196, 160, 84)), (KL.P([(8, 8), (32, 8), (39, 24), (1, 24)]), (150, 226, 150) if pali else (64, 104, 78), dict(edge=1)), (KL.R(3, 21, 37, 26), (255, 244, 190) if pali else (120, 128, 104))], seed)


@KL.klocek
def drzwi_z_szyba(b=(122, 60, 42), seed=6115):
    """Skrzydło drzwi (160 × 378) z dużą mleczną szybą: widać przez nią tylko zarysy."""
    from PIL import Image, ImageDraw
    w, h = 160, 378
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), b, dict(edge=2, shade=0.1)), (KL.R(22, 246, w - 22, h - 26), KL.sh(b, 0.8), dict(edge=1)), (KL.E(w - 14, 206, 7, 7), (220, 186, 104), dict(edge=1))], seed)
    a = im.getchannel("A")
    ImageDraw.Draw(a).rectangle([20, 24, w - 24, 226], fill=74)
    im.putalpha(a)
    kol = Image.new("RGBA", im.size, (236, 238, 226, 255))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rectangle([20, 24, w - 24, 226], fill=255)
    szk = Image.composite(kol, im, m)
    szk.putalpha(a)
    return szk


@KL.klocek
def fotel(b=(92, 40, 34), seed=6117):
    """Fotel prezesa od frontu (150 × 230): wysokie pikowane oparcie."""
    im = KL.sklej(150, 230, [(KL.M(KL.R(22, 14, 128, 200), KL.E(75, 24, 53, 22)), b, dict(edge=2, shade=0.16)), (KL.R(4, 118, 28, 206), KL.sh(b, 0.86), dict(edge=2)), (KL.R(122, 118, 146, 206), KL.sh(b, 0.86), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=KL.sh(b, 0.55) + (255,)) for x in (46, 75, 104) for y in (40, 76, 112)])


def _duch(st, nazwa, img, x, y, h, p, tint=(1, 1, 1), alpha=1.0, **kw):
    st.put(KL.spr(nazwa, img), x, y, p, h=h, anchor=(0.5, 1.0), tint=tint, alpha=alpha, **kw)


def zlozone_ramie(st, t, x, y, p, cel=None, chwyt=0.35):
    """Ramię Yokoia złożone w harmonijkę (stoi na półce w (x, y)); cel — jeśli się wysuwa."""
    return W.ramie(st, t, "ramię na regale", x - 38, y - 38, cel or (x - 18, y - 38), p, n=7, dl=36, chwyt=chwyt)


@KL.klocek
def rulon_kartek(seed=6119):
    """Zwinięty plik kartek przewiązany sznurkiem (100 × 44), rewersem na zewnątrz."""
    parts = [(KL.R(6, 4, 94, 40), (248, 242, 226), dict(edge=1, shade=0.24)), (KL.E(94, 22, 6, 18), (232, 222, 196), dict(edge=1)), (KL.E(94, 22, 3, 10), (196, 184, 160)), (KL.R(46, 3, 53, 41), (186, 120, 70), dict(edge=1))]
    return KL.sklej(102, 44, parts, seed)


def scena(st, w, t, war="dzien", plany=("TAXIS", "RICE"), nisze=(0, 0, 0), lampki=(0.0, 0.0, 0.0), biurko="przod", kal="", tablica_=True, slad=0.0, snieg=False, fotel_=True, drzwi_=0.0, ramie_cel=None, noc_okno=None, czytaj=True):
    """Gabinet. plany — kartki na tablicy (reszta pinezek pusta), nisze — (ramię, gra, kartki) na regale, lampki — jasność trzech
    kinkiecików, biurko — przod | tyl | None, slad — jasny prostokąt po tablicy, ramie_cel — dokąd wysuwa się ramię z pierwszej niszy; czytaj — napisy tła mają być całe (False, gdy kamera je właśnie mija)."""
    c = BARWY[war]
    noc = war == "noc" if noc_okno is None else noc_okno
    W.okno(st, OKNO, KL.okno(172, 314, KL.sh(c["b"], 1.2), szpr=(2, 3), seed=6121), KL.widok(330, 360, "dachy", "noc" if noc else "dzien", seed=6123))
    if snieg:
        for i in range(26):
            q = (t * (0.09 + 0.05 * W.SW._rnd(i)) + W.SW._rnd(i * 7 + 1)) % 1.0
            st.put(KL.spr("płatek", W.arkusz(12, 12, [(KL.E(6, 6, 5, 5), (250, 252, 255), dict(cien=0))], 6125)), OKNO[0] + 172 * W.SW._rnd(i * 3 + 2) + 9 * math.sin(t * 1.3 + i), 80 + 350 * q, W.P_WIDOK + 0.02, h=5 + 5 * W.SW._rnd(i * 5), anchor=(0.5, 0.5), shadow=None)
    x0, y0, x1, y1 = DRZWI
    st.put(KL.spr("korytarz", W.arkusz(260, 400, [(KL.R(0, 0, 260, 400), (150, 116, 84) if noc else (232, 206, 156), dict(cien=0, kind="gladki"))], 6127), rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 4, W.P_KOR, w=260, anchor=(0.5, 1.0), shadow=None)
    st.put(KL.spr("skrzydło z szybą", drzwi_z_szyba(c["b"]), rim=0), x0 - 7, y1, W.P_SC + 0.003, w=x1 - x0 + 14, anchor=(0.0, 1.0), sx=max(0.08, math.cos(1.4 * drzwi_)), shadow=None)
    W.sciana(st, _sciana(war))
    W.podloga(st, KL.podloga(2400, 170, "parkiet", c["p"], KL.sh(c["p"], 0.84), seed=6129))
    if kal is not None:
        W.deko(st, "kalendarz", kalendarz(kal), KAL[0], KAL[1], h=116, napisy=bool(kal) and czytaj, oprocz=("yamauchi", "yokoi", "kartka kalendarza"))
    if slad > 0.01:
        st.put(KL.spr("ślad po tablicy", W.arkusz(TAB[2] - 8, TAB[3] - 8, [(KL.R(0, 0, TAB[2] - 8, TAB[3] - 8), KL.sh(c["s"], 1.12), dict(cien=0, kind="gladki"))], 6131), rim=0), TAB[0], TAB[1] + 4, W.P_SC + 0.004, w=TAB[2] - 8, anchor=(0.5, 0.0), shadow=None, alpha=slad)
    if tablica_:
        W.deko(st, "tablica PLANS", tablica_plans(c["b"]), TAB[0], TAB[1], h=TAB[3], napisy=czytaj, oprocz=("yamauchi", "yokoi", "ramię", "cień ramienia", "cień prezesa", "cień z 1965", "nowa tablica", "wałek papieru"))
        for n, (x, y) in KARTKI.items():
            if n in plany:
                W.deko(st, f"kartka {n}", kartka_planu(n), x, y - 5, h=72, p=W.P_DEKO + 0.004, rot=-3 if n == "TAXIS" else 2.5, napisy=False)
            st.put(KL.spr("pinezka", pinezka()), x, y, W.P_DEKO + 0.008, h=13, anchor=(0.5, 0.5))
    W.deko(st, "regał", regal(c["b"]), REGAL_X, REGAL_Y, w=REGAL_W, p=W.P_DEKO + 0.004, napisy=False)
    pr = W.P_DEKO + 0.008
    for i, (x, y) in enumerate(NISZE):
        st.put(KL.spr(f"kinkiecik {lampki[i] > 0.5}", lampeczka(lampki[i] > 0.5)), x, REGAL_Y + 24, pr + 0.002, h=24, anchor=(0.5, 0.0))
        if lampki[i] > 0.02:
            st.put(W.J.glow(), x, REGAL_Y + 78, pr + 0.004, w=190, anchor=(0.5, 0.5), mode="add", alpha=0.6 * lampki[i], shadow=None, tint=(1.0, 0.9, 0.55))
    if nisze[0]:
        zlozone_ramie(st, t, *NISZE[0], pr, cel=ramie_cel)
    if nisze[1]:
        W.rzecz(st, t, "gra na regale", W.gra(1980), NISZE[1][0], NISZE[1][1], 46, pr)
    if nisze[2]:
        W.rzecz(st, t, "kartki na regale", rulon_kartek(), NISZE[2][0], NISZE[2][1], 32, pr)
    if biurko:
        mebel_biurko(st, t, war, tyl=biurko == "tyl")
        if fotel_:
            W.rzecz(st, t, "fotel", fotel(), X_B, W.STOPY + 2, 262, (W.P_LALKI if biurko == "przod" else P.wzgorza + 0.02) - 0.006)
    W.rampa(st)


def mebel_biurko(st, t, war, tyl=False):
    c = BARWY[war]
    img = KL.biurko(400, H_B, KL.sh(c["b"], 1.05), "szuflady", seed=6133)
    if tyl:
        W.deko(st, "biurko", img[0], X_B, Y_BLAT, h=H_B, p=P.wzgorza + 0.03, napisy=False)
    else:
        W.mebel(st, t, "biurko", f"biurko_prezesa_{war}", img, X_B, H_B)


def prezes(st, t, key="yamauchi", x=X_B, **kw):
    """Yamauchi siedzi za biurkiem (rząd „lalki”, blat zasłania go od pasa w dół)."""
    a = dict(h=H_PREZES, flip=-1.0, wejscie=False, **W.siedzi_na(key, SIEDZISKO, h=H_PREZES, nogi=False))
    a.update(kw)
    return K.lalka(st, t, "yamauchi", key, x, **a)


def lampa_biurkowa(st, t, x=976, pali=1.0, h=112):
    """Bankierska lampka na biurku i jej światło: ciepły krąg na blacie i ścianie."""
    p = W.P_PRZOD + 0.004
    W.rzecz(st, t, "lampka", KL.lampka(150, (52, 104, 74), seed=6135), x, Y_BLAT + 5, h, p)
    if pali > 0.01:
        st.put(W.J.glow(), x + 14, Y_BLAT - 58, p + 0.002, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.75 * pali, shadow=None, tint=(1.0, 0.82, 0.46))
        st.put(W.J.glow(), x - 40, Y_BLAT - 90, W.P_LALKI - 0.02, w=980, anchor=(0.5, 0.5), mode="add", alpha=0.3 * pali, shadow=None, tint=(1.0, 0.78, 0.44))


NOC = dict(dim=0.74, extra=(0.8, 0.82, 1.06))


def s_plan_upadek(st, w, t, T):
    """Z, scena poważna: noc, jedna lampa. Yamauchi odkłada kolejną talię na wysoki stos; na „quietly” kamera i jego wzrok idą na tablicę
    PLANS z przekreślonymi TAXIS i RICE; na „bankruptcy” kładzie dłoń na lampce i powoli ją gasi: zostaje zarys sylwetki przy oknie nocy."""
    t_q, t_b = sl("plan_upadek", "quietly"), sl("plan_upadek", "bankruptcy")
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (872, 486)), (t_q - 0.5, (850, 470)), (t_q + 0.6, (704, 432)), (t_b - 0.3, (704, 432)), (t_b + 0.5, (742, 440))), ruch_="stoi", seed=620, wejscie=(0, -50, 0.9))
    W.zbliz(st, A.tor(t, (0.0, 1.14), (t_q - 0.4, 1.06), (t_q + 0.6, 0.93), (T, 0.98)))
    gas = 1 - A.gladko(A.okno(t, t_b + 0.42, t_b + 1.0))
    scena(st, w, t, "noc", czytaj=t > t_q + 0.35)
    lampa_biurkowa(st, t, pali=gas * (1 + 0.03 * math.sin(t * 9)), x=1018)
    X_ST = 786
    n = 6
    t_o = 0.95  # talia dotyka stosu
    for i in range(n):
        W.rzecz(st, t, f"talia {i}", W.talia(), X_ST + (3, -4, 2, 5, -2, -5, 3, 0, -3)[i], Y_BLAT + 5 - 14.5 * i, 24, W.P_PRZOD + 0.003 + 0.0002 * i)
    yg = Y_BLAT + 5 - 14.5 * n
    q = A.gladko(A.okno(t, 0.1, t_o))
    gora = (X_ST + 2, yg - 2)
    poz = W.mix((X_ST + 50, yg + 60), gora, q)
    poz = (poz[0], poz[1] - 22 * math.sin(math.pi * q))
    wl = (988, Y_BLAT - 14)
    if t < t_o + 0.55:
        cel = poz if t < t_o else W.mix(gora, (X_ST + 40, Y_BLAT - 6), A.gladko(A.okno(t, t_o + 0.1, t_o + 0.55)))
        przod = (cel[0] + 14, cel[1] - 14)
    else:
        przod = (X_ST + 54, Y_BLAT - 20)
    tint = tuple(1 - (1 - v) * (1 - gas) for v in (0.13, 0.14, 0.22))
    prezes(st, t, "yamauchi_mlody", x=X_B + 18, przod=W.dosieg(przod), tyl=W.dosieg(A.siega(wl, t, t_b - 0.15, t_b + 0.3, kat0=10, reka="tyl"), "tyl"), lean=A.tor(t, (0, -3), (t_o, -4), (t_q, 0), (t_b, 0), (t_b + 0.4, 0)),
           mina="neutral", kiwa=A.tor(t, (0, 9), (t_o, 10), (t_q - 0.1, 8), (t_q + 0.3, -4), (t_b - 0.2, -3), (t_b + 0.4, 12)), tint=tint)
    W.rzecz(st, t, "talia w dłoni", W.talia(), poz[0], poz[1] + 2, 24, W.P_PRZOD + 0.006)
    st.put(KL.spr("poświata okna", KL.plama(420, 420, (120, 150, 210))), 560, 330, W.P_SC + 0.006, w=900, anchor=(0.5, 0.5), mode="add", alpha=0.42 * (1 - gas), shadow=None)
    W.swiatlo(st, w, t, dim=0.62 + 0.24 * gas, extra=(0.86 + 0.1 * gas, 0.88 + 0.06 * gas, 1.12 - 0.12 * gas))


def s_reka_rozkaz(st, w, t, T):
    """PŚ: Yamauchi za biurkiem bez uśmiechu obraca ramię w dłoniach, Yokoi stoi przed biurkiem na baczność; na „announced” prezes ściska
    rączki; na „sell it” ramię leci przez cały gabinet nad głową Yokoia i zdejmuje z tablicy PLANS przekreśloną kartkę RICE; obaj patrzą
    na pustą pinezkę."""
    t_a, t_s = sl("reka_rozkaz", "announced"), sl("reka_rozkaz", "sell")
    X_YO = 642  # głowa na gołej ścianie, nie na kartce RICE
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (824, 446)), (t_a, (800, 440)), (t_s - 0.1, (720, 424)), (t_s + 0.9, (640, 424))), ruch_="stoi", seed=622, wejscie=(50, 0, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.22), (t_a, 1.12), (t_s, 1.0), (T, 1.1)))
    zd = t_s + 0.1  # szczęki na kartce
    scena(st, w, t, "dzien", plany=("TAXIS", "RICE") if t < zd else ("TAXIS",))
    PIN = KARTKI["RICE"]
    ob = 26 * math.sin(t * 2.6) * (1 - A.okno(t, t_a - 0.3, t_a))  # ogląda ramię z każdej strony
    uch = (X_B - 70, 527 - 62 * A.gladko(A.okno(t, t_s - 0.52, t_s - 0.28)) * (1 - 0.7 * A.gladko(A.okno(t, t_s + 0.3, t_s + 0.6))))
    cel0 = (uch[0] - 74, 527 + ob)
    cis = A.puls(t, t_a, 0.12, 0.3, 0.2)
    cel = A.tor(t, (t_a, cel0), (t_a + 0.12, (cel0[0] - 34, 524)), (t_a + 0.6, (cel0[0] - 6, 516)), (t_s - 0.27, (cel0[0] - 6, uch[1] - 8)), (zd, (PIN[0] + 36, PIN[1] + 26)), (zd + 0.18, (PIN[0] + 36, PIN[1] + 26)), (T - 0.5, (PIN[0] + 74, PIN[1] - 34)))
    r_ = W.ramie(st, t, "ramię", uch[0], uch[1], cel, W.P_PRZOD + 0.012, n=8, dl=54, chwyt=1 - 0.9 * A.okno(t, zd - 0.06, zd + 0.04) - 0.5 * cis * (t < t_a + 0.6))
    prezes(st, t, "yamauchi_mlody", przod=W.dosieg(r_["gora"]), tyl=W.dosieg(r_["dol"], "tyl"), lean=A.tor(t, (0, -2), (t_a, 2), (t_s - 0.1, 3), (zd, -6), (zd + 0.5, 0)), mina=[(0.0, "neutral"), (zd + 0.4, "zdziwienie")],
           kiwa=A.tor(t, (0, 8), (t_a - 0.3, 10), (t_a, 0), (t_s, -6), (T, -4)) + 0.12 * ob, mowi=[(t_a, t_s + 0.35)])
    kuca = A.gladko(A.okno(t, t_s - 0.76, t_s - 0.44)) * (1 - A.gladko(A.okno(t, T - 0.62, T - 0.35)) * 0.0)
    K.lalka(st, t, "yokoi", "yokoi_kombinezon", X_YO - 26 * kuca, h=312, flip=1.0 - 2.0 * A.gladko(A.okno(t, zd + 0.1, zd + 0.32)), wejscie=False, przod=4, tyl=4, sink=0.47 * kuca, lean=A.tor(t, (0, 0), (t_s - 0.5, 0), (t_s - 0.3, 5), (zd + 0.4, 0)),
            mina=[(0.0, "strach"), (t_s - 0.4, "zdziwienie")], kiwa=A.tor(t, (0, -3), (t_a, 3), (t_s - 0.3, 6), (zd + 0.3, -8)))
    if t >= zd:
        tx, ty = r_["czubek"]
        q = A.okno(t, zd, zd + 0.15)
        kx, ky = W.mix((PIN[0], PIN[1] - 5), (tx - 12, ty - 24), q)
        W.rzecz(st, t, "kartka RICE", kartka_planu("RICE"), kx, ky, 72, W.P_PRZOD + 0.0125, anchor=(0.5, 0.0), rot=2.5 + 9 * math.sin((t - zd) * 9) * math.exp(-1.6 * (t - zd)))
        st.put(KL.spr("pinezka", pinezka()), PIN[0], PIN[1], W.P_DEKO + 0.009, h=13 * (1 + 0.8 * A.puls(t, zd + 0.7, 0.12, 0.1, 0.3)), anchor=(0.5, 0.5))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.01, 0.95))


def cien_lalki(st, t, nazwa, key, x, y, h, flip, alpha, przod=8, tyl=8, lean=0.0, kiwa=0.0, sink=0.0):
    """Cień człowieka na ścianie: ta sama lalka w kolorze cienia, tuż przy tapecie."""
    u = K.uk(st, t)
    u.rzedy["cien"] = W.P_DEKO + 0.022
    return K.lalka(st, t, nazwa, key, x, y=y, h=h, rzad="cien", flip=flip, wejscie=False, przod=przod, tyl=tyl, lean=lean, kiwa=kiwa, sink=sink, tint=(0.16, 0.12, 0.14), alpha=alpha, shadow=None, twarz_zakryta=True, mrugaj=False)


@KL.klocek
def kosz(seed=6137):
    b = (150, 108, 66)
    im = KL.sklej(96, 120, [(KL.P([(3, 6), (93, 6), (82, 118), (14, 118)]), b, dict(edge=2, shade=0.18)), (KL.R(1, 2, 95, 14), KL.sh(b, 1.2), dict(edge=1))], seed)
    return KL.warstwa(im, lambda d: [d.line([(8 + 10 * i, 16), (16 + 8 * i, 114)], fill=KL.sh(b, 0.66) + (180,), width=3) for i in range(9)])


def s_reka_zaklad(st, w, t, T):
    """D: wieczór, tablica z bliska. Yamauchi (głowa i barki w kadrze) wrzuca kartkę RICE do kosza; na „betting” wiesza na pustej pinezce
    złożone ramię; obok kalendarz DECEMBER, za oknem sypie śnieg; na „repairman's toy” obok cienia prezesa rośnie cień ramienia,
    wyższy od niego; prezes ogląda się i unosi brwi."""
    t_b, t_c, t_r = sl("reka_zaklad", "betting"), sl("reka_zaklad", "Christmas"), sl("reka_zaklad", "repairman's")
    X_YA, KOSZ = 626, (722, W.STOPY)
    A.kadr(st, t, T, "D", na=A.tor(t, (0.0, (650, 500)), (0.9, (636, 500)), (t_b - 0.2, (540, 440)), (t_c + 0.1, (420, 408)), (t_r - 0.25, (440, 404)), (t_r + 0.45, (612, 350)), (T, (618, 344))), ruch_="stoi", seed=624, wejscie=(24, -20, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.0), (t_b, 0.98), (t_c + 0.2, 0.82), (t_r - 0.2, 0.80), (t_r + 0.45, 0.66), (T, 0.68)))
    scena(st, w, t, "noc", plany=("TAXIS",), kal="DECEMBER", snieg=True, biurko=None, nisze=(0, 0, 0), czytaj=t > t_c)
    t_rz = 0.62  # puszcza kartkę
    PIN = KARTKI["RICE"]
    wis = t_b + 0.12  # ramię na pinezce
    fl = A.zwrot(t, t_rz + 0.55, 1.0, -1.0) if t < t_r + 0.2 else A.zwrot(t, t_r + 0.3, -1.0, 1.0)  # na koniec ogląda się na cień
    niesie = lambda s: s["punkt"](212, 300)  # noqa: E731
    if t < t_rz + 0.5:
        przod = A.tor(t, (0.0, (X_YA + 74, 492)), (t_rz, (X_YA + 76, 520)), (t_rz + 0.5, (X_YA + 50, 556)))
    else:
        przod = A.siega((PIN[0] + 26, PIN[1] + 40), t, t_b - 0.5, wis, wis + 0.2, wis + 0.6, kat0=30)
    szk = K.lalka(st, t, "yamauchi", "yamauchi_mlody", X_YA, h=H_PREZES, flip=fl, wejscie=False, przod=przod, tyl=A.siega(niesie, t, t_rz + 0.6, t_rz + 0.9, wis - 0.5, wis - 0.2, kat0=12, reka="tyl"),
                  lean=A.tor(t, (0, 3), (t_rz, 6), (t_rz + 0.6, 0), (wis, -5), (wis + 0.6, 0)), mina=[(0.0, "zlosc"), (t_rz + 0.5, "neutral"), (t_r + 0.35, "zdziwienie")], kiwa=A.tor(t, (0, 9), (t_rz + 0.4, 12), (t_rz + 0.8, 0), (t_r, -2), (t_r + 0.4, -12)))
    W.rzecz(st, t, "kosz", kosz(), KOSZ[0], KOSZ[1], 118, W.P_PRZOD + 0.01)
    # kartka RICE: z dłoni łukiem do kosza
    if t < t_rz + 0.42:
        if t < t_rz:
            hx, hy = szk["przod"]["dlon"]
            x, y, rot = hx + 4, hy - 4, 6 * math.sin(t * 11)
        else:
            q = (t - t_rz) / 0.42
            x, y, rot = X_YA + 80 + (KOSZ[0] - X_YA - 80) * q, 516 + (640 - 516) * q * q - 40 * math.sin(math.pi * q), 60 * q
        W.rzecz(st, t, "kartka RICE", kartka_planu("RICE"), x, y, 72, W.P_PRZOD + 0.006, anchor=(0.5, 0.1), rot=rot, z=0.0)
    # złożone ramię: w dłoni, potem na pinezce, kołysze się
    if t > t_rz + 0.62:
        if t < wis:
            hx, hy = szk["przod"]["dlon"] if t > t_b - 0.45 else szk["punkt"](205, 300)
            zx, zy = hx - 12, hy - 38 * A.okno(t, t_b - 0.5, wis)
            pl, rot = szk["p"] + 0.004, 0.0
        else:
            zx, zy, pl, rot = PIN[0], PIN[1], W.P_DEKO + 0.02, 11 * math.exp(-1.5 * (t - wis)) * math.sin(8 * (t - wis))
        a = math.radians(90 + rot)
        W.ramie(st, t, "ramię", zx, zy, (zx + 66 * math.cos(a), zy + 66 * math.sin(a)), pl, n=7, dl=42, chwyt=1.0)
    # cienie na ścianie: światło lampy z dołu; cień zabawki przerasta cień prezesa
    rosnie = A.ruch(A.okno(t, t_r - 0.25, t_r + 0.75), 0.0, 0.05)
    cien_lalki(st, t, "cień prezesa", "yamauchi_mlody", 760, 720, 372, 1.0 if fl > 0 else -1.0, 0.5, przod=18, tyl=8)
    if rosnie > 0.01:
        # pada obok cienia prezesa, na regał i gołą ścianę nad nim: szczęki otwierają się wyżej niż jego głowa
        W.ramie(st, t, "cień ramienia", 890, 690, (890, 660 - 470 * rosnie), W.P_DEKO + 0.021, n=7, dl=64 + 30 * rosnie, chwyt=1.0, tint=(0.15, 0.11, 0.13), alpha=0.5, szcz=62 + 34 * rosnie)
    st.put(W.J.glow(), 600, 560, W.P_SC + 0.009, w=1000, anchor=(0.5, 0.5), mode="add", alpha=0.42, shadow=None, tint=(1.0, 0.76, 0.42))
    W.swiatlo(st, w, t, dim=0.86, extra=(0.98, 0.92, 0.96))


def s_d_regal(st, w, t, T):
    """PŚ: dzień; Yamauchi stawia złożone ramię w pierwszym z trzech wgłębień regału; na „one rescue” zapala się nad nim lampka; na „warehouse”
    w trzecim na chwilę widać cień malutkiego automatu; na „third” ramię samo wysuwa się i puka w drugie i trzecie wgłębienie."""
    t_1, t_w, t_3 = sl("d_regal", "one"), sl("d_regal", "warehouse"), sl("d_regal", "third")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (700, 440)), (t_w, (760, 432)), (T, (790, 426))), ruch_="dojazd", seed=626, wejscie=(-50, 16, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.18), (t_w, 1.26), (T, 1.36)))
    t_p = 0.42  # ramię stoi na półce
    l1 = A.gladko(A.okno(t, t_1 + 0.05, t_1 + 0.18)) * (1 - 0.6 * A.puls(t, t_1 + 0.24, 0.04, 0.03, 0.06))
    st1 = A.tor(t, (t_3 - 0.28, 0.0), (t_3 - 0.02, 1.0), (t_3 + 0.12, 0.8), (t_3 + 0.42, 1.92), (t_3 + 0.54, 1.72), (t_3 + 0.68, 1.94), (T, 1.86))
    cel = None if st1 <= 0 else (NISZE[0][0] - 18 + 85 * st1, NISZE[0][1] - 38 + 3 * math.sin(t * 20) * (st1 > 0.9))
    scena(st, w, t, "dzien", plany=("TAXIS",), nisze=(t > t_p, 0, 0), lampki=(l1, 0.35 * A.puls(t, t_3, 0.04, 0.05, 0.2), 0.0), ramie_cel=cel)
    pul = A.puls(t, t_w - 0.05, 0.25, 0.7, 0.35)
    if pul > 0.01:
        _duch(st, "automacik", W.automacik(), NISZE[2][0], NISZE[2][1] + 1, 76, W.P_DEKO + 0.009, tint=(0.4, 0.42, 0.6), alpha=0.95 * pul)
        st.put(W.J.glow(), NISZE[2][0] + 6, NISZE[2][1] - 46, W.P_DEKO + 0.0085, w=120, anchor=(0.5, 0.5), mode="add", alpha=0.8 * pul, shadow=None, tint=(0.6, 0.8, 1.0))
    X = 610
    na = (NISZE[0][0] - 34, NISZE[0][1] - 26)
    nies = lambda s: s["punkt"](236, 300)  # noqa: E731
    q = A.gladko(A.okno(t, 0.0, t_p))
    if t < t_p:
        przod = W.dosieg(lambda s: (W.mix(nies(s), na, q)[0] + 26 * math.sin(math.pi * q), W.mix(nies(s), na, q)[1]))
    else:
        przod = W.dosieg(A.siega(na, t, -1, -0.9, t_p + 0.12, t_p + 0.5, kat0=14))
    szk = K.lalka(st, t, "yamauchi", "yamauchi_mlody", X, h=H_PREZES, flip=1.0, wejscie=False, przod=przod, tyl=10, lean=A.tor(t, (0, 0), (t_p, 6), (t_p + 0.6, 0), (t_3, 0), (t_3 + 0.15, -4)),
                  mina=[(0.0, "neutral"), (t_1 + 0.3, "radosc"), (t_w, "neutral"), (t_3, "zdziwienie")], kiwa=A.tor(t, (0, 0), (t_1, -6), (t_w, -3), (t_w + 0.4, 6), (t_3 + 0.1, 2)))
    if t <= t_p:
        hx, hy = szk["przod"]["dlon"]
        W.ramie(st, t, "ramię", hx + 4, hy - 12, (hx + 24, hy - 12), szk["p"] + 0.004, n=7, dl=36, chwyt=0.35)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.01, 0.95))


@KL.klocek
def nowa_tablica(seed=6141):
    """NEW PLAN: wielka płachta papieru (520 × 460), dwa razy większa od starej tablicy; nagłówek i puste kratki."""
    im = KL.sklej(520, 460, [(KL.R(2, 2, 518, 458), (246, 240, 220), dict(edge=2, kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (260, 62), "NEW PLAN", 72, (54, 60, 84), waga=900)
        d.line([(50, 108), (470, 108)], fill=(54, 60, 84, 255), width=5)
        for i in range(4):
            for j in range(3):
                d.rectangle([40 + 114 * i, 132 + 104 * j, 138 + 114 * i, 220 + 104 * j], outline=(150, 146, 140, 200), width=3)
    return KL.warstwa(im, rys)


def s_reka_koniec(st, w, t, T):
    """Z: Yamauchi odwraca się od regału i rozwija na ścianie nową tablicę, dwa razy większą: papier idzie w górę przez cały kadr;
    na „dangerous feeling” unosi brew; na „he had” pinezki błyszczą mu w palcach; na „plan again” wbija pierwszą pod nagłówkiem NEW PLAN."""
    t_d, t_h, t_p = sl("reka_koniec", "dangerous"), sl("reka_koniec", "had"), sl("reka_koniec", "plan")
    X = 640
    NX, NY, NW, NH = 330, 218, 500, 442
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (640, 440)), (0.7, (486, 430)), (t_d, (456, 420)), (t_h + 0.2, (456, 416)), (t_p, (456, 402)), (t_p + 0.3, (456, 400)), (T - 0.2, (470, 392))), ruch_="stoi", seed=628, wejscie=(60, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.0), (0.7, 0.86), (t_d + 0.2, 0.92), (t_h + 0.5, 0.93), (t_p + 0.1, 0.86), (t_p + 0.3, 0.86), (T - 0.2, 1.06)))
    scena(st, w, t, "dzien", plany=("TAXIS",), nisze=(1, 0, 0), lampki=(1.0, 0.0, 0.0), czytaj=t < 2.6, ramie_cel=(NISZE[0][0] - 18 + 85 * 1.86 * (1 - A.gladko(A.okno(t, 0.0, 0.35))) + 0.1, NISZE[0][1] - 38))
    roz = A.gladko(A.okno(t, 0.28, 1.35))
    if t > 0.2:
        img = nowa_tablica()
        hh = max(6, int(460 * roz))
        kaw = W.arkusz(520, 26, [(KL.R(0, 3, 520, 23), (232, 224, 200), dict(edge=1, shade=0.4)), (KL.R(0, 1, 16, 25), (150, 96, 60), dict(edge=1)), (KL.R(504, 1, 520, 25), (150, 96, 60), dict(edge=1))], 6143)
        yb = NY + NH
        yt = yb - NH * roz
        pl = W.P_DEKO + 0.03
        u = K.uk(st, t)
        if roz < 1:
            k_ = (hh // 6) * 6 or 6
            u.put("nowa tablica", KL.spr(f"nowa tablica {k_}", _dol(k_)), NX, yb, pl, "dekoracja", w=NW, anchor=(0.5, 1.0), shadow=(2, 4, 6, 0.4))
        else:
            W.deko(st, "nowa tablica", img, NX, NY, w=NW, p=pl, napisy=t_p + 0.1 < t < T - 0.3, oprocz=("yamauchi", "wałek papieru", "pinezka 0"))
        st.put(KL.spr("wałek papieru", kaw), NX, yt, pl + 0.002, w=NW + 14, anchor=(0.5, 0.5), sy=1 + 0.6 * (1 - roz), shadow=(2, 5, 6, 0.5))
    fl = A.zwrot(t, 0.0, 1.0, -1.0, dl=0.24)
    PIN = (X - 74, 424)
    pal = lambda s: s["punkt"](216, 250)  # noqa: E731
    if t < 1.5:
        przod = A.siega((X - 72, max(424, NY + NH - NH * roz + 6) if t > 0.3 else 520), t, 0.12, 0.34, 1.2, 1.5, kat0=20)
    else:
        q = A.gladko(A.okno(t, t_p - 0.3, t_p))
        if t < t_p + 0.28:
            przod = A.siega(lambda s: W.mix(pal(s), PIN, q), t, t_h - 0.4, t_h - 0.05, kat0=20)
        else:
            przod = A.siega(PIN, t, -1, -0.9, t_p + 0.28, t_p + 0.7, kat0=20)
    szk = K.lalka(st, t, "yamauchi", "yamauchi_mlody", X - 20 * (1 - A.gladko(A.okno(t, 0, 0.5))), h=H_PREZES, flip=fl, wejscie=False, przod=W.dosieg(przod), tyl=10, lean=A.tor(t, (0, 2), (0.3, 5), (1.2, -4), (1.6, 0), (t_p - 0.3, 3), (t_p, -7), (t_p + 0.5, 0)),
                  mina=[(0.0, "neutral"), (t_d, "zdziwienie"), (t_d + 0.45, "radosc"), (t_p - 0.2, "zlosc"), (t_p + 0.35, "radosc")], kiwa=A.tor(t, (0.3, 8), (1.2, -10), (t_d, 0), (t_d + 0.3, -7), (t_h, 5), (t_p, -3)))
    if t > t_h - 0.4:  # pinezki w palcach jak naboje
        hx, hy = szk["przod"]["dlon"]
        for i in range(4):
            if i == 0 and t > t_p:
                continue
            bl = A.puls(t, t_h + 0.05 + 0.13 * i, 0.06, 0.05, 0.2)
            W.rzecz(st, t, f"pinezka {i}", pinezka(), hx - 10 + 10 * i * 0.9 - 4, hy - 9 - 3 * (i % 2), 11 * (1 + 0.5 * bl), szk["p"] + 0.004, anchor=(0.5, 0.5), z=0.1)
            if bl > 0.02:
                st.put(W.J.glow(), hx - 14 + 9 * i, hy - 11, szk["p"] + 0.005, w=34, anchor=(0.5, 0.5), mode="add", alpha=bl, shadow=None, z=0.11)
        if t > t_p:
            W.rzecz(st, t, "pinezka 0", pinezka(), PIN[0] - 6, PIN[1] - 5, 15, W.P_DEKO + 0.04, anchor=(0.5, 0.5))
            W.SW.iskry(st, t, t_p, PIN[0] - 6, PIN[1] - 5, p=W.P_DEKO + 0.045, seed=629)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 1.01, 0.95))


@KL.klocek
def _dol(hh, seed=6145):
    """Dolna część rozwijanej płachty (hh px z 460), żeby papier szedł w górę, a nie rozciągał się."""
    im = nowa_tablica()
    return im.crop((0, 460 - hh, 520, 460))


@KL.klocek
def ksiega(grub=0, napis="", seed=6147):
    """Księga długów leżąca grzbietem do nas (arkusz 250 × (46 + 16·grub)): czerwona skóra, złote pasy; napis na grzbiecie."""
    h = 46 + 16 * grub
    k = (148, 40, 38)
    parts = [(KL.R(6, 0, 244, h), KL.sh(k, 0.8), dict(edge=2)), (KL.R(2, 4, 248, h - 4), k, dict(edge=2, shade=0.2)), (KL.R(16, 4, 24, h - 4), (214, 172, 84)), (KL.R(226, 4, 234, h - 4), (214, 172, 84))]
    im = KL.sklej(250, h, parts, seed)
    if napis:
        return KL.warstwa(im, lambda d: KL.napis(d, (125, h / 2), napis, min(h * 0.5, 190 * 1.5 / len(napis)), (250, 226, 150), waga=900))
    return im


def s_dlug_lata(st, w, t, T):
    """PŚ: wieczór; Yamauchi idzie przez gabinet w prawo i ciągnie na linie księgę długów jak kotwicę; kartki kalendarza 1974–1980 spadają
    jedna po drugiej, z każdą księga grubieje; na „seven billion” na grzbiecie przeskakuje ¥7,000,000,000; na „or more” za jego plecami
    ramię na regale puka w puste trzecie miejsce, gdzie na chwilę świeci malutki automat."""
    t_6, t_7, t_o = sl("dlug_lata", "six"), sl("dlug_lata", "seven"), sl("dlug_lata", "or")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (440, 460)), (t_7, (610, 462)), (t_o, (668, 446)), (T, (690, 440))), ruch_="stoi", seed=630, wejscie=(-40, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.16), (t_7, 1.14), (T, 1.24)))
    lata = [t_6 + (t_7 - 0.15 - t_6) * i / 6 for i in range(7)]
    n = sum(t >= x for x in lata)
    st1 = A.tor(t, (t_o - 0.3, 0.0), (t_o + 0.05, 1.9), (t_o + 0.2, 1.7), (t_o + 0.36, 1.94), (t_o + 0.52, 1.72), (t_o + 0.68, 1.94), (T, 1.9))
    scena(st, w, t, "noc", plany=("TAXIS",), nisze=(1, 0, 0), lampki=(0.8, 0.0, 0.6 * A.puls(t, t_o + 0.05, 0.05, 0.9, 0.2)), biurko="tyl", kal=str(1974 + n) if n < 7 else "1980",
          czytaj=t < t_o - 0.16, ramie_cel=None if st1 <= 0 else (NISZE[0][0] - 18 + 85 * st1, NISZE[0][1] - 38))
    pul = A.puls(t, t_o + 0.02, 0.1, 1.0, 0.3)
    if pul > 0.01:
        _duch(st, "automacik", W.automacik(), NISZE[2][0], NISZE[2][1] + 1, 76, W.P_DEKO + 0.009, tint=(0.5, 0.52, 0.7), alpha=pul)
        st.put(W.J.glow(), NISZE[2][0] + 6, NISZE[2][1] - 46, W.P_DEKO + 0.0095, w=130, anchor=(0.5, 0.5), mode="add", alpha=0.7 * pul, shadow=None, tint=(0.6, 0.8, 1.0))
    for i, t0 in enumerate(lata[:6]):  # zerwane kartki spadają wahadłowo na podłogę
        q = (t - t0) / 1.25
        if q > 0:
            q = min(q, 1.0)
            x = KAL[0] + (-46 + 34 * i) * q + 30 * math.sin(q * 9 + i) * (1 - q)
            W.rzecz(st, t, f"kartka kalendarza {i}", kalendarz(str(1974 + i)), x, KAL[1] + 58 + (W.STOPY - 26 - KAL[1] - 58) * q ** 1.4, 96, W.P_LALKI - 0.03 + 0.0003 * i, anchor=(0.5, 0.5), rot=(24 * math.sin(q * 11 + i)) * (1 - q) + (i * 29 % 50 - 25) * q, sy=1.0 - 0.62 * q)
    # marsz: pochylony, lina przez bark; krok szarpie księgą
    krok = 0.5 * (1 + math.sin(t * 7.4))
    x = 300 + 330 * (t / T) + 9 * krok
    xk = 300 - 214 + 330 * (t / T) + 14 * (1 - krok)
    szk = K.lalka(st, t, "yamauchi", "yamauchi", x, h=H_PREZES, flip=1.0, wejscie=False, lean=9 + 2.4 * krok, hop=6, przod=lambda s: s["punkt"](196, 262), tyl=lambda s: s["punkt"](150, 288), mina=[(0.0, "zlosc"), (t_7, "strach"), (t_o + 0.3, "zlosc")], kiwa=6 + 3 * krok)
    gr = n - 1 + A.ruch(A.okno(t, lata[max(0, n - 1)], lata[max(0, n - 1)] + 0.2), 0.0, 0.2) if n else 0.0
    napis = "" if t < t_7 else "¥7,000,000,000"
    hk = (46 + 16 * max(0, gr)) * 0.92
    Y_KS = 684  # dno księgi tuż nad rampą
    nap = 1 + 0.16 * A.puls(t, t_7, 0.06, 0.02, 0.2)
    img = ksiega(6 if n >= 6 else max(0, int(round(gr))), napis)
    W.rzecz(st, t, "księga długów", img, xk, Y_KS, hk * nap, szk["p"] + 0.003, sx=nap ** -0.5 * 230 * 0.92 / (img.size[0] * hk / img.size[1]))
    if napis:
        K.uk(st, t).napis("księga długów", (0.1, 0.2, 0.9, 0.8), napis, oprocz=("rampa",))
    bx, by = szk["bark_przod"]
    dx, dy = szk["przod"]["dlon"]
    st.line([(dx, dy), (bx - 6, by - 8), (bx - 40, by + 14), (xk + 60, Y_KS - hk)], szk["p"] + 0.004, width=5, color=(196, 158, 100), alpha=1.0, z=0.05)
    st.line([(xk + 60, Y_KS - hk), (xk + 60, Y_KS - 2)], szk["p"] + 0.004, width=5, color=(196, 158, 100), alpha=1.0, z=0.05)
    st.put(W.J.glow(), x + 60, 380, W.P_SC + 0.01, w=1100, anchor=(0.5, 0.5), mode="add", alpha=0.26, shadow=None, tint=(1.0, 0.78, 0.46))
    W.swiatlo(st, w, t, dim=0.9, extra=(0.94, 0.9, 0.98))


def dzial_sprzedazy(st, t, t_z=None, T=9.0):
    """Dział sprzedaży za mleczną szybą: tłoczą się z teczkami; od t_z odwracają się na pięcie i odchodzą w prawo."""
    x0 = (DRZWI[0] + DRZWI[2]) / 2
    for i, (dx, h, k) in enumerate(((-52, 250, (62, 66, 84)), (-14, 268, (92, 60, 54)), (26, 244, (58, 78, 72)), (58, 262, (84, 76, 92)))):
        fl, x = -1.0, x0 + dx + 4 * math.sin(t * (3.1 + i) + i)
        if t_z is not None and t > t_z + 0.05 * i:
            q = t - t_z - 0.05 * i
            fl = 1.0 if q > 0.08 else -1.0  # twardy obrót (Wytyczne 1.42)
            x += 260 * max(0.0, q - 0.2) ** 1.2
        st.put(KL.spr(f"sprzedawca {i}", KL.sylwetka(260, k, "teczka", seed=6151 + i)), x, W.POD_Y + 12 + 3 * abs(math.sin(t * 9 + i)) * (t_z is not None and t > t_z), W.P_KOR + 0.01 + 0.002 * i, h=h, anchor=(0.5, 1.0), sx=fl, shadow=None)


@KL.klocek
def pismo(seed=6153):
    """Pismo na pochyłej podkładce (190 × 110): papier, kreski tekstu, drewniany brzeg."""
    im = KL.sklej(190, 110, [(KL.P([(14, 2), (176, 2), (188, 108), (2, 108)]), (128, 84, 52), dict(edge=1)), (KL.P([(24, 6), (166, 6), (174, 100), (16, 100)]), (250, 244, 226), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: [d.line([(34, 18 + 9 * i), (150 - 22 * (i % 2), 18 + 9 * i)], fill=(150, 146, 140, 190), width=3) for i in range(2)])


def s_d_natychmiast(st, w, t, T):
    """Z: Yamauchi za biurkiem podnosi stempel, za szybą drzwi tłoczy się dział sprzedaży z teczkami; na „right away” uderza: DO IT NOW;
    na „nobody argued” jego brew unosi się o milimetr; na „with Yamauchi” cały dział odwraca się na pięcie."""
    t_r, t_n, t_w = sl("d_natychmiast", "right"), sl("d_natychmiast", "nobody"), sl("d_natychmiast", "with")
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (1010, 440)), (t_r - 0.3, (980, 470)), (t_r + 0.4, (950, 490)), (t_n, (960, 474)), (t_w - 0.2, (960, 474)), (t_w + 0.2, (1060, 440))), ruch_="stoi", seed=632, wstrzas=[(t_r, 11)], wejscie=(-70, 0, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.05), (t_r - 0.2, 1.2), (t_r + 0.7, 1.24), (t_n + 0.1, 1.5), (t_w - 0.1, 1.5), (t_w + 0.25, 1.04)))
    scena(st, w, t, "81", plany=("TAXIS",), nisze=(1, 0, 0), lampki=(1.0, 0.0, 0.0))
    dzial_sprzedazy(st, t, t_w)
    XP, YP = 862, Y_BLAT + 26
    W.rzecz(st, t, "pismo", pismo(), XP, YP, 66 - 5 * A.puls(t, t_r, 0.03, 0.02, 0.15), W.P_PRZOD + 0.004)
    if t > t_r:
        n = _odbitka(st, t, "DO IT NOW", (190, 44, 40), XP, YP - 27, 34, -5)
        if t > t_r + 0.85:
            K.uk(st, t).napis(n, (0.0, 0.0, 1.0, 1.0), "DO IT NOW")
    gora = (X_B - 104, 446)
    dol = (XP + 2, YP - 74)
    p_ = A.tor(t, (0.0, (X_B - 56, 500)), (0.7, gora), (t_r - 0.14, (gora[0], gora[1] - 6)), (t_r, dol), (t_r + 0.35, dol), (t_r + 0.55, (XP + 62, Y_BLAT - 34)), (t_r + 0.8, (XP + 104, Y_BLAT - 32)))  # odkłada stempel obok pisma: cały napis widoczny
    szk = prezes(st, t, przod=W.dosieg(p_), tyl=lambda s: s["punkt"](190, 372), lean=A.tor(t, (0, 2), (0.7, 5), (t_r - 0.14, 6), (t_r, 1), (t_r + 0.7, 0)), mina=[(0.0, "neutral"), (t_r - 0.1, "zlosc"), (t_r + 0.6, "neutral"), (t_n + 0.05, "neutral")],
                 kiwa=A.tor(t, (0, 0), (0.7, -6), (t_r, 10), (t_r + 0.6, 0), (t_w, 0), (t_w + 0.25, 4)))
    hx, hy = szk["przod"]["dlon"]
    W.rzecz(st, t, "stempel", W.stempel(), hx - 8, hy, 66, W.P_PRZOD + 0.008, anchor=(0.5, 0.2), rot=A.tor(t, (0, 6), (0.7, 18), (t_r, 0)))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.03, 1.02, 0.97))


def _odbitka(st, t, tekst, kolor, x, y, h, rot, p=None, sx=1.0, alpha=1.0):
    """Odcisk na piśmie: bez obwódki papieru, sam tusz; napis w kontroli układu."""
    img = W.odbitka(tekst, kolor=kolor)
    u = K.uk(st, t)
    n = f"odcisk {tekst}"
    u.put(n, KL.spr(n, img, rim=0, crop=False, pad=0), x, y, p or W.P_PRZOD + 0.0044, "rzecz", h=h, anchor=(0.5, 0.5), rot=rot, shadow=None, sx=sx, alpha=alpha)
    return n


def s_auto_dwa(st, w, t, T):
    """PŚ: Yamauchi stawia kieszonkową grę w drugim wgłębieniu, obok ramienia; na „two rescues” zapala się druga lampka; na „neither one”
    kamera mija starą tablicę PLANS z pustymi pinezkami i wraca; na „plan” prezes patrzy na trzecie, puste miejsce i przestaje się uśmiechać."""
    t_2, t_n, t_p = sl("auto_dwa", "two"), sl("auto_dwa", "neither"), sl("auto_dwa", "plan")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (760, 430)), (t_n - 0.2, (740, 420)), (t_n + 0.6, (500, 384)), (t_n + 0.85, (500, 384)), (t_p - 0.1, (770, 424))), ruch_="stoi", seed=634, wejscie=(40, 14, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.3), (t_n - 0.2, 1.3), (t_n + 0.6, 1.4), (t_p, 1.44), (T, 1.5)))
    t_s = 0.42
    l2 = A.gladko(A.okno(t, t_2 + 0.05, t_2 + 0.18)) * (1 - 0.6 * A.puls(t, t_2 + 0.24, 0.04, 0.03, 0.06))
    scena(st, w, t, "81", plany=(), nisze=(1, t > t_s, 0), lampki=(1.0, l2, 0.0))
    st.put(KL.spr("pusta nisza", KL.plama(200, 200, (20, 10, 14))), NISZE[2][0], NISZE[2][1] - 46, W.P_DEKO + 0.0095, w=110, anchor=(0.5, 0.5), alpha=0.5 * A.okno(t, t_p - 0.2, t_p + 0.2), shadow=None)
    na = (NISZE[1][0] - 34, NISZE[1][1] - 4)
    if t < t_s:
        przod = lambda s: W.mix(s["punkt"](236, 280), na, A.gladko(A.okno(t, 0.0, t_s)))  # noqa: E731
    else:
        przod = A.siega(na, t, -1, -0.9, t_s + 0.12, t_s + 0.5, kat0=12)
    szk = K.lalka(st, t, "yamauchi", "yamauchi", A.tor(t, (0.0, 720), (t_s + 0.14, 720), (t_n + 0.1, 674), (t_n + 0.9, 610)), h=H_PREZES, flip=1.0, wejscie=False, hop=5 * (t_n + 0.1 < t < t_n + 0.9), przod=przod, tyl=10, lean=A.tor(t, (0, 6), (t_s, 10), (t_s + 0.12, 10), (t_s + 0.6, 0), (t_p, 0), (t_p + 0.3, 5)),
                  mina=[(0.0, "radosc"), (t_p + 0.05, "neutral"), (t_p + 0.35, "strach")], kiwa=A.tor(t, (0, 0), (t_2 + 0.2, -7), (t_p - 0.2, -4), (t_p + 0.2, 7)))
    if t <= t_s:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "gra", W.gra(1980), hx + 18, hy - 6, 46, szk["p"] + 0.004, z=0.06)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.03, 1.02, 0.97))


def s_art_rym(st, w, t, T):
    """PP: 1981. Yokoi kładzie na biurku odwrócone kartki; na „once stood” na ścianie za nim rośnie cień człowieka w kombinezonie; na „with a toy”
    cień ma pod pachą składane ramię; na „shouted at” cień kuli się, a prawdziwy Yokoi stoi prosto."""
    t_o, t_w, t_s = sl("art_rym", "once"), sl("art_rym", "with"), sl("art_rym", "shouted")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (740, 440)), (t_o + 0.8, (640, 410)), (t_w, (620, 404)), (t_s - 0.1, (610, 404)), (t_s + 0.8, (620, 416))), ruch_="stoi", seed=636, wejscie=(50, 0, 0.7))
    W.zbliz(st, A.tor(t, (0.0, 1.36), (t_o + 0.8, 1.2), (t_s, 1.24), (T, 1.34)))
    scena(st, w, t, "81", plany=(), nisze=(1, 1, 0), lampki=(1.0, 1.0, 0.0))
    X = 662
    t_k = 0.45
    KART = (756, Y_BLAT + 6)
    przod = (lambda s: W.mix(s["punkt"](226, 300), (KART[0] - 26, KART[1] - 14), A.gladko(A.okno(t, 0.0, t_k)))) if t < t_k + 0.15 else A.siega((KART[0] - 26, KART[1] - 14), t, -1, -0.9, t_k + 0.2, t_k + 0.6, kat0=6)  # noqa: E731
    szk = K.lalka(st, t, "yokoi", "yokoi_garnitur", X, h=312, flip=1.0, wejscie=False, przod=przod, tyl=6, lean=A.tor(t, (0, 4), (t_k, 7), (t_k + 0.6, 0), (t_s, 0), (t_s + 0.3, -1.5)), mina=[(0.0, "neutral"), (t_s + 0.5, "radosc")], kiwa=A.tor(t, (0, 6), (t_k + 0.6, 0), (t_s, 0), (t_s + 0.3, -6)))
    if t < t_k:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "odwrócone kartki", W.plik_kartek(), hx + 22, hy + 12, 54 - 30 * A.okno(t, 0.2, t_k), szk["p"] + 0.004, anchor=(0.5, 0.8), z=0.06)
    else:
        W.rzecz(st, t, "odwrócone kartki", W.plik_kartek(), KART[0], KART[1], 24, W.P_PRZOD + 0.004, sx=2.0)
    prezes(st, t, przod=lambda s: s["punkt"](206, 372), tyl=lambda s: s["punkt"](176, 380), mina="neutral", kiwa=A.tor(t, (0, 0), (0.5, 9), (t_s, 9), (t_s + 0.2, 0)))
    ros = A.ruch(A.okno(t, t_o - 0.1, t_o + 1.0), 0.0, 0.04)
    kul = A.ruch(A.okno(t, t_s, t_s + 0.4), 0.05, 0.05)
    if ros > 0.01:
        h = 130 + 330 * ros - 60 * kul
        cs = cien_lalki(st, t, "cień z 1965", "yokoi_kombinezon", 500, W.STOPY + 40, h * 1.0, 1.0, 0.5 * min(1, 3 * ros) * (1 - A.okno(t, T - 0.75, T - 0.3)), przod=12 if t < t_w else (lambda s: s["punkt"](196, 330)), tyl=10, lean=10 * kul, kiwa=30 * kul, sink=0.18 * kul + 0.02 * kul * math.sin(t * 31))
        wj = A.gladko(A.okno(t, t_w - 0.05, t_w + 0.35))
        if cs and wj > 0:
            px, py = cs["punkt"](214, 318)
            W.ramie(st, t, "cień ramienia", px - 6 - 60 * (1 - wj), py - 6, (px + 54 - 60 * (1 - wj), py + 8), W.P_DEKO + 0.023, n=7, dl=52 * wj + 4, chwyt=1.0, tint=(0.15, 0.11, 0.13), alpha=0.5 * (1 - A.okno(t, T - 0.75, T - 0.3)))
    W.swiatlo(st, w, t, dim=0.98, extra=(1.03, 1.0, 0.95))


def s_art_popeye(st, w, t, T):
    """D: Yamauchi (głowa i barki w kadrze) zamachuje się stemplem nad odwróconą kartką z ołówkowym dopiskiem POPEYE; na „approved” uderza:
    APPROVED; na „but in the end” z góry na nitkach wolno zjeżdża drugi, większy stempel i zawisa; na „couldn't use” CAN'T USE ląduje na pierwszym i zostaje."""
    t_a, t_e, t_c = sl("art_popeye", "approved"), sl("art_popeye", "the", 1), sl("art_popeye", "couldn't")
    t_z = sl("art_popeye", "but") - 0.1  # drugi stempel rusza z góry: cały zjazd ma być w kadrze
    A.kadr(st, t, T, "D", na=A.tor(t, (0.0, (872, 500)), (t_a + 0.4, (866, 516)), (t_z, (860, 510)), (t_z + 0.7, (860, 484)), (t_c - 0.2, (860, 484)), (t_c + 0.05, (858, 508)), (T, (864, 512))), ruch_="stoi", seed=638, wstrzas=[(t_a, 10), (t_c, 16)], wejscie=(-60, 0, 0.5))
    W.zbliz(st, A.tor(t, (0.0, 0.92), (t_a + 0.3, 1.04), (t_z, 0.96), (t_z + 0.7, 0.84), (t_c - 0.2, 0.84), (t_c + 0.05, 0.96), (T, 1.08)))
    scena(st, w, t, "81", plany=(), nisze=(1, 1, 0), lampki=(1.0, 1.0, 0.0))
    K.lalka(st, t, "yokoi", "yokoi_garnitur", 624, h=312, flip=1.0, wejscie=False, przod=6, tyl=6, mina=[(0.0, "neutral"), (t_a, "radosc"), (t_c, "zdziwienie")], kiwa=A.tor(t, (0, 4), (t_c, 4), (t_c + 0.2, 12)))
    XP, YP = 862, Y_BLAT + 74
    ug = 5 * A.puls(t, t_a, 0.03, 0.02, 0.15) + 9 * A.puls(t, t_c, 0.03, 0.03, 0.2)
    W.rzecz(st, t, "kartka POPEYE", kartka_popeye(), XP, YP, 108 - ug, W.P_PRZOD + 0.004)
    K.uk(st, t).napis("kartka POPEYE", (0.28, 0.06, 0.72, 0.26), "POPEYE", oprocz=("stempel", "yamauchi", "wielki stempel"))
    if t > t_a:
        _odbitka(st, t, "APPROVED", (40, 118, 74), XP - 6, YP - 60 if t > t_c else YP - 56, 38, -6, alpha=1.0 if t < t_c else 0.7)
    gora = (X_B - 104, 448)
    dol = (XP - 16, YP - 106)
    p_ = A.tor(t, (0.0, (gora[0], gora[1] + 20)), (t_a - 0.18, gora), (t_a, dol), (t_a + 0.3, dol), (t_a + 0.55, (XP + 40, Y_BLAT - 2)), (t_a + 0.85, (XP + 122, Y_BLAT - 10)), (t_c - 0.2, (XP + 122, Y_BLAT - 10)), (t_c + 0.05, (XP + 126, Y_BLAT - 30)))
    szk = prezes(st, t, przod=W.dosieg(p_), tyl=lambda s: s["punkt"](180, 384), lean=A.tor(t, (0, 4), (t_a - 0.15, 6), (t_a, -7), (t_a + 0.7, 0), (t_c - 0.55, 0), (t_c - 0.2, 7), (t_c + 0.45, 7), (t_c + 0.9, 5), (T, 5)),
                 mina=[(0.0, "neutral"), (t_a + 0.3, "radosc"), (t_e + 0.3, "neutral"), (t_c - 0.1, "zdziwienie")], kiwa=A.tor(t, (0, -4), (t_a, 10), (t_a + 0.7, 0), (t_e + 0.2, 0), (t_e + 0.6, -14), (t_c - 0.2, -16), (t_c + 0.3, -14), (t_c + 0.75, 8)))
    hx, hy = szk["przod"]["dlon"]
    if t < t_a + 0.95:
        W.rzecz(st, t, "stempel", W.stempel(), hx - 18, hy + 7, 58, W.P_PRZOD + 0.008, anchor=(0.5, 0.2), rot=A.tor(t, (0, 14), (t_a - 0.15, 20), (t_a, 0)))
    else:
        W.rzecz(st, t, "stempel", W.stempel(), XP + 138, Y_BLAT + 14, 54, W.P_PRZOD + 0.005)
    if t > t_z:  # drugi, większy stempel na nitkach: zjeżdża wolno obok głowy prezesa, zawisa, bierze zamach i bije
        yk, H_W = YP - 34, 98
        y = A.tor(t, (t_z, 236), (t_e + 0.05, 424), (t_c - 0.34, 430), (t_c - 0.14, 396), (t_c, yk), (t_c + 0.40, yk), (t_c + 0.66, yk - 40), (t_c + 1.3, 230), przestrzal=0.0)
        img = W.stempel(150, 120, (86, 50, 40), seed=74)
        wis = t < t_c - 0.14
        kol = 6 * math.sin((t - t_z) * 4.6) * (1 if wis else 0)
        sw = kol - 120 * (1 - A.gladko(A.okno(t, t_c - 0.16, t_c - 0.01))) - 120 * A.gladko(A.okno(t, t_c + 0.42, t_c + 0.70))  # nadlatuje z lewej, obok głowy prezesa
        for dx in (-34, 34):
            st.line([(XP - 120 + dx * 0.7, -200), (XP + dx * 0.6 + sw, y - 0.84 * H_W)], W.P_PRZOD + 0.02, width=2.6, color=(70, 56, 44), alpha=0.95)
        if t > t_c:
            _odbitka(st, t, "CAN'T USE", (196, 40, 36), XP + 6, YP - 36, 56, 5, p=W.P_PRZOD + 0.0048)
        W.rzecz(st, t, "wielki stempel", img, XP + sw, y, H_W, W.P_PRZOD + 0.02, rot=0.5 * kol)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.03, 1.02, 0.97))


@KL.klocek
def kartka_popeye(seed=6155):
    """Odwrócona kartka na pochyłej podkładce (240 × 130): czysty rewers, tylko ołówkowy dopisek POPEYE."""
    im = KL.sklej(240, 130, [(KL.P([(16, 2), (224, 2), (238, 128), (2, 128)]), (128, 84, 52), dict(edge=1)), (KL.P([(24, 6), (216, 6), (226, 118), (14, 118)]), (250, 244, 226), dict(edge=1, kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (120, 22), "POPEYE", 22, (110, 110, 118), waga=600))


def s_d_trzeci(st, w, t, T):
    """PŚ: Yamauchi wsuwa zwinięty plik kartek w trzecie wgłębienie; na „rescues” świecą wszystkie trzy lampki; na „none” idzie do starej tablicy
    PLANS, zdejmuje ją i odstawia; na „plans” zostaje po niej jaśniejszy prostokąt tapety."""
    t_r, t_n, t_p = sl("d_trzeci", "rescues"), sl("d_trzeci", "none"), sl("d_trzeci", "plans")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (840, 440)), (t_n, (790, 430)), (t_n + 0.9, (640, 430)), (t_p - 0.3, (590, 430)), (t_p + 0.3, (470, 380))), ruch_="stoi", seed=640, wejscie=(-50, 14, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.34), (t_n, 1.3), (t_n + 0.9, 1.14), (t_p - 0.3, 1.14), (t_p + 0.35, 1.5)))
    t_s, t_z = 0.4, t_n + 0.95  # kartki na półce; tablica w dłoniach
    ls = [A.gladko(A.okno(t, t_r - 0.05 + 0.1 * i, t_r + 0.08 + 0.1 * i)) for i in range(3)]
    ls = [max(1.0 - 0.7 * A.puls(t, t_r - 0.12, 0.05, 0.05, 0.1), ls[0]), max(1.0 - 0.7 * A.puls(t, t_r - 0.12, 0.05, 0.05, 0.1), ls[1]), ls[2]]
    scena(st, w, t, "81", plany=(), nisze=(1, 1, t > t_s), lampki=ls, tablica_=t < t_z, slad=1.0 if t >= t_z else 0.0, biurko="tyl")
    t_o = t_z + 0.95  # odstawia
    x = A.tor(t, (t_n - 0.25, 782), (t_z - 0.12, 590), (t_z + 0.2, 596), (t_o, 640))
    fl = 1.0 - 2.0 * A.gladko(A.okno(t, t_n - 0.3, t_n - 0.08)) + 2.0 * A.gladko(A.okno(t, t_z + 0.25, t_z + 0.45))
    na = (NISZE[2][0] - 26, NISZE[2][1] - 18)
    ch = (TAB[0] + 96, TAB[1] + TAB[3] - 30)  # chwyt tablicy
    if t < t_s:
        przod = lambda s: W.mix(s["punkt"](236, 270), na, A.gladko(A.okno(t, 0.0, t_s)))  # noqa: E731
    elif t < t_n - 0.3:
        przod = A.siega(na, t, -1, -0.9, t_s + 0.1, t_s + 0.45, kat0=12)
    elif t < t_z:
        przod = A.siega(ch, t, t_z - 0.4, t_z - 0.04, kat0=14)
    else:
        przod = None
    idz = t_n - 0.25 < t < t_z - 0.12 or t_z + 0.3 < t < t_o
    trz = A.gladko(A.okno(t, t_z, t_z + 0.3))
    if przod is None:
        przod = lambda s: W.mix(ch, s["punkt"](226, 330), trz)  # noqa: E731
        tyl = lambda s: W.mix(s["punkt"](110, 330), s["punkt"](176, 350), trz)  # noqa: E731
        if t > t_o:
            przod = A.siega(lambda s: s["punkt"](226, 330), t, -1, -0.9, t_o, t_o + 0.35, kat0=10)
            tyl = 8
    else:
        tyl = 8
    szk = K.lalka(st, t, "yamauchi", "yamauchi", x, h=H_PREZES, flip=fl, wejscie=False, hop=7 if idz else 0, przod=W.dosieg(przod), tyl=tyl if isinstance(tyl, int) else W.dosieg(tyl, "tyl"), lean=A.tor(t, (0, 2), (t_s, 6), (t_s + 0.4, 0), (t_z - 0.1, -4), (t_z + 0.3, 3), (t_o, 6), (t_o + 0.4, 0)),
                  mina=[(0.0, "neutral"), (t_r + 0.1, "radosc"), (t_n, "neutral"), (t_p - 0.1, "strach")], kiwa=A.tor(t, (0, 0), (t_r, -7), (t_n, 0), (t_z, -6), (t_z + 0.5, 8), (t_o, 10), (t_o + 0.4, -3)))
    if t <= t_s:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "plik kartek", rulon_kartek(), hx + 10, hy + 14, 32, szk["p"] + 0.004, z=0.06)
    if t >= t_z:
        img = tablica_plans(BARWY["81"]["b"])
        if t < t_o:
            hx, hy = szk["przod"]["dlon"]
            cel = (szk["x"] + 34 * szk["flip"], szk["punkt"](150, 300)[1])
            bx = TAB[0] + (cel[0] - TAB[0]) * A.gladko(A.okno(t, t_z + 0.12, t_z + 0.42))
            by = TAB[1] + (cel[1] - TAB[1]) * A.gladko(A.okno(t, t_z, t_z + 0.2))
        else:
            q = A.okno(t, t_o, t_o + 0.18)
            by = szk["punkt"](150, 300)[1] + (W.STOPY - TAB[3] * 0.86 - szk["punkt"](150, 300)[1]) * q * q
            bx = 676
        W.rzecz(st, t, "zdjęta tablica PLANS", img, bx, by, TAB[3] * (1 - 0.14 * trz), szk["p"] + (0.005 if t > t_z + 0.34 else -0.002), anchor=(0.5, 0.0), rot=A.tor(t, (t_z, 0), (t_z + 0.3, -5), (t_o, -3), (t_o + 0.2, 0)), z=0.0)
        for i in range(3):
            q = t - t_z - 0.05 * i
            if 0 < q < 0.7:
                st.put(KL.spr("kurz", W.obloczek(seed=51 + i)), TAB[0] + 60 * (i - 1), TAB[1] + 210 + 40 * q, W.P_DEKO + 0.02, h=20 + 40 * q, anchor=(0.5, 0.5), alpha=0.5 * (1 - q / 0.7), shadow=None, tint=(0.92, 0.88, 0.8))
    st.put(W.J.glow(), TAB[0], TAB[1] + 110, W.P_SC + 0.008, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.1 * A.gladko(A.okno(t, t_p - 0.1, t_p + 0.3)), shadow=None, tint=(1.0, 0.95, 0.8))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.03, 1.02, 0.97))
