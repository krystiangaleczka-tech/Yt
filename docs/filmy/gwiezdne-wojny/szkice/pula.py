"""Wspólna pula ujęć szkiców filmu o początkach „Gwiezdnych wojen”. Warianty A–C (warianty.py) biorą z niej ujęcia i dodają własne.

Fakty i źródła każdej kwestii: ../fakty.py (tabela: ../FAKTY.md). W kadrze nie ma postaci, statków, logo ani kroju tytułowego z filmu:
bohatera gra pusty manekin krawiecki, modele widać od spodu i od strony listewek, ekran kina świeci na twarze. Nazwy mówi tylko lektor.
Cyfra rzymska z papieru jest osobną „postacią”: spada, ucieka, chowa się i pakuje walizkę.
"""

KADRY = {"PO", "PP", "PŚ", "Z", "D", "TYT"}

# klucz: (sceneria, podejście i paleta, plener?)
MIEJSCA = {
    "zapowiedz": ("Zapowiedź", "skróty najmocniejszych ujęć na czarnym tle", False),
    "kino77": ("Kino", "1 · ulica przed kinem, upalny wieczór 1977, pomarańcz i turkus, kolejka", True),
    "kino81": ("Kino", "2 · sala w ciemności, snop projektora, fiolet i kurz w świetle", False),
    "kino98": ("Kino", "3 · hol z ladą popcornu, listopad 1998, czerwony dywan", False),
    "kino99": ("Kino", "4 · majowa noc 1999, namioty na chodniku, granat i latarki", True),
    "kabina": ("Kino", "detal · kabina projekcyjna, rolki taśmy, żółta żarówka", False),
    "naroznik": ("Kino", "5 · bar z hamburgerami naprzeciwko, kraciaste obrusy, wielka szyba", False),
    "archiwum": ("Archiwum", "1 · stół z teczkami, zielona lampa, ciemny mahoń", False),
    "tablica": ("Archiwum", "2 · ściana z korkiem, czerwone sznurki, cyfry na nitkach", False),
    "regaly": ("Archiwum", "3 · regały po sufit, ruchoma drabina, kurz i mosiądz", False),
    "telewizor": ("Dom rodzinny", "pokój w latach 50., śnieżący telewizor, sobotni ranek, krem i mięta", False),
    "prawa": ("Drzwi", "1 · biuro właściciela praw, marmur i ogromne podwójne drzwi", False),
    "brama": ("Drzwi", "2 · aleja wytwórni w Los Angeles, palmy, ostre słońce, brama za bramą", True),
    "fox": ("Drzwi", "3 · gabinet wytwórni, musztardowe zasłony, długi stół", False),
    "restauracja": ("Nowy Jork", "restauracja, białe obrusy, kelnerzy, ciemna zieleń", False),
    "pokoj73": ("Pokój do pisania", "1 · zima 1973, szare światło, papier w linie, sterty kulek", False),
    "pokoj78": ("Pokój do pisania", "2 · marzec 1978, deszcz na szybie, jedna lampa", False),
    "pokoj94": ("Pokój do pisania", "3 · jesień 1994, złote drzewa za oknem", False),
    "kartka": ("Pokój do pisania", "detal · kartka i ołówek na całą scenę", False),
    "manekin": ("Pracownia krawiecka", "pusty manekin bohatera na obrotowym stołku, wieszaki kostiumów", False),
    "forteca": ("Japonia", "góry z papieru, wysoka trawa, wiatr, tusz i ochra", True),
    "pustynia76": ("Trzy burze", "1 · Tunezja 1976, słońce i ochra, potem ołowiana chmura", True),
    "snieg79": ("Trzy burze", "2 · lodowiec w Norwegii 1979, biel i błękit, hotel z żółtymi oknami", True),
    "pustynia97": ("Trzy burze", "3 · Tunezja 1997, noc, piasek w reflektorach", True),
    "hala_uk": ("Plan zdjęciowy", "1 · hala pod Londynem, zimny błękit, wózek z herbatą", False),
    "plan79": ("Plan zdjęciowy", "2 · pomost z kartonu nad stosem materacy, wentylatory, dym", False),
    "ilm": ("Warsztat efektów", "1 · magazyn w Van Nuys, upał, modele od spodu, listewki", False),
    "ilm_zewn": ("Warsztat efektów", "2 · parking przed magazynem, asfalt drga od gorąca", True),
    "ilm93": ("Warsztat efektów", "3 · ciemny pokój z monitorami, 1993, zielony blask", False),
    "szpital": ("Szpital", "sala nocą, jedno okno, biel i granat", False),
    "montaz": ("Montażownia", "stół montażowy, girlandy taśmy, kosz ze ścinkami", False),
    "pokaz77": ("Pokaz dla przyjaciół", "mała sala z kanapami, luty 1977, brązy i dym z popcornu", False),
    "dom_brackett": ("Dom pisarki", "maszyna do pisania, plakaty westernów bez napisów, popołudnie", False),
    "dom_pusty": ("Dom pisarki", "ta sama maszyna, przykryta, bez światła", False),
    "bank": ("Bank", "lada z mosiądzu, sejf wielki jak dom", False),
    "ranczo": ("Kalifornia", "złote wzgórza, dom, huśtawka na dębie, lata 80.", True),
    "sala": ("Sąd", "sala sądowa z ławą z desek po scenografii, wysoki pulpit, sepia i czerwień", False),
    "dowody": ("Sąd", "detal · stół dowodowy z numerkami, ostre górne światło", False),
    "zlomowisko": ("Złom", "1 · cmentarzysko samolotów, brzask, rdza i błękit", True),
    "sklep_foto": ("Złom", "2 · zakurzony sklep fotograficzny w Londynie, pudła po sufit", False),
    "sklep_modele": ("Złom", "3 · stół modelarski zasypany ramkami z zestawów czołgów", False),
    "ulica_pies": ("Złom", "4 · kalifornijska ulica, kabriolet, szyby w słońcu", True),
    "maszt": ("Dźwięki", "1 · wzgórze z masztem radiowym, wiatr, wieczorna zorza", True),
    "studio_dzwieku": ("Dźwięki", "2 · pokój dźwiękowca, taśmy, mikrofon na szczotce", False),
    # szkic D: okładki, pieczątki, kalendarze i maszynopisy zamiast postaci z filmu
    "maszyna75": ("Maszynopis", "1 · biurko w styczniu 1975, maszyna do pisania, zielona lampa, ciemny mahoń", False),
    "okladka": ("Maszynopis", "2 · okładka scenariusza na całą scenę, z aktu na akt grubsza od naklejek", False),
    "obsada": ("Maszynopis", "3 · spis ról na całą scenę, ołówek większy od człowieka", False),
    "polka": ("Maszynopis", "4 · magazyn scenariuszy, półki po sufit, kurz w smudze światła", False),
    "cienie": ("Scena", "1 · teatr cieni: podświetlone płótno z gwiazdami, dwie kukiełki na patykach", False),
    "widownia": ("Scena", "2 · widownia od tyłu, sto głów przed kurtyną, jasna rampa", False),
    "wulkan": ("Scena", "3 · papierowy wulkan: czarne skały, pasy lawy na wałkach, wisząca kładka", True),
    "okienko": ("Odmowy", "rząd okienek podawczych, pieczątki REJECTED, ostre górne światło", False),
    "kalendarz": ("Kalendarz", "kalendarz ścienny wielki jak kurtyna, kartki spadają na proscenium", False),
    "ranczo12": ("Kalifornia", "2 · to samo wzgórze, 2011–2012, skrzynka na listy, długi cień dębu", True),
    "ranczo26": ("Kalifornia", "3 · to samo wzgórze dzisiaj, siwa trawa, niskie złote słońce", True),
    "sniadanie": ("Restauracja", "zamknięta sala o świcie, maj 2011, krzesła na stołach, jeden nakryty stolik", False),
    "umowa12": ("Kontrakt", "szklany stół wysoko nad miastem, październik 2012, granat i chrom", False),
    "narada": ("Narada", "długi stół na ranczu wieczorem, jedna lampa nad środkiem, zieleń i miedź", False),
    "pokaz15": ("Pokaz dla twórcy", "2 · mała sala projekcyjna, grudzień 2015, jeden zajęty fotel, chłodny snop światła", False),
    "pokaz99": ("Pokaz dla twórcy", "sala projekcyjna 1999, rząd foteli, cisza, stal i błękit", False),
}

