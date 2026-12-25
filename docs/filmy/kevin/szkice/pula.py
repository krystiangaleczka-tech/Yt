"""Wspólna pula ujęć szkiców filmu o Kevinie w różnych krajach. Warianty A–C (warianty.py) biorą z niej ujęcia i zmieniają kwestie.

Fakty i źródła każdej kwestii: ../fakty.py (tabela: ../FAKTY.md).
Prawa: bez kadrów, plakatu i muzyki z filmu, bez twarzy aktorów. Telewizor stoi zawsze tyłem i świeci na widzów; film gra papierowa
KASETA (nasza postać: szpulki zamiast oczu, krótkie nogi, walizka z czterema dzwonkami). Dzwonki grają cztery nuty „Szczedryka”
(melodia Leontowycza, zm. 1921, domena publiczna; angielskich słów z 1936 r. nie używamy).
"""

KADRY = {"PO", "PP", "PŚ", "Z", "D", "TYT"}

# klucz: (sceneria, podejście i paleta, plener?)
MIEJSCA = {
    "zapowiedz": ("Zapowiedź", "skróty pięciu najmocniejszych ujęć na czarnym tle", False),
    "granica": ("Granica", "1 · okienko celnika, lampka, tysiąc pieczątek, miodowe drewno", False),
    "granica_noc": ("Granica", "2 · most graniczny nocą, śnieg, dwa szlabany naprzeciw siebie", True),
    "granica_swit": ("Granica", "3 · ten sam most o świcie, szlabany w górze, róż i błękit", True),
    "salon10": ("Polski salon", "1 · Wigilia 2010, biały obrus, dwanaście potraw, bursztyn świec", False),
    "salon95": ("Polski salon", "2 · 1995, meblościanka i kineskop, brąz i zieleń", False),
    "salon20": ("Polski salon", "3 · marzec 2020, dres, okno w dzień, chłodna szarość", False),
    "osiedle": ("Polska ulica", "1 · blokowisko nocą, sto okien mruga tym samym błękitem", True),
    "sklep_pl": ("Polska ulica", "2 · kolejka przed pustym sklepem, szary śnieg", True),
    "stacja": ("Telewizja", "1 · gabinet układania ramówki, magnesy na białej tablicy, jarzeniówka", False),
    "studio_hu": ("Telewizja", "2 · Budapeszt, dwa studia za jedną szybą, czerwień i zieleń", False),
    "kabina_ua": ("Telewizja", "3 · Kijów, kabina lektorska, korek i jedna żarówka", False),
    "kino_de": ("Niemcy", "1 · kino zimą 1991, kolejka pod daszkiem, neon malinowy", True),
    "porodowka": ("Niemcy", "2 · porodówka, rzędy łóżeczek, mięta i biel", False),
    "nauczyciele": ("Niemcy", "3 · pokój nauczycielski, kawa, czerwone długopisy, ochra", False),
    "klasa": ("Niemcy", "4 · klasa po lekcjach, jedna ławka w świetle, zgaszony granat", False),
    "podworko": ("Niemcy", "5 · szkolne podwórko, mokre liście, tornistry", True),
    "przychodnia": ("Niemcy", "6 · gabinet lekarski, tablica z literami, zimny turkus", False),
    "aula": ("Niemcy", "7 · aula uniwersytetu, togi, stare złoto", False),
    "lotnisko": ("Francja", "1 · płyta lotniska o świcie, samolot kołuje", True),
    "merostwo": ("Francja", "2 · okienko urzędu, kolejka wózków, krem i bordo", False),
    "biuro_fr": ("Francja", "3 · biuro na poddaszu w Paryżu, dachy za oknem, srebro", False),
    "parlament": ("Francja", "4 · sala obrad, purpurowe ławy", False),
    "budapeszt": ("Węgry", "1 · most nad Dunajem w śniegu, latarnie", True),
    "stol_hu": ("Węgry", "2 · rodzinny stół z makowcem bejgli, czerwona papryka", False),
    "patio_mx": ("Meksyk", "patio z papierowymi girlandami, róż i pomarańcz, noc", True),
    "balkon_it": ("Włochy", "podwórko studnia, pranie, żółte okna, letni wieczór jesieni", True),
    "salon_ro": ("Rumunia", "kuchnia w bloku, ścienny kalendarz, cynamon i granat", False),
    "sala_bg": ("Bułgaria", "wielka sala koncertowa w Sofii, ekran tyłem, orkiestra", False),
    "szpital_qc": ("Quebec", "korytarz szpitala, śnieg za szybą, lodowa mięta", False),
    "salon_br": ("Brazylia", "gorące święta, wiatrak, palma ze światełkami", False),
    "dom_cn": ("Chiny", "dziedziniec, czerwone lampiony, za wysoki próg", True),
    "hollywood": ("Ameryka", "1 · gabinet wytwórni, rolety, popiół i krem", False),
    "kino_usa": ("Ameryka", "2 · kino na przedmieściach w śniegu, kolejka, czerwień i złoto", True),
    "wytwornia21": ("Ameryka", "3 · 2021, szklany biurowiec, linia produkcyjna pudełek", False),
    "bazar": ("Ukraina", "1 · bazar w Kijowie, lata 90., stosy pirackich kaset, śnieg i błoto", True),
    "salon_ua": ("Ukraina", "2 · mieszkanie w Kijowie, dywan na ścianie, choinka noworoczna", False),
    "plan_ua": ("Ukraina", "3 · plan filmowy 2013, tekturowy dom, reflektory", False),
    "kijow24": ("Ukraina", "4 · ulica Kijowa zimą, zgaszone latarnie, granat i sadza", True),
    "ciemny_dom": ("Ukraina", "5 · mieszkanie bez prądu, lampka na baterie, małe ciepłe koło światła", False),
    "sala1916": ("Szczedryk", "1 · sala koncertowa w Kijowie, 1916, chór w cieniu, świece", False),
    "dom1921": ("Szczedryk", "2 · samotna chata w śniegu, 1921, jedno okno", True),
    "izba1921": ("Szczedryk", "3 · izba przed świtem, teatr cieni", False),
    "carnegie": ("Szczedryk", "4 · Nowy Jork, 1922, wielka estrada, złoto", False),
}

