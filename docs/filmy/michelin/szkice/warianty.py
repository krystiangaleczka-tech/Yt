"""Szkice filmu o Brasie i przewodniku (pula ujęć: pula.py). Reżyser wybrał A 22.12.2026; B i C zostają do wglądu.

A · Let Me Out      — wersja finalna według struktury 8:15 reżysera, pod próg reklam w środku filmu (8:00)
B · Four Months     — zegar: jesień czekania na jedną odpowiedź, każdy miesiąc to osobna zagadka
C · Table for One   — oczami inspektora bez twarzy, który jedzie do Brasa
"""
from pula import PULA

IDEA_PL = "Nie ta reklama działa najlepiej, która zachwala towar, tylko ta, która o nim milczy."
BEZ_OTWARCIA = "reżyser 22.12.2026: teza zostaje na payoff, film zaczyna się od kucharza"


def w(k, **zmiany):
    """Ujęcie z puli ze zmienioną kwestią, opisem albo łącznikiem."""
    assert k in PULA, k
    return {**PULA[k], **zmiany}


def n(k, m, kadr, ruch, kw, opis, op, lacz="", *, br=0, hi=0, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u"):
    """Ujęcie nowe, tylko w tym szkicu."""
    assert k not in PULA, k
    return dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, op=op, lacz=lacz, br=br, hi=hi, st=st, ak=ak, gag=gag, pow=pow_,
                pu=pu, ci=ci, p=p)


def pula(*klucze):
    return [w(k) for k in klucze]


def od_do(pierwszy, ostatni, bez=()):
    ks = list(PULA)
    return [w(k) for k in ks[ks.index(pierwszy):ks.index(ostatni) + 1] if k not in bez]


HAK = [(0, "Hak", od_do("hak_gwiazdy", "hak_pytanie"))]

# ───────────────────────────── A · Let Me Out: wersja finalna ─────────────────────────────
# Struktura 8:15 reżysera z 22.12.2026. Pole `oddech` (sekundy, co słychać) dodaje pauzę ponad tekst; ujęcia bez kwestii mają `sek`.
def o(x, sek, dzwiek):
    """Ujęcie z pauzą oddechową albo efektem po kwestii."""
    return {**x, "oddech": (sek, dzwiek)}


def niemy(k, m, kadr, ruch, sek, opis, op, dzwiek, *, br=0, st=0, ak=0, gag=0):
    """Ujęcie bez lektora: sam obraz i dźwięk."""
    return {**n(k, m, kadr, ruch, "", opis, op, br=br, st=st, ak=ak, gag=gag), "sek": sek, "oddech": (sek, dzwiek)}