PULA = {}


def u(k, m, kadr, ruch, kw, opis, lacz="", *, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u", sec=None, bt=""):
    """lacz: 'ale' / 'dlatego' (test Retencji), st stawka, ak akcja, pow_ powaga, pu puenta, ci celowa cisza, p pauza."""
    assert kadr in KADRY and m in MIEJSCA and k not in PULA, k
    PULA[k] = dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, lacz=lacz, st=st, ak=ak, gag=gag, pow=pow_, pu=pu, ci=ci,
                   p=p, sec=sec, bt=bt or k)


# ── Zapowiedź: 5 z 6 skrótów, ideę wariantu mówi pierwszy (warianty.py) ──
u("zap_1", "zapowiedz", "PP", "szarp", "", "Skrót: ogromna papierowa cyfra I urywa się z nitki i leci w przepaść pod sceną; uderzenie.", ak=1)
u("zap_2", "zapowiedz", "D", "naj", "", "Skrót: dłoń dopisuje rzymską IV na taśmie filmowej, która już zżółkła; uderzenie.", ak=1)
u("zap_3", "zapowiedz", "PO", "odj", "", "Skrót: kolejka owija kino jak wąż i gryzie się we własny ogon; uderzenie.", ak=1)
u("zap_4", "zapowiedz", "PŚ", "szarp", "", "Skrót: wichura na pustyni porywa dekorację, trzyma się jej jeden człowiek z herbatą; uderzenie.", ak=1)
u("zap_5", "zapowiedz", "Z", "naj", "", "Skrót: wielkie drzwi zatrzaskują się tuż przed nosem człowieka w kraciastej koszuli; ściemnienie.", ak=1)
u("zap_6", "zapowiedz", "D", "odj", "", "Skrót: na stół sypią się lampa błyskowa, kawałek czołgu z modelu i psia obroża; uderzenie.", ak=1)

