"""Miejsce: sala zarządu Segi w Tokio — 1996 noc → świt (tokio_*), 1999 dzień (sega_sprzedaz) (PLAN_MIEJSC: sega).

Paleta: kobalt ścian, biel przesuwanych ścianek, jasne drewno stołu i listew. Z lewej trzy przesuwane ścianki
z papieru na drewnianej kratce, z prawej duże okno na miasto (nocne światła, świt, dzień); dwie białe lampy kule nad
długim stołem na przodzie. Irimajiri siedzi u prawego końca stołu w czarnym fotelu, Jensen stoi u lewego jak petent.
Ujęcia: tokio_wejscie, tokio_spowiedz, tokio_ratunek (Akt I, poważne), sega_sprzedaz (Akt II).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "sega"
KOBALT, BIEL, DREWNO = (44, 70, 128), (236, 234, 226), (206, 172, 120)
OKNO = (640, 120, 1130, 420)
SCIANKI = (110, 260, 410)  # środki przesuwanych ścianek (szer. 150)
STOL_X, STOL_W, STOL_H = 660, 700, 160  # stół od 310 do 1010, blat na y 548
X_IRI, X_JEN = 905, 500
SIEDZISKO_Y = 590
FU_KONTR0, FU_KONTR1, FU_KONTR2 = 0.371, 0.5, 0.7  # kontrakt: położony, dopchnięty, dojechał do Irimajiriego
H_KONTR = 40
H_CZEK = 50
GROT = 16  # grot flamastra pod dłonią (px)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, KOBALT, wzor="panele", wzor_kolor=KL.sh(KOBALT, 0.9), gzyms=(-6, BIEL),
                     boazeria=(520, DREWNO, "listwy"), cokol=(566, KL.sh(DREWNO, 0.7)), otwory=[("okno", OKNO)],
                     opaska=BIEL, x0=W.SC_X0, y0=W.SC_Y0, seed=916)


def fu(x):
    """Ułamek blatu stołu dla x w kadrze."""
    return (x - (STOL_X - STOL_W / 2)) / STOL_W


def x_fu(f):
    return STOL_X - STOL_W / 2 + STOL_W * f


@KL.klocek
def scianka(w=150, h=416, seed=931):
    """Przesuwana ścianka: biały papier na kratce z jasnego drewna."""
    parts = [(KL.R(0, 0, w, h), DREWNO, dict(edge=2)), (KL.R(8, 8, w - 8, h - 8), BIEL, dict(kind="gladki", contrast=0.25))]
    for x in (w / 3, 2 * w / 3):
        parts.append((KL.R(x - 3, 8, x + 3, h - 8), KL.sh(DREWNO, 0.95)))
    for y in range(60, int(h) - 20, 70):
        parts.append((KL.R(8, y - 3, w - 8, y + 3), KL.sh(DREWNO, 0.95)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def kontrakt(skreslony=False, seed=933):
    """Gruby kontrakt NV2 leżący na stole, widziany od grzbietu (arkusz 150 × 40): okładki, kartki, etykieta NV2."""
    w, h = 150, 40
    parts = [(KL.R(0, 0, w, 7), (40, 52, 96), dict(edge=1)), (KL.R(2, 7, w - 2, h - 7), (238, 232, 214), dict(kind="gladki", edge=1)),
             (KL.R(0, h - 7, w, h), (40, 52, 96), dict(edge=1)), (KL.R(w / 2 - 34, 9, w / 2 + 34, h - 9), (250, 250, 246), dict(kind="gladki", edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for y in range(9, h - 8, 3):
            d.line([(4, y), (w / 2 - 38, y)], fill=(180, 170, 150, 120), width=1)
            d.line([(w / 2 + 38, y), (w - 4, y)], fill=(180, 170, 150, 120), width=1)
        KL.napis(d, (w / 2, h / 2), "NV2", 18, (30, 40, 80), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def marker(seed=935):
    """Czerwony flamaster (arkusz 12 × 64, grot u dołu)."""
    return KL.sklej(12, 64, [(KL.R(1, 0, 11, 50), (196, 40, 36), dict(edge=1)), (KL.P([(2, 50), (10, 50), (6, 64)]), (60, 40, 40))], seed)


@KL.klocek
def czek_sega(seed=937):
    """Czek Segi dla NVIDII na $5 MILLION (inwestycja z 1996; kwota z Tae Kim, The Nvidia Way, KARTA §2a)."""
    w, h = 200, 86
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (206, 222, 240), dict(kind="gladki", edge=2, contrast=0.4)),
                         (KL.R(6, 6, w - 6, h - 6), (222, 234, 246), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 18), "SEGA ENTERPRISES", 15, (30, 52, 120), waga=900)
        KL.napis(d, (14, 40), "PAY TO: NVIDIA", 11, (60, 70, 90), anchor="lm", waga=700)
        KL.napis(d, (w / 2, 62), "$5 MILLION", 24, (20, 30, 70), waga=900)
        d.line([(120 + i * 5, 78 + 3 * math.sin(i * 1.7)) for i in range(12)], fill=(40, 50, 120, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def kwit(seed=939):
    """Kwit sprzedaży akcji (arkusz 170 × 110): NVDA, $5M → $15M; pieczątkę SOLD kładzie scena."""
    w, h = 170, 110
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (246, 242, 230), dict(kind="gladki", edge=2))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 18), "NVDA SHARES", 15, (40, 40, 50), waga=900)
        KL.napis(d, (38, 48), "$5M", 20, (60, 60, 70), waga=900)
        KL.napis(d, (124, 48), "$15M", 22, (30, 110, 60), waga=900)
        d.line([(62, 48), (88, 48)], fill=(30, 110, 60, 255), width=3)
        d.polygon([(86, 42), (96, 48), (86, 54)], fill=(30, 110, 60, 255))
        d.line([(16, 66), (w - 16, 66)], fill=(160, 150, 130, 200), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def stempel_sold(seed=941):
    im = KL.sklej(96, 40, [(KL.R(0, 0, 96, 40), (0, 0, 0), dict(kind="gladki"))], seed)
    im.putalpha(0)

    def rys(d):
        d.rectangle([2, 2, 93, 37], outline=(196, 36, 32, 230), width=3)
        KL.napis(d, (48, 20), "SOLD", 24, (196, 36, 32), waga=900)
    return KL.warstwa(im, rys)


def _okno_pora(st, t, swit=0.0, dzien=False):
    """Okno na miasto: noc, świt (0..1 przenika z nocy) albo dzień."""
    x0, y0, x1, y1 = OKNO
    rama = KL.okno(x1 - x0, y1 - y0, BIEL, szpr=(3, 1), seed=943)
    wid = KL.widok(x1 - x0 + 140, 420, "miasto", "dzien" if dzien else "noc", seed=945)
    W.okno(st, OKNO, rama, wid)
    if swit > 0.0 and not dzien:
        st.put(KL.spr("widok świt", KL.widok(x1 - x0 + 140, 420, "miasto", "swit", seed=945), rim=0, crop=False, pad=0),
               (x0 + x1) / 2, (y0 + y1) / 2, W.P_WIDOK + 0.001, w=x1 - x0 + 140, anchor=(0.5, 0.5), shadow=None, alpha=swit)


def scena(st, w, t, swit=0.0, dzien=False, fotel=True):
    """Sala: okno (pora), ściana, przesuwane ścianki, lampy kule, fotel Irimajiriego, długi stół."""
    _okno_pora(st, t, swit, dzien)
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "parkiet", (190, 156, 110), seed=947))
    for i, x in enumerate(SCIANKI):
        W.deko(st, f"ścianka {i}", scianka(seed=931 + i), x + (18 if i == 1 else 0), 150, h=416, p=W.P_DEKO + 0.001 * i)
    noc = 0.0 if dzien else 1.0 - 0.6 * swit
    for i, x in enumerate((480, 840)):
        W.lampa(st, t, x, KL.lampa("kula", (244, 242, 236)), h=150, y=10, seed=950 + i, swiatlo_=(1.0, 0.9, 0.7),
                alpha=0.24 * noc + 0.04, w_swiatla=480)
    if fotel:
        W.mebel(st, t, "fotel Irimajiriego", "sg_fotel", (KL.krzeslo(300, (36, 36, 42), styl="skora", seed=951), {}), X_IRI + 10, 270,
                rzad="przy_scianie", glebia=-3.0)
    W.mebel(st, t, "stół", "sg_stol", KL.stol(STOL_W, 180, DREWNO, nogi=KL.sh(DREWNO, 0.7), seed=953), STOL_X, STOL_H, rzad="przod")
    W.rampa(st)


def irimajiri(st, t, x=X_IRI, siedzi=True, **kw):
    a = dict(flip=-1, przod=24, tyl=18, mina="neutral")
    if siedzi:
        a.update(y=W.y_siedzi("irimajiri", 312, SIEDZISKO_Y), siedzi=True)
    a.update(kw)
    return K.lalka(st, t, "irimajiri", "irimajiri", x, **a)


def nad_stolem(fu_, h=H_KONTR):
    """Środek dolnej krawędzi rzeczy stojącej na blacie w ułamku fu_."""
    return x_fu(fu_), 708 - STOL_H


def s_tokio_wejscie(st, w, t, T):
    """PP, poważne: noc, SEGA, 1996; Irimajiri czeka przy stole; od pierwszej klatki młody Jensen wchodzi z lewej
    z grubym kontraktem NV2 (kamera idzie z nim) i na „face” staje u końca stołu; Irimajiri podnosi wzrok; na „Shoichiro” podpis."""
    t_jen, t_boss, t_sho = sl("tokio_wejscie", "Jensen"), sl("tokio_wejscie", "boss"), sl("tokio_wejscie", "Shoichiro")
    A.kadr(st, t, T, "PP", na=(660, 430), ruch_="dojazd", seed=81, wejscie=(-80, 0, 1.0))
    scena(st, w, t)
    ch = A.chod(t, (-0.45, -150), (t_jen + 1.1, X_JEN), krok=7, pochyl=2)
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", flip=1, przod=lambda szk: A.niesie(szk, 0.6, "przod", 34), tyl=8,
                  mina="neutral", kiwa=4, **ch)
    W.w_dloni(st, t, "kontrakt NV2 w dłoni", kontrakt(), jen, (0.3, 0.5), H_KONTR)
    irimajiri(st, t, kiwa=-4 + 6 * A.gladko(A.okno(t, t_boss - 0.2, t_boss + 0.4)))
    W.zawieszka_czas(st, t, "SEGA, 1996", t0=0.2, trwanie=2.4, x=300, y=110)
    W.podpis(st, t, "SHOICHIRO IRIMAJIRI", 905, 330, t0=t_sho, trwanie=T - t_sho)
    W.swiatlo(st, w, t, dim=0.84, extra=(0.9, 0.93, 1.06))


def _rece_spowiedzi(t, t_adm, t_wrong, t_cancel, t_pay):
    """Przednia ręka Jensena w tokio_spowiedz: kładzie kontrakt, sięga po flamaster do kieszeni, skreśla NV2,
    dopycha kontrakt; obie ręce otwiera na „still pay”."""
    kx0, ky = nad_stolem(FU_KONTR0)
    if t < t_adm + 0.4:
        q = A.gladko(A.okno(t, min(t_adm - 0.2, 0.0), t_adm + 0.25))
        return lambda szk: (A.niesie(szk, 0.6, "przod", 34)[0] + (kx0 - 45 - A.niesie(szk, 0.6, "przod", 34)[0]) * q,
                            A.niesie(szk, 0.6, "przod", 34)[1] + (ky - 20 - A.niesie(szk, 0.6, "przod", 34)[1]) * q), 8
    if t < t_wrong - 0.9:
        return A.siega((kx0 - 45, ky - 20), t, t_adm + 0.4, t_adm + 0.41, t_adm + 0.45, t_adm + 0.9, kat0=10, luk=0), 8
    if t < t_wrong + 0.9:
        kies = lambda szk: szk["punkt"](168, 300)  # noqa: E731  kieszeń marynarki
        if t < t_wrong - 0.1:
            return A.siega(kies, t, t_wrong - 0.9, t_wrong - 0.55), 8
        q = A.gladko(A.okno(t, t_wrong - 0.1, t_wrong))
        k = A.gladko(A.okno(t, t_wrong, t_wrong + 0.55))
        cel = (kx0 - 32 + 64 * k, ky - 18 - 4 * k - GROT)  # dłoń nad grotem, grot idzie przez etykietę NV2
        return lambda szk: (szk["punkt"](168, 300)[0] + (cel[0] - szk["punkt"](168, 300)[0]) * q,
                            szk["punkt"](168, 300)[1] + (cel[1] - szk["punkt"](168, 300)[1]) * q), 8
    if t < t_cancel - 0.3:
        return A.siega((kx0 + 32, ky - 78), t, t_wrong + 0.9, t_wrong + 0.91, t_wrong + 0.95, t_wrong + 1.4, kat0=10, luk=0), 8
    lewy0, lewy1 = x_fu(FU_KONTR0) - 75, x_fu(FU_KONTR1) - 75
    k = A.gladko(A.okno(t, t_cancel, t_cancel + 0.45))
    przod = A.siega((lewy0 - 4 + (lewy1 - lewy0) * k, ky - 22), t, t_cancel - 0.3, t_cancel, t_cancel + 0.5, t_cancel + 0.8, kat0=8)
    tyl = 8
    if t >= t_pay - 0.3:
        przod = A.wskazuje(t, t_pay - 0.3, t_pay + 0.8, kat=46, kat0=8, drgnie=False)
        tyl = A.wskazuje(t, t_pay - 0.25, t_pay + 0.85, kat=40, kat0=8, drgnie=False)
    return przod, tyl


def s_tokio_spowiedz(st, w, t, T):
    """Z, poważne: na „admitted” Jensen kładzie kontrakt NV2 na stole; na „wrong design” skreśla NV2 czerwonym
    flamastrem; na „cancel” przesuwa kontrakt do Irimajiriego i cofa dłonie, na „still pay” otwiera je; Irimajiri słucha
    w bezruchu i powoli kiwa głową. Od pierwszej klatki kontrakt schodzi na stół, a kamera idzie za nim w dół."""
    t_adm, t_wrong = sl("tokio_spowiedz", "admitted"), sl("tokio_spowiedz", "wrong")
    t_cancel, t_pay = sl("tokio_spowiedz", "cancel"), sl("tokio_spowiedz", "still")
    A.kadr(st, t, T, "Z", na=(680, 470), ruch_="dojazd", seed=82, wejscie=(0, -40, 0.9))
    scena(st, w, t)
    przod, tyl = _rece_spowiedzi(t, t_adm, t_wrong, t_cancel, t_pay)
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", X_JEN, flip=1, przod=przod, tyl=tyl,
                  mina=[(0.0, "neutral"), (t_wrong, "zlosc"), (t_wrong + 1.2, "neutral")], kiwa=4 + 6 * A.okno(t, t_wrong, t_wrong + 0.5) * (1 - A.okno(t, t_cancel, t_cancel + 0.4)))
    # kontrakt: w dłoni, na stole, dopchnięty i sunący do Irimajiriego
    if t < t_adm:
        W.w_dloni(st, t, "kontrakt NV2 w dłoni", kontrakt(), jen, (0.3, 0.5), H_KONTR)
    else:
        f = FU_KONTR0
        if t >= t_cancel:
            f = FU_KONTR0 + (FU_KONTR1 - FU_KONTR0) * A.gladko(A.okno(t, t_cancel, t_cancel + 0.45))
            f += (FU_KONTR2 - FU_KONTR1) * A.ruch(A.okno(t, t_cancel + 0.4, t_cancel + 1.4), 0.0, 0.02)
        W.na_meblu(st, t, "kontrakt NV2", kontrakt(), "stół", f, H_KONTR)
        if t >= t_wrong:  # skreślenie rośnie za grotem flamastra
            kx, ky = nad_stolem(f)
            k = A.gladko(A.okno(t, t_wrong, t_wrong + 0.55))
            st.line([(kx - 32, ky - 18), (kx - 32 + 64 * k, ky - 18 - 4 * k)], W.U.RZEDY_WNETRZA["przod"] + 0.01, width=4.5,
                    color=(200, 30, 28), alpha=0.95)
    if t_wrong - 0.55 <= t < t_wrong + 0.9 and jen is not None:
        W.w_dloni(st, t, "flamaster", marker(), jen, (0.5, 1.0 - GROT / 46), 46, napis=False)
    kiw = 9 * (A.puls(t, t_pay + 0.6, 0.45, 0.3, 0.5) + A.puls(t, t_pay + 1.6, 0.45, 0.3, 0.5))
    irimajiri(st, t, kiwa=kiw)
    W.swiatlo(st, w, t, dim=0.84, extra=(0.9, 0.93, 1.06))


def s_tokio_ratunek(st, w, t, T):
    """PŚ: ta sama sala, za oknem świta (kamera od pierwszej klatki schodzi od okna do stołu); na „Irimajiri” Irimajiri wstaje i lekko się kłania; na „five million” kładzie
    na stole czek $5 MILLION i przesuwa go do Jensena; na „lifeline” Jensen bierze czek obiema rękami i kłania się
    głęboko (ulga); Irimajiri odpowiada skinieniem."""
    t_iri, t_five, t_life = sl("tokio_ratunek", "Irimajiri"), sl("tokio_ratunek", "five"), sl("tokio_ratunek", "lifeline")
    A.kadr(st, t, T, "PS", na=(700, 450), ruch_="dojazd", seed=83, wejscie=(110, -60, 1.1))
    swit = A.gladko(A.okno(t, 0.0, 3.5))
    scena(st, w, t, swit=swit)
    W.na_meblu(st, t, "kontrakt NV2", kontrakt(), "stół", FU_KONTR2, H_KONTR)
    kx, ky = nad_stolem(FU_KONTR2)
    st.line([(kx - 32, ky - 18), (kx + 32, ky - 22)], W.U.RZEDY_WNETRZA["przod"] + 0.01, width=4.5, color=(200, 30, 28), alpha=0.95)
    # Irimajiri: wstaje, kłania się, wyjmuje czek, robi krok, stawia czek na stole i przesuwa go do Jensena
    t_wst = t_iri - 0.15
    x_iri = A.tor(t, (t_five - 0.7, X_IRI), (t_five - 0.15, 780))
    ukl = 8 * A.puls(t, t_iri + 0.3, 0.25, 0.25, 0.35)
    kies = lambda szk: szk["punkt"](132, 300)  # noqa: E731  wewnętrzna kieszeń marynarki
    cz0, cz1, cz2 = x_fu(0.5), x_fu(0.46), x_fu(0.36)  # czek: postawiony przed kontraktem, dopchnięty, dojechał do Jensena
    if t < t_five - 0.05:
        p_iri = A.siega(kies, t, t_five - 0.9, t_five - 0.6, kat0=24)
        if t >= t_five - 0.6:
            q = A.gladko(A.okno(t, t_five - 0.6, t_five - 0.05))
            p_iri = lambda szk, q=q: (kies(szk)[0] + (cz0 + 50 - kies(szk)[0]) * q, kies(szk)[1] + (ky - 28 - kies(szk)[1]) * q)
    else:
        k = A.gladko(A.okno(t, t_five + 0.1, t_five + 0.5))
        p_iri = A.siega((cz0 + 50 + (cz1 - cz0) * k, ky - 28), t, t_five - 1.0, t_five - 0.99, t_five + 0.5, t_five + 0.9, kat0=24, luk=0)
    iri = K.lalka(st, t, "irimajiri", "irimajiri", x_iri, flip=-1, przod=p_iri, tyl=18, lean=-ukl,
                  kiwa=ukl + 8 * A.puls(t, t_life + 1.0, 0.3, 0.3, 0.4), mina=[(0.0, "neutral"), (t_life + 0.6, "radosc")],
                  **W.wstaje("irimajiri", t, t_wst, SIEDZISKO_Y))
    # czek: w dłoni Irimajiriego, na stole (stoi frontem), sunie do Jensena, w rękach Jensena
    t_bierze = t_life
    if t < t_five - 0.05:
        if t >= t_five - 0.6 and iri is not None:
            W.w_dloni(st, t, "czek w dłoni Irimajiriego", czek_sega(), iri, (0.75, 0.6), H_CZEK)
        f_cz = None
    else:
        f_cz = fu(cz0) + (fu(cz1) - fu(cz0)) * A.gladko(A.okno(t, t_five + 0.1, t_five + 0.5))
        f_cz += (fu(cz2) - fu(cz1)) * A.ruch(A.okno(t, t_five + 0.45, t_five + 1.3), 0.0, 0.02)
    # Jensen: podchodzi bliżej, bierze czek obiema rękami, kłania się głęboko
    x_j = A.tor(t, (t_bierze - 0.75, X_JEN), (t_bierze - 0.2, 540))
    xc = x_fu(f_cz) if f_cz is not None else cz2
    lewy, prawy = (xc - 50, ky - 30), (xc + 50, ky - 30)
    uklon = A.gladko(A.okno(t, t_bierze + 0.6, t_bierze + 1.2)) * (1 - A.gladko(A.okno(t, T - 1.2, T - 0.5)))
    trzyma = A.gladko(A.okno(t, t_bierze + 0.1, t_bierze + 0.5))

    def reka(strona, cel):
        def f(szk):
            b = szk["bark_" + strona]
            przy = (b[0] + 52 + (8 if strona == "tyl" else 0), b[1] + 58)  # czek przy piersi, przed sobą
            return (cel[0] + (przy[0] - cel[0]) * trzyma, cel[1] + (przy[1] - cel[1]) * trzyma)
        return f
    if t < t_bierze:
        przod = A.siega(prawy, t, t_bierze - 0.35, t_bierze, kat0=8)
        tyl = A.siega(lewy, t, t_bierze - 0.3, t_bierze + 0.02, kat0=8, reka="tyl")
    else:
        przod, tyl = reka("przod", prawy), reka("tyl", lewy)
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", x_j, flip=1, przod=przod, tyl=tyl, lean=15 * uklon, kiwa=4 + 18 * uklon,
                  mina=[(0.0, "neutral"), (t_five + 0.2, "zdziwienie"), (t_bierze + 0.2, "radosc")])
    if f_cz is not None:
        if t < t_bierze:
            W.na_meblu(st, t, "czek $5 MILLION", czek_sega(), "stół", f_cz, H_CZEK)
        elif jen is not None:
            W.w_dloni(st, t, "czek w rękach Jensena", czek_sega(), jen, (0.92, 0.6), H_CZEK)
    st.put(W.J.glow(), (OKNO[0] + OKNO[2]) / 2, (OKNO[1] + OKNO[3]) / 2, W.P_SC + 0.01, w=760, anchor=(0.5, 0.5), mode="add",
           alpha=0.16 * swit, shadow=None, tint=(1.0, 0.72, 0.58))
    W.swiatlo(st, w, t, dim=0.84 + 0.1 * swit, extra=(0.9 + 0.1 * swit, 0.93, 1.06 - 0.12 * swit))


def s_sega_sprzedaz(st, w, t, T):
    """PŚ, 1999, dzień: od pierwszej klatki urzędnik Segi unosi pieczątkę (kamera schodzi za nią na kwit) i zadowolony podbija pieczątką SOLD kwit „$5M → $15M” i wychodzi w prawo;
    na „decades” za oknem za jego plecami zielony wykres rośnie i przebija górną ramę okna."""
    t_cash, t_dec = sl("sega_sprzedaz", "cashed"), sl("sega_sprzedaz", "decades")
    A.kadr(st, t, T, "PS", na=(760, 430), ruch_="dojazd", seed=84, wejscie=(0, -45, 0.85))
    scena(st, w, t, dzien=True)
    # wykres za oknem: łamana rośnie od dołu okna i przebija górną ramę
    x0, y0, x1, y1 = OKNO
    k = A.ruch(A.okno(t, t_dec - 0.1, t_dec + 0.9), 0.0, 0.04)
    if k > 0:
        pkt = [(x0 + 30, y1 - 40), (x0 + 120, y1 - 70), (x0 + 190, y1 - 60), (x0 + 270, y1 - 130), (x0 + 330, y1 - 120),
               (x0 + 400, y1 - 230), (x0 + 440, y0 - 90)]
        n = 1 + k * (len(pkt) - 1)
        i = int(n)
        droga = pkt[:i] + ([(pkt[i - 1][0] + (pkt[i][0] - pkt[i - 1][0]) * (n - i), pkt[i - 1][1] + (pkt[i][1] - pkt[i - 1][1]) * (n - i))] if i < len(pkt) else [])
        st.line(droga, W.P_SC + 0.02, width=9, color=(40, 170, 80), alpha=0.95)
        st.line(droga, W.P_SC + 0.021, width=3, color=(150, 240, 160), alpha=0.8)
        if droga[-1][1] < y0 + 4:  # przebija ramę: odłamki tynku
            for j in range(6):
                kk = A.okno(t, t_dec + 0.65, t_dec + 1.4)
                st.put(W.Z0.prop("kulka"), x0 + 430 + (j - 2.5) * 12 * (0.3 + kk), y0 - 10 - 60 * kk + 120 * kk * kk * (j % 3) / 2,
                       W.P_SC + 0.022, h=7 + 2 * (j % 3), tint=(0.9, 0.88, 0.84), shadow=None, alpha=1 - kk)
    # urzędnik: kwit na stole, pieczątka SOLD na „cashed”, wychodzi w prawo
    f_kw = 0.62
    kx, ky = nad_stolem(f_kw)
    W.na_meblu(st, t, "kwit", kwit(), "stół", f_kw, 66)
    t_st = t_cash
    ch = A.chod(t, (t_st + 0.6, 820), (T + 0.4, 1480), krok=7, pochyl=2)
    przod = A.siega(lambda szk: (kx + 10, ky - 58 + 10 * A.puls(t, t_st - 0.05, 0.08, 0.05, 0.15) - 50 * (1 - A.okno(t, 0.25, t_st - 0.05))),
                    t, -0.1, 0.25, t_st + 0.2, t_st + 0.55, kat0=20)
    urz = K.lalka(st, t, "urzednik_sega", "urzednik_sega", flip=A.zwrot(t, t_st + 0.45, -1, 1, 0.25), przod=przod, tyl=10, kiwa=4,
                  mina=[(0.0, "neutral"), (t_st + 0.1, "radosc")], **ch)
    if urz is not None:
        W.w_dloni(st, t, "pieczątka", W.pieczatka(), urz, (0.5, 0.2), 44, napis=False)
    if t >= t_st:
        st.put(KL.spr("stempel SOLD", stempel_sold()), kx + 10, ky - 13, W.U.RZEDY_WNETRZA["przod"] + 0.012, h=24, anchor=(0.5, 0.5), rot=-8,
               shadow=None, alpha=min(1.0, (t - t_st) / 0.05))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.02, 1.0, 0.97))
