"""Księga świata, Story Bible i warsztat filmu o Warrenie Buffetcie (szkic B „Dom”).

  python3 -I docs/filmy/warren-buffett/ujecia/ksiega.py    — zapisuje ../swiat.json i ../warsztat.json (kopia do historii gita)
  python3 -I docs/filmy/warren-buffett/ujecia/kontrola_ksiegi.py   — kontrola ciągłości (ta sama funkcja co w Studio)

Odwołania do ujęć powstają z kluczy rozpiski (`r("b_dom", "1958")` → `d01_05~1958`), więc dopisanie ujęcia ich nie psuje,
a kotwica (słowo z opisu albo kwestii ujęcia) pilnuje, że odwołanie wskazuje właściwe ujęcie.
Miejscem pracy jest Studio (Continuity Editor → Świat / Warsztat); wgrywa je output/warren-buffett/studio_film.py.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import ujecia  # noqa: E402

_ROWS = ujecia()
_REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in _ROWS}
_TXT = {u[2]: (u[6] + " " + u[7]).lower() for u in _ROWS}


def r(klucz, kotwica=""):
    """Odwołanie do ujęcia po kluczu, z kotwicą (słowem z opisu albo kwestii tego ujęcia)."""
    assert not kotwica or kotwica.lower() in _TXT[klucz], (klucz, kotwica)
    return _REF[klucz] + (f"~{kotwica}" if kotwica else "")


def od(klucz, zapowiedz=False):
    """Ujęcia, w których wolno nazwać postać (namedIn): od ujęcia `klucz` do końca filmu — reszta jego aktu po numerach,
    dalsze akty wzorcem „dNN_*”. zapowiedz=True: także skróty zapowiedzi (d00_*), bo pokazują ujęcia z dalszej części filmu."""
    akt, nr = next((u[0], u[1]) for u in _ROWS if u[2] == klucz)
    return ((["d00_*"] if zapowiedz else []) + [_REF[u[2]] for u in _ROWS if u[0] == akt and u[1] >= nr]
            + [f"d{a:02d}_*" for a in sorted({u[0] for u in _ROWS}) if a > akt])


SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    # akty z tempa rozpiski 88–136 s (film 7:31,5, cztery akty); prolog (zapowiedź i kurtyna) to jednostka 0 w akcie 1
    "tempo": {"minSeconds": 80, "maxSeconds": 140, "maxVoiceShare": 0.85},
    "places": [
        {"id": "teatr", "name": "Teatr papierowy", "note": "Rama teatru; kurtyna startu rozsuwa się na gotowy parkiet 2008 (bez "
         "pustej sceny); bez kurtyn aktów (D3); pusta scena z reflektorem i krzesłem ze swetrem w pętli 5.",
         "connects": ["parkiet", "hala"]},
        {"id": "parkiet", "name": "Parkiet giełdy, jesień 2008", "note": "Tablice kursów migają na czerwono, papiery fruwają, "
         "fasada banku w głębi; wszyscy sprzedają, jeden starszy pan kupuje.", "connects": ["dom"]},
        {"id": "dom", "name": "Dom przy Farnam Street w Omaha", "note": "Ten sam dom w czterech epokach: 1958 w dzień (młode "
         "drzewo, huśtawka na gałęzi, kartony), 2008 nocą wśród rezydencji, które rosną w górę (sedan, limuzyny, tabliczka "
         "„$31,500”), 2008 rano (zraszacz, okno), zima 2026 o zmierzchu (śnieg na dachu, światło w oknie, parapet).",
         "connects": ["drive", "zbocze"]},
        {"id": "drive", "name": "Okienko drive-thru o poranku, 2008", "note": "Kolejka aut, para z kubków; bez logo (D5).",
         "connects": ["dom"]},
        {"id": "omaha36", "name": "Omaha, dzieciństwo", "note": "Ulica przed sklepem spożywczym dziadka w upale 1936 (skrzynka "
         "po napojach, osa); biuro maklerskie 1942 (kredowa tablica kursów, lada, ława dla klientów, urzędnik na drabince)."},
        {"id": "waszyngton", "name": "Waszyngton 1943–1944", "note": "Ulica szeregowych domów o świcie (latarnie, tor na nitce), "
         "kuchnia przy lampie ze stołem i formularzem, zakład fryzjerski z miejscem na flipper przy oknie."},
        {"id": "uczelnie", "name": "Chicago i Columbia, 1950", "note": "Pokój rozmów w Chicago (biurko, dwa krzesła, zegar, "
         "drzwi na korytarz, wentylator sufitowy); korytarz i sala wykładowa Columbii (tablica, ławy)."},
        {"id": "geico", "name": "Siedziba GEICO w Waszyngtonie", "note": "Drzwi w zimową sobotę 1951 (pusta ulica, szyld nad "
         "drzwiami, kartka „CLOSED”), biuro na szóstym piętrze (biurko przy oknie, zegar ścienny); te same drzwi w słońcu 1996, "
         "otwarte na oścież, czerwony dywan. Nazwa GEICO teatralnymi literami, bez gekona (D5).", "connects": ["hala"]},
        {"id": "wall_street", "name": "Gabinet Grahama na Wall Street, 1951", "note": "Biurko, regał, okno na ulicę z ruchem."},
        {"id": "omaha52", "name": "Omaha 1952–1964", "note": "Sala kursu przemawiania (mównica, rzędy krzeseł); małe biuro "
         "(maszyna do pisania, szpara na listy w drzwiach, dyplom kursu na ścianie od 1952); salon 1956 ze stołem kopert "
         "wspólników."},
        {"id": "mlyn", "name": "Przędzalnia Berkshire Hathaway w New Bedford", "note": "Fabryka z zewnątrz: 1962 (dym z "
         "kominów, krosna w oknach) i jesień 1967 (liście, rzadki dym — inne światło); gabinet prezesa 1964 (biurko, fotel, "
         "okno na halę z krosnami, dym cygara); hala 1985 (krosna pod płachtami, smugi światła)."},
        {"id": "firmy", "name": "Firmy Berkshire", "note": "Biuro ubezpieczalni 1967 z wielką beczką na środku; stolik "
         "w restauracji w Omaha wieczorem; fabryka czekoladek (taśma, polewarka, bez logo)."},
        {"id": "post", "name": "Redakcja i drukarnia gazety w Waszyngtonie, 1973", "note": "Prasa drukarska, stos gazet, "
         "winieta nieczytelna (D5)."},
        {"id": "sklep_b", "name": "Sklep meblowy pani B, Omaha", "note": "Hala z kanapami po horyzont (1983); ring zapaśniczy — "
         "wyobrażenie z listu (1983); ulica z dwoma sklepami naprzeciw siebie (1989–1992), szyld „MRS. B'S”."},
        {"id": "gabinet", "name": "Gabinet Buffetta w Omaha", "note": "1988 (biurko, ticker, drzwi z lewej), zima 2006 (biurko "
         "z listami, ramka ze zdjęciem rodziny, szuflada), 1.01.2026 (konfetti za oknem, kołek z płaszczem)."},
        {"id": "hala", "name": "Hala zgromadzenia akcjonariuszy", "note": "Hala pełna ludzi, stół na scenie, czerwony chodnik "
         "(od 1996); ta sama scena przy pustej sali z jednym pustym krzesłem (2023).", "connects": ["teatr"]},
        {"id": "zbocze", "name": "Długie zbocze zimą", "note": "Chłopiec W1 lepi śnieżkę; śnieżka toczy się w dół, rośnie i mija "
         "dekoracje z całego filmu, a potem wtacza się pod dom.", "connects": ["dom"]},
    ],
    "characters": [
        {"id": "buffett", "name": "Warren Buffett", "aliases": ["Buffett", "Warren"],
         "role": "inwestor z Omaha; pięć wersji wieku, zmiana tylko na skoku z datą albo za zasłoną (D7)",
         "look": "W1 chłopiec 6–16 lat (krótkie spodnie, kaszkiet) · W2 student 19–20 lat (za duża marynarka, okulary) · "
                 "W3 młody inwestor 21–34 lata (garnitur, okulary w grubych oprawkach, kapelusz) · W4 dojrzały 37–62 lata "
                 "(siwiejące skronie, szeroki krawat) · W5 starszy pan 65–96 lat (siwe włosy, krzaczaste brwi, sweter albo "
                 "garnitur)",
         "namedIn": ["d*"], "joins": r("b_zakupy", "old man from Omaha")},
        {"id": "graham", "name": "Benjamin Graham", "aliases": ["Graham"],
         "role": "autor ulubionej książki, wykładowca Columbii, prezes rady GEICO (1951); odmawia mu pracy za darmo",
         "look": "starszy wykładowca w trzyczęściowym garniturze, łysiejący, kreda w dłoni (sylwetka inna niż Buffett W2)",
         "namedIn": od("columbia"), "joins": r("columbia", "Benjamin Graham")},
        {"id": "stanton", "name": "Seabury Stanton", "aliases": ["Stanton"],
         "role": "prezes przędzalni Berkshire Hathaway (1964); w ofercie obcina 1/8 $ za akcję, zwolniony po przejęciu",
         "look": "prezes w kamizelce, w kłębach cygara; miażdży palce przy uścisku dłoni",
         "namedIn": od("stanton"), "joins": r("stanton", "mill's boss")},
        {"id": "munger", "name": "Charlie Munger", "aliases": ["Munger", "Charlie"],
         "role": "przyjaciel i wspólnik; „wspaniałe firmy po uczciwej cenie”; zmarł w 2023, „architekt Berkshire”",
         "look": "okulary w grubych oprawkach, garnitur; tabliczki „NO.” i „NOTHING TO ADD.”",
         "namedIn": od("munger"), "joins": r("munger", "Charlie Munger")},
        {"id": "blumkin", "name": "Rose Blumkin", "aliases": ["Mrs. B", "Blumkin", "pani B"],
         "role": "właścicielka sklepu meblowego w Omaha; sprzedaje go na uścisk dłoni (1983), w wieku 95 lat otwiera sklep "
                 "naprzeciwko (1989), Buffett kupuje i ten (1992)",
         "look": "drobna starsza pani na wózku elektrycznym",
         "namedIn": od("pani_b", zapowiedz=True), "joins": r("pani_b", "Rose Blumkin")},
        {"id": "abel", "name": "Greg Abel", "aliases": ["Abel"], "role": "następca na stanowisku CEO (1.01.2026)",
         "look": "mężczyzna w średnim wieku w garniturze (sylwetka inna niż Buffett W5)",
         "namedIn": od("przekazanie"), "joins": r("przekazanie", "Greg Abel")},
        {"id": "rodzina", "name": "rodzina Buffetta", "role": "dziadek ze sklepu (1936), siostra w biurze maklerskim (1942), "
         "ojciec wybrany do Kongresu, mama w kuchni (1944), żona i dzieci przy wprowadzce (1958); bez imion",
         "look": "ubrania z epoki; żona w 1958 z lampą i kluczami"},
        {"id": "wozny", "name": "woźny GEICO", "role": "wpuszcza studenta w sobotę 1951; w 1996 ten sam, siwy, rozwija przed nim "
         "czerwony dywan", "look": "uniform, miotła; w 1996 siwy"},
        {"id": "executive", "name": "pracownik GEICO z szóstego piętra", "role": "jedyny w pracy tej soboty; rozmawia z nim "
         "cztery godziny (bez nazwiska w filmie)", "look": "koszula z podwiniętymi rękawami, papiery na biurku"},
        {"id": "epizody", "name": "postacie epizodów", "role": "przechodzień (1936), makler i urzędnik na drabince (1942), kolega "
         "z flipperem i fryzjer z klientem (lata 40.), rekruter w Chicago (1950), słuchacze kursu (1952), kelner (restauracja), "
         "klienci ubezpieczalni, sprzedawca mebli, wnukowie pani B (1989), sędzia na ringu, akcjonariusze, następca",
         "look": "każda postać w kadrze z inną sylwetką (Wytyczne 1.6)"},
        {"id": "pies", "name": "pies gazeciarza", "role": "goni rower w 1943; w 1973 ten sam, już siwy, biegnie za rowerem przez "
         "redakcję", "look": "kudłaty kundel; w 1973 siwy pysk"},
        {"id": "niedzwiedz", "name": "niedźwiedź grizzly", "role": "przeciwnik na ringu z listu (1983); ucieka przed pani B",
         "look": "papierowy grizzly na tylnych łapach"},
    ],
    "props": [
        {"id": "tabliczka_dom", "name": "Tabliczka „$31,500” na trawniku", "place": "dom", "seeded": r("b_dom", "$31,500"),
         "uses": [r("cena_znasz", "$31,500")]},
        {"id": "sedan", "name": "Stary sedan", "owner": "Warren Buffett", "seeded": r("b_dom", "stary sedan"),
         "uses": [r("b_sniadanie", "sedan"), r("b_pytanie", "sedan")]},
        {"id": "sniadanie", "name": "Śniadanie z drive-thru (kanapka w torebce)", "owner": "Warren Buffett",
         "seeded": r("b_sniadanie", "kanapka"), "uses": [r("b_pytanie", "torebką śniadania")]},
        {"id": "stosik", "name": "Jeden malutki stosik (1 % majątku)", "seeded": r("b_pytanie", "malutki stosik"),
         "uses": [r("jeden_procent", "malutki stosik")]},
        {"id": "zdjecie", "name": "Zdjęcie rodziny", "seeded": r("b_dom", "zdjęcie młodej rodziny"),
         "uses": [r("jeden_procent", "zdjęciem rodziny")]},
        {"id": "sweter", "name": "Sweter Buffetta (W5)", "owner": "Warren Buffett", "seeded": r("b_why", "w swetrze"),
         "uses": [r("zostal", "w swetrze"), r("smierc", "swetrem")]},
        {"id": "butelki", "name": "Butelki coli bez etykiet, z czerwonymi kapslami (D5)", "seeded": r("cola", "butelek"),
         "uses": [r("cola_butelki", "butelkę"), r("cola88", "butelek"), r("cwierc", "butelek"), r("tysiace", "colę"),
                  r("jeden_procent", "butelkę coli"), r("przekazanie", "butelkę coli"), r("smierc", "butelką coli")]},
        {"id": "sloik", "name": "Słoik monet", "owner": "Warren Buffett (W1)", "seeded": r("cola_butelki", "słoika"),
         "uses": [r("akcje", "słoik monet"), r("akcje2", "słoika")]},
        {"id": "rower", "name": "Rower gazeciarza", "owner": "Warren Buffett (W1)", "seeded": r("gazeciarz", "rowerze"),
         "uses": [r("podatki", "rower"), r("flipper", "dzwonek roweru"), r("post", "rowerze")]},
        {"id": "closed", "name": "Kartka „CLOSED” na sznurku", "place": "geico", "seeded": r("zamkniete", "closed"),
         "uses": [r("wozny", "closed")]},
        {"id": "miotla", "name": "Miotła woźnego", "owner": "woźny GEICO", "seeded": r("wozny", "z miotłą"),
         "uses": [r("szoste_pietro", "miotłę"), r("geico96", "miotłą")]},
        {"id": "dyplom", "name": "Dyplom kursu przemawiania na ścianie małego biura", "place": "omaha52",
         "seeded": r("dyplom", "dyplom kursu"), "uses": [r("list", "małe biuro"), r("wscieklosc", "małe biuro")]},
        {"id": "koperta", "name": "Koperta z ofertą „$11 3/8”", "seeded": r("list", "koperta wpada"),
         "uses": [r("dluto", "do koperty"), r("wscieklosc", "z koperty")]},
        {"id": "moneta", "name": "Moneta z wyciętą ósemką", "seeded": r("dluto", "monetę z wycięciem"),
         "uses": [r("wscieklosc", "moneta z wyciętą ósemką")]},
        {"id": "klinik", "name": "Klinik monety (ósemka dolara)", "owner": "Seabury Stanton", "seeded": r("dluto", "klinik monety"),
         "uses": [r("przejecie", "klinik monety")]},
        {"id": "niedopalek", "name": "Niedopałek cygara", "seeded": r("niedopalek", "niedopałek cygara"),
         "uses": [r("munger", "niedopałek"), r("wspaniale", "niedopałek")]},
        {"id": "beczka", "name": "Beczka pieniędzy ubezpieczalni (float)", "place": "firmy", "seeded": r("float", "wielkiej beczki"),
         "uses": [r("beczka", "beczki"), r("munger", "wiadro z beczki"), r("zbocze", "beczka")]},
        {"id": "pudelko", "name": "Pudełko czekoladek", "seeded": r("wspaniale", "pudełko czekoladek"),
         "uses": [r("sees", "pudełkiem czekoladek"), r("czekoladki", "pudełka czekoladek"), r("przekazanie", "czekoladkę")]},
        {"id": "tabliczka_no", "name": "Tabliczka „NO.” Mungera", "owner": "Charlie Munger", "seeded": r("wspaniale", "tabliczkę"),
         "uses": [r("krzeslo", "odwrócona tabliczka")]},
        {"id": "wozek", "name": "Wózek elektryczny pani B", "owner": "Rose Blumkin", "seeded": r("pani_b", "wózku elektrycznym"),
         "uses": [r("grizzly", "na wózku"), r("naprzeciwko", "na wózku"), r("kupil_tez", "wózkiem")]},
        {"id": "dywan", "name": "Czerwony dywan (GEICO 1996) i czerwony chodnik na zgromadzeniu", "seeded": r("geico96", "czerwony dywan"),
         "uses": [r("oracle", "czerwony"), r("tysiace", "czerwony chodnik")]},
        {"id": "magazyn", "name": "Magazyn z jego twarzą (okładka bez winiety, D5)", "seeded": r("najbogatszy_b", "magazyn z jego twarzą"),
         "uses": [r("zostal", "magazyn")]},
        {"id": "krzeslo", "name": "Puste krzesło na scenie", "place": "hala", "seeded": r("krzeslo", "puste krzesło"),
         "uses": [r("architekt", "krzesła"), r("smierc", "krzesło")]},
        {"id": "sniezka", "name": "Śnieżka", "seeded": r("kula", "lepi śnieżkę"), "uses": [r("zbocze", "śnieżkę"), r("b_koniec", "śnieżka")]},
    ],
    "resources": [],
    "rules": [],
    "events": [],
    "threads": [
        {"id": "pytanie", "title": "Dlaczego obiecał oddać ponad 99 %? (hak)",
         "setup": [r("tytul", "where did all that money go"), r("b_pytanie", "give away"), r("b_why", "why")],
         "clues": [r("cena_znasz", "already know the price")],
         "payoff": [r("rozdaje_b", "pledged"), r("jeden_procent", "one percent")],
         "note": "Pytanie haka (szkic B) wraca w akcie IV: przyrzeczenie z 2006 i powód z listu do Giving Pledge (GP) — więcej niż "
                 "1 % nie uczyniłoby rodziny szczęśliwszą."},
        {"id": "dom", "title": "Dom za 31 500 $", "setup": [r("zap_dom", "first house"), r("b_dom", "thirty-one thousand five hundred")],
         "clues": [r("dom_b", "five-bedroom house"), r("cena_znasz", "price"), r("najbogatszy_b", "richest man")],
         "payoff": [r("zostal", "stayed put"), r("b_koniec", "third best investment")],
         "note": "Klamra filmu: dom w zapowiedzi i haku, kupno w 1958 („You already know the price”), najbogatszy na świecie "
                 "zostaje w domu, puenta: trzecia najlepsza inwestycja (obrączki to dwie pierwsze)."},
        {"id": "gazeta", "title": "Gazeta, którą roznosił", "setup": [r("gazeciarz", "delivered newspapers")],
         "payoff": [r("post", "delivered as a boy")]},
        {"id": "pies", "title": "Pies goni rower (gag powracający)", "setup": [r("gazeciarz", "pies wyskakuje")],
         "payoff": [r("post", "ten sam pies")], "note": "W 1973 ten sam pies, już siwy, biegnie za chłopcem z 1943."},
        {"id": "cola", "title": "Cola wraca", "setup": [r("cola", "already in business"), r("cola_butelki", "Coca-Cola")],
         "payoff": [r("cola88", "drink he'd sold at six"), r("cwierc", "one-quarter Coca-Cola")],
         "note": "W 1988 w drzwiach gabinetu staje chłopiec z 1936 z sześciopakiem; dalej butelka coli jako znak Buffetta aż do "
                 "pustego krzesła (rekwizyt „butelki”)."},
        {"id": "drzwi", "title": "Zamknięte drzwi GEICO wracają (pętla 4)",
         "setup": [r("geico_drzwi", "insurance company"), r("zamkniete", "door was locked")],
         "clues": [r("wozny", "janitor"), r("szoste_pietro", "four hours")], "payoff": [r("geico96", "that Saturday")],
         "note": "W 1951 lektor nie mówi „GEICO” (spoiler), nazwa pada w 1996 przy tych samych drzwiach i tym samym woźnym."},
        {"id": "mlyn_tonie", "title": "Co nie dało tonącemu młynowi go zatopić? (pętla 2)",
         "setup": [r("m200", "mistake"), r("tonie", "sinking mill")],
         "payoff": [r("mlyn_traci", "insurance company"), r("float", "float"), r("beczka", "invested")]},
        {"id": "mlyn", "title": "Młyn od niedopałka do zamknięcia (1962–1985)", "setup": [r("berkshire", "textile mill")],
         "clues": [r("niedopalek", "cigar butts"), r("tonie", "sinking mill"), r("mlyn_traci", "losing mill")],
         "payoff": [r("koniec_mlyna", "shut down the mills")]},
        {"id": "osemka", "title": "Ósemka dolara: zemsta, która kosztowała 200 mld $",
         "setup": [r("stanton", "sell his shares"), r("umowa", "eleven and a half")],
         "clues": [r("list", "three-eighths"), r("dluto", "chiseled"), r("wscieklosc", "Buffett mad")],
         "payoff": [r("przejecie", "fired the boss"), r("m200", "two-hundred-billion-dollar mistake")],
         "note": "Fakty: BRK-14, CNBC-10. Lektor nie podaje daty przejęcia (maj 1965); „twenty years after the takeover” liczy "
                 "od 1965."},
        {"id": "uscisk", "title": "Uścisk dłoni wraca", "setup": [r("umowa", "uścisk dłoni")], "payoff": [r("pani_b", "uścisk dłoni")],
         "note": "Stanton miażdży mu palce i łamie słowo (1964); pani B miażdży mu palce i dotrzymuje (1983) — gag „palce jak "
                 "wachlarz, drugi raz w życiu”."},
        {"id": "idea", "title": "Od dolara za 40 centów do wspaniałych firm", "setup": [r("graham", "forty cents")],
         "clues": [r("niedopalek", "cigar butts"), r("munger", "stop hunting")],
         "payoff": [r("wspaniale", "wonderful businesses at fair prices"), r("czekoladki", "paying him back")]},
        {"id": "munger", "title": "Munger: od stolika w restauracji do pustego krzesła", "setup": [r("munger", "Charlie Munger")],
         "clues": [r("wspaniale", "wonderful businesses"), r("tysiace", "nothing to add")],
         "payoff": [r("krzeslo", "Charlie Munger died"), r("architekt", "architect of Berkshire")]},
        {"id": "pani_b", "title": "Pani B: rywalka, której nie da się pokonać", "setup": [r("pani_b", "Rose Blumkin")],
         "clues": [r("grizzly", "wrestle grizzlies"), r("naprzeciwko", "rival store")], "payoff": [r("kupil_tez", "that one too")]},
        {"id": "krzeslo", "title": "Puste krzesło: Munger (2023), potem Buffett (2026)", "setup": [r("krzeslo", "puste krzesło")],
         "payoff": [r("smierc", "krzesło ze swetrem")], "note": "Powaga: bez gagu i bez muzycznego akcentu w obu ujęciach."},
        {"id": "cierpliwosc", "title": "Cierpliwość: lekcja z 1942 wraca jako długie zbocze",
         "setup": [r("akcje2", "shot up without him"), r("cierpliwosc", "patience")], "payoff": [r("zbocze", "really long hill")]},
        {"id": "sniezka", "title": "Śnieżka z zapowiedzi", "setup": [r("zap_kula", "śnieżka toczy się")],
         "payoff": [r("kula", "snowball"), r("zbocze", "really long hill"), r("b_koniec", "śnieżka ze zbocza")],
         "note": "W zapowiedzi śnieżka jest tylko obrazem; cytat pada w zakończeniu, a śnieżka ze zbocza wtacza się pod dom."},
    ],
    "spoilers": [
        {"pattern": r"\b(Buffett|Warren)\b", "notBefore": r("cola", "Warren Buffett"),
         "why": "Hak mówi „one old man from Omaha”; nazwisko pada dopiero w akcie I, przy chłopcu z colą (z podpisem)."},
        {"pattern": "Berkshire", "notBefore": r("berkshire", "Berkshire Hathaway"), "why": "Nazwa młyna pada przy pierwszym zakupie (1962)."},
        {"pattern": r"Munger|Charlie", "notBefore": r("munger", "Charlie Munger"), "why": "Munger wchodzi w restauracji (akt III)."},
        {"pattern": "GEICO", "notBefore": r("geico96", "GEICO"),
         "why": "W 1951 lektor mówi „an insurance company Graham chaired”; nazwa pada w pętli drzwi (1996), żeby widz połączył "
                "obie sceny."},
        {"pattern": "Oracle", "notBefore": r("oracle", "Oracle of Omaha"), "why": "Przydomek pada przy zgromadzeniu (akt IV)."},
        {"pattern": "Buffett died", "notBefore": r("smierc", "died"), "why": "Śmierć Buffetta tylko w pętli 5, po pożegnaniu "
         "Mungera i przekazaniu firmy."},
        {"pattern": "snowball", "notBefore": r("kula", "snowball"), "why": "Cytat o śnieżce zamyka film."},
        {"pattern": r"third best|wedding ring", "notBefore": r("b_koniec", "third best"),
         "why": "Puenta: dom to trzecia najlepsza inwestycja, dwie pierwsze to obrączki."},
    ],
    "decisions": [
        {"id": "D1", "at": "2026-12-07", "by": "reżyser", "text": "Szkic B „Dom”. Reżyser: „Co lepsze b czy hak z a i Reszta b”, "
         "potem „Weź ten co będzie się lepiej ogladal”. Dowód wyboru: KARTA.md, sekcja 3."},
        {"id": "D2", "at": "2026-12-08", "by": "reżyser", "text": "„To przy takiej długości musi być co najmniej 80 ujęć” — wybór "
         "„Krótszy tekst, ok. 7:30”: 86 ujęć (zapowiedź 10, kurtyna 1, ciało 75), 7:31,5, tekst lektora 839 słów (o 85 krótszy "
         "od szkicu, każda kwestia pełnym zdaniem). Cięcia tekstu: ROZPISKA.md (ZMIANY_TEKSTU w dane.py)."},
        {"id": "D3", "at": "2026-12-08", "by": "wykonawca", "text": "Pauza po kwestii 1,0 s i bez kurtyn aktów: film krótszy niż "
         "8 min (wzór: Joulupukki D7, analiza Gemini — bez martwych sekund); akt zaczyna twarde cięcie z zawieszką daty. "
         "Pytania i powaga 1,3 s (b_why, tonie, krzeslo, architekt, smierc), puenta 0,6 s i twarde cięcie."},
        {"id": "D4", "at": "2026-12-08", "by": "wykonawca", "text": "Uwaga kontroli „lektor w 100% ujęć” (waga 1) jest świadoma, "
         "jak w Joulupukki (D5): cisza mieszka w pauzie po kwestii i w gagu (Wytyczne 1.9); bez słów są tylko skróty zapowiedzi."},
        {"id": "D5", "at": "2026-12-07", "by": "wykonawca", "text": "Bez logo i firmowych krojów (KARTA.md, sekcja 2, zasady "
         "obrazu): butelki coli z czerwonym kapslem bez napisu, drive-thru bez logo, GEICO samą nazwą teatralnymi literami (bez "
         "gekona), okładka magazynu bez winiety, tytuł gazety zwykłymi literami albo nieczytelny; prawdziwe osoby jako papierowe "
         "lalki z cechami, bez zdjęć. Wymowa dla lektora: GEICO = „guy-co”."},
        {"id": "D6", "at": "2026-12-08", "by": "wykonawca", "text": "Fakty w kwestiach sprawdzone z tabelą faktów (KARTA.md, "
         "sekcja 2): pierwsze akcje w wieku 11 lat (BRK-26), zeznanie podatkowe z rowerem w wieku 14 lat (BRK-26, PBS), Forbes "
         "2008 (NPR, CNBC), przekazanie funkcji CEO Gregowi Ablowi 1.01.2026 (PBS, BRK-26), śmierć 1.12.2026 w wieku 96 lat "
         "(BRK-26). Lektor nie podaje daty przejęcia młyna (maj 1965, BRK-14)."},
        {"id": "D7", "at": "2026-12-08", "by": "wykonawca", "text": "Pięć wersji Buffetta (W1–W5, SZKICE.md); wiek zmienia się "
         "tylko na skoku z datą albo za zasłoną, raz na wersję: W5→W1 w cola, W1→W2 w harvard, W2→W3 w carnegie, W3→W4 "
         "w mlyn_traci, W4→W5 w geico96, W5→W1 w kula, W1→W5 w b_koniec (Wytyczne 1.35)."},
    ],
}

BIBLIA = {
    "characters": "Warren Buffett w pięciu wersjach wieku: W1 chłopiec 6–16 lat (krótkie spodnie, kaszkiet), W2 student 19–20 "
                  "(za duża marynarka, okulary), W3 młody inwestor 21–34 (garnitur, okulary w grubych oprawkach, kapelusz), W4 "
                  "dojrzały 37–62 (siwiejące skronie, szeroki krawat), W5 starszy pan 65–96 (siwe włosy, krzaczaste brwi, sweter "
                  "albo garnitur). Benjamin Graham (wykładowca, łysiejący, z kredą), woźny GEICO (z miotłą; w 1996 siwy), pracownik "
                  "GEICO z szóstego piętra, Seabury Stanton (kamizelka, cygaro), Charlie Munger (okulary, tabliczki „NO.” i "
                  "„NOTHING TO ADD.”), Rose Blumkin — pani B (drobna, na wózku elektrycznym), Greg Abel. Rodzina bez imion: "
                  "dziadek, siostra, ojciec, mama, żona i dzieci. Pies gazeciarza (w 1973 siwy), niedźwiedź z ringu. Jedna postać "
                  "= jedna lalka; dwie postacie w kadrze to różne sylwetki (Wytyczne 1.6).",
    "chronology": "30.08.1930 urodzony w Omaha · 1936 cola ze sklepu dziadka · 1942 pierwsze akcje (trzy), sprzedane za wcześnie · "
                  "1942 ojciec wybrany do Kongresu, 1943 Waszyngton, gazety przed świtem · 1944 pierwsze zeznanie podatkowe (rower) · flipper "
                  "w zakładzie fryzjerskim · 1950 odrzucony przez Harvard, przyjęty na Columbię (Graham) · 1951 sobota w GEICO, "
                  "praca za darmo — odmowa · 1952 kurs przemawiania · 1956 spółka (100 $ własnych) · 1958 dom za 31 500 $ · 1962 "
                  "akcje przędzalni Berkshire Hathaway · 1964 Stanton i 1/8 $ · maj 1965 przejęcie · 1967 ubezpieczalnia (float) · "
                  "Munger: wspaniałe firmy · 1972 See's Candies · 1973 Washington Post · 1983 pani B · 1985 koniec młyna · 1988 "
                  "Coca-Cola · 1989 pani B naprzeciwko, 1992 kupuje i ten sklep · 1996 całe GEICO · Wyrocznia z Omaha, "
                  "zgromadzenia · 2006 przyrzeczenie oddania majątku · marzec 2008 najbogatszy na świecie (Forbes) · jesień 2008 "
                  "krach i zakupy · 2023 śmierć Mungera · 1.01.2026 Greg Abel CEO · 1.12.2026 śmierć Buffetta.",
    "narration": "Lektor EN, klon głosu autora, przepis teatru (TEMPO_EN 2,64 słowa/s do pierwszego nagrania), jedno podejście na "
                 "kwestię; GEICO = „guy-co”. Pełne zdania z łącznikami; ujęcie = kwestia + 1–4 wydarzenia na słowach, gag w pauzie "
                 "po kwestii. Hak bez nazwiska („one old man from Omaha”), nazwisko pada w akcie I. Liczby słownie (SLOWNIE), "
                 "łącznik dzieli słowo tak, jak mówi lektor.",
    "visuals": "Teatr papierowy rysowany kodem na silniku teatru (output/warren-buffett), dekoracje i lalki własne (Wytyczne "
               "1.33): Omaha, Waszyngton, Chicago, Nowy Jork, New Bedford; dom przy Farnam Street w czterech epokach; co najmniej "
               "8 dekoracji na 2 minuty, ruch od pierwszej klatki w każdej dekoracji; bez logo i firmowych krojów (D5).",
    "facts": "Źródła w karcie filmu (KARTA.md, sekcja 2) i w Studio (fakty i źródła): listy do akcjonariuszy Berkshire (BRK-83, "
             "BRK-95, BRK-10, BRK-14, BRK-23), komunikat Berkshire z 1.12.2026 (BRK-26), CNBC-10, list do Giving Pledge (GP), AP, "
             "PBS NewsHour, Fortune, NPR, CNBC, film HBO „Becoming Warren Buffett” (za Money i VOA), Wikipedia.",
    "transitions": "Zapowiedź 6,1 s (10 skrótów, lektor od 0,2 s) → kurtyna startu rozsuwa się na gotowy parkiet 2008 → hak "
                   "(krach, dom, śniadanie, pytanie „Why?”) → akty bez kurtyn: twarde cięcie z zawieszką daty; na każdym skoku "
                   "łącznik (przedmiot, kierunek, data); puenta: ten sam dom, obrączki na parapecie, twarde cięcie zaraz po błysku.",
}

WARSZTAT = json.loads((HERE.parent / "warsztat.json").read_text(encoding="utf-8"))
for f in [{"path": "docs/filmy/warren-buffett/ujecia/dane.py", "role": "rozpiska (szkic B · Dom, 86 ujęć, 7:31,5): akty, sceny, "
           "beaty, ujęcia, kwestie EN, ciągłość ujęć; kontrola_rytmu()"},
          {"path": "docs/filmy/warren-buffett/ujecia/gen_dane.py", "role": "generator rozpiski ze szkicu B (uruchomiony raz; "
           "od tej chwili jedynym źródłem jest dane.py)"},
          {"path": "docs/filmy/warren-buffett/ujecia/buduj.py", "role": "ROZPISKA.md z dane.py (--krotko: krótka lista ujęć)"},
          {"path": "docs/filmy/warren-buffett/ROZPISKA.md", "role": "rozpiska do czytania: ujęcia, kwestie, długości, cięcia tekstu"},
          {"path": "docs/filmy/warren-buffett/ujecia/ksiega.py", "role": "księga świata, Story Bible i warsztat"},
          {"path": "docs/filmy/warren-buffett/ujecia/kontrola_ksiegi.py", "role": "kontrola ciągłości księgi bez Studio (ta sama "
           "funkcja co POST /continuity/check) i zwroty wspólne z innymi filmami kanału"}]:
    if f["path"] not in [x["path"] for x in WARSZTAT["files"]]:
        WARSZTAT["files"].append(f)

if __name__ == "__main__":
    (HERE.parent / "swiat.json").write_text(json.dumps(SWIAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (HERE.parent / "warsztat.json").write_text(json.dumps(WARSZTAT, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("zapisano swiat.json i warsztat.json")
