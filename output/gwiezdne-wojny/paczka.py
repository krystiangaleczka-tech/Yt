r"""Paczka dźwięków: kategoria z efekty.KATEGORIE → warstwy prawdziwych plików z lokalnej paczki.

Źródła (spis i licencje: docs/filmy/gwiezdne-wojny/LICENCJE_DZWIEKU.md):
  W  — efekty Kenney.nl (CC0): uderzenia, papier, drzwi, przełączniki, kroki
  M  — pojedyncza nuta instrumentu albo odgłosu z banku FluidR3_GM (MIT): fale, oklaski, telefon, szkło, kotły
  D  — uderzenie z zestawu perkusyjnego tego banku (MIT): metronom, dzwonek, guiro, kastaniety, cuica
  G  — głosy ludzi z modelu mowy, nagrane do „Bonnie and Clyde” i „Syna słońca” (bez głosu reżysera)
Kod niczego nie syntetyzuje (reżyser 10.12.2026), tylko składa i ustawia głośność. Każdy przepis ma docelową głośność w dB, więc klawisz
jest zawsze ciszej niż pieczątka, bez względu na to, jak głośny był plik.
"""
import os
import random
import re
import shutil
import subprocess
import zlib
from pathlib import Path

import numpy as np

from partytura import Partytura

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
GLOWNE = REPO.parents[2]                      # główny katalog repo, kiedy film leży w worktree
CACHE = HERE / "build/sfx_cache"
SR = 44100


def _katalog():
    for p in (os.environ.get("DOCOS_DZWIEK_PACZKA"), REPO / "pilot/assets/dzwiek_paczka", GLOWNE / "pilot/assets/dzwiek_paczka"):
        if p and Path(p).exists():
            return Path(p)
    raise SystemExit("Brak paczki dźwięków w pilot/assets/dzwiek_paczka.")


# ---------- warstwy ----------

def W(grupa, g=1.0, t=0.0, p=1.0, dl=None, lp=None, hp=None):
    return ("W", grupa, g, t, p, dl, lp, hp)


def M(prog, nuta, g=1.0, t=0.0, dl=1.0, p=1.0, lp=None, hp=None, bank=0):
    return ("M", (bank, prog, nuta, dl), g, t, p, None, lp, hp)


def D(nuta, g=1.0, t=0.0, p=1.0, dl=None, lp=None, hp=None, zestaw=0):
    return ("D", (zestaw, nuta), g, t, p, dl, lp, hp)


def G(rodzaj, g=1.0, t=0.0, p=1.0, dl=None, lp=None, hp=None):
    return ("G", rodzaj, g, t, p, dl, lp, hp)


def R(warstwa, ile, odstep, zanik=0.0, wys=0.0, luz=0.15):
    """Seria: ta sama warstwa `ile` razy co `odstep` s; każda następna ciszej o `zanik` i wyżej o `wys`."""
    return ("R", warstwa, ile, odstep, zanik, wys, luz)


# ---------- przepisy zdarzeń: kategoria → (głośność dB, warstwy) ----------

