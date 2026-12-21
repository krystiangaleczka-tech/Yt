"""Wspólna pula ujęć szkiców filmu o Nintendo. Warianty A/B/C (warianty.py) biorą z niej ujęcia i zmieniają kwestie.

Fakty i źródła każdej kwestii: ../KARTA.md, sekcja 2. Zasada reżysera: bez logo i postaci z gier w kadrze — automat stoi
tyłem albo bokiem, ekran świeci na twarze, rysunki widać od odwrotnej strony; nazwy gier mówi tylko lektor.
"""

KADRY = {"PO", "PP", "PŚ", "Z", "D", "TYT"}

# klucz: (sceneria, podejście i paleta, plener?)
MIEJSCA = {
    "zapowiedz": ("Zapowiedź", "skróty pięciu najmocniejszych ujęć na czarnym tle", False),
    "brama65": ("Fabryka kart", "1 · ulica przed fabryką w Kioto, noc, deszcz, granat i żółte latarnie", True),
    "hala65": ("Fabryka kart", "2 · hala maszyn do kart, stalowa zieleń i czerwień kart", False),
    "muzeum_zewn": ("Fabryka kart", "3 · inna fabryka kart tej samej firmy (Uji, 1969) jako muzeum, 2024, jasny poranek", True),
    "nora": ("Świat kart", "1 · nora hazardu, świece, dym, czerń i cynober", False),
    "sklep59": ("Świat kart", "2 · słoneczny sklep z kartami, 1959, krem i błękit", False),
    "magazyn_kart": ("Świat kart", "3 · magazyn talii, których nikt nie kupuje, szarość i kurz", False),
    "gabinet": ("Gabinet prezesa", "1 · dzień, ciemne drewno, tablica z planami", False),
    "gabinet_noc": ("Gabinet prezesa", "2 · noc, jedna lampa, tablica z planami skreślona", False),
    "gabinet81": ("Gabinet prezesa", "3 · 1981, jasne drewno, regał zabawek w miejscu tablicy", False),
    "biurko": ("Gabinet prezesa", "detal · blat z księgą długów i czerwonym atramentem", False),
    "korytarz": ("Gabinet prezesa", "przedpokój · długi korytarz i drzwi prezesa na końcu", False),
    "taxi61": ("Ulica w Kioto", "1 · postój taksówek, dzień, pomarańcz i turkus", True),
    "zabawki66": ("Ulica w Kioto", "2 · grudniowy śnieg przed sklepem z zabawkami, złoto okna", True),
    "limuzyna80": ("Ulica w Kioto", "3 · popołudniowy korek, wnętrze i bok limuzyny", True),
    "kuchnia61": ("Fabryka ryżu", "biel kafli, para, czerwone kontrolki", False),
    "warsztat65": ("Warsztat", "1 · kąt narzędziowy po godzinach, bursztynowa lampa", False),
    "warsztat80": ("Warsztat", "2 · pracownia konstruktorów, schematy i kalkulatory", False),
    "warsztat97": ("Warsztat", "3 · pusty stół, jedna lampa, zimne światło", False),
    "pokoj66": ("Dom", "pokój dziecka, tatami, gwiazdkowa lampka", False),
    "kregielnia73": ("Strzelnica", "kręgielnia zamieniona w strzelnicę, czerń i laserowa czerwień", False),
    "stacja73": ("Strzelnica", "plener · stacja benzynowa bez paliwa, kolejka aut, świt", True),
    "pociag": ("Podróż", "przedział pociągu, zachód słońca smuży po szybie", False),
    "sala_spotkan": ("Podróż", "sala spotkania, białe obrusy, dwaj prezesi obok siebie", False),
    "statek80": ("Ameryka", "1 · frachtowiec na oceanie, księżyc, fale na listwach", True),
    "salon_usa": ("Ameryka", "2 · salon gier, neon różowy i cyjan, automaty tyłem", False),
    "magazyn_usa": ("Ameryka", "3 · ciemny magazyn, rzędy zgaszonych automatów", False),
    "ulica_usa": ("Ameryka", "4 · nocna ulica przed salonem gier, kolejka, neon w kałużach", True),
    "bar_usa": ("Ameryka", "5 · bar pod Seattle, zielona lampa nad bilardem, dym i drewno", False),
    "deska81": ("Kioto 1981", "deska kreślarska pod oknem, papier i ołówki, poranek", False),
    "stol81": ("Kioto 1981", "detal · pulpit automatu z jednym guzikiem", False),
    "stol89": ("Kioto 1989", "detal · szuflada tanich części i szara obudowa", False),
    "targi95": ("Kioto 1995", "hala targowa, czerwony blask gogli", False),
    "droga97": ("Podróż", "plener · pusta droga jesienią, mgła, bez ludzi", True),
    "muzeum": ("Muzeum", "sala z długą ladą i piłkami na torach, ciepła biel", False),
}

