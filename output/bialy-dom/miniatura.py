"""Miniaturka Shortsa „USA vs Great Britain — When the White House Burned” w pionie (Wytyczne 5, przestawione na 9:16),
1080 × 1920 (reżyser 29.11.2026: „miniaturka ale w 1080p”).

Zbliżenie, nie plan ogólny (5.1, lekcja „Bonnie and Clyde” 5.6): po lewej duży admirał Cockburn z kieliszkiem wzniesionym
do toastu, po prawej Dolley Madison ucieka z portretem Washingtona pod pachą — za nimi płonący Biały Dom nocą (księżyc,
gwiazdy, dym), żeby postacie się odcinały; gruby biały obrys wokół obu postaci. U góry szyld „WHITE HOUSE / 1814”, przy
kieliszku tabliczka „PAYBACK!” przekrzywiona o ok. 8°. Najwyżej 2 napisy. Na dole kadru nic ważnego (tam YouTube kładzie
tytuł Shortsa). Delikatny wygląd Fujifilm (MOC jak w module fujifilm).

  python3 -I miniatura.py            → miniatura/miniatura_1080x1920.png, _fuji.png, _fuji.jpg (do 2 MB) + podgląd 180 × 320
  ROZMIAR=720 …                       → szybki podgląd
"""
import math
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parents[1] / "docs/filmy/bialy-dom/ujecia"))

import papier  # noqa: E402

SZER = int(os.environ.get("ROZMIAR", "1080"))
papier.Q = SZER / papier.W

import scena_bd as S  # noqa: E402
import zestaw_bd as J  # noqa: E402
from papier import Cam, Stage  # noqa: E402

Q = papier.Q
OUT = HERE / "miniatura"


def tlo():
    """Płonący Biały Dom nocą: niebo, księżyc i gwiazdy, dom z ogniem w oknach i na dachu, dym, ciemny trawnik."""
    st = Stage(0.0, seed=3)
    st.cam = Cam(360, 640, 1.0, 0.8)
    S.niebo_nocne(st, 0.0, ksiezyc=(590, 250), gwiazd=12)
    st.put(J.bialy_dom("ogien"), 400, 930, 0.55, w=980, anchor=(0.5, 1.0), shadow=(4, 6, 8, 0.35))
    dach = 930 - 440 * 980 / 900 + 100
    for n, x in enumerate((-20, 120, 260, 400, 540, 680, 820)):
        S.ogien(st, 0.37 * n, x, dach + 10, 0.555, k=1.0, h=230 + 40 * (n % 2), seed=n, z=0.3, n=3, szer=70)
    S.dymy(st, 1.3, 380, dach - 60, 0.545, k=1.0, seed=1, w=520, n=4, z=0.1)
    Z0 = S.Z0
    Z0.rise(st, J.pole((34, 50, 38), w=1600, h=500), J.CX, 1300, 0.6, 1.0, 0.0, 22, w=1600, anchor=(0.5, 1.0), wob=0, lift=0)
    st.grade = (1.04, 0.9, 0.86)
    return st.render().convert("RGBA")


def warstwa(rysuj):
    """Postacie na przezroczystym płótnie (RGBA, alfa wymnożona) — z niego biały obrys."""
    st = Stage(0.0, seed=5)
    st.cam = Cam(360, 640, 1.0, 0.8)
    st.dof = 0.0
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
    # admirał Cockburn wznosi toast (do pasa, stopy pod kadrem)
    S.lalka(st, 0.0, "cockburn", 205, 1360, h=900, p=0.8, flip=1, rece=(158, 12), lean=-3,
            trzyma=(J.rek("kieliszek"), 170, (0.5, 0.75), 0, False), shadow=None)
    # Dolley Madison ucieka w prawo z portretem Washingtona
    dl = S.lalka(st, 0.0, "dolley", 450, 1330, h=700, p=0.8, flip=1, rece=(48, 40), lean=-8, shadow=None)
    if dl:
        # dłoń na lewym brzegu płótna, płótno za ręką (Wytyczne 1.28: rzecz trzymana jest w dłoni)
        st.put(J.plotno_washington(), dl[0] + 100, dl[1] + 10, 0.8, h=340, anchor=(0.5, 0.5), rot=-7, shadow=None, z=-0.01)
        J.zrenice(st, dl[0] + 100, dl[1] + 10, 0.8, 340, -7, look=(-1.0, 0.2), z=-0.005)


def napisy(img):
    """Szyld z tytułem u góry i tabliczka BONK! przy uderzeniu."""
    d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(J.FONT_PL, int(72 * Q), index=J.BOLD_IDX)
    f2 = ImageFont.truetype(J.FONT_PL, int(76 * Q), index=J.BOLD_IDX)
    t1, t2 = "WHITE HOUSE", "1814"
    bw = max(f1.getlength(t1), f2.getlength(t2)) + 70 * Q
    bh = 180 * Q
    x0, y0 = (img.size[0] - bw) / 2, 60 * Q
    plyta = Image.new("RGBA", (int(bw + 30 * Q), int(bh + 30 * Q)), (0, 0, 0, 0))
    dp = ImageDraw.Draw(plyta)
    dp.rounded_rectangle([12 * Q, 16 * Q, bw + 12 * Q, bh + 16 * Q], int(14 * Q), fill=(20, 10, 6, 150))
    dp.rounded_rectangle([0, 0, bw, bh], int(14 * Q), fill=(242, 230, 200, 255), outline=J.GOLD + (255,), width=int(7 * Q))
    dp.text((bw / 2, bh * 0.34), t1, font=f1, fill=(52, 30, 22, 255), anchor="mm")
    dp.text((bw / 2, bh * 0.76), t2, font=f2, fill=(170, 34, 36, 255), anchor="mm")
    plyta = plyta.rotate(-2, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(plyta, (int(x0), int(y0)))
    # PAYBACK! przy kieliszku, przekrzywiona
    f3 = ImageFont.truetype(J.FONT_PL, int(74 * Q), index=J.BOLD_IDX)
    tw = f3.getlength("PAYBACK!") + 60 * Q
    th = 118 * Q
    tab = Image.new("RGBA", (int(tw + 24 * Q), int(th + 24 * Q)), (0, 0, 0, 0))
    dt = ImageDraw.Draw(tab)
    dt.rounded_rectangle([10 * Q, 14 * Q, tw + 10 * Q, th + 14 * Q], int(10 * Q), fill=(20, 10, 6, 150))
    dt.rounded_rectangle([0, 0, tw, th], int(10 * Q), fill=(255, 226, 90, 255), outline=(60, 34, 20, 255), width=int(6 * Q))
    dt.text((tw / 2, th / 2 + 4 * Q), "PAYBACK!", font=f3, fill=(60, 30, 20, 255), anchor="mm")
    tab = tab.rotate(8, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(tab, (int(250 * Q), int(330 * Q)))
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
