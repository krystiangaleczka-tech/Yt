"""Spis ról wielki jak ściana (`obsada`): kartka z maszyny jako ściana, linijka jako podłoga, Lucas na drabince.

Warianty w jednym pliku: A — kartka stoi, jasny dzień: `szkic_general` → `szkic_syn` → `szkic_dziewczyna` (jedna ciągła scena, ta sama
karta roli); B — kartka leży na biurku i składa się na pół, noc 1978 (`lucas_ojciec`, akt 4).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, INKAUST, KL, P_LALKI, STOPY, TLO, Image, ImageDraw, math, np
from pokoj import olowek_

GRAFIT, KREDKA, GUMKA = (58, 60, 66), (200, 52, 47), (227, 154, 152)
KX, KG, KW, KH = 520, 168, 600, 486  # karta roli: środek, góra, szerokość, wysokość (dno na linijce)
P_KARTA = P_LALKI - 0.012
DRX, SZCZEBEL = 902, 598  # drabinka i szczebel, na którym stoi Lucas
W1, W2, W3 = 0.36, 0.53, 0.72  # linijki na karcie (ułamek wysokości): HERO, AGE, HE


@KL.klocek
def _arkusz_s(w=2300, h=960, seed=801):
    """Kartka z maszyny wielka jak ściana: dziurki po segregatorze, wiersze innych ról (kreski, nie do czytania)."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (236, 229, 210), TLO)], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        d.line([(330, 0), (330, h)], fill=(206, 120, 110, 130), width=4)
        for y in range(70, h, 74):
            x = 420
            if r.random() < 0.2:
                continue
            kon = r.uniform(1300, 2160)
            while x < kon:
                q = r.uniform(30, 104)
                d.rectangle([x, y, x + q, y + 13], fill=(120, 116, 112, 70))
                x += q + 22
        for y in (250, 640):
            d.ellipse([196, y, 264, y + 68], fill=(96, 84, 78, 255))
            d.arc([194, y - 2, 266, y + 70], 150, 330, fill=(255, 250, 236, 255), width=5)
    return KL.warstwa(im, rys)