# ── Cudzy bohater, 1971–1973 ──
u("flash_chce", "telewizor", "PP", "naj", "Lucas had loved the Flash Gordon serials as a boy, and he wanted to remake them.",
  "Sobotni ranek w latach 50.: chłopiec w piżamie (podpis GEORGE LUCAS) przed telewizorem; papierowa rakieta wylatuje z ekranu na "
  "drucie i osmala mu grzywkę.", "dlatego", gag=1, ak=1)
u("serial_srodek", "telewizor", "Z", "szarp", "But those serials had one strange habit: you always walked in halfway through.",
  "Zbliżenie: chłopiec wbiega z miską płatków, na ekranie ktoś już wisi nad przepaścią; chłopiec wychodzi i sprawdza, czy to na pewno "
  "te drzwi.", "ale", gag=1, st=1)
u("flash_odmowa", "prawa", "PO", "szarp", "But the people who owned the rights sent him away with nothing.",
  "Zawieszka „1971”: Lucas z papierową rakietą pod pachą idzie po marmurze; podwójne drzwi zamykają się i odcinają rakiecie dziób.",
  "ale", st=1, ak=1, gag=1)
u("flash_dlaczego", "prawa", "D", "naj", "His producer blamed the price; Lucas said they were holding out for Fellini.",
  "Detal: dziób rakiety toczy się po marmurze pod but urzędnika, który dostawia do metki z ceną kolejne zera, aż metka jest dłuższa "
  "niż drzwi.", "dlatego", gag=1)
u("flash_wlasny", "restauracja", "PŚ", "naj", "So, as Francis Ford Coppola remembers it, Lucas said he'd simply invent his own.",
  "Restauracja: Lucas rysuje kosmos na obrusie między solniczkami, Coppola (podpis) podnosi talerz, żeby zrobić miejsce na galaktykę; "
  "kelner ściąga obrus razem z nią.", "dlatego", ak=1, gag=1)
u("whills_dwie", "kartka", "D", "naj", "But his first attempt was two handwritten pages about somebody named Mace Windy.",
  "Detal: ołówek pisze na papierze w linie; z litery M wychodzi maleńki człowieczek bez twarzy i siada na marginesie.", "ale")
u("whills_agent", "pokoj73", "PP", "pan", "His own agent read it and had no idea what it was about.",
  "Agent czyta kartkę normalnie, bokiem, do góry nogami, w końcu przez lupę od tyłu; oddaje ją dwoma palcami.", "dlatego", st=1, gag=1)
u("whills_zasiew", "kartka", "Z", "naj", "Hold on to that odd name, though, because it comes back at the very end.",
  "Zbliżenie: człowieczek z marginesu próbuje zejść z kartki, a szuflada zamyka się i gaśnie w niej światło.", "ale", gag=1)
u("forteca", "forteca", "PO", "jaz", "So he borrowed from Kurosawa: a general, a princess and two squabbling peasants.",
  "Papierowe góry, trawa na wietrze: generał i księżniczka idą dostojnie, a za nimi dwaj chłopi biją się o jeden worek i spadają "
  "ze zbocza.", "dlatego", ak=1, gag=1)
