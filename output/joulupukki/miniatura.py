"""Miniaturki „Joulupukki” na YouTube (EN) — trzy, każda w parze z jednym tytułem do testu A/B (Podręcznik → Publikacja,
Wytyczne 5). Reżyser 4.12.2026: „3x tytuł (sprawdź, jakie jest obłożenie, analizę w wyszukiwarce YouTube), 1x opis,
3x miniaturka 1080p”.

Kadr rysuje ten sam silnik i te same ujęcia co film (teatr papierowy), tylko kamera stoi w zbliżeniu (Wytyczne 5.1:
zbliżenie, nie plan ogólny), w 4K (3840 × 2160), potem papierowe tabliczki z okrzykiem na nitkach (1–3 słowa, lekko
przekrzywione, najwyżej trzy), wygląd zdjęcia Fujifilm (MOC 0,5, JASNOSC 0,07 — jak zatwierdzone miniaturki) i zapis
w 1920 × 1080 (PNG i JPG do 2 MB).

  WARIANT=A python3 -I miniatura.py           → miniatura/miniatura_A_1080p.png i .jpg
  PODGLAD=1 WARIANT=A python3 -I miniatura.py → szybki podgląd 640 × 360 (miniatura/podglad_A.jpg)
Warianty:
  A — „Before Santa, a Goat Knocked on Your Door”: kozioł w masce z kory w progu dzisiejszego domu z czerwonym kubkiem,
      przy nim dzieci (większe); tabliczka „THAT'S NOT SANTA!”
  B — „How a Greedy Goat Became Santa Claus”: Mikołaj w czerwieni (większy) na saniach, za nim jego cień z rogami kozła;
      „WAIT… HORNS?!”
  C — „Finland's Santa Was No Saint — His Name Means 'Christmas Goat'”: kozioł chlipie grzane wino z chochli; jedna
      tabliczka „SANTA = GOAT?!”
"""
import os
import subprocess
import sys
from pathlib import Path

PODGLAD = os.environ.get("PODGLAD") == "1"
if PODGLAD:
    os.environ["SZKIC"] = "1"
else:
    os.environ.pop("SZKIC", None)
    os.environ["ROZDZIELCZOSC"] = "2160"
os.environ.setdefault("JEZYK", "en")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import random  # noqa: E402

from PIL import Image, ImageDraw, ImageFilter, ImageFont  # noqa: E402

import render as R  # noqa: E402
import ujecia_a as A  # noqa: E402
import ujecia_b as B  # noqa: E402
from scena import I, kam  # noqa: E402
import uklad_jp as K  # noqa: E402
import zestaw_jp as J  # noqa: E402
import papier  # noqa: E402

OUT = HERE / "miniatura"
WARIANT = os.environ.get("WARIANT", "A").upper()
FONT = "/System/Library/Fonts/Supplemental/Baskerville.ttc"

# ujęcie, chwila w ujęciu, kamera (x, y, zoom), tabliczki (tekst, x, y, wysokość liter, obrót — w ułamkach kadru), lalki
# większe tylko na miniaturce (nazwa → (skala, przesunięcie x); Wytyczne 5.1: postacie miniaturki są większe niż w filmie)
# i kolor kubka kozła.
# Reżyser 4.12 (po pierwszej wersji, z oceną z rozmowy): „w A i B powiększ te postacie, bo są za małe na miniaturce,
# szczególnie ta z Mikołajem”; ocena: B najlepsza na start; A — biały kubek zlewa się z białym futrem kozła, a „MULLED
# WINE?!” nie buduje napięcia; C — za dużo tekstu naraz (JOULUPUKKI, = CHRISTMAS GOAT i jeszcze ALCOHOL FREE).
KADRY = {
    "A": dict(klucz="b_prog", t=4.75, kam=(360, 420, 2.45), tab=[("THAT'S NOT SANTA!", 0.70, 0.15, 0.085, -5)],
              skala={"dziewczynka": (1.3, 60), "chłopiec": (1.3, 40)}, kubek=(196, 44, 40)),
    # B: reżyser 4.12: „w miniaturce B chcę Mikołaja na saniach z reniferami!”, „ale te renifery w lewą stronę po lewej!”,
    # „i sanie w lewo” — cały kadr w lustrze (zaprzęg jedzie w lewo, cień z rogami za saniami, po prawej), sanie
    # i renifery większe, renifery ciaśniej przy saniach, bez skrzynki i góry listów (zasłaniały renifery)
    # „jeszcze zrób ten czerwony, żeby się bardziej kontrastował” — bez różowego filtra zachodu, czerwień nasycona,
    # sanie ciemniejsze (strój Mikołaja nie zlewa się z saniami)
    "B": dict(klucz="koniec3", t=6.45, kam=(700, 425, 1.2), lustro=True, tab=[("WAIT… HORNS?!", 0.27, 0.13, 0.08, 5)],
              skala={"Mikołaj w czerwieni": (1.5, 0)}, zaprzeg=(1.2, 1.2), bez=("koperta", "skrzynka"),
              bez_zachodu=True, sanie_ton=(0.58, 0.46, 0.5), czerwien=1.4),
    # C: ocena 4.12 „za dużo tekstu naraz” — jedna tabliczka, garnek bez etykiety ALCOHOL-FREE (tylko na miniaturce)
    # reżyser 4.12: „w C przesuń tego kozła trochę w lewo i niżej, żeby było widać to, co trzyma w ręku” (chochla
    # w uniesionej dłoni chowała się pod tabliczką)
    "C": dict(klucz="b_nazwa", t=1.0, kam=(770, 372, 1.6), tab=[("SANTA = GOAT?!", 0.765, 0.13, 0.09, -5)],
              skala={"kozioł": (1.2, -45, 70)}, kubek=(196, 44, 40), bez_etykiety=True),
}


