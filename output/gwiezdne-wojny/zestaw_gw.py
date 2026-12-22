"""Lalki i wspólne wycinki filmu „Star Wars Was Never Planned” (teatr papierowy).

Lalka: profil 3/4 z papierowym nosem, oczy jako ciemne kropki bez białek (Wytyczne 1.38), sześć min, głowa osobno od
tułowia, ręce z łokciem (układ sceny: uklad.py). Głowa jest większa niż w poprzednich filmach, żeby mina czytała się
na telefonie. Jedna osoba = jedna lalka: kolejne lata to warianty tego samego klucza (`lucas75`, `lucas78`…).
"""
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pracownia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import klocki as KL  # noqa: E402
import zestaw as Z0  # noqa: E402
from klocki import E, L, P as Pk, R, sh  # noqa: E402
from papier import Sprite  # noqa: E402

P = Z0.P
KL.ustaw(HERE / "build" / "klocki", "gw")
TUSZ = (34, 26, 24)
SKORA = (236, 200, 166)

# ---------- wymiary arkusza (te same punkty czyta uklad.py) ----------
FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 40
BARK = {"przod": (184, 226), "tyl": (118, 226)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)
SZYJA_V = 206  # głowa obraca się wokół szyi: punkt (151, SZYJA_V)
MINY = ("neutral", "radosc", "zdziwienie", "zlosc", "strach", "placz", "zmeczenie")

BAZA = dict(skora=SKORA, wlosy=(46, 34, 28), fryzura="bujne", broda=False, wasy=False, okulary=False, oprawki=(30, 24, 22),
            stroj="koszula", gora=(120, 60, 50), krata=None, spod=None, dol=(64, 84, 118), buty=(92, 60, 38), szer=1.0, siwizna=0.0, ziarno="")
LALKI = {
    # prolog i lata 70.: ciemna, gęsta broda, bujne włosy na uszach, okulary, miodowa koszula w kratę (odcina się od czerwonej okładki), sprane dżinsy
    "lucas75": dict(broda=True, okulary=True, gora=(212, 156, 66), krata=((104, 58, 36), (250, 230, 182)), spod=(232, 226, 210), ziarno="lucas"),
}


def spec(key):
    return dict(BAZA, **LALKI[key])


def stack(w, h, parts, seed=0):
    return KL.sklej(w, h, parts, seed)


def glow(color=(255, 214, 150), r=256):
    return Z0.glow(r=int(r), color=tuple(color))


# ---------- drobna robota na arkuszu ----------

def _w_ksztalcie(im, ksztalt, rysuj, sila=1.0):
    """Detale (krata, włosy, szwy) tylko w środku kształtu i tylko na papierze, który tam już leży."""
    m = Image.new("L", im.size, 0)
    ksztalt.rysuj(ImageDraw.Draw(m), 1)
    m = m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.8))
    w = Image.new("RGBA", im.size, (0, 0, 0, 0))
    rysuj(ImageDraw.Draw(w))
    a = ImageChops.multiply(ImageChops.multiply(w.getchannel("A"), m), im.getchannel("A"))
    w.putalpha(a.point(lambda v: int(v * sila)))
    im.alpha_composite(w)


def _krata(d, w, h, kolory, x0=0, krok=26):
    """Flanela: szerokie ciemne pasy i cienkie jasne nitki, w pionie i w poziomie."""
    ciemny, jasny = kolory
    for x in range(x0 - krok, w + krok, krok):
        d.rectangle([x, 0, x + 9, h], fill=ciemny + (120,))
        d.line([(x + 17, 0), (x + 17, h)], fill=jasny + (120,), width=2)
    for y in range(0, h + krok, krok):
        d.rectangle([0, y, w, y + 9], fill=ciemny + (105,))
        d.line([(0, y + 17), (w, y + 17)], fill=jasny + (110,), width=2)


def _kosmyki(d, pts, kol, n, dl, seed, wd=2):
    """Kosmyki: krótkie kreski wzdłuż kierunku (kąt) w pobliżu punktów (włosy i broda nie są płaską plamą)."""
    r = random.Random(seed)
    for _ in range(n):
        x, y, kat = r.choice(pts)
        x, y = x + r.uniform(-9, 9), y + r.uniform(-8, 8)
        a = math.radians(kat + r.uniform(-16, 16))
        d.line([(x, y), (x + math.cos(a) * dl, y + math.sin(a) * dl)], fill=kol, width=wd)