PULA = {}


def u(k, m, kadr, ruch, kw, opis, lacz="", *, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u", sec=None, bt=""):
    """lacz: 'ale' / 'dlatego' (test Retencji), st stawka, ak akcja, pow_ powaga, pu puenta, ci celowa cisza, p pauza."""
    assert kadr in KADRY and m in MIEJSCA and k not in PULA, k
    PULA[k] = dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, lacz=lacz, st=st, ak=ak, gag=gag, pow=pow_, pu=pu, ci=ci,
                   p=p, sec=sec, bt=bt or k)


IDEA_EN = "The boss's plan doesn't save a company — the person nobody was counting on does."

# ── Zapowiedź: 5 skrótów, lektor mówi ideę od 1. sekundy ──
u("zap_1", "zapowiedz", "PP", "szarp", IDEA_EN, "Skrót: garnek z ryżem wystrzela pokrywkę pod sufit; uderzenie.", ak=1, sec=0.9)
u("zap_2", "zapowiedz", "D", "naj", "", "Skrót: składane ramię rozwija się przez cały kadr i łapie czerwoną piłkę; uderzenie.", ak=1, sec=1.3)
u("zap_3", "zapowiedz", "PO", "odj", "", "Skrót: na nitkach gasną rzędy automatów w ciemnym magazynie; uderzenie.", ak=1, sec=0.9)
u("zap_4", "zapowiedz", "PŚ", "szarp", "", "Skrót: gangster ciska talię kart prosto w kamerę; uderzenie.", ak=1, sec=1.3)
u("zap_5", "zapowiedz", "Z", "naj", "", "Skrót: dłoń w roboczym rękawie sięga do klamki drzwi prezesa; ściemnienie.", ak=1, sec=1.7)

# ── Gangsterzy i konserwator, 1965 ──
u("gang_brama", "brama65", "PO", "naj", "Furious gangsters keep turning up at a playing-card factory in Kyoto.",
  "Noc, deszcz, zawieszka „KYOTO, 1965”. Trzej gangsterzy w kapeluszach walą pięściami w bramę; na „furious” brama wygina się "
  "do środka, a strażnik podpiera ją stołkiem.", st=1, ak=1, gag=1)
u("gang_karty", "brama65", "Z", "szarp", "They've lost serious money, and they blame defective cards.",
  "Zbliżenie: gangster rozkłada talię w wachlarz, jedna karta jest wyraźnie szersza; przygląda się jej pod światło latarni "
  "i zgrzyta zębami.", "dlatego", st=1, ak=1, gag=1)
u("gang_yokoi", "hala65", "PP", "jaz", "So a young repairman named Gunpei Yokoi has to watch over the machines.",
  "Hala maszyn: Yokoi w kombinezonie biegnie z oliwiarką od maszyny do maszyny, łapie kartę w locie i mierzy ją linijką; "
  "podpis GUNPEI YOKOI.", "dlatego", ak=1)
u("gang_bankrut", "biurko", "D", "naj", "But gangsters aren't the worst of it: the factory is called Nintendo, and it's going broke.",
  "Detal blatu prezesa: księga, w której czerwony atrament sam zalewa stronę; łomot do bramy przesuwa kałamarz ku krawędzi.",
  "ale", st=1, ak=1)
u("gang_pytanie", "hala65", "Z", "naj", "So how did a man hired to watch machines rescue the entire business?",
  "Zbliżenie na Yokoia: ociera czoło, zostawia smugę smaru i rozgląda się, czy na pewno mowa o nim.", "dlatego", gag=1, ci=1)
u("gang_most", "gabinet", "PŚ", "naj", "First, the president had to run out of ideas of his own.",
  "Gabinet: Yamauchi (podpis HIROSHI YAMAUCHI) dumnie przybija do tablicy dziesiątą kartkę PLAN; tablica trzeszczy.",
  "dlatego", gag=1, p="s")

