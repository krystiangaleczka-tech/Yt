"""Miniatury filmu o Brasie (Test & Compare: A, B, C) w papierze filmu, układ pod telefon z KARTY (sekcja 3).

- duże zbliżenie i jedna wyraźna mina na barwnym tle, najwyżej 3 elementy, najwyżej 3 słowa, inne niż w tytule,
- prawy dolny róg pusty (czas filmu), bez logo, ludzika, czerwonej okładki i kształtu gwiazdki przewodnika, twarz zmyślona,
- lalki i rekwizyty z filmu, bez zmiany plików filmu.

  python3 -I miniatura.py        → publikacja/miniatura_{A,B,C}.jpg (2560 × 1440) + miniatury_320.png (próba telefonu)
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402,F401  (ustawia ścieżki miejsc i silnika)
import papier  # noqa: E402
import rzeczy as RZ  # noqa: E402
import uklad_mi as K  # noqa: E402
import zestaw_mi as J  # noqa: E402
from miejsca import wspolne as W  # noqa: E402
from papier import Sprite, Stage  # noqa: E402

KL, SW = RZ.KL, W.SW
OUT = HERE / "publikacja"
P_TLO, P_POST = W.P_SC, W.P_LALKI


def scena(seed):
    st = Stage(1.0, seed=seed)
    st.T = 6.0
    K.uk(st, 3.0)
    SW.kam(st, 3.0, seed, papier.CX, papier.CY, 1.0, pf=P_POST, drift=0.0)
    return st


def promienie(kol, kol2, cx, cy, n=22, seed=5):
    """Arkusz tła: promienie z papieru w dwóch odcieniach, wychodzące zza postaci."""
    w, h = 1500, 860
    parts = [(RZ.R(0, 0, w, h), kol, dict(contrast=0.9))]
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 0.5) / n
        parts.append((RZ.P([(cx, cy), (cx + 1700 * math.cos(a0), cy + 1700 * math.sin(a0)), (cx + 1700 * math.cos(a1), cy + 1700 * math.sin(a1))]), kol2,
                      dict(cien=0.35, contrast=0.9)))
    return KL.sklej(w, h, parts, seed)


def tlo(st, img, ciemno=0.5):
    st.put(Sprite(img, f"mini-tlo-{id(img)}", rim=0, clean=False, crop=False), papier.CX, papier.CY, P_TLO, w=1900, anchor=(0.5, 0.5), shadow=None, blur=0)


def napis(st, txt, x, y, h, rot=0.0, styl="czerwony"):
    SW.tabliczka_akcent(st, txt, x, y, styl=styl, h=h, rot=rot, p=W.P_TEKST, z=0.9)


def ramie(st, key, dlon, kat, h, z=0.5):
    """Samo ramię lalki `key`: dłoń w punkcie `dlon`, przedramię odchylone o `kat` stopni od pionu (wchodzi zza kadru)."""
    f = J.figura(key)
    st.put(f.arm, *dlon, P_POST + 0.012, h=h, anchor=(0.5, J.DLON[1] / J.RAMIE_H), rot=kat, blur=0, shadow=(8, 12, 12, 0.45), z=z)


def pol_opony(w=660, h=250):
    """Leżąca opona i sama jej przednia ściana (od przedniego brzegu otworu w dół): postać tkwi w środku."""
    cala = RZ.opona_lezy(w, h)
    e = h * 0.2
    a = np.asarray(cala.getchannel("A")).copy()
    yy, xx = np.mgrid[0:h, 0:w]
    u = np.clip(1 - ((xx - w / 2) / (w * 0.27)) ** 2, 0, 1)
    a[yy < e * 1.05 + e * 0.5 * np.sqrt(u) * (np.abs(xx - w / 2) < w * 0.27) - (np.abs(xx - w / 2) >= w * 0.27) * h] = 0
    a[(np.abs(xx - w / 2) >= w * 0.27) & (yy < e * 1.05)] = 0
    przod = cala.copy()
    przod.putalpha(Image.fromarray(a))
    return cala, przod


def obrys(d=300, brzeg=16):
    """Gwiazda z kremowym obrysem: odcina się od barwnego tła także w 320 × 180 (Wytyczne 5.6)."""
    im = RZ.gwiazda(d)
    m = Image.new("L", (d + 4 * brzeg, d + 4 * brzeg))
    m.paste(im.getchannel("A"), (2 * brzeg, 2 * brzeg))
    m = m.filter(ImageFilter.MaxFilter(2 * brzeg + 1))
    pod = Image.new("RGBA", m.size, (250, 243, 222, 255))
    pod.putalpha(m)
    pod.alpha_composite(im, (2 * brzeg, 2 * brzeg))
    return pod


def _rzecz(st, img, nazwa, x, y, w=None, h=None, p=P_POST, anchor=(0.5, 0.5), rot=0.0, z=0.0, cien=(8, 12, 12, 0.45), rim=3):
    st.put(Sprite(img, f"mini-{nazwa}", rim=rim, clean=False, crop=False), x, y, p, w=w, h=h, anchor=anchor, rot=rot, z=z, blur=0, shadow=cien)


def miniatura_a():
    """AGAIN?! — kucharz utknął w oponie, a ręka znowu wiesza mu gwiazdę; czapka, ręka i napis to trzy osobne plamy."""
    st = scena(801)
    tlo(st, promienie((168, 92, 26), (196, 116, 36), 520, 420))
    cala, przod = pol_opony()
    x, yo = 520, 596
    _rzecz(st, cala, "opona", x, yo, w=690, p=P_POST - 0.02, z=0.0)
    K.lalka(st, 3.0, "Bras", "bras", x, h=900, y=1096, przod=(x + 214, 380), tyl=(x - 226, 392), mina="strach", kiwa=3, lean=-2)
    _rzecz(st, przod, "opona przód", x, yo, w=690, p=P_POST + 0.02, z=0.1, rim=0)
    # ręka z prawego górnego rogu; między gwiazdą a czapką zostaje pas tła
    ramie(st, "dyrektor", (1010, 196), 52, 680)
    _rzecz(st, obrys(), "gwiazda", 920, 268, w=320, p=P_POST + 0.02, rot=-10, z=0.6)
    napis(st, "AGAIN?!", 214, 104, 142, rot=-6)
    W.poswiata(st, 920, 268, 640, P_POST - 0.03, alpha=0.45)
    return st.render()


def miniatura_b():
    """LET ME OUT! — kucharz tnie nitkę gwiazdy, a nitka prowadzi do wielkiej opony."""
    st = scena(802)
    tlo(st, promienie((24, 66, 74), (34, 84, 92), 900, 420, seed=6))
    _rzecz(st, RZ.opona(420, "stal"), "opona", 960, 372, w=600, p=P_POST - 0.02, rot=8)
    W.poswiata(st, 960, 372, 760, P_POST - 0.03, alpha=0.35)
    K.lalka(st, 3.0, "Bras", "bras", 330, h=860, y=1096, przod=(566, 500), tyl=(160, 640), mina="zlosc", kiwa=-3, lean=4)
    st.line([(720, 290), (650, 420), (612, 490), (556, 560), (505, 560)], P_POST + 0.03, width=7, color=(240, 228, 196), alpha=1.0, z=0.4)
    _rzecz(st, RZ.nozyczki(240, 0.6), "nożyczki", 622, 486, h=250, p=P_POST + 0.03, rot=64, z=0.6)
    _rzecz(st, obrys(), "gwiazda", 492, 632, w=270, p=P_POST + 0.03, rot=12, z=0.5)
    napis(st, "LET ME OUT!", 318, 78, 122, rot=-3)
    return st.render()


def miniatura_c():
    """THE CRITIC — przy nakrytym stoliku siedzi opona, kucharz drży z talerzem."""
    st = scena(803)
    tlo(st, promienie((92, 26, 38), (112, 36, 48), 860, 420, seed=7))
    _rzecz(st, RZ.opona(420, "stal"), "opona", 880, 350, w=440, p=P_POST - 0.02, rot=-6)
    W.poswiata(st, 880, 340, 700, P_POST - 0.03, alpha=0.4)
    _rzecz(st, W.stolik(300, 620)[0], "stolik", 880, 760, w=640, p=P_POST + 0.02, anchor=(0.5, 1.0), z=0.2)
    _rzecz(st, RZ.sztuciec("widelec", 130), "widelec", 716, 470, h=150, p=P_POST + 0.03, rot=-14, z=0.4)
    _rzecz(st, RZ.sztuciec("noz", 130), "nóż", 1050, 470, h=150, p=P_POST + 0.03, rot=14, z=0.4)
    K.lalka(st, 3.0, "Bras", "bras", 290, h=880, y=1080, przod=(560, 540), tyl=(120, 620), mina="strach", kiwa=4, lean=-4)
    _rzecz(st, RZ.talerz(200), "talerz", 590, 512, w=260, p=P_POST + 0.04, z=0.5)
    napis(st, "THE CRITIC", 900, 84, 118, rot=3)
    return st.render()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    papier.Q = 2.0
    rys = [("A", miniatura_a()), ("B", miniatura_b()), ("C", miniatura_c())]
    grid = Image.new("RGB", (3 * 332 - 12, 180), (15, 15, 15))
    for i, (n, im) in enumerate(rys):
        im.save(OUT / f"miniatura_{n}.jpg", quality=93)
        m = im.resize((320, 180), Image.LANCZOS)
        ImageDraw.Draw(m).rounded_rectangle([278, 158, 314, 174], 3, fill=(20, 20, 20))  # tu YouTube kładzie czas filmu
        ImageDraw.Draw(m).text((284, 160), "8:12", fill=(255, 255, 255))
        grid.paste(m, (i * 332, 0))
    grid.save(OUT / "miniatury_320.png")
    print("miniatury:", OUT)


if __name__ == "__main__":
    main()