KLAWISZ = [W("switch", .8, p=.82), D(33, .5, p=1.1), W("impact_metal_light", .45, p=1.7, dl=.07, hp=900), W("impact_wood_light", .4, p=1.3, dl=.08)]
P = {
    # maszyna do pisania i papier
    "maszyna: klawisz": (-27, KLAWISZ),
    "maszyna: klawisz mocno": (-22, KLAWISZ + [W("impact_wood_medium", .8, p=.95, dl=.16), W("impact_metal_medium", .3, p=1.5, dl=.1)]),
    "maszyna: powrót wózka": (-26, [R(W("tick", .7, p=.9), 14, .032, luz=.05), W("draw_knife", .35, p=1.2, dl=.45), W("metal_latch", .8, .46, p=1.1), D(34, .8, .5)]),
    "maszyna: wkręcanie kartki": (-30, [R(W("tick", .8, p=.75), 16, .11, luz=.25), R(W("cloth", .3, p=1.2, dl=.2, hp=700), 4, .42)]),
    "maszyna: kartka z wałka": (-24, [W("book_flip", 1, p=1.25), R(W("tick", .5, p=1.3), 8, .018), W("cloth", .5, p=1.3, hp=700)]),
    "papier: strona": (-29, [W("book_flip", 1, p=1.1, dl=.35)]),
    "papier: gruba karta": (-25, [W("book_open", .9, p=.95), W("book_place", .7, .05), W("creak", .12, p=1.4, dl=.3)]),
    "papier: odklejanie": (-25, [W("cloth_belt", .8, p=1.4), W("scratch", .25, p=.8, dl=.25, lp=5000), W("book_flip", .6, .1, p=1.4)]),
    "papier: przyklejenie": (-25, [W("impact_soft_medium", .9, p=1.2, dl=.16), W("book_place", .7, p=1.2)]),
    "papier: zwinięcie": (-26, [W("book_flip", 1, p=1.45), W("cloth", .6, .03, p=1.2, hp=500), W("drop_leather", .35, .08, p=1.3)]),
    "papier: spada": (-32, [W("cloth", .8, p=1.35, hp=600), W("book_flip", .5, .12, p=1.3, dl=.25)]),
    "papier: szurnięcie": (-28, [W("cloth", 1, p=.95, hp=500), W("handle_small_leather", .4, p=1.1)]),
    "papier: sunie po stole": (-26, [W("cloth", 1, p=.75, hp=350), W("draw_knife", .2, p=.7, lp=3000), W("book_place", .5, .28)]),
    "papier: furkot": (-29, [R(W("book_flip", .8, p=1.3, dl=.22), 9, .085, zanik=.05, luz=.4)]),
    "papier: wachlarz": (-28, [R(W("book_flip", .7, p=1.5, dl=.12), 15, .034, zanik=.02, luz=.3)]),
    "papier: złożenie": (-24, [W("book_close", 1, p=.85), W("cloth", .6, p=.9), W("impact_soft_heavy", .5, .04, p=1.0, dl=.2)]),
    "papier: wydech": (-25, [M(122, 58, .5, dl=1.1, lp=1800), R(W("cloth", .8, p=.8), 7, .12, wys=-.05), W("impact_soft_heavy", .6, .85, p=.7)]),
    "papier: rozdarcie": (-22, [R(W("cloth_belt", .7, p=1.5, dl=.12), 7, .045, wys=.04), W("book_flip", .8, .3, p=.9), W("cloth", .8, .05, p=1.6)]),
    "łokcie na papier": (-24, [W("impact_soft_heavy", 1, p=1.1, dl=.2), W("impact_soft_heavy", .8, .06, p=1.2, dl=.2), W("book_place", .5, .02)]),
    "pięść w papier": (-22, [W("impact_punch_medium", 1, p=.9), W("impact_wood_heavy", .6, .01, dl=.2), W("book_place", .5)]),
    "blok: rozwija się": (-27, [R(W("cloth", .8, p=1.1), 6, .11, wys=.04), R(W("book_flip", .5, p=.9, dl=.2), 6, .11)]),
    "sterta: na chodnik": (-22, [W("impact_soft_heavy", 1, p=.7), W("impact_plank_medium", .6, p=.8, dl=.25), W("book_place", .6, .04)]),
    "skrobanie": (-31, [R(W("scratch", .6, p=1.4, dl=.12, hp=900, lp=7000), 5, .13, luz=.35), R(W("cloth", .3, p=1.7, dl=.08, hp=1500), 5, .13)]),
    "ołówek": (-32, [R(W("cloth", .7, p=1.7, dl=.11, hp=1400), 4, .12, luz=.4), W("tick", .3, p=.7)]),
    "ołówek: słowo": (-30, [R(W("cloth", .7, p=1.8, dl=.1, hp=1500), 11, .19, luz=.5), R(W("tick", .35, p=.6, lp=3000), 11, .19, luz=.5)]),
    "plaster": (-29, [W("cloth_belt", .8, p=1.7, dl=.3), W("impact_soft_medium", .5, .35, p=1.5, dl=.1)]),
    "pilnik": (-29, [R(W("draw_knife", .6, p=.8, dl=.22, lp=4500), 3, .3), R(W("cloth", .5, p=1.4, dl=.2, hp=900), 3, .3)]),
    "piła": (-26, [R(W("draw_knife", .7, p=.7, dl=.2, lp=5000), 2, .22), R(D(74, .5, p=.8), 2, .22), W("cloth", .4, p=1.2)]),
    "klej: mlaśnięcie": (-28, [W("drop", 1, p=.7), W("drop_leather", .7, p=1.2, dl=.15), W("pluck", .3, p=.7, lp=2500)]),
    "atrament": (-34, [W("drop", 1, p=.55), W("drop", .5, .2, p=.8, lp=2500)]),
    "poduszka z tuszem": (-30, [W("impact_soft_medium", 1, p=1.0, dl=.14), W("drop_leather", .6, .02, p=.9)]),
    # pieczątki
    "pieczątka": (-20, [W("impact_wood_heavy", 1, p=1.1, dl=.22), W("impact_punch_medium", .8, p=.95, dl=.2), W("book_place", .5, .015)]),
    "pieczątka: wielka": (-15, [W("impact_plank_medium", 1, p=.55), W("impact_punch_heavy", 1, p=.65), D(36, .7), M(116, 36, .8, dl=1.2), W("impact_wood_heavy", .6, .02, p=.7)]),
    "pieczątka: filc": (-26, [W("impact_soft_heavy", 1, p=.95, dl=.2), W("cloth", .3, p=.9)]),
    "datownik": (-24, [W("metal_latch", .8, p=1.2), W("impact_wood_medium", .8, .03, p=1.2, dl=.14)]),
    "datownik: muśnięcie": (-32, [W("metal_click", 1, p=1.2), W("cloth", .4, .02, p=1.6, dl=.1)]),
    # metal, drewno, drobiazgi
    "metal: spinacz": (-31, [W("metal_click", 1, p=1.6), W("tick", .5, .03, p=1.4)]),
    "metal: sprężynka": (-27, [M(120, 76, .2, dl=.4), W("pluck", 1, p=1.3), R(W("pluck", .5, p=1.6), 4, .07, zanik=.2, wys=.06)]),
    "metal: gwóźdź": (-27, [W("impact_metal_light", 1, p=1.7), R(W("impact_metal_light", .6, .1, p=2.0, dl=.12), 4, .11, zanik=.25)]),
    "metal: dźwięk na marmurze": (-25, [W("impact_tin_medium", 1, p=1.3), R(W("impact_metal_light", .6, .12, p=1.5, dl=.15), 6, .13, zanik=.14, wys=.03)]),
    "metal: rura": (-22, [W("impact_metal_heavy", 1, p=1.1), W("impact_metal_medium", .6, .16, p=.9), W("impact_tin_medium", .4, .3)]),
    "ramka: na gwóźdź": (-28, [W("impact_wood_light", 1, p=1.1, dl=.12), W("metal_click", .5, .04, p=1.2)]),
    "ramka: skrzypnięcie": (-33, [W("creak", .9, p=1.5, dl=.22), W("impact_wood_light", .3, .1, p=1.4, dl=.08)]),
    "nitka: szelest": (-36, [W("cloth", 1, p=1.9, dl=.2, hp=1800)]),
    "nitka: struna": (-29, [M(45, 79, .7, dl=.4), M(120, 70, .35, dl=.3), M(40, 91, .12, dl=.8)]),
    "tablica odlotów: klapka": (-29, [W("switch", .8, p=1.1), W("book_flip", .4, p=1.9, dl=.08), W("impact_wood_light", .3, p=1.7, dl=.05)]),
    "tablica odlotów: staje": (-22, [W("impact_wood_medium", 1, p=.95, dl=.2), W("switch", .8, p=.7), W("metal_latch", .5, .02, p=.8)]),
    "porcelana: sunie": (-32, [R(W("impact_plate_light", .5, p=1.6, dl=.1), 5, .075, luz=.4), W("cloth", .5, p=.8, hp=500)]),
    "porcelana: staje": (-29, [W("impact_plate_light", 1, p=1.4), W("impact_glass_light", .3, .07, p=1.5)]),
    "talerz": (-27, [W("impact_plate_medium", 1, p=1.1), R(W("impact_metal_light", .35, .1, p=1.9, dl=.1), 3, .09)]),
    "szklanki: brzęk": (-24, [R(W("impact_glass_light", .8, p=1.2), 9, .045, zanik=.07, luz=.5)]),
    "tkanina: szarpnięcie": (-25, [W("cloth", 1, p=.85), W("cloth_belt", .5, .04, p=1.1)]),
    "tkanina: owija": (-31, [W("cloth", 1, p=.75, lp=5000), W("handle_small_leather", .3, .1)]),
    "płótno: osiada": (-36, [W("cloth", 1, p=.6, lp=2600)]),
    "worek": (-25, [W("impact_soft_heavy", 1, p=.85), W("cloth", .7, p=.8)]),
    "kosz: wiklina": (-29, [W("creak", .4, p=1.7, dl=.15), W("impact_wood_light", .6, .03, p=1.5, dl=.1), W("cloth", .6)]),
    "kosz: harmonijka": (-24, [W("cloth", .8, p=.8), R(W("pluck", .5, p=.8), 3, .09, wys=.12), W("impact_soft_medium", .8, .2)]),
    "kapelusz: filc": (-31, [W("impact_soft_medium", 1, p=.95, dl=.16, lp=3500), W("cloth", .4, p=1.0)]),
    "kurtyna": (-22, [W("cloth", 1, p=.5), W("cloth", .8, .12, p=.55), W("cloth", .7, .26, p=.6), R(W("impact_metal_light", .18, p=1.6, dl=.1), 7, .06), W("impact_soft_heavy", .5, .45, p=.6)]),
    "włącznik": (-27, [W("switch", 1, p=.8), W("metal_click", .5, .01, p=.8)]),
    "tektura: zderzenie": (-24, [W("impact_plank_medium", .9, p=1.3, dl=.16), W("impact_soft_heavy", .7, p=1.2), R(W("book_place", .5, .02), 3, .05)]),
    "tektura: szarpanina": (-27, [R(W("cloth_belt", .8, p=1.0), 4, .27, luz=.4), R(W("creak", .3, p=1.4, dl=.2), 3, .4)]),
    "tektura: klepnięcie": (-28, [W("impact_soft_medium", 1, p=1.25, dl=.14), W("impact_plank_medium", .3, p=1.7, dl=.08)]),
    "tektura: na szkle": (-27, [W("impact_glass_medium", .35, p=.8, lp=5000), W("book_place", 1), W("cloth", .5, p=1.0)]),
    "tektura: na marmur": (-27, [W("impact_plank_medium", .8, p=1.3, dl=.14), W("book_place", .7)]),
    "tektura: spada na deski": (-22, [W("impact_plank_medium", 1, p=.85), W("impact_wood_heavy", .7, .04, dl=.2), W("book_place", .5, .1)]),
    "tablica: kołysze się": (-30, [R(W("impact_wood_light", .9, p=1.0, dl=.12), 4, .27, zanik=.22), W("creak", .3, p=1.2, dl=.4)]),
    "tablica: upadek": (-17, [W("impact_plank_medium", 1, p=.7), W("impact_plank_medium", 1, .42, p=.5), W("impact_punch_heavy", .8, .42, p=.7), W("impact_wood_heavy", .7, .44, p=.7)]),
    "drzwi: domknięcie": (-23, [W("door_close", 1, p=.75), W("impact_wood_heavy", .6, .05, p=.7, lp=2500)]),
    "drzwi: trzask": (-17, [W("door_close", 1, p=.65), W("impact_plank_medium", 1, .02, p=.6), W("impact_wood_heavy", .8, .02, p=.6), W("metal_latch", .5, .09, p=.7)]),
    "drewno: wyrwanie": (-18, [W("chop", 1, p=.65), R(W("impact_wood_medium", .8, p=.9), 4, .07, zanik=.15), W("creak", .7, p=.7, dl=.5), W("impact_plank_medium", .8, .18, p=.6)]),
    "drewno na szkle": (-26, [W("impact_wood_medium", 1, p=.9, dl=.16), W("impact_glass_light", .3, p=.7)]),
    "krzesło": (-27, [W("creak", 1, p=.9, dl=.35), W("impact_wood_light", .5, .3, p=.8)]),
    "szpilka": (-31, [W("tick", 1, p=1.2), W("impact_wood_light", .5, p=1.8, dl=.05)]),
    "teczka: otwarcie": (-31, [W("book_open", 1, p=1.15), W("creak", .15, p=1.8, dl=.2)]),
    "mól": (-37, [R(W("cloth", .8, p=2.0, dl=.05, hp=1500), 14, .045, luz=.4)]),
    "liczydło": (-26, [W("impact_wood_light", 1, p=1.5, dl=.09), D(75, .6)]),
    "gilotynka": (-23, [W("knife_slice", .8), W("metal_latch", .8, .08, p=.9), W("chop", .5, .1, p=1.2)]),
    "sklejarka": (-26, [W("metal_latch", .8, p=1.1), W("impact_soft_medium", .7, .05, p=1.3, dl=.12)]),
    "nożyczki": (-27, [W("knife_slice", .7, p=1.5, dl=.14), W("metal_click", .7, .1, p=1.4)]),
    "szpula": (-26, [R(W("impact_tin_medium", .6, p=1.0, dl=.14), 6, .13, zanik=.12), W("draw_knife", .25, p=.6, lp=2500)]),
    "bloczek": (-31, [W("creak", .7, p=1.6, dl=.35), R(W("tick", .5, p=.8), 6, .09)]),
    "sznur": (-29, [W("cloth_belt", .8, p=.9), R(W("tick", .4, p=.7), 7, .035), W("impact_soft_medium", .4, .27, p=1.3, dl=.1)]),
    "sznur: chlaśnięcie": (-27, [W("belt_handle", .8, p=1.1), W("impact_soft_medium", .6, .05, p=1.2, dl=.12)]),
    "sznur: szelest w trawie": (-33, [R(W("footstep_grass", .7, p=1.3), 6, .2, luz=.4), W("cloth", .5, p=.8)]),
    "banknot": (-32, [W("book_flip", 1, p=1.7, dl=.2), W("cloth", .4, .06, p=1.8, hp=1200)]),
    "skrzynka na listy": (-26, [W("creak", .6, p=1.6, dl=.2), W("impact_tin_medium", .9, .12, p=1.1, dl=.25)]),
    "słuchawka": (-28, [W("metal_click", .8, p=.9), W("impact_wood_light", .6, .03, p=1.1, dl=.1), M(80, 69, .10, .22, dl=.5, lp=3000, bank=8)]),
    "kłódka": (-27, [W("metal_latch", 1, p=1.3), R(W("impact_metal_light", .4, .06, p=1.8, dl=.1), 3, .08, zanik=.2)]),
    "klucze na szkle": (-26, [R(W("handle_coins", .7, p=1.3, dl=.15), 2, .08), W("impact_glass_light", .5, p=1.1), R(W("impact_metal_light", .4, p=2.0, dl=.08), 4, .04)]),
    "szuflada": (-23, [W("draw_knife", .3, p=.5, lp=2500), R(W("tick", .4, p=.6), 7, .04), W("impact_wood_heavy", 1, .28, p=.9, dl=.22), W("metal_latch", .6, .29)]),
    "łańcuszek": (-28, [R(W("handle_coins", .5, p=1.7, dl=.09), 7, .06, luz=.4), W("impact_metal_light", .4, .42, p=1.6, dl=.1)]),
    "waga": (-34, [W("creak", 1, p=1.7, dl=.2)]),
    "sejf: koło": (-21, [R(W("metal_latch", .7, p=.7), 7, .1, luz=.08), W("impact_metal_heavy", 1, .75, p=.6), D(36, .4, .75)]),
    "koło sterowe": (-28, [R(W("impact_wood_light", .8, p=1.1, dl=.08), 11, .062, luz=.1), W("creak", .5, p=1.0, dl=.5)]),
    "zegar: sekundnik": (-31, [W("tick", .8, p=.6), D(33, .6, p=.8)]),
    "projektor: staje": (-27, [R(W("switch", .7, p=.9), 9, .07, zanik=.1, wys=-.05), W("metal_latch", .6, .72, p=.8)]),
    "żarówki: gasną": (-25, [R(W("switch", 1, p=.8), 9, .055, wys=-.03)]),
    "żarówki: zapala się": (-25, [W("switch", 1, p=.75), W("metal_click", .4, p=.8), M(98, 88, .12, .02, dl=.6)]),
    "latarka: klik": (-27, [W("switch", 1, p=1.15), W("mouseclick", .3)]),
    "świetlówka": (-31, [R(W("glass", .4, p=1.5, dl=.08), 2, .16), W("switch", .8, p=.9), M(81, 47, .12, .3, dl=.9, lp=700)]),
    # szkło, lód
    "szkło: filtr": (-26, [W("impact_metal_light", .7, p=1.4, dl=.2), W("impact_glass_light", .7, .02, p=1.2)]),
    "szkło: klosz": (-28, [M(92, 81, .4, dl=.9), W("impact_glass_light", .7, p=1.0), W("glass", .3)]),
    "szkło: nuta": (-31, [M(92, 79, 1, dl=1.6)]),
    "szkło: pęka": (-18, [W("impact_glass_heavy", 1, p=1.1), W("impact_plate_heavy", .5, p=1.3), W("chop", .4, p=1.5)]),
    "szkło: rysa biegnie": (-25, [R(W("impact_glass_light", .7, p=1.6, dl=.09), 13, .05, zanik=.04, wys=.03, luz=.5)]),
    "szkło: okruchy": (-29, [R(W("impact_glass_light", .7, p=2.0, dl=.12), 6, .09, zanik=.1, luz=.6)]),
    "lód: szron": (-32, [R(W("impact_glass_light", .5, p=2.2, dl=.05), 18, .06, luz=.6), M(98, 96, .06, dl=1.0)]),
    "lód: zamarza": (-20, [W("impact_glass_heavy", .9, p=.7), W("impact_mining", .8, p=.8), W("chop", .5, p=.9)]),
    "lód: rozbicie": (-18, [W("impact_glass_heavy", 1, p=.9), W("impact_mining", .6), R(W("impact_glass_light", .6, .08, p=1.6, dl=.12), 10, .06, zanik=.07, luz=.6)]),
    # ruch, kamera, powietrze
    "ruch: kroki": (-28, [R(W("KROK", 1, p=1.0, dl=.2), 3, .33, zanik=.1, luz=.1)]),
    "ruch: skok": (-26, [W("impact_soft_heavy", 1, p=1.0, dl=.2), W("creak", .3, .02, p=1.5, dl=.18), W("pluck", .15, .02, p=.7, lp=1500)]),
    "ruch: poślizg": (-24, [R(W("footstep_grass", .8, p=.8), 8, .07), W("cloth", .6, p=.6), W("impact_soft_heavy", .9, .62, p=.7)]),
    "upadek na podłogę": (-21, [W("impact_soft_heavy", 1, p=.7), W("impact_punch_medium", .5, p=.7), W("impact_soft_heavy", .9, .1, p=.8)]),
    "kamera: świst": (-31, [M(119, 60, .6, dl=.38, p=2.2, hp=300), W("cloth", .6, p=.8, dl=.3)]),
    "kurz: puf": (-31, [M(121, 55, .5, dl=.4, lp=1500), W("cloth", .7, p=.6, lp=2200)]),
    "dmuchnięcie": (-29, [M(121, 64, 1, dl=.45, hp=300, lp=5000), W("cloth", .3, p=1.2, hp=700)]),
    "rękaw po szkle": (-31, [W("cloth", 1, p=1.0, hp=500), D(78, .10, p=1.3, lp=3500)]),
    "wiatr: zmiana": (-34, [M(122, 58, 1, dl=1.6, lp=1500, hp=180)]),
    "okno: uchyla się": (-29, [W("creak", .7, p=.8, dl=.5), W("metal_latch", .6, p=.8), M(122, 60, .5, .1, dl=1.6, lp=1700)]),
    "olbrzym: garnitur": (-25, [W("cloth", 1, p=.4), W("cloth", .8, .25, p=.45), W("impact_soft_heavy", .7, .5, p=.45), D(35, .3, .5)]),
    "parasol": (-25, [W("cloth", .9, p=.75), W("metal_latch", .5, .1, p=1.2), W("impact_soft_medium", .8, .12, p=.9)]),
    "taśma: szelest": (-31, [R(W("cloth", .6, p=1.7, dl=.1, hp=1200), 14, .07, luz=.5), R(W("tick", .25, p=1.5), 14, .07, luz=.4)]),
    # rzeczy z duszą
    "rakieta: syk": (-28, [M(119, 64, .5, dl=.8, p=1.6, hp=700), M(126, 72, .5, dl=.7, p=1.6, hp=2500), W("cloth", .4, p=1.5, hp=900)]),
    "rakieta: spalone": (-35, [R(W("tick", .5, p=2.0, hp=2500), 11, .06, luz=.7), M(126, 70, .3, dl=.6, p=1.8, hp=4000)]),
    "telewizor: przełączenie": (-24, [W("switch", 1, p=.65), W("metal_click", .5, p=.7), M(126, 70, .3, .03, dl=.3, p=1.8, hp=1500)]),
    "telewizor: gaśnie": (-27, [W("switch", 1, p=.6), M(98, 91, .15, .03, dl=.5), W("glass", .2, .02)]),
    "guma: klinuje się": (-23, [D(79, .8, p=.8), D(78, .7, .22, p=.9), D(79, .8, .45, p=1.0), W("impact_soft_heavy", .7, p=.7), W("creak", .4, .1, p=1.6)]),
    "guma: siada": (-28, [M(122, 64, .8, dl=.8, hp=400, lp=4000), D(79, .3, .1, p=.6)]),
    "brama: łańcuch": (-23, [R(W("handle_coins", .6, p=.8, dl=.16), 8, .16, luz=.2), R(W("impact_metal_medium", .5, p=.7, dl=.2), 5, .27), W("creak", .4, p=.6)]),
    "pudło: trzęsie się": (-26, [R(W("impact_wood_light", .6, p=1.2, dl=.1), 9, .1, luz=.5), R(W("impact_metal_light", .5, p=1.5, dl=.1), 7, .13, luz=.5), W("cloth", .4)]),
    "pudło: ciężkie": (-20, [W("impact_wood_heavy", 1, p=.7), W("impact_plank_medium", .7, p=.7), W("creak", .5, .08, p=.7, dl=.5), W("impact_metal_medium", .3, .02, p=.7)]),
    "pudło: pokrywa": (-26, [W("cloth", .6), W("impact_plank_medium", .8, .15, p=1.1), W("impact_tin_medium", .2, .15, p=.7)]),
    "flesz": (-20, [W("impact_glass_light", .8, p=1.7, dl=.15), W("switch", .8, p=1.1), M(126, 76, .4, dl=.18, p=2.0, hp=2500)]),
    "flesz: ładowanie": (-34, [M(80, 88, .5, dl=1.2, bank=8), M(98, 96, .3, .3, dl=.9)]),
    "budzik": (-24, [R(D(34, .8, p=.9, dl=.08), 22, .045, luz=.02), R(W("impact_bell_heavy", .35, p=2.0, dl=.09), 11, .09, luz=.02)]),
    "napój: pryska": (-27, [G("gasp", .6, p=1.0, dl=.25), M(126, 76, .5, .06, dl=.3, p=2.0, hp=2500), R(W("drop", .5, .1, p=1.5), 4, .06)]),
    "maszyna licząca": (-26, [R(W("switch", .8, p=.85), 4, .08), W("metal_latch", .9, .36, p=.8), R(W("tick", .5, .4), 6, .03)]),
    "łyżka: płatki": (-30, [W("impact_plate_light", .5, p=1.7, dl=.1), R(W("footstep_snow", .7, .12, p=1.8, dl=.07), 3, .1)]),
    "chrupnięcie": (-29, [R(W("footstep_snow", 1, p=1.7, dl=.08), 3, .07, zanik=.2)]),
    "omlet: plask": (-25, [W("impact_soft_medium", 1, p=.85, dl=.2), W("drop", .5, p=.55)]),
    "widelec": (-31, [W("impact_metal_light", .7, p=1.9, dl=.12), W("impact_plate_light", .7, .05, p=1.5)]),
    "roleta": (-24, [W("cloth_belt", .8, p=.8), R(W("tick", .6, p=.8), 9, .02), W("impact_wood_medium", .9, .17, p=1.0, dl=.16)]),
    "roleta: sznurek": (-30, [W("cloth_belt", .7, p=1.4, dl=.2), W("metal_click", .5, p=1.1)]),
    "roleta: zacina się": (-25, [W("impact_wood_light", 1, p=.8, dl=.12), W("creak", .7, .02, p=1.3, dl=.25)]),
    "roleta: rozwija się": (-25, [W("cloth", .9, p=.7), R(W("tick", .5, p=.7), 12, .035), W("impact_wood_medium", .8, .43, p=1.1, dl=.16)]),
    "koła: po szynie": (-29, [R(W("impact_metal_light", .5, p=.7, dl=.12, lp=1800), 6, .17, luz=.08), W("draw_knife", .25, p=.5, dl=.9, lp=2000)]),
    "tablice: szyna": (-26, [W("draw_knife", .3, p=.5, dl=1.0, lp=1800), R(W("impact_wood_light", .6, p=.8, dl=.1), 6, .14, luz=.1), W("impact_plank_medium", .8, .85, p=.8, dl=.2)]),
    "koń: kopyta": (-26, [R(D(85, 1, p=.55), 3, .11, luz=.05), R(D(85, .9, .44, p=.55), 3, .11, luz=.05), R(D(85, .8, .88, p=.55), 3, .11, luz=.05)]),
    "dzwonek: ton": (-26, [M(9, 84, 1, dl=.8), W("impact_bell_heavy", .1, p=1.6)]),
    "dach: trzask": (-15, [W("chop", 1, p=.5), W("impact_plank_medium", 1, p=.55), W("impact_wood_heavy", .9, .03, p=.6), R(W("impact_wood_medium", .6, .18, p=1.0), 7, .09, zanik=.1, luz=.6), D(36, .5)]),
    "klawiatura: enter": (-24, [W("impact_wood_light", .8, p=1.0, dl=.1), W("switch", 1, p=.75)]),
    "ekran: buczenie": (-30, [M(81, 40, .8, dl=1.2, lp=600), M(119, 60, .3, dl=1.2, lp=2500)]),
    "tłum: wdech": (-27, [G("gasp", .8), G("gasp", .7, .05, p=.92), G("gasp", .7, .09, p=1.1), G("gasp", .6, .03, p=1.18), G("gasp", .6, .12, p=.86)]),
    "śmiech: ekipa": (-27, [G("smiech", .9), G("smiech", .8, .22, p=.94), G("smiech", .7, .45, p=1.06)]),
    "oklaski": (-28, [R(D(39, .7, p=.95), 7, .24, luz=.25), R(D(39, .6, .09, p=1.1, zestaw=8), 7, .25, luz=.3), R(D(39, .6, .16, p=.85, zestaw=40), 6, .27, luz=.3)]),
    "głos: ziuum": (-29, [G("ziuum", 1)]),
    "głos: do słuchawki": (-35, [G("gwar", .8, p=.9, lp=520), G("gwar", .8, 2.1, p=.9, lp=520)]),
    "cisza": (None, []),
}