# ── Plany prezesa, 1949–1965 ──
u("plan_rodzina", "gabinet", "PP", "pan", "Hiroshi Yamauchi had run the family card business since he was twenty-two.",
  "Młody Yamauchi siada w za dużym fotelu przodków; nogi nie sięgają podłogi, portrety na ścianie patrzą na niego z góry.",
  "dlatego", gag=1)
u("plan_nora", "nora", "D", "naj", "It had sold handmade cards since 1889, but its best customers were gamblers.",
  "Detal: dłoń rzemieślnika odbija kartę z drewnianego klocka; gotowa karta jedzie na nitce w bok i ląduje w dłoni gracza "
  "z sygnetem, w norze hazardu obok.", "ale", ak=1)
u("plan_talia", "nora", "PO", "odj", "They called a game by rubbing their noses, and opened a fresh deck every time.",
  "Nora hazardu, świece: gracz pociera nos, odźwierny pociera nos, po chwili cała sala; jeden zwyczajnie kicha i też dostaje "
  "karty. Zużyte talie lecą za plecy, stos przerasta stół.", "dlatego", gag=1, ak=1)
u("plan_rodziny", "sklep59", "PP", "naj", "But he wanted respectable customers, so he put Disney characters on his cards.",
  "Słoneczny sklep, zawieszka „1959”: matki i dzieci w kolejce, talie w papierkach obrócone rewersem; gangster w kapeluszu "
  "grzecznie stoi na końcu z siatką na zakupy.", "ale", gag=1)
u("plan_przesyt", "magazyn_kart", "PŚ", "odj", "Families loved them, but a family with one deck never needs another.",
  "Magazyn: stos talii rośnie, sprzedawca dostawia drabinę, stos rośnie dalej, a w drzwiach nie ma nikogo.", "dlatego", st=1, ak=1)
u("plan_wszystko", "gabinet", "Z", "naj", "So the president decided he could sell anything at all.",
  "Zbliżenie: Yamauchi zdejmuje z tablicy kartkę CARDS i z powagą przypina ANYTHING.", "dlatego", st=1, gag=1)
u("plan_taxi", "taxi61", "PO", "jaz", "His taxis reportedly did fine, until the drivers' union demanded better pay.",
  "Postój w Kioto, zawieszka „1960s”: taksówki ruszają równo jak w balecie; na „union” wszystkie naraz hamują, kierowcy wysiadają "
  "i siadają na maskach.", "dlatego", st=1, ak=1, gag=1)
u("plan_ryz", "kuchnia61", "PP", "szarp", "So he cooked up instant rice, and it failed faster than it boiled.",
  "Biała fabryka: Yamauchi z łyżką kosztuje przed komisją, przełyka z trudem; pokrywka wylatuje, ryż oblepia komisję po czubki "
  "kapeluszy.", "dlatego", st=1, ak=1, gag=1)
u("plan_hotel", "gabinet", "PŚ", "pan", "The internet adds love hotels, but company filings show no trace of a single one.",
  "Ręka maszynisty wsuwa zza kulis różowy neon HOTEL; urzędnik z lupą sprawdza półkę rocznych sprawozdań, kręci głową, neon "
  "odjeżdża ze wstydem.", "ale", gag=1, ak=1)
u("plan_1964", "magazyn_kart", "PO", "odj", "By now the card boom was over too, and losses piled up at the door.",
  "Magazyn w półmroku: listonosz wrzuca czerwone koperty, które zasypują drzwi; światło gaśnie rząd po rzędzie.", "ale", st=1, ak=1)
u("plan_upadek", "gabinet_noc", "Z", "naj", "Now Yamauchi quietly braced himself for bankruptcy.",
  "Scena poważna: noc, jedna lampa; Yamauchi sam przy biurku, tablica z planami skreślona. Powoli gasi lampę.",
  "dlatego", st=1, pow_=1, ci=1, p="b")
u("plan_zasiew", "warsztat65", "D", "naj", "But his rescue was already on the payroll, with time to kill.",
  "Ciemność; w dole zapala się bursztynowa lampa warsztatu, a dłoń w kombinezonie skręca dwie listewki.", "ale", p="a")

