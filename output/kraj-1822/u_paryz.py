"""Miejsce „paryz”: to samo stoisko z francuskim szyldem i okienko PASSEPORTS (paryz, urzednik)."""
import math

import ruch as M
import rysunki_kraj as D
import rzeczy as RZ
import tlum as T
import u_stoisko as US
import u_szary as SZ
from PIL import ImageDraw
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px, wytnij
from u_stoisko import KX, KY, PAL_X, PAL_Y, S, ZIE
from wspolne import Kamera, arkusz, back, clamp, drga, ease, klad, koniec, krzywa, lerp, mrugniecie, plotno, pr, sh, szum, tor, wej, winieta, wyh, zrob

RY = arkusz()
CIEP = (1.02, 1.0, 0.94)
OKX, OKY, POLKA = 1660, 566, 742  # środek okienka i wysokość półki
MGX = -2
PASZ_X = OKX - 112  # gdzie zatrzymuje się wsunięty paszport


@RY
def szyld_fr():
    w, h = 470, 104
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (52, 70, 120), 11, edge=4, contrast=0.8)
    im = klej(im, kawalek(w, h, pr_(18, 18, w - 18, h - 18), KREM, 12, "gladki", edge=3, contrast=0.9))
    napis(im, "PAYS À VENDRE", w / 2, 54, 46, CZERW)
    return zrob(im, (w / 2, 8), 1.0, kontur=2.8)[0]


@RY
def markiza_fr():
    """Markiza w trzech kolorach. Kotwica: środek dolnej krawędzi falbany."""
    n, s, h = 20, 62, 170
    w = n * s + 20
    im = nowy(w, h)
    for j in range(n):
        x = 10 + j * s
        kol = ((52, 78, 138), (246, 238, 218), (190, 52, 48))[j % 3]
        im = klej(im, kawalek(w, h, [(x, -4), (x + s + 1, -4), (x + s + 1, 128)] + [(x + s / 2 + s / 2 * math.cos(a), 128 + 34 * math.sin(a)) for a in (0.3, 0.8, 1.2, 1.57, 1.94, 2.34, 2.84)] + [(x, 128)], kol, 20 + j, "gladki", edge=3), 0.35)
    return zrob(im, (w / 2, 160), 1.0, kontur=2.6)[0]


@RY
def wiatrak():
    """Wiatrak na wzgórzu (bez śmigieł). Kotwica: oś śmigieł."""
    w, h = 520, 520
    im = kawalek(w, h, krzywa([(4, 516), (60, 420), (180, 350), (340, 350), (460, 420), (516, 516)], 7), (150, 166, 118), 41, edge=5)
    im = klej(im, kawalek(w, h, [(206, 390), (222, 190), (298, 190), (314, 390)], (222, 196, 158), 42, edge=4))
    im = klej(im, kawalek(w, h, [(212, 196), (260, 128), (308, 196)], (150, 84, 64), 43, edge=3))
    for y in (232, 300):
        im = klej(im, kawalek(w, h, pr_(248, y, 272, y + 36), (92, 74, 78), 44 + y, "gladki", edge=2), 0.2)
    return zrob(im, (260, 188), 1.0, kontur=2.4)[0]


@RY
def smigla():
    w = 380
    im = nowy(w, w)
    for k in range(4):
        a = k * math.pi / 2
        o = lambda x, y: (190 + x * math.cos(a) - y * math.sin(a), 190 + x * math.sin(a) + y * math.cos(a))
        im = klej(im, kawalek(w, w, [o(10, -4), o(178, -4), o(178, 4), o(10, 4)], (120, 82, 58), 51 + k, "gladki", edge=1), 0.3)
        im = klej(im, kawalek(w, w, [o(50, 4), o(176, 4), o(176, 40), o(50, 34)], (246, 236, 212), 55 + k, "gladki", edge=3), 0.4)
    im = klej(im, kawalek(w, w, RZ.elipsa_(190, 190, 14, 14), (150, 84, 64), 59, "gladki", edge=2))
    return zrob(im, (190, 190), 1.0, kontur=2.2)[0]


@RY
def worek_f():
    """Worek franków. Kotwica: środek dołu."""
    s = RZ.worek(0)
    im = s.im.copy()
    k = kawalek(200, 200, krzywa([(60, 100), (100, 76), (140, 100), (136, 140), (100, 152), (64, 140)], 6), (238, 226, 196), 66, "gladki", edge=2)
    napis(k, "F", 100, 114, 58, (52, 70, 120))
    b = k.getbbox()
    k = k.crop(b)
    f = s.ppu / 3.0 * 0.92
    k = k.resize((round(k.size[0] * f), round(k.size[1] * f)))
    im.alpha_composite(k, (round(s.ax - k.size[0] / 2), round(s.ay - 52 * s.ppu - k.size[1] / 2)))
    return type(s)(im, s.ppu, s.ax, s.ay)


