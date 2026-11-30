"""Miniaturka Shortsa „Italy Didn't Exist — How 7 States Became One” w pionie 1080 × 1920 (Wytyczne 5 przestawione na 9:16,
jak „Biały Dom”; reżyser 30.11.2026: „renderuj i miniaturka”).

Zbliżenie, nie plan ogólny (5.1, lekcja „Bonnie and Clyde” 5.6): dwaj chłopi z sąsiednich wiosek do pasa, twarzami do siebie,
z otwartymi ustami i rękami w górę (nie rozumieją się) — scena, której chciał reżyser i która jest kątem Shortsa; między nimi
duże „???” przekrzywione o ok. 8°. Za nimi papierowa mapa Włoch z 1850 r. pocięta na siedem kolorowych państw (rozsuniętych
jak w ujęciu 1), przyciemniona, żeby postacie się odcinały; gruby biały obrys wokół postaci. U góry szyld „ITALY, 1861” /
„NOBODY SPOKE ITALIAN” (najwyżej dwa napisy). Na dole kadru nic ważnego (tam YouTube kładzie tytuł Shortsa). Delikatny wygląd
Fujifilm (fujifilm.MOC).

  python3 -I miniatura.py            → miniatura/miniatura_1080x1920.png, _fuji.png, _fuji.jpg (do 2 MB) + podgląd 180 × 320
  ROZMIAR=720 …                       → szybki podgląd
"""
import math
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parents[1] / "docs/filmy/zjednoczenie-wloch/ujecia"))

import papier  # noqa: E402

SZER = int(os.environ.get("ROZMIAR", "1080"))
papier.Q = SZER / papier.W

import mapa_it as M  # noqa: E402
import scena_it as S  # noqa: E402
import ujecia as U  # noqa: E402
import zestaw_it as J  # noqa: E402
from papier import Cam, Stage  # noqa: E402

Q = papier.Q
OUT = HERE / "miniatura"


def tlo():
    """Mapa Włoch z 1850 r.: siedem państw rozsuniętych od środka (jak w ujęciu 1), przyciemniona i lekko rozmyta."""
    st = Stage(0.0, seed=3)
    km = M.MapaKam(12.6, 41.2, 60.0)
    efekty = {}
    lc, bc = 12.3, 42.6
    for n in M.KAWALEK_PANSTWA:
        nl, nb = U.srodek(n)
        ux, uy = (nl - lc) * M.C, -(nb - bc)
        dl = math.hypot(ux, uy) or 1
        efekty[n] = dict(dx=ux / dl * 10, dy=uy / dl * 10, lift=6)
    U.mapa(st, 0.0, km, dict(U.POCZATEK), efekty)
    img = st.render().convert("RGB")
    img = ImageEnhance.Brightness(img).enhance(0.8).filter(ImageFilter.GaussianBlur(1.2 * Q))
    # ciemniej przy postaciach (dół), jaśniej u góry pod szyldem
    w, h = img.size
    yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    a = np.asarray(img, np.float32) * (1.08 - 0.45 * np.clip((yy - 0.45) / 0.55, 0, 1))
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


def postacie(st):
    # Piemontczyk (z lewej) i Lombardczyk (z prawej) do pasa, twarzami do siebie, usta otwarte, ręce w górę — nie rozumieją się
    # stoją naprzeciw siebie z otwartymi ustami — mówią to samo i się nie rozumieją (ręce przy ciele, nic się nie krzyżuje)
    # twarze w środku kadru (dół zasłania tytuł Shortsa)
    S.lalka(st, 0.35, "chlop_p", 150, 1580, h=840, p=0.8, flip=1, rece=(14, 6), lean=3, mowi=1.0, shadow=None)
    S.lalka(st, 0.0, "chlop_l", 585, 1590, h=820, p=0.8, flip=-1, rece=(12, 6), lean=-5, mowi=1.0, shadow=None)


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
    """Szyld z hakiem u góry, „???” między postaciami."""
    d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(J.FONT_PL, int(86 * Q), index=J.BOLD_IDX)
    f2 = ImageFont.truetype(J.FONT_PL, int(48 * Q), index=J.BOLD_IDX)
    t1, t2 = "ITALY, 1861", "NOBODY SPOKE ITALIAN"
    bw = min(max(f1.getlength(t1), f2.getlength(t2)) + 70 * Q, img.size[0] - 60 * Q)
    bh = 196 * Q
    x0, y0 = (img.size[0] - bw) / 2, 70 * Q
    plyta = Image.new("RGBA", (int(bw + 30 * Q), int(bh + 30 * Q)), (0, 0, 0, 0))
    dp = ImageDraw.Draw(plyta)
    dp.rounded_rectangle([12 * Q, 16 * Q, bw + 12 * Q, bh + 16 * Q], int(14 * Q), fill=(20, 10, 6, 150))
    dp.rounded_rectangle([0, 0, bw, bh], int(14 * Q), fill=(242, 230, 200, 255), outline=J.GOLD + (255,), width=int(7 * Q))
    # trójkolorowy pasek pod tytułem
    for i, kol in enumerate((J.ZIELEN_W, (244, 240, 230), J.CZERWIEN_W)):
        dp.rectangle([bw * (0.2 + 0.2 * i), bh * 0.53, bw * (0.4 + 0.2 * i), bh * 0.57], fill=kol + (255,))
    dp.text((bw / 2, bh * 0.30), t1, font=f1, fill=(30, 84, 56, 255), anchor="mm")
    dp.text((bw / 2, bh * 0.78), t2, font=f2, fill=(170, 34, 36, 255), anchor="mm")
    plyta = plyta.rotate(-2, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(plyta, (int(x0), int(y0)))
    tabliczka(img, "???", 372, 650, 8, 104)
    return img


def main():
    OUT.mkdir(exist_ok=True)
    img = tlo()
    post = warstwa(postacie)
    img.alpha_composite(obrys(post, 14 * Q))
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
