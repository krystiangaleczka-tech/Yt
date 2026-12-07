"""Miniaturka Shortsa „Lithuania Won Olympic Bronze in Grateful Dead Shirts” w pionie 1080 × 1920 (Wytyczne 5 przestawione
na 9:16, jak „Biały Dom” i „Włochy”; reżyser 2.12.2026: „zrób miniaturkę”).

Zbliżenie, nie plan ogólny (5.1, lekcja „Bonnie and Clyde” 5.6): Litwin do pasa w koszulce tie-dye z kościotrupem, z brązowym
medalem na szyi i rękami w górze (cieszy się), obok wysoki gracz Dream Teamu w granatowym dresie „USA” ze złotem na szyi,
z otwartymi ustami — patrzy na koszulkę; przy nim przekrzywiona tabliczka „WHAT?!”. W tle (ciemna hala Barcelony) wielki
kościotrup z koszulki wsadza piłkę do kosza — obraz, który obiecuje tytuł. Gruby biały obrys wokół postaci. U góry szyld
„LITHUANIA, 1992” / „BRONZE IN ROCK BAND SHIRTS” z paskiem w barwach Litwy (najwyżej dwa napisy i jedna tabliczka). Bez nazwy
ani znaku zespołu w grafice (5.6: bez cudzych znaków towarowych). Na dole kadru nic ważnego (tam YouTube kładzie tytuł Shortsa).
Delikatny wygląd Fujifilm (fujifilm.MOC).

  python3 -I miniatura.py            → miniatura/miniatura_1080x1920.png, _fuji.png, _fuji.jpg (do 2 MB) + podgląd 180 × 320
  ROZMIAR=720 …                       → szybki podgląd
"""
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parents[1] / "docs/filmy/litwa-1992/ujecia"))

import papier  # noqa: E402

SZER = int(os.environ.get("ROZMIAR", "1080"))
papier.Q = SZER / papier.W

import scena_lt as S  # noqa: E402
import ujecia as U  # noqa: E402
import zestaw_lt as J  # noqa: E402
from papier import Cam, Stage  # noqa: E402

Q = papier.Q
OUT = HERE / "miniatura"

LIT = ("lit1", 250, 1480, 900, 1)  # klucz, x, y stóp, wysokość, zwrot
USA = ("usa2", 615, 1560, 1100, -1)
KOSZ = (150, 375)  # środek tablicy kosza w tle (nad głową Litwina)


def tlo():
    """Hala Barcelony w półmroku, snop światła za postaciami."""
    st = Stage(0.0, seed=3)
    st.cam = Cam(360, 640, 1.0, 0.8)
    st.put(J.hala_tlo(), 360, 700, 0.14, w=1700, anchor=(0.5, 0.5), shadow=None)
    img = st.render().convert("RGB")
    img = ImageEnhance.Brightness(img).enhance(0.75).filter(ImageFilter.GaussianBlur(2.0 * Q))
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # ciepły snop światła na Litwina i kościotrupa, ciemniej na dole
    snop = np.exp(-(((xx - 0.36 * w) / (0.42 * w)) ** 2 + ((yy - 0.42 * h) / (0.36 * h)) ** 2))
    a = np.asarray(img, np.float32)
    a = a * (0.7 + 0.55 * snop[..., None]) + np.array((60, 46, 20), np.float32) * snop[..., None] * 0.6
    a *= (1.0 - 0.35 * np.clip((yy - 0.62 * h) / (0.38 * h), 0, 1))[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def warstwa(rysuj):
    """Postacie na przezroczystym płótnie (RGBA, alfa wymnożona) — z niego biały obrys."""
    st = Stage(0.0, seed=5)
    st.cam = Cam(360, 640, 1.0, 0.8)
    st.dof = 0.0
    S.KWESTIA.update(klucz="miniatura", start=0.0, dl=1.0, txt="x", slowa=None)
    rysuj(st)
    w, h = int(round(papier.W * Q)), int(round(papier.H * Q))
    st.ow, st.oh = w, h
    lay = np.zeros((h, w, 4), np.float32)
    for kind, p, z, g, it in st.ulozone():
        st._rysuj(lay, kind, p, g, it)
    lay = np.clip(lay, 0, 1)
    rgb = np.where(lay[..., 3:] > 1e-4, lay[..., :3] / np.maximum(lay[..., 3:], 1e-4), 0)
    return Image.fromarray((np.dstack([rgb, lay[..., 3:]]) * 255 + 0.5).astype(np.uint8), "RGBA")


def obrys(img, r, kolor=(255, 252, 244)):
    """Gruby biały obrys wokół postaci (Wytyczne 5.1: ok. 9 px w 1280 × 720)."""
    a = img.getchannel("A").point(lambda v: 255 if v > 40 else 0)
    k = int(r) | 1
    gruby = a.filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.GaussianBlur(r * 0.15))
    out = Image.new("RGBA", img.size, kolor + (0,))
    out.putalpha(gruby)
    cien = Image.new("RGBA", img.size, (20, 10, 6, 0))
    cien.putalpha(gruby.filter(ImageFilter.GaussianBlur(r * 0.8)).point(lambda v: int(v * 0.55)))
    wynik = Image.new("RGBA", img.size, (0, 0, 0, 0))
    wynik.alpha_composite(cien, (int(r * 0.4), int(r * 0.6)))
    wynik.alpha_composite(out)
    wynik.alpha_composite(img)
    return wynik


