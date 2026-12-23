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
    # ta sama siwizna co wyżej, rozjaśniona pod czerwone światło targów 1995 (ciemna szarość wyglądała na rude włosy; chłodny odcień znosi czerwień)
    "yokoi_siwy_czerwien": dict(_yokoi, wlosy=(170, 212, 222), siwe=True, stroj="garnitur", gora=(122, 92, 62), dol=(104, 78, 54),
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
    # hala kart 1965: urzędnik z nowym prawem i brygadzista
    # dyrektorzy i handlowcy firmy (korytarz 1980, narada, wagon)
    "dyrektor_1": dict(skora=AZ, wlosy=(168, 164, 160), siwe=True, fryzura="lysina", stroj="dwurzedowy", gora=(84, 90, 104), dol=(74, 78, 90), krawat=(150, 60, 50), okulary=True, szer=1.16),
    "dyrektor_2": dict(skora=AZ, wlosy=(44, 38, 38), fryzura="zaczesane", stroj="garnitur", gora=(110, 74, 58), dol=(92, 62, 50), krawat=(214, 168, 70), wasy=True, szer=0.94),
    "dyrektor_3": dict(skora=AZ, wlosy=(70, 60, 56), fryzura="krecone", stroj="kamizelka", gora=(64, 100, 92), dol=(66, 70, 78), koszula=(244, 238, 224), krawat=(60, 70, 110), szer=1.05),
    "dyrektor_4": dict(skora=AZ, wlosy=(36, 32, 34), fryzura="przedzialek", stroj="garnitur", gora=(172, 160, 138), dol=(150, 140, 120), krawat=(60, 104, 140), okulary=True, okulary_kolor=(30, 30, 34), szer=0.9),
    "dyrektor_5": dict(kobieta=True, skora=AZ, wlosy=(52, 40, 38), fryzura="kok", stroj="garnitur", gora=(140, 62, 78), dol=(110, 50, 62), koszula=(246, 240, 230), szer=0.92),
    # dzieci, ojciec, sprzedawca zabawek
    "dziecko_1": dict(skora=AZ, wlosy=(40, 34, 32), fryzura="jezyk", stroj="sweter", gora=(214, 70, 54), dol=(62, 84, 120), kapelusz=("welna", (240, 196, 70), (214, 70, 54)), szer=1.05),
    "dziecko_2": dict(kobieta=True, skora=AZ, wlosy=(46, 38, 36), fryzura="kucyki", stroj="sukienka", gora=(240, 186, 70), dol=(150, 90, 60), kolnierzyk=(250, 244, 230), szer=0.96),
    "dziecko_3": dict(skora=AZ, wlosy=(58, 46, 40), fryzura="grzywa", stroj="kurtka", gora=(58, 122, 150), dol=(96, 78, 60), kapelusz=("welna", (214, 80, 60), (250, 240, 220)), szer=1.0),
    "dziecko_4": dict(skora=AZ, wlosy=(36, 32, 32), fryzura="krotkie", stroj="golf", gora=(96, 150, 88), dol=(70, 66, 80), okulary=True, szer=0.98),
    "dziewczynka": dict(kobieta=True, skora=AZ, wlosy=(44, 36, 36), fryzura="kucyki", stroj="sukienka", gora=(228, 92, 74), dol=(74, 84, 120), kolnierzyk=(250, 244, 230), szer=0.98),
    "mama": dict(kobieta=True, skora=AZ, wlosy=(48, 38, 36), fryzura="fala", stroj="sukienka", gora=(96, 72, 110), dol=(80, 60, 92), kolnierzyk=(240, 230, 210), szer=1.0),
    "tata": dict(skora=AZ, wlosy=(50, 42, 40), fryzura="krotkie", stroj="kurtka", gora=(116, 88, 60), dol=(70, 70, 80), kapelusz=("fedora", (92, 78, 66), (50, 42, 40)), szer=1.06),
    "ojciec": dict(skora=AZ, wlosy=(54, 46, 44), fryzura="zaczesane", stroj="kamizelka", gora=(112, 96, 70), dol=(78, 76, 86), koszula=(236, 228, 208), buty=(222, 178, 142), wasy=True, szer=1.08),
    "sprzedawca": dict(skora=AZ, wlosy=(120, 112, 108), siwe=True, fryzura="lysina", stroj="koszula", gora=(248, 240, 222), dol=(78, 60, 52), fartuch=(66, 122, 98), krawat=(196, 60, 50), okulary=True, szer=1.12),
    # szofer, para z miernika LOVE
    "szofer": dict(skora=AZ, wlosy=(46, 40, 40), fryzura="krotkie", stroj="garnitur", gora=(56, 58, 66), dol=(48, 50, 58), krawat=(30, 30, 34), wasy=True, szer=1.0),
    "chlopak": dict(skora=AZ, wlosy=(40, 34, 34), fryzura="fala", stroj="golf", gora=(196, 108, 48), dol=(80, 80, 96), szer=1.0),
    "dziewczyna": dict(kobieta=True, skora=AZ, wlosy=(60, 44, 38), fryzura="bob", stroj="sukienka", gora=(104, 160, 150), dol=(90, 140, 132), kolnierzyk=(250, 244, 230), szer=0.94),
    # akt 3: strzelnica, stacja, pociąg, Sharp, statek, salon
    "gosc": dict(skora=AZ, wlosy=(60, 52, 48), fryzura="przedzialek", stroj="garnitur", gora=(140, 134, 126), dol=(116, 110, 104), krawat=(206, 90, 50), wasy=True, szer=1.08),
    "kasjer": dict(skora=AZ, wlosy=(44, 38, 38), fryzura="jezyk", stroj="kamizelka", gora=(170, 48, 52), dol=(50, 48, 56), koszula=(248, 242, 228), krawat=(30, 30, 34), okulary=True, szer=0.92),
    "stacja_prac": dict(skora=AZ, wlosy=(52, 44, 42), fryzura="krotkie", stroj="kombinezon", gora=(196, 74, 52), dol=(196, 74, 52), kapelusz=("robocza", (236, 226, 200)), smar=True, szer=1.02),
    "konduktor": dict(skora=AZ, wlosy=(120, 114, 110), siwe=True, fryzura="krotkie", stroj="dwurzedowy", gora=(52, 70, 112), dol=(46, 60, 96), kapelusz=("czapka", (44, 58, 96), (214, 172, 84)), wasy=True, szer=1.0),
    "babcia": dict(kobieta=True, skora=AZ, wlosy=(206, 202, 198), siwe=True, fryzura="kok", stroj="sweter", gora=(150, 110, 150), dol=(92, 80, 96), okulary=True, szer=1.08),
    "mnich": dict(skora=AZ, wlosy=(150, 130, 116), fryzura="lysina", stroj="golf", gora=(214, 130, 44), dol=(196, 112, 40), szer=1.06),
    "prezes_sharp": dict(skora=AZ, wlosy=(176, 172, 168), siwe=True, fryzura="przedzialek", stroj="garnitur", gora=(150, 152, 158), dol=(130, 132, 140), krawat=(50, 110, 120), szer=1.02),
    "marynarz": dict(skora=(222, 176, 138), wlosy=(116, 70, 44), fryzura="krotkie", stroj="sweter", gora=(44, 62, 92), dol=(76, 74, 82), kapelusz=("welna", (190, 58, 48), (190, 58, 48)), szer=1.14),
    "gracz_1": dict(skora=(232, 192, 160), wlosy=(196, 150, 84), fryzura="fala", stroj="kurtka", gora=(60, 92, 140), dol=(70, 84, 112), koszula=(240, 200, 80), szer=1.0),
    "gracz_2": dict(skora=(150, 104, 76), wlosy=(38, 30, 28), fryzura="krecone", stroj="koszula", gora=(228, 120, 60), dol=(60, 60, 74), szer=0.96),
    "gracz_3": dict(kobieta=True, skora=(236, 200, 170), wlosy=(150, 74, 44), fryzura="kucyki", stroj="sweter", gora=(150, 70, 120), dol=(60, 72, 104), szer=0.96),
    "gracz_4": dict(skora=(228, 184, 150), wlosy=(60, 44, 36), fryzura="jezyk", stroj="golf", gora=(90, 150, 110), dol=(80, 70, 66), okulary=True, szer=1.1),
    # ekipa magazynu 1981
    "ekipa_1": dict(skora=(228, 186, 152), wlosy=(170, 90, 50), fryzura="krotkie", stroj="kombinezon", gora=(92, 110, 84), dol=(92, 110, 84), broda=True, kapelusz=("robocza", (200, 150, 60)), smar=True, szer=1.14),
    "ekipa_2": dict(skora=(140, 96, 70), wlosy=(34, 28, 26), fryzura="krecone", stroj="koszula", gora=(206, 86, 60), dol=(74, 86, 116), szelki=(60, 50, 46), wasy=True, szer=1.02),
    # muzeum 2024
    "straznik": dict(skora=AZ, wlosy=(60, 54, 52), fryzura="krotkie", stroj="garnitur", gora=(48, 74, 118), dol=(42, 62, 100), krawat=(28, 34, 50), wasy=True, szer=1.08),
    "starszy_pan": dict(skora=AZ, wlosy=(220, 216, 210), siwe=True, fryzura="zaczesane", stroj="garnitur", gora=(104, 78, 104), dol=(88, 66, 90), krawat=(230, 180, 80), wasy=True, okulary=True, szer=0.98),
    "taxi_1": dict(skora=AZ, wlosy=(50, 44, 42), fryzura="krotkie", stroj="kurtka", gora=(58, 92, 96), dol=(60, 62, 74), wasy=True, kapelusz=("czapka", (40, 66, 72), (226, 178, 70))),
    "taxi_2": dict(skora=AZ, wlosy=(150, 146, 142), siwe=True, fryzura="zaczesane", stroj="kamizelka", gora=(196, 104, 52), dol=(74, 66, 60), koszula=(240, 234, 220), okulary=True),
    "taxi_3": dict(skora=AZ, wlosy=(40, 34, 34), fryzura="jezyk", stroj="koszula", gora=(238, 230, 212), dol=(66, 78, 104), szelki=(150, 60, 48), szer=1.1),
    "taxi_4": dict(skora=AZ, wlosy=(62, 52, 46), fryzura="lysina", stroj="kurtka", gora=(122, 66, 56), dol=(58, 58, 66), broda=True, kapelusz=("czapka", (96, 48, 42), (240, 220, 170))),
    "urzednik": dict(skora=AZ, wlosy=(70, 62, 60), fryzura="lysina", stroj="garnitur", gora=(142, 144, 132), dol=(112, 114, 106), krawat=(48, 52, 58),
                     okulary=True, okulary_kolor=(40, 36, 36), szer=0.9, ziarno="urzednik"),
    "brygadzista": dict(skora=AZ, wlosy=(56, 46, 42), fryzura="krotkie", stroj="kamizelka", gora=(150, 78, 52), dol=(84, 74, 66), koszula=(226, 214, 186),
                        wasy=True, kapelusz=("robocza", (96, 82, 70)), szer=1.18, ziarno="brygadzista"),
})


def glow(color=(255, 214, 150), r=256):
    return _glow(r=int(r), color=tuple(color))


def stage_floor():
    return Z0.stage_floor()
