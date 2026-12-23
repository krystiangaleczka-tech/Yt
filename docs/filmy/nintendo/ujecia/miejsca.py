"""Miejsca filmu o Nintendo: jedno źródło planu miejsc (PLAN_MIEJSC.md) i kontroli scenografii.

Zasada (uwaga reżysera, 21.12.2026): jedno ID dekoracji = jedno narysowane tło i jeden plik rysunku
(output/nintendo/miejsca/<dekoracja>.py). `BAZY` opisuje to, co się nie zmienia: ściany, podłogę, stałe meble.
`MIEJSCA` to warianty tej samej bazy: wolno im zmienić tylko światło, paletę i to, co stoi luzem albo wisi na nitkach.
Miejsce, które potrzebuje innych ścian albo podłogi, dostaje własne ID, żeby bilans teł do narysowania był uczciwy.

MIEJSCA: {id: (dekoracja, co widać, plener, paleta, co zmienia wariant, rekwizyt-bohater, [ujęcia])}
"""

BAZY = {  # dekoracja: (ściany · podłoga · stałe meble, rodzaj tła)
    "zapowiedz": ("skróty z gotowych ujęć, bez własnego tła", "brak"),
    "magazyn": ("blacha falista, brama · goły beton · rzędy automatów tyłem, dźwignia światła, skrzynie", "pełne"),
    "ulica_usa": ("jedna pierzeja z cegły · mokry chodnik · latarnia, hydrant, jedne drzwi z miejscem na szyld", "pełne"),
    "pracownia81": ("okno na dachy, schody w głębi · jasne deski · deska kreślarska, kosz, stolik z pulpitem automatu", "pełne"),
    "korytarz": ("boazeria, kinkiety · długi dywan · drzwi PRESIDENT, krzesła pod ścianą", "pełne"),
    "hala_kart": ("okna fabryczne · olejony beton · prasy, taśma, kadź z klejem, stołek", "pełne"),
    "gabinet": ("boazeria, okno, drzwi z szybą · parkiet · biurko, fotel, tablica PLANS, regał z trzema wgłębieniami", "pełne"),
    "ksiega_z_gory": ("bez ścian: blat biurka z góry, sukno, kałamarz", "ciasne"),
    "usa56": ("ceglana fasada z szyldem · trawnik · maszt, drzwi do kolan", "pełne"),
    "postoj": ("drewniane domy · asfalt · słupek postoju", "pełne"),
    "sklep_toys": ("fasada sklepu z witryną i daszkiem · bruk · licznik na daszku", "pełne"),
    "podjazd": ("fasada biura, zieleń · żwir · limuzyna z zewnątrz", "pełne"),
    "limuzyna": ("szyby z uciekającym miastem · dywanik · kanapa, kierownica, lusterko", "pełne"),
    "ryz": ("białe kafle · kratka · palnik, stół komisji", "pełne"),
    "warsztat": ("ściana z hakami na narzędzia · deski · stół, imadło, lampa", "pełne"),
    "konstruktor": ("schematy, zielone płytki · linoleum · stół z szufladą OLD PARTS, półka", "pełne"),
    "koldra": ("bez ścian: ciemność, kołdra i fotel ojca w kręgu lampki", "ciasne"),
    "strzelnica": ("panele · tor kręgielni · lada, kasa", "pełne"),
    "stacja": ("wzgórza za stacją · asfalt · dystrybutor, kolejka aut", "pełne"),
    "pociag": ("okna z uciekającym widokiem · linoleum · ławki, uchwyty", "pełne"),
    "spotkanie": ("zasłony · dywan · długi stół z krzesłami", "pełne"),
    "statek": ("niebo na nitkach · pokład · skrzynie, dziób, fale z listew", "pełne"),
    "salon": ("ciemna boazeria do pasa · dywan · rząd automatów tyłem, lada", "pełne"),
    "targi": ("czarne zasłony · wykładzina · dwa stojaki wystawowe, barierka", "pełne"),
    "droga": ("drzewa we mgle · asfalt · nic", "pełne"),
    "muzeum_fasada": ("biała fasada, brama, żywopłot · bruk · wyblakły szyld PLAYING CARDS", "pełne"),
    "muzeum": ("jasne drewno · posadzka · długa lada z torami na piłki", "pełne"),
}