u("roboty", "forteca", "PP", "szarp", "The general went to space, and the peasants eventually became two bickering robots.",
  "Ta sama trawa: jeden chłop wpada do blaszanego kosza na śmieci, drugi wkłada lejek na głowę; kłócą się dalej, tylko z echem.",
  "dlatego", gag=1, ak=1)
u("studia_nie", "brama", "PO", "jaz", "United Artists turned that down, and so did Universal.",
  "Aleja wytwórni: bramy zatrzaskują się przed Lucasem jedna za drugą jak kostki domina, ostatnia przytrzaskuje mu szalik.", "ale",
  st=1, ak=1, gag=1)
u("ladd_tak", "fox", "PŚ", "naj", "At Fox, Alan Ladd Junior didn't quite get it either, but he believed in Lucas.",
  "Długi stół: Ladd (podpis) ogląda maszynopis, marszczy czoło, zamyka go i zamiast w kartki patrzy na Lucasa; stawia pieczątkę.",
  "ale", ak=1)

# ── Cztery szkice, cztery historie, 1974–1976 ──
u("szkice_krew", "pokoj73", "Z", "naj", "But he hated writing; he said that whenever he sat down, he bled on the page.",
  "Zbliżenie: Lucas pisze jedno słowo, skreśla je i zakleja kartkę plastrem; plastry ma już na wszystkich palcach i na ołówku.",
  "ale", st=1, gag=1)
u("szkic_general", "manekin", "PP", "pan", "In one early script, Luke Skywalker is a gruff old general.",
  "Pusty manekin bohatera na obrotowym stołku: Lucas dokleja mu siwą brodę i laskę; manekin od razu się garbi.", "dlatego", gag=1, ak=1)
u("szkic_syn", "manekin", "PŚ", "szarp", "In the next he's a sensitive young artist who insists he's no warrior.",
  "Stołek robi obrót: broda odpada, manekin dostaje beret i paletę, a podany miecz z linijki oddaje drzwiami dla służby.", "ale", gag=1, ak=1)
u("szkic_dziewczyna", "manekin", "Z", "szarp", "For two months in 1975, the hero is even a young woman.",
  "Zbliżenie: kolejny obrót, peruka zjeżdża z góry na nitce i siada idealnie; Lucas kiwa głową, po czym ktoś zza kadru ściąga ją z "
  "powrotem w górę.", "dlatego", gag=1)
u("fox_stop", "fox", "PO", "odj", "Fox got so nervous that it froze the entire project.",
  "Zawieszka „OCTOBER 1975”: zarząd przy stole marznie w miejscu, z sufitu spadają sople, sekretarka roznosi szaliki; maszynopis na "
  "środku stołu w bryle lodu.", "ale", st=1, ak=1, gag=1)

u("fox_efekty", "fox", "PP", "pan", "By then Fox had shut down its whole effects department, so nobody could make his spaceships.",
  "Gabinet: po długim stole jedzie karton z podpisem EFFECTS, w środku siedzi zdziwiony specjalista z gołębiem w cylindrze; drzwi, "
  "pstryk, gaśnie światło.", "ale", st=1, ak=1, gag=1)
u("ilm_magazyn", "ilm_zewn", "PO", "naj", "So he rented a hot warehouse and filled it with students, artists and tinkerers.",
  "Zawieszka „VAN NUYS, 1975”: asfalt faluje od gorąca; do magazynu wchodzą po kolei studentka z wiertarką, brodacz z pudłem i ktoś "
  "z dmuchanym basenem.", "dlatego", ak=1, gag=1)
u("wojna_film", "montaz", "D", "naj", "There were no space battles to show yet, so he taped dogfights off old war movies.",
  "Detal stołu montażowego: na małym ekranie papierowe dwupłatowce; Lucas dokleja im ołówkiem gwiazdy w tle.", "dlatego", gag=1, ak=1)

u("prawa_zabawki", "fox", "D", "szarp", "But Fox let him keep the sequel rights, because they seemed worthless.",
  "Detal: dłoń urzędnika zmiata ze stołu do kosza cieniutką kartkę; Lucas nakrywa kosz własnym kapeluszem i wychodzi bardzo wolno.",
  "ale", ak=1, gag=1)

