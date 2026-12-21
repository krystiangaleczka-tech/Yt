"""Miejsce: studio keynote GTC, marzec 2023 (PLAN_MIEJSC: gtc23; akt 5, decyzja D12).

Paleta: czerń studia, zieleń NVIDII, biel ekranu LED. Konferencja była online, więc zamiast widowni na pierwszym planie
stoi kamera telewizyjna na statywie z czerwoną lampką REC. Ściana z czarnych paneli akustycznych, po bokach pionowe
zielone listwy LED, pośrodku wielki ekran LED (GTC 2023, potem zarys smartfona i THE iPHONE MOMENT OF AI), z góry
dwa snopy reflektorów na środek sceny, czarna lśniąca podłoga z zieloną linią LED przy ścianie.
Ujęcie: iphone_moment (PO: Jensen nazywa ChatGPT „momentem iPhone'a” AI, kartki H100 ORDER wlatują z obu stron
i piętrzą się u jego stóp).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "gtc23"
CZERN, ZIEL, BIEL = (20, 22, 28), (118, 200, 60), (240, 244, 240)
EKRAN = (300, 40, 980, 400)  # ekran LED na ścianie (x0, y0, x1, y1); dół zasłania Jensen, napisy w górnych 2/3
LISTWY = (196, 1084)  # pionowe listwy LED po bokach ekranu
X_JEN = 640
KAMERA = (120, 742)  # kamera TV na pierwszym planie (środek, dół arkusza)
KAT_SMARTFON = 144  # Jensen wskazuje ręką zarys smartfona na ekranie (z barku ok. 54° nad poziomem, w lewo)
STOS = ((470, -1), (812, 1))  # kupki zamówień u stóp Jensena: (środek x, strona, z której lecą)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, CZERN, wzor="akustyczne", cokol=(590, (12, 14, 18)), x0=W.SC_X0, y0=W.SC_Y0, seed=5301)


@KL.klocek
def ekran_led(tryb="gtc", seed=5303):
    """Ekran LED (arkusz 680 × 360): czarna rama, granatowe tło z zieloną siatką; tryb gtc — GTC 2023 i KEYNOTE;
    tryb iphone — zarys smartfona z wcięciem i THE iPHONE MOMENT OF AI."""
    w, h = EKRAN[2] - EKRAN[0], EKRAN[3] - EKRAN[1]
    tlo = (12, 18, 30)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (8, 8, 10), dict(edge=2)), (KL.R(10, 10, w - 10, h - 10), tlo, dict(kind="gladki", contrast=0.2))], seed)

    def rys(d):
        siatka = (30, 64, 40, 255)
        for x in range(10, w - 10, 40):
            d.line([(x, h * 0.62), (w / 2 + (x - w / 2) * 2.2, h - 10)], fill=siatka, width=1)
        for y in (h * 0.62, h * 0.7, h * 0.8, h * 0.93):
            d.line([(10, y), (w - 10, y)], fill=siatka, width=1)
        if tryb == "gtc":
            KL.napis(d, (w / 2, 110), "GTC 2023", 74, BIEL, waga=900)
            d.rectangle([w / 2 - 150, 160, w / 2 + 150, 166], fill=ZIEL + (255,))
            KL.napis(d, (w / 2, 194), "KEYNOTE", 28, ZIEL, waga=900)
        else:
            px, py, pw, ph = 70, 34, 112, 196  # smartfon: zaokrąglona ramka, wcięcie, pasek
            d.rounded_rectangle([px, py, px + pw, py + ph], radius=18, outline=BIEL + (255,), width=6)
            d.rounded_rectangle([px + pw / 2 - 22, py + 8, px + pw / 2 + 22, py + 18], radius=5, fill=BIEL + (255,))
            d.rectangle([px + pw / 2 - 24, py + ph - 16, px + pw / 2 + 24, py + ph - 12], fill=BIEL + (255,))
            KL.napis(d, (px + pw / 2, py + ph / 2 + 4), "AI", 40, ZIEL, waga=900)
            KL.napis(d, (432, 82), "THE iPHONE", 50, BIEL, waga=900)
            KL.napis(d, (432, 140), "MOMENT", 50, BIEL, waga=900)
            KL.napis(d, (432, 198), "OF AI", 50, ZIEL, waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def listwa_led(h=560, seed=5305):
    """Pionowa listwa LED (arkusz 18 × h): czarna obudowa, zielony świecący pas."""
    return KL.sklej(18, h, [(KL.R(0, 0, 18, h), (14, 14, 18), dict(edge=1)), (KL.R(5, 4, 13, h - 4), ZIEL, dict(kind="gladki"))], seed)


@KL.klocek
def kamera_tv(rec=True, seed=5307):
    """Kamera telewizyjna na statywie (arkusz 300 × 420), obiektyw w prawo: korpus, wizjer, uchwyt, obiektyw z osłoną,
    na korpusie lampka REC (rec — świeci), głowica i trzy nogi statywu do dołu arkusza."""
    sz, cz = (46, 48, 54), (24, 24, 28)
    parts = [(KL.R(40, 70, 230, 180), sz, dict(edge=2, shade=0.2)), (KL.R(30, 34, 110, 70), cz, dict(edge=2)),
             (KL.R(120, 46, 200, 58), cz, dict(edge=1)), (KL.R(130, 58, 142, 72), cz), (KL.R(186, 58, 198, 72), cz),
             (KL.R(230, 86, 274, 164), cz, dict(edge=2, shade=0.15)), (KL.P([(274, 78), (300, 64), (300, 186), (274, 172)]), cz, dict(edge=2)),
             (KL.R(70, 120, 170, 150), KL.sh(sz, 1.25), dict(edge=1)),
             (KL.E(62, 92, 9, 9), (236, 40, 36) if rec else (80, 30, 30), dict(edge=1)),
             (KL.R(110, 180, 170, 214), cz, dict(edge=1)), (KL.R(100, 214, 180, 226), sz, dict(edge=1)),
             (KL.L([(140, 226), (40, 420)], 10), sz), (KL.L([(140, 226), (240, 420)], 10), sz), (KL.L([(140, 226), (150, 420)], 9), KL.sh(sz, 0.8))]
    im = KL.sklej(300, 420, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (92, 93), "REC", 13, (236, 236, 236) if rec else (130, 130, 130), waga=900))


@KL.klocek
def zamowienie(i=0, seed=5311):
    """Kartka zamówienia (arkusz 96 × 66): zielony pasek H100 ORDER, linijki, czerwone URGENT (co trzecia)."""
    w, h = 96, 66
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (248, 246, 238), dict(kind="gladki", edge=1)), (KL.R(0, 0, w, 18), (60, 140, 50))], seed + i)

    def rys(d):
        KL.napis(d, (w / 2, 9), "H100 ORDER", 11, (246, 250, 240), waga=900)
        for j, y in enumerate((28, 37, 46)):
            d.line([(8, y), (w - 8 - 18 * ((i + j) % 3), y)], fill=(150, 150, 160, 255), width=2)
        if i % 3 == 0:
            KL.napis(d, (w - 28, 56), "URGENT", 10, (200, 40, 36), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, tryb="gtc", blysk=0.0, rec=True):
    """Studio: ściana z paneli, ekran LED (tryb; blysk — biały błysk zmiany slajdu), listwy, snopy, podłoga z linią LED."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "kafle", (26, 28, 34), (34, 36, 44), seed=5313))
    st.put(KL.spr("linia LED", KL.sklej(2200, 6, [(KL.R(0, 0, 2200, 6), ZIEL, dict(kind="gladki"))], 5315)), 640, W.POD_Y + 2,
           W.U.RZEDY_WNETRZA["podloga"] + 0.001, w=2200, anchor=(0.5, 0.5), shadow=None)
    st.put(W.J.glow(), 640, W.POD_Y + 4, W.U.RZEDY_WNETRZA["podloga"] + 0.002, w=1600, anchor=(0.5, 0.5), sy=0.06, mode="add", alpha=0.35,
           shadow=None, tint=(0.5, 1.0, 0.4))
    e0, ey0, e1, ey1 = EKRAN
    st.put(W.J.glow(), (e0 + e1) / 2, (ey0 + ey1) / 2, W.P_SC + 0.002, w=1100, anchor=(0.5, 0.5), sy=0.7, mode="add", alpha=0.28,
           shadow=None, tint=(0.45, 0.7, 1.0))
    W.deko(st, "ekran LED", ekran_led(tryb), (e0 + e1) / 2, ey0, w=e1 - e0, cien=None)
    if blysk > 0:
        st.put(W.J.glow(), (e0 + e1) / 2, (ey0 + ey1) / 2, W.P_DEKO + 0.002, w=900, anchor=(0.5, 0.5), sy=0.6, mode="add", alpha=0.9 * blysk,
               shadow=None)
    for i, x in enumerate(LISTWY):
        W.deko(st, f"listwa LED {i}", listwa_led(), x, 30, h=560, cien=None, napisy=False)
        st.put(W.J.glow(), x, 310, W.P_DEKO + 0.001, w=160, anchor=(0.5, 0.5), sy=3.6, mode="add", alpha=0.3, shadow=None, tint=(0.5, 1.0, 0.4))
    for i, x in enumerate((540, 740)):
        st.put(KL.spr("snop reflektora", KL.snop(320, 640, (236, 246, 236), seed=5317)), x, -20, W.P.wzgorza + 0.004, w=320, anchor=(0.5, 0.0),
               mode="add", alpha=0.2 + 0.02 * math.sin(t * 1.1 + i), shadow=None)
    st.put(KL.spr("plama sceny", KL.plama(520, 90, (240, 250, 236))), X_JEN, 700, W.P.wzgorza + 0.002, w=520, anchor=(0.5, 0.5), mode="add",
           alpha=0.32, shadow=None)
    W.rampa(st)


