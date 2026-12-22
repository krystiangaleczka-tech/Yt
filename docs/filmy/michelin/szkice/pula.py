"""Wspólna pula ujęć szkiców filmu o Brasie i przewodniku Michelin. Warianty A, B, C (warianty.py) biorą z niej ujęcia i zmieniają kolejność.

Fakty i źródła: ../KARTA.md, sekcja 2. Zasady reżysera (22.12.2026): bez tezy na otwarciu, bez udawanego odkrycia, że to firma od opon,
lata 1900–1926 najwyżej 90 s, strata w czasie przeszłym, opona stoi w tle każdej sceny aż do payoffu (pole `op`).
W kadrze bez logo, bez ludzika, bez czerwonej okładki i bez kształtu gwiazdki przewodnika: gwiazdy są zwykłe, pięcioramienne, z papieru.
"""

KADRY = {"PO", "PP", "PŚ", "Z", "D"}

# klucz: (sceneria, podejście i paleta, plener?)
MIEJSCA = {
    "kuchnia_serwis": ("Kuchnia Brasa", "1 · pełny serwis, stal, miedź, para na ciemnym tle", False),
    "kuchnia_noc": ("Kuchnia Brasa", "2 · po zamknięciu, jedna lampa, chłodny błękit stali", False),
    "kuchnia_rano": ("Kuchnia Brasa", "3 · spokojny poranek, słońce i zioła w pęczkach", False),
    "talerz": ("Kuchnia Brasa", "detal · biały talerz na czarnym blacie", False),
    "sala_pelna": ("Sala jadalna", "1 · pełna sala, bordo i złoto świec", False),
    "sala_jeden": ("Sala jadalna", "2 · jeden stolik w stożku światła, reszta w mroku", False),
    "sala_okno": ("Sala jadalna", "3 · wielkie okno na płaskowyż, szałwia i popołudnie", False),
    "drzwi": ("Drzwi restauracji", "sień nocą, szpara światła pod drzwiami", False),
    "zaluzje": ("Miasto", "1 · uliczka restauracji o zmierzchu, żaluzje i szyldy", True),
    "ratusz": ("Miasto", "2 · plac przed ratuszem, chorągiewki, południe", True),
    "plat_swit": ("Płaskowyż Aubrac", "1 · świt, mgła, szałwiowa zieleń", True),
    "plat_ochra": ("Płaskowyż Aubrac", "2 · zachód w ochrze, samotny dom na wzgórzu", True),
    "plat_zima": ("Płaskowyż Aubrac", "3 · śnieg, dom z jednym żółtym oknem", True),
    "serpentyna": ("Droga", "3 · noc, serpentyna pod restaurację, światła auta", True),
    "droga1900": ("Droga", "1 · kredowy trakt, 1900, pył i zieleń butelkowa", True),
    "drogowskazy": ("Droga", "2 · rozstaje z trzema drogowskazami, czyste niebo", True),
    "auto": ("Droga", "wnętrze auta, deszcz na szybie", False),
    "gora": ("Góra i mapa", "wielka mapa, z której wystaje prawdziwa góra", True),
    "biuro_okienko": ("Biuro przewodnika", "1 · okienko podawcze, dzień, kremowe segregatory", False),
    "biuro_ksiegowy": ("Biuro przewodnika", "2 · pokój rachunków, zielona lampa", False),
    "biuro_dyrektor": ("Biuro przewodnika", "3 · korytarz z drzwiami dyrektora, poranek", False),
    "archiwum": ("Archiwum", "regał z rocznikami, sepia, jeden snop światła", False),
    "gablota": ("Archiwum", "gablota muzealna, zimne światło", False),
    "drukarnia": ("Drukarnia", "prasa i stosy książek, granat i papierowa biel", False),
    "garaz": ("Garaż", "warsztat około 1919 r., smar, bursztynowa lampa", False),
    "wozownia": ("Garaż", "wozownia przy willi, 1900, kurz w słońcu", False),
    "mapa1900": ("Góra i mapa", "ściana z mapą Francji, 1900, lampa naftowa", False),
    "mapa_usa": ("Góra i mapa", "stół z mapą Ameryki, jasna sala konferencyjna", False),
    "teksas": ("Miasto", "3 · bulwar z szyldami w złotej godzinie", True),
    "ulica26": ("Miasteczko", "rynek z bistrami, 1926, poranek", True),
    "bistro26": ("Miasteczko", "wnętrze bistra, 1926, kraciaste obrusy", False),
    "domki": ("Przedmieście", "rząd domków inspektora, wieczór, zraszacze", True),
    "scena": ("Cała scena teatru", "widać kulisy, nitki i wszystkie dekoracje naraz", False),
    "kalendarz": ("Kalendarz", "ściana z kalendarzem na nitkach, światło zmienia porę roku", False),
    "sortownia": ("Poczta", "sortownia listów nocą, taśmy i worki", False),
}

