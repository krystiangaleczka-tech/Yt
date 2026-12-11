"""Miejsce: hala targów gier, 1999–2000 (PLAN_MIEJSC: targi99).

Paleta: purpura 3dfx, szmaragd NVIDII, złoto. W tle purpurowe kotary, u góry kratownica, z której padają snopy
reflektorów; z prawej podium z tronem: król 3dfx w złotej koronie VOODOO (korona osobnym wycinkiem — przekrzywia się
i spada), z berłem, obok purpurowe pudełka VOODOO; z lewej małe zielone stoisko NVIDII z banerem i młody Jensen.
Prawy brzeg sceny zamyka kotara na przodzie — za nią znika król.
Ujęcia: dfx_krol, dfx_wyscig, dfx_korona (Akt II).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "targi99"
PURPURA, SZMARAGD, ZLOTO = (96, 40, 120), (24, 150, 92), (222, 182, 64)
PODIUM_X, PODIUM_W, PODIUM_H = 1000, 360, 150  # front podium na przodzie: x 820–1180, blat na y 560
X_KROL, SIEDZISKO_Y = 1000, 560
LADA_X, LADA_W, LADA_H = 420, 260, 120  # lada stoiska NVIDII: x 290–550, blat na y 590
Y_LADA = 708 - LADA_H + 2
X_JEN = 400
FU_VOODOO = (0.14, 0.86)  # pudełka VOODOO na podium (x 870 i 1130); prawe — spóźnione, pęka
H_PUDLA = 56
SLOTY = ((456, 0), (504, 0), (456, 1), (504, 1))  # pudełka GEFORCE na ladzie: (x, piętro) — dwie wieże z dala od twarzy
KALENDARZ = (700, 236)  # kalendarz z kartkami na kratownicy (środek, góra)
KARTKI = ("SPRING '99", "FALL '99", "SPRING '00", "FALL '00")
STOLIK_X, STOLIK_H = 790, 128  # stolik z umową przed podium (dfx_korona), blat na y 580
KOTARA_X = 1190  # lewy brzeg kotary na przodzie
SNOPY = ((180, 420, (0.4, 1.0, 0.6), 0.3), (700, 1000, (1.0, 0.86, 0.5), 0.3), (1000, 1000, (0.8, 0.5, 1.0), 0.24),
         (1320, 1020, (0.8, 0.5, 1.0), 0.24))  # reflektory: (x na kratownicy, x plamy na scenie, barwa, siła); 0 — stoisko


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, (34, 26, 44), wzor="gladka", cokol=(566, (24, 18, 30)), x0=W.SC_X0, y0=W.SC_Y0, seed=399)


@KL.klocek
def kotara(w=240, h=640, kolor=PURPURA, seed=1101):
    """Kotara w fałdy (arkusz w × h): pionowe pasy jaśniejsze i ciemniejsze, falisty dół."""
    n = 6
    parts = []
    for i in range(n):
        x0, x1 = i * w / n, (i + 1) * w / n
        parts.append((KL.P([(x0, 0), (x1, 0), (x1 + 2, h - 10 - 8 * (i % 2)), (x0 - 2, h - 8 * ((i + 1) % 2))]),
                      KL.sh(kolor, 1.12 if i % 2 else 0.82), dict(edge=1, shade=0.18)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def lambrekin(w=2100, h=150, seed=1102):
    """Lambrekin nad sceną (arkusz w × h): ciemna purpura, faliste dno ze złotą frędzlą."""
    pts = [(0, 0), (w, 0)] + [(w - i * 70 - 35 * (j % 2), h - 30 + 22 * (j % 2)) for j, i in enumerate(range(0, w // 35 + 1))][::1]
    fala = [(w, 0), (0, 0)]
    for j in range(w // 70 + 1):
        fala.append((j * 70, h - 34))
        fala.append((j * 70 + 35, h - 12))
    parts = [(KL.P([(0, 0), (w, 0)] + [(min(w, x), y) for x, y in fala[2:]][::-1] + [(0, h - 34)]), KL.sh(PURPURA, 0.7), dict(edge=2, shade=0.2))]
    del pts
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for j in range(w // 70 + 1):
            d.line([(j * 70, h - 34), (j * 70 + 35, h - 12), (j * 70 + 70, h - 34)], fill=ZLOTO + (255,), width=5)
    return KL.warstwa(im, rys)


@KL.klocek
def kratownica(w=1700, h=44, seed=1103):
    """Kratownica sceniczna (arkusz w × h): dwie rury i zygzak."""
    stal = (150, 150, 160)
    im = KL.sklej(w, h, [(KL.R(0, 0, w, 6), stal, dict(edge=1)), (KL.R(0, h - 6, w, h), stal, dict(edge=1))], seed)

    def rys(d):
        for x in range(0, w, 40):
            d.line([(x, 6), (x + 20, h - 6)], fill=stal + (255,), width=3)
            d.line([(x + 20, h - 6), (x + 40, 6)], fill=stal + (255,), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def reflektor(seed=1104):
    return KL.sklej(40, 46, [(KL.R(4, 0, 36, 34), (40, 40, 46), dict(edge=2, shade=0.2)), (KL.E(20, 36, 16, 8), (250, 240, 200), dict(edge=1))], seed)


@KL.klocek
def snop(w=260, h=560):
    """Snop światła reflektora (biały trójkąt z miękkim brzegiem, do mode="add" z tint)."""
    from PIL import Image, ImageDraw, ImageFilter
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon([(w / 2 - 10, 0), (w / 2 + 10, 0), (w - 10, h), (10, h)], fill=150)
    m = m.filter(ImageFilter.GaussianBlur(10))
    im = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    im.putalpha(m)
    return im


@KL.klocek
def _front_podium(seed=1107):
    """Front podium 3dfx (arkusz 360 × 150): purpura, złote lamówki i gwiazdy, napis 3dfx."""
    w, h = PODIUM_W, PODIUM_H
    parts = [(KL.R(0, 0, w, h), PURPURA, dict(edge=2, shade=0.15)), (KL.R(0, 0, w, 12), ZLOTO, dict(edge=2)), (KL.R(0, h - 10, w, h), ZLOTO, dict(edge=1))]
    for x in (40, w - 40):
        parts.append((KL.P([(x, 46), (x + 6, 62), (x + 22, 64), (x + 9, 74), (x + 14, 90), (x, 80), (x - 14, 90), (x - 9, 74), (x - 22, 64), (x - 6, 62)]),
                      ZLOTO, dict(edge=1)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 74), "3dfx", 52, ZLOTO, waga=900))


@KL.klocek
def _tron(seed=1109):
    """Oparcie tronu (arkusz 190 × 420): złota rama, purpurowa poducha, kule na rogach."""
    w, h = 190, 420
    parts = [(KL.R(10, 30, w - 10, h), ZLOTO, dict(edge=2, shade=0.2)), (KL.R(30, 50, w - 30, h - 40), (130, 50, 150), dict(edge=2, kind="gladki")),
             (KL.E(20, 30, 20, 20), ZLOTO, dict(edge=2)), (KL.E(w - 20, 30, 20, 20), ZLOTO, dict(edge=2))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def pudlo(rodzaj="voodoo", seed=1111):
    """Pudełko z kartą (arkusz 56 × 70): voodoo (purpura, złoto), geforce (zieleń), geforce6 (naklejka 6 MONTHS)."""
    w, h = 56, 70
    kol = PURPURA if rodzaj == "voodoo" else SZMARAGD
    parts = [(KL.R(0, 0, w, h), kol, dict(edge=2, shade=0.15)), (KL.R(0, h - 12, w, h - 5), ZLOTO if rodzaj == "voodoo" else (200, 240, 120))]
    if rodzaj == "geforce6":
        parts.append((KL.R(4, 30, w - 4, 56), (250, 220, 70), dict(kind="gladki", edge=1)))
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        if rodzaj == "voodoo":
            KL.napis(d, (w / 2, 24), "VOODOO", 11, ZLOTO, waga=900)
        else:
            KL.napis(d, (w / 2, 16), "GEFORCE", 10, (230, 255, 230), waga=900)
            if rodzaj == "geforce6":
                KL.napis(d, (w / 2, 38), "6", 12, (40, 40, 40), waga=900)
                KL.napis(d, (w / 2, 50), "MONTHS", 9, (40, 40, 40), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def polowa_pudla(strona, seed=1113):
    """Połówka pękniętego pudełka VOODOO (L albo P, zygzak pęknięcia pośrodku)."""
    from PIL import Image, ImageChops, ImageDraw
    im = pudlo("voodoo").copy()
    w, h = im.size
    zyg = [(w / 2 + (5 if i % 2 else -5), i * h / 6) for i in range(7)]
    poly = ([(0, 0)] + zyg + [(0, h)]) if strona == "L" else ([(w, 0)] + zyg + [(w, h)])
    maska = Image.new("L", (w, h), 0)
    ImageDraw.Draw(maska).polygon(poly, fill=255)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), maska))
    return im


@KL.klocek
def _front_lady(seed=1115):
    """Front lady stoiska NVIDII (arkusz 260 × 120)."""
    w, h = LADA_W, LADA_H
    parts = [(KL.R(0, 0, w, h), SZMARAGD, dict(edge=2, shade=0.15)), (KL.R(0, 0, w, 10), (200, 240, 120), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 62), "NVIDIA", 36, (236, 250, 236), waga=900))


@KL.klocek
def _baner(seed=1117):
    """Baner stoiska NVIDII na drążku (arkusz 230 × 330)."""
    w, h = 230, 330
    parts = [(KL.R(w / 2 - 5, 100, w / 2 + 5, h), (150, 150, 160), dict(edge=1)), (KL.R(0, 0, w, 120), SZMARAGD, dict(edge=2, shade=0.15)),
             (KL.R(8, 8, w - 8, 112), KL.sh(SZMARAGD, 1.15), dict(kind="gladki"))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 44), "GEFORCE", 30, (240, 255, 240), waga=900)
        KL.napis(d, (w / 2, 84), "THE GPU", 20, (250, 230, 90), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def kartka(napis, seed=1129):
    """Kartka kalendarza (arkusz 150 × 96): czerwony pasek z kółkami, pół roku wielkimi literami."""
    w, h = 150, 96
    parts = [(KL.R(0, 0, w, h), (244, 238, 224), dict(kind="gladki", edge=2)), (KL.R(0, 0, w, 24), (190, 50, 50), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for x in (30, w - 30):
            d.ellipse([x - 5, 7, x + 5, 17], fill=(60, 30, 30, 255))
        sezon, rok = napis.split(" ")
        KL.napis(d, (w / 2, 46), sezon, 20, (50, 50, 60), waga=900)
        KL.napis(d, (w / 2, 74), rok, 24, (190, 50, 50), waga=900)
    return KL.warstwa(im, rys)


def kalendarz(st, t, i, t_flip=None):
    """Kalendarz wisi na dwóch linkach pod kratownicą; kartka i (KARTKI albo napis), t_flip — chwila zerwania
    poprzedniej kartki (odlatuje w dół i blednie)."""
    x, y = KALENDARZ
    h = 96
    for dx in (-45, 45):
        st.line([(x + dx, 190), (x + dx, y + 6)], W.P_DEKO + 0.013, width=1.4, color=(60, 56, 64), alpha=0.8)
    akt = KARTKI[i] if isinstance(i, int) else i
    W.deko(st, "kalendarz", kartka(akt), x, y, h=h, p=W.P_DEKO + 0.014, rot=1.5 * math.sin(t * 0.8))
    poprz = (KARTKI[i - 1] if i > 0 else None) if isinstance(i, int) else KARTKI[-1]
    if t_flip is not None and poprz is not None and t_flip <= t < t_flip + 0.6:
        k = A.okno(t, t_flip, t_flip + 0.6)
        st.put(KL.spr(f"kartka {poprz}", kartka(poprz)), x + 30 * k, y + h / 2 + 160 * k * k, W.P_DEKO + 0.015, h=h,
               anchor=(0.5, 0.5), rot=-30 * k, alpha=1 - k, sy=max(0.2, 1 - 0.6 * k), shadow=(2, 3, 4, 0.4))


@KL.klocek
def berlo(seed=1119):
    """Berło (arkusz 18 × 90): złoty drążek, kula z kamieniem u góry."""
    return KL.sklej(18, 90, [(KL.R(6, 14, 12, 90), ZLOTO, dict(edge=1)), (KL.E(9, 10, 9, 9), (200, 60, 160), dict(edge=2))], seed)


@KL.klocek
def umowa(seed=1121):
    """Umowa zakupu aktywów 3dfx w złotej ramce na nóżce (arkusz 132 × 100) — kwota z komunikatu 15.12.2000 (KARTA §2a)."""
    w, h = 132, 100
    parts = [(KL.R(0, 0, w, h - 8), ZLOTO, dict(edge=2)), (KL.R(6, 6, w - 6, h - 14), (246, 242, 230), dict(kind="gladki", edge=1)),
             (KL.P([(w / 2 - 20, h - 10), (w / 2 + 20, h - 10), (w / 2 + 30, h), (w / 2 - 30, h)]), KL.sh(ZLOTO, 0.8), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        KL.napis(d, (w / 2, 18), "ASSETS", 13, (60, 60, 70), waga=900)
        KL.napis(d, (w / 2, 42), "$70M", 24, (30, 110, 60), waga=900)
        KL.napis(d, (w / 2, 63), "+ STOCK", 13, (30, 110, 60), waga=900)
        d.line([(20, 78), (w - 46, 78)], fill=(120, 120, 130, 220), width=2)
    return KL.warstwa(im, rys)


def front_podium():
    return _front_podium(), {"blat": (0, PODIUM_W, 2)}


def tron():
    return _tron(), {}


def front_lady():
    return _front_lady(), {"blat": (0, LADA_W, 2)}


def baner():
    return _baner(), {}


def _mebel(st, t, nazwa, key, klocek, x, h, rzad, glebia=0.0, k=1.0):
    img, pows = klocek
    W.U.rejestruj_mebel(key, img, pows)
    return K.mebel(st, t, nazwa, key, x, h=h, rzad=rzad, glebia=glebia, k=k)


def scena(st, w, t, stoisko=1.0, drzy=0.0, stolik=False, zielen=0.0):
    """Hala: kotary, kratownica z reflektorami (zielen 0..1 — snopy zmieniają barwę na zieleń NVIDII), podium z tronem
    (drzy — przesunięcie podium w px), stoisko NVIDII (stoisko 0..1 — wyrasta), kotara na przodzie z prawej;
    stolik (dfx_korona)."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", (84, 60, 74), seed=1123))
    for i, x in enumerate(range(-400, 1700, 230)):
        W.deko(st, f"kotara {i}", kotara(seed=1101 + i % 3), x, -40, h=640, p=W.P_SC + 0.001, cien=None)
    W.deko(st, "lambrekin", lambrekin(), 640, 14, w=2100, p=W.P_SC + 0.002)
    st.put(KL.spr("kratownica", kratownica()), 640, 176, W.P_DEKO + 0.01, w=1700, anchor=(0.5, 0.5), shadow=(2, 3, 4, 0.4))
    for i, (x, cel, kol, a) in enumerate(SNOPY):
        a = a * (stoisko if i == 0 else 1.0)
        if a <= 0:
            continue
        kol = tuple(c + (g - c) * zielen for c, g in zip(kol, (0.4, 1.0, 0.55)))
        cx = cel + 18 * math.sin(t * 0.6 + i * 1.7)
        rot = -math.degrees(math.atan2(cx - x, 500))
        st.put(KL.spr("reflektor", reflektor()), x, 192, W.P_DEKO + 0.012, h=40, anchor=(0.5, 0.2), rot=rot, shadow=(1, 2, 3, 0.4))
        st.put(KL.spr("snop", snop()), x, 206, W.P_DEKO + 0.011, h=500, anchor=(0.5, 0.0), mode="add", alpha=a * (0.92 + 0.08 * math.sin(t * 1.3 + i)),
               shadow=None, tint=kol, rot=rot)
        st.put(W.J.glow(), cx, 640, W.P_DEKO + 0.011, w=360, anchor=(0.5, 0.5), sy=0.3, mode="add", alpha=a * 1.4, shadow=None, tint=kol)
    _mebel(st, t, "tron", "t99_tron", tron(), PODIUM_X + drzy, 420, "przy_scianie", glebia=2.0)
    _mebel(st, t, "podium", "t99_podium", front_podium(), PODIUM_X + drzy, PODIUM_H, "przod")
    if stoisko > 0:
        _mebel(st, t, "baner NVIDII", "t99_baner", baner(), 230, 330, "przy_scianie", glebia=1.0, k=stoisko)
        _mebel(st, t, "lada NVIDII", "t99_lada", front_lady(), LADA_X, LADA_H, "przod", k=stoisko)
    if stolik:
        W.mebel(st, t, "stolik", "t99_stolik", KL.stol(300, 180, (150, 120, 90), obrus=PURPURA, seed=1125), STOLIK_X, STOLIK_H, rzad="przod", glebia=1.0)
    st.put(KL.spr("kotara przód", kotara(w=260, h=760, seed=1127)), KOTARA_X, -40, W.P_PRZOD + 0.03, h=760, anchor=(0.0, 0.0), shadow=(4, 0, 8, 0.5))
    W.rampa(st)


