"""Papierowa mapa świata → Europy → Półwyspu Apenińskiego w 1850 r. (Shorts „zjednoczenie-wloch”).

Reżyser 30.11.2026: „na pewno chcę, abyś dał więcej shotów z mapy świata, bo jest jej za mało”. Mapa jest jedną kamerą
z płynnym najazdem od całego świata (ok. 3 px kadru na stopień) do północnych Włoch (ok. 200 px na stopień), jak w filmie
wzorcowym (France vs England). Żeby najazd był ostry na każdym poziomie, tło składa się z trzech arkuszy papieru
o rosnącej szczegółowości (świat, Europa, Włochy) — przy zmianie arkusza oba przenikają się przez kilka klatek.

Dane konturów: Natural Earth 1:110m admin 0 (domena publiczna), dane_mapy/kraje_110m.json. Granice państw włoskich z 1850 r.
narysowane z ręki po rzekach i grzbietach (Ticino, Pad, Mincio, Enza, Panaro, Apeniny, Tronto, Liri) — przybliżone, czytelne
(księga: decyzja W2). Państwa są osobnymi wycinkami (KAWALKI), żeby mogły wyskakiwać, zmieniać barwę i odlatywać.

Współrzędne: u = dł. × cos 42°, v = −szer. (stopnie). Kamera mapy MapaKam(lon, lat, z): punkt (lon, lat) w środku otworu
sceny, z — piksele kadru wzorcowego na jednostkę mapy.
"""
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import papier
from papier import H, W, Sprite
import zestaw_it  # noqa: F401 — dokłada ścieżkę do zestaw.py „Pierwszego cesarza”
import zestaw as Z0
from zestaw import paper, texture

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_mapa_cache"
C = math.cos(math.radians(42.0))
SRODEK = ((22 + 698) / 2, (118 + 1000) / 2)

MORZE = (150, 190, 206)
MORZE_CIEMNE = (112, 152, 172)
LAD = (204, 190, 154)
KRESKA = (78, 58, 44)
FRANCJA = (176, 168, 198)
AUSTRIA = (226, 186, 74)
KOLORY = {  # barwy państw w 1850 r. (księga W3); po przyłączeniu — błękit Sabaudii
    "sardynia": (78, 128, 196), "austria": AUSTRIA, "parma": (150, 112, 176), "modena": (92, 156, 124),
    "toskania": (206, 116, 84), "papiez": (248, 242, 224), "sycylie": (176, 196, 160), "francja": FRANCJA,
    "czerwien": (196, 52, 44)}
BLEKIT = KOLORY["sardynia"]

POZIOMY = [  # (nazwa, (dł. min, dł. maks, szer. min, szer. maks), piksele arkusza na jednostkę mapy)
    ("swiat", (-180.0, 180.0, -62.0, 84.0), 8.0),
    ("europa", (-16.0, 46.0, 27.0, 63.0), 46.0),
    ("italia", (3.5, 20.5, 35.3, 48.3), 300.0),
]


def uv(lon, lat):
    return lon * C, -lat


@lru_cache(None)
def dane():
    return json.loads((HERE / "dane_mapy/kraje_110m.json").read_text(encoding="utf-8"))["kraje"]


def _chaikin(pts, n=2):
    """Wygładzenie konturu 1:110m (rogi ścięte jak przy cięciu nożyczkami)."""
    for _ in range(n):
        out = []
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        out.append(out[0])
        pts = out
    return pts


# ---------- granice państw włoskich w 1850 r. (dł., szer.) — region obszerny, przycinany lądem Włoch ----------

TICINO_PAD = [(8.75, 46.10), (8.60, 45.80), (8.63, 45.73), (8.75, 45.45), (9.00, 45.25), (9.27, 45.13)]
PAD = [(9.27, 45.13), (9.70, 45.08), (10.30, 44.98), (10.45, 44.93), (10.75, 44.97), (11.10, 44.95), (11.60, 44.95),
       (12.25, 44.95), (12.60, 44.92)]
