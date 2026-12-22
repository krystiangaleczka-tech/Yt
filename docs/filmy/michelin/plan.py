"""Etapy 3–4 filmu o Brasie: plan miejsc i pierwsze 3 minuty (Podręcznik → Metoda 3–4, Rytm 7, Szybka pracownia 6, Wytyczne 1.33 i 1.35).

  python3 docs/filmy/michelin/plan.py     → PLAN_MIEJSC.md, PIERWSZE_3_MINUTY.md, PALETY.png; kod 1 przy błędach

Kwestie, czasy i plany kamery bierze z zatwierdzonego szkicu A (szkice/warianty.py), więc nie da się ich tu rozjechać.
Odsłona = to samo miejsce w innym świetle, układzie albo stanie (parametr sceny w jednym pliku miejsca).
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "szkice"))
import buduj_szkice as B  # noqa: E402

RUCH = {"naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda", "szarp": "szarpnięcie", "stat": "stoi"}
OKNO, MAX_CIAG, KONIEC_CZESCI = 120, 30.0, 180.0
DE_BLAD, DE_UWAGA = 8.0, 10.0  # po narysowaniu błąd < 4, uwaga < 8 (kontrola_scenografii.py); plan ma mieć zapas

# plik miejsca: (nazwa, rodzaj scenerii, plener)
MIEJSCA = {
    "kuchnia": ("Kuchnia Brasa", "Kuchnia", False),
    "blat": ("Czarny blat w kuchni, z bliska", "Kuchnia", False),
    "sala": ("Sala jadalna", "Sala", False),
    "stolik": ("Jeden stolik i szatnia", "Sala", False),
    "okno": ("Sala przy wielkim oknie", "Sala", False),
    "sien": ("Sień z drzwiami wejściowymi", "Dom Brasa", False),
    "plaskowyz": ("Płaskowyż Aubrac, dom na wzgórzu", "Płaskowyż", True),
    "trakt": ("Kredowy trakt", "Droga", True),
    "rozstaje": ("Rozstaje z drogowskazami", "Droga", True),
    "serpentyna": ("Serpentyna pod restaurację", "Droga", True),
    "mapa": ("Mapa Francji", "Mapa", False),
    "mapa_usa": ("Stół z mapą Ameryki", "Mapa", False),
    "wozownia": ("Wozownia przy willi, 1900", "Warsztat", False),
    "garaz": ("Warsztat z oponami, ok. 1919 r.", "Warsztat", False),
    "drukarnia": ("Drukarnia przewodnika", "Drukarnia i archiwum", False),
    "archiwum": ("Archiwum roczników", "Drukarnia i archiwum", False),
    "gablota": ("Sala muzealna z gablotą", "Drukarnia i archiwum", False),
    "bistro": ("Bistro, lata 20.", "Miasteczko", False),
    "rynek": ("Rynek z bistrami, 1926", "Miasteczko", True),
    "okienko": ("Biuro z okienkiem podawczym", "Biuro", False),
    "rachunki": ("Pokój rachunków", "Biuro", False),
    "gabinet": ("Drzwi i gabinet dyrektora", "Biuro", False),
    "kalendarz": ("Ściana z kalendarzem", "Kalendarz", False),
    "uliczka": ("Uliczka restauracji", "Miasto", True),
    "alzacja": ("Gospoda nad rzeką w Alzacji", "Miasto", True),
    "ratusz": ("Plac przed ratuszem", "Miasto", True),
    "teksas": ("Bulwar w Teksasie", "Miasto", True),
    "domki": ("Domki na przedmieściu", "Miasto", True),
    "scena": ("Cała scena teatru", "Teatr", False),
}

# odsłona: (plik, barwy tła / brył / akcentu, światło i pora, co stoi, rekwizyt-bohater, ujęcia)
ODSLONY = {
    "kuchnia_serwis": ("kuchnia", "#3B3B40 #A2602F #F2E6CF", "wieczór w pełni sezonu; para na ciemnej stali, miedź",
                       "długi piec, wieszak z miedzią, okap; na czole pieca zadrapania od garnków", "pęk trzech wielkich gwiazd na nitkach",
                       "hak_gwiazdy kl_gotuje"),
    "kuchnia_styczen": ("kuchnia", "#22303E #62707C #F0C46A", "styczeń 2019, po sezonie; chłodny błękit, jedna lampa",
                        "garnki do góry dnem, jeden garnek na ogniu, lodówka z wyrwaną stroną", "dwie gwiazdy spadające z sufitu",
                        "hak_powrot pow_dwie"),
    "kuchnia_chlodnia": ("kuchnia", "#BCD0D6 #7B95A0 #D8B26A", "noc; lodowe światło bije z otwartej chłodni",
                         "framuga chłodni, półki ze szronem, skrzynki warzyw", "przewodnik wielkości drzwi", "f_ta_sama"),
    "kuchnia_1999": ("kuchnia", "#E6D0A2 #8C5A3A #5C7A4A", "wiosna 1999, ranek; słońce na starym drewnie",
                     "kredens ojca, krzywy stół, wiązki ziół", "ciężki pęk gwiazd jak medal", "list_ojciec"),
    "kuchnia_lodowka": ("kuchnia", "#877654 #D6CFBA #C4572E", "wrzesień 2017, po serwisie; ciepły półmrok",
                        "kremowa lodówka, magnesy, lista zakupów", "strona wyrwana z przewodnika", "list_post"),
    "kuchnia_lato": ("kuchnia", "#DCE6C4 #8FAA6B #FBF6E4", "lato 2018; otwarte okno, zieleń i biel",
                     "zioła w doniczkach, firanka, czysty blat", "łyżka do próbowania sosu", "wol_rok"),
    "kuchnia_zawor": ("kuchnia", "#17181B #6E7276 #B33A22", "styczeń 2019, noc; prawie czerń, tylko błysk stali",
                      "sam palnik i szybkowar, reszta nieostra", "drżący zawór szybkowaru", "pow_presja"),
    "blat_koperta": ("blat", "#D3BE92 #151517 #F4EFE2", "ostra lampa; papier pakowy wypełnia czarny blat", "nóż z Laguiole, papier pakowy, sznurek",
                     "koperta z adresem TIRE COMPANY", "hak_prosba"),
    "blat_salatka": ("blat", "#23282B #F4F2EC #6C9A4A", "chłodna lampa serwisu, para z boku", "biały talerz, pęseta, srebrna pokrywa",
                     "sałatka z sześćdziesięciu listków", "list_salatka"),
    "blat_spokoj": ("blat", "#56636A #F7F4EA #7FA35A", "dzień; miękkie światło z okna na łupku", "ten sam talerz, pęseta i srebrna pokrywa, kosz pod blatem",
                    "listek w kształcie gwiazdy", "kl_spokoj"),
    "sala_swiece": ("sala", "#5A1F28 #D9A441 #F1E6D0", "wieczór w sezonie, widok z antresoli; bordo i złoto świec",
                    "kominek z lustrem, osiem stolików, każdy gość inny", "karty dań, zza których widać tylko oczy", "hak_talerze"),
    "sala_lina": ("sala", "#35131B #8E3B3F #FFE7A8", "świece przygaszone, jeden reflektor", "środek sali na wysokości stolików, lina nad obrusami",
                  "jeden talerz na linie", "list_talerz str_winni"),
    "sala_rachunek": ("sala", "#7A5646 #BFA585 #EDE2CB", "po kolacji; górne światło zapalone, brąz i przybrudzona biel",
                      "resztki, odsunięte krzesła, niskie obrusy", "rachunek, którego nikt nie chce", "z_kto_placi"),
    "stolik_ranek": ("stolik", "#ADA89D #6B4F45 #E8C27A", "szary ranek przed otwarciem", "krzesła do góry nogami na innych stolikach",
                     "chuda książeczka pod serwetą", "f_jak"),
    "stolik_stozek": ("stolik", "#120E10 #F3D998 #7A2C34", "noc; jeden stożek światła, reszta w mroku", "tylko stolik, krzesło i kotara do kuchni",
                      "puste krzesło, które się buja", "list_wizyty"),
    "stolik_szatnia": ("stolik", "#51405A #8C7A8E #D9B26A", "wieczór; śliwkowa szatnia, mosiężne haki", "rząd płaszczy, lustro, półka na kapelusze",
                       "kapelusz, a pod nim drugi kapelusz", "z_komu"),
    "stolik_swieca": ("stolik", "#1C1512 #E0A04A #F3EDE0", "noc; jedna świeca, miód i czerń", "pusty talerz, złożona serwetka, obrus do ziemi",
                      "wizytówka NOT A GHOST", "str_wizytowka str_duchy"),
    "okno_bulaj": ("okno", "#2B2420 #C9B48A #8E3B3F", "wieczór; patrzymy z ciemnej kuchni przez okrągłe okienko", "skrzydło drzwi, w okienku dwa stoliki",
                   "samotny gość, który wącha widelec", "str_para"),
    "okno_lato": ("okno", "#A9B79A #D9C58E #F7F1DF", "koniec września, popołudnie; szałwia i wyschłe trawy", "szyba na całą ścianę, ławka, kwietnik w trawie",
                  "ślad po nitce na szyi", "list_wolny"),
    "okno_zima": ("okno", "#8F9AA3 #C7CDD1 #3C3A3C", "styczeń 2019; szare, płaskie światło, bez cieni", "krzesła na stolikach, śnieg za szybą",
                  "odbicie dwóch gwiazd na ramionach", "pow_watpliwosci"),
    "sien_noc": ("sien", "#2A1E1A #6E4630 #FFD98A", "noc; jedyne światło to szpara pod drzwiami", "dębowe drzwi na wprost, łańcuch, klucz, chodnik",
                 "papierowa gwiazda w szparze", "hak_pytanie"),
    "sien_swit": ("sien", "#4A5C6B #6A5548 #D5E0E4", "zimowy świt; błękit przez świetlik", "same drzwi z bliska: zamek, klamka, łańcuch",
                  "klucz, który obraca się sam", "pow_laska"),
    "plaskowyz_swit": ("plaskowyz", "#CBD3BC #8FA08A #F5E3B5", "świt, mgła; szałwia i mleko", "łąka na wprost, dom z tyłu, niski mur z kamieni",
                       "czapka, która sama się prostuje", "hak_wolny"),
    "plaskowyz_zachod": ("plaskowyz", "#E0A458 #7A5A34 #F6DFA6", "zachód w ochrze", "dom ze szkła i kamienia na pustym wzgórzu, jedno drzewo",
                         "krowa rasy Aubrac z kartą dań", "list_bras"),
    "plaskowyz_kolejka": ("plaskowyz", "#A9B7BB #5F6F63 #F4C85E", "chłodna mgła przed otwarciem, jedno żółte okno", "koniec drogi, kamienny mur, kolejka aut",
                          "pusty żołądek na nitce przy każdym aucie", "p_ktos"),
    "plaskowyz_skrzynka": ("plaskowyz", "#7F8FA8 #E4E9EE #F2B950", "śnieg o zmierzchu", "podjazd widziany od skrzynki na listy, dom wysoko w tle",
                           "listonosz na torbie jak na sankach", "czek_zima"),
    "plaskowyz_biel": ("plaskowyz", "#F1F3F4 #CDD6DC #B08458", "styczeń 2018, południe; sama biel", "puste pole, ślady stóp, płot, dom poza kadrem",
                       "krowa, która kiwa głową", "wol_nikt"),
    "plaskowyz_noc": ("plaskowyz", "#26324E #8FA0B8 #F5C65A", "zimowa noc, księżyc", "ściana domu z jednym oknem, zaspa jak wybieg",
                      "książka w futrze i cylindrze, rachunek jak tren", "kasa_po_co"),
    "plaskowyz_odwilz": ("plaskowyz", "#C8C2AE #8A8F6A #F2F3F1", "marzec 2026, odwilż; śnieg w łatach", "próg domu z bliska, płot, mokra trawa",
                         "tabliczki 3, 0, 2, 1", "kl_licznik"),
    "plaskowyz_lato": ("plaskowyz", "#93C6DE #C9B45C #F4F1E6", "pełne lato, błękit i siano", "parking od strony drzewa z huśtawką, ślad opon po horyzont",
                       "turysta z miną, że to przypadek", "pay_plateau"),
    "trakt_wulkany": ("trakt", "#E9E2CC #3F5B44 #A9C4C2", "1900, południe; kreda i butelkowa zieleń", "pusta biała droga w głąb, wygasłe wulkany na horyzoncie",
                      "ślimak szybszy od wózka", "h1_droga"),
    "trakt_pyl": ("trakt", "#D0B688 #6F7F5A #8C3B2E", "1900, ta sama droga z boku, w chmurze pyłu", "rów, płot, słupek kilometrowy",
                  "jedyne auto, które kaszle", "h1_auta"),
    "trakt_makieta": ("trakt", "#5E7A4E #F2EAD3 #C58B3A", "1900, cień drzewa; zieleń i papier", "maska auta jak stół, na niej otwarta książka",
                      "papierowa makieta wstająca ze stron", "h1_srodek"),
    "trakt_home": ("trakt", "#BFD3DC #DCD0A8 #4C6B4F", "1900, przedwieczorny wiatr, wielkie niebo", "zakręt na wzgórzu, drogowskaz na pierwszym planie",
                   "drogowskaz HOME", "f_dom"),
    "trakt_korek": ("trakt", "#D9BE96 #5A6A7A #C8512F", "dziś, zachód; ten sam kadr co w 09", "ten sam zakręt i wulkany, korek po horyzont",
                    "burmistrz z wózkiem książek", "t_1900"),
    "rozstaje_dzien": ("rozstaje", "#8EC1DC #D8C98C #F7F3E6", "czysty dzień", "trzy słupy przy jednej drodze, każdy dalej",
                       "drogowskazy z jedną, dwiema i trzema gwiazdami", "pay_jedna pay_dwie pay_trzy"),
    "rozstaje_zmierzch": ("rozstaje", "#E8A77C #6A4A5C #F9E3B0", "zmierzch; róż i śliwka", "jeden drogowskaz oglądany od tyłu, auto z tyłu",
                          "drogowskaz jak medal, a na odwrocie strzałka", "pay_wskazowki"),
    "serpentyna_noc": ("serpentyna", "#18233C #46566B #FFE29A", "letnia noc, światła auta", "trzy zakręty jeden nad drugim, dom na szczycie",
                       "ślad bieżnika pod same drzwi", "koda_auto"),
    "mapa_sciana": ("mapa", "#A9793F #E6D3A3 #3F5B44", "1900, lampa naftowa", "ściana z mapą, drabinka, pudełko pinezek", "pinezka, która ląduje na ramie",
                    "f_dokad"),
    "mapa_trasa": ("mapa", "#EADFBE #A9BF9A #1E1C1A", "dzień; sam papier z bliska", "drogi, rzeki i lasy narysowane na mapie", "opona, która chudnie do obrączki",
                   "h1_guma"),
    "mapa_nic": ("mapa", "#BFB592 #6F8379 #C0392B", "pracownia krawiecka z mapą na stole", "centymetr, nożyce, szpulka", "czerwona nić z trzema gwiazdami",
                 "m_droga"),
    "mapa_okruszki": ("mapa", "#D9B37E #8E8A5E #1E1C1A", "zachód na papierze, długie cienie", "sama trasa przez całą mapę", "widelec wbity na końcu trasy",
                      "m_guma"),
    "mapa_pinezka": ("mapa", "#D3D9D6 #93ABA2 #C0392B", "zimne światło stołu kartografa", "lupa, pieczątka, rząd pinezek", "Bras przypięty za fartuch",
                     "t_towar"),
    "mapa_gora": ("mapa", "#E6D29C #6F8A55 #B5D3E2", "złoty ranek; papier mapy przechodzi w prawdziwe zbocze", "góra wyrasta z papieru, dom na szczycie",
                  "wypowiedzenie przybite do zbocza", "mia_gora"),
    "mapa_usa": ("mapa_usa", "#DDE6E8 #8FB0A0 #E07B39", "jasna sala konferencyjna", "stół wielki jak boisko, kubki, kanapka", "trzynaście chorągiewek z kopertami",
                 "t_trzynascie"),
    "wozownia_kurz": ("wozownia", "#4A3C30 #C7A46A #EDE3C8", "1900, ciemne wnętrze, snopy słońca w kurzu", "wrota, siodła, koronkowy obrus na aucie", "kura na masce",
                      "f_garaz"),
    "garaz_stol": ("garaz", "#4A3A2C #C98A3A #8A8F86", "bursztynowa lampa, smar", "krzywy stół na trzech książkach, stos opon, narzędzia",
                   "ołówek i guzik zamiast monety", "h1_warsztat h1_szacunek"),
    "garaz_lada": ("garaz", "#8FA59A #6B4A30 #F0E6CC", "dzień; front warsztatu od ulicy", "lada, okno, dzwonek", "książka, która szuka, komu się ukłonić",
                   "m_jeden"),
    "drukarnia_prasa": ("drukarnia", "#36424F #EDE6D2 #A8663A", "1900, światło z góry, stal i papier", "prasa z kołem, taśma, stosy książek", "prasa",
                        "h1_ksiazki"),
    "drukarnia_strona": ("drukarnia", "#E6DCC2 #4E4A44 #B5402E", "dzień; ściana z papieru", "strona ogłoszeń od podłogi do sufitu, okno na ulicę",
                         "wąsaci sprzedawcy w ramkach, cennik 7 FRANCS", "h2_reklamy h2_cena"),
    "drukarnia_hala": ("drukarnia", "#AEB8BA #5D6B6E #E2B93B", "2011, zimne jarzeniówki", "długa współczesna maszyna, palety", "dźwignia STOP",
                       "kasa_zostaje"),
    "archiwum_lampa": ("archiwum", "#6A4A2C #B98F57 #FFE6B0", "sepia, jedna lampa, która gaśnie", "regał z rocznikami, drabina", "wolne miejsce na następny rocznik",
                       "wol_cykl"),
    "archiwum_latarka": ("archiwum", "#1B1512 #8A6A42 #FFF2C8", "ciemność i krąg latarki", "ten sam regał z bliska, otwarta stara strona", "litery na małych kołach",
                         "pay_linijki"),
    "gablota_muzeum": ("gablota", "#DDE3E6 #8E9BA3 #8C3B2E", "białe światło muzeum", "słupki ze sznurem, druga gablota", "książka, która puka w szkło",
                       "kasa_relikt"),
    "bistro_krata": ("bistro", "#CDB899 #9E3A34 #F3EBD9", "lata 20., popołudnie", "kraciaste obrusy, lada, szyld na ścianie", "gazeta z dziurami na oczy",
                     "h2_inspektor m_sedzia"),
    "rynek_ranek": ("rynek", "#F0CFA0 #7FA0A8 #D9A441", "1926, różowy ranek", "pięć bistr, każdy szyld inny, fontanna, garaż na rogu", "deszcz małych gwiazd",
                    "h2_gwiazdka"),
    "okienko_kolejka": ("okienko", "#EFEBE2 #4F7680 #C98A3A", "jesień 2017, dzień; biel i morskie segregatory", "okienko, kolejka ludzi w rękawiczkach do jazdy",
                        "tabliczka CUSTOMERS", "list_klienci"),
    "okienko_stol": ("okienko", "#A87E50 #EDE4D0 #4F7680", "styczeń 2018, lampa na drewnie; za okienkiem", "sam stół urzędnika z góry", "dziura w kształcie domku",
                     "wol_tak"),
    "okienko_urna": ("okienko", "#5E6E66 #CFC7B0 #E2B93B", "dziś, wieczór; zgaszona zieleń", "ta sama sala jako lokal wyborczy", "urna za wąska na chochlę",
                     "mia_glos"),
    "rachunki_lampa": ("rachunki", "#24382E #8A6E4A #E9E2D0", "noc, zielona lampa", "biurko, szafa z segregatorami, wykres na nitkach", "rachunek długi jak dywan",
                       "kasa_rachunek kasa_strata"),
    "gabinet_drzwi": ("gabinet", "#C9A77A #5B4436 #E6D9BE", "wrzesień 2018, ranek; korytarz", "same drzwi, wycieraczka, wieszak", "tabliczka DIRECTOR",
                      "pow_dyrektor"),
    "gabinet_sciana": ("gabinet", "#3F5C5C #A97B4F #F0E6CC", "dziś, dzień; w środku, petrol i drewno", "biurko, ściana zdjęć, drzwi z wycieraczką",
                       "zdjęcie z oponą pod pachą", "pay_nalezy pay_sprzedawca"),
    "kalendarz_rok": ("kalendarz", "#CFC3D8 #F4F0E8 #C0392B", "światło przebiega przez cztery pory roku", "ściana kartek, zegar, zaspa z papieru",
                      "ostatnia kartka wolności", "b_pozwolenie"),
    "uliczka_zmierzch": ("uliczka", "#5B4A6E #C97B4A #F2D08A", "zmierzch, fiolet i ciepłe okna", "pięć restauracji, każda fasada inna", "żaluzje i tabliczki CLOSED",
                         "hak_zaluzje"),
    "alzacja_rzeka": ("alzacja", "#9AA79E #5E4638 #E6E2D6", "styczeń 2019, mróz nad wodą", "niska stara gospoda, wierzby w szronie, kładka", "szyld z trzema gwiazdami",
                      "pow_alzacja"),
    "ratusz_poludnie": ("ratusz", "#F2E3B8 #C86B4A #5C8FB0", "południe, święto", "schody, orkiestra, okienka CUSTOMERS i MENU", "czek wielki jak drzwi",
                        "mia_placa t_kupuja mia_uslugi"),
    "teksas_bulwar": ("teksas", "#E8934A #7A3F2E #5FB0A8", "złota godzina", "szeroka jezdnia, szyldy, kaktus", "parkometr, który drukuje menu", "t_teksas"),
    "domki_wieczor": ("domki", "#6C7FA0 #7FA06A #F2C46A", "letni wieczór, zraszacze", "trzy domki, żywopłot, każdy sąsiad inny", "tabliczki SPY?, DENTIST?, SPY!",
                      "str_sasiedzi"),
    "scena_opony": ("scena", "#3A1A1E #B08A4A #FFF0C8", "reflektory zapalają się po kolei", "wszystkie dekoracje naraz, nitki i kulisy", "opony z całego filmu",
                    "pay_swiatla"),
    "scena_gwiazda": ("scena", "#7A2630 #4A1720 #FFE9A8", "jeden reflektor na kurtynie", "pusta rampa", "gwiazda, która rzuca cień opony", "pay_reklama"),
    "scena_uklon": ("scena", "#2A2326 #4A3A34 #D9B26A", "spokojny półmrok, światło tylko przy rampie", "pusta scena; górne trzy czwarte kadru czyste",
                    "rząd opon w ukłonie", "uklon_opon"),
}

# ta sama odsłona w dwóch częściach filmu wolno tylko świadomie (Metoda 4: powrót = inne podejście)
TA_SAMA = {
    "kuchnia_serwis": "klamra: pierwsze ujęcie wraca bez nitek",
    "kuchnia_styczen": "to samo zdarzenie: hak pokazuje je z bliska, środek filmu dopowiada resztę",
}

# rekwizyty, które wracają: (nazwa, [(ujęcie, co się z nim dzieje), …]); do księgi świata w etapie 5
WRACA = [
    ("Koperta TIRE COMPANY", [("hak_prosba", "Bras pakuje gwiazdy"), ("z_komu", "nie ma jej komu wręczyć"), ("pay_nalezy", "dyrektor oddaje ją z powrotem")]),
    ("Nitki od gwiazd", [("hak_gwiazdy", "dźwiga je"), ("hak_prosba", "odcina"), ("list_ojciec", "dostaje je od ojca"), ("list_wolny", "został po nich ślad"),
                         ("kl_gotuje", "kuchnia już bez nitek")]),
    ("Książeczka z 1900 r.", [("h1_droga", "na wózku"), ("h1_ksiazki", "dwanaście na auto"), ("f_ta_sama", "wielkości drzwi"), ("f_jak", "jako gość"),
                              ("kasa_po_co", "w futrze i cylindrze"), ("t_1900", "znów za darmo, tylko rozdaje ktoś inny")]),
    ("Wyrwana strona", [("list_post", "na lodówce"), ("wol_tak", "dziura w książce"), ("pow_dwie", "zachlapana sosem")]),
    ("Pinezka", [("f_dokad", "bracia wbijają ją coraz dalej"), ("t_towar", "trzyma Brasa za fartuch"), ("mia_gora", "przybija wypowiedzenie do góry")]),
    ("Kapelusz i płaszcz", [("list_wizyty", "gość bez twarzy"), ("z_komu", "pusty strój"), ("z_kto_placi", "zostaje po gościach"), ("t_kupuja", "w prezencie dla miasta"),
                            ("koda_auto", "sam za kierownicą")]),
    ("Krowa", [("list_bras", "czyta kartę dań"), ("wol_nikt", "kiwa Brasowi"), ("pay_plateau", "nie wierzy turyście")]),
    ("Drogowskazy", [("f_dom", "HOME pokazuje przed siebie"), ("pay_jedna", "jedna gwiazda"), ("pay_trzy", "trzy gwiazdy"), ("pay_wskazowki", "z tyłu mają strzałkę")]),
    ("Rękawiczki do jazdy", [("m_jeden", "jedyny klient"), ("h2_inspektor", "inspektor to też kierowca"), ("list_klienci", "kolejka klientów"),
                             ("kasa_po_co", "podnosi cudzy rachunek")]),
]

# opony, które w 81 wyłuskują reflektory: widz musiał je mieć w kadrze wcześniej
OPONY_W_FINALE = {"taboret": "hak_gwiazdy kl_gotuje", "rama lustra": "hak_talerze list_talerz str_winni z_kto_placi", "huśtawka": "list_bras pay_plateau",
                  "fotel": "kasa_rachunek kasa_strata", "koło prasy": "h1_ksiazki h2_reklamy h2_cena"}

ODEJSCIA = [
    ("h1_srodek", "„gas” to kupiec z blaszanką benzyny, nie dystrybutor",
     "w 1900 r. benzynę sprzedawano w blaszankach [u kupca](https://www.caradisiac.com/Le-temps-ou-on-faisait-le-plein-a-l-epicerie-51006.htm) albo "
     "[w aptece](https://www.lequotidiendupharmacien.fr/le-mag/histoire-de-la-pharmacie/quand-les-automobilistes-faisaient-leur-plein-la-pharmacie), a pierwsze francuskie stacje "
     "[pojawiły się w latach 20.](https://yveline.org/wp-content/uploads/2025/03/le-plein.pdf)"),
    ("f_ta_sama", "książka jak drzwi stoi w otworze chłodni, nie leży na blacie", "nocna kuchnia była w pięciu ujęciach; chłodnia daje inne światło i drzwi, które da się domykać plecami"),
    ("f_jak", "szary ranek z krzesłami na stołach zamiast stożka światła", "stożek zostaje tylko dla inspektora (26), więc widz od razu go rozpozna"),
    ("m_jeden", "lada w warsztacie zamiast archiwum", "archiwum gra dopiero przy punkcie obietnicy (46); dzwonek na ladzie zostaje"),
    ("pay_dwie", "auto skręca razem z drogą, nie „z asfaltem”", "skala trzech gwiazdek pochodzi z lat 30.; droga zostaje jasna i kredowa"),
    ("pow_laska", "zimowy świt zamiast nocy", "te same drzwi grają nocą w haku (07); wtedy zamykał je Bras, teraz otwierają się same"),
    ("pow_dwie", "gwiazdy najpierw uderzają o blat, potem odbijają się do garnka", "to samo zdarzenie co w 05, gdzie spadają na blat; teraz oba ujęcia się zgadzają"),
    ("pow_alzacja", "własna gospoda nad rzeką zamiast uliczki z haka", "to Alzacja, a gospoda stoi [nad rzeką Ill, wśród wierzb](https://www.frommers.com/destinations/colmar/restaurants/auberge-de-lill-2/)"),
    ("z_komu", "szatnia z rzędem płaszczy zamiast stolika", "kapelusz pod kapeluszem czyta się od razu, gdy wisi na wieszaku"),
]

OPONA = {"f_ta_sama": "wisi na haku obok drzwi chłodni"}  # tam, gdzie miejsce jest inne niż w szkicu

# pierwsze 3 minuty: ujęcie → (pierwsza klatka, [(słowo z kwestii, co się wtedy dzieje)], pauza po kwestii, cięcie do następnego, dźwięk)
START = {
    "hak_gwiazdy": ("Trzy gwiazdy już ciągną go za nitki w bok, a sos kipi.",
                    [("three", "trzecia gwiazda dopina się do pęku, kolana się uginają"), ("restaurant", "siada na oponie i miesza dalej")], "",
                    "napięte nitki → te same nitki z bliska", "para, brzęk trzech gwiazd"),
    "hak_prosba": ("Nóż już przecina pierwszą nitkę.",
                   [("asking", "pękają druga i trzecia"), ("tire", "koperta odwraca się adresem do widza"), ("back", "dłoń dociska klapkę, róg gwiazdy wystaje")], "",
                   "koperta wyjeżdża w prawo → z lewej wjeżdża talerz", "trzy pęknięcia nitek, szelest papieru"),
    "hak_talerze": ("Talerze suną po nitkach nad stolikami, kamera płynie z nimi.",
                    [("plates", "jeden talerz ląduje przed gościem"), ("inspectors", "wszyscy naraz zasłaniają twarze kartami dań"), ("judge", "nad kartami zostają same oczy")], "",
                    "gwar ucina się w pół tonu → cisza na łące", "gwar, sztućce, jedno wspólne klapnięcie kart"),
    "hak_wolny": ("Kucharz już wychodzi z mgły na łąkę.", [("out", "ostatnia nitka zsuwa się z ramion, a czapka sama się prostuje")], "",
                  "wydech → brzęk gwiazdy", "wiatr, jeden wydech"),
    "hak_powrot": ("Pierwsza gwiazda jest już w powietrzu nad blatem.",
                   [("back", "uderza o blat"), ("two", "spada druga, garnki podskakują"), ("want", "pusta trzecia nitka kiwa mu się przed nosem")], "",
                   "huk o blat → huk pierwszej żaluzji", "dwa uderzenia, drugie niżej"),
    "hak_zaluzje": ("Pierwsza żaluzja leci w dół.",
                    [("closing", "reszta zatrzaskuje się jak domino, na każdej ląduje CLOSED"), ("keep", "jazda staje przy ostatnim oknie: on dalej miesza")], "",
                    "jasne okno → jasna szpara pod drzwiami", "pięć coraz bliższych zatrzaśnięć, potem sama chochla"),
    "hak_pytanie": ("Klucz już się obraca w zamku.",
                    [("say", "łańcuch wskakuje na miejsce"), ("tires", "szparą pod drzwiami wsuwa się papierowa gwiazda")],
                    "kucharz patrzy w dół, zjeżdża tytuł filmu", "światło szpary → słońce nad wzgórzem", "klucz, łańcuch, szuranie papieru"),
    "list_bras": ("Krowa już idzie do okna, huśtawka się buja.",
                  [("Sébastien", "przy oknie zjeżdża podpis SÉBASTIEN BRAS"), ("plateau", "krowa czyta kartę dań przez szybę")], "",
                  "łuk drogi pod domem → ten sam łuk, biały, w 1900 r.", "wiatr, dzwonek krowy"),
    "h1_droga": ("Bracia już pchają wózek pod górę.",
                 [("once", "zjeżdża zawieszka FRANCE, 1900"), ("anyone", "ślimak wyprzedza wózek, bracia patrzą po sobie")], "",
                 "wózek znika w prawo → z lewej wyjeżdża auto", "skrzypiące koło, świerszcze"),
    "h1_auta": ("Auto pędzi w chmurze pyłu, bracia biegną za nim.",
                [("Michelin", "nad biegnącymi podpisy ANDRÉ i ÉDOUARD"), ("cars", "auto kaszle i staje, bracia wpadają na zderzak")], "",
                "kłąb dymu zakrywa kadr → kurz w snopie słońca", "silnik, trzy kaszlnięcia, stuk"),
    "f_garaz": ("Pająk dociąga ostatnią nitkę między szprychami.",
                [("leaves", "kura mości się na masce"), ("replacing", "sieć napina się i brzęczy jak struna")], "",
                "nitka pajęczyny → sznurek na mapie", "gdakanie, struna"),
    "f_dokad": ("Édouard już wbija pinezkę tuż obok domu.",
                [("somewhere", "André przekłada ją dalej"), ("farther", "Édouard jeszcze dalej"), ("better", "ostatnia trafia w ramę mapy")], "",
                "stuk pinezki → stuk prasy", "trzy stuknięcia, czwarte w drewno"),
    "h1_ksiazki": ("Prasa pracuje na pełnych obrotach.",
                   [("thousand", "książki zlatują z taśmy łukiem"), ("twelve", "kierowca prosi o jedną, na kolana spada dwanaście")], "auto siada na osiach",
                   "jedna książka spada na maskę → otwiera się", "rytm prasy, dwanaście klapnięć, jęk resorów"),
    "h1_srodek": ("Okładka już się unosi.",
                  [("tire", "wstaje mechanik z kołem"), ("gas", "kupiec z blaszanką benzyny"), ("bed", "hotelik z łóżkiem"), ("dinner", "talerz, a spod niego wyjeżdża droga")], "",
                  "papierowa droga wyjeżdża w prawo → jedzie nią auto", "cztery papierowe kliknięcia"),
    "f_dom": ("Auto pędzi prosto na drogowskaz HOME.",
              [("except", "pasażer wychyla się z auta"), ("back", "przekręca HOME tak, że pokazuje przed siebie")], "",
              "koło auta → opona na mapie", "gumowa trąbka, skrzypnięcie słupka"),
    "h1_guma": ("Opona już toczy się po mapie i sypie okruszkami.",
                [("mile", "chudnie z każdym obrotem"), ("rubber", "zostaje obrączka, André wsuwa ją na palec")], "",
                "błysk obrączki → błysk chłodni", "szuranie coraz cieńsze, ding"),
    "f_ta_sama": ("Wielka okładka już napiera na framugę chłodni.",
                  [("book", "Bras zapiera się o nią plecami"), ("century", "buty mu się ślizgają, kartki sypią szronem")], "",
                  "trzask okładki → trzask rozkładanej serwety", "wiatr z chłodni, trzeszczenie grzbietu"),
    "f_jak": ("Bras już idzie z talerzem między krzesłami na stołach.",
              [("booklet", "przy stoliku siedzi chuda książeczka pod serwetą"), ("power", "Bras stawia talerz i mnie ścierkę"), ("chef", "książeczka przewraca kartkę, on podskakuje")], "",
              "noga stolika → krzywa noga stołu w warsztacie", "kroki, kartka w ciszy"),
    "h1_warsztat": ("Mechanik już wali młotkiem w blat.",
                    [("guides", "najazd pod blat: trzy książki zamiast nogi"), ("workbench", "André wyciąga jedną, narzędzia zjeżdżają mechanikowi na stopę")], "",
                    "ciąg: André zostaje z książką w ręku", "młotek, lawina narzędzi, jęk mechanika"),
    "h1_szacunek": ("André już zdmuchuje wióry z okładki.",
                    [("respect", "dopisuje ołówkiem cenę"), ("pay", "mechanik wyciąga z kieszeni guzik")], "guzik dzwoni o blat",
                    "krzyk pierwszego sprzedawcy wchodzi przed obrazem", "dmuchnięcie, ołówek, guzik"),
    "h2_reklamy": ("Sprzedawcy już krzyczą z ramek jeden przez drugiego.",
                   [("editions", "kamera płynie wzdłuż strony większej od człowieka"), ("advertisers", "najgłośniejszy wychyla się z ramki do pasa")], "",
                   "ciąg: ten sam sprzedawca w kadrze", "ściana głosów, każdy inny"),
    "h2_cena": ("Édouard już bierze zamach młotkiem.",
                [("seven", "przybija tabliczkę 7 FRANCS"), ("threw", "André wyrzuca krzyczące ramki przez okno")], "ostatni sprzedawca trzyma się framugi, a potem nie",
                "cisza po krzyku → cicha lada", "młotek, krzyki cichnące w dole"),
    "m_jeden": ("Chuda książka już się rozgląda, komu się ukłonić.",
                [("customer", "kłania się pustej ladzie"), ("driver", "podnoszą ją dwie dłonie w rękawiczkach do jazdy")], "",
                "rękawiczka → rękawiczka z widelcem", "jeden dzwonek"),
    "h2_inspektor": ("Zza rozłożonej gazety już pracuje widelec.",
                     [("secret", "w gazecie otwierają się dwie dziury na oczy"), ("pay", "ręka odsuwa darmowy deser i kładzie monety")], "",
                     "ciąg: ta sama gazeta z daleka", "widelec, monety po jednej"),
    "m_sedzia": ("Kucharz już przekrzykuje się z wąsatym szyldem.",
                 [("ad", "szyld się poddaje i zwija w rulon"), ("judge", "kucharz odwraca się do gazety i zdejmuje czapkę")], "widelec odłożony na talerz",
                 "widelec na talerzu → pusty talerz w stożku światła", "kłótnia, potem zupełna cisza"),
    "list_wizyty": ("Stożek światła już stoi, gość w kapeluszu kroi mięso.",
                    [("Bras", "Bras zagląda zza kotary"), ("year", "światło gaśnie"), ("when", "zapala się: krzesło puste, tylko się buja")], "",
                    "ciemność → ranek na rynku", "pstryk, skrzypienie krzesła"),
    "h2_gwiazdka": ("Pierwsza mała gwiazda już spada na szyld.",
                    [("star", "stuka o szyld, w drzwiach staje kucharz w szlafroku"), ("forty-six", "gwiazdy lecą na cały rynek, kucharze patrzą w niebo")], "",
                    "gwiazda z nieba → gwiazda na nici", "stuk, potem grad stuknięć"),
    "m_droga": ("Pierwsza gwiazda już ciągnie czerwoną nić przez mapę.",
                [("three", "dochodzą dwie następne, każda dalej od domu"), ("drive", "nić napina się jak miarka krawiecka")], "",
                "napięta nić → prosta droga", "terkot szpulki, brzdęk nici"),
    "pay_jedna": ("Auto jedzie, drogowskaz już spada z góry.",
                  [("star", "wbija się przy drodze"), ("stop", "auto grzecznie zwalnia")], "", "ciąg: auto rusza dalej", "wbicie słupka, hamulec"),
    "pay_dwie": ("Drugi słupek wbija się tuż przed autem.", [("detour", "droga wygina się jak makaron, auto skręca razem z nią")], "",
                 "ciąg: zakręt prostuje się w dal", "sprężyna"),
    "pay_trzy": ("Trzeci słupek uderza i droga strzela do przodu.",
                 [("special", "rozwija się po horyzont, aż pod samotny dom"), ("journey", "pasażer wyrzuca przez okno wszystkie inne plany")], "",
                 "okruszek gumy na drodze → kółko na mapie", "rozwijany rulon, fruwające kartki"),
    "m_guma": ("Czarne kółko już sunie po mapie.",
               [("longer", "trasa rośnie, a kółko chudnie"), ("behind", "okruszki układają się za nim jak po gumce, na końcu czeka widelec")], "",
               "kurtyna w 0,3 s → mgła na płaskowyżu", "szuranie, wiatr zza kurtyny"),
}


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def lab(h):
    a = [v / 255 for v in rgb(h)]
    a = [((v + 0.055) / 1.055) ** 2.4 if v > 0.04045 else v / 12.92 for v in a]
    m = ((0.4124, 0.3576, 0.1805), (0.2126, 0.7152, 0.0722), (0.0193, 0.1192, 0.9505))
    x, y, z = (sum(p * q for p, q in zip(w, a)) / n for w, n in zip(m, (0.9505, 1.0, 1.089)))
    f = [v ** (1 / 3) if v > 0.008856 else 7.787 * v + 16 / 116 for v in (x, y, z)]
    return 116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])


def srednia(o):
    """Średnia barwa odsłony w Lab: tło 60 %, bryły 30 %, akcent 10 %."""
    c = [lab(h) for h in ODSLONY[o][1].split()]
    return tuple(sum(w * v[i] for w, v in zip((0.6, 0.3, 0.1), c)) for i in range(3))


def dane():
    """Oś filmu: lista (nr, start, koniec, ujęcie, część, odsłona)."""
    gdzie = {}
    for o, v in ODSLONY.items():
        for k in v[5].split():
            assert k not in gdzie, f"{k} ma dwie odsłony"
            gdzie[k] = o
    osi, _ = B.os_czasu("a")
    akt = {x["k"]: a for a, _s, x, _t, _o in B.plaska("a")}
    klucze = {x["k"] for _a, _b, x in osi}
    assert klucze == set(gdzie), f"bez miejsca: {klucze - set(gdzie)}, spoza szkicu: {set(gdzie) - klucze}"
    return [(i, a, b, x, akt[x["k"]], gdzie[x["k"]]) for i, (a, b, x) in enumerate(osi, 1)]


STARTY = {x["k"]: s for _a, _s, x, _t, s in B.plaska("a")}  # sekunda ujęcia, w której zaczyna się głos (ujemna: J-cut)


def tokeny(t):
    return [w.strip(".,:?!'\"").lower() for w in t.split()]


def kontrola(D):
    bledy, info, T = [], {}, D[-1][2]
    nr = {x["k"]: i for i, _a, _b, x, _c, _o in D}
    plik = lambda o: ODSLONY[o][0]  # noqa: E731
    plener = lambda o: MIEJSCA[plik(o)][2]  # noqa: E731
    puste = set(MIEJSCA) - {plik(o) for o in ODSLONY}
    if puste:
        bledy.append(f"miejsca bez ujęć: {puste}")
    # powrót tego samego miejsca w innej części = inna odsłona
    for o in ODSLONY:
        czesci = {c for _i, _a, _b, _x, c, oo in D if oo == o}
        if len(czesci) > 1 and o not in TA_SAMA:
            bledy.append(f"{o}: ta sama odsłona w {len(czesci)} częściach filmu")
    # rodzaj scenerii grany w trzech i więcej częściach filmu ma co najmniej trzy odsłony
    rodzaje = {}
    for _i, _a, _b, _x, c, o in D:
        r = rodzaje.setdefault(MIEJSCA[plik(o)][1], (set(), []))
        r[0].add(c)
        if o not in r[1]:
            r[1].append(o)
    for r, (cz, od) in rodzaje.items():
        if len(cz) >= 3 and len(od) < 3 and r != "Teatr":
            bledy.append(f"{r}: {len(od)} odsłony w {len(cz)} częściach (min. 3)")
    # okna 2 minut, najdłuższy ciąg, plenery
    okna = [{plik(o) for _i, a, b, _x, _c, o in D if b > s and a < s + OKNO} for s in range(0, int(T) - OKNO + 1, 10)]
    if min(map(len, okna)) < 4:
        bledy.append("okno 2 minut z mniej niż 4 miejscami")
    for s in range(0, int(T) - OKNO + 1, 10):
        if not any(plener(o) for _i, a, b, _x, _c, o in D if b > s and a < s + OKNO):
            bledy.append(f"{B.mmss(s)}: 2 minuty bez pleneru")
    ciag, naj, prev = 0.0, (0.0, ""), None
    for _i, a, b, _x, _c, o in D:
        ciag = ciag + b - a if plik(o) == prev else b - a
        prev = plik(o)
        naj = max(naj, (round(ciag, 1), f"{MIEJSCA[prev][0]}, do {B.mmss(b)}"))
    if naj[0] > MAX_CIAG:
        bledy.append(f"{naj[1]}: {naj[0]} s w jednym miejscu")
    udz = sum(plener(o) for *_r, o in D) / len(D)
    if udz < 0.15:
        bledy.append(f"plenery {udz:.0%}")
    # barwy na cięciach
    ciecia = []
    for p, q in zip(D, D[1:]):
        if p[5] != q[5]:
            de = sum((u - v) ** 2 for u, v in zip(srednia(p[5]), srednia(q[5]))) ** 0.5
            ciecia.append((round(de, 1), p[0], q[0], p[5], q[5]))
    bledy += [f"{i}→{j}: podobne barwy, ΔE {de} ({m} / {n})" for de, i, j, m, n in ciecia if de < DE_BLAD]
    info["uwagi"] = [f"{i}→{j}: ΔE {de} ({m} / {n})" for de, i, j, m, n in ciecia if DE_BLAD <= de < DE_UWAGA]
    # rekwizyty i opony w finale
    for nazwa, lista in WRACA:
        n = [nr[k] for k, _ in lista]
        if n != sorted(n) or len(n) < 3:
            bledy.append(f"rekwizyt „{nazwa}”: kolejność {n}")
    czas = {x["k"]: b - a for _i, a, b, x, _c, _o in D}
    info["opony"] = {n: sum(czas[k] for k in ks.split() if nr[k] < nr["pay_swiatla"]) for n, ks in OPONY_W_FINALE.items()}
    bledy += [f"opona „{n}” przed finałem tylko {s:.1f} s w kadrze" for n, s in info["opony"].items() if s < 8]
    # pierwsze 3 minuty
    P = [r for r in D if r[1] < KONIEC_CZESCI - 1]
    brak = {r[3]["k"] for r in P} ^ set(START)
    if brak:
        bledy.append(f"pierwsze 3 minuty: brak albo nadmiar {brak}")
    for i, _a, _b, x, _c, _o in P:
        kl, sl, pauza, _ci, _dz = START[x["k"]]
        tok, poz = tokeny(x["kw"]), -1
        start, mowa = STARTY[x["k"]], B.liczba_slow(x["kw"]) / B.TEMPO
        for w, _co in sl:
            m = [j for j, v in enumerate(tok) if v == w.lower() and j > poz]
            if not m:
                bledy.append(f"{i}: słowa „{w}” nie ma w kwestii (albo jest nie po kolei)")
            else:
                poz = m[0]
        zostaje = _b - _a - start - mowa * max(poz, 0) / len(tok)
        if zostaje < 0.7:
            bledy.append(f"{i}: ostatnie zdarzenie {zostaje:.2f} s przed cięciem (min. 0,7)")
        if pauza and _b - _a - start - mowa < 0.75:
            bledy.append(f"{i}: gag w pauzie ma tylko {_b - _a - start - mowa:.2f} s")
        lista = len(re.findall(",", x["kw"])) >= 3  # wyliczenie w kwestii: każdy element dostaje obraz
        if not 1 <= len(sl) <= (4 if lista else 3):
            bledy.append(f"{i}: {len(sl)} zdarzeń")
    ak = [a for _i, a, _b, x, _c, _o in P if x["ak"]]
    info["akcje"], info["konflikt"] = len(ak), next(a for _i, a, _b, x, _c, _o in P if x["ak"] and x["st"])
    info["bez_akcji"] = max(q - p for p, q in zip(ak, ak[1:] + [KONIEC_CZESCI]))
    if info["konflikt"] > 20 or info["akcje"] < 3 or info["bez_akcji"] > 75:
        bledy.append("pierwsze 3 minuty: konflikt, liczba akcji albo przerwa poza zasadą")
    info.update(okna=okna, naj=naj, plener=udz, ciecia=ciecia, rodzaje=rodzaje, P=P,
                minuta=len({plik(o) for _i, a, _b, _x, _c, o in D if a < 60}), miejsc3=len({plik(r[5]) for r in P}))
    return bledy, info


def numery(D, o):
    return ", ".join(f"{i:02d}" for i, _a, _b, _x, _c, oo in D if oo == o)


def krotko(o):
    """Światło odsłony jednym zwrotem; samo „noc” albo „dzień” nic nie mówi, więc wtedy z drugą połową."""
    a, *b = ODSLONY[o][2].split("; ")
    return f"{a}, {b[0]}" if b and len(a) < 14 else a


def plan_md(D, info):
    nr = {x["k"]: i for i, _a, _b, x, _c, _o in D}
    op = {o: "; ".join(dict.fromkeys(OPONA.get(x["k"], x["op"]) for _i, _a, _b, x, _c, oo in D if oo == o)) for o in ODSLONY}
    de = sorted(c[0] for c in info["ciecia"])
    md = ["# Plan miejsc: He Quit the Michelin Guide. It Put Him Back.", "",
          "Etap 4. Reżyser zatwierdza ten plan raz, zanim cokolwiek zostanie narysowane. Plik robi `plan.py`; kwestie i czasy pochodzą z zatwierdzonego",
          "[szkicu A](szkice/a/SCENARIUSZ.md). Pierwsze 3 minuty ujęcie po ujęciu: [PIERWSZE_3_MINUTY.md](PIERWSZE_3_MINUTY.md).", "",
          "**Pomysł:** każde miejsce wraca w innym świetle, układzie albo porze roku, a w każdym stoi opona. Od 1900 r. do dziś droga jest ta sama; zmienia się tylko",
          "to, kto nią jedzie i kto za to płaci.", "",
          "![Barwy całego filmu, ujęcie po ujęciu](PALETY.png)", "", "## Liczby", "", "| Zasada | Wymóg | W planie |", "|---|---|---|",
          f"| Miejsca i odsłony | wszystkie własne | {len(MIEJSCA)} miejsc, {len(ODSLONY)} odsłon |",
          f"| Różne miejsca w każdych 2 minutach | co najmniej 4 | najmniej {min(map(len, info['okna']))} |",
          f"| Jedno miejsce pod rząd | najwyżej 30 s | {info['naj'][0]:.1f} s ({info['naj'][1]})".replace(".", ",", 1) + " |",
          f"| Plenery | co najmniej 15 % ujęć i jeden w każdych 2 minutach | {info['plener'] * 100:.0f} % |",
          f"| Różnica barw na cięciu między odsłonami (ΔE) | co najmniej {DE_BLAD:.0f} | najmniej {de[0]:.1f}, zwykle ok. {de[len(de) // 2]:.0f} |".replace(".", ",", 2).replace("ok,", "ok."),
          "", "ΔE mówi, jak bardzo zmienia się obraz na cięciu (im więcej, tym wyraźniej). Na razie liczone z zaplanowanych barw. Po narysowaniu sprawdzi to jeszcze raz `kontrola_scenografii.py`, już na klatkach.", "",
          "## Trzy podejścia do każdej scenerii", "", "Zasada z 28.11.2026: powrót tej samej scenerii w innej części filmu dostaje inne ułożenie, światło albo plan.", "",
          "| Sceneria | Odsłony (ujęcia) |", "|---|---|"]
    for r, (cz, od) in info["rodzaje"].items():
        if len(od) >= 3:
            md.append(f"| {r} | " + " · ".join(f"{krotko(o)} ({numery(D, o)})" for o in od) + " |")
    md += ["", "Dwie odsłony wracają bez zmian i celowo:"]
    md += [f"- **{MIEJSCA[ODSLONY[o][0]][0]} ({numery(D, o)}):** {p}." for o, p in TA_SAMA.items()]
    md += ["", "## Miejsca", "", "Bryły i meble składa się z klocków pracowni. Rekwizyt-bohatera rysuje się osobno.", ""]
    for p, (nazwa, _r, pl) in MIEJSCA.items():
        md += [f"### {nazwa}{' (plener)' if pl else ''}", "", "| Ujęcia | Światło i pora | Co stoi | Rekwizyt-bohater | Opona |", "|---|---|---|---|---|"]
        for o, v in ODSLONY.items():
            if v[0] == p:
                md.append(f"| {numery(D, o)} | {v[2]} | {v[3]} | {v[4]} | {op[o]} |")
        md.append("")
    md += ["## Rekwizyty, które wracają", "", "Pierwsze pojawienie zawsze przed drugim. W etapie 5 lista idzie do księgi świata.", "", "| Rekwizyt | Droga przez film |", "|---|---|"]
    md += [f"| {n} | " + " → ".join(f"{nr[k]:02d} {co}" for k, co in l) + " |" for n, l in WRACA]
    md += ["", "Opony, które w 81 wyłuskują reflektory, stoją wcześniej w kadrze: " +
           ", ".join(f"{n} {s:.0f} s" for n, s in info["opony"].items()) + ". Każda ma być widoczna od pierwszej klatki ujęcia.", "",
           "## Sezon i świat", "",
           "- Restauracja działa [od kwietnia do listopada](https://www.tourisme-occitanie.com/fr/fiche/restauration/restaurant-le-suquet-maison-sebastien-bras-laguiole_TFO12119-RES-20101011171540546/),"
           " więc w styczniu nie ma w niej gości: krzesła stoją na stolikach, a garnki do góry dnem (05, 48, 51).",
           "- Dom jest wymyślony: szkło i kamień na wzgórzu. Prawdziwego budynku nie odtwarzamy.",
           "- Krowa jest rasy Aubrac: płowa, z rogami jak lira i [oczami jak podmalowanymi](https://www.pleinchamp.com/actualite/concours-aubrac-de-belles-vaches-rustiques-et-productives).",
           "- Gwiazdy są zwykłe, pięcioramienne, z papieru. Bez logo, ludzika, czerwonej okładki i kształtu gwiazdki przewodnika.",
           "- Napisy w kadrze są po angielsku.", "",
           "## Odejścia od opisów w szkicu", "", "Kwestie bez zmian. Zmienia się tylko miejsce albo szczegół obrazu:", "", "| Ujęcie | Zmiana | Dlaczego |", "|---|---|---|"]
    md += [f"| {nr[k]:02d} | {co} | {po} |" for k, co, po in sorted(ODEJSCIA, key=lambda e: nr[e[0]])]
    return "\n".join(md) + "\n"


def start_md(D, info):
    md = ["# Pierwsze 3 minuty", "", "Etap 3. Ujęcia 01–32, od pierwszej klatki do kurtyny w 2:59. Czasy są ze szkicu; po nagraniu lektora przesuną się razem ze słowami.", "",
          "Pogrubione słowo to chwila, w której coś się dzieje. Miejsca i barwy: [PLAN_MIEJSC.md](PLAN_MIEJSC.md).", "",
          "| Zasada | Wymóg | W planie |", "|---|---|---|",
          f"| Pierwszy konflikt | do 0:20 | {B.mmss(info['konflikt'])} |",
          f"| Ujęcia z akcją przed 3:00 | co najmniej 3 | {info['akcje']} z {len(info['P'])} |",
          f"| Najdłużej bez akcji | 75 s | {info['bez_akcji']:.0f} s |",
          f"| Miejsca w pierwszej minucie | co najmniej 4 | {info['minuta']} |",
          f"| Miejsca w 3 minutach | co najmniej 6 | {info['miejsc3']} |",
          "| 0:06–0:30 bez podpisów i objaśnień | tak | tak; pierwszy podpis w 0:37 |", ""]
    czesc = None
    nazwy_czesci = [(s, n) for n, s in B.czesci("a").items()]
    for i, a, b, x, _c, o in info["P"]:
        cz = [n for s, n in nazwy_czesci if s <= a + 0.05][-1]
        if cz != czesc:
            czesc = cz
            md += [f"## {cz} ({B.mmss(a)})", ""]
        kl, sl, pauza, ciecie, dzw = START[x["k"]]
        plik = ODSLONY[o][0]
        md += [f"**{i:02d} · {B.mmss(a)} · {b - a:.1f} s** · {MIEJSCA[plik][0]} · {B.KADR[x['kadr']]}, {RUCH[x['ruch']]}".replace(".", ",", 1), "",
               f"> {x['kw']}", "", f"- Od pierwszej klatki: {kl}"]
        md += [f"- **{w}** → {co}" for w, co in sl]
        if pauza:
            md.append(f"- W pauzie: {pauza}")
        md += [f"- Cięcie: {ciecie}", f"- Dźwięk: {dzw}", ""]
    return "\n".join(md) + "\n"


def palety_png(D):
    """Pasek barw filmu: jedna część = jeden rząd, szerokość ujęcia = jego długość."""
    from PIL import Image, ImageDraw, ImageFont
    S, W, M, H = 2, 1200, 24, 92
    fp = B.ROOT / "pilot/fonts/Montserrat.ttf"

    def f(n):
        font = ImageFont.truetype(str(fp), n * S)
        font.set_variation_by_axes([700])
        return font

    czesci = [(s, n) for n, s in B.czesci("a").items()] + [(D[-1][2], "")]
    naj = max(q[0] - p[0] for p, q in zip(czesci, czesci[1:]))
    im = Image.new("RGB", (W * S, (M + (H + 34) * (len(czesci) - 1)) * S), "#FAF7F0")
    d = ImageDraw.Draw(im)
    for r, ((s0, n), (s1, _)) in enumerate(zip(czesci, czesci[1:])):
        y = M // 2 + r * (H + 34)
        d.text((M * S, y * S), f"{B.mmss(s0)}  {n}", font=f(14), fill="#2B2420")
        for i, a, b, _x, _c, o in D:
            if not s0 - 0.05 <= a < s1 - 0.05:
                continue
            x0, x1 = (M + (v - s0) / naj * (W - 2 * M) for v in (a, b))
            c, y0 = ODSLONY[o][1].split(), y + 24
            for k, (u, v) in enumerate(((0, 0.6), (0.6, 0.9), (0.9, 1))):
                d.rectangle([x0 * S, (y0 + u * (H - 20)) * S, (x1 - 2) * S, (y0 + v * (H - 20)) * S], fill=c[k])
            jasne = lab(c[0])[0] > 52
            d.text(((x0 + 5) * S, (y0 + 4) * S), f"{i:02d}", font=f(12), fill="#1E1C1A" if jasne else "#FFFFFF")
    im.save(HERE / "PALETY.png", optimize=True)


def main():
    D = dane()
    bledy, info = kontrola(D)
    (HERE / "PLAN_MIEJSC.md").write_text(plan_md(D, info), encoding="utf-8")
    (HERE / "PIERWSZE_3_MINUTY.md").write_text(start_md(D, info), encoding="utf-8")
    palety_png(D)
    print(f"miejsc {len(MIEJSCA)}, odsłon {len(ODSLONY)}, w oknie 2 min najmniej {min(map(len, info['okna']))}, najdłużej {info['naj']}, plenery {info['plener']:.0%}, "
          f"ΔE min {min(info['ciecia'])[0]}")
    print(f"3 minuty: konflikt {B.mmss(info['konflikt'])}, akcji {info['akcje']}/{len(info['P'])}, bez akcji {info['bez_akcji']:.0f} s, miejsc {info['minuta']} / {info['miejsc3']}")
    for u in info["uwagi"]:
        print("  uwaga", u)
    for e in bledy:
        print("  BŁĄD", e)
    sys.exit(1 if bledy else 0)


if __name__ == "__main__":
    main()