def korona(st, szk, przechyl=0.0):
    """Korona VOODOO na głowie lalki (przechyl — stopnie, zsuwa się w stronę twarzy)."""
    gx, gy = szk["punkt_g"](154, 84)
    st.put(W.J.rek("korona"), gx, gy, szk["p"] + 0.004, h=34, anchor=(0.5, 1.0), rot=szk["glowa"].rot + przechyl * szk["flip"], shadow=(1, 2, 3, 0.4))
    return gx, gy


def krol(st, t, x=X_KROL, **kw):
    """Król 3dfx na tronie (patrzy w lewo, na stoisko NVIDII); kw nadpisuje ustawienia lalki."""
    a = dict(flip=-1, przod=30, tyl=14, y=W.y_siedzi("dfx_krol_bez", 312, SIEDZISKO_Y), siedzi=True, mina="radosc")
    a.update(kw)
    return K.lalka(st, t, "dfx_krol", "dfx_krol_bez", x, **a)


def pudla_voodoo(st, t, peka=None):
    for i, fu in enumerate(FU_VOODOO):
        if i == 1 and peka is not None and t >= peka:
            k = A.ruch(A.okno(t, peka, peka + 0.3), 0.0, 0.1)
            x, y = K.uk(st, t).powierzchnia("podium", "blat", fu)
            for s_, strona in ((-1, "L"), (1, "P")):
                W.rzecz(st, t, f"pudło VOODOO połowa {strona}", polowa_pudla(strona), x + s_ * (12 + 8 * k), y, 60, W.P_PRZOD + 0.006,
                        rot=s_ * 16 * k)
        else:
            W.na_meblu(st, t, f"pudło VOODOO {i}", pudlo("voodoo", seed=1111 + i), "podium", fu, 60)