# ── Ramię, 1965–1970 ──
u("reka_dyplom", "hala65", "PP", "naj", "Yokoi had studied electronics, and now he stared at card machines all day.",
  "Yokoi na stołku przed maszyną; karty lecą, głowa opada mu w ich rytmie, dyplom służy za podkładkę pod kubek.", "ale", gag=1)
u("reka_warsztat", "warsztat65", "PŚ", "naj", "So he slipped into the company's machine shop and built himself a toy.",
  "Po godzinach: Yokoi ogląda się przez ramię i dokłada kolejną listewkę; konstrukcja rozciąga się harmonijką.", "dlatego", ak=1)
u("reka_chwyt", "hala65", "PO", "jaz", "It was a folding arm that snatched things from across the room.",
  "Cała hala: ramię wysuwa się nad maszynami i zabiera brygadziście kanapkę sprzed ust; brygadzista gryzie powietrze.",
  "dlatego", ak=1, gag=1)
u("reka_wezwanie", "hala65", "Z", "szarp", "But word of it reached the president, and the president sent for him.",
  "Zbliżenie: ramię zwija się Yokoiowi za plecy; na jego twarz pada cień posłańca z kartką PRESIDENT'S OFFICE.", "ale", st=1, ak=1)
u("reka_drzwi", "korytarz", "PO", "naj", "Yokoi walked in fully expecting to be chewed out.",
  "Długi korytarz: mały Yokoi z zabawką pod pachą idzie do wielkich drzwi, które z każdym krokiem robią się większe.",
  "dlatego", st=1, ak=1, gag=1)
u("reka_rozkaz", "gabinet", "PŚ", "naj", "Instead, Yamauchi studied the thing and told him to turn it into a game.",
  "Yamauchi bez uśmiechu ściska rączki, ramię przez cały gabinet zdejmuje z tablicy kartkę PLAN; obaj patrzą na pustą pinezkę.",
  "ale", ak=1, gag=1)
u("reka_zaklad", "gabinet_noc", "D", "naj", "The man who failed at rice was now betting Christmas on a repairman's toy.",
  "Detal tablicy: ostatnia pinezka, a na niej zamiast planu wisi złożone ramię; cień ramienia rośnie na ścianie.", "dlatego", st=1)
u("reka_nazwa", "warsztat65", "PP", "pan", "So the arm got some balls to grab and a heroic name: the Ultra Hand.",
  "Na stole trzy piłki i stojak; Yokoi ćwiczy chwyt, piłka ucieka, ramię goni ją przez cały warsztat i łapie w ostatniej chwili.",
  "dlatego", ak=1, gag=1)
u("reka_milion", "zabawki66", "PO", "odj", "Nobody had planned it, yet it became the company's first million-seller.",
  "Śnieg, zawieszka „DECEMBER 1966”: kolejka przed sklepem; z drzwi co sekundę wystrzela nowe ramię z dzieckiem na końcu, "
  "licznik na daszku dochodzi do 1,000,000.", "ale", ak=1, gag=1, pu=1)
u("reka_dzieci", "pokoj66", "PŚ", "szarp", "The factory that once supplied gamblers was now arming children.",
  "Pokój dziecka: ramię bezgłośnie zabiera śpiącemu ojcu okulary, gazetę, a na końcu kapcia.", "dlatego", gag=1, ak=1)
u("reka_awans", "hala65", "PP", "odj", "So Yokoi never went back to the machines, because his new job was inventing.",
  "Yokoi odwiesza kombinezon na maszynę; ramię samo wraca i zabiera jeszcze oliwiarkę na pamiątkę.", "dlatego", gag=1)
u("reka_milosc", "warsztat80", "D", "naj", "He even sold couples a meter that measured love through their hands.",
  "Detal: para trzyma miernik za dwie kulki, wskazówka drży; za nimi Yokoi dyskretnie dmucha w druty, wskazówka wali w koniec skali.",
  "dlatego", gag=1)
u("reka_koniec", "gabinet", "Z", "naj", "But success gave the president a dangerous feeling: he had a plan again.",
  "Zbliżenie: Yamauchi rozwija nową, dwa razy większą tablicę; pinezki w jego dłoni błyszczą jak naboje.", "ale", st=1, gag=1, p="a")

# ── Laser, dług i grypa szofera, 1973–1980 ──
u("dlug_laser", "kregielnia73", "PO", "naj", "He would turn old bowling alleys into laser shooting ranges.",
  "Zawieszka „1973”: kręgle zjeżdżają w dół, z sufitu na nitkach opuszczają się gliniane rzutki i czerwone smugi.", "dlatego", ak=1)