# ── Pustynia, Londyn, magazyn w Van Nuys, 1975–1977 ──
u("pustynia_deszcz", "pustynia76", "PO", "szarp", "Lucas took his movie to the Tunisian desert, and got the first winter rain in fifty years.",
  "Zawieszka „TUNISIA, 1976”: słońce, wydmy, ekipa w kapeluszach; jedna mała chmura przychodzi z walizką, staje nad kamerą i leje.",
  "ale", st=1, ak=1, gag=1)
u("pustynia_wiatr", "pustynia76", "PP", "jaz", "The wind destroyed his sets, and one robot needed a whole day to move a few feet.",
  "Dekoracja od strony listewek kładzie się jak karta; blaszany kosz na kółkach zatacza kółka wokół operatora i wjeżdża w kałużę.",
  "dlatego", st=1, ak=1, gag=1)
u("hala_smiech", "hala_uk", "PP", "pan", "In England, the crew treated the whole thing as a joke.",
  "Hala pod Londynem: technicy z filiżankami patrzą, jak człowiek w futrzanym kostiumie szuka zamka na plecach; herbata tryska im nosem.",
  "ale", st=1, gag=1)
u("ilm_garstka", "ilm", "PO", "odj", "Back home, his effects team had burned half its money on a handful of shots.",
  "Magazyn w upale: dziesiątki modeli od spodu, wszystko w częściach; na stole leżą trzy gotowe klatki pod szklanym kloszem, a rachunek "
  "rozwija się aż za drzwi.", "ale", st=1, ak=1, gag=1)
u("szpital", "szpital", "PŚ", "stat", "The next day, Lucas was in the hospital with chest pains.",
  "Scena poważna: noc, sala szpitalna, Lucas siedzi na brzegu łóżka w płaszczu narzuconym na piżamę. Bez muzyki.", "dlatego", st=1,
  pow_=1, ci=1, p="b")
u("montaz_kosz", "montaz", "PO", "szarp", "The first edit was so bad that they threw it out and started over.",
  "Montażownia: kilometr taśmy wjeżdża do kosza, kosz się zapada, kosz ląduje w większym koszu.", "ale", st=1, ak=1, gag=1)
u("montaz_troje", "montaz", "PŚ", "naj", "So three editors rebuilt it scene by scene: Marcia Lucas, Richard Chew and Paul Hirsch.",
  "Troje montażystów (podpisy) przy jednym stole: nożyczki, klej, pasek taśmy idzie z rąk do rąk i układa się w równą linię.",
  "dlatego", ak=1)
u("pokaz_cisza", "pokaz77", "PO", "naj", "He showed a rough cut to his director friends, and the room turned chilly.",
  "Zawieszka „FEBRUARY 1977”: kanapy, dym z popcornu; światło zapala się, rząd przyjaciół siedzi nieruchomo i zapina swetry; jednemu "
  "z ust wypada kukurydza.", "ale", st=1, ak=1, gag=1)
u("pokaz_depalma", "pokaz77", "Z", "szarp", "As Steven Spielberg tells it, Brian De Palma tore into that endless opening text.",
  "Zbliżenie: De Palma (podpis) wstaje, z tekstem początku owiniętym wokół szyi jak zbyt długi szalik; próbuje znaleźć jego koniec.",
  "dlatego", st=1, gag=1)
u("pokaz_nowy", "kartka", "D", "naj", "So De Palma and a friend rewrote it themselves, just months before the premiere.",
  "Detal: dwie pary dłoni z nożyczkami tną długi pasek tekstu; ścinki spadają jak śnieg, zostają trzy krótkie akapity (litery zatarte).",
  "dlatego", ak=1)

# ── Numer, który miał być żartem, 1976–1977 ──
u("kurtz_pomysl", "montaz", "PP", "naj", "Lucas and his producer, Gary Kurtz, had been playing with a mischievous idea.",
  "Montażownia: Kurtz (podpis) i Lucas chichoczą nad stołem; z kosza ze ścinkami wystaje i chowa się rzymska cyfra.", "ale", gag=1)
u("kurtz_srodek", "kartka", "D", "szarp", "What if they called it Episode Three, Four or Five, something from the middle?",
  "Detal: III, IV i V siedzą na liniach kartki jak ptaki na drucie; ołówek celuje w każdą po kolei, każda udaje, że jej nie ma.",
  "dlatego", ak=1, gag=1)
u("kurtz_serial", "telewizor", "PP", "naj", "It would feel like those Saturday mornings: you walk in, and you've already missed the start.",
  "Ten sam pokój z lat 50.: chłopiec w piżamie siada przed telewizorem, a obok niego siadają dorosły Lucas i Kurtz, też w piżamach, "
  "też z płatkami.", "dlatego", gag=1)
