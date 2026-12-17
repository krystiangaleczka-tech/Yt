"""Miejsce: ulica pod ekranem giełdy NASDAQ nocą, jesień 2008, deszcz (PLAN_MIEJSC: wallstreet08_zewn).

Paleta: czerń mokrego asfaltu, granat szkła, zieleń → czerwień ekranu, żółta marynarka maklera. Fasada z ciemnych
paneli z wielkim ekranem NASDAQ · NVDA i paskiem notowań, z prawej pionowy neon z wiadomościami (DOW −777 z 29.09.2008),
na dole oszklony hol giełdy; mokra ulica, przechodnie z parasolami, makler i trzej analitycy na chodniku.
Ujęcie: krach_80 (Akt III, scena poważna, bez gagów).
"""
import wspolne as W
from wallstreet08 import KURS, TAB, ZWYKLE, X_AN1, X_AN2, X_AN3, X_MAK, okulary, raport, tablica
from wspolne import A, K, KL, sl

MIEJSCE = "wallstreet08_zewn"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
FX0, FY0, FW, FH = -260, -140, 1800, 744  # fasada giełdy: szersza niż kadr, ściana do ziemi (y 604)
HOL = (120, 430, 1160, 604)  # oszklony hol na parterze


@KL.klocek
def neon_news(tekst="DOW −777", seed=1851):
    """Pionowy neon z wiadomościami na fasadzie (arkusz 120 × 300)."""
    w, h = 120, 300
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (40, 40, 48), dict(edge=2)), (KL.R(8, 8, w - 8, h - 8), (14, 14, 20), dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 40), "NEWS", 26, (250, 230, 120), waga=900)
        for i, slowo in enumerate(tekst.split()):
            KL.napis(d, (w / 2, 120 + 56 * i), slowo, 30, (250, 90, 80), waga=900)
    return KL.warstwa(im, rys)


def fasada():
    return KL.fasada(FW, FH, (34, 38, 52), wzor="panele", drzwi=[(HOL[0] - FX0, HOL[1] - FY0, HOL[2] - FX0, HOL[3] - FY0)],
                     opaska=(70, 76, 92), seed=1853)


