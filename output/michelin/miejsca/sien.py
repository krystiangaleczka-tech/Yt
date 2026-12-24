"""Sień z dębowymi drzwiami: noc (klucz, łańcuch, gwiazda w szparze) i zimowy świt (wszystko otwiera się samo)."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl

DR = (480, 116, 760, 600)  # drzwi w kadrze wzorcowym
ZAMEK = (728, 398)
KLAMKA = (724, 440)
GNIAZDO_D, GNIAZDO_O = (718, 330), (800, 326)  # łańcuch: szyna na drzwiach, uchwyt na futrynie


@KL.klocek
def drzwi_dab(kolor=(122, 80, 52), seed=1601):
    """Dębowe drzwi: pionowe deski, dwa okucia, gwoździe."""
    w, h = 280, 484
    parts = [(KL.R(0, 0, w, h), KL.sh(kolor, 0.7), dict(edge=2))]
    for i in range(5):
        parts.append((KL.R(4 + i * 55, 4, 4 + i * 55 + 52, h - 4), KL.sh(kolor, 0.94 + 0.05 * (i % 3)), dict(edge=1, shade=0.08, cien=0.3)))
    for y in (70, 396):
        parts.append((KL.P([(0, y), (w - 60, y + 6), (w - 34, y + 15), (w - 60, y + 24), (0, y + 30)]), (62, 58, 60), dict(edge=2)))
        parts += [(KL.E(24 + j * 48, y + 15, 5, 5), (128, 122, 118), dict(cien=0.2)) for j in range(4)]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def szyld_zamka(seed=1603):
    return KL.sklej(44, 120, [(KL.M(KL.R(4, 10, 40, 110), KL.E(22, 12, 18, 11), KL.E(22, 108, 18, 11)), (176, 140, 78), dict(edge=2)), (KL.E(22, 34, 6, 6), (30, 22, 20), dict(cien=0.0)), (KL.R(19, 34, 25, 52), (30, 22, 20), dict(cien=0.0))], seed)


@KL.klocek
def klucz(seed=1605):
    """Główka klucza wystająca z zamka (obraca się wokół (0,5; 0,5))."""
    im = KL.sklej(64, 64, [(KL.E(32, 14, 13, 13), (206, 168, 92), dict(edge=1)), (KL.R(28, 22, 36, 42), (206, 168, 92), dict(edge=1)), (KL.E(32, 34, 8, 8), (176, 138, 70), dict(edge=1)), (KL.E(32, 13, 6, 6), (70, 48, 34), dict(cien=0.0))], seed)
    return im


@KL.klocek
def klamka(seed=1607):
    return KL.sklej(100, 34, [(KL.R(4, 11, 84, 23), (196, 158, 88), dict(edge=2)), (KL.E(86, 17, 12, 12), (176, 138, 72), dict(edge=2)), (KL.E(8, 17, 7, 8), (196, 158, 88), dict(edge=1))], seed)


@KL.klocek
def okucie(seed=1609):
    return KL.sklej(54, 24, [(KL.R(2, 4, 52, 20), (150, 122, 74), dict(edge=1)), (KL.R(8, 10, 46, 14), (54, 42, 36), dict(cien=0.0))], seed)


def scena(st, t, sciana, wzor_kol, drzwi_kol, podl, kat_klucza, lancuch_k, klamka_kat, swiatlo_szpary=1.0, swietlik=None, wisi=0.0, seed=1611):
    """lancuch_k: 0 — łańcuch zwisa z futryny, 1 — założony na szynę drzwi."""
    x0, y0, x1, y1 = DR
    otw = [("drzwi", DR)]
    if swietlik:
        otw.append(("okno", (x0, 34, x1, 92)))
        st.put(KL.spr("świt w świetliku", RZ.widok_lak(320, 90, "zima", seed=1613)), 620, 62, W.P_WIDOK, w=320, anchor=(0.5, 0.5), shadow=None)
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, sciana, wzor="pasy", wzor_kolor=wzor_kol, gzyms=(-20, KL.sh(drzwi_kol, 0.8)), boazeria=(430, KL.sh(drzwi_kol, 0.72), "plyciny"), cokol=(568, KL.sh(drzwi_kol, 0.5)), otwory=otw, opaska=KL.sh(drzwi_kol, 0.86),
                          x0=W.SC_X0, y0=W.SC_Y0, seed=seed))
    W.podloga(st, KL.podloga(2400, 200, "deski", podl, seed=seed + 1))
    # za drzwiami noc albo świt: światło tylko w szparze pod skrzydłem
    st.put(KL.spr("światło za drzwiami", KL.sklej(300, 40, [(KL.R(0, 0, 300, 40), (255, 222, 150) if not swietlik else (214, 228, 238), dict(kind="gladki"))], 1)), 620, y1 + 6, W.P_KOR, w=300, h=None, anchor=(0.5, 1.0), shadow=None)
    W.rz(st, t, "drzwi", drzwi_dab(drzwi_kol), 620, y1 - 7, w=278, p=W.P_SC + 0.01, rodzaj="dekoracja")
    if swiatlo_szpary > 0:
        kol = (255, 214, 130) if not swietlik else (196, 220, 240)
        W.plama_swiatla(st, 640, y1 + 26, 560, 88, kolor=kol, alpha=0.6 * swiatlo_szpary)
        W.poswiata(st, 620, y1 - 2, 480, W.P_SC + 0.012, 0.34 * swiatlo_szpary, tuple(c / 255 for c in kol))
    W.rz(st, t, "chodnik", chodnik(), 640, 632, w=700, p=W.P.droga + 0.003, anchor=(0.5, 0.0), rodzaj="dekoracja")
    p = W.P_SC + 0.016
    W.rz(st, t, "szyld zamka", szyld_zamka(), ZAMEK[0], ZAMEK[1] - 34, w=40, p=p, anchor=(0.5, 0.0))
    W.rz(st, t, "klamka", klamka(), KLAMKA[0] + 6, KLAMKA[1], w=88, p=p + 0.002, anchor=(0.92, 0.5), rot=-klamka_kat, sx=1.0)
    W.rz(st, t, "klucz", klucz(), ZAMEK[0], ZAMEK[1] - 4, w=54, p=p + 0.003, anchor=(0.5, 0.53), rot=kat_klucza, crop=False)
    W.rz(st, t, "szyna łańcucha", okucie(), GNIAZDO_D[0] - 10, GNIAZDO_D[1], w=54, p=p, anchor=(0.5, 0.5))
    W.rz(st, t, "uchwyt łańcucha", okucie(), GNIAZDO_O[0], GNIAZDO_O[1], w=30, p=p, anchor=(0.5, 0.5))
    wolny = (GNIAZDO_O[0] - 4 + wisi, GNIAZDO_O[1] + 92)
    kon = (wolny[0] + (GNIAZDO_D[0] - wolny[0]) * lancuch_k, wolny[1] + (GNIAZDO_D[1] - wolny[1]) * lancuch_k - 30 * math.sin(math.pi * lancuch_k))
    W.lancuch(st, t, "łańcuch", GNIAZDO_O, kon, zwis=14 * lancuch_k, n=8, p=p + 0.004)
    return kon


@KL.klocek
def chodnik(seed=1615):
    w, h = 700, 60
    parts = [(KL.P([(40, 2), (w - 40, 2), (w - 4, h - 2), (4, h - 2)]), (132, 58, 52), dict(edge=2)), (KL.P([(66, 10), (w - 66, 10), (w - 40, h - 10), (40, h - 10)]), (196, 146, 88), dict(cien=0.2)), (KL.P([(82, 16), (w - 82, 16), (w - 60, h - 16), (60, h - 16)]), (112, 48, 46), dict(cien=0.2))]
    return KL.sklej(w, h, parts, seed)


def s_hak_pytanie(st, w, t, T):
    ts, tt = sl("hak_pytanie", "say"), sl("hak_pytanie", "tires")
    A.kadr(st, t, T, "PB", na=(700, 440), ruch_="dojazd", seed=7, wejscie=(0, -30, 0.9), wstrzas=[(ts, 5)])
    kat = -150 * A.gladko(A.okno(t, -0.25, 0.85))
    k = A.ruch(A.okno(t, ts - 0.4, ts), 0.0, 0.05)
    kon = scena(st, t, (66, 48, 42), (56, 40, 35), (116, 74, 48), (92, 62, 44), kat, k, 0.0)
    # opona blokuje drzwi zamiast krzesła
    W.rz(st, t, "opona pod drzwiami", RZ.opona(240, "stal"), 556, 676, w=176, p=W.P.droga + 0.02, rot=-4 + 2 * A.puls(t, 0.2, 0.1, 0.1, 0.4))
    # gwiazda wsuwa się szparą pod drzwiami
    kg = A.ruch(A.okno(t, tt - 0.1, tt + 0.85), 0.0, 0.03)
    if kg > 0:
        gx, gy = 688 + 26 * kg, 588 + 58 * kg
        st.put(KL.spr("gwiazda 260", RZ.gwiazda(260)), gx, gy, W.P.droga + 0.012, w=66 + 34 * kg, anchor=(0.5, 0.5), sy=0.42, rot=8 * math.sin((t - tt) * 6) * (1 - kg), shadow=(1, 3, 4, 0.5), alpha=W.clamp(kg * 6))
        W.poswiata(st, gx, gy, 200, W.P.droga + 0.013, 0.4 * kg, (1.0, 0.86, 0.5))
    if t < 0.95:
        przod = (ZAMEK[0] + 8 + 7 * math.cos(t * 5), ZAMEK[1] - 8 + 7 * math.sin(t * 5))
    elif t < ts + 0.12:
        a = (ZAMEK[0] + 14, ZAMEK[1] - 4)
        kk = A.gladko(A.okno(t, 0.95, ts - 0.42))
        b = kon
        przod = (a[0] + (b[0] - a[0]) * kk, a[1] + (b[1] - a[1]) * kk)
    else:
        kk = A.gladko(A.okno(t, ts + 0.15, ts + 0.6))
        przod = lambda s: (GNIAZDO_D[0] + (s["bark_przod"][0] - 34 - GNIAZDO_D[0]) * kk, GNIAZDO_D[1] + (s["bark_przod"][1] + 92 - GNIAZDO_D[1]) * kk)  # noqa: E731
    pat = A.gladko(A.okno(t, tt + 0.35, tt + 0.6))
    x = A.tor(t, (0.0, 856), (ts + 0.2, 850), (ts + 0.8, 924))
    K.lalka(st, t, "Bras", "bras", x, h=396, flip=-1, przod=przod, tyl=12 + 26 * pat, lokiec=("dol", "dol"), kiwa=22 * pat, lean=-3 * A.puls(t, ts, 0.1, 0.1, 0.3), mina=[(0.0, "strach"), (ts + 0.4, "neutral"), (tt + 0.5, "zdziwienie")])
    # tytuł filmu na nitkach
    te = tt + 0.45
    ka = A.ruch(A.okno(t, te, te + 0.6), 0.0, 0.05)
    if ka > 0:
        with K.uk(st, t).tekst("tytuł filmu", W.P_TEKST, gotowy=ka > 0.99):
            y = W.SW._w_kadrze(st, 700, 120, W.P_TEKST, 410, wys=102)[1] - 300 * (1 - ka)
            st.put(KL.spr("tytuł filmu", tytul()), 624, y, W.P_TEKST, w=410, anchor=(0.5, 0.0), rot=1.2 * math.sin(t * 1.7), shadow=(3, 6, 7, 0.5))
        for s in (-1, 1):
            W.nitka(st, t, "nitki tytułu", [(624 + s * 160, -200), (624 + s * 156, y + 8)], W.P_TEKST - 0.0005, width=2.4, color=(206, 190, 150))
    W.rampa(st)
    st.spot = (690, 520, W.P_LALKI, 470, 0.44)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.05, 0.98, 0.9))


@KL.klocek
def tytul(seed=1621):
    """Tytuł filmu na kremowym kartonie: dwa wiersze."""
    w, h = 640, 158
    im = KL.sklej(w, h, [(KL.R(4, 4, w - 4, h - 4), (244, 234, 208), dict(edge=3, contrast=0.6)), (KL.L([(18, 18), (w - 18, 18), (w - 18, h - 18), (18, h - 18), (18, 18)], 3), (52, 88, 70), dict(cien=0.1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 56), "HE QUIT THE MICHELIN GUIDE.", 34, (52, 42, 36), waga=900)
        KL.napis(d, (w / 2, 106), "IT PUT HIM BACK.", 44, (178, 60, 44), waga=900)
    return KL.warstwa(im, rys)


def s_pow_laska(st, w, t, T):
    tn, tu = sl("pow_laska", "next"), sl("pow_laska", "undo")
    A.kadr(st, t, T, "PB", na=(716, 420), ruch_="odjazd", seed=50, wejscie=(-34, 0, 0.9), drift=0.5)
    kat = -150 + 150 * A.gladko(A.okno(t, -0.2, 1.3))
    k = 1 - A.gladko(A.okno(t, tn - 0.25, tn + 0.3))
    kl_ = 30 * A.ruch(A.okno(t, tu, tu + 0.3), 0.0, 0.06)
    scena(st, t, (88, 104, 118), (78, 94, 108), (112, 90, 74), (104, 96, 92), kat, k, kl_, swietlik=True, wisi=9 * math.sin((t - tn) * 7) * math.exp(-1.6 * max(0, t - tn)) * (t > tn), seed=1631)
    W.rz(st, t, "opona pod drzwiami", RZ.opona(240, "stal"), 556, 676, w=176, p=W.P.droga + 0.02, rot=-4)
    W.snop(st, 620, 60, 620, 520, p=W.P_SC + 0.05, kolor=(208, 226, 240), alpha=0.24)
    # Bras stoi po naszej stronie i nie rusza się (tylko oddech)
    K.lalka(st, t, "Bras", "bras", 900, h=396, flip=-1, przod=6, tyl=6, mina=[(0.0, "neutral"), (tn, "zdziwienie")], kiwa=2)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.94, 0.99, 1.06))
