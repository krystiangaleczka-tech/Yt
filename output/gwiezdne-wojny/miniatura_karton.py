"""Silnik miniatur „karton w warstwach”: styl obrazów z Gemini, które dobrze się klikają (Buffett, NVIDIA; reżyser
24.12.2026: „zrób te same miniaturki, ale w takim stylu, bo one się dobrze klikają”), rysowany w całości kodem.

Każdy element to osobny kawałek papieru: faktura włókien i zagnieceń, jasna krawędź grubości, cień na tym, co pod spodem,
brzeg cięty albo darty (z widocznym rdzeniem tektury). Z kawałków składają się postacie en face (białe oczy, papierowy nos,
warstwowe włosy, ręce na mosiężnych nitach), wiszące na sznurku kartki z napisem i czerwone szyldy.
Współrzędne: płótno 2000 × 1125, wynik 2560 × 1440. Silnik przeniesiony z filmu o Nintendo (tam powstał); sceny Gwiezdnych wojen są w miniatura_sceny.py.
"""
import math
import random
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

U = 1.28
SZER, WYS = 2560, 1440
CZCIONKA = ("/System/Library/Fonts/Supplemental/Impact.ttf", 0)  # zwarte, ciężkie litery jak na wzorach
PUSZCZAJ = 260  # zapas tekstury wokół płótna


def _rozmyj(a, r):
    """Gauss dla tablicy 0..1 (przez obraz 8-bitowy: dokładność wystarcza na maski i cienie)."""
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def _szum(h, w, skala, seed):
    r = np.random.default_rng(seed)
    a = r.normal(0, 1, (max(3, int(h / skala) + 3), max(3, int(w / skala) + 3))).astype(np.float32)
    im = Image.fromarray(a, "F").resize((w, h), Image.BICUBIC)
    b = np.asarray(im)
    return b / (b.std() + 1e-6)


@lru_cache(None)
def papier():
    """Faktura papieru: drobne włókna i miękkie plamy (średnia 0)."""
    h, w = WYS + PUSZCZAJ, SZER + PUSZCZAJ
    return 0.55 * _szum(h, w, 1.6, 1) + 0.4 * _szum(h, w, 4, 2) + 0.35 * _szum(h, w, 60, 3)


