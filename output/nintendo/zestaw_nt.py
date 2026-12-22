"""Obsada filmu „The Repairman Who Saved Nintendo”: opisy lalek (rig: output/pracownia/lalka.py).

Jedna osoba = jedna lalka (Wytyczne 1.40): Yokoi ma w każdym wieku ten sam kosmyk i ziarno papieru, zmienia się strój
i siwizna; Yamauchi starzeje się (okulary, siwizna, dwurzędowy garnitur). Osoby, które stoją obok siebie, różnią się
fryzurą, krojem i barwą stroju. Bez podobizn postaci z gier i bez logo na strojach.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pracownia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import lalka as _rig  # noqa: E402
import zestaw as Z0  # noqa: E402
from lalka import *  # noqa: E402,F401,F403
from lalka import (BIODRO, DLON, FIG_H, FIG_W, RAMIE_ZAWIAS, SKORA, SKORA_AZJA, STOPA, SZYJA_V, _korpus_img,  # noqa: E402,F401
                   _ramie_img, figura, spec)
from zestaw import glow as _glow  # noqa: E402

P = Z0.P
Z0.tr = lambda txt: txt
AZ = SKORA_AZJA
CZARNE, SIWE, SZPAK = (38, 34, 36), (196, 194, 192), (120, 116, 116)

_yokoi = dict(skora=AZ, wlosy=CZARNE, fryzura="przedzialek", ziarno="yokoi")
_yamauchi = dict(skora=AZ, wlosy=(30, 28, 32), fryzura="zaczesane", ziarno="yamauchi")

_rig.ustaw(HERE / "build" / "lalki")
LALKI = _rig.LALKI
LALKI.update({
    # Gunpei Yokoi: konserwator 1965 → wynalazca → dyrektor → odejście 1996
    "yokoi_kombinezon": dict(_yokoi, stroj="kombinezon", gora=(74, 104, 128), dol=(74, 104, 128), smar=True, buty=(60, 46, 36)),
    "yokoi_koszula": dict(_yokoi, stroj="koszula", gora=(240, 236, 224), koszula=(240, 236, 224), dol=(82, 74, 66),
                          krawat=(176, 92, 40)),
    "yokoi_garnitur": dict(_yokoi, stroj="garnitur", gora=(122, 92, 62), dol=(104, 78, 54), krawat=(74, 104, 128), smar=True),
    "yokoi_garnitur_tyl": dict(_yokoi, stroj="garnitur", gora=(122, 92, 62), dol=(104, 78, 54), smar=True, tylem=True),
    "yokoi_kombinezon_tyl": dict(_yokoi, stroj="kombinezon", gora=(74, 104, 128), dol=(74, 104, 128), smar=True,
                                 buty=(60, 46, 36), tylem=True),
    "yokoi_siwy": dict(_yokoi, wlosy=(150, 146, 144), siwe=True, stroj="garnitur", gora=(122, 92, 62), dol=(104, 78, 54),
                       krawat=(74, 104, 128)),
    # Hiroshi Yamauchi: prezes w granacie; po 1973 r. starszy, dwurzędowy garnitur, przydymione okulary
    "yamauchi_mlody": dict(_yamauchi, stroj="garnitur", gora=(36, 44, 74), dol=(32, 38, 64), krawat=(150, 44, 44), szer=1.02),
    "yamauchi": dict(_yamauchi, wlosy=SZPAK, stroj="dwurzedowy", gora=(44, 46, 62), dol=(40, 42, 56), krawat=(150, 44, 44),
                     okulary=True, szkla=(150, 110, 70, 90), okulary_kolor=(90, 62, 34), szer=1.1, guziki="zlote"),
    # Shigeru Miyamoto: grafik 1981 — grzywa, koszula w paski, zielone szelki
    "miyamoto": dict(skora=AZ, wlosy=(44, 36, 34), fryzura="grzywa", stroj="koszula", gora=(242, 238, 226), paski=(196, 72, 60),
                     dol=(70, 92, 132), szelki=(58, 110, 82), szer=0.94, ziarno="miyamoto"),
    # Minoru Arakawa i Yoko: Ameryka 1980–81
    "arakawa": dict(skora=AZ, wlosy=(52, 40, 34), fryzura="krotkie", stroj="kurtka", gora=(186, 146, 92), dol=(74, 78, 92),
                    koszula=(228, 232, 236), wasy=False, okulary=True, okulary_kolor=(52, 44, 40), szer=0.98, ziarno="arakawa"),
    "yoko": dict(kobieta=True, skora=AZ, wlosy=(40, 32, 32), fryzura="bob", stroj="sukienka", gora=(196, 84, 70), dol=(66, 72, 96),
                 kolnierzyk=(246, 240, 228), szer=0.94, ziarno="yoko"),
    # zdjęcie ślubne z usa_telefon (te same osoby, odświętnie)
    "arakawa_slub": dict(skora=AZ, wlosy=(52, 40, 34), fryzura="krotkie", stroj="garnitur", gora=(40, 40, 46), dol=(40, 40, 46),
                         koszula=(246, 244, 238), krawat=(210, 208, 200), okulary=True, okulary_kolor=(52, 44, 40), ziarno="arakawa"),
    "yoko_slub": dict(kobieta=True, skora=AZ, wlosy=(40, 32, 32), fryzura="bob", stroj="sukienka", gora=(246, 242, 232),
                      dol=(246, 242, 232), kolnierzyk=(228, 220, 206), szer=0.94, ziarno="yoko"),
    # epizody prologu
    "przechodzien": dict(wlosy=(120, 84, 52), fryzura="krecone", broda=True, stroj="kurtka", gora=(92, 60, 52), dol=(70, 86, 122),
                         koszula=(214, 180, 90), kapelusz=("robocza", (52, 84, 74)), szer=1.06, ziarno="przech"),
    # komisja kosztująca ryż (1961): trzy różne kapelusze, trzy różne zarosty
    "komisja_fedora": dict(skora=AZ, wlosy=(60, 54, 54), stroj="garnitur", gora=(104, 108, 116), dol=(84, 88, 96), krawat=(60, 96, 84),
                           wasy=True, kapelusz=("fedora", (84, 88, 96), (44, 46, 54)), szer=1.08, ziarno="kom1"),
    "komisja_melonik": dict(skora=AZ, wlosy=SIWE, siwe=True, stroj="kamizelka", gora=(120, 60, 58), dol=(70, 60, 62), koszula=(236, 230, 214),
                            krawat=(210, 160, 60), okulary=True, okulary_kolor=(60, 50, 44), kapelusz=("melonik", (52, 48, 52), (120, 60, 58)),
                            szer=1.14, ziarno="kom2"),
    "komisja_slomkowy": dict(skora=AZ, wlosy=(44, 38, 38), fryzura="krotkie", stroj="garnitur", gora=(214, 196, 158), dol=(190, 172, 136),
                             krawat=(64, 92, 136), kapelusz=("slomkowy", (226, 200, 140), (64, 92, 136)), szer=0.92, ziarno="kom3"),
})


def glow(color=(255, 214, 150), r=256):
    return _glow(r=int(r), color=tuple(color))


def stage_floor():
    return Z0.stage_floor()