PULA = {}


def u(k, m, kadr, ruch, kw, opis, op, lacz="", *, br=0, hi=0, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u"):
    """op: gdzie stoi opona; lacz: 'ale' / 'dlatego'; br: Bras w kadrze albo w kwestii; hi: lata 1900–1926; st stawka, ak akcja,
    pow_ powaga, pu puenta, ci celowa cisza, p pauza (u zwykła, b beat, s scena, a akt)."""
    assert kadr in KADRY and m in MIEJSCA and k not in PULA, k
    PULA[k] = dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, op=op, lacz=lacz, br=br, hi=hi, st=st, ak=ak, gag=gag, pow=pow_,
                   pu=pu, ci=ci, p=p)


# ── Hak: brzmienie zatwierdzone przez reżysera 22.12.2026, takie samo w A, B i C ──
u("hak_gwiazdy", "kuchnia_serwis", "PP", "naj", "This chef has three stars, the highest honor a restaurant can get.",
  "Kuchnia w parze: kucharz dźwiga na nitkach trzy gwiazdy większe od niego i jedną ręką próbuje mieszać sos; kolana mu się uginają, więc "
  "siada.", "siada na niej jak na taborecie", br=1, ak=1, gag=1)
u("hak_prosba", "talerz", "D", "naj", "But he's asking a tire company to take them back.",
  "Detal: nóż odcina trzy nitki, dłonie składają gwiazdy na pół i wciskają do koperty z adresem TIRE COMPANY; róg gwiazdy wystaje.",
  "koperta stoi oparta o jej bieżnik", "ale", br=1, st=1, ak=1)
u("hak_talerze", "sala_pelna", "PO", "pan", "Because any of today's five hundred plates could be the one its inspectors judge.",
  "Pełna sala: talerze suną po nitkach nad stolikami; na „inspectors” wszyscy goście naraz zasłaniają twarze kartami dań, a nad kartami "
  "zostają same oczy.", "oprawia lustro nad kominkiem", "dlatego", br=1, st=1, gag=1, ak=1)
u("hak_wolny", "plat_swit", "PŚ", "stat", "So they let him out.",
  "Świt nad płaskowyżem: kucharz stoi przed domem bez nitek i pierwszy raz oddycha do końca; czapka sama się prostuje.",
  "leży w trawie jako kwietnik", "dlatego", br=1)
u("hak_powrot", "kuchnia_noc", "Z", "szarp", "But a year later he's back in the book, with two stars he didn't want.",
  "Nocna kuchnia, zbliżenie: dwie gwiazdy spadają z sufitu na blat, brzęk; trzecia nitka zwisa pusta i kiwa się kucharzowi przed nosem.",
  "wisi na haku między patelniami", "ale", br=1, st=1, ak=1)
u("hak_zaluzje", "zaluzje", "PO", "jaz", "Other chefs got out by closing their restaurants. He just wanted to keep cooking.",
  "Uliczka o zmierzchu: kucharze wieszają CLOSED, żaluzje zatrzaskują się jedna po drugiej jak domino; w ostatnim oknie on dalej miesza "
  "w garnku.", "stoi pod szyldem jako stojak na rowery", "ale", br=1, st=1, ak=1, gag=1)
u("hak_pytanie", "drzwi", "Z", "naj", "So why can't a chef say no to a company that sells tires?",
  "Kucharz zamyka drzwi na klucz i łańcuch; szparą pod nimi wsuwa się papierowa gwiazda. Na nitkach zjeżdża tytuł filmu (krój własny).",
  "blokuje drzwi zamiast krzesła", "dlatego", br=1, st=1, ak=1, gag=1, ci=1)

# ── List, wrzesień 2017 ──
u("list_bras", "plat_ochra", "PO", "naj", "His name is Sébastien Bras, and his restaurant sits alone on a high plateau in France.",
  "Zachód: mały dom ze szkła na wielkim pustym wzgórzu, podpis SÉBASTIEN BRAS; krowa zagląda przez okno do karty dań.",
  "huśtawka na jedynym drzewie", "dlatego", br=1, gag=1)