def pudla_geforce(st, t, ile):
    """Pudełka GEFORCE na ladzie: pierwsze bez naklejki, kolejne z naklejką 6 MONTHS, wieże rosną."""
    for i in range(ile):
        sx, pietro = SLOTY[i]
        img = pudlo("geforce" if i == 0 else "geforce6", seed=1111 + 7 * i)
        if pietro == 0:
            W.na_meblu(st, t, f"pudełko GEFORCE {i}", img, "lada NVIDII", (sx - (LADA_X - LADA_W / 2)) / LADA_W, H_PUDLA)
        else:
            W.rzecz(st, t, f"pudełko GEFORCE {i}", img, sx, Y_LADA - H_PUDLA * pietro, H_PUDLA, W.P_PRZOD + 0.006 + 0.0005 * pietro)


def gora_slotu(i):
    sx, pietro = SLOTY[i]
    return sx, Y_LADA - H_PUDLA * (pietro + 1)


def s_dfx_krol(st, w, t, T):
    """PP, panorama w lewo (kamera wchodzi w ruchu): król 3dfx na tronie od pierwszej klatki pozdrawia berłem tłum,
    pudełka VOODOO; na „royalty” unosi berło; na „3dfx” z lewej wyrasta
    stoisko NVIDII, młody Jensen wchodzi z pudełkiem GEFORCE i stawia je na ladzie."""
    t_roy, t_3d, t_vo = sl("dfx_krol", "royalty"), sl("dfx_krol", "x"), sl("dfx_krol", "Voodoo")
    A.kadr(st, t, T, "PS", na=(960, 420), do=(640, 410), typ_do="PP", ruch_="przejazd", od=t_roy + 0.4, przez=1.6, seed=93,
           wejscie=(80, 0, 1.0))
    scena(st, w, t, stoisko=A.ruch(A.okno(t, t_3d - 0.3, t_3d + 0.3), 0.0, 0.05))
    kalendarz(st, t, 0)
    pudla_voodoo(st, t)
    pozdr = A.puls(t, -0.1, 0.35, 0.35, 0.45)  # pozdrawia berłem
    kr = krol(st, t, przod=A.wskazuje(t, t_roy, None, kat=120, kat0=30) + 50 * pozdr + 10 * math.sin(t * 16) * pozdr,
              kiwa=-4 * A.okno(t, t_roy, t_roy + 0.3) - 5 * pozdr)
    if kr is not None:
        korona(st, kr)
        W.w_dloni(st, t, "berło", berlo(), kr, (0.5, 0.6), 80, napis=False)
    # Jensen wchodzi z lewej z pierwszym pudełkiem i stawia je na ladzie
    t_poz = t_vo + 0.1
    cel = gora_slotu(0)
    ch = A.chod(t, (t_3d - 0.5, -150), (t_vo - 0.4, X_JEN), krok=7, pochyl=2)

    def niesie(szk):
        nx, ny = szk["x"] + 30, szk["yy"] - 186
        q = A.gladko(A.okno(t, t_poz - 0.4, t_poz))
        return nx + (cel[0] - nx) * q, ny + (cel[1] - ny) * q

    przod = niesie if t < t_poz else A.siega(cel, t, t_poz - 1, t_poz - 0.99, t_poz + 0.05, t_poz + 0.4, kat0=8, luk=0)
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", flip=1, przod=przod, tyl=8, mina=[(0.0, "neutral"), (t_poz, "radosc")], **ch)
    if t < t_poz:
        W.w_dloni(st, t, "pudełko GEFORCE 0", pudlo("geforce", seed=1111), jen, (0.5, 0.0), H_PUDLA)
    else:
        pudla_geforce(st, t, 1)
    W.swiatlo(st, w, t, dim=0.92, extra=(1.0, 0.92, 1.06))


