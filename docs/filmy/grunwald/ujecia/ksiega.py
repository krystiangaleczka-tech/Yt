"""Księga świata, Story Bible i warsztat Shortsa „Poland & Lithuania vs the Teutonic Knights — Grunwald 1410”.

  python3 -I docs/filmy/grunwald/ujecia/ksiega.py    — zapisuje ../swiat.json i ../warsztat.json (kopia do historii gita)

Odwołania do ujęć powstają z kluczy rozpiski (`r("slub", "queen")` → `d01_03~queen`). Wgrywa je output/grunwald/studio_gr.py.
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
        {"id": "mapa", "name": "Papierowa mapa wybrzeża Bałtyku", "note": "Mazowsze, ziemia chełmińska, Pomorze z Gdańskiem, Prusy "
         "(zielone, lasy), Litwa, Bałtyk; trzy podejścia: zbliżenie Mazowsza i Prus (1226), Prusy i Malbork, cała mapa (1386).",
         "connects": ["pole"]},
        {"id": "pole", "name": "Pole pod Grunwaldem, 15 lipca 1410", "note": "Niebo, słońce na nitce, wzgórza, las, pole; podejścia: "
         "dwie armie (dzień), wzgórze króla z namiotem, krzyżacy w upale (żółte niebo), pościg przez pole, wieczór w teatrze cieni.",
         "connects": ["wzgorze", "krakow"]},
        {"id": "wzgorze", "name": "Wzgórze króla", "note": "Namiot biało-czerwony, chorągiew z orłem; drugi raz bliżej, w dymie bitwy."},
        {"id": "krakow", "name": "Rynek w Krakowie, 1525", "note": "Sukiennice, kamienice, podwyższenie z baldachimem i tronem."},
    ],
    "characters": [
        {"id": "konrad", "name": "Konrad of Masovia", "role": "książę mazowiecki, sprowadza Zakon (1226)",
         "look": "czerwona szata z gronostajem, książęca czapka, broda", "namedIn": [r("zaproszenie")]},
        {"id": "krzyzacy", "name": "Teutonic Knights", "role": "Zakon Krzyżacki (rycerze niemieccy) — nie „Niemcy” (K1)",
         "look": "białe płaszcze z czarnym krzyżem, hełmy garnczkowe", "namedIn": [r("zaproszenie")]},
        {"id": "prusowie", "name": "Prussians", "role": "pogańscy sąsiedzi Mazowsza", "look": "futra, maczugi, długie włosy"},
        {"id": "jadwiga", "name": "Queen Jadwiga", "role": "królowa Polski, żona Jagiełły (1386)", "look": "złote włosy, korona, "
         "welon, niebieska suknia", "namedIn": [r("slub")]},
        {"id": "jagiello", "name": "Jogaila / Władysław II Jagiełło", "role": "wielki książę litewski, od 1386 król Polski",
         "look": "1386: czerwony płaszcz, kołpak z futrem; 1410: zbroja, czerwony wapenrok z białym orłem, korona; ciemne włosy, wąsik",
         "namedIn": [r("slub"), r("miecze"), r("sekretarz")],
         "states": [{"from": r("slub", "ruler"), "state": "wielki książę Litwy"}, {"from": r("miecze", "king"), "state": "król Polski"}]},
        {"id": "mistrz", "name": "Ulrich von Jungingen", "role": "Wielki Mistrz Zakonu, ginie pod Grunwaldem",
         "look": "biały płaszcz, krzyż wielkiego mistrza, hełm z koroną", "namedIn": [r("miecze"), r("mistrz")],
         "leaves": r("mistrz", "dead")},
        {"id": "olesnicki", "name": "Zbigniew Oleśnicki", "role": "sekretarz króla (później biskup i kardynał)",
         "look": "czarna sutanna, piuska", "joins": r("miecze", "Oleśnicki"), "namedIn": [r("sekretarz")]},
        {"id": "heroldowie", "name": "Teutonic heralds", "role": "przynoszą dwa nagie miecze", "look": "tabardy z orłem cesarskim i gryfem"},
        {"id": "litwini", "name": "Lithuanians", "role": "jazda Witolda: ucieka i wraca", "look": "czerwone wapenroki z Pogonią, kołpaki"},
        {"id": "dypold", "name": "Dypold Kökeritz", "role": "rycerz Zakonu szarżujący na króla (bez imienia w lektorze)",
         "look": "krzyżak na siwym koniu z kopią"},
        {"id": "zygmunt", "name": "Sigismund I the Old", "role": "król Polski w 1525", "look": "czerwona szata z gronostajem, korona, siwy",
         "namedIn": [r("hold")]},
        {"id": "albrecht", "name": "Albrecht Hohenzollern", "role": "ostatni Wielki Mistrz Zakonu w Prusach, hołd 1525",
         "look": "czarny płaszcz z białym krzyżem, broda", "namedIn": [r("hold")]},
    ],
    "props": [
        {"id": "miecze", "name": "Dwa nagie miecze (miecze grunwaldzkie)", "seeded": r("miecze", "two swords"),
         "uses": [r("miecze", "sekretarzowi")]},
        {"id": "kufer", "name": "Kufer krzyżaków z zamkiem na sprężynie", "seeded": r("zaproszenie", "kufer")},
        {"id": "malbork", "name": "Zamek w Malborku", "place": "mapa", "seeded": r("panstwo", "largest castle")},
        {"id": "kopia", "name": "Ułamana kopia sekretarza", "seeded": r("sekretarz", "ułamaną kopią")},
        {"id": "flaga_prus", "name": "Chorągiew lenna pruskiego (czarny orzeł)", "seeded": r("hold", "chorągiew")},
    ],
    "resources": [],
    "rules": [
        {"id": "zakon_w_prusach", "name": "Zakon w Prusach", "from": r("zaproszenie", "never left"), "to": r("hold", "knelt"),
         "note": "Od sprowadzenia (1226) do hołdu pruskiego (1525): biały arkusz Zakonu na mapie od ujęcia „panstwo”."},
        {"id": "unia", "name": "Polska i Litwa razem", "from": r("slub", "married"), "to": r("hold", "knelt")},
    ],
    "events": [],
    "threads": [
        {"id": "goscie", "title": "Goście, którzy nie wyszli", "setup": [r("zaproszenie", "never left")],
         "clues": [r("panstwo", "built a state"), r("grunwald", "lined up")], "payoff": [r("hold", "FINALLY")],
         "note": "Klamra Shortsa: zaproszenie w 1226 → „FINALLY.” przy hołdzie 1525."},
        {"id": "sekretarz", "title": "Sekretarz (gag w dwóch podejściach)", "setup": [r("miecze", "OOF")],
         "payoff": [r("sekretarz", "PROMOTED")], "note": "Ugina się pod mieczami, potem zrzuca rycerza z konia."},
        {"id": "uhoh", "title": "UH-OH krzyżaków", "setup": [r("slub", "UH-OH")], "payoff": [r("pogon", "UH-OH")]},
    ],
    "spoilers": [],
    "decisions": [
        {"id": "K1", "at": "2026-11-28", "by": "wykonawca", "text": "Pod Grunwaldem walczył Zakon Krzyżacki (zakon rycerzy "
         "niemieckich), nie „Niemcy”; po naszej stronie Polska razem z Litwą — Litwa jest w lektorze i w zaczepce."},
        {"id": "K2", "at": "2026-11-28", "by": "reżyser", "text": "Kąt 1 „Goście, którzy nie wyszli” (1226 → Grunwald → hołd pruski "
         "1525) z trzech zaproponowanych; reżyser: „Kąt 1 (polecam)”, potem „Rób całość”."},
        {"id": "K3", "at": "2026-11-28", "by": "wykonawca", "text": "Shorts ≤ 60 s: lektor prawie bez przerw (oddech 0,2 s, pauza "
         "0,25–0,6 s), gag na słowie albo w krótkiej pauzie; klon szybciej o 8 % (TEATR_TEMPO=1.08, PAUZY_SKALA=0.8). Pauza filmu "
         "(≥ 1 s po kwestii) dałaby ok. 70 s."},
        {"id": "K4", "at": "2026-11-28", "by": "wykonawca", "text": "Mapa uproszczona (granice przybliżone, bez linii współczesnych); "
         "Pomorze Gdańskie zabrane przez Zakon w 1308 — „then grabbed Gdańsk”."},
        {"id": "K5", "at": "2026-11-28", "by": "wykonawca", "text": "„a Polish duke” → „a Polish prince”: klon wymawiał „duke” tak, "
         "że Whisper słyszał „a Polish Jew”; książę = prince albo duke, oba przekłady poprawne."},
        {"id": "K6", "at": "2026-11-29", "by": "reżyser", "text": "Dźwięk zatwierdzony: „Zatwierdzam dźwięk” — muzyka średniowieczna "
         "(szałamaja, burdon, lutnia, bębny wojenne, rogi, cisza i gong przy śmierci Mistrza, fanfara przy hołdzie) i efekty z dźwiękiem "
         "każdej tabliczki (efekty_gr.py). Wpis „próbka dźwięku” w Studio do zrobienia, gdy Studio działa (29.11 nie dało się go "
         "uruchomić: EPERM na .claude/launch.json)."},
    ],
}

BIBLIA = {
    "characters": "Książę Konrad Mazowiecki (1226), krzyżacy w białych płaszczach z czarnym krzyżem, Prusowie w futrach, królowa "
                  "Jadwiga, Jagiełło (1386 jako wielki książę litewski, 1410 jako król Polski w zbroi z orłem), Wielki Mistrz Ulrich "
                  "von Jungingen, sekretarz Zbigniew Oleśnicki, heroldowie z mieczami, jazda litewska z Pogonią, Zygmunt Stary "
                  "i Albrecht Hohenzollern (1525).",
    "chronology": "1226 Konrad Mazowiecki sprowadza Zakon · XIII w. podbój Prus, Malbork · 1308 Zakon zabiera Gdańsk · 1386 "
                  "Jadwiga poślubia Jagiełłę · 15.07.1410 Grunwald: dwa miecze, upał, odwrót i powrót Litwinów, szarża na króla "
                  "(Oleśnicki), śmierć Ulricha von Jungingena · 10.04.1525 hołd pruski w Krakowie.",
    "narration": "Lektor po angielsku, 3. osoba, czas przeszły, z lekką ironią wobec Zakonu (nigdy wobec poległych); Shorts: "
                 "zdania pełne, prawie bez przerw (K3). Silnik humoru: goście, którzy nie wyszli (zamek z kufra, BONK o lambrekin, "
                 "FINALLY.), teatr świadomy siebie, sekretarz-bohater. Granica: bez gagu przy śmierci Wielkiego Mistrza.",
    "visuals": "Teatr papierowy w pionie 9:16: rama z lambrekinem i zaczepką, otwór sceny, pod rampą napisy na kremowym pasku. "
               "Papierowa mapa (3 podejścia), pole pod Grunwaldem (5 podejść: armie, wzgórze, upał, pościg, wieczór w teatrze cieni), "
               "Rynek w Krakowie. Duże lalki, mało drobnego tekstu (telefon).",
    "facts": "Wikipedia: Battle of Grunwald, Konrad I of Masovia, Teutonic Order, Malbork Castle, Prussian Homage; Długosz (miecze "
             "grunwaldzkie, upał i msze króla, Oleśnicki i rycerz Dypold). Odwrót Litwinów — pozorowany albo prawdziwy (spór "
             "historyków), lektor mówi tylko, że wrócili.",
    "transitions": "Kurtyna rozsuwa się na mapę i zasuwa na końcu (pętla Shortsa); mapa schodzi w pole; ściemnienie przy zmianie "
                   "miejsca (Kraków).",
}

WARSZTAT = {
    "pipeline": "## Technika\n\nShorts **rysowany kodem** w Pythonie jako teatr papierowy w pionie (720 × 1280 geometria): "
                "`output/grunwald/papier.py` (silnik „Pierwszego cesarza” z W, H = 720, 1280), `zestaw_gr.py` (rama, mapa, lalki "
                "średniowieczne, pole, Kraków), `scena_gr.py` (kamera w otworze, lalki, jeźdźcy, zawieszki), `ujecia.py` "
                "(`s_<klucz>`), `render.py` (arkusz, klipy, próbka, całość), `efekty_gr.py` (muzyka i efekty), `lektor_en.py` "
                "(klon), `slowa.py` (znaczniki słów — wydarzenia na słowach).",
    "method": "## Kolejność pracy\n\n"
              "1. Rozpiska `docs/filmy/grunwald/ujecia/dane.py`, księga `ksiega.py`.\n"
              "2. Lektor: `lektor_en.py` (klon, ziarno 42, TEATR_TEMPO=1.08, PAUZY_SKALA=0.8), `slowa.py`.\n"
              "3. Rysunek: `render.py arkusz`, poprawki, `render.py calosc probki/grunwald_calosc.mp4`.\n"
              "4. Dźwięk: `efekty_gr.py` (próbka muzyki do zgody reżysera).\n"
              "5. Studio: `studio_gr.py nowy|plan|klipy|lektor|dzwiek`.",
    "files": [
        {"path": "docs/filmy/grunwald/ujecia/dane.py", "role": "rozpiska: 10 ujęć, kwestie EN, kontrola_rytmu() z limitem 60 s"},
        {"path": "docs/filmy/grunwald/ujecia/ksiega.py", "role": "księga świata, Story Bible i warsztat"},
        {"path": "output/grunwald/render.py", "role": "arkusz, klipy, próbka, całość z dźwiękiem"},
        {"path": "output/grunwald/efekty_gr.py", "role": "muzyka (średniowiecze) i efekty na słowach lektora"},
        {"path": "output/grunwald/studio_gr.py", "role": "projekt, plan, klipy, lektor i dźwięk do Studio"},
    ],
}

if __name__ == "__main__":
    (HERE.parent / "swiat.json").write_text(json.dumps(SWIAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE.parent / "warsztat.json").write_text(json.dumps(WARSZTAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("zapisano swiat.json i warsztat.json")