@KL.klocek
def _linijka(w=2300, h=150, seed=803):
    """Drewniana linijka: podziałka na górnej krawędzi, bez cyfr."""
    im = KL.sklej(w, h, [(KL.R(0, 2, w, h), (222, 178, 98), dict(kind="gladki", contrast=1.1, edge=2)), (KL.R(0, 2, w, 14), (240, 206, 132), GL)], seed)

    def rys(d):
        for i in range(0, w // 13):
            dl = 46 if i % 10 == 0 else 32 if i % 5 == 0 else 20
            d.line([(i * 13, 14), (i * 13, 14 + dl)], fill=(84, 54, 30, 210), width=3 if i % 10 == 0 else 2)
    return KL.warstwa(im, rys)


@KL.klocek
def _karta(w=KW, h=KH, seed=805):
    """Karta roli: gruby kartonik z ramką (napisy dochodzą osobno)."""
    im = KL.sklej(w, h, [(KL.P([(5, 8), (w - 8, 4), (w - 4, h - 3), (4, h - 4)]), (250, 244, 226), dict(kind="gladki", edge=3, contrast=0.8, shade=0.06))], seed)
    return KL.warstwa(im, lambda d: d.rounded_rectangle([20, 20, w - 20, h - 20], radius=8, outline=(120, 112, 104, 150), width=2))


@KL.klocek
def _wiersz(txt, sz=62, kreski_=0, kol=INKAUST, seed=807):
    """Wiersz czcionki maszyny; kreski_ — za nim tyle wystukanych kresek zamiast reszty zdania."""
    w = int(czcionka(sz).getlength(txt or " ")) + 16 + kreski_ * int(sz * 0.62)
    im = Image.new("RGBA", (w, int(sz * 1.2)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = czcionka(sz)
    if txt:
        pisz(d, (8, sz * 0.62), txt, sz, kol, anchor="lm")
    x = 8 + f.getlength(txt or " ") + sz * 0.25
    for _ in range(kreski_):
        d.rectangle([x, sz * 0.62, x + sz * 0.42, sz * 0.62 + 7], fill=tuple(kol[:3]) + (150,))
        x += sz * 0.62
    return tusz(im, 0.3, seed + len(txt))


@KL.klocek
def _mlotek(w=92, h=420, seed=809):
    """Ramię czcionki z maszyny: stalowa główka na długim, zwężającym się ramieniu."""
    s = (150, 152, 158)
    return KL.sklej(w, h, [(KL.P([(w * 0.4, 70), (w * 0.6, 70), (w * 0.56, h), (w * 0.44, h)]), KL.sh(s, 0.7), GL2), (KL.P([(8, 6), (w - 8, 6), (w - 14, 84), (14, 84)]), s, dict(edge=2, shade=0.3)), (KL.R(16, 12, w - 16, 26), KL.sh(s, 1.2), GL)], seed)


@KL.klocek
def broda_(w=420, h=270, seed=811):
    """Siwa papierowa broda na pół karty: warstwy falujących pasm i sumiaste wąsy z podkręconymi końcami."""
    k = (176, 180, 188)
    r = np.random.default_rng(seed)

    def zarys(x, dl):  # dolny brzeg brody: pełny na środku, krótki przy policzkach
        return 34 + (h - 44) * dl * math.sin(math.pi * min(1, max(0, 0.06 + 0.88 * x / w))) ** 0.8
    parts = []
    for war, (g, dl, n) in enumerate(((0.72, 1.0, 15), (0.88, 0.80, 13), (1.02, 0.58, 11))):
        obw = [(w * 0.04, 26)] + [(w * (0.04 + 0.92 * i / n), zarys(w * (0.04 + 0.92 * i / n), dl) + (0 if i % 2 else -30) + r.uniform(-5, 5)) for i in range(n + 1)] + [(w * 0.96, 26)]
        parts.append((KL.P(obw), KL.sh(k, g), dict(kind="gladki", edge=2, shade=0.1)))
    for a in (-1, 1):
        q = lambda u, v: (w / 2 + a * w * u, v)  # noqa: E731
        parts.append((KL.P([q(0, 26), q(0.10, 8), q(0.26, 10), q(0.38, 30), q(0.46, 22), q(0.49, 2), q(0.48, 40), q(0.40, 62), q(0.24, 66), q(0.08, 60), q(0, 48)]), KL.sh(k, 1.24), dict(edge=2, shade=0.15)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for i in range(22):
            x = w * (0.12 + 0.76 * i / 21)
            y1 = zarys(x, 0.9) - 26
            y0 = 74 + r.uniform(0, 30)
            if y1 > y0 + 20:
                d.line([(x + 5 * math.sin(y * 0.06 + i), y) for y in np.arange(y0, y1, 6)], fill=(120, 124, 134, 150), width=2)
        for a in (-1, 1):
            for j in range(3):
                d.line([(w / 2 + a * w * (0.04 + 0.1 * u), 30 + j * 9 + 10 * math.sin(u * 1.1)) for u in np.arange(0, 3.6, 0.3)], fill=(150, 154, 164, 170), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def beret_(w=230, seed=813):
    h = int(w * 0.5)
    k = (52, 74, 122)
    return KL.sklej(w, h, [(KL.R(w * 0.49, 0, w * 0.53, h * 0.3), KL.sh(k, 0.7), GL), (KL.E(w * 0.52, h * 0.5, w * 0.47, h * 0.38), k, dict(edge=2, shade=0.2)), (KL.P([(w * 0.2, h * 0.7), (w * 0.82, h * 0.68), (w * 0.8, h * 0.94), (w * 0.22, h * 0.96)]), KL.sh(k, 0.72), GL2)], seed)


@KL.klocek
def _drabinka(w=150, h=560, seed=815):
    d = (170, 122, 76)
    parts = [(KL.L([(18, h), (34, 4)], 14), d, GL2), (KL.L([(w - 18, h), (w - 34, 4)], 14), KL.sh(d, 0.9), GL2)]
    for i in range(8):
        y = 30 + i * 66
        z = 16 * (1 - y / h)
        parts.append((KL.R(18 + z, y, w - 18 - z, y + 13), KL.sh(d, 1.1), GL))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _krecha(k=1.0, w=330, seed=817, kol=KREDKA):
    """Gruba kreska czerwonej kredki, rysowana od lewej (k — ile)."""
    im = Image.new("RGBA", (w, 60), (0, 0, 0, 0))
    r = np.random.default_rng(seed)
    d = ImageDraw.Draw(im)
    pk = [(8 + (w - 16) * i / 14, 30 + 7 * math.sin(i * 0.9 + seed) + r.uniform(-2, 2)) for i in range(15)][:max(2, int(round(15 * k)))]
    d.line(pk, fill=kol + (238,), width=17, joint="curve")
    d.line([(x, y + 6) for x, y in pk], fill=kol + (170,), width=8, joint="curve")
    return tusz(im, 0.35, seed)


@KL.klocek
def _naklejka_s(w=62, h=84, seed=819):
    """Mała kwadratowa naklejka z literą S."""
    im = KL.sklej(w, h, [(KL.P([(2, 5), (w - 4, 2), (w - 2, h - 5), (4, h - 2)]), (255, 252, 240), dict(kind="gladki", edge=2))], seed)
    pisz(ImageDraw.Draw(im), (w / 2, h * 0.54), "S", 66)
    return im


@KL.klocek
def _miesiac(nazwa="1975", w=420, h=440, seed=821):
    """Zerwany arkusz kalendarza: czerwony pasek z rokiem i miesiącem, kratka dni."""
    im = KL.sklej(w, h, [(KL.P([(4, 10), (w * 0.3, 3), (w * 0.62, 12), (w - 5, 4), (w - 3, h - 6), (5, h - 3)]), (250, 244, 228), dict(kind="gladki", edge=2)), (KL.R(8, 40, w - 8, 150), KREDKA, dict(kind="gladki", edge=1))], seed)
    d = ImageDraw.Draw(im)
    KL.napis(d, (w / 2, 96), nazwa, 74, (250, 244, 228), waga=900)
    for i in range(7):
        for j in range(5):
            x, y = 44 + i * 52, 186 + j * 48
            d.rounded_rectangle([x - 16, y - 14, x + 16, y + 16], radius=5, fill=(210, 200, 182, 255) if (i * 3 + j) % 7 else (200, 90, 80, 255))
    return im


def _na_karcie(k, u, v):
    """Punkt karty (ułamki) w scenie, z jej przechyłem i zgarbieniem: karta stoi dnem na linijce."""
    x, y = (u - 0.5) * KW * k["sx"], -(1 - v) * KH * k["sy"]
    a = math.radians(k["rot"])
    return KX + k["dx"] + x * math.cos(a) - y * math.sin(a), KG + KH + x * math.sin(a) + y * math.cos(a)


def _tekst(st, k, nazwa, img, u, v, h, kotw=(0.0, 0.5), rot=0.0, z=0.0001, **kw):
    x, y = _na_karcie(k, u, v)
    klad(st, nazwa, img, x, y, P_KARTA + z, h=h * k["sy"], anchor=kotw, rot=k["rot"] + rot, cien=kw.pop("cien", None), sx=k["sx"], **kw)


def _uderza(st, t, t0, x, y):
    """Czcionka uderza od dołu w (x, y) w chwili t0 i odpada."""
    if not t0 - 0.05 <= t <= t0 + 0.10:
        return
    q = A.okno(t, t0 - 0.05, t0) if t < t0 else 1 - A.okno(t, t0 + 0.03, t0 + 0.10)
    klad(st, "czcionka", _mlotek(), x, y + 40 + 330 * (1 - q), P_KARTA + 0.004, w=58, rodzaj="rzecz", anchor=(0.5, 0.11), rot=7 * (1 - q), cien=(6, 10, 8, 0.4), blur=None if q < 0.8 else 0)


def karta_roli(dx=0.0, rot=0.0, sx=1.0, sy=1.0):
    return dict(dx=dx, rot=rot, sx=sx, sy=sy)


def scena_a(st, t, k, bohater="GENERAL", ile=99, wiek=99, he=True):
    """Ściana-kartka, linijka, drabinka i karta roli z wpisanymi wierszami. k — karta_roli()."""
    u = uk(st, t)
    tlo(st, _arkusz_s())
    with u.obiekt("linijka", "dekoracja", rzad="podloga", p=P.droga):
        st.put(KL.spr("linijka", _linijka(), rim=0, crop=False, pad=0), CX, 640, P.droga, w=2300, anchor=(0.5, 0.0), shadow=None)
    cien_na(st, KX + k["dx"] + 30, 652, KW + 80, P_KARTA - 0.004, 0.5, sy=0.08)
    with u.obiekt("karta roli", "mebel", rzad="przy_scianie", p=P_KARTA):
        st.put(KL.spr("karta roli", _karta(), crop=False, pad=0), KX + k["dx"], KG + KH, P_KARTA, w=KW, anchor=(0.5, 1.0), rot=k["rot"], sx=k["sx"], sy=k["sy"], shadow=(20, 12, 16, 0.45), blur=0)
    _tekst(st, k, "wiersz HERO", _wiersz("HERO:"), 0.07, W1, 72)
    if ile > 0:
        _tekst(st, k, "wiersz GENERAL", _wiersz("GENERAL"[:ile]), 0.44, W1, 72)
    if wiek > 0:
        _tekst(st, k, "wiersz AGE", _wiersz("AGE 60"[:wiek]), 0.07, W2, 72)
    if he:
        _tekst(st, k, "wiersz HE", _wiersz("HE", kreski_=9), 0.16, W3, 72)
    klad(st, "drabinka", _drabinka(), DRX, 664, P_LALKI - 0.004, h=560, rodzaj="mebel", rzad="lalki")
    klad(st, "wielki ołówek", olowek_(760, plastry=0), 1196, 420, P_SC + 0.03, w=640, rodzaj="dekoracja", anchor=(0.5, 0.5), rot=-81, blur=None, cien=(16, 8, 14, 0.4))


def cz_szkic_general():
    sk, gr = sl("szkic_general", "skywalker"), sl("szkic_general", "gruff")
    return dict(general=[0.0 + 0.085 * i for i in range(7)], wiek=[0.72 + 0.085 * i for i in range(6)], broda=sk + 0.05, garbi=gr, sapie=gr + 0.42)


def s_szkic_general(st, w, t, T):
    """Czcionki wybijają HERO: GENERAL, AGE 60; Lucas z drabinki dokleja karcie siwą brodę, karta garbi się i sapie."""
    cz = cz_szkic_general()
    br, ga, sa = cz["broda"], cz["garbi"], cz["sapie"]
    kadr(st, t, T, "PO", na=(642 + 26 * A.gladko(A.okno(t, 0.2, br)), 402 + 16 * A.okno(t, br, ga)), ruch_="stoi", pf=P_LALKI, seed=17, drift=0.5, mnoznik=1.24 + 0.05 * A.okno(t, 0, br), wejscie=(-70, 0, 0.5), wstrzas=[(q, 3) for q in cz["general"] + cz["wiek"] if q > 0])
    u = uk(st, t)
    g = A.gladko(A.okno(t, ga, ga + 0.35))
    od = math.sin((t - ga) * 9.0) * g * math.exp(-0.5 * max(0, t - ga))
    k = karta_roli(rot=-2.2 * g + 0.5 * od, sy=1 - 0.075 * g + 0.022 * od, sx=1 + 0.02 * g - 0.012 * od)
    ile = sum(t >= q for q in cz["general"])
    wiek = sum(t >= q for q in cz["wiek"])
    scena_a(st, t, k, ile=ile, wiek=wiek, he=t > 0.6)
    for i, q in enumerate(cz["general"]):
        _uderza(st, t, q, *_na_karcie(k, 0.44 + 0.066 * (i + 0.6), W1))
    for i, q in enumerate(cz["wiek"]):
        _uderza(st, t, q, *_na_karcie(k, 0.07 + 0.066 * (i + 0.6), W2))
    # broda: Lucas bierze ją z ramienia i przyciska do karty
    na = A.ruch(A.okno(t, br - 0.36, br), 0.05, 0.03)
    bx, by = _na_karcie(k, 0.50, 0.60)
    WB = 210 + 210 * na  # szerokość brody: zwinięta w dłoni, rozłożona na karcie
    gx, gy = 772 + (bx + 0.49 * 420 - 772) * na, 470 + (by - 4 - 470) * na - 50 * math.sin(math.pi * min(1, na))

    def przod(s):
        c = (gx, gy)
        a = A.dlon_z_kata(s, 40)
        q = 1 - A.gladko(A.okno(t, br + 0.15, br + 0.5))
        return a[0] + (c[0] - a[0]) * q, a[1] + (c[1] - a[1]) * q
    x = 846 - 26 * na + 40 * A.gladko(A.okno(t, br + 0.15, br + 0.6))
    L = u.lalka("Lucas", "lucas75", x, 344, y=SZCZEBEL, flip=-1.0, lean=7 * na * (1 - A.okno(t, br + 0.15, br + 0.5)), przod=blisko(przod), tyl=blisko((DRX + 30, 430), "tyl"), mina=[(0, "neutral"), (br, "radosc"), (ga + 0.1, "zdziwienie")], wejscie=False, kiwa=4 * math.sin(t * 5) * (t < br))
    p = P_KARTA + 0.003 if t >= br else P_LALKI + 0.002
    hx, hy = L["przod"]["dlon"]
    X, Y = (bx, by) if t >= br else (hx - 0.49 * WB * na, hy + 4 * na)
    klad(st, "siwa broda", broda_(), X, Y, p, w=WB, anchor=(0.5, 0.06), rot=k["rot"] + (8 * math.sin(t * 7) - 10) * (1 - na), sy=k["sy"] * (1 + 0.05 * od), cien=(6, 9, 9, 0.45))
    kreski(st, t, br, bx, by + 60, P_LALKI + 0.004, r=170, ile=12, trwa=0.2)
    if 1.4 < t < br - 0.2:
        u.napis("wiersz GENERAL", (0.02, 0.1, 0.98, 0.9), "GENERAL")
        u.napis("wiersz AGE", (0.02, 0.1, 0.98, 0.9), "AGE 60")
    ex, ey = _na_karcie(k, 0.0, 0.62)
    for j in range(2):  # sapnięcie: kłębki papierowego kurzu z lewej strony karty
        kurz(st, t, sa + 0.5 * j, ex + 10, ey, P_LALKI + 0.004, sila=0.9, ile=5, seed=3 + j, trwa=0.5)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.02, 1.0, 0.96), dim=1.04)


WIEK_W = 214  # szerokość wiersza AGE 60 na karcie


def _skreslony_wiek(st, k, ile):
    """Kreska przez AGE 60, rysowana od prawej: młody artysta i bohaterka nie mają sześćdziesięciu lat."""
    if ile > 0:
        x, y = _na_karcie(k, 0.07 + WIEK_W / KW, W2)
        klad(st, "kreska AGE", _krecha(max(0.15, round(ile * 14) / 14), 250, 833).transpose(Image.FLIP_LEFT_RIGHT), x + 14, y, P_KARTA + 0.0003, w=WIEK_W + 26, anchor=(1.0, 0.5), rot=k["rot"] + 2, cien=None)


def cz_szkic_syn():
    ar, no = sl("szkic_syn", "artist"), sl("szkic_syn", "no", 1)
    return dict(kreska=0.0, broda=0.34, wiek=0.62, artysta=ar - 0.02, beret=ar + 0.42, olowek=no - 0.55, odpycha=no + 0.10)


def _artist(st, t, k, t0, skok=1.0):
    """ARTIST wskakuje nad skreślone słowo."""
    q = A.okno(t, t0, t0 + 0.22)
    if q <= 0:
        return
    s = 1 + 0.35 * math.sin(math.pi * q) * skok
    _tekst(st, k, "wiersz ARTIST", _wiersz("ARTIST", kol=(150, 40, 44)), 0.66, W1 - 0.17 - 0.07 * (1 - A.gladko(q)), 78 * s, kotw=(0.5, 0.5), rot=-3, z=0.0004)


def s_szkic_syn(st, w, t, T):
    """Czerwona kreska przekreśla GENERAL, rzucona kredka przekreśla AGE 60, broda spada, wyżej wskakuje ARTIST w berecie; karta odpycha ołówek podany jak miecz."""
    cz = cz_szkic_syn()
    bro, ar, be, ol, od, wi = cz["broda"], cz["artysta"], cz["beret"], cz["olowek"], cz["odpycha"], cz["wiek"]
    kadr(st, t, T, "PO", na=(664 + 16 * A.okno(t, ol - 0.2, od), 418 - 46 * A.gladko(A.okno(t, ar - 0.3, ar))), ruch_="stoi", pf=P_LALKI, seed=18, drift=0.5, mnoznik=1.30 + 0.05 * A.okno(t, ar, od), wejscie=(30, 0, 0.4), wstrzas=[(od, 5)])
    u = uk(st, t)
    g = 1 - A.gladko(A.okno(t, 0.05, 0.6))  # prostuje się ze zgarbienia
    pch = A.puls(t, od - 0.06, 0.10, 0.16, 0.4)
    k = karta_roli(rot=-2.2 * g + 1.2 * math.sin(t * 2.4) * (t > ar) + 6.5 * pch, sy=1 - 0.075 * g + 0.03 * A.puls(t, ar, 0.08, 0.05, 0.2), sx=1 + 0.02 * g)
    scena_a(st, t, k)
    kk = A.okno(t, -0.10, 0.34)
    x, y = _na_karcie(k, 0.44, W1)
    klad(st, "czerwona kreska", _krecha(round(kk * 14) / 14), x - 4, y, P_KARTA + 0.0003, w=300, anchor=(0.0, 0.5), rot=k["rot"] - 2, cien=None)
    _skreslony_wiek(st, k, A.okno(t, wi, wi + 0.16))
    # broda odpada
    bx, by = _na_karcie(k, 0.50, 0.60)
    q = A.okno(t, bro, bro + 0.5)
    if q < 1:
        klad(st, "siwa broda", broda_(), bx + 60 * q, by + 340 * q ** 2, P_KARTA + 0.003 + 0.01 * (q > 0), w=420, anchor=(0.5, 0.06), rot=k["rot"] + 38 * q, cien=(6, 9, 9, 0.45))
    _artist(st, t, k, ar)
    if t > be - 0.3:
        x, y = _na_karcie(k, 0.17, 0.05)
        qq, _ = spada(t, be - 0.3, y - 330, y, g=7400)
        klad(st, "beret", beret_(), x, qq + 14, P_KARTA + 0.003, w=196, rot=k["rot"] - 14, cien=(5, 8, 8, 0.45))
        if t > be + 0.4:
            u.napis("wiersz ARTIST", (0.02, 0.08, 0.98, 0.92), "ARTIST")
    # Lucas: najpierw kredka, potem ołówek podany jak miecz
    wyc = A.ruch(A.okno(t, ol, ol + 0.36), 0.08, 0.05) * (1 - 0.75 * A.gladko(A.okno(t, od, od + 0.2)))
    odp = A.puls(t, od, 0.08, 0.2, 0.5)
    kon = _na_karcie(k, 0.44, W1)

    def przod(s):
        a = A.dlon_z_kata(s, 34)
        if t < 1.0:  # skreśla GENERAL, bierze zamach i rzuca kredką w AGE 60
            c = (kon[0] + 300 * kk + 20, kon[1] + 6)
            zam, rzut = A.gladko(A.okno(t, 0.34, 0.46)), A.okno(t, 0.46, wi - 0.08) ** 1.5
            c = (c[0] + 74 * zam - 120 * rzut, c[1] + 64 * zam - 44 * rzut)  # zamach nisko, przy biodrze: kredka nie zasłania twarzy
            q = 1 - A.gladko(A.okno(t, wi + 0.05, 1.0))
            return a[0] + (c[0] - a[0]) * q, a[1] + (c[1] - a[1]) * q
        c = s["punkt"](290, 250)
        return a[0] + (c[0] - a[0]) * wyc, a[1] + (c[1] - a[1]) * wyc
    L = u.lalka("Lucas", "lucas75", 868 - 24 * (1 - A.okno(t, 0.4, 0.8)) - 22 * wyc + 14 * odp, 344, y=SZCZEBEL, flip=-1.0, lean=5 * wyc - 11 * odp, przod=blisko(przod), tyl=blisko((DRX + 30, 430), "tyl"), mina=[(0, "neutral"), (be, "radosc"), (od, "zdziwienie")], wejscie=False, kiwa=5 * math.sin(t * 4))
    hx, hy = L["przod"]["dlon"]
    if t < wi - 0.08:
        klad(st, "kredka", _kredka(), hx, hy, L["p"] + 0.002, w=92, anchor=(0.62, 0.5), rot=18, z=0.05)
    elif t < wi + 0.75:  # leci, w locie przekreśla AGE 60 od prawej i odbija się pod kadr
        pr, le = _na_karcie(k, 0.07 + WIEK_W / KW, W2), _na_karcie(k, 0.07, W2)
        kx, ky = A.tor(t, (wi - 0.08, (hx - 20, hy)), (wi, (pr[0] + 30, pr[1])), (wi + 0.16, (le[0] + 6, le[1])))
        if t > wi + 0.16:
            dt = t - wi - 0.16
            kx, ky = kx - 150 * dt, ky - 240 * dt + 1700 * dt * dt / 1.0
        klad(st, "kredka", _kredka(), kx, ky, L["p"] + 0.002, w=92, anchor=(0.06, 0.5), rot=18 * (t < wi) - 900 * max(0.0, t - wi - 0.16), z=0.05)
    elif t > ol - 0.35:
        w_ = A.gladko(A.okno(t, ol - 0.35, ol))
        klad(st, "ołówek jak miecz", olowek_(300, plastry=0).transpose(Image.FLIP_LEFT_RIGHT), hx, hy, L["p"] + 0.002, w=250, anchor=(0.86, 0.5), rot=(-70 + 82 * wyc + 66 * odp) * w_ - 60 * (1 - w_), z=0.05, alpha=1.0)
    if od <= t < od + 0.3:
        ex, ey = _na_karcie(k, 1.0, 0.24)
        kreski(st, t, od, ex - 14, ey, P_LALKI + 0.004, r=54, ile=9, trwa=0.2)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.02, 1.0, 0.96), dim=1.04)


@KL.klocek
def _kredka(w=130, seed=823):
    h = 26
    return KL.sklej(w, h, [(KL.R(w * 0.2, 3, w - 3, h - 3), KREDKA, dict(kind="gladki", edge=1, shade=0.2)), (KL.P([(w * 0.21, 4), (4, h / 2), (w * 0.21, h - 4)]), KL.sh(KREDKA, 1.15), GL)], seed)


def cz_szkic_dziewczyna():
    r75, ev = sl("szkic_dziewczyna", "1975"), sl("szkic_dziewczyna", "even")
    return dict(szuka=0.0, arkusze=[r75 - 0.02, r75 + 0.42], s=ev + 0.05, kiwa=ev + 0.75)


def s_szkic_dziewczyna(st, w, t, T):
    """ARTIST też jest skreślony; ołówek szuka miejsca, przelatują dwa miesiące 1975 r., przed HE dokleja się S i robi się SHE."""
    cz = cz_szkic_dziewczyna()
    s0, ki = cz["s"], cz["kiwa"]
    kadr(st, t, T, "PO", na=(628, 396 + 10 * A.okno(t, 0.2, s0)), ruch_="stoi", pf=P_LALKI, seed=19, drift=0.5, mnoznik=1.34 + 0.05 * A.okno(t, 0, s0), wejscie=(40, -14, 0.45), wstrzas=[(s0, 4)])
    najazd(st, t, s0 - 0.34, (_na_karcie(karta_roli(), 0.30, W3)[0], 498), P_LALKI, m=2.0, dl=0.28, t1=ki - 0.12, dl1=0.4)
    u = uk(st, t)
    kw = A.puls(t, ki, 0.12, 0.10, 0.3)
    k = karta_roli(rot=0.8 * math.sin(t * 2.0) - 3.0 * kw, sy=1 - 0.03 * kw)
    scena_a(st, t, k)
    x, y = _na_karcie(k, 0.44, W1)
    klad(st, "czerwona kreska", _krecha(1.0), x - 4, y, P_KARTA + 0.0003, w=300, anchor=(0.0, 0.5), rot=k["rot"] - 2, cien=None)
    _skreslony_wiek(st, k, 1.0)
    _artist(st, t, k, -1.0, 0)
    x, y = _na_karcie(k, 0.66, W1 - 0.17)
    klad(st, "druga kreska", _krecha(1.0, 330, 829), x, y, P_KARTA + 0.0006, w=290, anchor=(0.5, 0.5), rot=k["rot"] - 5, cien=None)
    bz = A.okno(t, 0.05, 0.55)  # beret zjeżdża
    if bz < 1:
        x, y = _na_karcie(k, 0.17, 0.05)
        klad(st, "beret", beret_(), x - 190 * bz, y + 14 - 60 * math.sin(math.pi * bz) + 420 * bz ** 2, P_KARTA + 0.003, w=196, rot=-14 - 90 * bz, cien=(5, 8, 8, 0.45))
    # HE → SHE
    q = A.okno(t, s0 - 0.3, s0)
    hx, hy = _na_karcie(k, 0.115, W3)
    if q > 0:
        e = q ** 1.3
        klad(st, "naklejka S", _naklejka_s(), 1010 + (hx - 1010) * e, 300 + (hy - 300) * e - 70 * math.sin(math.pi * e), P_KARTA + 0.0006 if q >= 1 else P_LALKI + 0.004, h=84 * (1 + 0.5 * (1 - e)), anchor=(0.5, 0.5), rot=k["rot"] - 5 + 160 * (1 - e), cien=(3, 4, 4, 0.4))
        kreski(st, t, s0, hx, hy, P_LALKI + 0.004, r=66, ile=9, trwa=0.2)
        if t > s0 + 0.25:
            u.napis("naklejka S", (0.1, 0.1, 0.9, 0.9), "S")
    # Lucas szuka wolnego miejsca ołówkiem większym od siebie
    szu = 1 - A.gladko(A.okno(t, s0 - 0.6, s0 - 0.25))
    cx_, cy_ = 690 + 34 * math.sin(t * 2.6), 520 + 46 * math.sin(t * 1.9 + 0.6)

    def przod(s):
        a = s["punkt"](238, 372)
        return a[0] + 8 * math.sin(t * 2.6) * szu, a[1] + 16 * math.sin(t * 1.9 + 0.6) * szu
    L = u.lalka("Lucas", "lucas75", 890, 344, y=SZCZEBEL, flip=-1.0, lean=3 + 3 * math.sin(t * 2.6) * szu, przod=blisko(przod), tyl=blisko((DRX + 30, 430), "tyl"), mina=[(0, "zlosc"), (1.4, "neutral"), (s0 + 0.1, "zdziwienie"), (ki + 0.1, "radosc")], wejscie=False, kiwa=9 * math.sin(t * 1.9) * szu + 10 * kw)
    gx, gy = L["przod"]["dlon"]
    kat = math.degrees(math.atan2(gy - cy_, gx - cx_)) * szu + 58 * (1 - szu)
    klad(st, "ołówek większy od Lucasa", olowek_(480, plastry=0).transpose(Image.FLIP_LEFT_RIGHT), gx, gy, L["p"] + 0.002, w=400, anchor=(0.80, 0.5), rot=kat, z=0.05, cien=(8, 12, 12, 0.4))
    # dwa zerwane miesiące przelatują przed kadrem
    for i, (t0, naz) in enumerate(zip(cz["arkusze"], ("1975", "1975"))):
        q = A.okno(t, t0 - 0.12, t0 + 0.78)
        if 0 < q < 1:
            klad(st, f"arkusz {naz} {i}", _miesiac(naz), -10 + 1330 * q, 360 + 50 * i - 90 * math.sin(math.pi * q), P_LALKI - 0.002 + 0.0005 * i, w=310, anchor=(0.5, 0.5), rot=-24 + 50 * q, sy=1 - 0.2 * abs(math.sin(q * 8)), cien=(20, 26, 22, 0.35), z=0.5, blur=0)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.02, 1.0, 0.96), dim=1.04)


