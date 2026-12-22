"""Rozpiska filmu „The Repairman Who Saved Nintendo” (Paper Theatre, EN) — jedyne źródło ujęć.

Powstała ze szkicu D zatwierdzonego przez reżysera 21.12.2026 (szkice/d): te same kwestie, kolejność i łączniki. Od tej chwili
zmiany historii idą: scenariusz i Story Bible (ksiega.py) → księga świata → ten plik → rysunek. Szkice zostają jako archiwum.

Opis ujęcia ma kotwice zamiast wpisanych na sztywno sekund:
  [0]             od pierwszej klatki
  [słowa kwestii] chwila, w której lektor zaczyna te słowa (liczona z tempa, a po nagraniu z czasów słów)
  [+0,1]          tyle sekund po ostatnim słowie
  [=1,1]          stała chwila (zapowiedź, bez kwestii)
`ujecia()` zwraca opis z sekundami („2,1 s na „said no” …”), a `chwile(klucz)` same liczby do rysowania. Kotwica, której nie ma
w kwestii, zatrzymuje budowanie, więc opis nie rozjedzie się z lektorem po zmianie tekstu.

  python3 docs/filmy/nintendo/ujecia/dane.py                — długość i kontrola rytmu
  python3 docs/filmy/nintendo/ujecia/kontrola_rozpiski.py   — wszystkie kontrole rozpiski naraz
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
JEZYK = "en"  # film tylko po angielsku
LEKTOR = REPO / "output/nintendo/lektor_en"  # puste, dopóki reżyser nie da znaku do nagrania
TEMPO_EN = 2.64  # słowa na sekundę (pomiar lektora kanału), dopóki nie ma nagrań

# Oddech = o ile głos wchodzi po cięciu; ujemny to J-cut (Retencja → Głos).
ODDECH_DOM = -0.30
ODDECH_HAK = -0.20
ODDECH = {"zap_3": 0.20, "reka_dyplom": 0.30, "dlug_laser": 0.30, "usa_test": 0.30, "sl_slawa": 0.30}  # start filmu i aktów 2–5
PAUZA_PO = {"ujecie": 0.75, "beat": 0.75, "scena": 0.85, "akt": 1.20}
HAK_PAUZA = 0.65
PAUZA_PUENTA = 1.0
PAUZA_CISZA = 1.4

RETENCJA = {
    "idea": {"zdanie": "Firmy nie ratuje plan prezesa, tylko człowiek, na którego nikt nie liczył.",
             "proby": ["reka_drzwi", "reka_zaklad", "d_drzwi", "gb_szary"],  # chwile, w których prezes albo Yokoi może się wycofać
             "dowod": "mu_koniec",
             "otwarcie": "zap_3",
             "en": "The boss's plan doesn't save a company — the person nobody was counting on does."},
    "makro": ('d_pytanie', 'd_drzwi', "How did Nintendo's fate end up in a repairman's hands?"),
    "petle": [
        ("b_magazyn", "usa_bilans", "Will anyone empty the warehouse?"),
        ("gang_bankrut", "reka_milion", "Will the card factory go broke?"),
        ("plan_zasiew", "reka_milion", "How does a bored repairman rescue a factory?"),
        ("reka_wezwanie", "reka_rozkaz", "Will Yokoi be fired for the toy?"),
        ("d_regal", "d_trzeci", "What will fill the other two places on the shelf?"),
        ("auto_pasazer", "auto_gra", "Will the boss, stuck in the back seat, listen to him?"),
        ("d_zebranie", "d_miliony", "Is the sales team right that it will never sell?"),
        ("auto_morze", "d_magazyn", "What went wrong with those machines on the way?"),
        ("usa_zaklad", "usa_budzi", "Will the son-in-law's bet ever pay off?"),
        ("reka_koniec", "dlug_suma", "What will the president's new plan cost?"),
        ("dlug_suma", "auto_splata", "How will they ever pay the debt back?"),
        ("art_rym", "yo_odejscie", "What becomes of the man who keeps saving them?"),
        ("art_popeye", "usa_budzi", "Can they save the game without Popeye?"),
        ("d_licznik", "usa_kolejka", "Will anyone play the thing they are building?"),
        ("gb_czesci", "gb_sto", "Can cheap grey parts beat colour?"),
        ("yo_stol", "mu_koniec", "What did Yokoi leave behind?"),
    ],
    "obietnica": "auto_grypa",
    "lacznik": {},  # uzupełniane niżej z ALE i DLATEGO
    "stawka": {
        "b_magazyn", "b_rodzina", "usa_telefon", "d_niesie", "d_pytanie", "gang_bankrut", "d_mala", "plan_taxi", "plan_ryz",
        "plan_upadek", "reka_wezwanie", "reka_drzwi", "reka_zaklad", "d_regal", "reka_koniec", "dlug_kredyt", "dlug_ropa",
        "dlug_suma", "dlug_lata", "auto_pasazer", "d_zebranie", "d_zaufanie", "auto_dwa", "auto_morze", "usa_zaklad",
        "usa_rejs", "d_magazyn", "art_szkice", "d_drzwi", "art_rym", "art_popeye", "d_licznik", "kz_kieszen", "gb_szary",
        "vb_klapa", "yo_odejscie", "yo_droga", "yo_stol"},
    "puenta": {
        "reka_milion", "d_regal", "dlug_suma", "d_miliony", "auto_splata", "auto_dwa", "d_drzwi", "usa_bilans", "d_trzeci",
        "kz_krzyz", "gb_sto", "mu_koniec"},
    "cisza": {
        "d_pytanie", "plan_upadek", "yo_droga"},
    "kurtyny": {"plan_zasiew", "reka_koniec", "auto_morze", "usa_bilans", "d_trzeci"},  # końce aktów; w tym filmie bez kurtyn z tytułem
}
ALE = [
    "art_malarz", "d_niesie", "gang_bankrut", "plan_zasiew", "reka_dyplom", "reka_wezwanie", "reka_rozkaz", "reka_milion",
    "reka_koniec", "dlug_ropa", "auto_grypa", "d_zebranie", "d_miliony", "auto_morze", "usa_rejs", "art_szkice",
    "art_popeye", "d_licznik", "kz_kieszen", "gb_sto", "vb_klapa", "yo_droga", "mu_koniec"]
DLATEGO = [
    "b_rodzina", "usa_telefon", "d_pytanie", "d_start", "d_klej", "d_mala", "plan_taxi", "plan_ryz", "plan_upadek",
    "reka_warsztat", "reka_chwyt", "reka_drzwi", "reka_zaklad", "reka_nazwa", "reka_dzieci", "reka_awans", "reka_milosc",
    "d_regal", "dlug_laser", "dlug_kredyt", "dlug_suma", "dlug_lata", "auto_yokoi", "auto_pasazer", "auto_pociag",
    "auto_pomysl", "auto_sharp", "d_natychmiast", "auto_gra", "d_zaufanie", "auto_splata", "auto_dwa", "usa_test",
    "usa_zaklad", "d_magazyn", "d_wybor", "d_moneta", "d_drzwi", "art_rym", "art_goryl", "art_guzik", "art_kod",
    "usa_srubki", "usa_mario", "usa_budzi", "usa_kolejka", "usa_bilans", "d_trzeci", "sl_slawa", "kz_krzyz", "gb_czesci",
    "gb_motto", "gb_szary", "yo_odejscie", "yo_stol", "mu_fabryka", "mu_monety"]
RETENCJA["lacznik"] = {**{k: "ale" for k in ALE}, **{k: "dlatego" for k in DLATEGO}}

PAUZA_UJ = {**{k: PAUZA_PUENTA for k in RETENCJA["puenta"]}, **{k: PAUZA_CISZA for k in RETENCJA["cisza"]}}
WYDLUZ = {"reka_dyplom": -0.3, "art_rym": 0.3}  # poprawki ręczne w sekundach (tu: trzy sąsiednie ujęcia wychodziły równe)

HAK = {
    "b_magazyn", "b_rodzina", "usa_telefon", "art_malarz", "d_niesie", "d_pytanie"}
AKCJA = {
    "b_magazyn", "b_rodzina", "art_malarz", "d_niesie", "d_start", "d_klej", "gang_bankrut", "d_mala", "plan_taxi",
    "plan_ryz", "reka_warsztat", "reka_chwyt", "reka_wezwanie", "reka_drzwi", "reka_rozkaz", "reka_nazwa", "reka_milion",
    "reka_dzieci", "dlug_laser", "dlug_kredyt", "dlug_ropa", "dlug_suma", "auto_grypa", "auto_yokoi", "auto_pomysl",
    "auto_sharp", "d_zebranie", "d_natychmiast", "auto_gra", "d_miliony", "auto_splata", "auto_morze", "usa_rejs",
    "d_moneta", "art_szkice", "d_drzwi", "art_popeye", "art_goryl", "art_guzik", "usa_srubki", "usa_budzi", "usa_kolejka",
    "sl_slawa", "kz_kieszen", "kz_krzyz", "gb_szary", "gb_sto", "vb_klapa", "mu_fabryka", "mu_monety"}
GAG = {
    "b_rodzina", "usa_telefon", "art_malarz", "d_niesie", "d_klej", "d_mala", "plan_taxi", "plan_ryz", "reka_dyplom",
    "reka_chwyt", "reka_drzwi", "reka_rozkaz", "reka_nazwa", "reka_milion", "reka_dzieci", "reka_awans", "reka_milosc",
    "d_regal", "reka_koniec", "dlug_kredyt", "auto_grypa", "auto_yokoi", "auto_pasazer", "auto_pociag", "d_zebranie",
    "d_natychmiast", "auto_gra", "d_miliony", "d_zaufanie", "usa_zaklad", "usa_rejs", "d_wybor", "d_moneta", "art_szkice",
    "art_popeye", "art_goryl", "art_guzik", "d_licznik", "usa_mario", "usa_kolejka", "d_trzeci", "sl_slawa", "kz_kieszen",
    "gb_motto", "gb_sto", "mu_monety"}
POWAGA = {  # bez gagów, bez akcentów muzycznych
    "plan_upadek", "yo_odejscie", "yo_droga", "yo_stol"}

MUZYKA = [  # (pierwsze ujęcie bloku, temat); jeden temat najwyżej ok. 90 s (Retencja → Głos)
    ("zap_3", "zapowiedz"), ("b_magazyn", "magazyn"), ("d_start", "fabryka"), ("plan_upadek", "powaga"), ("plan_zasiew", "warsztat"),
    ("reka_zaklad", "gwiazdka"), ("reka_koniec", "plan"), ("dlug_ropa", "dlug"), ("auto_grypa", "podroz"), ("d_zebranie", "kieszen"),
    ("auto_morze", "ocean"), ("d_wybor", "pracownia"), ("art_kod", "przerobka"), ("usa_budzi", "pobudka"), ("sl_slawa", "warsztat"),
    ("gb_szary", "kieszen"), ("vb_klapa", "powaga"), ("mu_fabryka", "muzeum"),
]

SLOWNIE = {"1997": "nineteen ninety-seven"}  # liczby i skróty tak, jak czyta je lektor; reszta kwestii ma liczby słowami

# (akt, tytuł, opis, [(scena, [(beat, [(klucz, kadr, ruch, sekundy albo None, opis z kotwicami, dźwięk), ...]), ...]), ...])
AKTY = [
    (0, "Martwy magazyn",
     "Magazyn w Ameryce pełen martwych automatów, zięć prezesa błaga o nową grę, a rysunki początkującego grafika niesie do "
     "prezesa człowiek od naprawiania maszyn.", [
        ("Zapowiedź", [
            ("Cztery skróty", [
                ("zap_3", "PO", "odj", 1.7,
                 "[0] skrót: rzędy automatów kołyszą się na nitkach w ciemnym magazynie i gasną od przodu w głąb; [=1,1] "
                 "ostatni blask znika, uderzenie.",
                 'Lektor EN: "The boss\'s plan doesn\'t save a company — the person nobody was counting on does."'),
                ("zap_1", "PP", "szarp", 1.2,
                 "[0] skrót: garnek z ryżem podskakuje na palniku; [=0,5] pokrywka wystrzela w górę, uderzenie.",
                 ""),
                ("zap_2", "D", "naj", 1.7,
                 "[0] skrót: składane ramię rozwija się z lewej przez cały kadr; [=0,9] łapie czerwoną piłkę w locie, "
                 "uderzenie.",
                 ""),
                ("zap_5", "Z", "naj", 1.4,
                 "[0] skrót: mężczyzna widziany zza pleców (głowa i bark w kadrze) sięga do klamki wielkich drzwi, światło "
                 "spod drzwi pada mu na rękaw; [=0,8] dłoń zatrzymuje się tuż przed klamką, uderzenie i ciemność.",
                 ""),
            ]),
        ]),
        ("Martwe automaty, 1981", [
            ("Nikt ich nie chce", [
                ("b_magazyn", "PO", "odj", None,
                 "[0] zawieszka AMERICA, 1981 zjeżdża na nitkach, a Minoru Arakawa (podpis MINORU ARAKAWA) jest już w pół "
                 "ruchu i szarpie dźwignię światła w dół; [nearly two thousand] lampy zapalają się rząd po rzędzie i "
                 "odsłaniają automaty po horyzont (boki bez napisów, folia jeszcze na nich); [brand-new] Arakawa szarpie "
                 "dźwignię drugi raz, rzędy mrugają; [dead] światło gaśnie z głębi ku nam, ostatni automat gaśnie tuż przy "
                 "jego nosie.",
                 'Lektor EN: "In an American warehouse, nearly two thousand brand-new arcade machines are already dead."'),
                ("b_rodzina", "PP", "naj", None,
                 "[0] nocna ulica przed magazynem: Arakawa dopycha automat (tyłem do nas) na chodnik, kartka FREE kołysze się "
                 "na taśmie; [them] przechodzień wchodzi z lewej i dostawia obok drugi, identyczny; [sink] płyta chodnika "
                 "ugina się pod oboma; [American branch] szyld AMERICAN BRANCH nad drzwiami przekrzywia się i zostaje na "
                 "jednym gwoździu.",
                 'Lektor EN: "Nobody wants them, and they could sink Nintendo\'s whole American branch."'),
            ]),
            ("Telefon do Kioto", [
                ("usa_telefon", "Z", "naj", None,
                 "[0] zbliżenie: Arakawa ze słuchawką przy uchu już się kłania telefonowi stojącemu na skrzyni; [son-in-law] "
                 "kamera mija ramkę ze ślubnym zdjęciem, między młodymi stoi surowy teść; [begs] drugi ukłon, niższy; [new "
                 "game] trzeci ukłon i Arakawa znika pod dolną krawędzią, zostaje napięty kabel biegnący w prawo.",
                 'Lektor EN: "The boss\'s son-in-law begs Kyoto for a new game."'),
                ("art_malarz", "PP", "naj", None,
                 "[0] słuchawka z Ameryki wlatuje z lewej na długim kablu i leci przez całą pracownię; [staff artist] spada na "
                 "deskę kreślarską, a grafik (podpis STAFF ARTIST, bez nazwiska) łapie ją pędzlem w zębach; "
                 "[whose ideas] z kosza obok wysuwają się odrzucone kartki (rewersem do nas); [turned down] kosz pęka i kartki "
                 "zalewają podłogę.",
                 'Lektor EN: "But the job lands on a staff artist whose ideas are usually turned down."'),
            ]),
        ]),
        ("Korytarz prezesa, 1981", [
            ("Konserwator z rysunkami", [
                ("d_niesie", "PP", "jaz", None,
                 "[0] zawieszka KYOTO, 1981; bardzo długi korytarz, mężczyzna w garniturze idzie tyłem do nas z plikiem kartek "
                 "pod pachą, kamera jedzie za nim; [sketches] jedna kartka wysuwa się z pliku, przyciska ją łokciem; "
                 "[president] na końcu korytarza widać drzwi z tabliczką PRESIDENT; [look after machines] z tylnej kieszeni "
                 "wystaje mu oliwiarka i kapie na dywan równym śladem kropek.",
                 'Lektor EN: "And the man carrying his sketches to the president was hired to look after machines."'),
                ("d_pytanie", "Z", "naj", None,
                 "[0] zbliżenie zza jego pleców (tył głowy, bark i ręka w kadrze): sięga do klamki; [fate] światło zza drzwi "
                 "rysuje jasną szparę wzdłuż framugi; [repairman's hands] dłoń ze smugą smaru zatrzymuje się tuż przed klamką; "
                 "[+0,1] szpara gaśnie do jednej kreski, a na nitkach zjeżdża tytuł THE REPAIRMAN WHO SAVED NINTENDO (krój "
                 "własny, bez logo).",
                 'Lektor EN: "So how did Nintendo\'s fate end up in a repairman\'s hands?"'),
            ]),
        ]),
    ]),
    (1, "Człowiek od maszyn",
     "1965: Yokoi pilnuje maszyn do kart, a firma tonie. Prezes próbuje taksówek i ryżu, zostaje sam z przekreślonymi planami, "
     "a piętro niżej konserwator skręca z nudów dwie listewki.", [
        ("Fabryka kart, 1965", [
            ("Yokoi i klej", [
                ("d_start", "PP", "jaz", None,
                 "[0] Gunpei Yokoi w kombinezonie zakręca tą samą oliwiarką nad dźwignią maszyny (od pierwszej klatki widać go od "
                 "pasa w górę), zawieszka KYOTO, 1965; [playing cards] nad halą kołysze się szyld PLAYING CARDS, SINCE 1889 (krój "
                 "własny), karty lecą z maszyn jak taśma; [Gunpei Yokoi] podpis GUNPEI YOKOI · MAINTENANCE; [machines] biegnie do "
                 "następnej maszyny i łapie kartę w locie; [running] przykłada do niej linijkę.",
                 'Lektor EN: "Sixteen years earlier, Nintendo made playing cards, and Gunpei Yokoi kept the machines running."'),
                ("d_klej", "D", "naj", None,
                 "[0] detal kadzi z klejem, nad brzegiem pochylony Yokoi (głowa i bark w kadrze), krzywa łopatka mieli grudki; "
                 "[unglued] karta w jego palcach rozłazi się na dwie; [drew] zza ucha wyjmuje ołówek i jednym ruchem rysuje na "
                 "kartce nowy kształt; [better blade] wkłada nową łopatkę i masa robi się gładka jak lustro; [+0,1] sklejona "
                 "karta trzyma się jak drzwi sejfu, choć Yokoi szarpie ją oburącz.",
                 'Lektor EN: "The cards were coming unglued, so he drew the glue mixer a better blade."'),
            ]),
            ("Księgi się rozklejają", [
                ("gang_bankrut", "D", "naj", None,
                 "[0] blat prezesa z góry: kartki księgi już odklejają się od grzbietu tak samo jak karty; [unglued too] "
                 "grzbiet puszcza i kartki rozsuwają się po blacie; [going broke] z przewróconego kałamarza czerwony atrament "
                 "zalewa stronę po stronie, widać tylko nagłówek BALANCE.",
                 'Lektor EN: "But the accounts were coming unglued too: Nintendo was going broke."'),
            ]),
        ]),
        ("Plany prezesa", [
            ("Mała wielka fabryka", [
                ("d_mala", "PO", "odj", None,
                 "[0] ostre słońce, zawieszka USA, 1956; Hiroshi Yamauchi z walizką i lornetką już maszeruje w stronę szyldu "
                 "WORLD'S BIGGEST; [Hiroshi Yamauchi] podpis HIROSHI YAMAUCHI · PRESIDENT; [biggest] przykłada lornetkę do "
                 "oczu, kamera zaczyna odjazd; [small] cała fabryka mieści się w kadrze, a drzwi sięgają Yamauchiemu do kolan, "
                 "więc opuszcza lornetkę.",
                 'Lektor EN: "Its president, Hiroshi Yamauchi, had toured the world\'s biggest card company and found it disappointingly small."'),
            ]),
            ("Taksówki i ryż", [
                ("plan_taxi", "PO", "jaz", None,
                 "[0] postój w Kioto, zawieszka 1960s; Yamauchi stoi na krawężniku z podniesioną ręką, rząd taksówek rusza "
                 "równo jak w balecie; [ended up] wszystkie naraz hamują; [drivers' union] kierowcy wysiadają i siadają na "
                 "maskach z tabliczkami UNION; Yamauchi dalej stoi z podniesioną ręką.",
                 'Lektor EN: "So he tried taxis, and ended up fighting the drivers\' union."'),
                ("plan_ryz", "PP", "szarp", None,
                 "[0] biała fabryka: garnek z napisem INSTANT RICE podskakuje na palniku, Yamauchi nabiera łyżkę; [instant rice] "
                 "kosztuje przed komisją w kapeluszach; [nobody] przełyka z trudem, komisja odsuwa miski; [seconds] pokrywka "
                 "wylatuje pod okap i spada krzywo na garnek, a ryż oblepia komisję po czubki kapeluszy.",
                 'Lektor EN: "Next he cooked up instant rice, and almost nobody wanted seconds."'),
            ]),
        ]),
        ("Noc w fabryce", [
            ("Prezes gasi lampę", [
                ("plan_upadek", "Z", "naj", None,
                 "[0] scena poważna: noc, jedna lampa; Yamauchi sam za biurkiem odkłada talię na wysoki stos niesprzedanych "
                 "talii (rewersem do nas); [quietly] patrzy na tablicę PLANS, na której wszystkie kartki są przekreślone; "
                 "[bankruptcy] kładzie dłoń na włączniku lampy; [+0,3] powoli ją gasi, zostaje sam zarys sylwetki.",
                 'Lektor EN: "When even the cards stopped selling, he quietly braced himself for bankruptcy."'),
            ]),
            ("Światło piętro niżej", [
                ("plan_zasiew", "D", "naj", None,
                 "[0] kamera zjeżdża z ciemnego gabinetu piętro niżej, a w dole już tli się bursztynowa lampa; [carry those "
                 "sketches] światło wydobywa Yokoia w kombinezonie nad stołem (głowa, bark i dłonie w kadrze); [payroll] na "
                 "ścianie lista PAYROLL z nazwiskiem YOKOI na samym dole; [time to kill] Yokoi skręca śrubką dwie listewki na "
                 "krzyż i rozchyla je jak nożyce.",
                 'Lektor EN: "But the man who\'d carry those sketches was already on the payroll, with time to kill."'),
            ]),
        ]),
    ]),
    (2, "Ratunek pierwszy: składane ramię",
     "Zabawka zrobiona po godzinach trafia do gabinetu, z którego Yokoi spodziewa się wylecieć, a zostaje pierwszym milionowym "
     "hitem firmy. Prezes znów ma plan.", [
        ("Zabawka po godzinach", [
            ("Elektryk bez pracy", [
                ("reka_dyplom", "PP", "naj", None,
                 "[0] dzień, Yokoi siedzi na stołku przed maszyną, głowa opada mu w rytm lecących kart; [hired only] z lewej "
                 "wchodzi urzędnik z teczką NEW LAW; [new law] otwiera ją i wyjmuje pieczątkę; [electrical engineer] "
                 "przystawia Yokoiowi na czole ELECTRICIAN: YES (oczy odsłonięte), wychodzi w prawo, a dyplom zostaje jako "
                 "podkładka pod kubek.",
                 'Lektor EN: "Yokoi suspected he\'d been hired only because a new law demanded an electrical engineer."'),
                ("reka_warsztat", "PŚ", "naj", None,
                 "[0] po godzinach: Yokoi wchodzi z lewej w smugę bursztynowej lampy i ogląda się przez ramię; [machine shop] "
                 "mija tabliczkę MACHINE SHOP i siada przy stole; [built himself] dokłada do konstrukcji kolejną listewkę; "
                 "[toy] konstrukcja rozciąga się harmonijką przez cały stół i wraca.",
                 'Lektor EN: "With almost nothing to do, he slipped into the machine shop and built himself a toy."'),
            ]),
            ("Ramię", [
                ("reka_chwyt", "PO", "jaz", None,
                 "[0] cała hala: Yokoi zza pierwszej maszyny wysuwa ramię nad rzędem maszyn; [snatched] chwyt zaciska się na "
                 "kanapce, którą brygadzista właśnie niesie do ust; [across the room] ramię składa się i kanapka odjeżdża "
                 "przez całą halę; [room] brygadzista gryzie powietrze.",
                 'Lektor EN: "It was a folding arm that snatched things from across the room."'),
                ("reka_wezwanie", "Z", "szarp", None,
                 "[0] zbliżenie: ramię wystrzela jeszcze raz i łapie koniec czyjegoś krawata, Yokoi trzyma rączki; [saw it] "
                 "Yokoi idzie wzrokiem po krawacie w górę: to Yamauchi; [bring that thing] Yamauchi wskazuje palcem ramię, "
                 "potem sufit; [office] Yokoi puszcza, krawat zostaje pomięty w harmonijkę.",
                 'Lektor EN: "But the president saw it, and told him to bring that thing to the office."'),
            ]),
        ]),
        ("Droga po burę", [
            ("Gabinet", [
                ("reka_drzwi", "PO", "naj", None,
                 "[0] długi korytarz w porannym świetle: Yokoi w kombinezonie idzie w głąb z ramieniem pod pachą, drzwi "
                 "PRESIDENT są zwykłej wielkości; [fully expecting] z każdym jego krokiem drzwi rosną; [chewed out] klamka "
                 "jest już nad jego głową, a skrzydła rozchylają się jak szczęka.",
                 'Lektor EN: "Yokoi walked in fully expecting to be chewed out."'),
                ("reka_rozkaz", "PŚ", "naj", None,
                 "[0] Yamauchi za biurkiem bez uśmiechu obraca ramię w dłoniach, Yokoi stoi przed biurkiem na baczność; "
                 "[announced] Yamauchi ściska rączki; [sell it] ramię przez cały gabinet zdejmuje z tablicy PLANS przekreśloną "
                 "kartkę RICE; [+0,1] obaj patrzą na pustą pinezkę.",
                 'Lektor EN: "Instead, Yamauchi studied the thing and announced that he wanted to sell it."'),
            ]),
            ("Zakład prezesa", [
                ("reka_zaklad", "D", "naj", None,
                 "[0] wieczór, detal tablicy PLANS: Yamauchi (głowa i bark w kadrze) wrzuca kartkę RICE do kosza; [betting] "
                 "wiesza na pustej pinezce złożone ramię; [Christmas] obok wisi kalendarz DECEMBER, za oknem zaczyna padać "
                 "śnieg; [repairman's toy] cień ramienia rośnie na ścianie wyżej niż cień prezesa.",
                 'Lektor EN: "The man who failed at rice was now betting Christmas on a repairman\'s toy."'),
            ]),
        ]),
        ("Gwiazdka 1966", [
            ("Imię dla zabawki", [
                ("reka_nazwa", "PP", "pan", None,
                 "[0] na stole warsztatu stojak z trzema kolorowymi piłkami, Yokoi już wyciąga ku nim ramię; [balls to grab] "
                 "łapie pierwszą, druga ucieka ze stołu; [heroic name] ramię goni ją przez cały warsztat; [Ultra Hand] łapie "
                 "ją tuż nad podłogą, a z sufitu zjeżdża pudełko z napisem ULTRA HAND (krój własny).",
                 'Lektor EN: "So the arm got some balls to grab and a heroic name: the Ultra Hand."'),
            ]),
            ("Milion", [
                ("reka_milion", "PO", "odj", None,
                 "[0] śnieg, zawieszka DECEMBER 1966; kolejka przed sklepem TOYS, z drzwi wystrzela ramię z dzieckiem na "
                 "końcu; [yet] wystrzelają następne, co sekundę jedno; [first million] licznik na daszku pędzi; [seller] staje "
                 "na 1,000,000, a śnieg z daszku spada sprzedawcy na głowę.",
                 'Lektor EN: "Nobody had planned it, yet it became the company\'s first million-seller."'),
                ("reka_dzieci", "PŚ", "szarp", None,
                 "[0] noc, ciasny kadr: łóżko dziecka i fotel śpiącego ojca; spod kołdry wysuwa się ramię i zdejmuje mu okulary; [playing-card factory] "
                 "zabiera mu gazetę; [arming] kapcia; [children] ojciec maca stopą po podłodze, a spod kołdry wychyla się już "
                 "drugie ramię.",
                 'Lektor EN: "So a quiet playing-card factory was now arming children."'),
            ]),
        ]),
        ("Wynalazca", [
            ("Nowa praca", [
                ("reka_awans", "PP", "odj", None,
                 "[0] Yokoi ściąga z ramion kombinezon, pod spodem koszula i krawat; [machines] odwiesza go na dźwignię "
                 "maszyny; [new job] wychodzi w prawo; [inventing] ramię wraca samo z prawej i zabiera z haka oliwiarkę na "
                 "pamiątkę.",
                 'Lektor EN: "So Yokoi never went back to the machines, because his new job was inventing."'),
                ("reka_milosc", "D", "naj", None,
                 "[0] pracownia, 1969, bez kalkulatorów: para (głowy i barki w kadrze) trzyma się za ręce i ściska dwie kulki "
                 "miernika, wskazówka LOVE już drży; [meter] wskazówka stoi w połowie; [measured love] Yokoi za ich plecami schyla"
                 " się, przykłada dłoń do ust i trzy razy dmucha w druty na mierniku; [their hands] wskazówka wali w koniec skali "
                 "i para czerwieni się równo.",
                 'Lektor EN: "He even sold couples a meter that measured love through their hands."'),
            ]),
            ("Regał na trzy ratunki", [
                ("d_regal", "PŚ", "naj", None,
                 "[0] gabinet w dzień: Yamauchi stawia złożone ramię w pierwszym z trzech wgłębień regału; [one rescue] nad "
                 "pierwszym zapala się lampka; [warehouse] w trzecim na chwilę widać cień malutkiego automatu; [third] ramię "
                 "samo wysuwa się i puka w drugie i trzecie wgłębienie.",
                 'Lektor EN: "So that\'s one rescue, and the warehouse is going to need the third."'),
                ("reka_koniec", "Z", "naj", None,
                 "[0] zbliżenie: Yamauchi rozwija nową tablicę, dwa razy większą, papier idzie w górę przez cały kadr; "
                 "[dangerous feeling] unosi brew; [he had] pinezki błyszczą mu w palcach jak naboje; [plan again] wbija "
                 "pierwszą pod nagłówkiem NEW PLAN.",
                 'Lektor EN: "But success gave the president a dangerous feeling: he had a plan again."'),
            ]),
        ]),
    ]),
    (3, "Ratunek drugi: dług i chory szofer",
     "Laserowe strzelnice kończą się długiem na siedem miliardów jenów. Ratuje przypadek: szofer choruje, Yokoi wiezie prezesa "
     "i opowiada mu o kieszonkowej grze.", [
        ("Strzelnice, 1973", [
            ("Nowy plan", [
                ("dlug_laser", "PO", "naj", None,
                 "[0] zawieszka 1973, kręgielnia: kula toczy się z lewej po torze, Yamauchi w płaszczu stoi z boku ze zwojem NEW "
                 "PLAN; [bowling alleys] kręgle zjeżdżają pod podłogę, zanim kula do nich dojedzie; [laser] z sufitu na nitkach "
                 "opuszczają się gliniane rzutki; [ranges] dwie strzelby na światło wysuwają się od dołu i strzelają: trzy rzutki "
                 "pękają w konfetti, jedna po drugiej.",
                 'Lektor EN: "He would turn old bowling alleys into laser shooting ranges."'),
                ("dlug_kredyt", "PP", "pan", None,
                 "[0] ta sama hala: Yokoi podaje przez ladę świetlną strzelbę gościowi w garniturze; [orders] z góry sypią się "
                 "kartki ORDER; [borrowed] kasjer za ladą zamiast biletów stempluje LOAN; [keep up] LOAN, LOAN, LOAN, aż "
                 "stempel zaczyna dymić.",
                 'Lektor EN: "Yokoi built the guns, orders poured in, and Nintendo borrowed heavily to keep up."'),
            ]),
            ("Kryzys naftowy", [
                ("dlug_ropa", "PO", "odj", None,
                 "[0] świt, zawieszka OIL CRISIS, 1973; pracownik stacji wiesza kartkę NO GAS, za nim kolejka aut bez końca; "
                 "[hit] z węża dystrybutora spada jedna kropla; [orders were cancelled] wiatr wnosi z lewej telegramy "
                 "CANCELLED; [one after another] oklejają szyby kolejnych aut.",
                 'Lektor EN: "But the oil crisis hit, and the orders were cancelled one after another."'),
            ]),
        ]),
        ("Dług", [
            ("Sześć lat z kotwicą", [
                ("dlug_suma", "D", "naj", None,
                 "[0] księga długów spada z góry na blat prezesa i podskakuje; [five billion yen] otwiera się na "
                 "¥5,000,000,000, zera wychodzą poza stronę; [one desk] blat pęka pod jej ciężarem, w szczelinie widać drugą "
                 "księgę.",
                 'Lektor EN: "That left five billion yen of debt on one desk."'),
                ("dlug_lata", "PŚ", "stat", None,
                 "[0] Yamauchi idzie przez gabinet w prawo, a za nim na linie jedzie księga jak kotwica; [six years] kartki "
                 "kalendarza od 1974 do 1980 spadają jedna po drugiej; [growing] z każdą księga robi się grubsza; [seven "
                 "billion] na grzbiecie przeskakuje ¥7,000,000,000; [or more] za jego plecami ramię na regale puka w puste "
                 "trzecie miejsce, gdzie na chwilę świeci malutki automat.",
                 'Lektor EN: "And for six years it kept on growing, to seven billion or more."'),
            ]),
        ]),
        ("Chory szofer", [
            ("Zastępstwo", [
                ("auto_grypa", "PP", "szarp", None,
                 "[0] podjazd przed firmą w słońcu, szofer przy limuzynie już nabiera powietrza; [the day] kicha tak, że "
                 "czapka ląduje na masce; [chauffeur] osuwa się na zderzak z termometrem w ustach; [called in sick] Yamauchi z "
                 "teczką patrzy na zegarek, potem na stojącego obok Yokoia.",
                 'Lektor EN: "The way out appeared the day the president\'s chauffeur called in sick."'),
                ("auto_yokoi", "PŚ", "naj", None,
                 "[0] czapka szofera spada na głowę Yokoia za kierownicą i zsuwa mu się na oczy; [drive] podnosi daszek palcem "
                 "i rusza; [the boss] Yamauchi z tyłu wciska się w fotel; [across town] za szybą ulica i latarnie uciekają w "
                 "lewo.",
                 'Lektor EN: "So Yokoi himself had to drive the boss across town."'),
                ("auto_pasazer", "Z", "naj", None,
                 "[0] zbliżenie lusterka: oczy Yokoia zerkają do tyłu, w głębi Yamauchi trzyma teczkę na kolanach; [walk out] "
                 "Yamauchi ostrożnie próbuje klamki, zamek klika; [started talking] Yokoi unosi palec i zaczyna mówić, a "
                 "Yamauchi powoli puszcza klamkę.",
                 'Lektor EN: "For once the boss couldn\'t walk out, so Yokoi started talking."'),
            ]),
            ("Pomysł z pociągu", [
                ("auto_pociag", "PP", "naj", None,
                 "[0] przedział pociągu o zachodzie, smugi światła jadą po siedzeniach; [businessman] urzędnik naprzeciwko "
                 "opuszcza gazetę o centymetr; [playing] z powagą wciska klawisze; [pocket calculator] na szybie odbija się "
                 "kalkulator i jego uśmiech, a Yokoi zerka zza oparcia.",
                 'Lektor EN: "On a train he had seen a bored businessman playing with a pocket calculator."'),
                ("auto_pomysl", "D", "naj", None,
                 "[0] stół pracowni z góry, nad nim pochylony Yokoi (głowa i bark w kadrze) podważa śrubokrętem klawisz "
                 "kalkulatora; [a game] klawisze z cyframi odskakują, zostają dwa; [hide] Yokoi zamyka płytkę w dłoniach; [his "
                 "hands] spomiędzy palców bije światło.",
                 'Lektor EN: "Why not sell that man a game he could hide in his hands?"'),
            ]),
        ]),
        ("Tego nikt nie kupi", [
            ("Dwaj prezesi", [
                ("auto_sharp", "PŚ", "pan", None,
                 "[0] sala spotkania, długi stół z białym obrusem: winietki przesuwają się na nitkach jak w grze; [president] "
                 "winietka PRESIDENT, NINTENDO zatrzymuje się i Yamauchi siada; [head of Sharp] obok dosuwa się PRESIDENT, "
                 "SHARP i siada drugi prezes; [calculator maker] Yamauchi wyjmuje z kieszeni kalkulator i kładzie go między "
                 "nimi.",
                 'Lektor EN: "At that very meeting, the president sat next to the head of Sharp, the calculator maker."'),
            ]),
            ("Sprzeciw", [
                ("d_zebranie", "PO", "pan", None,
                 "[0] zebranie w firmie: stół bez obrusa, zimne światło; pudełeczko jedzie na nitce wzdłuż blatu, pierwszy "
                 "handlowiec odsuwa je jednym palcem; [sales and marketing] mija tabliczki SALES i MARKETING, każdy odsuwa je dalej; [never] ponad "
                 "połowa rąk unosi kartki NO; [sell] pudełeczko spada z końca stołu prosto w dłonie Yokoia.",
                 'Lektor EN: "But over half of sales and marketing said a thing like that would never sell."'),
                ("d_natychmiast", "Z", "naj", None,
                 "[0] zbliżenie: Yamauchi za biurkiem podnosi stempel, za szybą drzwi tłoczy się dział sprzedaży z teczkami; "
                 "[right away] uderza: DO IT NOW; [nobody argued] jego brew unosi się o milimetr; [with Yamauchi] za szybą "
                 "cały dział odwraca się na pięcie.",
                 'Lektor EN: "Luckily, Yamauchi had already said do it right away, and nobody argued with Yamauchi."'),
            ]),
        ]),
        ("Game & Watch, 1980", [
            ("Dziesiątki milionów", [
                ("auto_gra", "PP", "jaz", None,
                 "[0] ten sam przedział, zawieszka 1980; kamera jedzie wzdłuż rzędu rozłożonych gazet; [Game and Watch] "
                 "pierwsza gazeta opada: urzędnik gra na płaskiej kieszonkowej gierce (własny projekt, ekranem od nas), podpis "
                 "GAME & WATCH; [something to hide] opadają następne, gra cały wagon garniturów; [newspapers] konduktor kasuje "
                 "bilet bez patrzenia, bo też gra.",
                 'Lektor EN: "So one sick day became the Game and Watch, and businessmen had something to hide behind newspapers."'),
                ("d_miliony", "PO", "odj", None,
                 "[0] ta sama ulica co przy ramieniu, teraz lato: Yokoi stawia przed sklepem TOYS jeden kartonik z napisem "
                 "100,000; [hundred thousand] poprawia go, żeby stał równo; [tens of millions] ulica zapełnia się po dachy "
                 "ludźmi z nosami w dłoniach; [millions] tłum unosi kartonik nad głowami, a Yokoi biegnie za nim.",
                 'Lektor EN: "Yokoi would\'ve been happy with a hundred thousand, but it sold tens of millions."'),
            ]),
            ("Otwarte drzwi", [
                ("d_zaufanie", "PP", "jaz", None,
                 "[0] ten sam korytarz, 1980: Yokoi w garniturze idzie w głąb wzdłuż kolejki dyrektorów z teczkami, kamera jedzie "
                 "za nim; [door stood open] drzwi prezesa uchylają się same, zanim zapuka; [for Yokoi] dyrektorzy odprowadzają go "
                 "wzrokiem; [dark warehouse] smuga światła zza drzwi biegnie po podłodze ku nam, ściany i dyrektorzy gasną, a na "
                 "jej końcu przez cały pierwszy plan stoi rząd martwych automatów.",
                 'Lektor EN: "So the president\'s door stood open for Yokoi, and that dark warehouse would soon depend on it."'),
            ]),
        ]),
        ("Dwa ratunki", [
            ("Dług spłacony", [
                ("auto_splata", "D", "odj", None,
                 "[0] Yamauchi za biurkiem (głowa i bark w kadrze) unosi stempel nad księgą długów; [gone] uderza: PAID; "
                 "[about a year] jedna kartka kalendarza spada, a księga chudnie do pojedynczej kartki; [Yokoi wrote] na "
                 "brzegu blatu leży otwarta książka z podpisem GUNPEI YOKOI; [billions of yen] pęknięty blat prostuje się i "
                 "stoją na nim paczki banknotów ¥.",
                 'Lektor EN: "The debt was gone in about a year, Yokoi wrote, with billions of yen to spare."'),
                ("auto_dwa", "PŚ", "naj", None,
                 "[0] Yamauchi stawia kieszonkową grę w drugim wgłębieniu regału, obok składanego ramienia; [two rescues] "
                 "zapala się druga lampka; [neither one] kamera mija starą tablicę PLANS z pustymi pinezkami; [plan] Yamauchi "
                 "patrzy na trzecie, puste miejsce i przestaje się uśmiechać.",
                 'Lektor EN: "That made two rescues, and neither one had been anybody\'s plan."'),
            ]),
            ("Automaty na oceanie", [
                ("auto_morze", "PO", "naj", None,
                 "[0] noc na oceanie: frachtowiec wspina się na falę z listew, skrzynie jadą po pokładzie w lewo; [that "
                 "warehouse] z jednej skrzyni odskakuje deska i widać bok automatu; [already] statek przechyla się, skrzynie "
                 "jadą w prawo; [America] na dziobie kołysze się tabliczka TO AMERICA, statek płynie w prawo.",
                 'Lektor EN: "But the machines from that warehouse were already on their way to America."'),
            ]),
        ]),
    ]),
    (4, "Ratunek trzeci: magazyn",
     "Trzy tysiące automatów płyną za długo i nikt ich nie chce. Grafik rysuje nową grę, konserwator zanosi ją prezesowi, a "
     "garstka ludzi przerabia automaty ręcznie.", [
        ("Zakład zięcia", [
            ("Hit na próbę", [
                ("usa_test", "PP", "pan", None,
                 "[0] salon gier, kamera jedzie w prawo: trzej gracze tłoczą się przy automacie stojącym tyłem do nas, blask "
                 "pada im na twarze; [Radar Scope] zawieszka RADAR SCOPE · TEST (krój własny); [hit] moneta za monetą wpada do "
                 "pudełka; [Seattle] pod neonem SEATTLE Minoru Arakawa (podpis przypomina, kto to) liczy je i rozjaśnia się "
                 "jak neon.",
                 'Lektor EN: "The game inside them, Radar Scope, had looked like a hit in test arcades in Seattle."'),
                ("usa_zaklad", "Z", "naj", None,
                 "[0] zbliżenie: Arakawa przy ladzie salonu już podpisuje formularz ORDER; [bet most] dłońmi przesuwa całą "
                 "skarbonkę AMERICAN BRANCH na drugą stronę lady; [three thousand] na formularzu zero po zerze dopisuje się "
                 "samo: 3,000; [machines] uśmiech zostaje, brew zaczyna drgać.",
                 'Lektor EN: "So Yamauchi\'s son-in-law bet most of the American branch\'s money on three thousand machines."'),
            ]),
            ("Cztery miesiące", [
                ("usa_rejs", "PP", "stat", None,
                 "[0] pokład frachtowca, kamera stoi, a statek się kołysze: marynarzowi opartemu o skrzynię rośnie broda; "
                 "[four months] kartki MONTH 1, 2, 3, 4 lecą z wiatrem, a mewa siada na gnieździe na skrzyni; [by then] pękają "
                 "jajka; [players had moved on] pisklęta odlatują, a na horyzoncie gaśnie neon ARCADE.",
                 'Lektor EN: "The voyage from Japan took four months, and by then players had moved on."'),
                ("d_magazyn", "PO", "odj", None,
                 "[0] ten sam magazyn co na początku: Arakawa siedzi na skrzyni, snop jego latarki już wędruje po automatach; "
                 "[nearly two thousand] kamera odjeżdża, rzędy ciągną się po horyzont; [and no] świeci na otwarte drzwi, "
                 "nikogo; [buyers] latarka mruga i gaśnie.",
                 'Lektor EN: "So here\'s that warehouse again, with nearly two thousand machines and no buyers."'),
            ]),
        ]),
        ("Grafik i konserwator", [
            ("Przypadek", [
                ("d_wybor", "PP", "naj", None,
                 "[0] pracownia w Kioto: Shigeru Miyamoto ze słuchawką w dłoni ogląda się przez lewe ramię; [chance] przez prawe, "
                 "za nim nikogo nie ma, a łokieć strąca trzy kartki z wierzchu stosu; [landed] wskazuje palcem na siebie; [Shigeru"
                 " Miyamoto] podpis SHIGERU MIYAMOTO, a cały stos odrzuconych kartek (rewersem do nas) sypie się z deski na "
                 "podłogę.",
                 'Lektor EN: "By pure chance, its rescue had landed on that staff artist, Shigeru Miyamoto."'),
                ("d_moneta", "Z", "naj", None,
                 "[0] salon gier, zawieszka KYOTO, papierowe lampiony i zielone światło: Miyamoto szarpie drążkiem automatu stojącego tyłem do nas; "
                 "[losing player] blask na jego twarzy gaśnie, zaciska zęby; [always reaches] sam sięga do kieszeni, pusta; "
                 "[one more coin] Yokoi (obok, głowa i bark w kadrze) bez słowa podsuwa mu dłoń pełną monet.",
                 'Lektor EN: "So Yokoi explained to him why a losing player always reaches for one more coin."'),
            ]),
            ("Kartki same nie pójdą", [
                ("art_szkice", "D", "naj", None,
                 "[0] deska Miyamoto: kończy kartkę ołówkiem (głowa i bark w kadrze, kartki widać tylko od spodu); [idea after "
                 "idea] odkłada jedną, zaraz następną, stosik rośnie; [drawings] jedna kartka staje na zagiętych rogach i idzie "
                 "brzegiem deski; [walk upstairs] zeskakuje i drepcze przez podłogę do schodów; [themselves] potyka się na "
                 "pierwszym stopniu i spada.",
                 'Lektor EN: "The artist drew idea after idea, but drawings can\'t walk upstairs by themselves."'),
                ("d_drzwi", "PO", "jaz", None,
                 "[0] Yokoi w garniturze, teraz przodem do nas, podnosi kartki spod schodów i rusza korytarzem, w tylnej "
                 "kieszeni ta sama oliwiarka co w prologu; [walked] kamera obraca się i jedzie za nim; [a door] drzwi, które w "
                 "1965 r. rosły, maleją do zwykłych rozmiarów; [knew] dłoń ze smugą smaru zatrzymuje się przed klamką jak w "
                 "prologu; [+0,1] naciska ją bez pukania.",
                 'Lektor EN: "So the repairman picked them up and walked towards a door he knew."'),
            ]),
        ]),
        ("Gabinet prezesa, 1981", [
            ("Cień z zabawką", [
                ("art_rym", "PP", "naj", None,
                 "[0] gabinet, 1981: Yokoi kładzie na biurku odwrócone kartki; [once stood] na ścianie za nim rośnie cień "
                 "człowieka w kombinezonie; [with a toy] cień ma pod pachą składane ramię; [shouted at] cień kuli się, a "
                 "prawdziwy Yokoi stoi prosto.",
                 'Lektor EN: "Yokoi had once stood in that office with a toy, waiting to be shouted at."'),
                ("art_popeye", "D", "szarp", None,
                 "[0] Yamauchi (głowa i bark w kadrze) zamachuje się stemplem nad odwróconą kartką; [approved] uderza: "
                 "APPROVED; [the end] z góry na nitce opuszcza się drugi, większy stempel; [couldn't use] CAN'T USE ląduje na "
                 "pierwszym i zostaje, a Yamauchi cofa dłoń. Marynarza nie widać, na kartce jest tylko ołówkowy dopisek "
                 "POPEYE.",
                 'Lektor EN: "The president approved a Popeye game, but in the end they couldn\'t use Popeye."'),
            ]),
        ]),
        ("Nowa gra", [
            ("Goryl i skok", [
                ("art_goryl", "PŚ", "naj", None,
                 "[0] Miyamoto za deską skreśla coś na kartce (tyłem do nas) i zerka w lusterko; [carpenter] wsuwa ołówek za "
                 "ucho i robi dzielną minę z młotkiem w dłoni; [bully] nadyma policzki; [gorilla] dorysowuje sobie grube brwi "
                 "i bije się w pierś, aż spada lusterko. Postaci z gry nie widać.",
                 'Lektor EN: "So the artist swapped the sailor for a carpenter and the bully for a gorilla."'),
                ("art_guzik", "D", "naj", None,
                 "[0] pulpit automatu: drążek i jeden guzik, Miyamoto (głowa i bark w kadrze) krąży nad nim palcem; [one spare "
                 "button] guzik zapala się na czerwono; [turned] wciska go; [jump] sam podskakuje, a za nim ołówek, kubek i "
                 "cały stół.",
                 'Lektor EN: "The machine had one spare button, so he turned it into a jump."'),
            ]),
            ("Pudełko do Ameryki", [
                ("art_kod", "PO", "pan", None,
                 "[0] noc na oceanie: kamera jedzie wzdłuż pokładu ku dziobowi; [Ikegami] na małym pudełku przywiązanym jak "
                 "skarb etykieta CODE BY IKEGAMI (krój własny); [parts] wieko podskakuje na fali, w środku rząd układów; "
                 "[America] fale z listew rozstępują się i statek płynie w prawo.",
                 'Lektor EN: "An outside firm, Ikegami, wrote the code, and the parts went to America."'),
            ]),
        ]),
        ("Ręczna przeróbka", [
            ("Śrubki", [
                ("usa_srubki", "PP", "jaz", None,
                 "[0] magazyn w świetle lamp roboczych: Arakawa wyjeżdża spod automatu na desce na kółkach z wkrętakiem w "
                 "zębach; [tiny crew] czworo ludzi odkręca tylne klapy; [by hand] śrubki sypią się na stos; [president's own "
                 "daughter] z drugiej strony wyjeżdża Yoko (podpis YOKO ARAKAWA · THE PRESIDENT'S DAUGHTER), mijają się i "
                 "podaje mu śrubkę.",
                 'Lektor EN: "There, a tiny crew opened the machines by hand, the president\'s own daughter included."'),
                ("d_licznik", "PO", "odj", None,
                 "[0] tablica DONE 3, Arakawa ściera trójkę rękawem; [two thousand] pisze 4, pod spodem stoi TO DO: NEARLY "
                 "2,000; [to do] przy ostatniej kresce kreda łamie mu się w palcach; [no proof] kamera odjeżdża i odsłania za nim rzędy czekających "
                 "automatów po horyzont, a Arakawa odwraca się ku nim; [play] stoi ze złamaną kredą w dłoni i przysiada z wrażenia.",
                 'Lektor EN: "But they had nearly two thousand to do, and no proof that anyone would play."'),
            ]),
            ("Pobudka", [
                ("usa_mario", "Z", "naj", None,
                 "[0] Yoko stoi przy drzwiach magazynu i odkręca tabliczkę LANDLORD: MARIO SEGALE; [little hero] przymierza ją "
                 "do kubka, potem do wkrętaka; [landlord] do pustej ramki HERO: ?; [Mario Segale] pasuje, a cała ekipa kiwa "
                 "głowami. Bohatera gry nie widać.",
                 'Lektor EN: "They even named the game\'s little hero after the warehouse landlord, Mario Segale."'),
                ("usa_budzi", "PO", "odj", None,
                 "[0] Arakawa pcha w górę tę samą dźwignię światła co w prologu; [Donkey Kong] zawieszka DONKEY KONG, 1981 "
                 "(krój własny); [dead machines] automaty stojące tyłem zapalają się od pierwszego rzędu; [woke up] fala "
                 "kolorów dochodzi po horyzont, ekipa opuszcza wkrętaki.",
                 'Lektor EN: "They called it Donkey Kong, and the dead machines woke up."'),
            ]),
        ]),
        ("Pusty magazyn", [
            ("Kolejka", [
                ("usa_kolejka", "PO", "jaz", None,
                 "[0] nocna ulica: ciężarówka z automatami odjeżdża w prawo, kamera jedzie wzdłuż kolejki do salonu ARCADE; [tens "
                 "of thousands] kolejka skręca za róg, potem za następny; [of machines] wyprzedza nas druga ciężarówka pełna "
                 "automatów; [American branch] krzywy szyld AMERICAN BRANCH z prologu prostuje się na gwoździach; [safe] początek "
                 "kolejki wchodzi do kadru z drugiej strony.",
                 'Lektor EN: "The game went on to sell tens of thousands of machines, and the American branch was safe."'),
                ("usa_bilans", "Z", "odj", None,
                 "[0] Arakawa jeszcze raz pociąga dźwignię światła, jak w prologu; [filled] zapala się jedna lampa nad gołą "
                 "podłogą: magazyn jest pusty; [a painter] na ścianie widać cień malarza z ołówkiem; [a repairman] obok cień "
                 "człowieka z oliwiarką; [+0,1] Arakawa opuszcza ramiona i oddycha pierwszy raz.",
                 'Lektor EN: "One boss\'s plan filled that warehouse, and a painter and a repairman emptied it."'),
            ]),
            ("Trzecie miejsce na regale", [
                ("d_trzeci", "PŚ", "naj", None,
                 "[0] zwinięty plik kartek (rewersem do nas) wjeżdża w trzecie wgłębienie regału, wsuwa go Yamauchi; [rescues] "
                 "świecą wszystkie trzy lampki: ramię, gra, kartki; [none] zdejmuje ze ściany starą tablicę PLANS; [plans] "
                 "zostaje po niej jaśniejszy prostokąt tapety.",
                 'Lektor EN: "That\'s three rescues, and none of them came from the president\'s plans."'),
            ]),
        ]),
    ]),
    (5, "Czego nikt nie chciał",
     "Yokoi zostawia krzyżak, Game Boya i jedną klapę, odchodzi i ginie w wypadku. W muzeum w dawnej fabryce kart goście dalej "
     "łapią piłki jego składanym ramieniem.", [
        ("Kieszeń i krzyżak", [
            ("Sława należy do innych", [
                ("sl_slawa", "Z", "odj", None,
                 "[0] błyskają flesze przed kinem: Miyamoto z ołówkiem za uchem mruży oczy na czerwonym dywanie; [most famous] "
                 "na nitkach zjeżdża tablica z gwiazdą i napisem GAME MAKER; [world] kamera odjeżdża: na skraju dywanu Yokoi "
                 "trzyma mu płaszcz i też się uśmiecha.",
                 'Lektor EN: "The artist became the most famous game maker in the world."'),
            ]),
            ("Drążek w kieszeni", [
                ("kz_kieszen", "PP", "naj", None,
                 "[0] pracownia, 1982: Yokoi stoi obok stołu i wpycha do kieszeni na biodrze płytkę z wielkim drążkiem; [smaller "
                 "problem] poklepuje kieszeń, drążek odstaje jak klamka; [fit] siada na taborecie; [pocket] podskakuje na siedząco"
                 " i wyjmuje ją z pretensją w oczach.",
                 'Lektor EN: "But the repairman had a smaller problem: a joystick doesn\'t fit into a pocket."'),
                ("kz_krzyz", "D", "naj", None,
                 "[0] Yokoi (głowa i bark w kadrze) opuszcza młotek na drążek; [flattened] drążek chowa się w płytce; [little "
                 "cross] zostaje płaski krzyżak; [most controllers] dokoła zjeżdżają na nitkach pady o wymyślonych kształtach i "
                 "barwach (bez znaków firm); [still have one] na każdym zapala się taki sam krzyżak.",
                 'Lektor EN: "So Yokoi flattened it into a little cross, and most controllers still have one."'),
            ]),
        ]),
        ("Szary wygrywa", [
            ("Stare części", [
                ("gb_czesci", "D", "naj", None,
                 "[0] wysuwa się szuflada OLD PARTS, nad nią Yokoi (głowa i bark w kadrze); [cheap parts] mija dłonią "
                 "błyszczące nowe układy i wybiera zakurzony; [overlooked people] przeciera go rękawem, a w metalu odbija się "
                 "jego własna twarz.",
                 'Lektor EN: "He trusted old, cheap parts the way he trusted overlooked people."'),
                ("gb_motto", "Z", "naj", None,
                 "[0] zbliżenie: Yokoi z namaszczeniem podlewa konewką zwiędłą płytkę drukowaną w doniczce; [lateral thinking] "
                 "przekrzywia głowę; [withered] płytka prostuje się i wyrasta z niej mały szary ekran.",
                 'Lektor EN: "His motto was lateral thinking with withered technology."'),
            ]),
            ("Tęcza bez baterii", [
                ("gb_szary", "PŚ", "naj", None,
                 "[0] hala targowa: na dwa stojaki opuszczają się na nitkach dwa urządzenia tyłem do nas; [Game Boy] zawieszka GAME "
                 "BOY, 1989; [grey] szara poświata pada na twarze gapiów; [rival] z drugiego bije tęcza; [colour] gapie "
                 "odwracają się do tęczy, a przy szarym zostaje sam Yokoi.",
                 'Lektor EN: "So his team\'s Game Boy came out grey, while a rival glowed in colour."'),
                ("gb_sto", "PO", "pan", None,
                 "[0] ten sam wagon co w 1980 r., teraz pod gazetami grają dzieci, babcia i mnich, kamera jedzie w prawo; [grey "
                 "one won] tęczowy rywal na końcu wagonu gaśnie, bo skończyły mu się baterie; [the family] pasażer odkłada go na "
                 "ławkę i przysiada się do sąsiada z szarym; [hundred million] nad drzwiami wagonu licznik przeskakuje na "
                 "100,000,000.",
                 'Lektor EN: "But the grey one won, and the family sold more than a hundred million."'),
            ]),
        ]),
        ("Odejście", [
            ("Czerwone światło", [
                ("vb_klapa", "PP", "szarp", None,
                 "[0] ta sama hala targowa, zawieszka 1995: goście pochylają się do czerwonych gogli na stojakach; [red headset] "
                 "prostują się i odchodzą w prawo jeden po drugim; [Virtual Boy] podpis VIRTUAL BOY nad stoiskiem; [flopped] "
                 "czerwone światło zostaje samo na Yokoiu z siwizną na skroniach.",
                 'Lektor EN: "Still, nobody rescues everything: his red headset, the Virtual Boy, flopped."'),
                ("yo_odejscie", "PO", "odj", None,
                 "[0] scena poważna: ten sam korytarz w zimnym świetle, 1996; Yokoi idzie od drzwi w naszą stronę z jednym "
                 "kartonem; [thirty-one years] mija stare kropki oliwy na dywanie; [flop] drzwi za nim domykają się cicho; "
                 "[why] nie ogląda się i wychodzi z kadru obok kamery.",
                 'Lektor EN: "He left after thirty-one years, and insisted the flop wasn\'t why."'),
            ]),
            ("Droga i stół", [
                ("yo_droga", "PO", "stat", None,
                 "[0] scena poważna, bez ludzi i bez aut: mgła sunie nad pustą jesienną drogą; [October 1997] jeden liść "
                 "odrywa się od gałęzi; [fifty-six] kładzie się na asfalcie; [+0,1] mgła powoli go zakrywa. Muzyka milknie.",
                 'Lektor EN: "He was killed on the road in October 1997, at fifty-six."'),
                ("yo_stol", "D", "naj", None,
                 "[0] scena poważna: pusty stół warsztatu, w świetle jednej lampy opada kurz; [fix machines] światło mija "
                 "starą oliwiarkę; [leave behind] zatrzymuje się na złożonym ramieniu z listewek, jego własnym egzemplarzu; "
                 "[+0,0] lampa powoli przygasa.",
                 'Lektor EN: "He was hired to fix machines, so what exactly did he leave behind?"'),
            ]),
        ]),
        ("Muzeum, 2024", [
            ("Ramię", [
                ("mu_fabryka", "PO", "naj", None,
                 "[0] jasny poranek, zawieszka UJI, KYOTO, 2024; brama dawnej fabryki kart już się rozsuwa; [card factories] "
                 "nad bramą widać wyblakły szyld PLAYING CARDS; [turned into] pod nim zjeżdża nowa tablica MUSEUM; [museum] "
                 "tłum dzieci wbiega w prawo, a strażnik w ostatniej chwili ratuje czapkę.",
                 'Lektor EN: "One of the old card factories has been turned into Nintendo\'s museum."'),
                ("mu_monety", "PP", "pan", None,
                 "[0] sala z długą ladą, piłki już się toczą, kamera jedzie w prawo wzdłuż rzędu dorosłych i dzieci ze "
                 "składanymi ramionami; [coins] żetony wpadają w szczeliny; [rolling balls] ramiona ruszają jedno po drugim; "
                 "[folding arm] elegancki starszy pan goni piłkę po całej sali.",
                 'Lektor EN: "Visitors there spend coins to grab rolling balls with a folding arm."'),
                ("mu_koniec", "Z", "odj", None,
                 "[0] zbliżenie: dziewczynka za ladą (głowa i ramiona w kadrze) wysuwa ramię ku kamerze; [long gone] za nią "
                 "zjeżdża na nitkach pusta tablica PLANS z jedną pinezką i wisi do końca, cała w kadrze; [nobody asked for] chwyt otwiera się tuż przed nami; "
                 "[still reaching] światła rampy gasną jedno po drugim, tablica znika w ciemności; [+0,2] ostatnie gaśnie ramię, wciąż otwarte.",
                 'Lektor EN: "The president\'s plans are long gone, but the toy nobody asked for is still reaching."'),
            ]),
        ]),
    ]),
]

# Jak ujęcie wynika z poprzedniego: ("ciąg" albo "skok: co łączy", co widać na wejściu, co zostaje na wyjściu)
CIAGLOSC_UJEC = {
    "zap_3": ("skok: zimne otwarcie na ruchu; lektor mówi ideę od pierwszej sekundy",
        "ciemny magazyn, rzędy automatów", "ostatni rząd gaśnie"),
    "zap_1": ("skok: rytm uderzeń zapowiedzi, zgaszony automat → czerwona kontrolka garnka",
        "garnek na palniku", "pokrywka leci w górę"),
    "zap_2": ("skok: rytm uderzeń zapowiedzi, pokrywka w locie → czerwona piłka w locie",
        "ramię wjeżdża z lewej", "piłka w chwycie"),
    "zap_5": ("skok: finał zapowiedzi, chwyt ramienia → dłoń, która sięga do klamki",
        "plecy mężczyzny i wielkie drzwi", "dłoń tuż przed klamką, potem ciemność"),
    "b_magazyn": ("skok: ciemność po klamce → światło zapala się, ale w martwym magazynie; zawieszka AMERICA, 1981",
        "Arakawa przy dźwigni światła", "ciemno, ostatni automat przy nosie Arakawy"),
    "b_rodzina": ("skok: automat, przy którym zgasło światło, wyjeżdża z magazynu na chodnik",
        "Arakawa pcha automat przez drzwi", "dwa automaty z kartką FREE, krzywy szyld"),
    "usa_telefon": ("skok: nikt nie wziął automatu z ulicy, więc Arakawa wraca do magazynu i dzwoni",
        "Arakawa ze słuchawką, w pół ukłonu", "sam kabel biegnie w prawo"),
    "art_malarz": ("skok: kierunek przez cięcie — kabel wyszedł w prawo → słuchawka wlatuje z lewej do pracowni w Kioto",
        "słuchawka na kablu, pracownia w porannym świetle", "grafik ze słuchawką, kartki po kostki"),
    "d_niesie": ("skok: kartki z podłogi pracowni są już pod pachą mężczyzny na korytarzu",
        "plecy mężczyzny, kartki pod pachą", "ślad kropek na dywanie, drzwi PRESIDENT w głębi"),
    "d_pytanie": ("ciąg",
        "ten sam mężczyzna doszedł do drzwi", "dłoń zawieszona przed klamką, tytuł na drzwiach"),
    "d_start": ("skok: ta sama dłoń i ta sama oliwiarka szesnaście lat wcześniej, zawieszka KYOTO, 1965",
        "Yokoi z oliwiarką przy maszynie", "Yokoi mierzy kartę linijką"),
    "d_klej": ("ciąg",
        "zmierzona karta trafia nad kadź z klejem w tej samej hali", "gładki klej, karta nie do rozerwania"),
    "gang_bankrut": ("skok: rozklejona karta → rozklejona księga na biurku piętro wyżej",
        "księga z odklejonym grzbietem", "czerwony atrament na całej księdze"),
    "d_mala": ("skok: czerwień atramentu → czerwona cegła, zawieszka USA, 1956; kwestia mówi, że to wcześniej („had toured”)",
        "Yamauchi idzie z walizką w prawo", "Yamauchi większy od fabryki"),
    "plan_taxi": ("skok: rozczarowany mała fabryką Yamauchi szuka innego interesu, zawieszka 1960s",
        "Yamauchi z podniesioną ręką, taksówki ruszają", "kierowcy na maskach z tabliczkami UNION"),
    "plan_ryz": ("skok: opuszczona ręka prezesa → ręka z łyżką, następny pomysł",
        "garnek podskakuje, Yamauchi z łyżką", "komisja cała w ryżu"),
    "plan_upadek": ("skok: biel fabryki ryżu → noc w gabinecie; na tablicy PLANS przekreślone TAXIS i RICE",
        "Yamauchi przy lampie, stos talii", "lampa zgaszona, ciemność"),
    "plan_zasiew": ("skok: ciemność po lampie prezesa → kamera zjeżdża przez strop piętro niżej, do warsztatu",
        "ciemność po lampie prezesa, kamera zjeżdża przez strop", "dwie skręcone listewki w dłoniach Yokoia"),
    "reka_dyplom": ("skok: dlaczego miał tyle czasu — hala w dzień, ten sam Yokoi w kombinezonie",
        "Yokoi drzemie na stołku", "pieczątka na czole, kubek na dyplomie"),
    "reka_warsztat": ("skok: kierunek przez cięcie — z hali w prawo → do warsztatu z lewej; stół i dwie listewki z końca aktu 1",
        "Yokoi wchodzi w światło lampy", "harmonijka z listewek na stole"),
    "reka_chwyt": ("skok: harmonijka rozciągnięta na stole → rozciąga się przez halę",
        "Yokoi z ramieniem za maszyną", "brygadzista bez kanapki"),
    "reka_wezwanie": ("ciąg",
        "ta sama hala, Yokoi z rączkami ramienia", "Yamauchi z pomiętym krawatem, palec w górę"),
    "reka_drzwi": ("skok: palec prezesa wskazał górę → korytarz przed gabinetem, 1965",
        "Yokoi z ramieniem pod pachą na początku korytarza", "maleńki Yokoi w wielkich drzwiach"),
    "reka_rozkaz": ("skok: drzwi jak szczęka → gabinet za nimi",
        "Yamauchi z ramieniem w dłoniach, Yokoi na baczność", "kartka RICE w chwycie, pusta pinezka"),
    "reka_zaklad": ("skok: ten sam dzień, wieczorem; kartka RICE zdjęta z tablicy jest już w dłoni prezesa",
        "ten sam gabinet wieczorem, kartka RICE w dłoni prezesa", "ramię na pinezce, wielki cień na ścianie"),
    "reka_nazwa": ("skok: cień ramienia na ścianie gabinetu → prawdziwe ramię w warsztacie piętro niżej",
        "Yokoi z ramieniem, trzy piłki", "piłka w chwycie, pudełko ULTRA HAND"),
    "reka_milion": ("skok: pudełko ULTRA HAND → witryna pełna takich pudełek, zawieszka DECEMBER 1966",
        "kolejka w śniegu, ramię wystrzela z drzwi", "licznik 1,000,000, sprzedawca w śniegu"),
    "reka_dzieci": ("skok: dziecko z ulicy jest już w domu, ta sama zabawka",
        "ramię wysuwa się spod kołdry", "ojciec bez okularów, gazety i kapcia"),
    "reka_awans": ("skok: z domu z powrotem do hali; zabawka się sprzedała, więc Yokoi ma nową pracę",
        "Yokoi zdejmuje kombinezon w hali", "pusty kombinezon na maszynie, oliwiarka odjeżdża w prawo"),
    "reka_milosc": ("skok: oliwiarka odjechała w prawo → stoi już na półce nowej pracowni Yokoia",
        "para nad miernikiem LOVE", "wskazówka na końcu skali"),
    "d_regal": ("skok: z pracowni do gabinetu; ramię, na którym Yokoi zrobił karierę, dostaje miejsce na regale",
        "Yamauchi z ramieniem przed pustym regałem", "lampka nad pierwszym miejscem, ramię puka w trzecie"),
    "reka_koniec": ("ciąg",
        "ten sam gabinet, Yamauchi odwraca się od regału", "pierwsza pinezka w tablicy NEW PLAN"),
    "dlug_laser": ("skok: pinezka w tablicy NEW PLAN → plan w budowie, zawieszka 1973",
        "kula na torze, Yamauchi ze zwojem", "rzutki na nitkach, czerwone smugi"),
    "dlug_kredyt": ("skok: czerwona smuga przez halę → strzelba na światło nad ladą tej samej hali",
        "lada strzelnicy, Yokoi ze strzelbą na światło", "kasjer z dymiącym stemplem LOAN"),
    "dlug_ropa": ("skok: dym ze stempla → mgła świtu nad stacją benzynową",
        "pracownik wiesza NO GAS", "auta oklejone telegramami CANCELLED"),
    "dlug_suma": ("skok: telegramy lecące z wiatrem → księga spada na blat w gabinecie",
        "księga w powietrzu nad blatem", "pęknięty blat, dwie księgi"),
    "dlug_lata": ("skok: kamera podnosi się znad pękniętego blatu na cały gabinet",
        "ta sama księga, już na linie za prezesem", "gruba księga, błysk w trzecim miejscu regału"),
    "auto_grypa": ("skok: ciemny gabinet → jasny podjazd; pierwszy słoneczny kadr po długu",
        "szofer tuż przed kichnięciem", "czapka na masce, wzrok prezesa na Yokoiu"),
    "auto_yokoi": ("skok: czapka z maski limuzyny → ta sama czapka na głowie Yokoia",
        "Yokoi za kierownicą, czapka na oczach", "limuzyna w ruchu, Yamauchi wciśnięty w fotel"),
    "auto_pasazer": ("ciąg",
        "ta sama limuzyna, lusterko", "Yamauchi słucha, dłoń schodzi z klamki"),
    "auto_pociag": ("skok: to, o czym Yokoi mówi w aucie — za szybą limuzyny robi się szyba pociągu",
        "przedział w smugach zachodu, gazeta", "uśmiech urzędnika w szybie, Yokoi patrzy"),
    "auto_pomysl": ("skok: kalkulator z odbicia w szybie → kalkulator na stole Yokoia",
        "kalkulator pod śrubokrętem", "światło spomiędzy palców Yokoia"),
    "auto_sharp": ("skok: dokąd jechała limuzyna — sala spotkania, biały obrus",
        "winietki suną po stole", "dwaj prezesi, między nimi kalkulator"),
    "d_zebranie": ("skok: biały obrus znika, zostaje goły stół narady w firmie; kalkulator → gotowe pudełeczko",
        "pudełeczko na początku stołu", "pudełeczko w dłoniach Yokoia, las kartek NO"),
    "d_natychmiast": ("skok: sprzedawcy z narady idą ze skargą do prezesa",
        "Yamauchi ze stemplem, tłum za szybą", "plecy działu sprzedaży za szybą"),
    "auto_gra": ("skok: DO IT NOW → gotowa gra w tym samym wagonie, w którym powstał pomysł",
        "rząd gazet w wagonie", "cały wagon gra, konduktor też"),
    "d_miliony": ("skok: z wagonu na ulicę, ta sama gra w rękach przechodniów",
        "Yokoi z kartonikiem 100,000", "kartonik niesiony przez tłum w prawo"),
    "d_zaufanie": ("skok: tłum wyniósł kartonik w prawo → Yokoi wchodzi z lewej w korytarz prezesa",
        "Yokoi mija kolejkę dyrektorów", "smuga światła na martwych automatach"),
    "auto_splata": ("skok: za otwartymi drzwiami — biurko prezesa i ta sama księga długów",
        "stempel nad księgą", "prosty blat, pieniądze zamiast księgi"),
    "auto_dwa": ("skok: kamera podnosi się znad spłaconej księgi na regał w tym samym gabinecie",
        "ten sam gabinet, Yamauchi odchodzi od biurka do regału", "dwie lampki, trzecie miejsce puste"),
    "auto_morze": ("skok: puste trzecie miejsce na regale → automaty w skrzyniach na oceanie, tydzień po tygodniu coraz dalej",
        "frachtowiec na fali, skrzynie na pokładzie", "statek płynie w prawo, TO AMERICA"),
    "usa_test": ("skok: statek płynie w prawo do Ameryki → cofamy się do salonu w Seattle, gdzie zamówiono te automaty",
        "gracze przy automacie", "Arakawa rozpromieniony nad monetami"),
    "usa_zaklad": ("ciąg",
        "ta sama lada, monety z testu, pióro w ruchu", "formularz 3,000, drgająca brew"),
    "usa_rejs": ("skok: zamówione 3,000 → skrzynie na tym samym frachtowcu",
        "marynarz bez brody przy skrzyni", "długa broda, puste gniazdo, zgaszony neon"),
    "d_magazyn": ("skok: skrzynie ze statku stoją już w magazynie z prologu",
        "Arakawa z latarką na skrzyni", "zgaszona latarka, ciemny magazyn"),
    "d_wybor": ("skok: powrót do rozmowy z prologu, tym razem z imieniem; ciemny magazyn → jasna pracownia",
        "Miyamoto ze słuchawką", "Miyamoto wskazuje na siebie, kartki na podłodze"),
    "d_moneta": ("skok: pierwsza lekcja po pracy — z pracowni do salonu gier w Kioto (zawieszka, lampiony i zieleń zamiast neonu)",
        "Miyamoto przy automacie, Yokoi obok", "dłoń Yokoia z monetami, wzrok Miyamoto"),
    "art_szkice": ("skok: po lekcji z monetą Miyamoto rysuje do późna",
        "ołówek w ruchu, kartki rewersem", "kartka leży pod schodami"),
    "d_drzwi": ("skok: kartka spod schodów → Yokoi ją podnosi; ten sam korytarz i te same kropki oliwy co w prologu, tylko widać twarz",
        "Yokoi podnosi kartki", "uchylone drzwi, światło na twarzy Yokoia"),
    "art_rym": ("skok: za drzwiami, które nacisnął — biurko prezesa",
        "Yokoi z kartkami przy biurku", "skulony cień z 1965 r., prosty Yokoi z 1981 r."),
    "art_popeye": ("ciąg",
        "to samo biurko i kartka, stempel w górze", "CAN'T USE na APPROVED"),
    "art_goryl": ("skok: kartka ze stemplem CAN'T USE wraca na deskę Miyamoto",
        "Miyamoto z ołówkiem przed lusterkiem", "Miyamoto z narysowanymi brwiami, lusterko na podłodze"),
    "art_guzik": ("ciąg",
        "ta sama pracownia, pulpit obok deski", "wszystko na stole w powietrzu"),
    "art_kod": ("skok: podskakujący stół → podskakujący na fali pokład, ten sam frachtowiec z jednym pudełkiem",
        "pokład bez skrzyń, światło na dziobie", "pudełko na dziobie, statek płynie w prawo"),
    "usa_srubki": ("skok: pudełko z dziobu stoi już otwarte w magazynie w Ameryce",
        "Arakawa na desce na kółkach", "stos śrubek, Yoko i Arakawa obok siebie"),
    "d_licznik": ("skok: śrubka z dłoni Yoko → kreda w palcach Arakawy przy tablicy",
        "ten sam magazyn, Arakawa przy tablicy", "DONE 4, rzędy po horyzont, złamana kreda"),
    "usa_mario": ("skok: złamana kreda przy DONE → śrubokręt w tabliczce na drzwiach",
        "ten sam magazyn, Yoko przy drzwiach", "tabliczka w ramce HERO"),
    "usa_budzi": ("skok: tabliczka w ramce HERO → dłoń Arakawy na dźwigni światła",
        "ten sam magazyn, Arakawa przy dźwigni", "wszystkie rzędy świecą"),
    "usa_kolejka": ("skok: automaty wyjeżdżają z magazynu na ulicę",
        "ciężarówka rusza w prawo, kolejka", "prosty szyld, kolejka zamknięta w koło"),
    "usa_bilans": ("skok: z ulicy z powrotem do magazynu, z którego wszystko wyjechało",
        "Arakawa przy dźwigni, ciemność", "pusty magazyn, dwa cienie na ścianie"),
    "d_trzeci": ("skok: dwa cienie w Ameryce → trzecie miejsce na regale w Kioto",
        "Yamauchi z plikiem kartek przed regałem", "trzy lampki, jasny ślad po tablicy"),
    "sl_slawa": ("skok: zwinięte kartki na regale → ich autor w fleszach",
        "Miyamoto w błysku fleszy", "Yokoi z płaszczem na skraju kadru"),
    "kz_kieszen": ("skok: Yokoi odwiesił płaszcz sławnego kolegi i wrócił do warsztatu",
        "Yokoi mocuje się z kieszenią", "płytka z drążkiem przed nosem Yokoia"),
    "kz_krzyz": ("ciąg",
        "ta sama płytka z drążkiem na stole", "krzyżak i wianek padów na nitkach"),
    "gb_czesci": ("ciąg",
        "ten sam stół, szuflada pod blatem", "przetarty układ z odbiciem Yokoia"),
    "gb_motto": ("ciąg",
        "przetarty układ siedzi już w płytce w doniczce", "płytka z szarym ekranem"),
    "gb_szary": ("skok: szary ekran z doniczki → gotowe szare urządzenie na stojaku targowym",
        "dwa urządzenia na nitkach", "tłum przy tęczy, Yokoi przy szarym"),
    "gb_sto": ("skok: gapie z targów wsiedli do wagonu",
        "wagon pełen szarych ekraników", "licznik 100,000,000 nad drzwiami"),
    "vb_klapa": ("skok: licznik i tłum → ta sama hala targowa, z której tłum tym razem wychodzi; Yokoi znów zostaje sam",
        "goście przy czerwonych goglach", "Yokoi sam w czerwonym świetle"),
    "yo_odejscie": ("skok: samotny Yokoi z hali → Yokoi z kartonem w korytarzu prezesa, pierwszy raz idzie ku nam",
        "Yokoi z kartonem przy drzwiach", "pusty korytarz, zamknięte drzwi"),
    "yo_droga": ("skok: pusty korytarz → pusta droga; zawieszki nie ma, datę mówi lektor",
        "mgła nad drogą", "liść na asfalcie pod mgłą"),
    "yo_stol": ("skok: mgła nad drogą → kurz w świetle lampy nad jego stołem",
        "pusty stół w zimnym świetle", "złożone ramię w półmroku"),
    "mu_fabryka": ("skok: gasnąca lampa → słońce nad dawną fabryką, zawieszka UJI, KYOTO, 2024",
        "rozsuwająca się brama", "dzieci wbiegają w prawo"),
    "mu_monety": ("skok: kierunek przez cięcie — dzieci wbiegły w prawo → wchodzą z lewej do sali",
        "rząd gości z ramionami przy ladzie", "starszy pan w pogoni za piłką"),
    "mu_koniec": ("ciąg",
        "ta sama lada, dziewczynka z ramieniem", "otwarty chwyt w ciemności; koniec filmu"),
}

PRZEMIANY = {  # zmiana stroju albo wieku tej samej lalki, pokazana w kadrze
    "reka_awans": [("yokoi_kombinezon", "yokoi_koszula")],
}
STROJE = {  # wariant lalki od ujęcia do odwołania; między wariantami jest skok w czasie albo wpis w PRZEMIANY
    "yokoi": [("zap_5", "yokoi_garnitur"), ("d_start", "yokoi_kombinezon"), ("reka_awans", "yokoi_koszula"), ("d_zebranie", "yokoi_garnitur"),
              ("kz_kieszen", "yokoi_koszula"), ("vb_klapa", "yokoi_siwy_czerwien"), ("yo_odejscie", "yokoi_siwy")],
    "yamauchi": [("d_mala", "yamauchi_mlody"), ("dlug_laser", "yamauchi")],
    "miyamoto": [("art_malarz", "miyamoto")],
    "arakawa": [("b_magazyn", "arakawa")],
    "yoko": [("usa_srubki", "yoko")],
}
WEJSCIA_W_UJECIU = {  # kto wchodzi do kadru w trakcie ujęcia
    "b_rodzina": ["przechodzien"], "art_malarz": ["miyamoto"], "reka_dyplom": ["urzednik"], "reka_chwyt": ["brygadzista"],
    "reka_wezwanie": ["yamauchi_mlody"], "auto_sharp": ["yamauchi", "prezes_sharp"], "usa_srubki": ["yoko"], "sl_slawa": ["yokoi_garnitur"],
    "mu_fabryka": ["dziecko 0", "dziecko 1", "dziecko 2", "dziecko 3", "dziecko 4"], "plan_taxi": ["kierowca 0", "kierowca 1", "kierowca 2", "kierowca 3"], "reka_milion": ["dziecko 0", "dziecko 1", "dziecko 2", "dziecko 3"],
}
WEJSCIA_NA_CIECIU = {  # kto jest w kadrze od pierwszej klatki, choć poprzednie ujęcie tej samej sceny go nie pokazało
    "gang_bankrut": [], "auto_pasazer": ["yamauchi"], "usa_mario": ["yoko"], "mu_koniec": ["dziewczynka"],
}

BEZ_NAGRAN = [False]
_NAGRANIA = {}
KOTWICA = re.compile(r"\[([^\]]+)\]")


def temat_muzyki(klucz):
    """Temat muzyki ujęcia według bloków MUZYKA."""
    temat, starty = "", dict(MUZYKA)
    for k in KOLEJNOSC:
        temat = starty.get(k, temat)
        if k == klucz:
            return temat
    raise KeyError(klucz)


def kwestia(dzwiek):
    m = re.search(r'Lektor EN:\s*"([^"]+)"', dzwiek or "")
    return m.group(1) if m else ""


def slowa_kwestii(t):
    for a, b in SLOWNIE.items():
        t = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", b, t)
    return re.findall(r"[a-zA-Z0-9']+", t)


def _surowe():
    for n, _t, _o, sceny in AKTY:
        for si, (_s, beaty) in enumerate(sceny):
            for bi, (_b, shots) in enumerate(beaty):
                for ui, x in enumerate(shots):
                    granica = ("ujecie" if ui < len(shots) - 1 else "beat" if bi < len(beaty) - 1 else "scena" if si < len(sceny) - 1 else "akt")
                    yield n, granica, x


SUROWE = {x[0]: x for _n, _g, x in _surowe()}
KOLEJNOSC = list(SUROWE)
KLUCZ_KWESTII = {kwestia(x[5]): k for k, x in SUROWE.items() if kwestia(x[5])}


def nagranie(dzwiek):
    """Długość nagrania kwestii w sekundach albo None (pliki lektora: {"text", "duration"})."""
    txt = kwestia(dzwiek)
    if not txt or BEZ_NAGRAN[0] or not LEKTOR.exists():
        return None
    if not _NAGRANIA:
        for f in LEKTOR.glob("*.json"):
            if not f.name.endswith(".slowa.json"):
                m = json.loads(f.read_text(encoding="utf-8"))
                if m.get("text") and m.get("duration"):
                    _NAGRANIA[m["text"]] = float(m["duration"])
    return _NAGRANIA.get(txt)


def okno_kwestii(dzwiek, hak=False):
    """(początek głosu względem cięcia, długość głosu)."""
    txt = kwestia(dzwiek)
    if not txt:
        return (0.0, 0.0)
    klucz = KLUCZ_KWESTII[txt]
    start = ODDECH.get(klucz, ODDECH_HAK if klucz in HAK else ODDECH_DOM)
    return (start, nagranie(dzwiek) or len(slowa_kwestii(txt)) / TEMPO_EN)


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def slowa_nagrania(dzwiek):
    """Chwile słów kwestii (s od początku głosu) z pliku <klucz>.slowa.json po nagraniu; None, dopóki nagrania nie ma."""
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


def chwile(klucz):
    """Wydarzenia ujęcia: [(sekunda, kotwica albo "", tekst), ...]. Czasy słów rozkładają się równo na długość kwestii."""
    opis, dzwiek = SUROWE[klucz][4], SUROWE[klucz][5]
    start, dl = okno_kwestii(dzwiek)
    sl = [s.lower() for s in slowa_kwestii(kwestia(dzwiek))]
    cz = KOTWICA.split(opis)
    if cz[0].strip():
        raise SystemExit(f"{klucz}: opis musi zaczynać się od kotwicy [0]")
    out = []
    for kot, tekst in zip(cz[1::2], cz[2::2]):
        tekst = tekst.strip()
        if kot == "0":
            out.append((0.0, "", tekst))
        elif kot[0] in "+=":
            t = float(kot[1:].replace(",", "."))
            out.append((round(t + (start + dl if kot[0] == "+" else 0.0), 1), "", tekst))
        else:
            fr = [s.lower() for s in slowa_kwestii(kot)]
            ile = [i for i in range(len(sl) - len(fr) + 1) if sl[i:i + len(fr)] == fr]
            if len(ile) != 1:
                raise SystemExit(f"{klucz}: kotwica [{kot}] pada w kwestii {len(ile)} razy, a musi dokładnie raz")
            out.append((max(0.0, round(start + dl * ile[0] / len(sl), 1)), kot, tekst))
    return out


def opis_z_czasem(klucz):
    return " ".join(f"{t:.1f} s".replace(".", ",") + (f" na „{kot}”" if kot else "") + f" {tekst}" for t, kot, tekst in chwile(klucz))


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis z czasem, dźwięk).

    Długość = oddech + kwestia + pauza; drobna korekta (co 0,1 s) pilnuje, żeby sąsiednie ujęcia różniły się o co najmniej 0,25 s,
    a trzy z rzędu nie były równe (Rytm)."""
    out, dl, nr = [], [], {}
    for n, granica, (klucz, kadr, ruch, sec, _opis, dzwiek) in _surowe():
        nr[n] = nr.get(n, 0) + 1
        if sec is None:
            start, mowa = okno_kwestii(dzwiek)
            pauza = max(PAUZA_UJ.get(klucz, 0.0), HAK_PAUZA if klucz in HAK else PAUZA_PO[granica])
            baza = round(start + mowa + pauza + WYDLUZ.get(klucz, 0.0), 1)
            mozliwe = [round(baza + z * 0.1, 1) for z in range(-14, 15)]
            mozliwe = [s for s in mozliwe if max(2.8, start + mowa + 0.45) <= s <= start + mowa + max(pauza, 0.9) + 0.35]
            sec = min(mozliwe, key=lambda s: (bool(dl) and abs(s - dl[-1]) < 0.25,
                                              len(dl) > 1 and max(s, *dl[-2:]) - min(s, *dl[-2:]) < 0.6, abs(s - baza)))
        dl.append(sec)
        if akt is None or akt == n:
            out.append((n, nr[n], klucz, kadr, ruch, sec, opis_z_czasem(klucz), dzwiek))
    return out


