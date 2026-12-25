r"""Miks efektów: lista zdarzeń (efekty.py) + przepisy z paczki (paczka.py) → jedna ścieżka dzwiek_en/efekty.m4a.

  python3 -I output/gwiezdne-wojny/miks_efektow.py            — cały film (4 procesy, po akcie)
  python3 -I output/gwiezdne-wojny/miks_efektow.py --probka plik.m4a   — każda kategoria po kolei, do odsłuchu

Zasady (Podręcznik → Dźwięk): tło nowego miejsca wchodzi 0,3 s przed cięciem, zdarzenie pada w chwili z rysunku, pod lektorem efekty schodzą o 5 dB,
w scenach poważnych gra tylko to, co jest na liście. Ujęcie w tym samym miejscu ciągnie to samo tło bez przerwy.
"""
import random
import sys
import zlib
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402
import dane  # noqa: E402
import efekty as E  # noqa: E402
import paczka as Z  # noqa: E402
from lektor import okna_glosu, sciszanie  # noqa: E402

SR = Z.SR
OUT = HERE / "dzwiek_en"
POD_LEKTOREM_DB = -5.0
WZMOCNIENIE_DB = 1.5
POWAGA_DB = -4.0
JCUT = .30
# (opóźnienie odbicia ms, siła odbicia, góra Hz): marmur i hale odbijają długo, pokoje krótko, plener prawie wcale
AKUSTYKA = {
    "maszyna75": (17, .10, 4200), "okladka": (34, .16, 3600), "obsada": (26, .12, 4000), "polka": (62, .22, 2800), "okienko": (55, .22, 3400), "prawa": (105, .38, 3000),
    "brama": (30, .10, 2600), "fox": (38, .15, 3200), "telewizor": (16, .08, 3800), "restauracja": (28, .12, 3600), "sniadanie": (82, .26, 3400), "forteca": (0, 0, 0),
    "ilm93": (20, .10, 3000), "sklep_foto": (14, .08, 3600), "zlomowisko": (0, 0, 0), "pustynia76": (0, 0, 0), "hala_uk": (88, .28, 2800), "szpital": (44, .16, 3400),
    "montaz": (20, .10, 3400), "kabina": (12, .14, 4200), "pokaz15": (40, .10, 2200), "bank": (98, .34, 3000), "kalendarz": (34, .16, 3600), "umowa12": (46, .20, 5200),
    "narada": (36, .16, 3200), "pokoj": (18, .10, 3800), "ilm": (92, .28, 3000), "kino": (34, .12, 2800), "dom_brackett": (18, .09, 3800), "ranczo": (0, 0, 0),
    "cienie": (34, .16, 3600), "widownia": (62, .20, 3200), "wulkan": (46, .16, 3000),
}


def odbicia(x, miejsce):
    ms, sila, hi = AKUSTYKA[miejsce]
    if not sila:
        return x
    y, ogon = np.zeros(len(x) + int(ms * 5.2 * SR / 1000) + 8, np.float32), Z.pasmo(x, 180, hi)
    y[:len(x)] = x
    for k, s in ((1.0, 1.0), (1.73, .55), (2.6, .32), (3.7, .18), (5.1, .09)):
        i = int(ms * k * SR / 1000)
        y[i:i + len(ogon)] += ogon * sila * s
    return y


def dodaj(buf, x, t, pan=0.0):
    i = int(round(t * SR))
    a, z = max(0, i), min(len(buf), i + len(x))
    if z <= a:
        return
    k = (pan + 1) * np.pi / 4
    buf[a:z, 0] += x[a - i:z - i] * np.cos(k) * 1.414
    buf[a:z, 1] += x[a - i:z - i] * np.sin(k) * 1.414


def tla(i):
    """[(początek, koniec, kategoria)] dźwięków ciągłych ujęcia i na osi filmu; reszta listy to pojedyncze zdarzenia."""
    k, (a, b) = render.KOL[i], render.SCENES[i][:2]
    lista = E.zdarzenia(k)
    T = b - a
    ciagle = [(q, kat) for q, kat, _o in lista if kat in Z.T]
    kon = {}
    for j, (q, kat) in enumerate(ciagle):
        z = T
        for q2, kat2 in ciagle[j + 1:]:                       # druga pętla tego samego rodzaju (tło za tłem) kończy pierwszą
            if kat2.startswith("tło") == kat.startswith("tło") and (kat2 == kat or kat.startswith("tło")):
                z = q2
                break
        kon[j] = z
    c = E._cz(k)
    stop = {("dopis", "projektor: terkot"): c.get("stop"), ("premiera_kolejka", "tłum: kolejka"): c.get("odjazd"), ("wielkie", "młotki"): c.get("wybija"),
            ("dinozaury", "klawiatura"): c.get("enter"), ("kina32", "żarówki: bieg"): c.get("gasnie"), ("kurtz_serial", "telewizor: szum"): c.get("gasnie"),
            ("pustynia_deszcz", "sanie"): c.get("staja"), ("d_kokpit", "taczka"): c.get("rura"), ("d_doradca", "huśtawka"): c.get("wtyczka"),
            ("ilm_garstka", "wentylator"): None}
    out = []
    for j, (q, kat) in enumerate(ciagle):
        z = kon[j]
        s = stop.get((k, kat))
        if s and q < s:
            z = min(z, s)
        if kat == "taczka" and k == "lucas_wersja" and j == 0:
            z = min(z, c["ciecie"][0] if isinstance(c["ciecie"], (list, tuple)) else z)
        if kat == "huśtawka" and q > .1:
            z = min(T, q + 1.6)
        out.append((a + q, a + z, kat))
    return out