MINCIO = [(10.45, 46.25), (10.62, 45.85), (10.52, 45.60), (10.70, 45.45), (10.70, 45.25), (10.72, 45.10), (10.75, 44.97)]
REGIONY = {
    "piemont": [(5.0, 47.5), (8.75, 47.5)] + TICINO_PAD + [(9.25, 45.10), (9.35, 44.75), (9.40, 44.65), (9.55, 44.45),
                                                           (9.85, 44.35), (9.97, 44.06), (10.0, 43.4), (5.0, 43.4)],
    "lombardia": [(8.75, 47.5), (10.40, 47.5)] + MINCIO + [(10.45, 44.93), (10.30, 44.98), (9.70, 45.08)] + TICINO_PAD[::-1],
    "wenecja": MINCIO[::-1] + [(10.75, 44.97), (11.60, 44.95), (12.25, 44.95), (12.60, 44.92), (13.20, 45.40), (13.25, 45.70),
                               (13.45, 46.00), (13.45, 46.80), (11.0, 46.80)],
    "parma": [(9.27, 45.13), (9.70, 45.08), (10.30, 44.98), (10.45, 44.93), (10.25, 44.35), (9.85, 44.35), (9.55, 44.45),
              (9.40, 44.65), (9.35, 44.75), (9.25, 45.10)],
    "modena": [(10.45, 44.93), (10.75, 44.97), (11.10, 44.95), (11.10, 44.88), (11.05, 44.55), (10.90, 44.25), (10.80, 44.18),
               (10.45, 44.25), (10.20, 44.04), (10.05, 43.90), (9.90, 43.95), (9.97, 44.06), (9.85, 44.35), (10.25, 44.35)],
    "toskania": [(10.05, 43.90), (10.20, 44.04), (10.45, 44.25), (10.80, 44.18), (10.90, 44.15), (11.60, 44.05), (12.00, 43.85),
                 (12.10, 43.55), (12.00, 43.15), (11.95, 43.00), (11.90, 42.80), (11.80, 42.60), (11.45, 42.38), (9.40, 42.30),
                 (9.40, 43.90)],
    "romania": [(11.10, 44.95), (11.60, 44.95), (12.25, 44.95), (12.60, 44.92), (13.0, 44.6), (12.72, 43.98), (12.40, 43.85),
                (12.00, 43.85), (11.60, 44.05), (10.90, 44.15), (10.90, 44.25), (11.05, 44.55), (11.10, 44.88)],
    "marche": [(12.72, 43.98), (13.5, 43.9), (14.2, 43.1), (13.92, 42.90), (13.60, 42.75), (13.25, 42.60), (13.10, 42.30),
               (12.50, 42.40), (12.20, 42.50), (11.80, 42.60), (11.90, 42.80), (11.95, 43.00), (12.00, 43.15), (12.10, 43.55),
               (12.00, 43.85), (12.40, 43.85)],
    "lacjum": [(11.45, 42.38), (11.80, 42.60), (12.20, 42.50), (12.50, 42.40), (13.10, 42.30), (13.40, 42.00), (13.55, 41.75),
               (13.35, 41.45), (13.30, 41.28), (13.0, 40.8), (11.0, 41.2), (11.0, 42.3)],
    "neapol": [(13.92, 42.90), (13.60, 42.75), (13.25, 42.60), (13.10, 42.30), (13.40, 42.00), (13.55, 41.75), (13.35, 41.45),
               (13.30, 41.28), (13.0, 40.8), (14.0, 37.5), (20.0, 37.5), (20.0, 41.8), (15.0, 43.3), (14.2, 43.1)],
    "tyrol": [(10.40, 47.20), (12.20, 47.20), (12.40, 46.75), (12.15, 46.45), (11.80, 46.10), (11.60, 45.95), (11.20, 45.75),
              (10.90, 45.72), (10.62, 45.85), (10.45, 46.25), (10.38, 46.60)],
    "litoral": [(13.45, 46.80), (14.6, 46.8), (14.6, 45.3), (13.60, 45.50), (13.25, 45.70), (13.45, 46.00)],
    "nizza": [(7.17, 43.40), (7.17, 43.90), (6.90, 44.15), (6.95, 44.45), (7.80, 44.45), (7.80, 43.40)],
    "savoia": [(5.60, 45.03), (5.60, 46.50), (7.25, 46.50), (7.25, 45.03)],
}
# Cesarstwo Austriackie poza Włochami (1850, przybliżone: Alpy, Czechy, Galicja, Węgry, Siedmiogród, Chorwacja, Dalmacja)
CESARSTWO = [(9.55, 47.55), (10.5, 47.6), (12.9, 47.7), (13.8, 48.75), (12.1, 50.3), (14.3, 51.05), (16.2, 50.6), (18.8, 49.9),
             (19.5, 50.4), (22.5, 50.5), (24.0, 50.8), (26.0, 48.4), (26.6, 48.2), (27.2, 46.6), (26.0, 45.4), (22.5, 44.6),
             (21.0, 44.8), (19.3, 44.9), (17.5, 45.1), (16.0, 45.2), (15.7, 44.3), (16.6, 43.5), (18.5, 42.4), (18.9, 42.1),
             (17.0, 42.8), (14.6, 45.3), (14.6, 46.8), (13.45, 46.8), (12.4, 46.75), (12.2, 47.2), (10.4, 47.2), (10.45, 46.85)]

