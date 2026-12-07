"""Miniaturki filmu „The Imam Who Fought Russia for 25 Years — and Ended Up in Dune” na YouTube (EN), złożone silnikiem teatru
z wycinków filmu w układzie zatwierdzonym na kanale (docs/WYTYCZNE_UJEC.md, sekcja 5): duża postać do pasa z grubym białym
obrysem, mina czytelna w 320 × 180, ciemne albo barwne tło (lekcja „Bonnie and Clyde” 5.6), krótkie tabliczki, szyld,
4K i wygląd zdjęcia Fujifilm. Pomocnicze funkcje (postac_k, duza, twarz, zaslona, tab, szyld) skopiowane z
output/bonnie-i-clyde/miniatura.py; lalki i rekwizyty z zestaw_kz (zestaw_kz.py zostaje nietknięty — 5.3).

Reżyser 28.11.2026: „zrób miniaturki dla tych trzech tytułów” — każda miniaturka w parze z jednym tytułem (test A/B):
  A — „Imam Shamil: The Real Holy War Hidden Inside Dune”: Szamil do pasa z kindżałem, za nim góry Kaukazu przechodzą
      w pustynię Diuny, z wydmy wynurza się robak; tabliczka „THE REAL DUNE”;
  B — „The Imam Who Fought Russia for 25 Years — and Ended Up in Dune”: Szamil z szablą, za nim szereg rosyjskich żołnierzy
      w śniegu, a za plecami z piasku wyłania się robak — Szamil odwraca się zdumiony; „25 YEARS”, „…DUNE?!”;
  C — „The Muslim Rebel Who Gave Dune Its Words”: Szamil wypuszcza z dłoni karty KANLY, KINDJAL, SIETCH, które lecą na
      nitkach nad wydmę do zdziwionego fremena; „SAME WORDS?!”.

  WARIANT=A python3 miniatura.py                → miniatura/miniatura_A_en.jpg i .png (1280 × 720; szybki podgląd: JAKOSC=1)
  ROZMIAR=3840 WARIANT=A python3 miniatura.py   → 4K dla YouTube: miniatura_A_en_4k.png i .jpg (+ 1280 × 720 z tego rysunku)
  MOC=0.5 JASNOSC=0.07 python3 ../pierwszy-cesarz/fujifilm.py miniatura/miniatura_A_en_4k.png 1280 → wygląd Fujifilm (5.4)
"""
import importlib.util
import math
import os
import random
import sys
from functools import lru_cache
from pathlib import Path

os.environ["JEZYK"] = "en"
HERE = Path(__file__).resolve().parent
CESARZ = HERE.parent / "pierwszy-cesarz"
sys.path.insert(0, str(HERE))
sys.path.append(str(CESARZ))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/szamil-diuna/ujecia"))

import papier  # noqa: E402

ROZMIAR = int(os.environ.get("ROZMIAR", "0"))
papier.Q = ROZMIAR / 1280 if ROZMIAR else float(os.environ.get("JAKOSC", "2"))

from PIL import Image  # noqa: E402

import scena as S  # noqa: E402
import zestaw_kz as J  # noqa: E402
from papier import Cam, Sprite, Stage  # noqa: E402

sys.argv = [sys.argv[0], "en"]  # miniatura „Cesarza” czyta język z argumentu
_spec = importlib.util.spec_from_file_location("miniatura_cesarza", CESARZ / "miniatura.py")
M0 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M0)  # poloz, nitki, tabliczka, szyld, poloz_obrys, wyrownaj, stack_k, ekran_na_swiat

P = J.P
OUT = HERE / "miniatura"
WARIANT = os.environ.get("WARIANT", "A").upper()
TYTUL = "IMAM SHAMIL"
K_TAB = papier.Q  # tabliczki i szyld: w 4K trzykrotnie
BIALY = (252, 250, 244)

import types  # noqa: E402
from contextlib import contextmanager  # noqa: E402

from PIL import ImageDraw, ImageFilter, ImageOps  # noqa: E402