@lru_cache(None)
def gniot():
    """Zagniecenia: płaskie trójkątne pola o różnym nachyleniu z ostrymi grzbietami między nimi (średnia 0)."""
    h, w = WYS + PUSZCZAJ, SZER + PUSZCZAJ
    gh, gw = h // 3, w // 3
    yy, xx = np.mgrid[0:gh, 0:gw].astype(np.float32)
    out = np.zeros((gh, gw), np.float32)
    r = np.random.default_rng(7)
    for n, waga in ((45, 0.7), (190, 0.45), (700, 0.2)):
        px, py = r.uniform(0, gw, n).astype(np.float32), r.uniform(0, gh, n).astype(np.float32)
        d1, d2 = np.full((gh, gw), 1e9, np.float32), np.full((gh, gw), 1e9, np.float32)
        id1 = np.zeros((gh, gw), np.int32)
        wx, wy = _szum(gh, gw, 40, n) * 5, _szum(gh, gw, 40, n + 1) * 5
        for i in range(n):
            d = np.hypot(xx + wx - px[i], yy + wy - py[i])
            bl = d < d1
            d2 = np.where(bl, d1, np.minimum(d2, d))
            id1[bl] = i
            d1 = np.where(bl, d, d1)
        a, s0 = r.uniform(0, math.tau, n), r.normal(0, 0.55, n)
        rozm = math.sqrt(gw * gh / n)
        cien = ((xx - px[id1]) * np.cos(a)[id1] + (yy - py[id1]) * np.sin(a)[id1]) / rozm * 1.5 + s0[id1]
        grzbiet = np.exp(-(d2 - d1) / 1.1)
        out += waga * (cien + grzbiet * np.clip(0.9 * _szum(gh, gw, rozm * 0.9, n + 5), -1.4, 1.4))
    out = np.asarray(Image.fromarray(out.astype(np.float32), "F").resize((w // 5, h // 5), Image.BILINEAR).resize((gw, gh), Image.BICUBIC)) * 0.55 + out * 0.45
    im = Image.fromarray(out.astype(np.float32), "F").resize((w, h), Image.BICUBIC)
    b = np.asarray(im)
    return (b - b.mean()) / b.std()


def gladka(pts, n=10):
    """Zamknięta krzywa Catmulla-Roma przez punkty."""
    m, out = len(pts), []
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    return out


def elipsa(x, y, rx, ry, n=48, a0=0.0, a1=math.tau):
    return [(x + rx * math.cos(a0 + (a1 - a0) * i / n), y + ry * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + (a1 - a0 < 6.28))]


def prost(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def wstega(pts, w0, w1=None):
    """Pasek o szerokości od w0 do w1 wzdłuż łamanej (kreska, zmarszczka, kosmyk)."""
    w1 = w0 if w1 is None else w1
    L, P_ = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        w = (w0 + (w1 - w0) * i / max(1, n - 1)) / 2
        L.append((x + nx * w, y + ny * w))
        P_.append((x - nx * w, y - ny * w))
    return L + P_[::-1]


def luk(p0, p1, p2, n=14):
    """Krzywa kwadratowa od p0 do p2 z punktem ściągającym p1."""
    return [tuple((1 - t) ** 2 * p0[j] + 2 * t * (1 - t) * p1[j] + t * t * p2[j] for j in (0, 1)) for t in [i / n for i in range(n + 1)]]


def kosmyk(p0, p1, p2, w, n=12):
    """Pasmo włosów: grube w środku, ostre na końcu."""
    os_ = luk(p0, p1, p2, n)
    L, P_ = [], []
    for i, (x, y) in enumerate(os_):
        a, b = os_[max(0, i - 1)], os_[min(n, i + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        t = i / n
        ww = w / 2 * (0.55 + 0.9 * t) * (1 - t) ** 0.55 * 1.25
        nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
        L.append((x + nx * ww, y + ny * ww))
        P_.append((x - nx * ww, y - ny * ww))
    return L + P_[::-1]


def ton(k, s):
    return tuple(max(0, min(255, v * s)) for v in k)


class Karton:
    """Warstwa papieru: kawałki kładzione jeden na drugim. Tło ma alfę 1, postać zaczyna od pustej warstwy."""

    def __init__(self, tlo=None):
        self.rgb = np.zeros((WYS, SZER, 3), np.float32) if tlo is None else np.asarray(tlo.convert("RGB").resize((SZER, WYS), Image.LANCZOS), np.float32).copy()
        self.a = np.full((WYS, SZER), 0.0 if tlo is None else 1.0, np.float32)
        self.T = [(1.0, 0.0, 0.0, 0.0, 1.0, 0.0)]
        self.nr = 0

    # ---- układ miejscowy ----
    def wejdz(self, x, y, rot=0.0, s=1.0, lustro=False):
        c, q = math.cos(math.radians(rot)) * s, math.sin(math.radians(rot)) * s
        m = (c * (-1 if lustro else 1), -q, x, q * (-1 if lustro else 1), c, y)
        a, b = self.T[-1], m
        self.T.append((a[0] * b[0] + a[1] * b[3], a[0] * b[1] + a[1] * b[4], a[0] * b[2] + a[1] * b[5] + a[2],
                       a[3] * b[0] + a[4] * b[3], a[3] * b[1] + a[4] * b[4], a[3] * b[2] + a[4] * b[5] + a[5]))
        return self

    def wyjdz(self):
        self.T.pop()

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.wyjdz()

    def pkt(self, x, y):
        m = self.T[-1]
        return m[0] * x + m[1] * y + m[2], m[3] * x + m[4] * y + m[5]

    def odwrot(self, X, Y):
        """Punkt płótna w układzie miejscowym."""
        m = self.T[-1]
        w = m[0] * m[4] - m[1] * m[3]
        x, y = X - m[2], Y - m[5]
        return (m[4] * x - m[1] * y) / w, (-m[3] * x + m[0] * y) / w

    # ---- jeden kawałek papieru ----
    def kawalek(self, pts, kolor, gniot_=0.0, faktura=0.05, rwany=0.0, rdzen=None, rdzen_szer=0.0, rant=2.0, cien=(6, 9, 9, 0.42), grad=0.10,
                gladki=False, alfa=1.0, maska=None, kolor2=None, dziury=()):
        """pts — wielokąt (gladki: krzywa przez punkty); gniot_ — siła zagnieceń; rwany — amplituda darcia brzegu; rdzen — barwa tektury
        widoczna na brzegu szerokości rdzen_szer; kolor2 — barwa u dołu (gradient); dziury — wielokąty wycięte; maska — gotowa
        (tablica, x0, y0) zamiast wielokąta."""
        self.nr += 1
        if maska is None:
            pts = gladka(pts) if gladki else pts
            P_ = [tuple(v * U for v in self.pkt(*p)) for p in pts]
            D = [[tuple(v * U for v in self.pkt(*p)) for p in d] for d in dziury]
            zap = int(rwany * U * 2 + 6)
            x0, y0 = int(min(p[0] for p in P_)) - zap, int(min(p[1] for p in P_)) - zap
            x1, y1 = int(max(p[0] for p in P_)) + zap + 1, int(max(p[1] for p in P_)) + zap + 1
            x0, y0, x1, y1 = max(x0, -200), max(y0, -200), min(x1, SZER + 200), min(y1, WYS + 200)
            if x1 - x0 < 2 or y1 - y0 < 2:
                return
            q = 3
            im = Image.new("L", ((x1 - x0) * q, (y1 - y0) * q), 0)
            d = ImageDraw.Draw(im)
            d.polygon([((x - x0) * q, (y - y0) * q) for x, y in P_], fill=255)
            for dz in D:
                d.polygon([((x - x0) * q, (y - y0) * q) for x, y in dz], fill=0)
            m = np.asarray(im.resize((x1 - x0, y1 - y0), Image.BOX), np.float32) / 255
        else:
            m, x0, y0 = maska
            y1, x1 = y0 + m.shape[0], x0 + m.shape[1]
        h, w = m.shape
        kol = np.broadcast_to(np.array(kolor, np.float32), (h, w, 3)).copy()
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        if kolor2 is not None:
            t = (yy / max(1, h - 1))[..., None]
            kol = kol * (1 - t) + np.array(kolor2, np.float32) * t
        if rwany or rdzen_szer:
            sg = max(2.5, 2.2 * max(rwany, rdzen_szer) * U)
            z = int(sg * 2.5) + 1  # z zapasem: przy krawędzi wycinka rozmycie musi widzieć pustkę, nie powtórzony brzeg
            dd = 2.5 * sg * (_rozmyj(np.pad(m, z), sg)[z:-z, z:-z] - 0.5)  # przybliżona odległość od brzegu, ujemna na zewnątrz
            n1 = np.clip(0.62 * _szum(h, w, 30, self.nr * 3) + 0.4 * _szum(h, w, 9, self.nr * 3 + 1) + 0.12 * _szum(h, w, 2.6, self.nr * 3 + 2), -1.7, 1.7)
            m = np.clip(dd + n1 * rwany * U * 0.42 + 0.5, 0, 1)
            if rdzen is not None:
                n2 = np.clip(0.8 * _szum(h, w, 34, self.nr * 5) + 0.35 * _szum(h, w, 5, self.nr * 5 + 1), -1.5, 1.5)
                wn = np.clip((dd + n1 * rwany * U * 0.42 - rdzen_szer * U * (0.85 + 0.5 * n2)) / 1.6 + 0.5, 0, 1)[..., None]
                kol = np.array(rdzen, np.float32) * (1 - wn) + kol * wn
        r = random.Random(self.nr)
        ox, oy = r.randrange(0, PUSZCZAJ), r.randrange(0, PUSZCZAJ)
        H, W = papier().shape
        iy, ix = (np.arange(h) + y0 + oy) % H, (np.arange(w) + x0 + ox) % W
        sw = 1 + faktura * papier()[np.ix_(iy, ix)]
        if gniot_:
            sw = sw + gniot_ * gniot()[np.ix_(iy, ix)]
        sw = sw - grad * ((xx / w - 0.5) * 0.7 + (yy / h - 0.5) * 1.3)
        kol = kol * sw[..., None]
        if rant:
            k = max(1, round(rant * U * 0.8))
            pm = np.pad(m, k)
            hi = np.clip(m - pm[:h, :w], 0, 1)[..., None]
            lo = np.clip(m - pm[2 * k:, 2 * k:], 0, 1)[..., None]
            kol = kol + (255 - kol) * hi * 0.42
            kol = kol * (1 - 0.36 * lo)
        m = m * alfa
        if cien:
            dx, dy, bl, si = cien
            z = int(bl * U * 2.5 + max(abs(dx), abs(dy)) * U) + 2
            sm = _rozmyj(np.pad(m, z), bl * U) * si
            self._mnoz(1 - sm, x0 - z + round(dx * U), y0 - z + round(dy * U))
        self._na(kol, m, x0, y0)
        return m, x0, y0

    def _okno(self, h, w, x0, y0):
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(SZER, x0 + w), min(WYS, y0 + h)
        if X1 <= X0 or Y1 <= Y0:
            return None
        return (slice(Y0, Y1), slice(X0, X1)), (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0))

    def _mnoz(self, k, x0, y0):
        o = self._okno(*k.shape, x0, y0)
        if o:
            self.rgb[o[0]] *= k[o[1]][..., None]

    def _na(self, kol, m, x0, y0):
        o = self._okno(*m.shape, x0, y0)
        if not o:
            return
        m, c = m[o[1]], np.clip(kol[o[1]], 0, 255)
        a = self.a[o[0]]
        na = m + a * (1 - m)
        self.rgb[o[0]] = (c * m[..., None] + self.rgb[o[0]] * (a * (1 - m))[..., None]) / np.maximum(na, 1e-4)[..., None]
        self.a[o[0]] = na

    def kreska(self, pts, w, kolor, alfa=1.0, w1=None):
        self.kawalek(wstega(pts, w, w1), kolor, rant=0, cien=None, grad=0, faktura=0.03, alfa=alfa)

    def nit(self, x, y, r=11):
        """Mosiężny nit z refleksem."""
        self.kawalek(elipsa(x, y, r, r), (190, 146, 62), rant=2.2, cien=(2, 4, 3, 0.55), grad=0.5, faktura=0.02)
        self.kawalek(elipsa(x - r * 0.28, y - r * 0.32, r * 0.36, r * 0.3), (255, 236, 176), rant=0, cien=None, alfa=0.85, grad=0)

    # ---- składanie warstw ----
    def postaw(self, inna, obrys=13, cien=(12, 16, 18, 0.55), kolor=(248, 245, 238)):
        """Gotowa warstwa (postać) na tę: gruby kartonowy obrys o lekko kanciastych rogach i cień."""
        a = Image.fromarray((np.clip(inna.a, 0, 1) * 255).astype(np.uint8))
        if obrys:
            k = round(obrys * U)
            male = a.resize((SZER // 2, WYS // 2), Image.BOX)
            d = male.filter(ImageFilter.GaussianBlur(k * 0.28)).point(lambda v: 255 if v > 24 else 0)
            for _ in range(max(1, k // 6)):
                d = d.filter(ImageFilter.MaxFilter(5))
            d = d.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.MinFilter(17))  # bez dziurek w obrysie między ręką a głową
            d = np.asarray(d.resize((SZER, WYS), Image.BICUBIC).filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
            ob = np.maximum(np.clip((d - 0.48) * 14 + 0.5, 0, 1), np.asarray(a, np.float32) / 255)
            self.kawalek(None, kolor, maska=(ob, 0, 0), cien=cien, rant=2.5, grad=0.05, faktura=0.035)
        elif cien:
            self._mnoz(1 - _rozmyj(inna.a, cien[2] * U) * cien[3], round(cien[0] * U), round(cien[1] * U))
        self._na(inna.rgb, inna.a, 0, 0)

    def swiatlo(self, x, y, r, kolor, sila, stozek=None):
        """Światło („screen”): plama w (x, y) albo snop z punktu (stozek = kąt, rozwarcie, długość)."""
        if stozek:
            a, roz, dl = stozek
            im = Image.new("L", (SZER // 4, WYS // 4), 0)
            q = U / 4
            p = [(x * q, y * q)] + [((x + dl * math.cos(math.radians(b))) * q, (y + dl * math.sin(math.radians(b))) * q) for b in (a - roz, a + roz)]
            ImageDraw.Draw(im).polygon(p, fill=255)
            g = np.asarray(im.filter(ImageFilter.GaussianBlur(r * q)).resize((SZER, WYS), Image.BICUBIC), np.float32) / 255
            yy = np.mgrid[0:WYS, 0:SZER][0].astype(np.float32)
            g = g * np.clip(1 - np.abs(yy / U - y) / dl, 0, 1)
        else:
            yy, xx = np.mgrid[0:WYS, 0:SZER].astype(np.float32)
            g = np.exp(-(((xx / U - x) ** 2 + (yy / U - y) ** 2) / (r * r)))
        g = (g * sila)[..., None] * np.array(kolor, np.float32) / 255
        self.rgb = self.rgb * (1 + 1.9 * g)  # głównie mnożenie: faktura papieru zostaje, nie robi się mgła
        mx = np.maximum(self.rgb.max(-1, keepdims=True), 1)  # przycinamy jasność, nie kanały: barwa zostaje ta sama
        self.rgb *= (np.minimum(mx, 185) + 60 * (1 - np.exp(-np.maximum(mx - 185, 0) / 60))) / mx
        self.rgb = 255 - (255 - self.rgb) * (1 - np.clip(g * 0.2, 0, 1))

    def winieta(self, sila=0.55, x=1000, y=560, zasieg=1.05):
        yy, xx = np.mgrid[0:WYS, 0:SZER].astype(np.float32)
        d = np.hypot((xx / U - x) / 1000, (yy / U - y) / 800) / zasieg
        self.rgb *= (1 - sila * np.clip(d - 0.35, 0, 1) ** 1.4)[..., None]

    def obraz(self):
        return Image.fromarray(np.clip(self.rgb, 0, 255).astype(np.uint8))


# ───────────────────────── tło ─────────────────────────

def tlo_papier(kolor, kadr=None, udzial=0.45, rozmycie=9, zagniecenia=0.16):
    """Pognieciony papier w barwie sceny; kadr filmu (rozmyty) prześwituje przez niego jako dekoracja."""
    baza = np.broadcast_to(np.array(kolor, np.float32), (WYS, SZER, 3)).copy()
    if kadr is not None:
        f = np.asarray(kadr.convert("RGB").resize((SZER, WYS), Image.LANCZOS).filter(ImageFilter.GaussianBlur(rozmycie * U)), np.float32)
        baza = baza * (1 - udzial) + f * (np.array(kolor, np.float32) / 128 * 0.55 + 0.45) * udzial
    g, p = gniot()[60:60 + WYS, 40:40 + SZER], papier()[60:60 + WYS, 40:40 + SZER]
    baza *= (1 + zagniecenia * g + 0.05 * p)[..., None]
    return Karton(Image.fromarray(baza.clip(0, 255).astype(np.uint8)))


# ───────────────────────── napisy ─────────────────────────

WERSALIK = 0.79  # wysokość wersalika Impact w ułamku stopnia pisma


def _font(cap):
    return ImageFont.truetype(CZCIONKA[0], round(cap * U / WERSALIK), index=CZCIONKA[1])


def szer_napisu(txt, cap):
    return _font(cap).getlength(txt) / U


def litery(k, txt, x, y, cap, kolor, pedzel=0.45, wypukle=False, odstep=0.0):
    """Napis kotwicą w środku (x, y) układu miejscowego (obrót z układu): farba na papierze z przetarciami pędzla albo
    (wypukle) litery wycięte z osobnego papieru, z krawędzią i cieniem."""
    f = _font(cap * math.hypot(k.T[-1][0], k.T[-1][3]))
    od = odstep * cap * U
    w = sum(f.getlength(c) + od for c in txt) - od
    h = cap * U * 1.7
    im = Image.new("L", (round(w + 80), round(h + 80)), 0)
    d = ImageDraw.Draw(im)
    cx = 40.0
    for c in txt:
        d.text((cx, im.height / 2 + cap * U * 0.5), c, font=f, fill=255, anchor="ls")
        cx += f.getlength(c) + od
    rot = -math.degrees(math.atan2(k.T[-1][3], k.T[-1][0]))
    a = np.clip((_rozmyj(np.asarray(im, np.float32) / 255, cap * U * 0.012) - 0.5) * cap * U * 0.05 + 0.5, 0, 1)  # farba zaokrągla rogi
    if pedzel:
        hh, ww = a.shape
        n = np.asarray(Image.fromarray(_szum(hh, ww // 9 + 2, 2.4, len(txt) * 7 + 1).astype(np.float32), "F").resize((ww, hh), Image.BICUBIC))
        n = n + 0.7 * _szum(hh, ww, 30, 5)
        a = a * (1 - pedzel * np.clip((n - 2.35) * 1.5, 0, 1))
        im = Image.fromarray((a * 255).astype(np.uint8))
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    X, Y = k.pkt(x, y)
    m = np.asarray(im, np.float32) / 255
    x0, y0 = round(X * U - im.width / 2), round(Y * U - im.height / 2)
    if wypukle:
        k.kawalek(None, kolor, maska=(m, x0, y0), cien=(5, 8, 5, 0.6), rant=3, grad=0.1, faktura=0.05, gniot_=0.03)
    else:
        k.kawalek(None, kolor, maska=(m, x0, y0), cien=None, rant=0, grad=0, faktura=0.03 if min(kolor) > 200 else 0.07)


def sznurek(k, x0, y0, x1, y1, w=7):
    """Skręcany sznurek z jutą i supełkiem w (x1, y1)."""
    D = math.hypot(x1 - x0, y1 - y0)
    k.kawalek(wstega([(x0, y0), (x1, y1)], w), (150, 118, 80), cien=(4, 6, 4, 0.5), rant=1.5, grad=0)
    ux, uy = (x1 - x0) / D, (y1 - y0) / D
    for i in range(int(D / 9)):
        s = i * 9
        a = (x0 + ux * s - uy * w * 0.45, y0 + uy * s + ux * w * 0.45)
        k.kreska([a, (a[0] + ux * 7 + uy * w * 0.9, a[1] + uy * 7 - ux * w * 0.9)], 1.8, (96, 70, 44), alfa=0.7)
    for dx, dy in ((-15, 17), (13, 21)):
        k.kawalek(wstega(luk((x1, y1), (x1 + dx * 0.9, y1 + 2), (x1 + dx, y1 + dy)), 5, 3), (164, 130, 88), cien=(2, 3, 2, 0.5), rant=1)
    k.kawalek(elipsa(x1, y1, 10, 8), (158, 124, 84), cien=(2, 4, 3, 0.5), rant=1.5)


ZOLTY_P = (255, 200, 36)
KREM, KREM_R, CZERN, CZERWIEN = (240, 229, 203), (250, 243, 224), (30, 27, 27), (196, 28, 32)


def od_lewej(txt, cap, x0, margx=0.3):
    """Środek kartki, której lewy brzeg ma stać w x0."""
    return x0 + szer_napisu(txt, cap) / 2 + margx * cap


def szyld(k, txt, x, y, cap, rot=0.0, papier_=KREM, tusz=CZERN, wiszacy=True, tasma_=(), margx=0.3, margy=0.24, seed=1, sznur_y=-20, skos=0.0):
    """Darta kartka z wielkim napisem wisząca na dwóch sznurkach. (x, y) — środek kartki; tasma_ — rogi z taśmą („lg”, „pg”, „ld”, „pd”);
    skos — pochylenie bocznych ścianek (góra w prawo)."""
    w, h = szer_napisu(txt, cap) + 2 * margx * cap, cap * (1 + 2 * margy)
    r = random.Random(seed)
    with k.wejdz(x, y, rot):
        pts = [(-w / 2 + w * i / 14, -h / 2 + r.uniform(-5, 5)) for i in range(15)] + [(w / 2 + r.uniform(-6, 6), -h / 2 + h * i / 5) for i in range(1, 5)]
        pts += [(w / 2 - w * i / 14, h / 2 + r.uniform(-6, 6)) for i in range(15)] + [(-w / 2 + r.uniform(-6, 6), h / 2 - h * i / 5) for i in range(1, 5)]
        pts = [(a - skos * b, b) for a, b in pts]
        dz = [(-w / 2 + 40 + skos * h * 0.4, -h / 2 + 26), (w / 2 - 40 + skos * h * 0.4, -h / 2 + 26)] if wiszacy else []
        jasny = {KREM: KREM_R, ZOLTY_P: (255, 238, 168)}.get(papier_, (238, 206, 190))
        k.kawalek(pts, papier_, gniot_=0.035, faktura=0.035, rwany=5, rdzen=jasny, rdzen_szer=7, cien=(12, 18, 15, 0.6), rant=2.5, grad=0.08,
                  dziury=[elipsa(a, b, 10, 10) for a, b in dz])
        litery(k, txt, 0, 2, cap, tusz)
        if wiszacy:
            for a, b in dz:
                X, Y = k.pkt(a, b)
                X, Y = k.odwrot(X + (3 if a < 0 else -3), sznur_y)
                sznurek(k, X, Y, a, b - 4)
        for bok in [t for t in tasma_ if len(t) == 1]:
            q = min(1.0, 0.35 + cap / 300)
            tasma(k, (-1 if bok == "l" else 1) * (w / 2 + 26 * q), -h * 0.2, rot=-14 if bok == "l" else 12, w=120 * q, h=42 * q)
        for rog in [t for t in tasma_ if len(t) == 2]:
            tasma(k, (-1 if rog[0] == "l" else 1) * w / 2, (-1 if rog[1] == "g" else 1) * h / 2, rot=(-1 if rog in ("lg", "pd") else 1) * 38)
    return w, h


def tasma(k, x, y, rot, w=120, h=42):
    with k.wejdz(x, y, rot):
        pts = [(-w / 2, -h / 2)] + [(w / 2 + (5 if i % 2 else -3), -h / 2 + h * i / 7) for i in range(8)] + [(-w / 2 + (5 if i % 2 else -3), h / 2 - h * i / 7) for i in range(8)]
        k.kawalek(pts, (226, 208, 158), alfa=0.82, cien=(3, 5, 4, 0.3), rant=1.5, gniot_=0.04, grad=0.02)


# ───────────────────────── postać ─────────────────────────

SKORA, SK_C, SK_CC, NOS = (238, 198, 156), (216, 168, 124), (186, 132, 92), (228, 162, 128)
KRAFT = (190, 150, 104)

OSOBY = {
    "yokoi": dict(wlosy=((42, 38, 42), (66, 60, 66), (30, 27, 31)), fryz="przedzialek", stroj="kombinezon", kolor=(62, 100, 140)),
    "yokoi_81": dict(wlosy=((42, 38, 42), (66, 60, 66), (30, 27, 31)), fryz="przedzialek", stroj="garnitur", kolor=(140, 98, 58), krawat=(52, 100, 146)),
    "yamauchi": dict(wlosy=((30, 28, 34), (52, 48, 58), (22, 20, 25)), fryz="gladkie", stroj="garnitur", kolor=(40, 56, 104), krawat=(196, 34, 36)),
    "yamauchi_80": dict(wlosy=((150, 148, 150), (196, 194, 196), (122, 120, 124)), fryz="gladkie", stroj="garnitur", kolor=(50, 56, 86), krawat=(196, 34, 36),
                        okulary=(122, 78, 38), zmarszczki=True),
}


def _wlosy(k, o, tyl=False):
    a, b, c = o["wlosy"]
    kw = dict(gniot_=0.05, faktura=0.07, cien=(4, 7, 6, 0.5))
    if tyl:
        k.kawalek([(-166, 10), (-178, -110), (-150, -196), (-70, -250), (40, -256), (140, -206), (178, -110), (166, 10), (120, -40), (-120, -40)], c, **kw)
        return
    if o["fryz"] == "przedzialek":  # gęsta grzywka z przedziałkiem i odstającym kosmykiem
        k.kawalek([(-160, 0), (-176, -100), (-158, -178), (-104, -232), (-40, -250), (-52, -200), (-92, -150), (-128, -104), (-142, -40)], a, **kw)
        k.kawalek([(-60, -246), (20, -268), (100, -246), (158, -190), (180, -104), (164, 0), (146, -54), (132, -112), (92, -148), (30, -164), (-30, -170), (-74, -196)], a, **kw)
        for p0, p1, p2, w, kol in (((-46, -222), (-120, -200), (-152, -70), 44, b), ((-52, -238), (-150, -220), (-186, -60), 34, c), ((-50, -226), (-84, -186), (-124, -132), 30, c),
                                   ((-40, -224), (60, -238), (150, -84), 54, b), ((-46, -206), (40, -196), (124, -124), 36, c), ((-30, -248), (110, -262), (188, -70), 34, c), ((-48, -196), (0, -176), (62, -150), 24, b)):
            k.kawalek(kosmyk(p0, p1, p2, w), kol, **kw)
        for p0, p1, p2, w in (((-20, -240), (-24, -290), (6, -312), 34), ((6, -246), (14, -286), (52, -304), 28)):
            k.kawalek(kosmyk(p0, p1, p2, w), a, **kw)
    else:  # zaczesane do tyłu, gładkie, z wysokim czołem
        k.kawalek([(-158, 6), (-176, -96), (-162, -176), (-108, -236), (-20, -262), (80, -250), (150, -200), (178, -110), (160, 6), (146, -46), (136, -106), (106, -152), (40, -172), (-40, -170), (-104, -150), (-134, -104), (-144, -44)], a, **kw)
        for p0, p1, p2, w, kol in (((-128, -122), (-112, -206), (-14, -254), 46, b), ((-70, -160), (-44, -218), (50, -256), 44, c), ((-8, -170), (24, -220), (104, -238), 44, b), ((62, -164), (92, -200), (150, -190), 38, c),
                                   ((-148, -60), (-172, -130), (-128, -210), 32, c), ((150, -60), (176, -120), (150, -186), 30, b), ((112, -146), (140, -160), (172, -120), 24, b)):
            k.kawalek(kosmyk(p0, p1, p2, w), kol, **kw)


def glowa(k, kto, x, y, s, rot=0.0, mina="strach", patrzy=(0, 0), lustro=False):
    """Głowa en face; (x, y) — środek twarzy, s = 1: 460 jednostek od brody do czubka włosów. mina: radosc | strach | placz | szok."""
    o = OSOBY[kto]
    sk = SKORA
    with k.wejdz(x, y, rot, s, lustro):
        _wlosy(k, o, tyl=True)
        for z in (-1, 1):  # uszy
            k.kawalek([(z * 146, -28), (z * 178, -44), (z * 196, -8), (z * 188, 48), (z * 164, 78), (z * 142, 66)], ton(sk, 0.96))
            k.kreska(luk((z * 160, -14), (z * 184, -8), (z * 172, 44)), 5, SK_CC, 0.7, 2)
        k.kawalek([(-150, -110), (-122, -186), (-40, -212), (40, -212), (122, -186), (150, -110), (154, 50), (142, 108), (84, 192), (46, 216), (-46, 216), (-84, 192), (-142, 108), (-154, 50)], sk,
                  cien=(6, 10, 10, 0.5), gniot_=0.018, rant=2.5)
        k.kawalek([(150, -110), (154, 50), (142, 108), (84, 192), (46, 216), (104, 104), (122, 20), (118, -120)], SK_C, alfa=0.45, cien=None, rant=0, grad=0)  # cieniowana strona twarzy
        if o.get("zmarszczki") or mina in ("strach", "placz"):
            for yy, ww in ((-142, 62), (-122, 76), (-104, 50)):
                k.kreska(luk((-ww, yy + 5), (0, yy - 9), (ww, yy + 5)), 3.5, SK_CC, 0.75)
        for z in (-1, 1):  # policzki: bruzdy albo rumieniec
            if mina == "radosc":
                k.kawalek(elipsa(z * 98, 78, 27, 19), (236, 150, 124), alfa=0.55, cien=None, rant=0)
                k.kreska(luk((z * 56, 74), (z * 104, 92), (z * 98, 134)), 4.5, SK_CC, 0.8, 2)
            else:
                k.kawalek(luk((z * 46, 74), (z * 98, 104), (z * 88, 168)) + luk((z * 88, 168), (z * 84, 112), (z * 46, 74)), SK_C, cien=(2, 3, 3, 0.35), rant=1)
        # oczy
        for z in (-1, 1):
            ex, ey = z * 64, -16
            if mina == "radosc":
                k.kreska(luk((ex - 36, ey + 14), (ex, ey - 34), (ex + 36, ey + 14)), 11, CZERN)
                for dy, d in ((6, 16), (18, 12)):
                    k.kreska([(ex + z * 44, ey + dy), (ex + z * (44 + d), ey + dy - 6 + dy * 0.5)], 3, SK_CC, 0.8)
            else:
                ry = 41 if mina in ("strach", "szok") else 34
                k.kawalek(elipsa(ex, ey, 45, ry + 5), SK_C, cien=None, rant=1.5, alfa=0.8)
                k.kawalek(elipsa(ex, ey, 40, ry), (252, 250, 244), cien=(2, 4, 4, 0.5), rant=1.5, faktura=0.02, grad=0.12)
                px, py = ex + patrzy[0], ey + patrzy[1]
                k.kawalek(elipsa(px, py, 16, 17), (52, 32, 24), rant=1, cien=(1, 2, 2, 0.4), faktura=0.02)
                k.kawalek(elipsa(px, py, 8.5, 9), (14, 11, 12), rant=0, cien=None, faktura=0)
                k.kawalek(elipsa(px - 5, py - 6, 4.5, 4.5), (255, 255, 255), rant=0, cien=None, faktura=0)
                if mina == "placz":
                    k.kawalek(elipsa(ex, ey - 6, 46, 38, a0=math.pi, a1=math.tau), sk, cien=(1, 5, 4, 0.45), rant=1.5)  # ciężka powieka
            # brwi
            br = o["wlosy"][0]
            y0 = {"radosc": -82, "strach": -84, "placz": -78, "szok": -96, "zlosc": -74}[mina]
            dw, dz = {"radosc": (0, 6), "strach": (-24, 16), "placz": (-28, 18), "szok": (-4, 6), "zlosc": (26, -20)}[mina]  # wewnętrzny i zewnętrzny koniec
            k.kawalek([(ex - z * 40, y0 + dw - 9), (ex + z * 4, y0 - 15), (ex + z * 48, y0 + dz - 6), (ex + z * 50, y0 + dz + 9), (ex + z * 4, y0 + 7), (ex - z * 40, y0 + dw + 12)], br,
                      faktura=0.09, cien=(2, 5, 4, 0.5))
        if mina in ("strach", "placz"):
            for z in (-1, 1):
                k.kreska(luk((z * 9, -72), (z * 15, -58), (z * 11, -42)), 4, SK_CC, 0.8, 2)
        # okulary
        if o.get("okulary"):
            for z in (-1, 1):
                pts = lambda q: gladka([(z * 64 - q, -16 - q * 0.62), (z * 64, -16 - q * 0.86), (z * 64 + q, -16 - q * 0.62), (z * 64 + q * 1.04, -10), (z * 64 + q * 0.8, -16 + q * 0.74), (z * 64, -16 + q * 0.9), (z * 64 - q * 0.8, -16 + q * 0.74), (z * 64 - q * 1.04, -10)], 6)  # noqa: E731
                k.kawalek(pts(54), (236, 176, 96), alfa=0.16, cien=None, rant=0)
                k.kawalek(pts(60), o["okulary"], dziury=[pts(47)], cien=(4, 8, 5, 0.5), rant=2.5)
                k.kawalek([(z * 120, -34), (z * 160, -40), (z * 160, -22), (z * 120, -16)], ton(o["okulary"], 0.8), cien=(2, 4, 3, 0.5))
            k.kawalek(wstega(luk((-14, -26), (0, -38), (14, -26)), 11), o["okulary"], cien=(2, 4, 3, 0.5))
        if mina == "placz":
            for z, dl in ((-1, 128), (1, 104)):
                x_ = z * 76
                k.kawalek(gladka([(x_ - 10, 24), (x_ + 10, 24), (x_ + 13, 24 + dl * 0.6), (x_ + 20, 24 + dl), (x_, 48 + dl), (x_ - 20, 24 + dl), (x_ - 13, 24 + dl * 0.6)], 6), (124, 196, 244), cien=(3, 5, 4, 0.45), rant=3, faktura=0.03)
                k.kreska([(x_ - 4, 34), (x_ - 5, 12 + dl)], 5, (228, 246, 255), 0.85, 3)
        # nos
        k.kawalek([(-13, -34), (13, -34), (20, 8), (38, 44), (30, 66), (0, 74), (-30, 66), (-38, 44), (-20, 8)], NOS, cien=(5, 9, 7, 0.5), rant=2.5, grad=0.2)
        for z in (-1, 1):
            k.kreska(luk((z * 22, 66), (z * 17, 58), (z * 10, 66)), 4, ton(NOS, 0.62), 0.8)
        # usta
        CIEM, ZAB, JEZ = (72, 18, 22), (252, 248, 238), (206, 92, 88)
        if mina == "radosc":
            gora, dol = luk((-80, 100), (0, 126), (80, 100)), luk((80, 100), (52, 186), (0, 188)) + luk((0, 188), (-52, 186), (-80, 100))[1:]
            k.kawalek(gora + dol, CIEM, cien=None, rant=0)
            k.kawalek(luk((-70, 105), (0, 130), (70, 105)) + luk((62, 124), (0, 154), (-62, 124)), ZAB, cien=(1, 3, 2, 0.4), rant=1.5, faktura=0.02)
            k.kawalek(luk((-42, 178), (0, 142), (42, 178)) + luk((36, 180), (0, 188), (-36, 180)), JEZ, cien=None, rant=1.5)
            k.kreska(luk((-92, 92), (-84, 96), (-78, 106)), 5, SK_CC, 0.9)
            k.kreska(luk((92, 92), (84, 96), (78, 106)), 5, SK_CC, 0.9)
        elif mina == "szok":
            k.kawalek(elipsa(0, 142, 40, 52), CIEM, cien=None, rant=0)
            k.kawalek(elipsa(0, 142, 40, 52, a0=math.pi * 1.13, a1=math.pi * 1.87), ZAB, cien=(1, 3, 2, 0.4), rant=1.5)
            k.kawalek(elipsa(0, 180, 25, 14), JEZ, cien=None, rant=1.5)
        elif mina == "zlosc":  # zaciśnięte zęby
            k.kawalek([(-66, 116), (-30, 106), (30, 106), (66, 116), (62, 164), (28, 172), (-28, 172), (-62, 164)], CIEM, cien=None, rant=0)
            for yy, h in ((112, 24), (140, 24)):
                k.kawalek([(-56, yy + 3), (0, yy), (56, yy + 3), (54, yy + h), (0, yy + h + 3), (-54, yy + h)], ZAB, cien=(1, 2, 2, 0.4), rant=1.5, faktura=0.02)
                for xx in range(-36, 37, 18):
                    k.kreska([(xx, yy + 1), (xx, yy + h)], 2.5, (170, 156, 140), 0.8)
        else:
            k.kawalek([(-66, 176), (-56, 126), (-26, 100), (26, 100), (56, 126), (66, 176), (40, 168), (0, 162), (-40, 168)], CIEM, cien=None, rant=0)
            k.kawalek([(-46, 126), (-23, 105), (23, 105), (46, 126), (22, 122), (-22, 122)], ZAB, cien=(1, 3, 2, 0.4), rant=1.5, faktura=0.02)
            k.kawalek(luk((-42, 167), (0, 128), (42, 167)) + [(0, 161)], JEZ, cien=None, rant=1.5)
            k.kreska(luk((-22, 188), (0, 194), (22, 188)), 4, SK_CC, 0.8)
        _wlosy(k, o)


def tulow(k, kto, x, y, s, rot=0.0, krawat=True):
    """Szyja i tułów; (x, y) — nasada szyi, s jak w głowie. Barki w (±178, 78) układu miejscowego."""
    o = OSOBY[kto]
    kol = o["kolor"]
    dart = dict(rwany=3, rdzen=KRAFT, rdzen_szer=4.5)
    with k.wejdz(x, y, rot, s):
        k.kawalek([(-52, -70), (52, -70), (60, 40), (-60, 40)], SK_C, cien=None)
        k.kawalek([(-70, 14), (70, 14), (166, 40), (212, 86), (222, 240), (206, 720), (-206, 720), (-222, 240), (-212, 86), (-166, 40)], kol, gniot_=0.10, faktura=0.07, cien=(8, 12, 12, 0.5), **dart)
        if o["stroj"] == "garnitur":
            k.kawalek([(-74, 8), (74, 8), (92, 60), (0, 330), (-92, 60)], (246, 243, 234), gniot_=0.05, cien=None)
            k.kawalek([(-22, 38), (22, 38), (15, 76), (-15, 76)], ton(o["krawat"], 0.86), cien=(3, 5, 4, 0.5))
            if krawat:
                k.kawalek([(-14, 74), (14, 74), (34, 240), (0, 288), (-34, 240)], o["krawat"], cien=(4, 6, 6, 0.5), gniot_=0.05)
            for z in (-1, 1):
                k.kawalek([(z * 10, 42), (z * 62, -14), (z * 84, 22), (z * 56, 92)], (252, 250, 243), cien=(3, 6, 5, 0.45))
                k.kawalek([(z * 78, 6), (z * 124, 34), (z * 150, 150), (z * 112, 168), (z * 122, 196), (z * 6, 372), (z * 58, 180)], ton(kol, 1.18 if z < 0 else 1.05), gniot_=0.06, cien=(5, 8, 7, 0.5), **dart)
            k.kawalek([(96, 232), (164, 224), (166, 246), (98, 254)], ton(kol, 0.8), cien=(2, 4, 3, 0.4))
            for yy in (410, 500):
                k.nit(8, yy, 10)
        else:  # kombinezon roboczy
            k.kawalek([(-56, 6), (56, 6), (40, 80), (0, 104), (-40, 80)], (240, 236, 226), cien=None)
            k.kawalek([(-9, 84), (9, 84), (9, 720), (-9, 720)], (206, 200, 186), cien=(2, 3, 3, 0.4))
            for yy in range(100, 700, 15):
                k.kreska([(-7, yy), (7, yy + 4)], 3, (120, 116, 110), 0.8)
            for z in (-1, 1):
                k.kawalek([(z * 8, 96), (z * 70, -10), (z * 112, 34), (z * 92, 118), (z * 34, 142)], ton(kol, 1.2), gniot_=0.07, cien=(5, 8, 7, 0.5), rwany=2.5, rdzen=(196, 212, 226), rdzen_szer=3.5)
                k.kawalek(prost(z * 104 - 40, 210, z * 104 + 40, 300), ton(kol, 0.92), gniot_=0.06, cien=(3, 5, 4, 0.45), rwany=1.5, rdzen=(196, 212, 226), rdzen_szer=3)
                k.kawalek([(z * 104 - 44, 202), (z * 104 + 44, 202), (z * 104 + 44, 226), (z * 104, 240), (z * 104 - 44, 226)], ton(kol, 1.1), cien=(2, 5, 4, 0.5))
                k.nit(z * 104, 224, 6)


def _czlon(k, a, b, w0, w1, kolor, **kw):
    """Człon ręki od a do b: kanciasta kapsuła wystająca za stawy."""
    d = math.hypot(b[0] - a[0], b[1] - a[1])
    with k.wejdz(a[0], a[1], math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))):
        z0, z1 = w0 * 0.55, w1 * 0.5
        k.kawalek([(-z0, -w0 * 0.24), (-z0 * 0.45, -w0 / 2), (d * 0.5, -(w0 + w1) / 4 * 1.05), (d + z1 * 0.5, -w1 / 2), (d + z1, -w1 * 0.22), (d + z1, w1 * 0.24), (d + z1 * 0.5, w1 / 2), (d * 0.5, (w0 + w1) / 4 * 1.03), (-z0 * 0.45, w0 / 2), (-z0, w0 * 0.24)], kolor, **kw)


def dlon(k, x, y, kat, s, poza="otwarta", lustro=False, czesc="cala"):
    """Dłoń: (x, y) — nadgarstek, kat — kierunek palców. otwarta: rozłożone palce; chwyt: palce zagięte na trzymanym przedmiocie
    (czesc = „spod”: sam wnętrz dłoni pod przedmiotem, „palce”: palce na przedmiocie)."""
    kw = dict(cien=(4, 7, 7, 0.62) if poza == "wierzch" else (3, 5, 5, 0.45), rant=2.2, gniot_=0.02)  # dłoń na twarzy: mocniejszy cień, żeby się odcinała

    def palec(x0, y0, a, dl, w):
        b = (x0 + dl * math.cos(math.radians(a)), y0 + dl * math.sin(math.radians(a)))
        k.kawalek(wstega([(x0, y0), b], w * 1.04, w * 0.9)[:2] + [(b[0] + w * 0.42 * math.cos(math.radians(a + t)), b[1] + w * 0.42 * math.sin(math.radians(a + t))) for t in (-75, -35, 0, 35, 75)][::-1] + wstega([(x0, y0), b], w * 1.04, w * 0.9)[2:], SKORA, **kw)
    with k.wejdz(x, y, kat, s, False), k.wejdz(0, 0) as _:
        z = -1 if lustro else 1
        if poza in ("otwarta", "wierzch"):  # wierzch: dłoń zwrócona do głowy, widać kostki zamiast linii dłoni
            for i, (yy, a, dl) in enumerate(((-32, -20, 62), (-11, -6, 76), (11, 7, 72), (31, 20, 56))):
                palec(74, yy, a, dl, 23)
            k.kawalek([(-14, -30), (44, -44), (88, -40), (96, 0), (88, 41), (44, 42), (-14, 30)], SKORA, **kw)
            palec(28, z * 34, z * 62, 58, 26)
            if poza == "otwarta":
                k.kreska(luk((30, z * 22), (52, z * 4), (44, -z * 24)), 4, SK_CC, 0.6)
            else:
                for yy in (-31, -11, 11, 31):
                    k.kreska(luk((74, yy - 6), (68, yy), (74, yy + 6)), 3.5, SK_CC, 0.7)
        else:
            if czesc in ("cala", "spod"):
                k.kawalek([(-14, -32), (40, -46), (86, -42), (98, 0), (86, 42), (40, 44), (-14, 32)], SKORA, **kw)
            if czesc in ("cala", "palce"):
                for yy, dl in ((-37, 62), (-13, 70), (11, 68), (34, 58)):
                    palec(92, yy, 180, dl, 25)
                palec(4, z * 38, -z * 28, 62, 27)


def reka(k, kto, bark, cel, s, zgiecie=1, L=(210, 200), kat_dloni=None, poza="otwarta", lustro=False, czesc="cala", bez_dloni=False, skala_dloni=1.0):
    """Ręka od barku do nadgarstka w `cel` (współrzędne płótna): dwa człony na nitach, biały mankiet i dłoń.
    zgiecie ±1 — na którą stronę wystaje łokieć. Zwraca kąt przedramienia."""
    o = OSOBY[kto]
    kol = o["kolor"]
    L1, L2 = L[0] * s, L[1] * s
    dx, dy = cel[0] - bark[0], cel[1] - bark[1]
    d = min(math.hypot(dx, dy), (L1 + L2) * 0.995)
    a = math.atan2(dy, dx)
    b = math.acos(max(-1, min(1, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    E = (bark[0] + L1 * math.cos(a + zgiecie * b), bark[1] + L1 * math.sin(a + zgiecie * b))
    f = math.atan2(cel[1] - E[1], cel[0] - E[0])
    H = (E[0] + L2 * math.cos(f), E[1] + L2 * math.sin(f))
    dart = dict(gniot_=0.09, faktura=0.07, rwany=3 * s, rdzen=KRAFT if o["stroj"] == "garnitur" else (196, 212, 226), rdzen_szer=4.5 * s, cien=(7, 11, 10, 0.5))
    _czlon(k, bark, E, 104 * s, 88 * s, ton(kol, 1.06), **dart)
    st = math.degrees(f)
    if not bez_dloni:
        dlon(k, H[0], H[1], st if kat_dloni is None else kat_dloni, s * skala_dloni, poza, lustro, czesc)
    man = (246, 243, 234) if o["stroj"] == "garnitur" else ton(kol, 1.3)
    with k.wejdz(H[0], H[1], st, s):
        k.kawalek([(-40, -40), (4, -37), (4, 37), (-40, 40)], man, cien=(4, 6, 5, 0.45), gniot_=0.04)
    kon = (E[0] + (H[0] - E[0]) * 0.80, E[1] + (H[1] - E[1]) * 0.80)
    _czlon(k, E, kon, 90 * s, 74 * s, ton(kol, 1.12), **dart)
    k.nit(*bark, 13 * s)
    k.nit(*E, 13 * s)
    return st, H


def reka_punkty(k, kto, bark, lokiec, nadgarstek, s, **kw):
    """Ręka ułożona wprost przez punkty bark → łokieć → nadgarstek (np. z linii narysowanych przez reżysera na miniaturze)."""
    d = lambda a, b: math.hypot(b[0] - a[0], b[1] - a[1]) / s  # noqa: E731
    v = (lokiec[0] - bark[0]) * (nadgarstek[1] - bark[1]) - (lokiec[1] - bark[1]) * (nadgarstek[0] - bark[0])
    return reka(k, kto, bark, nadgarstek, s, zgiecie=-1 if v > 0 else 1, L=(d(bark, lokiec), d(lokiec, nadgarstek)), **kw)


def kropla(k, x, y, h, rot=0.0, kolor=(150, 212, 250)):
    """Kropla potu z papieru w ciemnej obwódce."""
    with k.wejdz(x, y, rot, h / 100):
        kszt = [(math.sin(t) * (1 - math.cos(t)) / 2 * 36, -50 + (1 - math.cos(t)) * 50) for t in [i / 40 * math.tau for i in range(41)]]
        k.kawalek([(a * 1.32, b * 1.13 + 1) for a, b in kszt], (28, 48, 84), cien=(3, 5, 4, 0.4), rant=0)
        k.kawalek(kszt, kolor, cien=None, rant=3)
        k.kawalek(elipsa(-9, 22, 6, 13), (240, 250, 255), cien=None, rant=0)
