"""Klocki dekoracji szybkiej pracowni (Podręcznik → „Szybka pracownia”, zasada 1).

Wnętrze teatru papierowego składa się z opisu, a nie z rysowania wielokąt po wielokącie: ściana z wzorem, boazerią
i wyciętymi otworami, okno z ramą i widokiem, drzwi, podłoga, obrazy, lampy oraz meble i rzeczy z katalogu. Każdy
klocek ma parametry (wymiary, barwy, wzór, ziarno), więc z tych samych klocków wychodzą różne miejsca; paletę i wzory
podaje film. To silnik (jak papier.py i zestaw.py), nie wycinki innego filmu — Wytyczne 1.33 dalej obowiązują.

Szybkość:
- `sklej()` liczy każdy kawałek papieru tylko w jego prostokącie (silnikowy `stack` liczy go na całym arkuszu), więc
  ściana z setką płytek czy regał z pięćdziesięcioma grzbietami książek składa się w ułamku czasu.
- `@klocek` zapisuje gotowy arkusz na dysku pod kluczem z opisu i kodu klocka: ten sam opis wczytuje się od razu.

Użycie w filmie: `K.ustaw(katalog_wycinkow, "nv")`, potem np.
`K.sciana(w=2300, h=1000, x0=-500, y0=-260, kolor=..., wzor="kratka", otwory=[("okno", (820, 120, 1180, 430))])`.
Klocki zwracają obrazy PIL (RGBA); `spr(nazwa, obraz)` robi z nich wycinek silnika. Meble zwracają też powierzchnie
(blat, półki) do układu sceny.
"""
import functools
import hashlib
import inspect
import json
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, PngImagePlugin

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import zestaw as Z0  # noqa: E402
from papier import Sprite  # noqa: E402

WERSJA = "k1"  # podbić, gdy zmieni się sklej() albo coś, czego klucz klocka nie widzi
KAT = [HERE / "build" / "klocki"]
PRZ = ["kl"]
FONT = str(HERE.parents[1] / "pilot/fonts/Montserrat.ttf")
if not Path(FONT).exists():  # warsztat bez pilot/ (sparse checkout) — font z głównego katalogu repo
    FONT = str(Path(__file__).resolve().parents[2] / "pilot/fonts/Montserrat.ttf")
# Bez pliku Pillow szuka „Montserrat.ttf” w ~/Library/Fonts — tam bywa okrojona kopia (same A, N, S i cyfry), która
# rysuje prostokąty zamiast liter (NVIDIA 16.12.2026: „N□□□□A”, „□□□A”). Brak fontu ma zatrzymać rysunek.
assert Path(FONT).exists(), f"brak fontu {FONT}"
_MEM, _SPR = {}, {}
_NAPISY = []  # stos: dla klocka, który się właśnie rysuje — napisy [(x0, y0, x1, y1, tekst, (w, h) arkusza)]


def ustaw(katalog, przedrostek):
    """Katalog pamięci arkuszy filmu i przedrostek nazw wycinków (Wytyczne 1.33: nazwy własne filmu)."""
    KAT[0] = Path(katalog)
    PRZ[0] = przedrostek


# ---------- barwy ----------

def sh(c, k):
    """Barwa przyciemniona (k < 1) albo rozjaśniona (k > 1)."""
    return tuple(int(max(0, min(255, v * k))) for v in c[:3])


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


# ---------- kształty z prostokątem otaczającym ----------

class Ks:
    """Kształt do wycięcia: r — prostokąt, p — wielokąt, e — elipsa, l — gruba linia (pasek), m — kilka kształtów."""
    __slots__ = ("typ", "dane", "bbox")

    def __init__(self, typ, dane, bbox):
        self.typ, self.dane, self.bbox = typ, dane, bbox

    def rysuj(self, d, s, ox=0.0, oy=0.0):
        t, q = self.typ, self.dane
        if t == "r":
            x0, y0, x1, y1 = q
            d.rectangle([(x0 - ox) * s, (y0 - oy) * s, (x1 - ox) * s - 1, (y1 - oy) * s - 1], fill=255)
        elif t == "p":
            d.polygon([((x - ox) * s, (y - oy) * s) for x, y in q], fill=255)
        elif t == "e":
            cx, cy, rx, ry = q
            d.ellipse([(cx - rx - ox) * s, (cy - ry - oy) * s, (cx + rx - ox) * s, (cy + ry - oy) * s], fill=255)
        elif t == "l":
            pts, wd = q
            d.line([((x - ox) * s, (y - oy) * s) for x, y in pts], fill=255, width=max(1, int(wd * s)), joint="curve")
        else:
            for k in q:
                k.rysuj(d, s, ox, oy)

    def __repr__(self):
        return f"{self.typ}{self.dane!r}"


def R(x0, y0, x1, y1):
    return Ks("r", (round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)), (x0, y0, x1, y1))


def P(pts):
    pts = tuple((round(x, 1), round(y, 1)) for x, y in pts)
    xs, ys = [x for x, _ in pts], [y for _, y in pts]
    return Ks("p", pts, (min(xs), min(ys), max(xs), max(ys)))


def E(cx, cy, rx, ry):
    return Ks("e", (round(cx, 1), round(cy, 1), round(rx, 1), round(ry, 1)), (cx - rx, cy - ry, cx + rx, cy + ry))


def L(pts, wd):
    pts = tuple((round(x, 1), round(y, 1)) for x, y in pts)
    xs, ys = [x for x, _ in pts], [y for _, y in pts]
    return Ks("l", (pts, wd), (min(xs) - wd, min(ys) - wd, max(xs) + wd, max(ys) + wd))


def M(*ks):
    return Ks("m", tuple(ks), (min(k.bbox[0] for k in ks), min(k.bbox[1] for k in ks),
                              max(k.bbox[2] for k in ks), max(k.bbox[3] for k in ks)))


# ---------- klejenie papieru ----------

def _przyklej(base, top, x, y, cien=0.42, off=(2, 3), soft=2.5):
    if cien:
        a = top.getchannel("A").filter(ImageFilter.GaussianBlur(soft)).point(lambda v: int(v * cien))
        bx, by = x + off[0], y + off[1]
        pod = base.getchannel("A").crop((bx, by, bx + top.size[0], by + top.size[1]))
        cs = Image.new("RGBA", top.size, (28, 16, 10, 0))
        cs.putalpha(ImageChops.multiply(a, pod))  # cień tylko na papierze pod spodem
        base.alpha_composite(cs, (bx, by))
    base.alpha_composite(top, (x, y))


def sklej(w, h, parts, seed=0):
    """Jak zestaw.stack: kawałki papieru jeden na drugim, każdy z cieniem — ale każdy liczony w swoim prostokącie.
    part = (kształt Ks, barwa[, opcje]); opcje jak zestaw.piece (kind, edge, rough, contrast, shade) + cien."""
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    for i, part in enumerate(parts):
        k, kol = part[0], part[1]
        o = dict(part[2]) if len(part) > 2 else {}
        cien = o.pop("cien", 0.42)
        edge = o.get("edge", 0)
        x0, y0, x1, y1 = k.bbox
        m = 6 + 2 * edge
        bx0, by0 = max(0, int(x0) - m), max(0, int(y0) - m)
        bx1, by1 = min(int(w), int(math.ceil(x1)) + m), min(int(h), int(math.ceil(y1)) + m)
        if bx1 - bx0 < 2 or by1 - by0 < 2:
            continue
        sd = seed + i * 7
        maska = Z0.rough_mask(lambda d, s, _k=k, _x=bx0, _y=by0: _k.rysuj(d, s, _x, _y), bx1 - bx0, by1 - by0,
                              o.pop("rough", 1.3), sd)
        kaw = Z0.paper(maska, tuple(kol[:3]), o.pop("kind", "gnieciony"), sd, edge=o.pop("edge", 0),
                       contrast=o.pop("contrast", 0.8), shade=o.pop("shade", 0.0))
        _przyklej(im, kaw, bx0, by0, cien)
    return im


def wytnij(im, prostokaty):
    """Otwory (okna, drzwi) wycięte w arkuszu: alfa = 0, żeby było widać plan za ścianą."""
    a = np.asarray(im.getchannel("A")).copy()
    for x0, y0, x1, y1 in prostokaty:
        a[max(0, int(y0)):max(0, int(y1)), max(0, int(x0)):max(0, int(x1))] = 0
    im.putalpha(Image.fromarray(a))
    return im


def warstwa(im, rysuj):
    """Drobne detale rysowane na przezroczystej warstwie i naklejone (słoje, fugi, grzbiety, refleksy)."""
    w = Image.new("RGBA", im.size, (0, 0, 0, 0))
    rysuj(ImageDraw.Draw(w))
    im.alpha_composite(w)
    return im


@functools.lru_cache(None)
def font(sz, waga=700):
    f = ImageFont.truetype(FONT, int(sz))
    try:
        f.set_variation_by_axes([waga])
    except Exception:
        pass
    return f


def napis(d, xy, txt, sz, kol, anchor="mm", waga=700):
    """Napis na arkuszu. Jego prostokąt trafia do metadanych arkusza klocka (`napisy()`), żeby kontrola układu
    sprawdziła, czy napis na dekoracji nie jest ucięty krawędzią kadru ani zasłonięty (Wytyczne 1.36)."""
    f = font(sz, waga)
    d.text(xy, txt, font=f, fill=tuple(kol[:3]) + ((kol[3],) if len(kol) > 3 else (255,)), anchor=anchor)
    if _NAPISY and txt.strip():
        x0, y0, x1, y1 = d.textbbox(xy, txt, font=f, anchor=anchor)
        _NAPISY[-1].append((x0, y0, x1, y1, txt, tuple(d.im.size)))


def napisy(im):
    """Prostokąty napisów narysowanych w klocku (piksele arkusza): [(x0, y0, x1, y1, tekst)]. Tylko napisy rysowane
    wprost na arkuszu tego rozmiaru — napis z kawałka wklejonego gdzie indziej nie ma tu pewnego położenia."""
    try:
        sur = [tuple(n[:5]) for n in json.loads(im.info.get("napisy", "[]")) if len(n) < 7 or tuple(n[5:7]) == im.size]
    except (ValueError, TypeError):
        return []
    out = []  # ten sam tekst dwa razy w jednym miejscu (cień liter i litery) — jeden napis, prostokąt obu
    for x0, y0, x1, y1, txt in sur:
        for j, (a0, b0, a1, b1, t2) in enumerate(out):
            if t2 == txt and x0 < a1 and a0 < x1 and y0 < b1 and b0 < y1:
                out[j] = (min(x0, a0), min(y0, b0), max(x1, a1), max(y1, b1), txt)
                break
        else:
            out.append((x0, y0, x1, y1, txt))
    return out


# ---------- pamięć arkuszy ----------

def klocek(fn):
    """Arkusz klocka z pamięci (RAM, potem dysk) pod kluczem z kodu klocka i jego argumentów."""
    src = inspect.getsource(fn)

    @functools.wraps(fn)
    def wrap(*a, **kw):
        klucz = hashlib.sha1((WERSJA + src + repr(a) + repr(sorted(kw.items()))).encode()).hexdigest()[:18]
        if klucz in _MEM:
            return _MEM[klucz]
        sciezka = KAT[0] / f"{PRZ[0]}-{fn.__name__}-{klucz}.png"
        wynik = None
        if sciezka.exists():
            try:
                wynik = Image.open(sciezka).convert("RGBA")
            except Exception:
                wynik = None
            if wynik is not None and "napisy" not in wynik.info:  # arkusz sprzed zapisu napisów: narysować jeszcze raz
                wynik = None
        if wynik is None:
            _NAPISY.append([])
            try:
                wynik = fn(*a, **kw)
            finally:
                zebrane = _NAPISY.pop()
            zebrane = [list(n[:5]) + list(n[5]) for n in zebrane if n[5] == wynik.size]
            zebrane += [list(n) + list(wynik.size) for n in napisy(wynik) if list(n) + list(wynik.size) not in zebrane]
            wynik.info["napisy"] = json.dumps(zebrane)  # + napisy klocka wewnętrznego, gdy zwrócony arkusz ma jego rozmiar
            meta = PngImagePlugin.PngInfo()
            meta.add_text("napisy", wynik.info["napisy"])
            KAT[0].mkdir(parents=True, exist_ok=True)
            tmp = sciezka.with_suffix(f".{random.randint(0, 10 ** 9)}.tmp.png")
            wynik.save(tmp, pnginfo=meta)
            tmp.replace(sciezka)
        _MEM[klucz] = wynik
        return wynik
    return wrap


def spr(nazwa, im, rim=2, crop=True, pad=2):
    """Wycinek silnika z arkusza klocka (pamiętany po nazwie i rozmiarze arkusza)."""
    k = (nazwa, id(im), rim, crop)
    if k not in _SPR:
        _SPR[k] = Sprite(im, f"{PRZ[0]}-{nazwa}", rim=rim, clean=False, crop=crop, pad=pad)
    return _SPR[k]