u("list_ojciec", "kuchnia_rano", "PP", "pan", "His father had won the third star, so he'd inherited the pressure along with the kitchen.",
  "Ojciec zdejmuje z haka ciężki pęk gwiazd i zakłada go synowi na szyję jak medal; syn schodzi o pół metra w dół. Zawieszka „1999”.",
  "leży pod nogą krzywego stołu", "dlatego", br=1, st=1, gag=1, ak=1)
u("list_salatka", "talerz", "D", "stat", "The family's famous salad has up to sixty ingredients, and it changes every day.",
  "Detal: pęseta układa listek na talerzu, na którym leży ich już kilkadziesiąt; ostatni kwiatek kichnięciem zdmuchuje pół sałatki.",
  "odbija się w srebrnej pokrywie", "dlatego", br=1, ak=1, gag=1)
u("list_talerz", "sala_pelna", "PŚ", "naj", "But a single bad plate, he said, could cost him his reputation.",
  "Kelner niesie jeden talerz przez całą salę po linie jak akrobata; sala wstrzymuje oddech, świece przygasają.",
  "oprawia lustro nad kominkiem", "ale", br=1, st=1, ak=1)
u("list_wizyty", "sala_jeden", "PO", "naj", "Inspectors came two or three times a year, and they never said when.",
  "Jeden stolik w stożku światła, przy nim gość bez twarzy, w kapeluszu; światło gaśnie i zapala się, a krzesło jest puste, tylko się buja.",
  "podstawa parasola przy drzwiach", "dlatego", br=1, st=1, ak=1)
u("list_post", "kuchnia_noc", "PP", "naj", "So he announced that he was opening a new chapter, without the guide.",
  "Zawieszka „SEPTEMBER 2017”: Bras wyrywa z grubej książki jedną stronę, swoją, i przypina ją do drzwi lodówki obok listy zakupów.",
  "wisi na haku między patelniami", "dlatego", br=1, st=1, ak=1)
u("list_wolny", "sala_okno", "Z", "naj", "He might be less famous, he said, but at least he'd feel free.",
  "Zbliżenie przy wielkim oknie: Bras zdejmuje z szyi ciężką nitkę i patrzy na ślad, jaki zostawiła; za szybą przelatuje ptak.",
  "za szybą, jako kwietnik w trawie", "dlatego", br=1)
u("list_biuro", "biuro_okienko", "PP", "pan", "But the guide wasn't sure what to do with a request like that.",
  "Okienko podawcze: urzędnik obraca kopertę, przymierza ją do przegródek STARS IN, STARS IN, STARS IN; przegródki RETURNS nie ma.",
  "przycisk do papierów wielkości biurka", "ale", br=1, st=1, gag=1)
u("list_klienci", "biuro_okienko", "Z", "naj", "Because the book, it said, isn't meant for restaurateurs. It's meant for customers.",
  "Urzędnik wychyla się z okienka, wskazuje palcem ponad ramieniem kucharza: za nim czeka długa kolejka ludzi w rękawiczkach do jazdy.",
  "przycisk do papierów wielkości biurka", "dlatego", br=1, pu=1, p="s")

# ── Lata 1900–1926, blok pierwszy ──
u("h1_droga", "droga1900", "PO", "odj", "But when that book was born, there were hardly any customers to write it for.",
  "Zawieszka „FRANCE, 1900”: pusty kredowy trakt po horyzont, dwaj bracia z wózkiem książek; mija ich ślimak.",
  "koło ich wózka", "ale", hi=1, gag=1)
u("h1_auta", "droga1900", "PP", "jaz", "Two brothers named Michelin made tires, and France had fewer than three thousand cars.",
  "Jedyne auto na drodze kaszle, staje i kicha dymem; bracia (podpisy ANDRÉ, ÉDOUARD) biegną za nim z książką.",
  "na aucie i na ramieniu Édouarda", "dlatego", hi=1, st=1, ak=1, gag=1)
u("h1_ksiazki", "drukarnia", "PŚ", "jaz", "So they printed thirty-five thousand guides and gave them away, twelve for every car.",
  "Prasa wypluwa książki; kierowca wyciąga rękę po jedną, a na kolana spada mu dwanaście, auto siada na osiach.",
  "koło zamachowe prasy", "dlatego", hi=1, ak=1, gag=1)
