"""Story Bible, księga świata i warsztat filmu o firmie NVIDIA (szkic A · „One Free Card”)."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import ujecia  # noqa: E402

_ROWS = ujecia()
_REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in _ROWS}


def ref(klucz):
    return _REF[klucz]


def od(klucz, zapowiedz=False):
    akt, nr = next((u[0], u[1]) for u in _ROWS if u[2] == klucz)
    return ((["d00_*"] if zapowiedz else []) + [_REF[u[2]] for u in _ROWS if u[0] == akt and u[1] >= nr]
            + [f"d{a:02d}_*" for a in sorted({u[0] for u in _ROWS}) if a > akt])


WARSZTAT = json.loads((HERE.parent / "warsztat.json").read_text(encoding="utf-8"))

BIBLIA = {
    "premise": ("Historia tego, jak firma od kart graficznych, która w 2009 r. odmówiła ojcu AI jednej darmowej karty "
                "i trzy razy otarła się o bankructwo, stała się jedynym dostawcą krzemu dla rewolucji AI — bo nigdy nie wyłączyła "
                "swojego 30-dniowego zegara paranoi i odmówiła zabicia „bezużytecznej” platformy CUDA."),
    "tone": ("Satyryczny teatr papierowy o ostrym rytmie i chłodnym humorze fizycznym, z twardą granicą tonu: "
             "sceny zwolnień (1996), szczerości w Tokio (1996) oraz krachu i samotnej obrony CUDA (2008) są całkowicie poważne — bez gagów i puzonu."),
    "style": ("Paper Theatre 2.5D rysowany w 100 % kodem Pythona na najnowszym silniku uklad.py + papier.py. "
              "Paleta własna filmu: chłodny łupkowy granat (#121B2B), szmaragd krzemu (#46B964), bursztynowy neon knajpy lat 90., "
              "mroźny błękit Toronto i ostra czerwień pieczątek oraz krachu. Zero arkuszy z poprzednich filmów."),
    "rules": ("Zasady z 8.12.2026: średnio 5–6,5 s na ujęcie, 1–2 konkretne akcje w ujęciu, 0 cięć w środku ujęcia, "
              "zapowiedź 5 × ~1 s, zbliżenia i detale ≥ 25 %, 100 % zgodność ekran–lektor, brak logo firm trzecich (napisy teatralne), "
              "cztery rodzaje źródeł (książki, podcasty, dokumenty SEC, prasa z epoki)."),
    "characters": ("Jensen Huang (W1 młody 1993–2000 w koszuli i krawacie; W2 dojrzały 2004–2024 w czarnej skórzanej kurtce), "
                   "Chris Malachowsky, Curtis Priem, Don Valentine (Sequoia), Shoichiro Irimajiri (Sega), prezes 3dfx, "
                   "Ian Buck (Stanford), analitycy Wall Street, prof. Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever, Bill Dally, tatuażysta."),
    "narration": ("Lektor EN (klon głosu autora w przepisie teatru). Jedna oś i wyraźne stanowisko: Nvidia nie przewidziała AI "
                  "w sali konferencyjnej — przetrwała własne katastrofy, zbudowała „bezużyteczną” autostradę CUDA i miała dość obsesji, "
                  "żeby rzucić wszystko, gdy dwaj studenci z sypialni w Toronto wyprzedzili na niej świat."),
    "humor": ("Wiodący silnik humoru (INNY niż w Buffecie): przesada skali i fizyki + teatr świadomy siebie — "
              "stalowy trójkąt DirectX miażdżący kwadraty, szafa IKOS pożerająca trzecią część sejfu, sypialnia topiąca śnieg "
              "i wirujący licznik prądu, fontanna łez przy tatuażu za $100, tykający zegar 30 DAYS na nitce."),
}

SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    "tempo": {"minSeconds": 65, "maxSeconds": 150, "maxVoiceShare": 0.90},
    "places": [
        {"id": "toronto09", "name": "Gabinet prof. Hintona w Toronto (2009)", "note": "Ciemnobłękitne regały z książkami, monitor CRT, biurko z klawiaturą; tu rodzi się e-mail o darmową kartę i tu wraca z pieczątką NO.", "connects": ["biuro08", "sypialnia12"]},
        {"id": "biuro08", "name": "Ciemne laboratorium krzemu w Santa Clara (2006–2009)", "note": "Podejście 2 biura NVIDIA: chłodny granat, wielki ekran giełdowy, rzędy laptopów Bumpgate z jasnym dymem na ciemnym tle.", "connects": ["toronto09", "detal_cuda"]},
        {"id": "sypialnia12", "name": "Zimowa sypialnia Alexa Krizhevsky'ego w Toronto (2012)", "note": "Podejście 3 świata nauki: ciemny pokój, okno z padającym i topniejącym śniegiem, otwarta obudowa PC z dwoma GTX 580, licznik prądu na ścianie.", "connects": ["detal_wykres"]},
        {"id": "detal_wykres", "name": "Ciemna plansza danych i wykresów", "note": "Podejście 3 detali: siatka pomiarowa ImageNet 2012, skok przychodu RIVA 128 i wachlarz 480 akcji.", "connects": ["hala12"]},
        {"id": "hala12", "name": "Nowoczesna hala inżynierska Santa Clara (2012–2024)", "note": "Podejście 3 biura NVIDIA: ciemno-szmaragdowa hala z wielką białą tablicą i rzędami kart CUDA READY.", "connects": ["openai16"]},
        {"id": "dennys93", "name": "Bar Denny's na Berryessa Road w East San Jose (1993)", "note": "Podejście 1 finału/baru: nocna czerwona winylowa loża, bursztynowy neon za ciemnym oknem, dzbanek kawy, serwetka.", "connects": ["sequoia93"]},
        {"id": "sequoia93", "name": "Gabinet Dona Valentine'a w Sequoia Capital (1993)", "note": "Podejście 1 inwestorów: mahoniowe biurko, ciężki telefon, zegar ścienny.", "connects": ["detal_nv1"]},
        {"id": "detal_nv1", "name": "Ciemny stół inżynierski (1995–1999)", "note": "Podejście 1 detali: płytka NV1 z portami Sega Saturn, tablica kwadratów, RIVA 128, płyta główna GeForce 256.", "connects": ["biuro96"]},
        {"id": "biuro96", "name": "Start-up NVIDIA w Santa Clara (1995–1997)", "note": "Podejście 1 biura NVIDIA: ciasne biuro z kartonami, sejf $3M, szafa IKOS i mechaniczny zegar 30 DAYS nad drzwiami.", "connects": ["tokio96", "nasdaq99"]},
        {"id": "tokio96", "name": "Gabinet prezesa Segi w Tokio (1996 / 1999)", "note": "Podejście 2 inwestorów: minimalistyczne ekrany shoji, niski stół, nocna panorama Tokio i świt.", "connects": ["biuro96"]},
        {"id": "nasdaq99", "name": "Parkiet Nasdaq i neonowa arena targów 3D (1999–2000)", "note": "Podejście 3 inwestorów i rywali: dzwon IPO, tablica $12, dwa stanowiska 3dfx vs NVIDIA.", "connects": ["stanford04"]},
        {"id": "stanford04", "name": "Laboratorium Iana Bucka na Stanfordzie (2004)", "note": "Podejście 1 świata nauki: tablica równań BrookGPU, stos kart graficznych na kablach.", "connects": ["biuro08"]},
        {"id": "detal_cuda", "name": "Ciemny stół krzemowy (2006–2016)", "note": "Podejście 2 detali: okrągły wafel krzemowy CUDA, pusta i rozświetlona autostrada obwodów, raport SEC 10-Q, sprasowanie 250 serwerów w DGX-1.", "connects": ["openai16"]},
        {"id": "openai16", "name": "Jasny loft OpenAI w San Francisco (2016)", "note": "Podejście 2 baru/finału: wysokie okna, długi stół warsztatowy, wniesienie i podpisanie DGX-1.", "connects": ["tatuaz17"]},
        {"id": "tatuaz17", "name": "Salon tatuażu (2017) i dzienna loża Denny's (2023)", "note": "Podejście 3 baru/finału: neonowy fotel tatuażysty przy $100 oraz jasna dzienna loża z mosiężną tabliczką.", "connects": ["hala12"]},
    ],
    "characters": [
        {"name": "Jensen Huang", "aliases": ["Jensen", "Huang"], "role": "Współzałożyciel i prezes NVIDIA",
         "costume": "1993–2000 koszula z krawatem (jensen_mlody); od 2004 czarna skórzana kurtka (jensen)",
         "namedIn": od("dennys_trojka", zapowiedz=True)},
        {"name": "Chris Malachowsky", "aliases": ["Malachowsky", "Chris"], "role": "Współzałożyciel NVIDIA",
         "costume": "jasna koszula inżyniera i okulary", "namedIn": od("dennys_trojka")},
        {"name": "Curtis Priem", "aliases": ["Priem", "Curtis"], "role": "Współzałożyciel i główny architekt NV1",
         "costume": "ciemna kamizelka, kręcone włosy", "namedIn": od("dennys_trojka")},
        {"name": "Don Valentine", "aliases": ["Valentine"], "role": "Założyciel Sequoia Capital",
         "costume": "ciemny garnitur, białe włosy, gruby krawat", "namedIn": od("valentine_tel")},
        {"name": "Shoichiro Irimajiri", "aliases": ["Irimajiri"], "role": "Prezes Sega",
         "costume": "granatowy garnitur, cienkie okulary", "namedIn": od("tokio_wejscie")},
        {"name": "Prezes 3dfx", "aliases": ["3dfx"], "role": "Rywal — król kart Voodoo",
         "costume": "purpurowy garnitur i złota korona Voodoo", "namedIn": od("dfx_krol", zapowiedz=True)},
        {"name": "Ian Buck", "aliases": ["Buck"], "role": "Doktorant ze Stanforda, twórca BrookGPU i CUDA",
         "costume": "szary sweter uniwersytecki i okulary", "namedIn": od("stanford_buck")},
        {"name": "Geoffrey Hinton", "aliases": ["Hinton"], "role": "Profesor z Toronto, ojciec deep learningu",
         "costume": "tweedowa marynarka i okulary (w haku bez nazwiska jako profesor z Toronto)", "namedIn": od("powrot_2009")},
        {"name": "Alex Krizhevsky", "aliases": ["Krizhevsky"], "role": "Student Hintona, autor AlexNet",
         "costume": "ciemna bluza z kapturem", "namedIn": od("hinton_studenci")},
        {"name": "Ilya Sutskever", "aliases": ["Sutskever"], "role": "Student Hintona i współzałożyciel OpenAI",
         "costume": "granatowa koszula, krótkie włosy", "namedIn": od("hinton_studenci")},
        {"name": "Bill Dally", "aliases": ["Dally"], "role": "Główny naukowiec NVIDIA (od 2009; wcześniej profesor Stanforda)",
         "costume": "ciemna marynarka akademicka", "namedIn": od("dally_cytat")},
    ],
    "props": [
        {"id": "koperta_no", "name": "Koperta FREE GPU i pieczątka DENIED/NO", "owner": "Geoffrey Hinton", "place": "toronto09",
         "seeded": ref("hak_email"), "uses": [ref("hak_dym"), ref("powrot_2009"), ref("odmowa_powod"), ref("hinton_studenci"), ref("dgx_ilya"), ref("klamra_koniec")]},
        {"id": "gtx580", "name": "Dwie karty GeForce GTX 580", "owner": "Alex Krizhevsky", "place": "sypialnia12",
         "seeded": ref("hak_sypialnia"), "uses": [ref("alex_zakup"), ref("alex_prad")]},
        {"id": "serwetka", "name": "Serwetka Denny's", "owner": "Jensen Huang", "place": "dennys93",
         "seeded": ref("dennys_trojka"), "uses": [ref("dennys_nazwa"), ref("dennys_wyjscie")]},
        {"id": "nv1", "name": "Karta NV1 z portami Sega Saturn", "owner": "Curtis Priem", "place": "detal_nv1",
         "seeded": ref("nv1_porty"), "uses": [ref("nv1_kwadraty"), ref("nv1_mlot"), ref("nv1_polki")]},
        {"id": "zegar30", "name": "Mechaniczny zegar 30 DAYS", "owner": "Jensen Huang", "place": "biuro96",
         "seeded": ref("nv1_polki"), "uses": [ref("riva_zegar"), ref("priem_odchodzi"), ref("samotny_cuda"), ref("klamra_koniec")]},
        {"id": "kontrakt_nv2", "name": "Kontrakt NV2 i koperta $5M", "owner": "Shoichiro Irimajiri", "place": "tokio96",
         "seeded": ref("tokio_wejscie"), "uses": [ref("tokio_spowiedz"), ref("tokio_ratunek"), ref("sega_sprzedaz")]},
        {"id": "ikos", "name": "Szafa emulatora IKOS ($1M)", "owner": "Jensen Huang", "place": "biuro96",
         "seeded": ref("ikos_sejf"), "uses": [ref("ikos_wyscig")]},
        {"id": "riva128", "name": "Karta RIVA 128", "owner": "Jensen Huang", "place": "detal_nv1",
         "seeded": ref("riva_premiera"), "uses": [ref("riva_przychod")]},
        {"id": "korona_3dfx", "name": "Złota korona 3dfx Voodoo", "owner": "Prezes 3dfx", "place": "nasdaq99",
         "seeded": ref("dfx_krol"), "uses": [ref("dfx_wyscig"), ref("dfx_korona")]},
        {"id": "cuda_wafel", "name": "Wafel krzemowy i autostrada CUDA", "owner": "Ian Buck", "place": "detal_cuda",
         "seeded": ref("cuda_wafel"), "uses": [ref("cuda_brak_klienta"), ref("samotny_cuda"), ref("alex_cuda"), ref("dally_cytat")]},
        {"id": "dgx1", "name": "Skrzynia superkomputera DGX-1", "owner": "Jensen Huang", "place": "detal_cuda",
         "seeded": ref("dgx_budowa"), "uses": [ref("dgx_niesie"), ref("dgx_ilya"), ref("dgx_podpis")]},
        {"id": "bilet_ipo", "name": "Bilet IPO $12 → 480 akcji", "owner": "Jensen Huang", "place": "nasdaq99",
         "seeded": ref("ipo_dzwon"), "uses": [ref("splity_480")]},
    ],
    "resources": [],
    "rules": [
        {"id": "r_kurtka", "name": "Czarna skórzana kurtka Jensena od 2004 (w 1993–2000 koszula)", "from": ref("dennys_trojka"), "to": ref("klamra_koniec"),
         "note": "W haku (2012) Jensen ma już czarną kurtkę; w retrospekcji 1993–2000 jest młody w koszuli; od Stanforda 2004 wraca kurtka."},
        {"id": "r_powaga", "name": "Sceny poważne bez gagów i akcentów muzycznych", "from": ref("zwolnienia_96"), "to": ref("samotny_cuda"),
         "note": "Zwolnienia 1996, spowiedź w Tokio 1996, krach -80% i samotna obrona CUDA 2008 bez żartów i puzonów."},
    ],
    "events": [],
    "threads": [
        {"id": "t_karta", "title": "Odmówiona darmowa karta (2009 → 2012 → 2016)", "setup": [ref("hak_email")],
         "clues": [ref("hak_dym"), ref("powrot_2009"), ref("odmowa_powod"), ref("hinton_studenci"), ref("alex_zakup")],
         "payoff": [ref("dgx_ilya")], "open": False},
        {"id": "t_zegar", "title": "Mechaniczny zegar 30 DAYS (paranoja przetrwania)", "setup": [ref("nv1_polki")],
         "clues": [ref("riva_zegar"), ref("priem_odchodzi"), ref("samotny_cuda")],
         "payoff": [ref("klamra_koniec")], "open": False},
        {"id": "t_cuda", "title": "Autostrada CUDA (pusta w 2006 → zapełniona w 2012)", "setup": [ref("cuda_pomysl")],
         "clues": [ref("cuda_wafel"), ref("cuda_brak_klienta"), ref("wallstreet_bunt"), ref("samotny_cuda")],
         "payoff": [ref("alex_cuda")], "open": False},
        {"id": "t_dennys", "title": "Loża w Denny's (1993 → tabliczka 2023)", "setup": [ref("hak_most")],
         "clues": [ref("dennys_trojka"), ref("dennys_nazwa")],
         "payoff": [ref("dennys_tabliczka")], "open": False},
        {"id": "t_sega", "title": "Inwestycja Segi $5M (ratunek 1996 → sprzedaż $15M w 1999)", "setup": [ref("tokio_ratunek")],
         "clues": [ref("ipo_dzwon")],
         "payoff": [ref("sega_sprzedaz")], "open": False},
        {"id": "t_ipo", "title": "Jedna akcja IPO $12 → 480 akcji", "setup": [ref("ipo_dzwon")],
         "clues": [ref("tatuaz_100")],
         "payoff": [ref("splity_480")], "open": False},
    ],
    "spoilers": [
        {"pattern": r"\bHinton\b", "notBefore": ref("powrot_2009"), "why": "W haku to tajemniczy „Toronto professor”; imię pada przy powrocie do 2009"},
        {"pattern": r"\bSutskever\b", "notBefore": ref("hinton_studenci"), "why": "Nazwisko Ilyi Sutskevera wchodzi w planie B Hintona, potem klamra w OpenAI"},
        {"pattern": r"\bDGX-1\b", "notBefore": ref("dgx_budowa"), "why": "Superkomputer DGX-1 pojawia się jako zwieńczenie aktu IV"},
        {"pattern": r"\btattoo\b", "notBefore": ref("tatuaz_100"), "why": "Tatuaż za $100 jest finałowym gagiem rozładowującym napięcie"},
    ],
    "decisions": [
        {"id": "D1", "text": "Pierwszy film według zasad 8.12.2026: średnio 5–6,5 s na ujęcie, 0 cięć wewnątrz ujęcia, zapowiedź 5 × ~1 s, 4 rodzaje źródeł (książki, podcasty, dokumenty SEC, prasa), test pięciu filmów zaliczony.", "at": "2026-12-08", "by": "reżyser / wykonawca"},
        {"id": "D2", "text": "Wybrany szkic A „One Free Card” (ironia błędów i odmowy 2009 → 2012 → 2016) zamiast przesyconego na YouTube kąta „How Sega Saved Nvidia”.", "at": "2026-12-08", "by": "wykonawca"},
        {"id": "D3", "text": "Sceny poważne (zwolnienia 1996, spowiedź w Tokio 1996, krach -80% i samotna obrona CUDA 2008) w całości bez gagów i akcentów muzycznych.", "at": "2026-12-08", "by": "reżyser (zasada 8.12)"},
        {"id": "D5", "text": "Przegląd scenariusza i weryfikacja faktów (10.12.2026): 33 kwestie poprawione. Usunięte twierdzenia bez potwierdzenia w źródłach (cytat Dally'ego o 10 latach, $1M i $3M przy emulatorze, 9 miesięcy zamiast 2 lat, lot do Tokio i tytuł prezesa Segi, rok 2017 przy tatuażu, '250 serwerów w skrzyni', 'akcje warte biliony', 'Ilya odrzucony w 2009'); poprawione kwoty i przypisania (rundę $2M dały Sequoia i Sutter Hill; 3dfx za $70M plus akcje; spadek akcji ponad 80% w rok; przychód $5M → $87M wg SEC S-1); kwestie przepisane tak, żeby dało się je zagrać w prawdziwych miejscach. Źródła: Witt 'The Thinking Machine' i The New Yorker 2023, Tae Kim 'The Nvidia Way', Acquired (10.2023), SEC S-1/424B4 1999, Fortune 16.11.2017, przemówienie J. Huanga na NTU 2023, IEEE Spectrum i CHM (AlexNet), wywiad B. Dally'ego (MarketScreener).", "at": "2026-12-10", "by": "wykonawca (na prośbę reżysera)"},
        {"id": "D4", "text": "Bez kurtyn aktów (film ~7:15); ostre cięcia na gotowe dekoracje z akcją od pierwszej klatki, jedno ściemnienie w czasie po haku.", "at": "2026-12-08", "by": "wytyczne 1.26 / 1.35"},
    ],
}
