"""Story Bible, księga świata i warsztat filmu o Jobsie i Gatesie (Studio i kontrola ciągłości)."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import ujecia  # noqa: E402

_ROWS = ujecia()
_REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in _ROWS}


def ref(klucz):
    return _REF[klucz]


def od(klucz, prolog=False):
    akt, nr = next((u[0], u[1]) for u in _ROWS if u[2] == klucz)
    return ((["d00_*"] if prolog and akt else []) + [_REF[u[2]] for u in _ROWS if u[0] == akt and u[1] >= nr]
            + [f"d{a:02d}_*" for a in sorted({u[0] for u in _ROWS}) if a > akt])


_W = HERE.parent / "warsztat.json"
WARSZTAT = json.loads(_W.read_text(encoding="utf-8")) if _W.exists() else {}

BIBLIA = {
    "premise": ("Steve Jobs i Bill Gates kłócili się prawie trzydzieści lat i wciąż do siebie dzwonili. Film pyta, dlaczego tak trudno im było "
                "po prostu porozmawiać. Odpowiedź: nie szło o kradzież, tylko o to, kto ma rację, a każdy z nich był jedynym człowiekiem, "
                "który mógł drugiemu udowodnić, że się myli."),
    "tone": ("Dowcipny teatr papierowy o dwóch upartych ludziach. Poważnie i bez gagów: list przy łóżku, „Siberia” i odejście z Apple, ogród, "
             "kuchnia, list i finał."),
    "style": ("Paper Theatre 2.5D rysowany kodem (uklad.py + papier.py + klocki.py). Strona Jobsa: morela, krem, orzech. Strona Gatesa: morska "
              "zieleń, mokry granit, świerk. Między nimi jedna czerwień: nitka telefonu. Zero wycinków z poprzednich filmów."),
    "rules": ("Bez logo Apple, Microsoft i Windows: nazwy tylko własnym krojem. Średnio 5–6,5 s na ujęcie, 1–2 akcje na słowach lektora, bez cięć "
              "w środku ujęcia. Napisy co najmniej 12 px. Każda dłoń ma właściciela w kadrze. Jedna osoba to jedna lalka w wariantach wieku."),
    "characters": ("Steve Jobs (1977–85 długie włosy i biała koszula, 1986–96 ciemna koszula, 1997–2007 czarny golf, 2011 szczupły), Bill Gates "
                   "(1981–86 blond czupryna i wielkie okulary, 1991–97 granatowy sweter, 2007–11 siwiejący w marynarce), John Sculley, ludzie Apple, "
                   "ludzie Microsoftu, badacz Xeroksa, sędzia, reporterzy, widownia."),
    "narration": ("Lektor EN, jeden narrator, spokojny i rozbawiony. Nie cytuje dosłownie tego, czego nie potwierdzają źródła: „the story goes”, "
                  "„Gates remembered”. Stanowisko: obaj mieli rację i obaj zachowywali się okropnie."),
    "humor": ("Wiodący silnik: jeden rekwizyt brany dosłownie. Czerwony telefon ze sznurka mówi to, czego bohaterowie nie mówią. Do tego po jednej "
              "cesze: Jobs wszystko prostuje o milimetr, Gates kołysze się na krześle."),
}

SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    "tempo": {"minSeconds": 40, "maxSeconds": 150, "maxVoiceShare": 0.95},
    "places": [
        {"id": "domy", "name": "Dwa domy na wzgórzach", "note": "Noc i zmierzch. Z lewej ciepły dom Jobsa, z prawej chłodny dom Gatesa, między nimi czerwona nitka.", "connects": ["sala83", "ogrod11"]},
        {"id": "sala83", "name": "Sala zespołu Maca, Apple 1983", "note": "Krem i czerwień, piracka flaga, stół, tablica.", "connects": ["domy", "pracownia83"]},
        {"id": "telewizory", "name": "Ściana telewizorów", "note": "Turkus i bursztyn ekranów na czarnym tle.", "connects": ["domy"]},
        {"id": "sypialnia11", "name": "Sypialnia Jobsa, 2011", "note": "Granat nocy, jedna ciepła lampka, koperta.", "connects": ["domy", "kuchnia11"]},
        {"id": "warsztat77", "name": "Warsztat Apple, 1977", "note": "Deski, żarówka, beżowy komputer.", "connects": ["seattle81"]},
        {"id": "seattle81", "name": "Biurowiec Microsoftu pod Seattle, 1981", "note": "Deszcz, świerki, mokry parking.", "connects": ["microsoft81"]},
        {"id": "microsoft81", "name": "Gabinet Gatesa, 1981", "note": "Morska zieleń, żaluzje, pudełka po pizzy.", "connects": ["seattle81", "hawaje83"]},
        {"id": "hawaje83", "name": "Scena na plaży, Hawaje 1983", "note": "Zachód słońca, palmy, lampiony.", "connects": ["pracownia83"]},
        {"id": "pracownia83", "name": "Pracownia inżyniera Apple, 1983", "note": "Fiolet nocy, zielona lampa, otwarty Mac.", "connects": ["pokaz83", "sala83"]},
        {"id": "pokaz83", "name": "Pokaz Windows, 1983", "note": "Czarna kotara, złote reflektory.", "connects": ["sala83"]},
        {"id": "xerox_noc", "name": "Willa bogatego sąsiada Xeroksa", "note": "Granat i srebro, księżyc, żywopłoty. Obraz z riposty, nie prawdziwe miejsce.", "connects": ["parc79"]},
        {"id": "parc79", "name": "Laboratorium Xeroksa, 1979", "note": "Pomarańczowe pufy, brąz, pionowy ekran.", "connects": ["sala83"]},
        {"id": "premiera84", "name": "Premiera Maca, 1984", "note": "Czerń i biel sceny, jeden reflektor.", "connects": ["zarzad85"]},
        {"id": "zarzad85", "name": "Sala zarządu Apple, 1985", "note": "Burgund, orzech, mosiądz.", "connects": ["syberia_zewn", "sad89"]},
        {"id": "syberia_zewn", "name": "Pusty budynek („Siberia”) z zewnątrz, 1985", "note": "Szary świt, potem żółte liście.", "connects": ["syberia", "zarzad85"]},
        {"id": "syberia", "name": "Biuro Jobsa w pustym budynku, 1985", "note": "Wielka pusta szarość, biurko w kącie.", "connects": ["syberia_zewn"]},
        {"id": "sad89", "name": "Sala sądowa, San Francisco 1989", "note": "Dąb, marmur, zielone lampy.", "connects": ["domy"]},
        {"id": "dwa_stoly", "name": "Dwa stoły pod jedną lampą", "note": "Obraz idei: zamknięta kostka kontra dyskietki dla wszystkich.", "connects": ["next"]},
        {"id": "next", "name": "Hol NeXT, 1986 (i 1993 po ciemku)", "note": "Biel, czerń, szklane schody, zegar, roślina.", "connects": ["next_pietro", "next_zewn"]},
        {"id": "next_pietro", "name": "Gabinet Jobsa nad holem, 1986", "note": "Biel, szkło, czarna kostka.", "connects": ["next"]},
        {"id": "next_zewn", "name": "Przed budynkiem NeXT, 1986", "note": "Kalifornijskie słońce, trawnik, reporterzy.", "connects": ["salon91"]},
        {"id": "salon91", "name": "Salon Jobsa, Palo Alto 1991", "note": "Prawie pusty, kanapa i lampa.", "connects": ["sklep95"]},
        {"id": "sklep95", "name": "Ulica przed sklepem o północy, 1995", "note": "Balony, reflektory, kolejka.", "connects": ["next"]},
        {"id": "studio96", "name": "Studio telewizyjne, 1996", "note": "Czerń, bordo, czerwona lampka ON AIR.", "connects": ["dwa_pokoje"]},
        {"id": "dwa_pokoje", "name": "Pokój Jobsa i pokój Gatesa naraz", "note": "Morela z lewej, morska zieleń z prawej, noc pośrodku, przez środek nitka.", "connects": ["studio96", "apple97"]},
        {"id": "apple97_zewn", "name": "Siedziba Apple tonie w trawniku, 1997", "note": "Burzowe niebo, zieleń trawy, czerwone cyfry.", "connects": ["apple97"]},
        {"id": "apple97", "name": "Biuro Jobsa w Apple, 1997", "note": "Puste półki, tablica, plątanina nitki.", "connects": ["dwa_pokoje", "boston97"]},
        {"id": "boston97", "name": "Hala w Bostonie, 1997", "note": "Czerń widowni, błękit ogromnego ekranu.", "connects": ["reklama06"]},
        {"id": "reklama06", "name": "Białe studio reklamy, 2006", "note": "Biel bez końca.", "connects": ["scena07"]},
        {"id": "scena07", "name": "Scena konferencji, 2007", "note": "Czerwone fotele, głęboki fiolet.", "connects": ["kulisy07", "ogrod11"]},
        {"id": "kulisy07", "name": "Kulisy konferencji, 2007", "note": "Skrzynie, kotary, lustro z żarówkami.", "connects": ["scena07"]},
        {"id": "ogrod11", "name": "Ogród i dom Jobsa, Palo Alto 2011", "note": "Późne słońce, jabłonie, furtka, otwarte drzwi kuchni.", "connects": ["kuchnia11"]},
        {"id": "kuchnia11", "name": "Kuchnia Jobsa, 2011", "note": "Drewno, len, światło od popołudnia do zmierzchu.", "connects": ["ogrod11", "dwa_pokoje"]},
        {"id": "biurko_gatesa11", "name": "Biurko Gatesa nocą, 2011", "note": "Morska zieleń, jedna lampa, zdjęcie z 1983.", "connects": ["sypialnia11"]},
    ],
    "characters": [
        {"name": "Steve Jobs", "aliases": ["Jobs", "Steve"], "role": "Współzałożyciel Apple i NeXT",
         "costume": "1977–85 długie włosy, biała koszula, muszka; 1986–96 ciemna koszula; 1997–2007 czarny golf, okulary; 2011 szczupły, szary sweter",
         "namedIn": od("zap_1", True)},
        {"name": "Bill Gates", "aliases": ["Gates", "Bill"], "role": "Współzałożyciel Microsoftu",
         "costume": "1981–86 blond czupryna, wielkie okulary, zielony sweter; 1991–97 granatowy sweter; 2007–11 siwiejący, marynarka",
         "namedIn": od("zap_1", True)},
        {"name": "John Sculley", "aliases": ["Sculley"], "role": "Prezes Apple", "costume": "szary garnitur, bordowy krawat, przedziałek",
         "namedIn": od("syb_winny")},
    ],
    "props": [
        {"id": "telefon", "name": "Czerwony telefon z dwóch kubków i nitki", "owner": "Steve Jobs", "place": "domy", "seeded": ref("kurtyna"),
         "uses": [ref(k) for k in ("hak_nigdy", "hak_pytanie", "sea_potrzeba", "sea_ludzie", "pyt_pytania", "wez_krzyk", "sas_zdanie", "sas_remis",
                                   "syb_telefon", "pod_grozba", "sad_pytanie", "next_dwie", "next_prosba", "next_zajety", "next_odmowa", "sma_telefon",
                                   "sma_powod", "sma_numer", "app_wojna", "app_telefon", "app_umowa", "k_furtka", "k_drzwi", "k_trzy", "k_odp", "k_koniec")]},
        {"id": "mac", "name": "Macintosh (beżowy komputer)", "owner": "Steve Jobs", "place": "sala83", "seeded": ref("sea_lot"),
         "uses": [ref(k) for k in ("sea_pokaz", "haw_randka", "pyt_pytania", "sas_remis", "mac_spadek", "syb_glosowanie", "pod_podpis")]},
        {"id": "maska", "name": "Maski włamywaczy", "owner": "Bill Gates", "place": "xerox_noc", "seeded": ref("sas_telewizor"),
         "uses": [ref("sas_remis"), ref("sad_kat")]},
        {"id": "papier_licencja", "name": "Papier z rysunkiem okna podpisany przez Apple", "owner": "John Sculley", "place": "zarzad85",
         "seeded": ref("pod_podpis"), "uses": [ref("sad_kat")]},
        {"id": "kostka", "name": "Czarna kostka (cała maszyna)", "owner": "Steve Jobs", "place": "next", "seeded": ref("next_dwie"),
         "uses": [ref(k) for k in ("next_prosba", "next_koniec", "app_powrot", "k_gates", "k_jobs")]},
        {"id": "dyskietka", "name": "Dyskietka Gatesa", "owner": "Bill Gates", "place": "dwa_stoly", "seeded": ref("next_dwie"), "uses": [ref("k_jobs")]},
        {"id": "list_billa", "name": "Koperta FROM BILL", "owner": "Bill Gates", "place": "biurko_gatesa11", "seeded": ref("hak_list"),
         "uses": [ref("k_list"), ref("k_koniec")]},
        {"id": "karton", "name": "Karton Jobsa", "owner": "Steve Jobs", "place": "syberia_zewn", "seeded": ref("syb_budynek"),
         "uses": [ref("syb_odejscie"), ref("app_powrot")]},
    ],
    "resources": [],
    "rules": [
        {"id": "r_logo", "name": "Bez logo Apple, Microsoft i Windows", "from": ref("zap_1"), "to": ref("k_koniec"),
         "note": "Nazwy firm tylko literami własnego kroju; komputery bez znaków."},
        {"id": "r_powaga", "name": "Bez gagów i akcentów muzycznych", "from": ref("k_furtka"), "to": ref("k_koniec"),
         "note": "Wyjątek: k_ale (lekki żart o dwóch „ale”). Poważne są też hak_list, syb_budynek, syb_telefon i syb_odejscie."},
    ],
    "events": [],
    "threads": [
        {"id": "t_telefon", "title": "Telefon ze sznurka: napięty → przecięty → zawiązany → niepotrzebny", "setup": [ref("kurtyna")],
         "clues": [ref(k) for k in ("wez_krzyk", "syb_telefon", "next_zajety", "sma_telefon", "app_telefon")], "payoff": [ref("k_odp")], "open": False},
        {"id": "t_zdanie", "title": "Jedno spokojne zdanie", "setup": [ref("hak_zdanie")], "clues": [ref("sas_zdanie")], "payoff": [ref("sas_telewizor")], "open": False},
        {"id": "t_kradziez", "title": "Kto ukradł telewizor?", "setup": [ref("sas_telewizor")], "clues": [ref("par_pol"), ref("pod_podpis"), ref("sad_pozew")],
         "payoff": [ref("sad_kat")], "open": False},
        {"id": "t_racja", "title": "Cała maszyna czy programy dla wszystkich", "setup": [ref("next_dwie")], "clues": [ref("w95_kolejka"), ref("next_koniec"), ref("rek_pc"), ref("k_gates")],
         "payoff": [ref("k_jobs")], "open": False},
        {"id": "t_syberia", "title": "Odesłany na „Syberię” wraca", "setup": [ref("syb_budynek")], "clues": [ref("syb_odejscie")], "payoff": [ref("app_powrot")], "open": False},
        {"id": "t_list", "title": "List przy łóżku", "setup": [ref("hak_list")], "clues": [ref("k_list")], "payoff": [ref("k_koniec")], "open": False},
        {"id": "t_hol", "title": "Hol → furtka", "setup": [ref("next_hol")], "clues": [ref("next_odmowa")], "payoff": [ref("k_drzwi")], "open": False},
    ],
    "spoilers": [
        {"pattern": r"\bXerox\b", "notBefore": ref("sas_zdanie"), "why": "Zdanie z haka zostaje tajemnicą do aktu 2"},
        {"pattern": r"\bSiberia\b", "notBefore": ref("syb_budynek"), "why": "Nazwa pada z ust Jobsa przy pustym budynku"},
        {"pattern": r"\bkitchen\b", "notBefore": ref("k_drzwi"), "why": "Otwarte drzwi kuchni to klamra holu"},
    ],
    "decisions": [
        {"id": "D1", "text": "Temat od reżysera: „robimy film o Apple idea dlaczego Steve jobs i Bill Gates ze sobą nie rozmawiali”.", "at": "2026-12-24", "by": "reżyser"},
        {"id": "D2", "text": "Dopisane na prośbę reżysera: jak Jobs się odsunął i „usunął w kąt” oraz czy Gates „nie ukradł rozwiązania”. Akt 3 „Siberia”, wyrok 179 ze 189.", "at": "2026-12-24", "by": "reżyser"},
        {"id": "D3", "text": "Źródła mówią, że do siebie dzwonili. Film prostuje założenie w haku (hak_nigdy) i pyta, dlaczego było to tak trudne.", "at": "2026-12-24", "by": "wykonawca, czeka na reżysera"},
        {"id": "D4", "text": "Idea: „Najtrudniej rozmawia się z rywalem, bo tylko on może mieć rację.” Pierwsze zdanie prologu według zasady z 15.12.", "at": "2026-12-24", "by": "wykonawca, czeka na reżysera"},
        {"id": "D5", "text": "Wulgarna odmowa Gatesa (next_odmowa) za kurtynką, bez cytatu.", "at": "2026-12-24", "by": "wykonawca, czeka na reżysera"},
    ],
}