u("h1_srodek", "droga1900", "D", "naj", "Inside were hotels, mechanics, and how to change a tire, so people would drive farther.",
  "Detal: książka rozkłada się w papierową makietę: hotelik, mechanik, a na końcu droga, która wyjeżdża poza kadr.",
  "leży na stronie jako rysunek", "dlatego", hi=1, ak=1)
u("h1_guma", "drukarnia", "D", "stat", "Because every extra mile wore away a little more rubber.",
  "Detal: opona toczy się po mapie i z każdym centymetrem jest cieńsza; na końcu zostaje obrączka, którą André wsuwa na palec.",
  "sama gra główną rolę", "dlatego", hi=1, ak=1, gag=1)
u("h1_warsztat", "garaz", "PP", "naj", "But the story goes that a tire shop was using the guides to prop up a workbench.",
  "Garaż: krzywy stół stoi równo dzięki trzem książkom; André wyciąga jedną, stół przechyla się, a narzędzia zjeżdżają mechanikowi na stopę.",
  "stos pod ścianą", "ale", hi=1, st=1, ak=1, gag=1)
u("h1_szacunek", "garaz", "Z", "naj", "So André Michelin decided that people only respect what they pay for.",
  "Zbliżenie: André zdmuchuje z okładki wióry i ołówkiem dopisuje cenę; mechanik wyciąga z kieszeni guzik zamiast monety.",
  "stos pod ścianą", "dlatego", hi=1, gag=1, pu=1, p="s")

# ── Bras czeka ──
u("czek_nerwy", "kuchnia_serwis", "PŚ", "naj", "But Bras was paying with his nerves, and the guide still hadn't answered.",
  "Serwis w pełnym biegu: dzwoni telefon, cała kuchnia zastyga z łyżkami w górze; to budzik do jajek.", "taboret przy kuchence", "ale",
  br=1, st=1, ak=1, gag=1)
u("czek_gosc", "sala_okno", "PP", "pan", "So until it did, any guest at any table could still be the one.",
  "Bras patrzy przez okrągłe okienko w drzwiach; każdy gość, którego mija kamera, właśnie coś zapisuje: krzyżówka, rachunek, list miłosny.",
  "rama okrągłego okienka", "dlatego", br=1, st=1, gag=1)
u("czek_zima", "plat_zima", "PO", "odj", "Autumn turned to snow up there, and the book still kept quiet.",
  "Płaskowyż w śniegu: listonosz brnie pod górę do skrzynki, zagląda do środka, wzrusza ramionami i zjeżdża w dół na torbie.",
  "sanki dzieci przed domem", "ale", br=1, st=1, gag=1, p="s")

# ── Lata 1900–1926, blok drugi ──
u("h2_milczy", "archiwum", "PO", "naj", "But then, keeping quiet was something this book had learned long ago.",
  "Regał z rocznikami w snopie światła: jedna książka szepcze, archiwista ucisza ją palcem; książka zamyka się z obrazą.",
  "koło drabiny przy regale", "dlatego", hi=1, gag=1)
u("h2_reklamy", "drukarnia", "PP", "pan", "Its early editions had been partly paid for by advertisers.",
  "Rozłożona strona większa od człowieka: rowery, auta, lampy i wąsaci sprzedawcy krzyczą z ramek jeden przez drugiego.",
  "koło zamachowe prasy", "ale", hi=1, gag=1)
u("h2_cena", "drukarnia", "PŚ", "szarp", "But once people had to pay seven francs for it, the brothers threw the advertisements out.",
  "Édouard przybija cenę 7 FRANCS, a André otwiera okno i wyrzuca krzyczące ramki jedną po drugiej; ostatni sprzedawca trzyma się framugi.",
  "koło zamachowe prasy", "ale", hi=1, st=1, ak=1, gag=1)
u("h2_sama", "archiwum", "D", "stat", "That left a book that had to be worth the money all by itself.",
  "Detal: chuda, pusta książka na ladzie, obok siedem monet; monety powoli odsuwają się od książki.", "okrągły dzwonek na ladzie, w miniaturze",
  "dlatego", hi=1, st=1, gag=1)
u("h2_obiad", "bistro26", "PP", "naj", "But what readers really wanted to know was where to eat.",
  "Bistro: kierowca w goglach omija strony z hotelami i mechanikami, przystawia nos do działu z restauracjami i zaczyna go lizać.",
  "przewieszona przez oparcie krzesła", "ale", hi=1, gag=1)