# ---------- głowa ----------
WLOSY_TYL = ((112, 78, 26), (100, 104, 25), (98, 134, 24), (104, 160, 20), (130, 60, 26))
WLOSY_PRZOD = ((122, 74, 22), (146, 60, 24), (170, 62, 21), (188, 78, 17), (108, 98, 18), (106, 122, 13))
BRODA = ((110, 142), (120, 138), (132, 156), (150, 160), (176, 150), (198, 150), (201, 170), (192, 192), (172, 205), (146, 205), (124, 192), (112, 168))


def _wlosy(s, przod):
    if s["fryzura"] == "bujne":
        k = [E(x, y, r_, r_ * 0.95) for x, y, r_ in (WLOSY_PRZOD if przod else WLOSY_TYL)]
        return KL.M(*k)
    raise KeyError(s["fryzura"])


def _korpus_img(s, seed_spec=None, twarz=True, skaluj=True):
    """Cała lalka na arkuszu 300 × 690 bez rąk; twarz=False: bez oczu, okularów i ust (dorysowuje je _twarz())."""
    sk, g, d_, bt, wl = s["skora"], s["gora"], s["dol"], s["buty"], s["wlosy"]
    seed = (sum(map(ord, s["ziarno"] or "x")) * 13) % 997 + 17
    tors = Pk([(92, 214), (118, 203), (184, 203), (210, 214), (217, 300), (221, 428), (80, 428), (86, 300)])
    parts = [
        (Pk([(90, 408), (152, 408), (147, 656), (101, 656)]), d_, dict(edge=2, shade=0.16)),
        (Pk([(150, 408), (212, 408), (206, 656), (157, 656)]), sh(d_, 0.88), dict(edge=2, shade=0.16)),
        (Pk([(94, 648), (146, 648), (170, 664), (166, 676), (94, 676)]), bt, dict(edge=1)),
        (Pk([(155, 648), (207, 648), (231, 664), (227, 676), (155, 676)]), sh(bt, 0.88), dict(edge=1)),
        (_wlosy(s, False), wl, dict(edge=2)),
        (R(134, 168, 168, 220), sh(sk, 0.88)),
        (tors, g, dict(edge=2, shade=0.14)),
    ]
    im = KL.sklej(FIG_W, FIG_H, parts, seed)
    _w_ksztalcie(im, KL.M(Pk([(90, 412), (212, 412), (206, 650), (101, 650)])), lambda d: [
        d.line([(151, 440), (152, 650)], fill=sh(d_, 0.6) + (150,), width=2), d.arc([104, 404, 146, 452], 20, 160, fill=sh(d_, 1.35) + (150,), width=2),
        d.arc([160, 404, 202, 452], 20, 160, fill=sh(d_, 1.35) + (150,), width=2)])
    if s["krata"]:
        _w_ksztalcie(im, tors, lambda d: _krata(d, FIG_W, 430, s["krata"], x0=8))
    kol = [(Pk([(136, 202), (170, 202), (154, 246)]), s["spod"] or sh(g, 0.8), dict(kind="gladki")),
           (Pk([(116, 200), (138, 200), (153, 242), (132, 256), (110, 220)]), sh(g, 1.08), dict(edge=1)),
           (Pk([(168, 200), (188, 200), (194, 220), (174, 256), (153, 242)]), sh(g, 1.0), dict(edge=1))]
    gora = KL.sklej(FIG_W, FIG_H, kol, seed + 91)
    KL._przyklej(im, gora, 0, 0)
    dd = ImageDraw.Draw(im)
    dd.line([(153, 246), (152, 424)], fill=sh(g, 0.55) + (170,), width=2)  # zapięcie i guziki
    for y in (268, 306, 344, 382):
        dd.ellipse([149, y, 156, y + 7], fill=(236, 226, 204, 235), outline=sh(g, 0.5) + (200,))
    glowa = [(E(109, 134, 11, 15), sh(sk, 0.94), dict(edge=1)),
             (Pk([(112, 100), (126, 78), (156, 70), (184, 80), (197, 104), (198, 140), (194, 168), (176, 190), (150, 192), (126, 176), (113, 146)]), sk,
              dict(kind="gladki", contrast=0.6, edge=2))]
    if s["broda"]:
        glowa.append((Pk(BRODA), wl, dict(edge=2, rough=2.0)))
    glowa.append((Pk([(188, 112), (199, 126), (211, 146), (203, 154), (186, 153)]), sh(sk, 1.02), dict(kind="gladki", contrast=0.6)))
    if s["broda"] or s["wasy"]:
        glowa.append((Pk([(160, 160), (186, 152), (207, 155), (206, 165), (186, 165), (164, 170)]), sh(wl, 1.12), dict(edge=1, rough=1.8)))
    glowa.append((_wlosy(s, True), wl, dict(edge=2, rough=1.8)))
    KL._przyklej(im, KL.sklej(FIG_W, FIG_H, glowa, seed + 131), 0, 0)
    jas, ciem = sh(wl, 1.9) + (150,), sh(wl, 0.5) + (160,)
    if s["siwizna"]:
        jas = KL.mix(sh(wl, 1.9), (224, 222, 216), s["siwizna"]) + (190,)
    _w_ksztalcie(im, KL.M(_wlosy(s, True), _wlosy(s, False)), lambda d: (
        _kosmyki(d, [(x, y, 150 - x * 0.6) for x, y, _ in WLOSY_PRZOD + WLOSY_TYL[:3]], jas, 70, 13, seed),
        _kosmyki(d, [(x, y, 150 - x * 0.6) for x, y, _ in WLOSY_PRZOD + WLOSY_TYL[:3]], ciem, 60, 14, seed + 1)))
    if s["broda"]:
        _w_ksztalcie(im, Pk(BRODA), lambda d: (_kosmyki(d, [(120, 160, 70), (136, 176, 75), (156, 182, 90), (178, 180, 100), (192, 170, 100)], jas, 60, 11, seed + 2),
                                               _kosmyki(d, [(120, 160, 70), (136, 176, 75), (156, 182, 90), (178, 180, 100)], ciem, 46, 12, seed + 3)))
    rum = Image.new("L", im.size, 0)
    ImageDraw.Draw(rum).ellipse([163, 138, 189, 153], fill=58)
    cz = Image.new("RGBA", im.size, (222, 104, 88, 0))
    cz.putalpha(rum.filter(ImageFilter.GaussianBlur(5)))
    im.alpha_composite(cz)
    if twarz:
        _twarz(im, s)
    if skaluj and s["szer"] != 1.0:
        im = im.resize((round(FIG_W * s["szer"]), FIG_H), Image.LANCZOS)
    return im


