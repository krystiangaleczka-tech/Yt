"""Własny zestaw wycinków papierowych filmu o firmie NVIDIA (Wytyczne 1.33 — 100% własny teatr papierowy 2.5D).

Stylistyka kanału Paper Theatre (wzór: „Warren Buffett”, „Joulupukki”, „Bonnie and Clyde”):
- Lalki w profilu 3/4 z wycinanym papierowym nosem, ciemnymi oczami-kreskami (bez białych piłeczek), rumieńcem i ubraniami
  z gniecionego papieru o poszarpanych krawędziach (edge=2, shade).
- Wielowarstwowe scenografie z wyciętymi otworami okien i drzwi, drewnianymi posadzkami i rampą teatru, aby kamera 2.5D
  miała prawdziwą głębię ostrości i paralaksę — zero płaskich teł ImageDraw ani czarnych próżni.
- Zero nazw wycinków z innych filmów (scripts/kontrola_filmu.py → 0 obcych).
"""
import hashlib
import inspect
import math
import random
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import zestaw as Z0  # noqa: E402
from papier import CX, CY, H, W, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401
from zestaw import (FONT_PL, PL_IDX, S, ell, flame, glue, glyphs, hang, over,  # noqa: E402,F401
                    paper as z0_paper, piece, poly, prop, rough_mask, stage_floor, tag)

P = Z0.P
Z0.tr = lambda txt: txt
if not Z0.ASSETS.exists():
    _alt_assets = Path("/Users/krystiangaleczka/Documents/YT/output/imperium-papierowe/assets")
    if _alt_assets.exists():
        Z0.ASSETS = _alt_assets

FONT = str(HERE.parents[1] / "pilot/fonts/Montserrat.ttf")
if not Path(FONT).exists():
    FONT = "/Users/krystiangaleczka/Documents/YT/pilot/fonts/Montserrat.ttf"
_WYCINKI = HERE / "build" / "wycinki"

# Paleta papierowa NVIDII — bogate, ciepłe i materiałowe kartony z akcentami szmaragdu, bursztynu, mrozu i czerwieni
GRANAT = (28, 42, 66)
GRAFIT = (58, 66, 78)
SZMARAGD = (62, 162, 92)
NEON_ZIEL = (96, 204, 72)
BURSZTYN = (214, 144, 72)
TORONTO = (56, 86, 118)
CZERWIEN = (188, 56, 48)
KREM = (242, 234, 214)
GAZETA = (236, 228, 206)
SKORA = (238, 206, 172)
SKORA_AZJA = (236, 202, 166)
ZLOTO = (212, 170, 74)
TUSZ = (40, 28, 24)
DREWN_CIEM = (86, 56, 40)
DREWN_JASN = (146, 108, 72)


def _shade(c, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in c)


def rect(x, y, w, h):
    """Prostokąt (x, y, szerokość, wysokość) do wycinania części lalek, mebli i dekoracji."""
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])


def rbox(x0, y0, x1, y1):
    """Prostokąt (x0, y0, x1, y1) w układzie pudełkowym."""
    return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def _band(p0, p1, wd):
    (x0, y0), (x1, y1) = p0, p1
    L = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / L * wd / 2, (x1 - x0) / L * wd / 2
    return poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])