u("h2_inspektor", "bistro26", "Z", "naj", "So the brothers hired people to eat in secret and report back.",
  "Zbliżenie: za gazetą z wyciętymi dziurami na oczy pracuje widelec; gazeta przeżuwa i kiwa z uznaniem.",
  "okrągły cień na ścianie, od koła przed oknem", "dlatego", hi=1, gag=1)
u("h2_gwiazdka", "ulica26", "PO", "odj", "That's how forty-six restaurants got a small star beside their names in 1926.",
  "Rynek o poranku: na szyldy spadają z nitek małe gwiazdy; kucharze wychodzą w szlafrokach i patrzą w niebo, skąd to leci.",
  "wystawiona przed garażem na rogu", "dlatego", hi=1, ak=1, gag=1)
u("h2_nadawca", "ulica26", "D", "naj", "But the star didn't come with a return address.",
  "Detal: kucharz odwraca gwiazdę, szuka nadawcy; z tyłu jest tylko nitka, która idzie w górę, poza kadr.",
  "odbija się w szybie bistra", "ale", hi=1, st=1, pu=1, p="s")

# ── Wolny, styczeń 2018 ──
u("wol_nikt", "plat_zima", "PP", "naj", "So no three-star chef in France had ever simply asked to leave and stayed open.",
  "Śnieg: Bras stoi sam na środku białego pola, za nim ani jednego śladu stóp prócz jego własnych; krowa kiwa mu z daleka.",
  "sanki oparte o płot", "dlatego", br=1, st=1, gag=1)
u("wol_tak", "biuro_okienko", "D", "szarp", "But after four months, the guide gave in and left him out.",
  "Zawieszka „JANUARY 2018”: nożyczki wycinają z wielkiej strony jeden mały prostokąt; w książce zostaje dziura w kształcie domku.",
  "przycisk do papierów, na którym leży strona", "ale", br=1, st=1, ak=1)
u("wol_trudno", "biuro_okienko", "PŚ", "stat", "It's difficult, it said, to keep a restaurant that doesn't wish to be there.",
  "Urzędnik podaje przez okienko gumkę do ścierania na srebrnej tacy; Bras ściera swoje nazwisko, a urzędnik zdmuchuje okruszki.",
  "przycisk do papierów wielkości biurka", "dlatego", br=1, ak=1, gag=1)
u("wol_rok", "kuchnia_rano", "PP", "pan", "So for a whole year he cooked without wondering who was watching.",
  "Słońce, zioła, cisza: Bras próbuje sosu, dosypuje szczyptę i pierwszy raz uśmiecha się do garnka, nie do drzwi.",
  "stoi w niej doniczka z miętą", "dlatego", br=1)
u("wol_obietnica", "archiwum", "Z", "naj", "But the reason he'd be back was already printed in that book, in three short lines.",
  "Archiwum: światło latarki ślizga się po starej stronie i zatrzymuje na trzech krótkich linijkach; zanim je przeczytamy, latarka gaśnie.",
  "koło drabiny przy regale", "ale", br=1, st=1, ak=1, pu=1, p="a")

# ── Strach: kto ocenia ──
u("str_linijki", "sala_jeden", "PP", "naj", "Its inspectors decide who gets which line, and hardly anyone ever meets an inspector.",
  "Stożek światła, przy stoliku kapelusz i płaszcz; kelner podnosi kapelusz, a pod nim jest drugi kapelusz.", "podstawa parasola przy drzwiach",
  "dlatego", st=1, ak=1, gag=1)
u("str_sasiedzi", "domki", "PO", "jaz", "One former inspector says even his neighbors never knew what he did.",
  "Przedmieście: mężczyzna wraca z teczką, a sąsiedzi nad żywopłotem licytują się tabliczkami SPY?, DENTIST?, SPY!",
  "huśtawka w ogródku", "dlatego", gag=1, ak=1)
u("str_klamstwo", "domki", "PŚ", "naj", "He avoided friends who worked in restaurants, so he wouldn't have to lie to them.",
  "Znajomy w czapce kucharza macha z chodnika; mężczyzna wchodzi za krzak, a krzak na nitkach odchodzi z nim w bok.",
  "huśtawka w ogródku", "dlatego", st=1, gag=1, ak=1)
u("str_300", "auto", "D", "naj", "On average, an inspector eats three hundred of these meals a year.",
  "Detal: licznik kilometrów w aucie liczy obiady; na każdym przeskoku pasek kierowcy puszcza jedną dziurkę.",
  "zapasowa na tylnym siedzeniu, zapięta pasem", "ale", gag=1, ak=1)