def kamera_stala(x, y, m):
    def plany(st, t, klucz, *ustawienia, pf=0.8):
        kam(st, t, I[klucz], x, y, m, pf, drift=0.0)
    return plany


def tabliczka(img, txt, fx, fy, fh, rot, etap="calosc"):
    """Papierowa tabliczka na nitce z ciemnymi literami (jak tabliczki filmu), z cieniem; rozmiar względem kadru."""
    W, H = img.size
    size = int(fh * H)
    f = ImageFont.truetype(FONT, size, index=1)  # Baskerville pogrubiona
    tw = f.getlength(txt)
    pw, ph = int(tw + 0.9 * size), int(1.45 * size)
    r = random.Random(txt)
    tab = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(tab)
    brzeg = [(r.uniform(0, 0.012) * pw, r.uniform(0, 0.04) * ph), (pw - r.uniform(0, 0.012) * pw, r.uniform(0, 0.04) * ph),
             (pw - r.uniform(0, 0.012) * pw, ph - r.uniform(0, 0.04) * ph), (r.uniform(0, 0.012) * pw, ph - r.uniform(0, 0.04) * ph)]
    d.polygon(brzeg, fill=(240, 230, 204, 255), outline=(150, 128, 96, 255))
    for _ in range(int(pw * ph / 900)):  # włókna papieru
        x_, y_ = r.uniform(4, pw - 4), r.uniform(4, ph - 4)
        c = r.randint(214, 246)
        d.point((x_, y_), fill=(c, c - 8, c - 30, 255))
    d.text((pw / 2, ph / 2 + 0.04 * size), txt, font=f, fill=(44, 34, 28, 255), anchor="mm")
    tab = tab.rotate(rot, resample=Image.BICUBIC, expand=True)
    cx, cy = int(fx * W), int(fy * H)
    x0, y0 = cx - tab.width // 2, cy - tab.height // 2
    cien = Image.new("RGBA", tab.size, (0, 0, 0, 0))
    cien.paste((10, 8, 6, 120), mask=tab.split()[3])
    cien = cien.filter(ImageFilter.GaussianBlur(size * 0.12))
    if etap in ("nitki", "calosc"):
        d2 = ImageDraw.Draw(img)
        for dx in (-0.3, 0.3):  # dwie nitki z góry kadru (wszystkie nitki pod tabliczkami)
            nx = cx + dx * tab.width
            d2.line([(nx, 0), (nx, cy - 0.42 * tab.height)], fill=(40, 34, 28, 230), width=max(2, int(H / 540)))
    if etap in ("tabliczka", "calosc"):
        img.alpha_composite(cien, (x0 + int(size * 0.12), y0 + int(size * 0.16)))
        img.alpha_composite(tab, (x0, y0))


def zaprzeg(sk_sanie, sk_ren, bez=(), sanie_ton=None):
    """Tylko miniatura B (koniec3, sanie stoją w sx = 560, SY = 650): większe sanie i renifery, renifery ciaśniej przy
    saniach (środki 850 / 975 / 1100 zamiast 830 / 980 / 1130), lejce do przesuniętych obroży; sprite'y z `bez` pominięte."""
    _put, _line = papier.Stage.put, papier.Stage.line
    SX, SY = 560, 650

    def rx_nowe(rx):
        return 850 + 125 * round((rx - 830) / 150)

    def put(self, spr, x, y, p, h=None, **kw):
        nm = getattr(spr, "name", "")
        if nm.startswith(bez):
            return None
        if nm == "sanie-mikolaja" and h:
            h = h * sk_sanie
            if sanie_ton:
                kw["tint"] = sanie_ton
        elif nm.startswith("renifer-") and h:
            n = round((x - 830) / 150)
            x, h, p = rx_nowe(x), h * sk_ren, p + 0.0001 * (3 - n)  # bliższy saniom na wierzchu (głowa nad zadem następnego)
        elif nm == "rekwizyt-kulka" and abs(y - (SY - 110)) < 40 and x > SX + 300:  # para z nozdrzy za przesuniętym reniferem
            n = round((x - 78 - 830 - 20) / 150)
            x = x + (rx_nowe(830 + 150 * n) - (830 + 150 * n)) + 78 * (sk_ren - 1)
            y = SY - (SY - y) * sk_ren
        return _put(self, spr, x, y, p, h=h, **kw)

    def line(self, pts, p, **kw):
        if kw.get("color") == (226, 184, 100) and len(pts) == 4:  # lejce: przód sań → obroże reniferów
            pts = [pts[0]] + [(rx_nowe(x - 42) + 42 * sk_ren, SY - 74 * sk_ren) for x, _ in pts[1:]]
        return _line(self, pts, p, **kw)
    papier.Stage.put, papier.Stage.line = put, line