def _kolka(pts, r):
    return lambda d, s: [d.ellipse([(x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s], fill=255) for x, y in pts]


@lru_cache(None)
def _font(sz, weight=800):
    f = ImageFont.truetype(FONT, int(sz))  # bez cichego zastępstwa: brak fontu = błąd, nie prostokąty (16.12.2026)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def _txt(im, x, y, txt, sz=24, fill=KREM, anchor="mm", stroke=0, sfill=(20, 22, 28), serif=False):
    d = ImageDraw.Draw(im)
    if serif:
        try:
            f = ImageFont.truetype(FONT_PL, int(sz), index=PL_IDX)
        except Exception:
            f = _font(sz)
    else:
        f = _font(sz)
    kw = dict(anchor=anchor, fill=fill)
    if stroke:
        kw.update(stroke_width=stroke, stroke_fill=sfill)
    d.text((x, y), txt, font=f, **kw)


def _tekst_p(txt, size, xy, kolor=TUSZ, anchor="mm"):
    """Napis z papieru w czcionce szeryfowej kanału (Baskerville) wycinany w stack()."""
    fn = glyphs(txt, size, FONT_PL, PL_IDX, xy, anchor)
    fn._nv_tekst = ("p", txt, size, xy, anchor, kolor)
    return (fn, kolor, dict(kind="gladki", rough=0.4))


def _tekst_m(txt, size, xy, kolor=TUSZ, anchor="mm"):
    """Techniczny napis z papieru (Montserrat Bold) wycinany w stack() dla chipów/sprzętu."""
    def fn(d, s):
        f = _font(size * s, weight=800)
        d.text((xy[0] * s, xy[1] * s), txt, font=f, fill=255, anchor=anchor)
    fn._nv_tekst = ("m", txt, size, xy, anchor, kolor)
    return (fn, kolor, dict(kind="gladki", rough=0.35))


def paper(w, h, color, seed=0, contrast=0.75, kind="gladki"):
    return z0_paper(Image.new("L", (int(w), int(h)), 255), color, kind=kind, seed=seed, contrast=contrast)


def glow(color=(255, 214, 150), r=256):
    return Z0.glow(r=int(r), color=tuple(color))


def stack(w, h, parts, seed=0):
    return Z0.stack(w, h, parts, seed=seed)


def stack_d(w, h, parts, seed=0, detale=None):
    """Duży arkusz z cache na dysku (output/nvidia/build/wycinki/) — liczy się raz i natychmiast wczytuje."""
    fr = sys._getframe(1)
    co = fr.f_code
    src = inspect.getsource(co)
    args = [(k, fr.f_locals.get(k)) for k in co.co_varnames[:co.co_argcount]]
    stale = [(k, fr.f_globals.get(k)) for k in co.co_names
             if isinstance(fr.f_globals.get(k), (int, float, str, tuple, list, dict)) and k.isupper()]
    klucz = hashlib.sha1((src + repr(args) + repr(stale) + f"{w}x{h}-{seed}").encode()).hexdigest()[:20]
    path = _WYCINKI / f"{co.co_name}-{klucz}.png"
    if path.exists():
        try:
            return Image.open(path).convert("RGBA")
        except Exception:
            pass
    im = stack(w, h, parts, seed=seed)
    if detale is not None:
        detale(ImageDraw.Draw(im), im)
    _WYCINKI.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{random.randint(0, 10 ** 9)}.tmp.png")
    im.save(tmp)
    tmp.replace(path)
    return im


def _wytnij_okna(im, okna):
    """Wycina prostokątne otwory okien/drzwi w ścianie (alfa=0), aby prześwitywało tło na dalszym planie 2.5D."""
    a = np.asarray(im.getchannel("A")).copy()
    for x0, y0, x1, y1 in okna:
        a[int(y0):int(y1), int(x0):int(x1)] = 0
    im.putalpha(Image.fromarray(a))
    return im


# ─── LALKI W STYLU PAPER THEATRE (profil 3/4, papierowy nos, oczy-kreski, gniecione tkaniny) ───
FIG_W, FIG_H, STOPA, BIODRO, CZUBEK = 300, 690, 676, 412, 62
BARK = {"przod": (182, 222), "tyl": (120, 222)}
RAMIE_W, RAMIE_H, RAMIE_ZAWIAS, DLON = 110, 300, (55, 26), (55, 232)
OCZY = ((137, 124), (171, 122))

BAZA = dict(kobieta=False, skora=SKORA, wlosy=(64, 48, 36), fryzura="krotkie",
            stroj="koszula", gora=(76, 92, 118), dol=(56, 62, 76), koszula=(238, 234, 222),
            krawat=(62, 152, 86), kurtka=False, korona=False, sluchawki=False, fartuch=False,
            bandanka=False, rekaw=None, okulary=False, broda=False, wasy=False, buty=(42, 34, 30),
            kolnierzyk=(244, 240, 230), pas=None, okulary_kolor=(36, 30, 28), usta="linia",
            oczy="otwarte", szer=1.0, nogi=0, siwe=False, ziarno="")

LALKI = {
    "jensen_mlody": dict(skora=SKORA_AZJA, wlosy=(34, 32, 36), fryzura="zaczesane", okulary=True,
                         stroj="koszula", gora=(234, 236, 236), dol=(54, 60, 74), koszula=(236, 238, 236),
                         krawat=(52, 148, 82), rekaw=(234, 236, 236), szer=0.98, ziarno="jensen1"),
    "jensen": dict(skora=SKORA_AZJA, wlosy=(198, 200, 204), fryzura="zaczesane", okulary=True, siwe=True,
                   stroj="kurtka", gora=(44, 46, 54), dol=(42, 46, 56), koszula=(38, 40, 46),
                   krawat=None, kurtka=True, rekaw=(44, 46, 54), szer=1.02, ziarno="jensen2"),
    "malachowsky": dict(wlosy=(122, 88, 58), fryzura="krotkie", okulary=True,
                        stroj="koszula", gora=(182, 204, 222), dol=(68, 74, 88), koszula=(232, 236, 242),
                        krawat=(62, 86, 128), rekaw=(182, 204, 222), szer=1.0, ziarno="chris"),
    "priem": dict(wlosy=(82, 58, 42), fryzura="krecone",
                  stroj="kamizelka", gora=(96, 110, 86), dol=(68, 64, 58), koszula=(236, 230, 214),
                  krawat=None, rekaw=(236, 230, 214), szer=1.02, ziarno="curtis"),
    "valentine": dict(wlosy=(228, 224, 216), fryzura="zaczesane", siwe=True,
                      stroj="garnitur", gora=(62, 66, 82), dol=(54, 58, 72), koszula=(240, 236, 228),
                      krawat=(164, 46, 44), rekaw=(62, 66, 82), szer=1.12, ziarno="don"),
    "irimajiri": dict(skora=SKORA_AZJA, wlosy=(142, 144, 150), fryzura="krotkie", okulary=True, siwe=True,
                      stroj="garnitur", gora=(52, 64, 92), dol=(46, 56, 82), koszula=(240, 240, 242),
                      krawat=(82, 98, 142), rekaw=(52, 64, 92), szer=0.98, ziarno="sega"),
    "dfx_krol": dict(wlosy=(88, 62, 42), fryzura="zaczesane", korona=True, wasy=True,
                     stroj="garnitur", gora=(112, 58, 138), dol=(82, 42, 102), koszula=(242, 234, 212),
                     krawat=(212, 170, 74), rekaw=(112, 58, 138), szer=1.12, ziarno="dfx"),
    "buck": dict(wlosy=(96, 70, 48), fryzura="krecone", okulary=True,
                 stroj="kamizelka", gora=(108, 118, 134), dol=(64, 72, 90), koszula=(234, 234, 232),
                 krawat=None, rekaw=(234, 234, 232), szer=0.96, ziarno="buck"),
    "hinton": dict(wlosy=(218, 216, 212), fryzura="krecone", okulary=True, siwe=True,
                   stroj="garnitur", gora=(124, 102, 78), dol=(86, 74, 62), koszula=(236, 234, 226),
                   krawat=(120, 56, 52), rekaw=(124, 102, 78), szer=1.02, ziarno="hinton"),
    # Alex i Ilya nie mogą wyglądać jak klony (ocena 16.12.2026: „identyczne klony w tej samej bluzie”):
    # Alex — jasnobrązowe kręcone włosy, bordowa kurtka; Ilya — czarne zaczesane włosy, broda, zielony sweter-koszula
    "alex": dict(wlosy=(138, 98, 58), fryzura="krecone",
                 stroj="kurtka", kurtka=True, gora=(150, 56, 52), dol=(60, 64, 78), koszula=(236, 232, 220),
                 krawat=None, rekaw=(150, 56, 52), szer=0.94, ziarno="alex"),
    "ilya": dict(wlosy=(30, 28, 30), fryzura="zaczesane", broda=True,
                 stroj="koszula", gora=(74, 120, 84), dol=(44, 46, 54), koszula=(74, 120, 84),
                 krawat=None, rekaw=(74, 120, 84), szer=0.97, ziarno="ilya"),
    "dally": dict(wlosy=(204, 202, 198), fryzura="krotkie", okulary=True, siwe=True,
                  stroj="garnitur", gora=(72, 82, 98), dol=(56, 62, 76), koszula=(238, 238, 234),
                  krawat=(62, 146, 98), rekaw=(72, 82, 98), szer=1.02, ziarno="dally"),
    "analityk1": dict(wlosy=(56, 44, 36), fryzura="zaczesane", stroj="garnitur", gora=(62, 66, 78),
                      dol=(52, 56, 66), koszula=(240, 238, 232), krawat=(182, 52, 46), rekaw=(62, 66, 78), szer=1.0, ziarno="an1"),
    "analityk2": dict(wlosy=(142, 116, 84), fryzura="krotkie", okulary=True, wasy=True, stroj="garnitur", gora=(78, 82, 92),
                      dol=(60, 64, 74), koszula=(234, 234, 230), krawat=(174, 48, 44), rekaw=(78, 82, 92), szer=1.04, ziarno="an2"),
    "analityk3": dict(wlosy=(44, 38, 34), fryzura="krotkie", stroj="garnitur", gora=(54, 62, 80),
                      dol=(46, 52, 68), koszula=(240, 238, 232), krawat=(208, 150, 54), rekaw=(54, 62, 80), szer=0.98, ziarno="an3"),
    "inzynier1": dict(wlosy=(82, 62, 44), fryzura="krotkie", okulary=True, stroj="koszula", gora=(168, 192, 178),
                      dol=(72, 76, 86), koszula=(168, 192, 178), krawat=None, rekaw=(168, 192, 178), szer=0.96, ziarno="inz1"),
    "inzynier2": dict(wlosy=(48, 40, 36), fryzura="krecone", stroj="kamizelka", gora=(94, 122, 138),
                      dol=(60, 64, 76), koszula=(232, 232, 228), krawat=None, rekaw=(232, 232, 228), szer=0.98, ziarno="inz2"),
    "gracz": dict(wlosy=(136, 94, 54), fryzura="krecone", sluchawki=True, stroj="koszula", gora=(184, 80, 62),
                  dol=(58, 68, 92), koszula=(184, 80, 62), krawat=None, rekaw=(184, 80, 62), szer=0.94, ziarno="gracz"),
    # inżynierka NVIDII 1996 (zwolnienia_96 — wynosi karton razem z dwoma inżynierami)
    "inzynierka": dict(kobieta=True, wlosy=(70, 46, 34), fryzura="fala", stroj="sukienka", gora=(150, 110, 150),
                       dol=(70, 66, 84), kolnierzyk=(236, 232, 224), rekaw=(150, 110, 150), okulary=True, szer=0.94,
                       ziarno="inzk"),
    # makler na sali giełdowej (ipo_dzwon 1999, splity_480 2024): żółta marynarka maklera, granatowy krawat
    "makler": dict(wlosy=(120, 82, 52), fryzura="krotkie", stroj="kurtka", kurtka=True, gora=(232, 190, 46),
                   dol=(58, 60, 70), koszula=(244, 244, 240), krawat=(40, 58, 120), rekaw=(232, 190, 46), szer=1.04,
                   ziarno="makl"),
    # urzędnik Segi sprzedający akcje NVIDII (sega_sprzedaz 1999): młody, granatowy garnitur, czerwony krawat
    "urzednik_sega": dict(skora=SKORA_AZJA, wlosy=(30, 28, 32), fryzura="zaczesane", stroj="garnitur", gora=(40, 48, 70),
                          dol=(36, 42, 62), koszula=(244, 244, 246), krawat=(186, 40, 44), rekaw=(40, 48, 70), szer=0.96,
                          ziarno="urzs"),
    # likwidator w hali zamykanej firmy (ikos_sejf 1996): szara kurtka robocza, siwy, wąsy, okulary, bordowy krawat
    "likwidator": dict(wlosy=(150, 146, 140), fryzura="krotkie", siwe=True, wasy=True, okulary=True, stroj="kurtka",
                       gora=(112, 106, 92), dol=(66, 64, 62), koszula=(222, 216, 200), krawat=(128, 48, 44), kurtka=True,
                       rekaw=(112, 106, 92), szer=1.06, ziarno="likw"),
    # sprzedawca w sklepie komputerowym (nv1_polki 1995, riva_premiera 1997): kamizelka sklepu, żółty krawat jak cenówki
    "sprzedawca": dict(wlosy=(92, 62, 40), fryzura="zaczesane", wasy=True, stroj="kamizelka", gora=(44, 108, 128),
                       dol=(62, 64, 72), koszula=(238, 234, 222), krawat=(226, 186, 60), rekaw=(238, 234, 222), szer=1.02,
                       ziarno="sprz"),
    # naukowczyni na Stanfordzie (stanford_haki, buck_rekrutacja 2004): biały fartuch laboratoryjny, siwiejące włosy, okulary
    "naukowczyni": dict(kobieta=True, wlosy=(150, 130, 112), fryzura="fala", okulary=True, stroj="kurtka", kurtka=True,
                        gora=(236, 236, 232), dol=(70, 74, 88), koszula=(150, 60, 64), kolnierzyk=(236, 236, 232),
                        rekaw=(236, 236, 232), szer=0.96, ziarno="nauk"),
    # klienci kawiarni z laptopami (bump_dym, lipiec 2008): student z brodą, starszy pan w kamizelce, kobieta w musztardowej sukience
    "klient1": dict(wlosy=(60, 44, 34), fryzura="krotkie", broda=True, stroj="koszula", gora=(96, 124, 100), dol=(64, 70, 84),
                    koszula=(96, 124, 100), krawat=None, rekaw=(96, 124, 100), szer=0.98, ziarno="kli1"),
    "klient2": dict(wlosy=(156, 146, 136), fryzura="krotkie", okulary=True, siwe=True, stroj="kamizelka", gora=(70, 92, 140),
                    dol=(84, 76, 66), koszula=(228, 224, 212), krawat=None, rekaw=(228, 224, 212), szer=1.02, ziarno="kli2"),
    "klientka": dict(kobieta=True, wlosy=(46, 32, 28), fryzura="fala", stroj="sukienka", gora=(204, 152, 58), dol=(96, 74, 60),
                     kolnierzyk=(240, 236, 226), rekaw=(204, 152, 58), szer=0.92, ziarno="klk"),
    "kelnerka": dict(kobieta=True, wlosy=(196, 148, 82), fryzura="fala", fartuch=True, stroj="sukienka",
                     gora=(192, 86, 82), dol=(174, 72, 70), kolnierzyk=(244, 240, 230), pas=(240, 232, 214),
                     rekaw=(192, 86, 82), szer=0.92, ziarno="kel"),
    "tata": dict(wlosy=(162, 156, 148), fryzura="krotkie", wasy=True, okulary=True, siwe=True, stroj="kamizelka",
                 gora=(138, 108, 78), dol=(78, 72, 66), koszula=(234, 228, 214), krawat=None, rekaw=(234, 228, 214),
                 szer=1.04, ziarno="tata"),
    "tatuazysta": dict(wlosy=(38, 34, 36), fryzura="krotkie", bandanka=True, broda=True, stroj="koszula",
                       gora=(52, 52, 60), dol=(52, 60, 78), koszula=(52, 52, 60), krawat=None, rekaw=SKORA,
                       szer=1.06, ziarno="tat"),
    "dziecko1": dict(skora=SKORA_AZJA, wlosy=(34, 32, 36), fryzura="krotkie", stroj="koszula", gora=(84, 148, 188),
                     dol=(58, 68, 88), koszula=(84, 148, 188), krawat=None, rekaw=(84, 148, 188),
                     szer=0.86, nogi=-90, ziarno="dz1"),
    "dziecko2": dict(kobieta=True, skora=SKORA_AZJA, wlosy=(38, 34, 36), fryzura="fala", stroj="sukienka",
                     gora=(192, 98, 122), dol=(172, 82, 106), kolnierzyk=(244, 240, 230),
                     rekaw=(192, 98, 122), szer=0.84, nogi=-100, ziarno="dz2"),
}
# Warianty z zaskoczoną buzią „O” (wytyczne 1.20 — zero zmiany lalki na inną, tylko ten sam ziarno_spec!)
LALKI["kelnerka_o"] = dict(LALKI["kelnerka"], usta="o")
LALKI["analityk2_bez"] = dict(LALKI["analityk2"], okulary=False)  # wallstreet08: zdjął okulary (krach_80), okulary osobnym wycinkiem
LALKI["dfx_krol_bez"] = dict(LALKI["dfx_krol"], korona=False)  # targi99: korona osobnym wycinkiem (przekrzywia się i spada)
LALKI["tata_o"] = dict(LALKI["tata"], usta="o")
LALKI["jensen_o"] = dict(LALKI["jensen"], usta="o")
LALKI["jensen_mlody_o"] = dict(LALKI["jensen_mlody"], usta="o")
LALKI["jensen_rekaw"] = dict(LALKI["jensen"], rekaw=SKORA_AZJA)  # tatuaz: podwinięte rękawy skórzanej kurtki
LALKI["jensen_rekaw_o"] = dict(LALKI["jensen_rekaw"], usta="o")
# dorosłe dzieci Jensena (tatuaz_placz): te same twarze co dziecko1/dziecko2, pełny wzrost
LALKI["syn"] = dict(LALKI["dziecko1"], nogi=0, szer=0.98, gora=(70, 120, 160), koszula=(70, 120, 160), rekaw=(70, 120, 160))
LALKI["corka"] = dict(LALKI["dziecko2"], nogi=0, szer=0.92)
# akt 5 (D12): górnicy kryptowalut zrzucający karty pod sklepem (krypto_wyprzedaz 2022) — bluza i kurtka robocza
LALKI["gornik1"] = dict(wlosy=(58, 46, 38), fryzura="krotkie", broda=True, bandanka=True, stroj="kurtka", kurtka=True,
                        gora=(74, 84, 66), dol=(52, 58, 70), koszula=(46, 48, 52), krawat=None, rekaw=(74, 84, 66), szer=1.04,
                        ziarno="gor1")
LALKI["gornik2"] = dict(wlosy=(150, 98, 52), fryzura="krecone", okulary=True, sluchawki=True, stroj="koszula",
                        gora=(150, 70, 58), dol=(60, 64, 76), koszula=(150, 70, 58), krawat=None, rekaw=(150, 70, 58), szer=0.96,
                        ziarno="gor2")
# badaczka OpenAI przy monitorze (chatgpt_start, listopad 2022): granatowy sweter, kucyk
LALKI["badaczka"] = dict(kobieta=True, wlosy=(52, 38, 30), fryzura="fala", stroj="koszula", gora=(52, 70, 110),
                         dol=(54, 58, 72), koszula=(52, 70, 110), krawat=None, rekaw=(52, 70, 110), szer=0.92, ziarno="bad")
# kupiec chipów AI w kolejce po H100 (kolejka_h100 2023): grafitowy garnitur, zielony krawat
LALKI["kupiec"] = dict(wlosy=(96, 72, 52), fryzura="zaczesane", okulary=True, stroj="garnitur", gora=(58, 62, 72),
                       dol=(50, 54, 64), koszula=(240, 240, 236), krawat=(62, 152, 86), rekaw=(58, 62, 72), szer=1.0,
                       ziarno="kup")


def spec(key):
    s = dict(BAZA)
    s.update(LALKI[key])
    return s


def _wlosy_tyl(s, parts):
    h, fr = s["wlosy"], s["fryzura"]
    if fr == "fala":
        parts.append((poly([(106, 110), (198, 108), (204, 174), (186, 198), (118, 198), (100, 170)]), h, dict(edge=2)))
    elif fr == "krecone":
        pts = [(104, 128), (106, 154), (196, 148), (194, 124)]
        parts.append((_kolka(pts, 18), h, dict(edge=2)))


def _wlosy_przod(s, parts):
    h, fr = s["wlosy"], s["fryzura"]
    if fr in ("krotkie", "siwe"):
        parts.append((poly([(112, 120), (114, 90), (132, 74), (160, 68), (184, 78), (194, 100), (192, 112), (178, 98),
                            (150, 92), (126, 104)]), h, dict(edge=2)))
    elif fr == "zaczesane":
        parts.append((poly([(112, 122), (112, 90), (130, 70), (166, 62), (192, 74), (198, 98), (190, 106), (170, 90),
                            (146, 92), (124, 106)]), h, dict(kind="gladki", contrast=0.75, edge=2)))
    elif fr == "krecone":
        pts = [(114, 100), (126, 80), (146, 72), (168, 72), (186, 84), (194, 102), (112, 120)]
        parts.append((_kolka(pts, 17), h, dict(edge=2)))
    else:
        parts.append((poly([(110, 124), (112, 90), (134, 72), (162, 66), (188, 78), (198, 104), (192, 116), (176, 96),
                            (150, 92), (124, 106)]), h, dict(edge=2)))


def _korpus_img(s, seed_spec=None, twarz=True, skaluj=True):
    """Lalka papierowa w stylu Paper Theatre: nogi, tułów z gniecionego kartonu, szyja, głowa 3/4 z nosem.
    twarz=False — sam arkusz bez oczu, brwi, okularów i ust (rig 1.37: twarz rysuje _twarz() dla każdej miny)."""
    L = s["nogi"]
    w, h = FIG_W, FIG_H + L
    Y = lambda y: y + L if y >= BIODRO else y
    PL = lambda pts: poly([(x, Y(y)) for x, y in pts])
    sk, g, d_, buty, st = s["skora"], s["gora"], s["dol"], s["buty"], s["stroj"]
    parts = []
    _wlosy_tyl(s, parts)
    parts.append((rbox(136, 158, 166, 216), _shade(sk, 0.92)))  # szyja

    if s["kobieta"]:
        parts += [
            (PL([(112, 540), (136, 540), (134, 654), (116, 654)]), _shade(sk, 0.94)),
            (PL([(164, 540), (188, 540), (186, 654), (168, 654)]), _shade(sk, 0.88)),
            (PL([(108, 648), (140, 648), (150, 668), (148, 676), (108, 676)]), buty),
            (PL([(162, 648), (194, 648), (204, 668), (202, 676), (162, 676)]), _shade(buty, 0.9)),
            (PL([(92, 330), (208, 330), (228, 566), (72, 566)]), d_, dict(edge=2, shade=0.16)),
            (poly([(98, 204), (202, 204), (208, 336), (92, 336)]), g, dict(edge=2, shade=0.12)),
        ]
        if s.get("kolnierzyk"):
            parts += [
                (poly([(118, 200), (152, 208), (150, 232), (122, 226)]), s["kolnierzyk"]),
                (poly([(152, 208), (186, 200), (182, 226), (154, 232)]), s["kolnierzyk"]),
            ]
        if s.get("fartuch"):
            parts.append((PL([(108, 330), (192, 330), (204, 540), (96, 540)]), (244, 240, 230), dict(kind="gladki", edge=2, contrast=0.6)))
        if s.get("pas"):
            parts.append((poly([(92, 326), (208, 326), (210, 342), (90, 342)]), s["pas"]))
    else:
        parts += [
            (PL([(90, 404), (152, 404), (148, 654), (100, 654)]), d_, dict(edge=2, shade=0.14)),
            (PL([(150, 404), (210, 404), (206, 654), (156, 654)]), _shade(d_, 0.9), dict(edge=2, shade=0.14)),
            (PL([(92, 648), (146, 648), (166, 664), (162, 676), (92, 676)]), buty),
            (PL([(154, 648), (208, 648), (228, 664), (224, 676), (154, 676)]), _shade(buty, 0.9)),
        ]
        dl = 452 if st in ("garnitur", "kurtka") else 420
        parts.append((poly([(94, 204), (206, 204), (214, 300), (222, dl), (78, dl), (86, 300)]),
                      s["koszula"] if st == "kamizelka" else g, dict(edge=2, shade=0.14)))
        if st == "kamizelka":
            parts.append((poly([(104, 214), (196, 214), (204, 420), (96, 420)]), g, dict(edge=2, shade=0.12)))
        elif st in ("garnitur", "kurtka"):
            parts.append((poly([(126, 204), (176, 204), (152, 262)]), s["koszula"]))
            if s.get("krawat"):
                parts.append((poly([(146, 212), (158, 212), (162, 290), (152, 304), (142, 290)]), s["krawat"], dict(edge=1)))
            kl = _shade(g, 1.22 if st == "kurtka" else 0.84)
            parts += [
                (poly([(118, 204), (138, 204), (152, 274), (138, 306), (112, 254)]), kl, dict(edge=1)),
                (poly([(164, 204), (186, 204), (190, 254), (164, 306), (152, 274)]), kl, dict(edge=1)),
            ]
            if s.get("kurtka"):
                # srebrny suwak i ukośne zamki kieszeni słynnej kurtki Jensena
                parts.append((rbox(149, 256, 155, dl - 6), (192, 198, 206), dict(kind="gladki")))
                parts.append((_band((104, 326), (132, 336), 6), (170, 176, 186)))
                parts.append((_band((168, 336), (196, 326), 6), (170, 176, 186)))
        elif st == "koszula" and s.get("krawat"):
            parts.append((poly([(146, 212), (158, 212), (162, 310), (152, 324), (142, 310)]), s["krawat"], dict(edge=1)))

    # głowa 3/4: ucho, owal twarzy i wycięty papierowy nos (jak w Buffecie!)
    parts += [
        (ell(118, 132, 9, 13), _shade(sk, 0.95)),
        (ell(152, 128, 38, 48), sk, dict(kind="gladki", contrast=0.6, edge=2)),
        (poly([(184, 112), (200, 138), (186, 146)]), sk, dict(kind="gladki", contrast=0.6)),
    ]
    _wlosy_przod(s, parts)
    if s.get("bandanka"):
        parts.append((rbox(112, 86, 196, 106), CZERWIEN, dict(edge=1)))
    if s.get("korona"):
        parts.append((poly([(112, 84), (118, 42), (136, 66), (154, 32), (172, 66), (190, 42), (196, 84)]), ZLOTO, dict(edge=2)))
    if s.get("sluchawki"):
        parts.append((ell(112, 130, 14, 22), (48, 52, 62), dict(edge=2)))
        parts.append((poly([(110, 108), (118, 66), (154, 54), (186, 66), (194, 100), (184, 102), (176, 74), (154, 64), (126, 74), (118, 110)]), (54, 58, 68), dict(edge=1)))
    if s.get("broda"):
        parts.append((poly([(140, 160), (176, 150), (194, 148), (190, 176), (172, 202), (150, 196), (136, 180)]), s["wlosy"], dict(edge=1)))
    if s.get("wasy") or s.get("broda"):
        parts.append((poly([(160, 154), (192, 148), (190, 157), (166, 160)]), _shade(s["wlosy"], 0.8)))

    src = seed_spec or s
    zi = src.get("ziarno") or str(sorted(src.items()))
    im = stack(w, h, parts, seed=(sum(map(ord, zi)) * 13) % 997 + 17)
    d = ImageDraw.Draw(im)
    # miękki rumieniec papierowy
    blush = Image.new("L", (w, h), 0)
    ImageDraw.Draw(blush).ellipse([160, 136, 184, 152], fill=72 if s["kobieta"] else 38)
    blush = blush.filter(ImageFilter.GaussianBlur(4))
    tint = Image.new("RGBA", (w, h), (220, 110, 100, 0))
    tint.putalpha(blush)
    im.alpha_composite(tint)
    if st in ("garnitur", "kurtka") and not s["kobieta"]:
        for yy in (316, 360, 404):
            d.ellipse([146, yy, 154, yy + 8], fill=_shade(g, 0.55) + (230,))
    if twarz:
        _twarz(im, s, "zdziwienie" if s.get("usta") == "o" else "neutral")
    if skaluj and s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


MINY = ("neutral", "radosc", "zdziwienie", "zlosc", "strach", "placz")  # strach, placz: ocena 16.12.2026 („oczy i brwi prawie nie grają”)
SZYJA_V = 200  # obrót głowy (skinienia) wokół szyi: punkt (151, SZYJA_V) arkusza korpusu


def _twarz(im, s, mina="neutral", oczy="otwarte", usta=None):
    """Oczy-kreski, brwi, okulary i usta na arkuszu korpusu (Wytyczne 1.37: cztery miny, mrugnięcie, mowa).
    mina: neutral · radosc (oczy-łuki, uśmiech) · zdziwienie (brwi w górę, „O”) · zlosc (brwi w dół, usta w podkówkę);
    oczy: otwarte | zamkniete (mrugnięcie); usta: None (z miny) | "mowi" (otwarte w mowie)."""
    d = ImageDraw.Draw(im)
    ink = TUSZ + (235,)
    sk = s["skora"]
    brew = _shade(s["wlosy"], 0.8) + (240,)
    dy_b = {"neutral": 0, "radosc": -3, "zdziwienie": -8, "zlosc": 2, "strach": -6, "placz": -2}[mina]
    for x0, x1, yy in ((130, 144, 124), (164, 178, 122)):
        lewe = x0 < 150
        if mina in ("strach", "placz"):  # brwi w „daszek”: wewnętrzne końce wysoko, zewnętrzne nisko (lęk, żal)
            a, b = ((x0 - 2, yy - 6 + dy_b), (x1 + 2, yy - 15 + dy_b)) if lewe else ((x0 - 2, yy - 15 + dy_b), (x1 + 2, yy - 6 + dy_b))
            d.line([a, b], fill=brew, width=5)
        elif mina == "zlosc":  # brwi ściągnięte ku nosowi (wewnętrzny koniec niżej)
            a, b = ((x0 - 2, yy - 13), (x1 + 2, yy - 6)) if lewe else ((x0 - 2, yy - 6), (x1 + 2, yy - 14))
            d.line([a, b], fill=brew, width=5)
        elif mina == "zdziwienie":  # brwi wysoko, w łuk
            d.line([(x0 - 2, yy - 9 + dy_b), ((x0 + x1) / 2, yy - 13 + dy_b), (x1 + 2, yy - 10 + dy_b)], fill=brew, width=4)
        else:
            d.line([(x0 - 2, yy - 9 + dy_b), (x1 + 2, yy - (11 if not lewe else 10) + dy_b)], fill=brew, width=4)
        sx = (x0 + x1) / 2 + 2
        if oczy == "zamkniete":  # powieka w dół: łuk bez źrenicy
            d.line([(x0, yy + 1), (sx, yy + 4), (x1, yy + 1)], fill=ink, width=3)
        elif mina == "strach":  # oczy szeroko bez białek (Wytyczne 1.38): duża ciemna kropka, powieka uniesiona wysoko
            d.arc([x0 - 1, yy - 6, x1 + 1, yy + 6], 200, 340, fill=ink, width=3)
            d.ellipse([sx - 5, yy - 1, sx + 5, yy + 10], fill=ink)
        elif mina == "placz":  # oczy zaciśnięte (łuki w dół) i łzy po policzkach
            d.line([(x0, yy + 3), (sx, yy - 1), (x1, yy + 3)], fill=ink, width=3)
            d.line([(x0 + 1, yy + 6), (x1 - 1, yy + 6)], fill=ink, width=2)
            lza = (110, 170, 230, 235)
            d.line([(sx, yy + 9), (sx - 1, yy + 26), (sx + 1, yy + 36)], fill=lza, width=4)
            d.ellipse([sx - 4, yy + 34, sx + 5, yy + 44], fill=lza)
        elif mina == "radosc":  # oczy-łuki w górę (uśmiech oczami)
            d.line([(x0, yy + 4), (sx, yy - 1), (x1, yy + 4)], fill=ink, width=3)
        elif mina == "zdziwienie":
            d.line([(x0, yy - 2), (x1, yy - 2)], fill=ink, width=3)
            d.ellipse([sx - 4.5, yy, sx + 4.5, yy + 9], fill=ink)
        elif mina == "zlosc":
            d.line([(x0, yy + 1), (x1, yy + 1)], fill=ink, width=3)
            d.ellipse([sx - 3.5, yy + 1, sx + 3.5, yy + 7], fill=ink)
        else:
            d.line([(x0, yy), (x1, yy)], fill=ink, width=3)
            d.ellipse([sx - 3.5, yy - 1, sx + 3.5, yy + 7], fill=ink)
    if s.get("okulary"):
        oc = s.get("okulary_kolor", (36, 30, 28)) + (240,)
        for cx in (137, 171):
            d.ellipse([cx - 13, 112, cx + 13, 136], outline=oc, width=3)
        d.line([(150, 122), (158, 122)], fill=oc, width=3)
    d.line([(184, 128), (190, 140)], fill=_shade(sk, 0.75) + (200,), width=2)
    zarost = s.get("broda") or s.get("wasy")
    if usta == "mowi":
        d.ellipse([164, 157 + 2 * bool(zarost), 177, 169 + 2 * bool(zarost)], fill=(74, 28, 28, 245), outline=ink, width=2)
    elif mina == "zdziwienie":
        d.ellipse([163, 158, 179, 178], fill=(74, 28, 28, 245), outline=ink, width=2)
    elif mina == "strach":  # usta ściśnięte w falkę, kropla potu na skroni
        d.line([(160, 166), (165, 162), (170, 166), (175, 162), (180, 166)], fill=ink, width=3)
        pot = (150, 200, 235, 235)
        d.polygon([(196, 104), (191, 118), (201, 118)], fill=pot)
        d.ellipse([190, 113, 202, 125], fill=pot)
    elif mina == "placz":  # usta otwarte w podkówkę (szloch)
        d.chord([158, 156, 182, 182], 180, 360, fill=(74, 28, 28, 245), outline=ink, width=2)
    elif zarost:
        if mina == "radosc":
            d.line([(158, 166), (168, 171), (180, 164)], fill=ink, width=3)
    elif mina == "radosc":
        d.line([(159, 158), (164, 165), (171, 167), (179, 159)], fill=(180, 44, 52, 240) if s["kobieta"] else ink, width=4)
    elif mina == "zlosc":
        d.line([(161, 166), (169, 162), (177, 166)], fill=ink, width=3)
    elif s["kobieta"]:
        d.line([(164, 162), (176, 161)], fill=(180, 44, 52, 240), width=5)
    else:
        d.line([(162, 162), (176, 160)], fill=ink, width=3)
    return im


def _z_rantem(img, rim=2):
    """Grubość papieru (jasna krawędź od światła, ciemna po przeciwnej) nałożona na cały arkusz PRZED pocięciem
    na głowę i tułów — cięcie przez szyję nie dostaje własnej krawędzi (szwu)."""
    a = np.asarray(img.convert("RGBA")).astype(np.float32) / 255.0
    al, rgb = a[..., 3], a[..., :3].copy()
    hi = np.clip(al - np.roll(al, (rim, rim), (0, 1)), 0, 1)[..., None]
    lo = np.clip(al - np.roll(al, (-rim, -rim), (0, 1)), 0, 1)[..., None]
    rgb = rgb + (np.array([1.0, 0.95, 0.84], np.float32) - rgb) * hi * 0.55
    rgb = rgb * (1 - 0.45 * lo)
    return Image.fromarray((np.dstack([np.clip(rgb, 0, 1), al]) * 255 + 0.5).astype(np.uint8), "RGBA")


def _wiersze(img, od, do):
    """Kopia arkusza z alfą tylko w wierszach [od, do)."""
    im = img.copy()
    a = np.asarray(im.getchannel("A")).copy()
    a[:max(0, od)] = 0
    a[do:] = 0
    im.putalpha(Image.fromarray(a))
    return im


def _ramie_img(s):
    w, h = RAMIE_W, RAMIE_H
    rek = s["rekaw"] or (s["koszula"] if s["stroj"] in ("koszula", "kamizelka") else s["gora"])
    parts = [
        (ell(55, 26, 25, 23), rek),
        (poly([(32, 22), (78, 22), (74, 210), (36, 210)]), rek, dict(edge=2, shade=0.2)),
        (poly([(38, 196), (72, 196), (74, 212), (36, 212)]), _shade(rek, 0.8) if s["stroj"] != "garnitur" else s["koszula"]),
        (ell(56, 230, 15, 19), s["skora"], dict(kind="gladki", contrast=0.6)),
    ]
    im = stack(w, h, parts, seed=41 + sum(rek))
    if s["szer"] != 1.0:
        im = im.resize((round(w * s["szer"]), h), Image.LANCZOS)
    return im


class Figura:
    def __init__(self, key):
        s = spec(key)
        self.key, self.s = key, s
        body = _korpus_img(s)
        arm = _ramie_img(s)
        self._body_img = body
        self.body = Sprite(body, f"nv-lalka-{key}", rim=2, clean=False, crop=False)
        self.arm = Sprite(arm, f"nv-reka-{key}", rim=2, clean=False, crop=False)
        self.cw, self.ch = body.size
        self.stopa = STOPA + s["nogi"]
        self.wys = self.stopa - CZUBEK
        k = s["szer"]
        self.bark = {n: (FIG_W * k / 2 + (x - FIG_W / 2) * k, y) for n, (x, y) in BARK.items()}
        self.aw, self.ah = arm.size
        self.zawias = (RAMIE_ZAWIAS[0] * k + (self.aw - RAMIE_W * k) / 2, RAMIE_ZAWIAS[1])
        self.dlon = DLON[1] - RAMIE_ZAWIAS[1]
        self._siedzi = None
        self._nogi = None
        self._baza = None
        self._tulow = {}
        self._glowy = {}

    # ---- rig 1.37: tułów i głowa osobno (skinienia), głowa w wariantach miny, mrugnięcia i mowy ----
    def _arkusz_bazy(self):
        if self._baza is None:
            self._baza = _korpus_img(self.s, twarz=False, skaluj=False)
        return self._baza

    def _szer(self, im):
        k = self.s["szer"]
        return im if k == 1.0 else im.resize((round(im.size[0] * k), im.size[1]), Image.LANCZOS)

    def tulow(self, siedzi=False):
        """Tułów z nogami bez głowy (od szyi w dół, z zakładką pod głową); siedzi — bez nóg."""
        if siedzi not in self._tulow:
            im = _z_rantem(self._szer(self._arkusz_bazy()))
            im = _wiersze(im, SZYJA_V - 4, BIODRO + 10 if siedzi else im.size[1])
            self._tulow[siedzi] = Sprite(im, f"nv-tulow-{self.key}-{int(siedzi)}", rim=0, clean=False, crop=False)
        return self._tulow[siedzi]

    def glowa(self, mina="neutral", oczy="otwarte", usta=None):
        """Głowa z szyją (do SZYJA_V + 4) w wariancie miny; arkusz tej samej wielkości co korpus (crop=False)."""
        kl = (mina, oczy, usta)
        if kl not in self._glowy:
            im = _twarz(self._arkusz_bazy().copy(), self.s, mina, oczy, usta)
            im = _wiersze(_z_rantem(self._szer(im)), 0, SZYJA_V + 4)
            self._glowy[kl] = Sprite(im, f"nv-glowa-{self.key}-{mina}-{oczy}-{usta}", rim=0, clean=False, crop=False)
        return self._glowy[kl]

    @property
    def siedzi(self):
        if self._siedzi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, BIODRO + 10, im.size[0], im.size[1]], fill=(0, 0, 0, 0))
            self._siedzi = Sprite(im, f"nv-lalka-siedzi-{self.key}", rim=2, clean=False, crop=False)
        return self._siedzi

    @property
    def nogi(self):
        if self._nogi is None:
            im = self._body_img.copy()
            ImageDraw.Draw(im).rectangle([0, 0, im.size[0], BIODRO], fill=(0, 0, 0, 0))
            self._nogi = Sprite(im, f"nv-lalka-nogi-{self.key}", rim=2, clean=False, crop=False)
        return self._nogi


