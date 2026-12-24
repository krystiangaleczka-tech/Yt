"""Rozpiska filmu o Stevie Jobsie i Billu Gatesie — „Why Steve Jobs and Bill Gates Couldn't Talk” (teatr papierowy, EN).

Scenariusz v2, po krytyce (../KRYTYKA.md). Fakty i źródła: ../FAKTY.md. Od tej chwili jedynym źródłem ujęć, kwestii, czasów
i ciągłości jest ten plik; czytelna wersja: ../ROZPISKA.md (python3 docs/filmy/jobs-gates/ujecia/buduj.py).

Prośba reżysera (24.12.2026): „dlaczego Steve Jobs i Bill Gates ze sobą nie rozmawiali” oraz „jak Steve się odsunął z projektu
i on sobie stworzył Microsofta (nie wiem czy on nie ukradł rozwiązania Steve) a Steve się usunął w kąt”. Odpowiedzi w filmie:
Microsoft był starszy od Apple (bas_kupno), Jobsa odsunął zarząd (akt 3 „Siberia”), a Windows powstał z pomysłu Xeroksa
i z podpisu samego Apple (pod_podpis, sad_pozew, sad_kat).

Motyw przewodni: czerwony telefon z dwóch papierowych kubków i czerwonej nitki. Mówi to, czego obaj nie mówią: napięty przy
wezwaniu, zerwany w holu, zawiązany przy przeprosinach, zaplątany w patenty, na końcu niepotrzebny.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
JEZYK = "en"
LEKTOR = REPO / "output/jobs-gates/lektor_en"
TEMPO_EN = 2.64
ODDECH_DOM = -0.30
ODDECH_HAK = -0.20
ODDECH = {"zap_1": 0.15, "kurtyna": 0.15, "bas_fix": 0.30, "sas_sam": 0.30, "syb_winny": 0.30, "next_dwie": 0.30, "app_tonie": 0.30,
          "rek_pc": 0.30, "k_furtka": 0.30}  # po kurtynie aktu głos wchodzi po rozsunięciu
PAUZA_PO = {"ujecie": 0.75, "beat": 0.85, "scena": 0.95, "akt": 1.20}
PAUZA_PO_AKT = {0: {"ujecie": 0.65, "beat": 0.75, "scena": 0.85, "akt": 0.95}}
HAK_PAUZA = 0.65
PAUZA_PUENTA = 1.0
PAUZA_CISZA = 1.4
BEZ_NAGRAN = [False]

RETENCJA = {
    "idea": {
        "zdanie": "Najtrudniej rozmawia się z rywalem, bo tylko on może mieć rację.",
        "proby": ["wez_krzyk", "next_zajety", "app_telefon", "bos_zero"],  # krzyk zamiast rozmowy; hol; połknięta duma; rozejm
        "dowod": "k_odp",
        "otwarcie": "zap_1",
        "en": "Your rival is the hardest person to talk to, because he's the only one who might be right.",
    },
    "makro": ("hak_pytanie", "k_odp", "Why was it so hard for these two to simply talk?"),
    "petle": [
        ("hak_zdanie", "sas_telewizor", "What was the one calm sentence?"),
        ("hak_list", "k_koniec", "What was in the letter by his bed?"),
        ("sea_potrzeba", "sea_ludzie", "Will Gates say yes to a pitch like that?"),
        ("pyt_pytania", "win_pokaz", "What is Microsoft up to?"),
        ("wez_krzyk", "sas_remis", "Who wins the shouting match?"),
        ("sas_telewizor", "sad_kat", "So who stole it?"),
        ("mac_spadek", "syb_odejscie", "Who takes the blame for the Mac?"),
        ("pod_grozba", "pod_podpis", "Will Apple give in?"),
        ("sad_pytanie", "k_odp", "If nobody stole anything, why keep fighting?"),
        ("next_dwie", "k_jobs", "Which of the two was right?"),
        ("next_prosba", "next_odmowa", "Will Gates write for NeXT?"),
        ("sma_numer", "app_telefon", "What will he need the number for?"),
        ("app_wojna", "bos_zero", "Can Apple survive the war with Microsoft?"),
        ("pie_woda", "pie_butelka", "How will Gates answer the insult?"),
        ("d5_piosenka", "k_furtka", "How much road is left?"),
    ],
    "obietnica": "sad_pytanie",
    "lacznik": {
        "hak_krzyk": "dlatego", "hak_zdanie": "ale", "hak_nigdy": "ale", "hak_obelgi": "dlatego", "hak_list": "ale", "hak_pytanie": "dlatego",
        "bas_fix": "dlatego", "bas_kupno": "dlatego", "sea_lot": "ale", "sea_pokaz": "dlatego", "sea_potrzeba": "ale",
        "sea_ludzie": "ale", "haw_randka": "dlatego", "pyt_pytania": "ale", "win_pokaz": "dlatego", "wez_krzyk": "dlatego",
        "sas_sam": "ale", "sas_zdanie": "dlatego", "sas_telewizor": "ale", "par_bilet": "dlatego", "par_mysz": "dlatego",
        "par_pol": "ale", "sas_remis": "dlatego", "mac_spadek": "ale",
        "syb_winny": "dlatego", "syb_glosowanie": "ale", "syb_budynek": "dlatego", "syb_telefon": "dlatego",
        "syb_odejscie": "dlatego", "pod_grozba": "ale", "pod_podpis": "dlatego", "sad_pozew": "ale", "sad_kat": "dlatego",
        "sad_pytanie": "ale", "next_dwie": "dlatego", "next_prosba": "dlatego", "next_hol": "ale", "next_zajety": "ale",
        "next_odmowa": "dlatego", "sal_kanapa": "dlatego", "w95_kolejka": "ale", "next_koniec": "dlatego", "sma_tv": "dlatego",
        "sma_telefon": "ale", "sma_powod": "ale", "sma_numer": "dlatego",
        "app_tonie": "dlatego", "app_powrot": "dlatego", "app_wojna": "ale", "app_telefon": "dlatego", "app_umowa": "dlatego",
        "bos_twarz": "ale", "bos_buczenie": "dlatego", "bos_zero": "dlatego",
        "rek_pc": "ale", "pie_woda": "dlatego", "pie_rep": "ale", "pie_butelka": "ale", "d5_dwoje": "dlatego",
        "d5_piosenka": "dlatego",
        "k_furtka": "dlatego", "k_drzwi": "ale", "k_trzy": "dlatego", "k_gates": "ale", "k_jobs": "ale", "k_odp": "dlatego",
        "k_ale": "ale", "k_list": "dlatego", "k_koniec": "dlatego",
    },
    "stawka": {
        "hak_krzyk", "hak_obelgi", "hak_list", "hak_pytanie", "bas_fix", "sea_lot", "sea_potrzeba", "pyt_pytania", "win_pokaz",
        "wez_krzyk", "sas_sam", "sas_telewizor", "par_bilet", "par_pol", "sas_remis", "mac_spadek", "syb_winny", "syb_glosowanie",
        "syb_budynek", "syb_telefon", "syb_odejscie", "pod_grozba", "pod_podpis", "sad_pozew", "sad_kat", "sad_pytanie",
        "next_dwie", "next_prosba", "next_hol", "next_zajety", "next_odmowa", "w95_kolejka", "next_koniec", "sma_tv", "sma_telefon",
        "app_tonie", "app_wojna", "app_telefon", "bos_twarz", "bos_buczenie", "bos_zero", "rek_pc", "pie_woda", "pie_rep",
        "d5_dwoje", "k_furtka", "k_gates", "k_jobs", "k_odp", "k_koniec",
    },
    "puenta": {
        "sea_potrzeba", "haw_randka", "win_pokaz", "sas_telewizor", "par_mysz", "sad_kat", "next_zajety", "next_odmowa", "sal_kanapa",
        "sma_powod", "app_powrot", "app_umowa", "bos_buczenie", "pie_butelka", "d5_piosenka", "k_drzwi", "k_jobs", "k_ale",
    },
    "cisza": {"hak_pytanie", "syb_telefon", "k_odp"},
    "kurtyny": {"wez_krzyk", "mac_spadek", "sad_pytanie", "sma_numer", "bos_zero", "d5_piosenka"},
}
PAUZA_UJ = {**{k: PAUZA_PUENTA for k in RETENCJA["puenta"]}, **{k: PAUZA_CISZA for k in RETENCJA["cisza"]}}
WYDLUZ = {
    "sas_telewizor": 0.2, "syb_budynek": 0.2, "next_odmowa": 0.2, "app_umowa": 0.2, "k_koniec": 1.0, "pie_butelka": 0.5,
}

SLOWNIE = {
    "1985": "nineteen eighty-five", "2011": "twenty eleven", "95": "ninety-five", "150": "one hundred and fifty",
    "189": "one hundred and eighty-nine", "179": "one hundred and seventy-nine", "TV": "t v", "PC": "p c", "NeXT": "next",
}

HAK = {"zap_1", "kurtyna", "hak_krzyk", "hak_zdanie", "hak_nigdy", "hak_obelgi", "hak_list", "hak_pytanie"}

AKCJA = {
    "hak_krzyk", "hak_obelgi", "bas_fix", "sea_pokaz", "haw_randka", "win_pokaz", "wez_krzyk", "sas_telewizor", "par_mysz",
    "mac_spadek", "syb_winny", "syb_glosowanie", "pod_podpis", "sad_pozew", "next_odmowa", "w95_kolejka", "sma_tv", "app_tonie",
    "app_wojna", "app_umowa", "bos_twarz", "bos_buczenie", "rek_pc", "pie_woda", "k_ale",
}
POWAGA = {"hak_list", "syb_budynek", "syb_telefon", "syb_odejscie", "k_furtka", "k_drzwi", "k_trzy", "k_odp", "k_list", "k_koniec"}
KRYZYS = {"syb_winny", "syb_glosowanie", "pod_grozba", "next_koniec", "app_tonie", "app_wojna"}


def temat_muzyki(klucz):
    """Temat muzyki ujęcia (muzyka.py): zmiana przy każdym rozdziale, jeden temat najwyżej ok. 90 s."""
    akt = next((a for a, _t, _o, sc in AKTY for _s, _p, bt in sc for _b, sh in bt for x in sh if x[0] == klucz), 0)
    if klucz.startswith("zap_"):
        return "zapowiedz"
    if klucz in ("syb_budynek", "syb_telefon", "syb_odejscie"):
        return "syberia"
    if klucz in ("sas_telewizor", "par_bilet", "par_mysz", "par_pol"):
        return "wlamanie"
    if klucz in ("pod_grozba", "pod_podpis", "sad_pozew", "sad_kat", "sad_pytanie"):
        return "umowa"
    if klucz in ("w95_kolejka", "next_koniec", "sma_tv", "sma_telefon", "sma_powod", "sma_numer"):
        return "telefon"
    return {0: "hak", 1: "zaloty", 2: "awantura", 3: "upadek", 4: "hol", 5: "ratunek", 6: "scena", 7: "kuchnia"}[akt]

# (akt, tytuł, opis, [(scena, miejsce, [(beat, [(klucz, kadr, ruch, sec, opis, dzwiek), ...]), ...]), ...])
AKTY = [
    (0, "They Kept Calling", "Zapowiedź z ideą, kurtyna, hak: awantura z 1983 r., telefon ze sznurka, list przy łóżku i pytanie filmu.", [
        ("Zapowiedź", "Migawki z filmu", [
            ("Pięć skrótów", [
                ("zap_1", "Z", "szarp", 1.5, "0,0 s migawka z awantury (hak_krzyk): Jobs krzyczy z wyciągniętym palcem.",
                 'Lektor EN: "Your rival is the hardest person to talk to, because he\'s the only one who might be right."'),
                ("zap_2", "PP", "stat", 0.9, "0,0 s migawka z holu (next_hol): Gates sam na kanapie, wskazówki zegara biegną.", ""),
                ("zap_3", "PO", "naj", 1.4, "0,0 s migawka z Bostonu (bos_twarz): wielka twarz Gatesa nad malutkim Jobsem.", ""),
                ("zap_4", "Z", "szarp", 0.9, "0,0 s migawka z kulis (pie_butelka): zimna butelka wody ląduje w dłoni Gatesa.", ""),
                ("zap_5", "PP", "naj", 1.5, "0,0 s migawka z ogrodu (k_drzwi): otwarte drzwi kuchni świecą w półmroku.", ""),
            ]),
        ]),
        ("Kurtyna", "Dwa domy (noc)", [
            ("Kurtyna startu", [
                ("kurtyna", "TYT", "stat", 4.4,
                 "0,0 s kurtyna rozsuwa się na dwa wzgórza nocą: z lewej ciepły dom Jobsa, z prawej chłodny dom Gatesa, między nimi czerwona nitka z papierowymi kubkami; 0,6 s nad nitką zjeżdża tytuł WHY STEVE JOBS AND BILL GATES COULDN'T TALK; 1,6 s na „proving” nitka napina się i drga.",
                 'Lektor EN: "Steve Jobs and Bill Gates spent thirty years proving it."'),
            ]),
        ]),
        ("Awantura i telefon", "Apple 1983 → dwa domy → telewizory → sypialnia 2011", [
            ("Krzyk i spokój", [
                ("hak_krzyk", "PP", "szarp", None,
                 "0,0 s sala zespołu Maca (listopad 1983): na ścianie piracka flaga, pod ścianą rząd ludzi Apple; od pierwszej klatki Jobs idzie na Gatesa; 0,9 s zawieszka APPLE, 1983; na „scream” Jobs krzyczy z wyciągniętym palcem, kamera drga, papiery lecą ze stołu; na „robbed” ludzie pod ścianą kulą się.",
                 'Lektor EN: "Ten people at Apple watch Steve Jobs scream that Bill Gates robbed him."'),
                ("hak_zdanie", "Z", "naj", None,
                 "0,0 s ciąg: Gates kołysze się w przód i w tył, spokojny, z rękami przy sobie; na „shout” ostatnia kartka opada mu na głowę i zsuwa się; na „calm” unosi palec i zaczyna mówić, a jego dymek jest jeszcze pusty; na „quote” Jobs zastyga z otwartymi ustami.",
                 'Lektor EN: "But Gates doesn\'t shout back. He answers with one calm sentence people still quote."'),
            ]),
            ("Dzwonili do siebie", [
                ("hak_nigdy", "PO", "pan", None,
                 "0,0 s dwa domy na wzgórzach nocą, w oknach światło; od pierwszej klatki czerwona nitka zwisa luźno; na „never” oba okna gasną; na „truth” nitka napina się, a okna zapalają się znowu: w każdym sylwetka z kubkiem przy uchu; na „calling” po nitce biegnie drganie z lewej na prawą i z powrotem.",
                 'Lektor EN: "You\'d think they never spoke again. But the truth is stranger: they kept calling."'),
                ("hak_obelgi", "D", "naj", None,
                 "0,0 s ściana telewizorów w sklepie; od pierwszej klatki ekrany zapalają się jeden po drugim; na „insulted” na dwóch największych Jobs i Gates mówią na zmianę i między ekranami lecą papierowe strzałki; na „court” na środkowym ekranie młotek sędziego uderza i wszystkie odbiorniki podskakują.",
                 'Lektor EN: "So for decades they insulted each other in public, while their companies fought in court."'),
            ]),
            ("List i pytanie", [
                ("hak_list", "Z", "naj", None,
                 "0,0 s sypialnia nocą (2011), poważnie: lampka przy łóżku, obok kubek z czerwoną nitką; od pierwszej klatki kamera zjeżdża z okna na stolik; na „letter” światło lampki podnosi się na kopertę; na „Gates” koperta obraca się w świetle i widać podpis FROM BILL.",
                 'Lektor EN: "But when Jobs was dying, a letter beside his bed was from Bill Gates."'),
                ("hak_pytanie", "PP", "odj", None,
                 "0,0 s dwa domy z bliska: Jobs w oknie z lewej, Gates w oknie z prawej, każdy z kubkiem przy uchu; na „hard” obaj biorą oddech i otwierają usta; na „talk” obaj milkną i patrzą w kubki; nitka powoli opada i zwisa między nimi.",
                 'Lektor EN: "So why was it so hard for these two to simply talk?"'),
            ]),
        ]),
    ]),
    (1, "We Don't Need You", "1977–1983: Apple potrzebuje programów Gatesa. Zaloty, randka w ciemno na Hawajach i zdrada o nazwie Windows.", [
        ("Poprawka od Gatesa", "Warsztat Apple, 1977", [
            ("Komputer, który nie znał ułamków", [
                ("bas_fix", "PP", "naj", None,
                 "0,0 s warsztat Apple (1977): beżowy komputer na stole, żarówka, deski; zawieszka CALIFORNIA, 1977; od pierwszej klatki Jobs wstukuje działanie; na „basic” na ekranie pojawia się 5 / 2 =; na „decimals” ekran odpowiada 2 i komputer z dumą wydaje dzwonek; Jobs wali czołem w blat.",
                 'Lektor EN: "It starts with Apple\'s first big hit, a computer so basic it couldn\'t do decimals."'),
                ("bas_kupno", "D", "naj", None,
                 "0,0 s ciąg: drzwi się uchylają i wjeżdża paczka z napisem THE FIX, FROM: MICROSOFT; na „Microsoft” Jobs otwiera paczkę i wyjmuje taśmę; na „older” na paczce zjeżdżają dwie metki SINCE 1975 i SINCE 1976, większa jest Microsoftu; na ekranie 2 zmienia się w 2.5.",
                 'Lektor EN: "So Apple bought the fix from Microsoft, a tiny company one year older than Apple."'),
            ]),
        ]),
        ("Zaloty", "Seattle z zewnątrz → gabinet Gatesa, 1981", [
            ("Droga lampa", [
                ("sea_lot", "PO", "pan", None,
                 "0,0 s deszczowe przedmieście Seattle (1981): niski biurowiec wśród świerków, mokry parking; zawieszka SEATTLE, 1981; od pierwszej klatki Jobs idzie w deszczu z torbą na ramieniu; na „Macintosh” torba świeci od środka; na „lamp” wyjmuje komputer i świeci nim sobie pod nogi jak latarką.",
                 'Lektor EN: "But now Jobs was building the Macintosh, and a computer without programs is just an expensive lamp."'),
                ("sea_pokaz", "PP", "naj", None,
                 "0,0 s gabinet Gatesa (morska zieleń, stosy pudełek po pizzy); od pierwszej klatki Jobs wchodzi z torbą; na „charm” ściąga z komputera płachtę jak magik i sypie się konfetti; na „weird” Gates kołysze się na krześle i odsuwa razem z krzesłem o krok.",
                 'Lektor EN: "So he flew to Seattle to charm Gates, who later called it a weird seduction visit."'),
                ("sea_potrzeba", "Z", "naj", None,
                 "0,0 s ciąg, zbliżenie: Jobs pochyla się nad biurkiem; na „pitch” podsuwa Gatesowi czerwony kubek na nitce; na „don't” zabiera mu go sprzed nosa; na „might” podsuwa znowu dwoma palcami; Gates sięga i nie wie, czy wolno.",
                 'Lektor EN: "But his sales pitch, Gates remembered, was: I don\'t need you, but I might let you be involved."'),
                ("sea_ludzie", "PŚ", "odj", None,
                 "0,0 s ciąg: na „yes” Gates łapie kubek i nitka się napina; na „people” za jego plecami jeden po drugim wyskakują zza biurek ludzie Microsoftu, każdy z małym komputerem; na „Jobs” Jobs ogląda się: za nim stoi jeden człowiek i macha.",
                 'Lektor EN: "Yet Gates said yes, and soon he had more people working on the Mac than Jobs did."'),
            ]),
        ]),
        ("Randka i zdrada", "Hawaje 1983 → pracownia Apple → pokaz Windows → sala Apple", [
            ("Randka w ciemno", [
                ("haw_randka", "PO", "pan", None,
                 "0,0 s scena na plaży na Hawajach (październik 1983), palmy, zachód słońca, lampiony; zawieszka HAWAII, 1983; od pierwszej klatki trzech kawalerów kręci się na stołkach, Jobs prowadzi z mikrofonem; na „dating” zapala się napis DATING GAME; na „Gates” reflektor łapie Gatesa, który poprawia włosy; na „date” zza kotary wyjeżdża komputer z różą.",
                 'Lektor EN: "So in Hawaii, Jobs staged a dating game, and Gates competed for a date with the Mac."'),
                ("pyt_pytania", "PŚ", "naj", None,
                 "0,0 s pracownia Apple nocą: inżynier przy otwartym komputerze, obok kubek na nitce; od pierwszej klatki z kubka wyskakują kartki ze znakiem zapytania; na „nervous” inżynier zatyka kubek dłonią; na „inside” z komputera wysuwa się peryskop z okularami Gatesa.",
                 'Lektor EN: "But one Apple engineer grew nervous: Microsoft kept asking how the Mac worked inside."'),
            ]),
            ("Windows", [
                ("win_pokaz", "PP", "szarp", None,
                 "0,0 s sala pokazowa (listopad 1983): czarna kotara, reflektory, fotoreporterzy; od pierwszej klatki Gates ciągnie linę; na „months” kartka kalendarza spada; na „unveiled” kotara opada i odsłania wielkie okno złożone z małych okien; na „Windows” okiennice otwierają się z trzaskiem i błyskają flesze.",
                 'Lektor EN: "And two months before the Mac went on sale, Microsoft unveiled its own version: Windows."'),
                ("wez_krzyk", "Z", "szarp", None,
                 "0,0 s sala zespołu Maca: Jobs ściska gazetę; na „exploded” zgniata ją i łapie kubek; na „down” krzyczy w kubek, a nitka napina się jak struna; na „immediately” drganie pędzi po nitce za kadr i słychać daleki brzdęk; Jobs dyszy.",
                 'Lektor EN: "So Jobs exploded: get Gates down here, immediately!"'),
            ]),
        ]),
    ]),
    (2, "The Rich Neighbor", "Awantura z haka, tym razem do końca: dwaj włamywacze, bogaty sąsiad Xerox i komputer, który przestał się sprzedawać.", [
        ("Awantura", "Sala zespołu Maca, 1983", [
            ("Sam przeciw dziesięciu", [
                ("sas_sam", "PO", "naj", None,
                 "0,0 s sala zespołu Maca, piracka flaga; od pierwszej klatki drzwi się otwierają i Gates wchodzi sam; na „alone” ludzie Apple rozstępują się w szpaler; na „ten” wszyscy odwracają głowy za nim; na „destroyed” ktoś w szpalerze wyciąga pudełko popcornu.",
                 'Lektor EN: "Gates could have sent lawyers. But he walked in alone, past ten people hoping to see him destroyed."'),
                ("sas_zdanie", "Z", "naj", None,
                 "0,0 s ciąg: Gates i Jobs twarzą w twarz, nitka z kubkami na stole między nimi; na „calm” Gates kładzie dłoń na stole; na „neighbor” dymek z haka wypełnia się obrazkiem willi; na „Xerox” na willi zapala się napis XEROX.",
                 'Lektor EN: "And here, the story goes, came the calm sentence: we both had this rich neighbor named Xerox."'),
            ]),
        ]),
        ("Bogaty sąsiad", "Ulica Xeroksa nocą → laboratorium Xeroksa 1979", [
            ("Dwaj włamywacze", [
                ("sas_telewizor", "PO", "pan", None,
                 "0,0 s nocna ulica, willa XEROX z wieżyczką, księżyc; od pierwszej klatki Gates w masce włamywacza skrada się z łomem; na „broke” wskakuje do okna i zapala latarkę; na „TV” latarka świeci na jasny prostokąt na tapecie, gdzie stał telewizor; na „taken” zza rogu wychodzi na palcach Jobs w masce, z telewizorem na plecach; obaj zastygają.",
                 'Lektor EN: "But when I broke in to steal the TV, I found out you\'d already taken it."'),
                ("par_bilet", "PŚ", "naj", None,
                 "0,0 s laboratorium Xeroksa (1979): pomarańczowe pufy, komputer z pionowym ekranem; zawieszka XEROX LAB, 1979; od pierwszej klatki Jobs biegnie do ekranu; na „opened” badacz unosi szlaban; na „shares” Jobs kładzie na szalce wagi plik akcji APPLE i szlaban idzie do góry.",
                 'Lektor EN: "It stung, because Xerox really had opened its lab to Jobs, in exchange for Apple shares."'),
                ("par_mysz", "D", "naj", None,
                 "0,0 s ciąg, zbliżenie ekranu: na „windows” otwierają się okna, na „icons” wskakują małe obrazki, na „mouse” badacz przesuwa mysz, strzałka na ekranie jedzie za nią, a Jobs podskakuje z radości; na „selling” badacz wzrusza ramionami i nakrywa komputer pokrowcem.",
                 'Lektor EN: "Inside were windows, icons and a mouse, which Xerox had built but wasn\'t selling."'),
                ("par_pol", "PŚ", "odj", None,
                 "0,0 s ciąg: Jobs wychodzi z laboratorium z rysunkiem okna; na „half” rysunek rozdziera się na pół; na „ticket” Jobs pokazuje bilet PAID; na „rebuilt” zza niego wchodzą inżynierowie Apple i sklejają okno od nowa, równe i większe.",
                 'Lektor EN: "But it was only half true: Apple had paid for its ticket, and its engineers rebuilt almost everything."'),
            ]),
        ]),
        ("Nikt nie ustępuje", "Sala zespołu Maca → premiera Maca 1984", [
            ("Remis i spadek", [
                ("sas_remis", "PP", "szarp", None,
                 "0,0 s sala zespołu Maca: Jobs i Gates ciągną tę samą czerwoną nitkę, każdy w swoją stronę; na „innocent” obaj mają na głowach maski włamywaczy zsunięte na czoło; na „Windows” Gates przytula okno; na „Mac” Jobs przytula komputer; nitka trzeszczy, ale nie pęka.",
                 'Lektor EN: "So nobody in that room was innocent, and nobody backed down. Gates kept Windows. Jobs launched the Mac."'),
                ("mac_spadek", "PO", "odj", None,
                 "0,0 s scena premiery (1984): Mac w reflektorze, stos pudełek rośnie do góry; na „hot” z pudełek strzela para i klienci zabierają je jedno po drugim; na „collapsed” wykres za sceną łamie się i zsuwa, klienci odchodzą, a nowe pudełka zasypują scenę; na „blame” spod stosu wystaje palec wskazujący na wszystkich.",
                 'Lektor EN: "But after a hot start, Mac sales collapsed, and somebody had to take the blame."'),
            ]),
        ]),
    ]),
    (3, "Siberia", "1985–1989: zarząd odbiera Jobsowi Maca, pusty budynek, odejście. Bez niego Apple podpisuje Gatesowi zgodę. Czy Gates ukradł?", [
        ("Głosowanie", "Sala zarządu Apple, 1985", [
            ("Jobs kontra Sculley", [
                ("syb_winny", "PP", "naj", None,
                 "0,0 s sala zarządu Apple (wiosna 1985): długi stół, burgund i orzech; zawieszka APPLE, 1985; od pierwszej klatki Jobs krąży za plecami siedzących; na „Sculley” zjeżdża podpis JOHN SCULLEY; na „hired” Jobs klepie go po ramieniu; na „throw” chwyta fotel Sculleya i próbuje wypchnąć go za drzwi razem z nim, a fotel ani drgnie.",
                 'Lektor EN: "Jobs blamed John Sculley, the boss he had hired himself, and plotted to throw him out."'),
                ("syb_glosowanie", "Z", "szarp", None,
                 "0,0 s ciąg, głosowanie: na „board” członkowie zarządu jeden po drugim podnoszą kartki SCULLEY; na „chose” cały rząd kartek wskazuje na Sculleya; na „took” Mac zjeżdża po stole od Jobsa do Sculleya; Jobs wyciąga za nim rękę i zostaje z niczym.",
                 'Lektor EN: "But the board chose Sculley, and took the Macintosh away from Jobs."'),
            ]),
        ]),
        ("W kącie", "Pusty budynek („Siberia”) z zewnątrz → w środku", [
            ("Siberia", [
                ("syb_budynek", "PO", "odj", None,
                 "0,0 s poważnie, bez gagów: niski pusty budynek po drugiej stronie ulicy, szary świt, rząd ciemnych okien, daleko świecące biurowce Apple; od pierwszej klatki Jobs idzie przez ulicę z kartonem; na „empty” zapala się jedno okno w rogu; na „Siberia” w tym oknie staje mała sylwetka, a na szybie osiada szron.",
                 'Lektor EN: "They moved him to a nearly empty building across the street. He called it Siberia."'),
                ("syb_telefon", "PŚ", "naj", None,
                 "0,0 s poważnie: wielki pusty pokój, jedno biurko w samym kącie, czerwony kubek na nitce zwisa ze ściany i milczy; od pierwszej klatki światło z okna przesuwa się po podłodze; na „calls” Jobs podnosi kubek, słucha i odkłada; na „home” wstaje i bierze płaszcz; na „depressed” gasi lampę i zostaje sam cień.",
                 'Lektor EN: "There he had one or two calls a day, and after a few hours he went home, deeply depressed."'),
                ("syb_odejscie", "PP", "odj", None,
                 "0,0 s poważnie: ta sama ulica we wrześniu, żółte liście; od pierwszej klatki Jobs wychodzi z budynku z kartonem w prawo; na „walked” mija tabliczkę APPLE COMPUTER; na „founded” przystaje, ogląda się raz i idzie dalej; za nim drzwi się domykają, a liście zasypują ślad.",
                 'Lektor EN: "So in September 1985, Steve Jobs walked out of the company he had founded."'),
            ]),
        ]),
        ("Podpis", "Sala zarządu Apple bez Jobsa, listopad 1985", [
            ("Groźba i papier", [
                ("pod_grozba", "Z", "naj", None,
                 "0,0 s ta sama sala, fotel Jobsa pusty; zawieszka NOVEMBER 1985; od pierwszej klatki czerwony kubek na stole podskakuje i Sculley podnosi go do ucha; na „threat” z kubka wysuwa się mała papierowa głowa Gatesa; na „sue” Sculley pokazuje pozew; na „stop” Gates chowa za plecy pudełko z programami do Maca; Sculley blednie.",
                 'Lektor EN: "But with Jobs gone, Gates made a threat: sue me, and I stop making programs for the Mac."'),
                ("pod_podpis", "D", "naj", None,
                 "0,0 s ciąg, detal: na stół zjeżdża papier z rysunkiem okna; na „signed” Sculley podpisuje, pióro skrzypi; na „pieces” z ekranu Maca odklejają się okienka i ikony i wskakują do pudełka WINDOWS; na „week” pudełko zamyka się i odjeżdża taśmą za drzwi.",
                 'Lektor EN: "So Apple signed a paper: Windows could use pieces of the Mac\'s look. That same week, Windows went on sale."'),
            ]),
        ]),
        ("Wyrok", "Sąd w San Francisco 1988–1989 → dwa domy", [
            ("179 ze 189", [
                ("sad_pozew", "PP", "naj", None,
                 "0,0 s sala sądowa: wysoka ława, dwa stosy okienek i ikon; zawieszka COURT, 1989; od pierwszej klatki sędzia liczy na liczydle; na „counted” okienka przeskakują z lewego stosu na prawy; na „189” licznik staje na 189; na „covered” młotek przybija 179 i prawie cały stos zsuwa się na stronę Gatesa.",
                 'Lektor EN: "When Apple finally sued, the judge counted: of 189 disputed pieces, that paper covered 179."'),
                ("sad_kat", "PŚ", "odj", None,
                 "0,0 s ciąg: Gates zdejmuje maskę włamywacza i oddaje ją sędziemu; na „nothing” maska ląduje na biurku; na „signed” adwokat Apple wyciąga podpisany papier i chowa za nim twarz; na „door” kamera pokazuje w głębi uchylone drzwi i pusty fotel z tabliczką S. JOBS.",
                 'Lektor EN: "So, legally, Gates stole nothing. Apple had signed it away, two months after Jobs walked out the door."'),
                ("sad_pytanie", "PO", "pan", None,
                 "0,0 s dwa domy na wzgórzach o zmierzchu; od pierwszej klatki nitka drga od krzyku w obu kubkach; na „stole” między domami przelatuje telewizor na spadochronie i nikt go nie łapie; na „fighting” okna błyskają na zmianę jak ostrzał; na „twenty” nad nitką przelatują kartki kalendarza.",
                 'Lektor EN: "But if nobody stole anything, why did these two keep fighting for almost twenty more years?"'),
            ]),
        ]),
    ]),
    (4, "The Lobby", "1986–1996: o co naprawdę szło, godzina w holu, wygrana Gatesa i dziwny telefon z przeprosinami.", [
        ("Dwie wiary", "Dwa stoły pod jedną lampą", [
            ("Cała maszyna", [
                ("next_dwie", "PŚ", "naj", None,
                 "0,0 s dwa stoły pod jedną lampą, przedzielone czerwoną nitką; od pierwszej klatki Jobs z lewej zamyka czarną kostkę i zawiązuje na niej wstążkę; na „whole” obejmuje ją rękami; na „Gates” z prawej Gates rozdaje dyskietki, które wskakują do rzędu różnych komputerów; na „everyone” cały rząd zapala się naraz.",
                 'Lektor EN: "Because Jobs wanted to build the whole machine himself, and Gates wanted his software inside everyone else\'s."'),
            ]),
        ]),
        ("Hol", "Hol firmy NeXT → piętro → przed budynkiem", [
            ("Godzina czekania", [
                ("next_prosba", "PP", "naj", None,
                 "0,0 s hol firmy NeXT (1986): biel, czerń i szklane schody; zawieszka NeXT, 1986; od pierwszej klatki Jobs ustawia czarną kostkę na cokole; na „cube” odchodzi krok i przesuwa ją o milimetr; na „programs” otwiera klapkę: w środku pusto i wylatuje ćma; na „Gates” zerka na czerwony kubek na ścianie.",
                 'Lektor EN: "So Jobs started NeXT, to build a perfect black cube, and once again he needed Gates\'s programs."'),
                ("next_hol", "PO", "odj", None,
                 "0,0 s ciąg: Gates wchodzi do holu i siada na małej ławce; na „lobby” drzwi na górę zamykają się; od „hour” wskazówki wielkiego zegara biegną w kółko, Gates kołysze się coraz szybciej, a roślina obok niego rośnie do sufitu.",
                 'Lektor EN: "But when Gates came to visit, Jobs left him sitting in the lobby for up to an hour."'),
                ("next_zajety", "Z", "naj", None,
                 "0,0 s piętro nad holem: Jobs kręci się na krześle i podrzuca kłębek czerwonej nitki; na „engineer” zza drzwi zagląda inżynier i pokazuje w dół; na „busy” Jobs podnosi palec: jeszcze chwilę, bierze nożyczki i z uśmiechem przecina nitkę; na dole brzdęk.",
                 'Lektor EN: "And upstairs, one engineer noticed, Jobs wasn\'t even busy."'),
                ("next_odmowa", "PP", "szarp", None,
                 "0,0 s przed budynkiem NeXT, słońce, reporterzy z mikrofonami; od pierwszej klatki Gates wychodzi z zerwaną nitką w dłoni; na „asked” podtykają mu mikrofony; na „answer” Gates nabiera powietrza; na „show” mała kurtynka teatralna spada mu na twarz, zza niej lecą gwiazdki i znaki #!%, a reporterom spadają kapelusze.",
                 'Lektor EN: "So when reporters asked if he\'d write for NeXT, Gates gave an answer we can\'t show you."'),
            ]),
        ]),
        ("Świat wybiera", "Salon Jobsa 1991 → ulica przed sklepem 1995 → hol NeXT po ciemku", [
            ("Stare małżeństwo i kolejka", [
                ("sal_kanapa", "PŚ", "naj", None,
                 "0,0 s salon Jobsa w Palo Alto (1991): prawie pusty, jedna kanapa, lampa i reporter z notesem; zawieszka PALO ALTO, 1991; od pierwszej klatki obaj odsuwają się na dwa końce kanapy; na „bickered” mówią naraz i przeciągają poduszkę; na „couple” poduszka pęka i lecą pióra; obaj obrażeni patrzą w dwie strony.",
                 'Lektor EN: "So when a magazine sat them down together, they bickered like an old married couple."'),
                ("w95_kolejka", "PO", "pan", None,
                 "0,0 s ulica przed sklepem o północy (sierpień 1995): kolejka owija się wokół budynku, balony, reflektor na niebie; zawieszka MIDNIGHT, 1995; od pierwszej klatki kolejka podskakuje; na „midnight” zegar bije dwunastą i drzwi się otwierają; na „Windows” ludzie wybiegają z pudełkami WINDOWS 95 nad głowami.",
                 'Lektor EN: "But the world was picking a side: people lined up at midnight to buy Windows 95."'),
                ("next_koniec", "PŚ", "odj", None,
                 "0,0 s hol NeXT po ciemku: od pierwszej klatki lampy gasną jedna po drugiej; na „company” robotnicy wynoszą cokół, a czarna kostka zostaje na podłodze pod plandeką; na „computers” Jobs siada na niej jak na stołku i podpiera głowę.",
                 'Lektor EN: "And Jobs? His company had given up making computers altogether."'),
            ]),
        ]),
        ("Dziwny telefon", "Studio telewizyjne 1996 → pokój Jobsa i pokój Gatesa", [
            ("Brak gustu i przeprosiny", [
                ("sma_tv", "Z", "naj", None,
                 "0,0 s studio telewizyjne (1996): Jobs w czarnej koszuli w świetle, kamera z czerwoną lampką; na „television” zapala się ON AIR; na „problem” Jobs pochyla się do kamery; na „taste” za jego plecami na ekranie szary komputer Gatesa w krzywym krawacie; reżyser za kamerą łapie się za głowę.",
                 'Lektor EN: "So he got even on national television. Microsoft\'s only problem, he said, was that they had no taste."'),
                ("sma_telefon", "PP", "naj", None,
                 "0,0 s dwa pokoje naraz, noc: z lewej Jobs, z prawej Gates przed telewizorem; na „camera” Jobs wyciąga z szuflady dwa końce przeciętej nitki; na „called” zawiązuje na nich gruby supeł i nitka się napina; na „apologize” kubek Gatesa podskakuje i Gates odbiera zdziwiony.",
                 'Lektor EN: "But off camera he did something strange: he called Gates to apologize."'),
                ("sma_powod", "Z", "naj", None,
                 "0,0 s ciąg: Gates z kubkiem przy uchu uśmiecha się wzruszony; na „saying” uśmiech mu gaśnie; na „public” Jobs po swojej stronie wzrusza ramionami; Gates patrzy na swój krzywy krawat i prostuje go, a krawat przekrzywia się znowu.",
                 'Lektor EN: "Not because it wasn\'t true, of course. Only for saying it in public."'),
                ("sma_numer", "D", "naj", None,
                 "0,0 s ciąg, detal nitki z supłem między pokojami: na „kept” Jobs odkłada kubek do szuflady, a nie do kosza; na „number” szuflada się domyka i wystaje z niej kawałek czerwonej nitki.",
                 'Lektor EN: "Good thing he kept the number."'),
            ]),
        ]),
    ]),
    (5, "The Call", "1997: Apple tonie, Jobs wraca z „Syberii”, dzwoni do Gatesa, a sala wygwizduje człowieka, który ich ratuje.", [
        ("Tonący budynek", "Siedziba Apple 1997 z zewnątrz → biuro Jobsa", [
            ("Powrót", [
                ("app_tonie", "PO", "szarp", None,
                 "0,0 s siedziba Apple (1997) zapada się w trawnik jak statek, okna puszczają bąble; zawieszka APPLE, 1997; od pierwszej klatki pracownicy wylewają wiadrami czerwone cyfry; na „billion” z dachu bucha fontanna banknotów; na „losing” budynek przechyla się i schodzi o piętro niżej.",
                 'Lektor EN: "Because the company that had thrown him out was now losing a billion dollars a year."'),
                ("app_powrot", "PP", "naj", None,
                 "0,0 s ciąg, bliżej wejścia do tonącego budynku: na „NeXT” dźwig opuszcza na dach czarną kostkę i budynek przestaje tonąć; na „home” z kostki wychodzi Jobs z tym samym kartonem co w 1985; na „Siberia” strzepuje śnieg z ramion, a portier wręcza mu klucz.",
                 'Lektor EN: "So Apple bought NeXT, and brought home the man it had sent to Siberia."'),
                ("app_wojna", "PŚ", "naj", None,
                 "0,0 s biuro Jobsa w Apple (1997): puste półki, tablica z planem; od pierwszej klatki adwokaci biegają wokół biurka i ciągną za sobą czerwoną nitkę; na „patents” nitka oplata biurko, lampę i Jobsa; na „weak” Jobs próbuje wstać i wszystko się przewraca.",
                 'Lektor EN: "But Apple was still fighting Microsoft over patents, a war it was too weak to win."'),
            ]),
            ("Telefon", [
                ("app_telefon", "Z", "naj", None,
                 "0,0 s ciąg: Jobs zaplątany w nitkę patrzy na kubek; na „swallowed” przełyka ślinę i widać, jak kula idzie w dół golfu; na „called” ciągnie za jeden koniec i cała plątanina prostuje się w jedną napiętą nitkę; podnosi kubek do ucha.",
                 'Lektor EN: "So Jobs swallowed his pride and called Bill."'),
                ("app_umowa", "PP", "pan", None,
                 "0,0 s dwa pokoje naraz, dzień: z prawej Gates przypina do nitki wór z napisem $150,000,000; na „million” wór zjeżdża po nitce jak kolejka linowa do Jobsa; na „promised” za nim zjeżdża pudełko OFFICE FOR THE MAC; na „making” Jobs łapie oba i siada pod ich ciężarem.",
                 'Lektor EN: "Gates put in $150 million, and promised to keep making Office for the Mac."'),
            ]),
        ]),
        ("Boston", "Scena w Bostonie, sierpień 1997", [
            ("Wielka twarz", [
                ("bos_twarz", "PO", "odj", None,
                 "0,0 s wielka hala w Bostonie (1997), widownia tyłem; zawieszka BOSTON, 1997; od pierwszej klatki Jobs idzie na środek sceny; na „screen” za nim zapala się ogromny ekran; na „ant” twarz Gatesa wypełnia cały kadr, mruga i poprawia okulary, a Jobs pod nią jest wielkości jego zęba.",
                 'Lektor EN: "But on stage in Boston, Gates appeared on a screen so big that Jobs looked like an ant."'),
                ("bos_buczenie", "PP", "szarp", None,
                 "0,0 s ciąg, od strony widowni: na „booed” widownia buczy i macha pięściami, lecą papierowe kubki i jeden pomidor; na „saving” pomidor rozpłaskuje się na wielkim policzku na ekranie; twarz Gatesa patrzy w dół na pomidora.",
                 'Lektor EN: "The crowd booed the man who was saving them."'),
                ("bos_zero", "Z", "naj", None,
                 "0,0 s ciąg: Jobs przy krawędzi sceny podnosi obie dłonie i sala cichnie; na „drop” wyjmuje tabliczkę APPLE WINS = MICROSOFT LOSES; na „lose” łamie ją na pół i kładzie na scenie; wielka twarz za nim kiwa głową.",
                 'Lektor EN: "So Jobs told them to drop one idea: that for Apple to win, Microsoft has to lose."'),
            ]),
        ]),
    ]),
    (6, "Ice Water in Hell", "2006–2007: Apple znowu silne, reklamy, piekło, butelka wody i jedyny spokojny wieczór na jednej scenie.", [
        ("Reklama i piekło", "Białe studio reklamy 2006 → scena konferencji 2007", [
            ("Złośliwości wracają", [
                ("rek_pc", "PP", "naj", None,
                 "0,0 s białe studio reklamy (2006): młody człowiek w bluzie, obok gruby pan w za ciasnym garniturze; od pierwszej klatki pan w garniturze potyka się o kabel; na „strong” młody nawet nie wyjmuje rąk z kieszeni; na „clumsy” pan kicha i odpada mu guzik; na „suit” rozpada się na stos segregatorów i okularów.",
                 'Lektor EN: "The peace lasted until Apple got strong again, and its ads turned the PC into a clumsy man in a bad suit."'),
                ("pie_woda", "PŚ", "naj", None,
                 "0,0 s scena konferencji (2007), dwa czerwone fotele; zawieszka MAY 2007; Jobs mówi do sali; na „like” scena pod nim robi się czerwona i wyrastają papierowe płomienie; na „water” podaje w dół szklankę z lodem; na „hell” z zapadni wysuwają się ręce spoconych ludzi z laptopami i sięgają po nią.",
                 'Lektor EN: "So Jobs told a conference that giving Windows users his software was like handing ice water to someone in hell."'),
            ]),
            ("Przedstawiciel piekła", [
                ("pie_rep", "PŚ", "naj", None,
                 "0,0 s kulisy: kotary, skrzynie, lustro z żarówkami; od pierwszej klatki Gates wchodzi, Jobs stoi przy stoliku z wodą; na „due” na ścianie zapala się lampka NEXT: B. GATES; na „representative” w lustrze Gatesowi wyrastają papierowe rogi z żarówek; technicy odsuwają się pod ścianę.",
                 'Lektor EN: "But Gates was due on that same stage. I guess, he said, I\'m the representative from hell."'),
                ("pie_butelka", "Z", "naj", None,
                 "0,0 s ciąg, zbliżenie: cisza, technicy zakrywają oczy; na „just” Jobs sięga do wiadra z lodem; na „cold” wyjmuje oszronioną butelkę; na „water” wciska ją Gatesowi w dłoń; Gates patrzy na butelkę, na Jobsa i pierwszy raz obaj się śmieją.",
                 'Lektor EN: "And Jobs just handed him a cold bottle of water."'),
            ]),
        ]),
        ("Jeden wieczór", "Scena konferencji 2007", [
            ("Dwa fotele", [
                ("d5_dwoje", "PO", "naj", None,
                 "0,0 s scena konferencji: dwa czerwone fotele, widownia; od pierwszej klatki obaj idą z dwóch stron i siadają; na „second” nad sceną zjeżdżają tabliczki 1991 i 2007; na „threw” widownia ostrożnie opuszcza trzymane nad głową programy i parasole.",
                 'Lektor EN: "So for only the second time ever, they sat down for an interview together, and nobody threw anything."'),
                ("d5_piosenka", "Z", "naj", None,
                 "0,0 s ciąg, zbliżenie na Jobsa: na „friendship” patrzy na Gatesa; na „song” reflektor przygasa do ciepłego; na „road” za fotelami rozwija się papierowa droga: długa za nimi i bardzo krótka przed nimi; Gates patrzy na nią i przestaje się kołysać.",
                 'Lektor EN: "Asked about their friendship, Jobs quoted an old Beatles song, about two people with more road behind them than ahead."'),
            ]),
        ]),
    ]),
    (7, "The Open Door", "2011: furtka, otwarte drzwi kuchni, trzy godziny, dwa przyznania, list i jedyny raz bez kłótni.", [
        ("Ostatnia wizyta", "Ogród Jobsa 2011 → kuchnia", [
            ("Bez holu", [
                ("k_furtka", "PO", "pan", None,
                 "0,0 s poważnie: ogród Jobsa w Palo Alto (maj 2011), jabłonie, późne popołudnie; zawieszka PALO ALTO, 2011; od pierwszej klatki Gates idzie wzdłuż płotu; na „dying” w oknie na górze porusza się firanka; na „Gates” staje przy tylnej furtce; w trawie leży stara czerwona nitka i prowadzi do domu.",
                 'Lektor EN: "Four years later Jobs was dying, and Gates came to see him."'),
                ("k_drzwi", "PP", "naj", None,
                 "0,0 s ciąg: Gates popycha furtkę i idzie za nitką po trawie; na „lobby” przechodzi obok pustej ławki; na „gate” furtka domyka się za nim; na „open” drzwi kuchni stoją otworem i ciepłe światło pada na ścieżkę aż do jego butów.",
                 'Lektor EN: "But this time there was no lobby. He came through the back gate, and the kitchen door was open."'),
                ("k_trzy", "PŚ", "naj", None,
                 "0,0 s kuchnia: drewniany stół, dwa krzesła obok siebie, szczupły Jobs i Gates; od pierwszej klatki para unosi się z czerwonych kubków, teraz z herbatą; na „talked” Gates mówi, Jobs się śmieje; na „hours” światło za oknem przechodzi od popołudnia do zmierzchu.",
                 'Lektor EN: "So they finally just talked, for more than three hours."'),
            ]),
            ("Dwa przyznania", [
                ("k_gates", "Z", "naj", None,
                 "0,0 s ciąg, zbliżenie Gatesa: na „admitted” odstawia kubek; na „whole” podnosi ze stołu małą czarną kostkę ze wstążką (z „next_dwie”) i stawia ją przed Jobsem; na „work” Jobs unosi brwi, zaskoczony.",
                 'Lektor EN: "And Gates admitted it: building the whole machine yourself, Steve\'s way, really could work."'),
                ("k_jobs", "Z", "naj", None,
                 "0,0 s ciąg, zbliżenie Jobsa: na „back” wyjmuje z szuflady starą dyskietkę; na „model” kładzie ją obok kostki; na „worked” wsuwa dyskietkę w kostkę i kostka pierwszy raz się zapala; obaj patrzą na światło.",
                 'Lektor EN: "But Jobs gave it right back: your model, he said, worked too."'),
                ("k_odp", "PO", "odj", None,
                 "0,0 s dom nocą z ogrodu, przez otwarte drzwi widać dwie sylwetki przy stole; od pierwszej klatki kamera powoli odjeżdża; na „hard” luźna nitka leży w trawie; na „only” dwa domy na wzgórzach z haka stają za ogrodem jak wspomnienie; na „wrong” światło w obu oknach gaśnie i zostaje jedno, w kuchni.",
                 'Lektor EN: "That\'s why it was so hard. Each was the only man alive who could prove the other wrong."'),
            ]),
        ]),
        ("List", "Dwa mikrofony → biurko Gatesa → sypialnia Jobsa 2011", [
            ("Ale…", [
                ("k_ale", "PŚ", "szarp", None,
                 "0,0 s dwa pokoje naraz, każdy z biografem i dyktafonem; na „later” obaj oglądają się przez ramię; na „quietly” pochylają się do dyktafonu; na „added” nad każdym na nitce zjeżdża mała tabliczka BUT…; tabliczki zderzają się na środku.",
                 'Lektor EN: "Of course, each of them later quietly added a \'but\'."'),
                ("k_list", "Z", "naj", None,
                 "0,0 s poważnie: biurko Gatesa nocą, lampa; od pierwszej klatki pióro idzie po papierze; na „proud” Gates przerywa i patrzy na zdjęcie dwóch chłopaków z 1983; na „kids” składa kartkę, wkłada do koperty i dociska dłonią.",
                 'Lektor EN: "So Gates put the rest in a letter: Jobs should be proud of his work, and of his kids."'),
                ("k_koniec", "Z", "naj", None,
                 "0,0 s poważnie: ta sama sypialnia co w haku; koperta FROM BILL przy lampce, obok czerwony kubek; od pierwszej klatki kamera powoli podjeżdża; na „bed” dłoń Jobsa leży na liście i widać jego twarz; na „argued” światło lampki ciepleje; nitka od kubka leży zwinięta; ostre cięcie do czerni.",
                 'Lektor EN: "Jobs kept it beside his bed. And for once, there\'s no record that he argued."'),
            ]),
        ]),
    ]),
]

CIAGLOSC_UJEC = {
    "zap_1": ("skok: początek filmu", "migawka z awantury", "krzyk urwany w pół"),
    "zap_2": ("skok: krzyk → cisza holu", "Gates sam na ławce", "zegar w biegu"),
    "zap_3": ("skok: mały człowiek na ławce → ten sam człowiek ogromny na ekranie", "ekran w Bostonie", "twarz wypełnia kadr"),
    "zap_4": ("skok: twarz → dłoń z butelką", "butelka w dłoni", "obaj patrzą na wodę"),
    "zap_5": ("skok: chłód butelki → ciepłe światło drzwi", "otwarte drzwi kuchni", "światło na ścieżce"),
    "kurtyna": ("skok: światło z drzwi → kurtyna i dwa domy nocą", "kurtyna zasunięta", "nitka drga między domami"),
    "hak_krzyk": ("skok: drganie nitki → krzyk, który ją poruszył", "Jobs idzie na Gatesa", "Jobs z wyciągniętym palcem, kartki w powietrzu"),
    "hak_zdanie": ("ciąg", "ta sama sala, kartki jeszcze lecą", "Gates z uniesionym palcem i pustym dymkiem"),
    "hak_nigdy": ("skok: pusty dymek → cisza między dwoma domami", "luźna nitka", "drganie biegnie po nitce"),
    "hak_obelgi": ("skok: drganie nitki → telewizory", "ciemne ekrany", "młotek na środkowym ekranie"),
    "hak_list": ("skok: stuk młotka → cisza sypialni", "okno i stolik", "koperta FROM BILL w świetle"),
    "hak_pytanie": ("skok: kubek przy łóżku → kubki przy uszach", "obaj w oknach", "nitka zwisa"),
    "bas_fix": ("skok: cisza telefonu → dzwonek pierwszego komputera (1977)", "Jobs stuka w klawisze", "ekran: 5 / 2 = 2"),
    "bas_kupno": ("ciąg", "ten sam stół, Jobs podnosi głowę z blatu", "ekran: 2.5, paczka z dwiema metkami"),
    "sea_lot": ("skok: paczka z Microsoftu → droga pod jego drzwi (1981)", "Jobs w deszczu z torbą", "komputer świeci pod nogi"),
    "sea_pokaz": ("skok: wchodzi w prawo do budynku → wchodzi z lewej do gabinetu", "Jobs z torbą w drzwiach", "Mac bez płachty na biurku, konfetti"),
    "sea_potrzeba": ("ciąg", "ta sama para nad biurkiem", "kubek między nimi"),
    "sea_ludzie": ("ciąg", "Gates sięga po kubek", "tłum Microsoftu kontra jeden człowiek Apple"),
    "haw_randka": ("skok: tłum chętnych → konkurs chętnych na plaży (1983)", "trzech kawalerów na stołkach", "Mac z różą"),
    "pyt_pytania": ("skok: randka → pytania o wnętrze komputera", "inżynier nad otwartym Makiem", "peryskop z okularami"),
    "win_pokaz": ("skok: peryskop → otwarte okna Microsoftu", "Gates z liną przy kotarze", "okiennice otwarte, flesze"),
    "wez_krzyk": ("skok: flesz pokazu → zdjęcie w gazecie w dłoniach Jobsa", "Jobs z gazetą", "napięta nitka drga"),
    "sas_sam": ("skok: drganie nitki dotarło → Gates w drzwiach", "drzwi się otwierają", "szpaler ludzi Apple, popcorn"),
    "sas_zdanie": ("skok: krzyk cichnie, nitka z haka leży już między nimi na stole", "Gates i Jobs przy stole", "dymek z willą XEROX"),
    "sas_telewizor": ("skok: willa z dymka staje się ulicą", "Gates w masce pod willą", "Jobs z telewizorem, obaj zastygają"),
    "par_bilet": ("skok: willa Xeroksa → jego prawdziwe laboratorium (1979)", "Jobs biegnie do ekranu", "szlaban w górze, akcje na szalce"),
    "par_mysz": ("skok: szlaban w górę → to samo biurko z bliska, Jobs już przy ekranie", "ten sam ekran, badacz przy myszy", "komputer pod pokrowcem"),
    "par_pol": ("skok: komputer pod pokrowcem, badacz poszedł, Jobsowi został rysunek", "Jobs z rysunkiem okna", "inżynierowie z większym oknem"),
    "sas_remis": ("skok: sklejone okno → nitka ciągnięta w dwie strony (1983)", "Jobs i Gates ciągną nitkę", "każdy przytula swoje"),
    "mac_spadek": ("skok: Jobs z Makiem w ramionach → Mac w reflektorze", "stos pudełek rośnie", "scena zasypana pudełkami, palec"),
    "syb_winny": ("skok: palec spod pudełek → palec Jobsa na Sculleya (1985)", "Jobs krąży za plecami", "Jobs pcha fotel, który ani drgnie"),
    "syb_glosowanie": ("skok: od kłótni do głosowania przy tym samym stole", "ten sam stół", "Mac po stronie Sculleya, puste ręce Jobsa"),
    "syb_budynek": ("skok: puste ręce → karton w rękach na ulicy", "Jobs z kartonem na ulicy", "jedno okno z sylwetką"),
    "syb_telefon": ("skok: jedyne świecące okno → jego wnętrze", "biurko w kącie", "zgaszona lampa"),
    "syb_odejscie": ("skok: zgaszona lampa → drzwi tego samego budynku (wrzesień)", "Jobs wychodzi z kartonem", "pusta ulica z liśćmi"),
    "pod_grozba": ("skok: pusta ulica → pusty fotel w sali zarządu (listopad)", "kubek dzwoni na stole", "Sculley blednie"),
    "pod_podpis": ("skok: kubek odłożony → na ten sam stół spada papier", "papier na tym samym stole", "pudełko WINDOWS odjeżdża"),
    "sad_pozew": ("skok: pudełko z okienkami → okienka na wadze sądu (1989)", "sędzia liczy", "179 na liczniku"),
    "sad_kat": ("skok: z liczenia na chwilę wyroku, ta sama sala", "ta sama sala, Gates w masce", "pusty fotel S. JOBS"),
    "sad_pytanie": ("skok: pusty fotel → dwa domy, które dalej się kłócą", "nitka drga", "okna błyskają"),
    "next_dwie": ("skok: dwa okna → dwa stoły pod jedną lampą", "Jobs zamyka kostkę", "rząd komputerów świeci"),
    "next_prosba": ("skok: kostka ze wstążką → kostka na cokole (1986)", "Jobs ustawia kostkę", "pusta kostka, ćma"),
    "next_hol": ("skok: prośba na nitce → Gates staje w drzwiach tego samego holu", "ten sam hol, Gates wchodzi", "roślina pod sufitem, zegar"),
    "next_zajety": ("skok: zegar w holu → piętro nad nim w tej samej chwili", "Jobs na krześle", "przecięta nitka"),
    "next_odmowa": ("skok: przecięta nitka w biurze → jej koniec w dłoni Gatesa na ulicy", "Gates w drzwiach", "kurtynka na twarzy"),
    "sal_kanapa": ("skok: reporterzy → jeden reporter i kanapa (1991)", "obaj na końcach kanapy", "pióra w powietrzu"),
    "w95_kolejka": ("skok: pióra → konfetti i balony (1995)", "kolejka podskakuje", "ludzie z pudełkami nad głowami"),
    "next_koniec": ("skok: światła sklepu → gasnące światła NeXT", "lampy gasną", "Jobs na kostce pod plandeką"),
    "sma_tv": ("skok: ciemny hol → ciemne studio i jeden reflektor (1996)", "Jobs przed kamerą", "krzywy krawat na ekranie"),
    "sma_telefon": ("skok: ten sam program na telewizorze Gatesa", "dwa pokoje nocą", "nitka z supłem napięta"),
    "sma_powod": ("ciąg", "Gates z kubkiem przy uchu", "krzywy krawat"),
    "sma_numer": ("skok: rozmowa skończona, kubek wraca do szuflady", "supeł na nitce", "szuflada z wystającą nitką"),
    "app_tonie": ("skok: szuflada z nitką → firma, która będzie jej potrzebować (1997)", "budynek w trawniku", "budynek o piętro niżej"),
    "app_powrot": ("skok: budynek zatonął po dach, dźwig opuszcza kostkę", "wejście tonącego budynku", "Jobs z kluczem"),
    "app_wojna": ("skok: przez drzwi do biura", "adwokaci biegają", "Jobs zaplątany w nitkę"),
    "app_telefon": ("skok: prawnicy wyszli, nitka została na biurku", "Jobs w plątaninie", "prosta napięta nitka, kubek przy uchu"),
    "app_umowa": ("skok: napięta nitka → jej drugi koniec u Gatesa", "Gates z worem", "Jobs pod worem i pudełkiem"),
    "bos_twarz": ("skok: umowa → scena w Bostonie, na której się o niej mówi", "Jobs idzie na środek", "ogromna twarz"),
    "bos_buczenie": ("ciąg", "ta sama twarz nad widownią", "pomidor na policzku"),
    "bos_zero": ("ciąg", "Jobs na brzegu sceny", "złamana tabliczka"),
    "rek_pc": ("skok: biała scena → białe studio reklamy (2006)", "pan w garniturze wchodzi", "stos segregatorów"),
    "pie_woda": ("skok: reklama → scena konferencji (2007)", "Jobs w fotelu", "ręce sięgają po szklankę"),
    "pie_rep": ("skok: scena → kulisy tej samej sceny", "Gates wchodzi", "rogi w lustrze"),
    "pie_butelka": ("ciąg", "ta sama para przy stoliku", "butelka w dłoni, śmiech"),
    "d5_dwoje": ("skok: z kulis na scenę, z tą samą butelką", "obaj idą do foteli", "spokojna widownia"),
    "d5_piosenka": ("ciąg", "Jobs i Gates w fotelach", "krótka droga przed nimi"),
    "k_furtka": ("skok: krótka droga → jej koniec przy furtce (2011)", "Gates idzie wzdłuż płotu", "Gates przy furtce"),
    "k_drzwi": ("ciąg", "Gates popycha furtkę", "światło z drzwi u jego stóp"),
    "k_trzy": ("skok: przez otwarte drzwi do środka", "dwa kubki z parą", "zmierzch za oknem"),
    "k_gates": ("ciąg", "ten sam stół", "kostka przed Jobsem"),
    "k_jobs": ("ciąg", "kostka na stole", "kostka świeci"),
    "k_odp": ("skok: światło kostki → światło kuchni widziane z ogrodu", "dom nocą", "jedno okno"),
    "k_ale": ("skok: jedno okno → znowu dwa pokoje", "obaj z dyktafonami", "tabliczki BUT… zderzają się"),
    "k_list": ("skok: pokój Gatesa → jego biurko nocą", "pióro na papierze", "zaklejona koperta"),
    "k_koniec": ("skok: ta sama koperta przy łóżku Jobsa", "koperta przy lampce", "dłoń na liście, czerń"),
}
PRZEMIANY = {"sad_kat": [("gates89_maska", "gates95")],  # zdejmuje maskę
             "sas_remis": [("jobs83", "jobs83_czolo"), ("gates81", "gates81_czolo")],  # maski lądują na czołach („innocent”)
             "syb_telefon": [("jobs83", "jobs83_plaszcz")]}  # wkłada płaszcz
WEJSCIA_W_UJECIU = {"hak_nigdy": ("jobs83", "gates81"),  # okna zapalają się: sylwetki widać dopiero w świetle
                    "pod_grozba": ("mały Gates",),  # wysuwa się z kubka i chowa z powrotem
                    "rek_pc": ("pan_pc",),  # rozsypuje się w stos papierów
                    "syb_budynek": ("jobs83",),  # wchodzi przez drzwi, dalej idzie za ścianą
                    "w95_kolejka": tuple(f"kupujący {i}" for i in range(5)),  # wybiegają zza ściany przez drzwi sklepu
                    "app_powrot": ("jobs97",)}  # wychodzi z wnętrza kostki
WEJSCIA_NA_CIECIU = {}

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


def slowo_w_kwestii(slowo, dzwiek):
    """Chwila (s od początku kwestii) i czy słowo w niej jest: z nagrania albo z tempa."""
    ws = [_norm(x) for x in slowa_kwestii(kwestia(dzwiek))]
    cel = [_norm(x) for x in slowa_kwestii(slowo)]
    i = next((k for k, x in enumerate(ws) if cel and x.startswith(cel[0])), None)
    if i is None:
        return None
    real = slowa_nagrania(dzwiek)
    return real[i] if real and len(real) == len(ws) else i / TEMPO_EN


def opis_z_chwilami(klucz, opis, dzwiek):
    """W rozpisce chwile stoją na słowach („na „signed” …”); sekundę dopisuje się z nagrania, żeby opis nigdy się nie rozjechał."""
    start, _dl = okno_kwestii(dzwiek, klucz in HAK)

    def pod(m):
        c = slowo_w_kwestii(m.group(1), dzwiek)
        return m.group(0) if c is None else f"{start + c:.1f}".replace(".", ",") + f" s na „{m.group(1)}”"
    return re.sub(r"\bna „([^”]+)”", pod, opis) if kwestia(dzwiek) else opis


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
                        min_sec = round(start + mowa + 0.65, 1)  # po kwestii co najmniej 0,65 s obrazu: następna wchodzi 0,3 s przed cięciem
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
                        out.append((n, k, klucz, kadr, ruch, sec, opis_z_chwilami(klucz, opis, dzwiek), dzwiek))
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
        for sl_ in re.findall(r"(?<!s )\bna „([^”]+)”", r[6]) if kwestia(r[7]) else ():
            uw.append(f"{r[2]}: opis stawia zdarzenie na słowie „{sl_}”, którego nie ma w kwestii")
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
    print(f"Jobs–Gates rozpiska: {len(rows)} ujęć, {int(total // 60)}:{total % 60:04.1f}, śr. {total / len(rows):.2f} s, Z+D {zd:.1f}%, uwagi rytmu: {len(uw)}")
    for u in uw:
        print("  UWAGA:", u)
    sys.exit(1 if uw else 0)