PULA = {}


def u(k, m, kadr, ruch, kw, opis, lacz="", *, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u", sec=None, bt=""):
    """lacz: 'ale' / 'dlatego' (test Retencji), st stawka, ak akcja, pow_ powaga, pu puenta, ci celowa cisza, p pauza."""
    assert kadr in KADRY and m in MIEJSCA and k not in PULA, k
    PULA[k] = dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, lacz=lacz, st=st, ak=ak, gag=gag, pow=pow_, pu=pu, ci=ci,
                   p=p, sec=sec, bt=bt or k)


IDEA_EN = "A hit movie doesn't show the world America — it shows every country itself."

# ── Zapowiedź: 5 skrótów, lektor mówi ideę od 1. sekundy ──
u("zap_1", "zapowiedz", "PP", "szarp", IDEA_EN, "Skrót: papierowa kaseta z walizką daje nura pod opadającym szlabanem; uderzenie.", ak=1, sec=0.9)
u("zap_2", "zapowiedz", "PO", "odj", "", "Skrót: sto okien blokowiska zapala się tym samym błękitem; uderzenie.", ak=1, sec=1.3)
u("zap_3", "zapowiedz", "D", "naj", "", "Skrót: czerwony długopis z rozmachem przekreśla imię KEVIN; uderzenie.", ak=1, sec=0.9)
u("zap_4", "zapowiedz", "PŚ", "szarp", "", "Skrót: dwie ekipy telewizyjne wyrywają sobie kasetę; uderzenie.", ak=1, sec=1.3)
u("zap_5", "zapowiedz", "Z", "naj", "", "Skrót: cztery małe dzwonki przy walizce drgają po kolei w ciemności; ściemnienie.", ak=1, sec=1.7)

# ── Hak: świętość i obelga przez jedną granicę ──
u("h_wigilia", "salon10", "PO", "naj", "On Christmas Eve, millions of Poles sit down to watch one small boy wreck two burglars.",
  "Zawieszka „POLAND”. Wigilijny stół, telewizor tyłem do nas; na „wreck” z ekranu wylatuje papierowa puszka farby, cała rodzina uchyla "
  "się w idealnym porządku, babcia nawet nie przerywa jedzenia.", st=1, ak=1, gag=1)
u("h_zabil", "osiedle", "PP", "szarp", "When a channel dropped him from its schedule, furious viewers said it had killed Christmas.",
  "Nocne blokowisko: okna gasną jedno po drugim, potem z każdego wychyla się głowa z chochlą albo wałkiem; na „killed” choinka przed "
  "blokiem przewraca się jak ścięta.", "ale", st=1, ak=1, gag=1)
