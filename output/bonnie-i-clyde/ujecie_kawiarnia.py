"""Ujęcie 24 „kawiarnia” na silniku uklad.py (wzór: ujecie_kuchnia.py, ujęcie 25 zatwierdzone przez reżysera 27.11).
Stara wersja zostaje w ujecia_a.s_kawiarnia (render jej dalej używa, dopóki reżyser nie zatwierdzi tej) — `porownanie`.

Rozpiska: Bonnie w fartuszku trzyma dzbanek za ucho i nalewa kawę do filiżanki na ladzie; klient czyta gazetę trzymaną
w dłoniach i nie podnosi wzroku; Bonnie odstawia dzbanek z hukiem. Gag: na „something exciting” przez kawiarnię toczy
się kula stepowego zielska; Bonnie odprowadza ją wzrokiem.

Bez zmian wobec starej wersji: długość 10,4 s, kamera (z drgnięciem 2,95–3,25 s przy huku), ściana w paski, dwa okna,
lada, tabliczka „SIGH…” (2,4 s, 1,8 s), gazeta „DEPRESSION DEEPENS”, gag z zielskiem od 7,0 s, chwile dźwięków
z efekty.ZDARZENIA["kawiarnia"]: nalewanie 1,45 s (0,85 s), łomot dzbanka 2,95 s, szelest gazety 7,0 s + 0,55 s · n (5×).

Kto gdzie stoi (rzędy, rzut z góry w arkuszu kontroli):
- Bonnie ZA ladą (rząd „lalki”, lada w rzędzie „przod”): kelnerka obsługuje zza lady, lada zasłania ją od pasa w dół —
  jak Bonnie za kuchenką w ujęciu 25.
- Klient PRZED ladą, przy jej końcu (rząd „klienci”, bliżej widza niż lada): stoi po stronie gości, cały widoczny razem
  z gazetą w dłoniach; stoi za końcem lady, a nie przed jej środkiem, więc nie zasłania filiżanki ani nalewania.
- Zielsko toczy się po posadzce przed wszystkimi (rząd „posadzka”).

Położenie rzeczy liczy silnik: filiżanka stoi na blacie (u.na), dzióbek dzbanka stoi nad jej otworem, a z dzióbka
wynika ucho i z ucha cel dłoni (ręka z łokciem); Bonnie staje tam, skąd dłoń sięga ucha (jak scena.stan_przy).
Dzbanek odstawiony stoi na blacie (u.na), gazeta trzyma się głowy klienta, a dłonie jej bliższego brzegu.

  python3 ujecie_kawiarnia.py klip <plik.mp4>       — klip ujęcia (jak render.py klipy, pełna jakość, bez napisów)
  python3 ujecie_kawiarnia.py porownanie <plik.png> — stare i nowe ujęcie w tych samych chwilach
  python3 ujecie_kawiarnia.py kontrola <katalog>    — arkusz kontroli (klatka + rzut z góry), zbliżenia dłoni, raport
  python3 ujecie_kawiarnia.py dowod <katalog>       — dzbanek celowo 20 px od dłoni: kontrola musi to złapać, potem 0 błędów
  python3 ujecie_kawiarnia.py dzwiek <klip.mp4> <wynik.mp4> — próbka: klip + zdarzenia dźwiękowe ujęcia (bez muzyki)
"""
import math
import os
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import scena as SW  # noqa: E402
import uklad as U  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_bc as J  # noqa: E402
from papier import Sprite, back, ease, settle  # noqa: E402
from scena import CX, P, STOPY, bk, kam, kulisy, lerp, pr, rampa, spod  # noqa: E402
from zestaw import ell, poly, rect  # noqa: E402
import ujecia_a as A  # noqa: E402  (A.koniec przez moduł: efekty.py podsłuchuje A.koniec)

KLUCZ = "kawiarnia"

# ---- oś czasu (sekundy od początku ujęcia; te same liczby ma efekty.ZDARZENIA["kawiarnia"]) ----
WEJSCIE_BONNIE = (0.95, 0.45)  # Bonnie wysuwa się zza lady z dzbankiem w dłoni, kiedy lada już stoi (bk 0,45 + 0,7)
PODNOSI = (1.0, 0.3)  # dłoń unosi dzbanek: dzióbek nad filiżanką
PRZECHYLA = (1.2, 0.25)  # przechyla dzbanek dzióbkiem w dół (dzióbek stoi nad filiżanką)
NALEWA = (1.45, 0.85)  # efekty: (1.45, "nalewanie", 0.85) — strumień kawy
PROSTUJE = (2.22, 0.2)
ODSTAWIA = (2.45, 0.5)  # niesie dzbanek nad miejsce na ladzie i wali nim o blat
LOMOT = 2.95  # efekty: (2.95, "lomot", 0.9); kamera drga 2,95–3,25 s
PUSZCZA = 3.2  # dłoń puszcza ucho
OPUSZCZA = (3.2, 0.35)  # ręka wraca w dół, za ladę
ZIELSKO = (7.0, 2.6)  # gag: kula zielska od lewej kulisy do prawej
SZELEST = [7.0 + 0.55 * n for n in range(5)]  # efekty: (7.0 + 0.55 n, "papier", 0.45) — klient strzepuje gazetę
SIGH = (2.4, 1.8)