def obrys(st, spr, x, y, h, p=P.lalki + 0.01, anchor=(0.5, 1.0), gruby=9, **kw):
    """Postać z grubym białym obrysem w punkcie ekranu (x, y), wysoka na h pikseli ekranu 1280 × 720."""
    M0.poloz_obrys(st, spr, x, y, p, h, anchor, kolor=BIALY, gruby=gruby, k=max(1.0, papier.Q), **kw)


def tab(st, txt, x, y, h, rot=0.0, size=64, xs=(0.2, 0.8), p=P.rekwizyty + 0.03):
    M0.nitki(st, M0.tabliczka(txt, size, K_TAB), x, y, p, h=h, xs=xs, rot=rot)


def szyld(st, x=40, y=26, h=78, maxw=520):
    sz = M0.szyld(TYTUL, k=K_TAB)
    h = min(h, maxw * sz.h / sz.w)
    M0.nitki(st, sz, x + 0.5 * h * sz.w / sz.h, y, 0.95, h=h, xs=(0.1, 0.9), rot=-0.8)


def scena_poczatek(i_ujecia):
    """Stage z kamerą bez paralaksy (kadr wzorcowy 1:1), świat z ujęcia filmu, dekoracja już stoi."""
    st = Stage(0.0, seed=7)
    st.T = 1.0
    st.cam = Cam(640, 360, 1.0, 0.5, lens=1.0, truck=0.0)
    st.focus, st.dof = P.lalki, 0.5
    S.BUDOWA["t"] = None
    return st, S.stan(S.I[i_ujecia])


def strzal(st, x, y, kierunek, p, wielkosc=1.0):
    """Błysk z lufy (strzał z końca lufy, 1.20) i krótka smuga kuli w kierunku strzału."""
    st.put(J.glow(r=256, color=(255, 200, 110)), x, y, p, w=150 * wielkosc, anchor=(0.5, 0.5), mode="add", alpha=0.95, shadow=None)
    st.put(J.glow(r=256, color=(255, 250, 230)), x, y, p + 0.0005, w=46 * wielkosc, anchor=(0.5, 0.5), mode="add", alpha=1.0, shadow=None)
    st.line([(x + kierunek * 30, y), (x + kierunek * 160 * wielkosc, y - 6)], p, width=4, color=(255, 236, 190), alpha=0.8)


class _DrawK:
    """ImageDraw.Draw, który mnoży współrzędne i grubości linii przez k."""

    def __init__(self, im, k):
        self.d, self.k = ImageDraw.Draw(im), k

    def _xy(self, xy):
        xy = list(xy)
        if xy and isinstance(xy[0], (tuple, list)):
            return [(x * self.k, y * self.k) for x, y in xy]
        return [v * self.k for v in xy]

    def _kw(self, kw):
        if "width" in kw:
            kw["width"] = max(1, round(kw["width"] * self.k))
        return kw

    def line(self, xy, **kw):
        self.d.line(self._xy(xy), **self._kw(kw))

    def ellipse(self, xy, **kw):
        self.d.ellipse(self._xy(xy), **self._kw(kw))

    def polygon(self, xy, **kw):
        self.d.polygon(self._xy(xy), **self._kw(kw))

    def arc(self, xy, a0, a1, **kw):
        self.d.arc(self._xy(xy), a0, a1, **self._kw(kw))


class _ImageK:
    def __init__(self, k):
        self.k = k

    def __getattr__(self, n):
        return getattr(Image, n)

    def new(self, mode, size, color=0):
        return Image.new(mode, (round(size[0] * self.k), round(size[1] * self.k)), color)


@contextmanager
def _skala(k):
    stare = J.stack, J.Image, J.ImageDraw, J.ImageFilter
    J.stack = lambda w, h, parts, seed=0: M0.stack_k(w, h, parts, seed=seed, k=k)
    J.Image = _ImageK(k)
    J.ImageDraw = types.SimpleNamespace(Draw=lambda im: _DrawK(im, k))
    J.ImageFilter = types.SimpleNamespace(GaussianBlur=lambda r: ImageFilter.GaussianBlur(r * k))
    try:
        yield
    finally:
        J.stack, J.Image, J.ImageDraw, J.ImageFilter = stare


