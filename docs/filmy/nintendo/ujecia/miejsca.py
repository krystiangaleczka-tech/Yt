"""Miejsca filmu o Nintendo: jedno źródło planu miejsc (PLAN_MIEJSC.md) i kontroli scenografii.

Każdy wpis: (dekoracja, wariant i co widać, plener, paleta, ściana · podłoga · meble, rekwizyt-bohater, ujęcia).
„Dekoracja” to przyszły plik rysunku (output/nintendo/miejsca/<dekoracja>.py); warianty tej samej dekoracji mają własne światło
i paletę, żeby widz poznał miejsce, ale nie oglądał dwa razy tego samego kadru (Metoda, rozdział 4).
Zmiany wobec szkicu D (21.12.2026): d_moneta w salonie w Kioto, nie w Seattle (Yokoi i Miyamoto pracowali w Kioto),
a wnętrze limuzyny przestało liczyć się jako plener (plenerem jest tylko podjazd z auto_grypa).
"""

MIEJSCA = {
    "zapowiedz": ("zapowiedz", "cztery skróty z gotowych ujęć", False, "czerń i jeden kolor na skrót", "bez ścian, ciemne tło teatru",
                  "—", ["zap_3", "zap_5", "zap_2", "zap_1"]),
    "magazyn_usa": ("magazyn", "Ameryka, 1981: ciemny magazyn, rzędy automatów po horyzont", False, "granat i zimna stal; od usa_budzi wszystkie kolory naraz",
                    "blacha falista · goły beton · dźwignia światła, skrzynie, tablica DONE, lampy robocze", "dźwignia światła i rzędy automatów tyłem do nas",
                    ["b_magazyn", "usa_telefon", "d_magazyn", "usa_srubki", "d_licznik", "usa_mario", "usa_budzi", "usa_bilans"]),
    "ulica_usa": ("ulica_usa", "Ameryka, nocna ulica: pod magazynem, pod salonem gier i przed kinem, za każdym razem inny neon", True, "asfalt po deszczu, bursztyn latarni, róż neonu",
                  "ceglane fasady · mokry chodnik · latarnia, hydrant, szyld AMERICAN BRANCH", "szyld AMERICAN BRANCH (krzywy w prologu, prosty w usa_kolejka)",
                  ["b_rodzina", "usa_kolejka", "sl_slawa"]),
    "deska81": ("pracownia81", "Kioto, 1981: deska kreślarska pod oknem, poranek i późny wieczór", False, "biel papieru, zieleń roślin, czerwień ołówka",
                "okno na dachy · jasne deski · deska kreślarska, kosz, lusterko, schody w głębi", "kosz pękający od odrzuconych kartek",
                ["art_malarz", "d_wybor", "art_szkice", "art_goryl"]),
    "stol81": ("pracownia81", "detal: pulpit automatu z jednym guzikiem obok deski", False, "ciemne drewno, jeden czerwony punkt",
               "bez ściany · blat · pulpit z drążkiem", "jedyny guzik", ["art_guzik"]),
    "korytarz": ("korytarz", "przedpokój prezesa pięć razy: 1981 od tyłu, 1965 rano, 1980 z kolejką, 1981 z twarzą, 1996 w zimnym świetle", False,
                 "ciemny orzech i bursztyn; 1965 jasny krem, 1996 szaroniebieski", "boazeria, kinkiety · długi dywan · drzwi PRESIDENT, krzesła pod ścianą",
                 "drzwi PRESIDENT, które zmieniają wielkość, i kropki oliwy na dywanie", ["d_niesie", "d_pytanie", "reka_drzwi", "d_zaufanie", "d_drzwi", "yo_odejscie"]),
    "hala65": ("fabryka", "Kioto, 1965: hala maszyn do kart", False, "stalowa zieleń, czerwień rewersów kart",
               "okna fabryczne · olejony beton · prasy, taśma, kadź z klejem, stołek", "maszyna wyrzucająca karty jak taśma",
               ["d_start", "d_klej", "reka_dyplom", "reka_chwyt", "reka_wezwanie", "reka_awans"]),
    "muzeum_zewn": ("fabryka", "Uji, 2024: dawna fabryka kart jako muzeum, z zewnątrz, poranek", True, "jasny błękit, biel, zieleń żywopłotu",
                    "biała fasada · bruk · brama, tablica MUSEUM", "rozsuwana brama i wyblakły szyld PLAYING CARDS", ["mu_fabryka"]),
    "biurko": ("gabinet", "detal: blat prezesa z księgą długów, z góry", False, "zieleń sukna, czerwony atrament", "bez ściany · blat · księga, kałamarz, stempel",
               "księga długów i pęknięcie blatu", ["gang_bankrut", "dlug_suma", "auto_splata"]),
    "gabinet": ("gabinet", "dzień, lata 60.: ciemne drewno, tablica PLANS i nowy regał", False, "mahoń, złoto, granat garnituru",
                "boazeria, tablica PLANS · parkiet · biurko, fotel, regał z trzema wgłębieniami", "regał na trzy ratunki", ["reka_rozkaz", "d_regal", "reka_koniec"]),
    "gabinet_noc": ("gabinet", "noc: jedna lampa, tablica PLANS w cieniu", False, "atrament i jedna żółta plama światła",
                    "okno z nocą albo śniegiem · parkiet · biurko, lampa, stos talii", "lampa prezesa", ["plan_upadek", "reka_zaklad", "dlug_lata"]),
    "gabinet81": ("gabinet", "1980–1981: jaśniejszy, regał z lampkami, stara tablica PLANS obok niego (do d_trzeci)", False, "miód drewna, krem, zieleń lampek",
                  "tapeta w prążki, szyba w drzwiach · dywan · biurko, regał", "trzy lampki nad regałem", ["d_natychmiast", "auto_dwa", "art_rym", "art_popeye", "d_trzeci"]),
    "usa56": ("usa56", "USA, 1956: największa fabryka kart świata", True, "czerwona cegła, ostre słońce, błękit bez chmur",
              "fasada z szyldem · trawnik · maszt, drzwi do kolan", "szyld WORLD'S BIGGEST", ["d_mala"]),
    "taxi61": ("ulica_kioto", "lata 60.: postój taksówek w dzień", True, "pomarańcz i turkus karoserii", "drewniane domy · asfalt · słupek postoju",
               "taksówki w szyku baletowym", ["plan_taxi"]),
    "zabawki66": ("ulica_kioto", "sklep TOYS: grudniowy śnieg 1966 i lato 1980", True, "śnieg i złoto witryny; latem biel słońca i czerwień parasoli",
                  "fasada sklepu · śnieg albo rozgrzany bruk · witryna, daszek z licznikiem", "licznik na daszku", ["reka_milion", "d_miliony"]),
    "podjazd80": ("limuzyna", "podjazd przed firmą, słońce", True, "czerń lakieru, świeża zieleń, błękit", "fasada biura · żwir · limuzyna", "czapka szofera na masce", ["auto_grypa"]),
    "limuzyna80": ("limuzyna", "wnętrze limuzyny w ruchu", False, "czerwona skóra, chrom, uciekające miasto za szybą", "szyby · dywanik · kanapa, kierownica",
                   "lusterko z oczami Yokoia", ["auto_yokoi", "auto_pasazer"]),
    "kuchnia61": ("ryz", "biała fabryka ryżu", False, "biel kafli, para, czerwone kontrolki", "kafle · kratka · palnik, stół komisji", "garnek INSTANT RICE", ["plan_ryz"]),
    "warsztat65": ("warsztat", "1965–66: kąt narzędziowy po godzinach", False, "bursztyn lampy, brąz listewek", "tablica narzędzi · deski · stół, imadło, lista PAYROLL",
                   "ramię z listewek", ["plan_zasiew", "reka_warsztat", "reka_nazwa"]),
    "warsztat80": ("warsztat", "pracownia konstruktora: 1969 bez kalkulatorów, 1979–80, 1982", False, "zieleń płytek, żółć taśmy, biel schematów",
                   "schematy · linoleum · stół, półka z oliwiarką, długi stół narad", "pudełeczko jadące na nitce", ["reka_milosc", "auto_pomysl", "d_zebranie", "kz_kieszen", "gb_motto"]),
    "stol89": ("warsztat", "detal: stół konstruktora z szufladą części", False, "szarości i jeden błysk metalu", "bez ściany · blat · szuflada OLD PARTS, postumenty",
               "krzyżak i szuflada OLD PARTS", ["kz_krzyz", "gb_czesci", "gb_szary"]),
    "warsztat97": ("warsztat", "1997: pusty stół, jedna lampa", False, "zimna szarość, wygaszony bursztyn", "puste haki po narzędziach · deski · stół", "ramię, jego własny egzemplarz", ["yo_stol"]),
    "pokoj66": ("dom", "pokój dziecka, gwiazdka 1966", False, "granat nocy, ciepła lampka", "papierowe drzwi · tatami · kołdra, fotel ojca", "ramię spod kołdry", ["reka_dzieci"]),
    "kregielnia73": ("strzelnica", "kręgielnia zamieniana w strzelnicę, 1973", False, "czerń i laserowa czerwień", "panele · tor · lada, kasa", "gliniane rzutki na nitkach", ["dlug_laser", "dlug_kredyt"]),
    "stacja73": ("stacja", "stacja benzynowa bez paliwa, świt", True, "róż świtu, szary beton", "wzgórza za stacją · asfalt · dystrybutor, kolejka aut", "kartka NO GAS", ["dlug_ropa"]),
    "pociag": ("pociag", "przedział i wagon o zachodzie: 1979, 1980, 1989", False, "miód zachodu, zieleń siedzeń; 1989 srebro i szary blask ekraników",
               "okna z uciekającym zachodem · linoleum · ławki, uchwyty", "rząd gazet", ["auto_pociag", "auto_gra", "gb_sto"]),
    "sala_spotkan": ("spotkanie", "sala spotkania dwóch prezesów", False, "biel obrusów, bordo zasłon", "zasłony · dywan · długi stół, winietki", "winietki na nitkach", ["auto_sharp"]),
    "statek80": ("statek", "frachtowiec: noc i dzień na oceanie", True, "granat i srebro fal; w dzień blady turkus", "niebo na nitkach · pokład · skrzynie, dziób", "fale z listew",
                 ["auto_morze", "usa_rejs", "art_kod"]),
    "salon_usa": ("salon", "salon gier w Seattle", False, "róż i cyjan neonu", "ciemna tapeta · dywan w zygzaki · automaty tyłem, lada", "pudełko z monetami", ["usa_test", "usa_zaklad"]),
    "salon81": ("salon", "mały salon gier w Kioto, 1981", False, "zieleń i papierowe lampiony", "drewniane listwy · kamień · dwa automaty tyłem, stołki", "dłoń Yokoia pełna monet", ["d_moneta"]),
    "targi95": ("targi", "hala targowa, 1995", False, "czerń i czerwony blask gogli", "zasłony · wykładzina · stojaki z goglami", "czerwone gogle", ["vb_klapa"]),
    "droga97": ("droga", "pusta jesienna droga we mgle, bez ludzi i aut", True, "mgła, rdza jednego liścia", "drzewa w mgle · asfalt · nic", "liść", ["yo_droga"]),
    "muzeum": ("muzeum", "sala z długą ladą i piłkami na torach, 2024", False, "ciepła biel, czerwień i żółć piłek", "jasne drewno · posadzka · lada z torami, tablica PLANS z jedną pinezką",
               "ramię w rękach gości", ["mu_monety", "mu_koniec"]),
}
GDZIE = {k: m for m, x in MIEJSCA.items() for k in x[6]}


def plener(klucz):
    return MIEJSCA[GDZIE[klucz]][2]