u("fox_nie", "fox", "PO", "szarp", "But Fox hated that, because it would only confuse the audience.",
  "Gabinet: cyfra IV wchodzi dumnie po stole; zarząd bez słowa podnosi stół z jednej strony i cyfra zjeżdża prosto za okno.", "ale",
  st=1, ak=1, gag=1)
u("fox_racja", "fox", "Z", "naj", "Kurtz later admitted that Fox was right.",
  "Zbliżenie: Kurtz przy oknie, za szybą cyfra IV macha i znika w dole; Kurtz wzrusza ramionami i zasłania musztardową zasłonę.",
  "dlatego", gag=1, p="s")
u("kina32", "kino77", "PP", "jaz", "The movie opened with no number at all, in just thirty-two theaters.",
  "Zawieszka „MAY 25, 1977”: ulica przed kinem, na szyldzie pusty prostokąt po cyfrze; bileter dmucha na niego i przeciera rękawem.",
  "dlatego", st=1, ak=1)
u("premiera_zapomnial", "naroznik", "PŚ", "naj", "Lucas was so busy that he forgot it was opening day.",
  "Bar naprzeciwko: Lucas (podpis) z hamburgerem, oczy podparte zapałkami; za szybą narasta tłum, on odwraca się dopiero, gdy ktoś "
  "prosi go o wolne krzesło.", "ale", gag=1)
u("premiera_kolejka", "kino77", "PO", "odj", "Across the street, the line for his own movie went around the block.",
  "Ulica: kolejka skręca za róg, wraca z drugiej strony i ustawia się sama za sobą; pies na końcu trzyma w pysku bilet.", "dlatego",
  ak=1, gag=1, pu=1)
u("fox_drugi", "fox", "Z", "naj", "So Fox asked for another one, and the story suddenly needed more story.",
  "Zbliżenie: ten sam zarząd, teraz z serduszkami w oczach, wysuwa po stole pustą kartkę; kartka zatrzymuje się na nosie Lucasa.",
  "dlatego", st=1, gag=1)

# ── Ojciec, 1977–1980 ──
u("prawa_splata", "fox", "PŚ", "naj", "But Fox had given those rights away, so the next movie belonged to him.",
  "Zarząd szuka kartki w koszu, pod stołem i w cudzych kieszeniach; Lucas zdejmuje kapelusz, kartka leży na jego głowie złożona w "
  "samolocik.", "ale", ak=1, gag=1, pu=1)
u("finansuje", "bank", "PO", "naj", "He was paying for the sequel himself, so a flop could have ruined him.",
  "Bank: Lucas kładzie na ladzie dom, warsztat i kapelusz; bankier otwiera sejf wielki jak kamienica i wręcza mu jedną walizkę i bardzo "
  "długą smycz do niej.", "dlatego", st=1, ak=1, gag=1)
u("brackett_wejscie", "dom_brackett", "PP", "naj", "To write it, he hired Leigh Brackett, a veteran of westerns and space adventures.",
  "Dom pisarki: Leigh Brackett (podpis) przy maszynie; z lewej strony kartki galopuje papierowy koń, z prawej wylatuje rakieta, "
  "Brackett jednym palcem ustawia ruch.", "dlatego", ak=1, gag=1)
u("brackett_duch", "dom_brackett", "Z", "naj", "In her draft, Luke meets his father's ghost, so the villain is somebody else.",
  "Zbliżenie: z wałka maszyny wysuwa się półprzezroczysty manekin w kapeluszu i uprzejmie kłania się manekinowi bohatera; w kącie "
  "drugi manekin, czarny, patrzy na zegarek.", "ale", st=1, gag=1)
u("brackett_smierc", "dom_pusty", "PŚ", "stat", "Just weeks after finishing it, Leigh Brackett died of cancer.",
  "Scena poważna: ta sama maszyna, przykryta, obok kubek i okulary. Kurz w smudze światła. Muzyka milknie.", "ale", st=1, pow_=1,
  ci=1, p="b")
u("lucas_sam", "pokoj78", "PP", "naj", "So Lucas had to write the next version himself, all of it by hand.",
  "Scena poważna: deszcz na szybie, jedna lampa; Lucas siada, długo patrzy na pustą kartkę i zaczyna pisać.", "dlatego", st=1, pow_=1)