u("h_niemcy", "podworko", "PP", "pan", "But one border away, in Germany, that boy's name turned into an insult.",
  "Zawieszka „GERMANY”. Szkolne podwórko, ktoś woła „KEVIN!”; dziesięciu chłopców naraz chowa głowy w kołnierze.", "ale", st=1, ak=1, gag=1)
u("h_diagnoza", "nauczyciele", "Z", "naj", "A teacher there wrote it down: Kevin isn't a name, it's a diagnosis.",
  "Zbliżenie: dłoń z czerwonym długopisem stawia kropkę w ankiecie; przy kartce sam z siebie wyrasta termometr.", "dlatego", st=1, gag=1)
u("h_pytanie", "granica_noc", "PO", "odj", "So how can one Christmas comedy be sacred here, and shameful next door?",
  "Most graniczny w śniegu: na środku stoi mała papierowa kaseta z walizką. Z lewej ktoś podsuwa jej poduszkę jak relikwii, z prawej "
  "ktoś zatyka nos; kaseta patrzy raz w jedną, raz w drugą stronę. Na nitkach zjeżdża tytuł.", "dlatego", st=1, gag=1, ci=1)
u("h_kaseta", "granica_noc", "Z", "naj", "The answer crossed Europe on a videotape, humming four small notes.",
  "Zbliżenie na walizkę: cztery różne dzwonki drgają po kolei; kaseta nakrywa je ręką, jakby nie chciała się wydać.", "dlatego", st=1, p="b")

# ── Ameryka: zwykły hit ──
u("us_warner", "hollywood", "PP", "szarp", "Hollywood nearly threw it out: one studio shut the film down over its budget.",
  "Zawieszka „HOLLYWOOD, 1990”. Dyrektor z liczydłem odcina nitkę, na której wisi cała ekipa z kamerą; wszyscy lądują w koszu.",
  "ale", st=1, ak=1, gag=1)
u("us_fox", "hollywood", "Z", "naj", "But a rival had already read the script in secret, and quietly took it in.",
  "Zbliżenie: scenariusz sam wychodzi z kosza na palcach, a zza drzwi obok wysuwa się ręka i wciąga go za kołnierz.", "ale", ak=1, gag=1)
u("us_kino", "kino_usa", "PO", "odj", "It sat at number one in America for twelve straight weeks.",
  "Kino w śniegu: kolejka okrąża budynek, a kalendarz na daszku gubi dwanaście kartek; ostatni w kolejce ma już strój plażowy.",
  "dlatego", ak=1, gag=1)
u("us_wyjazd", "kino_usa", "PP", "naj", "But at home it was just a hit; abroad it became something much stranger.",
  "Kaseta wychodzi z kina z walizką, macha tłumowi, a tłum już ogląda plakat następnego filmu.", "ale", st=1, gag=1, p="s")

# ── Chrzest na granicy: każdy patrzy na co innego ──
u("t_granica", "granica", "PP", "naj", "At every border, somebody gave the tape a new name.",
  "Celnik zagląda kasecie w szpulki, wzdycha i sięga po pieczątkę wielkości młota; kaseta podskakuje przy uderzeniu.", "dlatego", ak=1, gag=1)
u("t_francja", "lotnisko", "PO", "pan", "France looked at the airport: Mom, I Missed the Plane.",
  "Płyta lotniska: samolot kołuje, a za nim biegnie cała rodzina w beretach; ostatnia walizka jest żywa i krzyczy.", "dlatego", ak=1, gag=1)
u("t_wlochy", "balkon_it", "PO", "jaz", "Italy borrowed that title, and over thirteen million people watched his television premiere.",
  "Podwórko studnia: z każdego balkonu wystaje telewizor na sznurze od bielizny; sąsiadki dociągają obraz bliżej siebie, aż sznur pęka.",
  "dlatego", ak=1, gag=1)
u("t_brazylia", "salon_br", "PŚ", "naj", "Brazil blamed the parents: They Forgot About Me.",
  "Upalny salon: matka liczy dzieci na palcach, dochodzi do pustego krzesła i powoli zasłania twarz wachlarzem.", "ale", gag=1)
u("t_meksyk", "patio_mx", "PP", "naj", "Mexico took pity on the child: My Poor Little Angel.",
  "Patio w girlandach: nad kasetą na nitce zjeżdża aureola, a w tle ktoś wynosi dwóch poobijanych włamywaczy na noszach.", "ale", gag=1)