def kosciotrup(st):
    """W tle: kościotrup z koszulki w wyskoku wsadza piłkę do kosza (ujęcie 7 filmu)."""
    kx, ky = KOSZ
    st.put(J.kosz(), kx, ky, 0.8, h=200, anchor=(0.5, 0.5), shadow=(3, 5, 6, 0.35), z=0.1)
    # kościotrup odbity (ręka z piłką po stronie kosza): dłoń na piłce tuż nad obręczą, ciało w wyskoku pod koszem
    ox, oy = kx, ky + (J.KOSZ_OBRECZ[1] - 120) * 200 / 240
    st.put(J.kosciotrup(), ox + 4, oy - 44, 0.8, h=440, anchor=(J.KOSCIOTRUP_DLON[0] / 280, J.KOSCIOTRUP_DLON[1] / 470), rot=12,
           sx=-1, shadow=(4, 6, 8, 0.35), z=0.2)
    st.put(J.pilka(), ox, oy - 22, 0.8, h=56, anchor=(0.5, 0.5), rot=20, shadow=(2, 3, 4, 0.3), z=0.25)


def postacie(st):
    key, x, y, h, fl = USA
    S.lalka(st, 0.0, key, x, y, h=h, p=0.8, flip=fl, rece=(18, 6), lean=-4, mowi=1.0, shadow=None, z=0.4)
    key, x, y, h, fl = LIT
    # brąz w uniesionej przedniej dłoni (na szyi zasłaniał kościotrupa na koszulce — sedno tytułu)
    medal = (J.medal("braz", "tiedye"), h * 0.3, (0.5, 0.04), 0, False)
    S.lalka(st, 0.218, key, x, y, h=h, p=0.8, flip=fl, rece=(165, 12), lean=3, mowi=1.0, shadow=None, z=0.6, trzyma=medal)


def tabliczka(img, txt, x, y, rot, rozmiar, tlo_=(255, 226, 90), farba=(60, 30, 20)):
    f = ImageFont.truetype(J.FONT_PL, int(rozmiar * Q), index=J.BOLD_IDX)
    tw = f.getlength(txt) + 70 * Q
    th = rozmiar * 1.55 * Q
    tab = Image.new("RGBA", (int(tw + 24 * Q), int(th + 24 * Q)), (0, 0, 0, 0))
    dt = ImageDraw.Draw(tab)
    dt.rounded_rectangle([10 * Q, 14 * Q, tw + 10 * Q, th + 14 * Q], int(12 * Q), fill=(20, 10, 6, 150))
    dt.rounded_rectangle([0, 0, tw, th], int(12 * Q), fill=tlo_ + (255,), outline=(60, 34, 20, 255), width=int(6 * Q))
    dt.text((tw / 2, th / 2 + 4 * Q), txt, font=f, fill=farba + (255,), anchor="mm")
    tab = tab.rotate(rot, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(tab, (int(x * Q - tab.size[0] / 2), int(y * Q - tab.size[1] / 2)))


def napisy(img):
    """Szyld z hakiem u góry, „WHAT?!” przy graczu Dream Teamu."""
    f1 = ImageFont.truetype(J.FONT_PL, int(66 * Q), index=J.BOLD_IDX)
    f2 = ImageFont.truetype(J.FONT_PL, int(38 * Q), index=J.BOLD_IDX)
    t1, t2 = "LITHUANIA, 1992", "BRONZE IN ROCK BAND SHIRTS"
    bw = min(max(f1.getlength(t1), f2.getlength(t2)) + 70 * Q, img.size[0] - 60 * Q)
    bh = 190 * Q
    x0, y0 = (img.size[0] - bw) / 2, 66 * Q
    plyta = Image.new("RGBA", (int(bw + 30 * Q), int(bh + 30 * Q)), (0, 0, 0, 0))
    dp = ImageDraw.Draw(plyta)
    dp.rounded_rectangle([12 * Q, 16 * Q, bw + 12 * Q, bh + 16 * Q], int(14 * Q), fill=(20, 10, 6, 150))
    dp.rounded_rectangle([0, 0, bw, bh], int(14 * Q), fill=(242, 230, 200, 255), outline=J.GOLD + (255,), width=int(7 * Q))
    for i, kol in enumerate((J.LT_ZOLTY, J.LT_ZIELEN, J.LT_CZERWIEN)):  # pasek w barwach Litwy pod tytułem
        dp.rectangle([bw * (0.2 + 0.2 * i), bh * 0.54, bw * (0.4 + 0.2 * i), bh * 0.58], fill=kol + (255,))
    dp.text((bw / 2, bh * 0.30), t1, font=f1, fill=(16, 84, 54, 255), anchor="mm")
    dp.text((bw / 2, bh * 0.79), t2, font=f2, fill=(170, 34, 36, 255), anchor="mm")
    plyta = plyta.rotate(-2, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(plyta, (int(x0), int(y0)))
    tabliczka(img, "WHAT?!", 545, 455, -8, 70)
    return img


def main():
    OUT.mkdir(exist_ok=True)
    img = tlo()
    img.alpha_composite(obrys(warstwa(kosciotrup), 10 * Q))
    img.alpha_composite(obrys(warstwa(postacie), 14 * Q))
    img = napisy(img)
    rgb = img.convert("RGB")
    base = OUT / f"miniatura_{rgb.size[0]}x{rgb.size[1]}"
    rgb.save(base.with_suffix(".png"))
    sys.path.insert(0, str(HERE.parent / "pierwszy-cesarz"))
    import fujifilm as F
    look = F.wyglad(rgb, F.MOC)
    F.ziarno(look, sila=0.032 * F.MOC).save(str(base) + "_fuji.png")
    F.ziarno(look, sila=0.032 * F.MOC).save(str(base) + "_fuji.jpg", quality=93)
    rgb.resize((180, 320), Image.LANCZOS).save(OUT / "podglad_180x320.png")  # czytelność w małym rozmiarze (5.2)
    print("miniatura:", base.with_suffix(".png").name, "+ _fuji.png/.jpg",
          f"{(Path(str(base) + '_fuji.jpg')).stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
