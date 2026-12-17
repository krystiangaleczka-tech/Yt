"""Miejsce: gabinet prof. Hintona, Toronto 2009, noc (PLAN_MIEJSC: toronto09).

Paleta: atramentowy granat ścian, tweedowy brąz boazerii i regałów, ciepła lampa i zielona lampka bankierska.
Hinton stoi przy wysokim pulpicie (pisał na stojąco — od lat nie siada przez kręgosłup). Ujęcia: hak_email (prolog),
powrot_2009 i hinton_studenci (Akt IV). Studenci wchodzą z prawej kulisy.
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "toronto09"
OKNO = (620, 70, 940, 330)
GRANAT, BRAZ = (38, 50, 82), (104, 72, 50)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, GRANAT, wzor="pasy", wzor_kolor=(46, 60, 96), gzyms=(-6, (196, 182, 146)),
                     boazeria=(400, BRAZ, "plyciny"), cokol=(566, (66, 46, 32)), otwory=[("okno", OKNO)],
                     x0=W.SC_X0, y0=W.SC_Y0, seed=9)


@KL.klocek
def tablica_sieci(w=250, h=180, seed=311):
    """Tablica z rysunkiem sieci neuronowej kredą: trzy warstwy kółek i kreski między nimi."""
    im = KL.tablica(w, h, "zielona", rama_kol=(120, 86, 58), seed=seed).copy()

    def rys(d):
        warstwy = [(w * 0.24, (0.3, 0.5, 0.7)), (w * 0.5, (0.22, 0.4, 0.58, 0.76)), (w * 0.76, (0.4, 0.6))]
        kreda = (232, 236, 226, 200)
        for (xa, ya), (xb, yb) in zip(warstwy, warstwy[1:]):
            for fa in ya:
                for fb in yb:
                    d.line([(xa, h * fa), (xb, h * fb)], fill=(232, 236, 226, 110), width=1)
        for x, ys in warstwy:
            for f in ys:
                d.ellipse([x - 8, h * f - 8, x + 8, h * f + 8], outline=kreda, width=2)
    return KL.warstwa(im, rys)


def scena(st, w, t):
    """Dekoracja gabinetu; zwraca słownik położeń (pulpit, monitor, klawiatura) dla ujęć."""
    W.okno(st, OKNO, KL.okno(320, 260, (222, 214, 196), szpr=(2, 2)), KL.widok(500, 420, "snieg", "zima_noc", seed=4))
    W.snieg(st, t, OKNO, n=26)
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", (112, 80, 56), seed=7))
    W.deko(st, "tablica z siecią", tablica_sieci(), 410, 110, h=180)
    W.deko(st, "dyplom", KL.rama(120, 150, (168, 128, 70), "dyplom", seed=21), 1030, 130, h=130)
    W.mebel(st, t, "regał lewy", "tor_regal_l", KL.regal(300, 540, (92, 62, 42), polki=5, seed=47), 120, 520, rzad="przy_scianie")
    W.mebel(st, t, "regał prawy", "tor_regal_p", KL.regal(300, 540, (92, 62, 42), polki=5, seed=53), 1250, 470, rzad="przy_scianie")
    W.lampa(st, t, 780, KL.lampa("klosz", (176, 122, 72)), h=150, y=-40, seed=761, alpha=0.24)
    geo_b = W.mebel(st, t, "pulpit", "tor_pulpit", KL.biurko(460, 260, (64, 62, 66), styl="metal", blat=(126, 88, 58)), 470, 196,
                    rzad="lalki", glebia=-0.006)  # Hinton stoi obok pulpitu, ręce na klawiaturze przed blatem
    W.na_meblu(st, t, "lampka", KL.lampka(150), "pulpit", 0.1, 92)
    mon = W.na_meblu(st, t, "monitor", KL.monitor(200, 180, styl="crt"), "pulpit", 0.48, 150)
    W.na_meblu(st, t, "klawiatura", W.klawiatura(), "pulpit", 0.86, 22)
    lx, ly = K.uk(st, t).powierzchnia("pulpit", "blat", 0.1)
    st.put(W.J.glow(), lx + 20, ly - 70, W.P_PRZOD + 0.01, w=280, anchor=(0.5, 0.5), mode="add", alpha=0.16, shadow=None,
           tint=(0.7, 1.0, 0.72))
    W.rampa(st)
    kl = K.uk(st, t).powierzchnia("pulpit", "blat", 0.86)
    return dict(mon=mon, kl=kl, blat=geo_b)


def _ekran(st, mon, linie, kursor, alpha=1.0, rozmiar=None):
    W.ekran(st, W.ekran_crt(tuple(linie), kursor=kursor, rozmiar=rozmiar), mon, KL.ekran_monitora(200, 180, "crt"), mon.p + 0.001,
            alpha=alpha)
    x, y = mon(100, 68)
    st.put(W.J.glow(), x, y, mon.p + 0.002, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.14, shadow=None, tint=(0.5, 1.0, 0.6))


def _pisane(t, t0, tekst, cps=14):
    """Ile liter już napisano (pisanie od t0, cps znaków na sekundę)."""
    return tekst[:max(0, min(len(tekst), int((t - t0) * cps)))]


def _pisze(kl, t, t0, t1, reka=0, dx=0.0):
    """Cel dłoni nad klawiaturą: stuka (krótkie uderzenia) między t0 a t1."""
    x, y = kl[0] + dx, kl[1] - 4
    if t0 <= t <= t1:
        y -= 7 * abs(math.sin(t * 13 + reka * 1.7))
    return (x, y)


def _koperta_leci(st, t, t0, start, napis="FREE GPU?"):
    """Koperta wyskakuje z ekranu i łukiem (nad głową profesora) odlatuje w prawo za kadr."""
    if t < t0:
        return
    k = A.okno(t, t0, t0 + 1.25)
    x = A.tor(k, (0.0, start[0]), (0.35, start[0] + 150), (1.0, start[0] + 760))
    y = A.tor(k, (0.0, start[1]), (0.35, start[1] - 190), (1.0, start[1] - 260))
    h = 18 + 54 * A.gladko(min(1.0, k * 3))
    st.put(KL.spr("koperta", W.koperta(napis=napis)), x, y, P.rekwizyty + 0.01, h=h, anchor=(0.5, 0.5),
           rot=-8 + 18 * k + 4 * math.sin(t * 9), shadow=(4, 8, 6, 0.4), z=0.2)


# ─── ujęcia ───

def s_hak_email(st, w, t, T):
    """Z: od pierwszej klatki zbliżenie ekranu: profesor pisze dużymi literami „1 FREE GPU?”; przed „asked” kamera odjeżdża do niego, ENTER na „asked”, koperta wylatuje w prawo na „one free card”."""
    A.kadr(st, t, T, "PB", na=(560, 446), ruch_="przejazd", typ_do="Z", seed=7)
    m = scena(st, w, t)
    t_enter, t_leci = sl("hak_email", "asked"), sl("hak_email", "one")
    tekst = _pisane(t, 0.3, "1 FREE GPU?")
    # ocena 16.12.2026: „drobne napisy na ekranach (monitor w cz. 1, 0:12) są nieczytelne” — dwie linie dużymi literami
    # i ujęcie zaczyna się na ekranie; na „asked” (ENTER) kamera odjeżdża do Hintona
    linie = ["TO: NVIDIA", tekst] if t < t_enter + 0.15 else ["TO: NVIDIA", "SENT"]
    _ekran(st, m["mon"], linie, kursor=int(t * 4) % 2 == 0 and t < t_enter, rozmiar=200 * 0.24)
    W.najazd(st, t, -0.3, m["mon"](100, 80), m["mon"].p, m=3.0, dl=0.3, t1=t_enter - 0.35, dl1=0.4)
    enter = A.puls(t, t_enter - 0.15, 0.12, 0.08, 0.2)
    K.lalka(st, t, "hinton", "hinton", 690, flip=-1, lean=-2 * enter,
            przod=_pisze(m["kl"], t, 0.3, t_enter - 0.3, 0, -10) if t < t_enter - 0.3 else (m["kl"][0] - 14, m["kl"][1] - 14 + 12 * enter),
            tyl=_pisze(m["kl"], t, 0.3, t_enter - 0.3, 1, 22), lokiec=("dol", "dol"),
            mina=[(0.0, "neutral"), (t_leci + 0.1, "zdziwienie")])
    _koperta_leci(st, t, t_leci, m["mon"](100, 68))
    W.zawieszka_czas(st, t, "TORONTO, 2009", t0=0.1, trwanie=2.4, x=300, y=92)
    W.swiatlo(st, w, t, extra=(0.95, 0.97, 1.04))


def s_powrot_2009(st, w, t, T):
    """PP: ten sam gabinet; od pierwszej klatki Hinton stuka w klawiaturę (kamera sunie od ekranu do niego); podpis GEOFFREY HINTON na imię, ENTER na „arrived”, koperta odlatuje na „free hardware”."""
    A.kadr(st, t, T, "PP", na=(590, 430), ruch_="dojazd", seed=8, wejscie=(-80, -30, 1.0))
    m = scena(st, w, t)
    t_enter, t_leci = sl("powrot_2009", "arrived"), sl("powrot_2009", "free")
    tekst = _pisane(t, 0.0, "free hardware?")
    linie = ["TO: NVIDIA", "Could you spare", tekst] if t < t_enter + 0.15 else ["TO: NVIDIA", "SENDING...", ""]
    _ekran(st, m["mon"], linie, kursor=int(t * 4) % 2 == 0 and t < t_enter)
    enter = A.puls(t, t_enter - 0.15, 0.12, 0.08, 0.2)
    K.lalka(st, t, "hinton", "hinton", 690, flip=-1, lean=-2 * enter,
            przod=_pisze(m["kl"], t, 0.0, t_enter - 0.3, 0, -10) if t < t_enter - 0.3 else (m["kl"][0] - 14, m["kl"][1] - 14 + 12 * enter),
            tyl=_pisze(m["kl"], t, 0.0, t_enter - 0.3, 1, 22))
    _koperta_leci(st, t, t_leci, m["mon"](100, 68), "FREE GPU?")
    W.podpis(st, t, "GEOFFREY HINTON", 700, 250, t0=sl("powrot_2009", "Geoffrey") - 0.1, trwanie=2.0)
    W.swiatlo(st, w, t, extra=(0.95, 0.97, 1.04))


def s_hinton_studenci(st, w, t, T):
    """PP: od pierwszej klatki koperta NO wlatuje z prawej (z biura NVIDII) prosto w dłoń Hintona, kamera idzie za nią;
    Hinton wzrusza ramionami; wchodzą Alex i Ilya; na odwrocie koperty lista zakupów — Alex ją
    bierze i obaj wychodzą w prawo."""
    A.kadr(st, t, T, "PP", na=(780, 410), ruch_="dojazd", seed=9, wejscie=(70, -30, 0.9))
    m = scena(st, w, t)
    _ekran(st, m["mon"], ["RE: FREE GPU?", "NVIDIA:", "No."], kursor=False)
    t_wzr, t_alex, t_ilya, t_shop = (sl("hinton_studenci", s) for s in ("shrugged", "Alex", "Ilya", "shopping"))
    t_odwr, t_daje, t_bierze = t_shop - 0.55, t_shop + 0.05, t_shop + 0.55
    wzr = A.puls(t, t_wzr, 0.18, 0.35, 0.3)
    hx = A.tor(t, (t_odwr - 0.3, 690), (t_daje, 730))
    spotkanie = (792, 548)
    przod_h = A.siega(spotkanie, t, t_daje - 0.35, t_daje + 0.1, t_bierze, t_bierze + 0.45, kat0=40)
    szk_h = K.lalka(st, t, "hinton", "hinton", hx, flip=1, kiwa=-7 * wzr,
                    przod=(40 + 26 * wzr) if t < t_daje - 0.35 else (przod_h if t < t_bierze + 0.45 else
                                                                      A.tor(t, (t_bierze + 0.45, 40), (t_bierze + 0.9, 6))),
                    tyl=6 + 30 * wzr,
                    mina=[(0.0, "neutral"), (t_daje, "radosc")])
    # Alex i Ilya wchodzą z prawej kulisy, stają, potem obracają się i wychodzą w prawo
    a_tor = ((1.0, 1560), (2.2, 880), (t_bierze + 0.7, 880), (T - 0.2, 1480))
    i_tor = ((1.3, 1680), (2.5, 1010), (t_bierze + 0.8, 1010), (T - 0.1, 1600))
    a_f = A.zwrot(t, t_bierze + 0.45, -1, 1)
    i_f = A.zwrot(t, t_bierze + 0.55, -1, 1)
    przod_a = A.siega(spotkanie, t, t_daje - 0.2, t_daje + 0.15) if t < t_bierze + 0.3 else 40
    szk_a = K.lalka(st, t, "alex", "alex", flip=a_f, przod=przod_a, kiwa=4 * A.puls(t, t_bierze, 0.15, 0.2, 0.2),
                    mina=[(0.0, "neutral"), (t_bierze, "radosc")], **A.chod(t, *a_tor))
    K.lalka(st, t, "ilya", "ilya", flip=i_f, kiwa=4 * A.puls(t, t_bierze + 0.1, 0.15, 0.2, 0.2), **A.chod(t, *i_tor))
    # koperta: w dłoni Hintona (NO, potem odwrócona listą), od t_bierze w dłoni Alexa
    strona = "przod" if t < t_odwr else "tyl"
    img = W.koperta(stempel=True) if strona == "przod" else W.koperta(strona="tyl", napis="BUY\n2 GPUs")
    obr = abs(math.cos(math.pi * A.gladko(A.okno(t, t_odwr - 0.2, t_odwr + 0.2))))
    if t < t_bierze:
        if szk_h is not None:
            hx_, hy_ = szk_h["przod"]["dlon"]
            q = A.gladko(A.okno(t, -0.25, 0.5))  # koperta wlatuje z prawej w dłoń
            hx_, hy_ = 1340 + (hx_ - 1340) * q, 220 + (hy_ - 220) * q - 70 * math.sin(math.pi * q)
            st.put(KL.spr("koperta", img), hx_, hy_, szk_h["p"], h=64, anchor=(0.5, 0.62), rot=-6 - 40 * (1 - q), sx=max(0.05, obr),
                   shadow=(3, 5, 5, 0.4), z=0.1)
    elif szk_a is not None:
        W.w_dloni(st, t, "koperta", img, szk_a, (0.5, 0.62), 64, rot=6)
    W.podpis(st, t, "ALEX KRIZHEVSKY", 880, 238, t0=t_alex - 0.1, trwanie=1.0)
    W.podpis(st, t, "ILYA SUTSKEVER", 1010, 300, t0=t_ilya - 0.1, trwanie=1.3)
    W.swiatlo(st, w, t, extra=(0.95, 0.97, 1.04))