OCZY = ((146, 126), (181, 125))


def _twarz(im, s, mina="neutral", oczy="otwarte", usta=None):
    """Brwi, oczy (ciemna kropka i powieka, bez białek), okulary i usta. Miny: MINY; usta="mowi" otwiera je w mowie."""
    ss = 3  # rysowane trzy razy większe: gładkie kreski na zbliżeniu
    w = Image.new("RGBA", (120 * ss, 130 * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(w)
    q = lambda *p: [((x - 104) * ss, (y - 84) * ss) for x, y in p]  # noqa: E731
    kr = lambda pts, kol, wd: d.line(q(*pts), fill=kol, width=int(wd * ss), joint="curve")  # noqa: E731
    el = lambda x, y, rx, ry, **kw: d.ellipse(q((x - rx, y - ry), (x + rx, y + ry)), **kw)  # noqa: E731
    ink = TUSZ + (245,)
    brew = sh(s["wlosy"], 0.75) + (250,)
    if s["okulary"]:
        op = s["oprawki"] + (250,)
        for cx, cy in OCZY:
            d.rounded_rectangle(q((cx - 15, cy - 13), (cx + 15, cy + 16)), radius=11 * ss, outline=op, width=int(3.4 * ss), fill=(214, 232, 236, 34))
            kr([(cx - 9, cy + 9), (cx - 2, cy - 7)], (255, 255, 255, 60), 2.4)
        kr([(161, 124), (166, 124)], op, 3.4)
        kr([(131, 122), (112, 126)], op, 3.0)
    brwi = {"neutral": (0, 0), "radosc": (-4, 0), "zdziwienie": (-10, 0), "zlosc": (4, 7), "strach": (-7, -7), "placz": (-3, -6), "zmeczenie": (2, -4)}[mina]
    for n, (cx, cy) in enumerate(OCZY):
        dy, skos = brwi  # skos > 0: wewnętrzny koniec niżej (złość); < 0: wyżej (lęk)
        x0, x1 = cx - 11, cx + 9
        yl, yr = cy - 17 + dy + (0 if n == 0 else skos), cy - 17 + dy + (skos if n == 0 else 0)
        kr([(x0, yl), ((x0 + x1) / 2, (yl + yr) / 2 - (3 if skos == 0 else 0)), (x1, yr)], brew, 5)
        if oczy == "zamkniete" and mina != "placz":
            kr([(cx - 7, cy + 1), (cx, cy + 5), (cx + 7, cy + 1)], ink, 2.8)
        elif mina == "radosc":
            kr([(cx - 7, cy + 4), (cx, cy - 3), (cx + 7, cy + 4)], ink, 3)
        elif mina == "placz":
            kr([(cx - 7, cy - 1), (cx, cy + 3), (cx + 7, cy - 1)], ink, 3)
            kr([(cx, cy + 8), (cx - 1, cy + 24)], (112, 166, 220, 235), 3.4)
        else:
            r_ = {"zdziwienie": 5.4, "strach": 5.6}.get(mina, 4.4)
            el(cx + 1, cy + 2, r_, r_ + 0.6, fill=ink)
            el(cx + 2.4, cy + 0.2, 1.3, 1.3, fill=(250, 244, 232, 235))  # błysk w oku, nie białko
            pow_ = {"zdziwienie": -7, "strach": -8, "zmeczenie": 1, "zlosc": -1}.get(mina, -3.5)
            kr([(cx - 8, cy + pow_ + 1), (cx + 1, cy + pow_ - 0.6), (cx + 8, cy + pow_ + 1.4)], ink, 2.6)
    kr([(203, 153), (194, 155)], sh(s["skora"], 0.62) + (190,), 2.0)  # cień pod nosem
    ux, uy = 187, 172
    war = (178, 92, 82, 245)
    if usta == "mowi":
        el(ux, uy + 1, 7.5, 6, fill=(72, 24, 26, 250), outline=war, width=2 * ss)
    elif mina in ("zdziwienie", "strach"):
        el(ux + 1, uy + 2, 5.5, 7, fill=(72, 24, 26, 250), outline=war, width=2 * ss)
    elif mina == "radosc":
        d.chord(q((ux - 13, uy - 11), (ux + 11, uy + 10)), 8, 172, fill=(72, 24, 26, 250), outline=war, width=2 * ss)
    elif mina in ("zlosc", "placz"):
        kr([(ux - 10, uy + 4), (ux, uy - 1), (ux + 9, uy + 4)], war, 3.4)
    elif mina == "zmeczenie":
        kr([(ux - 9, uy + 2), (ux + 8, uy + 3)], war, 3.0)
    else:
        kr([(ux - 9, uy), (ux, uy + 2), (ux + 9, uy - 1)], war, 3.2)
    im.alpha_composite(w.resize((120, 130), Image.LANCZOS), (104, 84))
    return im


def _z_rantem(img, rim=2):
    """Grubość papieru nałożona na cały arkusz przed pocięciem na głowę i tułów (szyja bez szwu)."""
    a = np.asarray(img.convert("RGBA")).astype(np.float32) / 255.0
    al, rgb = a[..., 3], a[..., :3].copy()
    hi = np.clip(al - np.roll(al, (rim, rim), (0, 1)), 0, 1)[..., None]
    lo = np.clip(al - np.roll(al, (-rim, -rim), (0, 1)), 0, 1)[..., None]
    rgb = (rgb + (np.array([1.0, 0.95, 0.84], np.float32) - rgb) * hi * 0.55) * (1 - 0.45 * lo)
    return Image.fromarray((np.dstack([np.clip(rgb, 0, 1), al]) * 255 + 0.5).astype(np.uint8), "RGBA")


def _wiersze(img, od, do):
    im = img.copy()
    a = np.asarray(im.getchannel("A")).copy()
    a[:max(0, od)] = 0
    a[do:] = 0
    im.putalpha(Image.fromarray(a))
    return im


def _ramie_img(s):
    g = s["gora"]
    rek = KL.M(E(55, 27, 24, 22), Pk([(32, 24), (78, 24), (75, 200), (35, 200)]))
    im = KL.sklej(RAMIE_W, RAMIE_H, [(rek, g, dict(edge=2, shade=0.16))], 41 + sum(g))
    if s["krata"]:
        _w_ksztalcie(im, rek, lambda d: _krata(d, RAMIE_W, 205, s["krata"], x0=2))
    dl = [(E(68, 222, 8, 13), sh(s["skora"], 0.92), dict(kind="gladki", contrast=0.6)),
          (KL.M(E(56, 230, 17, 18), R(43, 206, 68, 226)), s["skora"], dict(kind="gladki", contrast=0.6, edge=1)),
          (Pk([(33, 188), (77, 188), (78, 208), (32, 208)]), sh(g, 0.84), dict(edge=1))]
    KL._przyklej(im, KL.sklej(RAMIE_W, RAMIE_H, dl, 57 + sum(g)), 0, 0)
    dd = ImageDraw.Draw(im)
    for x in (50, 57, 64):  # palce
        dd.line([(x, 236), (x + 1, 246)], fill=sh(s["skora"], 0.7) + (170,), width=2)
    if s["szer"] != 1.0:
        im = im.resize((round(RAMIE_W * s["szer"]), RAMIE_H), Image.LANCZOS)
    return im


@KL.klocek
def _arkusz(key, opis, co):
    """Arkusz lalki z pamięci na dysku: opis (kolory, broda, krata) wchodzi do klucza."""
    s = spec(key)
    return _ramie_img(s) if co == "reka" else _korpus_img(s, twarz=False, skaluj=False)


class Figura:
    """Wycinki lalki dla uklad.Uklad.lalka: tułów (stojący, siedzący), głowa w minach, ręka."""

    def __init__(self, key):
        s = spec(key)
        self.key, self.s = key, s
        op = repr(sorted(s.items())) + _KOD
        self._baza = _arkusz(key, op, "korpus")
        arm = _arkusz(key, op, "reka")
        self.arm = Sprite(arm, f"gw-reka-{key}", rim=2, clean=False, crop=False)
        k = s["szer"]
        self.cw, self.ch = round(FIG_W * k), FIG_H
        self.stopa, self.wys = STOPA, STOPA - CZUBEK
        self.bark = {n: (FIG_W * k / 2 + (x - FIG_W / 2) * k, y) for n, (x, y) in BARK.items()}
        self.aw, self.ah = arm.size
        self.zawias = (RAMIE_ZAWIAS[0] * k + (self.aw - RAMIE_W * k) / 2, RAMIE_ZAWIAS[1])
        self.dlon = DLON[1] - RAMIE_ZAWIAS[1]
        self._tulow, self._glowy, self._nogi = {}, {}, None

    def _szer(self, im):
        k = self.s["szer"]
        return im if k == 1.0 else im.resize((round(im.size[0] * k), im.size[1]), Image.LANCZOS)

    def tulow(self, siedzi=False):
        if siedzi not in self._tulow:
            im = _wiersze(_z_rantem(self._szer(self._baza)), SZYJA_V - 2, BIODRO + 10 if siedzi else FIG_H)
            self._tulow[siedzi] = Sprite(im, f"gw-tulow-{self.key}-{int(siedzi)}", rim=0, clean=False, crop=False)
        return self._tulow[siedzi]

    def glowa(self, mina="neutral", oczy="otwarte", usta=None):
        kl = (mina, oczy, usta)
        if kl not in self._glowy:
            im = _twarz(self._baza.copy(), self.s, mina, oczy, usta)
            im = _wiersze(_z_rantem(self._szer(im)), 0, SZYJA_V + 2)
            self._glowy[kl] = Sprite(im, f"gw-glowa-{self.key}-{mina}-{oczy}-{usta}", rim=0, clean=False, crop=False)
        return self._glowy[kl]

    @property
    def nogi(self):
        if self._nogi is None:
            self._nogi = Sprite(_wiersze(_z_rantem(self._szer(self._baza)), BIODRO, FIG_H), f"gw-nogi-{self.key}", rim=0, clean=False, crop=False)
        return self._nogi


_KOD = __import__("hashlib").sha1(Path(__file__).read_bytes()).hexdigest()[:10]  # zmiana rysunku lalki unieważnia arkusze


@lru_cache(None)
def figura(key):
    return Figura(key)


# uklad.py czyta stąd meble i rekwizyty zestawu; ten film ma wszystkie z klocków (miejsca/*.py, rejestr U.rejestruj_mebel)
MEBLE = {}


def mebel(key):
    raise KeyError(key)


rek = rek_img = mebel
