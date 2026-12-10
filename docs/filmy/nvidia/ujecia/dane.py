"""Rozpiska filmu o firmie NVIDIA — „How Refusing One Free GPU Built a $3 Trillion Empire” (teatr papierowy, EN).

Źródło: szkic A „One Free Card” (wybrany 8.12.2026 — pierwszy długi film według zasad Oryginalność + Tempo z 8.12.2026).
Fakty i źródła (4 rodzaje: książki, podcasty/relacje, dokumenty SEC, prasa z epoki): ../KARTA.md.
Od tej chwili jedynym źródłem ujęć, kwestii, czasów i ciągłości jest ten plik.
- 69 ujęć, ok. 7:24, średnio ~6,43 s na ujęcie (cel 5,0–6,5 s), 0 cięć w środku ujęcia,
- 5 ujęć zapowiedzi o zmiennym rytmie (2,4 / 0,6 / 2,1 / 1,1 / 1,8 s) + kurtyna 3,4 s, lektor od 1. sekundy,
- Z + D ≥ 30 %, 1–2 konkretne akcje w ujęciu na słowach lektora, sceny poważne bez gagów.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
LEKTOR = REPO / "output/nvidia/lektor_en"
TEMPO_EN = 2.64
ODDECH_DOM = 0.25
ODDECH_HAK = 0.20
ODDECH = {"zap_1": 0.10, "kurtyna": 0.15, "hak_email": 0.20, "dennys_trojka": 0.20,
          "dennys_nazwa": 0.20, "dennys_wyjscie": 0.20, "valentine_tel": 0.22, "nv1_kwadraty": 0.25}
PAUZA_PO = {"ujecie": 0.55, "beat": 0.65, "scena": 0.75, "akt": 0.85}
PAUZA_PO_AKT = {0: {"ujecie": 0.45, "beat": 0.55, "scena": 0.65, "akt": 0.70}}
HAK_PAUZA = 0.45
PAUZA_UJ = {
    "hak_email": 0.30,
    "hak_dym": 0.45,
    "hak_sypialnia": 0.40,
    "hak_wykres": 0.35,
    "hak_pytanie": 0.45,
    "hak_most": 0.30,
    "dennys_trojka": 0.30,
    "dennys_nazwa": 0.30,
    "dennys_wyjscie": 0.25,
    "valentine_tel": 0.35,
    "valentine_grozba": 0.40,
    "nv1_kwadraty": 0.35,
    "nv1_mlot": 0.45,
    "riva_przychod": 0.45,
    "sega_sprzedaz": 0.40,
    "dfx_krol": 0.30,
    "dfx_wyscig": 0.35,
    "dfx_korona": 0.40,
    "stanford_haki": 0.45,
    "cuda_koszt": 0.40,
    "wallstreet_bunt": 0.40,
    "odmowa_powod": 0.45,
    "alex_cuda": 0.45,
    "email_ai": 0.40,
    "dgx_ilya": 0.35,
    "dgx_podpis": 0.30,
}
WYDLUZ = {
    "valentine_pitch": 1.6,
    "nv1_porty": 1.0,
    "zwolnienia_96": 2.2,
    "tokio_spowiedz": 1.5,
    "tokio_ratunek": 2.2,
    "ikos_sejf": 1.8,
    "riva_premiera": 1.7,
    "ipo_dzwon": 2.0,
    "geforce_gpu": 1.8,
    "priem_odchodzi": 2.4,
    "bump_dym": 1.9,
    "bump_sec": 2.2,
    "krach_80": 2.5,
    "hinton_cytat": 2.3,
    "hinton_studenci": 2.1,
    "alex_zakup": 2.3,
    "alex_prad": 2.4,
    "alex_wygrana": 2.0,
    "dally_cytat": 2.5,
    "dgx_budowa": 0.4,
    "tatuaz_100": 2.2,
    "splity_480": 2.5,
    "dennys_tabliczka": 2.2,
    "klamra_koniec": 2.4,
}
BEZ_NAGRAN = [False]

SLOWNIE = {
    "1993": "nineteen ninety-three", "1995": "nineteen ninety-five", "1996": "nineteen ninety-six",
    "1997": "nineteen ninety-seven", "1998": "nineteen ninety-eight", "1999": "nineteen ninety-nine",
    "2000": "two thousand", "2001": "two thousand one", "2004": "two thousand four",
    "2006": "two thousand six", "2008": "two thousand eight", "2009": "two thousand nine",
    "2012": "two thousand twelve", "2016": "two thousand sixteen", "2017": "two thousand seventeen",
    "2023": "twenty twenty-three", "2024": "twenty twenty-four",
    "3dfx": "three d f x", "NV1": "n v one", "NV2": "n v two", "RIVA": "riva",
    "128": "one twenty-eight", "256": "two fifty-six", "580": "five eighty",
    "DGX-1": "d g x one", "GTX": "g t x", "GPU": "g p u", "GPUs": "g p u s", "CPU": "c p u",
    "IPO": "i p o", "AI": "a i", "SEC": "s e c", "CUDA": "cuda", "IKOS": "ikos",
    "$1": "one", "$2": "two", "$3": "three", "$5": "five", "$12": "twelve", "$15": "fifteen",
    "$70": "seventy", "$100": "one hundred", "$196": "one hundred ninety-six",
    "$500": "five hundred", "$40,000": "forty thousand",
    "$87": "eighty-seven", "15%": "fifteen percent", "26%": "twenty-six percent", "3D": "three d",
    "480": "four hundred eighty", "250": "two hundred fifty", "60%": "sixty percent",
    "80%": "eighty percent", "30": "thirty",
}

HAK = {"zap_1", "zap_2", "zap_3", "zap_4", "zap_5", "kurtyna",
       "hak_email", "hak_dym", "hak_sypialnia", "hak_wykres", "hak_pytanie", "hak_most"}

AKCJA = {
    "zap_1", "zap_2", "zap_3", "zap_4", "zap_5",
    "hak_email", "hak_dym", "hak_sypialnia", "hak_wykres",
    "valentine_pitch", "valentine_grozba", "nv1_mlot", "nv1_polki",
    "ikos_sejf", "ikos_wyscig", "riva_premiera", "riva_przychod",
    "ipo_dzwon", "geforce_gpu", "dfx_wyscig", "dfx_korona", "buck_rekrutacja",
    "cuda_wafel", "bump_dym", "bump_sec", "krach_80", "wallstreet_bunt",
    "powrot_2009", "odmowa_powod",
    "alex_zakup", "alex_prad", "alex_cuda", "alex_wygrana",
    "email_ai", "dgx_budowa", "dgx_niesie", "dgx_ilya", "tatuaz_100", "splity_480",
}

POWAGA = {"zwolnienia_96", "tokio_wejscie", "tokio_spowiedz", "tokio_ratunek", "krach_80", "samotny_cuda"}

# (akt, tytuł, opis, [(scena, miejsce, [(beat, [(klucz, kadr, ruch, sec, opis, dzwiek), ...]), ...]), ...])
AKTY = [
    (0, "The Refused Card", "Zapowiedź o zmiennym rytmie (2,4 / 0,6 / 2,1 / 1,1 / 1,8 s), kurtyna 3,4 s, hak: odmówiony e-mail 2009, sypialnia 2012, wykres ImageNet i pytanie osi.", [
        ("Zapowiedź i kurtyna", "Teatr papierowy", [
            ("Zapowiedź o zmiennym rytmie (2,4 / 0,6 / 2,1 / 1,1 / 1,8 s)", [
                ("zap_1", "PP", "naj", 2.4,
                 "0,0 s skrót „nv1_mlot”: stalowy trójkąt DIRECTX opada na zielone kwadraty NV1; 1,1 s iskry na uderzeniu.",
                 'Lektor EN: "In 2009, a struggling graphics maker refused one free card — and almost missed AI."'),
                ("zap_2", "PP", "naj", 0.6,
                 "0,0 s skrót „ikos_sejf”: gigantyczna szafa IKOS zjeżdża na sejf; 0,3 s kłapie na banknoty.",
                 "Uderzenie zwiastuna."),
                ("zap_3", "PP", "szarp", 2.1,
                 "0,0 s skrót „dfx_korona”: złota korona Voodoo spada ze stołu; 1,1 s zielony błysk GeForce.",
                 "Uderzenie zwiastuna."),
                ("zap_4", "PP", "szarp", 1.1,
                 "0,0 s skrót „bump_dym”: laptopy w ciemnym laboratorium strzelają iskrami; 0,5 s jasny dym rośnie.",
                 "Uderzenie zwiastuna."),
                ("zap_5", "PP", "naj", 1.8,
                 "0,0 s skrót „dgx_niesie”: Jensen w czarnej kurtce niesie lśniącą skrzynię DGX-1; 1,45 s szybkie wyciemnienie.",
                 "Uderzenie i cisza pod kurtynę."),
            ]),
            ("Kurtyna startu", [
                ("kurtyna", "TYT", "stat", 2.5,
                 "0,0 s kurtyna rozsuwa się na halę centrum danych (2024): rzędy szaf serwerowych, mrugające szmaragdowe diody, chłodne jarzeniówki; 1,0 s kamera powoli jedzie wzdłuż szaf; 2,2 s na „chips” drzwi najbliższej szafy uchylają się i widać rząd świecących kart.",
                 'Lektor EN: "Today, most of AI runs on its chips."'),
            ]),
        ]),
        ("Odmówiona karta (2009–2012)", "Toronto 2009 → Santa Clara 2009 → Toronto 2012", [
            ("E-mail i odmowa", [
                ("hak_email", "Z", "naj", None,
                 "0,0 s nocny gabinet w Toronto: zawieszka TORONTO, 2009, śnieg za oknem, profesor stoi przy wysokim pulpicie i pisze na monitorze CRT „1 FREE GPU?”; 2,9 s na „asked” wciska ENTER; 4,0 s na „one free card” papierowa koperta FREE GPU? wyskakuje z ekranu i odlatuje w prawo za kadr.",
                 'Lektor EN: "In 2009, a Toronto professor asked Nvidia for one free card."'),
                ("hak_dym", "PP", "szarp", None,
                 "0,0 s biuro NVIDII w kryzysie (2009): kafle akustyczne, jarzeniówka mruga, za boksem stos zwróconych laptopów z dymkiem; 0,4 s koperta FREE GPU? wpada z lewej na biurko; 1,0 s na „crisis” czerwona lampka alarmu pulsuje; 2,1 s kierownik podnosi pieczątkę; 3,6 s na „no” uderza: czerwone NO na kopercie, kamera drga.",
                 'Lektor EN: "Inside a crisis headquarters, someone stamped back a cold no."'),
            ]),
            ("Sypialnia i wybuch 2012", [
                ("hak_sypialnia", "PŚ", "naj", None,
                 "0,0 s sypialnia w Toronto zimą: zawieszka TORONTO, 2012, kratkowana tapeta, okno ze śniegiem, otwarty PC na biurku; dwaj studenci przy biurku; 2,9 s na „two gaming cards” jeden unosi dwa pudełka z kartami; 4,4 s PC rozjarza się czerwonym żarem, termometr na ścianie rośnie, nad komputerem drga gorące powietrze; 6,3 s na „oven” drugi wachluje się zeszytem.",
                 'Lektor EN: "By 2012, his students bought two gaming cards and turned a bedroom into an oven."'),
                ("hak_wykres", "D", "naj", None,
                 "0,0 s detal: sztaluga z tablicą wyników w kamiennej sali (Florencja, 2012), trzy papierowe słupki błędów rywali; 1,3 s na „crushed” z góry spada zielony słupek z kartą sypialnianego komputera, o połowę niższy od reszty, a słupki rywali chwieją się od uderzenia; 2,0 s kamera dojeżdża do najniższego słupka.",
                 'Lektor EN: "That bedroom rig crushed the world\'s top image-recognition contest."'),
            ]),
            ("Pytanie i pomost 1993", [
                ("hak_pytanie", "Z", "naj", None,
                 "0,0 s gabinet Jensena (2012), czerń i szmaragd: Jensen w skórzanej kurtce trzyma wydruk wyników, na biurku leży pieczątka NO obok karty graficznej; 2,5 s na „said no” zerka na pieczątkę; 3,6 s na „ready for AI” regał za nim rozświetla się rzędami kart, Jensen unosi brwi (zdziwienie).",
                 'Lektor EN: "So why was the company that said no suddenly ready for AI?"'),
                ("hak_most", "PO", "pan", None,
                 "0,0 s nocna fasada baru przy Berryessa Road: zawieszka EAST SAN JOSE, 1993, neon, latarnie, auta z lat 80. na parkingu; kamera jedzie w prawo wzdłuż parkingu; 2,1 s na „loud” okno baru rozbłyska, w środku trzy sylwetki przy loży; 3,6 s kamera zatrzymuje się na ciepłym oknie; ściemnienie.",
                 'Lektor EN: "That answer starts inside a loud 1993 diner."'),
            ]),
        ]),
    ]),
    (1, "Three Strangers and a Broken Shape", "Denny's 1993, fatalny pitch w Sequoia, pułapka kwadratów NV1, zwolnienia i 5 milionów z Tokio, emulator IKOS za $1M i RIVA 128.", [
        ("Diner w East San Jose", "Denny's 1993 (Podejście 1: nocna loża)", [
            ("Założenie przy kawie", [
                ("dennys_trojka", "PŚ", "naj", None,
                 "0,0 s para unosi się z kawy, kamera szybko najeżdża na dzbanek i serwetkę trójki założycieli; 1,4 s zjeżdżają podpisy i tabliczka „$40,000”.",
                 'Lektor EN: "Jensen Huang, Chris Malachowsky, and Curtis Priem pooled $40,000 at Denny\'s."'),
                ("dennys_nazwa", "D", "naj", None,
                 "0,0 s dłoń z długopisem skreśla „NVISION” na serwetce; 1,8 s pisze „INVIDIA” → „NVIDIA”, a kropla kawy spada na słowo i barwi je szmaragdowym blaskiem.",
                 'Lektor EN: "They chose Latin invidia — turning rivals green."'),
                ("dennys_wyjscie", "PŚ", "jaz", None,
                 "0,0 s trójka zrywa się z loży z serwetką i biegnie w prawo za kadr; 2,2 s kamera robi szybki najazd na zszokowaną kelnerkę z tabliczką „CHECK?!”",
                 'Lektor EN: "All three quit their jobs to build 3D gaming chips."'),
            ]),
        ]),
        ("Pitch w Sequoia Capital", "Gabinet Dona Valentine'a 1993 (Podejście 1)", [
            ("Telefon i katastrofa", [
                ("valentine_tel", "PŚ", "naj", None,
                 "0,0 s telefon drga na mahoniowym biurku, Don Valentine z podpisem podnosi czarną słuchawkę; 1,9 s ze słuchawki wyskakuje dymek „GIVE HIM MONEY!”.",
                 'Lektor EN: "Wilf Corrigan called Don Valentine: fund this team."'),
                ("valentine_pitch", "PP", "szarp", None,
                 "0,0 s młody Jensen wchodzi z lewej ze stosem kartek biznesplanu; 1,8 s potyka się i wyrzuca kartki w powietrze — opadają zygzakiem wokół kamiennego Valentine'a.",
                 'Lektor EN: "Jensen later admitted his pitch was terrible."'),
                ("valentine_grozba", "Z", "naj", None,
                 "0,0 s zbliżenie na biurko: Valentine przesuwa czek „$2 MILLION”; 2,7 s gwałtownie dźga palcem z tabliczką „DON'T LOSE IT!”, Jensen przełyka ślinę.",
                 'Lektor EN: "Sequoia backed them anyway — and Valentine warned: lose my money, I\'ll kill you."'),
            ]),
        ]),
        ("Pułapka kwadratów NV1", "Ciemny stół inżynierski 1995 (Podejście 1)", [
            ("Kwadraty vs trójkąty", [
                ("nv1_porty", "D", "naj", None,
                 "0,0 s zawieszka „1995 · NV1”, kamera jedzie wzdłuż ciemnej płytki karty NV1; 2,4 s dwa wtyki padów Sega Saturn wpinają się z klikiem w gniazda karty.",
                 'Lektor EN: "Their 1995 NV1 chip even bolted Sega Saturn gamepad ports onto PCs."'),
                ("nv1_kwadraty", "PŚ", "pan", None,
                 "0,0 s na ciemnej tablicy układają się błyszczące zielone kwadraty tworząc gładką kulę; 2,6 s Curtis i Chris dumnie kiwają głowami przy schemacie.",
                 'Lektor EN: "Instead of triangles, Nvidia gambled everything on curved squares called quads."'),
                ("nv1_mlot", "PP", "szarp", None,
                 "0,0 s nad zielonymi kwadratami pojawia się ciemny cień z góry; 1,7 s gigantyczny stalowy trójkąt „DIRECTX” spada z hukiem i rozgniata kwadraty na drzazgi.",
                 'Lektor EN: "Microsoft built DirectX on triangles — crushing quads."'),
                ("nv1_polki", "PP", "odj", None,
                 "0,0 s w ciasnym biurze Santa Clara 1996 sypią się zwrócone pudełka NV1; 2,8 s nad drzwiami na nitce spada zegar i przeskakuje z 90 na „30 DAYS”.",
                 'Lektor EN: "Almost every NV1 came back from the stores, and cash ran nearly dry."'),
            ]),
        ]),
        ("30 dni od śmierci (poważne)", "Biuro Santa Clara 1996 → Gabinet Segi w Tokio 1996", [
            ("Zwolnienia i Tokio", [
                ("zwolnienia_96", "PO", "odj", None,
                 "0,0 s scena poważna bez gagów: półmrok w biurze, trzy sylwetki podnoszą szare kartony z biurek; 2,4 s wychodzą w ciszy w prawo, zostawiając puste krzesła.",
                 'Lektor EN: "Jensen had to lay off about half of his hundred employees."'),
                ("tokio_wejscie", "PP", "naj", None,
                 "0,0 s scena poważna: nocny gabinet shoji w Tokio (zawieszka „TOKYO, 1996”), światła miasta migoczą; 1,8 s z lewej wchodzi Jensen z teczką NV2 przed Shoichiro Irimajiriego z podpisem.",
                 'Lektor EN: "Nearly broke, Jensen went to face Sega\'s boss, Shoichiro Irimajiri."'),
                ("tokio_spowiedz", "Z", "naj", None,
                 "0,0 s scena poważna bez gagów: zbliżenie na niski stół shoji; 1,9 s Jensen kładzie gruby kontrakt NV2 i cofa dłonie, Irimajiri uważnie słucha.",
                 'Lektor EN: "He admitted NV2 was the wrong design, and asked Sega to cancel — but still pay."'),
                ("tokio_ratunek", "PŚ", "naj", None,
                 "0,0 s Irimajiri kłania się i rzuca ciężki czek „$5 MILLION” na dłonie Jensena; 2,9 s Jensen drży pod ciężarem i upada na ziemię z czekiem.",
                 'Lektor EN: "Moved by his honesty, Irimajiri turned $5 million into a lifeline investment."'),
            ]),
        ]),
        ("Ostatni strzał: IKOS i RIVA 128", "Biuro Santa Clara 1996–1997 (Podejście 1)", [
            ("Emulator i triumf 1997", [
                ("ikos_sejf", "PP", "naj", None,
                 "0,0 s otwarty stalowy sejf „$3M” w biurze Santa Clara; 2,3 s wielka czarna szafa „IKOS · $1M” zjeżdża na nitkach i jednym kłapnięciem połyka trzecią część gotówki.",
                 'Lektor EN: "Then Jensen bought a giant chip emulator from a company about to shut down."'),
                ("ikos_wyscig", "PŚ", "pan", None,
                 "0,0 s dwaj inżynierowie biegną z rolkami schematów wokół szafy IKOS; 2,2 s zielone diody migają szybciej, a kalendarz na ścianie zrzuca kartki od 1 do 9.",
                 'Lektor EN: "With cash for one shot, they skipped the prototype and went straight to the factory."'),
                ("riva_premiera", "PP", "naj", None,
                 "0,0 s na ciemnym stole 1997 wjeżdża błyszcząca zielona karta „RIVA 128” z trójkątami; 2,6 s taśma wyrzuca kolumnę pudełek z tabliczką „1,000,000 SOLD”.",
                 'Lektor EN: "In August 1997, the RIVA 128 shipped — a million sold in four months."'),
                ("riva_przychod", "D", "naj", None,
                 "0,0 s detal wykresu kwartalnego na ciemnym tle: słupek stoi na „$5.5M”; 1,8 s wystrzeliwuje czterokrotnie w górę do „$23.5M” z zielonymi iskrami.",
                 'Lektor EN: "Within a year, sales jumped from $5 million to $87 million."'),
                ("riva_zegar", "Z", "odj", None,
                 "0,0 s zbliżenie na tykający zegar „30 DAYS” w biurze, czyjaś ręka sięga wyłącznika; 2,8 s Jensen chwyta dłoń i wiesza zegar jeszcze wyżej z uśmiechem.",
                 'Lektor EN: "Nvidia survived — yet Jensen kept reminding everyone they were thirty days from ruin."'),
            ]),
        ]),
    ]),
    (2, "The Assassin of Kings", "IPO 1999, GeForce 256, pojedynek i upadek 3dfx, odejście Curtisa Priema i rekrutacja Iana Bucka ze Stanforda.", [
        ("IPO i narodziny GPU", "Parkiet Nasdaq 1999 → Tokio → Stół inżynierski", [
            ("Nasdaq i GeForce 256", [
                ("ipo_dzwon", "PO", "naj", None,
                 "0,0 s parkiet Nasdaq (zawieszka „JANUARY 22, 1999”), dzwon bije; 2,2 s wielka tablica rozbłyska „NVDA · $12” i spada prospekt SEC S-1 z liczbą „$92.7M”.",
                 'Lektor EN: "In January 1999, Nvidia went public at $12 a share."'),
                ("sega_sprzedaz", "PŚ", "naj", None,
                 "0,0 s gabinet w Tokio: urzędnik Segi zadowolony podbija kwit „$5M → $15M” i wychodzi w prawo; 2,1 s za oknem za jego plecami zielony wykres przebija dach.",
                 'Lektor EN: "Sega cashed out $15 million — decades too early."'),
                ("geforce_gpu", "D", "naj", None,
                 "0,0 s detal płyty głównej 1999: spocony CPU ugina się pod stosem wielokątów; 2,2 s zjeżdża lśniący chip „GEFORCE 256 · GPU” i lekko podnosi ciężar jedną ręką.",
                 'Lektor EN: "Months later, GeForce 256 was sold as the world\'s first GPU, taking 3D math off the CPU."'),
            ]),
        ]),
        ("Pojedynek z 3dfx", "Neonowa arena targów 3D 1999–2000 (Podejście 3)", [
            ("Upadek króla Voodoo", [
                ("dfx_krol", "PP", "pan", None,
                 "0,0 s neonowa arena targów 3D: kamera zbliża się na podium wielkiego prezesa 3dfx w koronie „VOODOO”; 2,2 s po lewej rozstawia się stoisko NVIDII.",
                 'Lektor EN: "One rival ruled 3D gaming like royalty: 3dfx, makers of Voodoo cards."'),
                ("dfx_wyscig", "PŚ", "jaz", None,
                 "0,0 s z lewej z linii NVIDII co 0,8 s wyskakują zielone pudełka „6 MONTHS”; 2,2 s podium 3dfx trzęsie się, a ich spóźnione pudełko pęka na pół.",
                 'Lektor EN: "Nvidia shipped faster chips every six months until 3dfx stumbled and cracked."'),
                ("dfx_korona", "Z", "szarp", None,
                 "0,0 s zbliżenie na stół: złota korona Voodoo spada prosto na umowę SEC „$70 MILLION”; 2,1 s zielone światło zalewa scenę, rywal znika za kulisą.",
                 'Lektor EN: "In December 2000, Nvidia bought what was left of 3dfx for $70 million plus stock."'),
                ("priem_odchodzi", "PŚ", "odj", None,
                 "0,0 s biuro Santa Clara: Curtis Priem wrzuca plik akcji do pudła „CHARITY” z uśmiechem; 2,8 s macha na pożegnanie i wychodzi w lewo pod zegarem „30 DAYS”.",
                 'Lektor EN: "Co-founder Curtis Priem sold his shares by 2006, giving hundreds of millions away."'),
            ]),
        ]),
        ("Dziwak ze Stanforda", "Laboratorium Stanforda 2004 (Podejście 1) → Santa Clara 2006", [
            ("Ian Buck i darmowy krzem", [
                ("stanford_buck", "PP", "naj", None,
                 "0,0 s sala na Stanfordzie (zawieszka „STANFORD, 2004”), Ian Buck z podpisem wpina kable do stosu kart graficznych; 2,5 s tablica za nim rozświetla się napisem „BROOK GPU”.",
                 'Lektor EN: "At Stanford, PhD student Ian Buck hacked gaming cards to run science."'),
                ("stanford_haki", "Z", "naj", None,
                 "0,0 s zbliżenie na tablicę: wzory matematyczne zakładają śmieszne pikselowe hełmy i wskakują w kartę; 2,1 s Ian Buck kręci głową i ściera kredę.",
                 'Lektor EN: "Scientists hated hiding physics as fake video pixels."'),
                ("buck_rekrutacja", "PŚ", "jaz", None,
                 "0,0 s drzwi Stanforda otwierają się z lewej, wchodzi dojrzały Jensen w czarnej skórzanej kurtce; 2,4 s ściska rękę Iana Bucka i obaj wychodzą w prawo z kartą.",
                 'Lektor EN: "Jensen hired Buck in 2004 and pitched an idea everyone called crazy."'),
                ("cuda_pomysl", "PŚ", "naj", None,
                 "0,0 s ciemne laboratorium krzemu Santa Clara 2006: Jensen i Buck wchodzą z lewej przed wielki ekran schematu; 2,6 s na „free” ekran zapala się szmaragdową kratką.",
                 'Lektor EN: "Put a science engine inside every gaming chip — and ship software free."'),
            ]),
        ]),
    ]),
    (3, "The Suicide Bet on Free Silicon", "Premiera CUDA 2006, pusta autostrada, podwójny cios 2008 (Bumpgate $196M i krach 80%), bunt Wall Street i powrót do odmówionego e-maila 2009.", [
        ("Zakład na CUDA", "Ciemny stół krzemowy 2006 (Podejście 2) → Laboratorium", [
            ("Darmowy krzem", [
                ("cuda_wafel", "D", "naj", None,
                 "0,0 s zawieszka „2006 · CUDA”, okrągły wafel krzemowy lśni na ciemnym stole; 2,2 s w każdy kwadracik chipu wpada z góry szmaragdowy rdzeń „CUDA”.",
                 'Lektor EN: "In November 2006, Nvidia launched CUDA — and started building it into every gaming chip."'),
                ("cuda_koszt", "PP", "odj", None,
                 "0,0 s w laboratorium gracz w słuchawkach ogląda pudełko z tabliczką „CUDA?”; 1,9 s obok stos złotych monet na wadze marży zjeżdża gwałtownie w dół.",
                 'Lektor EN: "Gamers never requested it, and profit margins bled."'),
                ("cuda_brak_klienta", "PO", "pan", None,
                 "0,0 s szeroka szmaragdowa autostrada obwodów ciągnie się w głąb ciemnej sceny; 2,4 s jedzie po niej jeden malutki papierowy samochodzik „LAB” w pustce.",
                 'Lektor EN: "Jensen spent hundreds of millions building a ten-lane highway with zero traffic."'),
            ]),
        ]),
        ("Podwójna katastrofa 2008", "Ciemne laboratorium 2008 (Podejście 2) i dokument SEC", [
            ("Bumpgate i krach 80%", [
                ("bump_dym", "PP", "szarp", None,
                 "0,0 s ciemne laboratorium (zawieszka „JULY 2008”), trzy rzędy laptopów strzelają iskrami; 2,1 s gęsty jasny dym unosi się wyraźnie na ciemnogranatowej ścianie.",
                 'Lektor EN: "In July 2008, defective solder inside laptop chips sparked mass hardware failures."'),
                ("bump_sec", "D", "naj", None,
                 "0,0 s detal formularza „SEC FORM 10-Q” na ciemnym stole; 2,2 s ciężki czerwony stempel „-$196 MILLION” uderza w papier, a obok pęka słupek zysku.",
                 'Lektor EN: "SEC filings revealed a brutal $196 million charge to fix broken laptops."'),
                ("krach_80", "PP", "odj", None,
                 "0,0 s scena poważna bez gagów: wielki ścienny wykres giełdowy w ciemnym biurze; 2,0 s czerwona linia leci pionowo w dół z napisem „-80%”, inżynierowie nieruchomieją.",
                 'Lektor EN: "Then the 2008 crash hit, and Nvidia\'s stock lost over 80% in a year."'),
                ("wallstreet_bunt", "PP", "szarp", None,
                 "0,0 s z lewej wchodzi zwarty rząd analityków Wall Street w garniturach; 1,8 s podnoszą wysokie czerwone tabliczki „KILL CUDA!” w stronę Jensena.",
                 'Lektor EN: "Investors called CUDA a money pit and wanted it gone."'),
                ("samotny_cuda", "Z", "naj", None,
                 "0,0 s scena poważna bez gagów: analitycy odchodzą w mrok; 2,2 s zbliżenie na samotnego Jensena podkreślającego zielone „CUDA”, nad nim tyka zegar „30 DAYS”.",
                 'Lektor EN: "Jensen refused, keeping CUDA inside every single chip despite Wall Street\'s rage."'),
            ]),
        ]),
        ("Powrót do odmowy 2009", "Toronto 2009 → Santa Clara 2009 → Toronto 2009", [
            ("Dlaczego powiedzieli NIE", [
                ("powrot_2009", "PP", "naj", None,
                 "0,0 s ten sam nocny gabinet w Toronto (2009): profesor przy pulpicie z CRT, śnieg za oknem; 1,8 s na „Geoffrey Hinton's” kamera dojeżdża do mosiężnej tabliczki PROF. G. HINTON na pulpicie; 2,9 s wciska ENTER; 4,0 s na „free hardware” koperta FREE GPU? wyskakuje z ekranu i leci w prawo.",
                 'Lektor EN: "That was the year Geoffrey Hinton\'s email arrived, asking for free hardware."'),
                ("hinton_cytat", "Z", "naj", None,
                 "0,0 s zbliżenie na monitor CRT z tekstem „1,000 RESEARCHERS · 1 FREE CARD?”; 2,6 s w okularach Hintona migają setki małych ikon kart graficznych.",
                 'Lektor EN: "He told a thousand machine-learning researchers to buy Nvidia — surely one was free?"'),
                ("odmowa_powod", "PŚ", "szarp", None,
                 "0,0 s to samo biuro NVIDII (2009): kierownik przy biurku z rachunkami, czerwona księga z ujemnym saldem; 0,6 s na „cash” z otwartej kasetki wypada ostatni banknot; 2,9 s na „no” pieczątka NO odbija kopertę FREE GPU?, która odlatuje w lewo.",
                 'Lektor EN: "Bleeding cash after the crash, Nvidia said no."'),
                ("hinton_studenci", "PP", "naj", None,
                 "0,0 s gabinet w Toronto: Hinton trzyma odbitą kopertę z czerwonym NO; 0,6 s na „shrugged” wzrusza ramionami; 1,4 s z prawej wchodzą dwaj studenci; 2,5 s zawieszka ALEX KRIZHEVSKY nad pierwszym, 3,7 s ILYA SUTSKEVER nad drugim; 4,4 s na „shopping” Hinton podaje Alexowi kartkę z listą zakupów, studenci kiwają głowami i wychodzą w prawo.",
                 'Lektor EN: "Hinton shrugged and sent two students — Alex Krizhevsky and Ilya Sutskever — shopping."'),
            ]),
        ]),
    ]),
    (4, "The Bedroom That Changed the World", "Sypialnia w Toronto 2012, wybuch AlexNet, zwrot NVIDII na AI, osobiste wniesienie DGX-1 do OpenAI (klamra), tatuaż za $100 i 480 akcji.", [
        ("Sypialnia w Toronto (2012)", "Sypialnia Krizhevsky'ego (Podejście 3) → Detale", [
            ("AlexNet i autostrada", [
                ("alex_zakup", "PP", "naj", None,
                 "0,0 s ta sama sypialnia w Toronto (2012): Alex przy biurku z otwartą obudową PC, obok dwa pudełka GTX 580; 2,1 s na „bolted” wsuwa pierwszą kartę do gniazda i dokręca śrubkę; 4,4 s drugą kartę; 6,3 s zielone diody kart zapalają się, wiatraki ruszają.",
                 'Lektor EN: "In 2012, Krizhevsky bolted two GeForce GTX 580 cards into his bedroom desktop."'),
                ("alex_prad", "PŚ", "szarp", None,
                 "0,0 s ta sama sypialnia: PC grzeje, wiatraki szumią, licznik prądu na ścianie wiruje; 1,4 s z prawej wchodzi tata Alexa z kopertą rachunku; 3,7 s na „his parents paid” rozkłada rachunek HYDRO BILL; 5,2 s na „electricity” robi wielkie oczy (zdziwienie), licznik przyspiesza, kamera lekko podskakuje.",
                 'Lektor EN: "Hinton later joked: we paid for the cards — his parents paid for the electricity."'),
                ("alex_cuda", "D", "naj", None,
                 "0,0 s detal szmaragdowej autostrady CUDA znanej z aktu III; 1,6 s zamiast jednego auta nagle pędzą tysiące świetlnych impulsów neuronowych rozświetlając układ.",
                 'Lektor EN: "Their engine was CUDA — a highway analysts hated."'),
                ("alex_wygrana", "D", "naj", None,
                 "0,0 s detal: ta sama tablica wyników na sztaludze we Florencji (2012); 0,6 s na „won” dłoń Alexa przypina kartę ALEXNET nad najniższym słupkiem; 2,9 s na „15% errors” pod słupkiem pojawia się 15%; 5,6 s kamera przejeżdża w prawo do słupka rywala i na „26%” pojawia się 26%.",
                 'Lektor EN: "AlexNet won ImageNet 2012 with 15% errors — the runner-up made 26%."'),
            ]),
        ]),
        ("Zwrot w jedną noc", "Nowoczesna hala Santa Clara (Podejście 3) → Detal DGX-1", [
            ("NVIDIA = AI", [
                ("email_ai", "PP", "naj", None,
                 "0,0 s gabinet Jensena (2012): Jensen z wydrukiem wyników przed szklaną tablicą z napisem GAMING COMPANY; 0,6 s na „saw that result” unosi wydruk; 2,1 s na „bet” skreśla GAMING; 3,7 s na „on AI” pisze nad nim AI, dioda karty na biurku zapala się szmaragdowo.",
                 'Lektor EN: "Jensen saw that result and bet the whole company on AI."'),
                ("dally_cytat", "PŚ", "pan", None,
                 "0,0 s ten sam gabinet: Jensen przy biurku, na blacie karta GPU zamknięta w łańcuch z kłódką; 1,4 s kamera przejeżdża w prawo do Billa Dally'ego, zawieszka BILL DALLY; 3,7 s na „GPUs had the power” karta pod łańcuchem jarzy się; 6,3 s na „CUDA unlocked it” Dally przekręca klucz CUDA, kłódka odskakuje, łańcuch spada, karta rozbłyska.",
                 'Lektor EN: "His chief scientist Bill Dally put it simply: the GPUs had the power — CUDA unlocked it."'),
                ("dgx_budowa", "D", "naj", None,
                 "0,0 s detal na ciemnym stole: 250 malutkich szarych serwerów wjeżdża z obu stron; 2,0 s z błyskiem sprasowują się w jedną czarno-złotą skrzynię „DGX-1”.",
                 'Lektor EN: "Nvidia squeezed the power of 250 servers into one DGX-1 box."'),
            ]),
        ]),
        ("Klamra 2016: OpenAI", "Jasny loft OpenAI w San Francisco (Podejście 2)", [
            ("Osobista dostawa i dedykacja", [
                ("dgx_niesie", "PP", "jaz", None,
                 "0,0 s jasny loft OpenAI (zawieszka „SAN FRANCISCO, 2016”), drzwi otwierają się z lewej; 1,8 s wchodzi Jensen niosąc ciężką skrzynię DGX-1 oburącz i stawia ją na stole.",
                 'Lektor EN: "In 2016, Jensen hand-delivered the first DGX-1 straight to OpenAI."'),
                ("dgx_ilya", "PŚ", "naj", None,
                 "0,0 s z prawej podchodzi Ilya Sutskever i ściska dłoń Jensena nad DGX-1; 2,1 s nad stołem na chwilę miga echo pieczątki „NO”, którą blask skrzyni przykrywa.",
                 'Lektor EN: "Waiting inside was Ilya Sutskever — Hinton\'s student from that bedroom win."'),
                ("dgx_podpis", "Z", "naj", None,
                 "0,0 s zbliżenie na pokrywę DGX-1: dłoń Jensena z czarnym flamastrem kreśli dedykację „TO THE FUTURE”; 2,6 s skrzynia rozbłyska szmaragdowym światłem.",
                 'Lektor EN: "Jensen signed the lid: to the future of computing."'),
            ]),
        ]),
        ("Cena obsesji i klamra", "Salon tatuażu 2017 → Wykres 2024 → Denny's 2023 → Hala", [
            ("Tatuaż, 480 akcji i klamra", [
                ("tatuaz_100", "PP", "naj", None,
                 "0,0 s neonowy salon tatuażu (zawieszka „2017 · $100”), ekran pokazuje „$100”; 2,5 s Jensen podwija rękaw kurtki przed tatuażystą z brzęczącą igłą.",
                 'Lektor EN: "Jensen once promised: if the stock hit $100, he\'d get the logo tattooed."'),
                ("tatuaz_placz", "Z", "szarp", None,
                 "0,0 s zbliżenie na fotel: igła dotyka ramienia i z oczu Jensena tryskają dwie papierowe fontanny łez; 2,5 s dwójka dzieci łapie się za głowy „DAD, RELAX!”.",
                 'Lektor EN: "It hit $100. He cried like a baby — and his kids told him to control himself."'),
                ("splity_480", "D", "odj", None,
                 "0,0 s detal na ciemnym tle: pojedynczy papierowy bilet „1999 · $12” otwiera się; 2,2 s rozkłada się w gigantyczny szmaragdowy wachlarz „480 SHARES”.",
                 'Lektor EN: "By 2024, one $12 IPO share had become 480 — in a company worth trillions."'),
                ("dennys_tabliczka", "PP", "naj", None,
                 "0,0 s ta sama czerwona loża Denny's w jasnym świetle dnia 2023, kawa blisko Jensena, zjeżdża mosiężna plakietka; 3,1 s Jensen rzuca karty za siebie i sięga po kawę do ust.",
                 'Lektor EN: "Even that East San Jose Denny\'s bolted a plaque above their corner booth."'),
                ("klamra_koniec", "PŚ", "odj", None,
                 "0,0 s ta sama hala centrum danych (2024): Jensen stoi między szafami; na ścianie wisi oprawiona koperta z czerwonym NO z 2009; 0,6 s na „refused” Jensen patrzy na nią; 2,9 s na „killed CUDA” fala szmaragdowych diod przebiega po szafach; 5,2 s na „thirty-day clock” zegar 30 DAYS na ścianie tyka; 6,3 s kamera odjeżdża, światła rampy gasną.",
                 'Lektor EN: "They refused one free card — but never killed CUDA, and never stopped the thirty-day clock. Paper Theatre."'),
            ]),
        ]),
    ]),
]

# Zapis ciągłości każdego ujęcia (Wytyczne 1.35): klucz → ("ciąg" | "skok: łącznik", wejście, wyjście)
CIAGLOSC_UJEC = {
    "zap_1": ("skok: zimne otwarcie na ruchu; lektor mówi od 1. sekundy", "siatka kwadratów NV1", "stalowy trójkąt DirectX"),
    "zap_2": ("skok: rytm uderzeń zapowiedzi (szafa IKOS)", "sejf $3M w biurze", "szafa IKOS zjeżdża"),
    "zap_3": ("skok: rytm uderzeń zapowiedzi (korona 3dfx)", "arena 3D 1999", "korona 3dfx spada"),
    "zap_4": ("skok: rytm uderzeń zapowiedzi (dym Bumpgate)", "ciemne lab 2008", "laptopy dymią"),
    "zap_5": ("skok: finał zapowiedzi, ściemnienie pod kurtynę", "loft OpenAI", "ściemnienie pod kurtynę"),
    "kurtyna": ("skok: kurtyna rozsuwa się na halę centrum danych 2024", "kurtyna rozsuwa się na szafy serwerowe", "drzwi szafy uchylone, świecące karty"),
    "hak_email": ("skok: z hali 2024 cofamy się do 2009, zawieszka TORONTO, 2009", "profesor przy CRT w nocnym gabinecie", "koperta FREE GPU? wylatuje w prawo"),
    "hak_dym": ("skok: kierunek przez cięcie — koperta wyleciała w prawo → wpada z lewej w biurze NVIDII", "koperta wpada z lewej na biurko", "czerwone NO na kopercie"),
    "hak_sypialnia": ("skok: skok 3 lata naprzód, zawieszka TORONTO, 2012", "sypialnia, dwaj studenci przy PC", "PC żarzy się jak piec"),
    "hak_wykres": ("skok: czerwony żar komputera → tablica wyników konkursu na sztaludze", "tablica z trzema słupkami rywali", "najniższy zielony słupek, rywale chwieją się"),
    "hak_pytanie": ("skok: z tablicy wyników do gabinetu Jensena, który trzyma ich wydruk", "Jensen z wydrukiem, pieczątka NO na biurku", "regał kart rozświetlony, zdziwienie"),
    "hak_most": ("skok: pytanie bez odpowiedzi → noc 1993, zawieszka EAST SAN JOSE, 1993", "nocny parking baru", "ciepłe okno baru, ściemnienie"),
    "dennys_trojka": ("skok: z ciepłego okna baru do środka, do loży ze stolikiem", "nocna loża Denny's z trójką założycieli", "podpisy trzech założycieli"),
    "dennys_nazwa": ("skok: cięcie na detal serwetki leżącej przed trójką", "serwetka NVISION", "zmiana na NVIDIA"),
    "dennys_wyjscie": ("skok: powrót do loży Denny's; cała trójka wychodzi w prawo", "trójka wstaje ze stolika", "kelnerka patrzy na pusty stolik"),
    "valentine_tel": ("skok: dzwonek telefonu przenosi do gabinetu Sequoia Capital 1993", "Valentine przy mahoniowym biurku", "podnosi słuchawkę"),
    "valentine_pitch": ("ciąg", "ten sam gabinet Sequoia; Jensen wchodzi z lewej do siedzącego Valentine'a", "kartki lecą na ziemię"),
    "valentine_grozba": ("ciąg", "ten sam gabinet i biurko po rozsypaniu kartek", "czek $2 MILLION i groźba"),
    "nv1_porty": ("skok: czek $2M przechodzi w gotową płytkę NV1 z 1995", "detal płytki NV1", "podświetlone porty SEGA"),
    "nv1_kwadraty": ("skok: z płytki NV1 na tablicę z kwadratami obok niej", "Jensen i Priem układają 9 kwadratów", "gotowa siatka kwadratów"),
    "nv1_mlot": ("ciąg", "ta sama tablica i stół NV1 — stalowy trójkąt miażdży kwadraty", "stalowy trójkąt DirectX", "rozsypane kwadraty"),
    "nv1_polki": ("skok: rozbita karta NV1 → zwrócone pudełka w biurze Santa Clara 1996", "puste biuro Santa Clara", "stos zwrotów i zegar 30 DAYS"),
    "zwolnienia_96": ("skok: to samo biuro po spadku zegara — pracownicy wychodzą z kartonami", "szereg inżynierów z kartonami", "wychodzą w prawo, Jensen zostaje"),
    "tokio_wejscie": ("skok: wyjście przez drzwi w prawo → wejście z lewej w Tokio 1996", "gabinet shoji w Tokio, Irimajiri czeka", "Jensen wchodzi z kontraktem NV2"),
    "tokio_spowiedz": ("ciąg", "ten sam gabinet shoji i stół z kontraktem NV2", "Jensen kładzie kontrakt na stole"),
    "tokio_ratunek": ("ciąg", "ten sam gabinet shoji — finał rozmowy o świcie", "Irimajiri podaje czek $5 MILLION"),
    "ikos_sejf": ("skok: koperta $5M z Tokio zasila sejf w biurze Santa Clara", "sejf $3M w biurze", "szafa IKOS $1M zjeżdża z góry"),
    "ikos_wyscig": ("ciąg", "to samo biuro Santa Clara z szafą IKOS", "licznik miesięcy dobiega do 9/9"),
    "riva_premiera": ("skok: zielony błysk z emulatora IKOS rodzi kartę RIVA 128 w 1997", "błyszcząca RIVA 128", "kolumna pudełek 1M SOLD"),
    "riva_przychod": ("skok: kolumna sprzedanych pudełek przechodzi w skok słupka przychodu", "wykres $5.5M", "słupek rośnie do $23.5M"),
    "riva_zegar": ("skok: z wykresu powrót do zegara 30 DAYS w biurze Santa Clara", "zegar 30 DAYS w biurze", "zostaje na ścianie na zawsze"),
    "ipo_dzwon": ("skok: tykanie zegara przechodzi w dzwon Nasdaq 1999", "arena Nasdaq, NVDA $12", "bilet IPO i raport S-1"),
    "sega_sprzedaz": ("skok: konfetti IPO 1999 przenosi do gabinetu Segi sprzedającej akcje", "Irimajiri przy stole w Tokio", "słupek NVDA rośnie po sprzedaży"),
    "geforce_gpu": ("skok: zielony wykres przechodzi w premierę chipu GeForce 256", "detal GeForce 256", "CPU przekazuje trójkąt do GPU"),
    "dfx_krol": ("skok: chip GeForce 256 wjeżdża na arenę targów 3D przeciw 3dfx", "Król 3dfx na podium, Jensen po lewej", "zaczyna się starcie"),
    "dfx_wyscig": ("ciąg", "ta sama arena targów 3D — wyścig co 6 miesięcy", "podium 3dfx zaczyna się chwiać"),
    "dfx_korona": ("ciąg", "ta sama arena targów — upadek korony 3dfx na umowę $70M", "korona ląduje na czeku $70M"),
    "priem_odchodzi": ("skok: z areny targów do biura Santa Clara na pożegnanie Priema", "Priem stoi przy kartonie CHARITY", "odchodzi w lewo z uśmiechem"),
    "stanford_buck": ("skok: nowy wątek naukowy z zawieszką STANFORD, 2004", "Ian Buck przy tablicy BrookGPU", "karty podłączone kablami"),
    "stanford_haki": ("ciąg", "ta sama sala Stanforda — zbliżenie na tablicę BrookGPU", "schemat PIXEL HACK na tablicy"),
    "buck_rekrutacja": ("ciąg", "ta sama sala Stanforda — Jensen wchodzi z lewej", "Jensen i Buck wychodzą w prawo"),
    "cuda_pomysl": ("skok: wyjście w prawo ze Stanforda → wejście z lewej w laboratorium Santa Clara", "Jensen i Buck wchodzą do labu", "schemat CUDA ENGINE · FREE"),
    "cuda_wafel": ("skok: schemat z ekranu staje się prawdziwym waflem krzemowym 2006", "obracający się wafel", "baner CUDA INSIDE wpada z iskrami"),
    "cuda_koszt": ("skok: gotowy chip trafia do rąk gracza w laboratorium", "gracz z pudełkiem CUDA?", "słupek MARGIN spada w dół"),
    "cuda_brak_klienta": ("skok: spadek marży zamienia się w pustą autostradę obwodów", "pusta autostrada CUDA", "jedzie jedno małe autko LAB"),
    "bump_dym": ("skok: pusta autostrada pęka pod dymiącymi laptopami w lipcu 2008", "ciemne lab, 3 laptopy", "iskry i gęsty jasny dym"),
    "bump_sec": ("skok: dym opada na urzędowy dokument SEC Form 10-Q", "dokument SEC 10-Q", "czerwony stempel -$196M"),
    "krach_80": ("skok: czerwony stempel -$196M przechodzi w czerwony krach -80% na ścianie", "wykres -80% i dwaj inżynierowie", "cisza w biurze"),
    "wallstreet_bunt": ("skok: z krachu -80% na gniew analityków Wall Street", "ciemne lab, analitycy wchodzą z lewej", "tabliczki KILL CUDA!"),
    "samotny_cuda": ("ciąg", "to samo ciemne laboratorium po odejściu analityków", "samotny Jensen i zegar 30 DAYS"),
    "powrot_2009": ("skok: zegar 30 DAYS i brak klientów CUDA wracają do nocnego gabinetu Hintona z prologu", "Hinton przy CRT w Toronto", "koperta FREE GPU? leci w prawo"),
    "hinton_cytat": ("ciąg", "ten sam gabinet Hintona — zbliżenie na monitor CRT", "baner 1,000 RESEARCHERS · 1 FREE CARD?"),
    "odmowa_powod": ("skok: koperta wyleciała w prawo → leży na biurku w biurze NVIDII z prologu", "kierownik przy rachunkach", "koperta z NO odlatuje w lewo"),
    "hinton_studenci": ("skok: koperta odleciała w lewo → wraca do gabinetu w Toronto", "Hinton z kopertą NO", "studenci wychodzą w prawo"),
    "alex_zakup": ("skok: studenci wyszli na zakupy → sypialnia z prologu, rok 2012", "Alex przy otwartym PC", "dwie karty świecą, wiatraki ruszają"),
    "alex_prad": ("ciąg", "ta sama sypialnia, PC grzeje", "tata z rachunkiem HYDRO BILL"),
    "alex_cuda": ("skok: praca kart GTX 580 otwiera wnętrze rozświetlonej autostrady CUDA", "autostrada obwodów", "tysiące zielonych impulsów"),
    "alex_wygrana": ("skok: impulsy z autostrady CUDA → ta sama tablica wyników co w haku", "tablica wyników we Florencji", "15% i 26% pod słupkami"),
    "email_ai": ("skok: wydruk tej samej tablicy wyników trafia do gabinetu Jensena z haka", "Jensen przed tablicą GAMING COMPANY", "napis AI nad skreślonym GAMING"),
    "dally_cytat": ("ciąg", "ten sam gabinet, karta w łańcuchu", "kłódka otwarta, karta rozbłyska"),
    "dgx_budowa": ("skok: masowa produkcja kart zwęża się do sprasowania 250 serwerów w DGX-1", "250 serwerów z obu stron", "czarno-złota skrzynia DGX-1"),
    "dgx_niesie": ("skok: gotowy DGX-1 wchodzi w rękach Jensena z lewej do loftu OpenAI 2016", "loft OpenAI, pusty stół", "Jensen stawia DGX-1 na stole"),
    "dgx_ilya": ("ciąg", "ten sam stół w lofcie OpenAI — Ilya wchodzi z prawej", "uścisk dłoni nad DGX-1"),
    "dgx_podpis": ("ciąg", "zbliżenie na pokrywę tego samego DGX-1", "dedykacja TO THE FUTURE OF COMPUTING"),
    "tatuaz_100": ("skok: szmaragdowy błysk DGX-1 przechodzi w neon salonu tatuażu 2017", "Jensen i tatuażysta", "igła zbliża się do ramienia"),
    "tatuaz_placz": ("ciąg", "ten sam fotel w salonie tatuażu", "fontanny łez i dzieci DAD, RELAX!"),
    "splity_480": ("skok: logo z ramienia przechodzi w wachlarz 480 akcji do 2024", "bilet NVDA IPO $12", "wachlarz 480 SHARES"),
    "dennys_tabliczka": ("skok: wachlarz akcji wraca klamrą do loży Denny's z początku filmu (2023)", "dzienna loża Denny's", "mosiężna tabliczka $1 TRILLION BOOTH"),
    "klamra_koniec": ("skok: z loży Denny's 2023 wracamy do hali centrum danych z kurtyny", "Jensen w hali, koperta NO na ścianie", "odjazd i ściemnienie: koniec"),
}

# Przemiana stroju / wieku / wyrazu twarzy (Wytyczne 1.35)
PRZEMIANY = {
    "dennys_wyjscie": [("kelnerka", "kelnerka_o")],
    "valentine_grozba": [("jensen_mlody", "jensen_mlody_o")],
    "tokio_ratunek": [("jensen_mlody", "jensen_mlody_o")],
    "tatuaz_placz": [("jensen", "jensen_o")],
}
WEJSCIA_W_UJECIU = {
    "valentine_pitch": ["jensen_mlody"],
    "tokio_wejscie": ["jensen_mlody"],
    "buck_rekrutacja": ["jensen"],
    "cuda_pomysl": ["jensen", "buck"],
    "wallstreet_bunt": ["an_0", "an_1", "an_2"],
    "hinton_studenci": ["alex", "ilya"],
    "alex_prad": ["tata"],
    "dgx_niesie": ["jensen"],
    "dgx_ilya": ["ilya"],
}
WEJSCIA_NA_CIECIU = {
    "valentine_pitch": ["jensen_mlody"],
    "buck_rekrutacja": ["jensen"],
    "wallstreet_bunt": ["an_0", "an_1", "an_2"],
    "samotny_cuda": [],
    "dgx_ilya": ["ilya"],
    "alex_prad": ["tata"],
    "tatuaz_placz": ["dziecko1", "dziecko2"],
}

KLUCZ_KWESTII = {}
_NAGRANIA = {}


def kwestia(dzwiek):
    m = re.search(r'Lektor EN:\s*"([^"]+)"', dzwiek or "")
    return m.group(1) if m else ""


def slowa_kwestii(t):
    s = t
    for a, b in SLOWNIE.items():
        s = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", b, s)
    return re.findall(r"[a-zA-Z0-9']+", s)


def nagranie(dzwiek):
    txt = kwestia(dzwiek)
    if not txt or BEZ_NAGRAN[0] or not LEKTOR.exists():
        return None
    if not _NAGRANIA:
        for f in LEKTOR.glob("*.json"):
            if f.name.endswith(".slowa.json"):
                continue
            try:
                m = json.loads(f.read_text(encoding="utf-8"))
                if m.get("text") and m.get("seconds"):
                    _NAGRANIA[m["text"]] = float(m["seconds"])
            except Exception:
                pass
    return _NAGRANIA.get(txt)


def okno_tempa(dzwiek, hak=False):
    txt = kwestia(dzwiek)
    if not txt:
        return (0.0, 0.0)
    if not KLUCZ_KWESTII:
        KLUCZ_KWESTII.update({kwestia(x[5]): x[0] for _n, _t, _o, sc in AKTY for _s, _p, bt in sc for _b, sh in bt for x in sh})
    return (ODDECH.get(KLUCZ_KWESTII.get(txt), ODDECH_HAK if hak else ODDECH_DOM), len(slowa_kwestii(txt)) / TEMPO_EN)


def okno_kwestii(dzwiek, hak=False):
    start, dl = okno_tempa(dzwiek, hak)
    real = nagranie(dzwiek) if dl else None
    return (start, real if real else dl)


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def slowa_nagrania(dzwiek):
    import difflib
    txt = kwestia(dzwiek)
    if not txt or BEZ_NAGRAN[0] or not LEKTOR.exists():
        return None
    for f in LEKTOR.glob("*.slowa.json"):
        meta = json.loads(f.read_text(encoding="utf-8"))
        if meta.get("text") != txt:
            continue
        ws = [_norm(s) for s in slowa_kwestii(txt)]
        rt = [(_norm(p), w["a"]) for w in meta["slowa"] for p in slowa_kwestii(w["w"])]
        sm = difflib.SequenceMatcher(a=ws, b=[x[0] for x in rt], autojunk=False)
        m = {}
        for a, b, n in sm.get_matching_blocks():
            for j in range(n):
                m[a + j] = rt[b + j][1]
        if not m:
            return None
        dl = nagranie(dzwiek) or max(m.values()) + 0.4
        out, znane = [], sorted(m.items())
        for i in range(len(ws)):
            if i in m:
                out.append(m[i])
                continue
            lo = max(((k, v) for k, v in znane if k < i), default=(-1, 0.0))
            hi = min(((k, v) for k, v in znane if k > i), default=(len(ws), dl))
            out.append(lo[1] + (hi[1] - lo[1]) * (i - lo[0]) / (hi[0] - lo[0]))
        return out
    return None


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis, dźwięk).
    Pilnuje różnicy ≥ 0,25 s między sąsiednimi ujęciami, braku 3 ujęć z rzędu w przedziale 0,6 s
    oraz unikalnej długości każdego z 69 ujęć (brak powtarzających się czasów szablonu)."""
    out, prev, prev2, uzyte = [], None, None, set()
    for n, _, _, sceny in AKTY:
        k = 0
        for si, (_, _, beaty) in enumerate(sceny):
            for bi, (_, shots) in enumerate(beaty):
                for ui, (klucz, kadr, ruch, sec, opis, dzwiek) in enumerate(shots):
                    k += 1
                    if sec is None:
                        hak = klucz in HAK
                        granica = ("ujecie" if ui < len(shots) - 1 else "beat" if bi < len(beaty) - 1
                                   else "scena" if si < len(sceny) - 1 else "akt")
                        start, mowa = okno_kwestii(dzwiek, hak)
                        pauza = PAUZA_UJ.get(klucz, HAK_PAUZA if hak else PAUZA_PO_AKT.get(n, PAUZA_PO)[granica])
                        min_sec = round(start + mowa + 0.25, 1)
                        baza = round(start + mowa + pauza + WYDLUZ.get(klucz, 0.0), 1)
                        sec = baza
                        kroki = [0] + [s * d for d in range(1, 55) for s in (-1, 1)]
                        for krok in kroki:
                            kand = round(baza + krok * 0.1, 1)
                            if kand < max(2.8, min_sec) or kand > 10.6 or kand in uzyte:
                                continue
                            if prev is not None and abs(kand - prev) < 0.25:
                                continue
                            if prev is not None and prev2 is not None and max(kand, prev, prev2) - min(kand, prev, prev2) < 0.6:
                                continue
                            sec = kand
                            break
                    uzyte.add(round(sec, 1))
                    prev2, prev = prev, sec
                    if akt is None or akt == n:
                        out.append((n, k, klucz, kadr, ruch, sec, opis, dzwiek))
    return out