# ---- miejsca ----
LADA_X, LADA_H = 640, 150  # jak w starej wersji
FU_FILIZANKA = 0.72  # filiżanka klienta przy końcu lady od jego strony
FU_ODSTAW = 0.56  # tu Bonnie odstawia dzbanek (przed sobą, z dala od filiżanki)
FILIZANKA_H, DZBANEK_H = 26, 60
STRUMIEN = 34  # wysokość dzióbka nad otworem filiżanki przy nalewaniu (px kadru)
PRZECHYL = 48  # stopnie (wytyczne 1.28: dzbanek przy nalewaniu przechylony ok. 45°)
BONNIE_H, KLIENT_H = 290, 300
SIEG = 0.8  # Bonnie staje tam, skąd ucho dzbanka przy nalewaniu jest w 80% zasięgu ręki
KLIENT_X = 930  # tuż za końcem lady (lada sięga ok. x 878)
GAZETA_H = 130
PRZED_TWARZA = 40  # bliższy brzeg gazety tyle px przed środkiem głowy: kartka przed twarzą, nie na głowie (1.27)
DZBANEK_OD_DLONI = (0.0, 0.0)  # tylko do dowodu, że kontrola działa (przesunięcie dzbanka od dłoni); zawsze (0, 0)

# ---- punkty arkuszy (piksele arkusza) ----
UCHO = (20, 88)  # środek pionowej części ucha dzbanka (150 × 150)
DZIOBEK = (147, 50)  # koniec dzióbka
OTWOR = (18, 82, 22)  # brzegi otworu filiżanki: u od, u do, v (100 × 70)
CHWYT_GAZETY = ((334, 330), (334, 150))  # bliższy brzeg gazety (360 × 480): dłoń przednia niżej, tylna wyżej


# ---------- rekwizyty ujęcia ----------

def _band(p0, p1, wd):
    return J._band(p0, p1, wd)


@lru_cache(None)
def dzbanek_ark():
    """Dzbanek do kawy z uchem PRZYKLEJONYM do korpusu (w zestaw_bc.REKWIZYTY["dzbanek"] ucho wisi 17 px obok korpusu, więc
    dłoń na uchu nie trzyma dzbanka); dzióbek z boku korpusu, pokrywka z gałką."""
    czarny, metal = (44, 38, 34), (196, 196, 202)
    parts = [(_band((56, 58), (20, 60), 11), czarny), (_band((20, 56), (20, 118), 11), czarny), (_band((20, 114), (46, 122), 11), czarny),
             (poly([(52, 44), (108, 44), (122, 140), (38, 140)]), metal, dict(kind="gladki", contrast=0.6)),
             (poly([(112, 84), (144, 46), (150, 52), (120, 102)]), metal, dict(kind="gladki", contrast=0.6)),
             (rect(36, 134, 124, 146), (150, 150, 156)), (ell(80, 44, 31, 8), (170, 170, 176)), (ell(80, 33, 8, 7), czarny)]
    img = Z0.stack(150, 150, parts, seed=377)
    return U.Ark(Sprite(img, "rek-dzbanek-kawy", rim=2, clean=False), img)


@lru_cache(None)
def filizanka_ark():
    """Filiżanka na spodku (zamiast kubka): otwór u góry, w który trafia strumień."""
    bial = (246, 244, 236)
    parts = [(ell(50, 64, 46, 6), (232, 228, 216)), (_band((78, 28), (93, 32), 6), bial), (_band((93, 31), (88, 47), 6), bial),
             (_band((89, 46), (74, 49), 6), bial), (poly([(18, 22), (82, 22), (77, 46), (66, 58), (34, 58), (23, 46)]), bial, dict(kind="gladki")),
             (rect(21, 30, 79, 34), (170, 64, 54)), (ell(50, 22, 32, 4), (214, 206, 190))]
    img = Z0.stack(100, 70, parts, seed=378)
    return U.Ark(Sprite(img, "rek-filizanka", rim=2, clean=False), img)


@lru_cache(None)
def kawa_w_filizance():
    """Ciemna tafla kawy w otworze filiżanki (ten sam arkusz 100 × 70, bez przycinania): pojawia się, gdy kawa leci."""
    img = Z0.stack(100, 70, [(ell(50, 22, 29, 3.2), (78, 46, 26))], seed=379)
    return Sprite(img, "kawa-w-filizance", rim=0, clean=False, crop=False)


@lru_cache(None)
def gazeta_ark():
    """Gazeta ze starej wersji (te same piksele: J.gazeta("DEPRESSION DEEPENS", 5, 360, 480))."""
    tytul = J.TYTULY_GAZET[5 % len(J.TYTULY_GAZET)]
    return U.Ark(J.gazeta("DEPRESSION DEEPENS", 5, 360, 480), J._gazeta_img(360, 480, "DEPRESSION DEEPENS", tytul, 5, True))


# ---------- dekoracja ----------

RZEDY = dict(U.RZEDY_WNETRZA, klienci=P.lalki + 0.04, posadzka=P.lalki + 0.05)


