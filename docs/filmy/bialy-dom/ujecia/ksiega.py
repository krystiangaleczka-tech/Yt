"""Księga świata, Story Bible i warsztat Shortsa „USA vs Great Britain — When the White House Burned”.

  python3 -I docs/filmy/bialy-dom/ujecia/ksiega.py    — zapisuje ../swiat.json i ../warsztat.json (kopia do historii gita)

Odwołania do ujęć powstają z kluczy rozpiski (`r("york", "Toronto")` → `d01_02~toronto`). Wgrywa je output/bialy-dom/studio_bd.py.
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
    "tempo": {"minSeconds": 45, "maxSeconds": 60, "maxVoiceShare": 0.9},
    "places": [
        {"id": "mapa", "name": "Papierowa mapa Wielkich Jezior i wybrzeża Atlantyku", "note": "USA granatowe, Kanada Brytyjska "
         "czerwona, jeziora i Atlantyk jasne; trzy podejścia: cała mapa z Niagarą (1812), York nad jeziorem Ontario z bliska (1813), "
         "Zatoka Chesapeake z Waszyngtonem (1814).", "connects": ["bladensburg"]},
        {"id": "bladensburg", "name": "Bladensburg, 24 sierpnia 1814", "note": "Pole nad rzeką Eastern Branch, kamienny most, domy "
         "i kościółek miasteczka, letnie słońce.", "connects": ["dom"]},
        {"id": "dom", "name": "Dom Prezydenta (Biały Dom), wnętrza", "note": "Salon (kremowy, pilastry, okno z czerwonymi zasłonami, "
         "dym za szybą, portret Washingtona) i jadalnia wieczorem (zielonkawa ściana, żyrandol, długi stół).",
         "connects": ["waszyngton"]},
        {"id": "waszyngton", "name": "Biały Dom i Kapitol z zewnątrz", "note": "Dwa podejścia: noc i pożar (księżyc, gwiazdy, Kapitol "
         "z dwoma skrzydłami bez wielkiej kopuły), nazajutrz burza i tornado (osmalony dom bez dachu).", "connects": ["baltimore"]},
        {"id": "baltimore", "name": "Port w Baltimore, 13–14 września 1814", "note": "Fort McHenry na cyplu, woda, brytyjskie okręty; "
         "noc → świt; potem pokład statku rozejmowego o poranku."},
    ],
    "characters": [
        {"id": "jankesi", "name": "U.S. soldiers", "role": "regularna armia USA (najazd na Kanadę, York, posłaniec w Białym Domu)",
         "look": "granatowe kurtki z czerwonym kołnierzem, białe spodnie, czarne czako z białym piórem, muszkiety",
         "namedIn": [r("kanada"), r("york")]},
        {"id": "kanadyjczyk", "name": "Canadian militiaman", "role": "milicja Kanady (gag SORRY!)", "look": "biała kapota, czerwona "
         "szarfa, czerwona czapka (tuque)"},
        {"id": "redcoaci", "name": "British redcoats", "role": "brytyjscy żołnierze liniowi", "look": "czerwone kurtki, białe pasy na "
         "krzyż, szare spodnie, czako", "namedIn": [r("zemsta"), r("obiad"), r("tornado")]},
        {"id": "oficer", "name": "British officer", "role": "oficer z notesem (zapisuje York) i oficerowie przy obiedzie",
         "look": "czerwony frak ze złotymi epoletami, szarfa, bikorn"},
        {"id": "milicja", "name": "American militia", "role": "milicja pod Bladensburgiem — uciekła tak szybko, że nazwano to "
         "„Bladensburg Races”", "look": "cywilne kurtki, kamizelki, okrągłe kapelusze", "namedIn": [r("bladensburg")]},
        {"id": "dolley", "name": "Dolley Madison", "role": "pierwsza dama, nie wyszła z domu bez portretu Washingtona",
         "look": "suknia z wysokim stanem, turban ze strusim piórem, ciemne loki", "namedIn": [r("portret")]},
        {"id": "odzwierny", "name": "Jean Pierre Sioussat („French John”)", "role": "odźwierny Domu Prezydenta, rozbija ramę "
         "(bez imienia w lektorze)", "look": "ciemnozielona liberia, bryczesy, białe pończochy"},
        {"id": "washington", "name": "George Washington (portret)", "role": "portret w stylu Lansdowne Gilberta Stuarta",
         "look": "czarny strój, siwe włosy, wyciągnięta ręka, czerwona draperia", "namedIn": [r("portret")]},
        {"id": "cockburn", "name": "Rear Admiral George Cockburn", "role": "dowódca floty w Zatoce Chesapeake; obiad i pożar",
         "look": "granatowy mundur marynarki, złote epolety, bikorn ze złotym szamerunkiem, bokobrody",
         "joins": r("obiad", "Cockburn")},
        {"id": "marynarze", "name": "British sailors", "role": "marynarz z lunetą (STILL THERE?!) i marynarz przy hymnie (OOPS.)",
         "look": "krótka granatowa kurtka, białe spodnie, okrągły kapelusz marynarski"},
        {"id": "key", "name": "Francis Scott Key", "role": "adwokat, autor wiersza „Defence of Fort M'Henry” (od 1931 r. hymn USA)",
         "look": "czarny frak, jasna kamizelka, biały halsztuk", "namedIn": [r("hymn")]},
    ],
    "props": [
        {"id": "portret", "name": "Portret George’a Washingtona w złotej ramie", "place": "dom", "seeded": r("portret", "portrait"),
         "uses": [r("portret", "płótno")]},
        {"id": "obiad", "name": "Obiad na prezydenckim stole (indyk, chleb, wino)", "place": "dom", "seeded": r("obiad", "dinner")},
        {"id": "kapelusz", "name": "Kapelusz prezydenta (pamiątka)", "seeded": r("pozar", "kapelusz prezydenta")},
        {"id": "flaga", "name": "Flaga z Fort McHenry (15 gwiazd, 15 pasów)", "place": "baltimore", "seeded": r("mchenry", "flag"),
         "uses": [r("hymn", "flagą")]},
        {"id": "zapalka", "name": "Ogromna zapałka (PAYBACK!)", "seeded": r("zemsta", "zapałkę")},
    ],
    "resources": [],
    "rules": [
        {"id": "wojna", "name": "Wojna 1812 r.", "from": r("kanada", "declared war"), "to": r("hymn", "anthem"),
         "note": "USA wypowiadają wojnę Wielkiej Brytanii 18.06.1812; pokój w Gandawie 24.12.1814 (poza Shortsem)."},
        {"id": "dom_spalony", "name": "Biały Dom spalony", "from": r("pozar", "burned the White House"), "to": r("tornado", "left"),
         "note": "Od pożaru (24.08 wieczorem) dom stoi osmalony, bez dachu."},
    ],
    "events": [],
    "threads": [
        {"id": "przysluga", "title": "Zemsta za Toronto", "setup": [r("york", "burned the parliament"), r("york", "NOTED")],
         "payoff": [r("zemsta", "return the favour"), r("pozar", "burned")],
         "note": "Klamra: oficer notuje York (NOTED.) → zapałka PAYBACK! → pożar Białego Domu."},
        {"id": "ucieczki", "title": "Kto ucieka", "setup": [r("kanada", "uciekają")], "clues": [r("bladensburg", "ran so fast")],
         "payoff": [r("tornado", "British left")], "note": "Amerykanie uciekają z Kanady i spod Bladensburga, a na koniec Brytyjczycy "
         "przed tornadem."},
        {"id": "flaga", "title": "Flaga", "setup": [r("kanada", "chorągiewki")], "payoff": [r("mchenry", "still there")]},
    ],
    "spoilers": [],
    "decisions": [
        {"id": "B1", "at": "2026-11-29", "by": "reżyser", "text": "Temat: „USA vs Great Britain, jak chcieli podpalić White House” "
         "— Shorts jak „Grunwald” (pion 9:16, ≤ 60 s, klon lektora EN)."},
        {"id": "B2", "at": "2026-11-29", "by": "reżyser", "text": "Kąt „Zemsta za Toronto (polecam)” z trzech zaproponowanych "
         "(drugi: „Obiad u prezydenta”, trzeci: „Wojna, której nikt nie wygrał”)."},
        {"id": "B3", "at": "2026-11-29", "by": "wykonawca", "text": "Fakty ostrożnie: York — spalony parlament (nie całe miasto); obiad "
         "— „dinner still on the President's table” (źródła różnią się, dla kogo był); anegdota Cockburna o rozbiciu czcionek „C” "
         "w gazecie pominięta (brak pewnego źródła); tornado 25.08 — liczba zabitych niepewna, lektor mówi tylko, że Brytyjczycy "
         "odeszli; bombardowanie Fort McHenry trwało ok. 25 godzin (13–14.09.1814)."},
        {"id": "B4", "at": "2026-11-29", "by": "wykonawca", "text": "Mapa uproszczona: granica z 1812 r. przez jeziora, rzekę "
         "Św. Wawrzyńca i 45° N, granica Maine przybliżona; Biały Dom bez portyków (dobudowane 1824–1830), Kapitol bez wielkiej "
         "kopuły (dwa skrzydła z łącznikiem); flaga z 15 gwiazdami i 15 pasami."},
        {"id": "B5", "at": "2026-11-29", "by": "wykonawca", "text": "Wymowa klonu (Whisper po nagraniu): „Bladensburg” → "
         "„Blaydensburg”, „McHenry” → „Mac Henry”, „Dolley” → „Dolly”; „found dinner” klon zlewał w „Foundation” — kwestia "
         "„found the dinner”. Shorts ≤ 60 s: oddech 0,2 s, pauza 0,25–0,6 s, TEATR_TEMPO=1.08, PAUZY_SKALA=0.8 (jak Grunwald K3)."},
        {"id": "B6", "at": "2026-11-29", "by": "reżyser", "text": "Dźwięk zatwierdzony: „Zatwierdzam dźwięk” — muzyka wojny 1812 r. "
         "(piszczałka i werbel: „Yankee Doodle”, „The British Grenadiers”, menuet w salonie, bębny przy pożarze, melodia hymnu "
         "na trąbkach od świtu nad Fort McHenry) i efekty z dźwiękiem każdej tabliczki (efekty_bd.py), po podglądzie 720p całego "
         "Shortsa i samej muzyce."},
    ],
}

BIBLIA = {
    "characters": "Żołnierze USA (granatowe kurtki, czako), milicja z Bladensburga (cywilne ubrania), redcoaci, kanadyjski milicjant "
                  "w tuque, brytyjski oficer z notesem, Dolley Madison w turbanie, odźwierny w liberii, portret George’a Washingtona, "
                  "kontradmirał George Cockburn i oficerowie przy obiedzie, brytyjscy marynarze, Francis Scott Key.",
    "chronology": "18.06.1812 USA wypowiadają wojnę, najazd na Kanadę · 27.04.1813 Amerykanie palą parlament Górnej Kanady w Yorku "
                  "(Toronto) · 19.08.1814 Brytyjczycy lądują nad Patuxentem · 24.08.1814 Bladensburg („Bladensburg Races”), Dolley "
                  "Madison ratuje portret, wieczorem obiad i pożar Białego Domu i Kapitolu · 25.08.1814 tornado, Brytyjczycy "
                  "odchodzą · 13–14.09.1814 bombardowanie Fort McHenry, wiersz Francisa Scotta Keya · 1931 hymn USA.",
    "narration": "Lektor po angielsku, 3. osoba, czas przeszły, lekka ironia wobec obu stron („to return the favour”); Shorts: zdania "
                 "pełne, prawie bez przerw (B5). Silnik humoru: zemsta jako przysługa (NOTED. → PAYBACK!), ucieczki (SORRY!, "
                 "NEW RECORD!, TIME TO GO!), obiad gości, którzy nie byli zaproszeni.",
    "visuals": "Teatr papierowy w pionie 9:16: rama z granatowym lambrekinem i zaczepką „USA vs GREAT BRITAIN / WHEN THE WHITE HOUSE "
               "BURNED”, pod rampą napisy na kremowym pasku. Papierowa mapa (3 podejścia), pole pod Bladensburgiem, salon i jadalnia "
               "Białego Domu, Waszyngton nocą w ogniu i w burzy, port w Baltimore nocą i o świcie, pokład statku. Duże lalki, "
               "grube napisy (telefon).",
    "facts": "Wikipedia: Burning of Washington, Battle of Bladensburg, Battle of York, Battle of Baltimore, Star-Spangled Banner; "
             "National Park Service (Star-Spangled Banner NHT): „The officers ate and toasted President Jemmy before setting fire”; "
             "Smithsonian / NWS: tornado 25.08.1814; The Canadian Encyclopedia: York 1813 i spalenie Waszyngtonu jako odwet.",
    "transitions": "Kurtyna rozsuwa się na mapę i zasuwa na końcu (pętla Shortsa); kamera jedzie po mapie od Niagary do Chesapeake; "
                   "dekoracje budują się na oczach widza (pole, salon, jadalnia).",
}

WARSZTAT = {
    "pipeline": "## Technika\n\nShorts **rysowany kodem** w Pythonie jako teatr papierowy w pionie (720 × 1280 geometria), "
                "na silniku Shortsa „Grunwald”: `output/bialy-dom/papier.py`, `zestaw_bd.py` (rama, mapa Wielkich Jezior "
                "i Chesapeake, lalki 1812–1814, Biały Dom, Kapitol, Bladensburg, Fort McHenry, okręty, tornado, ogień), `scena_bd.py` "
                "(kamera w otworze, lalki, zawieszki, ogień, deszcz, noc), `ujecia.py` (`s_<klucz>`), `render.py` (arkusz, klipy, "
                "próbka, całość), `efekty_bd.py` (muzyka i efekty), `lektor_en.py` (klon), `slowa.py` (znaczniki słów).",
    "method": "## Kolejność pracy\n\n"
              "1. Rozpiska `docs/filmy/bialy-dom/ujecia/dane.py`, księga `ksiega.py`.\n"
              "2. Lektor: `lektor_en.py` (klon, ziarno 42, TEATR_TEMPO=1.08, PAUZY_SKALA=0.8), Whisper `slowa.py`.\n"
              "3. Rysunek: `render.py arkusz`, poprawki, `render.py calosc probki/bialy_dom_calosc.mp4`.\n"
              "4. Dźwięk: `efekty_bd.py` (nowe brzmienie: piszczałka i werbel — próbka do zgody reżysera).\n"
              "5. Studio: `studio_bd.py nowy|rozwoj|plan|klipy|lektor|dzwiek`.",
    "files": [
        {"path": "docs/filmy/bialy-dom/ujecia/dane.py", "role": "rozpiska: 10 ujęć, kwestie EN, kontrola_rytmu() z limitem 60 s"},
        {"path": "docs/filmy/bialy-dom/ujecia/ksiega.py", "role": "księga świata, Story Bible i warsztat"},
        {"path": "output/bialy-dom/render.py", "role": "arkusz, klipy, próbka, całość z dźwiękiem"},
        {"path": "output/bialy-dom/efekty_bd.py", "role": "muzyka (piszczałka i werbel, 1812) i efekty na słowach lektora"},
        {"path": "output/bialy-dom/studio_bd.py", "role": "projekt, plan, klipy, lektor i dźwięk do Studio"},
    ],
}

if __name__ == "__main__":
    (HERE.parent / "swiat.json").write_text(json.dumps(SWIAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE.parent / "warsztat.json").write_text(json.dumps(WARSZTAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("zapisano swiat.json i warsztat.json")