# siedem państw z 1850 r. → kawałki mapy (wycinki); Nicea i Sabaudia należą do Sardynii do 1860 r.
PANSTWA = {"sardynia": ["piemont", "sardynia", "nizza", "savoia"], "austria": ["lombardia", "wenecja"], "parma": ["parma"],
           "modena": ["modena"], "toskania": ["toskania"], "papiez": ["romania", "marche", "lacjum"],
           "sycylie": ["neapol", "sycylia"]}
KAWALEK_PANSTWA = {k: p for p, ks in PANSTWA.items() for k in ks}
MIASTA = {"Turin": (7.69, 45.07), "Milan": (9.19, 45.46), "Venice": (12.33, 45.44), "Florence": (11.25, 43.77),
          "Rome": (12.50, 41.90), "Naples": (14.27, 40.85), "Palermo": (13.36, 38.12), "Marsala": (12.44, 37.80),
          "Genoa": (8.93, 44.41), "Paris": (2.35, 48.86), "Vienna": (16.37, 48.21), "Magenta": (8.88, 45.46),
          "Solferino": (10.57, 45.37), "Teano": (14.07, 41.25), "Plombières": (6.46, 47.96), "Parma": (10.33, 44.80),
          "Modena": (10.93, 44.65), "Bologna": (11.34, 44.49), "Nice": (7.27, 43.70), "Messina": (15.55, 38.19)}


# ---------- maski w pikselach arkusza ----------

def _px(poziom, lon, lat):
    _, (l0, l1, b0, b1), r = POZIOMY[poziom]
    return (lon - l0) * C * r, (b1 - lat) * r


def rozmiar(poziom):
    _, (l0, l1, b0, b1), r = POZIOMY[poziom]
    return int(math.ceil((l1 - l0) * C * r)), int(math.ceil((b1 - b0) * r))


def _maska(poziom, wielokaty, gladko=2):
    w, h = rozmiar(poziom)
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    for poly in wielokaty:
        pts = _chaikin([tuple(p) for p in poly] + ([tuple(poly[0])] if tuple(poly[0]) != tuple(poly[-1]) else []), gladko)
        d.polygon([_px(poziom, x, y) for x, y in pts], fill=255)
    return m


def _region(poziom, nazwa):
    w, h = rozmiar(poziom)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon([_px(poziom, x, y) for x, y in REGIONY[nazwa]], fill=255)
    return m


@lru_cache(None)
def maski(poziom):
    kr = dane()
    lad = _maska(poziom, [p for v in kr.values() for p in v], 2 if poziom else 1)
    it = kr["Italy"]
    lad_wl = _maska(poziom, [it[0]])  # kontynent (Sycylia i Sardynia to osobne wielokąty)
    sycylia, sardynia = _maska(poziom, [it[1]]), _maska(poziom, [it[2]])
    francja = _maska(poziom, kr["France"])
    return lad, lad_wl, sycylia, sardynia, francja