u("t_wegry", "budapeszt", "PO", "szarp", "Hungary skipped the family and warned the crooks: Tremble, Burglars!",
  "Most w śniegu: megafon na latarni szczeka, dwaj włamywacze z papieru trzęsą się tak, że gubią łomy i czapki.", "ale", ak=1, gag=1)
u("t_chiny", "dom_cn", "PP", "naj", "In China he was the little imp who runs the household.",
  "Dziedziniec z lampionami: kaseta w za dużym fartuchu dyryguje miotłami, a dorośli stoją rządkiem i kiwają głowami.", "ale", gag=1)
u("t_wniosek", "granica", "Z", "naj", "Same boy, same house, and nobody was looking at the same thing.",
  "Zbliżenie paszportu kasety: sześć pieczątek, na każdej inny obrazek; szósta odbija się na nosie celnika.", "dlatego", st=1, gag=1, pu=1, p="s")

# ── Niemcy: imię ──
u("de_tytul", "kino_de", "PP", "naj", "Germany looked at the name tag, and put Kevin right in the title.",
  "Kino zimą: pracownik na drabinie dokleja litery; słowo KEVIN jest tak duże, że reszta tytułu musi stać na chodniku.", "dlatego", gag=1)
u("de_kino", "kino_de", "PO", "odj", "Six and a half million people came to meet him.",
  "Ta sama ulica z góry: kolejka zawija się przez cały kadr, a licznik nad kasą kręci się, aż odpada.", "dlatego", ak=1, gag=1)
u("de_porod", "porodowka", "PO", "jaz", "So Kevin became the country's favorite boy's name of nineteen ninety-one.",
  "Porodówka: pielęgniarka czyta z karty „KEVIN?”, a z rzędów łóżeczek podnosi się las małych rączek.", "dlatego", ak=1, gag=1)
u("de_costner", "porodowka", "Z", "naj", "To be fair, Kevin Costner helped, and so did his wolves.",
  "Zbliżenie: w jednym z łóżeczek leży wilk w śpiochach i też grzecznie podnosi łapę.", "ale", gag=1)
u("de_szkola", "podworko", "PO", "odj", "But babies grow, and an army of small Kevins marched into school.",
  "Podwórko: kolumna jednakowych tornistrów maszeruje w takt; na każdym ta sama metka, ostatni gubi but i dogania.", "ale", st=1, ak=1, gag=1)
u("de_ankieta", "nauczyciele", "PP", "naj", "There a student asked teachers which names they'd never give a child.",
  "Pokój nauczycielski: studentka stawia na stole urnę; ręce z kartkami rzucają się na nią, zanim zdąży zdjąć pokrywkę.", "dlatego", st=1, ak=1)
u("de_lista", "nauczyciele", "D", "szarp", "The worst reputation of them all belonged to Kevin.",
  "Detal listy na ścianie: imiona zsuwają się pod ciężarem w dół, a KEVIN przebija papier i spada do kosza na śmieci.", "dlatego", st=1, ak=1)
u("de_slowo", "przychodnia", "PP", "naj", "The embarrassment even got a name of its own, like a disease: Kevinismus.",
  "Gabinet lekarski: lekarz pokazuje tablicę, na której kolejne rzędy liter układają się w coraz mniejsze KEVIN; pacjent zdejmuje okulary "
  "i udaje, że nie widzi.", "dlatego", st=1, gag=1)
u("de_test", "klasa", "PP", "naj", "So a second study handed teachers identical answers, signed Kevin or Maximilian.",
  "Klasa po lekcjach, jedna ławka w świetle: na niej dwie jednakowe kartki, różnią się tylko podpisem. Bez gagu.", "dlatego", st=1, pow_=1)
u("de_ocena", "klasa", "D", "naj", "Maximilian scored higher, by about a quarter of a grade.",
  "Detal: czerwony długopis zatrzymuje się nad kartką Kevina o pół sekundy za długo i stawia mniejszą liczbę.", "dlatego", st=1, pow_=1, pu=1)
u("de_co", "klasa", "Z", "naj", "The work was the same, so who was really being graded?",
  "Zbliżenie: chłopiec tyłem do nas składa kartkę na cztery i chowa ją do kieszeni.", "dlatego", st=1, pow_=1, pu=1)