u("str_winni", "sala_pelna", "PO", "pan", "So in a dining room like the one Bras runs, everybody looks guilty.",
  "Pełna sala: reflektor śledczy przesuwa się po stolikach; każdy, na kogo padnie, podnosi ręce, także pies.",
  "oprawia lustro nad kominkiem", "dlatego", br=1, st=1, gag=1)
u("str_para", "sala_okno", "Z", "naj", "Is it the man eating alone, or the couple who whisper after every bite?",
  "Zbliżenia w jednym ruchu kamery: samotny gość wącha widelec, para szepcze; oboje naraz odwracają się prosto do nas.",
  "rama okrągłego okienka w drzwiach", "dlatego", br=1, st=1, gag=1)
u("str_wizytowka", "sala_jeden", "D", "stat", "Some used to leave a business card, to show they weren't ghosts.",
  "Detal: na pustym talerzu leży wizytówka NOT A GHOST; kelner sięga po nią, a wizytówka przelatuje mu przez palce.",
  "podstawa parasola przy drzwiach", "ale", gag=1, ak=1)
u("str_duchy", "sala_jeden", "PŚ", "odj", "But that custom is gone, so now the ghosts don't even leave a card.",
  "Kelner czeka z tacą; świeca gaśnie, zapala się: talerz pusty i czysty, serwetka złożona, żadnej wizytówki. Kelner zagląda pod stół.",
  "podstawa parasola przy drzwiach", "ale", st=1, gag=1, p="s")

# ── Pieniądze, 2011 ──
u("kasa_rachunek", "biuro_ksiegowy", "PP", "naj", "But ghosts run up quite a bill.",
  "Pokój rachunków: przez drzwi wjeżdża rachunek z restauracji długi jak dywan i owija księgowego po szyję.",
  "fotel księgowego", "ale", gag=1, ak=1)
u("kasa_strata", "biuro_ksiegowy", "D", "szarp", "The guide was losing more than fifteen million euros a year by 2011.",
  "Detal: wykres na nitkach spada w dół, przebija blat i podłogę; z dziury wylatuje kurz.", "fotel księgowego", "dlatego", st=1, ak=1)
u("kasa_relikt", "gablota", "PŚ", "odj", "Consultants warned the company that it could end up as a relic.",
  "Gablota: konsultanci w garniturach przykrywają książkę szkłem i stawiają obok słupki ze sznurem; książka puka od środka.",
  "eksponat w sąsiedniej gablocie", "dlatego", st=1, gag=1, ak=1)
u("kasa_zostaje", "drukarnia", "PO", "jaz", "Closing it would have been the easy choice. But the company kept on printing.",
  "Drukarnia: dłoń zawisa nad wielką dźwignią STOP, cofa się i zamiast tego poleruje dźwignię rękawem; prasa rusza.",
  "koło zamachowe prasy", "ale", st=1, ak=1, gag=1, pu=1)
u("kasa_po_co", "archiwum", "Z", "naj", "And that only makes sense if the book was doing some other job.",
  "Archiwum: zegar pokazuje, że wszyscy wyszli; stara książka uchyla okładkę, rozgląda się i na palcach schodzi z półki.",
  "koło drabiny przy regale", "dlatego", st=1, gag=1, p="s")

# ── Powrót, styczeń 2019 ──
u("pow_dyrektor", "biuro_dyrektor", "PP", "naj", "But the guide got a new director, and months later it changed its mind.",
  "Zawieszka „SEPTEMBER 2018”: ktoś odkręca z drzwi starą tabliczkę DIRECTOR i przykręca identyczną; klamka zmienia stronę.",
  "wycieraczka przed drzwiami", "ale", st=1, ak=1, gag=1)
u("pow_dwie", "kuchnia_noc", "PŚ", "szarp", "So Bras was back in the guide, with two stars, and nobody was more surprised.",
  "Zawieszka „JANUARY 2019”: gwiazdy lądują w garnku, sos chlapie na lodówkę, na kartkę z wyrwaną stroną; Bras zakręca kran, choć nie leci.",
  "wisi na haku między patelniami", "dlatego", br=1, st=1, ak=1, gag=1)
u("pow_alzacja", "zaluzje", "PP", "naj", "That same day, a family in Alsace lost its third star after fifty-one years.",
  "Scena poważna: przed starą gospodą rodzina patrzy, jak nitka zabiera z szyldu jedną z trzech gwiazd; nikt się nie odzywa.",
  "oparta o ścianę gospody, w cieniu", "ale", st=1, pow_=1)