@lru_cache(None)
def maska_kawalka(nazwa, poziom=2):
    lad, lad_wl, sycylia, sardynia, francja = maski(poziom)
    if nazwa == "sycylia":
        return sycylia
    if nazwa == "sardynia":
        return sardynia
    if nazwa in ("nizza", "savoia"):
        return ImageChops.multiply(_region(poziom, nazwa), francja)
    m = ImageChops.multiply(_region(poziom, nazwa), lad_wl)
    if nazwa == "wenecja":
        for x in ("tyrol", "litoral"):
            m = ImageChops.subtract(m, _region(poziom, x))
    # bez drzazg: cienkie paski z przecięcia regionu z konturem lądu (otwarcie morfologiczne)
    return m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))


# ---------- arkusze tła ----------

def _papier(mask, color, seed, kind="gnieciony", contrast=0.55):
    return paper(mask, color, kind, seed, contrast=contrast)


def _kontur(im, mask, szer, kolor=KRESKA, alpha=200):
    """Ciemna kreska wzdłuż brzegu maski (cięcie nożyczkami) i cień papieru pod spodem."""
    e = mask.filter(ImageFilter.MaxFilter(3)) if szer <= 1.5 else mask.filter(ImageFilter.MaxFilter(int(szer) * 2 + 1))
    brzeg = ImageChops.subtract(e, mask)
    warstwa = Image.new("RGBA", im.size, kolor + (0,))
    warstwa.putalpha(brzeg.point(lambda v: v * alpha // 255))
    im.alpha_composite(warstwa)


def _arkusz(poziom):
    nazwa, (l0, l1, b0, b1), r = POZIOMY[poziom]
    w, h = rozmiar(poziom)
    lad, lad_wl, sycylia, sardynia, francja = maski(poziom)
    morze = Image.new("L", (w, h), 255)
    im = _papier(morze, MORZE, 11 + poziom, "gladki", 0.35)
    d = ImageDraw.Draw(im)
    # siatka południków i równoleżników co 10° (cienka, jak na starej mapie), fale przy brzegu
    krok = 10 if poziom < 2 else 2
    for lon in range(int(l0) // krok * krok, int(l1) + 1, krok):
        x = _px(poziom, lon, 0)[0]
        d.line([(x, 0), (x, h)], fill=MORZE_CIEMNE + (90,), width=max(1, int(r / 40)))
    for lat in range(int(b0) // krok * krok, int(b1) + 1, krok):
        y = _px(poziom, 0, lat)[1]
        d.line([(0, y), (w, y)], fill=MORZE_CIEMNE + (90,), width=max(1, int(r / 40)))
    # cień lądu na morzu (papier leży wyżej)
    sh = lad.filter(ImageFilter.GaussianBlur(max(1.0, r / 40)))
    cien = Image.new("RGBA", (w, h), (40, 50, 60, 0))
    cien.putalpha(sh.point(lambda v: v * 90 // 255))
    im.alpha_composite(cien, (int(max(1, r / 60)), int(max(1, r / 45))))
    drobny = poziom == 2  # przy dużym zbliżeniu gruby „gnieciony” papier pokazuje odbite płytki faktury
    im.alpha_composite(_papier(lad, LAD, 21 + poziom, "gladki" if drobny else "gnieciony", 0.4 if drobny else 0.55))
    if poziom:
        im.alpha_composite(_papier(francja, FRANCJA, 31 + poziom, "gladki" if drobny else "gnieciony", 0.4 if drobny else 0.55))
        ces = _maska(poziom, [CESARSTWO], 1)
        ces = ImageChops.multiply(ces, lad)
        ces = ImageChops.subtract(ces, lad_wl)
        for x in ("tyrol", "litoral"):
            ces = ImageChops.add(ces, ImageChops.multiply(_region(poziom, x), lad_wl))
        im.alpha_composite(_papier(ces, AUSTRIA, 41 + poziom, "gladki" if drobny else "gnieciony", 0.4 if drobny else 0.55))
        _kontur(im, ces, max(1, r / 70), alpha=150)
        _kontur(im, francja, max(1, r / 70), alpha=150)
    _kontur(im, lad, max(1, r / 45))
    return im


@lru_cache(None)
def arkusz(poziom):
    """Arkusz tła poziomu (z dysku albo liczony raz) i jego mipmapy."""
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"tlo_{poziom}_v4.png"
    if f.exists():
        im = Image.open(f).convert("RGBA")
    else:
        im = _arkusz(poziom)
        im.save(f)
    rgb = im.convert("RGB")
    mips = [rgb]
    while min(mips[-1].size) > 200:
        mips.append(mips[-1].reduce(2))
    return mips


@lru_cache(None)
def kawalek(nazwa, kolor):
    """Wycinek jednego kawałka państwa w danej barwie (arkusz Włoch, 300 px na jednostkę), z konturem; Sprite przycięty
    do papieru. Zwraca (Sprite, (dł., szer.) lewego górnego rogu wycinka, piksele na jednostkę)."""
    CACHE.mkdir(exist_ok=True)
    poz = 2
    _, (l0, l1, b0, b1), r = POZIOMY[poz]
    f = CACHE / f"kaw_{nazwa}_{kolor[0]}_{kolor[1]}_{kolor[2]}_v4.png"
    m = maska_kawalka(nazwa, poz)
    box = m.getbbox()
    pad = 12
    x0, y0, x1, y1 = max(0, box[0] - pad), max(0, box[1] - pad), box[2] + pad, box[3] + pad
    if f.exists():
        im = Image.open(f).convert("RGBA")
    else:
        mm = m.crop((x0, y0, x1, y1))
        im = _papier(mm, kolor, sum(map(ord, nazwa)) % 97, "gladki", 0.45)
        _kontur(im, mm, 3, alpha=230)
        # jaśniejszy rąbek od światła (papier ma grubość)
        im.save(f)
    spr = Sprite(im, f"kawalek_{nazwa}", rim=3, clean=False, pad=0, crop=False)
    lon0 = l0 + x0 / r / C
    lat0 = b1 - y0 / r
    return spr, (lon0, lat0), r


def srodek_kawalka(nazwa):
    """Środek ciężkości kawałka (dł., szer.)."""
    m = np.asarray(maska_kawalka(nazwa, 2).reduce(4), np.float32)
    ys, xs = np.nonzero(m > 128)
    _, (l0, l1, b0, b1), r = POZIOMY[2]
    return l0 + xs.mean() * 4 / r / C, b1 - ys.mean() * 4 / r


# ---------- kamera mapy ----------

class MapaKam:
    """Kamera nad mapą: (lon, lat) w środku otworu sceny, z — piksele kadru wzorcowego na jednostkę mapy."""

    def __init__(self, lon, lat, z, dx=0.0, dy=0.0):
        self.lon, self.lat, self.z, self.dx, self.dy = lon, lat, z, dx, dy
        self.uc, self.vc = uv(lon, lat)

    def xy(self, lon, lat):
        u, v = uv(lon, lat)
        return SRODEK[0] + (u - self.uc) * self.z + self.dx, SRODEK[1] + (v - self.vc) * self.z + self.dy

    def _poziom_obraz(self, poz, ow, oh, Q):
        nazwa, (l0, l1, b0, b1), r = POZIOMY[poz]
        mips = arkusz(poz)
        potrzeba = self.z * Q  # pikseli ekranu na jednostkę
        lvl = 0
        while lvl + 1 < len(mips) and r / 2 ** (lvl + 1) >= potrzeba * 0.9:
            lvl += 1
        im = mips[lvl]
        rr = r / 2 ** lvl
        # piksel ekranu (X, Y) → piksel arkusza
        U0, V0 = l0 * C, -b1
        a = rr / potrzeba
        cx = (self.uc - U0) * rr - (SRODEK[0] + self.dx) * Q * a
        cy = (self.vc - V0) * rr - (SRODEK[1] + self.dy) * Q * a
        return im.transform((ow, oh), Image.AFFINE, (a, 0, cx, 0, a, cy), resample=Image.BILINEAR, fillcolor=MORZE)

    def pokrywa(self, poz):
        """Czy arkusz poziomu pokrywa cały kadr (z zapasem)."""
        _, (l0, l1, b0, b1), r = POZIOMY[poz]
        lo_a, la_a = self.geo(0, 0)
        lo_b, la_b = self.geo(W, H)
        return l0 <= lo_a and lo_b <= l1 and b0 <= la_b and la_a <= b1

    def geo(self, x, y):
        u = self.uc + (x - SRODEK[0] - self.dx) / self.z
        v = self.vc + (y - SRODEK[1] - self.dy) / self.z
        return u / C, -v

    def tlo(self):
        """Tło całej klatki (np. float32 H × W × 3, 0..1) — najdokładniejszy arkusz, który pokrywa kadr; przy zmianie
        arkusza przenikanie przez zakres powiększenia (bez przeskoku ostrości)."""
        Q = papier.Q
        ow, oh = int(round(W * Q)), int(round(H * Q))
        najlepszy = 0
        for poz in (1, 2):
            if self.pokrywa(poz) and self.z * Q >= POZIOMY[poz - 1][2] * 0.8:
                najlepszy = poz
        im = self._poziom_obraz(najlepszy, ow, oh, Q)
        if najlepszy > 0:  # przenikanie z poprzednim arkuszem tuż po przełączeniu
            prog = POZIOMY[najlepszy - 1][2] * 0.8
            k = min(1.0, math.log(self.z * Q / prog) / math.log(1.6))
            if k < 1:
                im = Image.blend(self._poziom_obraz(najlepszy - 1, ow, oh, Q), im, k)
        return np.asarray(im, np.float32) * (1 / 255.0)


def lot(t, klatki):
    """Kamera z listy klatek kluczowych [(t, lon, lat, z)]: łagodny start i hamowanie, powiększenie logarytmicznie,
    a środek przesuwa się tak, że punkt, do którego kamera leci, rośnie w miejscu (lot nad mapą jak w filmie wzorcowym)."""
    if t <= klatki[0][0]:
        return klatki[0][1:]
    for (ta, *a), (tb, *b) in zip(klatki, klatki[1:]):
        if t <= tb:
            k = (t - ta) / max(1e-6, tb - ta)
            k = k * k * (3 - 2 * k)
            z = math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * k)
            w = (1 / z - 1 / a[2]) / (1 / b[2] - 1 / a[2]) if abs(b[2] - a[2]) > 1e-6 else k
            return (a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w, z)
    return klatki[-1][1:]


@lru_cache(None)
def unia(nazwy, kolor):
    """Jeden wycinek z kilku kawałków (granice między nimi znikają — Królestwo Włoch)."""
    CACHE.mkdir(exist_ok=True)
    poz = 2
    _, (l0, l1, b0, b1), r = POZIOMY[poz]
    m = None
    for n in nazwy:
        mm = maska_kawalka(n, poz)
        m = mm if m is None else ImageChops.lighter(m, mm)
    m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))  # zalepia szpary między kawałkami
    box = m.getbbox()
    pad = 12
    x0, y0, x1, y1 = max(0, box[0] - pad), max(0, box[1] - pad), box[2] + pad, box[3] + pad
    f = CACHE / f"unia_{'-'.join(nazwy)}_{kolor[0]}_{kolor[1]}_{kolor[2]}_v4.png"
    if f.exists():
        im = Image.open(f).convert("RGBA")
    else:
        mm = m.crop((x0, y0, x1, y1))
        im = _papier(mm, kolor, 7, "gladki", 0.45)
        _kontur(im, mm, 3, alpha=230)
        im.save(f)
    spr = Sprite(im, f"unia_{len(nazwy)}", rim=3, clean=False, pad=0, crop=False)
    return spr, (l0 + x0 / r / C, b1 - y0 / r), r