def twarz(im, s, k, ox, oy, mina):
    """Mina na arkuszu korpusu (ox, oy — gdzie leży arkusz na obrazie, w jednostkach arkusza). Najpierw skóra zakrywa oczy
    i usta z filmu, potem:
      krzyk — brwi wysoko, oczy szeroko z małymi źrenicami, usta „O” (zasadzka: „to już?!”);
      chytra — jedno oko mruga (łuk), drugie szeroko, brew uniesiona, krzywy uśmiech (Bonnie do zdjęcia z cygarem);
      twardy — oczy przymrużone, brwi w „V”, usta prosto (Hamer)."""
    q = lambda pts: [((ox + x) * k, (oy + y) * k) for x, y in pts]
    W = lambda n: max(1, round(n * k))
    d = ImageDraw.Draw(im)
    ink = J.INK + (255,)
    sk, hair = s["skora"], s["wlosy"]
    brew = J._shade(hair, 0.8) + (255,)
    d.ellipse(q([(126, 108), (184, 136)]), fill=sk + (255,))  # oczy i brwi z filmu
    if not (s["wasy"] or s["broda"]):
        d.ellipse(q([(156, 154), (184, 168)]), fill=sk + (255,))  # usta z filmu
    oczy = ((137, 124, 8.5, 7.0), (171, 122, 8.0, 7.0))
    bialko = (250, 246, 236, 255)
    if mina == "krzyk":
        for cx, cy, rx, ry in oczy:
            d.ellipse(q([(cx - rx, cy - ry - 2), (cx + rx, cy + ry + 1)]), fill=bialko, outline=ink, width=W(2))
            d.ellipse(q([(cx + 1 - 2.4, cy - 2.4), (cx + 1 + 2.4, cy + 2.4)]), fill=ink)
            d.arc(q([(cx - rx - 2, cy - ry - 16), (cx + rx + 2, cy - ry + 0)]), 200, 340, fill=brew, width=W(3.5))
        usta = q([(162, 158), (180, 184)])
        d.ellipse(usta, fill=(96, 22, 20, 255), outline=ink, width=W(2))
        if s["kobieta"]:
            d.ellipse(usta, outline=(180, 40, 50, 255), width=W(3))
    elif mina == "chytra":
        (cx, cy, rx, ry), (cx2, cy2, rx2, ry2) = oczy
        d.arc(q([(cx - rx, cy - 6), (cx + rx, cy + 8)]), 195, 345, fill=ink, width=W(3))  # mrugnięcie
        d.line(q([(cx - rx - 2, cy - 10), (cx + rx + 2, cy - 8)]), fill=brew, width=W(3.5))
        d.ellipse(q([(cx2 - rx2, cy2 - ry2 - 1), (cx2 + rx2, cy2 + ry2)]), fill=bialko, outline=ink, width=W(2))
        d.ellipse(q([(cx2 + 1.5 - 3, cy2 - 2), (cx2 + 1.5 + 3, cy2 + 4)]), fill=ink)
        d.arc(q([(cx2 - rx2 - 2, cy2 - ry2 - 16), (cx2 + rx2 + 2, cy2 - ry2 + 0)]), 200, 340, fill=brew, width=W(3.5))
        if s["kobieta"]:
            for o in (0, 1):  # krzywy uśmiech: kącik przy cygarze wyżej
                d.line(q([(158, 164 - o), (168, 167 - o), (180, 158 - o)]), fill=(180, 40, 50, 255), width=W(5), joint="curve")
            if s["kobieta"] and s.get("_cygaro"):
                pass
        else:
            d.line(q([(158, 164), (168, 167), (180, 158)]), fill=ink, width=W(3), joint="curve")
    else:  # twardy
        for n, (cx, cy, rx, ry) in enumerate(oczy):
            d.ellipse(q([(cx - rx, cy - ry + 3), (cx + rx, cy + ry - 1)]), fill=bialko, outline=ink, width=W(2))
            d.ellipse(q([(cx + 1.5 - 2.6, cy - 1), (cx + 1.5 + 2.6, cy + 4.2)]), fill=ink)
            d.line(q([(cx - rx - 1, cy - 2), (cx + rx + 1, cy - 2)]), fill=ink, width=W(3))
        d.polygon(q([(124, 108), (128, 103), (151, 114), (148, 120)]), fill=brew)
        d.polygon(q([(160, 119), (157, 113), (182, 101), (186, 106)]), fill=brew)
        d.line(q([(151, 106), (153, 114)]), fill=J._shade(sk, 0.7) + (220,), width=W(2))
        if not (s["wasy"] or s["broda"]):
            d.line(q([(160, 164), (180, 163)]), fill=ink, width=W(3))
    if s.get("_cygaro"):  # cygaro w kąciku ust, żarzący się koniec
        d.line(q([(176, 160), (220, 148)]), fill=(96, 62, 40, 255), width=W(8))
        d.line(q([(216, 149), (223, 147)]), fill=(232, 110, 60, 255), width=W(8))
        d.line(q([(219, 140), (226, 120), (220, 104)]), fill=(214, 210, 204, 150), width=W(3), joint="curve")
    return im