def kontrola_rytmu(rows=None):
    """Rytm ujęć i wydarzeń (Wytyczne 1.9, Rytm). Zwraca listę uwag; pusta znaczy, że rozpiska trzyma zasady."""
    rows, uw = rows or ujecia(), []
    dl = [r[5] for r in rows]
    for i, (_n, _nr, k, _kadr, _ruch, sec, _opis, snd) in enumerate(rows):
        if k not in CIAGLOSC_UJEC:
            uw.append(f"{k}: brak wpisu w CIAGLOSC_UJEC")
        zdarzenia = [t for t, _kot, _tekst in chwile(k)]
        if zdarzenia[0] != 0.0:
            uw.append(f"{k}: pierwsze wydarzenie dopiero w {zdarzenia[0]} s")
        if zdarzenia != sorted(zdarzenia):
            uw.append(f"{k}: wydarzenia nie po kolei {zdarzenia}")
        if k.startswith("zap_"):
            continue
        if kwestia(snd) and len(zdarzenia) < 2:
            uw.append(f"{k}: tylko jedno wydarzenie")
        if sec - zdarzenia[-1] < 0.7:
            uw.append(f"{k}: ostatnie wydarzenie {sec - zdarzenia[-1]:.1f} s przed cięciem (co najmniej 0,7 s)")
        bliskie = [b for a, b in zip(zdarzenia, zdarzenia[1:]) if b - a < 0.35]
        if bliskie:
            uw.append(f"{k}: wydarzenia za blisko siebie w {bliskie} s")
        if 0 < i < len(rows) - 1 and sec < 3.0 and dl[i - 1] > 6.0 and dl[i + 1] > 6.0:
            uw.append(f"{k}: samotne krótkie ujęcie {sec} s")
        if abs(sec - dl[i - 1]) < 0.25:
            uw.append(f"{k}: tej samej długości co poprzednie ({sec} s)")
        if not rows[i - 2][2].startswith("zap_") and max(dl[i - 2:i + 1]) - min(dl[i - 2:i + 1]) < 0.6:
            uw.append(f"{k}: trzy ujęcia z rzędu prawie równe {dl[i - 2:i + 1]}")
    sr = sum(dl) / len(dl)
    if not 5.0 <= sr <= 6.5:
        uw.append(f"średnia długość ujęcia {sr:.2f} s poza 5,0–6,5 s")
    return uw


if __name__ == "__main__":
    wiersze = ujecia()
    razem, uwagi = sum(r[5] for r in wiersze), kontrola_rytmu(wiersze)
    print(f"Nintendo, rozpiska: {len(wiersze)} ujęć, {int(razem // 60)}:{razem % 60:04.1f}, średnio {razem / len(wiersze):.2f} s, uwagi rytmu: {len(uwagi)}")
    for uwaga in uwagi:
        print("  UWAGA:", uwaga)
    sys.exit(1 if uwagi else 0)