u("de_klasa", "podworko", "PŚ", "stat", "Teachers heard class in it: a name like that sounded like a poor home.",
  "Podwórko w deszczu: rodzice w roboczych kurtkach odprowadzają syna; za płotem inni rodzice odsuwają swoje parasole.", "dlatego", st=1, pow_=1)
u("de_alfa", "podworko", "PP", "szarp", "Yet the joke rolled on, and Alpha-Kevin briefly led a vote for youth word.",
  "Podwórko: na nitkach zjeżdża puchar YOUTH WORD; tuż przed metą jury ukradkiem przecina nitkę i puchar znika w kulisie.", "ale", st=1, ak=1, gag=1)
u("de_doktor", "aula", "PP", "odj", "But a linguist checked one university's records, and found Kevins with doctorates.",
  "Aula: rząd ludzi w togach odwraca się naraz; na plecach każdego ta sama szkolna metka KEVIN, tylko teraz z „DR.”.", "ale", gag=1, pu=1, p="s")

# ── Francja ──
u("fr_tonie", "merostwo", "PO", "naj", "France had it worse, because Kevin was already number one before the film arrived.",
  "Urząd: kolejka wózków aż za drzwi; urzędnik ma już pieczątkę KEVIN przywiązaną do ręki.", "ale", st=1, ak=1, gag=1)
u("fr_rok", "merostwo", "D", "szarp", "Fourteen thousand were born in nineteen ninety-one, since nicknamed the year of the Kevins.",
  "Detal: pieczątka bije coraz szybciej, dymi i sama biegnie do następnego wózka.", "dlatego", ak=1, gag=1)
u("fr_zart", "biuro_fr", "Z", "naj", "The mockery followed them to work, so one Kevin started opening with a joke about himself.",
  "Zbliżenie: młody człowiek w windzie próbuje przywitania; identyfikator z imieniem sam odwraca się na drugą stronę.", "dlatego", st=1)
u("fr_film", "biuro_fr", "PP", "naj", "But he got tired of it, and made a documentary called Let's Save the Kevins.",
  "Ten sam człowiek stawia na biurku kamerę i megafon; z szafy, spod stołu i z kosza wychodzą kolejni Kevinowie.", "ale", ak=1, gag=1)
u("fr_500", "biuro_fr", "PO", "odj", "Nearly five hundred others sent him stories, and the ones about finding work weren't funny.",
  "Poddasze: listy sypią się przez okno dachowe i zasypują podłogę; jeden to życiorys z zamalowanym imieniem. Bez gagu.", "dlatego", st=1, ak=1, pow_=1)
u("fr_quebec", "szpital_qc", "PP", "naj", "In Quebec, a sociologist even wrote a book titled Why Kevins Don't Become Doctors.",
  "Korytarz szpitala: dziesięciu lekarzy mija kadr, na plakietkach ANTOINE, ANTOINE, ANTOINE; na końcu Kevin z książką, którą chowa za plecy.",
  "dlatego", st=1, gag=1)
u("fr_sejm", "parlament", "PO", "naj", "But in twenty twenty-two, France elected its first two Kevins to parliament.",
  "Sala obrad: przewodniczący czyta imię, wstają dwie osoby naraz, patrzą na siebie i siadają naraz.", "ale", gag=1, pu=1)
u("lustro", "granica_noc", "PP", "naj", "So the tape was a mirror, and the West didn't enjoy its reflection.",
  "Most nocą: ekran kasety świeci jak lustro; urzędnik i nauczyciel poprawiają przed nim krawaty, widzą się i szybko odwracają wzrok.",
  "dlatego", st=1, gag=1, pu=1, p="s")

# ── Węgry ──
u("hu_wojna", "studio_hu", "PP", "szarp", "Further east nobody was ashamed of him; two Hungarian channels fought over him.",
  "Dwa studia za jedną szybą: ekipy ciągną kasetę za ręce w dwie strony, taśma rozwija się między nimi jak lina.", "ale", st=1, ak=1, gag=1)
u("hu_dubbing", "stol_hu", "PŚ", "naj", "One kept airing him with a faulty soundtrack, and families watched it anyway.",
  "Stół z bejgli: z telewizora leci głos nie do pary; dziadek bez mrugnięcia sam mówi kwestię we właściwym momencie.", "dlatego", gag=1)
u("hu_hit", "budapeszt", "PO", "odj", "He was still the country's most-watched show of the week at thirty-five years old.",
  "Most i miasto: okna po obu brzegach mrugają w jednym rytmie; latarnik przysiada i ogląda przez cudze okno.", "dlatego", ak=1, gag=1)