@RY
def biuro_mur():
    """Fasada urzędu z szerokim okienkiem (wycięte) i tabliczką. Kotwica: środek okienka. Półka osobno."""
    w, h, cx, cy = 1000, 900, 500, 460
    im = kawalek(w, h, pr_(10, 60, w - 10, h - 6), (206, 190, 158), 61, edge=5, contrast=0.8)
    RZ.kr(im, [((20, y), (w - 20, y)) for y in range(130, h - 20, 62)] + [((60 + (y // 62 % 2) * 60 + 120 * j, y), (60 + (y // 62 % 2) * 60 + 120 * j, y + 62)) for y in range(130, h - 80, 62) for j in range(8)], (150, 132, 104), 0.5, 2.4)
    im = klej(im, kawalek(w, h, pr_(0, 40, w, 84), (176, 158, 126), 62, edge=4))
    im = klej(im, kawalek(w, h, pr_(cx - 362, cy - 206, cx + 362, cy + 196), (74, 96, 92), 63, edge=4))
    im = klej(im, kawalek(w, h, pr_(cx - 250, cy - 330, cx + 250, cy - 232), (74, 96, 92), 64, edge=4))
    im = klej(im, kawalek(w, h, pr_(cx - 238, cy - 318, cx + 238, cy - 244), KREM, 65, "gladki", edge=3))
    napis(im, "PASSEPORTS", cx, cy - 280, 58, (52, 70, 120))
    wytnij(im, pr_(cx - 330, cy - 176, cx + 330, cy + 180))
    return zrob(im, (cx, cy), 1.0, kontur=2.8)[0]


@RY
def port():
    """Widok na port w oknie urzędu: niebo i woda. Kotwica: środek."""
    w, h = 270, 260
    im = kawalek(w, h, pr_(4, 4, w - 4, h - 4), (186, 214, 220), 81, "gladki", edge=2)
    im = klej(im, kawalek(w, h, krzywa([(4, 176), (50, 166), (96, 176), (140, 166), (190, 176), (230, 166), (266, 174), (266, 256), (4, 256)], 4), (110, 160, 178), 82, "gladki", edge=3), 0.3)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=0)[0]


@RY
def wnetrze():
    """Wnętrze urzędu za okienkiem: półki z teczkami, po prawej okno na port. Kotwica: środek."""
    w, h = 760, 440
    im = kawalek(w, h, pr_(4, 4, w - 4, h - 4), (122, 104, 90), 71, edge=3)
    for r in range(3):
        y = 34 + 104 * r
        for j in range(8):
            x = 26 + 48 * j
            im = klej(im, kawalek(w, h, pr_(x, y + (j * 7) % 16, x + 40, y + 88), ((170, 132, 92), (140, 110, 96), (186, 156, 110), (112, 124, 116))[(j + r) % 4], 72 + 8 * r + j, "gladki", edge=2), 0.3)
            im = klej(im, kawalek(w, h, pr_(x + 8, y + 34, x + 32, y + 50), KREM, 99 + 8 * r + j, "gladki", edge=1), 0.1)
        im = klej(im, kawalek(w, h, pr_(18, y + 88, 416, y + 98), (84, 62, 50), 130 + r, edge=2))
    im = klej(im, kawalek(w, h, pr_(480, 40, 724, 262), (240, 230, 206), 134, edge=3))
    wytnij(im, pr_(494, 54, 710, 248))
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.4)[0]


@RY
def polka():
    """Półka okienka. Kotwica: środek tylnej krawędzi."""
    w, h = 760, 90
    im = kawalek(w, h, pr_(24, 34, w - 24, 84), (120, 84, 60), 141, edge=3)
    im = klej(im, kawalek(w, h, [(30, 4), (w - 30, 4), (w - 4, 46), (4, 46)], (178, 134, 92), 142, edge=4))
    return zrob(im, (w / 2, 6), 1.0, kontur=2.8)[0]


@RY
def roleta():
    """Drewniana żaluzja okienka. Kotwica: środek dołu."""
    w, h = 690, 380
    im = nowy(w, h)
    for j in range(8):
        im = klej(im, kawalek(w, h, pr_(6, 6 + 46 * j, w - 6, 50 + 46 * j), ((96, 118, 110), (86, 108, 102))[j % 2], 151 + j, edge=3), 0.4)
    im = klej(im, kawalek(w, h, pr_(w / 2 - 90, 140, w / 2 + 90, 206), KREM, 160, "gladki", edge=3))
    napis(im, "FERMÉ", w / 2, 173, 44, CZERW)
    return zrob(im, (w / 2, 374), 1.0, kontur=2.6)[0]


@RY
def paszport(otw=False):
    """Paszport z Poyais; otw: strona, na której zostaje pieczątka. Kotwica: środek."""
    w, h = 190, 236
    if not otw:
        im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (46, 96, 78), 161, edge=4)
        RZ.kr(im, [((20, 20), (w - 20, 20)), ((w - 20, 20), (w - 20, h - 20)), ((w - 20, h - 20), (20, h - 20)), ((20, h - 20), (20, 20))], ZLOTO, 0.9, 3)
        napis(im, "PASSEPORT", w / 2, 58, 26, ZLOTO)
        napis(im, "POYAIS", w / 2, 196, 34, ZLOTO)
        im = klej(im, kawalek(w, h, [(w / 2 + (x * 0.44), 134 + y * 0.44) for x, y in D.PALAC], ZLOTO, 162, "gladki", edge=2), 0.25)
        return zrob(im, (w / 2, h / 2), 1.0, kontur=2.6)[0]
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), (248, 240, 216), 163, "gladki", edge=4)
    napis(im, "POYAIS", w / 2, 40, 34, ATRAMENT)
    RZ.kr(im, [((24, 62 + 15 * j), (w - 24 - 20 * (j % 3 == 2), 62 + 15 * j)) for j in range(11)], (150, 140, 120), 0.7, 2.4)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.6)[0]