def akt(nr):
    """Efekty jednego aktu: (początek w próbkach, dźwięk stereo, liczba zdarzeń)."""
    idx = [i for i, u in enumerate(render.UJ) if u[0] == nr]
    a0 = max(0.0, render.SCENES[idx[0]][0] - 1.0)
    z0 = min(render.DUR, render.SCENES[idx[-1]][1] + 1.0)
    buf, P, ile = np.zeros((int(round((z0 - a0) * SR)), 2), np.float32), Z.Paczka(), 0
    ciag = []                                                 # sąsiednie ujęcia z tym samym tłem dostają jedno, nieprzerwane
    for i in idx:
        for a, b, kat in tla(i):
            if ciag and kat.startswith("tło"):
                for x in reversed(ciag):
                    if x[2] == kat and abs(x[1] - a) < .02:
                        x[1] = b
                        break
                else:
                    ciag.append([a, b, kat, i])
            else:
                ciag.append([a, b, kat, i])
    for a, b, kat, i in ciag:
        jest_tlo, m = kat.startswith("tło"), dane.WARIANT[render.KOL[i]][0]
        od = max(0.0, a - JCUT) if jest_tlo and abs(a - render.SCENES[i][0]) < .02 else a
        do = min(render.DUR, b + (.12 if jest_tlo else .05))
        x = P.tlo(kat, do - od, f"{render.KOL[i]}{a:.1f}", Z.KROKI_NA.get(m, "footstep_wood"))
        w, y = min(len(x) // 3, int((.3 if jest_tlo else .04) * SR)), min(len(x) // 3, int((.25 if jest_tlo else .08) * SR))
        x[:w] *= np.linspace(0, 1, w)
        x[-y:] *= np.linspace(1, 0, y)
        if kat == "tłum: kolejka":                            # kolejka rośnie do odjazdu kamery
            x *= np.linspace(.35, 1.0, len(x))
        if kat == "młotki":
            x *= np.linspace(.4, 1.15, len(x))
        dodaj(buf, x, od - a0)
        ile += 1
    for i in idx:
        k, a = render.KOL[i], render.SCENES[i][0]
        m, r = dane.WARIANT[k][0], random.Random(zlib.crc32(k.encode()))
        for j, (q, kat, opis) in enumerate(E.zdarzenia(k)):
            if kat in Z.T or kat.startswith("miecz"):         # miecze mają własną ścieżkę: miecze.py
                continue
            if kat == "cisza":                                # tło schodzi do zera na pół sekundy
                p, d = int((a + q - a0) * SR), int(.5 * SR)
                w = int(.05 * SR)
                buf[p:p + w] *= np.linspace(1, 0, w)[:len(buf[p:p + w]), None]
                buf[p + w:p + d] = 0
                continue
            x = P.zdarzenie(kat, f"{k}{j}", Z.KROKI_NA.get(m, "footstep_wood"))
            if k in dane.POWAGA:
                x = x * 10 ** (POWAGA_DB / 20)
            dodaj(buf, odbicia(x, m), a + q - a0, r.uniform(-.22, .22) if not kat.startswith("pieczątka: w") else 0)
            ile += 1
    return int(round(a0 * SR)), buf, ile, sorted(P.braki)


def main():
    n = int(round(render.DUR * SR))
    if sys.argv[1:2] == ["--probka"]:
        from dzwiek_baza import zapisz_m4a
        P, czesci, spis = Z.Paczka(), [], []
        for kat in E.KATEGORIE:
            if kat.startswith("miecz"):                        # własna ścieżka: miecze.py
                continue
            x = (P.tlo(kat, 2.5, 1) * 3 if kat in Z.T else P.zdarzenie(kat, 1))
            if x is None:
                continue
            spis.append((sum(map(len, czesci)) / SR, kat))
            czesci += [x[:int(3 * SR)], np.zeros(int(.4 * SR), np.float32)]
        y = np.concatenate(czesci)
        zapisz_m4a(np.stack([y, y], 1), Path(sys.argv[2]))
        print("\n".join(f"{t // 60:.0f}:{t % 60:04.1f}  {kat}" for t, kat in spis))
        return 0
    from dzwiek_baza import zapisz_m4a
    buf, ile, braki = np.zeros((n, 2), np.float32), 0, set()
    with ProcessPoolExecutor(max_workers=4) as ex:
        for p, x, i, br in ex.map(akt, sorted({u[0] for u in render.UJ})):
            m = min(len(x), n - p)
            buf[p:p + m] += x[:m]
            ile += i
            braki |= set(br)
    buf *= 10 ** (WZMOCNIENIE_DB / 20)
    buf *= sciszanie(okna_glosu(render.SCENES), n, SR, POD_LEKTOREM_DB, przerwa=1.0, przed=.15, wejscie=.2, wyjscie=.5)[:, None]
    buf = np.tanh(buf / .9) * .9
    import miecze
    from zloz import EFEKTY
    m = miecze.sciezka()                                      # poziom jak w próbce, którą reżyser zatwierdził 25.12.2026, dlatego po ściszaniu i liczony od gotowego miksu
    k = min(len(m), n)
    buf[:k] += m[:k] * miecze.GLOSNOSC / EFEKTY
    a, m = miecze.final()
    a = int(a * SR)
    k = min(len(m), n - a)
    buf[a:a + k] += m[:k] * miecze.GLOSNOSC / EFEKTY
    ko = int(.5 * SR)
    buf[-ko:] *= np.linspace(1, 0, ko)[:, None]
    zapisz_m4a(buf, OUT / "efekty.m4a")
    print(f"efekty: {OUT / 'efekty.m4a'} ({render.DUR:.1f} s, {ile} dźwięków)" + (f"; UWAGA, cisza zamiast głosów: {sorted(braki)}" if braki else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