def dekoracja(u, w, t):
    """Jak scena.wnetrze(sciana="paski", okna=(260, 1020), meble=(lada,)), tylko rzędami: lada przed Bonnie."""
    st = u.st
    u.put("ściana", J.sciana("paski"), CX, 720, P.miasto, w=2200, anchor=(0.5, 1.0), shadow=None)
    with u.obiekt("pas pod ścianą", "dekoracja", p=P.miasto - 0.002):
        spod(st)
    noc = w.noc > 0.5
    for n, x in enumerate((260, 1020)):
        with u.obiekt(f"okno {n + 1}", "dekoracja", p=P.miasto + 0.01):
            J.hang(st, J.okno(noc), x, 150, P.miasto + 0.01, bk(w, 0.2 + 0.1 * n), t, 120 + n, h=300, drop=500, sway=0.3, strings=(0.1, 0.9))
    with u.obiekt("podłoga", "dekoracja", p=P.droga):
        Z0.rise(st, J.podloga((130, 96, 66)), CX, 820, P.droga, bk(w, 0.3), t, 128, w=2200, wob=0.0, lift=220, anchor=(0.5, 1.0))
    u.mebel("lada", "lada", LADA_X, LADA_H, "przod", k=bk(w, 0.45), seed=130, wob=0.1)  # z plecami: szparki nie prześwitują
    with u.obiekt("rampa", "dekoracja", p=P.rampa):
        rampa(st, bk(w, 0.6, 0.6))
    with u.obiekt("kulisy", "dekoracja", p=0.95):
        kulisy(st, t, w, dol=False)


# ---------- dzbanek: gdzie jest w każdej chwili ----------

def _ucho_z_dziobka(T, rot, k):
    """Ucho dzbanka, gdy dzióbek jest w punkcie T, a dzbanek przechylony o rot (rot dodatni: dzióbek w dół)."""
    dx, dy = SW._off((DZIOBEK[0] - UCHO[0]) * k, (DZIOBEK[1] - UCHO[1]) * k, rot)
    return T[0] - dx, T[1] - dy


def _ucho_z_dna(B, rot, k, ark):
    dx, dy = SW._off((ark.srodek - UCHO[0]) * k, (ark.dol - UCHO[1]) * k, rot)
    return B[0] - dx, B[1] - dy


def _przechyl(t):
    return PRZECHYL * ease(pr(t, *PRZECHYLA)) * (1 - ease(pr(t, *PROSTUJE))) + 1.5 * math.sin(t * 13) * (NALEWA[0] < t < PROSTUJE[0])


def _lomot_rot(t):
    """Dzbanek uderzony o blat chwieje się i osiada (wytyczne 1.12: po uderzeniu krótki, gasnący dygot)."""
    return -5.0 * settle((t - LOMOT) / 0.35, 2, 3) if t >= LOMOT else 0.0


def dzbanek_na_blacie(u, t):
    """Dzbanek stoi na blacie; po łomocie kołysze się na krawędzi dna (obrót wokół narożnika, który dotyka blatu —
    obrót wokół środka dna wbijał narożnik w blat). Zwraca (x, y, punkt arkusza w (x, y), obrót) i położenie (Geo)."""
    ark = dzbanek_ark()
    k = DZBANEK_H / ark.hs
    B = u.powierzchnia("lada", "blat", FU_ODSTAW)
    r = _lomot_rot(t)
    uc = ark.srodek if abs(r) < 1e-6 else (38 if r < 0 else 122)  # narożniki podstawy (rect 36..124)
    x = B[0] + (uc - ark.srodek) * k
    return (x, B[1], (uc, ark.dol), r), U.Geo(x, B[1], k, (uc, ark.dol), r, 1.0, u.obiekty["lada"]["p"] + 0.002)


def dzbanek_plan(u, t):
    """Stan dzbanka: ("dlon", ucho — cel dłoni, rot) albo ("blat", ucho, rot). Liczone z filiżanki i blatu."""
    ark = dzbanek_ark()
    k = DZBANEK_H / ark.hs
    fil = u.obiekty["filiżanka"]["geo"]
    otwor = ((fil(OTWOR[0], OTWOR[2])[0] + fil(OTWOR[1], OTWOR[2])[0]) / 2, fil(0, OTWOR[2])[1])
    T = (otwor[0], otwor[1] - STRUMIEN)  # dzióbek nad środkiem otworu
    rot = _przechyl(t)
    nad_filizanka = _ucho_z_dziobka(T, rot, k)
    if t >= LOMOT:
        _, geo = dzbanek_na_blacie(u, t)
        return "blat", geo(*UCHO), _lomot_rot(t), T
    if t < ODSTAWIA[0]:
        return "dlon", nad_filizanka, rot, T
    # odstawianie: najpierw w górę i w bok nad miejsce na blacie, potem w dół coraz szybciej — dno na blacie dokładnie w LOMOT
    B1 = u.powierzchnia("lada", "blat", FU_ODSTAW)
    start = _ucho_z_dziobka(T, 0.0, k)
    nad = _ucho_z_dna((B1[0], B1[1] - 34), 0.0, k, ark)
    cel = _ucho_z_dna(B1, 0.0, k, ark)
    k1 = ease(pr(t, ODSTAWIA[0], 0.28))
    k2 = pr(t, ODSTAWIA[0] + 0.28, ODSTAWIA[1] - 0.28) ** 2.2  # spada przyspieszając (1.12)
    x = lerp(start[0], nad[0], k1)
    y = lerp(start[1], nad[1], k1) + (cel[1] - nad[1]) * k2
    return "dlon", (x, y), 0.0, T


