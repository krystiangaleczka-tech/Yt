"""Logo i baner kanału „Paper History” (Shortsy „X vs Y” w teatrze papierowym; reżyser 30.11.2026: „zrób mi logo kanału
Paper History i baner”).

Siostrzany wygląd do kanału „Paper Theatre” (czerwona kurtyna, papier, złoto), ale inny znak: tamten ma słońce i góry,
ten — papierową mapę i globus, bo Shortsy kanału opowiadają historię na mapach.

- Logo 800 × 800 (YouTube pokazuje kółko 98 px przy kanale i 40 px przy komentarzu): scena z czerwoną kurtyną, u góry
  lambrekin, pośrodku papierowy globus pocięty na kolorowe państwa (Europa, Afryka, Bliski Wschód), na dole rampa ze
  światłami. Bez napisów — w 98 px się nie czytają.
- Baner 2560 × 1440: telewizor pokazuje całość, komputer pas 2560 × 423 przez środek, telefon tylko środek 1546 × 423.
  Tło: papierowa mapa Europy; po bokach kurtyna, u góry lambrekin, na dole rampa. W środku (pas telefonu) szyld
  „PAPER HISTORY” z podpisem, a po bokach naprzeciw siebie lalki z Shortsów kanału: rycerz polski i krzyżak na koniach
  („Grunwald 1410”), dalej żołnierz USA i redcoat („Biały Dom 1814”), na brzegach Garibaldi i król Wiktor Emanuel II
  („Zjednoczenie Włoch”); nad parami zawieszki z rokiem.

  python3 -I kanal_lalki.py grunwald; … bialy-dom; … zjednoczenie-wloch   (warstwy lalek, każdy film w osobnym procesie)
  python3 -I kanal_paper_history.py   → kanal/logo_paper_history.png (+ _fuji.png), kanal/baner_paper_history.png
                                         (+ _fuji.png/.jpg ≤ 6 MB), kanal/podglad_*.png (strefy banera, kółko 98 i 40 px)
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import papier  # noqa: E402

papier.Q = 2.0
import mapa_it as M  # noqa: E402
import zestaw_it as J  # noqa: E402
import zestaw as Z0  # noqa: E402

OUT = HERE / "kanal"
WAR = OUT / "warstwy"
BW, BH = 2560, 1440
TELEFON = ((BW - 1546) // 2, (BH - 423) // 2, (BW + 1546) // 2, (BH + 423) // 2)  # 507..2053 × 508..931
KOMPUTER = (0, (BH - 423) // 2, BW, (BH + 423) // 2)
CZERWIEN_K = (150, 26, 30)
ZLOTO = J.GOLD
PALETA = [(206, 116, 84), (92, 156, 124), (150, 112, 176), (226, 186, 74), (78, 128, 196), (176, 196, 160), (232, 214, 170),
          (196, 140, 110), (120, 150, 190)]


def font(size):
    return ImageFont.truetype(J.FONT_PL, int(size), index=J.BOLD_IDX)


def papier_(mask, kolor, seed=0, kind="gnieciony", contrast=0.8):
    return Z0.paper(mask, kolor, kind, seed, contrast=contrast)


# ---------- wspólne: lambrekin, kurtyny, rampa ----------

def lambrekin(w, h, faldy=10, kolor=CZERWIEN_K):
    """Aksamitny lambrekin z falbanami, złotym obszyciem i frędzlą (papier)."""
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    dol = int(h * 0.72)
    d.rectangle([0, 0, w, dol], fill=255)
    for i in range(faldy):
        cx = (i + 0.5) * w / faldy
        d.ellipse([cx - w / faldy / 2 - 2, dol - h * 0.22, cx + w / faldy / 2 + 2, h - 4], fill=255)
    im = papier_(m, kolor, 9)
    a = np.asarray(im, np.float32)
    xx = np.arange(w, dtype=np.float32)
    a[..., :3] *= (0.76 + 0.24 * (0.5 + 0.5 * np.cos(xx / (w / faldy / 2) * math.pi)))[None, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    for i in range(faldy):
        cx = (i + 0.5) * w / faldy
        d.arc([cx - w / faldy / 2, dol - h * 0.22, cx + w / faldy / 2, h - 4], 15, 165, fill=ZLOTO + (255,), width=max(3, h // 40))
        d.line([(cx, h * 0.80), (cx, h * 0.97)], fill=ZLOTO + (255,), width=max(3, h // 45))
        d.ellipse([cx - h * 0.03, h * 0.92, cx + h * 0.03, h * 0.99], fill=ZLOTO + (255,))
    d.rectangle([0, int(h * 0.06), w, int(h * 0.09)], fill=ZLOTO + (255,))
    return im


def kurtyna(strona, w, h):
    """Kurtyna z boku sceny: czerwony aksamit w fałdach, zebrany złotym sznurem."""
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    # zebrana sznurem w 55 % wysokości: wąska w talii, szeroka u góry i u dołu
    talia = int(h * 0.55)
    pts = [(0, 0), (w, 0), (w * 0.72, talia), (w * 0.95, h), (0, h)]
    if strona > 0:
        pts = [(w - x, y) for x, y in pts]
    d.polygon(pts, fill=255)
    im = papier_(m, CZERWIEN_K, 81 + strona)
    a = np.asarray(im, np.float32)
    xx = np.arange(w, dtype=np.float32)
    a[..., :3] *= (0.7 + 0.3 * (0.5 + 0.5 * np.cos(xx / (w / 9) * math.pi)) ** 0.8)[None, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    sx = w * 0.72 if strona < 0 else w * 0.28
    d.line([(sx - w * 0.2, talia - 10), (sx + w * 0.2, talia + 10)], fill=ZLOTO + (255,), width=max(6, w // 30))
    d.ellipse([sx - w * 0.05, talia - w * 0.05, sx + w * 0.05, talia + w * 0.05], fill=ZLOTO + (255,))
    d.polygon([(sx - w * 0.04, talia), (sx + w * 0.04, talia), (sx + w * 0.07, talia + w * 0.28), (sx - w * 0.07, talia + w * 0.28)],
              fill=ZLOTO + (255,))
    return im


def cien(im, r, sila=0.5, dx=0, dy=0):
    """Miękki cień pod wycinkiem (papier leży wyżej)."""
    a = im.getchannel("A").filter(ImageFilter.GaussianBlur(r)).point(lambda v: int(v * sila))
    c = Image.new("RGBA", im.size, (20, 10, 6, 0))
    c.putalpha(a)
    out = Image.new("RGBA", (im.size[0] + abs(dx), im.size[1] + abs(dy)), (0, 0, 0, 0))
    out.alpha_composite(c, (max(0, dx), max(0, dy)))
    out.alpha_composite(im, (max(0, -dx), max(0, -dy)))
    return out


def rampa(w, h, pas=None, lampa=None):
    """Przód sceny: deski (ciemniejące ku dołowi), złota listwa i lampki rampy ze światłem."""
    pas = pas or max(8, int(h * 0.09))
    lampa = lampa or h * 0.09
    m = Image.new("L", (w, h), 255)
    im = papier_(m, (92, 58, 38), 21, contrast=1.0)
    a = np.asarray(im, np.float32)
    a[..., :3] *= np.linspace(1.0, 0.55, h, dtype=np.float32)[:, None, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    for x in range(0, w, 90):
        d.line([(x, pas + lampa * 3), (x, h)], fill=(52, 34, 24, 255), width=3)
    d.rectangle([0, 0, w, pas], fill=ZLOTO + (255,))
    n = max(5, w // 260)
    g = Image.new("L", (w, h), 0)
    gd = ImageDraw.Draw(g)
    for i in range(n):
        cx = (i + 0.5) * w / n
        gd.ellipse([cx - lampa * 4, pas - lampa * 2, cx + lampa * 4, pas + lampa * 5], fill=120)
    g = g.filter(ImageFilter.GaussianBlur(lampa * 1.6))
    glow = Image.new("RGBA", (w, h), (255, 214, 150, 0))
    glow.putalpha(g)
    im.alpha_composite(glow)
    d = ImageDraw.Draw(im)
    for i in range(n):
        cx = (i + 0.5) * w / n
        d.ellipse([cx - lampa, pas + lampa * 0.4, cx + lampa, pas + lampa * 2.4], fill=(255, 228, 150, 255))
    return im


def winieta(im, sila=0.45):
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = 1 - sila * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) ** 1.2
    a = np.asarray(im.convert("RGB"), np.float32) * np.clip(v, 0.25, 1)[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


# ---------- logo: globus z papieru ----------

def swiat_kolorowy(r=10):
    """Mapa świata w układzie lon/lat (r px na stopień): każde państwo osobnym kolorem papieru z palety."""
    w, h = 360 * r, 180 * r
    morze = Image.new("RGB", (w, h), M.MORZE)
    d = ImageDraw.Draw(morze)
    xy = lambda lon, lat: ((lon + 180) * r, (90 - lat) * r)
    kraje = M.dane()
    for i, (nazwa, polys) in enumerate(sorted(kraje.items())):
        kol = PALETA[(i * 5 + len(nazwa)) % len(PALETA)]
        for poly in polys:
            lons = [p[0] for p in poly]
            if max(lons) - min(lons) > 180:  # przez antypołudnik: rozwiń i narysuj dwa razy
                poly = [(lo + 360 if lo < 0 else lo, la) for lo, la in poly]
                for sh in (0, -360):
                    d.polygon([xy(lo + sh, la) for lo, la in poly], fill=kol, outline=(78, 58, 44))
            else:
                d.polygon([xy(lo, la) for lo, la in poly], fill=kol, outline=(78, 58, 44))
    for lon in range(-180, 181, 15):
        d.line([xy(lon, -90), xy(lon, 90)], fill=(110, 150, 170), width=1)
    for lat in range(-75, 76, 15):
        d.line([xy(-180, lat), xy(180, lat)], fill=(110, 150, 170), width=1)
    return np.asarray(morze, np.float32), r


def globus(d_px, lon0=14.0, lat0=36.0):
    """Globus w rzucie ortograficznym (próbkowanie mapy lon/lat), cieniowanie kuli, faktura papieru i jasny rąbek."""
    mapa, r = swiat_kolorowy()
    R = d_px / 2
    yy, xx = np.mgrid[0:d_px, 0:d_px].astype(np.float32)
    x, y = (xx - R + 0.5) / R, -(yy - R + 0.5) / R
    rho = np.sqrt(x * x + y * y)
    wew = rho <= 1
    c = np.arcsin(np.clip(rho, 0, 1))
    f0, l0 = math.radians(lat0), math.radians(lon0)
    with np.errstate(invalid="ignore", divide="ignore"):
        lat = np.arcsin(np.cos(c) * math.sin(f0) + np.where(rho > 0, y * np.sin(c) * math.cos(f0) / np.maximum(rho, 1e-6), 0))
        lon = l0 + np.arctan2(x * np.sin(c), rho * np.cos(c) * math.cos(f0) - y * np.sin(c) * math.sin(f0))
    lon = (np.degrees(lon) + 180) % 360 - 180
    lat = np.degrees(lat)
    px = np.clip(((lon + 180) * r).astype(int), 0, mapa.shape[1] - 1)
    py = np.clip(((90 - lat) * r).astype(int), 0, mapa.shape[0] - 1)
    rgb = mapa[py, px]
    # oświetlenie kuli z lewej z góry + faktura papieru
    z = np.sqrt(np.clip(1 - rho * rho, 0, 1))
    swiatlo = 0.55 + 0.5 * np.clip(-0.45 * x + 0.5 * y + 0.74 * z, 0, 1)
    tex = Z0.texture("gnieciony", d_px, d_px, 5)
    rgb = rgb * (swiatlo * (1 + (tex - 1) * 0.7))[..., None]
    a = np.clip((1 - rho) * R / 1.5, 0, 1) * wew
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.uint8), "RGBA")
    # jasny rąbek papieru i ciemna kreska cięcia
    d = ImageDraw.Draw(im)
    d.ellipse([2, 2, d_px - 3, d_px - 3], outline=(60, 44, 34, 255), width=max(3, d_px // 120))
    d.arc([d_px * 0.04, d_px * 0.04, d_px * 0.96, d_px * 0.96], 150, 260, fill=(255, 246, 220, 160), width=max(3, d_px // 90))
    return im


def logo(S=800):
    tlo = Image.new("L", (S, S), 255)
    im = papier_(tlo, (28, 44, 40), 3, contrast=0.9)
    im = winieta(im, 0.5)
    # tylna ściana sceny za globusem: ciepłe światło
    g = Image.new("L", (S, S), 0)
    ImageDraw.Draw(g).ellipse([S * 0.16, S * 0.18, S * 0.84, S * 0.86], fill=170)
    g = g.filter(ImageFilter.GaussianBlur(S * 0.08))
    swiatlo = Image.new("RGBA", (S, S), (255, 200, 130, 0))
    swiatlo.putalpha(g)
    im.alpha_composite(swiatlo)
    gl = globus(int(S * 0.56))
    gl = cien(gl, S * 0.02, 0.55, int(S * 0.012), int(S * 0.02))
    im.alpha_composite(gl, (int(S * 0.22), int(S * 0.235)))
    # rampa na dole
    rp = rampa(S, int(S * 0.16))
    im.alpha_composite(rp, (0, int(S * 0.84)))
    # kurtyny po bokach i lambrekin
    for strona in (-1, 1):
        k = kurtyna(strona, int(S * 0.27), int(S * 0.92))
        k = cien(k, S * 0.015, 0.5, 6 * strona * -1 if strona < 0 else -6, 8)
        im.alpha_composite(k, (0 if strona < 0 else S - k.size[0], int(S * 0.04)))
    lb = lambrekin(S, int(S * 0.2), faldy=6)
    im.alpha_composite(cien(lb, S * 0.012, 0.5, 0, 8), (0, 0))
    return im


# ---------- baner ----------

def tlo_mapy():
    """Papierowa mapa Europy na całą szerokość banera (arkusz „europa” z mapa_it, przyciemniona)."""
    mips = M.arkusz(1)
    _, (l0, l1, b0, b1), rr = M.POZIOMY[1]
    im = mips[0]
    lon_c, lat_c, z = 15.0, 46.0, 56.0  # z — piksele banera na jednostkę mapy
    U0, V0 = l0 * M.C, -b1
    a = rr / z
    cx = (lon_c * M.C - U0) * rr - BW / 2 * a
    cy = (-lat_c - V0) * rr - BH / 2 * a
    out = im.transform((BW, BH), Image.AFFINE, (a, 0, cx, 0, a, cy), resample=Image.BICUBIC, fillcolor=M.MORZE)
    out = Image.eval(out, lambda v: int(v * 0.78)).filter(ImageFilter.GaussianBlur(1.2))
    return winieta(out.convert("RGBA"), 0.55)


def warstwa(nazwa, wys):
    im = Image.open(WAR / f"{nazwa}.png").convert("RGBA")
    k = wys / im.size[1]
    return im.resize((int(im.size[0] * k), int(wys)), Image.LANCZOS)


def obrys(img, r, kolor=(255, 248, 232)):
    a = img.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    k = int(r) | 1
    gruby = a.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(r * 0.2))
    out = Image.new("RGBA", img.size, kolor + (0,))
    out.putalpha(gruby)
    out.alpha_composite(img)
    return out


def zawieszka(im, txt, x, y_dol, rozmiar=54, sznur_od=150):
    """Tabliczka z rokiem na nitce zwisającej z lambrekinu (znak teatru z Shortsów)."""
    f = font(rozmiar)
    tw = f.getlength(txt) + rozmiar * 1.2
    th = rozmiar * 1.6
    tab = Image.new("RGBA", (int(tw), int(th)), (0, 0, 0, 0))
    d = ImageDraw.Draw(tab)
    d.rounded_rectangle([0, 0, tw - 1, th - 1], int(rozmiar * 0.2), fill=(240, 226, 194, 255), outline=(90, 60, 40, 255), width=4)
    d.text((tw / 2, th / 2 + 2), txt, font=f, fill=(48, 30, 24, 255), anchor="mm")
    d2 = ImageDraw.Draw(im)
    for fx in (0.3, 0.7):
        d2.line([(x - tw / 2 + tw * fx, sznur_od), (x - tw / 2 + tw * fx, y_dol - th + 6)], fill=(70, 56, 44, 200), width=3)
    im.alpha_composite(cien(tab, 6, 0.45, 5, 8), (int(x - tw / 2), int(y_dol - th)))


def szyld(im, cx, cy):
    """Szyld z nazwą kanału i podpisem — w pasie widocznym na telefonie."""
    f1, f2 = font(116), font(36)
    t1, t2 = "PAPER HISTORY", "World history in 60 seconds – told in paper"
    bw = max(f1.getlength(t1), f2.getlength(t2)) + 100
    bh = 240
    pl = Image.new("RGBA", (int(bw), int(bh)), (0, 0, 0, 0))
    d = ImageDraw.Draw(pl)
    m = Image.new("L", pl.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], 26, fill=255)
    pl.alpha_composite(papier_(m, (242, 230, 200), 11, "gladki", 0.6))
    d.rounded_rectangle([8, 8, bw - 9, bh - 9], 22, outline=ZLOTO + (255,), width=9)
    d.rounded_rectangle([24, 24, bw - 25, bh - 25], 16, outline=(120, 86, 46, 255), width=3)
    d.text((bw / 2, bh * 0.40), t1, font=f1, fill=(40, 28, 24, 255), anchor="mm")
    d.text((bw / 2, bh * 0.78), t2, font=f2, fill=(150, 36, 36, 255), anchor="mm")
    pl = cien(pl, 14, 0.6, 10, 16)
    im.alpha_composite(pl, (int(cx - pl.size[0] / 2), int(cy - pl.size[1] / 2)))
    return bw


def baner():
    im = tlo_mapy()
    stopy = TELEFON[3] - 4  # lalki stoją na dolnej krawędzi pasa telefonu, cała wysokość w pasie komputera
    # deski sceny i rampa zaczynają się pod stopami lalek (lalki stoją na scenie, nie wiszą nad mapą)
    rp = rampa(BW, BH - stopy + 8, pas=16, lampa=20)
    im.alpha_composite(rp, (0, stopy - 8))
    cx = BW / 2
    bw = szyld(im, cx, (TELEFON[1] + TELEFON[3]) / 2 - 10)
    # trzy pary z trzech Shortsów, naprzeciw siebie: najbliżej szyldu rycerze (pas telefonu), dalej żołnierze 1814,
    # na brzegach Włochy 1861 (pas komputera, przed kurtynami)
    pary = [  # (warstwa, odległość środka od brzegu szyldu, wysokość, rok)
        ("grunwald_polak", "grunwald_krzyzak", 160, 370, "1410"),
        ("bialy-dom_jankes", "bialy-dom_redcoat", 350, 380, "1814"),
        ("zjednoczenie-wloch_garibaldi", "zjednoczenie-wloch_vittorio", 470, 375, "1861"),
    ]
    for n, (lewa, prawa, dx, wys, rok) in list(enumerate(pary))[::-1]:
        for nazwa, x in ((lewa, cx - bw / 2 - dx), (prawa, cx + bw / 2 + dx)):
            lal = obrys(warstwa(nazwa, wys), 10)
            lal = cien(lal, 10, 0.5, 8, 10)
            im.alpha_composite(lal, (int(x - lal.size[0] / 2), int(stopy - lal.size[1] + 10)))
            zawieszka(im, rok, x, stopy - wys - 30 - (60 if n == 1 else 0), 40, 250)  # sąsiednie tabliczki na dwóch wysokościach
    # kurtyny po bokach (poza pasem telefonu), lambrekin u góry
    for strona in (-1, 1):
        k = kurtyna(strona, 240, BH - 120)
        k = cien(k, 12, 0.55, -10 if strona > 0 else 10, 12)
        im.alpha_composite(k, (0 if strona < 0 else BW - k.size[0], 90))
    lb = lambrekin(BW, 300, faldy=12)
    im.alpha_composite(cien(lb, 10, 0.55, 0, 12), (0, 0))
    return im


def podglady(ban, lg):
    OUT.mkdir(exist_ok=True)
    tel = ban.crop(TELEFON)
    tel.convert("RGB").resize((773, 212), Image.LANCZOS).save(OUT / "podglad_telefon.png")
    kom = ban.crop(KOMPUTER)
    kom.convert("RGB").resize((1280, 212), Image.LANCZOS).save(OUT / "podglad_komputer.png")
    for d in (98, 40):
        k = lg.convert("RGB").resize((d, d), Image.LANCZOS)
        m = Image.new("L", (d, d), 0)
        ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255)
        out = Image.new("RGB", (d, d), (255, 255, 255))
        out.paste(k, (0, 0), m)
        out.save(OUT / f"podglad_logo_{d}.png")


def main():
    OUT.mkdir(exist_ok=True)
    sys.path.insert(0, str(HERE.parent / "pierwszy-cesarz"))
    import fujifilm as F
    lg = logo()
    lg.convert("RGB").save(OUT / "logo_paper_history.png")
    lgf = F.ziarno(F.wyglad(lg.convert("RGB"), F.MOC), sila=0.03 * F.MOC)
    lgf.save(OUT / "logo_paper_history_fuji.png")
    ban = baner()
    ban.convert("RGB").save(OUT / "baner_paper_history.png")
    bf = F.ziarno(F.wyglad(ban.convert("RGB"), F.MOC), sila=0.03 * F.MOC)
    bf.save(OUT / "baner_paper_history_fuji.png")
    bf.save(OUT / "baner_paper_history_fuji.jpg", quality=92)
    podglady(Image.open(OUT / "baner_paper_history_fuji.png").convert("RGBA"), lgf.convert("RGBA"))
    print("logo i baner:", (OUT / "baner_paper_history_fuji.jpg").stat().st_size / 1e6, "MB")


if __name__ == "__main__":
    main()