# ---------- tła: kategoria → (głośność dB, pętla, drobiazgi) ----------
# pętla: lista (program, nuta, g, wysokość, dół Hz, góra Hz); drobiazgi: (przepis warstw, co ile s, głośność względem tła w dB)

CISZA_POKOJU = (122, 55, 1.0, .6, 50, 420)
SZMER_MIASTA = (122, 50, 1.0, .55, 45, 620)
WIATR = (122, 60, 1.0, .85, 130, 1300)
CYKADY = ([R(D(70, .7, p=1.5, hp=4500, dl=.03), 34, .028, luz=.1)], 1.3)
SWIERSZCZ = ([R(D(75, .7, p=2.6, hp=3800, dl=.025), 4, .05, luz=.03)], .85)
ZEGAR = ([W("tick", .8, p=.55), D(33, .5, p=.7)], 1.0)
GWAR = ([G("gwar", 1, lp=1300), G("gwar", .8, .7, p=.9, lp=1100)], 1.1)
SZTUCCE = ([W("impact_plate_light", .5, p=1.6, dl=.12), W("impact_metal_light", .4, .09, p=2.0, dl=.08)], 1.7)
JARZENIOWKA = (81, 43, .5, 1.0, 80, 520)

T = {
    "tło: noc w pokoju": (-47, [CISZA_POKOJU], [(*ZEGAR, 5)]),
    "tło: pusta scena": (-50, [CISZA_POKOJU], []),
    "tło: urząd": (-46, [CISZA_POKOJU, JARZENIOWKA], [([R(W("KROK", .6, p=.9, dl=.2, lp=900), 3, .5)], 3.4, -1)]),
    "tło: marmurowy hol": (-48, [(122, 48, 1, .5, 40, 380)], []),
    "tło: poranek w domu": (-46, [CISZA_POKOJU], [([M(123, 66, .5, dl=1.4, lp=5000)], 2.6, 2)]),
    "tło: restauracja": (-42, [CISZA_POKOJU], [(*GWAR, 4), (*SZTUCCE, 3)]),
    "tło: bar": (-42, [CISZA_POKOJU], [(*SZTUCCE, 5), ([G("gwar", 1, p=.92, lp=900)], 1.9, 1)]),
    "tło: pusta restauracja o świcie": (-49, [CISZA_POKOJU], [([W("impact_plate_light", .5, p=1.2, dl=.2, lp=2600)], 3.1, 1)]),
    "tło: pokój zimą": (-46, [(122, 52, 1, .6, 90, 700)], []),
    "tło: wiatr w trawie": (-42, [WIATR], [([R(W("footstep_grass", .5, p=1.2, lp=3500), 4, .3, luz=.5)], 2.2, 0)]),
    "tło: ulica studia": (-44, [SZMER_MIASTA], [(*CYKADY, 0)]),
    "tło: parking w upale": (-43, [SZMER_MIASTA], [(*CYKADY, 3)]),
    "tło: gabinet": (-49, [CISZA_POKOJU], [(*ZEGAR, 6)]),
    "tło: hala biura": (-46, [CISZA_POKOJU, JARZENIOWKA], []),
    "tło: sklep w Londynie": (-44, [(126, 74, .5, 1.7, 1600, 9000), CISZA_POKOJU], [(*ZEGAR, 0)]),
    "tło: świt na lotnisku": (-44, [WIATR], [([M(123, 69, .5, dl=1.6)], 2.9, 1)]),
    "tło: pustynia": (-42, [(122, 57, 1, .7, 160, 1000)], []),
    "tło: hala zdjęciowa": (-45, [(122, 48, 1, .5, 45, 500)], [([R(W("impact_wood_light", .6, p=.8, lp=1800), 3, .4)], 2.7, 3)]),
    "tło: szpital w nocy": (-52, [CISZA_POKOJU], []),
    "tło: montażownia": (-45, [(125, 60, .5, 2.4, 250, 2400), CISZA_POKOJU], [([W("tick", .5, p=1.4)], .125, -4)]),
    "tło: ulica wieczorem": (-43, [SZMER_MIASTA, JARZENIOWKA], [(*SWIERSZCZ, -2)]),
    "tło: sala banku": (-46, [(122, 48, 1, .5, 45, 480)], [([R(W("KROK", .6, lp=1200, dl=.2), 3, .55)], 3.0, 1)]),
    "tło: dom pisarki": (-46, [CISZA_POKOJU], [(*SWIERSZCZ, 1)]),
    "tło: cichy pokój": (-52, [CISZA_POKOJU], []),
    "tło: kabina": (-46, [(125, 58, .6, 2.2, 200, 1500), CISZA_POKOJU], []),
    "tło: magazyn": (-51, [(122, 46, 1, .5, 40, 330)], []),
    "tło: wzgórza": (-45, [(122, 60, 1, .8, 120, 1000)], [(*SWIERSZCZ, 1)]),
    "tło: magazyn wieczorem": (-45, [(122, 46, 1, .5, 40, 450), JARZENIOWKA], []),
    "tło: pokój z monitorami": (-45, [(125, 62, .4, 2.6, 200, 1800), CISZA_POKOJU, JARZENIOWKA], []),
    "tło: noc pod kinem": (-44, [SZMER_MIASTA], [([W("cloth", .6, p=.7, lp=2500)], 1.8, 1), ([G("gwar", 1, p=.95, lp=700)], 1.7, 0)]),
    "tło: biuro nad miastem": (-48, [SZMER_MIASTA], []),
    "tło: biuro w nocy": (-49, [CISZA_POKOJU, JARZENIOWKA], []),
    # dźwięki ciągłe rzeczy
    "telewizor: szum": (-43, [(126, 76, 1, 2.0, 1200, 9000)], []),
    "taczka": (-34, [(122, 50, .2, .6, 60, 500)], [([W("creak", .8, p=1.5, dl=.25), W("impact_metal_light", .5, .12, p=1.2, dl=.12)], .55, 3), ([R(W("impact_tin_medium", .4, p=1.4, dl=.1), 2, .12)], .4, -1)]),
    "deszcz: ulewa": (-31, [(126, 72, 1, 1.5, 700, 9000), (122, 62, .7, 1.0, 200, 2500)], [([W("drop", .5, p=1.4)], .11, -5)]),
    "deszcz: szyba": (-42, [(126, 74, 1, 1.7, 1300, 8000)], [([W("drop", .5, p=1.7, lp=5000)], .27, 0)]),
    "sanie": (-33, [(122, 55, 1, .8, 200, 1700)], [([W("creak", 1, p=.65, dl=.5)], .7, 4), ([W("footstep_snow", .7, p=.8)], .45, 0)]),
    "wentylator": (-38, [(125, 60, 1, 1.8, 90, 1100)], [([W("impact_metal_light", .5, p=1.4, dl=.08, lp=4000)], .31, -3)]),
    "żarówki: bieg": (-37, [JARZENIOWKA], [([W("switch", .7, p=1.2, dl=.06)], .09, 3)]),
    "tłum: kolejka": (-32, [(122, 52, .3, .7, 100, 900)], [([G("gwar", 1, lp=2200), G("gwar", .9, .3, p=.93, lp=2000), G("gwar", .8, .6, p=1.06, lp=1800)], .55, 4), ([G("wiwat", .5, lp=2000)], 2.1, 0)]),
    "huśtawka": (-36, [(122, 60, .05, .8, 120, 900)], [([W("creak", .9, p=.95, dl=.5)], 1.15, 6)]),
    "młotki": (-33, [(122, 46, .1, .5, 40, 400)], [([W("impact_wood_light", 1, p=1.3, dl=.1)], .37, 5), ([W("impact_metal_light", .7, p=1.5, dl=.1)], .53, 3), ([W("impact_wood_medium", .8, p=1.1, dl=.12)], .71, 4)]),
    "klawiatura": (-32, [(122, 55, .05, .6, 60, 400)], [([W("click", .8, p=.9), W("switch", .4, p=1.4)], .105, 6)]),
    "projektor: terkot": (-37, [(125, 60, .7, 2.4, 150, 2200)], [([W("tick", .7, p=1.1), W("switch", .3, p=1.6, dl=.03)], .062, 2)]),
}