u("dlug_kredyt", "kregielnia73", "PP", "pan", "Yokoi built the guns, crowds came, and Nintendo borrowed heavily to build more.",
  "Goście w garniturach strzelają do cieni ptaków; za ladą kasjer zamiast biletów stempluje LOAN, LOAN, LOAN.", "dlatego", st=1, gag=1, ak=1)
u("dlug_ropa", "stacja73", "PO", "odj", "But the oil crisis hit, and nearly every order was cancelled.",
  "Świt nad stacją benzynową z kartką NO GAS; kolejka aut bez końca, wiatr niesie telegramy CANCELLED między maskami.", "ale", st=1, ak=1)
u("dlug_suma", "biurko", "D", "naj", "That left a reported five billion yen of debt on one desk.",
  "Detal: księga długów spada na blat, blat pęka, pod nim druga księga; cyfry ¥5,000,000,000 nie mieszczą się na stronie.",
  "dlatego", st=1, ak=1, pu=1)
u("dlug_lata", "gabinet_noc", "PŚ", "stat", "For about seven years the company dragged that debt behind it.",
  "Yamauchi idzie przez gabinet, za nim na linie jedzie księga jak kotwica i żłobi podłogę; kalendarz zrzuca kartki.", "dlatego", st=1)
u("auto_grypa", "limuzyna80", "PP", "szarp", "The way out appeared the day the president's chauffeur caught the flu.",
  "Podjazd: szofer kicha tak, że czapka ląduje na masce limuzyny; Yamauchi stoi z teczką i patrzy na zegarek.", "ale", ak=1, gag=1)
u("auto_yokoi", "limuzyna80", "PŚ", "naj", "So his head of development had to drive him across town: Gunpei Yokoi.",
  "Czapka szofera spada na głowę Yokoiowi i zasłania mu oczy; rusza z piskiem, Yamauchi wciska się w fotel.", "dlatego", ak=1, gag=1)
u("auto_pasazer", "limuzyna80", "Z", "naj", "For once the boss couldn't walk out, so Yokoi started talking.",
  "Zbliżenie w lusterku: oczy Yokoia; z tyłu Yamauchi ostrożnie próbuje klamki, zamek klika.", "dlatego", st=1, gag=1)
u("auto_pociag", "pociag", "PP", "naj", "On a train he had seen a bored businessman playing with a pocket calculator.",
  "Przedział o zachodzie: urzędnik z powagą wciska klawisze pod gazetą, na szybie odbija się jego uśmiech; Yokoi zerka zza oparcia.",
  "dlatego", gag=1)
u("auto_pomysl", "warsztat80", "D", "naj", "Why not sell that man a game he could hide in his hands?",
  "Detal stołu: z kalkulatora odpadają klawisze liczb, zostają dwa; dłonie zamykają się na płytce, spomiędzy palców bije światło.",
  "dlatego", ak=1)
u("auto_sharp", "sala_spotkan", "PŚ", "pan", "At that very meeting, the president sat next to the head of Sharp, the calculator maker.",
  "Długi stół: winietki przesuwają się na nitkach, aż dwaj prezesi siedzą ramię w ramię; Yamauchi wyjmuje z kieszeni kalkulator.",
  "dlatego", ak=1)
u("auto_gra", "pociag", "PP", "jaz", "So a case of flu became the Game and Watch, and it sold in the millions.",
  "Ten sam przedział: gazety opadają jedna po drugiej, cały wagon garniturów gra pod nimi; konduktor też.", "dlatego", ak=1, gag=1)
u("auto_splata", "biurko", "D", "odj", "It reportedly wiped out the debt with billions of yen to spare.",
  "Detal: dłoń prezesa stempluje PAID, pęknięty blat prostuje się, księga chudnie do jednej kartki.", "dlatego", ak=1, pu=1)
u("auto_dwa", "gabinet81", "PŚ", "naj", "That made two rescues, and neither one had been anybody's plan.",
  "Yamauchi stawia na regale kieszonkową grę obok składanego ramienia i długo patrzy na trzecie, puste miejsce.", "dlatego", st=1, pu=1)
u("auto_morze", "statek80", "PO", "naj", "But the third disaster was already at sea.",
  "Noc na oceanie: frachtowiec przechyla się na falach z listew, skrzynie jadą po pokładzie w jedną, potem w drugą stronę.",
  "ale", st=1, ak=1, p="a")

