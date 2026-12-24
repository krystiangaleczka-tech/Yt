"""Rekwizyty filmu o Jobsie i Gatesie (klocki) i czerwony telefon z dwóch papierowych kubków i nitki.

Kubek trzyma się przy ustach (mówi) albo przy uchu (słucha); kubek_w_dloni zwraca punkt, z którego wychodzi nitka, a nitka()
rysuje ją między dwoma punktami: luźną (zwis), napiętą i drgającą. Bez logo Apple, Microsoft i Windows: nazwy własnym krojem.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "miejsca"))
import wspolne as W  # noqa: E402
from wspolne import A, KL  # noqa: E402

R, P, E, L = KL.R, KL.P, KL.E, KL.L
GL = dict(kind="gladki", edge=1)
NITKA = (206, 44, 40)
BEZ = (222, 206, 176)
KREM = (246, 238, 220)
TUSZ = (44, 34, 32)


# ---------- telefon ----------

@KL.klocek
def kubek(h=84, kolor=NITKA, seed=401):
    """Papierowy kubek telefonu (arkusz 0,8h × h): otwór u góry, dno z nitką na dole."""
    w = int(h * 0.8)
    return KL.sklej(w, h, [(P([(1, 5), (w - 1, 5), (w * 0.83, h - 1), (w * 0.17, h - 1)]), kolor, dict(edge=1, shade=0.22)),
                           (P([(w * 0.06, h * 0.3), (w * 0.94, h * 0.3), (w * 0.9, h * 0.46), (w * 0.1, h * 0.46)]), (250, 236, 214), dict(kind="gladki", cien=0.2)),
                           (E(w / 2, 6, w / 2 - 1, 5), KL.sh(kolor, 0.5), dict(kind="gladki")),
                           (R(0, 0, w, 5), KL.sh(kolor, 1.2), dict(kind="gladki", cien=0.2))], seed)


MIEJSCA_KUBKA = {"usta": (216, 160), "ucho": (90, 134), "nisko": (222, 330), "przed": (252, 250)}


def cel_kubka(gdzie="usta"):
    """Cel dłoni trzymającej kubek: przy ustach (ręka przednia), przy uchu (ręka tylna), nisko, przed sobą."""
    return lambda szk: szk["punkt"](*MIEJSCA_KUBKA[gdzie])


def kubek_w_dloni(st, t, nazwa, szk, gdzie="usta", reka=None, h=30, rot=None, z=None):
    """Kubek w dłoni lalki. Zwraca punkt dna (stąd wychodzi nitka) i plan."""
    if szk is None:
        return None
    reka = reka or ("tyl" if gdzie == "ucho" else "przod")
    f = 1 if szk["flip"] >= 0 else -1
    if rot is None:
        rot = {"usta": -80, "ucho": 84, "nisko": 8, "przed": 0}[gdzie] * f
    x, y = szk[reka]["dlon"]
    u = W.K.uk(st, t)
    u.put(nazwa, KL.spr("kubek", kubek()), x, y, szk["p"] + 0.001, "rzecz", h=h, anchor=(0.5, 0.5), rot=rot,
          z=(0.045 if gdzie != "ucho" else 0.03) if z is None else z, shadow=(2, 3, 3, 0.35))
    a = math.radians(rot)
    return (x - math.sin(a) * h * 0.5, y + math.cos(a) * h * 0.5), szk["p"]


def kubek_stoi(st, t, nazwa, x, y, p, h=30, rot=0.0, **kw):
    """Kubek stoi dnem do góry albo leży (x, y — środek)."""
    W.K.uk(st, t).put(nazwa, KL.spr("kubek", kubek()), x, y, p, "rzecz", h=h, anchor=(0.5, 0.5), rot=rot, shadow=(2, 3, 3, 0.35), **kw)
    a = math.radians(rot)
    return x - math.sin(a) * h * 0.5, y + math.cos(a) * h * 0.5


def nitka(st, a, b, p, zwis=60.0, drg=0.0, t=0.0, gr=3.0, fala=None, z=0.2, alpha=1.0, n=30, do=1.0):
    """Czerwona nitka od a do b: zwis w px (0 — napięta), drg — siła drgania w px, fala — położenie biegnącego drgania 0..1
    (None — drga cała), do — rysowana część (0..1)."""
    pts = []
    for i in range(int(n * do) + 1):
        k = i / n
        x = a[0] + (b[0] - a[0]) * k
        y = a[1] + (b[1] - a[1]) * k + 4 * zwis * k * (1 - k)
        if drg:
            w = math.sin(math.pi * k) if fala is None else math.exp(-((k - fala) / 0.09) ** 2)
            y += drg * w * math.sin(t * 58 + (0 if fala is None else k * 60))
        pts.append((x, y))
    if len(pts) < 2:
        return pts
    st.line([(x + 1.5, y + 3) for x, y in pts], p, width=gr + 0.6, color=(40, 14, 14), alpha=0.35 * alpha, z=z - 0.002)
    st.line(pts, p, width=gr, color=NITKA, alpha=alpha, z=z)
    st.line([(x, y - gr * 0.25) for x, y in pts], p, width=gr * 0.35, color=(246, 128, 112), alpha=0.8 * alpha, z=z + 0.001)
    return pts


def nitka_pts(st, pts, p, gr=3.0, z=0.2, alpha=1.0):
    """Nitka po dowolnych punktach (plątanina, zwój, ślad w trawie)."""
    st.line([(x + 1.5, y + 3) for x, y in pts], p, width=gr + 0.6, color=(40, 14, 14), alpha=0.35 * alpha, z=z - 0.002)
    st.line(pts, p, width=gr, color=NITKA, alpha=alpha, z=z)
    st.line([(x, y - gr * 0.25) for x, y in pts], p, width=gr * 0.35, color=(246, 128, 112), alpha=0.8 * alpha, z=z + 0.001)


# ---------- komputery i nośniki ----------

@KL.klocek
def mac(ekran="ciemny", h=220, kolor=BEZ, seed=411):
    """Mały beżowy komputer z ekranem w obudowie (arkusz 170 × 220, bez logo). ekran: ciemny | jasny | okna | swieci."""
    w = 170
    tlo = {"ciemny": (52, 60, 62), "jasny": (214, 222, 216), "okna": (206, 216, 212), "swieci": (255, 244, 206)}[ekran]
    parts = [(P([(8, 0), (w - 8, 0), (w, 10), (w - 2, 196), (2, 196), (0, 10)]), kolor, dict(edge=2, shade=0.14)),
             (P([(20, 16), (w - 20, 16), (w - 16, 122), (16, 122)]), KL.sh(kolor, 0.82), dict(kind="gladki", edge=1)),
             (R(29, 25, w - 29, 113), tlo, dict(kind="gladki", rough=0.7)),
             (R(88, 146, w - 22, 153), (60, 52, 46), dict(kind="gladki", rough=0.6)),
             (R(22, 142, 40, 148), KL.sh(kolor, 0.7), dict(kind="gladki", rough=0.6)),
             (P([(12, 194), (w - 12, 194), (w - 18, h), (18, h)]), KL.sh(kolor, 0.88), dict(edge=1, shade=0.2))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        if ekran == "okna":
            for x0, y0, x1, y1 in ((36, 32, 92, 74), (74, 56, 134, 106)):
                d.rectangle([x0, y0, x1, y1], fill=(250, 250, 246, 255), outline=TUSZ, width=2)
                d.rectangle([x0, y0, x1, y0 + 8], fill=TUSZ)
            for y in (36, 54):
                d.rectangle([118, y, 130, y + 11], outline=TUSZ, width=2)
        elif ekran == "jasny":
            d.line([(44, 50), (100, 50)], fill=TUSZ, width=3)
            d.line([(44, 64), (120, 64)], fill=TUSZ, width=3)
            d.line([(44, 78), (86, 78)], fill=TUSZ, width=3)
        elif ekran == "ciemny":
            d.polygon([(34, 30), (76, 30), (40, 104), (34, 104)], fill=(255, 255, 255, 26))
    return KL.warstwa(im, rys)


@KL.klocek
def dyskietka(b=90, kolor=(58, 66, 80), napis="", seed=413):
    """Dyskietka (b × b): zasuwka u góry, etykieta na dole."""
    im = KL.sklej(b, b, [(P([(0, 0), (b - 9, 0), (b, 9), (b, b), (0, b)]), kolor, dict(edge=1, shade=0.12)),
                         (R(b * 0.24, 0, b * 0.72, b * 0.34), (184, 188, 194), dict(kind="gladki", edge=1)),
                         (R(b * 0.54, b * 0.05, b * 0.64, b * 0.27), KL.sh(kolor, 0.6), dict(kind="gladki", cien=0.2)),
                         (R(b * 0.13, b * 0.48, b * 0.87, b * 0.97), KREM, dict(kind="gladki", edge=1))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (b / 2, b * 0.71), napis, b * 0.2, TUSZ, waga=900)) if napis else im


@KL.klocek
def kostka(b=130, wstazka=False, swieci=False, klapka=False, seed=417):
    """Czarna kostka: cała maszyna zamknięta w jednym pudełku (arkusz 1,3b × 1,24b, przód z lewej). Bez logo."""
    w, h, s, g = int(b * 1.3), int(b * 1.24), b * 0.28, b * 0.22
    cz = (44, 44, 50)
    parts = [(P([(b, g), (b + s, 0), (b + s, b), (b, b + g)]), KL.sh(cz, 0.62), dict(edge=1)),
             (P([(0, g), (s, 0), (b + s, 0), (b, g)]), KL.sh(cz, 1.55), dict(edge=1)),
             (R(0, g, b, b + g), cz, dict(edge=2, shade=0.16)),
             (R(b * 0.12, g + b * 0.18, b * 0.88, g + b * 0.225), (255, 226, 150) if swieci else (18, 18, 20), dict(kind="gladki", cien=0.15))]
    if klapka:  # klapka otwarta: w środku pusto
        parts += [(R(b * 0.18, g + b * 0.34, b * 0.82, g + b * 0.86), (14, 13, 15), dict(kind="gladki")),
                  (P([(b * 0.18, g + b * 0.34), (-1, g + b * 0.42), (-1, g + b * 0.94), (b * 0.18, g + b * 0.86)]), KL.sh(cz, 1.3), dict(edge=1))]
    if wstazka:
        parts += [(R(b * 0.42, g, b * 0.56, b + g), NITKA, dict(kind="gladki", edge=1, cien=0.3)),
                  (P([(b * 0.42, g), (b * 0.42 + s, 0), (b * 0.56 + s, 0), (b * 0.56, g)]), KL.sh(NITKA, 1.15), dict(kind="gladki", cien=0.2)),
                  (P([(b * 0.49, g + 4), (b * 0.24, g - 12), (b * 0.2, g + 16)]), NITKA, dict(edge=1)),
                  (P([(b * 0.49, g + 4), (b * 0.76, g - 12), (b * 0.78, g + 16)]), NITKA, dict(edge=1))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def okno_ui(w=240, h=180, kafle=(2, 2), kolor=(104, 150, 168), napis="", peka=False, seed=419):
    """Papierowe okno programu: pasek tytułu, kwadraciki, w środku mniejsze okna (kafle: kolumny, wiersze)."""
    parts = [(R(0, 0, w, h), (246, 242, 230), dict(edge=2, shade=0.08)), (R(0, 0, w, h * 0.13), kolor, dict(kind="gladki", edge=1)),
             (R(6, h * 0.03, 6 + h * 0.07, h * 0.1), KREM, dict(kind="gladki", cien=0.2)), (R(w - 6 - h * 0.07, h * 0.03, w - 6, h * 0.1), KREM, dict(kind="gladki", cien=0.2))]
    kol = ((226, 142, 92), (70, 128, 122), (232, 190, 96), (150, 96, 120), (108, 140, 86), (92, 110, 160))
    nx, ny = kafle
    gw, gh = (w - 16) / max(1, nx), (h * 0.84 - 8) / max(1, ny)
    for i in range(nx):
        for j in range(ny):
            x, y = 8 + i * gw, h * 0.15 + 4 + j * gh
            parts += [(R(x + 4, y + 4, x + gw - 4, y + gh - 4), kol[(i + 2 * j) % 6], dict(edge=1, shade=0.1)),
                      (R(x + 4, y + 4, x + gw - 4, y + 4 + gh * 0.16), KL.sh(kol[(i + 2 * j) % 6], 0.6), dict(kind="gladki", cien=0.15))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h * 0.068), napis, h * 0.085, KREM, waga=900)) if napis else im


@KL.klocek
def ikona(rodzaj="kosz", b=54, seed=421):
    """Mały obrazek z ekranu: kosz | teczka | dysk | kartka."""
    k = {"kosz": [(P([(10, 14), (44, 14), (40, 52), (14, 52)]), (150, 158, 160), dict(edge=1)), (R(8, 7, 46, 14), (120, 128, 132), dict(edge=1))],
         "teczka": [(P([(4, 12), (22, 12), (27, 18), (50, 18), (50, 48), (4, 48)]), (226, 182, 84), dict(edge=1))],
         "dysk": [(R(5, 5, 49, 49), (72, 88, 110), dict(edge=1)), (R(14, 28, 40, 49), KREM, dict(kind="gladki"))],
         "kartka": [(P([(10, 3), (36, 3), (46, 14), (46, 51), (10, 51)]), KREM, dict(edge=1)), (R(16, 20, 38, 24), (120, 110, 100)), (R(16, 31, 34, 35), (120, 110, 100))]}
    return KL.sklej(b, b, k[rodzaj], seed)


@KL.klocek
def pudelko(napis="WINDOWS", w=170, h=130, kolor=(70, 128, 122), dodatek="", seed=423):
    """Pudełko z programem: karton z nazwą własnym krojem."""
    im = KL.sklej(w, h, [(R(0, 0, w, h), kolor, dict(edge=2, shade=0.16)), (R(0, 0, w, h * 0.14), KL.sh(kolor, 1.3), dict(kind="gladki", edge=1)),
                         (R(w * 0.07, h * 0.26, w * 0.93, h * 0.8), KREM, dict(kind="gladki", edge=1))], seed)
    ln = napis.split("\n")
    sz = min(h * 0.44 / len(ln), 1.45 * w * 0.8 / max(len(x) for x in ln))

    def rys(d):
        for i, x in enumerate(ln):
            KL.napis(d, (w / 2, h * 0.53 + (i - (len(ln) - 1) / 2) * sz * 1.12), x, sz, TUSZ, waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def telewizor(w=170, h=128, ekran=(118, 140, 146), seed=427):
    """Telewizor z lat 70. w drewnianej obudowie, z anteną (arkusz w × h + 46)."""
    y = 46
    return KL.sklej(w, h + y, [(L([(w * 0.5, y + 4), (w * 0.24, 4)], 5), (150, 152, 158)), (L([(w * 0.5, y + 4), (w * 0.78, 8)], 5), (150, 152, 158)),
                               (R(0, y, w, y + h - 12), (138, 86, 50), dict(edge=2, shade=0.2)), (R(10, y + 10, w * 0.74, y + h - 24), (58, 44, 38), dict(kind="gladki")),
                               (P([(18, y + 18), (w * 0.7, y + 16), (w * 0.71, y + h - 32), (17, y + h - 31)]), ekran, dict(kind="gladki", edge=1)),
                               (E(w * 0.87, y + 28, 11, 11), (214, 200, 170), dict(edge=1)), (E(w * 0.87, y + 58, 11, 11), (214, 200, 170), dict(edge=1)),
                               (R(16, y + h - 13, 34, y + h), (70, 46, 34)), (R(w - 34, y + h - 13, w - 16, y + h), (70, 46, 34))], seed)


# ---------- papiery ----------

@KL.klocek
def kartka(w=90, h=116, txt="", kolor=KREM, linie=6, rozmiar=None, tusz=TUSZ, seed=431):
    """Kartka papieru: napis (kilka wierszy) albo linie pisma."""
    im = KL.sklej(w, h, [(R(0, 0, w, h), kolor, dict(kind="gladki", edge=1, contrast=0.5))], seed)

    def rys(d):
        if txt:
            ln = txt.split("\n")
            sz = rozmiar or min(h * 0.8 / len(ln) / 1.15, 1.5 * w * 0.86 / max(len(x) for x in ln))
            for i, x in enumerate(ln):
                KL.napis(d, (w / 2, h / 2 + (i - (len(ln) - 1) / 2) * sz * 1.15), x, sz, tusz, waga=900)
        else:
            for i in range(linie):
                y = h * (0.16 + 0.7 * i / max(1, linie - 1))
                d.line([(w * 0.14, y), (w * (0.86 - 0.2 * ((i * 7) % 3) / 2), y)], fill=(110, 104, 110, 210), width=max(2, int(h / 52)))
    return KL.warstwa(im, rys)


@KL.klocek
def koperta(w=190, h=120, napis="FROM BILL", seed=433):
    """Kremowa koperta z listem Gatesa; napis na przodzie (pusty napis: tył z klapką)."""
    parts = [(R(0, 0, w, h), (244, 234, 210), dict(kind="gladki", edge=2, contrast=0.5))]
    if napis:
        parts.append((R(w * 0.82, h * 0.1, w * 0.94, h * 0.32), (70, 128, 122), dict(kind="gladki", edge=1)))
    else:
        parts.append((P([(2, 2), (w / 2, h * 0.58), (w - 2, 2)]), (228, 214, 186), dict(kind="gladki", edge=1)))
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w * 0.46, h * 0.56), napis, h * 0.23, (60, 50, 56), waga=700)) if napis else im


@KL.klocek
def gazeta(w=150, h=190, naglowek="WINDOWS!", seed=437):
    im = KL.sklej(w, h, [(R(0, 0, w, h), (232, 224, 204), dict(kind="gladki", edge=1)), (R(w * 0.1, h * 0.27, w * 0.9, h * 0.6), (104, 150, 168), dict(kind="gladki", edge=1)),
                         (R(w * 0.18, h * 0.32, w * 0.48, h * 0.55), KREM, dict(kind="gladki")), (R(w * 0.54, h * 0.32, w * 0.82, h * 0.55), KREM, dict(kind="gladki"))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h * 0.14), naglowek, w * 0.155, TUSZ, waga=900)
        for i in range(6):
            y = h * (0.66 + 0.05 * i)
            d.line([(w * 0.1, y), (w * 0.46, y)], fill=(90, 84, 80, 200), width=2)
            d.line([(w * 0.54, y), (w * 0.9, y)], fill=(90, 84, 80, 200), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def kula_papieru(d=44, kolor=(226, 218, 198), seed=439):
    return KL.sklej(d, d, [(P([(4, 12), (16, 2), (32, 4), (42, 16), (40, 34), (26, 42), (8, 36)]), kolor, dict(edge=2, contrast=1.3, shade=0.3))], seed)


@KL.klocek
def tabliczka(txt="WINS", w=None, h=54, kolor=KREM, tusz=TUSZ, seed=443):
    """Kartonowa tabliczka z napisem (wiersze oddziela \\n)."""
    ln = txt.split("\n")
    f = KL.font(h * 0.62 / len(ln), 900)
    w = int(w or max(f.getlength(x) for x in ln) + h * 0.7)
    im = KL.sklej(w, h, [(R(0, 0, w, h), kolor, dict(edge=2, kind="gladki", shade=0.1))], seed)

    def rys(d):
        for i, x in enumerate(ln):
            KL.napis(d, (w / 2, h / 2 + (i - (len(ln) - 1) / 2) * h * 0.72 / len(ln)), x, h * 0.62 / len(ln), tusz, waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def dymek(w=300, h=190, ogon="dol_lewo", seed=447):
    """Dymek mowy z papieru: pusty; ogon: dol_lewo | dol_prawo."""
    x = w * (0.24 if ogon == "dol_lewo" else 0.76)
    xo = w * (0.1 if ogon == "dol_lewo" else 0.9)
    return KL.sklej(w, h, [(KL.M(P([(16, 6), (w - 16, 2), (w - 3, 22), (w - 6, h * 0.76), (w - 24, h * 0.83), (20, h * 0.84), (4, h * 0.72), (3, 22)]),
                                 P([(x - 18, h * 0.8), (x + 20, h * 0.8), (xo, h - 2)])), (250, 246, 234), dict(kind="gladki", edge=2))], seed)


# ---------- rzeczy ----------

@KL.klocek
def maska_w(w=110, h=44, seed=449):
    """Zdjęta maska włamywacza."""
    return KL.sklej(w, h, [(P([(2, 10), (34, 3), (w - 34, 3), (w - 2, 10), (w - 12, h - 6), (w * 0.62, h - 4), (w / 2, h * 0.62), (w * 0.38, h - 4), (12, h - 6)]), (40, 38, 42), dict(edge=2)),
                           (E(w * 0.3, h * 0.46, 13, 9), (206, 188, 160), dict(kind="gladki")), (E(w * 0.7, h * 0.46, 13, 9), (206, 188, 160), dict(kind="gladki"))], seed)


@KL.klocek
def flaga_piracka(w=250, h=170, seed=451):
    """Czarna flaga z czaszką i czerwoną opaską na oku (własny rysunek)."""
    c = (240, 234, 218)
    cx, cy = w / 2, h * 0.43
    return KL.sklej(w, h, [(P([(0, 6), (w * 0.34, 0), (w * 0.68, 8), (w, 2), (w - 3, h - 8), (w * 0.62, h - 2), (w * 0.3, h - 9), (4, h - 1)]), (38, 36, 42), dict(edge=2, shade=0.2)),
                           (L([(cx - 62, cy + 58), (cx + 62, cy + 30)], 11), c), (L([(cx - 62, cy + 30), (cx + 62, cy + 58)], 11), c),
                           (E(cx, cy, 38, 36), c, dict(edge=1)), (R(cx - 20, cy + 22, cx + 20, cy + 46), c, dict(edge=1)),
                           (E(cx - 15, cy + 2, 10, 11), (38, 36, 42)), (P([(cx + 3, cy - 10), (cx + 28, cy - 12), (cx + 26, cy + 12), (cx + 7, cy + 12)]), NITKA, dict(edge=1)),
                           (L([(cx - 36, cy - 20), (cx + 8, cy - 8)], 4), NITKA), (P([(cx, cy + 12), (cx - 5, cy + 22), (cx + 5, cy + 22)]), (38, 36, 42)),
                           (L([(cx - 7, cy + 28), (cx - 7, cy + 45)], 3), (38, 36, 42)), (L([(cx + 7, cy + 28), (cx + 7, cy + 45)], 3), (38, 36, 42))], seed)


@KL.klocek
def mikrofon(h=70, kolor=(60, 60, 66), kostka_=(206, 44, 40), seed=453):
    """Mikrofon reporterski (arkusz 30 × h): gąbka u góry, kostka z barwą stacji."""
    return KL.sklej(30, h, [(R(11, 22, 19, h), KL.sh(kolor, 0.8), dict(edge=1)), (R(4, 26, 26, 42), kostka_, dict(edge=1)), (E(15, 14, 13, 14), kolor, dict(edge=2))], seed)


@KL.klocek
def widownia(w=1500, h=150, n=17, kolor=(46, 40, 52), seed=457):
    """Rząd widowni tyłem: głowy i ramiona, każda inna."""
    import random
    r = random.Random(seed)
    parts = []
    for i in range(n):
        x = w * (i + 0.5) / n + r.uniform(-10, 10)
        g = r.uniform(24, 31)
        y = 42 + r.uniform(-14, 16)
        k = KL.sh(kolor, r.uniform(0.78, 1.45))
        parts += [(P([(x - g * 1.9, h), (x - g * 1.75, y + g * 1.75), (x - g * 0.6, y + g * 1.05), (x + g * 0.6, y + g * 1.05), (x + g * 1.75, y + g * 1.75), (x + g * 1.9, h)]), k, dict(edge=2)),
                  (E(x, y, g * 0.84, g), KL.sh(k, 0.72), dict(edge=2))]
        if r.random() < 0.3:
            parts.append((E(x, y + g * 0.7, g * 1.05, g * 1.1), KL.sh(k, 0.66), dict(edge=2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def szklanka(h=70, seed=461):
    """Szklanka wody z lodem."""
    w = int(h * 0.72)
    return KL.sklej(w, h, [(P([(2, 2), (w - 2, 2), (w * 0.86, h - 2), (w * 0.14, h - 2)]), (196, 222, 232), dict(kind="gladki", edge=1)),
                           (P([(6, h * 0.24), (w - 6, h * 0.24), (w * 0.82, h * 0.93), (w * 0.18, h * 0.93)]), (132, 190, 216), dict(kind="gladki")),
                           (P([(10, h * 0.2), (24, h * 0.14), (28, h * 0.36), (13, h * 0.42)]), (240, 250, 252), dict(edge=1)),
                           (P([(27, h * 0.24), (41, h * 0.22), (40, h * 0.46), (28, h * 0.46)]), (228, 244, 250), dict(edge=1))], seed)


@KL.klocek
def butelka(h=150, seed=463):
    """Oszroniona butelka wody."""
    w = int(h * 0.34)
    im = KL.sklej(w, h, [(R(w * 0.33, 0, w * 0.67, h * 0.08), (70, 128, 122), dict(edge=1)),
                         (P([(w * 0.36, h * 0.07), (w * 0.64, h * 0.07), (w * 0.68, h * 0.2), (w * 0.97, h * 0.34), (w * 0.95, h - 2), (w * 0.05, h - 2), (w * 0.03, h * 0.34), (w * 0.32, h * 0.2)]),
                          (164, 208, 226), dict(edge=1, shade=0.18)),
                         (R(w * 0.05, h * 0.46, w * 0.95, h * 0.72), (244, 248, 248), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, h * 0.59), "WATER", w * 0.24, (70, 110, 130), waga=900)
        for i in range(26):
            x, y = w * (0.1 + 0.8 * ((i * 0.618) % 1)), h * (0.24 + 0.74 * ((i * 0.377) % 1))
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 255, 255, 190))
    return KL.warstwa(im, rys)


@KL.klocek
def lawka(w=150, h=70, drewno=(150, 108, 70), seed=467):
    """Mała ławka: siedzisko na dwóch nogach."""
    return KL.sklej(w, h, [(R(14, 14, 28, h), KL.sh(drewno, 0.7), dict(edge=1)), (R(w - 28, 14, w - 14, h), KL.sh(drewno, 0.7), dict(edge=1)), (R(0, 0, w, 16), drewno, dict(edge=2))], seed)


@KL.klocek
def pojemnik(w=230, h=150, kolor=(118, 60, 52), blat=(150, 84, 66), seed=469):
    """Prosty cokół albo skrzynia od frontu; blat na górze (powierzchnia „blat”: v = 9)."""
    return KL.sklej(w, h, [(R(8, 14, w - 8, h), kolor, dict(edge=2, shade=0.2)), (R(0, 0, w, 18), blat, dict(edge=2)), (R(26, 40, w - 26, h - 22), KL.sh(kolor, 1.14), dict(edge=1))], seed)


def cokol(w, h, kolor, blat=None, seed=469):
    return pojemnik(w, h, kolor, blat or KL.sh(kolor, 1.25), seed), {"blat": (0, w, 9)}


# ---------- ruch rzeczy ----------

def lot(t, t0, dl, a, b, luk=120.0, obrot=0.0):
    """Rzut po łuku od a do b: (x, y, obrót); przed t0 — a, po — b."""
    k = A.okno(t, t0, t0 + dl)
    return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k - 4 * luk * k * (1 - k), obrot * k


def opada(t, t0, x, y0, y1, v=120.0, bujanie=34.0, seed=0):
    """Lekka kartka opada zygzakiem i zostaje na y1: (x, y, obrót)."""
    f = seed * 1.7
    dt = max(0.0, t - t0)
    y = y0 + v * dt
    if y >= y1:
        dt = (y1 - y0) / v
        return x + bujanie * math.sin(dt * 3.1 + f) + 14 * math.sin(f), y1, 6 * math.sin(f * 3)
    return x + bujanie * math.sin(dt * 3.1 + f) + 14 * math.sin(f), y, 26 * math.cos(dt * 3.1 + f)


def kartki_leca(st, t, t0, zrodlo, n, p, seed=1, h=30, rozrzut=260, ziemia=690, v=130):
    """Papiery wyrzucone w górę ze źródła i opadające zygzakiem na podłogę."""
    if t < t0:
        return
    for i in range(n):
        f = ((i * 0.618 + seed * 0.37) % 1.0)
        tw = 0.42 + 0.2 * ((i * 0.377) % 1.0)
        xg, yg = zrodlo[0] + (f - 0.5) * 2 * rozrzut, zrodlo[1] - 130 - 120 * ((i * 0.729 + seed * 0.11) % 1.0)
        dt = t - t0 - 0.02 * i
        if dt < 0:
            continue
        if dt < tw:
            k = 1 - (1 - dt / tw) ** 2
            x, y, r = zrodlo[0] + (xg - zrodlo[0]) * k, zrodlo[1] + (yg - zrodlo[1]) * k, 220 * k * (1 if i % 2 else -1)
        else:
            x, y, r = opada(dt, tw, xg - 34 * math.sin(i * 1.7) - 14 * math.sin(i * 1.7), yg, ziemia + 10 * ((i * 0.41) % 1.0), v=v * (0.8 + 0.4 * f), seed=i)
        st.put(KL.spr(f"kartka lotna {i % 3}", kartka(70, 90, linie=5 + i % 3, seed=471 + i % 3)), x, y, p, h=h, anchor=(0.5, 0.5), rot=r, shadow=(2, 4, 4, 0.3), z=0.1 + 0.001 * i)


def wskazowki(st, x, y, r, p, godz, minut, kolor=(36, 32, 34)):
    """Wskazówki zegara ściennego: godz i minut jako ułamki obrotu."""
    for a, dl, g in ((godz, 0.5, 5.0), (minut, 0.78, 3.4)):
        a = a * 2 * math.pi
        st.line([(x, y), (x + math.sin(a) * r * dl, y - math.cos(a) * r * dl)], p + 0.001, width=g * r / 60, color=kolor, alpha=0.96, z=0.06)


@KL.klocek
def mlotek(seed=481):
    """Młotek sędziego (arkusz 150 × 70), trzonek w lewo, głowica z prawej."""
    d = (128, 78, 48)
    return KL.sklej(150, 70, [(R(4, 30, 112, 40), KL.sh(d, 1.2), dict(edge=1)), (R(104, 6, 142, 64), d, dict(edge=2, shade=0.2)), (R(104, 14, 142, 20), (206, 168, 84), dict(edge=1)),
                              (R(104, 50, 142, 56), (206, 168, 84), dict(edge=1))], seed)


@KL.klocek
def strzalka(kolor=NITKA, seed=483):
    """Papierowa strzałka z piórami (arkusz 120 × 34), grot w prawo."""
    return KL.sklej(120, 34, [(R(14, 14, 98, 20), (120, 80, 54), dict(edge=1)), (P([(94, 4), (119, 17), (94, 30)]), kolor, dict(edge=1)),
                              (P([(2, 3), (22, 12), (22, 22), (2, 31), (10, 17)]), KREM, dict(edge=1))], seed)


@KL.klocek
def lampka_nocna(h=150, kolor=(222, 176, 112), seed=485):
    """Lampka z papierowym abażurem (arkusz 110 × h)."""
    return KL.sklej(110, h, [(R(50, h * 0.42, 60, h - 10), (110, 78, 54), dict(edge=1)), (E(55, h - 8, 28, 8), (110, 78, 54), dict(edge=1)),
                             (P([(30, 4), (80, 4), (104, h * 0.48), (6, h * 0.48)]), kolor, dict(edge=2, shade=0.12))], seed)


@KL.klocek
def torba(w=120, h=110, kolor=(120, 82, 54), seed=487):
    """Płócienna torba na ramię (arkusz w × h + 60, pasek u góry)."""
    y = 60
    return KL.sklej(w, h + y, [(L([(12, y + 8), (w * 0.44, 4)], 7), KL.sh(kolor, 0.7), dict(edge=1)), (L([(w - 12, y + 8), (w * 0.56, 4)], 7), KL.sh(kolor, 0.7), dict(edge=1)),
                               (P([(4, y), (w - 4, y), (w, y + h - 6), (w - 8, y + h), (8, y + h), (0, y + h - 6)]), kolor, dict(edge=2, shade=0.2)),
                               (P([(4, y), (w - 4, y), (w - 10, y + h * 0.42), (10, y + h * 0.42)]), KL.sh(kolor, 1.15), dict(edge=1)), (R(w / 2 - 8, y + h * 0.36, w / 2 + 8, y + h * 0.52), (214, 186, 110), dict(edge=1))], seed)


def konfetti(st, t, t0, x, y, p, n=26, seed=1, sila=1.0, dl=2.4):
    """Papierowe konfetti wystrzelone z (x, y), opada wolno."""
    dt = t - t0
    if not 0 <= dt <= dl:
        return
    kol = ((0.95, 0.42, 0.32), (0.98, 0.78, 0.36), (0.36, 0.7, 0.64), (0.96, 0.92, 0.82), (0.5, 0.6, 0.85))
    sp = KL.spr("konfetti", KL.sklej(16, 10, [(R(0, 0, 16, 10), (250, 250, 250), dict(kind="gladki"))], 3))
    for i in range(n):
        f, g = (i * 0.618 + seed * 0.3) % 1.0, (i * 0.377 + seed * 0.17) % 1.0
        vx, vy = (f - 0.5) * 520 * sila, (-300 - 260 * g) * sila
        k = min(dt, 0.5)
        xx = x + vx * k + 16 * math.sin(dt * 5 + i)
        yy = y + vy * k + 520 * k * k + max(0, dt - 0.5) * (70 + 60 * f)
        st.put(sp, xx, yy, p, w=11, anchor=(0.5, 0.5), rot=dt * (240 + 200 * g) + i * 40, tint=kol[i % 5], alpha=min(1.0, (dl - dt) * 3), shadow=(1, 2, 2, 0.25), z=0.3)
