"""Miniaturka Shortsa „Grunwald 1410” w pionie (Wytyczne 5, przestawione na 9:16).

Zbliżenie, nie plan ogólny (5.1, lekcja „Bonnie and Clyde” 5.6): po lewej duży sekretarz Oleśnicki w czarnej sutannie
z ułamaną kopią w zamachu, po prawej krzyżak wylatujący z siodła do tyłu z gwiazdkami — najzabawniejsza scena Shortsa;
gruby biały obrys wokół obu postaci; za nimi pole bitwy o zachodzie (czerwone niebo, ciemne chorągwie, dym), żeby postacie
się odcinały. U góry szyld „GRUNWALD 1410”, przy uderzeniu tabliczka „BONK!” przekrzywiona o ok. 7°. Najwyżej 2 napisy.
Na dole kadru nic ważnego (tam YouTube kładzie tytuł Shortsa). Delikatny wygląd Fujifilm (MOC 0,5, JASNOSC 0,07).

  ROZMIAR=2160 python3 -I miniatura.py   → miniatura/miniatura_2160x3840.png i _fuji.png/.jpg + 1080 × 1920 JPG do telefonu
  ROZMIAR=720 …                           → szybki podgląd
"""
import math
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parents[1] / "docs/filmy/grunwald/ujecia"))

import papier  # noqa: E402

SZER = int(os.environ.get("ROZMIAR", "2160"))
papier.Q = SZER / papier.W

import scena_gr as S  # noqa: E402
import zestaw_gr as J  # noqa: E402
from papier import Cam, Stage  # noqa: E402

Q = papier.Q
OUT = HERE / "miniatura"


def tlo():
    """Pole bitwy o zachodzie: czerwone niebo, wielkie słońce, ciemne chorągwie obu stron, dym."""
    st = Stage(0.0, seed=3)
    st.cam = Cam(360, 640, 1.0, 0.8)
    S.scena_pola(st, 0.0, "wieczor", slonce_xy=(470, 430), slonce_h=330, las=True)
    cien = (0.3, 0.2, 0.2)
    for x, herb, kol, h in ((90, "krzyz", J.BIEL, 470), (640, "orzel", J.CZERWIEN, 500), (300, "pogon", (150, 34, 36), 380),
                            (500, "mistrz", J.BIEL, 420)):
        st.put(J.choragiew(herb, kol), x, 900, 0.6, h=h, anchor=(0.06, 1.0), rot=-6 + 4 * (x % 3), tint=cien, blur=2.0)
    for n, (x, y) in enumerate(((120, 860), (380, 820), (640, 870))):
        st.put(J.dym(n, (110, 80, 76)), x, y, 0.62, h=200, anchor=(0.5, 1.0), alpha=0.5, shadow=None)
    S.przod(st, 0.0, kolor=(70, 50, 44), tint=(0.5, 0.36, 0.32))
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
    # sekretarz w zamachu ułamaną kopią (do pasa, stopy pod kadrem)
    S.lalka(st, 0.0, "olesnicki", 175, 1290, h=820, p=0.8, flip=1, rece=(98, -20), lean=-6,
            trzyma=(J.rek("kopia_ulamana"), 230, (0.5, 0.9), 180, True), shadow=None)
    # krzyżak wylatuje z siodła do tyłu, z gwiazdkami
    S.lalka(st, 2.1, "krzyzak", 360, 1010, h=520, p=0.8, flip=-1, lean=34, rece=(-150, 130), gwiazdki=1.0, shadow=None)


def napisy(img):
    """Szyld z tytułem u góry i tabliczka BONK! przy uderzeniu."""
    d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(J.FONT_PL, int(88 * Q), index=J.BOLD_IDX)
    f2 = ImageFont.truetype(J.FONT_PL, int(76 * Q), index=J.BOLD_IDX)
    t1, t2 = "GRUNWALD", "1410"
    bw = max(f1.getlength(t1), f2.getlength(t2)) + 70 * Q
    bh = 200 * Q
    x0, y0 = (img.size[0] - bw) / 2, 60 * Q
    plyta = Image.new("RGBA", (int(bw + 30 * Q), int(bh + 30 * Q)), (0, 0, 0, 0))
    dp = ImageDraw.Draw(plyta)
    dp.rounded_rectangle([12 * Q, 16 * Q, bw + 12 * Q, bh + 16 * Q], int(14 * Q), fill=(20, 10, 6, 150))
    dp.rounded_rectangle([0, 0, bw, bh], int(14 * Q), fill=(242, 230, 200, 255), outline=J.GOLD + (255,), width=int(7 * Q))
    dp.text((bw / 2, bh * 0.34), t1, font=f1, fill=(52, 30, 22, 255), anchor="mm")
    dp.text((bw / 2, bh * 0.76), t2, font=f2, fill=(170, 34, 36, 255), anchor="mm")
    plyta = plyta.rotate(-2, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(plyta, (int(x0), int(y0)))
    # BONK! przy uderzeniu, przekrzywiona
    f3 = ImageFont.truetype(J.FONT_PL, int(78 * Q), index=J.BOLD_IDX)
    tw = f3.getlength("BONK!") + 60 * Q
    th = 118 * Q
    tab = Image.new("RGBA", (int(tw + 24 * Q), int(th + 24 * Q)), (0, 0, 0, 0))
    dt = ImageDraw.Draw(tab)
    dt.rounded_rectangle([10 * Q, 14 * Q, tw + 10 * Q, th + 14 * Q], int(10 * Q), fill=(20, 10, 6, 150))
    dt.rounded_rectangle([0, 0, tw, th], int(10 * Q), fill=(255, 226, 90, 255), outline=(60, 34, 20, 255), width=int(6 * Q))
    dt.text((tw / 2, th / 2 + 4 * Q), "BONK!", font=f3, fill=(60, 30, 20, 255), anchor="mm")
    tab = tab.rotate(8, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(tab, (int(345 * Q), int(345 * Q)))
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
    maly = F.ziarno(look.resize((1080, 1920), Image.LANCZOS), sila=0.026 * F.MOC)
    maly.save(OUT / "miniatura_1080x1920_fuji.jpg", quality=90)
    rgb.resize((180, 320), Image.LANCZOS).save(OUT / "podglad_180x320.png")  # czytelność w małym rozmiarze (5.2)
    print("miniatura:", base.with_suffix(".png").name, "+ _fuji, 1080 × 1920 JPG",
          f"{(OUT / 'miniatura_1080x1920_fuji.jpg').stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