MIEJSCA = {
    "zapowiedz": ("zapowiedz", "cztery skróty z gotowych ujęć", False, "czerń i jeden kolor na skrót", "—", "—", ["zap_3", "zap_1", "zap_2", "zap_5"]),
    "magazyn_usa": ("magazyn", "Ameryka, 1981: ciemny magazyn, rzędy automatów po horyzont", False, "granat i zimna stal; od usa_budzi wszystkie kolory naraz",
                    "światło, od usa_srubki tablica DONE i lampy robocze", "dźwignia światła i rzędy automatów tyłem do nas",
                    ["b_magazyn", "usa_telefon", "d_magazyn", "usa_srubki", "d_licznik", "usa_mario", "usa_budzi", "usa_bilans"]),
    "ulica_usa": ("ulica_usa", "Ameryka, nocna ulica: pod magazynem, pod salonem gier i przed kinem", True, "asfalt po deszczu, bursztyn latarni, róż neonu",
                  "szyld nad drzwiami i kolor neonu, czerwony dywan przed kinem", "szyld AMERICAN BRANCH (krzywy w prologu, prosty w usa_kolejka)",
                  ["b_rodzina", "usa_kolejka", "sl_slawa"]),
    "deska81": ("pracownia81", "Kioto, 1981: pracownia grafika, poranek i późny wieczór", False, "biel papieru, zieleń roślin, czerwień ołówka",
                "pora dnia, ilość kartek; art_guzik to zbliżenie na stolik z pulpitem", "kosz pękający od odrzuconych kartek",
                ["art_malarz", "d_wybor", "art_szkice", "art_goryl", "art_guzik"]),
    "korytarz": ("korytarz", "przedpokój prezesa: 1981 od tyłu, 1965 rano, 1980 z kolejką, 1981 z twarzą, 1996 w zimnym świetle", False,
                 "ciemny orzech i bursztyn; 1965 jasny krem, 1996 szaroniebieski", "światło, wielkość drzwi, kropki oliwy na dywanie",
                 "drzwi PRESIDENT, które zmieniają wielkość", ["d_niesie", "d_pytanie", "reka_drzwi", "d_zaufanie", "d_drzwi", "yo_odejscie"]),
    "hala65": ("hala_kart", "Kioto, 1965: hala maszyn do kart", False, "stalowa zieleń, czerwień rewersów kart", "—", "maszyna wyrzucająca karty jak taśma",
               ["d_start", "d_klej", "reka_dyplom", "reka_chwyt", "reka_wezwanie", "reka_awans"]),
    "biurko": ("ksiega_z_gory", "blat prezesa z księgą długów, z góry", False, "zieleń sukna, czerwony atrament", "strona księgi i ilość atramentu",
               "księga długów i pęknięcie blatu", ["gang_bankrut", "dlug_suma", "auto_splata"]),
    "gabinet": ("gabinet", "gabinet prezesa, dzień, lata 60.", False, "mahoń, złoto, granat garnituru", "dzień za oknem", "regał na trzy ratunki", ["reka_rozkaz", "d_regal", "reka_koniec"]),
    "gabinet_noc": ("gabinet", "gabinet prezesa, noc", False, "atrament i jedna żółta plama światła", "noc albo śnieg za oknem, jedna lampa, stos talii na biurku", "lampa prezesa",
                    ["plan_upadek", "reka_zaklad", "dlug_lata"]),
    "gabinet81": ("gabinet", "gabinet prezesa, 1980–1981", False, "miód drewna, krem, zieleń lampek", "jaśniejsze światło, zapalone lampki; po d_trzeci bez tablicy PLANS",
                  "trzy lampki nad regałem", ["d_natychmiast", "auto_dwa", "art_rym", "art_popeye", "d_trzeci"]),
    "usa56": ("usa56", "USA, 1956: największa fabryka kart świata", True, "czerwona cegła, ostre słońce, błękit bez chmur", "—", "szyld WORLD'S BIGGEST", ["d_mala"]),
    "taxi61": ("postoj", "Kioto, lata 60.: postój taksówek w dzień", True, "pomarańcz i turkus karoserii", "—", "taksówki w szyku baletowym", ["plan_taxi"]),
    "zabawki66": ("sklep_toys", "sklep TOYS: grudniowy śnieg 1966 i lato 1980", True, "śnieg i złoto witryny; latem biel słońca i czerwień parasoli",
                  "śnieg albo upał, towar w witrynie", "licznik na daszku", ["reka_milion", "d_miliony"]),
    "podjazd80": ("podjazd", "podjazd przed firmą, słońce", True, "czerń lakieru, świeża zieleń, błękit", "—", "czapka szofera na masce", ["auto_grypa"]),
    "limuzyna80": ("limuzyna", "wnętrze limuzyny w ruchu", False, "czerwona skóra, chrom", "—", "lusterko z oczami Yokoia", ["auto_yokoi", "auto_pasazer"]),
    "kuchnia61": ("ryz", "biała fabryka ryżu", False, "biel kafli, para, czerwone kontrolki", "—", "garnek INSTANT RICE", ["plan_ryz"]),
    "warsztat65": ("warsztat", "1965–66: kąt narzędziowy po godzinach", False, "bursztyn lampy, brąz listewek", "narzędzia na hakach, lista PAYROLL", "ramię z listewek",
                   ["plan_zasiew", "reka_warsztat", "reka_nazwa"]),
    "warsztat97": ("warsztat", "1997: ten sam stół, pusty", False, "zimna szarość, wygaszony bursztyn", "puste haki, sama lampa", "ramię, jego własny egzemplarz", ["yo_stol"]),
    "warsztat80": ("konstruktor", "pracownia konstruktora: 1969, 1979, 1982, 1989", False, "zieleń płytek, żółć taśmy, biel schematów; 1989 szarości i jeden błysk metalu",
                   "rzeczy na blacie; kz_krzyz i gb_czesci to zbliżenia na ten sam stół", "pudełeczko, krzyżak i szuflada OLD PARTS",
                   ["reka_milosc", "auto_pomysl", "kz_kieszen", "kz_krzyz", "gb_czesci", "gb_motto"]),
    "pokoj66": ("koldra", "gwiazdka 1966: łóżko dziecka i śpiący ojciec, ciasny kadr", False, "granat nocy, ciepła lampka", "—", "ramię spod kołdry", ["reka_dzieci"]),
    "kregielnia73": ("strzelnica", "kręgielnia zamieniana w strzelnicę, 1973", False, "czerń i laserowa czerwień", "—", "gliniane rzutki na nitkach", ["dlug_laser", "dlug_kredyt"]),
    "stacja73": ("stacja", "stacja benzynowa bez paliwa, świt", True, "róż świtu, szary beton", "—", "kartka NO GAS", ["dlug_ropa"]),
    "pociag": ("pociag", "wagon o zachodzie: 1979, 1980, 1989", False, "miód zachodu, zieleń siedzeń; 1989 srebro i szary blask ekraników", "pasażerowie, światło za oknem, licznik nad drzwiami",
               "rząd gazet", ["auto_pociag", "auto_gra", "gb_sto"]),
    "sala_spotkan": ("spotkanie", "sala spotkania dwóch prezesów", False, "biel obrusa, bordo zasłon", "biały obrus, ciepłe światło, winietki", "winietki na nitkach", ["auto_sharp"]),
    "sala_narad": ("spotkanie", "narada w firmie: sprzedaż i reklama", False, "goły blat, zimna biel świetlówek", "bez obrusa, zimne światło, tabliczki SALES i MARKETING",
                   "las kartek NO", ["d_zebranie"]),
    "statek80": ("statek", "frachtowiec: noc i dzień na oceanie", True, "granat i srebro fal; w dzień blady turkus", "noc albo dzień", "fale z listew", ["auto_morze", "usa_rejs", "art_kod"]),
    "salon_usa": ("salon", "salon gier w Seattle", False, "róż i cyjan neonu", "neon", "pudełko z monetami", ["usa_test", "usa_zaklad"]),
    "salon81": ("salon", "salon gier w Kioto, 1981", False, "zieleń i ciepły papier lampionów", "lampiony zamiast neonu, zawieszka KYOTO; zbliżenie, tła widać mało", "dłoń Yokoia pełna monet", ["d_moneta"]),
    "targi89": ("targi", "hala targowa, 1989: szary i tęczowy", False, "chłodna szarość, z prawej tęcza", "dwa urządzenia na stojakach, tłum", "tęcza bijąca ze stojaka", ["gb_szary"]),
    "targi95": ("targi", "ta sama hala, 1995", False, "czerń i czerwony blask gogli", "czerwone gogle na tych samych stojakach", "czerwone gogle", ["vb_klapa"]),
    "droga97": ("droga", "pusta jesienna droga we mgle, bez ludzi i aut", True, "mgła, rdza jednego liścia", "—", "liść", ["yo_droga"]),
    "muzeum_zewn": ("muzeum_fasada", "Uji, 2024: dawna fabryka kart jako muzeum, z zewnątrz, poranek", True, "jasny błękit, biel, zieleń żywopłotu", "—", "rozsuwana brama, nowa tablica MUSEUM", ["mu_fabryka"]),
    "muzeum": ("muzeum", "sala z długą ladą i piłkami na torach, 2024", False, "ciepła biel, czerwień i żółć piłek", "w mu_koniec na nitkach zjeżdża pusta tablica PLANS i wisi do zaciemnienia", "ramię w rękach gości",
               ["mu_monety", "mu_koniec"]),
}
GDZIE = {k: m for m, x in MIEJSCA.items() for k in x[6]}


def dekoracja(klucz):
    """Które narysowane tło widać w ujęciu (warianty tej samej bazy liczą się jako jedno)."""
    return MIEJSCA[GDZIE[klucz]][0]


def plener(klucz):
    return MIEJSCA[GDZIE[klucz]][2]


def bilans():
    """{dekoracja: ujęcia, w których ją widać}, bez zapowiedzi."""
    return {d: [k for m in MIEJSCA.values() if m[0] == d for k in m[6]] for d in BAZY if d != "zapowiedz"}
