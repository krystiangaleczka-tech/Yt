"""Księga świata, Story Bible i warsztat Shortsa „Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts”.

  python3 -I docs/filmy/litwa-1992/ujecia/ksiega.py    — zapisuje ../swiat.json i ../warsztat.json (kopia do historii gita)

Odwołania do ujęć powstają z kluczy rozpiski (`r("braz", "teammates")` → `d01_09~teammates`). Wgrywa je output/litwa-1992/studio_lt.py.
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
    # Shorts: jedna jednostka, najwyżej 60 s (Podręcznik → Publikacja, „Shortsy”); w próbce otwarć stoją oba otwarcia
    "tempo": {"minSeconds": 45, "maxSeconds": 60, "maxVoiceShare": 0.92},
    "places": [
        {"id": "hala_podium", "name": "Palau Sant Jordi, Barcelona — podium, 8 sierpnia 1992", "note": "Granatowe tło hali, trybuny "
         "z rzędami papierowych główek i flagami, reflektory z góry, szarfa „BARCELONA 1992”, trzy maszty flag (USA, Chorwacja, Litwa), "
         "podium 2–1–3. Pierwsze i ostatnie ujęcie (klamra).", "connects": ["mapa", "hala_boisko"]},
        {"id": "scena_b", "name": "Ciemna scena z jednym reflektorem (otwarcie B)", "note": "Tylko w otwarciu B: Sabonis z medalami."},
        {"id": "mapa", "name": "Papierowa mapa Europy Wschodniej, 1990", "note": "ZSRR jako jeden czerwony arkusz, Litwa nad Bałtykiem "
         "odrywa się i zmienia barwę na żółto-zielono-czerwoną; Moskwa, szlaban blokady."},
        {"id": "ulica_sf", "name": "Stroma ulica San Francisco, zima 1991/92", "note": "Kolorowe wiktoriańskie domy, Golden Gate we mgle, "
         "tramwaj linowy.", "connects": ["garaz"]},
        {"id": "garaz", "name": "Garaż, w którym próbują Grateful Dead", "note": "Brama rolowana, w środku perkusja, wzmacniacze, kolorowe "
         "światła; dwa podejścia: brama z ulicy i wnętrze z bliska (czek)."},
        {"id": "stragan", "name": "Stragan pod halą w Barcelonie, lipiec–sierpień 1992", "note": "Sznurek z koszulkami tie-dye, kibice, "
         "palmy, Sagrada Família w tle."},
        {"id": "hala_boisko", "name": "Palau Sant Jordi — boisko z boku", "note": "Drugie podejście do hali: kosz, tablica wyników, ławki, "
         "trybuny; półfinał (dzień) i mecz o brąz (wieczór, mocniejsze światło)."},
    ],
    "characters": [
        {"id": "litwini", "name": "Lithuanian team (Sabonis, Marčiulionis, Kurtinaitis i inni)", "role": "drużyna Litwy 1992, brąz",
         "look": "szarozielone dresy zapinane pod szyję; pod spodem koszulki tie-dye w żółci, zieleni i czerwieni z kościotrupem",
         "namedIn": [r("podium_a"), r("mapa"), r("koszulki"), r("wynik")]},
        {"id": "sabonis", "name": "Arvydas Sabonis", "role": "środkowy, 2,20 m; złoto z ZSRR w 1988, brąz z Litwą w 1992",
         "look": "najwyższa lalka, krótkie jasne włosy; czerwony dres CCCP (B), tie-dye", "namedIn": [r("podium_b")]},
        {"id": "marciulionis", "name": "Šarūnas Marčiulionis", "role": "gwiazda NBA (Golden State Warriors), zbiera pieniądze na wyjazd",
         "look": "wysoki, ciemne włosy, dres „LITHUANIA”, teczka", "namedIn": [r("drzwi")]},
        {"id": "dead", "name": "Grateful Dead", "role": "zespół rockowy z San Francisco: czek 5000 dolarów i prawo do sprzedaży koszulek",
         "look": "czterech muzyków: długie włosy, broda, gitary, perkusja — bez podobizn konkretnych osób", "namedIn": [r("podium_a"), r("garaz"), r("koniec")]},
        {"id": "dream_team", "name": "USA Dream Team", "role": "złoto 1992; półfinał 127:76", "look": "ogromni, granatowe dresy na podium, "
         "białe stroje na boisku — bez podobizn konkretnych graczy", "namedIn": [r("polfinal")]},
        {"id": "chorwaci", "name": "Croatian team", "role": "srebro 1992 (tylko na podium)", "look": "czerwone dresy z szachownicą"},
        {"id": "unified", "name": "Unified Team", "role": "reszta drużyny ZSRR w 1992; czterech graczy ze złotej drużyny 1988 "
         "(Volkov, Tikhonenko, Miglinieks, Belostenny)", "look": "czerwone stroje „UNIFIED TEAM”", "namedIn": [r("braz")]},
        {"id": "kibice", "name": "Fans in Barcelona", "role": "kupują koszulki", "look": "różne kraje, flagi USA, Hiszpanii, Niemiec"},
    ],
    "props": [
        {"id": "dresy", "name": "Kurtki dresów Litwinów", "place": "hala_podium", "seeded": r("podium_a", "zapiętych"),
         "uses": [r("podium_a", "zrywają kurtki")]},
        {"id": "koszulki", "name": "Koszulki tie-dye z kościotrupem", "seeded": r("czek", "sell its shirts"),
         "uses": [r("koszulki", "Tie-dye"), r("koniec", "tie-dye")]},
        {"id": "medal", "name": "Brązowy medal", "seeded": r("podium_a", "bronze"), "uses": [r("braz", "medal"), r("koniec", "medals")]},
        {"id": "czek", "name": "Czek na 5000 dolarów", "place": "garaz", "seeded": r("czek", "check")},
        {"id": "tablica", "name": "Tablica wyników", "place": "hala_boisko", "seeded": r("polfinal", "127–76"), "uses": [r("wynik", "82–78")]},
    ],
    "resources": [
        {"id": "kasa", "name": "Pieniądze drużyny", "note": "$0 po blokadzie → czek i koszulki", "from": r("mapa", "broke"),
         "to": r("czek", "check")},
    ],
    "rules": [
        {"id": "barwy", "name": "Barwy stron", "from": r("podium_a"), "to": r("koniec"),
         "note": "Litwa: żółty (253,185,19), zielony (0,106,68), czerwony (193,39,45) — flaga i tie-dye; ZSRR i Drużyna Zjednoczona: "
                 "czerwień ze złotem; USA: granat i biel; Chorwacja: czerwień z szachownicą."},
    ],
    "events": [],
    "threads": [
        {"id": "koszulki", "title": "Dlaczego tie-dye na podium?", "setup": [r("podium_a", "dressed")],
         "clues": [r("czek", "sell its shirts"), r("koszulki", "skeleton")], "payoff": [r("koniec", "That's why")],
         "note": "Klamra Shortsa: pierwsze i ostatnie ujęcie to to samo podium."},
        {"id": "koledzy", "title": "Dawni koledzy z ZSRR", "setup": [r("podium_b", "Soviet Union")],
         "payoff": [r("braz", "four of their old"), r("wynik", "won")]},
    ],
    "spoilers": [],
    "decisions": [
        {"id": "L1", "at": "2026-12-01", "by": "reżyser", "text": "„/short-tematy … Wybierz najlepszy · /short-nowy …” — wybór "
         "z siedmiu kandydatów należał do wykonawcy: Litwa 1992 (popyt 2,3 mln / 252 tys. / 134 tys., 0 Shortsów w tym tygodniu; "
         "docs/shortsy/kandydaci_2026-12-01.md)."},
        {"id": "L2", "at": "2026-12-01", "by": "wykonawca", "text": "Fakty: niepodległość 11.03.1990; blokada 18.04–2.07.1990; "
         "czek 5000 dolarów i prawo do sprzedaży koszulek (NBC 2012 za Snopes) — większość zysków z koszulek poszła na Atlantę 1996, "
         "więc lektor nie mówi „paid for the trip”; koszulki Grega Speirsa (sporne autorstwo — bez nazwiska w kwestii); ok. 20 000 "
         "sprzedanych w pierwszym tygodniu (McNally, 1992); półfinał 127:76; mecz o brąz 8.08.1992, 82:78 z Drużyną Zjednoczoną, "
         "w której grali Volkov, Tikhonenko, Miglinieks i Belostenny ze złotej drużyny ZSRR 1988; medale odebrane w tie-dye."},
        {"id": "L3", "at": "2026-12-01", "by": "wykonawca", "text": "Próbka otwarć (Podręcznik 12, etap 5): A „podium_a” (typ A, "
         "polecane) i B „podium_b” (typ B) stoją w rozpisce jedno po drugim do wyboru reżysera; potem zostaje jedno (dane.WYBOR), "
         "a ostatnia kwestia dostaje klamrę z wybranym (dane.KONIEC). Postacie realne bez podobizn (Dream Team, muzycy) — sylwetki "
         "i stroje, podpisy tylko przy Litwinach."},
    ],
}

BIBLIA = {
    "characters": "Litwini (Sabonis, Marčiulionis i koledzy), Grateful Dead (czterech muzyków), Dream Team, Chorwaci, Drużyna "
                  "Zjednoczona (czterech dawnych kolegów z 1988), kibice w Barcelonie.",
    "chronology": "IX 1988 Seul: złoto ZSRR z czterema Litwinami · 11.03.1990 niepodległość Litwy · 18.04–2.07.1990 blokada · "
                  "zima 1991/92 Marčiulionis szuka pieniędzy w San Francisco, Grateful Dead: czek i koszulki · VII–VIII 1992 Barcelona: "
                  "koszulki przebojem igrzysk, półfinał z USA 76:127 · 8.08.1992 brąz: 82:78 z Drużyną Zjednoczoną, medale w tie-dye.",
    "narration": "Lektor po angielsku, 3. osoba, czas przeszły, lekka ironia; Shorts: zdania pełne, prawie bez przerw. Silnik "
                 "humoru: drużyna narodowa ubrana jak na koncert rockowy; gwiazda NBA za wysoka na drzwi; zespół, który „nie wygląda "
                 "na sławny”; Dream Team spłaszcza Litwina jak kartkę; niezręczne „HI…” dawnych kolegów.",
    "visuals": "Teatr papierowy w pionie 9:16: rama z lambrekinem w barwach Litwy i zaczepką na tabliczce, pod rampą napisy na "
               "kremowym pasku. Hala z podium (klamra), mapa 1990, ulica San Francisco, garaż, stragan, boisko z boku. Znaki "
               "„à la After Effects”: wyskok z odbiciem, dymki, licznik, pierścień fali, „+1”, smuga ruchu; tie-dye jako papier "
               "barwiony w spiralę.",
    "facts": "FIBA i Land of Basketball (82:78), Wikipedia (składy 1988 i 1992, „The Other Dream Team”, blokada Litwy), Snopes 2021 "
             "za NBC Olympics 2012 (czek, licencja, garaż, 20 000 koszulek).",
    "transitions": "Zimne otwarcie bez zasuniętej kurtyny; przejścia: przelot w głąb (zoom), przetarcie, spalenie papieru, pierścień "
                   "światła; na końcu to samo podium i kurtyna uchylona jak w pierwszej klatce (pętla).",
}

WARSZTAT = {
    "pipeline": "## Technika\n\nShorts **rysowany kodem** w Pythonie jako teatr papierowy w pionie (720 × 1280 geometria), na silniku "
                "Shortsa „Zjednoczenie Włoch” (gałąź zjednoczenie-wloch): `output/litwa-1992/papier.py`, `mapa_lt.py` (mapa z lotem), "
                "`zestaw_lt.py` (rama, lalki, dekoracje, koszulki tie-dye, znaki), `scena_lt.py` (kamera, lalki z ustami w mowie, znaki "
                "„à la After Effects”), `ujecia.py` (`s_<klucz>`), `render.py` (przejścia, zimne otwarcie, arkusz, klipy, próbka, "
                "całość), `efekty_lt.py` (muzyka i efekty), `lektor_en.py` (klon), `slowa.py` (znaczniki słów).",
    "method": "## Kolejność pracy\n\n"
              "1. Karta `docs/filmy/litwa-1992/KARTA.md`, rozpiska `ujecia/dane.py`, księga `ksiega.py`.\n"
              "2. Lektor: `lektor_en.py` (klon, ziarno 42), obróbka `TEATR_TEMPO=1.14 PAUZY_SKALA=0.6`, Whisper `slowa.py`.\n"
              "3. Próbka otwarć: `render.py klipy 1,2 probki/otwarcia`, `studio_lt.py klipy probki/otwarcia`, `studio_lt.py lektor`.\n"
              "4. Po wyborze (dane.WYBOR): rysunek całości, `render.py arkusz`, `render.py calosc probki/litwa_calosc.mp4`.\n"
              "5. Dźwięk: `efekty_lt.py` (nowe brzmienie — próbka do zgody reżysera).\n"
              "6. Studio: `studio_lt.py nowy|rozwoj|plan|klipy|lektor|dzwiek`.",
    "files": [
        {"path": "docs/filmy/litwa-1992/KARTA.md", "role": "karta Shortsa"},
        {"path": "docs/filmy/litwa-1992/ujecia/dane.py", "role": "rozpiska: 10 ujęć + drugie otwarcie, kwestie EN, przejścia, kontrola_rytmu()"},
        {"path": "docs/filmy/litwa-1992/ujecia/ksiega.py", "role": "księga świata, Story Bible i warsztat"},
        {"path": "output/litwa-1992/ujecia.py", "role": "ujęcia s_<klucz>"},
        {"path": "output/litwa-1992/zestaw_lt.py", "role": "rama, lalki, dekoracje, koszulki tie-dye"},
        {"path": "output/litwa-1992/render.py", "role": "przejścia, zimne otwarcie, arkusz, klipy, próbka, całość"},
        {"path": "output/litwa-1992/studio_lt.py", "role": "projekt, plan, klipy, lektor i dźwięk do Studio"},
    ],
}

if __name__ == "__main__":
    (HERE.parent / "swiat.json").write_text(json.dumps(SWIAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE.parent / "warsztat.json").write_text(json.dumps(WARSZTAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("zapisano swiat.json i warsztat.json")