# ── Dwa tysiące martwych automatów, 1980–1981 ──
u("usa_test", "salon_usa", "PP", "pan", "Radar Scope had looked like a hit in a few test arcades in Seattle.",
  "Salon gier: trzej gracze tłoczą się przy jednym automacie (ekran odwrócony, blask na twarzach); Arakawa z podpisem liczy "
  "monety i zapala się jak neon.", "dlatego")
u("usa_zaklad", "salon_usa", "Z", "naj", "So Yamauchi's son-in-law bet most of the American branch's money on three thousand machines.",
  "Zbliżenie: Minoru Arakawa podpisuje zamówienie; zero po zerze dopisuje się samo, uśmiech zostaje, brew zaczyna drgać.",
  "dlatego", st=1, gag=1)
u("usa_rejs", "statek80", "PP", "stat", "The voyage from Japan took four months, and by then players had moved on.",
  "Pokład: marynarzowi rośnie broda, mewa zakłada gniazdo na skrzyni, pisklęta odlatują.", "ale", st=1, gag=1, ak=1)
u("usa_magazyn", "magazyn_usa", "PO", "odj", "Two thousand of them ended up unsold in a dark warehouse.",
  "Magazyn: Arakawa pociąga dźwignię światła, zapalają się rzędy automatów aż po horyzont, a potem gasną jeden po drugim.",
  "dlatego", st=1, ak=1, ci=1, p="b")
u("usa_telefon", "magazyn_usa", "Z", "naj", "So he begged Kyoto for a new game to put inside the old machines.",
  "Zbliżenie: Arakawa ze słuchawką kłania się przed telefonem coraz niżej, aż znika pod kadrem; zostaje sam kabel.",
  "dlatego", st=1, gag=1)
u("usa_zajeci", "warsztat80", "PO", "pan", "But Kyoto's top designers were all busy with other projects.",
  "Pracownia: rząd konstruktorów z nosami w schematach; dzwoniący telefon wędruje od biurka do biurka, każdy odsuwa go łokciem.",
  "ale", st=1, gag=1, ak=1)
u("art_malarz", "deska81", "PP", "naj", "That left a staff artist who had never designed a game of his own.",
  "Telefon spada z ostatniego biurka na deskę kreślarską; Shigeru Miyamoto (podpis) łapie go pędzlem w zębach.", "dlatego", ak=1, gag=1)
u("art_zart", "gabinet81", "PŚ", "naj", "When he was hired, Yamauchi reportedly grumbled that he needed engineers, not painters.",
  "Wspomnienie, zawieszka „1977”: Yamauchi ogląda teczkę rysunków do góry nogami; młody Miyamoto delikatnie ją odwraca.",
  "ale", gag=1)
u("art_wolny", "deska81", "Z", "stat", "Miyamoto later joked that nobody else was available.",
  "Zbliżenie: Miyamoto ogląda się w lewo i w prawo na puste krzesła, wzrusza ramionami i ostrzy ołówek.", "dlatego", gag=1)
u("art_szkice", "deska81", "D", "naj", "He drew idea after idea, but drawings can't walk upstairs by themselves.",
  "Detal: kartki widać tylko od spodu, ołówek prześwituje; jedna próbuje zejść z deski na papierowych rogach i spada.",
  "ale", st=1, gag=1, ak=1)
u("art_niesie", "korytarz", "PO", "jaz", "So somebody picked them up and took them to the president himself.",
  "Ten sam długi korytarz co w 1965: czyjeś plecy z plikiem kartek idą do tych samych drzwi; twarzy nie widać.", "dlatego", st=1, ak=1)
u("art_yokoi", "korytarz", "Z", "naj", "It was the repairman.",
  "Zbliżenie: przy klamce postać odwraca głowę, światło z drzwi pada na Yokoia, starszego o szesnaście lat.", "dlatego", pu=1, ci=1, p="b")
u("art_rym", "gabinet81", "PP", "naj", "Yokoi had once stood in that office with a toy, waiting to be shouted at.",
  "Yokoi kładzie kartki na biurku; na ścianie za nim cień — ten sam człowiek w kombinezonie ze składanym ramieniem pod pachą.",
  "dlatego", st=1)