@lru_cache(None)
def figura(key):
    return Figura(key)


# ─── WŁASNE PAPIEROWE MEBLE (zero nazw z OBCE_MEBLE) ───
MEBLE = {
    "blat_diner": (420, 220, [
        (rect(0, 12, 420, 28), (238, 228, 206), dict(edge=2, kind="gladki")),
        (rect(0, 40, 420, 12), (178, 184, 194), dict(edge=1)),
        (rect(185, 52, 50, 152), (124, 130, 140), dict(edge=2, shade=0.2)),
        (rect(118, 198, 184, 22), (96, 102, 112), dict(edge=2)),
    ]),
    "biurko_mahon": (480, 230, [
        (rect(0, 10, 480, 28), (132, 74, 50), dict(edge=2)),
        (rect(18, 38, 176, 192), (104, 56, 38), dict(edge=2, shade=0.14)),
        (rect(286, 38, 176, 192), (104, 56, 38), dict(edge=2, shade=0.14)),
        (rect(34, 58, 144, 48), (118, 66, 46), dict(edge=1)),
        (rect(34, 122, 144, 54), (118, 66, 46), dict(edge=1)),
        (rect(302, 58, 144, 48), (118, 66, 46), dict(edge=1)),
        (rect(302, 122, 144, 54), (118, 66, 46), dict(edge=1)),
        (rect(96, 78, 20, 6), ZLOTO), (rect(96, 144, 20, 6), ZLOTO),
        (rect(364, 78, 20, 6), ZLOTO), (rect(364, 144, 20, 6), ZLOTO),
    ]),
    "stol_shoji": (460, 150, [
        (rect(0, 10, 460, 24), (88, 58, 42), dict(edge=2)),
        (rect(24, 34, 412, 110), (66, 44, 32), dict(edge=2, shade=0.15)),
        (rect(46, 54, 368, 10), ZLOTO),
    ]),
    "biurko_lab": (460, 215, [
        (rect(0, 10, 460, 24), (92, 106, 124), dict(edge=2)),
        (rect(16, 34, 428, 176), (56, 68, 86), dict(edge=2, shade=0.14)),
        (rect(36, 56, 388, 14), SZMARAGD, dict(edge=1)),
        (rect(36, 92, 172, 92), (68, 82, 102), dict(edge=1)),
        (rect(252, 92, 172, 92), (68, 82, 102), dict(edge=1)),
    ]),
    "podium_targi": (380, 240, [
        (rect(0, 10, 380, 26), ZLOTO, dict(edge=2)),
        (rect(20, 36, 340, 198), (92, 48, 122), dict(edge=2, shade=0.16)),
        (rect(44, 76, 292, 92), (116, 64, 152), dict(edge=2)),
    ]),
    "stolik_sypialnia": (420, 215, [
        (rect(0, 10, 420, 24), (154, 118, 82), dict(edge=2)),
        (rect(20, 34, 380, 176), (118, 88, 60), dict(edge=2, shade=0.14)),
        (rect(40, 56, 156, 60), (134, 100, 70), dict(edge=1)),
        (rect(224, 56, 156, 60), (134, 100, 70), dict(edge=1)),
    ]),
    "stol_openai": (520, 215, [
        (rect(0, 10, 520, 26), (222, 206, 180), dict(edge=2)),
        (rect(24, 36, 472, 174), (186, 172, 152), dict(edge=2, shade=0.12)),
        (rect(44, 60, 432, 12), (96, 102, 112)),
    ]),
}