def kontrola_rytmu(rows=None):
    """Kontrola rytmu wg Wytycznych 1.9 i zasad 8.12.2026."""
    rows = rows or ujecia()
    uw = []
    for i, r in enumerate(rows):
        if r[2].startswith("zap_"):
            continue
        if 0 < i < len(rows) - 1 and r[5] < 3.0 and rows[i - 1][5] > 6.0 and rows[i + 1][5] > 6.0:
            uw.append(f"{r[2]}: samotne krótkie ujęcie {r[5]} s między {rows[i - 1][5]} a {rows[i + 1][5]} s")
        if i >= 2 and not rows[i - 2][2].startswith("zap_") and max(x[5] for x in rows[i - 2:i + 1]) - min(x[5] for x in rows[i - 2:i + 1]) < 0.6:
            uw.append(f"{r[2]}: trzy ujęcia z rzędu tej samej długości ({', '.join(str(x[5]) for x in rows[i - 2:i + 1])})")
        chwile = sorted(float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:,\d+)?)\s*s\b", r[6]))
        if kwestia(r[7]) and len(chwile) < 2:
            uw.append(f"{r[2]}: kwestia bez co najmniej 2 chwil wydarzeń w opisie ({chwile})")
        if r[2] not in CIAGLOSC_UJEC:
            uw.append(f"{r[2]}: brak wpisu w CIAGLOSC_UJEC")
    total = sum(r[5] for r in rows)
    sr = total / len(rows)
    if not (5.0 <= sr <= 6.5):
        uw.append(f"średnia długość ujęcia {sr:.2f} s poza 5,0–6,5 s")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    total = sum(r[5] for r in rows)
    uw = kontrola_rytmu(rows)
    zd = sum(1 for r in rows if r[3] in ("Z", "D")) / len(rows) * 100
    print(f"NVIDIA rozpiska: {len(rows)} ujęć, {int(total // 60)}:{total % 60:04.1f}, śr. {total / len(rows):.2f} s, Z+D {zd:.1f}%, uwagi rytmu: {len(uw)}")
    for u in uw:
        print("  UWAGA:", u)
    sys.exit(1 if uw else 0)