A = dict(
    kod="a", tytul="A · Let Me Out (wersja finalna)",
    podejscie="Jedna oś: kucharz prosi, żeby go wypisać. Najpierw widzimy, jak z darmowej książeczki dla kierowców zrobił się sędzia, któremu trudno "
              "się sprzeciwić. Potem Bras od niego ucieka, wraca wbrew sobie i okazuje się, że w tym interesie nigdy nie był klientem.",
    mocne="każda część odpowiada na pytanie poprzedniej: skąd władza, jak z niej uciec, kto cofnął zgodę, kto płaci, do kogo należą gwiazdki; przerwa "
          "na reklamę wypada po zdaniu, które zapowiada kłopoty",
    slabe="skala gwiazdek pada już w trzeciej minucie, więc uważny widz może wyprzedzić puentę; na końcu zostaje mu odsłonięcie opon",
    tekst=(455, 465), film=(490, 500), historia_max=130.0, opona_wraca="pay_sprzedawca", odpowiedz="pay_nalezy", midroll="wol_cykl",
    struktura={"1900: za mało zużytej gumy": 35, "Maszyna zaufania": 105, "Pułapka doskonałości": 175, "The permission lasted one year": 255,
               "Miasta jako nowi klienci": 330, "Człowiek od opon": 410, "Payoff": 465},
    akty=[
        (0, "Hak", [*od_do("hak_gwiazdy", "hak_zaluzje"),
                    o(w("hak_pytanie"), 1.4, "łańcuch przy drzwiach, papier szura po progu; tytuł")]),
        (1, "1900: za mało zużytej gumy", [
            w("list_bras"),
            w("h1_droga", kw="But the company he's asking once had the opposite problem: hardly anyone to sell to."),
            w("h1_auta"),
            n("f_garaz", "wozownia", "D", "stat", "And a tire that never leaves the garage never needs replacing.",
              "Wozownia w kurzu i słońcu: auto stoi pod koronkowym obrusem, na masce wysiaduje kura; pająk kończy sieć między szprychami.",
              "jej koło pod pajęczyną, w środku kadru", "dlatego", hi=1, st=1, gag=1),
            n("f_dokad", "mapa1900", "PP", "naj", "So the brothers had to give people somewhere to go, the farther the better.",
              "Ściana z mapą Francji: Édouard wbija pinezkę blisko domu, André przekłada ją dalej, Édouard jeszcze dalej; ostatnia ląduje na ramie.",
              "obciążnik na sznurku od mapy", "dlatego", hi=1, ak=1, gag=1),
            w("h1_ksiazki", kw="They printed thirty-five thousand guides and gave them away, twelve for every car."),
            w("h1_srodek", kw="Inside was how to change a tire, buy gas, find a bed, and find dinner.",
              opis="Detal: książka rozkłada się w papierową makietę: mechanik, dystrybutor, hotelik, talerz; na końcu droga, która wyjeżdża poza kadr."),
            n("f_dom", "droga1900", "PO", "jaz", "Everything a driver could need, except a reason to turn back.",
              "Kredowy trakt: auto mija drogowskaz HOME; pasażer grzecznie przekręca go tak, żeby pokazywał przed siebie.",
              "zapasowa przypięta z tyłu auta", "dlatego", hi=1, ak=1, gag=1),
            w("h1_guma"),
            n("f_ta_sama", "kuchnia_noc", "PŚ", "szarp", "But that's the very book Bras couldn't get out of, more than a century later.",
              "Nocna kuchnia: ta sama chuda książeczka leży na blacie, tylko urosła do wielkości drzwi; Bras próbuje ją domknąć plecami.",
              "wisi na haku między patelniami", "ale", br=1, st=1, ak=1, gag=1),
            n("f_jak", "sala_jeden", "Z", "naj", "So where does a free booklet for drivers get that kind of power over a chef?",
              "Stożek światła: książeczka siedzi przy stoliku pod serwetą, jak gość; Bras stawia przed nią talerz i czeka, mnąc ścierkę.",
              "podstawa parasola przy drzwiach", "dlatego", br=1, st=1, gag=1),
        ]),
        (1, "Maszyna zaufania", [
            w("h1_warsztat", kw="The story goes that a tire shop was using the free guides to prop up a workbench.", lacz="dlatego"),
            o(w("h1_szacunek", p="u"), 0.3, "guzik zamiast monety dzwoni o ladę"),
            w("h2_reklamy", kw="But the early editions had been partly paid for by advertisers."),
            o(w("h2_cena", kw="So once people had to pay seven francs for it, the brothers threw the advertisements out.", lacz="dlatego"), 0.5,
              "okno, cichnący krzyk sprzedawcy"),
            n("m_jeden", "archiwum", "Z", "naj", "That left one customer to please: the driver holding the book.",
              "Zbliżenie: chuda, cicha książka na ladzie rozgląda się, komu się ukłonić; zostają tylko dwie dłonie w rękawiczkach do jazdy.",
              "okrągły dzwonek na ladzie, w miniaturze", "dlatego", hi=1, st=1, gag=1),
            w("h2_inspektor", kw="So the brothers sent people out to eat in secret, and inspectors still pay for every meal.",
              opis="Zbliżenie: za gazetą z dziurami na oczy pracuje widelec; ręka w rękawiczce odsuwa darmowy deser i kładzie na stole monety."),
            o(n("m_sedzia", "bistro26", "PP", "odj", "You can argue with an ad. It's harder to argue with a judge who paid for dinner.",
                "Bistro: kucharz przekrzykuje się z wąsatym szyldem i wygrywa; odwraca się do gazety przy stoliku i sam milknie, zdejmując czapkę.",
                "przewieszona przez oparcie krzesła", "ale", hi=1, st=1, ak=1, gag=1, pu=1), 0.3, "widelec odłożony na talerz"),
            w("list_wizyty", kw="And that's who Bras was cooking for, two or three times a year, never knowing when."),
            w("h2_gwiazdka", kw="The verdict was a small star, and forty-six restaurants got one in 1926."),
            n("m_droga", "gora", "PŚ", "jaz", "But one star became three, and what they measured was the drive.",
              "Wielka mapa: trzy gwiazdy na nitkach ciągną za sobą czerwoną nić jak miarkę krawiecką; każda następna rozwija ją dalej od domu.",
              "szpulka, z której schodzi nić", "ale", hi=1, st=1, ak=1),
            w("pay_jedna", kw="One star: high-quality cooking, worth a stop.", hi=1),
            w("pay_dwie", hi=1),
            w("pay_trzy", hi=1),
            o(n("m_guma", "droga1900", "D", "jaz", "So the better the dinner, the longer the drive, and the more rubber you leave behind.",
                "Detal: po mapie toczy się czarne kółko i zostawia za sobą okruszki jak gumka do ścierania; na końcu trasy czeka widelec.",
                "samo czarne kółko, coraz cieńsze", "dlatego", hi=1, st=1, ak=1, gag=1, pu=1, p="a"), 0.5, "kurtyna, w oddali wiatr płaskowyżu"),
        ]),
        (2, "Pułapka doskonałości", [
            n("p_ktos", "plat_swit", "PO", "naj", "But somebody has to cook at the end of that special journey.",
              "Świt, mgła: droga kończy się pod samotnym domem; w oknie kuchni już się świeci, a przed drzwiami stoi kolejka aut z pustymi żołądkami.",
              "na pierwszym aucie w kolejce", "ale", br=1, st=1),
            w("list_ojciec", kw="Bras had inherited that third star from his father, along with the pressure."),
            w("list_salatka"),
            o(w("list_talerz"), 0.5, "sala wstrzymuje oddech, świece przygasają"),
            w("str_winni", kw="So in his dining room, everybody looked guilty."),
            w("str_para", kw="Was it the man eating alone, or the couple who whispered after every bite?"),
            w("list_post", kw="So in September 2017 he officially asked the guide to leave him out."),
            w("list_wolny"),
            w("list_klienci", kw="But the guide said the book isn't meant for restaurateurs. It's meant for customers.", lacz="ale", p="u"),
            w("czek_zima", kw="Autumn turned to snow up there, and there was still no answer.", p="u"),
            o(w("wol_tak"), 0.2, "nożyczki, wycięta kartka spada na blat"),
            w("wol_nikt", kw="No three-star chef in France had ever simply asked to leave and stayed open."),
            w("wol_rok"),
            o(n("wol_cykl", "archiwum", "Z", "odj", "There was just one problem: the guide comes out every year.",
                "Bras gasi lampę w kuchni; ciemność przechodzi w archiwum: rząd grubych roczników i jedno wolne miejsce na następny. Cisza i bezruch: "
                "czysty punkt na przerwę reklamową.", "koło drabiny przy regale", "ale", br=1, st=1, pu=1, ci=1, p="a"), 0.8,
              "PUNKT MID-ROLL: pstryk lampy, cisza, daleko rusza prasa drukarska"),
        ]),
        (3, "The permission lasted one year", [
            w("pow_dyrektor"),
            w("pow_dwie"),
            o(n("b_pozwolenie", "kalendarz", "Z", "odj", "He had waited four months for permission to leave. The permission lasted one year.",
                "Kalendarz: cztery grube kartki z datami czekania leżą na podłodze jak zaspa; ostatnia kartka wolności zwija się w rulon i chowa.",
                "rama zegara nad kalendarzem", "ale", br=1, st=1, ak=1, ci=1), 1.4, "jedna kartka spada w ciszy"),
            w("pow_laska", p="u"),
            w("pow_watpliwosci"),
            o(w("pow_presja"), 1.4, "zawór szybkowaru drży, bez muzyki"),
            w("pow_alzacja"),
            n("z_komu", "sala_jeden", "PP", "naj", "But there was nobody to argue with, because hardly anyone ever meets an inspector.",
              "Stożek światła: Bras z kopertą w ręku staje przed kapeluszem i płaszczem; podnosi kapelusz, a pod nim jest drugi kapelusz.",
              "podstawa parasola przy drzwiach", "ale", br=1, st=1, ak=1, gag=1),
            w("str_sasiedzi"),
            w("str_wizytowka"),
            w("str_duchy", p="u"),
            o(n("z_kto_placi", "sala_pelna", "PŚ", "pan", "So if the chef doesn't get a say, who's been paying for all those dinners?",
                "Pełna sala: Bras niesie rachunek od stolika do stolika; goście jeden po drugim znikają pod obrusami, zostają same kapelusze.",
                "oprawia lustro nad kominkiem", "dlatego", br=1, st=1, ak=1, gag=1, pu=1, p="a"), 0.5, "kurtyna, dzwonek kasy"),
        ]),
        (4, "Miasta jako nowi klienci", [
            w("kasa_rachunek", kw="For years it was the company, and ghosts run up quite a bill.", lacz="dlatego"),
            w("kasa_strata"),
            w("kasa_relikt"),
            w("kasa_zostaje", pu=0),
            w("kasa_po_co", kw="It was brand marketing. Years later, Michelin found someone else to pick up the tab.", m="plat_zima", p="u", br=1,
              op="sanki, na których pozuje książka",
              opis="Noc na płaskowyżu: stara książka w futrze i cylindrze pozuje na sankach pod jedynym świecącym oknem, a długi rachunek ciągnie się "
                   "za nią po śniegu; z ciemności wysuwa się obca rękawiczka i podnosi jego koniec. W oknie Bras zasłania firankę."),
            w("mia_placa", kw="These days, tourism boards often pay to bring the guide to town.", lacz="dlatego"),
            n("t_trzynascie", "mapa_usa", "PO", "pan", "All thirteen guides started in North America since 2019 came with a deal like that.",
              "Wielki stół z mapą Ameryki: trzynaście rąk wbija chorągiewki i każda podaje obok kopertę; ostatnia spóźnialska wbija swoją w kanapkę.",
              "podkładka pod kawę na rogu mapy", "dlatego", st=1, ak=1, gag=1),
            n("t_teksas", "teksas", "PP", "jaz", "For the one in Texas, five cities paid two hundred and seventy thousand dollars each.",
              "Bulwar w złotej godzinie: pięciu burmistrzów w kapeluszach wrzuca po worku monet do jednego parkometru; parkometr drukuje menu.",
              "szyld warsztatu nad bulwarem", "dlatego", st=1, ak=1, gag=1),
            n("t_kupuja", "ratusz", "Z", "naj", "That doesn't buy stars. It buys inspectors, and the hope that tourists will follow.",
              "Zbliżenie: burmistrz zagląda do pudełka z prezentem: gwiazdy brak, jest kapelusz i płaszcz; za kapeluszem ustawia się wycieczka.",
              "bęben orkiestry", "ale", st=1, gag=1),
            n("t_1900", "droga1900", "PŚ", "jaz", "It's 1900 all over again: somebody pays so that you'll get up and go somewhere.",
              "Ten sam kredowy trakt co w 1900 r.: zamiast dwóch braci książki rozdaje burmistrz, a za nim stoi korek aut po horyzont.",
              "na każdym aucie w korku", "dlatego", ak=1, gag=1),
            w("mia_uslugi", br=1, op="podstawa słupka kolejkowego",
              opis="Bras staje w kolejce do okienka CUSTOMERS; strażnik grzecznie przestawia go do kolejki MENU i podaje chochlę."),
            o(n("t_towar", "gora", "Z", "szarp", "So the chef was never the customer. He's the merchandise, pinned to a map.",
                "Zbliżenie: kartograf przypina Brasa pinezką za fartuch do mapy, z metką na nitce; Bras w powietrzu dalej miesza w rondlu.",
                "pieczątka kartografa", "dlatego", br=1, st=1, ak=1, gag=1, pu=1), 0.5, "pinezka wbija się w mapę"),
            o(w("mia_glos", kw="And whoever pays the bill, the merchandise doesn't get a vote.", pu=1, p="a"), 0.5, "kurtyna, chochla spada obok urny"),
        ]),
        (5, "Człowiek od opon", [
            w("pay_nalezy"),
            o(w("pay_sprzedawca", p="u"), 0.5, "ramka zdjęcia stuka o ścianę"),
            w("kl_licznik"),
            w("kl_gotuje"),
            w("kl_spokoj"),
            o(w("mia_gora", kw="But he can't resign from the guide, any more than a mountain can resign from a map.", lacz="ale", p="u"), 0.5,
              "pinezka, echo po dolinie"),
            w("pay_plateau"),
            w("pay_linijki", kw="So look again at what those three stars say: stop, detour, special journey.", lacz="dlatego",
              opis="Archiwum: latarka trafia na starą stronę z trzema krótkimi linijkami; litery odklejają się z papieru i wyjeżdżają z kadru na "
                   "małych kołach."),
        ]),
        (5, "Payoff", [
            o(w("pay_wskazowki"), 1.4, "drogowskaz skrzypi i staje"),
            o(w("pay_swiatla", kw="There's been a tire hiding in plain sight in every single scene."), 0.3, "reflektory zapalają się po kolei"),
            w("pay_reklama"),
            niemy("koda_auto", "serpentyna", "PO", "jaz", 6.0,
                  "Noc: auto z samym kapeluszem za kierownicą bierze ostatni zakręt i staje pod jedynym oknem na płaskowyżu; na żwirze zostaje "
                  "ślad bieżnika pod same drzwi, a w oknie Bras sięga po talerz.", "jej ślad na żwirze, w środku kadru",
                  "silnik, żwir, dzwonek przy wejściu", br=1, st=1, ak=1, gag=1),
            niemy("uklon_opon", "scena", "PO", "stat", 10.0,
                  "Opony ze wszystkich scen wtaczają się na pustą scenę i kłaniają się w rzędzie przy dolnej krawędzi. Żadnych napisów: reszta kadru "
                  "to spokojne, czyste tło pod ekran końcowy YouTube.", "wszystkie, w ukłonie", "motyw końcowy", gag=1),
        ]),
    ],
    makro=("hak_pytanie", "pay_nalezy", "Why can't a chef say no to a company that sells tires?"),
    petle=[
        ("list_bras", "wol_tak", "Will the guide let him out?"),
        ("h1_droga", "h1_ksiazki", "How do you sell tires in a country without cars?"),
        ("f_jak", "m_sedzia", "Where does a free booklet get power over a chef?"),
        ("m_droga", "pay_wskazowki", "Why would a food critic measure stars in driving?"),
        ("list_talerz", "wol_rok", "Will he ever cook without fear of one bad plate?"),
        ("list_klienci", "t_towar", "If the book isn't for chefs, what are they to it?"),
        ("wol_cykl", "pow_dwie", "What happens when the next guide comes out?"),
        ("pow_dyrektor", "pay_nalezy", "Why did the guide change its mind?"),
        ("z_komu", "str_duchy", "Who are the people who judge?"),
        ("z_kto_placi", "mia_placa", "Who pays for all those dinners?"),
        ("kasa_po_co", "mia_placa", "Who will pick up the tab?"),
        ("t_trzynascie", "t_towar", "What exactly are the cities buying?"),
        ("kl_licznik", "mia_gora", "Can he get out for good, now that he's down to one?"),
        ("pay_plateau", "pay_wskazowki", "Why does everybody drive all the way up there?"),
    ],
    obietnica="wol_cykl", proby=["h2_cena", "kasa_zostaje", "mia_placa"], dowod="pay_reklama",
)