@RY
def non():
    """Okrągła czerwona pieczątka NON. Kotwica: środek."""
    from wspolne import Image, Spr
    r = 84
    im = Image.new("RGBA", (px(2 * r), px(2 * r)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k = (196, 38, 34, 236)
    d.ellipse([px(5), px(5), px(2 * r - 5), px(2 * r - 5)], outline=k, width=px(9))
    d.ellipse([px(20), px(20), px(2 * r - 20), px(2 * r - 20)], outline=k, width=px(3))
    napis(im, "NON", r, r + 2, 66, k[:3])
    return Spr(im, px(1000) / 1000, px(r), px(r))


@RY
def stempel():
    """Pieczątka z drewnianą rączką. Kotwica: środek spodu."""
    w, h, cx = 150, 210, 75
    im = kawalek(w, h, krzywa([(cx - 18, 130), (cx - 14, 74), (cx - 28, 38), (cx, 10), (cx + 28, 38), (cx + 14, 74), (cx + 18, 130)], 7), (150, 92, 56), 171, edge=4)
    im = klej(im, kawalek(w, h, pr_(cx - 58, 126, cx + 58, 196), (108, 66, 46), 172, edge=4))
    im = klej(im, kawalek(w, h, pr_(cx - 62, 188, cx + 62, 204), (190, 44, 40), 173, "gladki", edge=2))
    return zrob(im, (cx, 202), 1.0, kontur=2.6)[0]


@RY
def globus(f):
    """Globus na nóżce, f 0–11: obrót. Kotwica: środek kuli."""
    w, h, cx, cy, r = 260, 340, 130, 128, 98
    im = nowy(w, h)
    im = klej(im, kawalek(w, h, krzywa([(60, 332), (80, 306), (118, 296), (120, 236), (140, 236), (142, 296), (180, 306), (200, 332)], 5), (150, 106, 60), 181, edge=3))
    kula = kawalek(w, h, RZ.elipsa_(cx, cy, r, r), (120, 176, 192), 182, "gladki", edge=3)
    lad = nowy(w, h)
    for k, (a0, y, rx, ry) in enumerate(((0, -30, 62, 40), (40, 40, 40, 50), (150, -36, 74, 34), (190, 30, 44, 40), (265, 0, 40, 46), (300, -56, 34, 22))):
        a = math.radians(a0 + 30 * f)
        if math.cos(a) > -0.1:
            x = cx + r * 0.86 * math.sin(a)
            sx = max(0.12, math.cos(a))
            lad = klej(lad, kawalek(w, h, krzywa([(x - rx * sx, cy + y), (x - rx * 0.4 * sx, cy + y - ry), (x + rx * 0.7 * sx, cy + y - ry * 0.8), (x + rx * sx, cy + y + ry * 0.3), (x + rx * 0.2 * sx, cy + y + ry)], 5), (220, 190, 128), 183 + k, "gladki", edge=2), 0.15)
    from wspolne import Image
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).ellipse([px(cx - r + 3), px(cy - r + 3), px(cx + r - 3), px(cy + r - 3)], fill=255)
    pus = Image.new("RGBA", im.size, (0, 0, 0, 0))
    kula.alpha_composite(Image.composite(lad, pus, m))
    RZ.kr(kula, [((cx - r + 6, cy), (cx + r - 6, cy)), ((cx - 82, cy - 50), (cx + 82, cy - 50)), ((cx - 82, cy + 50), (cx + 82, cy + 50))], (70, 116, 134), 0.6, 2)
    im = klej(im, kula)
    ImageDraw.Draw(im).arc([px(cx - r - 12), px(cy - r - 12), px(cx + r + 12), px(cy + r + 12)], -80, 100, fill=(150, 106, 60, 255), width=px(8))
    return zrob(im, (cx, cy), 1.0, kontur=2.6)[0]


@RY
def lancuch():
    """Łańcuch z ogniw, opada w poprzek. Kotwica: środek."""
    from wspolne import Image, Spr
    w, h = 330, 60
    im = Image.new("RGBA", (px(w), px(h)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for j in range(15):
        x = 14 + 21.5 * j
        y = 16 + 22 * math.sin(math.pi * j / 14)
        if j % 2:
            d.ellipse([px(x - 4), px(y - 7), px(x + 4), px(y + 7)], fill=(70, 72, 82, 255), outline=(30, 28, 36, 255), width=px(2))
        else:
            d.ellipse([px(x - 14), px(y - 9), px(x + 14), px(y + 9)], outline=(30, 28, 36, 255), width=px(9))
            d.ellipse([px(x - 12), px(y - 7), px(x + 12), px(y + 7)], outline=(126, 130, 142, 255), width=px(5))
    return Spr(im, px(1000) / 1000, px(w / 2), px(h / 2))


# ---------- paryz ----------
# słowa lektora: So he goes to Paris 0,0–1,1 · sells 1,9 · the same country 2,3–3,0 · again 3,4 · goes well 4,2–4,6 · until 5,0 · customers 5,7 · ask for passports 6,1–6,9
ZDEJ, FLIP, SPRZ, POKAZ, STUK, FALA_, STOP, BIEGNA, ROLETA, WSUWA = 0.16, 0.80, 1.70, 2.36, 3.16, 3.70, 4.96, 5.60, 6.62, 7.50
KOL_P = [("malarz", 0.0), ("paryzanka", 0.0), ("kucharz", 0.0), ("paryzanin", FALA_), ("paryzanka", FALA_ + 0.14), ("malarz", FALA_ + 0.28), ("kucharz", FALA_ + 0.42), ("paryzanin", FALA_ + 0.56)]
TON_P = [None, None, None, None, (1.10, 0.92, 0.78), (1.0, 0.95, 1.05), (1.0, 0.94, 0.98), (1.04, 0.90, 0.88)]
KP = lambda i: 770 + 148 * i
CEL = lambda i: OKX - 420 - 140 * i  # miejsce w kolejce do okienka
NOTX, NOTY = 158, KY + 24


def kam_paryz(t):
    pas = SZ.ZIE - (M.BIODRO - 4) * SZ.OJ[2]
    p0 = M.wprost(M.kadr_za(SZ.kam_wstyd(5.74), (SZ.OJ[1] + 58 * SZ.OJ[2], pas - 214 * SZ.OJ[2]), (NOTX, NOTY - 12), S / SZ.OJ[2]), (600, 556, 0.93))
    x, y, z = M.kam_tor(t, [(0, p0), (0.18, p0), (1.10, (360, 530, 0.98), ease), (POKAZ - 0.1, (380, 530, 1.0)), (POKAZ + 0.16, (190, 470, 1.62), wyh), (STUK + 0.16, (190, 470, 1.68)), (FALA_ + 0.10, (600, 556, 0.93), wyh), (BIEGNA, (610, 556, 0.95)), (ROLETA, (OKX - 180, 600, 1.10), ease), (WSUWA, (OKX - 150, 600, 1.16)), (8.7, (OKX - 40, 640, 1.84), ease)])
    d = 7 * math.exp(-9 * (t - FLIP - 0.3)) * (t > FLIP + 0.3) + 6 * math.exp(-10 * (t - STUK)) * (t > STUK) + 5 * math.exp(-10 * (t - ROLETA - 0.24)) * (t > ROLETA + 0.24)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def ulica_p(can, t, kam):
    """Paryż: kremowe kamienice, wiatrak na wzgórzu, jasny bruk."""
    can.paste(plotno((178, 206, 214), 31), (0, 0))
    for j, (x, y, s) in enumerate(((-300, 180, 1.2), (760, 130, 1.4), (1700, 200, 1.2))):
        klad(can, RZ.mgla(j % 2), x + 26 * math.sin(t * 0.4 + j), y, kam, 0.4, 0, s, s * 0.7)
    klad(can, wiatrak(), 700, 360, kam, 0.42, 0, 1.0, 1.0)
    klad(can, smigla(), 700, 360, kam, 0.42, t * 40, 0.86, 0.86)
    for i, (v, x, s) in enumerate(((1, -620, 1.0), (3, -390, 0.96), (0, -170, 0.92), (2, 70, 1.0), (3, 330, 0.9), (0, 560, 0.94), (1, 760, 1.0), (2, 1000, 0.96), (3, 1240, 0.94), (0, 1460, 1.0), (1, 1680, 1.0), (2, 1930, 1.0), (3, 2170, 0.96))):
        klad(can, RZ.odcien(D.dom(v), ((1.95, 2.2, 1.5), (2.05, 2.1, 1.4), (1.8, 2.2, 1.62))[i % 3]), x, 900, kam, 0.72, 0, s, s)
    for x in (-560, 1320, 3200):
        klad(can, RZ.odcien(RZ.bruk((168, 158, 140)), (1.0, 1.0, 0.98)), x, 868, kam, 1, 0, 1.0, 1)


def okienko(can, t, v, kam, urz, zwin, przod=None):
    """Urząd paszportowy: wnętrze, urzędnik (urz = p dla M.cala albo None), fasada, żaluzja (zwin 0–1), półka. przod(can): rzeczy na półce."""
    # port za oknem w głębi
    klad(can, port(), OKX + 222, OKY - 62, kam, 0.985)
    lan = urz.get("lancuch", 0) if urz else 0
    klad(can, RZ.statek(1), OKX + 222 + 4 * math.sin(t * 1.2) * (1 - min(1, lan)), OKY + 0 + 2 * math.sin(t * 1.7), kam, 0.985, 1.4 * math.sin(t * 1.3), 0.20, 0.20)
    if lan:
        klad(can, lancuch(), OKX + 222, lerp(OKY - 200, OKY - 14, min(1.0, lan)) + 5 * drga(t, urz["lan_t"], 1, 4, 5), kam, 0.99, 0, 0.74, 1.5)
    klad(can, wnetrze(), OKX, OKY + 6, kam, 0.99)
    if urz:
        M.cala(can, t, v, kam, "urzednik", urz["x"], urz["zie"], urz, urz.get("trzyma"))
    klad(can, biuro_mur(), OKX, OKY, kam, 1.0)
    if zwin < 1:
        klad(can, roleta(), OKX, lerp(OKY + 184, OKY - 176, zwin), kam, 1.0, 0, 0.975, lerp(0.96, 0.06, zwin))
    klad(can, polka(), OKX, POLKA, kam, 1.01)
    if przod:
        przod(can)


def paryz(t):
    """Dłoń w białej rękawiczce podnosi się z banknotu na ladzie · odjazd: to samo stoisko, szyld obraca się na PAYS À VENDRE · sprzedaż idzie, MacGregor pokazuje ten sam pałac i stuka go, żeby wisiał prosto ·
    kolejka rośnie · wszyscy nieruchomieją, ktoś drapie się w głowę, cała kolejka biegnie do okienka PASSEPORTS · żaluzja w górę, urzędnik · pierwszy klient wsuwa paszport."""
    kam = kam_paryz(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((178, 206, 214), 31)
    ulica_p(can, t, kam)
    # szyld obraca się: ten sam, tylko po francusku
    fl = pr(t, FLIP, 0.34)
    c = math.cos(math.pi * ease(fl))
    kat = tor(t, [(0, 6), (STUK - 0.02, 6), (STUK, 0, wej), (STUK + 0.42, 0), (STUK + 0.50, 6, wej), (9, 6)]) + drga(t, STUK + 0.50, 4, 5, 6)
    PUSTY = RZ.odcien(D.szyld()[0], (1, 1, 1))
    PUSTY = type(PUSTY)(__import__("wspolne").Image.new("RGBA", (4, 4), (0, 0, 0, 0)), PUSTY.ppu, 0, 0)
    US.stragan(can, t, v, kam, kat=kat, szyld=PUSTY, mark=markiza_fr(), wstrzas=drga(t, FLIP + 0.3, 1.2, 4, 5))
    klad(can, D.szyld()[v] if c > 0 else szyld_fr(), KX, 92, kam, 1.0, 0.8 * math.sin(t * 1.6) + drga(t, FLIP + 0.34, 5, 4, 4), 0.98, 0.98 * max(0.04, abs(c)))
    klad(can, US.kram(), KX, KY, kam, 1)
    # stos na ladzie
    klad(can, SZ.banknot(0), NOTX, NOTY, kam, 1.0, -3, 0.62, 0.46) if t < SPRZ + 0.1 else None
    ile = 0
    for j in range(9):
        a = (SPRZ + 0.34 + 0.5 * j) if j < 2 else FALA_ + 0.2 + 0.13 * (j - 2)
        x, dy = ((400, 0), (480, 0), (560, 0), (440, 74), (520, 74), (330, 0), (480, 146), (370, 74), (560, 146))[j]
        q = T.lot(t, a, 0.3, (760, 540), (x, KY + 36 - dy), 60)
        if q and t < 9:
            klad(can, worek_f(), q[0], q[1], kam, 1.0, 220 * (1 - q[2]), 0.60, 0.60)
            ile += 1
    # okienko urzędu
    zw = ease(pr(t, ROLETA, 0.26))
    urz = dict(x=OKX - 10, zie=ZIE + 10 + 150 * (1 - back(pr(t, ROLETA + 0.12, 0.26), 1.4)), s=0.60, mina="neutral", wz=-1, mrug=mrugniecie(t, 7.3, 8.4), wP=(150, -60), wL=(-150, -60), grot=-3) if t > ROLETA - 0.05 else None

    def wsuwa(c):
        klad(c, globus(0), GX, GY, kam, 1.005, 0, 0.94, 0.94)
        klad(c, stempel(), OKX + 176, POLKA + 26, kam, 1.01, 0, 0.62, 0.62)
        if t > WSUWA:
            q = ease(pr(t, WSUWA, 0.7))
            klad(c, paszport(), lerp(OKX - 300, PASZ_X, q), POLKA + 4, kam, 1.02, 4 * (1 - q), 0.46, 0.38)
    okienko(can, t, v, kam, urz, zw, wsuwa)
    # MacGregor za ladą z boku
    mcg(can, t, v, kam)
    # kolejka
    for i in range(len(KOL_P) - 1, -1, -1):
        kto, od = KOL_P[i]
        if t < od:
            continue
        s = S * (0.98 + 0.03 * (i % 3))
        zie = ZIE + 2 * (i % 2)
        x = KP(i) + 900 * (1 - pr(t, od, 0.44)) * (od > 0)
        bi = BIEGNA + 0.07 * (7 - i)
        n = 7 - i  # ostatni w kolejce jest pierwszy przy okienku
        if t < bi:
            if od > 0 and t < od + 0.44:
                T.idzie(can, t, kam, kto, x, zie, s, -1, 2.6, 0.2 * i, "radosc", "gora", ton=TON_P[i])
                continue
            stop = t > STOP + 0.05 * i
            sk = 0 if stop else 22 * abs(math.sin(t * 8.0 + i))
            T.stoi(can, kam, kto, x, zie - sk, s, -1 if t < BIEGNA - 0.1 + 0.07 * n - 0.06 else 1, "zdziwienie" if stop else "radosc", ("czolo" if i % 3 == 0 else "") if stop else "gora", rot=0 if stop else -3 * math.sin(t * 6 + i), ton=TON_P[i], wz=1)
        else:
            q = pr(t, bi, 1.0)
            xx = lerp(KP(i), CEL(n), q)
            if q < 1:
                T.idzie(can, t, kam, kto, xx, zie, s, 1, 2.7, 0.2 * i, "zdziwienie", "", ton=TON_P[i])
            elif n == 0:  # wsuwa paszport
                k = ease(pr(t, WSUWA - 0.2, 0.3))
                w = ease(pr(t, WSUWA, 0.7))
                p = dict(s=s, wz=1, mina="neutral", lean=5 * k, sq=0.008 * math.sin(t * 3), mrug=mrugniecie(t, 7.2))
                h = (lerp(xx + 130 * s, lerp(OKX - 330, PASZ_X - 46, w), k), lerp(zie - 160, POLKA + 10, k))
                p["P"] = (h,)
                xx2 = xx + 90 * k
                M.cala(can, t, v, kam, kto, xx2, zie, p)
            else:
                T.stoi(can, kam, kto, xx, zie - 6 * abs(math.sin(t * 4 + i)), s, 1, "neutral", "walizka" if i % 2 else "", ton=TON_P[i], wz=1, mrug=mrugniecie(t + 0.3 * i, 7.6))
    winieta(can, (50, 40, 40), 120)
    im = koniec(can, kam)
    return M.smuga(im, kam_paryz(t - 1 / 24), kam) if t > 0.05 else im


def mcg(can, t, v, kam):
    p = dict(s=S, sq=0.008 * math.sin(t * 3), wz=(6, 0), mina="radosc")
    pas = ZIE - (M.BIODRO - 4) * S
    if t < ZDEJ + 0.44:  # dłoń na banknocie, unosi się
        k = ease(pr(t, ZDEJ, 0.36))
        p.update(wP=(lerp(262, 226, k), lerp((NOTY - 14 - pas) / S, -390, k)), lean=6 * (1 - k), mina="neutral" if t < ZDEJ + 0.2 else "radosc", wz=(5, 5))
    elif t < SPRZ:
        p.update(wP=(214, -440 - 20 * math.sin(t * 9)), dP="otwarta", wL=(-150, 10), skok=18 * abs(math.sin(t * 6)), wz=(0.01, 0))
    elif t < POKAZ - 0.1:  # podaje banknot klientowi
        k = ease(pr(t, SPRZ, 0.2))
        p.update(wP=(lerp(214, 270, k), lerp(-440, -120, k)), lean=6 * k)
    elif t < STUK + 0.7:  # wskazuje pałac, stuka w niego
        k = ease(pr(t, POKAZ - 0.1, 0.24))
        z = pr(t, STUK - 0.16, 0.08)
        h = wej(pr(t, STUK - 0.06, 0.06))
        cel = (PAL_X - 74, PAL_Y + 40)
        p["P"] = ((lerp(MGX + 160, cel[0] - 46 * z * (1 - h), k), lerp(pas - 80, cel[1] + 40 * z * (1 - h), k)),)
        p.update(wz=(6, -5) if t < STUK + 0.22 else (0.01, 0), mina="neutral" if t < STUK + 0.2 else "radosc", lean=5 * k, wL=(-140, 20))
    elif t < STOP + 0.1:
        p.update(wP=(210, -440 + 34 * math.sin(t * 18)), wL=(-210, -440 - 34 * math.sin(t * 18)), dP="otwarta", dL="otwarta", skok=30 * abs(math.sin(t * 8.6)))
    else:  # zostaje sam, ręce opadają
        k = ease(pr(t, STOP + 0.1, 0.4))
        a, b = tor(k, [(0, (210, -440)), (0.5, (256, -200)), (1, (132, 24))])
        p.update(wP=(a, b), wL=(-a, b), mina="zdziwienie", grot=6 * k)
    p["mrug"] = p["mina"] == "neutral" and mrugniecie(t, 2.7)

    def cz(c, info):
        T.na_glowie(c, kam, info, S, 206, 0.92, p.get("lean", 0) + p.get("grot", 0) + drga(t, STUK, 3, 4, 5))
        if SPRZ - 0.02 < t < POKAZ - 0.1:
            d = info["rece"]["P"]["dlon"]
            klad(c, SZ.banknot(0), d[0] + 10, d[1] - 14, kam, 1.0, 8, 0.62, 0.62)
    M.cala(can, t, v, kam, "macgregor", MGX, ZIE, p, cz)


def dz_paryz(S_):
    from dzwieki import moneta, papier, pop, skrzyp, stuk, swist
    S_.dodaj(papier(0.18), ZDEJ, 0.16, 160)
    S_.dodaj(swist(0.3, 500, 1800), FLIP, 0.22, 350)
    S_.dodaj(stuk(170, 0.14), FLIP + 0.32, 0.40, 350)
    for a in (SPRZ + 0.6, SPRZ + 1.1, *(FALA_ + 0.46 + 0.13 * j for j in range(7))):
        S_.dodaj(moneta(2300), a, 0.16, 480)
        S_.dodaj(stuk(120, 0.10), a, 0.20, 480)
    S_.dodaj(stuk(300, 0.08), STUK, 0.40, 200)
    S_.dodaj(skrzyp(260, 0.12), STUK + 0.48, 0.20, 240)
    for j in range(12):
        S_.dodaj(stuk(150, 0.06), BIEGNA + 0.05 + 0.085 * j, 0.16, 700 + 70 * j)
    S_.dodaj(skrzyp(180, 0.26), ROLETA, 0.24, 900)
    S_.dodaj(stuk(140, 0.12), ROLETA + 0.26, 0.40, 900)
    S_.dodaj(papier(0.5), WSUWA + 0.1, 0.20, 800)


# ---------- urzednik ----------
# słowa lektora: officials 0,3 · never heard 1,1–1,5 · place 2,6 · So they do 3,0–3,4 · the bank 5,0 · never did 5,3–5,7 · They get 6,1–6,5 · suspicious 6,9
BIERZE, KRECI, LUPA, POROWN, BIERZ_S, NON_, LANC = 0.30, (1.06, 1.72, 2.36), 2.96, 3.60, 5.20, 6.90, 7.44
GX, GY = OKX - 236, POLKA - 118  # globus na półce
PX2, PY2 = OKX + 44, POLKA + 2  # paszport pod pieczątką


def kam_urzednik(t):
    k = kam_paryz(8.66)
    p0 = M.wprost((k.x, k.y, k.z), (OKX, 610, 1.6))
    x, y, z = M.kam_tor(t, [(0, p0), (0.9, (OKX - 60, 610, 1.90), ease), (KRECI[0], (OKX - 84, 606, 1.94)), (LUPA, (OKX - 100, 606, 2.02)), (POROWN + 0.3, (OKX - 20, 604, 1.80), ease), (BIERZ_S, (OKX, 604, 1.84)), (NON_ - 0.10, (OKX + 10, 612, 1.70), ease), (NON_, (OKX + 14, 616, 1.82), wyh), (LANC, (OKX + 40, 606, 1.84)), (LANC + 0.44, (OKX + 60, 604, 1.86)), (8.46, (PX2 + 4, PY2 + 4, 3.1), ease), (9, (PX2 + 4, PY2 + 4, 3.14))])
    d = 13 * math.exp(-9 * (t - NON_)) * (t > NON_) + 6 * math.exp(-9 * (t - LANC - 0.16)) * (t > LANC + 0.16) + 3 * sum(math.exp(-12 * (t - a)) * (t > a) for a in KRECI)
    return Kamera(x, y, z, M.SPOKOJ * d * math.sin(t * 71), M.SPOKOJ * d * math.cos(t * 59))


def obrot_g(t):
    """Faza globusa: trzy pchnięcia, każde wytraca prędkość."""
    f = 0.0
    for j, a in enumerate(KRECI):
        if t > a:
            f += (9 + 3 * j) * (1 - math.exp(-4.2 * (t - a)))
    return int(f) % 12


def urzednik(t):
    """Paszport wsuwa się pod okienkiem, urzędnik bierze go i czyta · kręci globusem raz, drugi, trzeci, za każdym razem mocniej · patrzy na globus, na paszport, znów na globus, na nas ·
    sięga po pieczątkę, bierze zamach · NON · za oknem przed statkiem opada łańcuch · najazd na okrągłą pieczątkę."""
    kam = kam_urzednik(t)
    v = int(t * 8 + 1e-6) % 3
    can = plotno((178, 206, 214), 31)
    ulica_p(can, t + 8.7, kam)
    ux, s = OKX - 10, 0.60
    zie = ZIE + 10
    pas = zie - (M.BIODRO - 4) * s
    w_ = lambda x, y: ((x - ux) / s, (y - pas) / s)
    p = dict(s=s, x=ux, zie=zie, mina="neutral", sq=0.008 * math.sin(t * 3))
    lez = w_(PASZ_X, POLKA + 2)
    czyt = (-60, -186)
    ods = w_(PX2, PY2 + 14 - 92)
    # lewa dłoń: paszport, potem globus; prawa: lupa, potem pieczątka
    g0, g1 = w_(GX + 82, GY - 62), w_(GX + 28, GY - 96)  # popycha globus po wierzchu
    if t < KRECI[0] - 0.16:
        k = ease(pr(t, BIERZE, 0.4))
        a = tor(t, [(0, (-150, -60)), (BIERZE, lez, ease), (BIERZE + 0.36, czyt, ease), (9, czyt)])
        p["wL"], p["wP"] = a, tor(t, [(0, (150, -60)), (BIERZE + 0.2, (150, -60)), (BIERZE + 0.44, (60, -186), ease), (9, (60, -186))])
    else:
        L = tor(t, [(KRECI[0] - 0.16, czyt), *[q for a in KRECI for q in ((a - 0.10, g0, ease), (a + 0.05, g1, wej), (a + 0.26, g0, ease))], (LUPA + 0.2, (-150, -40), ease), (9, (-150, -40))])
        p["wL"] = L
        p["dL"] = "otwarta" if t < LUPA else "piesc"
        st0 = w_(OKX + 176, POLKA - 60)
        p["wP"] = tor(t, [(KRECI[0] - 0.16, (60, -186)), (KRECI[0] + 0.1, (100, -190), ease), (LUPA - 0.1, (100, -190)), (LUPA + 0.16, (120, -150), ease), (POROWN, (120, -150)), (POROWN + 0.3, (126, -196), ease), (BIERZ_S - 0.2, (126, -196)), (BIERZ_S + 0.1, st0, ease), (6.1, st0),
                          (6.44, (206, -470), ease), (NON_ - 0.10, (200, -500)), (NON_, ods, wej), (NON_ + 0.24, ods), (NON_ + 0.44, (150, -220), ease), (NON_ + 0.74, st0, ease), (9, st0)])
    p["wz"] = (-4, 6) if t < KRECI[0] - 0.1 else (-7, 3) if t < POROWN else (0, 7) if t < POROWN + 0.5 else (-7, 3) if t < POROWN + 0.95 else (0, 7) if t < POROWN + 1.3 else (0.01, 0) if t < BIERZ_S else (6, 4) if t < 6.2 else (0, 7) if t < NON_ + 0.3 else (0.01, 0)
    p["mina"] = "zdziwienie" if KRECI[2] + 0.2 < t < LUPA + 0.5 else "neutral" if t < POROWN + 1.3 else "smutek"  # „smutek” ma ściągnięte brwi i usta w dół: podejrzliwy
    p["lean"] = tor(t, [(0, 0), (KRECI[0], -5, ease), (LUPA, -8, ease), (POROWN, -8), (POROWN + 0.3, 0, ease), (6.3, 0), (6.6, -5, ease), (NON_ - 0.1, -6), (NON_, 7, wej), (NON_ + 0.4, 0, ease), (9, 0)])
    p["grot"] = tor(t, [(0, 0), (BIERZE + 0.4, 7, ease), (KRECI[0], -4, ease), (LUPA + 0.2, -9, ease), (POROWN + 0.4, 5, ease), (POROWN + 0.95, -5, ease), (POROWN + 1.35, 0, ease), (6.2, 3), (9, 0)])
    p["mrug"] = p["mina"] != "zdziwienie" and mrugniecie(t, 0.7, 3.62, 4.7, 5.6, 8.0)
    p["lancuch"], p["lan_t"] = (wej(pr(t, LANC, 0.16)) if t > LANC else 0), LANC + 0.16
    pas_w = BIERZE + 0.02 < t < POROWN + 1.4  # paszport w dłoniach

    def trzyma(c, info):
        d, l = info["rece"]["P"]["dlon"], info["rece"]["L"]["dlon"]
        if t > BIERZE and t < KRECI[0] - 0.1:
            q = ease(pr(t, BIERZE, 0.4))
            klad(c, paszport(), lerp(l[0], (l[0] + d[0]) / 2, q), lerp(l[1], (l[1] + d[1]) / 2 - 4, q), kam, 1.0, 0, 0.46, 0.46)
        elif KRECI[0] - 0.1 <= t < BIERZ_S - 0.2:  # w prawej dłoni
            klad(c, paszport(t > POROWN + 0.12), d[0] - 34, d[1] - 20, kam, 1.0, 6, 0.46 * max(0.08, abs(1 - 2 * ease(pr(t, POROWN, 0.24)))), 0.46)
    p["trzyma"] = trzyma

    def przod(c):
        if t < BIERZE + 0.02:
            klad(c, paszport(), PASZ_X, POLKA + 4, kam, 1.02, 0, 0.46, 0.38)
        klad(c, globus(obrot_g(t)), GX, GY, kam, 1.005, sum(drga(t, a, 4, 4, 5) for a in KRECI if t > a), 0.94, 0.94)
        if t >= BIERZ_S - 0.2:
            klad(c, paszport(True), PX2, PY2, kam, 1.02, -4, 0.62, 0.56 * (1 - 0.05 * drga(t, NON_, 1, 6, 8)))
        if t >= NON_:
            klad(c, non(), PX2 + 2, PY2 + 12, kam, 1.02, -14, 0.46, 0.42)
        if t < BIERZ_S + 0.1:
            klad(c, stempel(), OKX + 176, POLKA + 26, kam, 1.01, 0, 0.62, 0.62)
    okienko(can, t, v, kam, p, 1, przod)
    for i in (5, 6):  # reszta kolejki, ci sami co w poprzednim ujęciu
        T.stoi(can, kam, KOL_P[i][0], CEL(7 - i), ZIE + 2 * (i % 2), S * (0.98 + 0.03 * (i % 3)), 1, "zdziwienie" if t > NON_ else "neutral", "walizka" if i % 2 else "", ton=TON_P[i], wz=1)
    k = 1 - ease(pr(t, 0.16, 0.4))
    ks = S * (0.98 + 0.03 * (7 % 3))
    kx = CEL(0) + 90 * k - 10 * (1 - k)
    M.cala(can, t, v, kam, KOL_P[7][0], kx, ZIE + 2, dict(s=ks, wz=1, mina="zdziwienie" if t > NON_ else "neutral", lean=5 * k, sq=0.008 * math.sin((t + 8.7) * 3), mrug=mrugniecie(t, 1.6, 4.2), P=((lerp(kx + 130 * ks, PASZ_X - 46, k), lerp(ZIE - 160, POLKA + 10, k)),)))
    if BIERZ_S + 0.1 <= t:  # dłoń z pieczątką przed szybą okienka
        reka_s(can, t, v, kam, p, s)
    winieta(can, (50, 40, 40), 140)
    im = koniec(can, kam)
    return M.smuga(im, kam_urzednik(t - 1 / 24), kam) if t > 0.05 else im


def reka_s(can, t, v, kam, p, s):
    """Pieczątka i trzymająca ją prawa ręka rysowane nad półką (reszta urzędnika jest za nią)."""
    cel = (p["x"] + p["wP"][0] * s, p["zie"] - (M.BIODRO - 4) * s + p["wP"][1] * s)
    odl = t > NON_ + 0.80  # odstawiona na półkę
    a = (OKX + 176, POLKA + 26) if odl else (cel[0], cel[1] + 92)
    klad(can, stempel(), *a, kam, 1.01, tor(t, [(BIERZ_S, 0), (6.2, 0), (6.5, -14, ease), (NON_ - 0.08, -14), (NON_, 0, wej), (9, 0)]), 0.62, 0.62)
    M.reka_nad(can, v, kam, "urzednik", p["x"], p["zie"], p)


def dz_urzednik(S_):
    from dzwieki import papier, skrzyp, stuk, swist, szum as sz
    S_.dodaj(papier(0.3), BIERZE, 0.22, 380)
    for i, a in enumerate(KRECI):
        S_.dodaj(stuk(240, 0.07), a, 0.26, 260)
        S_.dodaj(sz(0.6, 300, 1600, lambda u: (1 - u) ** 1.5), a + 0.02, 0.10 + 0.03 * i, 260)
    S_.dodaj(papier(0.2), POROWN + 0.2, 0.18, 460)
    S_.dodaj(stuk(200, 0.08), BIERZ_S + 0.1, 0.22, 520)
    S_.dodaj(swist(0.18, 400, 1400), NON_ - 0.18, 0.20, 440)
    S_.dodaj(stuk(80, 0.30), NON_, 0.80, 440)
    for j in range(5):
        S_.dodaj(stuk(620 + 60 * (j % 2), 0.05), LANC + 0.03 * j, 0.20, 640)
    S_.dodaj(stuk(130, 0.2), LANC + 0.16, 0.40, 640)


UJECIA = {"paryz": (paryz, dz_paryz), "urzednik": (urzednik, dz_urzednik)}