# =====================================================================================================================
# ARCHITEKTURA
# =====================================================================================================================

@klocek
def sciana(w, h, kolor, wzor="gladka", wzor_kolor=None, gzyms=None, cokol=None, boazeria=None, otwory=(), seed=1,
           x0=0, y0=0, opaska=None, fuga=None):
    """Ściana sceny jako jeden arkusz w układzie kadru (x0, y0 — gdzie leży lewy górny róg arkusza).
    wzor: gladka | pasy | kratka | cegla | kafle | panele | bloki | romby | kamien | beton | akustyczne | blacha (falista, z rdzą)
    gzyms: (y, barwa) — listwa pod sufitem; cokol: (y, barwa) — listwa przypodłogowa od y do dołu;
    boazeria: (y, barwa, styl) — od y w dół; styl: plyciny | listwy | kafle | gladka;
    otwory: [(rodzaj, (x0, y0, x1, y1)), …] w układzie kadru — rodzaj okno | drzwi | luk | otwor; opaska: barwa opasek."""
    U = lambda x: x - x0  # noqa: E731
    V = lambda y: y - y0  # noqa: E731
    wk = wzor_kolor or sh(kolor, 0.86)
    parts = [(R(0, 0, w, h), kolor, dict(kind="gladki", contrast=0.35, shade=0.05, cien=0))]
    dol_wzoru = V(boazeria[0]) if boazeria else (V(cokol[0]) if cokol else h)
    gora_wzoru = V(gzyms[0]) + 24 if gzyms else 0
    r = random.Random(seed)
    det = []
    if wzor == "cegla":
        for i, y in enumerate(range(int(gora_wzoru), int(dol_wzoru), 30)):
            off = 0 if i % 2 else 34
            for x in range(-68 + off, w, 68):
                c = mix(wk, kolor, r.uniform(0.0, 0.5))
                parts.append((R(x + 2, y + 2, x + 66, y + 28), c, dict(kind="gnieciony", contrast=0.7, rough=1.0, cien=0.25)))
    elif wzor in ("kafle", "akustyczne"):
        b = 56 if wzor == "kafle" else 92
        for y in range(int(gora_wzoru), int(dol_wzoru), b):
            for x in range(0, w, b):
                c = mix(kolor, wk, r.uniform(0.0, 0.35))
                parts.append((R(x + 2, y + 2, x + b - 2, y + b - 2), c, dict(kind="gladki", contrast=0.4, rough=0.8, cien=0.18)))
        if wzor == "akustyczne":
            det.append(("kropki", b))
    elif wzor == "bloki":
        for i, y in enumerate(range(int(gora_wzoru), int(dol_wzoru), 64)):
            off = 0 if i % 2 else 64
            for x in range(-128 + off, w, 128):
                parts.append((R(x + 3, y + 3, x + 125, y + 61), mix(kolor, wk, r.uniform(0.1, 0.5)), dict(kind="gladki", contrast=0.5, cien=0.2)))
    elif wzor == "kamien":
        y = gora_wzoru
        while y < dol_wzoru:
            hh = r.choice((52, 60, 70))
            x = -r.randint(0, 80)
            while x < w:
                ww = r.randint(90, 170)
                parts.append((R(x + 3, y + 3, x + ww - 3, y + hh - 3), mix(kolor, wk, r.uniform(0.0, 0.6)), dict(kind="lisc", contrast=0.5, cien=0.22)))
                x += ww
            y += hh
    elif wzor == "panele":
        for x in range(0, w, 96):
            parts.append((R(x + 2, gora_wzoru, x + 94, dol_wzoru), mix(kolor, wk, r.uniform(0.0, 0.4)), dict(kind="gladki", contrast=0.5, cien=0.2)))
        det.append(("sloje", None))
    elif wzor in ("pasy", "kratka", "romby"):
        det.append((wzor, None))
    elif wzor == "blacha":  # arkusze blachy falistej (po 300 px) z grzbietami co 24 px; zacieki rdzy rysuje det
        for x in range(0, w, 300):
            parts.append((R(x + 1, gora_wzoru, x + 299, dol_wzoru), mix(kolor, wk, r.uniform(0.0, 0.45)), dict(kind="gladki", contrast=0.45, cien=0.25)))
        det.append(("blacha", None))
    elif wzor == "beton":
        det.append(("beton", None))
    if gzyms:
        gy, gk = gzyms
        parts += [(R(0, V(gy) - 30, w, V(gy) + 14), gk, dict(edge=2, shade=0.1)), (R(0, V(gy) + 14, w, V(gy) + 24), sh(gk, 0.78), dict(edge=1))]
    if boazeria:
        by_, bk, styl = boazeria
        parts.append((R(0, V(by_), w, h), bk, dict(edge=2, shade=0.1)))
        parts.append((R(0, V(by_) - 8, w, V(by_) + 8), sh(bk, 0.8), dict(edge=2)))
        if styl == "plyciny":
            for x in range(-20, w, 140):
                parts += [(R(x + 14, V(by_) + 24, x + 126, V(cokol[0] if cokol else by_ + 200) - 20), sh(bk, 1.1), dict(edge=1, cien=0.3)),
                          (R(x + 26, V(by_) + 36, x + 114, V(cokol[0] if cokol else by_ + 200) - 32), sh(bk, 0.9), dict(edge=1, cien=0.3))]
        elif styl == "kafle":
            for y in range(int(V(by_)) + 10, h, 34):
                for x in range(0, w, 34):
                    parts.append((R(x + 2, y + 2, x + 32, y + 32), mix(bk, (255, 255, 255), r.uniform(0.0, 0.12)), dict(kind="gladki", contrast=0.3, rough=0.6, cien=0.15)))
        elif styl == "listwy":
            det.append(("listwy", V(by_)))
    if cokol:
        cy, ck = cokol
        parts.append((R(0, V(cy), w, h), ck, dict(edge=2, shade=0.12)))
    op = opaska or (boazeria[1] if boazeria else sh(kolor, 0.7))
    dziury = []
    for rodzaj, (a0, b0, a1, b1) in otwory:
        u0, v0, u1, v1 = U(a0), V(b0), U(a1), V(b1)
        if rodzaj == "otwor":
            dziury.append((u0, v0, u1, v1))
            continue
        g = 22 if rodzaj != "luk" else 26
        if rodzaj == "luk":
            rr = (u1 - u0) / 2
            parts.append((M(R(u0 - g, v0 + rr, u1 + g, v1), E((u0 + u1) / 2, v0 + rr, rr + g, rr + g)), op, dict(edge=2)))
        else:
            parts.append((R(u0 - g, v0 - g, u1 + g, v1 + (14 if rodzaj == "okno" else 0)), op, dict(edge=2)))
            parts.append((R(u0 - g - 12, v0 - g - 16, u1 + g + 12, v0 - g + 4), sh(op, 0.84), dict(edge=2)))
        if rodzaj == "okno":
            parts.append((R(u0 - g - 14, v1 + 8, u1 + g + 14, v1 + 26), sh(op, 0.86), dict(edge=2)))
        dziury.append((u0, v0, u1, v1) if rodzaj != "luk" else ("luk", u0, v0, u1, v1))
    im = sklej(w, h, parts, seed=seed)

    def rysuj(d):
        rr = random.Random(seed + 3)
        for co, arg in det:
            if co == "pasy":
                for x in range(0, w, 28):
                    d.rectangle([x, gora_wzoru, x + 10, dol_wzoru], fill=sh(wk, 1.0) + (80,))
                    d.line([(x + 19, gora_wzoru), (x + 19, dol_wzoru)], fill=mix(wk, (230, 210, 150), 0.5) + (60,), width=1)
            elif co == "kratka":
                for x in range(0, w, 36):
                    d.line([(x, gora_wzoru), (x, dol_wzoru)], fill=wk + (70,), width=3)
                for y in range(int(gora_wzoru), int(dol_wzoru), 36):
                    d.line([(0, y), (w, y)], fill=wk + (55,), width=2)
            elif co == "romby":
                for y in range(int(gora_wzoru), int(dol_wzoru), 44):
                    for x in range((y // 44) % 2 * 22, w, 44):
                        d.polygon([(x, y - 9), (x + 9, y), (x, y + 9), (x - 9, y)], fill=wk + (90,))
            elif co == "beton":
                for _ in range(w * h // 9000):
                    x, y = rr.randrange(w), rr.randrange(int(gora_wzoru), int(max(gora_wzoru + 1, dol_wzoru)))
                    d.ellipse([x, y, x + rr.randint(2, 5), y + rr.randint(2, 5)], fill=sh(kolor, 0.8) + (70,))
                for y in range(int(gora_wzoru) + 120, int(dol_wzoru), 240):
                    d.line([(0, y), (w, y)], fill=sh(kolor, 0.82) + (90,), width=2)
            elif co == "blacha":
                for x in range(0, w, 24):
                    d.rectangle([x + 2, gora_wzoru, x + 8, dol_wzoru], fill=mix(kolor, (250, 246, 236), 0.35) + (70,))
                    d.rectangle([x + 14, gora_wzoru, x + 21, dol_wzoru], fill=sh(kolor, 0.7) + (80,))
                for x in range(0, w, 300):
                    for y in range(int(gora_wzoru) + 14, int(dol_wzoru), 120):
                        d.ellipse([x + 6, y, x + 11, y + 5], fill=sh(kolor, 0.55) + (200,))
                for _ in range(w // 70):  # zacieki rdzy spod nitów
                    x = rr.randrange(w)
                    y = rr.uniform(gora_wzoru, max(gora_wzoru + 1, dol_wzoru - 120))
                    dl = rr.uniform(40, 160)
                    d.polygon([(x - 4, y), (x + 4, y), (x + 2, y + dl), (x - 1, y + dl)], fill=(150, 82, 40, rr.randint(50, 110)))
            elif co == "kropki":
                for y in range(int(gora_wzoru) + 8, int(dol_wzoru), 9):
                    for x in range((y // 9) % 2 * 4 + 4, w, 9):
                        d.point((x, y), fill=sh(kolor, 0.7) + (120,))
            elif co == "sloje":
                for x in range(0, w, 7):
                    d.line([(x, gora_wzoru), (x + rr.uniform(-3, 3), dol_wzoru)], fill=sh(wk, 0.85) + (40,), width=1)
            elif co == "listwy":
                for x in range(0, w, 22):
                    d.line([(x, arg + 10), (x, h)], fill=sh(boazeria[1], 0.75) + (110,), width=2)
    warstwa(im, rysuj)
    a = np.asarray(im.getchannel("A")).copy()
    for dz in dziury:
        if dz[0] == "luk":
            _, u0, v0, u1, v1 = dz
            rr_ = (u1 - u0) / 2
            m = Image.new("L", im.size, 0)
            md = ImageDraw.Draw(m)
            md.rectangle([u0, v0 + rr_, u1 - 1, v1 - 1], fill=255)
            md.ellipse([u0, v0, u1 - 1, v0 + 2 * rr_], fill=255)
            a[np.asarray(m) > 0] = 0
        else:
            u0, v0, u1, v1 = dz
            a[max(0, int(v0)):max(0, int(v1)), max(0, int(u0)):max(0, int(u1))] = 0
    im.putalpha(Image.fromarray(a))
    return im


@klocek
def okno(w, h, rama, szpr=(2, 2), zaluzja=None, roleta=None, luk=False, refleks=True, seed=3):
    """Rama okna na wymiar otworu: szprosy (kolumny, wiersze), żaluzja (barwa listewek) albo roleta (barwa) u góry."""
    g = 12
    parts = []
    if luk:
        rr = w / 2
        parts.append((L([(g / 2 + math.cos(a) * (rr - g / 2) + rr - g / 2, rr + -math.sin(a) * (rr - g / 2)) for a in np.linspace(0, math.pi, 24)], g), rama, dict(edge=1)))
        parts += [(R(0, rr, g, h), rama, dict(edge=1)), (R(w - g, rr, w, h), rama, dict(edge=1)), (R(0, h - g, w, h), rama, dict(edge=1))]
    else:
        parts += [(R(0, 0, w, g), rama, dict(edge=1)), (R(0, h - g, w, h), rama, dict(edge=1)), (R(0, 0, g, h), rama, dict(edge=1)),
                  (R(w - g, 0, w, h), rama, dict(edge=1))]
    k, wr = szpr
    for i in range(1, k):
        x = w * i / k
        parts.append((R(x - 4, (w / 2 if luk else 0), x + 4, h), rama, dict(edge=1)))
    for j in range(1, wr):
        y = h * j / wr
        parts.append((R(0, y - 4, w, y + 4), rama, dict(edge=1)))
    if zaluzja:
        parts += [(R(8, 8, w - 8, 46), zaluzja, dict(edge=2)), (R(8, 46, w - 8, 52), sh(zaluzja, 0.84), dict(edge=1)),
                  (R(w - 40, 52, w - 37, 150), sh(zaluzja, 0.86)), (E(w - 38.5, 156, 5, 8), sh(zaluzja, 0.86), dict(edge=1))]
    if roleta:
        parts += [(R(8, 8, w - 8, h * 0.32), roleta, dict(kind="gladki", edge=1)), (R(w / 2 - 14, h * 0.32 - 4, w / 2 + 14, h * 0.32 + 6), sh(roleta, 0.7), dict(edge=1))]
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        if zaluzja:
            for y in range(14, 46, 6):
                d.line([(10, y), (w - 10, y)], fill=sh(zaluzja, 0.78) + (200,), width=1)
        if refleks:
            for i in range(k):
                cx = w * (i + 0.5) / k
                cy = h * 0.62
                d.line([(cx - 0.3 * w / k, cy + 0.2 * h), (cx + 0.08 * w / k, cy - 0.22 * h)], fill=(255, 255, 250, 52), width=6)
                d.line([(cx - 0.05 * w / k, cy + 0.24 * h), (cx + 0.25 * w / k, cy - 0.06 * h)], fill=(255, 255, 250, 36), width=3)
    return warstwa(im, rysuj)


@klocek
def drzwi(w, h, kolor, styl="plyciny", klamka=(196, 160, 82), szyba=(212, 220, 214), napis_=None, seed=5):
    """Skrzydło drzwi (zawias z lewej): plyciny | szyba (górna połowa szklana) | gladkie | metal | szklane."""
    parts = [(R(0, 0, w, h), kolor, dict(edge=2, shade=0.12))]
    if styl == "plyciny":
        parts += [(R(22, 24, w - 22, h * 0.46), sh(kolor, 1.12), dict(edge=1)), (R(34, 36, w - 34, h * 0.46 - 12), sh(kolor, 0.9), dict(edge=1)),
                  (R(22, h * 0.52, w - 22, h - 26), sh(kolor, 1.12), dict(edge=1)), (R(34, h * 0.52 + 12, w - 34, h - 38), sh(kolor, 0.9), dict(edge=1))]
    elif styl == "szyba":
        parts += [(R(22, 22, w - 22, h * 0.46), szyba, dict(kind="gladki", edge=2)), (R(22, h * 0.53, w - 22, h - 24), sh(kolor, 1.1), dict(edge=1))]
    elif styl == "szklane":
        parts += [(R(14, 14, w - 14, h - 14), szyba, dict(kind="gladki", edge=2, contrast=0.3))]
    elif styl == "metal":
        parts += [(R(10, h * 0.1, w - 10, h * 0.13), sh(kolor, 0.8)), (R(10, h * 0.85, w - 10, h * 0.88), sh(kolor, 0.8)),
                  (R(w * 0.3, h * 0.2, w * 0.7, h * 0.36), szyba, dict(kind="gladki", edge=1))]
    parts += [(R(w - 36, h * 0.5 - 4, w - 12, h * 0.5 + 4), klamka, dict(edge=1)), (E(w - 24, h * 0.5, 8, 8), klamka, dict(edge=1))]
    im = sklej(w, h, parts, seed)
    if napis_:
        warstwa(im, lambda d: napis(d, (w / 2, h * 0.3), napis_, 22, sh(kolor, 0.45)))
    if styl in ("szyba", "szklane"):
        warstwa(im, lambda d: d.line([(30, h * 0.4), (w * 0.6, 40)], fill=(255, 255, 250, 60), width=6))
    return im


NIEBA = {
    "noc": ((22, 30, 56), (64, 78, 118)), "zmierzch": ((70, 62, 112), (236, 150, 122)), "dzien": ((140, 184, 216), (236, 232, 214)),
    "zima_noc": ((24, 36, 62), (86, 108, 140)), "szary": ((124, 132, 140), (190, 192, 188)), "swit": ((120, 140, 190), (246, 200, 160)),
    "deszcz": ((70, 78, 92), (128, 136, 144)),
}


@klocek
def widok(w, h, rodzaj="miasto", pora="noc", seed=11, akcent=(246, 214, 132)):
    """Widok za oknem (jeden arkusz, plan za ścianą): niebo z gradientem i warstwy krajobrazu z papieru.
    rodzaj: miasto | deby | palmy | parking | snieg | gory | luki | dachy | ulica | pustynia | hala."""
    g, d_ = NIEBA[pora]
    t = np.linspace(0, 1, h)[:, None, None]
    niebo = (np.array(g)[None, None, :] * (1 - t) + np.array(d_)[None, None, :] * t).astype(np.float32)
    lum = Z0.texture("gladki", w, h, seed)[..., None]
    baza = Image.fromarray(np.clip(niebo * (1 + (lum - 1) * 0.5), 0, 255).astype(np.uint8)).convert("RGBA")
    r = random.Random(seed)
    noc = pora in ("noc", "zima_noc", "zmierzch", "deszcz")
    parts, swiatla = [], []
    ziemia = h * 0.78
    if rodzaj in ("miasto", "ulica", "dachy"):
        for plan, (kol, yb, hmin, hmax) in enumerate((((48, 58, 88) if noc else (150, 164, 182), h * 0.82, 0.25, 0.6),
                                                      ((34, 40, 64) if noc else (118, 128, 146), h * 0.92, 0.18, 0.45))):
            x = -r.randint(0, 60)
            while x < w:
                bw = r.randint(70, 150)
                bh = h * r.uniform(hmin, hmax)
                parts.append((R(x, yb - bh, x + bw - 6, h), kol, dict(kind="gladki", contrast=0.5, cien=0.25)))
                for wy in range(int(yb - bh + 14), int(h - 10), 22):
                    for wx in range(int(x + 10), int(x + bw - 16), 18):
                        if r.random() < (0.45 if noc else 0.8):
                            swiatla.append((wx, wy, plan))
                x += bw
        ziemia = h
    elif rodzaj in ("deby", "palmy", "gory", "pustynia", "snieg"):
        kol_wz = {"deby": (96, 120, 78), "palmy": (62, 70, 74) if noc else (120, 140, 96), "gory": (92, 112, 136),
                  "pustynia": (196, 150, 112), "snieg": (206, 214, 226)}[rodzaj]
        if noc:
            kol_wz = sh(kol_wz, 0.55)
        pts = [(0, h)]
        for i in range(0, w + 60, 60):
            pts.append((i, ziemia - (h * 0.32 if rodzaj == "gory" else h * 0.08) * (0.5 + 0.5 * math.sin(i / 97.0 + seed)) - r.uniform(0, 14)))
        pts.append((w, h))
        parts.append((P(pts), kol_wz, dict(kind="lisc", contrast=0.6, edge=2)))
        if rodzaj == "gory":
            for x in range(0, w, 34):
                y = ziemia - r.uniform(0, 30)
                parts.append((P([(x, y - 70), (x + 18, y), (x - 18, y)]), sh((44, 74, 58), 0.6 if noc else 1.0), dict(kind="lisc")))
        if rodzaj == "deby":
            for x in range(-20, w, r.randint(110, 150)):
                y = ziemia - r.uniform(-10, 20)
                parts += [(R(x - 6, y - 70, x + 6, y + 30), (86, 64, 46)),
                          (E(x, y - 100, r.uniform(60, 80), r.uniform(44, 58)), sh((82, 110, 66), 0.6 if noc else 1.0), dict(kind="lisc", edge=2))]
        if rodzaj == "palmy":
            for x in range(30, w, r.randint(170, 230)):
                y = ziemia + 10
                parts.append((L([(x, y), (x + 8, y - 120), (x + 4, y - 230)], 9), (70, 56, 46) if noc else (124, 98, 70)))
                for a in range(0, 360, 45):
                    ex, ey = x + 4 + math.cos(math.radians(a)) * 70, y - 230 + math.sin(math.radians(a)) * 26 + 18
                    parts.append((L([(x + 4, y - 232), ((x + 4 + ex) / 2, min(y - 250, ey - 20)), (ex, ey)], 11), sh((70, 110, 70), 0.5 if noc else 1.0), dict(kind="lisc")))
        if rodzaj == "snieg":
            for x in range(0, w, r.randint(120, 170)):
                y = ziemia + r.uniform(-6, 16)
                bh = r.uniform(70, 110)
                parts += [(R(x, y - bh, x + 110, y + 20), (70, 72, 96) if noc else (150, 120, 104), dict(kind="gladki")),
                          (P([(x - 14, y - bh), (x + 55, y - bh - 54), (x + 124, y - bh)]), (232, 236, 244), dict(kind="gladki", edge=2))]
                for wx in (x + 20, x + 66):
                    swiatla.append((wx, y - bh + 26, 0))
    elif rodzaj == "parking":
        parts.append((R(0, ziemia, w, h), (50, 52, 60) if noc else (120, 120, 124), dict(kind="gladki", contrast=0.4)))
        for x in range(40, w, 230):
            kol = r.choice(((150, 40, 40), (60, 90, 140), (190, 180, 160), (80, 110, 80)))
            parts += [(P([(x, ziemia + 40), (x + 26, ziemia + 10), (x + 120, ziemia + 8), (x + 150, ziemia + 40)]), sh(kol, 0.6 if noc else 1.0)),
                      (R(x - 8, ziemia + 36, x + 168, ziemia + 66), sh(kol, 0.7 if noc else 1.0), dict(edge=1)),
                      (E(x + 24, ziemia + 66, 13, 13), (26, 24, 26)), (E(x + 130, ziemia + 66, 13, 13), (26, 24, 26))]
        for x in range(160, w, 460):
            parts.append((R(x - 3, ziemia - 170, x + 3, ziemia + 40), (60, 60, 66)))
            swiatla.append((x, ziemia - 172, 9))
    elif rodzaj == "luki":
        kam = (214, 190, 150) if not noc else (120, 106, 92)
        parts.append((R(0, h * 0.3, w, h), kam, dict(kind="lisc", contrast=0.5)))
        for x in range(30, w, 150):
            parts.append((M(R(x, h * 0.55, x + 100, h), E(x + 50, h * 0.55, 50, 50)), sh(kam, 0.55), dict(kind="gladki")))
        parts.append((P([(0, h * 0.3), (w / 2, h * 0.12), (w, h * 0.3)]), (170, 72, 52) if not noc else (90, 44, 38), dict(edge=2)))
    elif rodzaj == "hala":
        parts.append((R(0, 0, w, h), (40, 44, 52), dict(kind="gladki")))
    im = sklej(w, h, parts, seed)
    baza.alpha_composite(im)

    def rysuj(d):
        if noc and pora != "zmierzch":
            for _ in range(w * h // 9000):
                x, y = r.randrange(w), r.randrange(int(h * 0.5))
                d.point((x, y), fill=(240, 236, 210, r.randint(90, 200)))
        for x, y, plan in swiatla:
            if plan == 9:
                d.ellipse([x - 9, y - 6, x + 9, y + 6], fill=akcent + (230,))
                continue
            kol = akcent if noc else (170, 190, 206)
            d.rectangle([x, y, x + (8 if plan else 10), y + (10 if plan else 12)], fill=kol + (200 if noc else 150,))
    return warstwa(baza, rysuj)


@klocek
def podloga(w, h, rodzaj="deski", kolor=(150, 110, 74), kolor2=None, seed=7):
    """Pas podłogi między ścianą a rampą (arkusz w×h): deski | parkiet | szachownica | kafle | wykladzina | beton |
    krata (podłoga techniczna) | kamien | asfalt."""
    k2 = kolor2 or sh(kolor, 0.82)
    parts = [(R(0, 0, w, h), kolor, dict(kind="gladki", contrast=0.5, shade=-0.15, cien=0))]
    r = random.Random(seed)
    if rodzaj == "szachownica":
        b = 46
        for i, y in enumerate(range(0, h, b)):
            for j, x in enumerate(range(0, w, b)):
                if (i + j) % 2:
                    parts.append((R(x, y, x + b, y + b), k2, dict(kind="gladki", contrast=0.3, rough=0.6, cien=0.1)))
    elif rodzaj in ("kafle", "kamien", "krata"):
        b = {"kafle": 60, "kamien": 90, "krata": 70}[rodzaj]
        for y in range(0, h, b // 2):
            for x in range(0, w, b):
                parts.append((R(x + 2, y + 2, x + b - 2, y + b // 2 - 2), mix(kolor, k2, r.uniform(0, 0.5)), dict(kind="gladki", contrast=0.3, rough=0.7, cien=0.12)))
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        if rodzaj in ("deski", "parkiet"):
            for y in range(0, h, 16):
                d.line([(0, y), (w, y)], fill=sh(kolor, 0.66) + (120,), width=2)
                for x in range(r.randint(0, 200), w, r.randint(160, 260) if rodzaj == "deski" else 60):
                    d.line([(x, y), (x, y + 16)], fill=sh(kolor, 0.66) + (110,), width=2)
        elif rodzaj == "wykladzina":
            for _ in range(w * h // 40):
                x, y = r.randrange(w), r.randrange(h)
                d.point((x, y), fill=k2 + (90,))
        elif rodzaj == "krata":
            for x in range(0, w, 70):
                for y in range(4, h, 35):
                    for dx in range(10, 60, 9):
                        d.line([(x + dx, y + 6), (x + dx, y + 28)], fill=sh(kolor, 0.6) + (120,), width=2)
        elif rodzaj in ("beton", "asfalt"):
            for _ in range(w * h // 300):
                x, y = r.randrange(w), r.randrange(h)
                d.point((x, y), fill=sh(kolor, r.choice((0.8, 1.2))) + (110,))
    return warstwa(im, rysuj)


# =====================================================================================================================
# NA ŚCIANĘ
# =====================================================================================================================

@klocek
def rama(w, h, rama_kol, motyw="pejzaz", tlo=(236, 228, 206), tekst="", akcent=(178, 70, 56), seed=13):
    """Rama na ścianie: pejzaz | portret | dyplom | plakat | mapa | wykres | lustro | zdjecie | certyfikat."""
    g = max(8, min(w, h) * 0.09)
    parts = [(R(0, 0, w, h), rama_kol, dict(edge=2)), (R(g, g, w - g, h - g), tlo, dict(kind="gladki", edge=1))]
    if motyw == "pejzaz":
        parts += [(P([(g, h * 0.66), (w * 0.35, h * 0.38), (w * 0.6, h * 0.58), (w * 0.8, h * 0.42), (w - g, h * 0.6), (w - g, h - g), (g, h - g)]), (106, 132, 96), dict(kind="lisc")),
                  (E(w * 0.72, h * 0.3, w * 0.08, w * 0.08), (236, 196, 120))]
    elif motyw == "portret":
        parts += [(E(w / 2, h * 0.42, w * 0.18, h * 0.16), (222, 190, 160)), (P([(w * 0.22, h - g), (w * 0.32, h * 0.62), (w * 0.68, h * 0.62), (w * 0.78, h - g)]), akcent)]
    elif motyw in ("dyplom", "certyfikat"):
        parts += [(E(w * 0.7, h * 0.74, w * 0.08, w * 0.08), akcent, dict(edge=1))]
    elif motyw == "mapa":
        parts += [(P([(w * 0.2, h * 0.3), (w * 0.5, h * 0.22), (w * 0.7, h * 0.4), (w * 0.55, h * 0.7), (w * 0.25, h * 0.62)]), (150, 170, 120), dict(kind="lisc"))]
    elif motyw == "zdjecie":
        parts += [(R(g + 6, g + 6, w - g - 6, h * 0.7), mix(akcent, (60, 70, 90), 0.5), dict(kind="gladki")),
                  (E(w * 0.4, h * 0.4, w * 0.1, w * 0.1), (222, 190, 160)), (E(w * 0.62, h * 0.42, w * 0.1, w * 0.1), (222, 190, 160))]
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        if motyw in ("dyplom", "certyfikat"):
            for i, y in enumerate(np.linspace(h * 0.3, h * 0.62, 5)):
                d.line([(w * 0.22, y), (w * (0.78 if i else 0.7), y)], fill=(90, 80, 70, 150), width=2 if i else 4)
        if motyw == "wykres":
            pts = [(g + 8 + i * (w - 2 * g - 16) / 6, h - g - 10 - (h - 2 * g - 20) * v) for i, v in enumerate((0.2, 0.3, 0.25, 0.5, 0.45, 0.7, 0.85))]
            d.line(pts, fill=akcent + (230,), width=4)
        if motyw == "lustro":
            d.line([(g + 10, h * 0.6), (w * 0.5, g + 10)], fill=(255, 255, 255, 80), width=8)
        if tekst:
            napis(d, (w / 2, h * (0.82 if motyw not in ("plakat",) else 0.5)), tekst, max(12, min(w * 0.6 / max(1, len(tekst)) * 1.7, h * 0.16)), (50, 40, 34))
    return warstwa(im, rysuj)


@klocek
def plakat(w, h, tlo, tekst="", kolor_txt=(250, 244, 230), motyw="pasy", akcent=(240, 190, 60), seed=17):
    """Plakat przypięty pinezkami: tło, motyw (pasy | gwiazda | kolo | gora | brak), napis."""
    parts = [(R(0, 0, w, h), tlo, dict(kind="gladki", edge=1))]
    if motyw == "pasy":
        parts += [(P([(0, h * 0.55), (w, h * 0.35), (w, h * 0.45), (0, h * 0.65)]), akcent)]
    elif motyw == "gwiazda":
        c, rr = (w / 2, h * 0.4), w * 0.3
        parts.append((P([(c[0] + math.cos(math.radians(a)) * (rr if i % 2 == 0 else rr * 0.45), c[1] + math.sin(math.radians(a)) * (rr if i % 2 == 0 else rr * 0.45))
                         for i, a in enumerate(range(-90, 270, 36))]), akcent))
    elif motyw == "kolo":
        parts.append((E(w / 2, h * 0.4, w * 0.3, w * 0.3), akcent))
    elif motyw == "gora":
        parts.append((P([(0, h * 0.7), (w * 0.4, h * 0.25), (w * 0.7, h * 0.5), (w, h * 0.35), (w, h), (0, h)]), akcent, dict(kind="lisc")))
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        for x in (8, w - 8):
            d.ellipse([x - 4, 4, x + 4, 12], fill=(200, 50, 40, 255))
        if tekst:
            for i, line in enumerate(tekst.split("\n")):
                napis(d, (w / 2, h * 0.8 + i * h * 0.12), line, max(10, min(h * 0.11, w * 1.5 / max(1, len(line)))), kolor_txt, waga=800)
    return warstwa(im, rysuj)


@klocek
def zegar_tarcza(d, obudowa=(60, 50, 44), tarcza=(240, 234, 218), seed=19):
    """Tarcza zegara ściennego (wskazówki rysuje scena: st.line od środka)."""
    parts = [(E(d / 2, d / 2, d / 2, d / 2), obudowa, dict(edge=2)), (E(d / 2, d / 2, d / 2 - 8, d / 2 - 8), tarcza, dict(kind="gladki"))]
    im = sklej(d + 2, d + 2, parts, seed)

    def rysuj(dr):
        for i in range(12):
            a = math.radians(i * 30)
            r0, r1 = d / 2 - 14, d / 2 - (24 if i % 3 == 0 else 18)
            dr.line([(d / 2 + math.sin(a) * r0, d / 2 - math.cos(a) * r0), (d / 2 + math.sin(a) * r1, d / 2 - math.cos(a) * r1)],
                    fill=(40, 34, 30, 230), width=4 if i % 3 == 0 else 2)
    return warstwa(im, rysuj)


@klocek
def lampa(styl="klosz", kolor=(214, 170, 96), seed=23):
    """Lampa wisząca (arkusz z kablem u góry): klosz | kula | jarzeniowka | stozek | zyrandol."""
    if styl == "jarzeniowka":
        w, h = 300, 70
        parts = [(R(20, 0, 24, 30), (60, 60, 60)), (R(w - 24, 0, w - 20, 30), (60, 60, 60)), (R(0, 30, w, 52), kolor, dict(edge=1)),
                 (R(8, 50, w - 8, 66), (246, 248, 240), dict(kind="gladki"))]
    elif styl == "kula":
        w, h = 120, 220
        parts = [(R(w / 2 - 2, 0, w / 2 + 2, 120), (50, 44, 40)), (E(w / 2, 166, 52, 52), kolor, dict(kind="gladki", edge=2))]
    elif styl == "stozek":
        w, h = 150, 210
        parts = [(R(w / 2 - 2, 0, w / 2 + 2, 120), (50, 44, 40)), (P([(w / 2 - 20, 118), (w / 2 + 20, 118), (w - 6, 200), (6, 200)]), kolor, dict(edge=2)),
                 (E(w / 2, 200, w / 2 - 8, 8), (250, 236, 190), dict(kind="gladki"))]
    else:
        w, h = 170, 230
        parts = [(R(w / 2 - 2, 0, w / 2 + 2, 120), (50, 44, 40)), (P([(w / 2 - 34, 120), (w / 2 + 34, 120), (w - 8, 210), (8, 210)]), kolor, dict(edge=2, shade=0.2)),
                 (R(w / 2 - 10, 110, w / 2 + 10, 124), sh(kolor, 0.7), dict(edge=1))]
    return sklej(w, h, parts, seed)


@klocek
def tablica(w, h, rodzaj="biala", rama_kol=(170, 170, 176), notatki=(), seed=29):
    """Tablica na ścianie: biala | zielona | korek; notatki: [(tekst, x, y, rozmiar, barwa)] w ułamkach (x, y)."""
    tlo = {"biala": (240, 242, 238), "zielona": (54, 86, 70), "korek": (186, 142, 96)}[rodzaj]
    parts = [(R(0, 0, w, h), rama_kol, dict(edge=2)), (R(12, 12, w - 12, h - 12), tlo, dict(kind="gladki" if rodzaj != "korek" else "lisc", contrast=0.4 if rodzaj != "korek" else 0.9)),
             (R(30, h - 14, w - 30, h - 2), sh(rama_kol, 0.8), dict(edge=1))]
    r = random.Random(seed)
    if rodzaj == "korek":
        for _ in range(int(w * h / 9000)):
            x, y = r.uniform(30, w - 90), r.uniform(30, h - 80)
            parts.append((R(x, y, x + r.uniform(50, 80), y + r.uniform(40, 60)), r.choice(((246, 240, 200), (236, 200, 200), (200, 226, 236), (250, 250, 246))), dict(kind="gladki", rough=0.8, cien=0.35)))
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        for t_, fx, fy, sz, kol in notatki:
            napis(d, (fx * w, fy * h), t_, sz, kol, waga=600)
    return warstwa(im, rysuj)


@klocek
def roslina(h, donica=(176, 96, 64), liscie=(74, 120, 70), rodzaj="krzak", seed=31):
    """Roślina w donicy: krzak | palma | fikus | kaktus."""
    w = int(h * 0.8)
    parts = [(P([(w * 0.28, h * 0.7), (w * 0.72, h * 0.7), (w * 0.66, h), (w * 0.34, h)]), donica, dict(edge=2, shade=0.2))]
    r = random.Random(seed)
    if rodzaj == "kaktus":
        parts += [(M(R(w * 0.43, h * 0.2, w * 0.57, h * 0.72), E(w * 0.5, h * 0.2, w * 0.07, w * 0.07)), liscie, dict(edge=1)),
                  (L([(w * 0.45, h * 0.5), (w * 0.3, h * 0.48), (w * 0.3, h * 0.36)], w * 0.08), liscie, dict(edge=1))]
    else:
        n = 9 if rodzaj != "palma" else 7
        for i in range(n):
            a = math.radians(-160 + i * 140 / (n - 1)) if rodzaj != "palma" else math.radians(-170 + i * 160 / (n - 1))
            L_ = h * (0.55 if rodzaj == "palma" else 0.42) * r.uniform(0.75, 1.0)
            ex, ey = w / 2 + math.cos(a) * L_, h * 0.7 + math.sin(a) * L_
            if rodzaj == "palma":
                parts.append((L([(w / 2, h * 0.7), ((w / 2 + ex) / 2, min(ey, h * 0.7) - h * 0.08), (ex, ey)], h * 0.05), mix(liscie, (40, 60, 40), r.random() * 0.4), dict(kind="lisc")))
            else:
                parts.append((E((w / 2 + ex) / 2, (h * 0.7 + ey) / 2, h * 0.12, h * 0.07), mix(liscie, (40, 70, 40), r.random() * 0.5), dict(kind="lisc", edge=1)))
    return sklej(w, h, parts, seed)


# =====================================================================================================================
# MEBLE (arkusz + powierzchnie: {nazwa: (u od, u do, v)} w pikselach arkusza)
# =====================================================================================================================

def _nogi(parts, w, h, y0, kol, gr=16, styl="proste"):
    if styl == "metal":
        parts += [(R(18, y0, 18 + gr * 0.6, h), kol), (R(w - 18 - gr * 0.6, y0, w - 18, h), kol)]
    else:
        parts += [(R(16, y0, 16 + gr, h), kol, dict(edge=1, shade=0.2)), (R(w - 16 - gr, y0, w - 16, h), kol, dict(edge=1, shade=0.2))]


@klocek
def _biurko(w, h, drewno, styl, blat, uchwyt, seed):
    parts = [(R(0, 0, w, 22), blat, dict(edge=2)), (R(4, 20, w - 4, 30), sh(blat, 0.75), dict(edge=1))]
    if styl == "metal":
        parts += [(R(10, 30, w - 10, h * 0.55), drewno, dict(edge=1, shade=0.15))]
        _nogi(parts, w, h, 30, sh(drewno, 0.7), 14, "metal")
    elif styl == "recepcja":
        parts += [(R(0, 30, w, h), drewno, dict(edge=2, shade=0.2))]
        for x in range(30, w - 40, 90):
            parts.append((R(x, 50, x + 60, h - 20), sh(drewno, 1.1), dict(edge=1)))
    else:
        ws = min(170, w * 0.36)
        parts += [(R(10, 30, ws, h), drewno, dict(edge=2, shade=0.18)), (R(w - ws, 30, w - 10, h), drewno, dict(edge=2, shade=0.18)),
                  (R(ws, 30, w - ws, 70), sh(drewno, 0.88), dict(edge=1))]
        for x0 in (10, w - ws):
            for y in np.linspace(44, h - 30, 4)[:3]:
                parts += [(R(x0 + 10, y, x0 + ws - 20, y + (h - 70) / 3.6), sh(drewno, 1.08), dict(edge=1, cien=0.3)),
                          (R(x0 + ws / 2 - 22, y + 12, x0 + ws / 2 + 2, y + 18), uchwyt, dict(edge=1, cien=0.3))]
    return sklej(w, h, parts, seed)


def biurko(w=460, h=230, drewno=(110, 72, 48), styl="szuflady", blat=None, uchwyt=(200, 168, 96), seed=41):
    """Biurko od frontu: szuflady (dwie kolumny) | metal (blat na nogach) | recepcja (pełny front w płyciny)."""
    return _biurko(w, h, drewno, styl, blat or sh(drewno, 1.15), uchwyt, seed), {"blat": (0, w, 2)}


@klocek
def _stol(w, h, blat, nogi, obrus, styl, seed):
    parts = []
    if obrus:
        parts += [(P([(0, 0), (w, 0), (w + 6, h * 0.45), (-6, h * 0.45)]), obrus, dict(kind="gladki", edge=2, shade=0.2))]
        _nogi(parts, w, h, h * 0.42, nogi, 14)
    elif styl == "kolumna":
        parts += [(R(w / 2 - 14, 20, w / 2 + 14, h - 14), nogi, dict(edge=1, shade=0.2)), (P([(w / 2 - 70, h), (w / 2 + 70, h), (w / 2 + 40, h - 16), (w / 2 - 40, h - 16)]), nogi, dict(edge=1))]
    else:
        _nogi(parts, w, h, 18, nogi, 16, styl)
        parts.append((R(10, 18, w - 10, 38), sh(blat, 0.8), dict(edge=1)))
    parts.insert(0, (R(0, 0, w, 20), blat, dict(edge=2)))
    return sklej(w, h, parts, seed)


def stol(w=440, h=180, blat=(150, 110, 74), nogi=None, obrus=None, styl="proste", seed=43):
    """Stół: proste | metal | kolumna (jedna noga, bar); obrus — barwa obrusu zwisającego z blatu."""
    return _stol(w, h, blat, nogi or sh(blat, 0.75), obrus, styl, seed), {"blat": (0, w, 2)}


@klocek
def _regal(w, h, drewno, polki, ksiazki, seed):
    parts = [(R(0, 0, w, h), sh(drewno, 0.55), dict(edge=2)), (R(0, 0, 18, h), drewno, dict(edge=2)), (R(w - 18, 0, w, h), drewno, dict(edge=2)),
             (R(0, 0, w, 20), drewno, dict(edge=2))]
    r = random.Random(seed)
    ys = [20 + (h - 40) * (i + 1) / polki for i in range(polki)]
    prev = 20
    for y in ys:
        if ksiazki:
            x = 22
            while x < w - 40:
                bw = r.randint(12, 24)
                bh = (y - prev) * r.uniform(0.62, 0.92)
                if r.random() < 0.12:
                    x += r.randint(10, 30)
                    continue
                kol = r.choice(ksiazki)
                if r.random() < 0.1 and x < w - 90:  # leżący stos
                    for j in range(3):
                        parts.append((R(x, y - 14 * (j + 1), x + 60, y - 14 * j - 1), r.choice(ksiazki), dict(edge=1, cien=0.25)))
                    x += 64
                    continue
                parts.append((R(x, y - bh, x + bw, y), kol, dict(edge=1, cien=0.25, kind="gladki")))
                x += bw + 1
        parts.append((R(0, y, w, y + 16), drewno, dict(edge=2)))
        prev = y + 16
    return sklej(w, h, parts, seed)


def regal(w=300, h=520, drewno=(112, 78, 52), polki=4, ksiazki=((150, 50, 44), (50, 80, 120), (60, 100, 70), (200, 170, 100), (110, 70, 110), (220, 210, 190)), seed=47):
    """Regał z książkami (ksiazki=None — puste półki na rzeczy); powierzchnie: polka1 (najwyższa) … polkaN."""
    im = _regal(w, h, drewno, polki, tuple(ksiazki) if ksiazki else None, seed)
    pows = {f"polka{i + 1}": (18, w - 18, 20 + (h - 40) * (i + 1) / polki) for i in range(polki)}
    return im, pows


@klocek
def krzeslo(h=300, kolor=(120, 80, 52), styl="drewno", bok=False, seed=53):
    """Krzesło od frontu (bok=True — z boku): drewno | biurowe | skora | metal | stolek."""
    w = int(h * (0.5 if not bok else 0.55))
    parts = []
    if styl == "stolek":
        w = int(h * 0.45)
        parts += [(E(w / 2, 14, w / 2, 14), kolor, dict(edge=2)), (R(w / 2 - 6, 20, w / 2 + 6, h - 12), (190, 190, 196), dict(edge=1)),
                  (P([(w / 2 - 50, h), (w / 2 + 50, h), (w / 2 + 34, h - 12), (w / 2 - 34, h - 12)]), (170, 170, 176), dict(edge=1))]
        return sklej(w, h, parts, seed)
    siedz = h * 0.55
    if styl == "biurowe":
        parts += [(R(w * 0.12, 0, w * 0.88, siedz - 30), kolor, dict(edge=2, shade=0.2)), (R(w * 0.45, siedz - 34, w * 0.55, siedz), (60, 60, 66)),
                  (R(0, siedz, w, siedz + 30), kolor, dict(edge=2)), (R(w / 2 - 6, siedz + 30, w / 2 + 6, h - 16), (70, 70, 76)),
                  (P([(4, h - 8), (w - 4, h - 8), (w / 2 + 6, h - 22), (w / 2 - 6, h - 22)]), (70, 70, 76)), (E(10, h - 6, 7, 6), (30, 30, 30)), (E(w - 10, h - 6, 7, 6), (30, 30, 30))]
    else:
        oparcie = kolor if styl != "skora" else sh(kolor, 1.05)
        parts += [(R(6, 0, w - 6, siedz - 6), oparcie, dict(edge=2, shade=0.18)) if styl == "skora" else (R(6, 0, w - 6, 26), kolor, dict(edge=2)),
                  (R(6, 0, 20, siedz), kolor, dict(edge=1)), (R(w - 20, 0, w - 6, siedz), kolor, dict(edge=1)),
                  (R(0, siedz, w, siedz + 22), sh(kolor, 1.1), dict(edge=2))]
        if styl == "drewno":
            parts.append((R(20, siedz * 0.45, w - 20, siedz * 0.45 + 16), kolor, dict(edge=1)))
        _nogi(parts, w, h, siedz + 20, sh(kolor, 0.8), 12, "metal" if styl == "metal" else "proste")
    return sklej(w, h, parts, seed)


@klocek
def _fotel(w, h, kolor, nogi, seed):
    parts = [(R(w * 0.12, 0, w * 0.88, h * 0.62), kolor, dict(edge=2, shade=0.2)), (R(0, h * 0.3, w * 0.2, h * 0.8), sh(kolor, 0.9), dict(edge=2)),
             (R(w * 0.8, h * 0.3, w, h * 0.8), sh(kolor, 0.9), dict(edge=2)), (R(w * 0.16, h * 0.56, w * 0.84, h * 0.8), sh(kolor, 1.1), dict(edge=2)),
             (R(w * 0.06, h * 0.8, w * 0.12, h), nogi), (R(w * 0.88, h * 0.8, w * 0.94, h), nogi)]
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        for x in np.linspace(w * 0.25, w * 0.75, 4):
            for y in np.linspace(h * 0.1, h * 0.45, 3):
                d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=sh(kolor, 0.6) + (200,))
    return warstwa(im, rysuj)


def fotel(w=240, h=320, kolor=(150, 96, 60), nogi=(60, 44, 34), seed=59):
    """Fotel z pikowanym oparciem od frontu; powierzchnia: siedzisko."""
    return _fotel(w, h, kolor, nogi, seed), {"siedzisko": (w * 0.16, w * 0.84, h * 0.56)}


@klocek
def _loza(w, h, winyl, rama_kol, seed):
    parts = [(R(0, 0, w, h * 0.62), winyl, dict(edge=2, shade=0.2)), (R(0, h * 0.58, w, h * 0.76), sh(winyl, 1.12), dict(edge=2)),
             (R(0, h * 0.76, w, h), rama_kol, dict(edge=2)), (R(0, 0, w, 12), sh(rama_kol, 1.2), dict(edge=1))]
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        for x in np.linspace(30, w - 30, max(2, int(w / 60))):
            d.line([(x, 18), (x, h * 0.56)], fill=sh(winyl, 0.72) + (160,), width=3)
    return warstwa(im, rysuj)


def loza(w=520, h=300, winyl=(186, 44, 44), rama_kol=(200, 200, 206), seed=61):
    """Ława loży baru (oparcie z przeszyciami, siedzisko); powierzchnia: siedzisko."""
    return _loza(w, h, winyl, rama_kol, seed), {"siedzisko": (10, w - 10, h * 0.6)}


@klocek
def _lada(w, h, front, blat, chrom, seed):
    parts = [(R(0, 0, w, 24), blat, dict(edge=2)), (R(0, 22, w, 32), chrom, dict(kind="gladki", edge=1)), (R(6, 32, w - 6, h), front, dict(edge=2, shade=0.2))]
    for x in range(20, w - 60, 120):
        parts.append((R(x, 52, x + 100, h - 18), sh(front, 1.1), dict(edge=1, cien=0.3)))
    parts.append((R(6, h - 16, w - 6, h), chrom, dict(kind="gladki")))
    return sklej(w, h, parts, seed)


def lada(w=700, h=230, front=(200, 60, 52), blat=(236, 230, 214), chrom=(200, 204, 212), seed=67):
    """Lada (bar, sklep, recepcja) od frontu; powierzchnia: blat."""
    return _lada(w, h, front, blat, chrom, seed), {"blat": (0, w, 2)}


@klocek
def _lozko(w, h, rama_kol, koc, poduszka, seed):
    parts = [(R(0, 0, 26, h), rama_kol, dict(edge=2)), (R(0, 0, 40, h * 0.3), rama_kol, dict(edge=2)),
             (R(20, h * 0.36, w - 10, h * 0.64), (232, 230, 222), dict(kind="gladki", edge=2)),
             (E(110, h * 0.34, 70, 30), poduszka, dict(kind="gladki", edge=2)),
             (P([(170, h * 0.34), (w - 4, h * 0.3), (w, h * 0.78), (160, h * 0.8)]), koc, dict(edge=2, shade=0.2)),
             (R(20, h * 0.74, w - 10, h * 0.84), sh(rama_kol, 0.9), dict(edge=2)), (R(26, h * 0.84, 44, h), rama_kol), (R(w - 34, h * 0.84, w - 16, h), rama_kol)]
    return sklej(w, h, parts, seed)


def lozko(w=620, h=260, rama_kol=(130, 92, 64), koc=(196, 152, 60), poduszka=(240, 236, 226), seed=71):
    """Łóżko z boku: wezgłowie z lewej, koc w kratę po prawej; powierzchnia: materac."""
    return _lozko(w, h, rama_kol, koc, poduszka, seed), {"materac": (40, w - 20, h * 0.34)}


@klocek
def _szafka(w, h, kolor, szuflady, uchwyt, seed):
    parts = [(R(0, 0, w, h), kolor, dict(edge=2, shade=0.16)), (R(0, 0, w, 14), sh(kolor, 1.15), dict(edge=1))]
    for i in range(szuflady):
        y0 = 20 + (h - 30) * i / szuflady
        y1 = 20 + (h - 30) * (i + 1) / szuflady - 8
        parts += [(R(10, y0, w - 10, y1), sh(kolor, 1.08), dict(edge=1, cien=0.3)), (R(w / 2 - 24, y0 + 14, w / 2 + 24, y0 + 22), uchwyt, dict(edge=1, cien=0.3)),
                  (R(w / 2 - 16, y0 + 30, w / 2 + 16, y0 + 44), (236, 230, 210), dict(kind="gladki", cien=0.2))]
    return sklej(w, h, parts, seed)


def szafka(w=180, h=340, kolor=(150, 156, 160), szuflady=4, uchwyt=(90, 90, 96), seed=73):
    """Szafka na akta z szufladami (etykiety); powierzchnia: blat."""
    return _szafka(w, h, kolor, szuflady, uchwyt, seed), {"blat": (0, w, 2)}


@klocek
def szafa_serwer(w=200, h=560, kolor=(38, 42, 50), panel=(64, 70, 82), dioda=(90, 230, 120), seed=79):
    """Szafa serwerowa od frontu: kasety z kratką i rzędem diod (mruganie diod dorysowuje scena)."""
    parts = [(R(0, 0, w, h), kolor, dict(edge=2, shade=0.15))]
    for y in range(24, h - 30, 46):
        parts += [(R(12, y, w - 12, y + 40), panel, dict(edge=1, cien=0.3, kind="gladki"))]
    im = sklej(w, h, parts, seed)

    def rysuj(d):
        for y in range(24, h - 30, 46):
            for x in range(22, w - 70, 8):
                d.line([(x, y + 8), (x, y + 32)], fill=sh(panel, 0.6) + (200,), width=2)
            for j in range(4):
                d.ellipse([w - 60 + j * 10, y + 16, w - 54 + j * 10, y + 22], fill=dioda + (220,))
    return warstwa(im, rysuj)


@klocek
def _mownica(w, h, kolor, akcent, seed):
    parts = [(P([(0, 0), (w, 0), (w - 16, h), (16, h)]), kolor, dict(edge=2, shade=0.2)), (R(-4 + 4, 0, w, 18), sh(kolor, 1.2), dict(edge=1)),
             (R(w * 0.3, h * 0.25, w * 0.7, h * 0.45), akcent, dict(edge=1))]
    return sklej(w, h, parts, seed)


def mownica(w=200, h=300, kolor=(110, 76, 52), akcent=(200, 170, 90), seed=83):
    """Mównica (pulpit wykładowcy) od frontu; powierzchnia: pulpit."""
    return _mownica(w, h, kolor, akcent, seed), {"pulpit": (0, w, 2)}


@klocek
def sztaluga(w=300, h=560, drewno=(140, 104, 70), seed=89):
    """Sztaluga (trzy nogi, półka): tablicę albo plakat kładzie scena na wysokości półki h·0,62."""
    parts = [(L([(w * 0.2, h), (w * 0.5, 0)], 14), drewno, dict(edge=1)), (L([(w * 0.8, h), (w * 0.5, 0)], 14), drewno, dict(edge=1)),
             (L([(w * 0.5, 30), (w * 0.52, h)], 12), sh(drewno, 0.8)), (R(w * 0.08, h * 0.62, w * 0.92, h * 0.62 + 16), drewno, dict(edge=2))]
    return sklej(w, h, parts, seed)


# =====================================================================================================================
# RZECZY
# =====================================================================================================================

@klocek
def monitor(w=200, h=180, obudowa=(212, 206, 190), ekran=(40, 60, 54), styl="crt", seed=97):
    """Monitor: crt (głęboki, beżowy) | lcd (płaski na nóżce); zawartość ekranu dorysowuje scena (plan +0,001)."""
    if styl == "lcd":
        parts = [(R(0, 0, w, h * 0.78), obudowa, dict(edge=2)), (R(8, 8, w - 8, h * 0.78 - 8), ekran, dict(kind="gladki", contrast=0.3)),
                 (R(w / 2 - 10, h * 0.78, w / 2 + 10, h * 0.94), obudowa), (R(w / 2 - 50, h * 0.94, w / 2 + 50, h), obudowa, dict(edge=1))]
    else:
        parts = [(R(w * 0.1, h * 0.12, w * 0.9, h * 0.86), sh(obudowa, 0.88), dict(edge=2)), (R(0, 0, w, h * 0.82), obudowa, dict(edge=2, shade=0.1)),
                 (R(w * 0.1, h * 0.08, w * 0.9, h * 0.68), ekran, dict(kind="gladki", contrast=0.3, edge=1)),
                 (R(w * 0.25, h * 0.82, w * 0.75, h), sh(obudowa, 0.85), dict(edge=1)), (E(w * 0.84, h * 0.75, 5, 5), (90, 200, 110))]
    im = sklej(w, h, parts, seed)
    return warstwa(im, lambda d: d.line([(w * 0.18, h * 0.5), (w * 0.4, h * 0.14)], fill=(255, 255, 255, 40), width=6))


def ekran_monitora(w=200, h=180, styl="crt"):
    """Prostokąt ekranu (x0, y0, x1, y1) na arkuszu monitora — tam scena kładzie obraz ekranu."""
    return (8, 8, w - 8, h * 0.78 - 8) if styl == "lcd" else (w * 0.1, h * 0.08, w * 0.9, h * 0.68)


@klocek
def komputer(w=110, h=230, kolor=(214, 208, 192), otwarty=False, seed=101):
    """Obudowa PC (wieża) od boku; otwarty — zdjęty bok, widać płytę i gniazda kart (karty kładzie scena)."""
    parts = [(R(0, 0, w, h), kolor, dict(edge=2, shade=0.12))]
    if otwarty:
        parts += [(R(8, 8, w - 8, h - 8), (46, 90, 62), dict(kind="gladki", edge=1)), (R(16, 30, w - 30, 64), (190, 190, 196), dict(edge=1)),
                  (R(16, 110, w - 16, 118), (30, 30, 34)), (R(16, 150, w - 16, 158), (30, 30, 34))]
    else:
        parts += [(R(10, 16, w - 10, 40), sh(kolor, 0.9), dict(edge=1)), (R(10, 48, w - 10, 70), sh(kolor, 0.9), dict(edge=1)), (E(w / 2, h - 40, 9, 9), sh(kolor, 0.8))]
    return sklej(w, h, parts, seed)


@klocek
def laptop(w=200, h=140, kolor=(64, 66, 74), ekran=(150, 190, 210), otwarty=True, seed=103):
    """Laptop z boku-z przodu: klapa uchylona (otwarty) albo zamknięty płaski."""
    if not otwarty:
        return sklej(w, 24, [(R(0, 4, w, 22), kolor, dict(edge=2))], seed)
    parts = [(P([(w * 0.12, 0), (w * 0.88, 0), (w * 0.84, h * 0.72), (w * 0.16, h * 0.72)]), kolor, dict(edge=2)),
             (P([(w * 0.18, 8), (w * 0.82, 8), (w * 0.79, h * 0.66), (w * 0.21, h * 0.66)]), ekran, dict(kind="gladki", contrast=0.3)),
             (P([(w * 0.12, h * 0.72), (w * 0.88, h * 0.72), (w, h), (0, h)]), sh(kolor, 1.15), dict(edge=2))]
    return sklej(w, h, parts, seed)


@klocek
def telefon(w=150, h=90, kolor=(40, 38, 36), styl="tarcza", seed=107):
    """Telefon stacjonarny: tarcza (z lat 80.) | przyciski; słuchawkę kładzie scena osobno (sluchawka())."""
    parts = [(P([(w * 0.1, h * 0.35), (w * 0.9, h * 0.35), (w, h), (0, h)]), kolor, dict(edge=2, shade=0.2))]
    if styl == "tarcza":
        parts += [(E(w / 2, h * 0.68, h * 0.26, h * 0.22), sh(kolor, 1.5), dict(edge=1)), (E(w / 2, h * 0.68, h * 0.1, h * 0.08), (230, 226, 210))]
    else:
        parts += [(R(w * 0.3, h * 0.5, w * 0.7, h * 0.9), sh(kolor, 1.4), dict(edge=1))]
    parts += [(R(w * 0.06, h * 0.2, w * 0.2, h * 0.4), kolor), (R(w * 0.8, h * 0.2, w * 0.94, h * 0.4), kolor)]
    return sklej(w, h, parts, seed)


@klocek
def sluchawka(w=180, h=50, kolor=(40, 38, 36), seed=109):
    """Słuchawka telefonu (poziomo; chwyt w środku)."""
    return sklej(w, h, [(M(R(30, 12, w - 30, 30), E(26, 26, 26, 22), E(w - 26, 26, 26, 22)), kolor, dict(edge=2))], seed)


@klocek
def kubek(h=60, kolor=(236, 232, 222), pasek=None, para_=False, seed=113):
    w = int(h * 0.95)
    parts = [(R(0, 4, w * 0.74, h), kolor, dict(edge=2, shade=0.15)), (E(w * 0.78, h * 0.5, w * 0.16, h * 0.22), kolor, dict(edge=1)),
             (E(w * 0.78, h * 0.5, w * 0.08, h * 0.12), (0, 0, 0), dict(cien=0))]
    if pasek:
        parts.append((R(0, h * 0.3, w * 0.74, h * 0.42), pasek))
    im = sklej(w, h, parts[:2] + parts[3:], seed)
    return im


@klocek
def dzbanek(h=110, kolor=(240, 236, 226), plyn=(70, 40, 24), seed=127):
    """Dzbanek na kawę z barowej kawiarki: szklany korpus z kawą, czarna rączka i pokrywka."""
    w = int(h * 0.9)
    parts = [(E(w * 0.45, h * 0.62, w * 0.38, h * 0.36), (210, 226, 230), dict(kind="gladki", edge=2)),
             (P([(w * 0.12, h * 0.68), (w * 0.78, h * 0.68), (w * 0.72, h * 0.94), (w * 0.18, h * 0.94)]), plyn),
             (R(w * 0.22, h * 0.1, w * 0.68, h * 0.3), (40, 38, 36), dict(edge=1)), (L([(w * 0.8, h * 0.36), (w * 0.98, h * 0.5), (w * 0.82, h * 0.8)], 10), (40, 38, 36))]
    return sklej(w, h, parts, seed)


@klocek
def papiery(w=160, h=60, kolor=(244, 240, 230), n=6, seed=131):
    """Stos kartek (z boku, lekko przesuniętych)."""
    r = random.Random(seed)
    parts = []
    for i in range(n):
        dx = r.uniform(-6, 6)
        parts.append((R(4 + dx, h - (i + 1) * (h - 4) / n, w - 4 + dx, h - i * (h - 4) / n + 2), mix(kolor, (220, 214, 200), r.random() * 0.5), dict(kind="gladki", rough=0.6, cien=0.3)))
    return sklej(w + 12, h + 4, parts, seed)


@klocek
def karton(w=160, h=120, kolor=(184, 146, 100), napis_=None, otwarty=False, seed=137):
    """Karton (zamknięty z taśmą albo otwarty z klapami)."""
    parts = [(R(0, h * 0.12, w, h), kolor, dict(edge=2, shade=0.2))]
    if otwarty:
        parts += [(P([(0, h * 0.12), (-w * 0.12, -h * 0.02), (w * 0.2, h * 0.04), (w * 0.3, h * 0.12)]), sh(kolor, 1.1)),
                  (P([(w, h * 0.12), (w * 1.1, -h * 0.02), (w * 0.8, h * 0.04), (w * 0.7, h * 0.12)]), sh(kolor, 1.1))]
        parts = [(p_[0], p_[1], dict(p_[2]) if len(p_) > 2 else {}) for p_ in parts]
    else:
        parts += [(R(0, h * 0.06, w, h * 0.16), sh(kolor, 1.1), dict(edge=1)), (R(w / 2 - 12, h * 0.06, w / 2 + 12, h * 0.5), (200, 180, 140))]
    ofs = int(w * 0.14) if otwarty else 0
    parts = [(Ks(p_[0].typ, p_[0].dane, p_[0].bbox), p_[1], p_[2] if len(p_) > 2 else {}) for p_ in parts]
    im = Image.new("RGBA", (w + 2 * ofs, h + 4), (0, 0, 0, 0))
    im.alpha_composite(sklej(w + 2 * ofs, h + 4, [(_przesun(k, ofs, 2), c, o) for k, c, o in parts], seed))
    if napis_:
        warstwa(im, lambda d: napis(d, (w / 2 + ofs, h * 0.66), napis_, max(10, min(h * 0.18, w * 1.4 / max(1, len(napis_)))), sh(kolor, 0.45), waga=800))
    return im


def _przesun(k, dx, dy):
    """Kopia kształtu przesunięta o (dx, dy)."""
    t, q = k.typ, k.dane
    if t == "r":
        return R(q[0] + dx, q[1] + dy, q[2] + dx, q[3] + dy)
    if t == "p":
        return P([(x + dx, y + dy) for x, y in q])
    if t == "e":
        return E(q[0] + dx, q[1] + dy, q[2], q[3])
    if t == "l":
        return L([(x + dx, y + dy) for x, y in q[0]], q[1])
    return M(*[_przesun(z, dx, dy) for z in q])


@klocek
def lampka(h=150, kolor=(60, 90, 70), seed=139):
    """Lampka biurkowa bankierska: podstawa, ramię, zielony klosz (światło kładzie scena: glow add)."""
    w = int(h * 1.0)
    parts = [(E(w * 0.3, h - 8, w * 0.22, 8), (180, 150, 80), dict(edge=1)), (L([(w * 0.3, h - 10), (w * 0.34, h * 0.4), (w * 0.5, h * 0.3)], 8), (180, 150, 80)),
             (P([(w * 0.3, h * 0.22), (w * 0.9, h * 0.22), (w * 0.98, h * 0.42), (w * 0.22, h * 0.42)]), kolor, dict(edge=2, kind="gladki"))]
    return sklej(w, h, parts, seed)


@klocek
def kaloryfer(w=260, h=150, kolor=(226, 226, 220), seed=149):
    parts = [(R(0, 0, w, h), kolor, dict(edge=2))]
    for x in range(10, w - 10, 22):
        parts.append((R(x, 8, x + 16, h - 8), sh(kolor, 1.05), dict(edge=1, cien=0.3)))
    return sklej(w, h, parts, seed)


@klocek
def auto(w=420, h=170, kolor=(150, 40, 40), szyba=(120, 150, 170), styl="sedan", swiatla=False, seed=151):
    """Samochód z boku (lata 80.–2010.): sedan | kombi | pickup; swiatla — żółte reflektory (noc)."""
    parts = [(P([(w * 0.2, h * 0.42), (w * 0.32, h * 0.1), (w * 0.72, h * 0.1), (w * 0.84, h * 0.42)] if styl != "pickup" else
                [(w * 0.18, h * 0.42), (w * 0.26, h * 0.1), (w * 0.5, h * 0.1), (w * 0.56, h * 0.42)]), kolor, dict(edge=2)),
             (R(0, h * 0.4, w, h * 0.78), kolor, dict(edge=2, shade=0.2)), (R(0, h * 0.6, w, h * 0.66), sh(kolor, 0.7))]
    if styl != "pickup":
        parts += [(P([(w * 0.35, h * 0.16), (w * 0.5, h * 0.16), (w * 0.5, h * 0.4), (w * 0.27, h * 0.4)]), szyba, dict(kind="gladki")),
                  (P([(w * 0.53, h * 0.16), (w * 0.69, h * 0.16), (w * 0.78, h * 0.4), (w * 0.53, h * 0.4)]), szyba, dict(kind="gladki"))]
    parts += [(E(w * 0.2, h * 0.78, h * 0.2, h * 0.2), (28, 26, 28), dict(edge=1)), (E(w * 0.2, h * 0.78, h * 0.09, h * 0.09), (170, 170, 176)),
              (E(w * 0.8, h * 0.78, h * 0.2, h * 0.2), (28, 26, 28), dict(edge=1)), (E(w * 0.8, h * 0.78, h * 0.09, h * 0.09), (170, 170, 176)),
              (R(w - 14, h * 0.44, w, h * 0.54), (250, 230, 150) if swiatla else (230, 230, 220)), (R(0, h * 0.44, 12, h * 0.54), (200, 40, 40))]
    return sklej(w, h, parts, seed)


# =====================================================================================================================
# PLENER, ŚWIATŁO I PIERWSZY PLAN (Podręcznik → „Szybka pracownia”: miejsca to nie tylko pokoje — Buffett ok. 22 %
# ujęć w plenerze, pilot NVIDIA 5 %; z samych wnętrz wychodzi szablon „ściana, okno, biurko, lalki w rzędzie”)
# =====================================================================================================================

@klocek
def niebo(w, h, pora="noc", seed=211, chmury=True, gwiazdy=True, ksiezyc=None):
    """Samo niebo (arkusz w×h, plan najdalszy): gradient pory dnia, papierowe chmury, nocą gwiazdy; ksiezyc — (x, y)."""
    g, d_ = NIEBA[pora]
    t = np.linspace(0, 1, h)[:, None, None]
    tlo = (np.array(g)[None, None, :] * (1 - t) + np.array(d_)[None, None, :] * t).astype(np.float32)
    lum = Z0.texture("gladki", w, h, seed)[..., None]
    baza = Image.fromarray(np.clip(tlo * (1 + (lum - 1) * 0.5), 0, 255).astype(np.uint8)).convert("RGBA")
    r = random.Random(seed)
    noc = pora in ("noc", "zima_noc", "deszcz")
    parts = []
    if chmury:
        kol = mix(d_, (255, 255, 255), 0.35) if not noc else mix(g, (120, 130, 160), 0.35)
        for _ in range(max(2, w // 420)):
            cx, cy, s = r.uniform(0, w), r.uniform(h * 0.1, h * 0.45), r.uniform(0.7, 1.3)
            parts.append((M(E(cx, cy, 90 * s, 22 * s), E(cx - 50 * s, cy + 6 * s, 60 * s, 16 * s), E(cx + 60 * s, cy + 4 * s, 70 * s, 18 * s)),
                          kol, dict(kind="gladki", contrast=0.4, cien=0.18)))
    if ksiezyc:
        parts.append((E(ksiezyc[0], ksiezyc[1], 34, 34), (244, 238, 214), dict(kind="gladki", edge=1, cien=0.2)))
    baza.alpha_composite(sklej(w, h, parts, seed))
    if noc and gwiazdy:
        def rys(d):
            for _ in range(w * h // 7000):
                d.point((r.randrange(w), r.randrange(int(h * 0.6))), fill=(240, 236, 210, r.randint(90, 210)))
        warstwa(baza, rys)
    return baza


@klocek
def fasada(w, h, kolor, wzor="gladka", okna=(), drzwi=(), dach=None, dach_kol=(90, 70, 60), opaska=(214, 210, 200),
           cokol=None, gzyms=None, snieg=None, seed=221):
    """Fasada budynku (arkusz w×h, ściana do ziemi): wzór ściany jak `sciana` (cegla | beton | gladka | panele | blacha…),
    otwory okien i drzwi wycięte (za nimi plan wnętrza ze światłem), dach: None | plaski | spadzisty | szklo (wieżowiec);
    snieg — ułamek dachu przykryty śniegiem albo lista odcinków (u0, u1) w ułamkach szerokości, gdzie śnieg leży.
    okna, drzwi — prostokąty (x0, y0, x1, y1) w pikselach arkusza; górna część na dach: 0 … wys. dachu."""
    dh = {None: 0, "plaski": 26, "spadzisty": int(min(w, h) * 0.32), "szklo": 0}[dach]
    otw = [("okno", o) for o in okna] + [("otwor", dr) for dr in drzwi]
    body = sciana(w, h - dh, kolor, wzor=wzor, otwory=[(k, (x0, y0 - dh, x1, y1 - dh)) for k, (x0, y0, x1, y1) in otw],
                  opaska=opaska, cokol=(cokol[0] - dh, cokol[1]) if cokol else None,
                  gzyms=(gzyms[0] - dh, gzyms[1]) if gzyms else None, seed=seed, x0=0, y0=0)
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    parts = []
    if dach == "spadzisty":
        parts.append((P([(-10, dh + 6), (w * 0.5, 0), (w + 10, dh + 6)]), dach_kol, dict(edge=2, shade=0.25)))
    elif dach == "plaski":
        parts.append((R(-6, 0, w + 6, dh + 6), dach_kol, dict(edge=2, shade=0.15)))
    if parts:
        im.alpha_composite(sklej(w, dh + 12, parts, seed + 1), (0, 0))
    im.alpha_composite(body, (0, dh))
    if snieg is not None and dach:
        odc = [(0.0, float(snieg))] if isinstance(snieg, (int, float)) else list(snieg)
        sn = []
        for u0, u1 in odc:
            if dach == "spadzisty":
                for a, b in ((u0, min(u1, 0.5)), (max(u0, 0.5), u1)):
                    if b - a < 0.01:
                        continue
                    ya, yb = dh * abs(a - 0.5) * 2, dh * abs(b - 0.5) * 2
                    sn.append((P([(a * w, ya - 4), (b * w, yb - 4), (b * w, yb + 9), (a * w, ya + 9)]), (236, 240, 248), dict(kind="gladki", edge=1, cien=0.2)))
            else:
                sn.append((R(u0 * w, -2, u1 * w, 12), (236, 240, 248), dict(kind="gladki", edge=1, cien=0.2)))
        im.alpha_composite(sklej(w, dh + 14, sn, seed + 2), (0, 0))
    return im


@klocek
def wnetrze_za_oknem(w, h, kolor=(236, 196, 120), sufit=True, meble=True, seed=227):
    """Oświetlone wnętrze widziane z zewnątrz przez okno (plan tuż za fasadą): ciepła albo zimna ściana, lampa,
    sylwetki mebli. Nocą świeci, gaszenie — alpha albo ciemny wariant (kolor przyciemniony)."""
    parts = [(R(0, 0, w, h), kolor, dict(kind="gladki", contrast=0.35))]
    r = random.Random(seed)
    if sufit:
        for x in range(r.randint(40, 120), w, r.randint(170, 240)):
            parts += [(L([(x, 0), (x, 26)], 3), sh(kolor, 0.45)), (P([(x - 22, 26), (x + 22, 26), (x + 30, 44), (x - 30, 44)]), sh(kolor, 1.12), dict(edge=1))]
    if meble:
        for x in range(r.randint(0, 80), w, r.randint(140, 200)):
            hh = r.uniform(0.16, 0.3) * h
            parts.append((R(x, h - hh, x + r.uniform(70, 120), h), sh(kolor, 0.62), dict(kind="gladki", contrast=0.3, cien=0.25)))
    return sklej(w, h, parts, seed)


@klocek
def ulica(w, h, chodnik=0.3, asfalt=(62, 62, 70), plyty=(176, 170, 160), kraweznik=(200, 196, 188), linie="pasy", snieg=False,
          mokra=False, seed=231):
    """Ziemia pleneru (arkusz w×h między fasadą a rampą): chodnik z płyt (górne `chodnik` wysokości), krawężnik, jezdnia;
    linie: pasy (przerywana środkowa) | parking (skośne miejsca) | przejscie (zebra) | None; snieg — zaspy na chodniku;
    mokra — połysk kałuż (deszcz).
    h: przy kadrze PO z dojazdem albo wejściem od dołu (na y ≥ 380) daj h ≥ 260 i chodnik ≈ 85 px / h — arkusz 170 px
    kończy się nad dolną krawędzią kadru i spod ziemi wychodzi pusty pas (render.py kontrola, NVIDIA 14.12)."""
    yc = h * chodnik
    parts = [(R(0, 0, w, yc), plyty, dict(kind="gladki", contrast=0.5)), (R(0, yc, w, yc + 10), kraweznik, dict(edge=1)),
             (R(0, yc + 10, w, h), asfalt, dict(kind="gladki", contrast=0.6))]
    if snieg:
        r = random.Random(seed)
        for x in range(0, w, 160):
            parts.append((E(x + r.uniform(0, 80), yc - 4, r.uniform(70, 120), r.uniform(10, 16)), (236, 240, 248), dict(kind="gladki", cien=0.2)))
    im = sklej(w, h, parts, seed)

    def rys(d):
        for x in range(0, w, 90):  # fugi płyt chodnika
            d.line([(x, 0), (x + 10, yc)], fill=sh(plyty, 0.78) + (160,), width=2)
        d.line([(0, yc * 0.5), (w, yc * 0.5)], fill=sh(plyty, 0.8) + (120,), width=2)
        ym = yc + 10 + (h - yc - 10) * 0.55
        if linie == "pasy":
            for x in range(0, w, 160):
                d.polygon([(x, ym - 3), (x + 80, ym - 3), (x + 82, ym + 4), (x - 2, ym + 4)], fill=(232, 226, 200, 220))
        elif linie == "parking":
            for x in range(-200, w, 300):
                d.polygon([(x, yc + 12), (x + 8, yc + 12), (x + 48, h), (x + 36, h)], fill=(214, 210, 196, 200))
        elif linie == "przejscie":
            for x in range(w // 2 - 300, w // 2 + 300, 60):
                d.polygon([(x, yc + 14), (x + 32, yc + 14), (x + 40, h - 4), (x + 4, h - 4)], fill=(232, 230, 220, 210))
        if mokra:
            r = random.Random(seed + 5)
            for _ in range(w // 140):
                x, y = r.uniform(0, w), r.uniform(yc + 20, h - 10)
                d.ellipse([x - 60, y - 5, x + 60, y + 5], fill=(170, 180, 200, 70))
    return warstwa(im, rys)


@klocek
def latarnia(h=520, kolor=(60, 62, 70), styl="wysiegnik", seed=233):
    """Latarnia uliczna: wysiegnik (klosz na ramieniu, lata 70.–90.) | klasyczna (latarenka na słupie)."""
    if styl == "klasyczna":
        w = 70
        parts = [(R(w / 2 - 5, 70, w / 2 + 5, h), kolor, dict(edge=1, shade=0.2)), (R(w / 2 - 12, h - 30, w / 2 + 12, h), kolor, dict(edge=1)),
                 (P([(w / 2 - 22, 20), (w / 2 + 22, 20), (w / 2 + 16, 70), (w / 2 - 16, 70)]), (246, 222, 150), dict(edge=2)),
                 (P([(w / 2 - 28, 22), (w / 2, 0), (w / 2 + 28, 22)]), kolor, dict(edge=1))]
        return sklej(w, h, parts, seed)
    parts = [(R(10, 40, 20, h), kolor, dict(edge=1, shade=0.2)), (L([(15, 44), (40, 20), (80, 20)], 8), kolor),
             (P([(64, 18), (104, 18), (96, 36), (72, 36)]), sh(kolor, 1.4), dict(edge=1))]
    return sklej(110, h, parts, seed)


@klocek
def drzewo(h=420, rodzaj="lisciaste", kolor=None, snieg=False, seed=237):
    """Drzewo w plenerze (arkusz ok. 0,7h × h, pień do ziemi): lisciaste | palma | iglaste | nagie (zima); snieg — czapy."""
    r = random.Random(seed)
    w = int(h * (0.5 if rodzaj == "palma" else 0.72))
    pien = (96, 70, 50) if rodzaj != "palma" else (124, 98, 70)
    parts = []
    if rodzaj == "palma":
        parts.append((L([(w * 0.5, h), (w * 0.53, h * 0.55), (w * 0.5, h * 0.18)], h * 0.035), pien, dict(edge=1)))
        for a in range(0, 360, 40):
            ex, ey = w * 0.5 + math.cos(math.radians(a)) * w * 0.48, h * 0.18 + math.sin(math.radians(a)) * h * 0.08 + h * 0.06
            parts.append((L([(w * 0.5, h * 0.17), ((w * 0.5 + ex) / 2, min(h * 0.12, ey - h * 0.05)), (ex, ey)], h * 0.03),
                          kolor or (70, 116, 70), dict(kind="lisc")))
    elif rodzaj == "iglaste":
        parts.append((R(w * 0.46, h * 0.8, w * 0.54, h), pien, dict(edge=1)))
        for i in range(4):
            y0, y1 = h * (0.02 + 0.2 * i), h * (0.32 + 0.18 * i)
            sz = w * (0.2 + 0.1 * i)
            parts.append((P([(w / 2, y0), (w / 2 + sz, y1), (w / 2 - sz, y1)]), sh(kolor or (50, 92, 66), 1 - 0.05 * i), dict(kind="lisc", edge=1)))
            if snieg:
                parts.append((P([(w / 2, y0), (w / 2 + sz * 0.5, y0 + (y1 - y0) * 0.45), (w / 2 - sz * 0.5, y0 + (y1 - y0) * 0.45)]), (236, 240, 248), dict(kind="gladki")))
    else:
        parts.append((P([(w * 0.44, h), (w * 0.47, h * 0.45), (w * 0.53, h * 0.45), (w * 0.56, h)]), pien, dict(edge=1, shade=0.2)))
        for kx, ky, a in ((0.5, 0.45, -100), (0.5, 0.55, -40), (0.5, 0.5, -140), (0.5, 0.62, -20), (0.5, 0.6, -165)):
            ex, ey = w * kx + math.cos(math.radians(a)) * w * 0.38, h * ky + math.sin(math.radians(a)) * h * 0.3
            parts.append((L([(w * kx, h * ky), (ex, ey)], h * 0.018), pien))
        if rodzaj == "nagie":
            for _ in range(10):
                x, y = r.uniform(w * 0.15, w * 0.85), r.uniform(h * 0.12, h * 0.45)
                parts.append((L([(x, y), (x + r.uniform(-30, 30), y - r.uniform(20, 40))], 3), pien))
                if snieg:
                    parts.append((E(x, y - 2, 12, 4), (236, 240, 248), dict(kind="gladki", cien=0.1)))
        else:
            for _ in range(7):
                parts.append((E(r.uniform(w * 0.25, w * 0.75), r.uniform(h * 0.12, h * 0.4), r.uniform(w * 0.2, w * 0.3), r.uniform(h * 0.1, h * 0.15)),
                              mix(kolor or (82, 112, 66), (40, 60, 40), r.random() * 0.4), dict(kind="lisc", edge=1)))
    return sklej(w, h, parts, seed)


@klocek
def sylwetka(h=120, kolor=(70, 60, 64), rodzaj="stoi", seed=241):
    """Postać tła z papieru (bez twarzy): przechodnie, kolejka, ludzie w oknach. rodzaj: stoi | idzie | teczka | karton |
    parasol. Tłum to osobne sylwetki o różnym wzroście, barwie i ziarnie (Wytyczne 1.7) — `tlum()`."""
    r = random.Random(seed)
    w = int(h * 0.62)
    g, s = h * r.uniform(0.11, 0.13), r.uniform(0.92, 1.08)
    cx = w / 2
    parts = [(E(cx, h * 0.12, g * 0.82, g), sh(kolor, 1.18), dict(cien=0.2)),
             (P([(cx - w * 0.24 * s, h * 0.62), (cx - w * 0.2 * s, h * 0.25), (cx + w * 0.2 * s, h * 0.25), (cx + w * 0.24 * s, h * 0.62)]), kolor, dict(cien=0.2))]
    if rodzaj == "idzie":
        parts += [(L([(cx - 4, h * 0.6), (cx - w * 0.2, h)], w * 0.13), sh(kolor, 0.8)), (L([(cx + 4, h * 0.6), (cx + w * 0.16, h)], w * 0.13), sh(kolor, 0.8))]
    else:
        parts += [(R(cx - w * 0.17, h * 0.6, cx - 2, h), sh(kolor, 0.8)), (R(cx + 2, h * 0.6, cx + w * 0.17, h), sh(kolor, 0.8))]
    if rodzaj == "teczka":
        parts.append((R(cx + w * 0.22, h * 0.52, cx + w * 0.46, h * 0.7), (70, 46, 30), dict(edge=1)))
    elif rodzaj == "karton":
        parts.append((R(cx - w * 0.36, h * 0.36, cx + w * 0.36, h * 0.58), (184, 146, 100), dict(edge=1)))
    elif rodzaj == "parasol":
        parts += [(L([(cx + w * 0.2, h * 0.5), (cx + w * 0.2, h * 0.02)], 3), (40, 40, 44)),
                  (P([(cx + w * 0.2 - w * 0.55, h * 0.1), (cx + w * 0.2, -h * 0.06), (cx + w * 0.2 + w * 0.55, h * 0.1)]), (40, 44, 56), dict(edge=1))]
    return sklej(w, h + 2, parts, seed)


def tlum(n, x0, x1, seed=0, skala=(0.92, 1.1), barwy=((70, 60, 64), (60, 76, 104), (110, 70, 60), (84, 90, 70), (120, 110, 96))):
    """Rozstawienie tłumu: n osobnych postaci między x0 a x1 — [(x, skala, barwa, ziarno)], bez dwóch tych samych
    obok siebie (Wytyczne 1.7). Sylwetki kładzie film (`sylwetka(h * skala, barwa, rodzaj, ziarno)`)."""
    r = random.Random(seed)
    krok = (x1 - x0) / max(1, n)
    out = []
    for i in range(n):
        out.append((x0 + krok * (i + 0.5) + r.uniform(-0.3, 0.3) * krok, r.uniform(*skala), barwy[(i * 3 + seed) % len(barwy)], seed * 31 + i))
    return out


@klocek
def snop(w=300, h=520, kolor=(255, 236, 196), gora=0.18, seed=251):
    """Snop światła (do mode="add"): wąski u góry (ułamek `gora` szerokości), szeroki u dołu, gaśnie ku dołowi i ku
    brzegom — reflektor nad postacią, smuga z okna, światło latarni na chodniku."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = yy / max(1, h - 1)
    pol = (gora + (1 - gora) * v) * w / 2
    d = np.abs(xx - w / 2) / np.maximum(pol, 1)
    a = np.clip(1 - d, 0, 1) ** 1.6 * (1 - 0.55 * v) * np.clip(v * 6, 0, 1)
    rgb = np.ones((h, w, 3), np.float32) * np.array(kolor, np.float32)
    im = np.dstack([rgb, a * 255]).astype(np.uint8)
    return Image.fromarray(im, "RGBA").filter(ImageFilter.GaussianBlur(3))


@klocek
def plama(w=420, h=90, kolor=(255, 232, 180), seed=253):
    """Plama światła na ziemi (elipsa z miękkim brzegiem, do mode="add"): pod latarnią, pod reflektorem, z okna."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a = np.clip(1 - d, 0, 1) ** 1.4
    rgb = np.ones((h, w, 3), np.float32) * np.array(kolor, np.float32)
    return Image.fromarray(np.dstack([rgb, a * 255]).astype(np.uint8), "RGBA")


@klocek
def szyld(w, h, tekst, tlo=(30, 30, 36), kolor=(250, 244, 230), styl="tablica", ramka=(200, 200, 206), seed=257):
    """Szyld budynku: tablica (prostokąt z ramką) | litery (same litery na fasadzie, bez tła) | neon (ramka świecąca
    barwą tekstu). Napis trafia do kontroli „cały i odsłonięty” (KL.napis)."""
    im = Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
    if styl != "litery":
        im = sklej(w, h, [(R(0, 0, w, h), ramka, dict(edge=2)), (R(6, 6, w - 6, h - 6), tlo, dict(kind="gladki", contrast=0.4))], seed)
    sz = min(h * 0.62, w * 1.55 / max(1, len(tekst)))

    def rys(d):
        if styl == "litery":
            napis(d, (w / 2 + 2, h / 2 + 3), tekst, sz, (20, 20, 24, 150), waga=900)
        napis(d, (w / 2, h / 2), tekst, sz, kolor, waga=900)
        if styl == "neon":
            d.rectangle([10, 10, w - 11, h - 11], outline=tuple(kolor[:3]) + (200,), width=3)
    return warstwa(im, rys)


KRZAKI_ZAPAS = 110  # px gęstwiny pod krzakami pierwszego planu, schowane pod dolną krawędzią kadru (zmiana = zmień też
#                    kod klocka pierwszy_plan, bo pamięć arkuszy liczy klucz z kodu klocka, nie z tej stałej)


@klocek
def pierwszy_plan(rodzaj="galaz", w=520, h=300, kolor=(40, 46, 40), seed=263):
    """Rzecz tuż przed kamerą (plan przed rampą, ciemna, do rozmycia): galaz (liście zwisające z góry) | krzaki (dół
    kadru) | glowy (rząd głów i ramion widowni) | barierka | slup. Daje głębię planu ogólnego i plenerów."""
    r = random.Random(seed)
    parts = []
    if rodzaj == "galaz":
        parts.append((L([(0, 10), (w * 0.4, 40), (w * 0.8, 30), (w, 60)], 12), sh(kolor, 0.8)))
        for i in range(16):
            x, y = r.uniform(0, w), r.uniform(20, h * 0.75)
            parts.append((E(x, y, r.uniform(26, 46), r.uniform(12, 20)), mix(kolor, (20, 30, 20), r.random() * 0.5), dict(kind="lisc", edge=1, cien=0.2)))
    elif rodzaj == "krzaki":
        # Cały krzak w arkuszu (ocena próbek NVIDII 17.12: „krzaki mają ostrą, ciemną krawędź prostokątnego cropa”):
        # krzewy nie dotykają bocznych krawędzi arkusza (ostatni był ucięty pionowo), a pod nimi jest KRZAKI_ZAPAS px
        # gęstwiny, którą kładzie się pod dolną krawędzią kadru (wspolne.pierwszy_plan) — dół arkusza nie wchodzi w kadr.
        for i in range(9):
            rx, ry = r.uniform(70, 110), r.uniform(50, 80)
            x = min(max(w * i / 8 + r.uniform(-30, 30), rx + 3), w - rx - 3)
            parts.append((E(x, h * 0.75, rx, ry), mix(kolor, (20, 30, 20), r.random() * 0.5), dict(kind="lisc", edge=1, cien=0.2)))
        for i in range(5):
            rx = w / 5
            parts.append((E(rx + (w - 2 * rx - 6) * i / 4 + 3, h + KRZAKI_ZAPAS * 0.55, rx, h * 0.25 + KRZAKI_ZAPAS * 0.6),
                          mix(kolor, (20, 30, 20), 0.3 + r.random() * 0.2), dict(kind="lisc", edge=1, cien=0.2)))
        return sklej(w, h + KRZAKI_ZAPAS, parts[9:] + parts[:9], seed)
    elif rodzaj == "glowy":
        for i in range(int(w / 110) + 1):
            x = i * 110 + r.uniform(-20, 20)
            k = mix(kolor, (90, 80, 76), r.random() * 0.5)
            parts += [(E(x, h * 0.6, r.uniform(38, 46), r.uniform(44, 52)), k, dict(cien=0.2)),
                      (E(x, h * 1.02, r.uniform(70, 86), r.uniform(46, 56)), sh(k, 0.85), dict(cien=0.2))]
    elif rodzaj == "barierka":
        parts.append((R(0, h * 0.2, w, h * 0.3), kolor, dict(edge=2)))
        for x in range(10, w, 70):
            parts.append((R(x, h * 0.2, x + 10, h), kolor, dict(edge=1)))
    elif rodzaj == "slup":
        parts.append((R(w * 0.35, 0, w * 0.65, h), kolor, dict(edge=2, shade=0.25)))
    return sklej(w, h, parts, seed)