u("art_popeye", "gabinet81", "D", "szarp", "The president approved a Popeye game, but in the end they couldn't use Popeye.",
  "Detal: stempel APPROVED spada na odwróconą kartkę; zaraz potem zza kadru wchodzi drugi stempel, CAN'T USE, i spycha pierwszy.",
  "ale", st=1, ak=1, gag=1)
u("art_goryl", "deska81", "PŚ", "naj", "So the artist swapped the sailor for a carpenter and the bully for a gorilla.",
  "Miyamoto za deską, kartki tyłem do nas: przymierza przed lustrem miny osiłka i bohatera, brwi rysuje sobie ołówkiem.",
  "dlatego", gag=1, ak=1)
u("art_guzik", "stol81", "D", "naj", "The machine had one spare button, so he turned it into a jump.",
  "Detal pulpitu: palec wciska jedyny guzik i sam podskakuje; za nim podskakują ołówek, kubek i cały stół.", "dlatego", gag=1, ak=1)
u("art_kod", "warsztat80", "PP", "pan", "An outside firm, Ikegami, wrote the code, and the parts went to America.",
  "Zmęczeni programiści podają sobie z rąk do rąk pudełko z układami; pudełko odlatuje na nitce w prawo za kadr.", "dlatego")
u("usa_srubki", "magazyn_usa", "PP", "jaz", "There, a tiny crew opened the machines by hand, the boss's wife included.",
  "Magazyn: sześć osób z wkrętakami; Arakawa z żoną Yoko (podpis) mijają się pod automatami na deskach na kółkach, stos śrubek "
  "rośnie.", "dlatego", ak=1)
u("usa_czynsz", "magazyn_usa", "PŚ", "szarp", "But the rent was overdue, and the landlord reportedly stormed in to collect it.",
  "Drzwi magazynu wylatują z zawiasów: właściciel (podpis MARIO SEGALE) z rachunkiem długim aż do podłogi; ekipa chowa się "
  "za automatami, wystają same wkrętaki.", "ale", st=1, ak=1, gag=1)
u("usa_mario", "magazyn_usa", "Z", "naj", "So they calmed him down, and named their little hero after him: Mario.",
  "Zbliżenie: właściciel mruży oczy, ktoś zza kadru przypina mu karteczkę z imieniem; ogląda ją i powoli prostuje plecy.",
  "dlatego", gag=1)
u("usa_nienawisc", "salon_usa", "PP", "pan", "The sales manager hated the game, because it looked like nothing else on the market.",
  "Handlowiec w garniturze stoi przed automatem (tyłem do nas), blask gry pada mu na twarz; zasłania ekran kurtynką i wiesza "
  "na niej SOLD OUT, żeby nikt nie pytał.", "ale", st=1, gag=1)
u("usa_bar", "bar_usa", "PO", "naj", "But two bars tried it, and the machine swallowed about thirty dollars a day.",
  "Bar pod Seattle: bilard stoi pusty, wszyscy tłoczą się przy automacie; barman wynosi monety w kuflach.", "ale", ak=1, gag=1)
u("usa_budzi", "magazyn_usa", "PO", "odj", "They called it Donkey Kong, and the dead machines woke up.",
  "Rzędy automatów stojących tyłem zapalają się od przodu sceny aż po horyzont; ekipa stoi w kolorowym blasku, wkrętaki opadają.",
  "dlatego", ak=1)
u("usa_kolejka", "ulica_usa", "PO", "jaz", "The game went on to sell tens of thousands of machines, and the American branch was safe.",
  "Nocna ulica: kolejka do salonu skręca za róg, za następny róg i wchodzi do kadru z drugiej strony.", "dlatego", ak=1, gag=1)
u("usa_bilans", "magazyn_usa", "Z", "odj", "One boss's plan filled that warehouse, and a painter and a repairman emptied it.",
  "Pusty magazyn: Arakawa pociąga dźwignię światła, a zapala się tylko jedna lampa nad gołą podłogą; oddycha pierwszy raz.",
  "dlatego", pu=1, p="a")

# ── Czego nikt nie chciał, 1989–2024 ──
u("sl_slawa", "ulica_usa", "Z", "odj", "The artist became the most famous game maker in the world.",
  "Flesze przed kinem: Miyamoto na czerwonym dywanie z ołówkiem za uchem; na skraju kadru Yokoi trzyma mu płaszcz.",
  "dlatego", gag=1, ak=1)