def postac_k(key, k, rece=(0.0, 0.0), rzecz=None, mina="krzyk", lustro=False, cygaro=False):
    """Cała lalka w jednym arkuszu w skali k (ręce na zawiasach w barkach, przednia przed korpusem), twarzą w prawo;
    rzecz = (rekwizyt, wysokość w jednostkach arkusza, kotwica chwytu) w przedniej dłoni (jak zestaw_bc.sylwetka).
    Zwraca (wycinek, kotwica stóp jako ułamek wycinka, wysokość wycinka / wysokość postaci)."""
    s = dict(J.spec(key), szer=1.0, oczy="brak", cygaro=False)
    M, TOP = 330, 330
    CW, CH = J.FIG_W + 2 * M, J.FIG_H + s["nogi"] + TOP + 40
    im = Image.new("RGBA", (round(CW * k), round(CH * k)), (0, 0, 0, 0))
    with _skala(k):
        body, arm = J._korpus_img(s), J._ramie_img(s)
    zx, zy = J.RAMIE_ZAWIAS
    dl = J.DLON[1] - zy

    def reka(name, ang):
        bx, by = J.BARK[name]
        bx, by = (M + bx) * k, (TOP + by) * k
        L = Image.new("RGBA", im.size, (0, 0, 0, 0))
        L.alpha_composite(arm, (round(bx - zx * k), round(by - zy * k)))
        L = L.rotate(ang, resample=Image.BICUBIC, center=(bx, by))
        if name == "przod" and rzecz:
            a = math.radians(ang)
            hx, hy = bx + math.sin(a) * dl * k, by + math.cos(a) * dl * k
            nm, rh, anc = rzecz
            rw, rh_, fn = J.REKWIZYTY[nm]
            rk = M0.stack_k(rw, rh_, fn(), seed=300 + len(nm), k=k * rh / rh_)
            L.alpha_composite(rk, (round(hx - anc[0] * rk.size[0]), round(hy - anc[1] * rk.size[1])))
        return L

    def z_cieniem(top, sila=0.38):
        cien = Image.new("RGBA", top.size, (28, 16, 10, 0))
        cien.putalpha(top.getchannel("A").filter(ImageFilter.GaussianBlur(3 * k)).point(lambda v: int(v * sila)))
        im.alpha_composite(cien, (round(3 * k), round(5 * k)))
        im.alpha_composite(top)

    im.alpha_composite(reka("tyl", rece[1]))
    L = Image.new("RGBA", im.size, (0, 0, 0, 0))
    L.alpha_composite(body, (round(M * k), round(TOP * k)))
    z_cieniem(L)
    twarz(im, dict(s, _cygaro=cygaro), k, M, TOP, mina)
    z_cieniem(reka("przod", rece[0]))
    box = im.getbbox()
    im = im.crop(box)
    stopa = ((M + J.FIG_W / 2) * k - box[0], (TOP + J.STOPA + s["nogi"]) * k - box[1])
    if lustro:
        im, stopa = ImageOps.mirror(im), (im.size[0] - stopa[0], stopa[1])
    spr = Sprite(im, f"mini-k-{key}-{k:.2f}-{rece}-{rzecz}-{mina}-{lustro}-{cygaro}", rim=2, clean=False, crop=False)
    return spr, (stopa[0] / im.size[0], stopa[1] / im.size[1]), im.size[1] / (k * (J.STOPA + s["nogi"] - J.CZUBEK))