def scena(st, w, t, czerw, kurs, lit):
    W.niebo(st, "deszcz", seed=1855)
    st.put(KL.spr("hol giełdy", KL.wnetrze_za_oknem(int(HOL[2] - HOL[0]) + 40, 190, (104, 106, 120), sufit=True, meble=False, seed=1857)),
           (HOL[0] + HOL[2]) / 2, HOL[1] - 8, W.P_ZA_FASADA, w=HOL[2] - HOL[0] + 40, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("fasada giełdy", fasada(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=None)
    st.put(KL.spr("szyby holu", KL.okno(int(HOL[2] - HOL[0]), int(HOL[3] - HOL[1]), (70, 76, 92), szpr=(8, 1), seed=1859)),
           (HOL[0] + HOL[2]) / 2, (HOL[1] + HOL[3]) / 2, W.P_SC + 0.002, w=HOL[2] - HOL[0], anchor=(0.5, 0.5), shadow=None)
    tablica(st, t, czerw, kurs, lit)
    x0, y0, tw, th = TAB
    for kol, a in (((0.5, 1.0, 0.55), 1 - czerw), ((1.0, 0.3, 0.25), czerw)):  # ekran oświetla ulicę
        if a > 0.01:
            st.put(W.J.glow(), x0 + tw / 2, y0 + th / 2, W.P_DEKO + 0.006, w=1500, anchor=(0.5, 0.5), mode="add", alpha=0.22 * a, shadow=None,
                   tint=kol)
            st.put(KL.spr("odblask ekranu", KL.plama(900, 120, (255, 255, 255))), x0 + tw / 2, 650, W.P.droga + 0.003, w=1300,
                   anchor=(0.5, 0.5), mode="add", alpha=0.2 * a, shadow=None, tint=kol)
    W.deko(st, "neon NEWS", neon_news(), 1110, 60, h=300)
    W.podloga(st, KL.ulica(2800, 170, chodnik=0.3, asfalt=(30, 32, 40), plyty=(70, 72, 82), linie="pasy", mokra=True, seed=1861))
    W.przechodnie(st, t, [(1500, -70, 150, (40, 44, 56), "parasol", 1871), (-120, 62, 146, (56, 50, 54), "parasol", 1873),
                          (1250, -55, 152, (46, 54, 70), "parasol", 1875), (300, 48, 148, (60, 56, 60), "teczka", 1877)])
    W.latarnia(st, -40, y=120, h=580, barwa=(0.9, 0.9, 1.0), seed=1879)
    W.deszcz(st, t, seed=1881)


def s_krach_80(st, w, t, T):
    """PO odjazd, scena poważna (kamera wchodzi w ruchu): nocna ulica w deszczu pod wielkim ekranem NASDAQ · NVDA na
    fasadzie; od pierwszej klatki makler pokazuje ekran i woła, analitycy stoją na chodniku, przechodnie z parasolami;
    na „crash hit” ekran, pasek notowań i cała ulica czerwienieją; na „lost” linia NVDA spada stromo, na „eighty percent”
    zapala się −80% i kamera doskakuje do tablicy; wszyscy nieruchomieją, analityk zdejmuje okulary; na ekranie 52-WEEK LOW."""
    t_cr, t_lo, t_80 = sl("krach_80", "crash"), sl("krach_80", "lost"), sl("krach_80", "eighty")
    A.kadr(st, t, T, "PO", na=(620, 380), ruch_="odjazd", pf=0.76, seed=107, wejscie=(70, -35, 1.0))
    czerw = A.gladko(A.okno(t, t_cr, t_cr + 0.5))
    kurs = ZWYKLE - 1 + A.okno(t, 0.0, t_cr) + (len(KURS) - 1 - ZWYKLE) * A.gladko(A.okno(t, t_lo, t_80 + 0.1))
    lit = A.ruch(A.okno(t, t_80, t_80 + 0.35), 0.0, 0.1)
    scena(st, w, t, czerw, kurs, lit)
    stop = A.gladko(A.okno(t, t_80, t_80 + 0.4))  # zastygają
    piers = lambda s: (s["bark_przod"][0] + 40, s["bark_przod"][1] + 60)  # noqa: E731
    # makler: przed krachem pokazuje tablicę i coś woła, na „crash” opuszcza rękę, na −80% łapie się za potylicę
    if t < t_80 + 0.2:
        pm = A.wskazuje(t, -0.15, t_cr + 0.2, kat=125)
        tm = 8
    else:  # tylna dłoń na potylicę (przednia ręka zwisa — twarz odsłonięta)
        pm = 8
        tm = A.siega(lambda s: s["punkt"](124, 92), t, t_80 + 0.25, t_80 + 0.75, kat0=8, reka="tyl", luk=0)
    K.lalka(st, t, "makler", "makler", X_MAK, flip=1, przod=pm, tyl=tm, mowi=[(0.0, t_cr)],
            mina=[(0.0, "neutral"), (t_cr + 0.2, "zdziwienie")], kiwa=5 * stop)
    # analityk 1: czyta raport przy piersi, na „crash” podnosi wzrok, po −80% opuszcza raport
    czyta = lambda s: (s["bark_przod"][0] + 46, s["bark_przod"][1] + 44)  # noqa: E731
    if t < t_80 + 0.5:
        p1 = A.siega(czyta, t, -2, -1.9, kat0=8, luk=0)
    else:
        p1 = A.siega(czyta, t, -2, -1.9, t_80 + 0.5, t_80 + 1.3, kat0=8, luk=0)
    a1 = K.lalka(st, t, "analityk1", "analityk1", X_AN1, flip=1, przod=p1, tyl=8,
                 mina=[(0.0, "neutral"), (t_cr + 0.15, "zdziwienie")], kiwa=4 * (1 - A.okno(t, t_cr, t_cr + 0.3)) - 3 * stop)
    if a1 is not None:
        W.w_dloni(st, t, "raport", raport(), a1, (0.2, 0.7), 50, rot=-8, napis=False)
    # analityk 2: wskazuje tablicę przed krachem; po −80% zdejmuje okulary
    t_o0, t_o1 = t_80 + 0.6, t_80 + 1.2  # dłoń do okularów, zdjęte
    oko = lambda s: s["punkt"](176, 124)  # noqa: E731
    if t < t_cr + 0.4:
        p2 = A.wskazuje(t, 0.3, t_cr, kat=120)
    elif t < t_o1:
        p2 = A.siega(oko, t, t_o0 - 0.4, t_o0, kat0=8, luk=0)
    else:
        q = A.gladko(A.okno(t, t_o1, t_o1 + 0.8))

        def p2(s, q=q):
            a, b = oko(s), piers(s)
            return a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
    klucz2 = "analityk2_bez" if t >= t_o1 else "analityk2"
    a2 = K.lalka(st, t, "analityk2", klucz2, X_AN2, flip=-1, przod=p2, tyl=8,
                 mina=[(0.0, "neutral"), (t_cr + 0.15, "zdziwienie"), (t_80 + 0.4, "neutral")], kiwa=6 * stop)
    if a2 is not None and t >= t_o1:
        W.w_dloni(st, t, "okulary", okulary(), a2, (0.5, 0.5), 18, napis=False)
    # analityk 3: ręce w kieszeniach, odwraca głowę ku tablicy i opuszcza ją
    K.lalka(st, t, "analityk3", "analityk3", X_AN3, flip=-1, przod=8, tyl=8,
            mina=[(0.0, "neutral"), (t_lo, "zdziwienie"), (t_80 + 0.6, "neutral")], kiwa=8 * stop)
    # ocena 16.12.2026: „brakuje szybszych najazdów w kluczowych momentach (krach 2008)” — na „eighty percent” kamera
    # doskakuje do spadającej linii i −80%, potem wraca na zastygłą ulicę
    W.najazd(st, t, t_80 - 0.1, (TAB[0] + TAB[2] * 0.68, TAB[1] + TAB[3] * 0.45), W.P_DEKO + 0.004, m=2.3, dl=0.25,
             t1=t_80 + 1.25, dl1=0.45)
    if t >= t_80 + 2.0:
        W.SW.tabliczka_akcent(st, "52-WEEK LOW", 470, TAB[1] + 178, styl="czerwony", h=40 * A.gladko(A.okno(t, t_80 + 2.0, t_80 + 2.4)) + 0.01,
                           p=W.P_DEKO + 0.004)
    W.swiatlo(st, w, t, dim=0.88 - 0.1 * stop, extra=(0.94 + 0.1 * czerw, 0.94 - 0.06 * czerw, 1.06 - 0.1 * czerw))
