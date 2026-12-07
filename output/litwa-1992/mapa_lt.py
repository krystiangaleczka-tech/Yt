"""Papierowa mapa Europy Wschodniej w 1990 r. (Shorts „Litwa 1992”): ZSRR jako jeden czerwony arkusz papieru, Litwa jako
osobny wycinek, który odrywa się od niego i zmienia barwę na flagę Litwy (ujęcie „mapa”).

Silnik z Shortsa „Zjednoczenie Włoch” (mapa_it.py): trzy arkusze tła o rosnącej szczegółowości (świat, Europa Wschodnia,
Bałtyk) przenikane przy najeździe, kamera MapaKam(lon, lat, z) — punkt (lon, lat) w środku otworu sceny, z — piksele
kadru wzorcowego na jednostkę mapy; lot() — najazd z hamowaniem.

Dane konturów: Natural Earth 1:110m admin 0 (domena publiczna), dane_mapy/kraje_110m.json. ZSRR w 1990 r. = dzisiejsze
republiki poradzieckie (Rosja z obwodem kaliningradzkim, Białoruś, Ukraina, Mołdawia, Łotwa, Estonia, Litwa, Kaukaz i Azja
Środkowa) — granice zewnętrzne zgodne z 1990 r. w skali tej mapy.

Współrzędne: u = dł. × cos 56°, v = −szer. (stopnie).
"""
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

import papier
from papier import H, W, Sprite
import zestaw_lt as J
import zestaw as Z0  # noqa: F401
from zestaw import paper

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_mapa_cache"
C = math.cos(math.radians(56.0))
SRODEK = J.SRODEK

MORZE = (150, 190, 206)
MORZE_CIEMNE = (112, 152, 172)
LAD = (204, 190, 154)
KRESKA = (78, 58, 44)
ZSRR_KOLOR = (186, 40, 40)
SASIEDZI = {"Poland": (214, 200, 168), "Finland": (198, 206, 176)}  # sąsiedzi z odrobinę innym papierem
REPUBLIKI = ["Russia", "Belarus", "Ukraine", "Moldova", "Latvia", "Estonia", "Georgia", "Armenia", "Azerbaijan", "Kazakhstan",
             "Uzbekistan", "Turkmenistan", "Kyrgyzstan", "Tajikistan"]  # bez Litwy — ona jest osobnym wycinkiem
MIASTA = {"Moscow": (37.62, 55.75), "Vilnius": (25.28, 54.69)}