def stan_bonnie_x(u):
    """Bonnie staje tam, skąd ucho dzbanka przy nalewaniu leży w SIEG zasięgu ręki (scena.stan_przy dla ręki z łokciem)."""
    f = J.figura("bonnie_kelnerka")
    sc = BONNIE_H / f.wys
    L = (U.LOKIEC_V - J.RAMIE_ZAWIAS[1]) * sc + (J.DLON[1] - U.LOKIEC_V) * sc
    _, G, _, _ = dzbanek_plan(u, NALEWA[0] + 0.3)
    bark_y = STOPY + (f.bark["przod"][1] - f.stopa) * sc
    dy = G[1] - bark_y
    dx = math.sqrt(max(0.0, (SIEG * L) ** 2 - dy * dy))
    return G[0] - dx - (f.bark["przod"][0] - f.cw / 2) * sc


# ---------- aktorzy ----------

def bonnie(u, t, bx):
    ark = dzbanek_ark()
    k = DZBANEK_H / ark.hs
    gdzie, G, rot, T = dzbanek_plan(u, t)
    zz = ZIELSKO
    zx_bonnie = (bx + 120) / 1540  # kiedy zielsko mija Bonnie (postęp toczenia)
    patrzy_w_lewo = ease(pr(t, zz[0] + 0.12, 0.3)) * (1 - ease(pr(t, zz[0] + zz[1] * zx_bonnie - 0.1, 0.3)))
    flip = lerp(1.0, -1.0, patrzy_w_lewo)  # odprowadza zielsko wzrokiem: najpierw w lewo, skąd się toczy, potem w prawo
    lean = 3.0 * (pr(t, zz[0], 0.3) * (1 - pr(t, zz[0] + zz[1], 0.4)))  # pochyla się nad ladą, patrzy w dół na posadzkę
    kw_ = SW.wejscie(*WEJSCIE_BONNIE)

    def cel(s):
        spocz = U.Uklad.dlon_z_kata(s, 22.0)  # dzbanek nisko przed sobą, za ladą
        if t < PODNOSI[0]:
            return 22.0
        if gdzie == "dlon":
            kk = ease(pr(t, *PODNOSI))
            return lerp(spocz[0], G[0], kk), lerp(spocz[1], G[1], kk)
        if t < PUSZCZA:
            return G
        dol = U.Uklad.dlon_z_kata(s, 0.0)
        kk = ease(pr(t, *OPUSZCZA))
        return lerp(G[0], dol[0], kk), lerp(G[1], dol[1], kk)
    s = u.lalka("Bonnie", "bonnie_kelnerka", bx, BONNIE_H, flip=flip, lean=lean, przod=cel, tyl=0.0, lokiec=("dol", "dol"),
                wejscie=False, k=kw_)
    ma_dzbanek = s is not None and (gdzie == "dlon" or t < PUSZCZA)
    if gdzie == "dlon" and s is not None:
        hx, hy = s["przod"]["dlon"]
        rot_d = rot if t >= PODNOSI[0] else 0.0
        geo = u.rzecz("dzbanek", ark, hx + DZBANEK_OD_DLONI[0], hy + DZBANEK_OD_DLONI[1], s["p"], UCHO, DZBANEK_H, rot=rot_d,
                      z=0.08, z_lalka=True)
        u.dotyka("dzbanek", (hx, hy, s["p"]), "Bonnie: dłoń trzyma dzbanek za ucho (wycinek ucha pod dłonią)", 3.0)
        u.relacje.append(("dzbanek", "Bonnie", "w dłoni"))
    elif gdzie == "dlon":  # Bonnie jeszcze za rampą: dzbanek w jej dłoni, też niewidoczny
        geo = None
    else:
        (x, y, kotw, r), _ = dzbanek_na_blacie(u, t)
        pd = u.obiekty["lada"]["p"] + 0.002
        geo = u.rzecz("dzbanek", ark, x, y, pd, kotw, DZBANEK_H, rot=r)
        u.relacje.append(("dzbanek", "lada", "na blacie"))
        u.na_powierzchni("dzbanek", (x, y, pd), "dzbanek stoi na: lada (po łomocie kołysze się na krawędzi dna)")
        if ma_dzbanek:
            hx, hy = s["przod"]["dlon"]
            u.dotyka("dzbanek", (hx, hy, s["p"]), "Bonnie: dłoń trzyma dzbanek za ucho (wycinek ucha pod dłonią)", 3.0)
    if s is not None and kw_ >= 1:
        u.punkt("Bonnie", (*s["punkt"](152, 128), s["p"]), "Bonnie: głowa widoczna")
        blat = u.powierzchnia("lada", "blat", 0.5)
        u.w_naczyniu("Bonnie", (0, 0, blat[1] + 3, u.obiekty["lada"]["p"]), "Bonnie: od pasa w dół za ladą")
        u.widac("dzbanek", 0.9, "dzbanek: widać ≥ 90% (zasłania go tylko dłoń Bonnie)", oprocz=("Bonnie",))
        if ma_dzbanek:
            u.punkt("Bonnie", (*s["przod"]["dlon"], s["p"]), "Bonnie: dłoń na uchu widoczna", r=6, ile=0.15)
    return s, geo, T