u("lucas_ojciec", "kartka", "D", "naj", "And in those handwritten pages, the villain turns out to be the hero's father.",
  "Detal: ołówek staje w pół słowa; cienie dwóch manekinów na kartce, czarnego i zwykłego, powoli nachodzą na siebie i pasują co do "
  "milimetra.", "dlatego", st=1, ak=1, pu=1)
u("lucas_znika", "pokoj78", "Z", "szarp", "But the typed copy leaves that out, and Lucas said it was to stop leaks.",
  "Zbliżenie: Lucas zakleja akapit taśmą, taśmę plastrem, plaster kartką, a na kartce siada; rozgląda się, czy manekin nie słyszał.",
  "ale", gag=1, st=1)
u("numer_piec", "archiwum", "D", "naj", "But within months, the title page says Episode Five: the whole story has jumped three places.",
  "Detal: zielona lampa, strona tytułowa; dwie kreski II trącają się łokciami i pochylają ku sobie, aż robi się z nich V, która zakłada "
  "kapelusz.", "ale", ak=1, pu=1)
u("liczenie", "tablica", "PP", "naj", "And if the sequel is Five, the old movie has to become Four.",
  "Ściana z korkiem: V staje na swoim miejscu, a puste miejsce obok zaczyna dzwonić jak budzik; zza regału wygląda IV z walizką.",
  "dlatego", ak=1, gag=1)
u("trzy_puste", "tablica", "PO", "odj", "That leaves three empty places in front, just the right size for a villain's past.",
  "Szeroko: czerwony sznurek napina się w lewo, a na jego początku kołyszą się trzy puste ramki, tak duże, że zasłaniają pół ściany.",
  "dlatego", st=1, pu=1)
u("snieg79", "snieg79", "PO", "szarp", "Filming began in Norway, in a snowstorm so bad they shot it from the hotel door.",
  "Zawieszka „NORWAY, 1979”: ta sama mała chmura z walizką, teraz w szaliku i nausznikach, siada na hotelu; ekipa kręci przez "
  "uchylone tylne drzwi.", "ale", st=1, ak=1, gag=1)
u("plan_falsz", "plan79", "PP", "szarp", "The secret was so dangerous that the actor in the mask was given a fake line.",
  "Pomost nad materacami: scenariusz podany aktorowi w hełmie z wiadra zamyka się na kłódkę; suflerka za kulisami trzyma drugi, "
  "prawdziwy, w klatce na ptaki.", "dlatego", st=1, ak=1, gag=1)
u("plan_hamill", "plan79", "Z", "naj", "Mark Hamill learned the real one just before the cameras rolled.",
  "Zbliżenie: ktoś szepcze Hamillowi (podpis) do ucha; oczy robią mu się coraz większe, a wentylator zdmuchuje szepczącemu kapelusz.",
  "ale", ak=1, gag=1)
u("kino_1980", "kino81", "PO", "naj", "So audiences in 1980 got two surprises: a father, and an Episode Five.",
  "Sala: blask ekranu na twarzach; cały rząd wciąga powietrze naraz, firanki lecą w stronę widowni, a jeden widz liczy na palcach "
  "i kończy na pięciu.", "dlatego", ak=1, gag=1)
u("dopis", "kabina", "D", "naj", "And in April 1981, the first movie finally had a Four pasted onto it.",
  "Detal: kabina projekcyjna; dłoń w białej rękawiczce wkleja w starą taśmę świeży pasek z IV; IV przeciska się przez bramkę "
  "projektora i poprawia krawat.", "dlatego", ak=1, pu=1)

# ── Dwie wersje, 1979–1983 ──
u("lucas_wersja", "brama", "PP", "jaz", "Lucas tells it differently: one enormous script, cut up, starting in the middle.",
  "Aleja wytwórni: Lucas pcha taczkę z maszynopisem wyższym od palm; przecina go piłą i odjeżdża ze środkowym plastrem jak z arbuzem.",
  "ale", st=1, ak=1, gag=1)
u("kurtz_nieprawda", "archiwum", "Z", "szarp", "That's not true, said Kurtz; there wasn't enough material for other movies.",
  "Zbliżenie: Kurtz pod zieloną lampą otwiera wielkie pudło po maszynopisie; w środku jedna mała kartka i mól.", "ale", st=1, gag=1)
u("uczciwie", "regaly", "PP", "pan", "In fairness, Lucas did have notes on the past, around fifteen pages of them.",
  "Regały po sufit: archiwistka wjeżdża drabiną na samą górę, zdejmuje jedyną cienką teczkę i zdmuchuje z niej kurz; kurz jest grubszy "
  "od teczki.", "ale", gag=1)