def duza(st, key, x, y, h, p, rece, mina, rzecz=None, lustro=False, cygaro=False, gruby=10, rot=0.0):
    """Duża lalka stopami w (x, y) ekranu (zwykle pod kadrem — w kadrze do pasa), h — od stóp do czubka głowy, px ekranu."""
    k = max(1.0, round(h / (J.STOPA - J.CZUBEK) * papier.Q * 4) / 4)
    spr, kot, ark = postac_k(key, k, rece, rzecz, mina, lustro, cygaro)
    M0.poloz_obrys(st, spr, x, y, p, h * ark, kot, kolor=BIALY, gruby=gruby, k=k, rot=rot)


@lru_cache(None)
def zaslona(kolor, srodek, brzeg):
    """Ciemna półprzezroczysta zasłona 16:9: krycie srodek w środku, brzeg w rogach (winieta) — tło ciemnieje, a postacie
    z białym obrysem przed nią świecą (J.glow w zwykłym trybie prawie nie kryje)."""
    import numpy as np
    w, h = 320, 180
    yy, xx = np.mgrid[:h, :w]
    r = np.clip(np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / 1.41, 0, 1)
    a = (255 * (srodek + (brzeg - srodek) * r ** 1.5)).astype(np.uint8)
    rgb = np.zeros((h, w, 3), np.uint8)
    rgb[:] = kolor
    return Sprite(Image.fromarray(np.dstack([rgb, a]), "RGBA"), f"zaslona-{kolor}-{srodek}-{brzeg}", rim=0, clean=False)


# ---------- sceny ----------

Z0 = J.Z0
CX, CY = 640, 360

# kindżał w dłoni lalki-zbliżenia (postac_k bierze rekwizyty z J.REKWIZYTY: (szer., wys., kawałki)); rysunek jak
# zestaw_kz.rek_kz("kindzal"), głowica u góry — w uniesionej ręce ostrze idzie w górę
J.REKWIZYTY.setdefault("kindzal_m", (80, 420, lambda: [
    (J.ell(40, 16, 18, 14), J.SREBRO), (J.rect(30, 24, 50, 120), (70, 52, 40)), (J.rect(10, 116, 70, 132), J.SREBRO),
    (J.poly([(24, 132), (56, 132), (52, 360), (40, 414), (28, 360)]), (214, 218, 222), dict(kind="gladki")),
    (J._band((40, 140), (40, 380), 3), (170, 176, 184))]))
KINDZAL = ("kindzal_m", 150, (0.5, 70 / 420))
# Szamil do zbliżenia: bez gazyrów i kindżału u pasa — zestaw_kz dorysowuje je w skali 1, więc w powiększeniu (postac_k, k > 1)
# lądowały obok tułowia jako czarna belka z białym obrysem; zestaw_kz.py zostaje nietknięty (5.3)
J.LALKI.setdefault("szamil_m", dict(J.LALKI["szamil"], kindzal=False, gazyry=False))