u("pow_watpliwosci", "sala_okno", "Z", "naj", "Bras called the decision contradictory, and said it had left him with doubts.",
  "Scena poważna: Bras przy wielkim oknie, na szybie odbijają się dwie gwiazdy, dokładnie na jego ramionach.",
  "za szybą, w trawie, prawie zarośnięta", "dlatego", br=1, st=1, pow_=1)
u("pow_presja", "kuchnia_noc", "D", "stat", "He felt the message was that a restaurant has no choice but to live under pressure.",
  "Scena poważna, detal: na ciężkiej pokrywie szybkowaru drży zawór; cicho, bez akcentu muzycznego.",
  "wisi w tle, nieostra", "dlatego", br=1, st=1, pow_=1, ci=1, p="b")
u("pow_laska", "drzwi", "PP", "odj", "What one director had allowed, the next could simply undo.",
  "Sień nocą: klucz w zamku obraca się sam, od zewnątrz; Bras stoi po naszej stronie i patrzy na klamkę.",
  "dalej blokuje drzwi, na nic", "dlatego", br=1, st=1, pow_=1, pu=1, p="s")

# ── Payoff ──
u("pay_linijki", "archiwum", "PŚ", "naj", "But look again at those three short lines.",
  "Archiwum: latarka znowu się zapala na tej samej stronie; litery odklejają się z papieru i wyjeżdżają z kadru na małych kołach.",
  "koło drabiny przy regale", "ale", st=1, ak=1)
u("pay_jedna", "drogowskazy", "PP", "jaz", "One star: a very good restaurant in its category.",
  "Rozstaje: wbija się pierwszy drogowskaz z jedną gwiazdą; auto grzecznie zwalnia obok niego.", "na aucie", "dlatego", ak=1, gag=1)
u("pay_dwie", "drogowskazy", "PŚ", "szarp", "Two stars: excellent cooking, worth a detour.",
  "Drugi drogowskaz wygina drogę jak makaron; auto skręca z trasy razem z asfaltem.", "na aucie", "ale", ak=1, gag=1)
u("pay_trzy", "drogowskazy", "PO", "odj", "Three stars: exceptional cuisine, worth a special journey.",
  "Trzeci drogowskaz rozwija drogę po horyzont, aż pod samotny dom na wzgórzu; pasażer wyrzuca przez okno wszystkie inne plany.",
  "na aucie, już cieńsza", "ale", br=1, ak=1, gag=1)
u("pay_wskazowki", "drogowskazy", "Z", "naj", "That isn't a grade for the chef. Those are driving directions.",
  "Zbliżenie: Bras odwraca drogowskaz, na którym wisiał jak medal; z drugiej strony jest strzałka. Cisza.", "za jego plecami, na aucie",
  "dlatego", br=1, st=1, pu=1, ci=1)
u("pay_guma", "droga1900", "D", "jaz", "Because the farther you drive for dinner, the faster your tires wear out.",
  "Ten sam kredowy trakt co w 1900 r., detal: opona toczy się po mapie i chudnie; na końcu mapy leży widelec.",
  "wreszcie w środku kadru", "dlatego", ak=1, gag=1)
u("pay_plateau", "plat_ochra", "PP", "naj", "And nobody ends up on a lonely plateau in southern France by accident.",
  "Turysta wysiada przed domem Brasa z miną, że to przypadek; za nim ciągnie się 600 km śladu opon. Krowa nie wierzy.",
  "huśtawka na jedynym drzewie, teraz w słońcu", "dlatego", br=1, gag=1)
u("pay_swiatla", "scena", "PO", "odj", "There's been a tire in every scene so far, and nobody said a word.",
  "Kamera odjeżdża na cały teatr: reflektory zapalają się po kolei i wyłuskują opony: taboret, rama lustra, huśtawka, fotel, koło prasy.",
  "wszystkie naraz, każda na swoim miejscu", "dlatego", ak=1, gag=1, pu=1)
u("pay_reklama", "scena", "PP", "naj", "The star is the best tire ad ever made, and it never mentions a tire.",
  "Na środek pustej sceny zjeżdża jedna papierowa gwiazda; reflektor za nią rzuca na kurtynę cień, i jest to cień opony.",
  "jako cień gwiazdy", "dlatego", pu=1, st=1)