POZIOMY = [  # (nazwa, (dł. min, dł. maks, szer. min, szer. maks), piksele arkusza na jednostkę mapy)
    ("swiat", (-180.0, 180.0, -62.0, 84.0), 8.0),
    ("wschod", (-10.0, 75.0, 35.0, 72.0), 34.0),
    ("baltyk", (8.0, 48.0, 40.0, 72.0), 120.0),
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
    _, (l0, l1, b0, b1), _r = POZIOMY[poziom]
    for poly in wielokaty:
        # na arkusz trafia wielokąt, który zahacza o jego okno (reżyser 1.12: „czemu w 20 s Rosja jest pusta?” — dawny
        # warunek „dotyka 180. południka” wycinał z bliskich arkuszy nie tylko Czukotkę, ale całą kontynentalną Rosję)
        xs = [p[0] for p in poly]
        if poziom and (max(xs) < l0 or min(xs) > l1):
            continue
        pts = _chaikin([tuple(p) for p in poly] + ([tuple(poly[0])] if tuple(poly[0]) != tuple(poly[-1]) else []), gladko)
        d.polygon([_px(poziom, x, y) for x, y in pts], fill=255)
    return m


@lru_cache(None)
def maski(poziom):
    kr = dane()
    g = 2 if poziom else 1
    lad = _maska(poziom, [p for v in kr.values() for p in v], g)
    zsrr = _maska(poziom, [p for n in REPUBLIKI for p in kr[n]], g)
    litwa = _maska(poziom, kr["Lithuania"], g)
    sas = {n: _maska(poziom, kr[n], g) for n in SASIEDZI}
    return lad, zsrr, litwa, sas


def _papier(mask, color, seed, kind="gnieciony", contrast=0.55):
    return paper(mask, color, kind, seed, contrast=contrast)


def _kontur(im, mask, szer, kolor=KRESKA, alpha=200):
    """Ciemna kreska wzdłuż brzegu maski (cięcie nożyczkami)."""
    e = mask.filter(ImageFilter.MaxFilter(3)) if szer <= 1.5 else mask.filter(ImageFilter.MaxFilter(int(szer) * 2 + 1))
    brzeg = ImageChops.subtract(e, mask)
    warstwa = Image.new("RGBA", im.size, kolor + (0,))
    warstwa.putalpha(brzeg.point(lambda v: v * alpha // 255))
    im.alpha_composite(warstwa)


def _arkusz(poziom):
    nazwa, (l0, l1, b0, b1), r = POZIOMY[poziom]
    w, h = rozmiar(poziom)
    lad, zsrr, litwa, sas = maski(poziom)
    im = _papier(Image.new("L", (w, h), 255), MORZE, 11 + poziom, "gladki", 0.35)
    d = ImageDraw.Draw(im)
    krok = 10 if poziom < 2 else 5
    for lon in range(int(l0) // krok * krok, int(l1) + 1, krok):
        x = _px(poziom, lon, 0)[0]
        d.line([(x, 0), (x, h)], fill=MORZE_CIEMNE + (90,), width=max(1, int(r / 40)))
    for lat in range(int(b0) // krok * krok, int(b1) + 1, krok):
        y = _px(poziom, 0, lat)[1]
        d.line([(0, y), (w, y)], fill=MORZE_CIEMNE + (90,), width=max(1, int(r / 40)))
    sh = lad.filter(ImageFilter.GaussianBlur(max(1.0, r / 40)))
    cien = Image.new("RGBA", (w, h), (40, 50, 60, 0))
    cien.putalpha(sh.point(lambda v: v * 90 // 255))
    im.alpha_composite(cien, (int(max(1, r / 60)), int(max(1, r / 45))))
    drobny = poziom == 2
    kind, con = ("gladki", 0.4) if drobny else ("gnieciony", 0.55)
    im.alpha_composite(_papier(lad, LAD, 21 + poziom, kind, con))
    for i, (n, kol) in enumerate(SASIEDZI.items()):
        im.alpha_composite(_papier(sas[n], kol, 51 + poziom + i, kind, con))
        _kontur(im, sas[n], max(1, r / 80), alpha=120)
    # ZSRR: jeden czerwony arkusz; miejsce Litwy zostaje gołym lądem (pod wycinkiem Litwy, widać je, gdy Litwa się odrywa)
    im.alpha_composite(_papier(zsrr, ZSRR_KOLOR, 41 + poziom, kind, con))
    _kontur(im, zsrr, max(1, r / 60), alpha=170)
    _kontur(im, lad, max(1, r / 45))
    return im


@lru_cache(None)
def arkusz(poziom):
    """Arkusz tła poziomu (z dysku albo liczony raz) i jego mipmapy."""
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"lt_tlo_{poziom}_v2.png"  # v2: Rosja na bliskich arkuszach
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
def litwa(wzor="zsrr"):
    """Wycinek Litwy (arkusz Bałtyku, 120 px na jednostkę): wzor „zsrr” — czerwony jak reszta ZSRR, „flaga” — trzy pasy
    flagi Litwy. Zwraca (Sprite, (dł., szer.) lewego górnego rogu wycinka, piksele na jednostkę)."""
    CACHE.mkdir(exist_ok=True)
    poz = 2
    _, (l0, l1, b0, b1), r = POZIOMY[poz]
    m = maski(poz)[2]
    box = m.getbbox()
    pad = 14
    x0, y0, x1, y1 = max(0, box[0] - pad), max(0, box[1] - pad), box[2] + pad, box[3] + pad
    f = CACHE / f"lt_litwa_{wzor}_v1.png"
    if f.exists():
        im = Image.open(f).convert("RGBA")
    else:
        mm = m.crop((x0, y0, x1, y1))
        if wzor == "flaga":
            im = Image.new("RGBA", mm.size, (0, 0, 0, 0))
            hh = mm.size[1]
            for i, kol in enumerate((J.LT_ZOLTY, J.LT_ZIELEN, J.LT_CZERWIEN)):
                pas = Image.new("L", mm.size, 0)
                ImageDraw.Draw(pas).rectangle([0, int(hh * i / 3) - 1, mm.size[0], int(hh * (i + 1) / 3) + 1], fill=255)
                im.alpha_composite(_papier(ImageChops.multiply(mm, pas), kol, 61 + i, "gladki", 0.45))
        else:
            im = _papier(mm, ZSRR_KOLOR, 41 + poz, "gladki", 0.4)
        _kontur(im, mm, 3, alpha=230)
        im.save(f)
    spr = Sprite(im, f"litwa_{wzor}", rim=3, clean=False, pad=0, crop=False)
    return spr, (l0 + x0 / r / C, b1 - y0 / r), r


def _chaikin_otwarty(pts, n=2):
    """Chaikin dla łamanej otwartej (końce zostają na miejscu) albo zamkniętej (pierwszy = ostatni)."""
    if pts[0] == pts[-1]:
        return _chaikin(list(pts), n)
    for _ in range(n):
        out = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            out += [(0.75 * x0 + 0.25 * x1, 0.75 * y0 + 0.25 * y1), (0.25 * x0 + 0.75 * x1, 0.25 * y0 + 0.75 * y1)]
        out.append(pts[-1])
        pts = out
    return pts


@lru_cache(None)
def kontur_zsrr(okno=(-6.0, 80.0, 34.0, 82.0), min_dl=1.5):
    """Granica ZSRR z 1990 r. (republiki i Litwa) w oknie (dł. min, maks, szer. min, maks) — do świecącej linii, która
    biegnie po granicach (reżyser 1.12): krawędzie wielokątów, które nie są wspólne dla dwóch republik, połączone
    w łamane (lon, lat) i wygładzone jak arkusz (Chaikin); krótsze niż min_dl stopni odpadają (drobne wysepki)."""
    kr = dane()
    licz = {}
    for n in REPUBLIKI + ["Lithuania"]:
        for poly in kr[n]:
            pts = [(round(q[0], 4), round(q[1], 4)) for q in poly]
            if pts[0] != pts[-1]:
                pts.append(pts[0])
            for a, b in zip(pts, pts[1:]):
                if a != b:
                    k = (a, b) if a <= b else (b, a)
                    licz[k] = licz.get(k, 0) + 1
    l0, l1, b0, b1 = okno
    w_oknie = lambda q: l0 <= q[0] <= l1 and b0 <= q[1] <= b1  # noqa: E731
    sasiad = {}
    for (a, b), c in licz.items():
        if c == 1 and w_oknie(a) and w_oknie(b):
            sasiad.setdefault(a, []).append(b)
            sasiad.setdefault(b, []).append(a)
    uzyte = set()
    kl = lambda a, b: (a, b) if a <= b else (b, a)  # noqa: E731
    lancuchy = []
    for start in sorted(sasiad, key=lambda q: (len(sasiad[q]) == 2, q)):  # najpierw końce łamanych, potem pętle
        for nb in sasiad[start]:
            if kl(start, nb) in uzyte:
                continue
            ch, cur = [start, nb], nb
            uzyte.add(kl(start, nb))
            while len(sasiad[cur]) == 2:
                dalej = [q for q in sasiad[cur] if kl(cur, q) not in uzyte]
                if not dalej:
                    break
                uzyte.add(kl(cur, dalej[0]))
                cur = dalej[0]
                ch.append(cur)
            lancuchy.append(ch)
    out = []
    for ch in lancuchy:
        dl = sum(math.hypot((b[0] - a[0]) * C, b[1] - a[1]) for a, b in zip(ch, ch[1:]))
        if len(ch) >= 3 and dl >= min_dl:
            out.append(tuple(_chaikin_otwarty(ch)))
    return tuple(out)


def srodek_litwy():
    m = np.asarray(maski(2)[2].reduce(4), np.float32)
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
        potrzeba = self.z * Q
        lvl = 0
        while lvl + 1 < len(mips) and r / 2 ** (lvl + 1) >= potrzeba * 0.9:
            lvl += 1
        im = mips[lvl]
        rr = r / 2 ** lvl
        U0, V0 = l0 * C, -b1
        a = rr / potrzeba
        cx = (self.uc - U0) * rr - (SRODEK[0] + self.dx) * Q * a
        cy = (self.vc - V0) * rr - (SRODEK[1] + self.dy) * Q * a
        return im.transform((ow, oh), Image.AFFINE, (a, 0, cx, 0, a, cy), resample=Image.BILINEAR, fillcolor=MORZE)

    def pokrywa(self, poz):
        _, (l0, l1, b0, b1), r = POZIOMY[poz]
        lo_a, la_a = self.geo(0, 0)
        lo_b, la_b = self.geo(W, H)
        return l0 <= lo_a and lo_b <= l1 and b0 <= la_b and la_a <= b1

    def geo(self, x, y):
        u = self.uc + (x - SRODEK[0] - self.dx) / self.z
        v = self.vc + (y - SRODEK[1] - self.dy) / self.z
        return u / C, -v

    def tlo(self):
        Q = papier.Q
        ow, oh = int(round(W * Q)), int(round(H * Q))
        najlepszy = 0
        for poz in (1, 2):
            if self.pokrywa(poz) and self.z * Q >= POZIOMY[poz - 1][2] * 0.8:
                najlepszy = poz
        im = self._poziom_obraz(najlepszy, ow, oh, Q)
        if najlepszy > 0:
            prog = POZIOMY[najlepszy - 1][2] * 0.8
            k = min(1.0, math.log(self.z * Q / prog) / math.log(1.6))
            if k < 1:
                im = Image.blend(self._poziom_obraz(najlepszy - 1, ow, oh, Q), im, k)
        return np.asarray(im, np.float32) * (1 / 255.0)


def lot(t, klatki):
    """Kamera z listy klatek kluczowych [(t, lon, lat, z)]: łagodny start i hamowanie, powiększenie logarytmicznie."""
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