u("ro_soboty", "salon_ro", "PP", "naj", "Romania booked three December Saturdays for the series, and two million people kept the appointment.",
  "Kuchnia w bloku: w ściennym kalendarzu trzy soboty zakreślone na czerwono, a wizyta u dentysty przeniesiona strzałką na styczeń.",
  "dlatego", gag=1)
u("bg_orkiestra", "sala_bg", "PO", "odj", "Bulgaria put on tails, and played him with a live choir and a symphony orchestra.",
  "Sofia: orkiestra we frakach; na kulminację perkusista z powagą uderza patelnią w puszkę farby, chór uchyla się równo.",
  "ale", ak=1, gag=1)

# ── Polska ──
u("pl_polki", "sklep_pl", "PO", "pan", "Poland met him with the empty shelves of communism still fresh in its memory.",
  "Zawieszka „POLAND, 1980s”: kolejka w śniegu, w witrynie jedna butelka octu; kolejka robi krok do przodu, butelka znika.", "ale", st=1, ak=1, gag=1)
u("pl_dom", "salon95", "Z", "naj", "So many eyes went past the traps, straight to that huge, warm, glowing house.",
  "Zbliżenie: cztery twarze w złotym świetle ekranu; w okularach ojca odbija się choinka wyższa niż ich blok.", "dlatego")
u("pl_rekord", "osiedle", "PO", "odj", "One December night in two thousand, nearly nine million Poles were watching at once.",
  "Blokowisko z góry: wszystkie okna mrugają jednocześnie; jedno się spóźnia, ktoś biegnie i włącza telewizor.", "dlatego", ak=1, gag=1)
u("pl_po", "salon95", "D", "naj", "And it wasn't even Christmas: the holidays had ended three days earlier.",
  "Detal: kartka kalendarza „29 DEC”; choinka gubi ostatnią igłę, a ręka zawiesza bombkę z powrotem.", "ale", gag=1, pu=1)
u("pl_plan", "stacja", "PP", "naj", "But in two thousand ten, the channel planned Christmas without him.",
  "Gabinet: mężczyzna zdejmuje z tablicy magnes z kasetą i kładzie na jego miejscu inny; jarzeniówka mruga.", "ale", st=1, ak=1)
u("pl_strona", "osiedle", "PP", "szarp", "Over forty-six thousand people joined a page called Polsat Killed Christmas.",
  "Blokowisko: z okien na nitkach zjeżdżają setki kartek z kciukiem w dół; dozorca zamiata je, a one same wracają na górę.", "dlatego", st=1, ak=1, gag=1)
u("pl_petycja", "stacja", "Z", "naj", "Their petition swore that Kevin had always been on, for as long as memory goes.",
  "Zbliżenie: petycja wjeżdża przez szparę pod drzwiami i nie ma końca; układacz ramówki owija się nią jak szalikiem.", "dlatego", st=1, gag=1)
u("pl_zawsze", "stacja", "D", "naj", "On that channel, always was exactly ten years old.",
  "Detal: palec przesuwa się po segregatorach 2010, 2009, 2008… i zatrzymuje się na pierwszym: 2000. Dalej jest goła ściana.", "ale", gag=1, pu=1)
u("pl_tradycja", "salon10", "PŚ", "naj", "That's the trick: a tradition isn't something old, it's something you refuse to lose.",
  "Przy wigilijnym stole puste miejsce dla niespodziewanego gościa; siada na nim kaseta, a babcia bez słowa podaje jej barszcz.", "dlatego", st=1, gag=1)
u("pl_ustapil", "stacja", "PP", "szarp", "The channel surrendered, and over four million people sat down to watch.",
  "Układacz ramówki macha białym obrusem z okna; magnes z kasetą sam wskakuje na tablicę i spycha trzy inne.", "dlatego", ak=1, gag=1)
u("pl_lockdown", "salon20", "PP", "naj", "When the pandemic locked everyone in, it played him in March: be like Kevin, stay home.",
  "Marzec: ojciec w dresie zastawia przedpokój klockami i nitkami; dzwoni kurier, zagląda i cofa się na palcach.", "dlatego", gag=1)
u("pl_prezes", "stacja", "PŚ", "naj", "The channel's president ranked it plainly: some matters are important, and Kevin at Christmas is more important.",
  "Konferencja: prezes stawia na podium dwa segregatory, IMPORTANT na drugim stopniu, a na pierwszym kasetę z medalem.", "dlatego", gag=1)