u("pay_nalezy", "biuro_dyrektor", "PŚ", "naj", "The guide's director says a chef can't give his stars back, because they don't belong to him.",
  "Podpis GWENDAL POULLENNEC: dyrektor uprzejmie oddaje Brasowi kopertę z początku filmu; róg gwiazdy dalej wystaje.",
  "wycieraczka przed drzwiami, teraz oświetlona", "dlatego", br=1, st=1, ak=1)
u("pay_sprzedawca", "biuro_dyrektor", "Z", "naj", "And he should know: he started out at the company as a tire salesman.",
  "Zbliżenie: na ścianie za dyrektorem zdjęcie z młodości, on sam z wielką oponą pod pachą; dyrektor poprawia ramkę.",
  "na zdjęciu", "dlatego", gag=1, pu=1, p="s")

# ── Miasta płacą ──
u("mia_placa", "ratusz", "PO", "pan", "These days, tourism boards often pay to bring the guide to town.",
  "Plac przed ratuszem, orkiestra: burmistrz wręcza czek wielki jak drzwi, na tacy; orkiestra gra, zanim ktokolwiek zdąży coś zjeść.",
  "bęben orkiestry", "ale", st=1, ak=1, gag=1)
u("mia_uslugi", "ratusz", "PŚ", "naj", "But the guide says it's still a service for the end user, not for the industry.",
  "Kucharz staje w kolejce do okienka CUSTOMERS; strażnik grzecznie przestawia go do kolejki MENU i podaje chochlę.",
  "bęben orkiestry", "ale", ak=1, gag=1)
u("mia_glos", "biuro_okienko", "D", "stat", "So whoever pays the bill, the chef still doesn't get a vote.",
  "Detal urny do głosowania: wpada czek, wpada bilet parkingowy; chochla kucharza nie mieści się w szparze.",
  "przycisk do papierów wielkości biurka", "dlatego", st=1, gag=1, br=1)
u("mia_gora", "gora", "PO", "odj", "A restaurant can't resign from it any more than a mountain can resign from a map.",
  "Z wielkiej mapy wystaje góra z domem na szczycie; góra podaje kartografowi wypowiedzenie, on przybija je pinezką do jej zbocza.",
  "pieczątka kartografa", "dlatego", br=1, gag=1, ak=1, pu=1, p="s")

# ── Klamra ──
u("kl_licznik", "plat_zima", "PŚ", "naj", "Bras had three stars, asked for none, got two, and today he's down to one.",
  "Przed domem na nitkach zmieniają się tabliczki: 3, 0, 2, 1; Bras zamiata pod nimi śnieg i nie podnosi głowy.",
  "sanki oparte o płot, nikt ich już nie chowa", "ale", br=1, st=1, ak=1, gag=1)
u("kl_gotuje", "kuchnia_serwis", "PP", "pan", "But he's still up there, cooking for whoever walks through the door.",
  "Kuchnia w parze, jak w pierwszym ujęciu, tylko bez nitek: Bras miesza obiema rękami i podaje talerz prosto do nas.",
  "stoi obok kuchenki, on już na niej nie siada", "ale", br=1, ak=1)
u("kl_spokoj", "talerz", "D", "stat", "He's said he no longer worries about the stars, or the guide's strategies.",
  "Detal: pęseta kładzie na sałatce ostatni kwiatek; tym razem nikt nie kicha. Jeden listek ma kształt gwiazdy i ląduje w koszu.",
  "odbija się w srebrnej pokrywie", "dlatego", br=1, gag=1, ak=1)
u("kl_auto", "serpentyna", "PO", "jaz", "But tonight a car is climbing that hill, and nobody knows who's driving.",
  "Noc: dwa światła wspinają się serpentyną do jedynego okna na płaskowyżu; w oknie firanka odsuwa się o centymetr.",
  "na aucie, w świetle księżyca", "ale", br=1, st=1, ak=1, gag=1)
u("kl_moze", "serpentyna", "D", "naj", "It could be an inspector, or it could just be somebody hungry.",
  "Detal lusterka wstecznego: widać tylko kapelusz; z tylnego siedzenia burczy brzuch, kapelusz podskakuje.",
  "zapasowa na tylnym siedzeniu, zapięta pasem", "dlatego", st=1, gag=1)
u("kl_koniec", "serpentyna", "PP", "stat", "Because to find out if he's worth the journey, you still have to drive.",
  "Auto staje pod domem, światła gasną; na żwirze zostaje ślad bieżnika, który prowadzi pod same drzwi. Cisza, wyciemnienie.",
  "jej ślad na żwirze, w środku kadru", "dlatego", br=1, ci=1, p="a")