def maly(st, key, x, y, h, p, rece=(0.0, 0.0), rzecz=None, flip=1.0, gruby=4):
    """Lalka filmu w kolorach (zestaw_kz.sylwetka) stopami w (x, y) ekranu, h — wysokość w px ekranu, z cienkim obrysem."""
    img = J.sylwetka(key, rece=rece, rzecz=rzecz, kolor=True)
    if flip < 0:
        img = ImageOps.mirror(img)
    spr = Sprite(img, f"mini-maly-{key}-{rece}-{rzecz}-{flip}", rim=2, clean=False)
    M0.poloz_obrys(st, spr, x, y, p, h, (0.5, 1.0), kolor=BIALY, gruby=gruby, k=max(1.0, papier.Q))


def robak_duzy(st, x, y, h, p, flip=1.0, rot=0.0, gruby=8):
    """Robak z Diuny (zestaw_kz.rek_kz("robak"), paszcza u góry) z białym obrysem, dołem schowany za wydmą."""
    spr = J.rek_kz("robak")
    if flip < 0:
        spr = Sprite(ImageOps.mirror(J.rek_kz_img("robak")), "mini-robak-lustro", rim=2, clean=False)
    M0.poloz_obrys(st, spr, x, y, p, h, (0.5, 1.0), kolor=BIALY, gruby=gruby, k=max(1.0, papier.Q), rot=rot)


def tlo(st, w, pora="zmierzch", gory_x=1180, wydma_x=260, gory=True):
    """Scena podzielona jak teatr_kz (wydma i góry Kaukazu), ale z wyborem stron i pory dnia."""
    S.niebo_pory(st, w, pora)
    if pora == "noc":
        S.ksiezyc(st, 0.0, 1.0, gory_x - 160, 120)
        S.gwiazdy(st, 0.0, 1.0, seed=15)
    if gory:
        Z0.rise(st, J.gory("dal", 2), gory_x, 610, P.gory_dal, 1.0, 0.0, 801, w=1500, wob=0.0, lift=420, haze=0.15, anchor=(0.5, 1.0), sy=0.6)
        Z0.rise(st, J.gory("srodek", 1), gory_x + 60, 700, P.gory, 1.0, 0.0, 802, w=1400, wob=0.0, lift=420, anchor=(0.5, 1.0), sy=0.62)
    Z0.rise(st, J.wydma(0), wydma_x, 700, P.wzgorza, 1.0, 0.0, 803, w=1150, wob=0.0, lift=460, anchor=(0.5, 1.0))
    Z0.rise(st, J.grunt((150, 120, 84)), CX, 800, P.droga, 1.0, 0.0, 77, w=2000, anchor=(0.5, 1.0), lift=200, wob=0)
    S.rampa(st)


def scena_a():
    """A — „Imam Shamil: The Real Holy War Hidden Inside Dune”: pustynia Arrakis o zmierzchu, z prawej z wydmy wynurza się
    wielki robak z otwartą paszczą; z lewej Szamil do pasa, twardy wzrok, kindżał w górę — góral w Diunie."""
    st, w = scena_poczatek("arrakis")
    S.arrakis_sc(st, 0.0, w, kul=False)
    M0.poloz(st, zaslona(A_KOLOR, *A_KRYCIE), 640, 360, P.wzgorza + 0.004, w=1400, anchor=(0.5, 0.5), shadow=None)
    robak_duzy(st, *A_ROBAK, P.wzgorza + 0.003, flip=-1, rot=-6)
    x, y, h = A_SZAMIL
    duza(st, "szamil_m", x, y, h, P.lalki + 0.014, (160.0, TYL), "twardy", rzecz=KINDZAL, gruby=11)
    tab(st, "THE REAL DUNE", *A_TAB, 84, rot=3)
    szyld(st, x=22, y=12, h=110, maxw=620)
    st.grade = (1.04, 0.98, 0.92)
    return st