# ---------- wariant B: kartka leży na biurku i składa się na pół, noc 1978 (lucas_ojciec) ----------
ZX, ZW = 520, 640  # kartka: środek i szerokość
ZG, ZS1, ZS2, ZD = 116, 372, 512, 768  # góra, dwa zgięcia, dół
ZF, ZV = 312, 572  # wiersze FATHER i VILLAIN


@KL.klocek
def _blat_b(w=2300, h=1000, seed=861):
    """Biurko z góry: ciemne deski."""
    r = np.random.default_rng(seed)
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), (84, 58, 46), TLO)] + [(KL.R(0, y, w, y + 118), KL.sh((96, 66, 50), r.uniform(0.86, 1.1)), dict(TLO, edge=1)) for y in range(0, h, 124)], seed)


@KL.klocek
def _pismo(txt="FATHER", sz=84, seed=863, kol=(44, 44, 54)):
    """Słowo wypisane ręką, litera po literze w równych odstępach: dwa wiersze nachodzą na siebie co do litery."""
    sk = sz * 0.82
    im = Image.new("RGBA", (int(sk * len(txt) + 30), int(sz * 1.4)), (0, 0, 0, 0))
    r = np.random.default_rng(seed)
    for i, c in enumerate(txt):
        li = Image.new("RGBA", (int(sz * 1.5), int(sz * 1.5)), (0, 0, 0, 0))
        KL.napis(ImageDraw.Draw(li), (sz * 0.75, sz * 0.75), c, sz * r.uniform(0.94, 1.06), kol + (250,), waga=700)
        li = li.rotate(r.uniform(-5, 5), resample=Image.BICUBIC)
        im.alpha_composite(li, (max(0, int(15 + sk * (i + 0.5) - sz * 0.75)), max(0, int(sz * 0.7 - sz * 0.75 + 4 + r.uniform(0, 5)))))
    return tusz(im, 0.4, seed)