def strumien(u, t, dz, T):
    """Strumień kawy z końca dzióbka do otworu filiżanki: spada w dół (lekki łuk od dzióbka), kończy się za przednią
    ścianką filiżanki. Rośnie od dzióbka przez 0,06 s i odrywa się od niego na końcu."""
    a, d = NALEWA
    if not (a <= t < a + d):
        return
    fil = u.obiekty["filiżanka"]
    geo_f = fil["geo"]
    x0, y_brz = geo_f(OTWOR[0], OTWOR[2])
    x1 = geo_f(OTWOR[1], OTWOR[2])[0]
    pf = fil["p"]
    ps = pf - 0.0005  # za przednią ścianką filiżanki, przed ladą
    tip = dz(*DZIOBEK)
    dol = (lerp(x0, x1, 0.5), y_brz + 5)  # 5 px pod brzegiem: koniec schowany w filiżance
    glowa = pr(t, a, 0.06)  # czoło strumienia leci w dół
    ogon = pr(t, a + d - 0.08, 0.08)  # na końcu strumień odrywa się od dzióbka
    pts = []
    for i in range(13):
        q = lerp(ogon, glowa, i / 12)
        x = lerp(tip[0], dol[0], q) + 2.0 * math.sin(q * math.pi) * (1 - q)  # łuk wypływu z dzióbka
        y = lerp(tip[1], dol[1], q)
        pts.append((x + 0.6 * math.sin(t * 40 + i), y))
    with u.obiekt("strumień kawy", "rzecz", p=ps):
        u.st.line(pts, ps, width=3.2, color=(92, 56, 30), alpha=0.95)
    u.relacje.append(("strumień kawy", "filiżanka", "do filiżanki"))
    u.w_naczyniu("strumień kawy", (x0, x1, y_brz, pf), "strumień: nic nie wystaje spod brzegu filiżanki")
    if glowa >= 1 and ogon <= 0:
        u.dotyka("strumień kawy", (*tip, u.obiekty["dzbanek"]["p"]), "strumień zaczyna się w dzióbku", 3.0)
        u.dotyka("dzbanek", (*tip, u.obiekty["dzbanek"]["p"]), "dzióbek jest tam, skąd leci kawa (wycinek dzióbka)", 3.0)
        u.trafia("strumień kawy", (x0, x1, y_brz, pf), "strumień trafia do otworu filiżanki", glebokosc=10)
        wewn = (x0 + 3 <= tip[0] <= x1 - 3)
        u.wiezy.append(("dzióbek nad otworem filiżanki", wewn, f"{tip[0] - x0:.0f}/{x1 - tip[0]:.0f} px od brzegów"))


def filizanka(u, t):
    rot = 3.0 * settle((t - LOMOT) / 0.3, 2, 3) if t >= LOMOT else 0.0  # podskakuje na spodku przy łomocie
    geo = u.na("filiżanka", filizanka_ark(), "lada", "blat", FU_FILIZANKA, FILIZANKA_H, rot=rot)
    u.obiekty["filiżanka"]["geo"] = geo
    pelna = pr(t, NALEWA[0] + 0.1, 0.4)
    if pelna > 0:
        with u.obiekt("filiżanka"):
            k = FILIZANKA_H / filizanka_ark().hs
            x, y = geo(50, 22)
            u.st.put(kawa_w_filizance(), x, y, u.obiekty["filiżanka"]["p"] + 0.0002, h=70 * k, anchor=(0.5, 22 / 70), rot=rot,
                     alpha=pelna, shadow=None)
    if SW.wejscie(0.9, 0.4) >= 1:  # rekwizyt pojawia się po zbudowaniu dekoracji (render.po_budowie, wytyczne 1.27)
        u.widac("filiżanka", 0.95, "filiżanka: widać ≥ 95%")
    return geo


def gazeta_poza(t, kk):
    """Gazeta przed twarzą klienta, obok głowy (wytyczne 1.27): bliższy brzeg przy nosie; przy szeleście strzepnięcie."""
    flip = -1.0
    yy = STOPY + (1 - back(kk, 1.2)) * KLIENT_H * 1.1
    gx, gy = SW.punkt("przechodzien2", KLIENT_X, KLIENT_H, 152, 122, y=yy, flip=flip)
    szarp = sum(settle((t - s0) / 0.3, 2, 3) for s0 in SZELEST if t >= s0)
    szer = GAZETA_H * 360 / 480
    cx, cy = gx + flip * (0.5 * szer + PRZED_TWARZA), gy + 35 - 4 * szarp
    return cx, cy, 2.5 * szarp


