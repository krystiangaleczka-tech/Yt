"""Miejsce: sypialnia Alexa Krizhevsky'ego, Toronto 2012, zimowa noc (PLAN_MIEJSC: sypialnia12).

Paleta: indygo tapety w kratkę, musztarda koca, zieleń diod i czerwony żar komputera. Okno ze śniegiem, kaloryfer,
łóżko z lewej, biurko z otwartym PC z prawej; na ścianie termometr i licznik prądu. Ujęcia: hak_sypialnia (prolog),
alex_zakup i alex_prad (Akt IV). AlexNet trenowano na dwóch GTX 580 w pokoju w domu rodziców (Hinton: „we paid for
the GPUs, his parents paid for the electricity”).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "sypialnia12"
OKNO = (300, 80, 560, 320)
INDYGO = (54, 58, 102)
PC = dict(w=150, h=260, wys=160)
SLOTY = (110, 150)  # górne krawędzie gniazd kart na arkuszu otwartej obudowy (klocki.komputer)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, INDYGO, wzor="kratka", wzor_kolor=(84, 90, 142), gzyms=(-6, (206, 198, 176)),
                     cokol=(566, (72, 56, 46)), otwory=[("okno", OKNO)], opaska=(214, 206, 188), x0=W.SC_X0, y0=W.SC_Y0, seed=14)


@KL.klocek
def termometr(h=170, seed=361):
    w = int(h * 0.3)
    parts = [(KL.R(0, 0, w, h), (176, 132, 84), dict(edge=2)), (KL.R(w * 0.38, h * 0.08, w * 0.62, h * 0.82), (236, 238, 234), dict(kind="gladki")),
             (KL.E(w / 2, h * 0.86, w * 0.2, w * 0.2), (196, 40, 36), dict(kind="gladki", edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(8):
            y = h * 0.12 + i * h * 0.085
            d.line([(w * 0.14, y), (w * 0.32, y)], fill=(60, 40, 30, 200), width=1)
    return KL.warstwa(im, rys)


@KL.klocek
def slupek(w=8, h=100, kolor=(200, 40, 36), seed=363):
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), kolor, dict(kind="gladki", rough=0.4, cien=0))], seed)


@KL.klocek
def licznik(w=110, h=150, seed=367):
    """Licznik prądu: skrzynka, okrągła szybka z tarczą i okienkiem cyfr (tarczę obraca scena)."""
    parts = [(KL.R(0, 0, w, h), (70, 74, 80), dict(edge=2, shade=0.2)), (KL.E(w / 2, h * 0.45, w * 0.4, w * 0.4), (214, 222, 222), dict(kind="gladki", edge=1)),
             (KL.R(w * 0.24, h * 0.3, w * 0.76, h * 0.4), (40, 40, 44), dict(kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h * 0.35), "0 4 7 1 2", h * 0.06, (236, 236, 230), waga=700))


@KL.klocek
def zeszyt(w=90, h=64, seed=371):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (60, 110, 160), dict(edge=2)), (KL.R(w * 0.08, h * 0.1, w * 0.92, h * 0.3), (240, 236, 220), dict(kind="gladki"))], seed)
    return im


@KL.klocek
def rachunek(w=120, h=150, seed=373):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (246, 244, 236), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h * 0.12), "HYDRO BILL", h * 0.09, (40, 60, 120), waga=900)
        for i in range(5):
            d.line([(w * 0.12, h * (0.3 + i * 0.09)), (w * 0.88, h * (0.3 + i * 0.09))], fill=(150, 150, 150, 160), width=2)
        KL.napis(d, (w / 2, h * 0.84), "$$$", h * 0.16, (196, 40, 36), waga=900)
    return KL.warstwa(im, rys)


def pudelko(n=1):
    return KL.karton(110, 70, kolor=(108, 170, 30), napis_="GTX 580", seed=137 + n)


def scena(st, w, t, karty=2, zar=0.0, diody=1.0, obroty=0.0, licznik_obr=0.3, temp=0.2):
    """Dekoracja sypialni; karty — ile kart już siedzi w PC; zar — czerwony żar (0..1); temp — słupek termometru."""
    W.okno(st, OKNO, KL.okno(260, 240, (230, 226, 216), szpr=(2, 2)), KL.widok(420, 380, "snieg", "zima_noc", seed=8))
    W.snieg(st, t, OKNO, n=24, seed=5)
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", (132, 98, 66), seed=11))
    W.deko(st, "kaloryfer", KL.kaloryfer(200, 90, kolor=(150, 150, 160)), 430, 566, h=84, anchor=(0.5, 1.0), rim=1)
    W.deko(st, "plakat", KL.plakat(150, 210, (30, 30, 46), "SPACE\nODYSSEY", motyw="kolo", akcent=(220, 120, 60)), 120, 110, h=190)
    W.deko(st, "termometr", termometr(), 1110, 150, h=170)
    tx, ty0 = 1110, 150 + 170 * 0.82
    hh = 170 * (0.15 + 0.6 * temp)
    st.put(KL.spr("słupek", slupek()), tx, ty0, W.P_DEKO + 0.001, h=hh, anchor=(0.5, 1.0), shadow=None, sy=1.0)
    W.deko(st, "licznik", licznik(), 1250, 170, h=130)
    a = t * licznik_obr * 2 * math.pi
    lx, ly = 1250, 170 + 130 * 0.45
    st.line([(lx - math.cos(a) * 30, ly - math.sin(a) * 6), (lx + math.cos(a) * 30, ly + math.sin(a) * 6)], W.P_DEKO + 0.002,
            width=2.2, color=(40, 40, 44), alpha=0.9)
    W.lampa(st, t, 760, KL.lampa("kula", (236, 220, 180)), h=170, y=-60, seed=763, alpha=0.2, swiatlo_=(1.0, 0.9, 0.7))
    W.mebel(st, t, "łóżko", "syp_lozko", KL.lozko(620, 260, koc=(204, 160, 52)), 200, 210, rzad="lalki", glebia=-0.012)
    W.mebel(st, t, "biurko", "syp_biurko", KL.stol(480, 190, blat=(150, 112, 74)), 780, 170, rzad="lalki", glebia=-0.006)
    pc = W.na_meblu(st, t, "komputer", KL.komputer(PC["w"], PC["h"], kolor=(70, 72, 80), otwarty=True), "biurko", 0.86, PC["wys"])
    W.na_meblu(st, t, "monitor", KL.monitor(240, 200, obudowa=(40, 40, 44), ekran=(30, 50, 80), styl="lcd"), "biurko", 0.36, 150)
    W.na_meblu(st, t, "klawiatura", W.klawiatura(kolor=(50, 50, 56)), "biurko", 0.4, 20)
    for i in range(karty):
        _karta_w_pc(st, t, pc, i, diody, obroty)
    if zar > 0:
        x, y = pc(PC["w"] / 2, PC["h"] * 0.5)
        st.put(W.J.glow(), x, y, pc.p + 0.01, w=520 * (0.6 + 0.4 * zar), anchor=(0.5, 0.5), mode="add", alpha=0.62 * zar,
               shadow=None, tint=(1.0, 0.32, 0.16))
        W.SW.para(st, t, x, y - 90, p=pc.p + 0.012, n=5, wys=140, szer=50, alpha=0.5 * zar, seed=3, tint=(1.0, 0.8, 0.7))
    W.rampa(st)
    return dict(pc=pc)


def _karta_w_pc(st, t, pc, i, diody, obroty):
    """Karta siedząca w gnieździe i obudowy (widziana z boku przez zdjęty bok)."""
    img = W.karta_gpu(napis="GTX 580")
    kw = (PC["w"] - 24) * pc.k  # szerokość karty w kadrze
    x, y = pc(12, SLOTY[i])
    hk = kw * img.size[1] / img.size[0]
    W.rzecz(st, t, f"karta {i + 1}", img, x, y + hk * 0.12, hk, pc.p + 0.003 + 0.001 * i, anchor=(0.0, 1.0))
    if diody > 0:
        st.put(W.J.glow(), x + kw * 0.2, y - hk * 0.5, pc.p + 0.006, w=40, anchor=(0.5, 0.5), mode="add", alpha=0.5 * diody,
               shadow=None, tint=(0.4, 1.0, 0.5))
    if obroty > 0:
        g = W.U.Geo(x, y + hk * 0.12, hk / img.size[1], (0, img.size[1]), 0.0, 1.0, pc.p)
        W.wentylator(st, t, g, img.size[0], img.size[1], pc.p + 0.004, obroty)


def _wachluje(t, t0):
    return 70 + 25 * math.sin((t - t0) * 16) if t > t0 else 8


def s_hak_sypialnia(st, w, t, T):
    """PŚ: TORONTO, 2012; student od pierwszej klatki wchodzi z lewej z dwoma pudełkami GTX (kamera idzie z nim), unosi
    je na „two gaming cards”; PC żarzy się, termometr rośnie; na „oven” drugi wachluje się zeszytem."""
    t_karty, t_piec, t_oven = sl("hak_sypialnia", "two", 2), sl("hak_sypialnia", "turned"), sl("hak_sypialnia", "oven")
    A.kadr(st, t, T, "PS", na=(760, 450), ruch_="dojazd", seed=12, wejscie=(-150, 0, 1.1))
    zar = A.gladko(A.okno(t, t_piec, t_piec + 1.4))
    m = scena(st, w, t, karty=2, zar=zar, obroty=3.0, licznik_obr=0.3 + 1.2 * zar, temp=0.2 + 0.75 * zar)
    unosi = A.ruch(A.okno(t, t_karty - 0.3, t_karty + 0.1))
    opada = A.gladko(A.okno(t, t_karty + 1.4, t_karty + 1.8))
    kat = 30 + 60 * unosi * (1 - opada)
    ch = A.chod(t, (-0.4, 250), (1.0, 520), krok=6)
    szk_i = K.lalka(st, t, "ilya", "ilya", flip=1, przod=kat, tyl=kat - 8, mina=[(0.0, "neutral"), (t_karty, "radosc")], **ch)
    if szk_i is not None:
        for n_, reka in enumerate(("przod", "tyl")):
            W.w_dloni(st, t, f"pudełko {n_ + 1}", pudelko(n_), szk_i, (0.5, 0.75), 44, rot=-6 + 10 * n_, reka=reka)
    szk_a = K.lalka(st, t, "alex", "alex", 1030, flip=-1, przod=_wachluje(t, t_oven - 0.2), tyl=8,
                    mina=[(0.0, "neutral"), (t_piec + 0.8, "zdziwienie")])
    if szk_a is not None and t > t_oven - 0.4:
        W.w_dloni(st, t, "zeszyt", zeszyt(), szk_a, (0.5, 0.85), 50, rot=10 * math.sin(t * 16))
    W.zawieszka_czas(st, t, "TORONTO, 2012", t0=0.1, trwanie=2.4, x=320, y=92)
    W.swiatlo(st, w, t, extra=(0.95 + 0.08 * zar, 0.96 - 0.04 * zar, 1.04 - 0.08 * zar))


def s_alex_zakup(st, w, t, T):
    """PP → PB (kamera wchodzi w ruchu, od biurka do otwartej obudowy): Alex wkłada pierwszą kartę na „bolted”, drugą na „GTX 580”; diody i wiatraki ruszają na „bedroom”."""
    t1, t2, t_on = sl("alex_zakup", "bolted"), sl("alex_zakup", "five"), sl("alex_zakup", "bedroom")
    A.kadr(st, t, T, "PP", na=(800, 440), do=(940, 450), typ_do="PB", ruch_="przejazd", od=0.0, przez=2.2, seed=13, wejscie=(-110, 0, 1.0))
    wloz = [t1 + 0.6, t2 + 0.6]  # chwile, w których karty siadają w gniazdach
    w_pc = sum(1 for x in wloz if t >= x)
    on = A.gladko(A.okno(t, t_on, t_on + 0.5))
    m = scena(st, w, t, karty=w_pc, diody=on, obroty=3.0 * on, temp=0.2 + 0.1 * on)
    pc = m["pc"]
    u = K.uk(st, t)
    W.na_meblu(st, t, "pudełko na biurku", pudelko(1), "biurko", 0.5, 44)
    # drugie pudełko Alex trzyma przy sobie (ręka tylna); karty wyjmuje z niego i wsuwa do gniazd
    X_ALEX = 1010
    trzyma = lambda szk: A.niesie(szk, 0.56, "tyl", 30)
    bx, by = X_ALEX - 30, W.STOPY - 312 * 0.56
    reka = 8
    karta_w_dloni = None
    for i, (ts, tw) in enumerate(zip((t1 - 0.9, t2 - 0.9), wloz)):
        if ts <= t < tw:
            sx, sy = pc(PC["w"] / 2, SLOTY[i] - 20)
            k = A.okno(t, ts, tw)
            if k < 0.3:
                cel = (bx, by - 24)
            else:
                kk = A.ruch(A.okno(k, 0.3, 1.0), 0.05, 0.04)
                cel = (bx + (sx - bx) * kk, by - 24 + (sy - by + 24) * kk - 26 * math.sin(math.pi * kk))
            reka = A.siega(cel, t, ts, ts + 0.3, kat0=8) if k < 0.3 else cel
            karta_w_dloni = i if k >= 0.3 else None
    szk = K.lalka(st, t, "alex", "alex", X_ALEX, flip=-1, przod=reka, tyl=trzyma, mina=[(0.0, "neutral"), (t_on, "radosc")])
    if szk is not None:
        W.w_dloni(st, t, "pudełko w dłoni", pudelko(0), szk, (0.5, 0.3), 44, reka="tyl")
    if karta_w_dloni is not None and szk is not None:
        W.w_dloni(st, t, "karta w dłoni", W.karta_gpu(napis="GTX 580"), szk, (0.5, 0.5), (PC["w"] - 24) * pc.k * 74 / 240, rot=0)
    W.swiatlo(st, w, t, extra=(0.95, 0.96, 1.04))


def s_alex_prad(st, w, t, T):
    """PŚ: PC grzeje, licznik wiruje; kamera od pierwszej klatki sunie w prawo, ku drzwiom, przez które wchodzi tata z rachunkiem; na „parents paid” rozkłada HYDRO BILL, na
    „electricity” robi wielkie oczy, licznik przyspiesza, kamera podskakuje."""
    t_wej, t_bill, t_el = sl("alex_prad", "we") - 0.2, sl("alex_prad", "parents"), sl("alex_prad", "electricity")
    A.kadr(st, t, T, "PS", na=(1000, 450), ruch_="dojazd", seed=14, wstrzas=[(t_el, 6)], wejscie=(-100, 0, 1.0))
    m = scena(st, w, t, karty=2, zar=0.6, obroty=3.0, licznik_obr=0.6 + 2.4 * A.gladko(A.okno(t, t_el, t_el + 0.6)), temp=0.7)
    K.lalka(st, t, "alex", "alex", 1030, flip=-1, przod=8, tyl=8, kiwa=-4 * A.puls(t, t_el + 0.2, 0.2, 0.6, 0.4),
            mina=[(0.0, "neutral"), (t_el + 0.3, "radosc")])
    tor = ((t_wej, 1500), (t_wej + 1.1, 1200))
    rozklada = A.ruch(A.okno(t, t_bill - 0.3, t_bill + 0.1))
    szk = K.lalka(st, t, "tata", "tata", flip=-1, przod=30 + 45 * rozklada, tyl=8,
                  mina=[(0.0, "neutral"), (t_el, "zdziwienie")], **A.chod(t, *tor))
    if szk is not None:
        img = rachunek() if t >= t_bill - 0.1 else W.koperta(napis="HYDRO")
        W.w_dloni(st, t, "rachunek", img, szk, (0.5, 0.85 if t >= t_bill - 0.1 else 0.6), 60 + 30 * rozklada, rot=-8)
    W.swiatlo(st, w, t, extra=(1.0, 0.95, 0.98))