@lru_cache(None)
def mebel(key):
    w, h, parts = MEBLE[key]
    parts = list(parts)
    if key == "podium_targi":
        parts.append(_tekst_m("3dfx VOODOO", 28, (w // 2, 122), ZLOTO))
    return Sprite(stack(w, h, parts, seed=211 + len(key) * 13), f"nv-mebel-{key}", rim=2, clean=False, crop=False)


# ─── WŁASNE PAPIEROWE REKWIZYTY NVIDII (100% stack() z dartym brzegiem i cieniami!) ───
@lru_cache(None)
def rek_img(key, tekst="", lustro=False):
    if key == "koperta_gpu":
        w, h = 220, 140
        txt_e = tekst or "FREE GPU?"
        sz_e = 34 if len(txt_e) <= 6 else (30 if len(txt_e) <= 9 else 24)
        parts = [
            (rbox(6, 6, 214, 134), GAZETA, dict(edge=2)),
            (poly([(8, 8), (110, 74), (212, 8), (212, 14), (110, 82), (8, 14)]), _shade(GAZETA, 0.85)),
            (rbox(168, 18, 198, 48), CZERWIEN, dict(edge=1)),
            _tekst_p(txt_e, sz_e, (110, 102), GRANAT),
        ]
    elif key == "pieczatka":
        w, h = 250, 116
        txt_p = tekst or "DENIED"
        sz_p = 48 if len(txt_p) <= 6 else 36
        parts = [
            (rbox(8, 12, 242, 104), CZERWIEN, dict(edge=3, kind="gnieciony")),
            (rbox(18, 22, 232, 94), _shade(CZERWIEN, 0.82), dict(edge=1)),
            _tekst_m(txt_p, sz_p, (125, 58), (252, 242, 228)),
        ]
    elif key == "zegar_30":
        w, h = 270, 146
        txt_z = tekst or "30 DAYS"
        sz_z = 46 if len(txt_z) <= 7 else 36
        parts = [
            (rbox(6, 8, 264, 138), (54, 58, 68), dict(edge=2)),
            (rbox(18, 20, 252, 126), (26, 28, 36), dict(edge=2, kind="gladki")),
            (rbox(24, 26, 246, 38), CZERWIEN),
            _tekst_m(txt_z, sz_z, (135, 78), (248, 98, 84)),
        ]
    elif key == "karta_nv1":
        w, h = 340, 180
        parts = [
            (rbox(6, 10, 334, 174), (44, 126, 68), dict(edge=2)),
            (rbox(94, 46, 194, 138), (42, 46, 54), dict(edge=2)),
            (rbox(48, 162, 210, 176), ZLOTO, dict(edge=1)),  # styki PCI
        ]
        for yy in (30, 102):
            parts.append((rbox(258, yy, 326, yy + 48), (40, 44, 52), dict(edge=2)))
            for px in range(270, 318, 14):
                parts.append((ell(px, yy + 24, 4, 4), ZLOTO))
        parts.append(_tekst_m("NV1", 32, (144, 92), KREM))
        parts.append(_tekst_m("SEGA", 13, (292, 17), ZLOTO))
    elif key == "karta_zielona":
        w, h = 280, 140
        parts = [
            (rbox(6, 10, 274, 126), (48, 60, 74), dict(edge=2)),
            (rbox(32, 122, 196, 136), ZLOTO, dict(edge=1)),  # grzebień styków
            (rbox(12, 14, 268, 24), SZMARAGD),
            (ell(70, 68, 42, 42), (34, 38, 46), dict(edge=2)),
            (ell(70, 68, 14, 14), NEON_ZIEL),
        ]
        for ang in range(0, 360, 60):
            r = math.radians(ang)
            parts.append((_band((70, 68), (70 + 36 * math.cos(r), 68 + 36 * math.sin(r)), 5), (96, 168, 112)))
        txt_k = tekst or "GTX 580"
        sz_k = 32 if len(txt_k) <= 7 else (26 if len(txt_k) <= 8 else 22)
        parts.append(_tekst_m(txt_k, sz_k, (186, 68), NEON_ZIEL))
    elif key == "trojkat_dx":
        w, h = 320, 280
        parts = [
            (poly([(160, 16), (304, 260), (16, 260)]), (168, 180, 196), dict(edge=3, shade=0.18)),
            (poly([(160, 42), (278, 244), (42, 244)]), (142, 154, 170), dict(edge=1)),
            _tekst_m(tekst or "DIRECTX", 34, (160, 188), (32, 38, 48)),
        ]
    elif key == "kwadrat_qtm":
        w, h = 120, 120
        parts = [
            (rbox(6, 6, 114, 114), SZMARAGD, dict(edge=2)),
            (rbox(18, 18, 102, 102), _shade(SZMARAGD, 0.85), dict(edge=1)),
            _tekst_m("QUAD", 22, (60, 60), KREM),
        ]
    elif key == "szafa_ikos":
        w, h = 260, 340
        parts = [
            (rbox(8, 8, 252, 332), (52, 60, 74), dict(edge=2, shade=0.16)),
            (rbox(18, 18, 242, 54), (34, 40, 50), dict(edge=1)),
        ]
        for row in range(72, 260, 42):
            parts.append((rbox(24, row, 236, row + 28), (32, 38, 48), dict(edge=1)))
            for bx in range(38, 224, 28):
                parts.append((ell(bx, row + 14, 5, 5), NEON_ZIEL if (bx + row) % 56 == 0 else BURSZTYN))
        parts.append(_tekst_m("IKOS · $1M", 26, (130, 36), NEON_ZIEL))
        parts.append(_tekst_p("EMULATOR", 20, (130, 298), KREM))
    elif key == "sejf_nv":
        w, h = 240, 240
        parts = [
            (rbox(8, 8, 232, 232), (108, 116, 128), dict(edge=3, shade=0.16)),
            (rbox(26, 26, 214, 214), (72, 78, 90), dict(edge=2)),
        ]
        for yy in range(132, 202, 20):
            parts.append((rbox(44, yy, 196, yy + 14), (96, 166, 108), dict(edge=1)))
        parts.append((ell(182, 118, 18, 18), (186, 192, 202), dict(edge=1)))
        parts.append(_tekst_m(tekst or "$3M", 40, (112, 76), ZLOTO))
    elif key == "skrzynia_dgx":
        w, h = 320, 160
        parts = [
            (rbox(6, 8, 314, 152), (42, 46, 54), dict(edge=2, shade=0.15)),
            (rbox(14, 14, 306, 24), ZLOTO, dict(edge=1)),
            (rbox(14, 136, 306, 146), ZLOTO, dict(edge=1)),
        ]
        for xx in range(30, 290, 28):
            parts.append((_band((xx, 26), (xx + 14, 134), 4), _shade(ZLOTO, 0.85)))
        parts.append((rbox(68, 44, 252, 116), (28, 34, 42), dict(edge=2)))
        parts.append(_tekst_m(tekst or "DGX-1", 36, (160, 80), NEON_ZIEL))
    elif key == "wafel_cuda":
        w, h = 320, 320
        parts = [
            (ell(160, 160, 148, 148), (112, 136, 166), dict(edge=3, kind="gladki")),
            (ell(160, 160, 136, 136), (78, 104, 136), dict(kind="gladki")),
        ]
        for gx in range(52, 256, 38):
            for gy in range(52, 256, 38):
                if (gx + 14 - 160) ** 2 + (gy + 14 - 160) ** 2 < 118 ** 2:
                    parts.append((rect(gx, gy, 28, 28), (48, 72, 98), dict(edge=1)))
                    parts.append((rect(gx + 6, gy + 6, 12, 12), NEON_ZIEL))
        parts.append((ell(160, 160, 32, 32), (34, 62, 50), dict(edge=2)))
    elif key == "laptop_dym":
        w, h = 220, 150
        parts = [
            (rbox(26, 14, 194, 110), (192, 198, 206), dict(edge=2)),
            (rbox(36, 24, 184, 100), (54, 68, 92), dict(kind="gladki")),
            (_band((56, 36), (164, 90), 8), CZERWIEN),
            (_band((164, 36), (56, 90), 8), CZERWIEN),
            (poly([(8, 112), (212, 112), (218, 140), (2, 140)]), (164, 170, 182), dict(edge=2)),
        ]
    elif key == "monitor_crt":
        w, h = 230, 200
        txt_m = tekst or "EMAIL"
        sz_m = 38 if len(txt_m) <= 6 else (26 if len(txt_m) <= 9 else 22)
        parts = [
            (rbox(10, 10, 220, 158), (218, 210, 192), dict(edge=2, shade=0.12)),
            (rbox(26, 24, 204, 138), (34, 52, 58), dict(edge=2, kind="gladki")),
            (rbox(68, 158, 162, 192), (184, 176, 160), dict(edge=2)),
            _tekst_m(txt_m, sz_m, (115, 80), NEON_ZIEL),
        ]
    elif key == "dokument":
        w, h = 210, 260
        parts = [
            (rbox(10, 12, 204, 254), _shade(GAZETA, 0.9), dict(edge=1)),
            (rbox(4, 4, 198, 246), KREM, dict(edge=2)),
            (rbox(82, 0, 118, 22), CZERWIEN),  # zakładka teczki
        ] + [(rect(26, yy, 154, 5), (146, 140, 130)) for yy in range(84, 226, 28)]
        parts.append(_tekst_p(tekst or "SEC 10-Q", 22, (101, 46), TUSZ))
    elif key == "czek":
        w, h = 260, 120
        parts = [
            (rbox(6, 6, 254, 114), (222, 240, 218), dict(edge=2)),
            (rbox(14, 14, 246, 22), (56, 124, 72)),
            (rbox(14, 98, 246, 106), (56, 124, 72)),
            _tekst_p(tekst or "$2 MILLION", 32, (130, 60), (28, 82, 44)),
        ]
    elif key == "pudelko":
        col = (118, 62, 148) if ("3dfx" in tekst or "VOODOO" in tekst) else (58, 152, 82)
        w, h = 180, 220
        parts = [
            (poly([(136, 14), (174, 30), (174, 206), (136, 214)]), _shade(col, 0.72), dict(edge=2)),
            (rbox(6, 10, 142, 214), col, dict(edge=2, shade=0.14)),
            (rbox(16, 26, 132, 66), KREM, dict(edge=1)),
            _tekst_m(tekst or "RIVA 128", 21, (74, 122), KREM),
        ]
    elif key == "korona":
        w, h = 170, 120
        parts = [
            (poly([(16, 104), (24, 26), (56, 68), (85, 16), (114, 68), (146, 26), (154, 104)]), ZLOTO, dict(edge=2)),
            (rbox(20, 92, 150, 108), _shade(ZLOTO, 0.78)),
            _tekst_p("VOODOO", 16, (85, 78), TUSZ),
        ]
    elif key == "karton" or key == "karton_charity":
        w, h = 190, 136
        parts = [
            (rbox(6, 6, 184, 130), (186, 148, 104), dict(edge=2, shade=0.14)),
            (rbox(6, 6, 184, 36), (164, 128, 88), dict(edge=1)),
        ]
        if key == "karton_charity":
            parts.append(_tekst_p("CHARITY", 26, (95, 82), TUSZ))
    elif key == "serwetka":
        w, h = 260, 200
        parts = [
            (poly([(12, 12), (244, 14), (250, 188), (10, 186)]), (246, 240, 226), dict(edge=3, kind="gnieciony")),
            (ell(204, 146, 28, 26), (138, 104, 72)),  # ślad kubka kawy na serwetce!
            (ell(204, 146, 21, 19), (246, 240, 226)),
            _tekst_p(tekst or "NVIDIA", 38, (124, 96), SZMARAGD),
        ]
    elif key == "dzbanek":
        w, h = 120, 140
        parts = [
            (ell(58, 86, 42, 42), (76, 48, 34), dict(edge=2, kind="gladki")),
            (rbox(38, 18, 78, 52), (54, 58, 66), dict(edge=2)),
            (poly([(86, 44), (112, 48), (112, 92), (88, 96), (94, 82), (100, 58)]), (54, 58, 66)),
        ]
    elif key == "sluchawka":
        w, h = 140, 70
        parts = [
            (rbox(12, 14, 128, 42), (44, 46, 54), dict(edge=2)),
            (ell(24, 44, 16, 18), (44, 46, 54), dict(edge=1)),
            (ell(116, 44, 16, 18), (44, 46, 54), dict(edge=1)),
        ]
    elif key == "bilet_ipo":
        w, h = 220, 120
        parts = [
            (rbox(6, 6, 214, 114), (236, 244, 228), dict(edge=2)),
            (rbox(14, 14, 206, 24), SZMARAGD),
            _tekst_p("NVDA IPO", 20, (110, 44), GRANAT),
            _tekst_p(tekst or "$12", 34, (110, 82), (34, 128, 58)),
        ]
    elif key == "rachunek":
        w, h = 160, 270
        parts = [
            (poly([(8, 6), (152, 6), (152, 260), (128, 250), (104, 264), (80, 250), (56, 264), (32, 250), (8, 260)]),
             KREM, dict(edge=2)),
            _tekst_p("ELECTRIC", 20, (80, 36), CZERWIEN),
            _tekst_p("BILL", 20, (80, 62), CZERWIEN),
        ] + [(rect(22, yy, 116, 4), (144, 138, 128)) for yy in range(90, 216, 24)]
        parts.append(_tekst_m("$$$!", 26, (80, 232), CZERWIEN))
    elif key == "plakietka":
        w, h = 340, 130
        parts = [
            (rbox(6, 6, 334, 124), (196, 152, 68), dict(edge=3, shade=0.14)),
            (rbox(18, 18, 322, 112), (212, 170, 82), dict(edge=1)),
            _tekst_p("THE $1 TRILLION", 26, (170, 46), (48, 30, 16)),
            _tekst_p("DENNY'S BOOTH", 24, (170, 84), (48, 30, 16)),
        ]
    elif key == "puchar":
        w, h = 180, 210
        parts = [
            (poly([(36, 24), (144, 24), (124, 124), (56, 124)]), ZLOTO, dict(edge=2)),
            (rbox(76, 124, 104, 168), _shade(ZLOTO, 0.82), dict(edge=1)),
            (rbox(44, 168, 136, 198), (52, 60, 72), dict(edge=2)),
            _tekst_m("ALEXNET", 18, (90, 72), TUSZ),
        ]
    elif key == "cpu_box":
        w, h = 140, 140
        parts = [
            (rbox(8, 8, 132, 132), (162, 170, 182), dict(edge=2)),
            (rbox(22, 22, 118, 118), (128, 138, 152), dict(edge=1)),
            _tekst_m(tekst or "CPU", 30, (70, 70), GRANAT),
        ]
    elif key == "igla":
        w, h = 160, 80
        parts = [
            (rbox(14, 22, 110, 56), (64, 70, 82), dict(edge=2)),
            (poly([(110, 34), (154, 39), (110, 44)]), (220, 226, 234)),
        ]
    elif key == "licznik_prad":
        w, h = 220, 220
        parts = [
            (ell(110, 110, 100, 100), (236, 240, 242), dict(edge=3)),
            (ell(110, 110, 84, 84), (218, 224, 230), dict(edge=2)),
            (rbox(56, 134, 164, 182), (244, 246, 248), dict(edge=1)),
            _tekst_m("kWh", 36, (110, 158), CZERWIEN),
        ]
    elif key == "zegar_biurowy":
        w, h = 220, 220
        parts = [
            (ell(110, 110, 100, 100), (94, 56, 36), dict(edge=3)),
            (ell(110, 110, 88, 88), (186, 148, 72), dict(edge=2)),
            (ell(110, 110, 78, 78), (242, 236, 218), dict(edge=2, kind="gladki")),
            (_band((110, 110), (74, 84), 6), (48, 36, 28)),
            (ell(110, 110, 8, 8), (146, 108, 42)),
        ]
        for ang in range(0, 360, 30):
            r = math.radians(ang)
            rm = 66 if ang % 90 == 0 else 68
            sz_dot = 5 if ang % 90 == 0 else 3
            parts.append((ell(110 + rm * math.cos(r), 110 + rm * math.sin(r), sz_dot, sz_dot), (58, 44, 34)))
    elif key == "autko_lab":
        w, h = 160, 90
        parts = [
            (rbox(16, 30, 144, 66), BURSZTYN, dict(edge=2)),
            (poly([(38, 30), (56, 10), (108, 10), (124, 30)]), (184, 214, 234), dict(edge=2)),
            (ell(44, 68, 16, 16), (40, 42, 48), dict(edge=1)),
            (ell(116, 68, 16, 16), (40, 42, 48), dict(edge=1)),
            _tekst_m("LAB", 18, (80, 48), GRANAT),
        ]
    elif key == "flamaster":
        w, h = 140, 36
        parts = [
            (rbox(8, 8, 114, 28), (44, 48, 56), dict(edge=2)),
            (poly([(114, 10), (136, 18), (114, 26)]), NEON_ZIEL),
        ]
    elif key == "lza_pap":
        w, h = 36, 52
        parts = [(poly([(18, 4), (32, 32), (26, 46), (10, 46), (4, 32)]), (136, 204, 246), dict(edge=2, kind="gladki"))]
    elif key == "obudowa_pc":
        w, h = 230, 260
        parts = [
            (rbox(12, 10, 218, 250), (42, 46, 54), dict(edge=2)),
            (rbox(26, 26, 178, 234), (24, 34, 42), dict(edge=2)),
            (rbox(36, 44, 166, 152), (48, 86, 62), dict(edge=1)),  # płyta główna
            (rbox(44, 168, 158, 192), (32, 36, 42), dict(edge=1)),
            (rbox(188, 48, 206, 66), NEON_ZIEL, dict(edge=1)),  # przycisk POWER
            (rbox(188, 88, 206, 198), (74, 80, 92), dict(edge=1)),
        ]
    elif key == "wiatrak_gpu":
        w, h = 84, 84
        parts = [
            (ell(42, 42, 36, 36), (34, 38, 44), dict(edge=2)),
            (poly([(42, 8), (52, 38), (32, 38)]), NEON_ZIEL),
            (poly([(76, 42), (46, 52), (46, 32)]), NEON_ZIEL),
            (poly([(42, 76), (32, 46), (52, 46)]), NEON_ZIEL),
            (poly([(8, 42), (38, 32), (38, 52)]), NEON_ZIEL),
            (ell(42, 42, 10, 10), ZLOTO, dict(edge=1)),
        ]
    elif key == "rachunek_dlugi":
        w, h = 130, 290
        parts = [(rbox(10, 8, 120, 282), (244, 238, 222), dict(edge=2))]
        for ry in range(44, 258, 28):
            parts.append((rect(22, ry, 86, 6), CZERWIEN if ry > 180 else (120, 128, 142)))
        parts.append(_tekst_m("BILL $$$", 22, (65, 28), CZERWIEN))
    elif key == "pad_saturn":
        w, h = 150, 96
        parts = [
            (poly([(18, 46), (44, 20), (106, 20), (132, 46), (124, 78), (94, 72), (56, 72), (26, 78)]),
             (66, 72, 84), dict(edge=2)),
            (rbox(32, 38, 54, 56), (34, 38, 46), dict(edge=1)),
            (rbox(38, 32, 48, 62), (34, 38, 46), dict(edge=1)),
            (ell(96, 40, 8, 8), SZMARAGD),
            (ell(112, 34, 8, 8), BURSZTYN),
            (ell(104, 54, 8, 8), (92, 152, 222)),
        ]
    elif key == "telefon_baza":
        w, h = 150, 110
        parts = [
            (poly([(16, 98), (34, 42), (116, 42), (134, 98)]), (46, 44, 48), dict(edge=2)),
            (rbox(36, 24, 56, 44), ZLOTO, dict(edge=1)),
            (rbox(94, 24, 114, 44), ZLOTO, dict(edge=1)),
            (ell(75, 72, 22, 18), (228, 222, 206), dict(edge=1)),
        ]
    elif key == "dlon_dlugopis":
        w, h = 170, 140
        parts = [
            (poly([(96, 118), (156, 86), (166, 108), (116, 134)]), SKORA_AZJA, dict(edge=2)),
            (rbox(68, 70, 132, 118), SKORA_AZJA, dict(edge=2)),
            (poly([(12, 12), (96, 86), (86, 98), (4, 22)]), (44, 54, 76), dict(edge=2)),
            (poly([(4, 22), (12, 12), (2, 8)]), NEON_ZIEL),
        ]
    elif key == "dzwon_nasdaq":
        w, h = 180, 190
        parts = [
            (rbox(26, 20, 154, 42), DREWN_CIEM, dict(edge=2)),
            (poly([(48, 42), (132, 42), (146, 138), (34, 138)]), ZLOTO, dict(edge=3)),
            (ell(90, 146, 16, 16), _shade(ZLOTO, 0.72), dict(edge=2)),
            _tekst_p("NASDAQ", 20, (90, 92), TUSZ),
        ]
    elif key == "mlotek_ipo":
        w, h = 150, 90
        parts = [
            (rbox(40, 44, 142, 62), DREWN_JASN, dict(edge=2)),
            (rbox(14, 14, 58, 76), DREWN_CIEM, dict(edge=2)),
        ]
    elif key == "tasma_fabryka":
        w, h = 680, 110
        parts = [
            (rbox(12, 22, 668, 86), (72, 78, 90), dict(edge=2)),
            (rbox(24, 16, 656, 36), (44, 48, 56), dict(edge=2)),
        ]
        for rx in range(52, 650, 74):
            parts.append((ell(rx, 58, 18, 18), (142, 150, 162), dict(edge=1)))
    elif key == "waga_baza":
        w, h = 160, 210
        parts = [
            (rbox(24, 182, 136, 202), DREWN_CIEM, dict(edge=2)),
            (rbox(70, 26, 90, 184), ZLOTO, dict(edge=2)),
            (ell(80, 24, 14, 14), _shade(ZLOTO, 0.8), dict(edge=2)),
        ]
    elif key == "waga_belka":
        w, h = 280, 48
        parts = [
            (rbox(10, 14, 270, 32), ZLOTO, dict(edge=2)),
            (ell(140, 23, 12, 12), DREWN_CIEM, dict(edge=1)),
        ]
    elif key == "monety_stos":
        w, h = 130, 150
        parts = [(poly([(12, 118), (118, 118), (104, 142), (26, 142)]), (136, 144, 156), dict(edge=2))]
        for cy in range(98, 28, -16):
            parts.append((rbox(28, cy, 102, cy + 14), ZLOTO, dict(edge=1)))
        parts.append(_tekst_m("MARGIN", 16, (65, 130), GRANAT))
    elif key == "zegar_historia":
        w, h = 220, 220
        parts = [
            (ell(110, 110, 100, 100), KREM, dict(edge=3)),
            (ell(110, 110, 84, 84), (246, 244, 232), dict(edge=1)),
            _tekst_m("+10 YRS", 28, (110, 68), (24, 96, 48)),
        ]
    elif key == "krzeslo_puste":
        w, h = 120, 190
        parts = [
            (rbox(26, 14, 94, 98), (74, 82, 96), dict(edge=2)),
            (rbox(52, 96, 68, 168), (52, 56, 66), dict(edge=1)),
            (rbox(22, 102, 98, 122), (88, 96, 112), dict(edge=2)),
            (rbox(18, 168, 102, 182), (44, 48, 56), dict(edge=2)),
        ]
    elif key == "helm_piksel":
        w, h = 160, 128
        parts = [
            (rbox(32, 8, 128, 26), (92, 178, 246), dict(edge=2)),
            (rbox(20, 22, 140, 68), (58, 138, 218), dict(edge=2)),
            (rbox(12, 62, 148, 112), (42, 92, 162), dict(edge=2)),
            (rbox(12, 78, 44, 120), (36, 78, 142), dict(edge=2)),
            (rbox(116, 78, 148, 120), (36, 78, 142), dict(edge=2)),
            (rbox(28, 46, 132, 58), ZLOTO, dict(edge=1)),
            (rbox(38, 60, 122, 88), (28, 44, 52), dict(edge=1)),
            (rbox(44, 66, 80, 82), NEON_ZIEL),
            (rbox(84, 66, 116, 82), (168, 250, 132)),
        ]
    elif key == "kalendarz_kartka":
        w, h = 120, 140
        parts = [
            (rbox(10, 8, 110, 38), CZERWIEN, dict(edge=2)),
            (rbox(10, 34, 110, 132), GAZETA, dict(edge=2)),
            _tekst_m(tekst or "M1", 34, (60, 84), GRANAT),
        ]
    elif key == "kula_quads":
        w, h = 230, 230
        parts = [(ell(115, 115, 102, 102), (48, 148, 86), dict(edge=3))]
        for r0, col0 in ((78, NEON_ZIEL), (52, (148, 238, 122))):
            parts.append((ell(105, 102, r0, r0), col0, dict(edge=1)))
        for ang in range(0, 180, 45):
            parts.append((rbox(22, 112, 208, 118), (224, 250, 204)))
    elif key == "prasa_dgx":
        w, h = 360, 120
        parts = [
            (rbox(12, 14, 348, 96), (62, 68, 78), dict(edge=3)),
            (rbox(26, 86, 334, 112), ZLOTO, dict(edge=2)),
        ]
        if tekst != " ":
            parts.append(_tekst_m(tekst or "250 SERVERS -> 1", 22, (180, 52), KREM))
    elif key == "ekran_kurs":
        w, h = 210, 160
        parts = [
            (rbox(8, 8, 202, 152), (44, 48, 56), dict(edge=2)),
            (rbox(22, 22, 188, 138), (22, 46, 34), dict(edge=1)),
            _tekst_m(tekst or "$100", 48, (105, 82), NEON_ZIEL),
        ]
    elif key == "sterta_rachunkow":
        w, h = 300, 180
        parts = []
        for idx, (dx, dy) in enumerate([(-26, 22), (22, 14), (-10, 0), (16, -16), (0, -30)]):
            parts.append((rbox(58 + dx, 68 + dy, 242 + dx, 148 + dy),
                          GAZETA if idx % 2 == 0 else (244, 212, 206), dict(edge=2)))
        parts.append(_tekst_m("BUMPGATE $196M", 26, (150, 92), CZERWIEN))
    elif key == "pudelko_pol":
        w, h = 110, 130
        parts = [
            (poly([(14, 12), (96, 26), (82, 118), (12, 112)]), (112, 58, 138), dict(edge=2)),
            _tekst_m("3DFX", 22, (52, 68), ZLOTO),
        ]
    elif key == "gablota_plakietka":
        w, h = 220, 150
        parts = [
            (rbox(10, 10, 210, 140), DREWN_CIEM, dict(edge=3)),
            (rbox(24, 24, 196, 126), (236, 228, 208), dict(edge=2)),
            (rbox(44, 48, 176, 102), CZERWIEN, dict(edge=2)),
            _tekst_m(tekst or "2009: NO", 24, (110, 75), KREM),
        ]
    else:
        w, h = 150, 90
        parts = [(rbox(6, 6, 144, 84), SZMARAGD, dict(edge=2)), _tekst_p(tekst or key.upper(), 20, (75, 45), KREM)]

    if lustro:
        geom = [p for p in parts if not hasattr(p[0], "_nv_tekst")]
        txts = [p for p in parts if hasattr(p[0], "_nv_tekst")]
        im = stack(w, h, geom, seed=300 + len(key) * 11 + len(tekst)).transpose(Image.FLIP_LEFT_RIGHT)
        if txts:
            new_txts = []
            for p in txts:
                kind, txt_s, sz, (tx, ty), anc, col = p[0]._nv_tekst
                anc_f = anc.replace("l", "X").replace("r", "l").replace("X", "r") if isinstance(anc, str) else anc
                new_txts.append((_tekst_p if kind == "p" else _tekst_m)(txt_s, sz, (w - tx, ty), col, anc_f))
            im.alpha_composite(stack(w, h, new_txts, seed=400 + len(key) * 11 + len(tekst)))
        return im
    return stack(w, h, parts, seed=300 + len(key) * 11 + len(tekst))


@lru_cache(None)
def rek(key, tekst="", lustro=False):
    im = rek_img(key, tekst, lustro)
    safe = f"{key}-{abs(hash((tekst, lustro))) % 99999}"
    return Sprite(im, f"nv-rek-{safe}", rim=2, clean=False, crop=False)


# ─── WIELOWARSTWOWE ELEMENTY SCENOGRAFII 2.5D (bez zakazanych nazw z OBCE_*) ───

NIEBO_PORY = {
    "noc_kal": ((24, 34, 62), (76, 92, 134)),
    "dzien_kal": ((142, 186, 218), (242, 232, 206)),
    "zima_tor": ((26, 42, 68), (82, 110, 146)),
    "noc_tok": ((18, 24, 48), (64, 72, 112)),
    "swit_tok": ((118, 144, 194), (244, 196, 166)),
    "dzien_sf": ((136, 182, 214), (236, 240, 234)),
    "arena_tlo": ((38, 48, 76), (72, 86, 118)),
}


@lru_cache(None)
def niebo_nv(pora="dzien_kal"):
    """Papierowe niebo z gradientem i strukturą kartonu (2200 × 900)."""
    w, h = 2200, 900
    g, d = NIEBO_PORY[pora]
    im = z0_paper(Image.new("L", (w, h), 255), g, kind="gladki", seed=610 + len(pora), contrast=0.7)
    arr = np.asarray(im, np.float32)
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    col = (np.array(g, np.float32) * (1 - yy) + np.array(d, np.float32) * yy) / np.maximum(np.array(g, np.float32), 1.0)
    arr[..., :3] = np.clip(arr[..., :3] * col, 0, 255)
    return Sprite(Image.fromarray(arr.astype(np.uint8), "RGBA"), f"nv-niebo-{pora}", rim=0, clean=False, pad=0)


@lru_cache(None)
def chmura_nv(v=0):
    w, h = 380, 150
    r = random.Random(630 + v)
    pts = [(90 + i * 50, 82 + r.uniform(-22, 18)) for i in range(5)]
    im = stack(w, h, [(_kolka(pts, 46), (240, 236, 224), dict(edge=3, contrast=0.9))], seed=635 + v)
    return Sprite(im, f"nv-chmura-{v}", rim=2, clean=False)


@lru_cache(None)
def slonce_nv():
    return Sprite(stack(160, 160, [(ell(80, 80, 68, 68), (246, 210, 116), dict(edge=2))], seed=640),
                  "nv-slonce", rim=2, clean=False)


@lru_cache(None)
def ksiezyc_nv():
    w = h = 140
    im = stack(w, h, [(ell(70, 70, 58, 58), (244, 236, 200), dict(edge=2, kind="gladki"))], seed=642)
    a = np.asarray(im.getchannel("A")).copy()
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).ellipse([42, -6, 170, 122], fill=255)
    a[np.asarray(m) > 0] = 0
    im.putalpha(Image.fromarray(a))
    return Sprite(im, "nv-ksiezyc", rim=2, clean=False)


@lru_cache(None)
def podloze_nv(rodzaj="drewno"):
    """Osobna papierowa posadzka sceny na planie P.droga (2200 × 260)."""
    w, h = 2200, 260
    if rodzaj == "diner_kafle":
        parts = [(rect(0, 0, w, h), (232, 228, 218), dict(edge=0, shade=0.14))]
        for i, x in enumerate(range(0, w, 52)):
            for j, y in enumerate(range(0, h, 52)):
                if (i + j) % 2:
                    parts.append((rect(x, y, 52, 52), (46, 48, 54)))
    elif rodzaj == "tatami":
        parts = [(rect(0, 0, w, h), (176, 162, 118), dict(edge=0, shade=0.14, kind="gnieciony"))]
        for x in range(0, w, 240):
            parts.append((rect(x, 0, 8, h), (76, 66, 48)))
    elif rodzaj == "biuro_wykl":
        parts = [(rect(0, 0, w, h), (96, 108, 124), dict(edge=0, shade=0.14, kind="gnieciony"))]
        for x in range(0, w, 160):
            parts.append((rect(x, 0, 3, h), (78, 90, 106)))
    elif rodzaj == "hala":
        parts = [(rect(0, 0, w, h), (156, 168, 162), dict(edge=0, shade=0.14))]
        for x in range(0, w, 200):
            parts.append((rect(x, 0, 4, h), (120, 146, 132)))
    elif rodzaj == "asfalt_noc":
        parts = [(rect(0, 0, w, h), (38, 42, 52), dict(edge=0, shade=0.16, kind="gnieciony"))]
        for x in range(180, w, 320):
            parts.append((rect(x, 12, 16, h - 24), (178, 144, 58)))
    elif rodzaj == "autostrada":
        parts = [(rect(0, 0, w, h), (22, 34, 38), dict(edge=0, shade=0.14, kind="gnieciony"))]
        for x in range(120, w, 190):
            parts.append((rect(x, 0, 5, h), (54, 158, 92)))
    else:  # drewno_gabinet / sypialnia / loft / tatuaz
        col = (128, 94, 66) if rodzaj == "drewno" else (112, 82, 58)
        parts = [(rect(0, 0, w, h), col, dict(edge=0, shade=0.16))]
        for y in range(0, h, 28):
            parts.append((rect(0, y, w, 3), _shade(col, 0.78)))
    return Sprite(stack_d(w, h, parts, seed=650 + len(rodzaj)), f"nv-podloze-{rodzaj}", rim=0, clean=False, pad=0)


@lru_cache(None)
def lampa_nv(styl="biuro"):
    """Wisząca lampa z papierowym kloszem do zawieszania przez Z0.hang()."""
    w, h = 170, 100
    if styl == "bankier":
        parts = [(poly([(20, 74), (150, 74), (124, 24), (46, 24)]), (58, 148, 86), dict(edge=2)),
                 (rect(74, 4, 22, 24), ZLOTO)]
    elif styl == "hala":
        parts = [(poly([(16, 82), (154, 82), (118, 22), (52, 22)]), (76, 88, 98), dict(edge=2)),
                 (rect(52, 74, 66, 12), NEON_ZIEL)]
    else:
        col = BURSZTYN if styl == "diner" else (216, 198, 152)
        parts = [(poly([(18, 78), (152, 78), (126, 22), (44, 22)]), col, dict(edge=2)),
                 (rect(76, 4, 18, 22), (72, 64, 56))]
    return Sprite(stack(w, h, parts, seed=660 + len(styl)), f"nv-lampa-{styl}", rim=2, clean=False)


@lru_cache(None)
def palma_nv():
    w, h = 240, 380
    parts = [(poly([(110, 380), (132, 380), (126, 130), (116, 130)]), (116, 84, 58), dict(edge=2))]
    for ang in (-145, -110, -40, 15, 50):
        dx = math.cos(math.radians(ang)) * 96
        dy = math.sin(math.radians(ang)) * 55
        parts.append((poly([(120, 130), (120 + dx * 0.5, 112 + dy * 0.5), (120 + dx, 132 + dy), (120 + dx * 0.6, 134 + dy * 0.6)]),
                      (76, 128, 74), dict(edge=2)))
    return Sprite(stack(w, h, parts, seed=670), "nv-palma", rim=2, clean=False)


@lru_cache(None)
def regal_ksiazek_nv(v=0):
    w, h = 360, 560
    parts = [
        (rbox(0, 0, w, h), (96, 68, 48), dict(edge=2, shade=0.14)),
        (rbox(14, 16, w - 14, h - 16), (64, 46, 34), dict(edge=1)),
    ]
    r = random.Random(680 + v * 17)
    pal = [(164, 68, 58), (74, 110, 146), (176, 138, 72), (74, 128, 92), (132, 92, 64)]
    for sy in range(110, 520, 102):
        parts.append((rect(14, sy, w - 28, 14), (88, 62, 44), dict(edge=1)))
        bx = 22
        while bx < w - 50:
            bw = r.randint(20, 32)
            bh = r.randint(58, 86)
            parts.append((rect(bx, sy - bh, bw, bh), r.choice(pal), dict(edge=1)))
            bx += bw + 4
    return Sprite(stack_d(w, h, parts, seed=685 + v), f"nv-regal-{v}", rim=2, clean=False)


@lru_cache(None)
def kanapa_diner_nv(flip=1):
    w, h = 230, 260
    parts = [
        (rbox(10, 18, 210, 250), (174, 46, 46), dict(edge=2, shade=0.18)),
        (rbox(24, 140, 224, 210), (192, 56, 54), dict(edge=2)),
        (rbox(20, 210, 206, 254), (130, 36, 36), dict(edge=1)),
    ]
    im = stack(w, h, parts, seed=690)
    if flip < 0:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return Sprite(im, f"nv-kanapa-diner-{flip}", rim=2, clean=False)


@lru_cache(None)
def drzwi_skrzydlo_nv(kolor=(136, 102, 74)):
    """Otwierane skrzydło drzwi z szybką i klamką (220 × 480) — bez szpar w progu."""
    w, h = 220, 480
    parts = [
        (rbox(0, 0, w, h), kolor, dict(edge=2)),
        (rbox(30, 30, w - 30, 220), (174, 202, 214), dict(kind="gladki")),
        (rbox(30, 260, w - 30, 444), _shade(kolor, 0.88), dict(edge=1)),
        (ell(w - 28, 270, 9, 9), ZLOTO),
    ]
    return Sprite(stack(w, h, parts, seed=695 + sum(kolor)), f"nv-drzwi-{kolor}", rim=2, clean=False, crop=False)


@lru_cache(None)
def tablica_kredowa_nv(typ="stanford"):
    w, h = 860, 390
    col = (240, 244, 238) if typ == "hala" else (42, 74, 58)
    rimc = SZMARAGD if typ == "hala" else (126, 88, 54)
    parts = [
        (rbox(0, 0, w, h), rimc, dict(edge=2)),
        (rbox(18, 18, w - 18, h - 18), col, dict(kind="gnieciony", contrast=0.7)),
    ]
    if typ == "stanford":
        parts += [
            _tekst_p("BROOK GPU", 62, (w // 2, 130), (242, 246, 232)),
            _tekst_p("MATH -> PIXELS", 46, (w // 2, 245), (186, 246, 198)),
        ]
    return Sprite(stack_d(w, h, parts, seed=700 + len(typ)), f"nv-tab-{typ}", rim=2, clean=False, crop=False)


@lru_cache(None)
def wiezowce_tokio_nv(swit=False):
    """Warstwa panoramy Tokio za oknem shoji (1000 × 440) na planie P.gory."""
    w, h = 1000, 440
    parts = []
    win_c = (242, 216, 138) if not swit else (164, 198, 222)
    for wx, wd, wh in [(40, 110, 260), (165, 96, 340), (275, 116, 290), (405, 130, 390),
                       (550, 110, 310), (675, 120, 360), (810, 110, 250)]:
        parts.append((rect(wx, h - wh, wd, wh), (36, 44, 68), dict(edge=2)))
        for wy in range(h - wh + 24, h - 40, 34):
            for ww in range(wx + 14, wx + wd - 22, 24):
                parts.append((rect(ww, wy, 12, 16), win_c))
    return Sprite(stack_d(w, h, parts, seed=710 + int(swit)), f"nv-tokio-pan-{swit}", rim=2, clean=False)


@lru_cache(None)
def golden_gate_nv():
    """Papierowy most i wzgórza San Francisco za oboma oknami loftu OpenAI (1480 × 420)."""
    w, h = 1480, 420
    parts = [
        (poly([(0, 420), (0, 260), (260, 185), (560, 265), (880, 185), (1180, 240), (1480, 175), (1480, 420)]),
         (106, 136, 122), dict(edge=2, shade=0.14)),
        (rect(0, 310, w, 14), (188, 66, 52), dict(edge=1)),
        (rect(340, 80, 26, 280), (188, 66, 52), dict(edge=2)),
        (rect(1080, 96, 24, 260), (188, 66, 52), dict(edge=2)),
    ]
    return Sprite(stack_d(w, h, parts, seed=715), "nv-sf-most", rim=2, clean=False)


@lru_cache(None)
def gory_kalifornia_nv():
    """Wzgórza za oknem Sequoia i Denny's (1400 × 360)."""
    w, h = 1400, 360
    parts = [
        (poly([(0, 360), (0, 210), (260, 120), (540, 190), (860, 110), (1160, 180), (1400, 140), (1400, 360)]),
         (122, 142, 108), dict(edge=3, shade=0.12)),
        (poly([(0, 360), (0, 260), (380, 200), (740, 250), (1120, 210), (1400, 240), (1400, 360)]),
         (96, 122, 86), dict(edge=2, shade=0.12)),
    ]
    return Sprite(stack_d(w, h, parts, seed=718), "nv-gory-kal", rim=2, clean=False)


@lru_cache(None)
def plama_nv():
    im = stack_d(128, 72, [(rect(0, 0, 128, 72), (242, 238, 228), dict(edge=0, shade=0.14, kind="gnieciony"))],
                 seed=719)
    return Sprite(im, "nv-plama", rim=0, clean=False, pad=0)


@lru_cache(None)
def auto_retro_nv(kolor=(68, 96, 128)):
    """Sylwetka zaparkowanego auta z lat 90. pod barem Denny's (340 × 150)."""
    w, h = 340, 150
    parts = [
        (rbox(18, 66, 322, 118), kolor, dict(edge=2)),
        (poly([(68, 66), (108, 22), (232, 22), (274, 66)]), _shade(kolor, 1.15), dict(edge=2)),
        (poly([(82, 62), (114, 30), (166, 30), (166, 62)]), (246, 206, 128)),
        (poly([(176, 62), (176, 30), (224, 30), (258, 62)]), (246, 206, 128)),
        (ell(82, 118, 28, 28), (36, 38, 44), dict(edge=2)),
        (ell(258, 118, 28, 28), (36, 38, 44), dict(edge=2)),
        (ell(314, 88, 10, 12), (255, 224, 134)),
    ]
    return Sprite(stack_d(w, h, parts, seed=721 + sum(kolor)), f"nv-auto-{sum(kolor)}", rim=2, clean=False)


# Okna ścian (w układzie arkusza 2200 × 820 → scena wycina je, by prześwitywało niebo i plany dalekie!)
TORONTO_OKNO = (860, 140, 1340, 500)
DINER_OKNO = (360, 120, 1840, 470)
DINER_ZEWN_OKNA = [(580, 290, 980, 490), (1220, 290, 1620, 490)]
SEQUOIA_OKNO = (320, 120, 820, 460)
BIURO96_DRZWI = (1620, 230, 1840, 700)
TOKIO_OKNO = (620, 120, 1580, 540)
SYPIALNIA_OKNO = (500, 140, 1040, 490)
SYPIALNIA_DRZWI = (1620, 230, 1840, 700)
OPENAI_OKNA = [(580, 120, 1040, 520), (1180, 120, 1640, 520)]
OPENAI_DRZWI = (320, 230, 510, 700)


@lru_cache(None)
def sciana_nv(nazwa):
    """Wielowarstwowe papierowe ściany wnętrz (2200 × 820) z fakturą gniecionego kartonu, listwami i wyciętymi oknami."""
    w, h = 2200, 820
    okna = []

    if nazwa == "toronto09":
        parts = [
            (rect(0, 0, w, h), (76, 98, 126), dict(edge=0, shade=0.14, contrast=0.7)),
            (rect(0, 540, w, h - 540), (84, 58, 42), dict(edge=2)),
            (rect(0, 530, w, 16), (116, 82, 58)),
            (rbox(846, 126, 1354, 514), (104, 74, 52), dict(edge=2)),  # rama okna
        ]
        okna = [TORONTO_OKNO]

    elif nazwa == "diner93":
        parts = [
            (rect(0, 0, w, h), (228, 214, 188), dict(edge=0, shade=0.12, contrast=0.7)),
            (rect(0, 480, w, h - 480), (134, 62, 52), dict(edge=2)),
            (rect(0, 466, w, 18), (196, 178, 144), dict(edge=1)),
            (rbox(346, 106, 1854, 484), (116, 80, 56), dict(edge=2)),
        ]
        okna = [DINER_OKNO]

    elif nazwa == "sequoia93":
        parts = [
            (rect(0, 0, w, h), (214, 202, 174), dict(edge=0, shade=0.12, contrast=0.65)),
            (rect(0, 490, w, h - 490), (104, 58, 40), dict(edge=2)),
            (rect(0, 476, w, 18), (168, 132, 82)),
            (rbox(306, 106, 834, 474), (104, 58, 40), dict(edge=2)),
        ]
        for fx in (1000, 1240, 1480):
            parts.append((rbox(fx, 180, fx + 150, 340), (94, 54, 38), dict(edge=2)))
            parts.append((rbox(fx + 14, 194, fx + 136, 326), (242, 236, 220), dict(edge=1)))
        okna = [SEQUOIA_OKNO]

    elif nazwa == "biuro96":
        parts = [
            (rect(0, 0, w, h), (194, 198, 204), dict(edge=0, shade=0.12, contrast=0.75)),
            (rect(0, 540, w, h - 540), (126, 134, 144), dict(edge=2)),
            (rbox(520, 150, 1240, 490), (114, 124, 136), dict(edge=2)),
            (rbox(538, 168, 1222, 472), (240, 242, 238), dict(kind="gladki", edge=1)),
            (rbox(1606, 216, 1854, 710), (108, 114, 126), dict(edge=2)),
        ]
        for kx in range(580, 1180, 96):
            parts.append((rbox(kx, 210, kx + 64, 274), (206, 226, 210), dict(edge=1)))
        okna = [BIURO96_DRZWI]

    elif nazwa == "tokio96":
        parts = [
            (rect(0, 0, w, h), (122, 96, 74), dict(edge=0, shade=0.14)),
            (rect(0, 620, w, h - 620), (88, 66, 48), dict(edge=2)),
            (rbox(604, 104, 1596, 556), (76, 54, 38), dict(edge=2)),
        ]
        # panele papieru ryżowego shoji po obu stronach okna
        for sx in (180, 1650):
            parts.append((rbox(sx, 110, sx + 370, 690), (238, 230, 210), dict(edge=2, kind="gnieciony")))
            for gx in range(sx + 92, sx + 370, 92):
                parts.append((rect(gx, 110, 6, 580), (94, 68, 48)))
            for gy in range(210, 690, 96):
                parts.append((rect(sx, gy, 370, 6), (94, 68, 48)))
        okna = [TOKIO_OKNO]

    elif nazwa == "nasdaq99":
        parts = [
            (rect(0, 0, w, h), (52, 62, 92), dict(edge=0, shade=0.14, contrast=0.75)),
            (rect(0, 560, w, h - 560), (42, 48, 72), dict(edge=2)),
            (rbox(460, 120, 1740, 240), (32, 38, 56), dict(edge=2)),
            _tekst_m("NASDAQ · NVDA $12 · 3D ARENA · 1999", 34, (1100, 180), NEON_ZIEL),
            (poly([(580, 240), (760, 240), (960, 720), (360, 720)]), (72, 146, 98), dict(edge=1)),
            (poly([(1440, 240), (1620, 240), (1840, 720), (1240, 720)]), (118, 64, 148), dict(edge=1)),
        ]

    elif nazwa == "stanford04":
        parts = [
            (rect(0, 0, w, h), (222, 208, 182), dict(edge=0, shade=0.12, contrast=0.65)),
            (rect(0, 530, w, h - 530), (144, 108, 74), dict(edge=2)),
            (rect(0, 518, w, 16), (112, 82, 54)),
        ]
        for wx in (220, 1740):
            parts.append((rbox(wx, 120, wx + 240, 450), (116, 86, 58), dict(edge=2)))
            parts.append((rbox(wx + 16, 136, wx + 224, 434), (174, 206, 224), dict(kind="gladki")))

    elif nazwa == "biuro08":
        parts = [
            (rect(0, 0, w, h), (64, 78, 100), dict(edge=0, shade=0.14, contrast=0.75)),
            (rect(0, 560, w, h - 560), (44, 54, 70), dict(edge=2)),
            (rect(0, 548, w, 14), SZMARAGD),
        ]
        for sx in (260, 1680):
            parts.append((rbox(sx, 140, sx + 260, 550), (48, 58, 76), dict(edge=2)))
            for sy in range(210, 510, 76):
                parts.append((rect(sx + 20, sy, 220, 12), (82, 96, 118)))
        parts += [
            (rbox(600, 140, 1600, 510), (92, 106, 126), dict(edge=2)),
            (rbox(618, 158, 1582, 492), (30, 42, 60), dict(kind="gladki", edge=1)),
        ]

    elif nazwa == "sypialnia12":
        parts = [
            (rect(0, 0, w, h), (168, 182, 198), dict(edge=0, shade=0.12, contrast=0.65)),
        ]
        for px in range(0, w, 90):
            parts.append((rect(px, 0, 12, h), (156, 170, 188)))
        parts += [
            (rect(0, 540, w, h - 540), (146, 118, 86), dict(edge=2)),
            (rbox(486, 126, 1054, 504), (228, 224, 214), dict(edge=2)),
            (rbox(1160, 180, 1420, 430), (48, 74, 106), dict(edge=2)),
            _tekst_m("TORONTO", 28, (1290, 275), KREM),
            _tekst_m("2012", 34, (1290, 330), NEON_ZIEL),
            (rbox(1606, 216, 1854, 710), (118, 88, 62), dict(edge=2)),
        ]
        okna = [SYPIALNIA_OKNO, SYPIALNIA_DRZWI]

    elif nazwa == "hala12":
        parts = [
            (rect(0, 0, w, h), (206, 216, 210), dict(edge=0, shade=0.10, contrast=0.7)),
            (rect(0, 560, w, h - 560), (76, 98, 92), dict(edge=2)),
            (rect(0, 548, w, 16), SZMARAGD),
        ]
        for gx in range(220, w, 340):
            parts.append((rect(gx, 0, 24, 550), (154, 172, 164), dict(edge=1)))
            parts.append((_band((gx + 12, 120), (gx + 340, 0), 12), (132, 168, 148)))

    elif nazwa == "openai16":
        # Loft OpenAI z czerwonej cegły z wyciętymi przemysłowymi oknami + otwieranymi drzwiami
        parts = [(rect(0, 0, w, h), (176, 104, 82), dict(edge=0, shade=0.14, contrast=0.8))]
        for cy in range(0, 740, 38):
            parts.append((rect(0, cy, w, 4), (146, 84, 66)))
        parts += [
            (rbox(306, 216, 524, 710), (88, 94, 104), dict(edge=2)),
            (rbox(566, 106, 1054, 534), (62, 68, 78), dict(edge=2)),
            (rbox(1166, 106, 1654, 534), (62, 68, 78), dict(edge=2)),
        ]
        okna = OPENAI_OKNA + [OPENAI_DRZWI]

    elif nazwa == "tatuaz17":
        parts = [
            (rect(0, 0, w, h), (118, 62, 82), dict(edge=0, shade=0.14, contrast=0.75)),
            (rect(0, 520, w, h - 520), (74, 46, 58), dict(edge=2)),
            (rbox(680, 140, 1520, 265), (38, 22, 42), dict(edge=2)),
            _tekst_m("TATTOO · NVDA $100", 38, (1100, 202), (255, 208, 226)),
        ]
        for fx in (320, 480, 1580, 1740):
            parts.append((rbox(fx, 290, fx + 120, 450), (238, 230, 212), dict(edge=2)))
            parts.append((ell(fx + 60, 370, 30, 34), SZMARAGD))
            parts.append((ell(fx + 60, 370, 20, 24), (238, 230, 212)))

    elif nazwa == "dennys_zewn":
        # Zewnętrzna fasada nocnego przydrożnego baru Denny's z wyciętymi ciepłymi oknami
        parts = [
            (rect(0, 0, w, h), (38, 46, 68), dict(edge=0, shade=0.14)),
            (rect(0, 180, w, 460), (186, 168, 140), dict(edge=2)),
            (rect(0, 168, w, 34), CZERWIEN, dict(edge=2)),
            (rbox(562, 274, 998, 506), (118, 56, 48), dict(edge=2)),
            (rbox(1202, 274, 1638, 506), (118, 56, 48), dict(edge=2)),
            (rbox(1020, 290, 1180, 650), (114, 78, 54), dict(edge=2)),
            (rect(0, 640, w, h - 640), (74, 78, 88), dict(edge=2)),
        ]
        okna = DINER_ZEWN_OKNA

    elif nazwa == "nasdaq_parkiet":
        # Osobny parkiet giełdowy Nasdaq 1999 (granat + mosiądz, zero fioletowych gór 3dfx)
        parts = [
            (rect(0, 0, w, h), (32, 44, 74), dict(edge=0, shade=0.15, contrast=0.75)),
            (rect(0, 520, w, h - 520), (88, 62, 44), dict(edge=2)),
            (rect(0, 508, w, 18), ZLOTO, dict(edge=1)),
            (rbox(540, 128, 1660, 260), (22, 30, 52), dict(edge=2)),
            _tekst_m("NASDAQ · NVDA $12 · MARKETSITE", 34, (1100, 194), NEON_ZIEL),
        ]
        for gx in range(320, 1900, 390):
            parts.append((rect(gx, 0, 22, 510), (54, 72, 108), dict(edge=1)))

    elif nazwa == "autostrada_cuda":
        # 10-pasmowa perspektywiczna autostrada obwodów CUDA (akt III pusta vs akt IV zalana ruchem)
        parts = [
            (rect(0, 0, w, h), (18, 32, 36), dict(edge=0, shade=0.14, kind="gnieciony")),
            (rect(0, 320, w, 6), (52, 146, 86)),
            (poly([(0, 720), (860, 326), (1340, 326), (2200, 720)]), (28, 52, 46), dict(edge=2)),
        ]
        for ln in range(11):
            u_top = 860 + ln * 48
            u_bot = 60 + ln * 208
            parts.append((poly([(u_top - 2, 326), (u_top + 2, 326), (u_bot + 4, 720), (u_bot - 4, 720)]),
                          (58, 174, 98) if ln in (0, 5, 10) else (44, 118, 72)))
        parts += [
            (rbox(760, 175, 1440, 265), (34, 48, 46), dict(edge=2)),
            _tekst_m("CUDA · 10-LANE HIGHWAY", 30, (1100, 220), NEON_ZIEL),
        ]

    else:  # stol_detal_*: papierowy blat roboczy do zbliżeń-detali (zero czarnej pustki!)
        col = (44, 76, 62) if nazwa != "detal_wykres" else (232, 226, 208)
        parts = [(rect(0, 0, w, h), col, dict(edge=0, shade=0.14, kind="gnieciony", contrast=0.85))]
        grid_c = (62, 106, 84) if nazwa != "detal_wykres" else (196, 188, 168)
        for gx in range(80, w, 100):
            parts.append((rect(gx, 0, 2, h), grid_c))
        for gy in range(80, h, 100):
            parts.append((rect(0, gy, w, 2), grid_c))

    im = stack_d(w, h, parts, seed=740 + len(nazwa) * 19)
    if okna:
        im = _wytnij_okna(im, okna)
    return Sprite(im, f"nv-sciana-{nazwa}", rim=0, clean=False, pad=0)
