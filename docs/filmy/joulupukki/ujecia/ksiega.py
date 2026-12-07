"""Księga świata, Story Bible i warsztat filmu o Joulupukki — „Before Santa, a Goat Knocked on Your Door”.

  python3 -I docs/filmy/joulupukki/ujecia/ksiega.py    — zapisuje ../swiat.json i ../warsztat.json (kopia do historii gita)

Odwołania do ujęć powstają z kluczy rozpiski (`r("b_prog", "horns")` → `d01_03~horns`), więc dopisanie ujęcia ich nie psuje.
Miejscem pracy jest Studio (Continuity Editor → Świat / Warsztat); wgrywa je output/joulupukki/studio_film.py.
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
    # akty z tempa rozpiski 71–106 s (film ok. 5:40 — test krótszego filmu, Gemini 2.12); prolog to jednostka 0 w akcie 1
    "tempo": {"minSeconds": 45, "maxSeconds": 120, "maxVoiceShare": 0.85},  # 45 s: akt III krótki z wyboru (D7, Gemini 3.12)
    "places": [
        {"id": "teatr", "name": "Teatr papierowy", "note": "Rama teatru; scena przedzielona w pół (Myra | śnieg) w akcie II; "
         "kurtyny aktów z pytaniami.", "connects": ["dom_dzis", "wies"]},
        {"id": "dom_dzis", "name": "Dzisiejszy fiński dom w Wigilię", "note": "Pokój z choinką, stół z garnkiem grzanego wina, "
         "drzwi wejściowe; z zewnątrz świeczki w oknach i zamieć. Te same drzwi w haku i w puencie.", "connects": ["wies"]},
        {"id": "wies", "name": "Fińska wieś, XIX w.", "note": "Droga o zmierzchu, obora przy latarni, chata z drzwiami i latarnią, "
         "izba ze stołem, beczką i dzbanem (bez kufli — D2), podwórze z drwami i saniami, zamarznięte jezioro z zorzą.",
         "connects": ["dom_dzis"]},
        {"id": "myra", "name": "Myra, IV w.", "note": "Port w słońcu, nocna uliczka z domem ubogiego ojca, wnętrze z paleniskiem "
         "i pończochami, kościół z sarkofagiem nocą."},
        {"id": "sobor", "name": "Sala soboru", "note": "Ławy biskupów, kolumny (legenda o policzku)."},
        {"id": "ameryka", "name": "Ameryka XIX w.", "note": "Dachy Nowego Jorku z kominami nocą, obóz Unii w śniegu (Nast przy desce)."},
        {"id": "ulica30", "name": "Miasto lat 30.", "note": "Ulica z plakatami Mikołaja i tramwajem — bez znaków towarowych."},
        {"id": "dom1900", "name": "Finlandia ok. 1900–1920", "note": "Sala szkolna z zabawą gwiazdkową (ok. 1920)."},
        {"id": "laponia", "name": "Laponia", "note": "Fjeldy z Korvatunturi w kształcie ucha (dzień — radio 1927 zjeżdża nad nie na nitce; zmierzch), koło podbiegunowe "
         "latem 1950 (budowa chaty), wioska Mikołaja zimą nocą z pocztą."},
        {"id": "ulica_dzis", "name": "Ulica w zachodniej Finlandii, 13 stycznia", "note": "Dzień, domy z drzwiami, dzieci w rogach."},
        {"id": "gavle", "name": "Gävle, Szwecja", "note": "Plac nocą, olbrzymi kozioł ze słomy z czerwonymi wstążkami."},
    ],
    "characters": [
        {"id": "koziol", "name": "the goat (nuuttipukki)", "aliases": ["goat", "goats", "Joulupukki"],
         "role": "przebrany za kozła młody mężczyzna z XIX w.; w haku wchodzi w dzisiejszy dom",
         "look": "kożuch na lewą stronę, maska z kory brzozowej, rogi, czasem witka z sauny jako ogon; kij do walenia w drzwi",
         "namedIn": ["d*"], "joins": r("b_prog", "horns")},
        {"id": "koziol2", "name": "drugi i trzeci kozioł", "role": "kompani: wysoki i najmniejszy (rogi założone tyłem — gag)",
         "look": "jak kozioł, inne sylwetki i maski (Wytyczne 1.6)"},
        {"id": "rodzina_dzis", "name": "dzisiejsza fińska rodzina", "role": "dziewczynka (otwiera drzwi), chłopiec, mama, tata",
         "look": "swetry w nordyckie wzory, tata z miotłą w haku; w puencie ta sama rodzina"},
        {"id": "gospodarz", "name": "gospodarz i gospodyni XIX w.", "role": "otwierają kozłom, gonią je miotłą; gospodarz rozpoznaje "
         "sąsiada pod maską (MATTI?!)", "look": "lniane koszule, kamizelka, chusta"},
        {"id": "mikolaj", "name": "Nicholas of Myra", "aliases": ["Nicholas", "Saint Nicholas", "bishop"],
         "role": "biskup Miry w IV w.", "look": "mitra, ornat, pastorał, siwa broda", "namedIn": ["d*"],
         "joins": r("myra", "Nicholas")},
        {"id": "ojciec", "name": "ubogi ojciec i trzy córki", "role": "legenda o posagu", "look": "łatana tunika; trzy córki różnego "
         "wzrostu"},
        {"id": "marynarze", "name": "sailors from Bari", "role": "zabierają kości (1087)", "look": "czerwone czapki, worki, łódź"},
        {"id": "santa_us", "name": "Santa Claus (American)", "aliases": ["Santa", "Santa Claus"], "role": "Mikołaj z wiersza, Nasta "
         "i reklam", "look": "biskup jednym szarpnięciem przełącza się na czerwony płaszcz („became Santa Claus”, skrót aktu III); u Nasta pękatszy i weselszy",
         "namedIn": ["d*"]},
        {"id": "nast", "name": "Thomas Nast", "role": "rysownik Harper's Weekly", "look": "wąsy, kamizelka, deska kreślarska",
         "joins": r("oboz", "Thomas Nast")},
        {"id": "markus", "name": "Uncle Markus", "aliases": ["Markus Rautio"], "role": "prowadzący radiową godzinę dla dzieci (1927)",
         "look": "okulary, muszka, mikrofon", "joins": r("korva", "Uncle Markus")},
        {"id": "eleanor", "name": "Eleanor Roosevelt", "role": "gość na kole podbiegunowym 1950",
         "look": "płaszcz, kapelusz z rondem, sznur pereł", "joins": r("roosevelt", "Eleanor Roosevelt")},
        {"id": "joulupukki", "name": "Joulupukki", "role": "dzisiejszy fiński Mikołaj", "look": "czerwony płaszcz z futrem, worek, "
         "laska; pod czapką dwa małe rogi (tylko w puencie)", "namedIn": ["d*"]},
        {"id": "dzieci_kozly", "name": "dzieci-kozły 13 stycznia", "role": "dzisiejsi nuuttipukki", "look": "papierowe rogi, kożuszki"},
    ],
    "props": [
        {"id": "garnek", "name": "Garnek grzanego wina", "place": "dom_dzis", "seeded": r("tytul", "garnek grzanego wina"),
         "uses": [r("b_prog", "garnka grzanego wina"), r("b_nazwa", "grzane wino"), r("b_pytanie", "garnkiem")]},
        {"id": "maska", "name": "Maska z kory brzozowej", "owner": "the goat", "seeded": r("b_prog", "masce z kory"),
         "uses": [r("stroj", "birch bark"), r("maska", "maskę z kory"), r("foto", "zasłania twarz")]},
        {"id": "beczka", "name": "Beczka i dzban", "place": "wies", "seeded": r("stol", "dzban"), "uses": [r("stol", "beczkę")]},
        {"id": "sakiewka", "name": "Sakiewki ze złotem", "owner": "Nicholas", "seeded": r("zloto", "gold"),
         "uses": [r("ponczochy", "sakiewka"), r("zderzenie", "sakiewka")]},
        {"id": "worek", "name": "Worek z prezentami", "seeded": r("futro", "worek"), "uses": [r("grzeczne", "workiem")]},
        {"id": "tabliczka", "name": "Tabliczka JOULUPUKKI", "seeded": r("b_nazwa", "JOULUPUKKI"), "uses": [r("nazwa", "JOULUPUKKI")]},
    ],
    "resources": [],
    "rules": [],
    "events": [],
    "threads": [
        {"id": "pukanie", "title": "Puk, puk — te same drzwi", "setup": [r("b_wigilia", "knocks")],
         "clues": [r("drzwi", "pounding"), r("zderzenie", "door")], "payoff": [r("puk", "knocks"), r("b_koniec", "knocks")],
         "note": "Klamra filmu (szkic B): pukanie w Wigilię w haku, kozły walące w drzwi, święty przez okno a kozioł przez drzwi, "
                 "Joulupukki puka do tych samych drzwi w puencie."},
        {"id": "pytanie", "title": "Jak chciwy kozioł stał się najmilszym gościem roku", "setup": [r("b_pytanie", "kindest visitor")],
         "clues": [r("koniec1", "gift-giver"), r("futro", "giving")], "payoff": [r("nazwa", "Christmas goat")]},
        {"id": "nazwa", "title": "Imię, które wciąż znaczy kozioł", "setup": [r("b_nazwa", "Joulupukki")],
         "clues": [r("koniec3", "goat")], "payoff": [r("nazwa", "Christmas goat")]},
        {"id": "okno", "title": "Święty przez okno", "setup": [r("zloto", "window")], "clues": [r("ponczochy", "przez okno")],
         "payoff": [r("zderzenie", "window")]},
        {"id": "wino", "title": "Grzane wino bez alkoholu — „he's driving the sleigh” (gag powracający, D2, D6)",
         "setup": [r("b_prog", "ALCOHOL-FREE")], "clues": [r("b_pytanie", "DRIVING THE SLEIGH"), r("korva", "MULLED WINE"),
                                                           r("nuutti_dzis", "glögi")],
         "payoff": [r("nazwa", "ALCOHOL-FREE")]},
        {"id": "rogi", "title": "Rogi pod czapką", "setup": [r("koniec3", "cienia wyrastają rogi")], "clues": [r("puk", "cień z rogami")],
         "payoff": [r("b_koniec", "horns")]},
    ],
    "spoilers": [
        {"pattern": "Korvatunturi", "notBefore": r("korva", "Korvatunturi"), "why": "Adres Mikołaja pada dopiero przy radiu 1927."},
        {"pattern": "Roosevelt", "notBefore": r("roosevelt", "Roosevelt"), "why": "Wizyta 1950 otwiera akt IV."},
    ],
    "decisions": [
        {"id": "D1", "at": "2026-12-02", "by": "reżyser", "text": "Szkic B „Puk, puk”. Reżyser: „Ja bym wziął B a te piwo zamienił "
         "na grzane wino” — po ocenie Gemini: „Najlepiej wypada B (ewentualnie z krótkim nawiązaniem do Gävle jako jednego "
         "z przykładów, jeśli nie rozciągnie to startu)”. Gävle zostaje jako jedno ujęcie w akcie IV, nie na starcie."},
        {"id": "D2", "at": "2026-12-02", "by": "reżyser i wykonawca", "text": "Grzane wino zamiast piwa: w scenach dzisiejszych "
         "(hak w dzisiejszym domu, gagi „MULLED WINE!”, dziecięce glögi 13 stycznia, miniatura). W kwestiach o XIX w. lektor "
         "mówi „something to drink”, a na obrazie z XIX w. są dzban i beczka: źródła mówią o osadzie piwa (Public Domain Review), "
         "a glögi przyszło do Finlandii ok. 1900 i stało się zwyczajem w każdym domu dopiero w latach 60.–70. (Wikipedia: Glögg) — "
         "grzane wino w 1800 r. byłoby nieprawdą."},
        {"id": "D3", "at": "2026-12-02", "by": "Gemini (wiążące)", "text": "Film ok. 5:30 (test krótszego filmu, Metoda — eksperyment 4), "
         "cięcie co 3–5 s, żaden kadr bez zmiany dłużej niż ok. 4–5 s, pętla co 45–60 s; zdjęcie z 1928 jako ostry akcent 1–2 s, "
         "„nie rozbijać nimi spójności papierowego teatrzyku”."},
        {"id": "D4", "at": "2026-12-02", "by": "wykonawca", "text": "Fakty: bez „bił kijem” (żadne źródło), „from the mid-1800s on… "
         "probably much older” zamiast „centuries ago”, czerwony płaszcz od Nasta (reklamy z 1931 go tylko utrwaliły — bez nazwy "
         "marki w obrazie), bez „pogański”. Legendy mówione jako legendy: złoto przez okno („Legend says”), pończochy („In later "
         "retellings”), policzek („much later legend”). Gävle 2005 — tylko liczby (30 spalonych od 1966), bez strojów podpalaczy."},
        {"id": "D6", "at": "2026-12-03", "by": "reżyser", "text": "„Bezalkoholowe, bo prowadzi sanie”: garnek glögi ma etykietę "
         "ALCOHOL-FREE (hak), kozły odjeżdżają saniami z tabliczką „HE'S DRIVING THE SLEIGH!”, a w puencie mama podaje Joulupukkiemu "
         "kubek glögi z tą samą etykietą. Do tego: „zrób dużo tych assetów, żeby się nie tak nie powtarzały” — każde pukanie to inny "
         "dom, gospodarz i kozły (pięć różnych kozłów trupy), zdjęcie z 1928 na dziennym podwórzu z innymi kozłami."},
        {"id": "D7", "at": "2026-12-03", "by": "reżyser", "text": "Analiza Gemini próbek aktów II–IV (wiążąca, reżyser: „wykonaj te analizy jego”): akt III z ośmiu scenek do trzech skoków — Ameryka (ameryka + Nast z rysunkiem i pękatym Mikołajem; drukarnia wcielona w obóz), Finlandia (futro: kozioł zamienia branie na dawanie, ale straszy; fin_zmiana wcielona), Laponia (korva: radio 1927 zjeżdża nad fjeldy; radio wcielone); przejścia aktów bez kurtyny i planszy z pytaniem — twarde cięcie na pierwsze ujęcie aktu bez budowy dekoracji; akty II–IV bez martwych sekund (pauza po kwestii 1,0 s, zmiana w kadrze co ≤ 3,5 s); jedna tabliczka naraz w pokoju i w „nazwa”; gag dzieci-kozłów bez tabliczki. Film 5:39 → 5:03. Uwaga kontroli „akt 3 trwa 52 s, poza 55–120 s” (waga 2) jest świadoma: akt III ma być krótki (Gemini: trzy mocne skoki zamiast rozdrabniania)."},
        {"id": "D5", "at": "2026-12-02", "by": "wykonawca", "text": "Uwaga kontroli „lektor w 100% ujęć” (waga 1) jest świadoma: cisza "
         "mieszka w pauzie po kwestii i w gagu, a nie w osobnych wstawkach bez słów (Wytyczne 1.9, reżyser 28.11 o „Imamie” D: "
         "„trzy ujęcia długie, nagle jedno pół sekundy”); bez słów są tylko zapowiedź i kurtyna."},
    ],
}

BIBLIA = {
    "characters": "Kozioł (nuuttipukki) — młody mężczyzna w kożuchu na lewą stronę, w masce z kory i rogach, czasem z witką z sauny "
                  "jako ogonem; dwaj kompani (wysoki, najmniejszy z rogami tyłem). Dzisiejsza fińska rodzina (dziewczynka otwiera "
                  "drzwi, chłopiec, mama z ręcznikiem, tata z miotłą). Gospodarz i gospodyni XIX w. Biskup Mikołaj z Miry (mitra, "
                  "pastorał), ubogi ojciec i trzy córki, marynarze z Bari. Amerykański Mikołaj (futro → brązowy → czerwony), Thomas "
                  "Nast, wujek Markus, Eleanor Roosevelt, Joulupukki (czerwony płaszcz, rogi pod czapką tylko w puencie), dzieci-kozły. "
                  "Jedna postać = jedna lalka; dwie postacie w kadrze to różne sylwetki (Wytyczne 1.6).",
    "chronology": "IV w. biskup Mikołaj w Mirze (legenda o złocie; policzek — późna legenda) · 1087 marynarze z Bari zabierają kości · "
                  "1823 wiersz „A Visit from St. Nicholas” · 3.01.1863 Nast „Santa Claus in Camp” · do 1886 płaszcz staje się czerwony · "
                  "połowa XIX w. pierwsze zapiski o nuuttipukki · XIX w. kozioł zaczyna przynosić prezenty · 1927 wujek Markus i "
                  "Korvatunturi · 1928 zdjęcia nuuttipukki (Kaukoranta) · lata 30. reklamy · 11.06.1950 chata dla Eleanor Roosevelt · "
                  "1966 pierwszy kozioł w Gävle · dziś: Wigilia z pukaniem, 13 stycznia dzieci-kozły.",
    "narration": "Lektor EN, klon głosu autora, przepis teatru (TEATR_TEMPO 1.06, PAUZY_SKALA 0.85), jedno podejście na kwestię. Lekka "
                 "ironia, pełne zdania z łącznikami; ujęcie = kwestia + 2–4 wydarzenia na słowach, gag w pauzie. Hak w dzisiejszym "
                 "domu, potem jedno pytanie i zawieszka „Finland, 1800s” (bez kurtyny przed aktem I). Legendy mówione jako legendy.",
    "visuals": "Teatr papierowy rysowany kodem; własne dekoracje: nordycka zima (śnieg na nitkach, zorza, świeczki w oknach), Myra "
               "w słońcu, Ameryka XIX w., Laponia. Trzy podejścia do każdej scenerii, co najmniej 4 dekoracje na 2 minuty. Kozioł "
               "z XIX w. w dzisiejszym domu — sine światło za progiem. Zdjęcie z 1928 jako błysk 1–2 s (po zgodzie).",
    "facts": "Źródła w karcie filmu (KARTA.md, sekcja 2) i w Studio (fakty i źródła): Yle, Wikipedia (Joulupukki, Yule goat, Saint "
             "Knut's Day, Korvatunturi, Gävle goat, Glögg), Public Domain Review, Britannica, St Nicholas Center, The Met, "
             "Coca-Cola (Sundblom), Santa Claus Village, thisisFINLAND.",
    "transitions": "Zapowiedź 6 s (10 skrótów) → kurtyna startu → hak w dzisiejszym domu → pytanie, ściemnienie, zawieszka "
                   "„Finland, 1800s” → akt I bez kurtyny; kurtyny z pytaniami przed aktami II–IV; ściemnienie przy zmianie miejsca "
                   "w akcie; puenta: te same drzwi, rogi pod czapką, twarde cięcie.",
}

WARSZTAT = json.loads((HERE.parent / "warsztat.json").read_text(encoding="utf-8"))
for f in [{"path": "docs/filmy/joulupukki/ujecia/dane.py", "role": "rozpiska (szkic B, grzane wino): akty, sceny, ujęcia, kwestie EN; "
           "kontrola_rytmu() z zasadą Gemini (≤ 4,5 s bez zmiany)"},
          {"path": "docs/filmy/joulupukki/ujecia/ksiega.py", "role": "księga świata, Story Bible i warsztat"}]:
    if f["path"] not in [x["path"] for x in WARSZTAT["files"]]:
        WARSZTAT["files"].append(f)

if __name__ == "__main__":
    (HERE.parent / "swiat.json").write_text(json.dumps(SWIAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE.parent / "warsztat.json").write_text(json.dumps(WARSZTAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("zapisano swiat.json i warsztat.json")