def kamera(st, t, rec):
    """Kamera TV na pierwszym planie z lewej (ciemna, lekko rozmyta), lampka REC miga raz na sekundę."""
    st.put(KL.spr(f"kamera TV {rec}", kamera_tv(rec)), KAMERA[0], KAMERA[1], W.P.rampa + 0.01, h=420, anchor=(0.5, 1.0), blur=1.2,
           shadow=None, tint=(0.62, 0.62, 0.66))
    if rec:
        st.put(W.J.glow(), KAMERA[0] - 150 + 62, KAMERA[1] - 420 + 92, W.P.rampa + 0.011, w=60, anchor=(0.5, 0.5), mode="add", alpha=0.8,
               shadow=None, tint=(1.0, 0.2, 0.15))


def s_iphone_moment(st, w, t, T):
    """PO, najazd: studio keynote GTC 2023 bez widowni, na pierwszym planie kamera TV z lampką REC (miga od pierwszej
    klatki); Jensen w skórzanej kurtce wchodzi na środek sceny; na „iPhone” ekran LED błyska i pokazuje zarys smartfona
    z napisem THE iPHONE MOMENT OF AI, Jensen wskazuje go ręką; na „rushed” z obu stron wlatują kartki H100 ORDER
    i piętrzą się u jego stóp, kamera lekko drga."""
    t_ip, t_ru = sl("iphone_moment", "iPhone"), sl("iphone_moment", "rushed")
    A.kadr(st, t, T, "PO", na=(640, 380), ruch_="dojazd", pf=0.7, seed=156, wstrzas=[(t_ru + 0.35, 3)])
    tryb = "iphone" if t >= t_ip - 0.05 else "gtc"
    scena(st, w, t, tryb, blysk=A.puls(t, t_ip - 0.05, 0.04, 0.05, 0.3))
    rec = (t % 1.0) < 0.62
    kamera(st, t, rec)
    ch = A.chod(t, (0.0, X_JEN + 70), (0.8, X_JEN), krok=6, pochyl=2)
    wsk = A.ruch(A.okno(t, t_ip - 0.25, t_ip + 0.1), 0.06, 0.05) * (1 - A.gladko(A.okno(t, t_ru + 0.1, t_ru + 0.5)))
    wskazuje = 8 + (KAT_SMARTFON - 8) * wsk  # kąt ręki: wskazanie, nie cel dłoni — smartfon na ekranie jest poza zasięgiem ramienia
    K.lalka(st, t, "jensen", "jensen", flip=-1, przod=wskazuje, tyl=8 + 14 * A.okno(t, t_ip - 0.2, t_ru + 0.3),
            mina=[(0.0, "neutral"), (t_ip - 0.1, "radosc"), (t_ru + 0.2, "zdziwienie"), (t_ru + 1.2, "radosc")],
            mowi=[(0.0, t_ip + 0.5)], kiwa=-3 * A.okno(t, t_ru + 0.2, t_ru + 0.6), **ch)
    _zamowienia(st, t, t_ru)
    W.zawieszka_czas(st, t, "GTC, MARCH 2023", t0=0.1, trwanie=2.2, x=1150, y=450)
    W.swiatlo(st, w, t, dim=0.94, extra=(0.98, 1.02, 1.0))