# ── Szesnaście lat, 1983–1999 ──
u("czekanie", "ranczo", "PO", "odj", "But after the third film he stopped, and the wait lasted sixteen years.",
  "Kalifornia: huśtawka na dębie, pory roku przesuwają się na szynach; trzy puste ramki stoją przy skrzynce na listy i siwieją.",
  "ale", st=1, ak=1)
u("czekanie_dzieci", "ranczo", "PŚ", "naj", "He wanted to raise his kids, and the past had one practical problem.",
  "Lucas buja huśtawkę, dziecko w kartonowym pudełku robi „ziuum”; za płotem puste ramki przepychają się, żeby zajrzeć.", "dlatego",
  gag=1, st=1)
u("tanie", "ilm_zewn", "PP", "jaz", "The first three movies had been designed to be cheap: deserts, forests, no giant crowds.",
  "Parking przed magazynem: na wózkach przejeżdżają gotowe światy, każdy zrobiony z jednego krzaka i kupki piasku; metki z ceną "
  "powiewają na wietrze.", "dlatego", gag=1)
u("wielkie", "ilm", "PO", "szarp", "But the beginning needed enormous cities, and nobody could build models that big.",
  "Magazyn: modelarze dostawiają kolejne piętro papierowego miasta; miasto wybija dach, przechyla się i składa jak harmonijka.",
  "ale", st=1, ak=1, gag=1)
u("dinozaury", "ilm93", "PP", "szarp", "But in 1993, his own effects company brought dinosaurs back with computers.",
  "Ciemny pokój: programistka wciska Enter, z monitora wysuwa się ogromny papierowy pysk i delikatnie zjada jej kanapkę.", "ale",
  ak=1, gag=1)
u("siada", "pokoj94", "PP", "naj", "So on the first of November 1994, Lucas sat down to write the beginning.",
  "Złote drzewa za oknem: Lucas siada, ostrzy ołówek; ramki I, II, III ustawiają się za nim i wstrzymują oddech, szyba zachodzi parą.",
  "dlatego", ak=1, pu=1, gag=1)
u("zna_koniec", "kartka", "D", "naj", "But the whole world knew the ending, so he had to write towards it.",
  "Detal: na dole kartki stoi już kropka i cień czarnego manekina; ołówek zaczyna od góry i co chwilę zerka w dół.", "ale", st=1)
u("burza97", "pustynia97", "PO", "szarp", "He returned to Tunisia, a storm wrecked the sets, and he took it as a good omen.",
  "Zawieszka „TUNISIA, 1997”: noc, reflektory; stara mała chmura z walizką puka do namiotu, uśmiecha się i rozpakowuje piasek.",
  "ale", st=1, ak=1, gag=1)
u("zwiastun", "kino98", "PP", "jaz", "Fans paid full price just for the trailer, and some left before the movie.",
  "Hol kina, zawieszka „NOVEMBER 1998”: tłum wbiega z popcornem, mija bileterkę, po sekundzie wybiega z powrotem zachwycony; bileterka "
  "została w obrotowych drzwiach.", "dlatego", ak=1, gag=1)
u("jeden_1999", "kino99", "PO", "naj", "So in May 1999, a movie called Episode One finally opens.",
  "Majowa noc: namioty na chodniku, latarki; papierowa I schodzi z dachu kina po linie, wszyscy podnoszą głowy.", "dlatego", ak=1)
u("windu", "regaly", "Z", "naj", "And one of its heroes carries that old name, with a single letter changed: Mace Windu.",
  "Zbliżenie: szuflada z 1973 r. otwiera się; człowieczek z marginesu, osiwiały, mruży oczy od światła i poprawia sobie ostatnią "
  "literę nazwiska.", "dlatego", pu=1, gag=1)
u("windu_lata", "kartka", "D", "odj", "That name had been waiting for twenty-six years.",
  "Detal: człowieczek schodzi z marginesu starej kartki, przechodzi po blacie i siada na pierwszej stronie nowej.", "dlatego", ak=1)
u("luty_2027", "kino81", "PP", "pan", "And in February 2027, the original comes back, the version from before the number.",
  "Sala kinowa, dziś: ekran świeci na twarze; cyfra IV, z walizką w dłoni, wstaje z fotela, przeprasza cały rząd i wychodzi.",
  "ale", ak=1, gag=1)
