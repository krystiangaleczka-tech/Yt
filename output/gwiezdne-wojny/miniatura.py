"""Szkice miniatur do testu A/B (Wytyczne 5; karta filmu, sekcja 3): te same wycinki co w filmie, nic z zewnątrz.

  python3 -B -I miniatura.py 1 plik.jpg   — para 1: przekreślone ONE, krzywo naklejone FOUR („…The Numbers Prove It.”)
  python3 -B -I miniatura.py 3 plik.jpg   — para 3: pieczątka REJECTED na nazwisku autora („…Then It Said No to Lucas.”)

ROZDZIELCZOSC=2160 rysuje wprost w 4K. W kadrze nie ma postaci, statków, logo ani kroju z filmu (wytyczna reżysera).
"""
import os
import sys

os.environ.setdefault("ROZDZIELCZOSC", "720")
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import render  # noqa: E402,F401
from papier import Stage  # noqa: E402
from wspolne import CX, KL, P_LALKI, Image, ImageDraw, blisko, klad, kurtyna, naklejka, odcisk, okladka, pisz, swiatlo, swieci, tusz, uk  # noqa: E402

P5 = P_LALKI - 0.012


@KL.klocek
def _skreslone_m(txt="ONE", w=420, h=176):
    """Naklejka z numerem przekreślonym dwoma grubymi pociągnięciami kredki."""
    im = naklejka(txt, w, h, seed=24, rozmiar=128).copy()
    return KL.warstwa(im, lambda d: [d.line(q, fill=(206, 34, 36, 250), width=22, joint="curve") for q in (
        [(40, 142), (150, 104), (270, 78), (386, 34)], [(44, 40), (160, 82), (280, 108), (384, 146)])])


def _autor(w=700):
    """Nazwisko autora z maszyny do pisania, wprost na okładce."""
    lit = Image.new("RGBA", (w, 330), (0, 0, 0, 0))
    d = ImageDraw.Draw(lit)
    pisz(d, (w / 2, 80), "GEORGE", 128, (250, 232, 190))
    pisz(d, (w / 2, 230), "LUCAS", 176, (250, 232, 190))
    return tusz(lit, 0.2, 7)


def _tlo(st, kol, seed):
    with uk(st, 0).obiekt("kurtyna", "dekoracja", rzad="sciana", p=0.52):
        st.put(KL.spr("tło", kurtyna(kol=kol, seed=seed), rim=0, crop=False, pad=0), CX, 250, 0.52, w=2300, anchor=(0.5, 0.5), shadow=None)


def para1(st):
    _tlo(st, (26, 44, 92), 41)
    swieci(st, 760, 330, 1500, 0.56, alpha=0.42, barwa=(0.72, 0.86, 1.0))
    klad(st, "okładka", okladka(980, 1160, napis="", seed=35), 826, 830, P5, w=790, rodzaj="mebel", rzad="przy_scianie", rot=3.0, blur=0, cien=(-26, 16, 30, 0.6))
    lit = Image.new("RGBA", (760, 170), (0, 0, 0, 0))
    pisz(ImageDraw.Draw(lit), (380, 88), "EPISODE", 150, (250, 232, 190))
    klad(st, "EPISODE", tusz(lit, 0.2, 5), 862, 108, P5 + 0.0004, w=640, anchor=(0.5, 0.5), rot=3.0, rodzaj="znak", cien=None)
    klad(st, "ONE", _skreslone_m("ONE"), 880, 262, P5 + 0.0010, w=440, anchor=(0.5, 0.5), rot=5, cien=(6, 8, 7, 0.45))
    klad(st, "FOUR", naklejka("FOUR", 520, 226, seed=25, rozmiar=186), 858, 474, P5 + 0.0030, w=610, anchor=(0.5, 0.5), rot=-8, cien=(12, 18, 14, 0.55))
    uk(st, 0).lalka("Lucas", "lucas75", 288, 900, y=1010, flip=1.0, lean=6, przod=blisko((548, 560)), tyl=blisko(lambda s: (s["bark_tyl"][0] - 20, s["bark_tyl"][1] + 300), "tyl"), rece=0.0060, mina="strach", wejscie=False, kiwa=-4)
    swieci(st, 330, 330, 900, P_LALKI + 0.02, alpha=0.20, barwa=(1.0, 0.92, 0.74))
    swiatlo(st, render.swiat.stan(0), 0.05, barwa=(1.04, 1.0, 0.95), dim=1.12)


def para3(st):
    _tlo(st, (22, 74, 78), 48)
    swieci(st, 470, 380, 1500, 0.56, alpha=0.40, barwa=(0.80, 1.0, 0.94))
    klad(st, "okładka", okladka(980, 1160, napis="", seed=37), 446, 850, P5, w=770, rodzaj="mebel", rzad="przy_scianie", rot=-3, blur=0, cien=(26, 16, 30, 0.6))
    klad(st, "autor", _autor(), 468, 190, P5 + 0.0004, w=600, anchor=(0.5, 0.5), rot=-3, rodzaj="znak", cien=None)
    for i, (x, y, r, w) in enumerate(((250, 660, 9, 330), (640, 640, -14, 340))):  # odmowy wytwórni: starsze, pod spodem
        klad(st, f"odmowa {i + 1}", odcisk("REJECTED", 360, seed=11 + i, tlo=True), x, y, P5 + 0.0010, w=w, anchor=(0.5, 0.5), rot=r, cien=(3, 5, 5, 0.4), tint=(0.72, 0.68, 0.66))
    klad(st, "odcisk", odcisk("REJECTED", 760, seed=5, tlo=True), 470, 416, P5 + 0.0030, w=760, anchor=(0.5, 0.5), rot=-10, cien=(10, 16, 13, 0.55))
    uk(st, 0).lalka("Lucas", "lucas12", 1030, 900, y=1010, flip=-1.0, lean=-3, przod=blisko((828, 600)), tyl=blisko(lambda s: (s["bark_tyl"][0] + 30, s["bark_tyl"][1] + 290), "tyl"), rece=0.0060, mina="zdziwienie", wejscie=False, kiwa=5)
    swieci(st, 980, 330, 900, P_LALKI + 0.02, alpha=0.20, barwa=(1.0, 0.92, 0.74))
    swiatlo(st, render.swiat.stan(0), 0.05, barwa=(1.04, 1.0, 0.95), dim=1.12)


if __name__ == "__main__":
    ktora, plik = sys.argv[1], sys.argv[2]
    st = Stage(0.05, seed=int(ktora))
    st.T = 1.0
    uk(st, 0.05)
    {"1": para1, "3": para3}[ktora](st)
    st.render().convert("RGB").save(plik, quality=92)