# ───────────────────────────── B · Four Months ─────────────────────────────
B = dict(
    kod="b", tytul="B · Four Months",
    podejscie="Film jest zegarem. Pierwsza połowa to jedna jesień: z kalendarza spadają miesiące, a odpowiedzi nie ma. W każdym miesiącu Bras "
              "zgaduje coś innego: kim są ci ludzie, kto siedzi przy stoliku, czemu milczą. Potem zegar rusza drugi raz, bo wolność ma termin.",
    mocne="najwięcej napięcia w pierwszej połowie: strach przed inspektorem pada wtedy, gdy Bras jeszcze naprawdę może być oceniony; dwa zegary "
          "dają najostrzejszy powrót („The permission lasted one year”)",
    slabe="hak już zdradził, że go wypuszczą, więc pytanie jest „dlaczego to tyle trwa”, a nie „czy”; na to źródła nie dają odpowiedzi",
    akty=[
        *HAK,
        (1, "Wrzesień", [
            *pula("list_bras", "list_ojciec", "list_salatka", "list_talerz", "list_post", "list_wolny", "list_biuro"),
            n("b_wrzesien", "kalendarz", "PP", "naj", "So he returned to his stove and waited.",
              "Ściana z kalendarzem na nitkach: Bras wiesza czapkę na SEPTEMBER, siada pod nim i splata ręce; kartka drży, ale nie spada.",
              "zegar nad kalendarzem ma jej ramę", "dlatego", br=1, st=1, gag=1, p="s"),
        ]),
        (1, "Październik: kto właściwie milczy", [
            n("b_pazdziernik", "kalendarz", "D", "szarp", "October went by without a decision.",
              "Detal: kartka OCTOBER odrywa się, spada i przykrywa stos poprzednich; Bras łapie ją i sprawdza, czy na odwrocie nic nie ma.",
              "rama zegara nad kalendarzem", "ale", br=1, st=1, ak=1, gag=1),
            n("b_kto", "sortownia", "PO", "pan", "But the people keeping him waiting had once been the ones with nobody to write to.",
              "Sortownia nocą: listonosz szuka listu od przewodnika, zagląda do worków i wpada w worek z datą 1900; światło przechodzi w sepię.",
              "koło wózka z listami", "ale", br=1, st=1, ak=1, gag=1),
            w("h1_droga", kw="There were hardly any drivers in France to read a guide for drivers.", lacz="dlatego"),
            *od_do("h1_auta", "h1_guma"),
        ]),
        (1, "Listopad: kto siedzi przy stoliku", [
            n("b_listopad", "kalendarz", "PŚ", "szarp", "By November, he still couldn't tell who was sitting in his own dining room.",
              "Kartka NOVEMBER spada Brasowi na twarz i zostaje jak maska; przez dwie dziury na oczy patrzy na salę.",
              "rama zegara nad kalendarzem", "ale", br=1, st=1, ak=1, gag=1),
            w("str_winni", kw="So everybody in there looked guilty to him."),
            w("str_para", kw="Was it the man eating alone, or the couple who whispered after every bite?"),
            w("str_sasiedzi", kw="Not that he'd ever know: one former inspector says even his neighbors never did.", lacz="ale"),
            w("str_klamstwo"),
            w("str_300", kw="On average, an inspector eats three hundred meals like this a year.", lacz="ale"),
            w("list_wizyty", kw="And two or three of those meals, every year, were his.", br=1, lacz="dlatego",
              opis="Jeden stolik w stożku światła: gość w kapeluszu kroi mięso; światło gaśnie i zapala się, a krzesło jest puste, tylko się buja."),
        ]),
        (1, "Grudzień: książka, która umie milczeć", [
            w("czek_zima", kw="Snow came, December came, and the book still kept quiet."),
            w("h2_milczy", kw="But it had learned to do that long ago, thanks to a wobbly table.", lacz="ale"),
            w("h1_warsztat", kw="The story goes that a tire shop was using the free guides to prop up its workbench.", lacz="dlatego"),
            w("h1_szacunek"),
            *pula("h2_reklamy", "h2_cena"),
            w("h2_obiad", kw="What readers really wanted to know, it turned out, was where to eat.", lacz="dlatego"),
            *pula("h2_gwiazdka", "h2_nadawca"),
        ]),
        (2, "Styczeń: odpowiedź", [
            w("wol_nikt"),
            w("wol_tak"),
            w("wol_trudno"),
            n("b_drugi_zegar", "kalendarz", "PO", "odj", "But the guide comes out every year, so a second clock had just started ticking.",
              "Bras z ulgą zdejmuje pusty kalendarz ze ściany; pod nim wisi drugi, nowy i gruby, i sam zrzuca pierwszą kartkę.",
              "rama zegara nad kalendarzem", "ale", br=1, st=1, ak=1, gag=1),
            w("wol_rok"),
            w("wol_obietnica"),
        ]),
        (3, "Rachunek", [
            w("kasa_rachunek", kw="It was a strange book to be so stubborn, because it wasn't even making money.", lacz="ale"),
            *od_do("kasa_strata", "kasa_po_co"),
        ]),
        (3, "Dwanaście kartek później", [
            w("pow_dyrektor"),
            n("b_pozwolenie", "kalendarz", "Z", "szarp", "He had waited four months for permission to leave. The permission lasted one year.",
              "Zbliżenie: ostatnia kartka drugiego kalendarza odrywa się; pod nią zamiast ściany jest strona przewodnika z jego nazwiskiem.",
              "rama zegara nad kalendarzem", "dlatego", br=1, st=1, ak=1, pu=1),
            w("pow_dwie"),
            *od_do("pow_alzacja", "pow_laska"),
        ]),
        (4, "Trzy linijki", od_do("pay_linijki", "pay_sprzedawca")),
        (4, "Kto płaci", od_do("mia_placa", "mia_gora")),
        (4, "Następne wydanie", [
            w("kl_licznik"),
            n("b_nastepne", "kalendarz", "PP", "stat", "But a new guide comes out every year, so the clock never really stops.",
              "Kalendarz bez kartek, sama rama; Bras wiesza na niej ścierkę i wychodzi do kuchni, a rama zegara tyka dalej.",
              "rama zegara, tyka dalej", "ale", br=1, st=1, ak=1, gag=1),
            *od_do("kl_spokoj", "kl_koniec"),
        ]),
    ],
    makro=("hak_pytanie", "pay_nalezy", "Why can't a chef say no to a company that sells tires?"),
    petle=[
        ("list_talerz", "wol_rok", "Will he ever cook without fear of one bad plate?"),
        ("list_biuro", "wol_tak", "Why does the answer take so long?"),
        ("b_kto", "h1_ksiazki", "How do you sell tires in a country without cars?"),
        ("b_listopad", "list_wizyty", "Who is sitting in his dining room?"),
        ("h2_milczy", "pay_reklama", "What is this book keeping quiet about?"),
        ("h1_warsztat", "h2_cena", "What happens to a free book nobody respects?"),
        ("h2_nadawca", "pay_nalezy", "Can a star be sent back at all?"),
        ("b_drugi_zegar", "b_pozwolenie", "What happens when the second clock runs out?"),
        ("wol_obietnica", "pay_trzy", "What do the three short lines say?"),
        ("kasa_rachunek", "kasa_zostaje", "Will the losses kill the guide?"),
        ("kasa_po_co", "pay_reklama", "What other job is the book doing?"),
        ("pow_dyrektor", "pay_nalezy", "Why did the guide change its mind?"),
        ("pow_laska", "mia_uslugi", "Does the guide answer to anyone at all?"),
        ("mia_placa", "mia_gora", "If cities pay, who is the guide really for?"),
        ("kl_auto", "kl_koniec", "Who is driving up to the restaurant?"),
    ],
    obietnica="wol_obietnica", proby=["h2_cena", "kasa_zostaje", "mia_placa"], dowod="pay_reklama",
)