@KL.klocek
def _czesc(nr=0, w=ZW, h=256, seed=865):
    """Jedna część złożonej kartki: górna, środkowa albo dolna; oprócz dwóch ról tylko nieczytelne pętelki pisma."""
    im = KL.sklej(w, h, [(KL.R(2 if nr else 4, 2 if nr == 0 else -8, w - 3, h + (8 if nr < 2 else -3)), (244, 236, 210), dict(kind="gladki", edge=2 if nr != 1 else 0, contrast=0.6))], seed + nr)
    r = np.random.default_rng(seed + nr)

    def rys(d):
        for y in range(26, h, 43):
            d.line([(8, y + 14), (w - 8, y + 14)], fill=(140, 168, 190, 110), width=2)
        d.line([(66, 0), (66, h)], fill=(206, 110, 100, 130), width=2)
        for y in {0: (52, 95), 1: (26, 69, 112), 2: (142, 185)}[nr]:
            x, kon = 92 + r.uniform(0, 20), w - r.uniform(70, 250)
            pk = []
            f = r.uniform(0.30, 0.44)
            while x < kon:
                pk.append((x + 6 * math.sin(x * f), y + 9 * math.cos(x * f * 1.08)))
                x += 1.6
            d.line(pk, fill=(70, 72, 90, 150), width=3)
    return KL.warstwa(im, rys)