def klient(u, t):
    """Klient przed ladą, przy jej końcu: czyta gazetę trzymaną w obu dłoniach i nie podnosi wzroku."""
    ark = gazeta_ark()
    seed = sum(map(ord, "przechodzien2"))
    kk = SW.wejscie(1.0 + 0.08 * (seed % 5))
    if kk <= 0:
        return None
    cx, cy, rot = gazeta_poza(t, kk)
    p = u.p("klienci")
    srodek = (ark.x0 + ark.ws / 2, ark.y0 + ark.hs / 2)
    geo = u.rzecz("gazeta", ark, cx, cy, p, srodek, GAZETA_H, rot=rot, z=-0.06, z_lalka=True)  # za obiema dłońmi (dłoń leży NA kartce)
    chwyt_p, chwyt_t = geo(*CHWYT_GAZETY[0]), geo(*CHWYT_GAZETY[1])
    s = u.lalka("klient", "przechodzien2", KLIENT_X, KLIENT_H, rzad="klienci", flip=-1.0, wejscie=False, k=kk,
                przod=chwyt_p, tyl=chwyt_t,  # dłonie na gazecie także wtedy, gdy klient wysuwa się zza rampy
                lokiec=("dol", "dol"))
    u.relacje.append(("gazeta", "klient", "w dłoniach"))
    if s is not None:  # dłoń pod dolną krawędzią kadru (klient się wysuwa): kontrola ją pomija i to liczy
        u.dotyka("gazeta", (*s["przod"]["dlon"], p), "klient: dłoń przednia trzyma gazetę (brzeg kartki pod dłonią)", 3.0)
        u.dotyka("gazeta", (*s["tyl"]["dlon"], p), "klient: dłoń tylna trzyma gazetę (brzeg kartki pod dłonią)", 3.0)
    if s is not None and kk >= 1:
        u.widac("gazeta", 0.9, "gazeta: widać ≥ 90% (zasłaniają ją tylko dłonie i twarz klienta)", oprocz=("klient", "rampa"))
        u.widac("klient", 0.93, "klient: widać ≥ 93% (oprócz rampy i przetaczającego się zielska)", oprocz=("rampa", "zielsko"))
        u.punkt("klient", (*s["punkt"](152, 128), p), "klient: głowa widoczna")
    return s


def zielsko(u, t):
    """Kula stepowego zielska toczy się po posadzce od lewej kulisy do prawej, podskakując; kąt obrotu = droga ÷ promień
    (wytyczne 1.12); w podskoku leci po paraboli, punkt styku na posadzce."""
    tz = pr(t, *ZIELSKO)
    if not (0 < tz < 1):
        return
    ark = U.ark_rek("zielsko")
    h = 86
    k = h / ark.hs
    r = 78 * k  # promień kuli w kadrze (elipsa 80 × 76 na arkuszu 170 × 170)
    x = lerp(-120, 1420, tz)
    faza = (t - ZIELSKO[0]) / 0.42  # podskok co 0,42 s
    hop = 46 * 4 * (faza % 1) * (1 - faza % 1) * (0.85 + 0.15 * math.sin(faza * 2.1))
    rot = math.degrees((x + 120) / r)
    p = u.p("posadzka")
    y = STOPY - hop
    srodek = (ark.srodek, ark.y0 + ark.hs / 2)
    with u.obiekt("zielsko", "rzecz", p=p):
        u.st.put(ark.spr, x, y - r, p, h=h, anchor=ark.ulamek(*srodek), rot=rot)
    # dno kuli: na posadzce w chwili styku, w podskoku dokładnie o wysokość podskoku nad nią; gdy posadzka albo kula
    # jest za krawędzią kadru, kontrola pomija klatkę (i liczy pominięte)
    if 0 < tz < 1:
        u.na_powierzchni("zielsko", (x, STOPY - hop, p), "zielsko: dno na posadzce albo tyle nad nią, ile podskok", 3.0)
    u.wiezy.append(("zielsko: obrót = droga ÷ promień (toczenie bez poślizgu)", abs(rot - math.degrees((x + 120) / r)) < 1e-6,
                    f"{rot:.0f}°"))
    if 80 < x < 1200:
        u.widac("zielsko", 0.6, "zielsko: widać ≥ 60% (dół chowa rampa)", oprocz=("rampa",))


# ---------- ujęcie ----------

def s_kawiarnia(st, w, t, T):
    """Bonnie za ladą nalewa kawę z dzbanka trzymanego za ucho do filiżanki klienta, odstawia dzbanek z hukiem; klient
    przed ladą czyta gazetę; gag: kula zielska (ulepszony silnik: rzędy, przyczepianie, ręka z łokciem, kontrola)."""
    hk = 2.95 < t < 3.25
    kam(st, t, 15, 640, 390, 1.15, 0.8, shake=3.0 * hk)
    u = U.Uklad(st, t, RZEDY)
    dekoracja(u, w, t)
    filizanka(u, t)
    bx = stan_bonnie_x(u)
    s, dz, Tdz = bonnie(u, t, bx)
    if s is not None and dz is not None:
        strumien(u, t, dz, Tdz)
    klient(u, t)
    zielsko(u, t)
    A.tab(w, t, "SIGH…", bx, 230, *SIGH)
    A.koniec(st, w, t)