def s_dfx_wyscig(st, w, t, T):
    """PŚ (kamera wchodzi w ruchu w lewo, jak kończyło się poprzednie ujęcie): od pierwszej klatki Jensen co ~1,3 s wyciąga spod lady kolejne pudełko z naklejką 6 MONTHS i dokłada je na wieżę (stos rośnie);
    na „stumbled” podium 3dfx chwieje się, korona przekrzywia; na „cracked” spóźnione pudełko VOODOO pęka na pół,
    król upuszcza berło."""
    t_sh, t_st, t_cr = sl("dfx_wyscig", "shipped"), sl("dfx_wyscig", "stumbled"), sl("dfx_wyscig", "cracked")
    A.kadr(st, t, T, "PS", na=(620, 430), do=(800, 430), ruch_="panorama", od=t_st - 0.9, przez=1.1, seed=94, wstrzas=[(t_cr, 4.0)],
           wejscie=(70, 0, 0.9))
    drzy = 6 * math.sin(t * 38) * A.okno(t, t_st, t_st + 0.15) * (1 - A.okno(t, t_cr + 0.3, t_cr + 1.0))
    scena(st, w, t, drzy=drzy)
    pudla_voodoo(st, t, peka=t_cr)
    przech = 26 * A.ruch(A.okno(t, t_st, t_st + 0.4), 0.0, 0.12)
    upuszcza = A.gladko(A.okno(t, t_cr, t_cr + 0.25))
    kr = krol(st, t, x=X_KROL + drzy, przod=30 - 16 * upuszcza, mina=[(0.0, "radosc"), (t_st, "zdziwienie"), (t_cr, "zlosc")],
              kiwa=5 * A.okno(t, t_st, t_st + 0.3))
    if kr is not None:
        korona(st, kr, przech)
        if t < t_cr:
            W.w_dloni(st, t, "berło", berlo(), kr, (0.5, 0.6), 80, napis=False)
    if t >= t_cr:  # berło wypada z ręki i ląduje płasko na podium
        k = A.okno(t, t_cr, t_cr + 0.4)
        x = X_KROL - 60 + drzy - 40 * k
        y = 500 + (556 - 500) * k * k
        W.rzecz(st, t, "berło", berlo(), x, y, 80, W.P_PRZOD + 0.007, anchor=(0.5, 0.5), rot=-90 * A.gladko(k))
    # Jensen wyciąga spod lady kolejne pudełka i dokłada na wieże
    t_p = [t_sh + 0.25 + 1.3 * i for i in range(len(SLOTY) - 1)]  # co 1,3 s: kolejne pudełko i kartka kalendarza
    n = sum(1 for tt in t_p if t >= tt)
    ile = min(len(SLOTY), 1 + n)
    kalendarz(st, t, n, t_p[n - 1] if n > 0 else None)
    przod, trzyma = 8, None
    dol = (X_JEN + 36, 572)  # dłoń tuż nad ladą: pudełko wisi pod nią, za frontem lady
    for i, tt in enumerate(t_p):
        if tt - 0.75 <= t < tt + 0.4:
            cel = gora_slotu(i + 1)
            if t < tt - 0.4:
                przod = A.siega(dol, t, tt - 0.75, tt - 0.45, kat0=8, luk=0)
            elif t < tt:
                q = A.gladko(A.okno(t, tt - 0.4, tt))
                przod = (dol[0] + (cel[0] - dol[0]) * q, dol[1] + (cel[1] - dol[1]) * q - 24 * math.sin(math.pi * q))
                trzyma = i + 1
            else:
                przod = A.siega(cel, t, tt - 1, tt - 0.99, tt, tt + 0.35, kat0=8, luk=0)
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", X_JEN, flip=1, przod=przod, tyl=8, mina=[(0.0, "radosc")],
                  kiwa=-4 * A.okno(t, t_st, t_st + 0.3))
    pudla_geforce(st, t, ile)
    if trzyma is not None:
        W.w_dloni(st, t, f"pudełko GEFORCE {trzyma} w dłoni", pudlo("geforce6", seed=1111 + 7 * trzyma), jen, (0.5, 0.0), H_PUDLA)
    W.swiatlo(st, w, t, dim=0.92, extra=(1.0, 0.92, 1.06))