def scena_b():
    """B — „The Imam Who Fought Russia for 25 Years — and Ended Up in Dune”, w Petersburgu (reżyser 28.11: „tę miniaturkę
    z Rosją zrób na ujęciu z St. Petersburg, aby w tle było widać te budynki”): zimowe niebo, złote iglice i śnieg, z prawej
    szereg rosyjskich żołnierzy z bagnetami („25 YEARS”), w środku Szamil z kindżałem w górę odwraca się zdumiony, bo
    z lewej z kupki piasku wynurza się robak z Diuny („…DUNE?!”)."""
    st, w = scena_poczatek("syn_na_polnoc")
    # Petersburg jak dekoracja S.petersburg, ale miasto wyżej i z prawej, nad głowami żołnierzy (reżyser 28.11: „przesuń te
    # budynki tak, żeby było je widać, a nie że są za postaciami”), na śnieżnej równinie; tło jaśniejsze („nie takie ciemne”)
    S._niebo_kz(st, w, (0.86, 0.9, 0.98))
    # chmury jak S.chmury, ale wyżej (reżyser 28.11: „przesuń te chmury przy tej wieży troszkę wyżej” — prawa chmura
    # zachodziła na iglicę)
    for i, (name, x, y, wd) in enumerate(B_CHMURY):
        J.hang(st, J.S(name, 0.5), x, y, P.chmury + i * 0.008, 1.0, 0.0, 4 + i, w=wd, sway=0.0, strings=(0.3, 0.7),
               shadow=(7, 10, 11, 0.26), haze=0.08)
    Z0.rise(st, J.iglice(), B_MIASTO[0], B_MIASTO[1], P.miasto, 1.0, 0.0, 870, w=B_MIASTO[2], wob=0.0, lift=460, anchor=(0.5, 1.0))
    # śnieżna równina od podnóża miasta do rampy (inaczej miasto wisiało nad niebem)
    M0.poloz(st, J.grunt((236, 240, 246)), CX, 800, P.miasto + 0.002, w=2200, h=800 - B_MIASTO[1] + 14, anchor=(0.5, 1.0), shadow=None,
             tint=(1.1, 1.1, 1.12))
    M0.poloz(st, zaslona(B_KOLOR, *B_KRYCIE), 640, 360, P.miasto + 0.004, w=1400, anchor=(0.5, 0.5), shadow=None)
    r = random.Random(5)
    for n in range(46):  # śnieg nad miastem
        M0.poloz(st, J.rek("kulka"), r.uniform(0, 1280), r.uniform(0, 720), P.miasto + 0.006, h=r.uniform(7, 13), anchor=(0.5, 0.5),
                 tint=(1.0, 1.0, 1.0), shadow=None)
    Z0.rise(st, J.wydma(0), B_WYDMA[0], B_WYDMA[1], P.wzgorza + 0.006, 1.0, 0.0, 803, w=B_WYDMA[2], wob=0.0, lift=460, anchor=(0.5, 1.0))
    robak_duzy(st, *B_ROBAK, P.wzgorza + 0.005, flip=1, rot=8)
    for n, x in enumerate(B_ZOLNIERZE):
        maly(st, ("zolnierz", "zolnierz2", "zolnierz3", "zolnierz4", "zolnierz5")[n % 5], x, 742, 290, P.wzgorza + 0.008 + 0.0005 * n,
             rece=(4.0, -6.0), flip=-1)  # bez karabinów: w poziomie przy biodrze wyglądały jak poręcz
    S.rampa(st)
    x, y, h = B_SZAMIL
    duza(st, "szamil_m", x, y, h, P.lalki + 0.014, (165.0, TYL), "krzyk", rzecz=KINDZAL, gruby=11, lustro=True)
    tab(st, "25 YEARS", *B_TAB1, 70, rot=-4)
    tab(st, "...DUNE?!", *B_TAB2, 76, rot=5)
    szyld(st, x=22, y=12, h=110, maxw=620)
    st.grade = (1.0, 0.99, 1.02)
    return st


