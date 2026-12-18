"""Rozpiska filmu o firmie NVIDIA — „How Refusing One Free GPU Built a $3 Trillion Empire” (teatr papierowy, EN).

Źródło: szkic A „One Free Card” (wybrany 8.12.2026 — pierwszy długi film według zasad Oryginalność + Tempo z 8.12.2026).
Fakty i źródła (4 rodzaje: książki, podcasty/relacje, dokumenty SEC, prasa z epoki): ../KARTA.md.
Od tej chwili jedynym źródłem ujęć, kwestii, czasów i ciągłości jest ten plik.
- 73 ujęcia, ok. 7:05 (D12: akt 5 — krach 2022 i ChatGPT), średnio ok. 5,8 s na ujęcie (cel 5,0–6,5 s), 0 cięć w środku ujęcia,
- 5 ujęć zapowiedzi o zmiennym rytmie (2,4 / 0,6 / 2,1 / 1,1 / 2,1 s) + kurtyna 4,2 s, lektor od 1. sekundy,
- Z + D ≥ 30 %, 1–2 konkretne akcje w ujęciu na słowach lektora, sceny poważne bez gagów.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
JEZYK = "en"  # film tylko po angielsku (lektor_en.py, zloz.py)
LEKTOR = REPO / "output/nvidia/lektor_en"
TEMPO_EN = 2.64
# Pauzy pod retencję (Podręcznik → Retencja, 13.12.2026; film o Buffetcie: średnio 1,8 s ciszy między zdaniami
# i odpływ widzów w 2:20–3:30). Głos płynie łańcuchem, obraz trzyma się po słowie: J-cut — kwestia wchodzi 0,3 s
# przed cięciem (ODDECH < 0), a obraz zostaje 0,75–0,95 s po ostatnim słowie (cięcie zaraz po słowie reżyser odbiera
# jako nienaturalne — Rytm 2). Przerwa w głosie: w łańcuchu ok. 0,45–0,65 s, po puencie ok. 0,7–1,1 s, celowa cisza
# do ok. 1,5 s (najwyżej 5 w filmie), kurtyna aktu ok. 1,5 s.
ODDECH_DOM = -0.30
ODDECH_HAK = -0.20
ODDECH = {"kurtyna": 0.15,
          "ipo_dzwon": 0.30, "cuda_wafel": 0.30, "alex_zakup": 0.30, "krypto_wyprzedaz": 0.30}  # po kurtynie aktu głos wchodzi po rozsunięciu
PAUZA_PO = {"ujecie": 0.75, "beat": 0.85, "scena": 0.95, "akt": 1.20}
PAUZA_PO_AKT = {0: {"ujecie": 0.65, "beat": 0.75, "scena": 0.85, "akt": 0.95}}
HAK_PAUZA = 0.65
PAUZA_PUENTA = 1.0
PAUZA_CISZA = 1.4

# Łańcuch napięcia (Podręcznik → Retencja; kontrola: scripts/kontrola_retencji.py docs/filmy/nvidia/ujecia).
RETENCJA = {
    # Zasada 0 (reżyser 14.12.2026: „każdy film musi mieć ideę”): jedno zdanie, którego dowodzi cała historia.
    # Nvidia nie przewidziała AI (sama odmówiła Hintonowi karty) — była gotowa, bo przetrwała i nie wyrzuciła CUDA.
    "idea": {
        "zdanie": "Nie wygrywa ten, kto przewidzi przyszłość, tylko ten, kto przetrwa i nie porzuci swojego zakładu, "
                  "kiedy wszyscy każą.",
        "proby": ["ikos_sejf", "cuda_koszt", "wallstreet_bunt", "badania_40"],  # ostatnie pieniądze na emulator; marże krwawią;
        # inwestorzy chcą wyrzucić CUDA; D12: krach 2022 (−2/3 akcji, zakaz eksportu), a Jensen podnosi badania o 39 %
        "dowod": "klamra_koniec",  # „…never killed CUDA, and never stopped the thirty-day clock”
        # Reżyser 15.12.2026: idea jako pierwsze zdanie prologu (zap_1). Ocena filmu 16.12.2026 (Gemini, wiążąca): „generyczny
        # cytat motywacyjny na otwarcie pali najważniejsze sekundy. Wytnij go i zacznij prosto od 0:08” — zapowiedź wycięta,
        # idea zostaje w dowodzie (klamra_koniec), nie w pierwszym zdaniu.
        "otwarcie": None,
        "bez_otwarcia": "ocena 16.12.2026: cytat na otwarcie wycięty, film zaczyna się od kurtyny i haka",
        "en": "The winner isn't whoever predicts the future — it's whoever survives and won't drop their bet when everyone says quit.",
    },
    "makro": ("hak_pytanie", "dally_cytat", "Why was the company that said no suddenly ready for AI?"),
    "petle": [
        ("hak_most", "valentine_grozba", "Who threatened them with death — and why?"),
        ("valentine_grozba", "riva_zegar", "Will they lose Valentine's money?"),
        ("tokio_spowiedz", "tokio_ratunek", "Will Sega pay for a chip it will never get?"),
        ("ikos_sejf", "riva_premiera", "Will the last try work?"),
        ("riva_zegar", "klamra_koniec", "Will they ever stop the thirty-day clock?"),
        ("ipo_dzwon", "splity_480", "What did that $12 share become?"),
        ("dfx_krol", "dfx_korona", "Can they topple the king of 3D?"),
        ("stanford_buck", "cuda_wafel", "What did Ian Buck's hack turn into?"),
        ("cuda_brak_klienta", "alex_cuda", "Will anyone ever drive on the empty highway?"),
        ("bump_dym", "krach_80", "What was the second blow of 2008?"),
        ("hinton_studenci", "alex_wygrana", "What will two students do with two gaming cards?"),
        ("email_ai", "splity_480", "Will betting the whole company on AI pay off?"),
        ("zakaz_chiny", "badania_40", "Will Jensen drop the AI bet this time?"),
        ("badania_40", "kolejka_h100", "Will the H100 bet pay off?"),
        ("dgx_niesie", "dgx_ilya", "Who was waiting at that small lab?"),
        ("tatuaz_100", "tatuaz_placz", "Will he really get the tattoo?"),
    ],
    "obietnica": "stanford_buck",
    "lacznik": {
        "hak_email": "ale", "hak_dym": "ale", "hak_sypialnia": "dlatego", "hak_wykres": "ale", "hak_pytanie": "dlatego",
        "hak_most": "dlatego", "dennys_trojka": "dlatego", "valentine_pitch": "ale", "valentine_grozba": "ale",
        "nv1_porty": "ale", "nv1_kwadraty": "ale", "nv1_mlot": "ale", "nv1_polki": "dlatego", "zwolnienia_96": "dlatego",
        "tokio_wejscie": "dlatego", "tokio_spowiedz": "ale", "tokio_ratunek": "ale", "ikos_sejf": "ale",
        "ikos_wyscig": "dlatego", "riva_premiera": "ale", "riva_przychod": "dlatego", "riva_zegar": "ale",
        "ipo_dzwon": "dlatego", "sega_sprzedaz": "ale", "geforce_gpu": "ale", "dfx_krol": "ale", "dfx_wyscig": "dlatego",
        "dfx_korona": "dlatego", "stanford_buck": "ale", "stanford_haki": "ale", "buck_rekrutacja": "dlatego",
        "cuda_pomysl": "dlatego", "cuda_wafel": "dlatego", "cuda_koszt": "ale", "cuda_brak_klienta": "dlatego",
        "bump_dym": "ale", "bump_sec": "dlatego", "krach_80": "ale", "wallstreet_bunt": "dlatego", "samotny_cuda": "ale",
        "powrot_2009": "ale", "hinton_cytat": "dlatego", "odmowa_powod": "ale", "hinton_studenci": "dlatego",
        "alex_zakup": "dlatego", "alex_prad": "ale", "alex_cuda": "dlatego", "alex_wygrana": "dlatego",
        "email_ai": "dlatego", "dally_cytat": "dlatego", "dgx_budowa": "dlatego", "dgx_niesie": "ale", "dgx_ilya": "ale",
        "dgx_podpis": "dlatego", "tatuaz_100": "dlatego", "tatuaz_placz": "ale", "krypto_wyprzedaz": "ale",
        "krach_22": "dlatego", "zakaz_chiny": "ale", "badania_40": "ale", "chatgpt_start": "ale",
        "chatgpt_100m": "dlatego", "iphone_moment": "dlatego", "kolejka_h100": "dlatego", "splity_480": "dlatego",
        "dennys_tabliczka": "dlatego", "klamra_koniec": "ale",
    },
    "stawka": {
        "hak_dym", "hak_wykres", "hak_pytanie", "hak_most", "dennys_trojka", "valentine_pitch", "valentine_grozba",
        "nv1_porty", "nv1_kwadraty", "nv1_mlot", "nv1_polki", "zwolnienia_96", "tokio_wejscie", "tokio_spowiedz",
        "tokio_ratunek", "ikos_sejf", "ikos_wyscig", "riva_premiera", "riva_przychod", "riva_zegar", "geforce_gpu",
        "dfx_krol", "dfx_wyscig", "dfx_korona", "stanford_haki", "buck_rekrutacja", "cuda_koszt", "cuda_brak_klienta",
        "bump_dym", "bump_sec", "krach_80", "wallstreet_bunt", "samotny_cuda", "odmowa_powod", "alex_wygrana",
        "email_ai", "dgx_ilya", "tatuaz_100", "tatuaz_placz", "krypto_wyprzedaz", "krach_22", "zakaz_chiny",
        "badania_40", "chatgpt_start", "iphone_moment", "splity_480",
    },
    "puenta": {
        "valentine_pitch", "valentine_grozba", "nv1_mlot", "tokio_ratunek", "riva_premiera", "riva_zegar", "ipo_dzwon",
        "sega_sprzedaz", "dfx_korona", "krach_80", "samotny_cuda", "hinton_cytat", "odmowa_powod", "alex_prad",
        "alex_wygrana", "dally_cytat", "dgx_podpis", "tatuaz_placz", "krach_22", "chatgpt_100m", "kolejka_h100",
        "splity_480", "dennys_tabliczka",
    },
    "cisza": {"hak_pytanie", "zwolnienia_96"},  # klamra_koniec: ostre cięcie 1,2 s po słowie (ocena 16.12.2026)
    "kurtyny": {"riva_zegar", "cuda_pomysl", "hinton_studenci", "tatuaz_placz"},  # po nich kurtyna aktu II, III, IV i V
}
PAUZA_UJ = {**{k: PAUZA_PUENTA for k in RETENCJA["puenta"]}, **{k: PAUZA_CISZA for k in RETENCJA["cisza"]}}
WYDLUZ = {  # tylko tam, gdzie wydarzenie kończy się na oczach widza po ostatnim słowie (przerwa głosu ≤ 1,2 s)
    "valentine_pitch": 0.3,   # kartki biznesplanu opadają zygzakiem (0,4 → 0,3: przerwa głosu 1,3 s po nowym lektorze 16.12)
    "tokio_ratunek": 0.4,
    "riva_premiera": 0.4,     # licznik dobija do 1,000,000 SOLD
    "krach_80": 0.3,
    "alex_prad": 0.4,         # licznik prądu przyspiesza, para bucha
    "dally_cytat": 0.4,       # odpowiedź na pytanie filmu wybrzmiewa
    "splity_480": 0.4,        # wachlarz 480 biletów
    "dennys_tabliczka": 0.4,
    "krach_22": 0.3,          # ekran NVDA dobija do −66 %
    "chatgpt_100m": 0.3,      # dymki zasypują kadr
    "zwolnienia_96": 0.3,     # gasną ostatnie okna, ostatni wychodzi z kartonem
}


def temat_muzyki(klucz):
    """Temat muzyki ujęcia (dzwiek_baza.py): reset bodźca przy każdym rozdziale, jeden temat najwyżej ok. 90 s."""
    if klucz.startswith("zap_"):
        return "zapowiedz"
    if klucz in POWAGA or klucz in KRYZYS:
        return "kryzys"
    if klucz in ("kurtyna", "hak_email", "hak_sypialnia", "hak_wykres", "hak_pytanie", "hak_most", "hinton_studenci"):
        return "hak"
    if klucz in ("dennys_trojka", "valentine_pitch", "stanford_buck", "stanford_haki", "buck_rekrutacja",
                 "tatuaz_100", "tatuaz_placz"):
        return "diner90"
    if klucz in ("alex_zakup", "alex_prad", "alex_cuda", "alex_wygrana", "email_ai", "dally_cytat",
                 "dgx_budowa", "dgx_niesie", "dgx_ilya", "dgx_podpis", "chatgpt_start", "chatgpt_100m",
                 "iphone_moment", "kolejka_h100", "splity_480", "dennys_tabliczka", "klamra_koniec"):
        return "triumf_ai"  # dennys_tabliczka też: energia rośnie do samego finału (ocena 16.12.2026)
    return "arena"


BEZ_NAGRAN = [False]

SLOWNIE = {
    "1993": "nineteen ninety-three", "1995": "nineteen ninety-five", "1996": "nineteen ninety-six",
    "1997": "nineteen ninety-seven", "1998": "nineteen ninety-eight", "1999": "nineteen ninety-nine",
    "2000": "two thousand", "2001": "two thousand one", "2004": "two thousand four",
    "2006": "two thousand six", "2008": "two thousand eight", "2009": "two thousand nine",
    "2012": "two thousand twelve", "2016": "two thousand sixteen", "2017": "two thousand seventeen",
    "2022": "twenty twenty-two", "2023": "twenty twenty-three", "2024": "twenty twenty-four",
    "3dfx": "three d f x", "NV1": "n v one", "NV2": "n v two", "RIVA": "riva",
    "128": "one twenty-eight", "256": "two fifty-six", "580": "five eighty",
    "DGX-1": "d g x one", "GTX": "g t x", "GPU": "g p u", "GPUs": "g p u s", "CPU": "c p u",
    "IPO": "i p o", "AI": "a i", "SEC": "s e c", "CUDA": "cuda", "IKOS": "ikos",
    "$1": "one", "$2": "two", "$3": "three", "$5": "five", "$12": "twelve", "$15": "fifteen",
    "$70": "seventy", "$100": "one hundred", "$196": "one hundred ninety-six",
    "$500": "five hundred", "$40,000": "forty thousand",
    "$87": "eighty-seven", "15%": "fifteen percent", "26%": "twenty-six percent", "3D": "three d",
    "480": "four hundred eighty", "250": "two hundred fifty", "60%": "sixty percent",
    "80%": "eighty percent", "30": "thirty", "40%": "forty percent", "100": "one hundred",
    "H100": "h one hundred", "H100s": "h one hundreds", "ChatGPT": "chat g p t",
}

HAK = {"kurtyna",
       "hak_email", "hak_dym", "hak_sypialnia", "hak_wykres", "hak_pytanie", "hak_most"}

AKCJA = {
    "hak_email", "hak_dym", "hak_sypialnia", "hak_wykres",
    "valentine_pitch", "valentine_grozba", "nv1_mlot", "nv1_polki",
    "ikos_sejf", "ikos_wyscig", "riva_premiera", "riva_przychod",
    "ipo_dzwon", "geforce_gpu", "dfx_wyscig", "dfx_korona", "buck_rekrutacja",
    "cuda_wafel", "bump_dym", "bump_sec", "krach_80", "wallstreet_bunt",
    "powrot_2009", "odmowa_powod",
    "alex_zakup", "alex_prad", "alex_cuda", "alex_wygrana",
    "email_ai", "dgx_budowa", "dgx_niesie", "dgx_ilya", "tatuaz_100",
    "krypto_wyprzedaz", "krach_22", "zakaz_chiny", "badania_40", "chatgpt_start", "chatgpt_100m", "iphone_moment",
    "kolejka_h100", "splity_480",
}

POWAGA = {"zwolnienia_96", "tokio_wejscie", "tokio_spowiedz", "tokio_ratunek", "krach_80", "samotny_cuda"}
KRYZYS = {"hak_dym", "valentine_grozba", "nv1_mlot", "nv1_polki", "ikos_sejf", "ikos_wyscig", "cuda_koszt",
          "cuda_brak_klienta", "bump_dym", "bump_sec", "wallstreet_bunt", "powrot_2009", "hinton_cytat", "odmowa_powod",
          "krypto_wyprzedaz", "krach_22", "zakaz_chiny", "badania_40"}

# (akt, tytuł, opis, [(scena, miejsce, [(beat, [(klucz, kadr, ruch, sec, opis, dzwiek), ...]), ...]), ...])
AKTY = [
    (0, "The Refused Card", "Bez zapowiedzi (ocena 16.12.2026: film od razu od kurtyny), kurtyna 4,2 s, hak: odmówiony e-mail 2009, sypialnia 2012, wykres ImageNet i pytanie osi.", [
        ("Kurtyna", "Teatr papierowy", [
            ("Kurtyna startu", [
                ("kurtyna", "TYT", "stat", 4.2,  # 0,15 s oddechu + kwestia ok. 3,0 s + 1 s obrazu (Rytm 2; wcześniej 2,5 s i kwestia nachodziła na hak_email)
                 "0,0 s kurtyna rozsuwa się na halę centrum danych (2024): rzędy szaf serwerowych, mrugające szmaragdowe diody, chłodne jarzeniówki; 1,0 s kamera powoli jedzie wzdłuż szaf; ok. 1,5 s na „runs” drzwi najbliższej szafy uchylają się i widać rząd świecących kart.",
                 'Lektor EN: "Today, most AI runs on Nvidia\'s chips."'),
            ]),
        ]),
        ("Odmówiona karta (2009–2012)", "Toronto 2009 → Santa Clara 2009 → Toronto 2012", [
            ("E-mail i odmowa", [
                ("hak_email", "Z", "naj", None,
                 "0,0 s nocny gabinet w Toronto: zawieszka TORONTO, 2009, śnieg za oknem, profesor stoi przy wysokim pulpicie i pisze na monitorze CRT „1 FREE GPU?”; 2,8 s na „asked” wciska ENTER; 4,0 s na „one free card” papierowa koperta FREE GPU? wyskakuje z ekranu i odlatuje w prawo za kadr. Od pierwszej klatki zbliżenie ekranu: dwie linie dużymi literami (TO: NVIDIA / 1 FREE GPU?); przed „asked” kamera odjeżdża do Hintona (ocena 16.12.2026: napis na monitorze nieczytelny na telefonie).",
                 'Lektor EN: "Yet it all began when a Toronto professor asked Nvidia for one free card."'),
                ("hak_dym", "PP", "szarp", None,
                 "0,0 s biuro NVIDII w kryzysie (2009): kafle akustyczne, jarzeniówka mruga, za boksem stos zwróconych laptopów z dymkiem; od pierwszej klatki koperta FREE GPU? leci z lewej, kamera prowadzi ją do biurka, 0,8 s ląduje na blacie; 0,6 s na „crisis” czerwona lampka alarmu pulsuje; 2,1 s kierownik podnosi pieczątkę; 3,2 s na „no” uderza: czerwone NO na kopercie, kamera drga.",
                 'Lektor EN: "Inside a crisis headquarters, someone stamped back a cold no."'),
            ]),
            ("Sypialnia i wybuch 2012", [
                ("hak_sypialnia", "PŚ", "naj", None,
                 "0,0 s sypialnia w Toronto zimą: zawieszka TORONTO, 2012, kratkowana tapeta, okno ze śniegiem, otwarty PC na biurku; od pierwszej klatki jeden student wchodzi z lewej z dwoma pudełkami (kamera idzie z nim), drugi stoi przy PC; 1,3 s na „two gaming cards” jeden unosi dwa pudełka z kartami; 4,4 s PC rozjarza się czerwonym żarem, termometr na ścianie rośnie, nad komputerem drga gorące powietrze; 4,7 s na „oven” drugi wachluje się zeszytem.",
                 'Lektor EN: "So his students bought two gaming cards and turned a bedroom into an oven."'),
                ("hak_wykres", "D", "naj", None,
                 "0,0 s detal: sztaluga z tablicą wyników w kamiennej sali (Florencja, 2012), od pierwszej klatki trzy papierowe słupki błędów rywali wyrastają jeden po drugim, kamera unosi się za nimi; 0,9 s na „crushed” z góry spada zielony słupek z kartą sypialnianego komputera, o połowę niższy od reszty, a słupki rywali chwieją się od uderzenia; 2,0 s kamera dojeżdża do najniższego słupka.",
                 'Lektor EN: "That bedroom rig crushed the world\'s top image-recognition contest."'),
            ]),
            ("Pytanie i pomost 1993", [
                ("hak_pytanie", "Z", "naj", None,
                 "0,0 s gabinet Jensena (2012), czerń i szmaragd: Jensen w skórzanej kurtce stoi za biurkiem (biurko przed nim, regał tuż za nim) i od pierwszej klatki unosi wydruk wyników na wysokość oczu, ponad laptopa (kamera idzie za kartką w górę), na biurku leży pieczątka NO obok karty graficznej (reżyser 18.12.2026: postać ma stać wyraźnie przed meblem albo za nim); 2,1 s na „said no” zerka na pieczątkę; 3,2 s na „ready for AI” regał za nim rozświetla się rzędami kart, Jensen unosi brwi (zdziwienie).",
                 'Lektor EN: "So why was the company that said no suddenly ready for AI?"'),
                ("hak_most", "PO", "pan", None,
                 "0,0 s nocna fasada baru przy Berryessa Road: zawieszka EAST SAN JOSE, 1993, neon, latarnie, auta z lat 80. na parkingu; kamera jedzie w prawo wzdłuż parkingu; 1,7 s na „loud” okno baru rozbłyska, w środku trzy sylwetki przy loży; 3,6 s kamera zatrzymuje się na ciepłym oknie; ściemnienie.",
                 'Lektor EN: "The answer starts in a loud 1993 diner — and with a death threat."'),
            ]),
        ]),
    ]),
    (1, "Lose My Money, I'll Kill You", "Denny's 1993, fatalny pitch w Sequoia, pułapka kwadratów NV1, zwolnienia i 5 milionów od Segi, emulator IKOS i RIVA 128.", [
        ("Diner w East San Jose", "Denny's 1993 (Podejście 1: nocna loża)", [
            ("Założenie przy kawie", [
                ("dennys_trojka", "PŚ", "naj", None,
                 "0,0 s nocna loża Denny's (1993): czerwony winyl, kafle z pasem chromu, za oknem neon; trzech założycieli przy stoliku, para z kubków kawy; 0,1 s na „Jensen” zjeżdża podpis JENSEN HUANG, 1,2 s na „two engineer friends” CHRIS MALACHOWSKY, 3,1 s na „jobs” CURTIS PRIEM — każdy na swój podpis kiwa głową i unosi zwitek banknotów; 3,9 s na „bet” każdy kładzie na blat zwitek banknotów, kamera najeżdża na stos z tabliczką „$40,000”.",
                 'Lektor EN: "Here, Jensen Huang and two engineer friends quit their jobs and bet $40,000 on 3D gaming chips."'),
            ]),
        ]),
        ("Pitch w Sequoia Capital", "Gabinet Dona Valentine'a 1993 (Podejście 1)", [
            ("Katastrofa i groźba", [
                ("valentine_pitch", "PP", "szarp", None,
                 "0,0 s gabinet Dona Valentine'a w Sequoia Capital (1993): mahoniowa boazeria, okno na dęby Menlo Park, Valentine w fotelu za biurkiem; od pierwszej klatki młody Jensen wchodzi z lewej (kamera idzie z nim) ze stosem kartek biznesplanu przed biurko; 3,1 s na „pitch” zaczyna mówić, kartki wysuwają mu się z rąk; 4,2 s na „Don” nad Valentine'em zjeżdża podpis DON VALENTINE; 5,4 s na „terrible” rozsypują się i opadają zygzakiem, Valentine marszczy brwi (złość), kamera szarpie.",
                 'Lektor EN: "But $40,000 wasn\'t enough, and Jensen admits his pitch to investor Don Valentine was terrible."'),
                ("valentine_grozba", "Z", "naj", None,
                 "0,0 s zbliżenie na biurko: od pierwszej klatki Valentine sięga po czek (kamera idzie za nim ku Jensenowi); 0,1 s na „backed” przesuwa po blacie czek Sequoia Capital do Jensena — czek staje przed Jensenem, jego dłoń leży na brzegu czeku; 2,0 s na „warned” podnosi palec; 2,9 s tabliczka „LOSE MY MONEY…”, 4,4 s „…I'LL K*** YOU” (reżyser 16.12.2026: napis ocenzurowany, lektor mówi całe zdanie); Jensen przełyka ślinę (zdziwienie). Valentine opuszcza palec przed najazdem (reżyser 18.12.2026: w zbliżeniu nie może zostać sama dłoń bez postaci). Na „kill” szybki najazd na twarz Jensena: mina strachu (oczy szeroko, brwi w daszek), przełyka ślinę (ocena 16.12.2026: Jensen bez reakcji).",
                 'Lektor EN: "Sequoia backed them anyway — and Valentine warned: lose my money, I\'ll kill you."'),
            ]),
        ]),
        ("Pułapka kwadratów NV1", "Ciemny stół inżynierski 1995 (Podejście 1)", [
            ("Kwadraty vs trójkąty", [
                ("nv1_porty", "D", "naj", None,
                 "0,0 s pierwsze laboratorium NVIDII w Sunnyvale (1995): beżowe panele, tablica korkowa, stół roboczy z PC; zawieszka „SUNNYVALE, 1995”; kamera od pierwszej klatki jedzie wzdłuż zielonej karty NV1 na stole; 3,5 s na „bolted” inżynier zza stołu wpina do karty dwa pady Sega Saturn i zostaje za stołem; 4,6 s na „ports” diody karty mrugają, inżynier wyrzuca pięść w górę nad padami (reżyser 18.12.2026: bez dłoni wystającej zza pada).",
                 'Lektor EN: "They nearly did: their first chip, NV1, even bolted Sega gamepad ports onto PCs."'),
                ("nv1_kwadraty", "PŚ", "pan", None,
                 "0,0 s ten sam stół: Priem i Malachowsky przy tablicy korkowej; 0,8 s na „triangles” Priem zdejmuje z tablicy papierowy trójkąt i odrzuca go za siebie; 2,7 s na „curved squares” Malachowsky dopina ostatni zielony kwadrat i z kwadratów wychodzi zaokrąglona kula; obaj kiwają głowami (radość).",
                 'Lektor EN: "Worse, instead of triangles, Nvidia gambled everything on curved squares called quads."'),
                ("nv1_mlot", "PP", "szarp", None,
                 "0,0 s ta sama tablica z kulą z kwadratów, od pierwszej klatki kamera schodzi z góry za cieniem, który pada na ścianę; 0,5 s na „DirectX” spada wielki stalowy trójkąt DIRECTX i z hukiem zgniata kwadraty, kamera się trzęsie; 1,6 s na „crushing” kwadraty sypią się na podłogę, inżynierowie odskakują (zdziwienie).",
                 'Lektor EN: "Microsoft built DirectX on triangles — crushing quads."'),
                ("nv1_polki", "PP", "odj", None,
                 "0,0 s sklep komputerowy (1995): regały z pudełkami, żółte cenówki, lada z kasą; od pierwszej klatki klient idzie z lewej z pudełkiem NV1 (kamera z nim); 1,6 s na „came back” oddaje pudełko NV1 na ladę, stos zwrotów rośnie; 3,9 s na „cash” sprzedawca otwiera kasę — pusta, wytacza się jedna moneta; kamera odjeżdża.",
                 'Lektor EN: "Almost every NV1 came back from the stores, and cash ran nearly dry."'),
            ]),
        ]),
        ("30 dni od śmierci (poważne)", "Biurowiec Santa Clara 1996 (z zewnątrz) → Gabinet Segi w Tokio 1996", [
            ("Zwolnienia i Tokio", [
                ("zwolnienia_96", "PO", "odj", None,
                 "0,0 s scena poważna, bez gagów: biurowiec NVIDII w Santa Clara (1996) z zewnątrz o zmierzchu, zawieszka „SANTA CLARA, 1996”; dziesięć ciepłych okien z ludźmi przy biurkach, Jensen w oknie na piętrze; od pierwszej klatki inżynierka z kartonem idzie przez parking w prawo; 0,8 s na „lay off” w oknach ludzie wstają i okna gasną jedno po drugim; 2,7 s z drzwi wychodzą kolejni z kartonami i idą w prawo; 4,4 s gaśnie piąte okno — ciemna połowa budynku, Jensen patrzy z jasnego okna; kamera odjeżdża.",
                 'Lektor EN: "Jensen had to lay off about half of his hundred employees."'),
                ("tokio_wejscie", "PO", "naj", None,
                 "0,0 s scena poważna: mokra ulica w Tokio nocą (1996) pod szklanym wieżowcem z niebieskim neonem SEGA, zawieszka „TOKYO, 1996”; w całym budynku ciemno, świeci tylko szerokie okno na górze, w którym stoi Irimajiri; od pierwszej klatki młody Jensen idzie z lewej z grubym kontraktem NV2 (kamera z nim), mijają go przechodnie z parasolami; 1,6 s na „face” staje przed wejściem i podnosi wzrok do jasnego okna; 3,3 s podpis SHOICHIRO IRIMAJIRI przy oknie.",
                 'Lektor EN: "Nearly broke, Jensen went to face Sega\'s boss, Shoichiro Irimajiri."'),
                ("tokio_spowiedz", "Z", "naj", None,
                 "0,0 s scena poważna, bez gagów: zbliżenie na stół; od pierwszej klatki gruby kontrakt NV2 schodzi na stół (kamera za nim), 0,1 s na „admitted” Jensen go kładzie; 2,4 s na „wrong design” skreśla NV2 na okładce; 4,6 s na „cancel” przesuwa kontrakt do Irimajiriego i cofa dłonie; Irimajiri słucha w bezruchu i powoli kiwa głową.",
                 'Lektor EN: "He admitted NV2 was the wrong design, and asked Sega to cancel — but still pay."'),
                ("tokio_ratunek", "PŚ", "naj", None,
                 "0,0 s ta sama sala, za oknem świta, kamera od pierwszej klatki schodzi od okna do stołu; 1,2 s na „Irimajiri” Irimajiri wstaje i lekko się kłania; 2,0 s na „five million” kładzie na stole czek $5 MILLION i przesuwa go do Jensena; 3,5 s na „lifeline” Jensen bierze czek obiema rękami i kłania się głęboko (ulga, radość).",
                 'Lektor EN: "Moved by his honesty, Irimajiri turned $5 million into a lifeline investment."'),
            ]),
        ]),
        ("Ostatni strzał: IKOS i RIVA 128", "Biuro Santa Clara 1996–1997 (Podejście 1)", [
            ("Emulator i triumf 1997", [
                ("ikos_sejf", "PP", "naj", None,
                 "0,0 s hala firmy, która się zamyka (1996): blacha falista, żółte taśmy, puste palety, na drzwiach „CLOSING”; pośrodku ostatnia wielka czarna szafa emulatora chipów; od pierwszej klatki Jensen wchodzi z lewej (kamera idzie z nim), 2,7 s na „bought” kładzie czek na szafie; 3,5 s na „emulator” likwidator przykleja na szafę kartkę „SOLD”; 5,8 s na „shut down” gaśnie światło hali — świecą tylko diody szafy.",
                 'Lektor EN: "The money covered one last try, so Jensen bought an emulator from a company about to shut down."'),
                ("ikos_wyscig", "PŚ", "pan", None,
                 "0,0 s biuro w Santa Clara, pod ścianą szafa emulatora z mrugającymi diodami; na ścianie tablica procesu DESIGN → PROTOTYPE → FACTORY; od pierwszej klatki Jensen idzie w prawo do tablicy (kamera z nim); 0,8 s na „one shot” inżynier wpina schemat w emulator; 2,0 s na „skipped the prototype” Jensen zrywa kartę PROTOTYPE z tablicy; 3,9 s na „straight to the factory” przypina schemat wprost pod FACTORY.",
                 'Lektor EN: "With cash for one shot, they skipped the prototype and went straight to the factory."'),
                ("riva_premiera", "PO", "naj", None,
                 "0,0 s słoneczny dzień przed tym samym sklepem komputerowym, rok 1997; zawieszka „AUGUST 1997”; od pierwszej klatki kolejka klientów przy drzwiach przesuwa się, licznik sprzedaży na dachu bije, sprzedawca w witrynie obok piramidy pudełek RIVA 128 trzyma zieloną kartę; 0,8 s na „riva” stawia ją na stojaku w witrynie; 2,4 s na „shipped” z drzwi wychodzi gracz z dwoma pudełkami RIVA i idzie w prawo, piramida w witrynie pustoszeje; 4,6 s na „million sold” licznik na dachu przeskakuje na „1,000,000 SOLD”, kolejka podskakuje z radości.",
                 'Lektor EN: "It worked: the RIVA 128 shipped in 1997 — a million sold in four months."'),
                ("riva_przychod", "D", "naj", None,
                 "0,0 s biuro w Santa Clara: detal sumatora na biurku; za biurkiem stoi pracownik (ten sam, który w następnym ujęciu sięga do zegara) i od pierwszej klatki ciągnie boczną dźwignię sumatora, kamera unosi się za taśmą (reżyser 18.12.2026: „co to za ręka znikąd” — była sama dłoń bez postaci); 0,8 s na „five million” taśma pokazuje „$5M”; 2,0 s na „eighty seven” pracownik szarpie dźwignię szybko, dziwi się, potem cieszy, taśma wystrzeliwuje długim zwojem z sumą „$87M”, zielone iskry.",
                 'Lektor EN: "Sales jumped from $5 million to $87 million within a year."'),
                ("riva_zegar", "Z", "odj", None,
                 "0,0 s to samo biuro: kamera od pierwszej klatki jedzie z biurka w górę na zegar 30 DAYS, który tyka nisko na ścianie; 0,5 s na „yet” pracownik sięga, żeby zdjąć zegar; 1,2 s na „kept” Jensen łapie go za rękę; 3,1 s na „thirty days” Jensen wiesza zegar wyżej i stuka w niego palcem, uśmiecha się; kamera odjeżdża.",
                 'Lektor EN: "Nvidia survived — yet Jensen kept reminding everyone they were thirty days from ruin."'),
            ]),
        ]),
    ]),
    (2, "The Assassin of Kings", "IPO 1999, GeForce 256, pojedynek i upadek 3dfx, odejście Curtisa Priema i rekrutacja Iana Bucka ze Stanforda.", [
        ("IPO i narodziny GPU", "Parkiet Nasdaq 1999 → Tokio → Stół inżynierski", [
            ("Nasdaq i GeForce 256", [
                ("ipo_dzwon", "PO", "naj", None,
                 "0,0 s sala maklerów 1999 (zieleń, mosiądz, monitory CRT, zegary świata), zawieszka „JANUARY 22, 1999”; makler w żółtej kamizelce bije w dzwon otwarcia, młody Jensen stoi przy tablicy notowań; 2,6 s na „public” na tablicy rozbłyska „NVDA · $12”; 3,3 s na „twelve” makler podrzuca plik akcji, kartki opadają, Jensen klaszcze.",
                 'Lektor EN: "Wall Street took notice: Nvidia went public at $12 a share — remember that number."'),
                ("sega_sprzedaz", "PŚ", "naj", None,
                 "0,0 s sala zarządu Segi w dzień (1999): szef Segi Irimajiri (ta sama siwa lalka co w Tokio) przy stole od pierwszej klatki unosi pieczątkę (kamera schodzi za nią na kwit); 0,1 s na „cashed” zadowolony podbija pieczątką SOLD kwit „NVDA SHARES $5M → $15M” i wychodzi w prawo; 1,6 s na „decades” za oknem za jego plecami zielony wykres rośnie i przebija górną ramę okna.",
                 'Lektor EN: "Sega cashed out $15 million — decades too early."'),
                ("geforce_gpu", "D", "naj", None,
                 "0,0 s pokój gracza 1999 (fiolet, pomarańcz, plakaty gier), detal otwartego PC na biurku: mały procesor CPU z papierowymi oczami ugina się pod stosem trójkątów, z czoła kapie pot; 0,8 s na „GeForce” ręka gracza wpina w gniazdo zieloną kartę „GEFORCE 256 · GPU”; 3,9 s na „first GPU” karta świeci; 5,4 s na „taking” trójkąty przeskakują z CPU na kartę, która trzyma je bez wysiłku; 6,5 s na „math” CPU prostuje się z ulgą, na monitorze CRT za PC gra 3D rusza płynnie.",
                 'Lektor EN: "Nvidia doubled down: GeForce 256 was sold as the first GPU, taking 3D math off the CPU."'),
            ]),
        ]),
        ("Pojedynek z 3dfx", "Neonowa arena targów 3D 1999–2000 (Podejście 3)", [
            ("Upadek króla Voodoo", [
                ("dfx_krol", "PP", "pan", None,
                 "0,0 s hala targów gier (purpurowe kotary, lambrekin ze złotą frędzlą, kratownica z reflektorami, na linkach kalendarz SPRING '99): podium „3dfx” z tronem, na którym siedzi król 3dfx w złotej koronie „VOODOO” z berłem, obok purpurowe pudełka VOODOO; od pierwszej klatki król pozdrawia tłum berłem, a kamera wchodzi w ruchu w lewo; 3,1 s na „royalty” król unosi berło, a od 3,3 s kamera odjeżdża w lewo; 1,6 s na „3dfx” z lewej wyrasta małe zielone stoisko NVIDII z banerem „GEFORCE · THE GPU”, wchodzi młody Jensen z pudełkiem GEFORCE i na „Voodoo” stawia je na ladzie.",
                 'Lektor EN: "But one rival still ruled 3D gaming like royalty: 3dfx, makers of Voodoo cards."'),
                ("dfx_wyscig", "PŚ", "jaz", None,
                 "0,0 s ta sama hala, Jensen za ladą z pierwszym pudełkiem: od pierwszej klatki (kamera wchodzi w ruchu w lewo) co ok. 1,3 s wyciąga spod lady zielone pudełko z naklejką „6 MONTHS” i dokłada je na dwie rosnące wieże, a kalendarz zrzuca kartkę (FALL '99, SPRING '00, FALL '00); 4,2 s na „stumbled” kamera jedzie do podium 3dfx, które się chwieje, korona się przekrzywia; 5,0 s na „cracked” spóźnione purpurowe pudełko VOODOO pęka na pół, kamera drga, król upuszcza berło.",
                 'Lektor EN: "Nvidia shipped faster chips every six months until 3dfx stumbled and cracked."'),
                ("dfx_korona", "Z", "szarp", None,
                 "0,0 s zbliżenie: przed podium stolik z umową w złotej ramce „ASSETS · $70M + STOCK”, od pierwszej klatki z kalendarza nad sceną spada kartka FALL '00 (zostaje DEC 2000), a kamera schodzi za nią na stolik, za stolikiem król 3dfx bez berła (berło leży na podium); 0,5 s na „bought” złota korona zsuwa mu się z głowy i spada na róg ramki umowy, kamera szarpie; 3,5 s na „seventy million” snopy reflektorów zielenieją, zielone światło zalewa scenę, król wstaje i znika za kotarą z prawej, tron zostaje pusty.",
                 'Lektor EN: "So Nvidia bought what was left of the king for $70 million plus stock."'),
            ]),
        ]),
        ("Dziwak ze Stanforda", "Laboratorium Stanforda 2004 (Podejście 1) → Santa Clara 2006", [
            ("Ian Buck i darmowy krzem", [
                ("stanford_buck", "PP", "naj", None,
                 "0,0 s laboratorium Stanforda (beżowe ściany, tablica z kredą, za oknem łuki z piaskowca, zawieszka „STANFORD, 2004”): Ian Buck w szarym swetrze przy stole roboczym, przed nim stos czterech kart GeForce połączonych taśmami i PC z monitorem CRT; od pierwszej klatki Buck sięga po wtyk taśmy, kamera schodzi za dłonią; 3,9 s na „Ian Buck” podpis IAN BUCK · PhD STUDENT; 4,6 s na „hacked” wpina ostatnią taśmę, diody kart zapalają się na zielono; 6,5 s na „science” na monitorze krążą planety wokół słońca, Buck unosi pięść.",
                 'Lektor EN: "But the real clue to our mystery hid at Stanford, where Ian Buck hacked gaming cards to run science."'),
                ("stanford_haki", "Z", "naj", None,
                 "0,0 s zbliżenie na tablicę w tej samej sali: kredą wzór F = m·a, obok stoi naukowczyni w białym fartuchu; 1,1 s tuż po „physics” Buck przykłada na wzór papierową maskę z ostrych kolorowych pikseli (siatka gładkich kwadratów) z napisem PIXELS; na stosie kart obok każda karta ma czytelny napis GEFORCE (reżyser 18.12.2026: napisy rozmazane); 1,6 s na „fake” naukowczyni marszczy brwi, krzyżuje ręce i kręci głową.",
                 'Lektor EN: "Scientists hated hiding physics as fake video pixels."'),
                ("buck_rekrutacja", "PO", "naj", None,
                 "0,0 s plener: słoneczny dziedziniec Stanforda pod długą arkadą z piaskowca z dachem z czerwonej dachówki, za łukami cienistym krużgankiem idą studenci, nad dachem palmy i wieża z czerwoną kopułą, przed arkadą ścieżka z płyt i trawnik; od pierwszej klatki z lewej wchodzi Jensen w czarnej skórzanej kurtce (kamera idzie z nim i najeżdża) do czekającego Bucka; 1,2 s ściskają sobie ręce; 2,2 s Jensen rozkłada przed Buckiem szkic: karta graficzna, strzałka, kolba laboratoryjna — GPU → SCIENCE; 3,5 s na „crazy” naukowczyni w białym fartuchu pod łukiem unosi rękę i woła „CRAZY!”, Buck się uśmiecha.",
                 'Lektor EN: "So Jensen hired Buck and pitched an idea everyone called crazy."'),
                ("cuda_pomysl", "PŚ", "naj", None,
                 "0,0 s laboratorium NVIDII (srebrne ścianki, limonkowy pas, biała tablica z notatkami CUDA, zegar MARGIN na zielonym polu, zawieszka „SANTA CLARA, 2006”): Jensen i Buck przed stołem z płytą G80 na podpórce, Buck od pierwszej klatki unosi mały papierowy silniczek z kołem zębatym i napisem CUDA i pokazuje go (kamera idzie za nim), koło kręci się szybciej; 1,2 s na „inside” wkłada go w chip, chip i ścieżki zapalają się limonkowo; 3,9 s na „free” Jensen przykleja na pudełko CUDA SOFTWARE żółtą cenówkę $0 · FREE.",
                 'Lektor EN: "Put a science engine inside every gaming chip — and ship software free."'),
            ]),
        ]),
    ]),
    (3, "The Suicide Bet on Free Silicon", "Premiera CUDA 2006, pusta autostrada, podwójny cios 2008 (Bumpgate $196M i krach 80%), bunt Wall Street i powrót do odmówionego e-maila 2009.", [
        ("Zakład na CUDA", "Ciemny stół krzemowy 2006 (Podejście 2) → Laboratorium", [
            ("Darmowy krzem", [
                ("cuda_wafel", "D", "naj", None,
                 "0,0 s detal w hali czystej fabryki (białe panele w żółtym świetle litografii, zawieszka „NOVEMBER 2006”): wafel krzemowy w stalowym uchwycie, nad nim bramownica z głowicą; od 1,8 s na „launched” głowica skacze od kostki do kostki i w każdą wstawia limonkowy rdzeń CUDA, coraz szybciej; 5,6 s na „every gaming chip” wszystkie kostki wafla świecą, głowica odjeżdża, kolumna sygnalizacyjna zapala zielone.",
                 'Lektor EN: "They called it CUDA, launched it in 2006, and built it into every gaming chip."'),
                ("cuda_koszt", "PP", "odj", None,
                 "0,0 s to samo laboratorium (chip na płycie G80 świeci, na pudełku CUDA SOFTWARE cenówka $0 · FREE): kamera od pierwszej klatki odjeżdża od gracza w słuchawkach przy stanowisku testowym, który ogląda pudełko GeForce 8800 z naklejką CUDA; 0,5 s na „never requested” wzrusza ramionami, nad głową „?”, i odkłada pudełko na biurko; 2,7 s na „margins” wskazówka zegara MARGIN spada z zielonego pola na czerwone; 3,1 s na „bled” z czerwonego pola ściekają krople farby, kamera lekko szarpie i odjeżdża.",
                 'Lektor EN: "But gamers never asked for it, and profit margins bled."'),
                ("cuda_brak_klienta", "PO", "pan", None,
                 "0,0 s dziesięciopasmowa autostrada o różowym zmierzchu, pusta: nad drogą bramownica z wielkim zielonym drogowskazem CUDA i zgaszonymi lampkami nad pasami, z lewej na poboczu tablica CUDA ROUTE · NO WAIT, z prawej budka poboru CUDA TOLL · $0, przy niej stoi Jensen; kamera od pierwszej klatki zjeżdża z bramownicy i sunie ku budce; 2,4 s na „ten lane” lampki i światła w osi pasów zapalają się kolejno od lewej, Jensen się uśmiecha; 3,9 s na „zero traffic” przez wszystkie pasy przetacza się suchy krzak, Jensen podnosi nadgarstek i zerka na zegarek.",
                 'Lektor EN: "Jensen spent hundreds of millions building a ten-lane highway with zero traffic."'),
            ]),
        ]),
        ("Podwójna katastrofa 2008", "Ciemne laboratorium 2008 (Podejście 2) i dokument SEC", [
            ("Bumpgate i krach 80%", [
                ("bump_dym", "PP", "szarp", None,
                 "0,0 s kawiarnia (kawowy brąz, czarna tablica z menu kredą, okno na letnią ulicę, miedziane lampy, zawieszka „JULY 2008”): kamera od pierwszej klatki sunie wzdłuż stolików, troje klientów siedzi przy okrągłych stolikach i pisze na laptopach, z kubków unosi się para; na „solder” spody laptopów czerwienieją; 4,2 s na „sparked” z laptopów sypią się iskry i bucha dym, klienci odskakują z rękami w górze, kamera szarpie; 5,4 s na „failures” ekrany gasną z czerwonym X, klientka wstaje, student odgania dym.",
                 'Lektor EN: "And 2008 struck twice: first, defective solder inside laptop chips sparked mass hardware failures."'),
                ("bump_sec", "D", "naj", None,
                 "0,0 s detal na biurku parkietu maklerskiego (w tle rozmyte czerwone ekrany i pasek notowań): z drukarki wysuwa się wydruk „FORM 10-Q · NVIDIA CORP.”, linijka po linijce, aż do LAPTOP REPAIRS … $ ???; 3,9 s na „million” z góry spada pieczątka i odbija czerwony stempel −$196 MILLION, kamera szarpie; 5,4 s na „broken laptops” czerwony marker podkreśla LAPTOP REPAIRS, potem obrysowuje odcisk stempla.",
                 'Lektor EN: "SEC filings revealed a brutal $196 million charge to fix broken laptops."'),
                ("krach_80", "PO", "odj", None,
                 "0,0 s scena poważna bez gagów: nocna ulica w deszczu pod fasadą giełdy z wielkim ekranem NASDAQ · NVDA (zielony wykres) i paskiem notowań, z prawej pionowy neon NEWS · DOW −777, na chodniku przechodnie z parasolami; kamera wchodzi w ruchu, makler w żółtej marynarce od pierwszej klatki pokazuje ekran i woła, analityk czyta raport; 1,6 s na „crash hit” ekran, pasek i cała ulica czerwienieją; 3,5 s na „lost” linia NVDA spada stromo do listopada 2008 i na „eighty percent” zapala się −80%; maklerzy nieruchomieją, makler łapie się za potylicę, analityk w okularach powoli je zdejmuje; 6,8 s na ekranie 52-WEEK LOW; kamera powoli odjeżdża. Na „eighty percent” szybki najazd na tablicę z linią i −80%, po 1,3 s kamera wraca na zastygłą ulicę.",
                 'Lektor EN: "Second, the 2008 crash hit, and Nvidia\'s stock lost over 80% in a year."'),
                ("wallstreet_bunt", "PP", "szarp", None,
                 "0,0 s sala zarządu NVIDII (ciemne drewno, zielone fotele, deszcz za oknem, zegar 30 DAYS, biała tablica z napisem CUDA i STOCK −80%, zawieszka „SANTA CLARA, 2008”): Jensen u szczytu długiego stołu obok chipu na podstawce; z lewej kulisy wchodzi kolejno trzech analityków, dwaj niosą tabliczki napisem w dół; 1,2 s na „money pit” pierwszy wskazuje Jensena, nad nim MONEY PIT!; 2,4 s na „wanted it gone” tabliczki KILL CUDA! obracają się i idą w górę, kamera szarpie, Jensen kładzie dłoń na chipie; 3,1 s na „gone” pierwszy analityk macha ręką: precz. Na „wanted it gone” szybki najazd na zagniewaną twarz Jensena, tabliczki KILL CUDA! w kadrze za nim.",
                 'Lektor EN: "Investors called CUDA a money pit and wanted it gone."'),
                ("samotny_cuda", "Z", "naj", None,
                 "0,0 s scena poważna bez gagów: ta sama sala zarządu, analitycy z tabliczkami KILL CUDA! odwracają się i odchodzą w lewo w mrok, kamera sunie od nich do Jensena (PŚ → Z); 0,1 s na „refused” Jensen kręci głową i odwraca się do tablicy; 0,8 s na „CUDA” staje przy niej i bierze zielony marker z półki; 1,6 s na „every single chip” pochyla się i dwa razy podkreśla CUDA; nad nim tyka zegar 30 DAYS, za oknem deszcz; 3,9 s na „rage” błyskawica rozjaśnia salę, w oddali grzmot. Kamera szybciej dochodzi do Jensena; na „every single chip” szybki najazd na podkreślane CUDA, na „rage” wraca.",
                 'Lektor EN: "Jensen refused, keeping CUDA inside every single chip despite Wall Street\'s rage."'),
            ]),
        ]),
        ("Powrót do odmowy 2009", "Toronto 2009 → Santa Clara 2009 → Toronto 2009", [
            ("Dlaczego powiedzieli NIE", [
                ("powrot_2009", "PP", "naj", None,
                 "0,0 s ten sam nocny gabinet w Toronto (2009): profesor od pierwszej klatki stuka w klawiaturę przy pulpicie z CRT (kamera sunie od ekranu do niego), śnieg za oknem; 1,2 s na „Geoffrey Hinton's” kamera dojeżdża do mosiężnej tabliczki PROF. G. HINTON na pulpicie; 2,9 s wciska ENTER; 3,5 s na „free hardware” koperta FREE GPU? wyskakuje z ekranu i leci w prawo.",
                 'Lektor EN: "Right in that storm, Geoffrey Hinton\'s email arrived, asking for free hardware."'),
                ("hinton_cytat", "Z", "naj", None,
                 "0,0 s sala konferencji NIPS (stalowy błękit, sosnowa boazeria, okna na ośnieżone góry, zawieszka „NIPS, VANCOUVER 2009”): Hinton przy mównicy z laptopem, za nim ekran ze slajdem DEEP NEURAL NETS, na przodzie dwa rzędy głów słuchaczy; 0,8 s na „thousand” nad rzędami tabliczka ~1,000 RESEARCHERS, kamera dojeżdża do Hintona i ekranu; 2,7 s na „buy Nvidia” klika pilotem, slajd zmienia się na BUY NVIDIA GPUs z rysunkiem karty, Hinton go wskazuje; 3,5 s na „surely” odwraca się do sali i unosi jeden palec, obok okrzyk 1 FREE?",
                 'Lektor EN: "He told a thousand machine-learning researchers to buy Nvidia — surely one was free?"'),
                ("odmowa_powod", "PŚ", "szarp", None,
                 "0,0 s to samo biuro NVIDII (2009): kierownik przy biurku z rachunkami, czerwona księga z ujemnym saldem; od pierwszej klatki z otwartej kasetki wypada ostatni banknot, a kamera schodzi na biurko; 1,5 s szybki najazd na kopertę FREE GPU? i księgę z „-$” (większe, czytelne; reżyser 18.12.2026: „napisy mało czytelne”); 2,0 s na „no” pieczątka NO odbija kopertę, która odlatuje w lewo z czerwonym NO.",
                 'Lektor EN: "Bleeding cash after the crash, Nvidia said no."'),
                ("hinton_studenci", "PP", "naj", None,
                 "0,0 s gabinet w Toronto: od pierwszej klatki odbita koperta z czerwonym NO wlatuje z prawej prosto w dłoń Hintona (kamera idzie za nią); 0,1 s na „shrugged” wzrusza ramionami; 1,4 s z prawej wchodzą dwaj studenci; 2,5 s zawieszka ALEX KRIZHEVSKY nad pierwszym, 3,7 s ILYA SUTSKEVER nad drugim; 3,9 s na „shopping” Hinton podaje Alexowi kartkę z listą zakupów, studenci kiwają głowami i wychodzą w prawo. Alex (jasnobrązowe kręcone włosy, bordowa kurtka) i Ilya (czarne zaczesane włosy, broda, zielona koszula) wyglądają różnie (ocena 16.12.2026: „identyczne klony”).",
                 'Lektor EN: "Hinton shrugged and sent two students — Alex Krizhevsky and Ilya Sutskever — shopping."'),
            ]),
        ]),
    ]),
    (4, "The Bedroom That Changed the World", "Sypialnia w Toronto 2012, wybuch AlexNet, zwrot NVIDII na AI, osobiste wniesienie DGX-1 do OpenAI (klamra) i tatuaż za $100.", [
        ("Sypialnia w Toronto (2012)", "Sypialnia Krizhevsky'ego (Podejście 3) → Detale", [
            ("AlexNet i autostrada", [
                ("alex_zakup", "PP", "naj", None,
                 "0,0 s ta sama sypialnia w Toronto (2012): kamera od pierwszej klatki jedzie od biurka do otwartej obudowy PC, przy której stoi Alex, obok dwa pudełka GTX 580; 0,7 s na „bolted” wsuwa pierwszą kartę do gniazda i dokręca śrubkę; 4,4 s drugą kartę; 6,3 s zielone diody kart zapalają się, wiatraki ruszają.",
                 'Lektor EN: "Krizhevsky bolted two GeForce GTX 580 cards into his bedroom desktop — CUDA already inside."'),
                ("alex_prad", "PO", "szarp", None,
                 "0,0 s zimowa noc przed domem rodziców Alexa w Toronto (plener): dach pod grubą czapą śniegu, tylko nad zielonym oknem Alexa na piętrze śnieg stopniał w mokrą łatę, z której paruje; Alex w oknie przy komputerze; przy drzwiach licznik prądu wiruje; pada śnieg; kamera od pierwszej klatki sunie w prawo; 1,4 s z lewej idzie tata Alexa z kopertą HYDRO; 2,7 s na „his parents paid” rozkłada rachunek HYDRO BILL; 4,6 s na „electricity” robi wielkie oczy (zdziwienie), licznik przyspiesza, para bucha mocniej, kamera lekko podskakuje.",
                 'Lektor EN: "Hinton later joked: we paid for the cards — his parents paid for the electricity."'),
                ("alex_cuda", "D", "naj", None,
                 "0,0 s ta sama dziesięciopasmowa autostrada CUDA z aktu III, teraz nocą (granat nieba, lampki nad pasami świecą, na poboczu leży porzucona tabliczka KILL CUDA!), detal pasów przy pustej budce: 0,1 s na „engine” od horyzontu nadjeżdżają pierwsze świetlne auta z naklejką ALEXNET; 0,8 s na „CUDA” ruch gęstnieje, napis CUDA TOLL na budce rozbłyska; 2,4 s na „analysts hated” podmuch aut porywa tabliczkę KILL CUDA! i wynosi ją z kadru; kamera dojeżdża.",
                 'Lektor EN: "Their engine was CUDA — and the highway analysts hated finally had traffic."'),
                ("alex_wygrana", "D", "naj", None,
                 "0,0 s detal: ta sama tablica wyników na sztaludze we Florencji (2012); 0,1 s na „won” dłoń Alexa przypina kartę ALEXNET nad najniższym słupkiem; 2,9 s na „15% errors” pod słupkiem pojawia się 15%; 5,6 s kamera przejeżdża w prawo do słupka rywala i na „26%” pojawia się 26%. Na „won” zielony słupek błyska, rywale się chwieją, Alex podskakuje z rękami w górze; na „fifteen” szybki najazd na 15%, na „twenty-six” kamera przeskakuje do 26% (ocena 16.12.2026: wykres był suchy).",
                 'Lektor EN: "AlexNet won ImageNet 2012 with 15% errors — the runner-up made 26%."'),
            ]),
        ]),
        ("Zwrot w jedną noc", "Nowoczesna hala Santa Clara (Podejście 3) → Detal DGX-1", [
            ("NVIDIA = AI", [
                ("email_ai", "PP", "naj", None,
                 "0,0 s gabinet Jensena (2012): Jensen z wydrukiem wyników przed szklaną tablicą z napisem GAMING COMPANY; od pierwszej klatki unosi wydruk (kamera wchodzi w ruchu w prawo, ku niemu), 0,1 s na „saw that result” patrzy na niego; 1,6 s na „bet” skreśla GAMING; 3,1 s na „on AI” pisze nad nim AI, dioda karty na biurku zapala się szmaragdowo.",
                 'Lektor EN: "Jensen saw that result and bet the whole company on AI."'),
                ("dally_cytat", "PŚ", "pan", None,
                 "0,0 s ten sam gabinet: Jensen przy biurku, na blacie karta GPU zamknięta w łańcuch z kłódką; kamera od pierwszej klatki przejeżdża w prawo do Billa Dally'ego, 1,6 s zawieszka BILL DALLY; 3,1 s na „GPUs had the power” karta pod łańcuchem jarzy się; 5,8 s na „CUDA unlocked it” Dally przekręca klucz CUDA, kłódka odskakuje, łańcuch spada, karta rozbłyska.",
                 'Lektor EN: "Because, as chief scientist Bill Dally put it: the GPUs had the power — CUDA unlocked it."'),
                ("dgx_budowa", "D", "naj", None,
                 "0,0 s laboratorium sprzętu NVIDII (antracytowe perforowane panele, regały z serwerami, zawieszka „SANTA CLARA, 2016”), detal stołu montażowego pod hydrauliczną prasą: na stole wysoki stos szarych serwerów z kartką ×250 (belka prasy bez tabliczki „50 T”, która była uciętym rozmazanym napisem u góry kadru); 1,6 s na „two hundred fifty servers” kartka ×250 podskakuje; 3,1 s na „into” prasa zjeżdża i miażdży stos, kamera szarpie, kartka ×250 odlatuje w lewo, obracając się tylko trochę — napis zawsze czytelny, nigdy do góry nogami (reżyser 18.12.2026: „napis odbicie lustrzane”); 2,7 s na „DGX-1” prasa się unosi: na stole stoi jedna czarno-złota skrzynia DGX-1, złoty błysk.",
                 'Lektor EN: "Nvidia squeezed the power of 250 servers into one DGX-1 box."'),
            ]),
        ]),
        ("Klamra 2016: OpenAI", "Jasny loft OpenAI w San Francisco (Podejście 2)", [
            ("Osobista dostawa i dedykacja", [
                ("dgx_niesie", "PP", "jaz", None,
                 "0,0 s loft OpenAI w San Francisco (ceglana ściana, wielkie industrialne okno na miasto, dębowe deski, rośliny, biała tablica z NEED GPUs!, tablica korkowa, szyld OPENAI, zawieszka „SAN FRANCISCO, 2016”), kamera sunie w prawo: z lewej otwierają się drzwi; 0,0 s na „Jensen” wchodzi Jensen, przed sobą niesie czarno-złotą skrzynię DGX-1 z czerwoną kokardą; 1,6 s na „first” karteczka #1 przy kokardzie podskakuje; 3,7 s na „DGX-1” stawia skrzynię na niskim stole; 7,3 s na „OpenAI” pokazuje ją szerokim gestem i się uśmiecha.",
                 'Lektor EN: "Jensen hand-delivered the very first DGX-1 — not to a giant, but to a small lab called OpenAI."'),
                ("dgx_ilya", "PŚ", "naj", None,
                 "0,0 s ten sam loft: Jensen przy DGX-1 na stole; 0,6 s z prawej podchodzi Ilya Sutskever, na „Ilya” zawieszka ILYA SUTSKEVER; 2,1 s ściskają sobie dłonie nad skrzynią; 3,1 s na „bedroom win” na tablicy korkowej za nimi zapala się przypięta karta ALEXNET 15% z Florencji.",
                 'Lektor EN: "Waiting inside was Ilya Sutskever — Hinton\'s student from that bedroom win."'),
                ("dgx_podpis", "Z", "naj", None,
                 "0,0 s zbliżenie na DGX-1 na stole w lofcie, za nim Jensen i Ilya: Jensen podchodzi i pochyla się nad pokrywą z czarnym markerem; 0,1 s na „signed” pisze dedykację TO THE FUTURE OF / COMPUTING & HUMANITY, litera po literze; 2,7 s na „computing” dopisuje „— Jensen”, złota siatka skrzyni rozbłyskuje, Ilya kiwa głową.",
                 'Lektor EN: "Jensen signed the lid: to the future of computing."'),
            ]),
        ]),
        ("Cena obsesji", "Salon tatuażu", [
            ("Tatuaż za $100", [
                ("tatuaz_100", "PP", "naj", None,
                 "0,0 s salon tatuażu (czarne panele z arkuszami wzorów, różowy neon TATTOO, turkusowa neonowa błyskawica, szachownica, bordowy fotel z podnóżkiem pod lampą na wysięgniku, wózek z tuszami, lada z prawej): Jensen w skórzanej kurtce przy ladzie trzyma telefon z notowaniem NVDA $68, tatuażysta z lewej trzyma kartkę ze wzorem; 0,5 s na „promised” Jensen unosi dłoń jak do przysięgi; 1,6 s na „stock” licznik w telefonie rośnie; 3,1 s na „hundred” dobija do $100, ekran błyska na zielono, nad nim zielony okrzyk $100!, Jensen kiwa głową z uśmiechem i odkłada telefon na ladę; 4,6 s na „logo” tatuażysta unosi kartkę z zielonym okiem w spirali; 5,0 s na „tattooed” Jensen kiwa głową, podwija rękaw i rusza do fotela; tatuażysta odkłada kartkę na wózek i bierze maszynkę (cięcie z elipsą: siadania nie widać).",
                 'Lektor EN: "Jensen had promised: if the stock ever hit $100, he\'d get the logo tattooed."'),
                ("tatuaz_placz", "Z", "szarp", None,
                 "0,0 s zbliżenie na fotel w tym samym salonie: Jensen siedzi z podwiniętym rękawem i wyciągniętym przedramieniem, tatuażysta przykłada brzęczącą maszynkę; 0,1 s na „hit” igła dotyka przedramienia, na skórze rośnie zielone oko w spirali; 1,6 s na „cried” Jensen otwiera usta w O, z oczu tryskają dwie papierowe fontanny łez, kamera szarpie, tatuażysta unosi brwi; 3,9 s na „kids” z prawej wchodzą jego dorosłe dzieci, córka i syn; 5,4 s na „control” unoszą dłonie uspokajająco, nad nimi okrzyk CALM DOWN, DAD! Na „cried” szybki najazd na płaczącą twarz (oczy zaciśnięte, łzy), na „kids” kamera wraca do planu.",
                 'Lektor EN: "It hit $100. He cried like a baby — and his kids told him to control himself."'),
            ]),
        ]),
    ]),
    (5, "Everyone Says Quit", "Krach 2022 (krypto, −2/3 akcji, zakaz eksportu chipów AI do Chin), a Jensen podnosi badania o 39 % i stawia na H100; ChatGPT od laboratorium z pierwszym DGX-1, „moment iPhone'a” AI i kolejki po H100; 480 akcji, tabliczka w Denny's i klamra.", [
        ("Krach 2022", "Sklep komputerowy 2022 (plener) → Magazyn NVIDII 2022", [
            ("Wszyscy każą odpuścić", [
                ("krypto_wyprzedaz", "PO", "jaz", None,
                 "0,0 s plener: ten sam sklep komputerowy co w 1997, teraz szary dzień 2022 (zawieszka „2022”): w witrynie pudełka kart graficznych, za dachem pawilonu wielka złota moneta CRYPTO ze strzałką kursu w górę, w witrynie sprzedawca z kartką w dłoni; kamera wchodzi w ruchu i sunie w prawo, z lewej idą dwaj górnicy kryptowalut ze skrzynkami pełnymi zielonych kart; 2,6 s na „crashed” strzałka łamie się w dół, moneta pęka, przechyla się i spada za dach, kamera drga, górnicy i sprzedawca patrzą w górę; 3,7 s na „dumped” górnicy ciskają skrzynki na stos przy witrynie, zielone karty się rozsypują; 6,4 s na „crate” sprzedawca przykłada do szyby kartkę USED GPUs −50%.",
                 'Lektor EN: "But in 2022 crypto crashed, and miners dumped their used gaming cards by the crate."'),
                ("krach_22", "PŚ", "naj", None,
                 "0,0 s nowy magazyn NVIDII w Santa Clara (zawieszka „SANTA CLARA, 2022”): ściana z blachy falistej, z lewej ekran z wykresami GAMING i NVDA, z prawej stalowy regał przepełniony zielonymi pudełkami GEFORCE, przed nim stos niesprzedanych pudełek, z boku brama załadunkowa; Jensen w skórzanej kurtce stoi w alejce i patrzy na regał, kamera od pierwszej klatki najeżdża; 0,5 s na „fell” słupek GAMING zaczyna spadać i na „third” (1,6 s) staje na −33%; 2,7 s na „piled” z wierzchu górnej półki zsuwają się trzy pudełka i spadają na stos; 5,0 s na „two-thirds” linia NVDA nurkuje do −66%, ekran błyska na czerwono, Jensen odwraca się do ekranu z gniewną miną.",
                 'Lektor EN: "Gaming sales fell by a third, unsold chips piled up, and Nvidia\'s stock lost two-thirds."'),
                ("zakaz_chiny", "D", "naj", None,
                 "0,0 s ten sam magazyn, zbliżenie przy bramie załadunkowej (Jensen został w alejce, poza kadrem): na palecie skrzynia transportowa z etykietą A100 → CHINA, od pierwszej klatki mrugają jej zielone diody, z góry zjeżdża ręka urzędnika w granatowym rękawie z wielką pieczątką; 0,5 s na „blocked” pieczątka uderza: czerwone EXPORT BLOCKED na skrzyni (rym z pieczątką NO z 2009), iskry, kamera drga, skrzynia się chybocze, ręka odjeżdża w górę; 3,9 s na „China” diody gasną po kolei, krata bramy zjeżdża do ziemi.",
                 'Lektor EN: "Worse, Washington blocked sales of its top AI chips to China."'),
            ]),
        ]),
        ("Zakład na H100", "Laboratorium sprzętu NVIDII 2022", [
            ("Jensen nie tnie", [
                ("badania_40", "PO", "naj", None,
                 "0,0 s plan ogólny (kamera wchodzi krótkim ruchem, potem stoi): to samo laboratorium (2022), stół bez prasy nakryty zielonym suknem jak stół do gry, nad nim monitor R&D BUDGET $5.3B; 0,5 s na „raised” Jensen robi krok i wypycha na środek wysoki stos czerwonych żetonów, słupek rośnie do $7.3B, zielone +39%; 2,9 s na „doubling” zza jego dłoni wysuwa się drugi, równie wysoki stos niebieskich żetonów i staje obok (podwaja stawkę), kamera drga, najazd na stosy; 3,8 s na „H100” Jensen przechodzi przed stosami do karty leżącej rewersem i odwraca ją: to płyta H100, złoty błysk i szybki najazd; 5,1 s na „built” kiwa głową z uśmiechem (ocena 16.12.2026: zamiast prasy jak przy DGX-1; 17.12: Jensen idzie za ręką, plan ogólny, żeby monitor +39% był cały).",
                 'Lektor EN: "Yet Jensen raised research spending almost 40%, doubling down on H100, a chip built for AI."'),
            ]),
        ]),
        ("ChatGPT", "Loft OpenAI, listopad 2022", [
            ("Laboratorium z pierwszym DGX-1", [
                ("chatgpt_start", "PP", "jaz", None,
                 "0,0 s ten sam loft OpenAI co w 2016, teraz listopad 2022 o zmierzchu (zawieszka „SAN FRANCISCO, 2022”; na tablicy GPT-3.5, CHAT DEMO, SHIP IT!): na szafce pod oknem stoi podpisany DGX-1 z 2016, przy biurku z monitorem stoi badaczka OpenAI, z prawej podchodzi Ilya; kamera od pierwszej klatki sunie w prawo od szafki do biurka; 3,1 s na „DGX-1” dedykacja na pokrywie skrzyni rozbłyska złotem; 4,6 s na „launched” badaczka wciska klawisz, na monitorze otwiera się okno CHATGPT z pierwszym dymkiem „Hi! How can I help?”, obok Ilyi zjeżdża zawieszka ILYA SUTSKEVER; 5,0 s oboje się uśmiechają, Ilya pochyla się do ekranu i kiwa głową. Gdy otwiera się okno CHATGPT, kamera doskakuje do ekranu.",
                 'Lektor EN: "But that November, OpenAI — the lab with Jensen\'s first DGX-1 — launched ChatGPT."'),
                ("chatgpt_100m", "D", "szarp", None,
                 "0,0 s zbliżenie na ten sam monitor w lofcie (kamera wpada w ruchu), obok kartka kalendarza DEC 2022, pod biurkiem serwer A100, z prawej uśmiechnięta badaczka z dłonią przy klawiaturze, na brzegu kadru Ilya: od pierwszej klatki w oknie czatu co pół sekundy przybywa dymków, w nagłówku licznik USERS 1,000,000; 0,5 s na „Nvidia chips” zielone diody serwera A100 rozbłyskują; 2,4 s na „hundred million” licznik kręci się do 100,000,000, kartka kalendarza przewraca się na JAN 2023, badaczka kiwa głową; 5,0 s na „fastest-growing” dymki wylewają się z ekranu w lewo, w górę i w dół i zostają w kadrze, kamera szarpie, badaczka robi wielkie oczy, potem znów się uśmiecha.",
                 'Lektor EN: "Trained on Nvidia chips, it hit 100 million users in two months — the fastest-growing app yet."'),
            ]),
        ]),
        ("Gorączka H100", "Studio keynote GTC 2023 → Siedziba NVIDII 2023 (plener)", [
            ("Wszyscy chcą H100", [
                ("iphone_moment", "PO", "naj", None,
                 "0,0 s studio keynote GTC 2023 (zawieszka „GTC, MARCH 2023”; konferencja online, więc zamiast widowni na pierwszym planie kamera telewizyjna, której lampka REC miga od pierwszej klatki): czarne panele akustyczne, zielone listwy LED, wielki ekran LED z napisem GTC 2023 KEYNOTE; Jensen w skórzanej kurtce wchodzi z prawej na środek sceny i mówi, kamera od pierwszej klatki najeżdża; 1,6 s na „iPhone” ekran błyska i pokazuje zarys smartfona z napisem THE iPHONE MOMENT OF AI, Jensen wskazuje go ręką; 3,9 s na „rushed” z obu stron wlatują wirujące kartki H100 ORDER i piętrzą się w dwie kupki u stóp Jensena, kamera lekko drga, Jensen opuszcza rękę zdziwiony, potem się uśmiecha.",
                 'Lektor EN: "Jensen called it AI\'s iPhone moment — and every tech giant rushed to buy H100s."'),
                ("kolejka_h100", "PO", "jaz", None,
                 "0,0 s plener: słoneczny dzień przed siedzibą NVIDII w Santa Clara (zawieszka „SANTA CLARA, 2023”): niski budynek z grafitowym dachem i zielonymi literami NVIDIA, cała ściana ze szkła w trójkątnej kratownicy, za dachem palmy; wzdłuż szyby kolejka kupców w garniturach z teczkami, pierwszy (kupiec w okularach, z zielonym krawatem) przy szklanych drzwiach pod tabliczką H100 WAITLIST z licznikiem #2,417; kamera wchodzi w ruchu i sunie w prawo wzdłuż kolejki ku drzwiom, z lewej dochodzą trzej kolejni i stają na końcu, licznik przeskakuje z każdym do #2,420; 1,6 s na „Elon Musk” z lewej wlatuje gazeta z nagłówkiem MUSK: GPUs HARDER TO GET THAN DRUGS i przykleja się do szyby nad kolejką; 4,6 s na „harder” w drzwiach zwija się stalowa klapka okienka i wysuwa się jedno małe pudełko H100; 5,6 s kupiec porywa je i tuli do piersi; 6,1 s na „drugs” cała kolejka podskakuje. Gdy gazeta przyklei się do szyby, szybki najazd na nagłówek MUSK: GPUs HARDER TO GET THAN DRUGS; na „harder” kamera wraca.",
                 'Lektor EN: "Waitlists grew so long that Elon Musk joked GPUs were harder to get than drugs."'),
            ]),
        ]),
        ("Cena obsesji i klamra", "Giełda 2024 → Denny's 2023 → Hala", [
            ("480 akcji i klamra", [
                ("splity_480", "D", "odj", None,
                 "0,0 s detal na biurku tej samej sali maklerów co przy IPO, teraz 2024 (zamiast tablicy notowań płaski ekran LED z NVDA i stromym wykresem, płaskie monitory, zawieszka „2024”): na biurku oprawione świadectwo NVIDIA CORPORATION · 1 SHARE · $12 · 1999, obok tabliczka 1 SHARE; 0,5 s na „IPO” świadectwo błyska; 1,6 s na „share” zza świadectwa wysuwają się papierowe akcje z IPO — przy każdym podziale (2:1 2000, 2:1 2001, 2:1 2006, 3:2 2007, 4:1 2021, 10:1 2024) tabliczka SPLIT, wachlarz rośnie, licznik 2, 4, 8, 12, 48 SHARES; 3,1 s na „eighty” wachlarz wybucha deszczem akcji, które opadają na blat, licznik 480 SHARES; 6,2 s kamera odjeżdża do planu bliskiego; 6,1 s na „trillion” ekran LED: MARKET CAP $3 TRILLION.",
                 'Lektor EN: "Each $12 IPO share became 480 — and Nvidia rocketed past $3 trillion."'),
                ("dennys_tabliczka", "PP", "naj", None,
                 "0,0 s ta sama loża w Denny's, teraz w dzień (za oknem słoneczny parking, zawieszka „SAN JOSE, 2023”): Jensen w skórzanej kurtce siedzi sam na swoim miejscu z 1993, trzyma parujący kubek kawy; 1,8 s z góry na dwóch nitkach zjeżdża mosiężna tabliczka nad lewy róg loży; 2,0 s na „bolted” cztery śruby wskakują w rogi z kliknięciem, nitki odjeżdżają w górę, mosiądz błyska: THE BOOTH THAT LAUNCHED A $1 TRILLION COMPANY; 3,1 s na „above” Jensen podnosi wzrok; 4,2 s na „booth” wznosi kubek w toaście ku tabliczce i się uśmiecha. Po śrubach szybki najazd na napis tabliczki, przed toastem kamera wraca do loży.",
                 'Lektor EN: "Even that East San Jose Denny\'s bolted a plaque above their corner booth."'),
                ("klamra_koniec", "PŚ", "odj", None,
                 "0,0 s ta sama hala centrum danych (2024): kamera od pierwszej klatki sunie wzdłuż szaf do Jensena, który stoi między nimi; na ścianie wisi oprawiona koperta z czerwonym NO z 2009; 0,1 s na „refused” Jensen patrzy na nią; 2,4 s na „killed CUDA” fala szmaragdowych diod przebiega po szafach; 4,6 s na „thirty-day clock” kamera skacze szybkim najazdem na zegar 30 DAYS na ścianie, który wypełnia kadr; na ostatnie słowo wskazówka przeskakuje z głośnym tyknięciem i na tym film się kończy — ostre cięcie do czerni, bez wygaszania (ocena 16.12.2026).",
                 'Lektor EN: "They refused one free card — but never killed CUDA, and never stopped the thirty-day clock."'),
            ]),
        ]),
    ]),
]

# Zapis ciągłości każdego ujęcia (Wytyczne 1.35): klucz → ("ciąg" | "skok: łącznik", wejście, wyjście)
CIAGLOSC_UJEC = {
    "zap_1": ("skok: zimne otwarcie na ruchu; lektor mówi od 1. sekundy", "siatka kwadratów NV1", "stalowy trójkąt DirectX"),
    "zap_2": ("skok: rytm uderzeń zapowiedzi (szafa emulatora)", "ostatnia szafa emulatora w hali", "kartka SOLD na szafie"),
    "zap_3": ("skok: rytm uderzeń zapowiedzi (korona 3dfx)", "hala targów 2000, król za umową $70M", "korona 3dfx spada na umowę"),
    "zap_4": ("skok: rytm uderzeń zapowiedzi (dym Bumpgate)", "ciemne lab 2008", "laptopy dymią"),
    "zap_5": ("skok: finał zapowiedzi, ściemnienie pod kurtynę", "loft OpenAI", "ściemnienie pod kurtynę"),
    "kurtyna": ("skok: kurtyna rozsuwa się na halę centrum danych 2024", "kurtyna rozsuwa się na szafy serwerowe", "drzwi szafy uchylone, świecące karty"),
    "hak_email": ("skok: z hali 2024 cofamy się do 2009, zawieszka TORONTO, 2009", "profesor przy CRT w nocnym gabinecie", "koperta FREE GPU? wylatuje w prawo"),
    "hak_dym": ("skok: kierunek przez cięcie — koperta wyleciała w prawo → wpada z lewej w biurze NVIDII", "koperta wpada z lewej na biurko", "czerwone NO na kopercie"),
    "hak_sypialnia": ("skok: skok 3 lata naprzód, zawieszka TORONTO, 2012", "sypialnia, dwaj studenci przy PC", "PC żarzy się jak piec"),
    "hak_wykres": ("skok: czerwony żar komputera → tablica wyników konkursu na sztaludze", "tablica z trzema słupkami rywali", "najniższy zielony słupek, rywale chwieją się"),
    "hak_pytanie": ("skok: z tablicy wyników do gabinetu Jensena, który trzyma ich wydruk", "Jensen z wydrukiem, pieczątka NO na biurku", "regał kart rozświetlony, zdziwienie"),
    "hak_most": ("skok: pytanie bez odpowiedzi → noc 1993, zawieszka EAST SAN JOSE, 1993", "nocny parking baru", "ciepłe okno baru, ściemnienie"),
    "dennys_trojka": ("skok: z ciepłego okna baru do środka, do loży ze stolikiem", "nocna loża Denny's z trójką założycieli", "stos zwitków i napis $40,000 na stoliku"),
    "valentine_pitch": ("skok: $40,000 na stoliku Denny's nie wystarcza — gabinet Sequoia Capital 1993", "Jensen wchodzi z lewej do siedzącego Valentine'a", "kartki lecą na ziemię"),
    "valentine_grozba": ("ciąg", "ten sam gabinet i biurko po rozsypaniu kartek", "czek Sequoia i groźba"),
    "nv1_porty": ("skok: czek Sequoia → pierwsze laboratorium w Sunnyvale 1995", "detal karty NV1 na stole", "pady Sega Saturn wpięte w kartę"),
    "nv1_kwadraty": ("ciąg", "ten sam stół i tablica korkowa; Priem i Malachowsky przypinają kwadraty", "kula z kwadratów na tablicy"),
    "nv1_mlot": ("ciąg", "ta sama tablica z kulą z kwadratów", "stalowy trójkąt DirectX", "kwadraty rozsypane na podłodze"),
    "nv1_polki": ("skok: rozsypane kwadraty → pudełka NV1 wracają do sklepu", "lada ze stosem zwrotów", "pusta kasa"),
    "zwolnienia_96": ("skok: pusta kasa sklepu → biurowiec NVIDII w Santa Clara 1996 z zewnątrz, o zmierzchu", "dziesięć jasnych okien, inżynierka z kartonem na parkingu", "połowa okien ciemna, ludzie z kartonami wychodzą w prawo, Jensen w jasnym oknie"),
    "tokio_wejscie": ("skok: wyjście w prawo → wejście z lewej na nocną ulicę w Tokio pod wieżowcem Segi, 1996", "ciemny wieżowiec SEGA, jedno jasne okno z Irimajirim", "Jensen z kontraktem NV2 przed wejściem patrzy w górę"),
    "tokio_spowiedz": ("skok: z ulicy pod wieżowcem do jasnego gabinetu na górze — stół sali zarządu Segi", "ta sama sala zarządu Segi i stół z kontraktem NV2", "kontrakt przesunięty do Irimajiriego"),
    "tokio_ratunek": ("ciąg", "ta sama sala zarządu Segi — za oknem świta", "Jensen z czekiem $5 MILLION"),
    "ikos_sejf": ("skok: czek z Segi → hala firmy, która się zamyka", "ostatnia szafa emulatora w pustej hali", "kartka SOLD, świecą tylko diody szafy"),
    "ikos_wyscig": ("skok: szafa emulatora stoi już w biurze Santa Clara", "tablica DESIGN → PROTOTYPE → FACTORY", "PROTOTYPE zerwany, schemat pod FACTORY"),
    "riva_premiera": ("skok: schemat pod FACTORY → gotowa RIVA 128 w witrynie sklepu w 1997, przed sklepem kolejka", "ten sam sklep z zewnątrz, kolejka przy drzwiach, piramida RIVA 128 w witrynie", "licznik 1,000,000 SOLD na dachu"),
    "riva_przychod": ("skok: licznik sprzedaży → taśma sumatora w biurze Santa Clara", "taśma $5M", "taśma $87M"),
    "riva_zegar": ("skok: z sumatora w górę na zegar 30 DAYS w tym samym biurze", "zegar 30 DAYS", "zawieszony wyżej, zostaje na ścianie"),
    "ipo_dzwon": ("skok: tykanie zegara przechodzi w dzwon otwarcia sesji 1999", "sala maklerów 1999, dzwon otwarcia", "NVDA · $12 na tablicy, akcje w powietrzu"),
    "sega_sprzedaz": ("skok: konfetti IPO 1999 przenosi do sali zarządu Segi sprzedającej akcje", "Irimajiri przy stole w Tokio, 1999", "wykres NVDA przebija ramę okna po sprzedaży"),
    "geforce_gpu": ("skok: zielony wykres za oknem Segi → otwarty PC w pokoju gracza, 1999", "CPU ugina się pod stosem trójkątów", "karta GEFORCE 256 niesie trójkąty, CPU prostuje się"),
    "dfx_krol": ("skok: zielona karta GeForce z pokoju gracza → zielone pudełko GEFORCE na targach gier", "król 3dfx na tronie, pudełka VOODOO, kalendarz SPRING '99", "stoisko NVIDII z pierwszym pudełkiem GEFORCE, Jensen za ladą"),
    "dfx_wyscig": ("ciąg", "ta sama hala targów — Jensen za ladą z pierwszym pudełkiem", "dwie wieże pudełek 6 MONTHS, kalendarz FALL '00, korona przekrzywiona, pudełko VOODOO pęknięte, berło na podium"),
    "dfx_korona": ("ciąg", "ta sama hala targów (Jensen przy stoisku poza kadrem) — stolik z umową $70M + STOCK przed podium", "korona na ramce umowy, tron pusty, zielone światło"),
    "stanford_buck": ("skok: z hali targów, gdzie król 3dfx stracił koronę, do laboratorium Stanforda, 2004", "Ian Buck przy stosie kart na taśmach", "karty świecą, na monitorze krążą planety"),
    "stanford_haki": ("ciąg", "ta sama sala Stanforda — zbliżenie na tablicę z F = m·a", "maska PIXELS na wzorze, naukowczyni kręci głową"),
    "buck_rekrutacja": ("skok: z laboratorium z maską PIXELS na tablicy na słoneczny dziedziniec Stanforda pod arkadami — Jensen przychodzi na kampus", "Buck czeka pod arkadą, Jensen wchodzi z lewej", "szkic GPU → SCIENCE w dłoni Jensena, okrzyk CRAZY!"),
    "cuda_pomysl": ("skok: szkic GPU → SCIENCE ze Stanfordu staje się płytą G80 w laboratorium NVIDII 2006", "Jensen i Buck przy płycie G80", "silniczek CUDA w chipie, cenówka $0 · FREE"),
    "cuda_wafel": ("skok: z chipu na płycie do wafla w fabryce, listopad 2006", "wafel pod głowicą maszyny", "wszystkie kostki z rdzeniem CUDA świecą"),
    "cuda_koszt": ("skok: gotowe chipy z wafla trafiają do laboratorium NVIDII", "gracz w słuchawkach z pudełkiem CUDA", "wskazówka MARGIN na czerwonym polu"),
    "cuda_brak_klienta": ("skok: czerwona marża → pusta dziesięciopasmowa autostrada CUDA o zmierzchu", "pusta autostrada, Jensen przy budce", "krzak przetoczył się przez pasy"),
    "bump_dym": ("skok: z pustej autostrady do kawiarni z laptopami, lipiec 2008", "klienci przy laptopach", "iskry, dym, ekrany z czerwonym X"),
    "bump_sec": ("skok: dym z laptopów → wydruk 10-Q na biurku parkietu maklerskiego", "wydruk FORM 10-Q", "stempel −$196 MILLION"),
    "krach_80": ("skok: z biurka parkietu na ulicę pod ekranem giełdy nocą, w deszczu", "makler i trzej analitycy pod zielonym ekranem NASDAQ · NVDA", "−80% i 52-WEEK LOW na czerwonym ekranie, ulica w czerwieni"),
    "wallstreet_bunt": ("skok: z deszczowej ulicy pod ekranem giełdy do sali zarządu NVIDII w deszczu", "Jensen u szczytu stołu, analitycy wchodzą z lewej", "tabliczki KILL CUDA!"),
    "samotny_cuda": ("ciąg", "ta sama sala zarządu — analitycy z tabliczkami KILL CUDA! odchodzą", "samotny Jensen pod zegarem 30 DAYS, CUDA podkreślone dwa razy"),
    "powrot_2009": ("skok: zegar 30 DAYS i brak klientów CUDA wracają do nocnego gabinetu Hintona z prologu", "Hinton przy CRT w Toronto", "koperta FREE GPU? leci w prawo"),
    "hinton_cytat": ("skok: z gabinetu w Toronto na salę konferencji NIPS w Vancouver, 2009", "Hinton przy mównicy przed slajdem", "slajd BUY NVIDIA GPUs, dymek 1 FREE?"),
    "odmowa_powod": ("skok: z sali NIPS do biura NVIDII z prologu — na biurku leży koperta FREE GPU?", "kierownik przy rachunkach", "koperta z NO odlatuje w lewo"),
    "hinton_studenci": ("skok: koperta odleciała w lewo → wraca do gabinetu w Toronto", "Hinton z kopertą NO", "studenci wychodzą w prawo"),
    "alex_zakup": ("skok: studenci wyszli na zakupy → sypialnia z prologu, rok 2012", "Alex przy otwartym PC", "dwie karty świecą, wiatraki ruszają"),
    "alex_prad": ("skok: z sypialni na ulicę przed domem — zimowa noc, z okna Alexa bije zielone światło", "dom w śniegu, łata stopionego śniegu nad oknem Alexa", "tata z rachunkiem HYDRO BILL, licznik wiruje"),
    "alex_cuda": ("skok: z zaśnieżonej ulicy przed domem Alexa na autostradę CUDA z aktu III, teraz nocą i pełną świateł", "nocna autostrada, tabliczka KILL CUDA! na poboczu", "podmuch aut ALEXNET porywa tabliczkę KILL CUDA!"),
    "alex_wygrana": ("skok: auta ALEXNET z autostrady CUDA → ta sama tablica wyników we Florencji co w haku", "tablica wyników we Florencji", "15% i 26% pod słupkami"),
    "email_ai": ("skok: wydruk tej samej tablicy wyników trafia do gabinetu Jensena z haka", "Jensen przed tablicą GAMING COMPANY", "napis AI nad skreślonym GAMING"),
    "dally_cytat": ("ciąg", "ten sam gabinet, karta w łańcuchu", "kłódka otwarta, karta rozbłyska"),
    "dgx_budowa": ("skok: z gabinetu Jensena 2012 do laboratorium sprzętu NVIDII 2016", "stos 250 serwerów pod prasą", "jedna czarno-złota skrzynia DGX-1"),
    "dgx_niesie": ("skok: ta sama skrzynia DGX-1, teraz z kokardą, w rękach Jensena wchodzi do loftu OpenAI 2016", "loft OpenAI, pusty stół", "DGX-1 na stole"),
    "dgx_ilya": ("ciąg", "ten sam stół w lofcie OpenAI — Ilya wchodzi z prawej", "uścisk dłoni nad DGX-1, karta ALEXNET 15% na tablicy"),
    "dgx_podpis": ("ciąg", "zbliżenie na pokrywę tego samego DGX-1", "dedykacja TO THE FUTURE OF COMPUTING & HUMANITY — Jensen"),
    "tatuaz_100": ("skok: złoty błysk podpisanego DGX-1 → neon salonu tatuażu", "Jensen z telefonem NVDA przy ladzie", "Jensen z podwiniętym rękawem rusza do fotela, tatuażysta z maszynką"),
    "tatuaz_placz": ("skok: elipsa — chwilę później w tym samym salonie, w zbliżeniu Jensen już siedzi w fotelu", "Jensen w fotelu, maszynka przy przedramieniu", "zielony tatuaż na przedramieniu, łzy, dzieci: CALM DOWN, DAD!"),
    "krypto_wyprzedaz": ("skok: łzy szczęścia w salonie tatuażu → ten sam sklep komputerowy co w 1997, teraz szary 2022", "moneta CRYPTO za dachem, górnicy ze skrzynkami wchodzą z lewej", "stos używanych kart przed witryną, kartka USED GPUs −50%"),
    "krach_22": ("skok: stos używanych kart przed sklepem → magazyn NVIDII pełen niesprzedanych pudełek GEFORCE", "Jensen w alejce regałów, ekran NVDA", "−66% na czerwonym ekranie, Jensen odwrócony do ekranu"),
    "zakaz_chiny": ("ciąg", "ten sam magazyn — skrzynia A100 → CHINA na palecie przy bramie", "czerwone EXPORT BLOCKED, diody zgaszone, krata bramy w dół"),
    "badania_40": ("skok: krata magazynu zamknięta → laboratorium z 2016, teraz 2022, prasa zdemontowana, stół jak do gry", "Jensen przy stole z zielonym suknem, stos żetonów, karta rewersem", "dwa stosy żetonów na środku, odkryta świecąca płyta H100, słupek R&D +39%"),
    "chatgpt_start": ("skok: świecąca płyta H100 → loft OpenAI z podpisanym DGX-1, listopad 2022", "szafka z podpisanym DGX-1, badaczka przy monitorze, Ilya podchodzi", "okno CHATGPT z pierwszym dymkiem"),
    "chatgpt_100m": ("ciąg", "zbliżenie na ten sam monitor, obok badaczka z dłonią przy klawiaturze, Ilya na brzegu kadru", "dymki zasypują kadr, licznik 100,000,000"),
    "iphone_moment": ("skok: dymki czatu zasypują kadr → ekran LED w studiu keynote GTC 2023", "Jensen na scenie przed ekranem, kamera REC", "stos kartek H100 ORDER u stóp sceny"),
    "kolejka_h100": ("skok: stos zamówień ze sceny → kolejka kupców przed siedzibą NVIDII", "długa kolejka z teczkami pod tabliczką H100 WAITLIST", "pierwszy kupiec tuli pudełko H100, kolejka podskakuje"),
    "splity_480": ("skok: kolejka po H100 przed siedzibą NVIDII → ta sama sala maklerów co przy IPO, teraz 2024", "świadectwo 1 SHARE · $12 na biurku", "stos 480 akcji na blacie, ekran MARKET CAP $3 TRILLION"),
    "dennys_tabliczka": ("skok: klamra do loży Denny's z początku filmu, teraz w dzień 2023", "Jensen przy kawie w tej samej loży", "mosiężna tabliczka THE BOOTH THAT LAUNCHED A $1 TRILLION COMPANY"),
    "klamra_koniec": ("skok: z loży Denny's 2023 wracamy do hali centrum danych z kurtyny", "Jensen w hali, koperta NO na ścianie", "najazd na zegar 30 DAYS, tyknięcie, cięcie do czerni: koniec"),
}

# Przemiana stroju / wieku / wyrazu twarzy (Wytyczne 1.35)
PRZEMIANY = {
    "tatuaz_100": [("jensen", "jensen_rekaw")],
    "tatuaz_placz": [("jensen_rekaw", "jensen_rekaw_o")],
    "krach_80": [("analityk2", "analityk2_bez")],  # zdejmuje okulary po −80% (okulary osobnym wycinkiem w dłoni)
}
WEJSCIA_W_UJECIU = {
    "valentine_pitch": ["jensen_mlody"],
    "tokio_wejscie": ["jensen_mlody"],
    "riva_premiera": ["gracz"],  # wychodzi szklanymi drzwiami sklepu (sklep_zewn97)
    "ikos_sejf": ["jensen_mlody"],
    "dfx_krol": ["jensen_mlody"],
    "buck_rekrutacja": ["jensen"],
    "wallstreet_bunt": ["analityk1", "analityk2", "analityk3"],
    "hinton_studenci": ["alex", "ilya"],
    "alex_prad": ["tata"],
    "dgx_niesie": ["jensen"],
    "dgx_ilya": ["ilya"],
    "krypto_wyprzedaz": ["gornik1", "gornik2"],  # górnicy wchodzą z lewej ze skrzynkami
}
WEJSCIA_NA_CIECIU = {
    "valentine_pitch": ["jensen_mlody"],
    "nv1_kwadraty": ["malachowsky"],  # stał przy tablicy poza kadrem detalu karty; panorama go odsłania
    "dally_cytat": ["dally"],
    "buck_rekrutacja": ["jensen"],
    "wallstreet_bunt": ["analityk1", "analityk2", "analityk3"],
    "samotny_cuda": [],
    "dgx_ilya": ["ilya"],
    "alex_prad": ["tata"],
    "tatuaz_placz": ["syn", "corka"],
    "krypto_wyprzedaz": ["gornik1", "gornik2"],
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
                dl = m.get("duration") or m.get("seconds")  # lektor_en.py i lektor_studio.py zapisują „duration”
                if m.get("text") and dl:
                    _NAGRANIA[m["text"]] = float(dl)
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
    oraz braku powtórki długości w 5 poprzednich ujęciach (bez czasów szablonu; dawniej unikalna w całym filmie, co przy
    ciasnych pauzach retencji rozciągało późne ujęcia o 3–4 s ciszy)."""
    out, prev, prev2, uzyte = [], None, None, []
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
                        pauza = max(PAUZA_UJ.get(klucz, 0.0), HAK_PAUZA if hak else PAUZA_PO_AKT.get(n, PAUZA_PO)[granica])
                        min_sec = round(start + mowa + 0.25, 1)
                        baza = round(start + mowa + pauza + WYDLUZ.get(klucz, 0.0), 1)
                        sec = baza
                        kroki = [0] + [s * d for d in range(1, 55) for s in (-1, 1)]
                        for krok in kroki:
                            kand = round(baza + krok * 0.1, 1)
                            if kand < max(2.8, min_sec) or kand > 10.6 or kand in uzyte[-5:]:
                                continue
                            if prev is not None and abs(kand - prev) < 0.25:
                                continue
                            if prev is not None and prev2 is not None and max(kand, prev, prev2) - min(kand, prev, prev2) < 0.6:
                                continue
                            sec = kand
                            break
                    uzyte.append(round(sec, 1))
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