def s_dfx_korona(st, w, t, T):
    """Z: od pierwszej klatki z kalendarza spada kartka FALL '00 (zostaje DEC 2000), a kamera schodzi za nią na stolik
    z umową w ramce ASSETS · $70M + STOCK przed podium, za nim król bez berła; na „bought” korona zsuwa
    mu się z głowy i spada na ramkę umowy (kamera szarpie); na „seventy” snopy zielenieją, zielone światło zalewa
    scenę, król wstaje i znika za kotarą z prawej."""
    t_b, t_70 = sl("dfx_korona", "bought"), sl("dfx_korona", "seventy")
    t_zs, t_sp = t_b - 0.15, t_b + 0.15  # korona zsuwa się, potem spada (0,5 s)
    t_lad = t_sp + 0.5
    A.kadr(st, t, T, "Z", na=(930, 440), ruch_="dojazd", seed=95, wstrzas=[(t_lad, 6.0)], wejscie=(0, -110, 1.1))
    zielen = A.gladko(A.okno(t, t_70, t_70 + 0.6))
    scena(st, w, t, stolik=True, zielen=zielen)
    kalendarz(st, t, "DEC 2000", -0.1)
    pudla_voodoo(st, t, peka=-1.0)
    W.rzecz(st, t, "berło", berlo(), X_KROL - 100, 556, 80, W.P_PRZOD + 0.007, anchor=(0.5, 0.5), rot=-90)
    ramka = W.na_meblu(st, t, "umowa $70M", umowa(), "stolik", 0.45, 100)
    # poza kadrem z lewej: Jensen przy swoim stoisku i wieże pudełek (ciągłość z dfx_wyscig)
    for i, (sx, pietro) in enumerate(SLOTY):  # (bez kontroli „stoi na”: cały czas za lewą krawędzią kadru)
        W.rzecz(st, t, f"pudełko GEFORCE {i}", pudlo("geforce" if i == 0 else "geforce6", seed=1111 + 7 * i), sx, Y_LADA - H_PUDLA * pietro,
                H_PUDLA, W.P_PRZOD + 0.006 + 0.0005 * pietro)
    K.lalka(st, t, "jensen_mlody", "jensen_mlody", X_JEN, flip=1, przod=8, tyl=8, mina=[(0.0, "radosc")], twarz_zakryta=True)  # twarz poza kadrem
    t_wst = t_70 + 0.3
    wst = W.wstaje("dfx_krol_bez", t, t_wst, SIEDZISKO_Y)
    ch = A.chod(t, (t_wst + 0.35, X_KROL), (t_wst + 1.4, 1400), krok=6, pochyl=2)
    kr = krol(st, t, x=ch["x"], hop=ch["hop"], lean=ch["lean"], przod=14, tyl=14, flip=A.zwrot(t, t_wst + 0.1, -1, 1, 0.25),
              mina=[(0.0, "zlosc"), (t_zs + 0.1, "zdziwienie"), (t_70, "zlosc")], kiwa=6 * A.okno(t, t_zs, t_zs + 0.3), **wst)
    cel = ramka(118, 4)  # prawy górny róg ramki
    if t < t_sp:
        if kr is not None:
            korona(st, kr, 26 + 18 * A.gladko(A.okno(t, t_zs, t_sp)))
    else:  # spada łukiem i zawisa przekrzywiona na rogu ramki
        g0 = (X_KROL - 22, 404) if kr is None else kr["punkt_g"](154, 84)
        k = A.okno(t, t_sp, t_lad)
        x = g0[0] + (cel[0] - g0[0]) * k
        y = g0[1] + (cel[1] - g0[1]) * k * k - 46 * math.sin(math.pi * k)
        rot = -44 - 300 * k if k < 1 else -18 + 8 * math.sin((t - t_lad) * 18) * math.exp(-(t - t_lad) * 6)
        st.put(W.J.rek("korona"), x, y, W.P_PRZOD + 0.012, h=34, anchor=(0.5, 1.0) if k >= 1 else (0.5, 0.5), rot=rot, shadow=(1, 2, 3, 0.4))
    if zielen > 0:
        st.put(W.J.glow(), 420, 420, W.P_PRZOD + 0.02, w=1500, anchor=(0.5, 0.5), mode="add", alpha=0.2 * zielen, shadow=None, tint=(0.3, 1.0, 0.5))
    W.swiatlo(st, w, t, dim=0.92 + 0.05 * zielen, extra=(1.0 - 0.14 * zielen, 0.92 + 0.12 * zielen, 1.06 - 0.12 * zielen))