def scena_c():
    """C — „The Muslim Rebel Who Gave Dune Its Words”: z lewej góry nocą i Szamil do pasa z wyciągniętą dłonią, z której lecą
    na nitkach karty KANLY, KINDJAL, SIETCH nad wydmę do zdumionego fremena po prawej; „SAME WORDS?!”."""
    st, w = scena_poczatek("slowa1")
    tlo(st, w, "noc", gory_x=140, wydma_x=1040)
    M0.poloz(st, zaslona(C_KOLOR, *C_KRYCIE), 640, 360, P.wzgorza + 0.004, w=1400, anchor=(0.5, 0.5), shadow=None)
    fx, fy, fh = C_FREMEN
    duza(st, "fremen", fx, fy, fh, P.lalki + 0.010, (40.0, 10.0), "krzyk", gruby=9, lustro=True)
    for txt, (x, y, h, r) in C_KARTY.items():
        tab(st, txt, x, y, h, rot=r, size=64)
    x, y, h = C_SZAMIL
    duza(st, "szamil_m", x, y, h, P.lalki + 0.014, (115.0, TYL), "chytra", gruby=11)
    tab(st, "SAME WORDS?!", *C_TAB, 78, rot=-3)
    szyld(st, x=22, y=12, h=110, maxw=620)
    st.grade = (1.02, 0.99, 0.97)
    return st


TYL = -6.0  # tylna ręka za tułowiem (przy 20° odstawała od biodra jak czarna belka z białym obrysem)
# położenia w pikselach ekranu 1280 × 720 (stopy dużych postaci pod kadrem — w kadrze do pasa)
A_KOLOR, A_KRYCIE = (40, 14, 6), (0.45, 0.8)
A_ROBAK = (980, 800, 640)  # paszcza pod tabliczką, cała w kadrze
A_SZAMIL = (360, 1330, 1120)
A_TAB = (1010, 20)
B_KOLOR, B_KRYCIE = (30, 34, 60), (0.06, 0.42)
B_MIASTO = (960, 455, 1000)  # środek, linia stóp i szerokość iglic
B_CHMURY = (("cloud_left", 230, 40, 520), ("cloud_center", 690, 14, 560), ("cloud_right", 1090, 30, 460))
B_WYDMA = (190, 790, 620)
B_ROBAK = (200, 790, 600)
B_ZOLNIERZE = (860, 960, 1060, 1160)
B_SZAMIL = (650, 1330, 1120)
B_TAB1 = (1130, 20)
B_TAB2 = (115, 240)
C_KOLOR, C_KRYCIE = (8, 10, 26), (0.35, 0.75)
C_FREMEN = (1060, 1250, 980)
C_KARTY = {"KANLY": (560, 140, 66, -6), "KINDJAL": (720, 250, 66, 4), "SIETCH": (870, 120, 66, -3)}
C_SZAMIL = (300, 1330, 1120)
C_TAB = (900, 560)


SCENY = {"A": scena_a, "B": scena_b, "C": scena_c}


def main():
    OUT.mkdir(exist_ok=True)
    img = SCENY[WARIANT]().render()
    nazwa = f"miniatura_{WARIANT}_en"
    if ROZMIAR:
        duzy = M0.wyrownaj(img, 1.2 * papier.Q * 0.7)
        png, jpg = OUT / f"{nazwa}_{ROZMIAR // 960}k.png", OUT / f"{nazwa}_{ROZMIAR // 960}k.jpg"
        duzy.save(png, optimize=True)
        duzy.convert("RGB").save(jpg, quality=93)
        maly = M0.wyrownaj(img.resize((1280, 720), Image.LANCZOS), 1.2)
    else:
        maly = M0.wyrownaj(img.resize((1280, 720), Image.LANCZOS), 1.2)
    maly.save(OUT / f"{nazwa}.png", optimize=True)
    maly.convert("RGB").save(OUT / f"{nazwa}.jpg", quality=92)
    print(OUT / f"{nazwa}.jpg")


if __name__ == "__main__":
    main()