def nasyc_czerwien(img, moc):
    """Mocniejsza czerwień (strój, sanie): nasycenie barw czerwonych razy `moc`, łagodnie na granicy odcienia."""
    import numpy as np
    a = np.asarray(img.convert("RGB").convert("HSV")).astype(np.float32)
    hh, ss = a[..., 0], a[..., 1]
    odl = np.minimum(hh, 255 - hh)  # odległość od czerwieni na kole barw (0–127)
    waga = np.clip((16 - odl) / 8, 0, 1) * np.clip((ss - 70) / 50, 0, 1)
    a[..., 1] = np.clip(ss * (1 + (moc - 1) * waga), 0, 255)
    a[..., 2] = np.clip(a[..., 2] * (1 + 0.06 * waga), 0, 255)
    out = Image.merge("HSV", [Image.fromarray(a[..., c].astype(np.uint8)) for c in range(3)]).convert("RGB").convert("RGBA")
    if img.mode == "RGBA":
        out.putalpha(img.getchannel("A"))
    return out


def rysuj(w):
    k = KADRY[w]
    klucz, lt, tab = k["klucz"], k["t"], k["tab"]
    A.plany = B.plany = kamera_stala(*k["kam"])
    skala = k.get("skala", {})
    _lalka = K.lalka

    def lalka(st, t, nazwa, key, x, h=300, **kw):  # większe lalki tylko na miniaturce (skala, przesunięcie x[, y])
        s_, dx, *dy = skala.get(nazwa, (1.0, 0))
        if dy:
            kw["y"] = kw.get("y", K.STOPY) + dy[0]
        return _lalka(st, t, nazwa, key, x + dx, h * s_, **kw)
    K.lalka = lalka
    if k.get("kubek"):
        _kubek = J.kubek
        J.kubek = lambda kolor=None: _kubek(kolor=k["kubek"])
    if k.get("zaprzeg") or k.get("bez"):
        zaprzeg(*k.get("zaprzeg", (1.0, 1.0)), bez=k.get("bez", ()), sanie_ton=k.get("sanie_ton"))
    if k.get("bez_etykiety"):
        _garnek = J.garnek
        J.garnek = lambda etykieta=True: _garnek(etykieta=False)
    if k.get("bez_zachodu"):  # bez różowego filtra zachodu słońca (czerwień ginęła w różowym tle)
        B.koniec = lambda st, w_, t, dim=1.0, extra=None: A.koniec(st, w_, t, dim)
    i = R.KOL.index(klucz)
    img = R.frame(R.SCENES[i][0] + lt).convert("RGBA")
    if k.get("lustro"):  # lustro przed tabliczkami (napisy czytelne)
        img = img.transpose(Image.FLIP_LEFT_RIGHT)
    if k.get("czerwien"):
        img = nasyc_czerwien(img, k["czerwien"])
    for etap in ("nitki", "tabliczka"):
        for txt, fx, fy, fh, rot in tab:
            tabliczka(img, txt, fx, fy, fh, rot, etap)
    return img.convert("RGB")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    img = rysuj(WARIANT)
    if PODGLAD:
        img.save(OUT / f"podglad_{WARIANT}.jpg", quality=90)
        print(OUT / f"podglad_{WARIANT}.jpg")
        sys.exit(0)
    p4k = OUT / f"miniatura_{WARIANT}_4k.png"
    img.save(p4k)
    fuji = Path("/Users/krystiangaleczka/Documents/YT/output/pierwszy-cesarz/fujifilm.py")
    subprocess.run([sys.executable, "-I", str(fuji), str(p4k)], check=True, env={**os.environ, "MOC": "0.5", "JASNOSC": "0.07"})
    f4 = OUT / f"miniatura_{WARIANT}_4k_fuji.png"
    mala = Image.open(f4).convert("RGB").resize((1920, 1080), Image.LANCZOS)
    mala.save(OUT / f"miniatura_{WARIANT}_1080p.png", optimize=True)
    q = 92
    while True:
        mala.save(OUT / f"miniatura_{WARIANT}_1080p.jpg", quality=q, subsampling=0, optimize=True)
        if (OUT / f"miniatura_{WARIANT}_1080p.jpg").stat().st_size < 1.9e6 or q < 70:
            break
        q -= 4
    mala.resize((320, 180), Image.LANCZOS).save(OUT / f"miniatura_{WARIANT}_320.png")
    print(OUT / f"miniatura_{WARIANT}_1080p.png")