u("kz_kieszen", "warsztat80", "PP", "naj", "But the repairman had a smaller problem: a joystick doesn't fit into a pocket.",
  "Yokoi wkłada do kieszeni spodni płytkę z wielkim drążkiem; siada, podskakuje i wyjmuje ją z pretensją w oczach.",
  "ale", st=1, gag=1, ak=1)
u("kz_krzyz", "stol89", "D", "naj", "So Yokoi flattened it into a little cross, and most controllers still have one.",
  "Detal: młotek uderza w drążek, zostaje płaski krzyżak; dokoła zjeżdżają na nitkach coraz nowsze pady (bez znaków firm), "
  "każdy z takim samym krzyżakiem.", "dlatego", ak=1, pu=1)
u("gb_czesci", "stol89", "D", "naj", "He trusted old, cheap parts the way he trusted overlooked people.",
  "Detal: szuflada z napisem OLD PARTS; dłoń Yokoia mija błyszczące nowe układy i wybiera zakurzony, przeciera go rękawem.", "dlatego")
u("gb_motto", "warsztat80", "Z", "naj", "His motto was lateral thinking with withered technology.",
  "Zbliżenie: Yokoi z namaszczeniem podlewa konewką zwiędłą płytkę drukowaną w doniczce; wyrasta z niej mały ekran.",
  "dlatego", gag=1)
u("gb_szary", "stol89", "PŚ", "naj", "So his team's Game Boy came out grey, while a rival glowed in colour.",
  "Na dwóch postumentach dwa urządzenia tyłem do nas: z jednego bije tęcza na twarze gapiów, z drugiego szara poświata; gapie "
  "odwracają się do tęczy.", "dlatego", st=1, ak=1)
u("gb_sto", "pociag", "PO", "pan", "But the grey one won, and the family sold more than a hundred million.",
  "Ten sam wagon, 1989: teraz pod gazetami grają dzieci, babcie i mnich; tęczowy rywal gaśnie, bo skończyły mu się baterie.",
  "ale", ak=1, gag=1, pu=1)
u("vb_klapa", "targi95", "PP", "szarp", "Still, nobody rescues everything: his red headset, the Virtual Boy, flopped.",
  "Hala targowa, zawieszka „1995”: goście pochylają się do czerwonych gogli i odchodzą jeden po drugim; Yokoi zostaje sam "
  "w czerwonym świetle.", "ale", st=1, ak=1)
u("yo_odejscie", "korytarz", "PO", "odj", "He left after thirty-one years, and insisted the flop wasn't why.",
  "Scena poważna: ten sam korytarz trzeci raz, teraz Yokoi idzie od drzwi w naszą stronę, z jednym kartonem.", "dlatego", st=1, pow_=1)
u("yo_droga", "droga97", "PO", "stat", "He was killed on the road in October 1997, at fifty-six.",
  "Scena poważna, bez ludzi i bez aut: pusta droga we mgle, jeden liść spada na asfalt. Muzyka milknie.", "ale", st=1, pow_=1, ci=1, p="b")
u("yo_stol", "warsztat97", "D", "naj", "He was hired to fix machines, so what exactly did he leave behind?",
  "Scena poważna: pusty stół warsztatu, na nim złożone ramię z listewek; lampa przygasa.", "dlatego", pow_=1, st=1)
u("mu_fabryka", "muzeum_zewn", "PO", "naj", "One of the old card factories has been turned into Nintendo's museum.",
  "Jasny poranek, zawieszka „UJI, KYOTO, 2024”: brama tej samej firmy, tym razem szeroko otwarta; tłum dzieci wbiega tak, jak "
  "kiedyś walili gangsterzy.", "dlatego", ak=1)
u("mu_monety", "muzeum", "PP", "pan", "Visitors there spend coins to grab rolling balls with a folding arm.",
  "Długa lada z torami: rząd dorosłych i dzieci ze składanymi ramionami; elegancki starszy pan goni piłkę po całej sali.",
  "dlatego", ak=1, gag=1)
u("mu_koniec", "muzeum", "Z", "odj", "The president's plans are long gone, but the toy nobody asked for is still reaching.",
  "Zbliżenie: ramię wysuwa się nad ladą ku kamerze, otwiera chwyt i zostaje otwarte; światła rampy gasną, ono gaśnie ostatnie.",
  "ale", pu=1, p="a")