def _zamowienia(st, t, t_ru, n=16):
    """Kartki H100 ORDER: na „rushed” co 0,08 s wlatuje następna, na przemian z lewej i z prawej, łukiem, wirując,
    i ląduje na kupce u stóp Jensena (kupki rosną w górę i zostają do końca)."""
    ile = {-1: 0, 1: 0}
    for i in range(n):
        strona = -1 if i % 2 == 0 else 1
        t0 = t_ru - 0.05 + 0.08 * i
        nr = ile[strona]
        ile[strona] += 1
        if t < t0:
            continue
        q = A.ruch(A.okno(t, t0, t0 + 0.55), 0.0, 0.06)
        cx = [x for x, s in STOS if s == strona][0]
        x1 = cx + ((nr * 29) % 70 - 35)
        y1 = 700 - 7 * nr
        x0 = -90 if strona < 0 else 1370
        y0 = 260 + 50 * (i % 4)
        x = x0 + (x1 - x0) * q
        y = y0 + (y1 - y0) * q - 140 * math.sin(math.pi * q)
        rot = (1 - q) * 540 * strona + ((i * 7) % 5 - 2) * 9
        W.rzecz(st, t, f"zamówienie {i}", zamowienie(i % 6), x, y, 52, W.P_PRZOD + 0.004 + 0.0003 * i, anchor=(0.5, 1.0), rot=rot,
                shadow=(2, 3, 4, 0.35))