DLUGIE = {"taśma: szelest", "projektor: terkot", "huśtawka"}      # grają do zmiany w kadrze, nie do końca ujęcia (patrz miks_efektow)
KROKI_NA = {"prawa": "footstep_concrete", "bank": "footstep_concrete", "fox": "footstep_carpet", "telewizor": "footstep_carpet", "ilm93": "footstep_carpet",
            "pokaz15": "footstep_carpet", "brama": "footstep_concrete", "ilm": "footstep_concrete", "hala_uk": "footstep_concrete", "kino": "footstep_concrete",
            "okienko": "footstep_concrete", "polka": "footstep_concrete", "umowa12": "footstep_concrete", "forteca": "footstep_grass", "ranczo": "footstep_grass",
            "zlomowisko": "footstep_grass", "pustynia76": "footstep_snow"}


# ---------- czytanie plików ----------

def pasmo(x, lo=None, hi=None):
    if (not lo and not hi) or len(x) < 32:
        return x
    n = len(x) + 256
    X, f = np.fft.rfft(x, n), np.fft.rfftfreq(n, 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= (f / lo) ** 4 / (1 + (f / lo) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, n)[:len(x)].astype(np.float32)


def przestroj(x, p):
    if abs(p - 1) < 1e-3 or len(x) < 8:
        return x
    return np.interp(np.arange(0, len(x) - 1, p), np.arange(len(x)), x).astype(np.float32)


class Paczka:
    def __init__(self):
        k = _katalog()
        self.sf2, self.grupy, self.pcm = k / "sf2/FluidR3_GM.sf2", {}, {}
        CACHE.mkdir(parents=True, exist_ok=True)
        for p in sorted((k / "cc0").rglob("*")):
            if p.suffix.lower() in (".wav", ".ogg"):
                self.grupy.setdefault(re.sub(r"[_-]?\d*\.(wav|ogg)$", "", p.name, flags=re.I), []).append(p)
        b = GLOWNE / ".claude/worktrees/bonnie-i-clyde/output/bonnie-i-clyde/dzwiek_probki"
        j = GLOWNE / ".claude/worktrees/powstanie-japonii/output/powstanie-japonii/dzwiek_probki"
        w = HERE / "dzwiek_probki"
        self.glosy = {"gwar": [b / f"gwar_{i}.wav" for i in (1, 2, 3, 4, 5, 7, 8)],     # bez zdań o Bonnie, Clydzie i ich aucie
                      "smiech": sorted(b.glob("smiech_m_*.wav")), "gasp": sorted(b.glob("gasp_m_*.wav")) + sorted(j.glob("gasp_*.wav")),
                      "wiwat": sorted(b.glob("wiwat_*.wav")), "ziuum": sorted(w.glob("ziuum_*.wav"))}
        self.glosy = {k: [p for p in v if p.exists() and p.stat().st_size > 1000] for k, v in self.glosy.items()}
        self.braki = set()

    def plik(self, p):
        if p not in self.pcm:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.float32).copy()
            gl = np.flatnonzero(np.abs(x) > .01 * max(1e-6, np.abs(x).max()))
            x = x[max(0, gl[0] - 60):] if len(gl) else x             # uderzenie ma paść w swojej chwili, bez ciszy z początku pliku
            self.pcm[p] = x / max(1e-6, np.abs(x).max())
        return self.pcm[p]

    def nuta(self, bank, prog, wys, dl, perkusja=False):
        """Jedna nuta z banku FluidR3 zagrana przez FluidSynth (raz, potem z pamięci podręcznej)."""
        wav = CACHE / f"{'d' if perkusja else 'm'}_{bank}_{prog}_{wys}_{dl:.2f}.wav"
        if not wav.exists():
            q = Partytura("sfx", dl + 1.5)
            q.glos("x", prog, 120, 64, bank, perkusja, 0)
            q.nuta("x", 0.0, dl, wys, 110, rowno=True)
            mid = wav.with_suffix(f".{os.getpid()}.mid")
            q.zapisz(mid)
            fs = shutil.which("fluidsynth") or "/opt/homebrew/bin/fluidsynth"
            subprocess.run([fs, "-ni", "-g", "0.9", "-R", "0", "-C", "0", "-r", str(SR), "-F", str(wav), str(self.sf2), str(mid)],
                           capture_output=True, check=True)
            mid.unlink()
        return self.plik(wav)

    def warstwa(self, w, rng, krok):
        rodz, co, g, t, p, dl, lp, hp = w
        if rodz == "W":
            grupa = krok if co == "KROK" else co
            if grupa not in self.grupy:
                raise KeyError(f"nie ma grupy {grupa} w paczce")
            x = self.plik(rng.choice(self.grupy[grupa]))
        elif rodz == "M":
            x = self.nuta(*co)
        elif rodz == "D":
            x = self.nuta(0, co[0], co[1], .5, True)
        else:
            if not self.glosy.get(co):
                self.braki.add(co)
                return None
            x = self.plik(rng.choice(self.glosy[co]))
        x = pasmo(przestroj(x, p * rng.uniform(.97, 1.03)), hp, lp)
        if dl and len(x) > dl * SR:
            x = x[:int(dl * SR)].copy()
            n = max(1, len(x) // 3)
            x[-n:] *= np.linspace(1, 0, n)
        return g, t, x

    def zloz(self, warstwy, rng, krok="footstep_wood"):
        """Warstwy zdarzenia → jeden dźwięk mono."""
        czesci = []
        for w in warstwy:
            if w[0] == "R":
                _r, wz, ile, odstep, zanik, wys, luz = w
                for i in range(ile):
                    kop = list(wz)
                    kop[2] *= max(.05, 1 - zanik * i) * rng.uniform(.8, 1.1)
                    kop[3] += i * odstep + rng.uniform(-luz, luz) * odstep * (i > 0)
                    kop[4] *= max(.3, 1 + wys * i)
                    czesci.append(self.warstwa(tuple(kop), rng, krok))
            else:
                czesci.append(self.warstwa(w, rng, krok))
        czesci = [c for c in czesci if c]
        if not czesci:
            return np.zeros(1, np.float32)
        out = np.zeros(max(int(max(0, t) * SR) + len(x) for _g, t, x in czesci) + 8, np.float32)
        for g, t, x in czesci:
            i = int(max(0, t) * SR)
            out[i:i + len(x)] += g * x
        return out

    def zdarzenie(self, kat, seed, krok="footstep_wood"):
        """Gotowy dźwięk kategorii z ustawioną głośnością (szczyt mocy w oknie 50 ms)."""
        db, warstwy = P[kat]
        if db is None:
            return None
        x = self.zloz(warstwy, random.Random(zlib.crc32(f"{kat}{seed}".encode())), krok)
        return x * (10 ** (db / 20) / max(1e-6, _moc(x)))

    def tlo(self, kat, dl, seed, krok="footstep_wood"):
        """Tło albo dźwięk ciągły o długości dl."""
        db, petla, drobiazgi = T[kat]
        rng, n = random.Random(zlib.crc32(f"{kat}{seed}".encode())), int(dl * SR)
        out = np.zeros(n, np.float32)
        for prog, wys, g, p, lo, hi in petla:
            x = self.nuta(0, prog, wys, 9.0)[int(.6 * SR):int(8.6 * SR)]
            x = pasmo(przestroj(x, p), lo, hi)
            z = int(.6 * SR)                                       # zakładka: koniec pętli przenika w początek
            y = x[z:].copy()
            y[-z:] = y[-z:] * np.linspace(1, 0, z) + x[:z] * np.linspace(0, 1, z)
            y /= max(1e-6, float(np.sqrt(np.mean(y ** 2))))
            od = rng.randrange(len(y))
            out += g * np.resize(np.roll(y, -od), n)
        out *= 10 ** (db / 20) / max(1e-6, float(np.sqrt(np.mean(out ** 2))))
        for warstwy, co, rel in drobiazgi:
            t = rng.uniform(.05, .6) * min(co, dl)
            while t < dl - .03:
                x = self.zloz(warstwy, rng, krok)
                x = x * (10 ** ((db + rel) / 20) / max(1e-6, _moc(x)))
                i = int(t * SR)
                m = min(len(x), n - i)
                out[i:i + m] += x[:m]
                t += co * (rng.uniform(.75, 1.3) if co > .3 else rng.uniform(.94, 1.06))
        return out


def _moc(x):
    """Najgłośniejsze 50 ms (RMS)."""
    n = int(.05 * SR)
    if len(x) < n:
        return float(np.sqrt(np.sum(x ** 2) / n))
    c = np.concatenate([[0.0], np.cumsum(x.astype(np.float64) ** 2)])
    return float(np.sqrt(np.max(c[n:] - c[:-n]) / n))
