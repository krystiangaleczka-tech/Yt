"""Księga świata, Story Bible i warsztat Shortsa „Italy Didn't Exist — How 7 States Became One”.

  python3 -I docs/filmy/zjednoczenie-wloch/ujecia/ksiega.py    — zapisuje ../swiat.json i ../warsztat.json (kopia do historii gita)

Odwołania do ujęć powstają z kluczy rozpiski (`r("teano", "King")` → `d01_07~king`). Wgrywa je output/zjednoczenie-wloch/studio_it.py.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import ujecia  # noqa: E402

_REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in ujecia()}
_TXT = {u[2]: (u[6] + " " + u[7]).lower() for u in ujecia()}


def r(klucz, kotwica=""):
    """Odwołanie do ujęcia po kluczu, z kotwicą (słowem z opisu albo kwestii tego ujęcia)."""
    assert not kotwica or kotwica.lower() in _TXT[klucz], (klucz, kotwica)
    return _REF[klucz] + (f"~{kotwica}" if kotwica else "")


SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    # Shorts: jedna jednostka, najwyżej 60 s (Podręcznik → Publikacja, „Shortsy”)
    "tempo": {"minSeconds": 45, "maxSeconds": 60, "maxVoiceShare": 0.92},
    "places": [
        {"id": "mapa", "name": "Papierowa mapa świata → Europy → Półwyspu Apenińskiego", "note": "Kontury Natural Earth 1:110m, "
         "państwa z 1850 r. jako osobne kawałki papieru (W2). Pięć podejść: lot z całego świata na but i siedem państw (1850), Europa "
         "z Austrią i Wiedniem, północne Włochy z bliska (1859) z odjazdem na Francję, Południe z bliska (1860), cały but "
         "(1861–1870) i plansza dialektów z infografiką.", "connects": ["plombieres", "morze", "teano", "wioski", "szkola", "kuchnia"]},
        {"id": "plombieres", "name": "Salon w uzdrowisku Plombières (Wogezy), lipiec 1858", "note": "Tapeta w pasy, boazeria, wysokie "
         "okno z sosnami, zasłony, okrągły stolik z mapką Włoch, parkiet."},
        {"id": "morze", "name": "Morze Liguryjskie przy Genui, maj 1860", "note": "Niebo, słońce, daleki brzeg, trzy pasy fal, dwa parowce "
         "kołowe „Piemonte” i „Lombardo”."},
        {"id": "teano", "name": "Droga pod Teano, 26 października 1860", "note": "Jesienne słońce, wzgórza, winnica, dwa dęby, kamienny "
         "mur, polna droga."},
        {"id": "wioski", "name": "Dwie wioski za wzgórzem (Piemont / Lombardia)", "note": "Rano; z lewej wioska z dzwonnicą, z prawej "
         "wioska z wieżą, pośrodku wzgórze; dzwony dwóch wiosek mają różny ton."},
        {"id": "szkola", "name": "Klasa szkolna (po 1868 r.) i telewizor z 1954 r.", "note": "Ściana, tablica, mapa Włoch, ławki."},
        {"id": "kuchnia", "name": "Kuchnia, 2015 r.", "note": "Kafelki, okno nocą, szafka z płaskim telewizorem, stół z obrusem w kratę "
         "i spaghetti."},
    ],
    "characters": [
        {"id": "metternich", "name": "Klemens von Metternich", "role": "kanclerz Austrii; „Italy is a geographical expression” (1847)",
         "look": "ciemny frak, jasna kamizelka, siwe włosy, order i czerwona szarfa", "namedIn": [r("metternich")]},
        {"id": "cavour", "name": "Camillo Benso, hrabia Cavour", "role": "premier Królestwa Sardynii (Piemontu), tajna umowa "
         "w Plombières (1858)", "look": "okrągła twarz, okrągłe okulary, broda pod brodą, łysina, ciemny surdut",
         "namedIn": [r("plombieres")]},
        {"id": "napoleon3", "name": "Napoleon III", "role": "cesarz Francuzów; pomoc przeciw Austrii za Niceę i Sabaudię",
         "look": "długie woskowane wąsy, bródka, granatowa kurtka, czerwone spodnie i kepi", "namedIn": [r("plombieres"), r("wojna")]},
        {"id": "wojsko1859", "name": "French, Piedmontese and Austrian soldiers", "role": "wojna 1859 r. (Magenta, Solferino)",
         "look": "Francuzi: granat i czerwień, kepi; bersalierzy: kapelusze z kogucimi piórami; Austriacy: białe kurtki, czako",
         "namedIn": [r("wojna")]},
        {"id": "garibaldi", "name": "Giuseppe Garibaldi", "role": "wódz wyprawy Tysiąca (1860), oddaje Południe królowi i wraca na "
         "wyspę Caprera", "look": "czerwona koszula, szare poncho, chusta, okrągły kapelusz, długie włosy, broda",
         "namedIn": [r("tysiac"), r("teano")]},
        {"id": "ochotnicy", "name": "The Thousand (Redshirts)", "role": "ok. 1089 ochotników", "look": "czerwone koszule",
         "namedIn": [r("tysiac")]},
        {"id": "burbonowie", "name": "Bourbon soldiers", "role": "wojsko Królestwa Obojga Sycylii", "look": "granatowe kurtki, białe "
         "spodnie i pasy, czako"},
        {"id": "vittorio", "name": "King Victor Emmanuel II", "role": "król Sardynii, od 17.03.1861 król Włoch",
         "look": "ogromne podkręcone wąsy, bródka, mundur generała, błękitna szarfa, bikorn z białym pióropuszem",
         "namedIn": [r("teano")]},
        {"id": "papiez", "name": "Pope Pius IX", "role": "po zajęciu Rzymu (20.09.1870) zamyka się w Watykanie („więzień Watykanu”)",
         "look": "biała sutanna, czerwona mozzetta, biała piuska"},
        {"id": "chlopi", "name": "Two villagers", "role": "Piemontczyk i Lombardczyk z sąsiednich wiosek mówią to samo i się nie "
         "rozumieją (reżyser 30.11)", "look": "Piemontczyk: kapelusz z rondem, brązowa kurtka, czerwona chusta; Lombardczyk: czapka, "
         "niebieska koszula, fartuch, broda", "namedIn": [r("wioska")]},
        {"id": "szkola", "name": "Teacher, children, TV announcer (1954)", "role": "szkoła i telewizja uczą dialektu Florencji",
         "look": "nauczyciel w surducie i okularach, troje dzieci, spikerka na czarno-białym ekranie", "namedIn": [r("szkola")]},
        {"id": "rodzina", "name": "Nonna and grandson (2015)", "role": "babcia mówi w domu dialektem", "look": "babcia w czarnej "
         "chuście, wnuk w niebieskiej koszuli", "namedIn": [r("dom")]},
    ],
    "props": [
        {"id": "kawalki", "name": "Kawałki mapy siedmiu państw", "place": "mapa", "seeded": r("swiat", "seven states"),
         "uses": [r("wojna", "Lombardy"), r("poludnie", "Sicily"), r("krolestwo", "Venice")]},
        {"id": "nicea", "name": "Nicea i Sabaudia (zapłata dla Francji)", "seeded": r("plombieres", "NICE + SAVOY"),
         "uses": [r("wojna", "Nicea i Sabaudia")]},
        {"id": "poludnie", "name": "Czerwony kawałek mapy Południa", "seeded": r("poludnie", "Naples"), "uses": [r("teano", "kawałek")]},
        {"id": "korona", "name": "Korona Królestwa Włoch", "place": "mapa", "seeded": r("krolestwo", "korona")},
    ],
    "resources": [],
    "rules": [
        {"id": "kolory", "name": "Barwy państw na mapie", "from": r("swiat", "seven states"), "to": r("dom", "home"),
         "note": "Błękit Sabaudii = Piemont, a po przyłączeniu — Królestwo Włoch; żółty = Austria; biały = Państwo Kościelne; "
                 "szarozielony = Burbonowie; czerwień = ziemie Garibaldiego przed Teano (W3). Trydent i Triest zostają austriackie."},
    ],
    "events": [],
    "threads": [
        {"id": "jezyk", "title": "Nikt nie mówił po włosku", "setup": [r("swiat", "hardly anyone spoke Italian")],
         "clues": [r("wioska", "couldn't understand")], "payoff": [r("dialekty", "one in forty"), r("dom", "under half")],
         "note": "Klamra Shortsa: zwrot w pierwszym zdaniu, scena wiosek (reżyser 30.11), odpowiedź: dialekt Florencji, szkoła, TV, "
                 "a w 2015 r. wciąż mniej niż połowa mówi w domu głównie po włosku."},
        {"id": "cena", "title": "Cena pomocy Francji", "setup": [r("plombieres", "secret deal")], "payoff": [r("wojna", "THE PRICE")]},
        {"id": "garibaldi", "title": "Garibaldi", "setup": [r("tysiac", "Garibaldi")], "payoff": [r("teano", "left for his farm")]},
    ],
    "spoilers": [],
    "decisions": [
        {"id": "W1", "at": "2026-11-30", "by": "reżyser", "text": "Temat: „Shorts dla Paper History na temat zjednoczenia Włoch”; "
         "więcej ujęć mapy świata, więcej animacji à la After Effects (przejścia, postacie, mowa) z filmu wzorcowego „France vs "
         "England”, jedno ujęcie dwóch Włochów z sąsiednich wiosek, którzy mówią te same zdania i się nie rozumieją, oraz sprawdzić, "
         "kiedy jeden dialekt został głównym."},
        {"id": "W2", "at": "2026-11-30", "by": "wykonawca", "text": "Mapa: kontury Natural Earth 1:110m (domena publiczna), granice "
         "państw z 1850 r. z ręki po rzekach i grzbietach (Ticino, Pad, Mincio, Enza, Panaro, Apeniny, Tronto, Liri) — przybliżone; "
         "Lukka w Toskanii (od 1847 r.), enklawy Benewentu i Pontecorvo pominięte, Monako pominięte; Nicea i Sabaudia należą do "
         "Sardynii do 1860 r.; Trydent (Tyrol) i Gorycja z Triestem austriackie do końca Shortsa."},
        {"id": "W3", "at": "2026-11-30", "by": "wykonawca", "text": "Fakty: Metternich 1847 („l'Italie est une expression géographique”); "
         "Plombières 21.07.1858 (pomoc Francji za Niceę i Sabaudię, traktat turyński 24.03.1860); Magenta 4.06 i Solferino 24.06.1859; "
         "Lombardia do Piemontu 1859, Parma, Modena, Toskania i Romania (plebiscyty) w marcu 1860; Tysiąc odpływa z Quarto 5–6.05.1860 "
         "(ok. 1089 ochotników), Marsala 11.05, Neapol 7.09; Teano 26.10.1860, Garibaldi odmawia nagród i wraca na Caprerę; "
         "Królestwo Włoch 17.03.1861; Wenecja 1866; Rzym 20.09.1870 (Porta Pia), Pius IX w Watykanie. Lektor mówi „in five months” "
         "(maj–październik 1860) i „left for his farm” (Caprera)."},
        {"id": "W4", "at": "2026-11-30", "by": "wykonawca", "text": "Język: w 1861 r. po włosku mówiło ok. 2,5 % (De Mauro) do ok. 10 % "
         "(Castellani) — lektor: „Maybe one in forty”; w 1868 r. komisja Manzoniego wybiera florencki jako wzór dla szkół; "
         "„Non è mai troppo tardi” (RAI, 1960–1968) uczył dorosłych czytać, telewizja od 1954 r.; ISTAT: w 2015 r. 45,9 % mówiło "
         "w rodzinie wyłącznie albo głównie po włosku, w 2024 r. 53,6 % — lektor: „Yet even in 2015, under half…”. Ustawa 482/1999 "
         "pominięta (włoski był urzędowy już wcześniej, np. Statuto Albertino 1848 dla izb, ustawa notarialna 1913)."},
        {"id": "W5", "at": "2026-11-30", "by": "wykonawca", "text": "Dialekty w dymkach (pisownia uproszczona, do sprawdzenia przez "
         "rodzimych użytkowników): piemoncki „Còs it fas?” / „I capisso nen!”, lombardzki „Cosa te fet?” / „Capissi minga!”, "
         "wenecki „Cossa fastu?”, rzymski „Che stai a fà?”, neapolitański „Che staje facenno?”, sycylijski „Chi stai facennu?”, "
         "florencki „Che fai?”; powitania: „Cerèa!”, „Bondì!”, „Aò!”, „Uè!”, „Sabbinidica!”."},
        {"id": "W6", "at": "2026-11-30", "by": "wykonawca", "text": "Zimne otwarcie (wyniki 30.11: obejrzało 58,9 % / 51,6 %, "
         "przesunęło 41,1 % / 48,5 %): mapa rusza od klatki 0, kurtyna uchylona i rozsuwa się w 0,35 s, lektor od 0,3 s, zwrot "
         "„Italy didn't exist” w 1,5 s; pętla przez odlot na mapę świata. Lektor: TEATR_TEMPO=1.14, PAUZY_SKALA=0.6 (Shorts ≤ 60 s), "
         "wymowa „Cavour” → „Kavoor”; klon nie umiał powiedzieć „Metternich” (Whisper: „Metronik”, „mecanic”, „Astrosmetto, Nick” "
         "przy trzech pisowniach) — kwestia „Austria's chancellor called it…”, imię zostaje na podpisie nad lalką; „Sicily and Naples” "
         "klon zlewał w „Sicily in Naples” — kwestia „Sicily, then Naples”; „szkola” z ziarnem 7 (42: „The Pick”) — wybór wykonawcy "
         "po Whisperze (lektor_en/podejscia/wybor.json zapisuje go jako „reżyser”)."},
    ],
}

BIBLIA = {
    "characters": "Metternich, Cavour, Napoleon III, Garibaldi i Tysiąc w czerwonych koszulach, król Wiktor Emanuel II, papież Pius IX, "
                  "żołnierze francuscy, piemonccy bersalierzy, austriaccy i burbońscy, dwaj chłopi z sąsiednich wiosek, nauczyciel "
                  "z dziećmi, spikerka telewizji, babcia i wnuk (2015).",
    "chronology": "1847 Metternich: „wyrażenie geograficzne” · 1850 siedem państw · 21.07.1858 Plombières · 1859 wojna z Austrią, "
                  "Lombardia · III 1860 Parma, Modena, Toskania, Romania; Nicea i Sabaudia dla Francji · V–X 1860 Tysiąc: Sycylia "
                  "i Neapol · 26.10.1860 Teano · 17.03.1861 Królestwo Włoch · 1866 Wenecja · 20.09.1870 Rzym · 1861: ok. 2,5–10 % "
                  "mówi po włosku · 1868 florencki wzorem szkoły · 1954 telewizja · 2015: 45,9 % mówi w domu głównie po włosku (ISTAT).",
    "narration": "Lektor po angielsku, 3. osoba, czas przeszły, lekka ironia; Shorts: zdania pełne, prawie bez przerw (W6). Silnik "
                 "humoru: Europa śmieje się z Włoch (HOLD MY WINE.), cena pomocy (THE PRICE.), dokładność (TO BE EXACT.), skromność "
                 "Garibaldiego (NO REWARD!), papież (NOPE.), ludzie, którzy mówią to samo i się nie rozumieją, a osła rozumieją obaj.",
    "visuals": "Teatr papierowy w pionie 9:16: rama z zielonym lambrekinem i zaczepką „HOW DID 7 STATES / BECOME ITALY?”, pod rampą "
               "napisy na kremowym pasku. Mapa świata z lotem do Włoch (pięć podejść), salon w Plombières, morze z parowcami, droga pod "
               "Teano, dwie wioski, klasa, kuchnia. Znaki „à la After Effects”: wyskok z odbiciem, dymki pisane na oczach, czat, "
               "„+1”, pierścień fali, licznik, kreślona strzałka, usta w mowie, smuga ruchu.",
    "facts": "Treccani i Wikipedia (Unificazione italiana, Accordi di Plombières, Spedizione dei Mille, Incontro di Teano, Presa di Roma); "
             "De Mauro, „Storia linguistica dell'Italia unita” (2,5 %), Castellani (ok. 10 %); Manzoni, „Dell'unità della lingua” "
             "(1868); ISTAT, „L'uso della lingua italiana, dei dialetti e delle lingue straniere” (2015: 45,9 %, 2024: 53,6 %); "
             "Natural Earth (kontury mapy).",
    "transitions": "Zimne otwarcie bez zasuniętej kurtyny; przejścia: przelot w głąb (zoom), spalenie papieru, pierścień światła, "
                   "przetarcie z rozmyciem; na końcu odlot na mapę świata i kurtyna uchylona jak w pierwszej klatce (pętla).",
}

WARSZTAT = {
    "pipeline": "## Technika\n\nShorts **rysowany kodem** w Pythonie jako teatr papierowy w pionie (720 × 1280 geometria), "
                "na silniku Shortsów „Grunwald” i „Biały Dom”: `output/zjednoczenie-wloch/papier.py` (tło klatki z mapy), "
                "`mapa_it.py` (mapa świata w trzech arkuszach, państwa z 1850 r. jako wycinki, kamera mapy z lotem), `zestaw_it.py` "
                "(rama, lalki 1850–1870 i dzisiejsze, dekoracje, dymki, czat, znaki), `scena_it.py` (kamera, lalki z ustami w mowie, "
                "znaki „à la After Effects”), `ujecia.py` (`s_<klucz>`), `render.py` (przejścia, zimne otwarcie, odlot, arkusz, "
                "klipy, próbka, całość), `efekty_it.py` (muzyka i efekty), `lektor_en.py` (klon), `slowa.py` (znaczniki słów).",
    "method": "## Kolejność pracy\n\n"
              "1. Rozpiska `docs/filmy/zjednoczenie-wloch/ujecia/dane.py`, księga `ksiega.py`.\n"
              "2. Lektor: `lektor_en.py` (klon, ziarno 42), obróbka `TEATR_TEMPO=1.14 PAUZY_SKALA=0.6`, Whisper `slowa.py`.\n"
              "3. Rysunek: `render.py arkusz`, poprawki, `render.py calosc probki/zjednoczenie_calosc.mp4`.\n"
              "4. Dźwięk: `efekty_it.py` (nowe brzmienie: tarantela, walczyk, fanfary — próbka do zgody reżysera).\n"
              "5. Studio: `studio_it.py nowy|rozwoj|plan|klipy|lektor|dzwiek`.",
    "files": [
        {"path": "docs/filmy/zjednoczenie-wloch/ujecia/dane.py", "role": "rozpiska: 12 ujęć, kwestie EN, przejścia, kontrola_rytmu()"},
        {"path": "docs/filmy/zjednoczenie-wloch/ujecia/ksiega.py", "role": "księga świata, Story Bible i warsztat"},
        {"path": "output/zjednoczenie-wloch/mapa_it.py", "role": "mapa świata → Włochy, państwa z 1850 r., kamera mapy"},
        {"path": "output/zjednoczenie-wloch/render.py", "role": "przejścia, zimne otwarcie, odlot, arkusz, klipy, próbka, całość"},
        {"path": "output/zjednoczenie-wloch/efekty_it.py", "role": "muzyka (tarantela, walczyk, fanfary) i efekty na słowach"},
        {"path": "output/zjednoczenie-wloch/studio_it.py", "role": "projekt, plan, klipy, lektor i dźwięk do Studio"},
    ],
}

if __name__ == "__main__":
    (HERE.parent / "swiat.json").write_text(json.dumps(SWIAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE.parent / "warsztat.json").write_text(json.dumps(WARSZTAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("zapisano swiat.json i warsztat.json")