u("pl_imie", "sklep_pl", "PP", "naj", "Yet even Poles rarely lend him their sons: fewer than ten thousand men carry his name.",
  "Ulica przed urzędem: tłum z transparentami WE LOVE KEVIN; urzędnik wychyla się z wózkiem i pyta o imię dziecka, a tłum rozchodzi się, pogwizdując.",
  "ale", st=1, ak=1, gag=1)
u("pl_reklama", "stacja", "D", "naj", "Beside him, half a minute of advertising is listed at nearly eighty thousand zlotys.",
  "Detal cennika: cyfry nie mieszczą się w okienku i wypychają sąsiednie programy; układacz ramówki całuje magnes z kasetą.",
  "dlatego", st=1, gag=1)
u("pl_mniej", "osiedle", "PO", "stat", "But even here the crowd is thinning, to just over three million on Christmas Eve.",
  "Blokowisko: co trzecie okno gaśnie; w jednym dziecko ogląda na telefonie, a błękit jest ten sam.", "ale", st=1, p="s")

# ── Odpowiedź ──
u("od_pytanie", "granica_noc", "PP", "naj", "So why is he holy on one bank of the river, and a joke on the other?",
  "Most graniczny: kaseta przesuwa się o krok w lewo i dostaje kwiaty, krok w prawo i dostaje pomidorem; sprawdza jeszcze raz.", "dlatego", st=1, ak=1, gag=1)
u("od_lustro", "granica_noc", "Z", "naj", "Because nobody was really watching Kevin; every country was watching itself.",
  "Zbliżenie: ekran kasety robi się ciemny jak szyba nocą i odbija po kolei twarze z obu brzegów.", "dlatego", pu=1, ci=1, p="b")
u("od_zachod", "klasa", "PŚ", "naj", "Germany and France saw who's allowed to give a child an American-sounding name.",
  "Klasa: chłopiec z kartką złożoną na cztery odwraca ją; po drugiej stronie widać rodziców w roboczych kurtkach.", "dlatego", st=1, pow_=1)
u("od_polska", "salon95", "PO", "odj", "Poland saw the full, warm house it was still waiting for.",
  "Pokój w bloku: światło z ekranu rysuje na ścianach schody, kominek i wielkie okna; gaśnie i zostaje meblościanka.", "dlatego", pow_=1)
u("dis_nowy", "wytwornia21", "PP", "jaz", "Disney tried selling everyone a brand-new boy in twenty twenty-one.",
  "Szklany biurowiec: po taśmie jadą jednakowe pudełka z napisem NEW BOY; kontroler przykleja na każde taką samą kokardę.", "ale", st=1, ak=1, gag=1)
u("dis_klapa", "wytwornia21", "Z", "naj", "Only about one critic in seven was impressed, because you can't replace a mirror.",
  "Zbliżenie: pudełka wracają po taśmie w drugą stronę; ostatnie samo zakleja się od środka.", "dlatego", ak=1, gag=1)

# ── Ukraina: czyje są cztery nuty ──
u("ua_nuty", "granica_noc", "D", "naj", "But those four notes in the suitcase still belonged to somebody.",
  "Detal walizki: cztery dzwonki drgają same, coraz głośniej; kaseta patrzy na wschód.", "ale", st=1, p="b")
u("ua_bazar", "bazar", "PO", "jaz", "In Ukraine, pirate copies spread so fast that the tape hardly needed a passport.",
  "Zawieszka „KYIV, 1990s”: bazar w śniegu; z jednej kasety pod ladą robi się dziesięć, z dziesięciu stos, stos kłania się klientom.",
  "dlatego", ak=1, gag=1)
u("ua_glos", "kabina_ua", "PŚ", "naj", "One actress gave Kevin his Ukrainian voice, and people still recognize her by it.",
  "Kabina: aktorka (podpis OLENA UZLIUK) mówi do mikrofonu, stojąc na skrzynce; na ulicy sprzedawczyni oddaje jej resztę i pyta wzrokiem: to pani?", "dlatego", gag=1)
u("ua_krzeslo", "salon_ua", "PP", "naj", "Old Soviet holiday films were losing their shine, so the boy took their chair.",
  "Mieszkanie z dywanem na ścianie: ze starego fotela wstaje zakurzona szpula z orderem; kaseta otrzepuje siedzenie i siada.", "dlatego", gag=1, ak=1)