# ---------- uruchamianie: klip, porównanie, kontrola ----------

def _render():
    os.environ.setdefault("NAPISY", "0")
    import render as R
    return R


def podmien(R):
    i = SW.I[KLUCZ]
    stara = R.FNS[i]
    R.FNS[i] = s_kawiarnia
    return i, stara


CHWILE = (1.2, 1.45, 1.8, 2.2, 2.6, 2.85, 2.95, 3.3, 4.5, 7.35, 7.9, 8.6, 10.2)


def porownanie(out):
    R = _render()
    i = SW.I[KLUCZ]
    a, b = R.SCENES[i][:2]
    chwile = (1.3, 1.8, 2.6, 2.95, 3.3, 7.6, 8.4, 10.2)
    R.FNS[i] = A.s_kawiarnia
    stare = [R.frame(a + c) for c in chwile]
    podmien(R)
    nowe = [R.frame(a + c) for c in chwile]
    tw, th = 640, 360
    f = ImageFont.truetype(U.FONT, 22)
    arkusz = Image.new("RGB", (tw * 2, (th + 4) * len(chwile) + 40), (20, 18, 16))
    d = ImageDraw.Draw(arkusz)
    d.text((tw / 2, 20), "STARE (ujecia_a.s_kawiarnia)", font=f, fill=(255, 220, 120), anchor="mm")
    d.text((tw * 1.5, 20), "NOWE (uklad.py)", font=f, fill=(140, 230, 140), anchor="mm")
    for r, c in enumerate(chwile):
        for col, im in enumerate((stare[r], nowe[r])):
            arkusz.paste(im.resize((tw, th), Image.LANCZOS), (col * tw, 40 + r * (th + 4)))
        d.text((8, 44 + r * (th + 4)), f"{c:.2f} s", font=f, fill=(255, 255, 0))
    arkusz.save(out)
    return out


def sprawdz_klatki(R, krok=1, klatki=None):
    """Kontrola klatek ujęcia (wszystkich co `krok` albo podanych chwil): raport uklad.zlicz, liczba klatek."""
    i = SW.I[KLUCZ]
    a, b = R.SCENES[i][:2]
    n = math.ceil((b - a) * R.FPS - 1e-9)
    chwile = klatki if klatki is not None else [fr / R.FPS for fr in range(0, n, krok)]
    rap = {}
    for c in chwile:
        st, _ = R.uloz(a + c)
        U.zlicz(rap, st, U.kontrola(st)[0], c)
    return rap, len(chwile)