# ───────────────────────────── C · Table for One ─────────────────────────────
C = dict(
    kod="c", tytul="C · Table for One",
    podejscie="Po haku wsiadamy do auta z kimś, kogo Bras nigdy nie pozna: z inspektorem bez twarzy. Jedziemy z nim do restauracji, poznajemy "
              "zasady jego pracy i ludzi, którzy ją wymyślili. Na końcu okazuje się, że najważniejszy był nie kucharz ani inspektor, tylko auto.",
    mocne="najbardziej filmowy i najdalszy od konkurencji: kapelusz bez twarzy prowadzi widza od pierwszej minuty, a payoff z autem sam wynika z "
          "podróży; ostatnie auto na wzgórzu ma najmocniejsze znaczenie",
    slabe="Bras dostaje imię najpóźniej; kapelusz to postać wymyślona, a relacje, na których stoi, pochodzą od dwojga byłych "
          "inspektorów pracujących w USA, nie u Brasa; widz może to skleić w jedną osobę",
    akty=[
        *HAK,
        (1, "Człowiek bez twarzy", [
            n("c_wstep", "auto", "PP", "naj", "To answer that, follow the one person he could never recognize.",
              "Wnętrze auta w deszczu: za kierownicą kapelusz, płaszcz i rękawiczki, w środku nikogo; wycieraczka zmywa z szyby napis INSPECTOR.",
              "zapasowa na tylnym siedzeniu, zapięta pasem", "dlatego", br=1, st=1, ak=1, gag=1),
            w("str_sasiedzi", lacz="dlatego"),
            w("str_klamstwo"),
            w("str_300", kw="On average, an inspector eats three hundred restaurant meals a year.", lacz="ale"),
            n("c_walizka", "domki", "D", "szarp", "Another former inspector spent three weeks of every month on the road.",
              "Detal: walizka na ganku sama się zamyka, dostaje nalepkę za nalepką i odjeżdża na kółkach; kapelusz biegnie za nią.",
              "huśtawka w ogródku", "dlatego", ak=1, gag=1),
            w("list_bras", kw="One such road led up to a lonely French plateau, and a chef named Sébastien Bras.", lacz="dlatego"),
        ]),
        (1, "Stolik dla jednej osoby", [
            w("list_wizyty", kw="Two or three times a year, he was inspected, and he never knew when.", lacz="ale"),
            w("list_salatka", kw="His family's famous salad has up to sixty ingredients, and it changes every day."),
            w("list_talerz"),
            w("str_winni", kw="So every night, everybody in the room looked guilty."),
            w("str_para", kw="Was it the man eating alone, or the couple who whispered after every bite?"),
            w("list_post", kw="So he announced that he was opening a new chapter, without the guide and its visitors."),
            w("list_biuro"),
            w("list_klienci"),
        ]),
        (1, "Kto wymyślił tę pracę", [
            *pula("h1_droga", "h1_auta", "h1_ksiazki", "h1_srodek", "h1_guma", "h1_warsztat", "h1_szacunek"),
        ]),
        (1, "Bez odpowiedzi", [
            w("czek_nerwy"),
            w("czek_zima"),
        ]),
        (1, "Jeść po cichu", [
            *od_do("h2_milczy", "h2_obiad"),
            w("h2_inspektor", kw="So the brothers invented our man in the hat: somebody who eats in secret and reports back.",
              opis="Zbliżenie: André zakłada kapelusz na pusty płaszcz, płaszcz wstaje, kłania się i idzie na obiad."),
            *pula("h2_gwiazdka", "h2_nadawca"),
        ]),
        (2, "Wolny stolik", [
            *od_do("wol_nikt", "wol_trudno"),
            w("wol_rok"),
            w("wol_obietnica"),
        ]),
        (3, "Duch z rachunkiem", [
            w("str_wizytowka", kw="Some inspectors used to leave a business card, to show they weren't ghosts."),
            w("str_duchy"),
            *od_do("kasa_rachunek", "kasa_po_co"),
        ]),
        (3, "Z powrotem", od_do("pow_dyrektor", "pow_laska")),
        (4, "Trzy linijki", [
            *od_do("pay_linijki", "pay_wskazowki"),
            n("c_kierowca", "auto", "Z", "naj", "So the man in the hat was never there for the chef, but for the next driver.",
              "Zbliżenie: kapelusz zjeżdża na pobocze, wychyla się przez okno i podaje mapę następnemu autu; w tym aucie też siedzi kapelusz.",
              "zapasowa na tylnym siedzeniu, już bez pasa", "dlatego", st=1, gag=1, ak=1),
            *od_do("pay_guma", "pay_sprzedawca"),
        ]),
        (4, "Kto płaci", od_do("mia_placa", "mia_gora")),
        (4, "Auto pod górę", od_do("kl_licznik", "kl_koniec")),
    ],
    makro=("hak_pytanie", "pay_nalezy", "Why can't a chef say no to a company that sells tires?"),
    petle=[
        ("c_wstep", "c_kierowca", "Who is the man in the hat, and whom does he work for?"),
        ("list_talerz", "wol_rok", "Will he ever cook without fear of one bad plate?"),
        ("list_biuro", "wol_tak", "Will the guide let him go?"),
        ("list_klienci", "pay_wskazowki", "If the book isn't for chefs, what does it want from them?"),
        ("h1_droga", "h1_ksiazki", "How do you sell tires in a country without cars?"),
        ("h1_warsztat", "h2_cena", "What happens to a free book nobody respects?"),
        ("h2_milczy", "pay_reklama", "What is this book keeping quiet about?"),
        ("h2_nadawca", "pay_nalezy", "Can a star be sent back at all?"),
        ("wol_obietnica", "pay_trzy", "What do the three short lines say?"),
        ("kasa_rachunek", "kasa_zostaje", "Will the losses kill the guide?"),
        ("kasa_po_co", "pay_reklama", "What other job is the book doing?"),
        ("pow_dyrektor", "pay_nalezy", "Why did the guide change its mind?"),
        ("pow_laska", "mia_uslugi", "Does the guide answer to anyone at all?"),
        ("mia_placa", "mia_gora", "If cities pay, who is the guide really for?"),
        ("kl_auto", "kl_koniec", "Is it the man in the hat again?"),
    ],
    obietnica="wol_obietnica", proby=["h2_cena", "kasa_zostaje", "mia_placa"], dowod="pay_reklama",
)

WARIANTY = {"a": A, "b": B, "c": C}