u("ua_parodia", "plan_ua", "PP", "szarp", "Ukrainian television even shot its own knockoff, with a famous comedian as a burglar.",
  "Zawieszka „2013”: tekturowy dom na planie; włamywacz z workiem wchodzi przez okno, dom przewraca się na niego, a on stoi w otworze okna.",
  "dlatego", ak=1, gag=1)
u("ua_komik", "plan_ua", "Z", "naj", "The burglar's name was Volodymyr Zelenskyy.",
  "Zbliżenie: komik zdejmuje kominiarkę i poprawia włosy; reflektor gaśnie z trzaskiem, zostaje sam zarys głowy.", "ale", st=1, pu=1, ci=1)
u("ua_prezydent", "kijow24", "PO", "naj", "By the time real intruders came, he was president, and the house was a whole country.",
  "Scena poważna. Ulica Kijowa, latarnie gasną po kolei aż do nas; w oknach zapalają się pojedyncze świece.", "ale", st=1, pow_=1)
u("ua_zima", "ciemny_dom", "PP", "naj", "And in the hard winter of twenty twenty-four, Ukrainian television still played Kevin.",
  "Mieszkanie, lampka na baterie: rodzina w kurtkach siedzi blisko siebie, światło ekranu na twarzach. Bez gagu.", "dlatego", st=1, pow_=1)
u("ua_slychac", "ciemny_dom", "Z", "naj", "Deep inside an American comedy, they could hear a song they already knew.",
  "Zbliżenie: dziewczynka podnosi głowę; cztery dzwonki, które słyszymy od początku filmu, grają teraz pełną melodią.", "dlatego", st=1, pow_=1)
u("ua_szczedryk", "sala1916", "PO", "odj", "The world calls it Carol of the Bells, but Kyiv heard it first, as Shchedryk.",
  "Zawieszka „KYIV, 1916”: chór w cieniu świec; nad głowami przelatuje papierowa jaskółka, o której jest ta pieśń.", "dlatego", ak=1, pow_=1)
u("ua_gosc", "dom1921", "PO", "naj", "Its composer, Mykola Leontovych, was home for the holidays when a stranger asked for a bed.",
  "Zawieszka „UKRAINE, 1921”: chata w śniegu, jedno okno; ciemna sylwetka puka, drzwi się otwierają i na śnieg pada światło.", "ale", st=1, pow_=1)
u("ua_strzal", "izba1921", "D", "stat", "At dawn the guest, a Soviet agent, shot him and robbed the house.",
  "Teatr cieni: gaśnie świeca, na podłogę spada kartka z nutami; cień z workiem mija okno. Śmierci nie pokazujemy.", "dlatego", st=1, pow_=1, ci=1, p="b")
u("ua_ocalala", "dom1921", "PP", "odj", "But he came too late for the song: a choir was already carrying it across Europe.",
  "Świt nad chatą: papierowa jaskółka wylatuje przez okno i dołącza do sznura sylwetek z walizkami na horyzoncie.", "ale", ak=1, pow_=1)
u("ua_nowyjork", "carnegie", "PO", "naj", "It reached New York, got English words, and waited for a boy with a paint can.",
  "Zawieszka „NEW YORK, 1922”: chór na wielkiej estradzie; jaskółka siada na pulpicie, potem na papierowej kasecie, która dopiero się rodzi.", "dlatego", ak=1, gag=1)
u("ua_dom", "ciemny_dom", "D", "naj", "So the tape from America had been carrying a piece of Ukraine home all along.",
  "Detal: walizka stoi pod choinką otwarta; cztery dzwonki wiszą już na gałązce, jaskółka siada obok.", "dlatego", st=1, pu=1, p="b")

# ── Klamra ──
u("k_okna", "granica_swit", "PO", "odj", "Tonight the same film glows on both banks of the river, and everyone sees a different home.",
  "Świt na moście: szlabany podnoszą się same; na obu brzegach w oknach ten sam błękit, a w każdym oknie inny kształt domu.", "dlatego", ak=1)
u("k_koniec", "salon10", "Z", "naj", "Somewhere a boy is home alone, and half the world is sure he's theirs.",
  "Zbliżenie: kaseta zasypia na pustym miejscu przy stole, babcia przykrywa ją serwetką; dzwonki cichną, kurtyna.", "dlatego", gag=1, ci=1, p="a")