def kontrola(katalog, krok=1):
    """Arkusz kontroli: w wybranych chwilach klatka + rzut z góry + wynik kontroli; zbliżenia dłoni z rzeczą i strumienia;
    raport ze wszystkich klatek renderu."""
    R = _render()
    i, _ = podmien(R)
    a, b = R.SCENES[i][:2]
    kat = Path(katalog)
    kat.mkdir(parents=True, exist_ok=True)
    f = ImageFont.truetype(U.FONT, 15)
    wiersze = []
    for c in CHWILE:
        st, _ = R.uloz(a + c)
        img = st.render()
        wyn, idb, pelne, kod, widac = U.kontrola(st)
        plan = U.rzut(st, pelne, widac, wyn)
        wiersz = Image.new("RGB", (1280, 360 + 18 * ((len(wyn) + 1) // 2) + 12), (250, 247, 240))
        wiersz.paste(img.resize((640, 360), Image.LANCZOS), (0, 0))
        wiersz.paste(plan, (640, 0))
        d = ImageDraw.Draw(wiersz)
        d.text((8, 6), f"{c:.2f} s", font=ImageFont.truetype(U.FONT, 22), fill=(255, 255, 0))
        for n, (opis, ok, wart) in enumerate(wyn):
            x = 8 + 636 * (n % 2)
            y = 366 + 18 * (n // 2)
            d.text((x, y), f"{'OK ' if ok else 'BŁĄD '} {opis} — {wart}", font=f, fill=(20, 100, 40) if ok else (200, 40, 40))
        wiersze.append(wiersz)
    ark = Image.new("RGB", (1280, sum(w_.height for w_ in wiersze)), (250, 247, 240))
    y = 0
    for w_ in wiersze:
        ark.paste(w_, (0, y))
        y += w_.height
    ark.save(kat / "kontrola_kawiarnia.png")
    # zbliżenia: dłonie z rzeczą (240 px wokół dłoni, wytyczne 1.27) i otwór filiżanki przy nalewaniu
    zb_ = []
    for c in (1.3, 1.5, 1.9, 2.3, 2.7, 2.95, 3.1, 7.0, 8.1):
        st, _ = R.uloz(a + c)
        img = st.render()
        q = img.width / 1280
        for nazwa, (x, y_, p) in st.uklad.dlonie.items():
            sx, sy = U._ekran(st, x, y_, p)
            zb_.append((c, nazwa, img.crop((int(sx - 120 * q), int(sy - 120 * q), int(sx + 120 * q), int(sy + 120 * q))).resize((240, 240))))
        if "filiżanka" in st.uklad.obiekty and 1.4 < c < 2.4:
            geo = st.uklad.obiekty["filiżanka"]["geo"]
            sx, sy = U._ekran(st, *geo(50, 22), st.uklad.obiekty["filiżanka"]["p"])
            zb_.append((c, "filiżanka", img.crop((int(sx - 60 * q), int(sy - 80 * q), int(sx + 60 * q), int(sy + 40 * q))).resize((240, 240))))
    cols = 6
    rows = math.ceil(len(zb_) / cols)
    zb = Image.new("RGB", (240 * cols, 262 * rows), (20, 18, 16))
    d = ImageDraw.Draw(zb)
    for n, (c, nazwa, im) in enumerate(zb_):
        x, y = 240 * (n % cols), 262 * (n // cols)
        zb.paste(im, (x, y + 22))
        d.text((x + 6, y + 3), f"{nazwa} · {c:.2f} s", font=f, fill=(255, 230, 140))
    zb.save(kat / "zblizenia_kawiarnia.png")
    rap, n = sprawdz_klatki(R, krok)
    tekst, bledy = U.raport_md(rap, f"Kontrola ujęcia 24 „kawiarnia” (uklad.py) — {n} klatek (co {krok}.)")
    (kat / "raport_kawiarnia.md").write_text(tekst)
    print(f"klatek {n}, kontroli {len(rap)}, błędów {bledy}")
    return kat


def dowod(katalog):
    """Dowód, że kontrola działa (wytyczne 1.32): dzbanek celowo przesunięty o 20 px od dłoni musi dać błąd „dłoń trzyma
    dzbanek”; po cofnięciu przesunięcia — 0 błędów. Klatki: cała droga dzbanka w dłoni (1,3–3,15 s)."""
    global DZBANEK_OD_DLONI
    R = _render()
    i, _ = podmien(R)
    a, _ = R.SCENES[i][:2]
    kat = Path(katalog)
    kat.mkdir(parents=True, exist_ok=True)
    chwile = [1.3 + n / R.FPS for n in range(int((3.15 - 1.3) * R.FPS))]
    out = []
    for dx in (20.0, 0.0):
        DZBANEK_OD_DLONI = (dx, 0.0)
        rap, n = sprawdz_klatki(R, klatki=chwile)
        tekst, bledy = U.raport_md(rap, f"Dzbanek przesunięty o {dx:.0f} px od dłoni — {n} klatek")
        out.append(tekst)
        print(f"przesunięcie {dx:.0f} px: błędów {bledy}")
        if dx:
            st, _ = R.uloz(a + 1.8)
            img = st.render()
            sx, sy = U._ekran(st, *st.uklad.dlonie["Bonnie"])
            q = img.width / 1280
            img.crop((int(sx - 140 * q), int(sy - 100 * q), int(sx + 140 * q), int(sy + 100 * q))).save(kat / "dowod_przesuniety.png")
    DZBANEK_OD_DLONI = (0.0, 0.0)
    (kat / "dowod_kawiarnia.md").write_text("\n\n".join(out))
    return kat


def klip(out):
    R = _render()
    i, _ = podmien(R)
    return R._klip((i, Path(out)))


def dzwiek(klip_mp4, out_mp4):
    """Próbka zgrania obrazu z dźwiękiem: zdarzenia ręczne ujęcia z efekty.py (ZDARZENIA z gagami, budowa dekoracji)
    nałożone na klip. Bez muzyki, kroków lalek i tła — te liczy efekty.py dla całego filmu."""
    import subprocess
    import efekty as E
    R = _render()
    i = SW.I[KLUCZ]
    a, b = R.SCENES[i][:2]
    sec = b - a
    n = E.N(sec)
    fx = np.zeros(n)
    evs = list(E.ZDARZENIA.get(KLUCZ, []))
    if KLUCZ in R.BUDUJ:
        evs += [(dd, "whoosh", 0.3) for dd in (0.0, 0.25, 0.45, 0.65, 0.9)] + [(dd, "knock", 0.25) for dd in (0.75, 1.05, 1.4, 1.7)]
    for at, kind, gg in evs:
        s = E.DLUGIE[kind](min(gg, sec - at)) if kind in E.DLUGIE else E.KROTKIE[kind]() * gg
        j = E.N(at)
        fx[j:j + len(s)] += s[:n - j]
    wav = Path(out_mp4).with_suffix(".wav")
    E.zapisz(wav, fx)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(klip_mp4), "-i", str(wav), "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "160k", str(out_mp4)], check=True)
    wav.unlink()
    return out_mp4, evs


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "porownanie"
    arg = sys.argv[2] if len(sys.argv) > 2 else None
    if cmd == "klip":
        print(klip(arg or HERE / "kawiarnia_uklad.mp4"))
    elif cmd == "porownanie":
        print(porownanie(arg or HERE / "porownanie_kawiarnia.png"))
    elif cmd == "kontrola":
        print(kontrola(arg or HERE / "kontrola_kawiarnia"))
    elif cmd == "dowod":
        print(dowod(arg or HERE / "kontrola_kawiarnia"))
    elif cmd == "dzwiek":
        print(dzwiek(arg, sys.argv[3]))