def cz_lucas_ojciec():
    vi, he, fa = sl("lucas_ojciec", "villain"), sl("lucas_ojciec", "hero's"), sl("lucas_ojciec", "father")
    return dict(dochodzi=vi + 0.02, zaciska=vi + 0.30, sklada=he - 0.02, rowna=[fa + 0.10, fa + 0.34])


def s_lucas_ojciec(st, w, t, T):
    """Ołówek ciągnie łuk od VILLAIN do FATHER, łuk napina się jak sznurek, a kartka składa się i zestawia oba słowa razem."""
    cz = cz_lucas_ojciec()
    do, za, sk, ro = cz["dochodzi"], cz["zaciska"], cz["sklada"], cz["rowna"]
    kadr(st, t, T, "PO", na=(606, 436), ruch_="stoi", pf=P_LALKI, seed=45, drift=0.4, mnoznik=1.30 + 0.08 * A.gladko(A.okno(t, 0, sk)), wejscie=(26, 0, 0.35), wstrzas=[(sk + 0.26, 6)])
    najazd(st, t, sk - 0.02, (588, 440), P_KARTA, m=1.70, dl=0.32)
    u = uk(st, t)
    tlo(st, _blat_b())
    q = A.ruch(A.okno(t, sk, sk + 0.28), 0.0, 0.05)  # 0 — rozłożona, 1 — złożona
    PM = ZS2 - ZS1
    a, b = PM * 0.5 * q, -PM * 0.5 * q  # góra zjeżdża, dół podjeżdża
    drg = 2.5 * math.sin((t - za) * 60) * math.exp(-7 * (t - za)) if t > za else 0
    klad(st, "kartka dół", _czesc(2), ZX, ZS2 + b, P_KARTA, w=ZW, anchor=(0.5, 0.0), cien=(8, 10, 12, 0.45))
    if q < 0.97:
        polowa = PM / 2 * max(0.02, 1 - q)
        im = _czesc(1, h=PM)
        s_ = 1.0 - 0.22 * math.sin(math.pi * min(1, q)) - 0.25 * q
        klad(st, "kartka środek 1", _polowa(0), ZX, ZS1 + a, P_KARTA + 0.0004, w=ZW, anchor=(0.5, 0.0), sy=max(0.02, 1 - q), cien=None, tint=(s_, s_, s_))
        klad(st, "kartka środek 2", _polowa(1), ZX, ZS1 + a + polowa, P_KARTA + 0.0004, w=ZW, anchor=(0.5, 0.0), sy=max(0.02, 1 - q), cien=None, tint=(s_ * 0.94,) * 3)
    klad(st, "kartka góra", _czesc(0), ZX, ZS1 + a, P_KARTA + 0.0008, w=ZW, anchor=(0.5, 1.0), cien=(3, 4 + 6 * q, 5 + 5 * q, 0.25 + 0.2 * q))
    for txt, y, zz in (("FATHER", ZF + a, 0.0010), ("VILLAIN", ZV + b, 0.0002)):
        im = _pismo(txt)
        klad(st, f"słowo {txt}", im, ZX - 34, y + (drg if txt == "FATHER" else -drg), P_KARTA + zz, w=im.size[0], anchor=(0.5, 0.5), cien=None)
        u.napis(f"słowo {txt}", (0.05, 0.1, 0.95, 0.85), txt)
    # łuk: od VILLAIN (dół) do FATHER (góra), potem napięty sznurek
    P0, P1 = (ZX + 226, ZV + b), (ZX + 194, ZF + a)
    WYP = 128 * (1 - 0.90 * A.ruch(A.okno(t, za - 0.06, za + 0.14), 0.0, 0.12)) + 6 * math.sin((t - za) * 50) * math.exp(-5 * max(0, t - za)) * (t > za)
    s = (0.30 + 0.70 * A.okno(t, 0.0, do) ** 1.15)

    def luk(v):
        return (1 - v) ** 2 * P0[0] + 2 * v * (1 - v) * (max(P0[0], P1[0]) + WYP) + v * v * P1[0], (1 - v) ** 2 * P0[1] + 2 * v * (1 - v) * (P0[1] + P1[1]) / 2 + v * v * P1[1]
    pts = [luk(s * i / 40) for i in range(41)]
    if q < 0.95:
        st.line([(x + 3, y + 5) for x, y in pts], P_KARTA + 0.0012, width=6.0, color=(40, 26, 24), alpha=0.25 * (1 - q))
        st.line(pts, P_KARTA + 0.0014, width=6.0, color=(58, 58, 68), alpha=1.0)
    if t > do:  # pętelka przy FATHER: łuk łapie słowo
        kreski(st, t, za + 0.02, P1[0], P1[1], P_LALKI + 0.004, r=60, ile=8, trwa=0.18)
    # znak równości dopisany tym samym ołówkiem
    EX, EY = ZX + 236, (ZF + ZV) / 2
    ek = [A.okno(t, r0, r0 + 0.15) for r0 in ro]
    for i, e in enumerate(ek):
        if e > 0:
            y = EY - 13 + 26 * i
            st.line([(EX - 34, y), (EX - 34 + 68 * e, y - 2 * e)], P_KARTA + 0.0016, width=9.0, color=(58, 58, 68), alpha=1.0)
    # Lucas z prawej: grot ołówka idzie po łuku
    if t < do + 0.12:
        gx, gy = pts[-1]
    else:
        z1 = A.gladko(A.okno(t, do + 0.12, do + 0.5)) * (1 - A.gladko(A.okno(t, ro[0] - 0.34, ro[0])))
        cel = (EX - 34, EY - 13) if t < ro[0] else (EX - 34 + 68 * ek[0], EY - 13) if t < ro[0] + 0.16 else (EX - 34 + 68 * (ek[1] if t >= ro[1] else 1 - A.okno(t, ro[0] + 0.16, ro[1])), EY + 13)
        ba = P1 if t < sk else cel
        if t > sk - 0.1:
            ba = cel
        gx, gy = ba[0] + (836 - ba[0]) * z1, ba[1] + (520 - ba[1]) * z1
        od = A.gladko(A.okno(t, ro[1] + 0.2, ro[1] + 0.5))
        gx, gy = gx + (842 - gx) * od, gy + (520 - gy) * od
    L = u.lalka("Lucas", "lucas78", 908, 420, y=STOPY + 26, flip=-1.0, lean=11 + 3 * math.sin(t * 2.0) - 5 * A.puls(t, sk + 0.1, 0.1, 0.2, 0.3), przod=blisko((gx + 34, gy + 26)), tyl=blisko((930, 640), "tyl"), rece=0.004, mina=[(0, "neutral"), (za + 0.1, "zdziwienie"), (sk + 0.2, "zdziwienie"), (ro[0], "neutral")], wejscie=False, kiwa=9 + 2 * math.sin(t * 3))
    hx, hy = L["przod"]["dlon"]
    klad(st, "ołówek", olowek_(plastry=0), hx - 40, hy - 26 if abs(gx + 34 - hx) > 12 else gy, L["p"] + 0.0052, w=128, anchor=(0.985, 0.5), rot=180 + 33, cien=(3, 5, 5, 0.4))
    # cień deszczu płynie po papierze
    r = np.random.default_rng(45)
    for i in range(22):
        x, v, f = r.uniform(180, 1000), r.uniform(70, 150), r.uniform(0, 1)
        y = 110 + ((f * 640 + v * t) % 640)
        st.line([(x + 3 * math.sin((y - j * 16) * 0.05 + i), y - j * 16) for j in range(5)], P_KARTA + 0.0020, width=5.0, color=(46, 58, 84), alpha=0.13)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.0, 0.98, 0.98), dim=0.98, reflektor=(560, 430, P_LALKI, 620, 0.5))


@KL.klocek
def _polowa(nr=0):
    im = _czesc(1, h=ZS2 - ZS1)
    p2 = im.size[1] // 2
    return im.crop((0, p2 * nr, im.size[0], p2 * (nr + 1)))
